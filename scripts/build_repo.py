"""Create flat APT indexes directly from real DEB control files."""
import argparse
import bz2
from datetime import datetime, timezone
from email.utils import format_datetime
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import tarfile


def ar_members(data):
    if data[:8] != b'!<arch>\n':
        raise ValueError('Not a Debian ar archive')
    offset = 8
    result = {}
    while offset < len(data):
        header = data[offset:offset + 60]
        if len(header) != 60 or header[-2:] != b'`\n':
            raise ValueError('Invalid ar member')
        size = int(header[48:58])
        if size < 0 or offset + 60 + size > len(data):
            raise ValueError('Truncated ar archive')
        name = header[:16].decode('ascii').strip().rstrip('/')
        if name in result:
            raise ValueError('Duplicate ar member')
        result[name] = data[offset + 60:offset + 60 + size]
        offset += 60 + size + size % 2
    if result.get('debian-binary') != b'2.0\n':
        raise ValueError('Unsupported Debian format')
    return result


def control_fields(data):
    members = ar_members(data)
    controls = [v for k, v in members.items() if k.startswith('control.tar.') or k == 'control.tar']
    if len(controls) != 1:
        raise ValueError('Expected one control archive')
    with tarfile.open(fileobj=io.BytesIO(controls[0]), mode='r:*') as archive:
        matches = [m for m in archive.getmembers() if m.name.removeprefix('./') == 'control' and m.isfile()]
        if len(matches) != 1 or matches[0].size > 65536:
            raise ValueError('Invalid control file')
        text = archive.extractfile(matches[0]).read().decode('utf-8')
    result = {}
    current = None
    for line in text.splitlines():
        if line.startswith((' ', '\t')) and current:
            result[current] += '\n' + line
        elif line:
            current, value = line.split(':', 1)
            if current in result or not re.fullmatch(r'[A-Za-z][A-Za-z0-9-]*', current):
                raise ValueError('Invalid or duplicate control field')
            result[current] = value.strip()
    for key in ['Package', 'Version', 'Architecture', 'Description']:
        if not result.get(key):
            raise ValueError('Missing ' + key)
    return result


def validate_policy(data, fields, policy):
    versions = policy.get('required_versions')
    if not isinstance(versions, list) or not versions or len(set(versions)) != len(versions):
        raise ValueError('release-policy.json must list distinct required_versions')
    identities = policy.get('required_packages_by_version')
    if not isinstance(identities, dict) or set(identities) != set(versions):
        raise ValueError('Policy must map every version to exactly one package ID')
    if fields['Version'] not in versions or fields['Package'] != identities.get(fields['Version']):
        raise ValueError('Unexpected package/version in debs/: use required_versions in release-policy.json')
    variants = policy.get('required_artifacts', [])
    matching = [v for v in variants if all(fields[k] == v[k] for k in ('Package','Version','Architecture'))]
    if len(matching) != 1 or hashlib.sha256(data).hexdigest() != matching[0]['SHA256']:
        raise ValueError('Unexpected architecture or DEB hash: use the exact published artifacts')
    members = ar_members(data)
    payloads = [v for k, v in members.items() if k.startswith('data.tar.') or k == 'data.tar']
    if len(payloads) != 1:
        raise ValueError('Expected one data archive')
    forbidden = set(policy['forbidden_payload_filenames'])
    with tarfile.open(fileobj=io.BytesIO(payloads[0]), mode='r:*') as archive:
        for entry in archive.getmembers():
            path = entry.name.removeprefix('./').rstrip('/')
            if fields['Architecture'] == 'iphoneos-arm64' and entry.isfile() and not path.startswith('var/jb/'):
                raise ValueError('Rootless payload must install under var/jb: ' + path)
            if entry.name.rstrip('/').split('/')[-1] in forbidden:
                raise ValueError('Known failing branding module is present: ' + entry.name)


def build(root):
    root = Path(root).resolve()
    entries = []
    architectures = set()
    reports = []
    identities = set()
    policy_path = root / 'release-policy.json'
    policy = json.loads(policy_path.read_text(encoding='utf-8')) if policy_path.exists() else None
    for deb in sorted((root / 'debs').glob('*.deb')):
        if deb.is_symlink() or not re.fullmatch(r'[A-Za-z0-9.+_~-]+\.deb', deb.name):
            raise ValueError('Unsafe DEB filename')
        data = deb.read_bytes()
        fields = control_fields(data)
        if policy:
            validate_policy(data, fields, policy)
        identity = tuple(fields[k] for k in ['Package', 'Version', 'Architecture'])
        if identity in identities:
            raise ValueError('Duplicate package/version/architecture')
        identities.add(identity)
        architectures.add(fields['Architecture'])
        for generated in ['Filename', 'Size', 'MD5sum', 'SHA1', 'SHA256', 'SHA512']:
            fields.pop(generated, None)
        fields.update(Filename='debs/' + deb.name, Size=str(len(data)),
            MD5sum=hashlib.md5(data).hexdigest(), SHA256=hashlib.sha256(data).hexdigest(), SHA512=hashlib.sha512(data).hexdigest())
        entries.append('\n'.join(f'{k}: {v}' for k, v in fields.items()) + '\n\n')
        reports.append({k: fields[k] for k in ['Package', 'Version', 'Architecture', 'Filename', 'Size', 'SHA256']})
    if policy:
        expected = set(policy['required_versions'])
        actual = {row['Version'] for row in reports}
        if actual != expected:
            raise ValueError('Missing required DEB versions: ' + ', '.join(sorted(expected - actual)))
    if policy:
        required = {tuple(v[k] for k in ('Package','Version','Architecture')) for v in policy['required_artifacts']}
        if identities != required or len(required) != len(policy['required_artifacts']):
            raise ValueError('Missing or duplicated architecture variant')
    packages = ''.join(entries).encode('utf-8')
    indexes = {'Packages': packages, 'Packages.gz': gzip.compress(packages, mtime=0), 'Packages.bz2': bz2.compress(packages)}
    for filename, content in indexes.items():
        (root / filename).write_bytes(content)
    lines = ['Origin: OFFB CarPlay', 'Label: OFFB CarPlay — Experimental', 'Suite: stable', 'Codename: offb',
        'Date: ' + format_datetime(datetime.now(timezone.utc), usegmt=True),
        'Architectures: ' + ' '.join(sorted(architectures)), 'Components: main',
        'Description: OFFB CarPlay experimental package repository']
    for title, algorithm in [('MD5Sum', 'md5'), ('SHA256', 'sha256'), ('SHA512', 'sha512')]:
        lines.append(title + ':')
        lines.extend(f' {hashlib.new(algorithm, content).hexdigest()} {len(content):16} {filename}' for filename, content in indexes.items())
    (root / 'Release').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    (root / 'packages-report.json').write_text(json.dumps(reports, indent=2) + '\n', encoding='utf-8')
    (root / '.nojekyll').touch()
    return reports


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    print(json.dumps(build(args.root), indent=2))

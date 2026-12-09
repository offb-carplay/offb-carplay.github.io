# OFFBCarPlay — 1.1.1 và 1.0.4.3

OFFBCarPlay 1.1.1+offb1 — HƯỚNG DẪN CÀI VÀ ĐƯA LÊN GITHUB
Ngày đóng gói: 09/12/2026

1. HAI BẢN TRONG BỘ CÔNG KHAI
- Mới: OFFB-CarPlay_1.1.1+offb1_Trial15_RootHide_TEST.deb — Package offbcarplay.
- Dự phòng: OFFB-CarPlay_1.0.4.3+offb1_Trial15_RootHide_TEST.deb — giữ nguyên byte, Package vn.cloud247.carplay-rebuild.m1.
Không giữ 1.0.3.10, 1.0.4.1, 1.0.4.2 hoặc 1.0.4.4 trong debs/ của bộ này. Các bản cũ trên máy tính vẫn còn nguyên.

2. CÀI BẢN MỚI
Giữ dữ liệu ứng dụng và bản dự phòng. Mở DEB mới bằng trình quản lý gói, kiểm tra giao dịch thay gói cũ, cài rồi respring. Khi máy đã mở khóa, mở OFFBCarPlay và Làm mới bản quyền. License đang hợp lệ không cần xóa hoặc cấp lại; khóa công khai/máy chủ OFFB, bundle ID và vùng dữ liệu nội bộ được giữ như bộ OFFB trước.
Trial 15 ngày bắt đầu khi thiết bị mới hoàn tất xác thực online; cài lại không tự đặt lại trial. Giấy phép vĩnh viễn vẫn phải được máy chủ xác thực.
Bản 1.1.1 mới sau chỉnh sửa chưa chạy trên iPhone tại máy dựng. Xác nhận trên máy: mở app, bản quyền hợp lệ, kết nối CarPlay, YouTube/HUD, respring lại và gửi chẩn đoán. Tránh purge/xóa dữ liệu. Không ép cài chồng nếu trình quản lý gói báo xung đột.
Để quay về 1.0.4.3: gỡ offbcarplay không xóa dữ liệu, sau đó cài bản dự phòng. Hai bản có ID gói khác nhau và không cài song song.
Đây là gói iphoneos-arm64e theo bố cục RootHide. Không đổi tên kiến trúc để giả thành rootless. Tương thích Dopamine rootless, Relaxin và iOS 17/18/26 chưa được kiểm chứng với DEB mới này.

3. GỬI LOG QUA ZALO
Mở Chẩn đoán & Gửi log qua Zalo, bấm Zalo / Log.
- Mở Zalo hỗ trợ: mở liên hệ 0945070632.
- Chia sẻ tệp chẩn đoán: chọn Zalo, chọn cuộc trò chuyện hỗ trợ, tự bấm Gửi.
- Nếu Zalo không hiện: Sao chép chẩn đoán, mở chat hỗ trợ rồi Dán và Gửi.
Báo cáo tạo được khi Core chưa phản hồi. Nội dung gồm phiên bản/iOS, trạng thái license/Core có sẵn, dấu hiệu thông báo và socket; không chứa mã kích hoạt, token, khóa, receipt, vị trí, ảnh hoặc crash log đầy đủ. Thêm ảnh lỗi và tên jailbreak vào tin nhắn nếu cần. Không tự tải dữ liệu lên máy chủ cũ.

4. ĐƯA LÊN REPO CÔNG KHAI offb-carplay/offb-carplay.github.io
Giải nén OFFBCarPlay-1.1.1-GitHub-PUBLIC.zip. Mở thư mục github-public.
Trước khi upload, trong thư mục debs/ trên GitHub chỉ giữ đúng hai tên ở mục 1: xóa các DEB khác bằng commit bình thường. Không xóa cả repository hay lịch sử. Add file/upload không tự xóa tệp cũ.
Upload NỘI DUNG github-public vào gốc repository, không upload file ZIP và không tạo thêm tầng github-public/ trên GitHub. Cập nhật cả .github/workflows/pages.yml, scripts/build_repo.py, release-policy.json, latest.json, index.html, CydiaIcon.png, .nojekyll, Packages, Packages.gz, Packages.bz2, Release và các tệp kiểm tra. Với thư mục bắt đầu bằng dấu chấm, bật hiện tệp ẩn để không bỏ sót.
Sau khi tất cả tệp đã cùng một phiên bản, mở Actions → Publish OFFB APT repository → Run workflow → main. Workflow kiểm tra đúng hai phiên bản, dựng lại chỉ mục và xuất bản Pages. Chờ dấu xanh của cả build/deploy rồi vào nguồn trên điện thoại và làm mới.
Nếu lỗi Unexpected package/version: debs/ còn tệp cũ hoặc release-policy.json chưa cập nhật. Không cần đưa mã nguồn private lên repo công khai để sửa lỗi này.
Bộ này chưa được đẩy lên GitHub từ phiên làm việc này do chưa có phiên ghi GitHub xác thực. ZIP là bộ hoàn chỉnh để upload.

5. PHẦN NGUỒN VÀ MÁY CHỦ
OFFBCarPlay-1.1.1-SOURCE.zip chứa mã nguồn phần OFFB tự thêm, công cụ dựng, logo, khóa CÔNG KHAI và module dựng sẵn. Không chứa source Objective-C/Swift đầy đủ của binary CarFlow gốc vì DEB không cung cấp phần đó. Dùng cùng DEB gốc đúng SHA-256 theo README-BUILD.txt.
Không thay Worker/D1, token bot, webhook hay dữ liệu license. Không cần upload bộ private lên GitHub để gói công khai hoạt động; máy chủ đang triển khai mới là nơi phục vụ license. Không đưa khóa riêng hoặc .dev.vars lên repo công khai.

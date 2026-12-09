# OFFBCarPlay — bản vá Maps

OFFB — BỘ GITHUB BẢN VÁ MAPS

1. Giải nén OFFB-Maps-GitHub-PUBLIC.zip.
2. Mở kho offb-carplay/offb-carplay.github.io, nhánh main.
3. Tải NỘI DUNG thư mục github-public lên thư mục gốc của kho, ghi đè tệp trùng tên. Không tải nguyên ZIP, không lồng thêm thư mục github-public vào kho.
4. Kiểm tra thư mục debs chỉ còn đúng 3 tệp bên dưới. Upload ghi đè không tự xóa DEB cũ; xóa các DEB khác trong debs để bước kiểm tra phát hành chạy được.
5. Đồng bộ cả scripts/build_repo.py, release-policy.json và .github/workflows/pages.yml. Thư mục .github có thể bị ẩn khi giải nén.
6. Vào Actions → Publish OFFB APT repository → Run workflow → main. Đợi cả build và deploy có dấu xanh. Nếu Pages chưa cấu hình: Settings → Pages → Source = GitHub Actions.
7. Trên iPhone làm mới nguồn https://offb-carplay.github.io/ rồi chọn đúng gói cho RootHide hoặc Dopamine rootless.

CHỈ GIỮ 2 PHIÊN BẢN, 3 TỆP DEB:
- OFFB-CarPlay_1.0.4.3+offb1_Trial15_RootHide_TEST.deb
- OFFB-CarPlay_1.1.1+offb2~maps1_RootHide_TEST.deb
- OFFB-CarPlay_1.1.1+offb2~maps1_Dopamine-Rootless_TEST.deb

Bản mới giữ nguyên byte của DEB vừa thử; tên TEST và hậu tố ~maps1 được giữ để không nhầm với một bản dựng khác. Không cần đổi tên hoặc sửa phiên bản bằng tay.
Giữ license OFFB, dùng thử 15 ngày, logo OFFB và Zalo 0945070632. Zalo / Log mở bảng chia sẻ hoặc sao chép chẩn đoán; người dùng chọn người nhận và bấm gửi.
Google Maps có thể vẫn cần bấm Bắt đầu trong ứng dụng. Chưa có xác nhận thử riêng Dopamine rootless hoặc toàn bộ iOS 17/18/26.
Hai phiên bản là lựa chọn thay thế, không cài song song. Bản 1.0.4.3 dự phòng là RootHide, không dùng như gói rootless.
Bộ này chỉ là kho phân phối công khai, không chứa token Telegram, khóa ký riêng hoặc mã nguồn máy chủ license. Không cần tải thư mục private lên kho công khai.

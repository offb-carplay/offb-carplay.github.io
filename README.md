# OFFB-Carplay — bốn phiên bản

| Phiên bản | Trạng thái | Tải |
|---|---|---|
| 1.0.4.3+offb1 | Chủ máy đã xác nhận cài thử thành công trên iPhone | [DEB](debs/OFFB-CarPlay_1.0.4.3+offb1_Trial15_RootHide_TEST.deb) |
| 1.0.4.2+offb1 | Đã kiểm tra đóng gói, chưa có xác nhận trên iPhone | [DEB](debs/OFFB-CarPlay_1.0.4.2+offb1_Trial15_RootHide_TEST.deb) |
| 1.0.4.1+offb1 | Chủ máy đã xác nhận cài thành công | [DEB](debs/OFFB-CarPlay_1.0.4.1+offb1_Trial15_RootHide_TEST.deb) |
| 1.0.3.10+offb4 | Bản trước để lựa chọn | [DEB](debs/OFFB-CarPlay_1.0.3.10+offb4_Trial15_RootHide_TEST.deb) |

Cùng package ID, cài thay thế nhau. APT thường ưu tiên bản mới nhất; tải DEB cũ trực tiếp hoặc chọn phiên bản nếu trình quản lý hỗ trợ. Giữ đúng bốn DEB trong release-policy.json và cập nhật toàn bộ chỉ mục cùng nhau.

1.0.4.3 bổ sung Ultra/Panorama, biển báo và phân làn, bàn phím mở rộng, Neon theo bìa nhạc, tùy chọn vuốt bản đồ Mazda và thay đổi khôi phục scene/video. Đây là nhận định từ phân tích tĩnh, chưa xác nhận mọi lỗi đã được sửa trên thiết bị.

Tên/icon OFFB, liên hệ 0945070632. Máy mới tự xin trial 15 ngày khi xác thực trực tuyến thành công; giữ license đã có. Đổi phiên bản/cài lại với cùng khóa máy không cộng ngày. Mã vĩnh viễn từ bot hiện tại tiếp tục dùng cùng luồng license.

Workflow Publish OFFB APT repository chạy thủ công. latest.json: 1.0.4.3/build 263. Chủ máy đã báo cài thử bản 1.0.4.3 thành công; chưa có kết quả chi tiết cho mọi tính năng/iOS/xe. Không đưa token, private key hoặc source máy chủ vào repo công khai.

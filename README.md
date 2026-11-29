# OFFB-Carplay — 1.0.4.4 và 1.0.4.3

| Phiên bản | Trạng thái | Tải |
|---|---|---|
| 1.0.4.4+offb1 | Đã kiểm tra đóng gói, chưa cài thử trên iPhone | [DEB](debs/OFFB-CarPlay_1.0.4.4+offb1_Trial15_RootHide_TEST.deb) |
| 1.0.4.3+offb1 | Chủ máy đã báo cài thử thành công | [DEB](debs/OFFB-CarPlay_1.0.4.3+offb1_Trial15_RootHide_TEST.deb) |

Cùng package ID, cài thay thế nhau. APT thường ưu tiên bản mới nhất. Chỉ giữ hai DEB trên trong debs/ và đồng bộ toàn bộ chỉ mục cùng release-policy.json.

Bản mới có Dock/Ultra/ghim app/chống chói ba khung giờ và tùy chỉnh cỡ ứng dụng. Nhận định từ phân tích tĩnh, chưa xác minh mọi tính năng trên mọi iOS/xe.

Tên/icon OFFB, hỗ trợ 0945070632. Máy chủ cấp mã vĩnh viễn mới 12 ký tự gồm chữ và số; mã cũ vẫn dùng được. Máy mới chưa có license tự xin trial 15 ngày khi xác thực trực tuyến; cài lại cùng khóa không cộng ngày. Giữ license đã có.

latest.json: 1.0.4.4/build 264. Workflow Publish OFFB APT repository chạy thủ công. Cài thử trước khi xuất bản bản mới. Không đưa source server hoặc bí mật vào repo công khai.

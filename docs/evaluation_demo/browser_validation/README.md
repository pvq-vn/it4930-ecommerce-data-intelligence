# Browser validation — 29/11/2026

Chrome 158.0.8127.88 headless, Playwright 1.65.1, profile/context kiểm thử riêng; ứng dụng chỉ chạy tại localhost. Playwright cài trong `/tmp/market-browser-tests`, không thêm dependency runtime.

- [Báo cáo TV4](report.json): đạt bộ lọc/Top K, CSV, ngân sách sai/rỗng, bàn phím, tooltip, biểu đồ và PyVis.
- [Báo cáo TV6/định giá](related-tabs-report.json): đổi biểu đồ TV6, thẩm định SKU đang bán, mô phỏng SKU và dự đoán/SHAP đều đạt.
- [Kiểm tra nội dung CSV](csv_validation.json): bốn file đúng target/category/snapshot, model LightGBM, giá dương và model không trùng trong một cơ hội; Smartphone đúng Top 3.
- 320/390/768/1024/1440 px: `scrollWidth == clientWidth`, không tràn ngang toàn trang. Bảng rộng dùng vùng cuộn riêng.
- PyVis: Laptop 185 nodes/412 edges; Smartphone 187 nodes/530 edges. Mouse wheel làm thay đổi scale, kéo nền làm thay đổi view position trên desktop và Smartphone 390 px. Asset graph tự chứa; không có yêu cầu CDN khi chặn mọi host ngoài localhost.
- Không có page error, console error, request failed/HTTP lỗi hoặc cảnh báo Vega `Infinite extent` trong lượt cuối. Báo cáo giữ 13 cảnh báo chung của Streamlit/Chrome về iframe/Permissions Policy; không phải lỗi tải graph hoặc JavaScript ứng dụng.

Ảnh tham chiếu:

| Nội dung | Ảnh |
|---|---|
| Bộ lọc/KPI desktop | [1440 px](top-1440.png) |
| Bộ lọc responsive | [1024 px](top-1024.png), [768 px](top-768.png), [390 px](top-390.png), [320 px](top-320.png) |
| Sản phẩm | [Desktop](products-1440.png), [390 px](products-390.png) |
| Tooltip cơ hội | [Tooltip](opportunity-tooltip.png) |
| Heatmap/scatter | [Chi tiết phân khúc](segment-details.png) |
| PyVis Laptop | [Trước thao tác](pyvis-laptop-before.png), [sau zoom/pan](pyvis-laptop.png) |
| PyVis Smartphone | [Desktop](pyvis-smartphone.png), [390 px](pyvis-smartphone-mobile.png) |
| TV6 | [Đổi biểu đồ NLP](tv6-chart.png) |
| Mô phỏng giá | [Kết quả dự đoán](fair-value-simulation.png) |

CSV tải qua UI: [Viettel/Laptop](viettel-laptop.csv), [FPT/Laptop](fpt-laptop.csv), [FPT/Smartphone Top 3](fpt-smartphone.csv), [FPT/Smartphone Hot](fpt-smartphone-hot.csv).

Lệnh tái lập: xem [hướng dẫn demo](../../../src/evaluation_demo/README.md#kiểm-thử-browser-responsive-và-pyvis). Tên test/script và output có thể dùng lại cho snapshot khác; số liệu trên chỉ mô tả lần chạy này. Kịch bản trình bày có thời lượng 7/2/1 phút vẫn cần người thuyết trình nghiệm thu riêng.

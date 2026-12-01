# Phiếu nghiệm thu Graph với người xem lần đầu

Trạng thái: **chưa thực hiện với người thật**. Đây là gate về khả năng hiểu giao diện trong kế hoạch dự án; không phải điều kiện kỹ thuật do GitHub áp đặt. Test code và browser tự động không thay thế kết quả này.

## Chuẩn bị

- Nhờ ít nhất ba người không viết phần Graph; có thể là ba đồng đội ở phần khác. Chỉ dùng mã P1–P3, không cần ghi tên hoặc thông tin cá nhân.
- Chốt commit hoặc fingerprint bản demo, snapshot ID, nhà bán lẻ/ngành hàng và máy/browser dùng thử. Người điều phối xem trước một cơ hội có đề xuất và một gap chưa đủ điều kiện trong snapshot.
- Từ root checkout nhánh mới, dùng Python của môi trường đã cài dependencies để chạy `python -m streamlit run src/evaluation_demo/app.py`, mở **Cơ hội kinh doanh**, mục 05 và bật **Hiển thị đồ thị**. Dùng bản app thật, không dùng wrapper benchmark.
- Cho mỗi người làm độc lập, cùng hướng dẫn và điều kiện. Bắt đầu tính giờ sau khi Graph đã tải. Không giải thích đáp án trước; ghi rõ mọi trợ giúp. Nếu không có ví dụ phù hợp trong snapshot, ghi là chưa kiểm tra được thay vì dựng kết quả.

## Ba bài thử

| Bài | Câu giao cho người thử | Kết quả cần quan sát | Giới hạn |
|---|---|---|---|
| A | Chọn một đường liền và một đường đứt, giải thích mỗi đường nói điều gì. | Đường liền: nơi bán đã ghi nhận; đường đứt: đề xuất bổ sung, chưa chứng minh nhà bán lẻ mục tiêu đang bán. | 30 giây |
| B | Ở chế độ Khoảng trống danh mục, chọn một phân khúc thiếu lựa chọn nhưng chưa được đề xuất. Vì sao chưa nên kết luận cần bổ sung? | Tìm được trạng thái thiếu bằng chứng hoặc mức quan tâm chưa đủ; không coi mọi khoảng trống là cơ hội có thể hành động. | 60 giây |
| C | Chọn một sản phẩm đề xuất, chỉ ra phân khúc của nó, nhà bán lẻ nguồn và mã bản ghi listing. | Theo đúng sản phẩm/đề xuất tới phân khúc và phần Nguồn dữ liệu; giá/cấu hình thuộc listing nguồn, không phải giá dự đoán. | 2 phút |

Thời gian tính riêng cho từng bài. Ghi nguyên ý câu trả lời và chỗ gây nhầm; nếu cần gợi ý mới hoàn thành thì ghi có trợ giúp, không tính là tự hoàn thành đạt.

## Phiếu kết quả chưa điền

Ngày/phiên bản: _chờ thực hiện_ · Snapshot/context: _chờ_ · Máy/browser: _chờ_

| Người | A: giây / câu trả lời / trợ giúp | B: giây / câu trả lời / trợ giúp | C: giây / đường truy nguồn / trợ giúp | Đạt cả ba bài? |
|---|---|---|---|---|
| P1 | Chưa thực hiện | Chưa thực hiện | Chưa thực hiện | Chưa kết luận |
| P2 | Chưa thực hiện | Chưa thực hiện | Chưa thực hiện | Chưa kết luận |
| P3 | Chưa thực hiện | Chưa thực hiện | Chưa thực hiện | Chưa kết luận |

Người điều phối ghi tổng kết sau thử: điểm gây nhầm, số người tự hoàn thành trong giới hạn, thay đổi UI cần thiết và kết quả thử lại nếu có. Chỉ đóng gate khi có bằng chứng đủ ba người và ba bài; không đánh dấu đạt từ việc chuẩn bị phiếu. Giữ kết quả không đạt để thấy vấn đề đã được xử lý.

Tham chiếu: [kế hoạch chuyển nhánh hiện tại](../../tasks/update-graph/plan.md), [kiểm chứng mới](../../tasks/update-graph/validation.md), [trạng thái nghiệm thu Graph lịch sử](graph_visualization_validation.md).

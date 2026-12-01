# TV4 — Đơn giản hóa giao diện theo phản hồi người dùng

Lượt chỉnh 01/12/2026 tiếp nối R2, thay cách trình bày tương ứng trong plan cũ. Không thay thuật toán V2, dữ liệu nguồn, rank, bốn mode, sampling hoặc hai loại quan hệ của đồ thị.

## Những thay đổi nhìn thấy

| Trước | Sau |
|---|---|
| Hot Markets / Actionable Gaps | Phân khúc được quan tâm / Cơ hội bổ sung |
| Market Segments / Recommendations | Phân khúc đang xem / Lượt đề xuất |
| Hot Score / Fit Score | Mức quan tâm (/100) / Mức phù hợp (/100) |
| Priority / Overview / Hotspot / Gap | Cơ hội ưu tiên / Tổng quan thị trường / Phân khúc được quan tâm / Khoảng trống danh mục |
| Gap Severity, công thức điểm, tỷ lệ độ phủ và trung vị đối thủ | Bỏ khỏi UI; giữ nguyên các field/tính toán V2 |
| Giá model đề xuất, cột/đoạn Giải thích, thẻ sản phẩm lặp, phần sai số giá | Bỏ khỏi mục sản phẩm; TV4 không yêu cầu model định giá |
| Trục tỷ lệ độ phủ | Số dòng máy; trục Y vẫn là mức quan tâm, kích thước là số nhà bán lẻ |
| Panel nhiều trọng số/tham chiếu/IDs | Cấu hình, giá tại nguồn, nơi bán, mức phù hợp và loại bổ sung; mã bản ghi/nguồn nằm trong mục mở thêm |
| Smartphone / Niche / 10M | Điện thoại / nhóm khác / 10 triệu; ID phân khúc không đổi |

Tên tab hiện là **Cơ hội kinh doanh (TV4)**. Trong `app.py` chỉ đổi đúng literal tên tab này; năm tab còn lại và code xử lý giữ nguyên. Mục 05 dùng **Hiển thị đồ thị**, mặc định vẫn tắt.

## Dữ liệu và tương thích

- V2 tiếp tục quyết định hot/gap/eligibility/rank trước sampling. Bản đồ chỉ đổi field hiển thị trên trục; không dùng số node trong mẫu để đánh giá cơ hội.
- Keys KPI/kind/mode vẫn là giá trị cũ; `market_labels.py` và `format_func` chỉ đổi chữ trên UI. Parent state và context retailer/category/community giữ nguyên.
- Đường liền ghi nhận nơi bán; đường đứt có mũi tên vẫn chỉ là đề xuất bổ sung. Giá sản phẩm và cấu hình cùng bản ghi gốc; không lấy giá model làm giá quan sát.
- API pricing cũ vẫn dùng được. TV4 không gọi API đó; CSV giữ schema cũ và mọi dữ liệu V2, các cột giá model trống với `pricing_status=not_estimated`. Không dùng lại giá cache từ UI cũ. Đây là thay đổi có chủ đích, không yêu cầu CSV mới giống từng byte với bản đã định giá.
- Bốn CSV browser đã được đối chiếu: schema và toàn bộ dữ liệu ngoài nhóm pricing giống baseline; giá model trống. Xem [CSV parity](plain_language_validation/csv-parity.json).

## Kiểm chứng

| Bộ kiểm tra | Kết quả |
|---|---|
| TV4, V2, Graph, chart, source/relations/lazy/offline | 114 passed; giữ cả các test API pricing cũ |
| TV8 và sáu tab, hai chế độ fair-value, model/SHAP | 37 passed; 20 warning Pandas tại `price_prediction/models/features.py:350` có sẵn, không sửa module đó |
| Nhãn phân khúc, mode IDs và UI không gọi pricing | 6 passed sau chỉnh câu chữ cuối; có một case nhãn mới, không cộng các test trùng thành tổng mới |
| Browser TV4 | 6 nhóm đạt: tiếng Việt/giá nguồn/CSV, responsive 320–1440, tooltip, biểu đồ, zoom/pan, filter/Top K/budget, bàn phím/sáu tab |
| Browser Graph | 10 nhóm đạt: bốn mode, panel gọn, search/zoom/reset, fallback, context, viewport, 20 chuyển tắt/bật, không lỗi JS/request |
| Browser rà soát cuối | Đạt: tên phân khúc hoàn toàn tiếng Việt, dropdown có CPU/RAM/bộ nhớ để phân biệt cấu hình, panel gọn, mode IDs giữ nguyên, CSV và viewport 320/1440 |

Ảnh hiện tại: [tổng quan](plain_language_validation/overview-1440.png), [bảng sản phẩm](plain_language_validation/products-1440.png), [đồ thị](plain_language_validation/graph-1440.png), [đồ thị 320px](plain_language_validation/graph-320.png). Reports: [TV4](plain_language_validation/tv4-report.json), [Graph](plain_language_validation/graph-report.json), [rà soát cuối](plain_language_validation/final-smoke-report.json).

[Scope audit](plain_language_validation/scope-audit.json): 544/560 file baseline giữ nguyên; 16 file cũ thay đổi thuộc phần TV4/test/tài liệu. `app.py` và test sáu tab chỉ đổi đúng tên tab TV4; adapter Graph chỉ đổi ba câu thông báo. Các module scoring, pricing, model và dữ liệu nguồn giữ nguyên. Không commit/push/reset working tree cũ.

Đã viết và chạy ba test fail trước thay đổi: chặn gọi pricing từ UI, summary không có severity/peer coverage, bản đồ không cần peer ratio để vẽ số dòng máy. Sau sửa, các test đạt. Không skip/xóa test để làm xanh; các assertion pricing tự động trên UI được thay bằng yêu cầu mới “không gọi model”, còn test API giá vẫn giữ nguyên.

Logs và ảnh nằm trong [evidence lượt này](plain_language_validation/), không ghi đè bộ R2 trước. Hai browser suite chạy đồng thời để kiểm tra chức năng; các số timing trong report **không được dùng kết luận performance budget**. Gate GB13/GB-E về hiệu năng và walkthrough ba người mới vẫn mở. Không chạy lại full-suite đã biết thiếu dữ liệu TV6 trong lượt thay copy/UI này; chạy các bộ regression liên quan nêu trên.

Lệnh chính:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -p no:cacheprovider -q \
  tests/test_tv8_market_demo.py tests/test_market_opportunity_charts.py \
  tests/test_market_graph_view.py tests/test_market_graph_embed.py \
  tests/test_market_decision_data.py tests/test_market_graph_opportunities.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -p no:cacheprovider -q tests/test_tv8_evaluation_demo.py
```

Để xem đúng bản mới, dừng server cũ bằng Ctrl+C rồi chạy từ gốc repository:

```bash
.venv/bin/python -m streamlit run src/evaluation_demo/app.py --server.port 8501 --browser.gatherUsageStats false
```

Mở `http://localhost:8501`, tab **Cơ hội kinh doanh (TV4)**; đồ thị ở mục 05. Bản HTML report offline cũ không được tái xuất trong lượt này.

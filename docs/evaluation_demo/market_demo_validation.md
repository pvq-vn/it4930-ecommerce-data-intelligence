# Kiểm chứng Market Opportunities — 29/11/2026

Branch: `update-graph-demo`. Đã triển khai luồng TV4 V2; kiểm chứng tự động và browser bổ sung đạt. Responsive, bàn phím, tooltip và PyVis đã kiểm chứng bằng Chrome thật; walkthrough có thời lượng 7/2/1 phút vẫn cần người thuyết trình nghiệm thu. Phần kiểm chứng demo schema 1 ngày 24/11 được giữ nguyên bên dưới để truy lịch sử.

## Giao diện và dữ liệu

- Một bộ lọc target/category/giá/type/Top K; 4 KPI; bảng cơ hội gộp hot/gap; bảng sản phẩm có cột **Giá đề xuất** tự tính bằng LightGBM tại target, không có điều khiển định giá riêng. CSV kèm snapshot, giá/score/evidence, trạng thái và lý do nếu không định giá được.
- Bản đồ cơ hội và so sánh tỷ trọng catalog giải thích phân khúc đang chọn; heatmap/scatter nằm trong phần chi tiết. Jaccard, thống kê cạnh tranh, graph toàn ngành và phương pháp/quality ở cuối, đóng mặc định. Kịch bản 70%/20%/10% đã ghi trong hướng dẫn; bố cục/thứ tự/expander được AppTest kiểm tra, thời lượng 7/2/1 phút chưa nghiệm thu trực quan.
- Snapshot `7780642f363c2f4ece15`, Viettel/Laptop/toàn giá/Top 5: 27 markets, 5 hot, 3 actionable, **23 lượt đề xuất UI**. Bốn bảng thô khớp CLI: 27 markets, 24 opportunities (gồm cả gap chưa actionable), 1.744 candidates, 36 recommendations. UI không đếm đôi market có hot và gap.
- Đối chiếu CSV round-trip của cả bốn bảng, input hash, snapshot/config với CLI ở `/tmp/tv4-market-opportunities-ui-validation` đều đạt. Target share/median peer share khớp V2 trên mọi opportunity. Đối chiếu thêm API trực tiếp ở FPT/Smartphone/5–15 triệu/Top 3 và Viettel/Laptop/toàn giá/Top 10 đều đạt.
- Đo riêng tầng dữ liệu V2 Viettel/Laptop: cold 8,709 giây, warm 0,142 giây, gồm tính hash input và tạo view; không phải thời gian tải toàn ứng dụng hoặc model. Không chạy lại Step 1–4, không thay đổi tracked data/handoff/model artifacts. Loader schema 1 vẫn có test hợp đồng riêng.

## Kiểm thử và rà soát

```bash
.venv/bin/python -m pytest tests/test_market_graph.py tests/test_market_graph_benchmarks.py \
  tests/test_market_graph_segmentation.py tests/test_market_graph_opportunities.py \
  tests/test_market_decision_data.py tests/test_market_opportunity_charts.py \
  tests/test_tv8_market_demo.py tests/test_tv8_evaluation_demo.py -q
.venv/bin/python -m compileall -q src/evaluation_demo src/market_graph
.venv/bin/python -m pytest -q --tb=short
git diff --check
```

- Tập trung TV4/TV8: **166 passed**, 23 cảnh báo Pandas đã có trong tầng feature TV5; 226,39 giây. Compileall và diff check đạt.
- Sau khi bổ sung assertion cho expander mặc định đóng/thứ tự 01–02–03 và nhánh thiếu model, chạy lại hai test liên quan: **2 passed, 47 deselected**, 1 cảnh báo TV5; 66,30 giây. Log `/tmp/market-last-assertions.log`.
- Toàn repo: **364 passed, 12 skipped, 14 errors, 37 subtests passed**, 24 cảnh báo; 231,95 giây. Không có assertion failure. 14 lỗi setup thuộc TV6: thiếu `data/gold_v2/fact_reviews.jsonl` và `data/tv6/reviews_tv6_usable.jsonl`, cùng nguyên nhân baseline. Không thêm skip hoặc sửa TV6 để che lỗi.
- TDD: adapter/chart tests thất bại trước khi thêm module; AppTest cột giá thất bại ở giao diện cũ; regression unknown coverage tái hiện Hot Markets=0 thay vì 2 trước khi sửa. Rà soát độc lập xác nhận fix KPI; chưa phát hiện lỗi bắt buộc khác.
- Mutation trên **bản sao** module chart: đảo `hot_score.isna()` thành `notna()` bị test thiếu bằng chứng/zero thật bắt (1 failed, 2 passed như kỳ vọng); hash source gốc không đổi.
- AppTest kiểm tra giá tự tính, không có nút/chọn model; đổi target/category/type/Top K/budget, ngân sách sai/rỗng, sáu tab/TV6 và hai chế độ fair value. Test định giá đối chiếu pipeline TV5 trực tiếp và whitelist feature; một sản phẩm lỗi hoặc thiếu model không chặn các dòng còn lại/CSV.
- Review thực hiện theo `code-review-and-quality`; tài liệu cache/chart đối chiếu API chính thức Streamlit (liên kết tại pipeline §8.8). Bản sao trước thay đổi ở `/tmp/market-opportunities-before/`; phần lịch sử kế hoạch/checklist giữ nguyên từng byte.

Log lượt này: `/tmp/market-opportunities-final-focused.log`, `/tmp/market-opportunities-full-suite.log`, `/tmp/market-ui-cli-parity.log`, `/tmp/market-secondary-parity.log`, `/tmp/market-ui-mutation.log`. Các tệp `/tmp` là log phiên làm việc, không phải input của ứng dụng.

## Giới hạn của lượt sandbox ban đầu

Các giới hạn browser dưới đây đã được khắc phục trong lượt kiểm chứng bổ sung ở phần tiếp theo. Công cụ CUA trả inventory `{apps: [], browsers: []}`; không có Chrome DevTools MCP. Lệnh chạy Streamlit tại `127.0.0.1:8501` bị sandbox từ chối tạo socket với `PermissionError: [Errno 1] Operation not permitted` (log `/tmp/market-streamlit-server.log`). Vì vậy chưa có screenshot hoặc kiểm tra browser rộng/hẹp, bàn phím, tooltip, download click và kéo/phóng to PyVis. AppTest/chart-data validation không được dùng để đóng các gate này; chúng vẫn mở trong `tasks/todo.md`.

Giới hạn nghiệp vụ: review tích lũy không phải doanh số/tăng trưởng; Hot/Fit là chỉ số heuristic, Evidence Coverage không phải xác suất đúng. Giá đề xuất là giá niêm yết kịch bản, không phải giá nhập/lợi nhuận; snapshot không có ngày khảo sát thống nhất.


## Browser bổ sung — 29/11/2026

Theo yêu cầu cài thêm công cụ để test, đã cài Playwright **1.65.1** vào `/tmp/market-browser-tests`, dùng Chrome **158.0.8127.88** có sẵn với context riêng. Chạy server loopback với quyền cần thiết đã vượt được giới hạn socket của sandbox; không đổi dependency runtime hoặc dữ liệu/model.

**Kết quả:** [báo cáo TV4](browser_validation/report.json), [TV6/thẩm định giá](browser_validation/related-tabs-report.json) và [nội dung CSV](browser_validation/csv_validation.json) đều `passed: true`.

- Responsive 320/390/768/1024/1440 px không tràn ngang toàn trang; đã xem ảnh desktop/mobile và tooltip. Sáu tab truy cập bằng bàn phím, focus bộ lọc đi đúng thứ tự.
- PyVis Laptop 185 nodes/412 edges, Smartphone 187 nodes/530 edges. Wheel zoom thay đổi scale, kéo nền thay đổi view position trên hai ngành hàng và Smartphone 390 px. Chặn mọi host ngoài localhost vẫn không phát sinh request CDN.
- Chọn target/category/type/Top K, tải bốn CSV, budget sai/rỗng và reset hoạt động; không giữ sản phẩm hoặc download cũ. CSV đúng nhà bán lẻ/ngành/snapshot, giá LightGBM dương, không lặp model; Smartphone Top 3 có 3 dòng.
- TV6 đổi biểu đồ; fair-value thẩm định SKU và mô phỏng SKU có dự đoán/SHAP đều hoạt động trên browser.
- Lượt cuối không có page error, console error, network failure/HTTP lỗi hoặc Vega infinite extent. Có **13 cảnh báo framework** về các feature trong iframe Permissions Policy/sandbox, giữ nguyên trong JSON; không chỉnh policy bảo mật để loại bỏ cảnh báo.

Browser đã phát hiện và giúp sửa hai vấn đề: đường JS tương đối `lib/bindings/utils.js` nhận nội dung app, và graph thiếu `vis` khi CDN không truy cập được. Adapter mới nhúng asset có phiên bản từ package PyVis, không sửa report gốc; bỏ Bootstrap không dùng trong report không có menu. Biểu đồ độ phủ 0/0 và scatter/heatmap có miền trục/màu hữu hạn để tránh cảnh báo Vega khi cập nhật.

Kiểm thử trước/sau: ba regression case thất bại trước khi thêm adapter/fix miền trục; sau sửa **6 tests đạt**. Hồi quy liên quan gồm embed/chart/demo: **55 passed**, 23 cảnh báo Pandas TV5, 172,59 giây. Compileall, JS syntax check, diff check đạt; review độc lập không còn finding bắt buộc. Toàn-suite trước đó vẫn có 14 lỗi setup TV6 thiếu dữ liệu như phần trên; lượt này không chạy lại toàn suite cho thay đổi chỉ ở embed/chart.

Nguồn và tái lập: [hướng dẫn Playwright](../../src/evaluation_demo/README.md#kiểm-thử-browser-responsive-và-pyvis), [ảnh chụp và metadata](browser_validation/README.md). Lệnh chính: `NODE_PATH=/tmp/market-browser-tests/node_modules node tests/browser_market_opportunities.cjs`; hồi quy tab liên quan: `node tests/browser_related_tabs.cjs` với cùng `NODE_PATH`. Log phiên ở `/tmp/market-browser-tests/{full-browser,related-tabs,python-regression}.log`. Kịch bản 7/2/1 phút và review của người dùng vẫn mở riêng, không gộp vào kết quả test browser tự động.

---

# Kiểm chứng tab Phân tích thị trường

Ngày: 24/11/2026. Branch: `feat/tv4-market-analysis-demo`; baseline `main@9d8564f`.

## Kết quả triển khai

- Đã nối luồng nhà bán lẻ → ngành hàng/khoảng giá → khoảng trống → ứng viên/cấu hình → định giá TV5 → tải CSV.
- Có 90 cơ hội, pool 9.756 dòng ứng viên và 341 gợi ý theo cơ hội; 11 cơ hội chưa có ứng viên đủ điều kiện. Không ép đủ top 5.
- Toàn bộ 8.374 listing TV4 nối được về cleaned/processed. 709 listing có thông số khác sau ER/imputation; hồ sơ ứng viên dùng thông số gốc.
- Cả 341 gợi ý đã được test đối chiếu brand/model/CPU/RAM/storage/giá/seller với đúng listing gốc. Thuộc tính phụ nối bằng ID/crosswalk.
- 38 SHA-256 của input, handoff và sáu file model trước/sau trùng khớp. Ba CSV sinh từ bản sao Step 4 giống từng byte với bộ được xuất chính thức.

## Các case truy nguồn và định giá

Các giá dưới đây là kết quả thực tế của LightGBM hiện có trên một cấu hình listing; không phải giá nhập hoặc khuyến nghị lợi nhuận. Case ALL_MARKET là sản phẩm đại diện; việc chọn Viettel để tham khảo giá không biến nó thành dòng máy mới của Viettel.

| Ngành/góc nhìn | Nhà bán lẻ định giá | Cấu hình nguồn | Giá quan sát | Giá mô hình |
|---|---|---|---|---|
| laptop / Viettel | Viettel | Apple MacBook Air M5 13 inch, Apple M5, 16/1024 GB | 41,090,000 đ tại TGDĐ | 40,958,352 đ |
| smartphone / Viettel | Viettel | Samsung Galaxy A70, Snapdragon 675, 6/128 GB | 9,290,000 đ tại CellphoneS | 9,213,368 đ |
| laptop / ALL_MARKET | Viettel | Dell Inspiron 15 3530, Core i5-1334U, 8/512 GB | 21,990,000 đ tại TGDĐ | 17,933,520 đ |

ID cơ hội, listing đầy đủ, số lượng theo trạng thái và hash trước/sau được lưu trong [bằng chứng JSON](market_demo_validation.json).

## Kiểm thử

Lệnh nhóm TV4/TV8:

```bash
.venv/bin/python -m pytest tests/test_market_graph.py tests/test_market_graph_segmentation.py tests/test_market_graph_benchmarks.py tests/test_market_graph_opportunities.py tests/test_tv8_evaluation_demo.py tests/test_tv8_market_demo.py -q
```

**110 passed**. Kiểm tra gồm xếp hạng, đảo input, nhiều cấu hình, nguồn mơ hồ/thiếu, sàn thiếu ngành hàng, category sai, cấu hình đã có, hash dữ liệu cũ, cấu hình/giá đúng listing, input định giá không chứa giá/nhãn phân khúc, AppTest đổi bộ lọc/model/target và giữ bốn tab cũ hoạt động.

`compileall` cho các module mới và app đã đạt. Server chạy ở `127.0.0.1:8501`, health endpoint trả về `ok`.

## Giới hạn nghiệm thu

- Công cụ browser trả inventory rỗng; chưa thực hiện kiểm tra trực quan, responsive, bàn phím, ảnh chụp hoặc click tải file trên browser thật. AppTest đã chạy luồng ứng dụng; CSV được kiểm tra bằng đọc lại bytes, gồm trạng thái chưa định giá và tránh công thức trong ô văn bản.
- Toàn suite: **308 passed, 12 skipped, 14 lỗi setup, 37 subtests passed** (20 cảnh báo TV5). Lệnh: `.venv/bin/python -m pytest -q --tb=short`. Có lỗi setup ở các test TV6 do thiếu `data/gold_v2/fact_reviews.jsonl`, `data/tv6/reviews_tv6_usable.jsonl` và dữ liệu dẫn xuất. Không sửa hoặc bỏ qua test để che lỗi; các module TV6 không thay đổi trong feature.
- Có 20 cảnh báo Pandas4Warning từ `src/price_prediction/models/features.py:350`, tồn tại trong pipeline TV5 hiện có. Không huấn luyện hoặc sửa pipeline trong feature này.
- Giá là kịch bản tại nhà bán lẻ mục tiêu; thiếu review/tồn kho của listing giả định được xử lý theo pipeline đã fit. Dải MdAPE không bảo đảm xác suất. Tín hiệu review không chứng minh bán chạy hoặc tăng trưởng.

P0–P5 đã triển khai; các điều kiện nghiệm thu browser và toàn-suite xanh của P6 còn chờ môi trường/dữ liệu tương ứng.

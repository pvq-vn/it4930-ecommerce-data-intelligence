# Hệ thống Hỗ trợ Quyết định Thị trường & Thẩm định Giá Hợp lý Đa sàn (IT4930 — Nhóm 12)

Phân hệ Đồ thị Thị trường (Market Graph) được tích hợp đồng bộ vào nền tảng 6 tab từ nhánh `update-graph`, kết nối xuyên suốt với các phân hệ còn lại. Xem [kiểm chứng tích hợp](../../docs/evaluation_demo/update_graph_validation.md) và [manifest ứng viên](../../tests/fixtures/market_demo_candidate_files.json).

Ứng dụng Streamlit tại `src/evaluation_demo/app.py` là giao diện tích hợp cuối cùng của dự án **IT4930 — Nhập môn Khoa học Dữ liệu (Nhóm 12)**, kết nối trọn vẹn đầu ra phân tích của cả **8 phân hệ** thành một nền tảng **Trí tuệ Dữ liệu Thị trường & Thẩm định Giá Hợp lý (E-Commerce Tech Market Intelligence & Fair-Value Analytics)** cho hai ngành hàng **Laptop** và **Smartphone** trên 5 hệ thống bán lẻ lớn tại Việt Nam (`CellphoneS`, `Thế Giới Di Động`, `FPT Shop`, `Hoàng Hà Mobile`, `Viettel Store`).

---

## 1. Khởi chạy nhanh trên máy cục bộ

Mở terminal tại thư mục gốc của kho Git, kích hoạt môi trường ảo Python rồi chạy:

```bash
python -m pip install -r requirements.txt
python -m streamlit run src/evaluation_demo/app.py --server.address 127.0.0.1
```

Mở địa chỉ `http://127.0.0.1:8501` trên trình duyệt nếu chưa tự động bật. Giao diện tích hợp **nút chuyển đổi nhanh Sáng / Tối (Light / Dark Mode)** ngay góc trên bên phải (đồng bộ biểu đồ Altair, thẻ KPI và chủ đề kép trong `.streamlit/config.toml`). Dừng ứng dụng bằng `Ctrl+C` trong terminal.

---

## 2. Kiến trúc 6 Tab Nghiệp vụ Khoa học Dữ liệu

1. **Tab 1 — Tổng quan & Quy luật giá**
   - Hiển thị các chỉ số KPI toàn cảnh thị trường đọc trực tiếp từ dữ liệu đã kiểm toán (`10.316` dòng niêm yết, `15.805` đánh giá với `14.869` văn bản hợp lệ, `4.414` sản phẩm chuẩn hóa liên sàn, `8.132` bản ghi sạch đủ điều kiện định giá).
   - Cung cấp công tắc 2 chế độ xem ngay đầu tab: chế độ mặc định **Tổng hợp cốt lõi** trình bày nhanh 4 biểu đồ trọng tâm (đối lập cấu trúc định giá & 3 nghịch lý, trôi giá tồn kho, ma trận trùng lặp Jaccard, bản đồ nhiệt mật độ SKU kèm **bảng vị thế cạnh tranh giá 5 sàn**); chế độ **Khám phá đầy đủ 15 biểu đồ EDA** cho phép lọc theo 4 nhóm câu hỏi nghiên cứu cùng toàn bộ bảng CSV gốc. Mỗi biểu đồ đi kèm khung diễn giải 3 bước: **Câu hỏi nghiệp vụ → Phát hiện định lượng → Ý nghĩa kinh doanh & Quyết định phân tích**.

2. **Tab 2 — `Cơ hội kinh doanh`**
   - Tìm cơ hội bổ sung danh mục và dòng máy/cấu hình phù hợp; bảng chỉ dùng giá ghi nhận tại nguồn. Bản đồ, đồ thị quan hệ và thông tin nơi bán hỗ trợ đối chiếu. Nhãn hiển thị tiếng Việt; thông tin nguồn nằm trong phần mở thêm. Luồng sử dụng chi tiết ở phần dưới.

3. **Tab 3 — `Tiếng nói khách hàng`**
   - **Phân tích đánh giá tiếng Việt**: Đối sánh mô hình phân loại cảm xúc **PhoBERT** (`Macro F1 = 0,6491`, `Accuracy = 92,23%`) với Baseline ML, bảng **5 chủ đề tiềm ẩn LDA** (đã làm sạch stop-word hội thoại tiếng Việt), ma trận **5 khía cạnh kỹ thuật ABSA** (chỉ rõ điểm nghẽn số 1 là *Hiệu năng & Tản nhiệt* với `21,70%` phàn nàn tiêu cực), và hiện tượng *lạm phát 5 sao* (`84,79%` đánh giá 5★).

4. **Tab 4 — `Thẩm định giá hợp lý`** *(Trọng tâm ứng dụng B2C & B2B)*
   - **Chế độ 1 (Mặc định — B2C & B2B): Thẩm định SKU đang niêm yết thực tế trên 5 sàn**
     - Người dùng lọc theo Ngành hàng, Thương hiệu và Dòng máy để chọn trực tiếp một trong `8.132` SKU đang bán thực tế trên 5 sàn.
     - Hệ thống đối chiếu **Giá niêm yết thực tế** với **Giá hợp lý theo cấu hình (Hedonic Fair Value)** từ các mô hình (`LightGBM`, `Random Forest`, `Ridge`), tính độ lệch VNĐ & `%` so với ngưỡng `±MdAPE`, kết luận *Giá hời / Hợp lý / Cao hơn mặt bằng cấu hình*, giải thích nhân tố đóng góp giá bằng **SHAP VNĐ**, hiển thị hồ sơ kiểm toán `anomaly_type` & `recommended_action`, tóm tắt đánh giá khách hàng và bảng 5 SKU tương đương trên các sàn.
   - **Chế độ 2 (B2B Category Manager): Mô phỏng định giá SKU mới (Ràng buộc phần cứng tương thích)**
     - Hỗ trợ bộ phận thu mua / quản trị ngành hàng ước lượng giá hợp lý cho cấu hình dự kiến nhập mới.
     - Hàm `build_compatibility_options()` tự động lọc phân tầng **Thương hiệu → Dòng máy → CPU tương thích → GPU / RAM / Bộ nhớ / Màn hình / Chuẩn mạng tương thích**, chặn hoàn toàn các tổ hợp phi vật lý (như chọn hãng `Apple` với chip `Snapdragon` hay card rời `RTX`). Tùy chọn mở rộng RAM/ROM ngoài cấu hình đã thấy luôn đi kèm cảnh báo ngoại suy ngoài phân phối dữ liệu huấn luyện.

5. **Tab 5 — `Kiểm toán bất thường`**
   - Bảng đối chiếu 3 phương pháp phát hiện bất thường (`Rule-based`: `494`, `Log-price IQR`: `156`, `Isolation Forest`: `172`, hợp nhất `715` bản ghi = `6,93%`).
   - Phân rã thành 4 bản chất nghiệp vụ (`low_price_or_category_noise`: `401`, `spec_price_mismatch_review`: `156`, `hardware_spec_error`: `93`, `rare_valid_flagship`: `65`) với khuyến nghị xử lý riêng (`recommended_action`), biểu đồ phân bố `log(giá)` theo `RAM`, và bộ lọc tra cứu chi tiết toàn bộ `10.316` bản ghi.

6. **Tab 6 — `Đánh giá mô hình & XAI`**
   - **Benchmark 3 chiều & Ablation (S1–S5)**: Độ chính xác (`MAE`, `RMSE`, `MdAPE`, `R²`), tốc độ suy luận, dung lượng mô hình, độ bền vững khi khuyết 20% RAM/ROM ([Bảng 10.1](outputs/tables/table_10_1_model_benchmark_3d.csv)), chuỗi thực nghiệm đóng góp dữ liệu liên phân hệ `S1 → S2A → S3 → S4` và phân tích độ nhạy lọc cờ bất thường `S5a/S5b` ([Bảng 10.2](outputs/tables/table_10_2_ablation_and_tv7_sensitivity.csv)).
   - **Phân tích sai số đa chiều**: Đồ thị phần dư, lát cắt sai số theo khoảng giá, hãng, sàn bán, tồn kho, độ phủ liên sàn và kiểm toán 20 ca lệch lớn nhất ([Bảng 10.7](outputs/tables/table_10_7_top20_worst_predictions_audit.csv)).
   - **Giải thích mô hình toàn cục & Kiểm định đơn điệu**: Biểu đồ TreeSHAP tổng quan cho Laptop & Smartphone, 3 ca giải thích waterfall điển hình và phép thử tính đơn điệu khi nâng bậc thang RAM/Bộ nhớ.

---

## 3. Cấu trúc mã nguồn phân hệ `src/evaluation_demo/`

| Tệp | Chức năng |
|---|---|
| `app.py` | Ứng dụng Streamlit 6 tab tích hợp toàn diện 8 phân hệ, giữ nút chuyển đổi Sáng / Tối |
| `market_tab.py` | Giao diện cơ hội kinh doanh, bảng cấu hình/giá ghi nhận tại nguồn và xuất CSV |
| `market_decision_data.py` | Đọc snapshot có fingerprint, cache phân tích cơ hội và tỷ trọng dòng máy trên toàn catalog |
| `market_charts.py` | Bản đồ cơ hội, heatmap danh mục và scatter giá–hiệu năng CPU cùng metric |
| `market_graph_data.py` | Đối chiếu bằng chứng đồ thị và tạo mẫu hiển thị nhất quán |
| `market_graph_view.py` | Renderer đồ thị lazy trong fragment; bộ lọc đầu tab truyền ngữ cảnh mới |
| `market_graph_embed.py` | Nhúng tài nguyên PyVis cục bộ, không phụ thuộc CDN bên ngoài |
| `market_labels.py`, `streamlit_compat.py` | Nhãn tiếng Việt và tham số độ rộng theo API Streamlit đang cài |
| `market_opportunity_data.py` | Loader schema cơ hội, adapter cấu hình quan sát sang mô hình định giá và xuất CSV an toàn |
| `market_data.py` | Tầng nạp dữ liệu an toàn, gói tổng hợp 4 biểu đồ cốt lõi + bảng vị thế giá 5 sàn (`get_slide_overview_items`, `load_retailer_price_position_summary`) và từ điển diễn giải nghiệp vụ 3 bước cho 15 biểu đồ EDA, Đồ thị, NLP và Kiểm toán |
| `demo_data.py` | Tầng phục vụ mô hình định giá, làm giàu catalog 8.132 dòng, kiểm toán `audit_listing_fair_value()`, mô phỏng có tra cứu benchmark `build_simulation_frame()`, cảnh báo ngoại suy có điều kiện `check_hardware_ood()`, đối sánh cùng phân khúc `similar_listings()` và giải thích SHAP VNĐ gộp nhóm |
| `model_loader.py` | Nạp an toàn 6 pipeline `.pkl` và chuẩn hóa bí danh nhãn đầu vào (`canonicalize_input`) |
| `prepare_test_data.py` | Tái tạo phép chia `GroupShuffleSplit` theo `source_parent_id` đồng bộ `listing_id_crosswalk.csv` |
| `evaluate_models.py` | Tính toán Bảng 10.1 và các bảng phân tích sai số lát cắt 10.3–10.7 |
| `ablation_sensitivity.py` | Chuỗi thực nghiệm có kiểm soát `S1–S5` đánh giá giá trị gia tăng liên phân hệ |
| `explainability.py` | Trích xuất TreeSHAP toàn cục, quy đổi đóng góp sang VNĐ và kiểm định tính đơn điệu |
| `plot_figures.py` | Vẽ trọn bộ 7 biểu đồ đánh giá & XAI 300 DPI (`fig_10_1`–`fig_10_7`) thuần Python (đa nền tảng) |

---

## 4. Kiểm thử tự động & Tái lập hiện vật

Chạy bộ kiểm thử hồi quy và giao diện từ thư mục gốc của dự án:

```bash
python -m pytest tests/test_tv8_evaluation_demo.py -q
```

Nếu cần tái tạo lại các bảng thống kê và biểu đồ đánh giá trong `src/evaluation_demo/outputs/`:

```bash
python src/evaluation_demo/evaluate_models.py
python src/evaluation_demo/ablation_sensitivity.py --stage all
python src/evaluation_demo/explainability.py
python src/evaluation_demo/plot_figures.py --group all
```

Xem chi tiết luận giải số liệu tại [Báo cáo Phần 10](../../docs/evaluation_demo/report_part10_evaluation_demo.md) và báo cáo tổng hợp toàn dự án tại [BAO_CAO_KHOA_HOC_DU_LIEU_IT4930_NHOM12.md](../../docs/reports/BAO_CAO_KHOA_HOC_DU_LIEU_IT4930_NHOM12.md).

## Cơ hội kinh doanh

1. Chọn nhà bán lẻ (mặc định Viettel), ngành hàng, khoảng giá, loại cơ hội và số dòng máy đề xuất. Các bộ lọc hiển thị tiếng Việt; giá đến bằng 0 nghĩa là không giới hạn.
2. Xem **Phân khúc được quan tâm**, **Cơ hội bổ sung**, **Phân khúc đang xem**, **Lượt đề xuất**. Bảng cơ hội giữ thứ tự ưu tiên, loại cơ hội, mức quan tâm /100 và số mẫu đề xuất. Không hiện mức độ thiếu hụt (Gap Severity), công thức điểm hoặc so sánh trung vị độ phủ.
3. Bảng sản phẩm chỉ giữ hạng, tên, **giá tại nguồn**, nơi bán, CPU/GPU nếu áp dụng, RAM/bộ nhớ, **mức phù hợp /100** và dòng máy mới/cấu hình bổ sung. Tab này không gọi mô hình định giá khi mở hoặc đổi bộ lọc; API định giá dùng ở các tab khác vẫn giữ nguyên.
4. Bản đồ cơ hội dùng X = số dòng máy, Y = mức quan tâm /100, kích thước = số nhà bán lẻ. Màu cam là cơ hội bổ sung; viền đậm là phân khúc đang chọn. Không còn trục tỷ lệ độ phủ hoặc biểu đồ trung vị đối thủ. Thiếu mức quan tâm được giữ riêng, không gán bằng 0. Phần chi tiết còn so sánh danh mục theo từng nhà bán lẻ và giá–hiệu năng CPU trên cùng thang đo.
5. Trong mục 05, bật **Hiển thị đồ thị**. Bốn chế độ: **Cơ hội ưu tiên**, **Tổng quan thị trường**, **Phân khúc được quan tâm**, **Khoảng trống danh mục**. Mặc định tập trung vào phân khúc đang chọn; chưa có cơ hội hợp lệ thì dùng Tổng quan cùng lựa chọn và ghi lý do. Đường liền ghi nhận nơi bán; đường đứt có mũi tên là đề xuất bổ sung. Panel chỉ hiện sản phẩm, cấu hình, giá tại nguồn, nơi bán, mức phù hợp và thông tin phân khúc ngắn. Mã bản ghi/nguồn dữ liệu được đặt trong mục mở thêm.
6. Giữ nguyên mẫu focus30/exploration75/overview100 (trần180), lazy loading, kiểm tra nguồn và state. Gap và mọi điểm V2 được xác định trước sampling; chỉ thay cách trình bày. Các thống kê nhà bán lẻ và mức trùng lặp sản phẩm nằm sau đồ thị. Không có grouping/minimap/export ảnh/layout nâng cao trong phạm vi mặc định.

**Đếm đề xuất:** một sản phẩm có thể được đề xuất ở nhiều phân khúc. Thứ tự ưu tiên, số dòng máy và các điểm vẫn lấy từ V2; đổi ngôn ngữ/ẩn cột không tính lại điểm.

**CSV và tương thích:** giữ nguyên schema xuất cũ và dữ liệu sản phẩm/nguồn/điểm/IDs. Vì màn hình không còn định giá, các trường giá model để trống với `pricing_status=not_estimated`; không tái sử dụng kết quả giá cũ. Hàm định giá/xuất CSV cũ vẫn dùng được cho bên gọi khác.

**Dữ liệu cần có:** `data/market_graph/{canonical_products_segmented.csv,canonical_listings.jsonl,laptop_benchmarks.jsonl,smartphone_benchmarks.jsonl}` và `data/processed/{products_cleaned.jsonl,products_processed.jsonl,listing_id_crosswalk.csv}`. Graph cần thêm `bipartite_market_graph_{laptop,smartphone}.gexf`; đối chiếu membership, quan hệ, số listing và giá với canonical listing trước khi vẽ. Nguồn không khớp thì báo lỗi, không bỏ qua provenance. Điểm CPU/GPU chỉ dùng khi khớp phần cứng quan sát, lineage/review thiếu được giữ riêng. Input/config được fingerprint để cache và truy vết. Riêng tab Cơ hội kinh doanh không cần nạp mô hình định giá; các tab thẩm định và đánh giá vẫn dùng bộ mô hình hiện có.

`market_decision_data.py` gọi `evidence_profiles()`/`analyze_markets()` V2 trong bộ nhớ, không chạy exporter hoặc ghi lại artifact khi widget rerun. `market_opportunity_data.py::load_market_bundle()` vẫn kiểm tra schema 1 cho các bên legacy, còn adapter định giá/CSV được tái dùng. CLI vẫn xuất schema 2 vào `reports/opportunity_analysis/` hoặc thư mục riêng; không đọc CSV schema 1 ở `reports/` như V2. Xem [pipeline §8](../../docs/market_graph/market_graph_pipeline.md).

Mức quan tâm dựa trên đánh giá đã thu thập, không phải số lượng bán ra. Mức phù hợp đánh giá cấu hình, không dự báo bán hàng. Không có đủ dữ liệu thì không ép đủ số sản phẩm đề xuất.

Kiểm thử:

```bash
python -m pytest tests/test_market_decision_data.py tests/test_market_opportunity_charts.py tests/test_market_graph_opportunities.py tests/test_tv8_market_demo.py tests/test_tv8_evaluation_demo.py -q
python -m pytest tests/test_market_graph_view.py tests/test_market_graph_embed.py tests/test_market_graph.py -q
```

[Kiểm chứng giao diện ngôn ngữ tự nhiên](../../docs/evaluation_demo/plain_language_validation.md). Các báo cáo nghiệm thu trước đó được lưu giữ làm đối chứng kỹ thuật.

### Kiểm thử browser, responsive và PyVis

Bộ kiểm thử tùy chọn dùng Chrome có sẵn và Playwright cài riêng, không thêm dependency runtime của app:

```bash
npm install --prefix /tmp/market-browser-tests --no-audit --no-fund playwright@1.65.1
# Terminal 1: giữ server localhost chạy trong lúc test.
.venv/bin/python -m streamlit run src/evaluation_demo/app.py --server.address 127.0.0.1 --server.port 8501 --browser.gatherUsageStats false
# Terminal 2:
NODE_PATH=/tmp/market-browser-tests/node_modules node tests/browser_market_opportunities.cjs
NODE_PATH=/tmp/market-browser-tests/node_modules node tests/browser_related_tabs.cjs
MARKET_TEST_URL=http://127.0.0.1:8501 NODE_PATH=/tmp/market-browser-tests/node_modules node tests/browser_graph_visualization.cjs
```

Có thể đặt `MARKET_TEST_URL` và `MARKET_BROWSER_OUTPUT` để đổi địa chỉ hoặc thư mục kết quả. Test kiểm tra 320/390/768/1024/1440 px, tooltip, bộ lọc, tải CSV, bàn phím và PyVis của cả hai ngành hàng; chặn CDN công khai để xác nhận graph tự có đủ asset. Ảnh chụp, CSV và báo cáo JSON nằm tại [browser_validation](../../docs/evaluation_demo/browser_validation/).

Graph nhúng dùng asset có phiên bản đi kèm PyVis qua `market_graph_embed.py`, không sửa report HTML gốc hoặc tải script tương đối từ server Streamlit. Streamlit mới dùng `st.iframe` có tên truy cập cho screen reader; phiên bản cũ giữ fallback `components.html`. Miền trục và miền màu biểu đồ được xác định hữu hạn, vẫn giữ nguyên tỷ trọng bằng 0 thật.

Browser gate Graph R2 ghi mặc định vào `/tmp/graph-r2-browser`, không ghi đè ảnh cũ. Xem [kết quả và gate còn mở](../../docs/evaluation_demo/graph_visualization_validation.md), gồm giới hạn thời gian rerun toàn app và walkthrough với người mới. Không có grouping/minimap/export ảnh/layout nâng cao trong phạm vi mặc định.

### Kiểm chứng bản sửa trước PR

Renderer Graph hiện dùng `st.fragment` (có trong Streamlit 1.45): đổi mode/focus/cap hoặc tắt/bật chỉ chạy lại vùng Graph. Đổi bộ lọc đầu tab vẫn chạy app và truyền snapshot/context mới; không thay logic các tab khác. Tham số độ rộng cho bảng và biểu đồ được chọn riêng theo API, không giả định chúng thay đổi cùng phiên bản.

Benchmark chạy tuần tự, tách khỏi pytest/browser khác:

```bash
# Terminal 1: wrapper kiểm thử quanh đúng app sáu tab; không dùng để triển khai.
.venv/bin/python -m streamlit run tests/graph_benchmark_app.py --server.address 127.0.0.1 --server.port 8533 --browser.gatherUsageStats false
# Terminal 2: cần Playwright/Chrome như phần browser ở trên.
MARKET_TEST_URL=http://127.0.0.1:8533 MARKET_BROWSER_OUTPUT=/tmp/graph-performance \
  NODE_PATH=/tmp/market-browser-tests/node_modules EXPECT_GRAPH_FRAGMENT=1 \
  node tests/browser_graph_performance.cjs
```

Mặc định mỗi cap30/75/100/180 có 3 cold/10 warm. Cold ở đây là cache evidence/payload/template Graph đã xóa, V2/app đã nạp; không phải khởi động toàn ứng dụng. Report gồm thời gian server–transport–layout, số rerun parent và handler search/click. Đặt `MARKET_BENCH_PROBE=1` để chỉ kiểm tra nhanh, không dùng probe thay bộ mẫu nghiệm thu. Đối chứng bộ lọc graph-off dùng `GRAPH_BENCH_DISABLE_FRAGMENT=1` khi mở wrapper và `MARKET_BENCH_FILTER_ONLY=1` ở runner; các cờ này chỉ có trong test harness.

Kết quả lượt sửa, giới hạn và nội dung PR: [kiểm chứng trước PR](../../docs/evaluation_demo/pr_readiness_validation.md). [Phiếu walkthrough](../../docs/evaluation_demo/walkthrough_validation.md) chờ ba người thật; không tự đánh dấu đạt bằng test code.

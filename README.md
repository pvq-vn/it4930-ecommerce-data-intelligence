# IT4930 — Hệ thống Phân tích Dữ liệu Thị trường & Thẩm định Giá Hợp lý Sản phẩm Công nghệ Đa sàn
*(E-Commerce Tech Market Intelligence & Fair-Value Analytics Platform)*

> **Học phần**: IT4930 — Nhập môn Khoa học Dữ liệu (Đại học Bách Khoa Hà Nội)  
> **Mã lớp**: `172911` · **Giảng viên hướng dẫn**: Nguyễn Văn Sơn  
> **Nhóm thực hiện**: Nhóm 12 (8 thành viên)

---

## 1. Định vị Dự án Khoa học Dữ liệu (Data Science vs. Pure Machine Learning)

Thị trường bán lẻ thiết bị công nghệ tại Việt Nam (**Laptop** và **Smartphone**) có mức độ phân mảnh rất cao giữa các chuỗi lớn (**CellphoneS, Thế Giới Di Động, FPT Shop, Hoàng Hà Mobile, Viettel Store**): cùng một dòng sản phẩm nhưng tồn tại hàng chục biến thể cấu hình, mức giảm giá hiển thị so với giá gốc gạch ngang (MSRP của hãng) chênh lệch lớn giữa các sàn, hàng ngừng kinh doanh lưu giá cũ (*price drift*), thông số kỹ thuật khuyết thiếu không đồng nhất và hiện tượng *lạm phát đánh giá 5 sao* (`80,08%`, với `91,65%` nhóm 4–5★, TB `4,64/5,0`).

Khác với một đồ án Học máy thuần túy (chỉ tập trung huấn luyện hàm dự đoán giá từ thông số nhập tay), dự án này triển khai **trọn vẹn chu trình Khoa học Dữ liệu (Data Science Lifecycle)** nhằm giải quyết **5 câu hỏi nghiệp vụ cốt lõi** cho cả **Người tiêu dùng / Đơn vị thu mua (B2C)** và **Quản trị ngành hàng bán lẻ (B2B)**:

1. **Quy luật cấu thành giá & Vệ sinh dữ liệu (Thu thập, Chuẩn hóa & EDA)**: Cấu trúc thị phần, mức chiết khấu so với giá niêm yết gốc của hãng (MSRP) trên 5 sàn phân hóa ra sao? Thông số nào thực sự chi phối giá bán và thông số nào là "con số quảng cáo bão hòa" (*Pin 5.000 mAh, Camera 108 MP, Màn hình 15,6 inch*)?
2. **Cấu trúc cạnh tranh & Khoảng trống danh mục liên sàn (Đồ thị Thị trường)**: Khi đối sánh thực thể sản phẩm chuẩn hóa liên sàn (`4.414` sản phẩm chuẩn), sàn nào dẫn đầu về độ phủ và giá rẻ? Đâu là **94 khoảng trống thị trường** (*72 điểm mù danh mục* và *22 phân khúc cầu cao nhưng ít sàn bán*)?
3. **Tiếng nói thực chất của khách hàng sau mua (Khai phá Đánh giá NLP)**: Sau lớp vỏ bọc `80,08%` đánh giá 5 sao (`91,65%` nhóm 4–5 sao, chịu thiên lệch nền tảng khi TGDĐ gánh `95,1%` lượng review tiêu cực 1–2 sao), khách hàng Việt Nam thực sự hài lòng và phàn nàn về khía cạnh kỹ thuật nào (*tản nhiệt, pin, màn hình, camera hay dịch vụ giao nhận*)?
4. **Kiểm toán chất lượng danh mục & Dị biệt giá (Kiểm toán Bất thường)**: Làm sao phân biệt tự động giữa **lỗi dữ liệu/sai danh mục** (`401` mẫu giá dưới sàn/phụ kiện, `93` lỗi thông số phần cứng) với **siêu phẩm cấu hình cao hợp lệ** (`65` workstation/flagship) và **nghi vấn lệch giá–cấu hình** (`156` mẫu) mà không xóa nhầm dữ liệu quý?
5. **Thẩm định Giá Hợp lý (Hedonic Fair-Value Audit) & Hỗ trợ Quyết định (Định giá & XAI)**: Với một SKU đang niêm yết sẵn giá trên sàn, mức giá đó đang **hời (undervalued)**, **hợp lý (fair)** hay **đắt hơn mặt bằng cấu hình (overvalued)** bao nhiêu tiền, và linh kiện/yếu tố thương hiệu nào tạo ra khoản chênh lệch đó (giải thích bằng **SHAP quy đổi ra VNĐ**)?

---

## 2. Kiến trúc Quy trình Khoa học Dữ liệu 8 Phân hệ

| STT | Thành viên phụ trách | Vai trò trong vòng đời Khoa học Dữ liệu | Đầu ra định lượng & Hiện vật cốt lõi |
|---|---|---|---|
| **1** | Phạm Văn Quyết (`202416331`) | Phân tích nghiệp vụ & Thu thập dữ liệu đa nguồn bất biến (*Business Framing & Acquisition*) | Thiết kế bài toán KHDL, `10.316` listings (`25` trường raw) & `15.805` reviews (`19` trường raw) từ 5 sàn trong `data/raw/` |
| **2** | Hà Đức Anh (`20235001`) | Quản trị chất lượng dữ liệu & Tích hợp 5 tầng (*Data Governance & Star Schema*) | Pipeline 11 bước `raw → staging → silver_v2 → gold_v2 → processed`, nguyên lý *flag-don't-drop*, `listing_id_crosswalk.csv` |
| **3** | Hoàng Phúc Hưng (`202416216`) | Phân tích khám phá & Kiểm định thống kê (*EDA & Hypothesis Testing*) | `15` biểu đồ 300 DPI, `36+` bảng kiểm định Spearman / Kruskal-Wallis / Mann-Whitney / VIF (`src/eda/outputs/`) |
| **4** | Nguyễn Chính Minh (`202416293`) | Phân tích liên kết đồ thị thị trường & Khoảng trống danh mục (*Market Graph*) | `4.414` sản phẩm chuẩn, ma trận Jaccard, `63` cụm Louvain, `94` khoảng trống thị trường (`72` điểm mù + `22` cầu cao), điểm chuẩn CPU/GPU price-free (`data/market_graph/`) |
| **5** | Nguyễn Trịnh Minh Hiếu (`20235078`) | Khai phá văn bản đánh giá tiếng Việt (*PhoBERT Sentiment, LDA & ABSA*) | `14.869` review hợp lệ, PhoBERT `Macro F1 = 0,6491`, 5 chủ đề LDA, 5 khía cạnh ABSA, 35 đặc trưng cấp `source_parent_id` (`data/tv6/`) |
| **6** | Nguyễn Tùng Dương (`20230024`) | Kiểm toán bất thường đa phương pháp (*Catalog & Price Anomaly Audit*) | Tổ hợp Rule + Log-IQR + Isolation Forest phát hiện `715` bản ghi (`6,93%`), tách 4 `anomaly_type` & `recommended_action` (`src/anomaly_detection/`) |
| **7** | Đào Duy Anh (`20235000`) | Mô hình định giá hưởng lạc không rò rỉ (*Hedonic Fair-Value Modeling*) | 6 pipeline tự đóng gói (`Ridge`, `RF`, `LightGBM`) trên `8.132` mẫu sạch; LightGBM đạt `R² = 0,9125` (Laptop) & `R² = 0,9587` (Smartphone) |
| **8** | Lê Trần Anh (`202416112`) | Thẩm định 3 chiều, Ablation/Sensitivity, XAI SHAP & Nền tảng 6 Tab (*Decision App*) | Chuỗi thực nghiệm `S1–S5`, 7 bảng + 7 hình 300 DPI, giải thích SHAP VNĐ & ứng dụng 6 tab `src/evaluation_demo/app.py` |

---

## 3. Hệ thống Tài liệu Báo cáo & Phân hệ Kỹ thuật (`docs/`)

- 📦 **[Hướng dẫn tải Kho Dữ liệu Dự án (`data/README.md`)](data/README.md)** — Đường dẫn Google Drive và hướng dẫn đặt đúng 7 thư mục dữ liệu trước khi chạy Demo hoặc kiểm thử.
- 📄 **[Báo cáo Khoa học Dữ liệu Tổng hợp nộp Giảng viên (Nhóm 12)](docs/reports/BAO_CAO_KHOA_HOC_DU_LIEU_IT4930_NHOM12.md)** — Báo cáo đầy đủ theo sườn học phần IT4930, tập trung vào bài toán nghiệp vụ, phương pháp thực hiện và tri thức rút ra xuyên suốt quy trình Khoa học Dữ liệu.
- 📊 **Tài liệu kỹ thuật chuyên sâu từng phân hệ (thống nhất trong `docs/`)**:
  - Quản trị & Tích hợp dữ liệu (`docs/data_engineering/`): [Data Contract](docs/data_engineering/data_contract_tv2_v1.md) · [Data Quality Report](docs/data_engineering/data_quality_report_tv2_v1.md) · [Gold Handoff](docs/data_engineering/gold_handoff.md) · [Feature Contracts](docs/data_engineering/feature_contracts_tv3_tv8.md) · [Decision Matrix](docs/data_engineering/data_field_decision_matrix.md) · [Pipeline Execution](docs/data_engineering/pipeline_execution_v1.md)
  - Khám phá dữ liệu & Kiểm định (`docs/EDA/`): [Phần 5 — Báo cáo EDA](docs/EDA/report_section_5_eda.md) · [Handoff EDA → Mô hình định giá](docs/EDA/tv3_to_tv5_handoff.md)
  - Đồ thị Thị trường (`docs/market_graph/`): [Tài liệu Pipeline Đồ thị Thị trường & Khoảng trống](docs/market_graph/market_graph_pipeline.md)
  - Mô hình Định giá Hợp lý (`docs/price_prediction/`): [Tổng quan kiến trúc & Kết quả định giá](docs/price_prediction/summary_tv5.md) · [Báo cáo kỹ thuật Định giá](docs/price_prediction/report_part7_price_prediction.md)
  - Khai phá Đánh giá tiếng Việt (`docs/review_nlp/`): [Phần 8 — Review NLP & Sentiment Analysis](docs/review_nlp/report_part8.md)
  - Kiểm toán Bất thường (`docs/anomaly_detection/`): [Phần 9 — Anomaly Detection](docs/anomaly_detection/report_part9_anomaly_detection.md)
  - Thẩm định, XAI & Ứng dụng (`docs/evaluation_demo/`): [Phần 10 — Đánh giá, Giải thích & Hệ thống Demo](docs/evaluation_demo/report_part10_evaluation_demo.md) · [Hướng dẫn chạy Demo](src/evaluation_demo/README.md)

---

## 4. Tải Dữ liệu, Cài đặt Môi trường & Chạy Ứng dụng Demo 6 Tab

### 4.1. Tải thư mục dữ liệu `data/` từ Google Drive (Bắt buộc)

Do dung lượng lớn, toàn bộ tệp dữ liệu trong `data/` được lưu trữ trên Google Drive và không đẩy trực tiếp lên GitHub (chỉ giữ lại tệp hướng dẫn [`data/README.md`](data/README.md)):

> **Link tải trọn bộ thư mục `data/` (Google Drive):**  
> https://drive.google.com/drive/folders/1oFsNSqrZ0R-as7c-8SG2lmb-VJ_tURV1

1. Tải toàn bộ thư mục `data/` từ liên kết Google Drive trên và giải nén vào đúng đường dẫn `<repo_root>/data/` (gồm 7 thư mục con: `raw/`, `staging/`, `silver_v2/`, `gold_v2/`, `processed/`, `market_graph/`, `tv6/`).
2. Xem chi tiết cấu trúc thư mục và lệnh kiểm tra tệp tại [`data/README.md`](data/README.md).

### 4.2. Cài đặt phụ thuộc (`requirements.txt` & `requirements-nlp.txt`)

```bash
# Cài đặt toàn bộ phụ thuộc cốt lõi cho pipeline, kiểm thử và ứng dụng Streamlit 6 Tab:
python -m pip install -r requirements.txt

# (Tùy chọn) Chỉ cài thêm nếu muốn huấn luyện lại PhoBERT / tách từ tiếng Việt từ đầu:
python -m pip install -r requirements-nlp.txt
```

### 4.3. Khởi chạy Hệ thống Hỗ trợ Quyết định 6 Tab (`Streamlit`)

```bash
python -m streamlit run src/evaluation_demo/app.py --server.address 127.0.0.1
```

Ứng dụng mở tại `http://127.0.0.1:8501`, hỗ trợ đầy đủ **chế độ Sáng / Tối (Light / Dark Mode)** tự đồng bộ theo trình duyệt và chuyển đổi trực tiếp bằng công tắc góc trên bên phải (áp dụng đồng nhất cho toàn bộ giao diện, bảng dữ liệu và biểu đồ Altair), gồm **6 tab nghiệp vụ**:
1. **Tổng quan & Quy luật giá**: KPI thị trường (khảo sát `14/10 – 17/10/2026`), chế độ mặc định hiển thị **4 biểu đồ cốt lõi & bảng vị thế giá 5 sàn** kèm công tắc chuyển nhanh sang đầy đủ **15 biểu đồ EDA 300 DPI** và bảng thống kê gốc theo khung *Câu hỏi nghiệp vụ → Phát hiện định lượng → Ý nghĩa & Hành động*.
2. **Cơ hội kinh doanh**: Chọn nhà bán lẻ, ngành hàng và khoảng giá để xem phân khúc có thể bổ sung vào danh mục, sản phẩm đề xuất với **giá tại nguồn** và mức phù hợp cấu hình. Bản đồ và Graph tương tác giúp đối chiếu cơ hội; thông tin nguồn, Jaccard và phương pháp nằm trong phần mở thêm. Xem [hướng dẫn cơ hội kinh doanh](src/evaluation_demo/README.md#cơ-hội-kinh-doanh).
3. **Tiếng nói khách hàng**: Phân tích PhoBERT / LDA (đã lọc stop-word tiếng Việt) / ABSA.
4. **Thẩm định giá hợp lý**:
   - *Chế độ 1 (Mặc định)*: **Thẩm định SKU thực tế đang niêm yết trên 5 sàn** (mặc định mở sẵn SKU đang kinh doanh thực tế) — so sánh *Giá bán thực tế* với *Giá hợp lý theo cấu hình*, giải thích SHAP VNĐ gộp nhóm hiệu năng CPU/GPU rõ nghĩa, đối chiếu cờ kiểm toán bất thường, cảm xúc review và 5 máy tương đương cùng phân khúc liên sàn.
   - *Chế độ 2 (B2B)*: **Mô phỏng định giá SKU mới trong miền phần cứng tương thích** — khóa chặt tổ hợp linh kiện hợp lệ theo Hãng & Dòng máy, tự động tra cứu điểm chuẩn phần cứng thực tế, kiểm soát vòng đời sản phẩm và cảnh báo ngoại suy có điều kiện (Conditional OOD).
5. **Kiểm toán bất thường**: Phân tích 4 nhóm `anomaly_type`, khuyến nghị xử lý danh mục và tra cứu chi tiết từng bản ghi.
6. **Đánh giá mô hình & XAI**: Benchmark 3 chiều, Ablation `S1–S4`, độ nhạy `S5a/S5b`, phân tích sai số lát cắt, Top-20 ca lệch lớn nhất và kiểm định tính đơn điệu TreeSHAP.

### 4.4. Chạy Bộ Kiểm thử Tự động

```bash
# Chạy toàn bộ kiểm thử tích hợp của dự án bằng pytest:
python -m pytest -q

# Hoặc chạy riêng bộ kiểm thử hồi quy mô hình, dữ liệu & giao diện 6 tab:
python -m pytest tests/test_tv8_evaluation_demo.py -q
```

---

## 5. Hướng dẫn Vận hành Chi tiết Từng Phân hệ Dữ liệu

### 5.1. Phân hệ Thu thập Dữ liệu Đa nguồn (`crawler/`)

Hệ thống crawler thu thập dữ liệu gốc bất biến (*Immutable Raw Data*) cho 2 danh mục **Laptop** và **Smartphone** trên đủ **5/5 sàn** (`tgdd`, `fptshop`, `cellphones`, `viettelstore`, `hoanghamobile`), tích hợp cơ chế điều tiết tần suất `AutoThrottle`, khóa chống chạy đồng thời `RunnerLock` và hợp đồng dữ liệu thô (**Product = 25 trường**, **Review = 19 trường**).

> **Lưu trữ Dữ liệu (Google Drive — Thư mục `data/raw/`):**  
> [Kho Dữ liệu Dự án trên Google Drive](https://drive.google.com/drive/folders/1oFsNSqrZ0R-as7c-8SG2lmb-VJ_tURV1) (xem chi tiết tại [`data/README.md`](data/README.md))

```bash
# Chạy riêng từng nguồn có giới hạn số lượng kiểm thử:
python crawler/run_crawler.py --source cellphones --category laptop --limit 50
python crawler/run_crawler.py --source tgdd --category all --limit 50
python crawler/run_crawler.py --source fptshop --category smartphone --limit 50

# Chạy tuần tự tất cả 5 nguồn đã triển khai:
python crawler/run_crawler.py --source all --category all --limit 50

# Chế độ Full Crawl (--full và --limit loại trừ lẫn nhau):
python crawler/run_crawler.py --source cellphones --category laptop --full
```

### 5.2. Phân hệ Quản trị Chất lượng & Tích hợp Dữ liệu 5 Tầng (`src/preprocessing/`)

Biến đổi dữ liệu thô qua 5 tầng tuần tự `data/raw/ → data/staging/ → data/silver_v2/ → data/gold_v2/ → data/processed/` theo nguyên lý **không xóa dòng, chỉ gắn cờ kiểm toán (*flag-don't-drop*)**, thiết kế mô hình kho dữ liệu hình sao (**Star Schema Gold v2** gồm 5 bảng) và xuất bộ dữ liệu chuẩn hóa:
- `data/processed/products_processed.jsonl` (`10.316` dòng × `32` trường) & `data/processed/listing_id_crosswalk.csv`
- `data/processed/reviews_processed.jsonl` (`15.805` dòng × `14` trường)

> **Lưu trữ Dữ liệu Gold v2 & Processed (Google Drive — Thư mục `data/gold_v2/` & `data/processed/`):**  
> [Kho Dữ liệu Dự án trên Google Drive](https://drive.google.com/drive/folders/1oFsNSqrZ0R-as7c-8SG2lmb-VJ_tURV1) (xem chi tiết tại [`data/README.md`](data/README.md))

```bash
python src/preprocessing/run_tv2_pipeline.py
```

### 5.3. Tái lập Phân tích EDA, Đồ thị, NLP, Kiểm toán & Thẩm định

```bash
# 1. Khám phá dữ liệu (EDA) — Tái lập 36+ bảng thống kê & 15 biểu đồ 300 DPI:
python src/eda/scripts/reproduce_all.py

# 2. Đồ thị Thị trường — Đối sánh sản phẩm chuẩn, đồ thị, Louvain & Structural Holes:
python -m src.market_graph.cli run-all

# 3. Khai phá Đánh giá tiếng Việt (NLP) — Sentiment, LDA & ABSA (Bước 0 -> Bước 5):
python src/review_nlp/run_step0.py
python src/review_nlp/run_step1.py
python src/review_nlp/run_step2.py
python src/review_nlp/run_step3_1.py
python src/review_nlp/run_step4.py
python src/review_nlp/run_step5.py

# 4. Kiểm toán Bất thường — Chạy tổ hợp đa phương pháp & xuất anomaly_flags.csv:
python src/anomaly_detection/detect_price_anomalies.py

# 5. Thẩm định, XAI & Biểu đồ — Benchmark 3 chiều, Ablation S1–S5, SHAP & vẽ 7 hình 300 DPI:
python src/evaluation_demo/evaluate_models.py
python src/evaluation_demo/ablation_sensitivity.py --stage all
python src/evaluation_demo/explainability.py
python src/evaluation_demo/plot_figures.py --group all
```

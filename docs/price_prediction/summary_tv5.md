# Báo cáo Quy trình Xây dựng & So sánh Mô hình Định giá Hợp lý theo Cấu hình (Hedonic Fair-Value Model — Laptop & Smartphone)

> **Vai trò trong Hệ thống Khoa học Dữ liệu IT4930**: Phân hệ Định giá Hợp lý không nhằm mục đích đoán giá thay cho bảng giá có sẵn của nhà bán lẻ, mà đóng vai trò **Công cụ Ước lượng Giá trị Hợp lý Khách quan (Hedonic Fair-Value Benchmark)** dựa trên tổ hợp cấu hình phần cứng, điểm chuẩn hiệu năng, mức độ phổ biến liên sàn và uy tín cảm xúc khách hàng. Đầu ra của Định giá Hợp lý kết hợp với kiểm toán bất thường Kiểm toán Bất thường và giải thích SHAP của Thẩm định & Ứng dụng để phát hiện sản phẩm định giá hời/đắt trên 5 sàn (B2C) và hỗ trợ mô phỏng định giá SKU mới trong miền phần cứng tương thích (B2B).

## 1. Cấu trúc Mã nguồn (`src/price_prediction/`)

Hệ thống được tổ chức theo kiến trúc module hóa, tách biệt rõ cấu hình, biến đổi đặc trưng, chia tập kiểm định, huấn luyện và suy luận:

```text
src/price_prediction/
├── predictor.py                 # API suy luận PricePredictor đóng gói mô hình tối ưu bàn giao cho TV8
├── summary.md                   # Tài liệu tổng hợp kiến trúc codebase & kết quả mô hình
├── report.md                    # Báo cáo chi tiết quá trình làm sạch dữ liệu & tích hợp insight đa thành viên
├── metrics/                     # Lưu kết quả đánh giá định lượng trên tập Test (.json)
│   ├── baseline_scores.json
│   ├── rf_scores.json
│   └── lgbm_scores.json
└── models/
    ├── config.py                # Đường dẫn dữ liệu liên nhóm, danh sách đặc trưng, LEAKAGE_COLS & ANOMALY_FILTER_MODE
    ├── features.py              # Nạp/ghép dữ liệu đa nguồn, lọc nhiễu & Custom Transformer HardwareFeatureEngineer
    ├── utils.py                 # Chia tập theo nhóm (GroupShuffleSplit), lọc độ nhạy tập Train & tính metrics
    ├── training_baseline.py     # Huấn luyện mô hình cơ sở Ridge Regression
    ├── training_rf.py           # Huấn luyện & tối ưu siêu tham số Random Forest (GroupKFold 10-fold)
    ├── training_lgbm.py         # Huấn luyện & tối ưu siêu tham số LightGBM (GroupKFold 10-fold)
    ├── training_catboost.py     # Huấn luyện & tối ưu siêu tham số CatBoost (GroupKFold 10-fold)
    └── results/                 # Lưu các pipeline đã huấn luyện (.pkl) theo từng thuật toán
        ├── ridge/
        ├── random_forest/
        └── lightgbm/
```

---

## 2. Dữ liệu Đầu vào & Các Vấn đề Đã Khắc phục

Hệ thống hợp nhất dữ liệu từ 4 nhánh xử lý của dự án (`data/processed`, `data/market_graph`, `data/tv6`, `src/anomaly_detection/outputs`) và xử lý triệt để các bất thường sau:

1. **Rò rỉ nhãn mục tiêu & thông tin hậu kiểm (`LEAKAGE_COLS`):**
   * Loại bỏ hoàn toàn các biến suy diễn từ giá bán như `discount_rate`, `original_price_vnd`, nhãn phân cụm đồ thị dựa trên giá của Đồ thị Thị trường (`community_id`, `segment_label`, `price_band`, `price_median`, `price_min`, `price_max`) và toàn bộ các cờ/điểm bất thường tính từ giá của Kiểm toán Bất thường (`rule_flag`, `iqr_flag`, `iqr_extreme_flag`, `isolation_forest_flag`, `isolation_score`, `methods_agree`, `combined_flag`, `anomaly_severity`, `anomaly_reasons`).
2. **Nhiễu danh mục & lỗi cấu trúc bản ghi (`_is_corrupted_record`):**
   * Loại bỏ các bản ghi `model_clean == 'unknown'`, bản ghi mâu thuẫn hãng sản xuất giữa `brand` và `product_name` (lỗi DOM mismatch), smartphone màn hình $< 3.5"$ nhưng giá $> 3,000,000\text{ VNĐ}$, và các thiết bị máy tính để bàn Apple (`iMac`, `Mac Studio`, `Mac mini`, `Mac Pro`) bị gán nhầm vào danh mục `laptop`.
3. **Sai lệch thông số vật lý & chuẩn mạng:**
   * Chặn ngưỡng vật lý cho `screen_size_inch` ($[11.0, 19.0]$ inch cho Laptop; $[4.0, 8.5]$ inch cho Smartphone) để loại bỏ các lỗi parse như $300.0$ inch ($300\text{ nits}$), đồng thời trích xuất bổ sung kích thước màn hình và dung lượng ổ cứng (`storage_gb < 64` hoặc `NaN`) từ `product_name`.
   * Chuẩn hóa `network_type_norm` trên Smartphone từ $32$ giá trị phân mảnh (lẫn giá tiền VNĐ và màu sắc) về $4$ nhãn chuẩn (`5g`, `4g`, `2g_3g`, `unknown`) và khôi phục chuẩn mạng từ tên/thông số máy.
4. **Chuẩn hóa chữ hoa/thường & tập nhãn phân loại:**
   * Chuẩn hóa toàn bộ biến phân loại về chữ thường (`.str.lower().str.strip()`) ngay trong `_prepare_stateless()` và cố định `pd.CategoricalDtype` (`cat_dtype_`) trong `fit()` để ánh xạ mọi nhãn lạ lúc suy luận về `'unknown'`, khắc phục hoàn toàn sai lệch dự đoán khi đầu vào viết hoa/thường không đồng nhất.

---

## 3. Quy trình Xử lý & Thiết kế Đặc trưng (Zero-Leakage Pipeline)

### Bước 1: Hợp nhất Dữ liệu & Trích xuất Độc lập (`load_and_split_data` trong `features.py`)

* **Gộp thông số cốt lõi:** Kết nối `products_cleaned.jsonl` và `products_processed.jsonl` theo `listing_record_id` (sử dụng bảng ánh xạ `listing_id_crosswalk.csv` khi hai snapshot khác phiên bản mã băm `listing_record_id`, đảm bảo khớp đủ 8.374/8.374 dòng và giữ đúng nhóm `source_parent_id` không rò rỉ) để lấy `source_parent_id`, `battery_wh`, `battery_mah`, `charger_watt`, `camera_mp`, `display_type_norm`, `network_type_norm` và tạo cờ trạng thái tồn kho `is_out_of_stock` (`availability_status == 'out_of_stock'`).
* **Lọc ngưỡng giá tối thiểu:** Giữ lại **Laptop** $\ge 3,000,000\text{ VNĐ}$ và **Smartphone** $\ge 1,000,000\text{ VNĐ}$.
* **Ghép đặc trưng bổ trợ đa thành viên (`_merge_auxiliary_features`):**
  * **Từ Đồ thị Thị trường (`laptop_benchmarks.csv`, `smartphone_benchmarks.csv`):** Ghép điểm chuẩn hiệu năng phần cứng (`cpu_perf_rating`, `gpu_perf_rating` cho Laptop; `cpu_benchmark_score`, `cpu_geekbench_5_multi`, `cpu_passmark` cho Smartphone) theo `listing_record_id`, và tính mật độ nhà bán lẻ trên cùng cấu hình phần cứng thuần túy `hw_seller_count` (hoàn toàn không dùng giá).
  * **Từ Khai phá Đánh giá (NLP) (`tv5_review_features.csv`):** Ghép các đặc trưng cảm xúc đánh giá khách hàng (`has_review_data`, `review_count_usable`, `avg_sentiment_score`, `sentiment_positive_ratio`, `sentiment_net_score`) theo `source_parent_id`.
* **Kiểm định độ nhạy bất thường:** Ghép tạm `anomaly_severity` từ `anomaly_flags.csv` để hỗ trợ lọc độ nhạy trên tập Train qua biến môi trường `ANOMALY_FILTER_MODE` (`none` | `extreme_only` | `drop_combined`) trong `utils.py`, sau đó xóa bỏ cột này trước khi huấn luyện và kiểm thử.

### Bước 2: Biến đổi Đặc trưng Tích hợp Pipeline (`HardwareFeatureEngineer`)

Đặt ở bước đầu tiên của `sklearn.pipeline.Pipeline` để đảm bảo mọi thống kê ước lượng chỉ học trên tập huấn luyện của từng fold:

* **Không gian đặc trưng đầu ra:**
  * **Laptop ($26$ đặc trưng — $21$ số + $5$ phân loại):**
    * *Biến số (`LAPTOP_NUM_FEATURES`):* `ram_gb`, `storage_gb`, `screen_size_inch`, `battery_wh`, `charger_watt`, `ram_x_storage`, `is_dedicated_gpu`, `cpu_tier_score`, `is_ram_missing`, `is_battery_missing`, `is_charger_missing`, `is_out_of_stock`, `cpu_perf_rating`, `gpu_perf_rating`, `hw_seller_count`, `has_review_data`, `review_count_usable`, `avg_sentiment_score`, `sentiment_positive_ratio`, `sentiment_net_score`, `brand_sentiment_prior`.
    * *Biến phân loại (`LAPTOP_CAT_FEATURES`):* `brand`, `model_clean`, `seller_name`, `cpu_model`, `gpu_model`.
  * **Smartphone ($26$ đặc trưng — $20$ số + $6$ phân loại):**
    * *Biến số (`SMARTPHONE_NUM_FEATURES`):* `ram_gb`, `storage_gb`, `screen_size_inch`, `battery_mah`, `camera_mp`, `is_rom_high`, `is_oled`, `is_ram_missing`, `is_battery_missing`, `is_out_of_stock`, `cpu_benchmark_score`, `cpu_geekbench_5_multi`, `cpu_passmark`, `hw_seller_count`, `has_review_data`, `review_count_usable`, `avg_sentiment_score`, `sentiment_positive_ratio`, `sentiment_net_score`, `brand_sentiment_prior`.
    * *Biến phân loại (`SMARTPHONE_CAT_FEATURES`):* `brand`, `model_clean`, `seller_name`, `display_type_norm`, `network_type_norm`, `cpu_model`.
* **Ước lượng trong `fit()` & Áp dụng trong `transform()`:**
  * Tính trung vị theo từng hãng (`by_brand_medians_`) và trung vị toàn cục (`global_medians_`) cho toàn bộ biến phần cứng, benchmark và review.
  * Tính điểm cảm xúc tiên nghiệm theo thương hiệu (`brand_sentiment_prior`) từ trung bình `avg_sentiment_score` theo `brand` trên tập Train, giúp mô hình có tín hiệu cảm xúc thương hiệu ngay cả với sản phẩm mới chưa có review.
  * Đảm bảo toàn bộ ma trận biến số đầu ra là số thực hữu hạn (`np.isfinite`), không chứa `NaN`/`inf`.

### Bước 3: Chiến lược Chia tập, Biến đổi Mục tiêu & Huấn luyện

* **Group-based Splitting (`utils.py`):** Chia $80\%$ Train / $20\%$ Test bằng `GroupShuffleSplit(random_state=42)` theo `source_parent_id`. Tập Test luôn được giữ nguyên vẹn ở mọi chế độ lọc bất thường.
* **Log-Target Transformation:** Bọc toàn bộ pipeline trong `TransformedTargetRegressor(func=np.log1p, inverse_func=np.expm1)` để ổn định phương sai ở phân khúc cao cấp.
* **Tối ưu siêu tham số:** Sử dụng `RandomizedSearchCV` ($25$ tổ hợp) kết hợp `GroupKFold(n_splits=10)` tối ưu `neg_mean_absolute_error` cho Random Forest (`training_rf.py`), LightGBM (`training_lgbm.py`) và CatBoost (`training_catboost.py`), đối chiếu với `Ridge(alpha=1.0)` (`training_baseline.py`).

---

## 4. So sánh Kết quả Đánh giá Các Mô hình (Sau Tích hợp Đa Thành viên)

### 4.1. Bảng Tổng hợp Chỉ số trên Tập Kiểm thử Độc lập (Test Set)

#### A. Danh mục Laptop (Train: 3.227 / Test: 819)

| Mô hình | MAE (VNĐ) | RMSE (VNĐ) | $R^2$ Score | Đánh giá |
| :--- | :---: | :---: | :---: | :--- |
| **Ridge Regression (Baseline)** | 4,279,435 | 7,035,497 | 0.8828 | Mức cơ sở tuyến tính, $R^2 > 0.88$ nhờ đặc trưng mới |
| **Random Forest** | 3,828,453 | 6,992,113 | 0.8843 | Cải thiện MAE so với Ridge |
| **LightGBM** | **3,488,936** | **6,079,915** | **0.9125** | **Tốt nhất trên cả 3 chỉ số (MAE, RMSE, $R^2$)** |

#### B. Danh mục Smartphone (Train: 3.276 / Test: 810)

| Mô hình | MAE (VNĐ) | RMSE (VNĐ) | $R^2$ Score | Đánh giá |
| :--- | :---: | :---: | :---: | :--- |
| **Ridge Regression (Baseline)** | 2,184,928 | 3,264,949 | 0.9518 | $R^2$ đạt $0.9518$, vượt trội mô hình cơ sở cũ ($0.8013$) |
| **Random Forest** | 2,114,765 | 3,406,507 | 0.9476 | Cải thiện MAE so với Ridge |
| **LightGBM** | **1,864,679** | **3,022,967** | **0.9587** | **Tốt nhất trên cả 3 chỉ số (MAE ~1.86M VNĐ, $R^2 = 0.9587$)** |

### 4.2. Biểu đồ Trực quan So sánh Sai số (Đơn vị: Triệu VNĐ)

```text
[LAPTOP - MAE (Triệu VNĐ)]
Ridge (Baseline) | █████████████████████████████████████████████████░ 4.28M
Random Forest    | ████████████████████████████████████████████░░░░░░ 3.83M
LightGBM (Best)  | ████████████████████████████████████████░░░░░░░░░░ 3.49M (-18.5%)

[LAPTOP - RMSE (Triệu VNĐ)]
Ridge (Baseline) | █████████████████████████████████████████████████░ 7.04M
Random Forest    | █████████████████████████████████████████████████░ 6.99M
LightGBM (Best)  | ██████████████████████████████████████████░░░░░░░░ 6.08M (-13.6%)

---------------------------------------------------------------------------

[SMARTPHONE - MAE (Triệu VNĐ)]
Ridge (Baseline) | █████████████████████████████████████████████████░ 2.18M
Random Forest    | ███████████████████████████████████████████████░░░ 2.11M
LightGBM (Best)  | ██████████████████████████████████████████░░░░░░░░ 1.86M (-14.7%)

[SMARTPHONE - RMSE (Triệu VNĐ)]
Ridge (Baseline) | ███████████████████████████████████████████████░░░ 3.26M
Random Forest    | █████████████████████████████████████████████████░ 3.41M
LightGBM (Best)  | ████████████████████████████████████████████░░░░░░ 3.02M (-7.4%)
```

### 4.3. Quyết định Lựa chọn Mô hình Triển khai

* **Chốt sử dụng `LightGBM` cho cả hai danh mục (`lgbm_laptop.pkl` và `lgbm_smartphone.pkl`):**
  * Trên **Laptop**, `LightGBM` đạt $\text{MAE} = 3,488,936\text{ VNĐ}$, $\text{RMSE} = 6,079,915\text{ VNĐ}$ và $R^2 = 0.9125$, vượt trội cả `Ridge` và `Random Forest`.
  * Trên **Smartphone**, sau khi làm sạch dữ liệu, chuẩn hóa `CategoricalDtype`, đồng bộ `source_parent_id` không rò rỉ và tích hợp điểm chuẩn SoC cùng đặc trưng cảm xúc review, `LightGBM` dẫn đầu ở cả $3$ thước đo với $\text{MAE} = 1,864,679\text{ VNĐ}$, $\text{RMSE} = 3,022,967\text{ VNĐ}$ và $R^2 = 0.9587$.

---

## 5. Đóng gói & Tích hợp Hệ thống Dự đoán (`predictor.py`)

Lớp `PricePredictor` trong `src/price_prediction/predictor.py` được cập nhật cấu hình mặc định `laptop_model='lgbm', smartphone_model='lgbm'` (hỗ trợ chuyển đổi sang `'rf'` nếu cần) để bàn giao cho Thẩm định & Ứng dụng:

* **Tự đóng gói toàn bộ trạng thái (`Self-Contained Artifact`):** File `.pkl` lưu trọn vẹn `TransformedTargetRegressor` cùng `HardwareFeatureEngineer` (bao gồm `by_brand_medians_`, `by_brand_sentiment_prior_` và `cat_dtype_`), không phụ thuộc tệp thống kê rời bên ngoài lúc suy luận.
* **Tương thích đầu vào tối giản & chống lỗi chữ hoa/thường:** Hàm `.predict(product_info: dict)` tự động bổ sung các cột khuyết (như `is_out_of_stock`, thông số benchmark/review của sản phẩm mới, pin, sạc), chuẩn hóa chữ thường và ánh xạ nhãn lạ về `'unknown'` mà không phát sinh `KeyError`.
* **Kiểm soát đầu vào/đầu ra:** Kiểm tra chặt chẽ trường `category` (`'laptop'` hoặc `'smartphone'`, ném `ValueError` nếu sai) và làm tròn giá dự đoán đến hàng nghìn đồng (`round(pred_price, -3)`).

# Kho Dữ liệu Dự án IT4930 — Nhóm 12

Toàn bộ bộ dữ liệu thực địa, dữ liệu chuẩn hóa 5 tầng, tệp đồ thị thị trường và sản phẩm đầu ra NLP có dung lượng lớn nên được lưu trữ tập trung trên **Google Drive** (được loại trừ khỏi GitHub qua `.gitignore`, chỉ giữ tệp hướng dẫn này trong thư mục `data/`).

> **Đường dẫn tải toàn bộ thư mục `data/` (Google Drive):**  
> https://drive.google.com/drive/folders/1oFsNSqrZ0R-as7c-8SG2lmb-VJ_tURV1

---

## 1. Hướng dẫn tải về và đặt đúng vị trí

1. Truy cập liên kết Google Drive ở trên và nhấn **Tải xuống (Download all)** để tải trọn bộ thư mục `data/`.
2. Giải nén tệp `.zip` vừa tải về và sao chép toàn bộ **7 thư mục con** vào đúng thư mục `data/` tại gốc kho mã nguồn (`<repo_root>/data/`).
3. Kiểm tra tránh trường hợp giải nén lồng trùng thành `data/data/...`. Cấu trúc thư mục chuẩn sau khi giải nén phải như sau:

```text
data/
├── README.md                  # Tệp hướng dẫn này (được lưu trên GitHub)
├── raw/                       # Dữ liệu thô bất biến từ 5 sàn (10.316 listings & 15.805 reviews)
├── staging/                   # Dữ liệu tầng Staging (bước làm sạch sơ cấp)
├── silver_v2/                 # Dữ liệu tầng Silver v2 (chuẩn hóa thông số & gắn cờ chất lượng)
├── gold_v2/                   # Kho dữ liệu lược đồ hình sao Star Schema Gold v2 (5 bảng)
├── processed/                 # Tập dữ liệu chuẩn hóa đầu ra (products_processed.jsonl, reviews_processed.jsonl, crosswalk)
├── market_graph/              # Đồ thị thị trường, phân cụm Louvain, khoảng trống thị trường & bản chụp Notebookcheck
└── tv6/                       # Kết quả khai phá đánh giá tiếng Việt (PhoBERT, LDA, ABSA, 35 đặc trưng cấp SP cha & biểu đồ)
```

---

## 2. Cấu trúc các thư mục dữ liệu chính

| Thư mục con | Phân hệ phụ trách | Nội dung chính |
|---|---|---|
| `data/raw/` | Thu thập dữ liệu (5 sàn) | Tệp `.jsonl` thô bất biến của `cellphones`, `tgdd`, `fptshop`, `hoanghamobile`, `viettelstore` (`10.316` sản phẩm, `15.805` đánh giá, khảo sát `14/10–17/10/2026`). |
| `data/staging/` | Tích hợp dữ liệu 5 tầng | Dữ liệu trung gian sau hợp nhất lược đồ và xử lý mã hóa văn bản. |
| `data/silver_v2/` | Tích hợp dữ liệu 5 tầng | Dữ liệu đã bóc tách thông số phần cứng, chuẩn hóa đơn vị và gắn cờ kiểm toán (*flag-don't-drop*). |
| `data/gold_v2/` | Tích hợp dữ liệu 5 tầng | Mô hình Star Schema 5 bảng (`dim_product`, `dim_retailer`, `fact_listing`, `fact_review`, `dq_audit`). |
| `data/processed/` | Tích hợp dữ liệu 5 tầng | `products_processed.jsonl` (`10.316 × 32`), `reviews_processed.jsonl` (`15.805 × 14`) và `listing_id_crosswalk.csv`. |
| `data/market_graph/` | Đồ thị Thị trường | `4.414` sản phẩm chuẩn (`canonical_listings.jsonl`), đồ thị `.gexf`, phân cụm Louvain (`products_segmented_*.jsonl`), ma trận Jaccard, `94` khoảng trống thị trường và điểm chuẩn Notebookcheck (`benchmarks/`). |
| `data/tv6/` | Khai phá Đánh giá NLP | Dữ liệu đánh giá tiền xử lý, kết quả PhoBERT / LDA / ABSA, `tv5_review_features.csv` và các biểu đồ `data/tv6/figures/*.png` hiển thị trên Thẻ 3. |

---

## 3. Kiểm tra nhanh trước khi chạy Demo hoặc Kiểm thử

Sau khi đặt dữ liệu vào `data/`, chạy lệnh kiểm tra nhanh tại thư mục gốc dự án:

```bash
python -c "
from pathlib import Path
required = [
    'data/processed/products_processed.jsonl',
    'data/processed/reviews_processed.jsonl',
    'data/processed/listing_id_crosswalk.csv',
    'data/market_graph/canonical_listings.jsonl',
    'data/market_graph/products_segmented_laptop.jsonl',
    'data/market_graph/products_segmented_smartphone.jsonl',
    'data/tv6/tv5_review_features.csv',
]
missing = [p for p in required if not Path(p).is_file()]
print('OK - Đủ dữ liệu!' if not missing else f'Thiếu tệp: {missing}')
"
```

Khi thông báo `OK - Đủ dữ liệu!`, bạn có thể khởi chạy ứng dụng Demo 6 thẻ hoặc chạy bộ kiểm thử tự động:

```bash
python -m streamlit run src/evaluation_demo/app.py --server.address 127.0.0.1
python -m pytest -q
```

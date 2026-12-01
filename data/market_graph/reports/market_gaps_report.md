# Báo cáo Phân tích Đồ thị Sản phẩm & Khoảng trống Thị trường (IT4930)

## 1. Thống kê Độc quyền vs Cạnh tranh theo Nhà bán lẻ

### Mảng Laptop

| retailer   |   total_canonical_products |   exclusive_count |   competitive_count |   exclusive_pct |   price_leader_win_rate_pct |   avg_price_premium_pct |   median_price_premium_pct |   price_premium_pairs_used |   price_premium_pairs_excluded |
|:-----------|---------------------------:|------------------:|--------------------:|----------------:|----------------------------:|------------------------:|---------------------------:|---------------------------:|-------------------------------:|
| CellphoneS |                       2350 |              2190 |                 160 |           93.19 |                       69.38 |                    1.8  |                          0 |                        159 |                              1 |
| FPT        |                        298 |               181 |                 117 |           60.74 |                       64.1  |                    2.64 |                          0 |                        117 |                              0 |
| Hoàng Hà   |                         87 |                58 |                  29 |           66.67 |                       75.86 |                    0.55 |                          0 |                         29 |                              0 |
| TGDĐ       |                        397 |               265 |                 132 |           66.75 |                       51.52 |                    2.85 |                          0 |                        132 |                              0 |
| Viettel    |                         21 |                 9 |                  12 |           42.86 |                       66.67 |                    5.2  |                          0 |                         12 |                              0 |

### Mảng Smartphone

| retailer   |   total_canonical_products |   exclusive_count |   competitive_count |   exclusive_pct |   price_leader_win_rate_pct |   avg_price_premium_pct |   median_price_premium_pct |   price_premium_pairs_used |   price_premium_pairs_excluded |
|:-----------|---------------------------:|------------------:|--------------------:|----------------:|----------------------------:|------------------------:|---------------------------:|---------------------------:|-------------------------------:|
| CellphoneS |                       1039 |               905 |                 134 |           87.1  |                       45.52 |                    2.23 |                       0.51 |                        128 |                              6 |
| FPT        |                        167 |                46 |                 121 |           27.54 |                       38.02 |                    4.56 |                       1.56 |                        118 |                              3 |
| Hoàng Hà   |                        146 |                56 |                  90 |           38.36 |                       64.44 |                    2.25 |                       0    |                         90 |                              0 |
| TGDĐ       |                        260 |               177 |                  83 |           68.08 |                       39.76 |                    2.76 |                       1.16 |                         82 |                              1 |
| Viettel    |                        128 |                31 |                  97 |           24.22 |                       55.67 |                    2.37 |                       0    |                         94 |                              3 |

## 2. Ma trận Jaccard Trùng lặp Danh mục

### Mảng Laptop

|            |   CellphoneS |    FPT |   Hoàng Hà |   TGDĐ |   Viettel |
|:-----------|-------------:|-------:|-----------:|-------:|----------:|
| CellphoneS |       100    |   3.4  |       0.83 |   3.74 |      0.21 |
| FPT        |         3.4  | 100    |       4.05 |   9.62 |      0.95 |
| Hoàng Hà   |         0.83 |   4.05 |     100    |   3.42 |      0.93 |
| TGDĐ       |         3.74 |   9.62 |       3.42 | 100    |      1.7  |
| Viettel    |         0.21 |   0.95 |       0.93 |   1.7  |    100    |

### Mảng Smartphone

|            |   CellphoneS |    FPT |   Hoàng Hà |   TGDĐ |   Viettel |
|:-----------|-------------:|-------:|-----------:|-------:|----------:|
| CellphoneS |       100    |   8.26 |       6.76 |   4.34 |      6.97 |
| FPT        |         8.26 | 100    |      23.23 |  19.61 |     27.16 |
| Hoàng Hà   |         6.76 |  23.23 |     100    |  11.85 |     21.78 |
| TGDĐ       |         4.34 |  19.61 |      11.85 | 100    |     15.13 |
| Viettel    |         6.97 |  27.16 |      21.78 |  15.13 |    100    |

## 3. Khoảng trống Thị trường (Structural Holes)

- **Điểm mù theo nhà bán lẻ (Retailer Blind Spots):** 72 phân khúc bỏ ngỏ.
- **Phân khúc nhu cầu cao ít cạnh tranh (Underserved):** 22 phân khúc.

### 3.1 Điểm mù của từng sàn (Retailer Blind Spots)

| retailer   | segment_label                  | category   | price_range_m   | top_brands    |   cpu_perf_median |   gpu_perf_median | perf_recommendation                                                   |
|:-----------|:-------------------------------|:-----------|:----------------|:--------------|------------------:|------------------:|:----------------------------------------------------------------------|
| Viettel    | Laptop 17-146M (ASUS, Lenovo)  | laptop     | 17.49-145.99M   | ASUS, Lenovo  |             45.5  |             29.1  | Cần nhập laptop có CPU quanh mức 45.5 (25.5-63.0), GPU quanh mức 29.1 |
| Viettel    | Laptop 8-17M (Lenovo, ASUS)    | laptop     | 8.29-16.52M     | Lenovo, ASUS  |             35    |              4.4  | Cần nhập laptop có CPU quanh mức 35.0 (27.0-42.6), GPU quanh mức 4.4  |
| Viettel    | Laptop 28-46M (Lenovo, ASUS)   | laptop     | 27.89-46.29M    | Lenovo, ASUS  |             42.8  |              5.6  | Cần nhập laptop có CPU quanh mức 42.8 (31.0-51.3), GPU quanh mức 5.6  |
| Hoàng Hà   | Laptop 14-43M (ASUS, Lenovo)   | laptop     | 14.19-42.99M    | ASUS, Lenovo  |             29.3  |             11.3  | Cần nhập laptop có CPU quanh mức 29.3 (18.4-46.3), GPU quanh mức 11.3 |
| Viettel    | Laptop 14-43M (ASUS, Lenovo)   | laptop     | 14.19-42.99M    | ASUS, Lenovo  |             29.3  |             11.3  | Cần nhập laptop có CPU quanh mức 29.3 (18.4-46.3), GPU quanh mức 11.3 |
| Viettel    | Laptop 15-45M (ASUS, MSI)      | laptop     | 14.99-44.99M    | ASUS, MSI     |             39.7  |             14.4  | Cần nhập laptop có CPU quanh mức 39.7 (31.0-50.5), GPU quanh mức 14.4 |
| Viettel    | Laptop 7-33M (ASUS, HP)        | laptop     | 7.49-32.53M     | ASUS, HP      |             19.6  |              4.3  | Cần nhập laptop có CPU quanh mức 19.6 (14.4-26.5), GPU quanh mức 4.3  |
| Viettel    | Laptop 23-198M (Apple, MSI)    | laptop     | 23.0-198.14M    | Apple, MSI    |             64.1  |            nan    | Cần nhập laptop có CPU quanh mức 64.1 (50.6-74.8)                     |
| Hoàng Hà   | Laptop 46-110M (Apple, Lenovo) | laptop     | 46.49-109.99M   | Apple, Lenovo |             45.75 |             10.95 | Cần nhập laptop có CPU quanh mức 45.8 (36.4-54.9), GPU quanh mức 10.9 |
| Viettel    | Laptop 46-110M (Apple, Lenovo) | laptop     | 46.49-109.99M   | Apple, Lenovo |             45.75 |             10.95 | Cần nhập laptop có CPU quanh mức 45.8 (36.4-54.9), GPU quanh mức 10.9 |
| FPT        | Laptop 6-17M (ASUS, HP)        | laptop     | 5.99-16.9M      | ASUS, HP      |             27.2  |              3    | Cần nhập laptop có CPU quanh mức 27.2 (26.1-30.5), GPU quanh mức 3.0  |
| Hoàng Hà   | Laptop 6-17M (ASUS, HP)        | laptop     | 5.99-16.9M      | ASUS, HP      |             27.2  |              3    | Cần nhập laptop có CPU quanh mức 27.2 (26.1-30.5), GPU quanh mức 3.0  |
| TGDĐ       | Laptop 6-17M (ASUS, HP)        | laptop     | 5.99-16.9M      | ASUS, HP      |             27.2  |              3    | Cần nhập laptop có CPU quanh mức 27.2 (26.1-30.5), GPU quanh mức 3.0  |
| Viettel    | Laptop 6-17M (ASUS, HP)        | laptop     | 5.99-16.9M      | ASUS, HP      |             27.2  |              3    | Cần nhập laptop có CPU quanh mức 27.2 (26.1-30.5), GPU quanh mức 3.0  |
| FPT        | Laptop 15-29M (Dell, ASUS)     | laptop     | 14.99-29.19M    | Dell, ASUS    |             31    |              4.2  | Cần nhập laptop có CPU quanh mức 31.0 (31.0-33.8), GPU quanh mức 4.2  |

### 3.2 Phân khúc thiếu cung toàn thị trường (Underserved High Demand)

| retailer   | segment_label                      | category   | price_range_m   | top_brands      |   cpu_perf_median |   gpu_perf_median | perf_recommendation                                                   |
|:-----------|:-----------------------------------|:-----------|:----------------|:----------------|------------------:|------------------:|:----------------------------------------------------------------------|
| ALL_MARKET | Laptop 28-46M (Lenovo, ASUS)       | laptop     | 27.89-46.29M    | Lenovo, ASUS    |              42.8 |               5.6 | Cần nhập laptop có CPU quanh mức 42.8 (31.0-51.3), GPU quanh mức 5.6  |
| ALL_MARKET | Laptop 14-43M (ASUS, Lenovo)       | laptop     | 14.19-42.99M    | ASUS, Lenovo    |              29.3 |              11.3 | Cần nhập laptop có CPU quanh mức 29.3 (18.4-46.3), GPU quanh mức 11.3 |
| ALL_MARKET | Laptop 15-25M (ASUS, HP)           | laptop     | 15.49-24.99M    | ASUS, HP        |              31   |               4.4 | Cần nhập laptop có CPU quanh mức 31.0 (26.2-36.2), GPU quanh mức 4.4  |
| ALL_MARKET | Laptop 15-45M (ASUS, MSI)          | laptop     | 14.99-44.99M    | ASUS, MSI       |              39.7 |              14.4 | Cần nhập laptop có CPU quanh mức 39.7 (31.0-50.5), GPU quanh mức 14.4 |
| ALL_MARKET | Laptop 25-32M (ASUS, HP)           | laptop     | 24.99-31.99M    | ASUS, HP        |              42.9 |               5.7 | Cần nhập laptop có CPU quanh mức 42.9 (39.7-49.7), GPU quanh mức 5.7  |
| ALL_MARKET | Laptop 15-21M (ASUS, Lenovo)       | laptop     | 14.99-20.99M    | ASUS, Lenovo    |              39.3 |               4.4 | Cần nhập laptop có CPU quanh mức 39.3 (35.7-49.7), GPU quanh mức 4.4  |
| ALL_MARKET | Laptop 7-33M (ASUS, HP)            | laptop     | 7.49-32.53M     | ASUS, HP        |              19.6 |               4.3 | Cần nhập laptop có CPU quanh mức 19.6 (14.4-26.5), GPU quanh mức 4.3  |
| ALL_MARKET | Laptop 19-29M (Lenovo, ASUS)       | laptop     | 19.19-28.99M    | Lenovo, ASUS    |              40.9 |               4.4 | Cần nhập laptop có CPU quanh mức 40.9 (36.2-49.7), GPU quanh mức 4.4  |
| ALL_MARKET | Laptop 23-198M (Apple, MSI)        | laptop     | 23.0-198.14M    | Apple, MSI      |              64.1 |             nan   | Cần nhập laptop có CPU quanh mức 64.1 (50.6-74.8)                     |
| ALL_MARKET | Laptop 19-26M (HP, Lenovo)         | laptop     | 18.99-25.99M    | HP, Lenovo      |              37.2 |               5.6 | Cần nhập laptop có CPU quanh mức 37.2 (31.7-42.1), GPU quanh mức 5.6  |
| ALL_MARKET | Laptop 24-34M (Lenovo, HP)         | laptop     | 23.99-34.49M    | Lenovo, HP      |              36.2 |               5.6 | Cần nhập laptop có CPU quanh mức 36.2 (31.0-40.1), GPU quanh mức 5.6  |
| ALL_MARKET | Smartphone 8-22M (Xiaomi, OPPO)    | smartphone | 8.49-21.99M     | Xiaomi, OPPO    |            3581   |             nan   | Cần nhập smartphone có điểm CPU benchmark quanh mức 3581 (2558-5284)  |
| ALL_MARKET | Smartphone 3-5M (Samsung, Xiaomi)  | smartphone | 2.99-5.39M      | Samsung, Xiaomi |            1781   |             nan   | Cần nhập smartphone có điểm CPU benchmark quanh mức 1781 (1583-2048)  |
| ALL_MARKET | Smartphone 6-12M (Xiaomi, Samsung) | smartphone | 5.5-11.99M      | Xiaomi, Samsung |            2915.5 |             nan   | Cần nhập smartphone có điểm CPU benchmark quanh mức 2916 (2500-4234)  |
| ALL_MARKET | Smartphone 5-7M (Xiaomi, OPPO)     | smartphone | 5.19-6.69M      | Xiaomi, OPPO    |            1750.5 |             nan   | Cần nhập smartphone có điểm CPU benchmark quanh mức 1750 (1524-2155)  |


### 3.3 Khuyến nghị Cấu hình Nhập hàng để Lấp Điểm Mù (Hardware Procurement Targets)

#### Nhà bán lẻ: CellphoneS
- **Smartphone 9-14M (Realme)** (8.79-14.49M): Chưa có dữ liệu benchmark cho phân khúc này
- **Smartphone 4-5M (Motorola)** (3.59-4.69M): Chưa có dữ liệu benchmark cho phân khúc này

#### Nhà bán lẻ: FPT
- **Laptop 6-17M (ASUS, HP)** (5.99-16.9M): Cần nhập laptop có CPU quanh mức 27.2 (26.1-30.5), GPU quanh mức 3.0
- **Laptop 15-29M (Dell, ASUS)** (14.99-29.19M): Cần nhập laptop có CPU quanh mức 31.0 (31.0-33.8), GPU quanh mức 4.2
- **Laptop 6-10M (ASUS, HP)** (6.49-9.99M): Cần nhập laptop có CPU quanh mức 8.3 (8.3-10.5), GPU quanh mức 0.5
- **Laptop 39-62M (Microsoft, HP)** (39.49-61.99M): Cần nhập laptop có CPU quanh mức 22.4 (20.7-22.9)
- **Laptop 14-19M (HP, Dell)** (13.99-19.39M): Cần nhập laptop có CPU quanh mức 36.2 (36.2-38.4), GPU quanh mức 7.9

#### Nhà bán lẻ: Hoàng Hà
- **Laptop 14-43M (ASUS, Lenovo)** (14.19-42.99M): Cần nhập laptop có CPU quanh mức 29.3 (18.4-46.3), GPU quanh mức 11.3
- **Laptop 46-110M (Apple, Lenovo)** (46.49-109.99M): Cần nhập laptop có CPU quanh mức 45.8 (36.4-54.9), GPU quanh mức 10.9
- **Laptop 6-17M (ASUS, HP)** (5.99-16.9M): Cần nhập laptop có CPU quanh mức 27.2 (26.1-30.5), GPU quanh mức 3.0
- **Laptop 15-29M (Dell, ASUS)** (14.99-29.19M): Cần nhập laptop có CPU quanh mức 31.0 (31.0-33.8), GPU quanh mức 4.2
- **Laptop 6-10M (ASUS, HP)** (6.49-9.99M): Cần nhập laptop có CPU quanh mức 8.3 (8.3-10.5), GPU quanh mức 0.5

#### Nhà bán lẻ: TGDĐ
- **Laptop 6-17M (ASUS, HP)** (5.99-16.9M): Cần nhập laptop có CPU quanh mức 27.2 (26.1-30.5), GPU quanh mức 3.0
- **Laptop 15-29M (Dell, ASUS)** (14.99-29.19M): Cần nhập laptop có CPU quanh mức 31.0 (31.0-33.8), GPU quanh mức 4.2
- **Laptop 6-10M (ASUS, HP)** (6.49-9.99M): Cần nhập laptop có CPU quanh mức 8.3 (8.3-10.5), GPU quanh mức 0.5
- **Laptop 39-62M (Microsoft, HP)** (39.49-61.99M): Cần nhập laptop có CPU quanh mức 22.4 (20.7-22.9)
- **Laptop 14-19M (HP, Dell)** (13.99-19.39M): Cần nhập laptop có CPU quanh mức 36.2 (36.2-38.4), GPU quanh mức 7.9

#### Nhà bán lẻ: Viettel
- **Laptop 17-146M (ASUS, Lenovo)** (17.49-145.99M): Cần nhập laptop có CPU quanh mức 45.5 (25.5-63.0), GPU quanh mức 29.1
- **Laptop 8-17M (Lenovo, ASUS)** (8.29-16.52M): Cần nhập laptop có CPU quanh mức 35.0 (27.0-42.6), GPU quanh mức 4.4
- **Laptop 28-46M (Lenovo, ASUS)** (27.89-46.29M): Cần nhập laptop có CPU quanh mức 42.8 (31.0-51.3), GPU quanh mức 5.6
- **Laptop 14-43M (ASUS, Lenovo)** (14.19-42.99M): Cần nhập laptop có CPU quanh mức 29.3 (18.4-46.3), GPU quanh mức 11.3
- **Laptop 15-45M (ASUS, MSI)** (14.99-44.99M): Cần nhập laptop có CPU quanh mức 39.7 (31.0-50.5), GPU quanh mức 14.4


## 4. Phân bố Cộng đồng Louvain theo Nhà bán lẻ

| segment_label                  |   CellphoneS |   FPT |   Hoàng Hà |   TGDĐ |   Viettel |
|:-------------------------------|-------------:|------:|-----------:|-------:|----------:|
| Laptop 14-19M (HP, Dell)       |            9 |     0 |          0 |      0 |         0 |
| Laptop 14-43M (ASUS, Lenovo)   |          208 |     2 |          0 |      3 |         0 |
| Laptop 15-21M (ASUS, Lenovo)   |          145 |    18 |         10 |     19 |         5 |
| Laptop 15-25M (ASUS, HP)       |          177 |    17 |          4 |     15 |         1 |
| Laptop 15-29M (Dell, ASUS)     |           22 |     0 |          0 |      0 |         0 |
| Laptop 15-45M (ASUS, MSI)      |          190 |    13 |          7 |      9 |         0 |
| Laptop 17-146M (ASUS, Lenovo)  |          408 |    69 |          6 |     30 |         0 |
| Laptop 17-19M (ASUS, Acer)     |            5 |     0 |          0 |      0 |         0 |
| Laptop 172-177M (MSI)          |            3 |     0 |          0 |      0 |         0 |
| Laptop 19-26M (HP, Lenovo)     |           85 |    13 |          2 |     30 |         5 |
| Laptop 19-29M (Lenovo, ASUS)   |          113 |    28 |         12 |     33 |         2 |
| Laptop 23-198M (Apple, MSI)    |           78 |    31 |         32 |     19 |         0 |
| Laptop 24-34M (Lenovo, HP)     |           56 |    11 |          2 |     35 |         1 |
| Laptop 25-32M (ASUS, HP)       |          103 |    46 |          4 |     69 |         7 |
| Laptop 28-46M (Lenovo, ASUS)   |          119 |    31 |          1 |     86 |         0 |
| Laptop 38-42M (Dell, ASUS)     |            5 |     0 |          0 |      0 |         0 |
| Laptop 39-62M (Microsoft, HP)  |            9 |     0 |          0 |      0 |         0 |
| Laptop 46-110M (Apple, Lenovo) |           94 |    12 |          0 |     42 |         0 |
| Laptop 6-10M (ASUS, HP)        |           15 |     0 |          0 |      0 |         0 |
| Laptop 6-17M (ASUS, HP)        |           88 |     0 |          0 |      0 |         0 |

## Ứng viên bổ sung danh mục

Đã đối chiếu 94 khoảng trống; có 358 gợi ý dòng máy/cấu hình.
Review là tín hiệu tích lũy trong snapshot, không phải doanh số hoặc xu hướng tăng.
Giá dưới đây là giá listing quan sát; tab Cơ hội kinh doanh hiển thị giá tại nguồn, không tự định giá.

### ALL_MARKET · Laptop 19-26M (HP, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 99; review/sản phẩm: 576.97; ứng viên đủ điều kiện: 140.
- Dell Inspiron 15 3530 · Core i5-1334U · RAM 8 GB / 512 GB · 21,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `9f10d14cf69c8ae60905665db99aaa18a50481e2897a4047eec9f9ab05b672e2`.
- HP 240R G10 · Core 5 120U · RAM 16 GB / 512 GB · 22,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `f2d4f768d7fc006750abb2471f61b0161eb26a0aedfb0b0a75b029638bdc4b83`.
- Dell Dell 15 DC15250 · Core i5-1334U · RAM 16 GB / 512 GB · 22,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `9ec33ff033c35f2ad9227f10635069b3238eb3d09515d6123e175bae76cc8cd3`.
- Dell 15 DC15250 · Core i5-1334U · RAM 16 GB / 512 GB · 22,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `420d6c04aaed16f811bf9ee803e958488605319dd4548ed9f6bbd4bd683738c4`.
- HP HP 15 fd0234TU · Core 5 120U · RAM 8 GB / 512 GB · 22,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `c86c8d29b4a4b1c16ed15798c5916bfd982317944d996198b0412529985196a8`.

### ALL_MARKET · Laptop 23-198M (Apple, MSI)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 51; review/sản phẩm: 483.23; ứng viên đủ điều kiện: 416.
- Apple MacBook Air M5 13 inch · Apple M5 · RAM 16 GB / 1024 GB · 41,090,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `5bd7a47f6ce5174e967dacc3a6cd6bccbe2934080986acdfc22743c0ab654a30`.
- Apple MacBook Air 15 inch M5 · Apple M5 · RAM 16 GB / 512 GB · 39,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `16211c9fae5246998a0941bcc1dc958c7d200f3a632bdb0f1ac0ec21d70cb843`.
- Apple MacBook Pro 14 inch M5 · Apple M5 · RAM 16 GB / 1024 GB · 53,190,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `02e53e370b6bf6dc0c17bd25f2ee8a09a7293f71cdb90d81da758b5d3f05d593`.
- Apple MacBook Pro 14 inch M5 Pro · Apple M5 Pro · RAM 24 GB / 1024 GB · 67,190,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `4869f4c86c54d10c9c8aa6a7a305b0a032554c1504d26c9223b1e6081dc640be`.
- Apple MacBook Pro 16 inch M5 Pro · Apple M5 Pro · RAM 24 GB / 1024 GB · 79,690,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `1e646456fb5b35aa81c587fc39788e0967b6c2bb4148aa0b591feb4f1ce0d617`.

### Viettel · Laptop 23-198M (Apple, MSI)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 51; review/sản phẩm: 483.23; ứng viên đủ điều kiện: 416.
- Apple MacBook Air M5 13 inch · Apple M5 · RAM 16 GB / 1024 GB · 41,090,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5bd7a47f6ce5174e967dacc3a6cd6bccbe2934080986acdfc22743c0ab654a30`.
- Apple MacBook Air 15 inch M5 · Apple M5 · RAM 16 GB / 512 GB · 39,490,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `16211c9fae5246998a0941bcc1dc958c7d200f3a632bdb0f1ac0ec21d70cb843`.
- Apple MacBook Pro 14 inch M5 · Apple M5 · RAM 16 GB / 1024 GB · 53,190,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `02e53e370b6bf6dc0c17bd25f2ee8a09a7293f71cdb90d81da758b5d3f05d593`.
- Apple MacBook Pro 14 inch M5 Pro · Apple M5 Pro · RAM 24 GB / 1024 GB · 67,190,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4869f4c86c54d10c9c8aa6a7a305b0a032554c1504d26c9223b1e6081dc640be`.
- Apple MacBook Pro 16 inch M5 Pro · Apple M5 Pro · RAM 24 GB / 1024 GB · 79,690,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `1e646456fb5b35aa81c587fc39788e0967b6c2bb4148aa0b591feb4f1ce0d617`.

### ALL_MARKET · Laptop 19-29M (Lenovo, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 126; review/sản phẩm: 466.40; ứng viên đủ điều kiện: 213.
- Apple MacBook Neo 13 inch · Apple A18 Pro · RAM 8 GB / 512 GB · 21,690,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `a155425899a758530a2396b7def3dfc936263891fd7903ac6c55d6ad35174b66`.
- HP HP 15 fd0015TU · Core i7-1355U · RAM 8 GB / 512 GB · 21,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `9fea058e971c7c843142ed606a8ec99c2b6eeb6aac98e1481477d8ca0c5c33c2`.
- Dell 15 DC15250 · Core i7-1355U · RAM 16 GB / 512 GB · 25,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `87df267b4b3446019edf5aa6abb2c8a4e1c6803c078c878ed068a73807bfaa62`.
- ASUS Vivobook S14 S3407VA · Core 5 210H · RAM 8 GB / 512 GB · 21,890,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `6a1ae6128aaef7b18094135a1e08ec2ee6604ad02902ab74e7298fe417a15b31`.
- ASUS Vivobook S16 S3607VA · Core 5 210H · RAM 8 GB / 512 GB · 21,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `50827bc1311905fb946608cf021e1c9d8a2375537d83459f80a830a08fd9f79a`.

### ALL_MARKET · Laptop 15-25M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 166; review/sản phẩm: 298.57; ứng viên đủ điều kiện: 249.
- HP HP 15 fc0085AU · Ryzen 5 7430U · RAM 8 GB / 512 GB · 21,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `2379d1e3f3236412cc0346862117eab8858acf57089007ba6dc3c5abade54052`.
- HP 245 G10 · Ryzen 5 7530U · RAM 8 GB / 512 GB · 20,590,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `69eb809e850ac32a6014e02e4c70385e481c3745e007f27395a4a5ee9c53fa0c`.
- HP 15 fc0023AU · Ryzen 5 7520U · RAM 16 GB / 512 GB · 21,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `9368ccecba5b07e65188433aa3b84df6edbc7211c178909cb3e740920a32d574`.
- HP 15 fc0655AU · Ryzen 5 7430U · RAM 16 GB / 512 GB · 21,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `cca9dd6d75f11e07f615901842057e7334401820d04cb342ad0579e7a5b15265`.
- Lenovo Gaming LOQ Essential 15IAX9E · Core i5-12450HX · RAM 16 GB / 512 GB · 22,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `cef0d52fab63777d5958e21bddcf97fdfd9f0fa95e6d9109e0f96c95482de53c`.

### ALL_MARKET · Laptop 24-34M (Lenovo, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 85; review/sản phẩm: 221.64; ứng viên đủ điều kiện: 107.
- Dell 14 DC14250 · Core 5 120U · RAM 16 GB / 512 GB · 26,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `39bc4d9bbb16a00038b1172faa61bcf9def8e6bee0e05064d5f2a8e324c6d8c6`.
- ASUS TUF Gaming A15 FA506NCQ · Ryzen 7 170 · RAM 16 GB / 512 GB · 27,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `cd3042a6c48710755e75aa3ebbec926d413bfa14a99bf363f0ef5155507814fb`.
- HP OmniBook 5 Flip 14 fp0057TU · Core 5 120U · RAM 16 GB / 512 GB · 26,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `9a02ac1b7a5575a5e46599578dd8d155fe43d40446b946927214e2e4ada4770f`.
- Dell Pro 14 Essential PV14250 · Core 5 120U · RAM 16 GB / 512 GB · 27,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `f35c986592c9d00a860fa9bf610fd1301354c5450c509df8b3a7613029b14a70`.
- Acer Nitro V ANV15 51 · Core i5-13420H · RAM 8 GB / 512 GB · 27,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `e95890e578d43df371d005b9870f29aaff967a1152e94e1e7d43c5be2efd3b06`.

### ALL_MARKET · Laptop 25-32M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 150; review/sản phẩm: 136.43; ứng viên đủ điều kiện: 284.
- Dell Inspiron 15 3530 · Core i7-1355U · RAM 8 GB / 1024 GB · 26,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `3af7c667038f0643bc5d1f0f128420695e924214ad38cdaf0dfc309bd1651692`.
- ASUS VivoBook S14 S3407CA · Core Ultra 5 225H · RAM 16 GB / 512 GB · 25,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `73d5beea21eefff5efa5406921e673ca24cb0e62e33b2b9a006f3824caaaf300`.
- HP OmniBook 5 AI 16 af1048TU · Core Ultra 5 225U · RAM 16 GB / 512 GB · 26,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `240585283420ae6339987e728548aceb01d0c36472f8550a15ab4785852a03e9`.
- Dell Dell 15 DC15250 · Core i7-1355U · RAM 16 GB / 1024 GB · 27,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `90130ae2ce2ec0e85f62b250681ecb518ccdbdb8b72c1d714f308a956a86c1c4`.
- Dell 15 DC15250 · Core i7-1355U · RAM 16 GB / 1024 GB · 27,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `12b0d6f804f33fc6912a45c6a11249299fcfc63782f331536160ba74efd87be6`.

### ALL_MARKET · Laptop 15-21M (ASUS, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 140; review/sản phẩm: 82.53; ứng viên đủ điều kiện: 230.
- Lenovo IdeaPad Slim 3 15IWC11 · Core 5 320 · RAM 8 GB / 512 GB · 18,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `bd44ee04cdbd532bd66643d2aa9bb84462b606697ba6420c469b61c8d0220367`.
- ASUS Vivobook 15 X1504VA · Core 5 120U · RAM 8 GB / 512 GB · 19,390,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `1063d6b8442174e045edd0716872ce4361f833f60e9958c056d4db01af032e01`.
- Acer Aspire Lite 16 G2 AL16 52P 76DU · Core i7-1355U · RAM 16 GB / 512 GB · 20,890,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `96b4278ba075d12f28bac6dd1b41cbe7d4aed4f43d2c4c5d9d847e3f787c55ef`.
- Acer Aspire Lite 16 AI AL16 71P 5674 · Core Ultra 5 125H · RAM 8 GB / 512 GB · 19,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `24a08686e7a5329457745b7667d4e091d6fb78adb3c9c79bcb0f260bda2392aa`.
- Acer Aspire Lite 15 AL15-72P · Core i5-13500H · RAM 16 GB / 512 GB · 18,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `a593e41fd91cf95d624187699ef7a339b1f0e12b5f73b41d3d6b7fb460fc9356`.

### Viettel · Laptop 28-46M (Lenovo, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 161; review/sản phẩm: 53.95; ứng viên đủ điều kiện: 232.
- Lenovo LOQ 15IRX9 · Core i5-13450HX · RAM 16 GB / 512 GB · 35,490,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d4670add674df07c31042abecbd9e069ee98aa22d2cc4b10187c9fcfc5d853c3`.
- Dell Alienware 16 Aurora AC16250 · Core 5 210H · RAM 8 GB / 512 GB · 33,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d9c98ca5dd86a2cbd16eb884f19b324df9b03b3b0f169d084aa931c3f65cacc5`.
- Gigabyte Gaming A16 GA6H · Core i7-13620H · RAM 16 GB / 512 GB · 33,590,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d2ed6265e946f18ad7526946c6059c8c0a825eff7bf3f9f50ef2a7d9a47a26c4`.
- HP OmniBook 5 AI 16 af1054TU · Core Ultra 7 255U · RAM 32 GB / 512 GB · 32,390,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5f448adb3fb3b3d4bcf4214ed7f6f46b1c816c62a63a4ee4f0496603d8e37425`.
- HP OmniBook X Flip 14 fm0076TU · Core Ultra 7 258V · RAM 32 GB / 512 GB · 39,890,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4eda634345cf42066d8adca1280cc79be1c015ea8a655658b08f452d0d059f05`.

### ALL_MARKET · Laptop 28-46M (Lenovo, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 161; review/sản phẩm: 53.95; ứng viên đủ điều kiện: 234.
- Lenovo LOQ 15IRX9 · Core i5-13450HX · RAM 16 GB / 512 GB · 35,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `d4670add674df07c31042abecbd9e069ee98aa22d2cc4b10187c9fcfc5d853c3`.
- Dell Alienware 16 Aurora AC16250 · Core 5 210H · RAM 8 GB / 512 GB · 33,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `d9c98ca5dd86a2cbd16eb884f19b324df9b03b3b0f169d084aa931c3f65cacc5`.
- Gigabyte Gaming A16 GA6H · Core i7-13620H · RAM 16 GB / 512 GB · 33,590,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `d2ed6265e946f18ad7526946c6059c8c0a825eff7bf3f9f50ef2a7d9a47a26c4`.
- HP OmniBook 5 AI 16 af1054TU · Core Ultra 7 255U · RAM 32 GB / 512 GB · 32,390,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `5f448adb3fb3b3d4bcf4214ed7f6f46b1c816c62a63a4ee4f0496603d8e37425`.
- HP OmniBook X Flip 14 fm0076TU · Core Ultra 7 258V · RAM 32 GB / 512 GB · 39,890,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `4eda634345cf42066d8adca1280cc79be1c015ea8a655658b08f452d0d059f05`.

### Viettel · Laptop 15-45M (ASUS, MSI)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 149; review/sản phẩm: 31.18; ứng viên đủ điều kiện: 235.
- HP Victus 15 fa2731TX · Core i5-13420H · RAM 16 GB / 512 GB · 27,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `f5be39b4fd9eca1adb41d180dc9b2604ad26fcf9f310d0216fa3aa6100b21fa9`.
- Acer Aspire 7 A715-59G · Core 5 210H · RAM 16 GB / 512 GB · 25,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `7ba6f14be56bc715b7d0b3d5aa6b6430186f3440082c0e15fa60683045f7a5ac`.
- ASUS Gaming V16 V3607VJ · Core 5 210H · RAM 16 GB / 512 GB · 27,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `09fc026d25875d024908ce99adbebf814e27ed9b040588cdacc6812501fdac48`.
- Acer Nitro ProPanel ANV16-41 · Ryzen 5 8645HS · RAM 16 GB / 512 GB · 29,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d62e3ec72544444ed6054946ed14d58b095cff6a6983ac668d7b0462790004e2`.
- ASUS TUF Gaming A15 FA506NCG · AMD Ryzen 7 155 · RAM 16 GB / 512 GB · 28,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d62b3bf1346fdd74a2f40f640ac14da6b33b2532efcea15e3b94fea2a6d6c7df`.

### ALL_MARKET · Laptop 15-45M (ASUS, MSI)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 149; review/sản phẩm: 31.18; ứng viên đủ điều kiện: 235.
- HP Victus 15 fa2731TX · Core i5-13420H · RAM 16 GB / 512 GB · 27,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `f5be39b4fd9eca1adb41d180dc9b2604ad26fcf9f310d0216fa3aa6100b21fa9`.
- Acer Aspire 7 A715-59G · Core 5 210H · RAM 16 GB / 512 GB · 25,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `7ba6f14be56bc715b7d0b3d5aa6b6430186f3440082c0e15fa60683045f7a5ac`.
- ASUS Gaming V16 V3607VJ · Core 5 210H · RAM 16 GB / 512 GB · 27,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `09fc026d25875d024908ce99adbebf814e27ed9b040588cdacc6812501fdac48`.
- Acer Nitro ProPanel ANV16-41 · Ryzen 5 8645HS · RAM 16 GB / 512 GB · 29,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `d62e3ec72544444ed6054946ed14d58b095cff6a6983ac668d7b0462790004e2`.
- ASUS TUF Gaming A15 FA506NCG · AMD Ryzen 7 155 · RAM 16 GB / 512 GB · 28,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `d62b3bf1346fdd74a2f40f640ac14da6b33b2532efcea15e3b94fea2a6d6c7df`.

### ALL_MARKET · Laptop 7-33M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 131; review/sản phẩm: 17.57; ứng viên đủ điều kiện: 145.
- Acer Aspire Lite 15 AL15-36P-30TN · Core 3 N350 · RAM 8 GB / 512 GB · 16,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `74aed5635d7581adb58e0330969844757363e7d97570f6537df823e0724e4a36`.
- Acer Aspire Lite 14 AL14-45P · Ryzen 3 5400U · RAM 8 GB / 512 GB · 16,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `dcffb73371310fc8e717959174d5bdf8d7fc500a1779ff25516243cfe99cb40c`.
- Acer Aspire Lite 15 AL15-410P · Ryzen 5 3500U · RAM 8 GB / 512 GB · 18,490,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `f8d4d162a3594b1dda17a5ff1683b71736de4bf2204d7a311ef3de4c061cdc57`.
- Acer Aspire Lite 14 AL14-47P · Ryzen 5 3500U · RAM 8 GB / 512 GB · 17,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `e6a167c82fcd8fa5c9ff9e1be13ffc4c5c69370e94c2b89090c23e11564771b5`.
- Thunderobot T-Book 15A · Ryzen 3 3200U · RAM 8 GB / 512 GB · 13,590,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `c87a6201ee9aa1dd547ce23f65b8e869b5254cdbeafdaf4ba86508d9f1d0b115`.

### Viettel · Laptop 7-33M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 131; review/sản phẩm: 17.57; ứng viên đủ điều kiện: 145.
- Acer Aspire Lite 15 AL15-36P-30TN · Core 3 N350 · RAM 8 GB / 512 GB · 16,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `74aed5635d7581adb58e0330969844757363e7d97570f6537df823e0724e4a36`.
- Acer Aspire Lite 14 AL14-45P · Ryzen 3 5400U · RAM 8 GB / 512 GB · 16,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `dcffb73371310fc8e717959174d5bdf8d7fc500a1779ff25516243cfe99cb40c`.
- Acer Aspire Lite 15 AL15-410P · Ryzen 5 3500U · RAM 8 GB / 512 GB · 18,490,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `f8d4d162a3594b1dda17a5ff1683b71736de4bf2204d7a311ef3de4c061cdc57`.
- Acer Aspire Lite 14 AL14-47P · Ryzen 5 3500U · RAM 8 GB / 512 GB · 17,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `e6a167c82fcd8fa5c9ff9e1be13ffc4c5c69370e94c2b89090c23e11564771b5`.
- Thunderobot T-Book 15A · Ryzen 3 3200U · RAM 8 GB / 512 GB · 13,590,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `c87a6201ee9aa1dd547ce23f65b8e869b5254cdbeafdaf4ba86508d9f1d0b115`.

### Hoàng Hà · Laptop 14-43M (ASUS, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 154; review/sản phẩm: 17.05; ứng viên đủ điều kiện: 207.
- Dell Dell 16 DC16251 · Core 7 150U · RAM 8 GB / 1024 GB · 33,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9e248d7516d66da721cd812ef619031cdb1cf856744d98130e98c1c3dfbe4cb1`.
- ASUS ROG Strix G15 G513IH · Ryzen 7 4800H · RAM 8 GB / 512 GB · 17,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `dc17c6f58e02cf3886a78152484d3503bf8737dba17ccd17f7ba6dbdf2373d7e`.
- Lenovo LOQ 15IAX9 · Core i5-12450HX · RAM 12 GB / 512 GB · 20,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `46f56b0240683002c9f394a44d7aa9416caa9c0bdb395d34056be975dcebc689`.
- Acer Nitro V ANV15-51 · Core i5-13420H · RAM 8 GB / 512 GB · 16,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b03943b1ac460e9352587800762792158e7998c5ea1a84439a0ee175457067f3`.
- ASUS TUF Gaming FX506LH · Core i5-10300H · RAM 8 GB / 512 GB · 15,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3e1a3052fac683091aaf41d3e3644c9172951f5fdea1647668c68b380fe08935`.

### ALL_MARKET · Laptop 14-43M (ASUS, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 154; review/sản phẩm: 17.05; ứng viên đủ điều kiện: 213.
- Dell Inspiron 14 5440 · Core 7 150U · RAM 8 GB / 1024 GB · 28,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `7c1381f651f2ba187f6ca2f9a44772a60611ee0aaf24e1740ebab5f90e7bf944`.
- Dell Dell 16 DC16251 · Core 7 150U · RAM 8 GB / 1024 GB · 33,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `9e248d7516d66da721cd812ef619031cdb1cf856744d98130e98c1c3dfbe4cb1`.
- ASUS ROG Strix G15 G513IH · Ryzen 7 4800H · RAM 8 GB / 512 GB · 17,890,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `dc17c6f58e02cf3886a78152484d3503bf8737dba17ccd17f7ba6dbdf2373d7e`.
- Lenovo LOQ 15IAX9 · Core i5-12450HX · RAM 12 GB / 512 GB · 20,490,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `46f56b0240683002c9f394a44d7aa9416caa9c0bdb395d34056be975dcebc689`.
- Acer Nitro V ANV15-51 · Core i5-13420H · RAM 8 GB / 512 GB · 16,490,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `b03943b1ac460e9352587800762792158e7998c5ea1a84439a0ee175457067f3`.

### Viettel · Laptop 14-43M (ASUS, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 154; review/sản phẩm: 17.05; ứng viên đủ điều kiện: 213.
- Dell Inspiron 14 5440 · Core 7 150U · RAM 8 GB / 1024 GB · 28,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `7c1381f651f2ba187f6ca2f9a44772a60611ee0aaf24e1740ebab5f90e7bf944`.
- Dell Dell 16 DC16251 · Core 7 150U · RAM 8 GB / 1024 GB · 33,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9e248d7516d66da721cd812ef619031cdb1cf856744d98130e98c1c3dfbe4cb1`.
- ASUS ROG Strix G15 G513IH · Ryzen 7 4800H · RAM 8 GB / 512 GB · 17,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `dc17c6f58e02cf3886a78152484d3503bf8737dba17ccd17f7ba6dbdf2373d7e`.
- Lenovo LOQ 15IAX9 · Core i5-12450HX · RAM 12 GB / 512 GB · 20,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `46f56b0240683002c9f394a44d7aa9416caa9c0bdb395d34056be975dcebc689`.
- Acer Nitro V ANV15-51 · Core i5-13420H · RAM 8 GB / 512 GB · 16,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b03943b1ac460e9352587800762792158e7998c5ea1a84439a0ee175457067f3`.

### Viettel · Laptop 17-146M (ASUS, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 328; review/sản phẩm: 6.43; ứng viên đủ điều kiện: 465.
- HP Victus 15 fa2732TX · Core i5-13420H · RAM 16 GB / 512 GB · 30,490,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `50edde54c66e2a55ca91edbfa31e56fd56e8514c4b2302ae67252525389591bc`.
- Gigabyte Gaming A16 GA6H · Core i5-13420H · RAM 16 GB / 512 GB · 31,590,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `866491c077ef43b56990d471c64e0543f56085834b1caf4fef8dd9520ae07b30`.
- HP Victus 15 fa2451TX · Core i5-13420H · RAM 16 GB / 512 GB · 30,490,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `ceb530210d0af8da1def0389b5219be0f09c630cf8531936f38881da2986bbfa`.
- ASUS TUF Gaming A16 FA607NUQ · Ryzen 7 170 · RAM 16 GB / 512 GB · 35,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `a3aba09606eb323ba349cebb20782d727331c53a93bc50841745bb752a4004ac`.
- Lenovo LOQ 15ARP10E · Ryzen 7 7735HS · RAM 16 GB / 512 GB · 39,090,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `a93219a669b4dba250b37407e93946dee873d4ab6155e9d2b893c0597fe0295e`.

### Viettel · Laptop 8-17M (Lenovo, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 158; review/sản phẩm: 5.81; ứng viên đủ điều kiện: 244.
- SingPC M16-i382 · Core i3-1215U · RAM 8 GB / 256 GB · 13,890,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `f47d924bb2f96905f728135cbcb6bb102e0106f11fe9d13978d8d7d459ce35ea`.
- Acer Aspire Lite Gen 2 AL14-52M · Core i3-1305U · RAM 8 GB / 256 GB · 13,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `80b702c06733184c581ebed3c641b0399c879286186bd403aaf2e37ef8c226db`.
- Lenovo IdeaPad Slim 5 14IAH8 · Core i5-12450H · RAM 16 GB / 512 GB · 15,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `8504a91626310e5120cb5193a9cd74102af5421ec33f83025d99cb58da7b3035`.
- Acer Aspire Lite AL16-51P · Core i5-1235U · RAM 16 GB / 512 GB · 13,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5e35b13bd524e1497bfa90e690916e1420234934d3bd76dd896c1182191c7a5a`.
- ASUS Vivobook 14 OLED A1405ZA · Core i5-12500H · RAM 8 GB / 512 GB · 14,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `de62f13a2e7fcd94bc37eb8af056ec2163f019e3e38cf41e6334634dec53675c`.

### Viettel · Laptop 46-110M (Apple, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 96; review/sản phẩm: 3.24; ứng viên đủ điều kiện: 148.
- Lenovo Legion 5 15IRX10 · Core i7-13650HX · RAM 16 GB / 512 GB · 48,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d30e896191ed22bf7919848ad8f6f88748abc9cb9b57bb624e14cd810c9f5f06`.
- MSI Katana 15 HX B14WFK · Core i7-14650HX · RAM 16 GB / 512 GB · 50,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b013be29b056368a3b0f5774c6e447b97e24d518791c09677416c91b840f94ee`.
- HP OmniBook UF 14 fh0097TU · Core Ultra 7 258V · RAM 32 GB / 1024 GB · 55,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `f051a65c9a7a07edbb40725d17461020a2ed7cad374ce6ed257d995958408390`.
- Dell 16 Plus DB16250 · Core Ultra 9 288V · RAM 32 GB / 2048 GB · 56,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `bec367a60210921517ffd055bab47675c22a9fbcf3a80dbdaa981a4e584d145d`.
- HP OmniBook UF 14 fh0095TU · Core Ultra 9 288V · RAM 32 GB / 1024 GB · 58,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `511c988adf150e79364499dd2bb576942130e92171662db4eec0cd556fd03c06`.

### Hoàng Hà · Laptop 46-110M (Apple, Lenovo)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 96; review/sản phẩm: 3.24; ứng viên đủ điều kiện: 146.
- Lenovo Legion 5 15IRX10 · Core i7-13650HX · RAM 16 GB / 512 GB · 48,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d30e896191ed22bf7919848ad8f6f88748abc9cb9b57bb624e14cd810c9f5f06`.
- MSI Katana 15 HX B14WFK · Core i7-14650HX · RAM 16 GB / 512 GB · 50,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b013be29b056368a3b0f5774c6e447b97e24d518791c09677416c91b840f94ee`.
- HP OmniBook UF 14 fh0097TU · Core Ultra 7 258V · RAM 32 GB / 1024 GB · 55,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `f051a65c9a7a07edbb40725d17461020a2ed7cad374ce6ed257d995958408390`.
- Dell 16 Plus DB16250 · Core Ultra 9 288V · RAM 32 GB / 2048 GB · 56,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `bec367a60210921517ffd055bab47675c22a9fbcf3a80dbdaa981a4e584d145d`.
- HP OmniBook UF 14 fh0095TU · Core Ultra 9 288V · RAM 32 GB / 1024 GB · 58,990,000 đ tại TGDĐ. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `511c988adf150e79364499dd2bb576942130e92171662db4eec0cd556fd03c06`.

### TGDĐ · Laptop 17-19M (ASUS, Acer)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 4; review/sản phẩm: 2.80; ứng viên đủ điều kiện: 3.
- Lenovo Gaming L340-15IRH · Core i5-9300HF · RAM 8 GB / 512 GB · 16,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5dfba4fc36f134e4b5261fdbfd904c2c921834666826311c9d1c986222e8a02a`.
- ASUS TUF Gaming FX505DT · Ryzen 7 3750H · RAM 32 GB / 512 GB · 17,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5c6d2c768042505432863f1f8abdc7a309651ebf52e6b0328dba83ed78f4b89b`.
- Acer Aspire 7 A715-41G · Ryzen 7 3750H · RAM 8 GB / 512 GB · 19,160,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a4a7dfbcf66d43812684c993e16f33f9904a65bcfbc69ba486ce42aee6757b0`.

### Viettel · Laptop 17-19M (ASUS, Acer)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 4; review/sản phẩm: 2.80; ứng viên đủ điều kiện: 3.
- Lenovo Gaming L340-15IRH · Core i5-9300HF · RAM 8 GB / 512 GB · 16,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5dfba4fc36f134e4b5261fdbfd904c2c921834666826311c9d1c986222e8a02a`.
- ASUS TUF Gaming FX505DT · Ryzen 7 3750H · RAM 32 GB / 512 GB · 17,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5c6d2c768042505432863f1f8abdc7a309651ebf52e6b0328dba83ed78f4b89b`.
- Acer Aspire 7 A715-41G · Ryzen 7 3750H · RAM 8 GB / 512 GB · 19,160,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a4a7dfbcf66d43812684c993e16f33f9904a65bcfbc69ba486ce42aee6757b0`.

### Hoàng Hà · Laptop 17-19M (ASUS, Acer)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 4; review/sản phẩm: 2.80; ứng viên đủ điều kiện: 3.
- Lenovo Gaming L340-15IRH · Core i5-9300HF · RAM 8 GB / 512 GB · 16,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5dfba4fc36f134e4b5261fdbfd904c2c921834666826311c9d1c986222e8a02a`.
- ASUS TUF Gaming FX505DT · Ryzen 7 3750H · RAM 32 GB / 512 GB · 17,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5c6d2c768042505432863f1f8abdc7a309651ebf52e6b0328dba83ed78f4b89b`.
- Acer Aspire 7 A715-41G · Ryzen 7 3750H · RAM 8 GB / 512 GB · 19,160,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a4a7dfbcf66d43812684c993e16f33f9904a65bcfbc69ba486ce42aee6757b0`.

### FPT · Laptop 17-19M (ASUS, Acer)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 4; review/sản phẩm: 2.80; ứng viên đủ điều kiện: 3.
- Lenovo Gaming L340-15IRH · Core i5-9300HF · RAM 8 GB / 512 GB · 16,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5dfba4fc36f134e4b5261fdbfd904c2c921834666826311c9d1c986222e8a02a`.
- ASUS TUF Gaming FX505DT · Ryzen 7 3750H · RAM 32 GB / 512 GB · 17,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5c6d2c768042505432863f1f8abdc7a309651ebf52e6b0328dba83ed78f4b89b`.
- Acer Aspire 7 A715-41G · Ryzen 7 3750H · RAM 8 GB / 512 GB · 19,160,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a4a7dfbcf66d43812684c993e16f33f9904a65bcfbc69ba486ce42aee6757b0`.

### Viettel · Laptop 6-17M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 81; review/sản phẩm: 1.07; ứng viên đủ điều kiện: 86.
- ASUS VivoBook Go 14 E1404FA · Ryzen 5 7520U · RAM 16 GB / 512 GB · 13,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `e93205fbb867c9ca57adf3ad68a1aedea003cba8659779a5d0452b1b1aa4d8fe`.
- ASUS Vivobook GO 15 E1504FA · Ryzen 5 7520U · RAM 16 GB / 512 GB · 13,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `e49bd2da2ae68409acb8d2a7e32392cf20355844e38f7b136d6618762a45bb17`.
- ASUS VivoBook 14 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `606c4d2fd9929961a9f711c31eba2ba7f61822149d3a23d5d5fdb9be40c1d44c`.
- ASUS VivoBook 15 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `28ce4a94946425d60446f989f12cadf55f476407583a94ddec20933ad820532c`.
- MSI Modern 14 C11M · Core i3-1115G4 · RAM 8 GB / 512 GB · 8,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `73567f73c9dc66cbbccaed92e2e3283a821f775f11d8470e5e9e14934f753d07`.

### TGDĐ · Laptop 6-17M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 81; review/sản phẩm: 1.07; ứng viên đủ điều kiện: 82.
- ASUS VivoBook 14 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `606c4d2fd9929961a9f711c31eba2ba7f61822149d3a23d5d5fdb9be40c1d44c`.
- ASUS VivoBook 15 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `28ce4a94946425d60446f989f12cadf55f476407583a94ddec20933ad820532c`.
- MSI Modern 14 C11M · Core i3-1115G4 · RAM 8 GB / 512 GB · 8,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `73567f73c9dc66cbbccaed92e2e3283a821f775f11d8470e5e9e14934f753d07`.
- Lenovo V14 G4 AMN · Ryzen 5 7520U · RAM 16 GB / 512 GB · 11,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2d2c9763834958eab0ff005a54512190ba0dd46286e9ef9095fb6ad6c0931c74`.
- ASUS Vivobook Flip 14 TP470EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 11,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `be938115f8b0dab1d44549ec3181c79bcc556d1b68286cca8024ff811088069a`.

### Hoàng Hà · Laptop 6-17M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 81; review/sản phẩm: 1.07; ứng viên đủ điều kiện: 86.
- ASUS Vivobook GO 15 E1504FA · Ryzen 5 7520U · RAM 16 GB / 512 GB · 13,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `e49bd2da2ae68409acb8d2a7e32392cf20355844e38f7b136d6618762a45bb17`.
- ASUS VivoBook 14 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `606c4d2fd9929961a9f711c31eba2ba7f61822149d3a23d5d5fdb9be40c1d44c`.
- ASUS VivoBook 15 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `28ce4a94946425d60446f989f12cadf55f476407583a94ddec20933ad820532c`.
- MSI Modern 14 C11M · Core i3-1115G4 · RAM 8 GB / 512 GB · 8,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `73567f73c9dc66cbbccaed92e2e3283a821f775f11d8470e5e9e14934f753d07`.
- Lenovo V14 G4 AMN · Ryzen 5 7520U · RAM 16 GB / 512 GB · 11,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2d2c9763834958eab0ff005a54512190ba0dd46286e9ef9095fb6ad6c0931c74`.

### FPT · Laptop 6-17M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 81; review/sản phẩm: 1.07; ứng viên đủ điều kiện: 86.
- ASUS VivoBook 14 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `606c4d2fd9929961a9f711c31eba2ba7f61822149d3a23d5d5fdb9be40c1d44c`.
- ASUS VivoBook 15 A515EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 14,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `28ce4a94946425d60446f989f12cadf55f476407583a94ddec20933ad820532c`.
- MSI Modern 14 C11M · Core i3-1115G4 · RAM 8 GB / 512 GB · 8,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `73567f73c9dc66cbbccaed92e2e3283a821f775f11d8470e5e9e14934f753d07`.
- Lenovo V14 G4 AMN · Ryzen 5 7520U · RAM 16 GB / 512 GB · 11,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2d2c9763834958eab0ff005a54512190ba0dd46286e9ef9095fb6ad6c0931c74`.
- ASUS Vivobook Flip 14 TP470EA · Core i3-1115G4 · RAM 4 GB / 512 GB · 11,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `be938115f8b0dab1d44549ec3181c79bcc556d1b68286cca8024ff811088069a`.

### FPT · Laptop 6-10M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 14; review/sản phẩm: 0.40; ứng viên đủ điều kiện: 14.
- ASUS VivoBook X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d42bd2c7d354f342e857dca0f6793b848eabcc10c5c4af020cd4fd23ddd8320e`.
- ASUS X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `335c07145608a3e4f4626668db3eb95567b8a36b4bdd37b0f5718228d105d517`.
- Lenovo IdeaPad 3 81WH · Pentium Silver N5030 · RAM 4 GB / 128 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cace9ba31bd650fb386e39e61ad700e492968ef2777eb59e07eb1b66c5f03841`.
- ASUS Vivobook X415EA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `07d9383f3767e187b28595a9a517125fa0b372c44e17862089009a151d58739d`.
- ASUS VivoBook X415MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `7e08e37f8da4649916e0e0feb8e7c76e836fc69ed567c37552269221a1adda99`.

### TGDĐ · Laptop 6-10M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 14; review/sản phẩm: 0.40; ứng viên đủ điều kiện: 14.
- ASUS VivoBook X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d42bd2c7d354f342e857dca0f6793b848eabcc10c5c4af020cd4fd23ddd8320e`.
- ASUS X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `335c07145608a3e4f4626668db3eb95567b8a36b4bdd37b0f5718228d105d517`.
- Lenovo IdeaPad 3 81WH · Pentium Silver N5030 · RAM 4 GB / 128 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cace9ba31bd650fb386e39e61ad700e492968ef2777eb59e07eb1b66c5f03841`.
- ASUS Vivobook X415EA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `07d9383f3767e187b28595a9a517125fa0b372c44e17862089009a151d58739d`.
- ASUS VivoBook X415MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `7e08e37f8da4649916e0e0feb8e7c76e836fc69ed567c37552269221a1adda99`.

### Viettel · Laptop 6-10M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 14; review/sản phẩm: 0.40; ứng viên đủ điều kiện: 14.
- ASUS VivoBook X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d42bd2c7d354f342e857dca0f6793b848eabcc10c5c4af020cd4fd23ddd8320e`.
- ASUS X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `335c07145608a3e4f4626668db3eb95567b8a36b4bdd37b0f5718228d105d517`.
- Lenovo IdeaPad 3 81WH · Pentium Silver N5030 · RAM 4 GB / 128 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cace9ba31bd650fb386e39e61ad700e492968ef2777eb59e07eb1b66c5f03841`.
- ASUS Vivobook X415EA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `07d9383f3767e187b28595a9a517125fa0b372c44e17862089009a151d58739d`.
- ASUS VivoBook X415MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `7e08e37f8da4649916e0e0feb8e7c76e836fc69ed567c37552269221a1adda99`.

### Hoàng Hà · Laptop 6-10M (ASUS, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 14; review/sản phẩm: 0.40; ứng viên đủ điều kiện: 14.
- ASUS VivoBook X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `d42bd2c7d354f342e857dca0f6793b848eabcc10c5c4af020cd4fd23ddd8320e`.
- ASUS X515MA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `335c07145608a3e4f4626668db3eb95567b8a36b4bdd37b0f5718228d105d517`.
- Lenovo IdeaPad 3 81WH · Pentium Silver N5030 · RAM 4 GB / 128 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cace9ba31bd650fb386e39e61ad700e492968ef2777eb59e07eb1b66c5f03841`.
- ASUS Vivobook X415EA · Celeron N4020 · RAM 4 GB / 256 GB · 6,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `07d9383f3767e187b28595a9a517125fa0b372c44e17862089009a151d58739d`.
- ASUS VivoBook X415MA · Celeron N4020 · RAM 4 GB / 256 GB · 7,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `7e08e37f8da4649916e0e0feb8e7c76e836fc69ed567c37552269221a1adda99`.

### FPT · Laptop 14-19M (HP, Dell)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 8; review/sản phẩm: 0.22; ứng viên đủ điều kiện: 10.
- HP Pavilion 15-EG2038TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6b721a54053546e82b00148822426173c58ba4cf126161c04b8897d542e831cb`.
- Dell Vostro 3520 · Core i7-1255U · RAM 8 GB / 512 GB · 17,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a3bfbcc6f86b68cd966f2d149f3d1f90ccf4c93e63786e3f707d8606975ab6b`.
- HP Pavilion 15-EG2065TX · Core i5-1235U · RAM 8 GB / 256 GB · 15,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5e344d0742ddacac6dafe039e55bcda03b6cb0584d112db3841d23a2e740957d`.
- HP Pavilion 15-EG2064TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `17ac7fe8e14ddb8e57eb82708fceb251f704e1945c96e13a108f7af1d440e8d3`.
- HP Pavilion 15-EG2035TX · Core i5-1235U · RAM 4 GB / 512 GB · 15,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `8c87037cfac260f4be57b33ad11636ae4ec5fcb070aff3e87b5348f0848df741`.

### Viettel · Laptop 14-19M (HP, Dell)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 8; review/sản phẩm: 0.22; ứng viên đủ điều kiện: 10.
- HP Pavilion 15-EG2038TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6b721a54053546e82b00148822426173c58ba4cf126161c04b8897d542e831cb`.
- Dell Vostro 3520 · Core i7-1255U · RAM 8 GB / 512 GB · 17,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a3bfbcc6f86b68cd966f2d149f3d1f90ccf4c93e63786e3f707d8606975ab6b`.
- HP Pavilion 15-EG2065TX · Core i5-1235U · RAM 8 GB / 256 GB · 15,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5e344d0742ddacac6dafe039e55bcda03b6cb0584d112db3841d23a2e740957d`.
- HP Pavilion 15-EG2064TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `17ac7fe8e14ddb8e57eb82708fceb251f704e1945c96e13a108f7af1d440e8d3`.
- HP Pavilion 15-EG2035TX · Core i5-1235U · RAM 4 GB / 512 GB · 15,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `8c87037cfac260f4be57b33ad11636ae4ec5fcb070aff3e87b5348f0848df741`.

### Hoàng Hà · Laptop 14-19M (HP, Dell)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 8; review/sản phẩm: 0.22; ứng viên đủ điều kiện: 10.
- HP Pavilion 15-EG2038TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6b721a54053546e82b00148822426173c58ba4cf126161c04b8897d542e831cb`.
- Dell Vostro 3520 · Core i7-1255U · RAM 8 GB / 512 GB · 17,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a3bfbcc6f86b68cd966f2d149f3d1f90ccf4c93e63786e3f707d8606975ab6b`.
- HP Pavilion 15-EG2065TX · Core i5-1235U · RAM 8 GB / 256 GB · 15,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5e344d0742ddacac6dafe039e55bcda03b6cb0584d112db3841d23a2e740957d`.
- HP Pavilion 15-EG2064TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `17ac7fe8e14ddb8e57eb82708fceb251f704e1945c96e13a108f7af1d440e8d3`.
- HP Pavilion 15-EG2035TX · Core i5-1235U · RAM 4 GB / 512 GB · 15,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `8c87037cfac260f4be57b33ad11636ae4ec5fcb070aff3e87b5348f0848df741`.

### TGDĐ · Laptop 14-19M (HP, Dell)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 8; review/sản phẩm: 0.22; ứng viên đủ điều kiện: 10.
- HP Pavilion 15-EG2038TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6b721a54053546e82b00148822426173c58ba4cf126161c04b8897d542e831cb`.
- Dell Vostro 3520 · Core i7-1255U · RAM 8 GB / 512 GB · 17,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9a3bfbcc6f86b68cd966f2d149f3d1f90ccf4c93e63786e3f707d8606975ab6b`.
- HP Pavilion 15-EG2065TX · Core i5-1235U · RAM 8 GB / 256 GB · 15,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5e344d0742ddacac6dafe039e55bcda03b6cb0584d112db3841d23a2e740957d`.
- HP Pavilion 15-EG2064TX · Core i5-1235U · RAM 8 GB / 256 GB · 14,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `17ac7fe8e14ddb8e57eb82708fceb251f704e1945c96e13a108f7af1d440e8d3`.
- HP Pavilion 15-EG2035TX · Core i5-1235U · RAM 4 GB / 512 GB · 15,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `8c87037cfac260f4be57b33ad11636ae4ec5fcb070aff3e87b5348f0848df741`.

### Viettel · Laptop 15-29M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 17; review/sản phẩm: 0.14; ứng viên đủ điều kiện: 25.
- ASUS VivoBook 15 X515EP · Core i5-1135G7 · RAM 4 GB / 512 GB · 18,390,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cea7aff71eb41dc4258fffddf23e4737aa3c3ef56b30ae3371a61188cc12c607`.
- Dell Inspiron 14 5406 · Core i7-1165G7 · RAM 8 GB / 512 GB · 29,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `c0f09e07230cf42e2e97c06e772cdd14e63a4b9a4532b9c4ae44358856ad15c2`.
- Dell Vostro 14 3400 · Core i5-1135G7 · RAM 8 GB / 256 GB · 19,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `ce8436947738eef3a58cb0f05a27aa550112bc6cd227433f870ae75d3a4e2c44`.
- ASUS VivoBook 15 A515EP · Core i5-1135G7 · RAM 8 GB / 512 GB · 19,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `092181db50e577d2e5a8298ddc04fe39fc9cc0efb96af997c9c476ae05e89f6a`.
- ASUS Vivobook A515EP · Core i7-1165G7 · RAM 8 GB / 512 GB · 20,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `eb3ae9cdc9aa747fc3f28b4f1b23aa32b76a3b0c06e9cfeee3eb982c5bdb2efb`.

### Hoàng Hà · Laptop 15-29M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 17; review/sản phẩm: 0.14; ứng viên đủ điều kiện: 25.
- ASUS VivoBook 15 X515EP · Core i5-1135G7 · RAM 4 GB / 512 GB · 18,390,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cea7aff71eb41dc4258fffddf23e4737aa3c3ef56b30ae3371a61188cc12c607`.
- Dell Inspiron 14 5406 · Core i7-1165G7 · RAM 8 GB / 512 GB · 29,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `c0f09e07230cf42e2e97c06e772cdd14e63a4b9a4532b9c4ae44358856ad15c2`.
- Dell Vostro 14 3400 · Core i5-1135G7 · RAM 8 GB / 256 GB · 19,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `ce8436947738eef3a58cb0f05a27aa550112bc6cd227433f870ae75d3a4e2c44`.
- ASUS VivoBook 15 A515EP · Core i5-1135G7 · RAM 8 GB / 512 GB · 19,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `092181db50e577d2e5a8298ddc04fe39fc9cc0efb96af997c9c476ae05e89f6a`.
- ASUS Vivobook A515EP · Core i7-1165G7 · RAM 8 GB / 512 GB · 20,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `eb3ae9cdc9aa747fc3f28b4f1b23aa32b76a3b0c06e9cfeee3eb982c5bdb2efb`.

### FPT · Laptop 15-29M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 17; review/sản phẩm: 0.14; ứng viên đủ điều kiện: 25.
- ASUS VivoBook 15 X515EP · Core i5-1135G7 · RAM 4 GB / 512 GB · 18,390,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cea7aff71eb41dc4258fffddf23e4737aa3c3ef56b30ae3371a61188cc12c607`.
- Dell Inspiron 14 5406 · Core i7-1165G7 · RAM 8 GB / 512 GB · 29,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `c0f09e07230cf42e2e97c06e772cdd14e63a4b9a4532b9c4ae44358856ad15c2`.
- Dell Vostro 14 3400 · Core i5-1135G7 · RAM 8 GB / 256 GB · 19,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `ce8436947738eef3a58cb0f05a27aa550112bc6cd227433f870ae75d3a4e2c44`.
- ASUS VivoBook 15 A515EP · Core i5-1135G7 · RAM 8 GB / 512 GB · 19,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `092181db50e577d2e5a8298ddc04fe39fc9cc0efb96af997c9c476ae05e89f6a`.
- ASUS Vivobook A515EP · Core i7-1165G7 · RAM 8 GB / 512 GB · 20,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `eb3ae9cdc9aa747fc3f28b4f1b23aa32b76a3b0c06e9cfeee3eb982c5bdb2efb`.

### TGDĐ · Laptop 15-29M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 17; review/sản phẩm: 0.14; ứng viên đủ điều kiện: 25.
- ASUS VivoBook 15 X515EP · Core i5-1135G7 · RAM 4 GB / 512 GB · 18,390,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cea7aff71eb41dc4258fffddf23e4737aa3c3ef56b30ae3371a61188cc12c607`.
- Dell Inspiron 14 5406 · Core i7-1165G7 · RAM 8 GB / 512 GB · 29,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `c0f09e07230cf42e2e97c06e772cdd14e63a4b9a4532b9c4ae44358856ad15c2`.
- Dell Vostro 14 3400 · Core i5-1135G7 · RAM 8 GB / 256 GB · 19,890,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `ce8436947738eef3a58cb0f05a27aa550112bc6cd227433f870ae75d3a4e2c44`.
- ASUS VivoBook 15 A515EP · Core i5-1135G7 · RAM 8 GB / 512 GB · 19,190,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `092181db50e577d2e5a8298ddc04fe39fc9cc0efb96af997c9c476ae05e89f6a`.
- ASUS Vivobook A515EP · Core i7-1165G7 · RAM 8 GB / 512 GB · 20,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `eb3ae9cdc9aa747fc3f28b4f1b23aa32b76a3b0c06e9cfeee3eb982c5bdb2efb`.

### Viettel · Laptop 39-62M (Microsoft, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 14.
- Microsoft Surface Pro 7 · Core i5-1035G4 · RAM 16 GB / 256 GB · 44,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `95478e2b6a957fcce5f097c875b0f00b1736d6ba1c6016cfd225f3e1476e90b6`.
- Microsoft Surface Laptop 3 · Core i7-1065G7 · RAM 16 GB / 256 GB · 46,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `1de3d65e9c7c0cc6ba2a213d536901c469b05247b2a162c5c8ccc1d866e4ef40`.
- Apple MacBook Pro 13 Touch Bar 2020 · Core i5-1038NG7 · RAM 16 GB / 512 GB · 42,030,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `63b1e348f97e91a401c0a6459f9ca6be2134be7aba9426594759fc5dde31b1ed`.

### Hoàng Hà · Laptop 39-62M (Microsoft, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 14.
- Microsoft Surface Pro 7 · Core i5-1035G4 · RAM 16 GB / 256 GB · 44,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `95478e2b6a957fcce5f097c875b0f00b1736d6ba1c6016cfd225f3e1476e90b6`.
- Microsoft Surface Laptop 3 · Core i7-1065G7 · RAM 16 GB / 256 GB · 46,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `1de3d65e9c7c0cc6ba2a213d536901c469b05247b2a162c5c8ccc1d866e4ef40`.
- Apple MacBook Pro 13 Touch Bar 2020 · Core i5-1038NG7 · RAM 16 GB / 512 GB · 42,030,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `63b1e348f97e91a401c0a6459f9ca6be2134be7aba9426594759fc5dde31b1ed`.

### TGDĐ · Laptop 39-62M (Microsoft, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 14.
- Microsoft Surface Pro 7 · Core i5-1035G4 · RAM 16 GB / 256 GB · 44,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `95478e2b6a957fcce5f097c875b0f00b1736d6ba1c6016cfd225f3e1476e90b6`.
- Microsoft Surface Laptop 3 · Core i7-1065G7 · RAM 16 GB / 256 GB · 46,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `1de3d65e9c7c0cc6ba2a213d536901c469b05247b2a162c5c8ccc1d866e4ef40`.
- Apple MacBook Pro 13 Touch Bar 2020 · Core i5-1038NG7 · RAM 16 GB / 512 GB · 42,030,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `63b1e348f97e91a401c0a6459f9ca6be2134be7aba9426594759fc5dde31b1ed`.

### FPT · Laptop 39-62M (Microsoft, HP)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 14.
- Microsoft Surface Pro 7 · Core i5-1035G4 · RAM 16 GB / 256 GB · 44,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `95478e2b6a957fcce5f097c875b0f00b1736d6ba1c6016cfd225f3e1476e90b6`.
- Microsoft Surface Laptop 3 · Core i7-1065G7 · RAM 16 GB / 256 GB · 46,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `1de3d65e9c7c0cc6ba2a213d536901c469b05247b2a162c5c8ccc1d866e4ef40`.
- Apple MacBook Pro 13 Touch Bar 2020 · Core i5-1038NG7 · RAM 16 GB / 512 GB · 42,030,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `63b1e348f97e91a401c0a6459f9ca6be2134be7aba9426594759fc5dde31b1ed`.

### TGDĐ · Laptop 38-42M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 5.
- Acer Predator Helios 300 PH315-53 · Core i7-10750H · RAM 16 GB / 512 GB · 38,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `932216ff0fa0773c1ede3fd3edf27cb7e45de0f6d4d1c8483be63c55bb58ce14`.
- Dell Gaming G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 38,430,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6bd124f2d471bbbcc930b6b53dd7261bd2552064a4be2671a23dbbeae80c4e30`.
- ASUS ROG Zephyrus G15 GA503QM · Ryzen 7 5800HS · RAM 8 GB / 512 GB · 39,900,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9f40c60fe6c7ef2a6e6f520cd0360d126d3a11332a1b1fe8efa99ecc9908c0e8`.
- Dell G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 37,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cf72b9835da7b397cec5a24b19cb86c816fb03a51900221f10e961d63c571c39`.
- MSI GP66 Leopard 10UE · Core i7-10870H · RAM 16 GB / 1024 GB · 42,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3b0ab01b2991b52d15117def442112396c9cbee50eb41e4a1d6cbcfedc716580`.

### Hoàng Hà · Laptop 38-42M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 5.
- Acer Predator Helios 300 PH315-53 · Core i7-10750H · RAM 16 GB / 512 GB · 38,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `932216ff0fa0773c1ede3fd3edf27cb7e45de0f6d4d1c8483be63c55bb58ce14`.
- Dell Gaming G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 38,430,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6bd124f2d471bbbcc930b6b53dd7261bd2552064a4be2671a23dbbeae80c4e30`.
- ASUS ROG Zephyrus G15 GA503QM · Ryzen 7 5800HS · RAM 8 GB / 512 GB · 39,900,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9f40c60fe6c7ef2a6e6f520cd0360d126d3a11332a1b1fe8efa99ecc9908c0e8`.
- Dell G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 37,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cf72b9835da7b397cec5a24b19cb86c816fb03a51900221f10e961d63c571c39`.
- MSI GP66 Leopard 10UE · Core i7-10870H · RAM 16 GB / 1024 GB · 42,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3b0ab01b2991b52d15117def442112396c9cbee50eb41e4a1d6cbcfedc716580`.

### Viettel · Laptop 38-42M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 5.
- Acer Predator Helios 300 PH315-53 · Core i7-10750H · RAM 16 GB / 512 GB · 38,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `932216ff0fa0773c1ede3fd3edf27cb7e45de0f6d4d1c8483be63c55bb58ce14`.
- Dell Gaming G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 38,430,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6bd124f2d471bbbcc930b6b53dd7261bd2552064a4be2671a23dbbeae80c4e30`.
- ASUS ROG Zephyrus G15 GA503QM · Ryzen 7 5800HS · RAM 8 GB / 512 GB · 39,900,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9f40c60fe6c7ef2a6e6f520cd0360d126d3a11332a1b1fe8efa99ecc9908c0e8`.
- Dell G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 37,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cf72b9835da7b397cec5a24b19cb86c816fb03a51900221f10e961d63c571c39`.
- MSI GP66 Leopard 10UE · Core i7-10870H · RAM 16 GB / 1024 GB · 42,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3b0ab01b2991b52d15117def442112396c9cbee50eb41e4a1d6cbcfedc716580`.

### FPT · Laptop 38-42M (Dell, ASUS)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 0.00; ứng viên đủ điều kiện: 5.
- Acer Predator Helios 300 PH315-53 · Core i7-10750H · RAM 16 GB / 512 GB · 38,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `932216ff0fa0773c1ede3fd3edf27cb7e45de0f6d4d1c8483be63c55bb58ce14`.
- Dell Gaming G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 38,430,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `6bd124f2d471bbbcc930b6b53dd7261bd2552064a4be2671a23dbbeae80c4e30`.
- ASUS ROG Zephyrus G15 GA503QM · Ryzen 7 5800HS · RAM 8 GB / 512 GB · 39,900,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9f40c60fe6c7ef2a6e6f520cd0360d126d3a11332a1b1fe8efa99ecc9908c0e8`.
- Dell G5 5500 · Core i7-10750H · RAM 16 GB / 1024 GB · 37,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `cf72b9835da7b397cec5a24b19cb86c816fb03a51900221f10e961d63c571c39`.
- MSI GP66 Leopard 10UE · Core i7-10870H · RAM 16 GB / 1024 GB · 42,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3b0ab01b2991b52d15117def442112396c9cbee50eb41e4a1d6cbcfedc716580`.

### ALL_MARKET · Smartphone 58-84M (Apple)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 4; review/sản phẩm: 153010.38; ứng viên đủ điều kiện: 3.
- Apple iPhone 17 Pro Max · Apple A19 Pro · RAM 12 GB / 2048 GB · 59,990,000 đ tại FPT. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `1314464614706974cd695dc6980b1ce374a6a970a4c64f648ce7c199579d9a96`.

### ALL_MARKET · Smartphone 5-6M (Xiaomi) [smartphone_c25]

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 76608.60; ứng viên đủ điều kiện: 4.
- Xiaomi Redmi 17 5G · Snapdragon 4 Gen 5 · RAM 4 GB / 128 GB · 5,690,000 đ tại Hoàng Hà. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `d3d271587f2be98ff28e59a24419a03f29a7e034fa055c44419008d7ddd2cc5f`.

### ALL_MARKET · Smartphone 38-65M (Samsung, Apple)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 19; review/sản phẩm: 66459.61; ứng viên đủ điều kiện: 56.
- Samsung Galaxy Z Fold3 5G · Snapdragon 888 5G · RAM 12 GB / 256 GB · 41,990,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `7d799fde3501a18b1b5543f204d0609f5b594865618c7596e469890b72bb0548`.
- Samsung Galaxy Z Fold8 Ultra · Snapdragon 8 Elite Gen 5 for Galaxy · RAM 12 GB / 256 GB · 45,490,000 đ tại Viettel. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `e3dd46baa98c58a97a8e12ad5e1403daea6a984a96e9dc233677ff388b9266b3`.
- Samsung Galaxy Fold · Snapdragon 855 · RAM 12 GB / 512 GB · 50,000,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `d3c49644ad77b5dd5465cd36c08673428bbe423ec9af48d7a73af3f1eadade6a`.
- Samsung Galaxy S24 Ultra · Snapdragon 8 Gen 3 · RAM 12 GB / 1024 GB · 44,490,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `2be3a3c8cfea95e659c03b694d898138dbe05177921efe34b23b4c9238d70e1e`.
- Samsung Galaxy Z Fold2 5G · Snapdragon 865+ · RAM 12 GB / 256 GB · 49,990,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `36597bd7acd3b0f7e0a078f46aab4fdad6b693a587ca32dbc56655c6a16e5bb6`.

### Hoàng Hà · Smartphone 7-9M (Samsung, Apple)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 43437.20; ứng viên đủ điều kiện: 1.
- Samsung Galaxy A70 · Snapdragon 675 · RAM 6 GB / 128 GB · 9,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5163a7e69d1b83b58dcff2a70d5ea494d9fd5e87005309c370e3af1bf397efc2`.

### FPT · Smartphone 7-9M (Samsung, Apple)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 43437.20; ứng viên đủ điều kiện: 1.
- Samsung Galaxy A70 · Snapdragon 675 · RAM 6 GB / 128 GB · 9,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5163a7e69d1b83b58dcff2a70d5ea494d9fd5e87005309c370e3af1bf397efc2`.

### Viettel · Smartphone 7-9M (Samsung, Apple)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 43437.20; ứng viên đủ điều kiện: 1.
- Samsung Galaxy A70 · Snapdragon 675 · RAM 6 GB / 128 GB · 9,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5163a7e69d1b83b58dcff2a70d5ea494d9fd5e87005309c370e3af1bf397efc2`.

### ALL_MARKET · Smartphone 7-9M (Samsung, Apple)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 43437.20; ứng viên đủ điều kiện: 1.
- Samsung Galaxy A70 · Snapdragon 675 · RAM 6 GB / 128 GB · 9,290,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `5163a7e69d1b83b58dcff2a70d5ea494d9fd5e87005309c370e3af1bf397efc2`.

### Viettel · Smartphone 4-5M (Motorola)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 40466.80; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### ALL_MARKET · Smartphone 4-5M (Motorola)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 40466.80; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### Hoàng Hà · Smartphone 4-5M (Motorola)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 40466.80; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### CellphoneS · Smartphone 4-5M (Motorola)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 40466.80; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### FPT · Smartphone 4-5M (Motorola)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 40466.80; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### Viettel · Smartphone 5-6M (Xiaomi)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 7; review/sản phẩm: 35174.33; ứng viên đủ điều kiện: 9.
- Xiaomi 12T · Dimensity 8100 Ultra · RAM 8 GB / 128 GB · 5,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0930ff9e690b9c67e7f642fd2e4532c932f217871f6d15b21dc4b5196bc60b97`.
- Xiaomi POCO X4 GT · Dimensity 8100 · RAM 8 GB / 128 GB · 5,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `5508c180089fa9b58cf0b4ea882b09bae00dd715fadea4cc649adc93d2c34f0f`.

### ALL_MARKET · Smartphone 5-6M (Xiaomi)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 7; review/sản phẩm: 35174.33; ứng viên đủ điều kiện: 9.
- Xiaomi 12T · Dimensity 8100 Ultra · RAM 8 GB / 128 GB · 5,490,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `0930ff9e690b9c67e7f642fd2e4532c932f217871f6d15b21dc4b5196bc60b97`.
- Xiaomi POCO X4 GT · Dimensity 8100 · RAM 8 GB / 128 GB · 5,790,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `5508c180089fa9b58cf0b4ea882b09bae00dd715fadea4cc649adc93d2c34f0f`.

### ALL_MARKET · Smartphone 3-5M (Samsung, Xiaomi)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 73; review/sản phẩm: 34340.92; ứng viên đủ điều kiện: 228.
- Samsung Galaxy A07 · Exynos 1330 · RAM 6 GB / 128 GB · 4,090,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `4a7fae0dc7509580d039e9602026c9736b05f20b023522c2d1209a59c4d68765`.
- Samsung Galaxy A17 · Exynos 1330 · RAM 4 GB / 128 GB · 4,890,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `3019996691c6ee6871b9abc44cb6b0ad6df4fff7c3b8e5460147b93007b8b65a`.
- Xiaomi Redmi 15 · Snapdragon 685 · RAM 6 GB / 128 GB · 3,890,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `61e285157dffd7caef464f58ac5368436e5e43d5c63849287878914c1012e07f`.
- Samsung Galaxy A08 · MediaTek Helio G99+ · RAM 4 GB / 64 GB · 4,590,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `885be06093f7169fadad543404dc3c501120606f284a9e51c17b91a6402113c0`.
- Samsung Galaxy A07s · Helio G99+ · RAM 4 GB / 64 GB · 3,990,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `2abe9a830bcf81b6ee2552fdb4f985c8a5280f03058c58c18bc64069884ea45f`.

### ALL_MARKET · Smartphone 6-12M (Xiaomi, Samsung)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 75; review/sản phẩm: 26490.36; ứng viên đủ điều kiện: 169.
- Samsung Galaxy A26 5G · Exynos 1380 · RAM 8 GB / 256 GB · 7,340,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `a1ebd644c1fe7f91bfcbd29980bbb3140c80d0f7494e02f298fd1c680de25598`.
- Xiaomi POCO X6 Pro 5G · Dimensity 8300 Ultra · RAM 8 GB / 256 GB · 7,540,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `4dd50f5ce02e442277e53e72311208e6c881be56044bea88c9224e9d6986361f`.
- Apple iPhone 11 · Apple A13 Bionic · RAM 4 GB / 64 GB · 8,490,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `6986fd41fe783cea8e4df1256b525660ed038ffd2c88502218fd5e3235ed6c58`.
- Xiaomi Mi 11 Lite 5G · Snapdragon 780G · RAM 8 GB / 128 GB · 10,490,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `5b2031f1cda060d4c25122676a4e1eb8c06b21e14eec7a7a3f94aebfed4bf5d4`.
- Xiaomi Redmi Note 14 Pro Plus · Snapdragon 7s Gen 3 · RAM 8 GB / 256 GB · 7,650,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `00dc5f8c754f8353bb8b99189b6cfd2f37ddf8467703a8ca357d6277c1a70a5d`.

### FPT · Smartphone 9-14M (Realme)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 20819.67; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### CellphoneS · Smartphone 9-14M (Realme)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 20819.67; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### Viettel · Smartphone 9-14M (Realme)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 20819.67; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### ALL_MARKET · Smartphone 9-14M (Realme)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 20819.67; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### Hoàng Hà · Smartphone 9-14M (Realme)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 20819.67; ứng viên đủ điều kiện: 0.
Chưa có ứng viên đủ bằng chứng để đề xuất.


### ALL_MARKET · Smartphone 5-7M (Xiaomi, OPPO)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 54; review/sản phẩm: 20402.88; ứng viên đủ điều kiện: 154.
- Samsung Galaxy A17 · Exynos 1330 · RAM 8 GB / 128 GB · 5,790,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `43b296c20bd302ad786ec9f6bcf7c704ff90deab2431bf146fda6ebce397b021`.
- OPPO A5 · Snapdragon 6s Gen 1 · RAM 8 GB / 128 GB · 6,090,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `6ce3c36addc556b00d8949859c021bd57e46bae1235b8233bd265a9d5e2a9741`.
- Samsung Galaxy A18 · Helio G99+ · RAM 4 GB / 128 GB · 6,390,000 đ tại TGDĐ. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `6e09b2d67002026b0475785d60491cadf1a68d23de7cb53c77d3949275d100b3`.
- Vsmart Aris · Snapdragon 730 · RAM 8 GB / 128 GB · 6,690,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `75859fc527d8a6cb63a564ff309f408dba30c2227fc5f6189b64bd947a9b6245`.
- Samsung Galaxy A17 LTE · MediaTek Helio G99 · RAM 8 GB / 128 GB · 5,840,000 đ tại Viettel. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `b11f1ca3e2419e9bffa44e09f741350ea7eda6a57f50db7ce024a89211eb6d88`.

### ALL_MARKET · Smartphone 8-22M (Xiaomi, OPPO)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 96; review/sản phẩm: 18469.37; ứng viên đủ điều kiện: 218.
- Xiaomi POCO X7 Pro 5G · Dimensity 8400-Ultra · RAM 12 GB / 256 GB · 8,490,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `1ed70608bbacd2bb73db322344e73b8f4284ef40f38edfe8e75f294e9dc73e78`.
- Apple iPhone 12 · Apple A14 Bionic · RAM 4 GB / 64 GB · 9,390,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `1c1b642478bdd98da7a9066db614dcf8f0c57fa68870d793a8c25a48b7b1b8c5`.
- Apple iPhone 11 · Apple A13 Bionic · RAM 4 GB / 128 GB · 13,990,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `065bc6465f6e9ef96bc426d08c6f7117642fb22cff171b5d629e06f1ac76dd96`.
- ASUS ROG Phone 5 · Snapdragon 888 · RAM 16 GB / 256 GB · 18,990,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `17e6e194f4fceababca32b6b24c9744458b9766d211ba863dcc28133eb340474`.
- Xiaomi 14T · Dimensity 8300 Ultra · RAM 12 GB / 512 GB · 11,290,000 đ tại CellphoneS. Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung. Nguồn listing: `182c9e3510dbbe7025be1043f41b7448162144e05170fdeed8292aab01b2da92`.

### Hoàng Hà · Smartphone 2-5M (OPPO, Nokia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 78; review/sản phẩm: 7190.36; ứng viên đủ điều kiện: 185.
- Vsmart Live 4 · Snapdragon 675 · RAM 6 GB / 64 GB · 4,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `05280a134235847aaabcd276ebd60df76b4c4c27db2d133c14220da707d31a42`.
- Vsmart Live · Snapdragon 675 · RAM 6 GB / 64 GB · 3,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b6b874bbe06dd0d26bd670f287d6651dc78d0b4714cdbe3c336cd8842b61fe4c`.
- Nokia 2.4 · Helio P22 · RAM 2 GB / 32 GB · 2,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `79c3e078d0028c4845f7f2095c7c54b6b3c252b1be845829e5a4f81300a550b9`.
- Nokia C20 · Spreadtrum SC9863A · RAM 2 GB / 32 GB · 2,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3b810f479294aed37167f0a4ac96ca51ed9ed884a7c285c789866cc0cabe09b0`.
- Vsmart Star 5 · MediaTek Helio G35 · RAM 3 GB / 32 GB · 2,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `24424945d6392ea89caf5c6e1104a3eceb4db45e4027dd957aa35734fa8fda93`.

### Viettel · Smartphone 2-5M (OPPO, Nokia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 78; review/sản phẩm: 7190.36; ứng viên đủ điều kiện: 189.
- Vsmart Live 4 · Snapdragon 675 · RAM 6 GB / 64 GB · 4,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `05280a134235847aaabcd276ebd60df76b4c4c27db2d133c14220da707d31a42`.
- Vsmart Live · Snapdragon 675 · RAM 6 GB / 64 GB · 3,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b6b874bbe06dd0d26bd670f287d6651dc78d0b4714cdbe3c336cd8842b61fe4c`.
- Nokia 2.4 · Helio P22 · RAM 2 GB / 32 GB · 2,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `79c3e078d0028c4845f7f2095c7c54b6b3c252b1be845829e5a4f81300a550b9`.
- Nokia C20 · Spreadtrum SC9863A · RAM 2 GB / 32 GB · 2,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3b810f479294aed37167f0a4ac96ca51ed9ed884a7c285c789866cc0cabe09b0`.
- Vsmart Star 5 · MediaTek Helio G35 · RAM 3 GB / 32 GB · 2,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `24424945d6392ea89caf5c6e1104a3eceb4db45e4027dd957aa35734fa8fda93`.

### FPT · Smartphone 2-5M (OPPO, Nokia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 78; review/sản phẩm: 7190.36; ứng viên đủ điều kiện: 189.
- Vsmart Live 4 · Snapdragon 675 · RAM 6 GB / 64 GB · 4,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `05280a134235847aaabcd276ebd60df76b4c4c27db2d133c14220da707d31a42`.
- Vsmart Live · Snapdragon 675 · RAM 6 GB / 64 GB · 3,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b6b874bbe06dd0d26bd670f287d6651dc78d0b4714cdbe3c336cd8842b61fe4c`.
- Nokia 2.4 · Helio P22 · RAM 2 GB / 32 GB · 2,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `79c3e078d0028c4845f7f2095c7c54b6b3c252b1be845829e5a4f81300a550b9`.
- Nokia C20 · Spreadtrum SC9863A · RAM 2 GB / 32 GB · 2,490,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `3b810f479294aed37167f0a4ac96ca51ed9ed884a7c285c789866cc0cabe09b0`.
- Vsmart Star 5 · MediaTek Helio G35 · RAM 3 GB / 32 GB · 2,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `24424945d6392ea89caf5c6e1104a3eceb4db45e4027dd957aa35734fa8fda93`.

### Hoàng Hà · Smartphone 4-5M (Nubia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 211.71; ứng viên đủ điều kiện: 5.
- Nubia Neo 2 · Unisoc T820 · RAM 8 GB / 256 GB · 4,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `194ce51c765e2c0c5b3e4ae3c4174d271c8e75fd7b01edaa5cbb8f21a861fa8a`.
- Nubia Neo · Unisoc T820 · RAM 8 GB / 256 GB · 3,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `13c621ecb02f2fc26706f718216409b9310c3ac20a929efdf7fb348bbec4b394`.

### Viettel · Smartphone 4-5M (Nubia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 6; review/sản phẩm: 211.71; ứng viên đủ điều kiện: 5.
- Nubia Neo 2 · Unisoc T820 · RAM 8 GB / 256 GB · 4,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `194ce51c765e2c0c5b3e4ae3c4174d271c8e75fd7b01edaa5cbb8f21a861fa8a`.
- Nubia Neo · Unisoc T820 · RAM 8 GB / 256 GB · 3,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `13c621ecb02f2fc26706f718216409b9310c3ac20a929efdf7fb348bbec4b394`.

### Viettel · Smartphone 2-2M (Xiaomi, TCL)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 19.80; ứng viên đủ điều kiện: 8.
- Xiaomi Redmi 9A · Helio G25 · RAM 2 GB / 32 GB · 1,850,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4260b76edc227729427e03fc54b93ae76209c07524212fcb66f8e049f2151575`.
- Xiaomi Redmi 10A · Helio G25 · RAM 2 GB / 32 GB · 1,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `08f900c839cc4896efe41b16cc7521c96a7aec58f02767fd1dc7a24ace7171b2`.
- TCL 406S · Helio G25 · RAM 4 GB / 64 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b0227672e8519cb8fe269265592fbc968e9ce32ae3a83869ce30a25846b055cf`.

### TGDĐ · Smartphone 2-2M (Xiaomi, TCL)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 19.80; ứng viên đủ điều kiện: 8.
- Xiaomi Redmi 9A · Helio G25 · RAM 2 GB / 32 GB · 1,850,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4260b76edc227729427e03fc54b93ae76209c07524212fcb66f8e049f2151575`.
- Xiaomi Redmi 10A · Helio G25 · RAM 2 GB / 32 GB · 1,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `08f900c839cc4896efe41b16cc7521c96a7aec58f02767fd1dc7a24ace7171b2`.
- TCL 406S · Helio G25 · RAM 4 GB / 64 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b0227672e8519cb8fe269265592fbc968e9ce32ae3a83869ce30a25846b055cf`.

### FPT · Smartphone 2-2M (Xiaomi, TCL)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 3; review/sản phẩm: 19.80; ứng viên đủ điều kiện: 8.
- Xiaomi Redmi 9A · Helio G25 · RAM 2 GB / 32 GB · 1,850,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4260b76edc227729427e03fc54b93ae76209c07524212fcb66f8e049f2151575`.
- Xiaomi Redmi 10A · Helio G25 · RAM 2 GB / 32 GB · 1,790,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `08f900c839cc4896efe41b16cc7521c96a7aec58f02767fd1dc7a24ace7171b2`.
- TCL 406S · Helio G25 · RAM 4 GB / 64 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `b0227672e8519cb8fe269265592fbc968e9ce32ae3a83869ce30a25846b055cf`.

### FPT · Smartphone 18-37M (Apple, Samsung)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 29; review/sản phẩm: 18.17; ứng viên đủ điều kiện: 73.
- Samsung Galaxy S22 Ultra · Snapdragon 8 Gen 1 · RAM 8 GB / 128 GB · 30,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4b7daf745f29262910c7fb3f30503f99e2ce33bfcf373e5e1ebb7ac52ccf859e`.
- ASUS ROG Phone 2 · Snapdragon 855 Plus · RAM 12 GB / 512 GB · 21,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `fe31a99123603cbe084a87902528f5050abc1699c4e4fd07693e4e35dfbe6d61`.
- Apple iPhone 11 Pro Max · Apple A13 Bionic · RAM 4 GB / 64 GB · 29,000,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0a1f67d235afa6b8a5c620877c5fbf7194f76d0ff3180ccc7bb14466f00d9ca1`.
- Samsung Galaxy S20+ BTS Edition · Exynos 990 · RAM 8 GB / 128 GB · 24,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0d00b6e439a427daf795101ecab095ea0d273291d48e489dc9f522a91242121f`.
- Samsung Galaxy S20+ · Exynos 990 · RAM 8 GB / 128 GB · 23,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `26520b871be7553ff5c80a05f0afa28bc16766a5a2bb8a40e15b94e77695304e`.

### Hoàng Hà · Smartphone 18-37M (Apple, Samsung)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 29; review/sản phẩm: 18.17; ứng viên đủ điều kiện: 73.
- Samsung Galaxy S22 Ultra · Snapdragon 8 Gen 1 · RAM 8 GB / 128 GB · 30,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4b7daf745f29262910c7fb3f30503f99e2ce33bfcf373e5e1ebb7ac52ccf859e`.
- ASUS ROG Phone 2 · Snapdragon 855 Plus · RAM 12 GB / 512 GB · 21,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `fe31a99123603cbe084a87902528f5050abc1699c4e4fd07693e4e35dfbe6d61`.
- Apple iPhone 11 Pro Max · Apple A13 Bionic · RAM 4 GB / 64 GB · 29,000,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0a1f67d235afa6b8a5c620877c5fbf7194f76d0ff3180ccc7bb14466f00d9ca1`.
- Samsung Galaxy S20+ BTS Edition · Exynos 990 · RAM 8 GB / 128 GB · 24,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0d00b6e439a427daf795101ecab095ea0d273291d48e489dc9f522a91242121f`.
- Samsung Galaxy S20+ · Exynos 990 · RAM 8 GB / 128 GB · 23,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `26520b871be7553ff5c80a05f0afa28bc16766a5a2bb8a40e15b94e77695304e`.

### Viettel · Smartphone 18-37M (Apple, Samsung)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 29; review/sản phẩm: 18.17; ứng viên đủ điều kiện: 73.
- Samsung Galaxy S22 Ultra · Snapdragon 8 Gen 1 · RAM 8 GB / 128 GB · 30,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4b7daf745f29262910c7fb3f30503f99e2ce33bfcf373e5e1ebb7ac52ccf859e`.
- ASUS ROG Phone 2 · Snapdragon 855 Plus · RAM 12 GB / 512 GB · 21,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `fe31a99123603cbe084a87902528f5050abc1699c4e4fd07693e4e35dfbe6d61`.
- Apple iPhone 11 Pro Max · Apple A13 Bionic · RAM 4 GB / 64 GB · 29,000,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0a1f67d235afa6b8a5c620877c5fbf7194f76d0ff3180ccc7bb14466f00d9ca1`.
- Samsung Galaxy S20+ BTS Edition · Exynos 990 · RAM 8 GB / 128 GB · 24,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0d00b6e439a427daf795101ecab095ea0d273291d48e489dc9f522a91242121f`.
- Samsung Galaxy S20+ · Exynos 990 · RAM 8 GB / 128 GB · 23,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `26520b871be7553ff5c80a05f0afa28bc16766a5a2bb8a40e15b94e77695304e`.

### TGDĐ · Smartphone 18-37M (Apple, Samsung)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 29; review/sản phẩm: 18.17; ứng viên đủ điều kiện: 73.
- Samsung Galaxy S22 Ultra · Snapdragon 8 Gen 1 · RAM 8 GB / 128 GB · 30,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4b7daf745f29262910c7fb3f30503f99e2ce33bfcf373e5e1ebb7ac52ccf859e`.
- ASUS ROG Phone 2 · Snapdragon 855 Plus · RAM 12 GB / 512 GB · 21,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `fe31a99123603cbe084a87902528f5050abc1699c4e4fd07693e4e35dfbe6d61`.
- Apple iPhone 11 Pro Max · Apple A13 Bionic · RAM 4 GB / 64 GB · 29,000,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0a1f67d235afa6b8a5c620877c5fbf7194f76d0ff3180ccc7bb14466f00d9ca1`.
- Samsung Galaxy S20+ BTS Edition · Exynos 990 · RAM 8 GB / 128 GB · 24,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0d00b6e439a427daf795101ecab095ea0d273291d48e489dc9f522a91242121f`.
- Samsung Galaxy S20+ · Exynos 990 · RAM 8 GB / 128 GB · 23,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `26520b871be7553ff5c80a05f0afa28bc16766a5a2bb8a40e15b94e77695304e`.

### TGDĐ · Smartphone 2-3M (Xiaomi, Nokia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 8.17; ứng viên đủ điều kiện: 8.
- Nokia 2.3 · Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9d38d80291716783a9ba4a39b3d8b10fe5fcbed881948b85f08f4e8c811499a3`.
- Nokia Nokia 2.3 · MediaTek Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `02d5fd0058e9a5f32b4a577f718e484816be3e59f87c17c614fb9eeaf56f1832`.
- Xiaomi Redmi A1 · Helio A22 · RAM 2 GB / 32 GB · 1,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `03faaa9a1454a0860915e24df399bfa21b8d0a59443f7e761429e97e5593b5f7`.
- Nokia Nokia 2.2 · MediaTek Helio A22 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `a832fbb15f287c3200acd529f6a72e2ec2948e4cb0668900837a692f60d4d230`.

### Viettel · Smartphone 2-3M (Xiaomi, Nokia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 8.17; ứng viên đủ điều kiện: 8.
- Nokia 2.3 · Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9d38d80291716783a9ba4a39b3d8b10fe5fcbed881948b85f08f4e8c811499a3`.
- Nokia Nokia 2.3 · MediaTek Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `02d5fd0058e9a5f32b4a577f718e484816be3e59f87c17c614fb9eeaf56f1832`.
- Xiaomi Redmi A1 · Helio A22 · RAM 2 GB / 32 GB · 1,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `03faaa9a1454a0860915e24df399bfa21b8d0a59443f7e761429e97e5593b5f7`.
- Nokia Nokia 2.2 · MediaTek Helio A22 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `a832fbb15f287c3200acd529f6a72e2ec2948e4cb0668900837a692f60d4d230`.

### FPT · Smartphone 2-3M (Xiaomi, Nokia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 8.17; ứng viên đủ điều kiện: 8.
- Nokia 2.3 · Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9d38d80291716783a9ba4a39b3d8b10fe5fcbed881948b85f08f4e8c811499a3`.
- Nokia Nokia 2.3 · MediaTek Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `02d5fd0058e9a5f32b4a577f718e484816be3e59f87c17c614fb9eeaf56f1832`.
- Xiaomi Redmi A1 · Helio A22 · RAM 2 GB / 32 GB · 1,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `03faaa9a1454a0860915e24df399bfa21b8d0a59443f7e761429e97e5593b5f7`.
- Nokia Nokia 2.2 · MediaTek Helio A22 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `a832fbb15f287c3200acd529f6a72e2ec2948e4cb0668900837a692f60d4d230`.

### Hoàng Hà · Smartphone 2-3M (Xiaomi, Nokia)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 5; review/sản phẩm: 8.17; ứng viên đủ điều kiện: 8.
- Nokia 2.3 · Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `9d38d80291716783a9ba4a39b3d8b10fe5fcbed881948b85f08f4e8c811499a3`.
- Nokia Nokia 2.3 · MediaTek Helio A22 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `02d5fd0058e9a5f32b4a577f718e484816be3e59f87c17c614fb9eeaf56f1832`.
- Xiaomi Redmi A1 · Helio A22 · RAM 2 GB / 32 GB · 1,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `03faaa9a1454a0860915e24df399bfa21b8d0a59443f7e761429e97e5593b5f7`.
- Nokia Nokia 2.2 · MediaTek Helio A22 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `a832fbb15f287c3200acd529f6a72e2ec2948e4cb0668900837a692f60d4d230`.

### TGDĐ · Smartphone 1-3M (Nokia, TCL)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 15; review/sản phẩm: 7.47; ứng viên đủ điều kiện: 16.
- Tecno Spark Go 1 · Unisoc T615 · RAM 4 GB / 64 GB · 1,860,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4a1c4eb9f352a3c6cbf3fff9e999b15639ed45114c3fcc72942ce4d1834048cd`.
- Realme C30s · Unisoc SC9863A1 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2463b22c68b79af284d64b6f915ba70b8d65dec43b523286329ee5bb2768caec`.
- ZTE Blade A55 · Unisoc SC9863A1 · RAM 4 GB / 128 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `17644ab373818d7e95068b6ea8493ea1e06267b5cb35317ce87f8e9347c1bb06`.
- TCL 408 · MediaTek MT6762 · RAM 4 GB / 64 GB · 2,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `90dc1b12b8c06c0322e969d98dc94c6df90775871b72e74da2b3057419019df2`.
- Nokia C2 · Spreadtrum SC7731E · RAM 1 GB / 16 GB · 1,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `247ebe33a2fc437455351ddce7953e4e4bf9b7400becca417c9c2df05e90a36b`.

### Viettel · Smartphone 1-3M (Nokia, TCL)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 15; review/sản phẩm: 7.47; ứng viên đủ điều kiện: 16.
- Tecno Spark Go 1 · Unisoc T615 · RAM 4 GB / 64 GB · 1,860,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `4a1c4eb9f352a3c6cbf3fff9e999b15639ed45114c3fcc72942ce4d1834048cd`.
- Realme C30s · Unisoc SC9863A1 · RAM 2 GB / 32 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2463b22c68b79af284d64b6f915ba70b8d65dec43b523286329ee5bb2768caec`.
- ZTE Blade A55 · Unisoc SC9863A1 · RAM 4 GB / 128 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `17644ab373818d7e95068b6ea8493ea1e06267b5cb35317ce87f8e9347c1bb06`.
- TCL 408 · MediaTek MT6762 · RAM 4 GB / 64 GB · 2,290,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `90dc1b12b8c06c0322e969d98dc94c6df90775871b72e74da2b3057419019df2`.
- Nokia C2 · Spreadtrum SC7731E · RAM 1 GB / 16 GB · 1,690,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `247ebe33a2fc437455351ddce7953e4e4bf9b7400becca417c9c2df05e90a36b`.

### FPT · Smartphone 1-5M (Samsung, Xiaomi)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 24; review/sản phẩm: 4.84; ứng viên đủ điều kiện: 34.
- Samsung Galaxy A11 · Snapdragon 450 · RAM 3 GB / 32 GB · 2,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `81c2bc9c835475875909baffed2b0de518a9712821d5aecc365267f9db7f932c`.
- Vsmart Star 3 · Snapdragon 215 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2008f099a4f6f4369069f5f8ea18609f758cdf73336c5ac95f10f92f93543192`.
- Xiaomi Redmi A2 · Helio G36 · RAM 2 GB / 32 GB · 1,590,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0f4460817688e5532f607a78cbcd42e9bcbcba4c7700d30ce7f365229a4ba8a8`.
- Tecno Spark 20C · MTK G36 · RAM 4 GB / 128 GB · 2,300,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `231a5743cb0af1b2084e9d49cdbef123ee814fcfb43c88c9f022935a57d8796b`.
- Samsung Galaxy A01 Core · MT6739WW · RAM 1 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2f2e8a22802101a7ff8ce6f4fd578df56fc4ddeac9a1d276866952141f229249`.

### TGDĐ · Smartphone 1-5M (Samsung, Xiaomi)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 24; review/sản phẩm: 4.84; ứng viên đủ điều kiện: 34.
- Samsung Galaxy A11 · Snapdragon 450 · RAM 3 GB / 32 GB · 2,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `81c2bc9c835475875909baffed2b0de518a9712821d5aecc365267f9db7f932c`.
- Vsmart Star 3 · Snapdragon 215 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2008f099a4f6f4369069f5f8ea18609f758cdf73336c5ac95f10f92f93543192`.
- Xiaomi Redmi A2 · Helio G36 · RAM 2 GB / 32 GB · 1,590,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0f4460817688e5532f607a78cbcd42e9bcbcba4c7700d30ce7f365229a4ba8a8`.
- Tecno Spark 20C · MTK G36 · RAM 4 GB / 128 GB · 2,300,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `231a5743cb0af1b2084e9d49cdbef123ee814fcfb43c88c9f022935a57d8796b`.
- Samsung Galaxy A01 Core · MT6739WW · RAM 1 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2f2e8a22802101a7ff8ce6f4fd578df56fc4ddeac9a1d276866952141f229249`.

### Hoàng Hà · Smartphone 1-5M (Samsung, Xiaomi)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 24; review/sản phẩm: 4.84; ứng viên đủ điều kiện: 34.
- Samsung Galaxy A11 · Snapdragon 450 · RAM 3 GB / 32 GB · 2,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `81c2bc9c835475875909baffed2b0de518a9712821d5aecc365267f9db7f932c`.
- Vsmart Star 3 · Snapdragon 215 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2008f099a4f6f4369069f5f8ea18609f758cdf73336c5ac95f10f92f93543192`.
- Xiaomi Redmi A2 · Helio G36 · RAM 2 GB / 32 GB · 1,590,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0f4460817688e5532f607a78cbcd42e9bcbcba4c7700d30ce7f365229a4ba8a8`.
- Tecno Spark 20C · MTK G36 · RAM 4 GB / 128 GB · 2,300,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `231a5743cb0af1b2084e9d49cdbef123ee814fcfb43c88c9f022935a57d8796b`.
- Samsung Galaxy A01 Core · MT6739WW · RAM 1 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2f2e8a22802101a7ff8ce6f4fd578df56fc4ddeac9a1d276866952141f229249`.

### Viettel · Smartphone 1-5M (Samsung, Xiaomi)

Trạng thái: ready. Khoảng trống được đối chiếu theo dữ liệu khảo sát.
Số dòng máy: 24; review/sản phẩm: 4.84; ứng viên đủ điều kiện: 34.
- Samsung Galaxy A11 · Snapdragon 450 · RAM 3 GB / 32 GB · 2,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `81c2bc9c835475875909baffed2b0de518a9712821d5aecc365267f9db7f932c`.
- Vsmart Star 3 · Snapdragon 215 · RAM 2 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2008f099a4f6f4369069f5f8ea18609f758cdf73336c5ac95f10f92f93543192`.
- Xiaomi Redmi A2 · Helio G36 · RAM 2 GB / 32 GB · 1,590,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `0f4460817688e5532f607a78cbcd42e9bcbcba4c7700d30ce7f365229a4ba8a8`.
- Tecno Spark 20C · MTK G36 · RAM 4 GB / 128 GB · 2,300,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `231a5743cb0af1b2084e9d49cdbef123ee814fcfb43c88c9f022935a57d8796b`.
- Samsung Galaxy A01 Core · MT6739WW · RAM 1 GB / 16 GB · 1,990,000 đ tại CellphoneS. Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát. Nguồn listing: `2f2e8a22802101a7ff8ce6f4fd578df56fc4ddeac9a1d276866952141f229249`.

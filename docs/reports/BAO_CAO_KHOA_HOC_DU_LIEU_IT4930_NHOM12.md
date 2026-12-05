**ĐẠI HỌC BÁCH KHOA HÀ NỘI**  
**TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG**

---

**BÁO CÁO ĐỒ ÁN MÔN HỌC**  
**HỌC PHẦN: IT4930 — NHẬP MÔN KHOA HỌC DỮ LIỆU**

**Đề tài:**  
**XÂY DỰNG HỆ THỐNG TRÍ TUỆ DỮ LIỆU THỊ TRƯỜNG VÀ THẨM ĐỊNH GIÁ HỢP LÝ SẢN PHẨM CÔNG NGHỆ ĐA SÀN THƯƠNG MẠI ĐIỆN TỬ**  
*(E-Commerce Tech Market Intelligence & Fair-Value Pricing Analytics)*

**Giảng viên hướng dẫn:** Nguyễn Văn Sơn  
**Nhóm thực hiện:** Nhóm 12 (8 thành viên)

| STT | Họ và tên | MSSV | Phân hệ phụ trách trong quy trình KHDL | Đóng góp |
| :---: | :--- | :---: | :--- | :---: |
| 1 | Phạm Văn Quyết | 202416331 | Phân tích nghiệp vụ & Thu thập dữ liệu đa nguồn | 12,5% |
| 2 | Hà Đức Anh | 20235001 | Quản trị chất lượng, tích hợp & chuẩn hóa 5 tầng | 12,5% |
| 3 | Hoàng Phúc Hưng | 202416216 | Phân tích khám phá dữ liệu (EDA) & kiểm định thống kê | 12,5% |
| 4 | Nguyễn Chính Minh | 202416293 | Đồ thị cạnh tranh liên sàn, Louvain & khoảng trống thị trường | 12,5% |
| 5 | Đào Duy Anh | 20235000 | Mô hình định giá hưởng lạc Hedonic Fair-Value không rò rỉ | 12,5% |
| 6 | Nguyễn Trịnh Minh Hiếu | 20235078 | Khai phá văn bản đánh giá tiếng Việt — PhoBERT, LDA & ABSA | 12,5% |
| 7 | Nguyễn Tùng Dương | 20230024 | Kiểm toán bất thường danh mục & giá bán đa phương pháp | 12,5% |
| 8 | Lê Trần Anh | 202416112 | Thẩm định 3 chiều, giải thích XAI (SHAP) & Ứng dụng 6 Tab | 12,5% |

**Hà Nội, tháng 12 năm 2026**

# 1. PHÂN TÍCH NGHIỆP VỤ VÀ ĐỊNH HÌNH BÀI TOÁN KHOA HỌC DỮ LIỆU

## 1.1. Bối cảnh thực tế và Động lực triển khai

Thị trường bán lẻ thiết bị công nghệ thông tin — đặc biệt là hai ngành hàng chủ lực **Laptop** và **Điện thoại thông minh (Smartphone)** — tại Việt Nam trên 5 hệ thống phân phối chính hãng hàng đầu (**CellphoneS, Thế Giới Di Động, FPT Shop, Hoàng Hà Mobile và Viettel Store**) có tốc độ tăng trưởng cao nhưng tồn tại sự **bất cân xứng thông tin nghiêm trọng** ở cả phía người tiêu dùng lẫn doanh nghiệp bán lẻ:

- **Ma trận biến thể cấu hình, giá gốc đề xuất của hãng (MSRP) và nhiễu tín hiệu "% giảm giá":** Cùng một dòng sản phẩm nhưng mỗi chuỗi tách thành nhiều mã SKU theo dung lượng RAM, bộ nhớ lưu trữ, đời vi xử lý hoặc màu sắc. Qua kiểm toán thực tế trên **10.316 dòng niêm yết**, có tới **75,0% (7.737 bản ghi)** hiển thị giảm giá so với "giá gốc gạch ngang", với biên độ chiết khấu trung bình phân hóa mạnh giữa các sàn (từ **7,95%** tại FPT Shop đến **20,81%** tại Hoàng Hà Mobile). Khi kiểm định định lượng trên **383 sản phẩm chuẩn bán trùng giữa từ 2 sàn trở lên**, kết quả xác nhận giá gốc gạch ngang chủ yếu xuất phát từ **giá bán lẻ đề xuất của hãng (MSRP/RRP)** lúc ra mắt (**65,3%** khớp trong biên ≤ 2%, riêng Smartphone **81,2%**, trung vị chênh lệch toàn thị trường đúng **0,00%**). Tuy nhiên, do giá bán thực tế trượt giảm mạnh theo vòng đời linh kiện, cộng thêm **24,5% trường hợp (94/383)** các sàn cập nhật mốc giá gạch ngang không đồng bộ (lệch > 5% trên cùng mã sản phẩm) và khác biệt tỷ lệ hiển thị giá gạch giữa các chuỗi (TGDĐ chỉ hiển thị trên 37,3% danh mục toàn sàn), người tiêu dùng phổ thông vẫn không thể chỉ dựa vào con số "% giảm giá" để thẩm định mức giá thực đang hời hay đắt so với giá trị phần cứng hiện hành.
- **Lạm phát đánh giá 5 sao (*Rating Inflation*):** Trên các trang thương mại điện tử, điểm sao trung bình bị lệch cực đoan — tới **84,79% trong số 14.869 bình luận có văn bản là 5 sao** (trung bình **4,56/5,0**), làm che khuất các phàn nàn hậu mãi thực tế về tản nhiệt, thời lượng pin hoặc giao nhận.
- **Nhiễu danh mục và trôi giá theo vòng đời tồn kho (*Lifecycle Price Drift*):** Dữ liệu niêm yết trực tuyến pha trộn giữa máy đang kinh doanh với hàng đã hết tồn kho/ngừng sản xuất lưu giữ mức giá cũ lệch **39,6%–50,9%**, đi kèm các bản ghi lỗi thông số hoặc phụ kiện/máy tính để bàn lẫn vào danh mục thiết bị di động.
- **Điểm mù cạnh tranh liên sàn của nhà quản trị ngành hàng (B2B):** Do 5 chuỗi không dùng chung mã SKU công khai (GTIN/EAN), bộ phận quản trị ngành hàng (*Category Management*) thiếu công cụ định lượng để đo độ trùng lặp danh mục, xác định vị thế giá rẻ và phát hiện các phân khúc cấu hình đang bị bỏ trống.

Xuất phát từ thực tế đó, Nhóm 12 triển khai hệ thống **Trí tuệ Dữ liệu Thị trường & Thẩm định Giá Hợp lý Đa sàn** theo trọn vẹn chu trình Khoa học Dữ liệu của học phần IT4930.

## 1.2. Phát biểu Hệ bài toán theo Chu trình Khoa học Dữ liệu

Dự án không thu hẹp phạm vi thành một bài toán dự đoán giá đơn lẻ, mà triển khai một quy trình Khoa học Dữ liệu khép kín (*End-to-End Data Science Lifecycle*) xoay quanh **4 trụ cột phân tích liên hoàn**:

1. **Trụ cột 1 — Quản trị Dữ liệu Đa nguồn & Khám phá Quy luật Thị trường (Phần 3–5):** Thu thập dữ liệu thô bất biến từ 5 sàn, xây dựng kho dữ liệu hình sao (*Star Schema*) 5 tầng theo nguyên lý *flag-don't-drop*, kiểm định cơ chế chiết khấu so với MSRP của hãng, cơ chế khuyết dữ liệu theo ngành hàng, các yếu tố phần cứng thực sự chi phối giá bán và hiệu ứng trôi giá tồn kho.
2. **Trụ cột 2 — Khai phá Cấu trúc Mạng lưới Cạnh tranh & Khoảng trống Thị trường (Phần 6):** Đồng nhất thực thể sản phẩm chuẩn hóa liên sàn (*Cross-Retailer Entity Resolution*), dựng đồ thị hai phía *Nhà bán lẻ – Sản phẩm* và đồ thị tương đồng hiệu năng, đo ma trận trùng lặp Jaccard, phân khúc cộng đồng Louvain và phát hiện các khoảng trống cạnh tranh (*Structural Holes*).
3. **Trụ cột 3 — Khai phá Tiếng nói Khách hàng & Kiểm toán Bất thường Danh mục (Phần 8–9):** Ứng dụng xử lý ngôn ngữ tự nhiên tiếng Việt (*PhoBERT*, *LDA*, *ABSA*) để giải mã điểm đau khách hàng sau lớp vỏ 5 sao; kết hợp quy tắc miền vật lý, khoảng tứ phân vị *Log-IQR* và *Isolation Forest* để phân tách chính xác lỗi dữ liệu/sai danh mục khỏi nhóm siêu phẩm flagship hợp lệ.
4. **Trụ cột 4 — Thẩm định Giá trị Hợp lý theo Cấu hình & Hỗ trợ Quyết định Giải thích được (Phần 7 & 10):** Dựa trên **Lý thuyết Định giá Hưởng lạc (*Hedonic Price Theory* — Rosen, 1974)**, mô hình ước lượng giá trị nội tại hợp lý *Giá hợp lý(x)* từ tổ hợp cấu hình phần cứng, điểm chuẩn hiệu năng, độ phủ thị trường và cảm xúc thương hiệu để đối chiếu với giá bán thực tế theo công thức: **ΔP(i) = Giá niêm yết(i) − Giá hợp lý(x)**, đi kèm giải thích cộng tính trực quan bằng tiền VNĐ (*TreeSHAP*).

## 1.3. Đối tượng sử dụng, Đầu vào – Đầu ra và Kịch bản ứng dụng

Hệ thống đầu cuối (*src/evaluation_demo/app.py*) được thiết kế gồm **6 Tab nghiệp vụ** (hỗ trợ nút chuyển đổi chế độ Sáng/Tối) hướng trực tiếp tới **4 nhóm đối tượng người dùng cụ thể** với chức năng và giá trị định lượng rõ ràng:

- **Đối tượng 1 — Người tiêu dùng cá nhân mua sắm thiết bị mới (B2C Individual Buyer):**
  - *Chức năng cụ thể:* Sử dụng **Tab 4 (Chế độ 1 — Thẩm định SKU thực tế)** chọn trực tiếp 1 trong **8.132 SKU** đang niêm yết trên 5 sàn, kết hợp **Tab 3 (Tiếng nói khách hàng)** và **Tab 1 (Quy luật giá)**.
  - *Đầu ra & Ý nghĩa thực tiễn:* Nhận phiếu thẩm định đối chiếu **Giá niêm yết thực tế** với **Giá hợp lý theo cấu hình** kèm biên sai số ±MdAPE, kết luận *Giá hời / Hợp lý / Cao hơn mặt bằng cấu hình*, biểu đồ phân rã từng triệu VNĐ (*SHAP VNĐ*), bảng **5 máy tương đương cùng phân khúc** liên sàn và cảnh báo điểm đau hậu mãi thực tế (như **21,7% phàn nàn nóng máy/tản nhiệt** bị che lấp dưới 84,79% đánh giá 5 sao) — giúp người mua tránh bẫy "% giảm giá" so với MSRP cũ và thông số quảng cáo bão hòa (pin 5.000 mAh, camera 108 MP).
- **Đối tượng 2 — Đơn vị thu mua, trao đổi thiết bị cũ / Trade-in (C2B Re-commerce Appraiser):**
  - *Chức năng cụ thể:* Sử dụng **Tab 4 (Chế độ 1 & Chế độ 2)** với cơ chế tự động nhận diện trạng thái vòng đời (*Đang mở bán* vs. *Ngừng kinh doanh/EOL*) và tra cứu điểm chuẩn CPU/GPU thực tế.
  - *Đầu ra & Ý nghĩa thực tiễn:* Tách bạch hiệu ứng trôi giá tồn kho (+39,6% ở Laptop, +50,9% ở Smartphone) để định giá thu hồi máy đời cũ sát giá trị linh kiện hiện hành (ví dụ định giá dòng máy ngừng kinh doanh *ASUS D415DA* ở **8,68 triệu VNĐ**, sát giá thực 8,99 triệu thay vì áp nhầm mặt bằng máy thế hệ mới 13,35 triệu).
- **Đối tượng 3 — Quản trị ngành hàng & Bộ phận nhập hàng bán lẻ (B2B Category & Merchandising Manager):**
  - *Chức năng cụ thể:* Sử dụng **Tab 2 (Cơ hội kinh doanh)** lọc theo nhà bán lẻ mục tiêu, ngành hàng, khoảng giá và **Tab 4 (Chế độ 2 — Mô phỏng định giá SKU mới)** tích hợp **khóa tương thích phần cứng theo tầng** (*Cascading Compatibility Constraints*) và cảnh báo ngoại suy có điều kiện (*Conditional OOD*).
  - *Đầu ra & Ý nghĩa thực tiễn:* Nắm bắt vị thế giá (*Win Rate*, độ trùng lặp *Jaccard*), khai thác **94 khoảng trống thị trường** cùng các phân khúc cầu cao (*Hot Score ≥ 75*) để chọn Top-K dòng máy ứng viên đủ bằng chứng cấu hình (*Fit Score ≥ 70/100*) kèm giá ghi nhận tại nguồn đối thủ, đồng thời ước lượng khung giá niêm yết an toàn trước khi nhập kho mà không lo tổ hợp phi vật lý (như chọn hãng Apple với chip Snapdragon hoặc card rời RTX).
- **Đối tượng 4 — Chuyên viên kiểm toán dữ liệu danh mục & vận hành sàn (B2B Catalog Hygiene & Pricing Auditor):**
  - *Chức năng cụ thể:* Sử dụng **Tab 5 (Kiểm toán bất thường)** và **Tab 6 (Kiểm toán Top-20 ca lệch lớn nhất)** để tra cứu, lọc theo sàn và nhóm hành động trên toàn bộ 10.316 bản ghi.
  - *Đầu ra & Ý nghĩa thực tiễn:* Tập trung xử lý đúng **715 bản ghi gắn cờ (6,93%)** đã được phân loại sẵn thành 4 hành động nghiệp vụ (tách riêng 401 phụ kiện/máy bàn gắn nhầm danh mục và 93 lỗi bóc tách thông số khỏi 65 siêu phẩm flagship hợp lệ và 156 ca lệch giá khuyến mãi/tồn kho), giúp tiết kiệm trên **93% khối lượng rà soát thủ công** và ngăn xóa nhầm sản phẩm cao cấp.

## 1.4. Phạm vi và Nguyên tắc triển khai

- **Phạm vi dữ liệu:** Hai ngành hàng **Laptop (4.874 bản ghi)** và **Smartphone (5.442 bản ghi)** cùng **15.805 đánh giá người dùng** thu thập từ 5 chuỗi bán lẻ chính hãng lớn nhất Việt Nam.
- **Đạo đức và kỷ luật kỹ thuật thu thập:** Tuân thủ *robots.txt*, điều tiết tốc độ request (*AutoThrottle*), khóa tiến trình nguyên tử (*RunnerLock*), không thu thập dữ liệu định danh cá nhân nhạy cảm và lưu trữ tầng raw bất biến (*Immutable JSONL*).
- **Nguyên tắc chống rò rỉ dữ liệu (*Zero Data Leakage*):** Chia tập huấn luyện/kiểm thử theo cụm sản phẩm cha (*source_parent_id*), loại bỏ hoàn toàn các trường chứa thông tin nhãn giá (*original_price_vnd*, *discount_rate*, cụm Louvain có giá, cờ kiểm toán bất thường) khỏi tập đặc trưng đầu vào, và chỉ ước lượng thống kê điền khuyết/cảm xúc tiên nghiệm trên tập huấn luyện.

# 2. KHẢO SÁT CÔNG TRÌNH KHOA HỌC, BỘ DỮ LIỆU VÀ GIẢI PHÁP KỸ THUẬT

## 2.1. Cơ sở lý thuyết và Các công trình khoa học liên quan

1. **Lý thuyết Định giá Hưởng lạc (*Hedonic Price Theory* — Rosen, 1974):** Nền tảng kinh tế lượng chứng minh giá trị của hàng hóa công nghệ dị biệt được cấu thành từ tổng giá ẩn của các thuộc tính cấu thành (vi xử lý, bộ nhớ, màn hình, thương hiệu). Đây là cơ sở học thuật để dự án định vị mô hình hồi quy như một công cụ thẩm định giá trị cấu hình tham chiếu thay vì dự báo chuỗi thời gian.
2. **Quản trị Chất lượng Dữ liệu 6 Chiều (Wang & Strong, 1996):** Đánh giá dữ liệu theo *Tính đầy đủ, Tính chính xác, Tính nhất quán, Tính hợp lệ, Tính duy nhất* và *Khả năng truy nguyên* — trực tiếp dẫn dắt thiết kế kho 5 tầng *flag-don't-drop* và hệ thống kiểm toán bất thường đa tầng.
3. **Phân tích Đồ thị Hai phía & Phát hiện Cộng đồng Louvain (Blondel et al., 2008):** Biểu diễn mạng lưới *Nhà bán lẻ – Sản phẩm* và *Sản phẩm – Sản phẩm* theo hiệu năng/giá để tối ưu hóa chỉ số Modularity, phát hiện các phân khúc tự nhiên và các lỗ hổng cấu trúc (*Structural Holes*).
4. **Mô hình Ngôn ngữ Tiếng Việt PhoBERT (Nguyen & Nguyen, 2020) & LDA (Blei et al., 2003):** Vượt qua hạn chế của từ điển cảm xúc tĩnh trước ngôn ngữ bình luận thương mại điện tử giàu từ lóng, viết tắt và phủ định tiếng Việt.
5. **Isolation Forest (Liu et al., 2008) & Giải thích Cộng tính TreeSHAP (Lundberg & Lee, 2017):** Cô lập các tổ hợp cấu hình–giá bất thường mà không đòi hỏi giả định phân phối chuẩn đa biến, đồng thời quy đổi minh bạch đóng góp của từng đặc trưng về đơn vị tiền tệ VNĐ.

## 2.2. Khảo sát bộ dữ liệu công khai và Động lực tự thu thập dữ liệu Việt Nam

Các bộ dữ liệu công khai phổ biến như *Kaggle Laptop Price Dataset* (~1.300 mẫu) hay *Amazon Electronics Reviews* tồn tại hai rào cản nghiêm trọng:

1. **Lạc hậu thế hệ phần cứng:** Chủ yếu ghi nhận cấu hình giai đoạn 2018–2021 (Intel Gen 8–10, ổ HDD, RAM 4–8 GB), thiếu vắng các nền tảng hiện hành như Apple Silicon M-series, Intel Core Ultra, Snapdragon 8 Gen 3 hay Apple A18/A19/A20.
2. **Lệch miền thị trường (*Market Domain Shift*):** Giá niêm yết USD/EUR không phản ánh thuế, bảo hành chính hãng VN/A, mặt bằng giá đề xuất MSRP và ngôn ngữ đánh giá tiếng Việt của 5 chuỗi bán lẻ nội địa. Vì vậy, việc tự xây dựng hệ thống thu thập dữ liệu thực địa tại Việt Nam là bắt buộc.

## 2.3. Tổng quan lựa chọn công cụ và giải pháp theo 8 phân hệ KHDL

| Khâu trong quy trình KHDL | Công cụ & Giải pháp kỹ thuật lựa chọn | Lý do lựa chọn phù hợp thực tế |
| :--- | :--- | :--- |
| 1. Phân tích nghiệp vụ & Thu thập | Python *Scrapy*, khai thác linh hoạt GraphQL / REST API / JSON-LD / SSR HTML, *JSONL* bất biến, *RunnerLock* | Thích ứng 5 kiến trúc web khác nhau nhưng bảo đảm một hợp đồng dữ liệu thô thống nhất và truy vết 100%. |
| 2. Quản trị & Tích hợp dữ liệu | Pipeline 5 tầng (*raw → staging → silver_v2 → gold_v2 → processed*), Star Schema 5 bảng, 14 Quality Gates | Bảo toàn 100% dòng gốc (*flag-don't-drop*), tránh điền khuyết mù quáng và ngăn nhân bản dòng khi nối review. |
| 3. Khám phá & Kiểm định (EDA) | *Pandas*, *SciPy*, *Seaborn/Matplotlib*, biến đổi logarithm, Spearman ρ, Kruskal-Wallis H, Mann-Whitney U, VIF | Phân phối giá lệch phải rất mạnh (Skewness tới +7,38), đòi hỏi thống kê phi tham số và thang log. |
| 4. Đồ thị Thị trường & Khoảng trống | Chuẩn hóa thông số LLM có cache, điểm chuẩn Notebookcheck, SHA-256 7 trường, *NetworkX*, *Louvain*, *PyVis* | Khắc phục việc thiếu mã SKU chung liên sàn, lượng hóa Jaccard và phát hiện điểm mù nhập hàng theo hiệu năng thật. |
| 5. Khai phá Văn bản (NLP) | Tiền xử lý tiếng Việt 7 bước (79 quy tắc teencode + 26 cụm đa nghĩa), *TF-IDF* đối sánh *PhoBERT*, *LDA*, *ABSA* | Giải mã điểm đau kỹ thuật sau 84,79% đánh giá 5 sao và xử lý an toàn 73,10% sản phẩm Cold-Start. |
| 6. Kiểm toán Bất thường | Tổ hợp 3 tầng: Rule-based miền vật lý + *Log-IQR* theo hãng + *Isolation Forest* (300 cây), tách 4 *anomaly_type* | Phân tách rạch ròi lỗi dữ liệu/phụ kiện khỏi 65 siêu phẩm flagship hợp lệ để không xóa nhầm dữ liệu quý. |
| 7. Mô hình Định giá Hợp lý | *HardwareFeatureEngineer* không rò rỉ, biến đổi mục tiêu *ln(1 + Giá)*, *GroupShuffleSplit*, *Ridge/RF/LightGBM* | Xây dựng thước đo Fair-Value độc lập cho Laptop và Smartphone với 4 chốt chặn chống rò rỉ dữ liệu. |
| 8. Thẩm định, XAI & Ứng dụng | Đánh giá 3 chiều (Accuracy–Efficiency–Robustness), Ablation S1–S5, *TreeSHAP* VNĐ gộp nhóm, *Streamlit* 6 Tab (Sáng/Tối), *pytest* | Hợp nhất trọn vẹn tri thức 7 phân hệ thượng nguồn thành công cụ quyết định trực quan cho B2C/B2B, kiểm chứng bằng **436 kiểm thử tự động** đạt chuẩn. |

# 3. THU THẬP DỮ LIỆU ĐA NGUỒN BẤT BIẾN (Phạm Văn Quyết — 202416331)

## 3.1. Mục tiêu, Phạm vi và Vai trò trong quy trình Khoa học Dữ liệu

Phân hệ Thu thập dữ liệu thực hiện hai nhiệm vụ nền tảng: (i) cùng nhóm định hình bài toán nghiệp vụ Khoa học Dữ liệu cho thị trường bán lẻ công nghệ Việt Nam; và (ii) xây dựng hệ thống **Web Crawling & Data Acquisition** thu thập đầy đủ dữ liệu sản phẩm và đánh giá khách hàng cho hai danh mục **Laptop** và **Smartphone** trên đủ **5 nguồn dữ liệu** (*CellphoneS, Thế Giới Di Động, FPT Shop, Hoàng Hà Mobile, Viettel Store*). Tầng thu thập chỉ bảo toàn nguyên bản dữ liệu thô (hậu tố *_raw*), tuyệt đối không ép kiểu hay sửa đổi giá trị gốc nhằm bảo đảm tính truy nguyên.

## 3.2. Kiến trúc hệ thống thu thập thích ứng theo từng nguồn

Hệ thống được xây dựng bằng Python và *Scrapy*, điều phối tập trung qua *crawler/run_crawler.py* (*SOURCE_REGISTRY*) với mô hình *base_spider* dùng chung và các spider chuyên biệt thích ứng từng kiến trúc website:

- **CellphoneS:** Khai thác API *GraphQL* cho cả danh mục lẫn đánh giá; xử lý tường minh cây quan hệ giữa sản phẩm cha và các biến thể màu sắc/cấu hình con.
- **Thế Giới Di Động (TGDĐ):** Kết hợp API phân trang danh mục, trang chi tiết thông số kỹ thuật và API đánh giá riêng.
- **FPT Shop:** Khai thác API tìm kiếm/danh mục kết hợp trang chi tiết và cấu trúc *JSON-LD*.
- **Viettel Store:** Truy vấn các endpoint *AJAX* danh mục kết hợp phân tích DOM HTML cho thông số và bình luận.
- **Hoàng Hà Mobile:** Phân tích HTML *SSR* kết hợp *JSON-LD*, thiết kế bộ lọc ngữ nghĩa giá chuyên biệt tách đúng giá bán thẳng khỏi giá hội viên (*Member*), giá trả góp hoặc giá phụ kiện mua kèm.

## 3.3. Hợp đồng Dữ liệu Thô và Cơ chế Đảm bảo An toàn

Mọi bản ghi đều được chuẩn hóa theo hai hợp đồng bất biến lưu dưới dạng **JSON Lines (*.jsonl*)** kèm toàn bộ *raw_payload*: **Product Raw Contract (25 trường)** và **Review Raw Contract (19 trường)** (gồm *source, category, product_id_raw, product_name_raw, product_url_raw, variant_sku_raw, price_raw, original_price_raw, brand_raw, rating_raw, review_count_raw, attributes_raw, raw_payload*, ...). Hệ thống tích hợp 5 lớp bảo vệ: *Pagination guard* chống vòng lặp vô hạn, *Deduplication guard* loại request/item trùng, *AutoThrottle & Retry*, *RunnerLock* ngăn ghi đè đồng thời và *Immutable Snapshot* (bắt buộc truyền tường minh tham số *source* khi sinh đường dẫn snapshot).

## 3.4. Kết quả thu thập và Phát hiện rút ra ngay từ tầng Raw

Toàn bộ tệp thu thập đạt **100% PASS** kiểm định hợp đồng (**25/25** trường sản phẩm và **19/19** trường đánh giá):

| Nguồn bán lẻ | Laptop (Listings) | Smartphone (Listings) | Tổng Listings | Tỷ trọng | Laptop (Reviews) | Smartphone (Reviews) | Tổng Reviews |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CellphoneS** | 3.912 | 3.935 | **7.847** | 76,07% | 1.898 | 9.296 | **11.194** |
| **Thế Giới Di Động** | 490 | 707 | **1.197** | 11,60% | 99 | 2.329 | **2.428** |
| **FPT Shop** | 356 | 464 | **820** | 7,95% | 602 | 1.092 | **1.694** |
| **Hoàng Hà Mobile** | 93 | 192 | **285** | 2,76% | 0 | 0 | **0** |
| **Viettel Store** | 23 | 144 | **167** | 1,62% | 63 | 426 | **489** |
| **Tổng 5 sàn** | **4.874** | **5.442** | **10.316** | **100,00%** | **2.662** | **13.143** | **15.805** |

**Phát hiện quan trọng bàn giao cho hạ nguồn:**
- **Giải mã tỷ trọng 76,07% của CellphoneS:** Không phản ánh quy mô cửa hàng lớn gấp 7 lần TGDĐ, mà do **kiến trúc quản lý danh mục web**: CellphoneS tách URL riêng theo từng màu sắc/cấu hình và giữ lại trang sản phẩm đã hết kho để duy trì SEO, trong khi TGDĐ và FPT Shop gộp biến thể và ẩn nhanh mẫu ngừng kinh doanh.
- **Bất đối xứng dữ liệu đánh giá:** Smartphone thu hút lượng bình luận gấp gần 5 lần Laptop (**13.143** so với **2.662**); Hoàng Hà Mobile không công khai API review văn bản (**0** review) còn Viettel Store có **489** bản ghi chỉ lưu sao metadata — đặt nền tảng thiết kế cơ chế xử lý *Cold-Start* ở Phần 8.
- **Ý nghĩa công việc đối với chu trình KHDL & người dùng:** Cung cấp bộ dữ liệu thực địa chính hãng cập nhật tại Việt Nam (khảo sát 14/10–17/10/2026) thay thế các bộ dữ liệu quốc tế lạc hậu thế hệ, đồng thời bảo toàn nguyên vẹn 100% bằng chứng gốc (*raw_payload*) để các phân hệ hạ nguồn truy nguyên giá ghi nhận tại nguồn và kiểm toán sai lệch niêm yết.

# 4. QUẢN TRỊ CHẤT LƯỢNG, TÍCH HỢP VÀ CHUẨN HÓA DỮ LIỆU ĐA TẦNG (Hà Đức Anh — 20235001)

## 4.1. Mục tiêu và Thách thức dữ liệu thực tế

Nhận bàn giao **10.316 bản ghi sản phẩm** và **15.805 bản ghi đánh giá** từ khâu thu thập, dữ liệu thô bộc lộ đầy đủ đặc thù của dữ liệu thương mại điện tử đa nguồn: giá bán lúc là số nguyên, lúc là chuỗi tiền tệ *"24.990.000 ₫"*, lúc bằng 0 ("Liên hệ"); thông số kỹ thuật nằm lộn xộn trong JSON tiếng Việt không chuẩn hóa; và giá trị *rating_raw = 0* được dùng như mã báo thiếu (*sentinel value*). Phân hệ Quản trị & Chuẩn hóa dữ liệu xây dựng quy trình theo chuẩn kho dữ liệu (*Data Warehousing*) nhằm bảo đảm dữ liệu sạch, đồng nhất và có kiểm toán chất lượng cho toàn bộ các phân hệ phân tích và ứng dụng.

## 4.2. Kiến trúc Pipeline 5 tầng và Nguyên lý Flag-Don't-Drop

Pipeline tự động hóa gồm **11 bước** (*src/preprocessing/*) biến đổi tuần tự qua 5 tầng:

*data/raw/ → staging/ → silver_v2/ → gold_v2/ → processed/*

Xuyên suốt 5 tầng là nguyên lý **"Không xóa dòng — Chỉ gắn cờ kiểm toán" (*Flag-Don't-Drop*)**: mọi bản ghi thiếu giá (*is_price_missing*), lỗi parse (*price_parse_status*) hay chưa có đánh giá (*has_rating*) đều được bảo toàn tại kho trung tâm để các phân hệ hạ nguồn tự chủ động lọc đúng theo mục tiêu nghiên cứu mà không mất dấu vết mẫu gốc.

## 4.3. Làm sạch và Chuẩn hóa ngữ nghĩa (Tầng Silver v2)

- **Chuẩn hóa giá theo hợp đồng từng nguồn:** Chuyển đổi về số thực VNĐ (*price_vnd*, *original_price_vnd*); giá bằng 0 được giữ nguyên kèm cờ *is_price_missing = True*.
- **Bóc tách 14 thông số phần cứng từ *attributes_raw*:** Dùng biểu thức chính quy (*Regex*) và bảng ánh xạ có bảo vệ chống nhiễu (chặn chuỗi tiền tệ VNĐ lọt vào *network_type_norm*, lọc nhiễu gam màu *% sRGB* khỏi *color_norm*), giữ giá trị khuyết (*null*) khi không thể bóc tách chắc chắn (tuyệt đối không tự điền khuyết ở tầng nền).

| Nhóm thuộc tính | Các trường chuẩn hóa tại tầng Silver v2 | Ví dụ giá trị chuẩn hóa |
| :--- | :--- | :--- |
| Bộ nhớ & Lưu trữ | *installed_ram_gb, max_ram_gb, storage_gb* | 16, 32, 512 |
| Vi xử lý & Đồ họa | *cpu_norm, gpu_norm* | Intel Core i5-1235U, NVIDIA RTX 3050 |
| Pin & Nguồn sạc | *battery_mah, battery_wh, charger_watt* | 4500, 57.5, 65 |
| Màn hình & Camera | *screen_size_inch, display_type_norm, camera_mp* | 15.6, IPS, 50 |
| Hệ thống & Kết nối | *operating_system_norm, network_type_norm, color_norm* | Windows 11, 5G, Xanh Dương |

- **Chuẩn hóa thương hiệu, trạng thái kho và điểm sao:** Ánh xạ *brand_norm* (ví dụ *"Asus"* / *"ASUS"* → *"ASUS"*), chuẩn hóa *availability_status*, và tách bạch *rating_raw = 0* thành *rating_norm = null* kèm *has_rating = False* để không kéo tụt điểm sao sản phẩm mới.

## 4.4. Tích hợp Star Schema (Tầng Gold v2) và Kiểm soát chất lượng

Pipeline thiết lập khóa tích hợp sản phẩm cha theo từng sàn ***source_parent_id*** nhằm phân biệt hạt độ **Biến thể niêm yết (10.316)** với **Sản phẩm cha (7.051)**, ngăn lỗi nhân bản tích Đề-các lên tới **45.651 dòng** khi nối bảng đánh giá. Đồng thời, tệp ánh xạ *data/processed/listing_id_crosswalk.csv* (**10.316 dòng**) đồng bộ tuyệt đối khóa *listing_record_id* xuyên suốt toàn bộ quy trình.

| Bảng tầng Gold v2 | Số dòng | Số cột | Vai trò trong Kho dữ liệu Hình sao |
| :--- | :---: | :---: | :--- |
| *fact_listings* | 10.316 | 81 | Bảng sự kiện sản phẩm đầy đủ kèm toàn bộ cờ kiểm toán |
| *fact_listings_features* | 10.316 | 31 | Khung nhìn đặc trưng chuẩn hóa phục vụ phân tích & định giá |
| *fact_reviews* | 15.805 | 40 | Bảng sự kiện đánh giá khách hàng đã chuẩn hóa |
| *dim_source_parents* | 7.051 | 11 | Bảng chiều sản phẩm cha theo nguồn & ngành hàng |
| *fact_review_replies* | 108 | 23 | Bảng phản hồi của quản trị viên / cửa hàng |

**Kết quả kiểm toán chất lượng & Ý nghĩa công việc:** **14/14 cổng kiểm soát chất lượng tự động (Quality Gates)** tại giai đoạn S9 đạt **PASS** — bảo toàn 100% số dòng gốc qua các tầng, 0 bản ghi trùng khóa *listing_record_id* và *review_record_id*, chuẩn miền giá trị *rating_normalized* thuộc khoảng (0; 5], 0 mâu thuẫn giữa *rating_norm* và *has_rating*, 100% khớp khóa liên kết giữa *fact_listings_features* với *fact_listings*. Đầu ra bàn giao tại *data/processed/products_processed.jsonl* (**10.316 dòng**) và *data/processed/reviews_processed.jsonl* (**15.805 dòng**) đóng vai trò "nguồn sự thật duy nhất" (*Single Source of Truth*) kết nối xuyên suốt 6 phân hệ hạ nguồn, ngăn chặn triệt để lỗi nhân bản dòng và bảo toàn cấu trúc khuyết thực tế để mô hình hóa không thiên lệch.

# 5. PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA) VÀ QUY LUẬT GIÁ THỊ TRƯỜNG (Hoàng Phúc Hưng — 202416216)

## 5.1. Mục tiêu, Dữ liệu đầu vào và Phương pháp kiểm định

Phân hệ Khám phá dữ liệu (EDA) thực hiện phân tích tự động hóa trên toàn bộ **10.316 bản ghi** (*src/eda/scripts/reproduce_all.py*), xuất bản **5 Jupyter Notebooks, 36 bảng thống kê CSV và 15 biểu đồ chuẩn 300 DPI**. Do phân phối giá bán lẻ công nghệ lệch phải rất mạnh, quy trình kết hợp thống kê bền vững (Trung vị, IQR, Skewness, Kurtosis), phép biến đổi *log₁₀(Giá)* và *ln(1 + Giá)*, tương quan thứ hạng **Spearman (ρ)**, kiểm định phi tham số **Kruskal-Wallis (H)**, **ANOVA (F)** trên thang log, **Mann-Whitney U** và kiểm toán đa cộng tuyến **VIF**.

## 5.2. Các phát hiện định lượng trọng tâm theo khung Nghiệp vụ → Bằng chứng → Quyết định

1. **Cấu trúc thị phần tập trung ở Laptop nhưng phân mảnh ở Smartphone:**
   - Ở mảng Laptop, **7 thương hiệu đầu** (ASUS 23,88%, Apple 19,72%, Lenovo 15,18%, HP 10,73%, Dell 10,16%, MSI 8,00%, Acer 7,28%) chiếm tới **95,66%** danh mục. Ngược lại ở Smartphone, Top 3 hãng (Samsung 17,92%, Xiaomi 17,42%, Apple 13,27%) chỉ chiếm **48,61%**, phần còn lại phân tán mạnh giữa OPPO, Vivo, Realme, Honor và Tecno.
2. **Phân phối giá lệch phải cực đoan và Quyết định dùng Logarithm:**
   - Trong 10.316 bản ghi có **8.548 bản ghi giá dương hợp lệ** (4.222 Laptop, 4.326 Smartphone) và **1.768 bản ghi thiếu hoặc giá ≤ 0**.
   - Trên thang VNĐ gốc, Laptop có trung vị **26,84 triệu** nhưng trung bình bị kéo lên **32,99 triệu** (Skewness = +2,89, đỉnh 269,99 triệu); Smartphone có trung vị **7,99 triệu** nhưng trung bình vọt lên **13,99 triệu** (Skewness = +7,38, Kurtosis = +170,71). Sau biến đổi *log₁₀*, độ lệch giảm về **+0,29** (Laptop) và **−0,58** (Smartphone), khẳng định bắt buộc dùng trung vị khi báo cáo và dùng thang log cho kiểm toán ngoại lai IQR cũng như mô hình hồi quy định giá.
3. **Bản chất giá gốc gạch ngang (MSRP của hãng) và sự phân hóa mức chiết khấu trên 5 sàn:**
   - Tới **75,0%** sản phẩm hiển thị mức giảm so với giá gốc gạch ngang (trung bình toàn thị trường **11,50%**, trung vị **8,34%**: **Hoàng Hà Mobile 20,81%**, **Viettel Store 14,53%**, **CellphoneS 11,70%**, **TGDĐ 9,05%** và **FPT Shop 7,95%**).
   - **Kiểm định nguồn gốc giá gạch ngang trên 383 sản phẩm chuẩn trùng khớp giữa ≥ 2 sàn:** Trung vị chênh lệch giá gốc gạch ngang giữa các chuỗi đúng bằng **0,00%**, trong đó **59,8% (229/383)** khớp tuyệt đối từng đồng và **65,3% (250/383)** chênh ≤ 2% — riêng Smartphone đạt **75,0%** khớp tuyệt đối và **81,2%** trong biên ≤ 2% (Xiaomi 92,6%, Honor 92,3%, OPPO 83,3%, Samsung 81,8%, Apple 72,1%). Điều này chứng minh **giá gốc gạch ngang về bản chất là giá bán lẻ đề xuất của hãng (MSRP/RRP)** lúc mở bán, và biên độ giảm sâu tại Hoàng Hà Mobile (15,44% trên nhóm đối đầu) chủ yếu bắt nguồn từ việc chuỗi này giữ **giá bán thực tế thấp sát đáy nhất thị trường** (chỉ chênh +0,24% so với đáy, trung vị lệch giá gốc = 0,00%).
   - **Độ lệch cập nhật giữa các sàn (24,5% ngoại lệ):** Dù vậy, vẫn tồn tại **24,5% (94/383)** sản phẩm chuẩn (32,3% Laptop và 13,8% Smartphone; trong đó 8,1% lệch > 15%) có mốc giá gạch ngang lệch nhau > 5% trên **cùng mã sản phẩm nhà sản xuất (MPN)** do các sàn cập nhật bảng giá MSRP không đồng bộ (ví dụ *HONOR X7d 5G 8GB/256GB*: 3 sàn ghi 7,99 triệu vs. 1 sàn ghi 10,49 triệu; *ASUS TUF A15 FA506NCG-HN396W*: 3 sàn ghi 32,99 triệu vs. 37,99 triệu; *Lenovo IdeaPad Slim 3 83RQ002NVN*: 26,49 triệu vs. 28,99 triệu vs. 29,99 triệu). Thêm vào đó, TGDĐ chỉ hiển thị giá gạch ngang trên 37,3% toàn sàn (59,5% nhóm đối đầu so với 82,6%–86,7% ở 4 sàn còn lại). Vì thế, chỉ nhìn "% giảm giá" không đủ cơ sở định lượng để đánh giá đắt hay rẻ.

*Hình 5.1: So sánh phân bố tỷ lệ chiết khấu so với giá gốc gạch ngang (MSRP) trên 5 chuỗi bán lẻ công nghệ tại Việt Nam.*

4. **Cơ chế khuyết dữ liệu cấu trúc theo ngành hàng (*Category-Specific MAR*):**
   - *battery_wh* khuyết **99,94%** ở Smartphone nhưng có ở **40,95%** Laptop; ngược lại *battery_mah* hiện diện ở **75,93%** Smartphone nhưng khuyết **99,45%** Laptop; *gpu_norm* chỉ khuyết **4,80%** ở Laptop nhưng khuyết **69,96%** ở Smartphone. Đây là bằng chứng định lượng bắt buộc **tách đôi hoàn toàn pipeline định giá và kiểm toán cho Laptop và Smartphone**.
5. **Đối lập triết lý định giá Laptop vs. Smartphone và "Ba Nghịch lý Phần cứng":**
   - **Laptop vận hành theo logic "tài sản năng suất":** *installed_ram_gb* dẫn dắt mạnh nhất (**ρ = +0,744**, trung vị giá tăng **5,12 lần** từ 18,99 triệu ở 8 GB lên 97,14 triệu ở ≥ 64 GB), tiếp theo là phân cấp CPU (**H = 2099,48**, Core i9/Ryzen 9 đắt gấp **4,60 lần** Core i3), dung lượng pin Wh (**ρ = +0,665**) và công suất sạc W (**ρ = +0,623**).
   - **Smartphone vận hành theo logic "bậc thang lưu trữ, màn hình & thương hiệu":** *storage_gb* đứng đầu (**ρ = +0,703**, trung vị giá tăng **11,97 lần** từ 3,49 triệu ở ≤ 64 GB lên 41,79 triệu ở ≥ 1 TB); tấm nền **OLED/AMOLED (15,99 triệu) đắt gấp 4,21 lần IPS/LCD (3,80 triệu, F = 2902,99)**; thương hiệu tạo phân hóa sâu (**H = 2335,59**, trung vị Apple 25,49 triệu vs. Samsung 15,84 triệu).
   - **Ba Nghịch lý Phần cứng cảnh báo người mua:** (i) *Pin 5.000 mAh* bão hòa mọi tầm giá (**ρ = +0,036**); (ii) *Số chấm Camera MP* tương quan rất yếu (**ρ = +0,179**) do máy giá rẻ đua 50–108 MP; (iii) *Kích thước màn hình Laptop* tương quan yếu (**ρ = +0,143**) vì Ultrabook/MacBook 13–14 inch đắt ngang hoặc hơn laptop phổ thông 15,6 inch.

*Hình 5.2: Đối lập cấu trúc nhân tố dẫn dắt giá bán giữa Laptop và Smartphone cùng các thông số marketing bão hòa.*

6. **Hiệu ứng "Trôi giá theo vòng đời tồn kho" (*Lifecycle Price Drift*):**
   - Kiểm định Mann-Whitney U khẳng định nhóm hàng đang kinh doanh (*in_stock*) có giá bán cao hơn rõ rệt nhóm đã hết hàng (*out_of_stock*): **+9,50 triệu VNĐ (+39,6%, p = 3,98 × 10⁻³⁷)** ở Laptop và **+3,30 triệu VNĐ (+50,9%, p = 1,02 × 10⁻¹⁷)** ở Smartphone. Do hàng ngừng bán lưu giữ mức giá xả kho của thế hệ linh kiện cũ, biến *is_out_of_stock* trở thành đặc trưng bắt buộc bàn giao cho phân hệ định giá.

*Hình 5.3: So sánh phân phối giá giữa nhóm còn hàng (in_stock) và hết hàng (out_of_stock) minh họa hiện tượng trôi giá tồn kho.*

## 5.3. Kiểm toán Đa cộng tuyến (VIF) và Khuyến nghị chống rò rỉ dữ liệu

Toàn bộ biến số định lượng có **VIF ≤ 1,58 ở Laptop** và **tối đa 2,98 ở Smartphone** (< 5,0), xác nhận không có đa cộng tuyến phá hủy mô hình tuyến tính và giải thích SHAP. Bảng kiểm toán rò rỉ dữ liệu (*table_3_3_data_leakage_audit.csv*) khuyến nghị loại bỏ tuyệt đối *original_price_vnd* và *discount_rate* khỏi tập đầu vào X, đồng thời bổ sung *is_out_of_stock* và *charger_watt*. **Ý nghĩa công việc:** Vừa mang lại tri thức tiêu dùng trực tiếp giúp người mua tránh bẫy "% giảm giá" và thông số quảng cáo bão hòa (trình bày trực quan tại Tab 1), vừa cung cấp bằng chứng thống kê quyết định kiến trúc kỹ thuật của toàn dự án (tách đôi pipeline Laptop/Smartphone, biến đổi mục tiêu *ln(1 + Giá)* và kiểm soát trạng thái tồn kho).

# 6. PHÂN TÍCH MẠNG LƯỚI CẠNH TRANH VÀ KHAI PHÁ CƠ HỘI KINH DOANH DỰA TRÊN ĐỒ THỊ (Nguyễn Chính Minh — 202416293)

## 6.1. Mục tiêu và Kiến trúc Pipeline Đồ thị Thị trường

Phân hệ Đồ thị Thị trường (*src/market_graph/*) giải quyết bài toán thiếu mã SKU chung liên sàn qua chuỗi 5 bước tự động: chuẩn hóa tên mẫu sạch và cấu hình bằng LLM (*llm_clean.py*), ghép điểm chuẩn hiệu năng độc lập từ **Notebookcheck** (*laptop_benchmark_match.py, smartphone_benchmark_match.py, perf_scores.py*), đồng nhất thực thể sản phẩm chuẩn bằng mã băm SHA-256 trên 7 trường phần cứng (*bipartite_graph.py*), phân cụm cộng đồng **Louvain** (*louvain_segments.py*) và phát hiện khoảng trống thị trường (*gaps_and_reports.py*).

Đặc biệt, logic đối sánh vi xử lý Apple đã được chuẩn hóa triệt để: tự động chuẩn hóa hậu tố *Bionic* (*Apple A18 Bionic → Apple A18*, đạt **6.130 điểm Geekbench 5 Multi-Core**, giảm số chip Apple chưa khớp về **0**) và mở rộng quy tắc phân tầng cho thế hệ chip mới *Apple A20 Pro* (nhóm *apple_a_flagship*, trung vị **5.433 điểm**), bảo đảm phản ánh đúng hiệu năng các phân khúc iPhone cao cấp.

## 6.2. Cấu trúc độc quyền, Cạnh tranh và Vị thế giá trên 5 sàn

Sau khi gom **8.374 bản ghi có giá hợp lệ** về **4.414 sản phẩm chuẩn** (*canonical_products.csv*) và áp ngưỡng sàn phân tích (Laptop ≥ 3 triệu, Smartphone ≥ 1 triệu) kèm bộ lọc ngoại lai tỷ số giá ≤ 3×, bảng vị thế cạnh tranh của 5 nhà bán lẻ thu được như sau:

| Nhà bán lẻ | Laptop: SP chuẩn | Laptop: Độc quyền (%) | Laptop: Thắng giá đáy (%) | Laptop: Chênh giá TB | Phone: SP chuẩn | Phone: Độc quyền (%) | Phone: Thắng giá đáy (%) | Phone: Chênh giá TB |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CellphoneS** | **2.350** | **93,19%** | 69,38% | +1,80% | **1.039** | **87,10%** | 45,52% | +2,23% |
| **Thế Giới Di Động** | 397 | 66,75% | 51,52% | +2,85% | 260 | 68,08% | 39,76% | +2,76% |
| **FPT Shop** | 298 | 60,74% | 64,10% | +2,64% | 167 | 27,54% | 38,02% | +4,56% |
| **Hoàng Hà Mobile** | 87 | 66,67% | **75,86%** | **+0,55%** | 146 | 38,36% | **64,44%** | +2,25% |
| **Viettel Store** | 21 | 42,86% | 66,67% | +5,20% | 128 | 24,22% | 55,67% | +2,37% |

**Nhận xét chiến lược:** **CellphoneS** áp đảo tuyệt đối về độ rộng danh mục và tỷ lệ hàng độc quyền (93,19% Laptop và 87,10% Smartphone) trong khi vẫn giữ giá cạnh tranh (+1,80% đến +2,23% so với đáy). **Hoàng Hà Mobile** khẳng định vị thế nhà dẫn giá (*Price Leader*) với tỷ lệ thắng giá đáy cao nhất toàn thị trường (**75,86%** ở Laptop và **64,44%** ở Smartphone). Ngược lại, **TGDĐ và FPT Shop** chấp nhận biên chênh giá cao hơn (+2,64% đến +4,56%) để đổi lấy độ phủ cửa hàng vật lý và hậu mãi.

## 6.3. Ma trận trùng lặp danh mục Jaccard

Độ tương đồng Jaccard phơi bày **hai hình thái cạnh tranh trái ngược**: mảng **Laptop** cực kỳ phân mảnh (**tối đa chỉ 9,62%** giữa FPT Shop – TGDĐ; các cặp còn lại 0,21%–4,05%) do các hãng chia mã cấu hình phụ riêng từng đại lý nhằm tránh đối đầu giá trực tiếp; ngược lại mảng **Smartphone** cạnh tranh trực diện khốc liệt với độ trùng lặp cao giữa **FPT – Viettel (27,16%)**, **FPT – Hoàng Hà (23,23%)**, **Hoàng Hà – Viettel (21,78%)** và **FPT – TGDĐ (19,61%)**.

*Hình 6.1: Ma trận trùng lặp danh mục Jaccard giữa 5 nhà bán lẻ đối chiếu Laptop và Smartphone.*

## 6.4. Phân cụm cộng đồng Louvain và Phát hiện 94 Khoảng trống Thị trường

Áp dụng thuật toán **Louvain** (*resolution = 2,5*) trên đồ thị tương đồng hiệu năng (≤ 15%) và giá (≤ 20%) đã phân tách thị trường thành **63 phân khúc tự nhiên** (27 Laptop và 36 Smartphone). Qua đối chiếu chéo mật độ sản phẩm và tổng đánh giá theo từng sàn, hệ thống phát hiện chính xác **94 khoảng trống thị trường** (*structural_holes.csv*):

- **72 Điểm mù theo nhà bán lẻ (*retailer_blind_spot*):** Gồm 38 điểm mù Laptop và 34 điểm mù Smartphone nơi đối thủ có nhiều mẫu máy sôi động nhưng sàn mục tiêu đang có 0 mã (ví dụ FPT Shop/TGDĐ thiếu phân khúc *Laptop 6–17 triệu ASUS/HP*, Hoàng Hà/Viettel Store bỏ trống phân khúc *Laptop đồ họa/doanh nhân cao cấp 46–110 triệu Apple/Lenovo*).
- **22 Phân khúc cầu cao – cung mỏng (*underserved_high_demand*):** Gồm 11 phân khúc Laptop và 11 phân khúc Smartphone có tổng lượng đánh giá vượt trung vị thị trường nhưng độ phủ trung bình ≤ 1,25 nhà bán lẻ, kèm khuyến nghị dải điểm chuẩn CPU/GPU cần nhập (*perf_recommendation*).

*Hình 6.2: Bản đồ nhiệt phân bố số lượng sản phẩm chuẩn của 5 nhà bán lẻ theo các dải giá.*

## 6.5. Bàn giao Đặc trưng Không Rò Rỉ Giá (Price-Free Handoff)

Để triệt tiêu nguy cơ rò rỉ nhãn (*Target Leakage*), các nhãn cụm Louvain (có sử dụng thông tin giá) chỉ dùng cho phân tích chiến lược B2B và bị loại bỏ hoàn toàn khỏi mô hình định giá. Trên tầng ứng dụng B2B, module khai phá cơ hội V2 (*market_opportunities.py*) kết hợp chỉ số mức độ quan tâm từ đánh giá (*Hot Score*) với độ phù hợp cấu hình phần cứng quan sát (*Fit Score ≥ 70/100*) để đề xuất Top-K mẫu máy ứng viên kèm giá ghi nhận tại nguồn trên Tab 2. Đồng thời, phân hệ Đồ thị Thị trường bàn giao riêng gói đặc trưng sạch hoàn toàn không chứa giá (điểm chuẩn CPU/GPU Notebookcheck và mật độ sàn bán cùng cấu hình *hw_seller_count*). **Ý nghĩa công việc:** Xóa bỏ điểm mù thiếu mã SKU chung giữa 5 sàn để cung cấp bản đồ cạnh tranh và danh mục nhập hàng khả thi cho nhà quản trị ngành hàng, đồng thời đóng góp đặc trưng hiệu năng giúp giảm mạnh **−8,76% sai số MAE** cho mô hình định giá Laptop.

# 7. MÔ HÌNH ĐỊNH GIÁ HỢP LÝ HEDONIC FAIR-VALUE (Đào Duy Anh — 20235000)

## 7.1. Định vị vai trò và Thiết kế 2 Pipeline Độc lập

Trong hệ thống Khoa học Dữ liệu của Nhóm 12, phân hệ Định giá Hợp lý (*src/price_prediction/*) xây dựng **thước đo giá trị hợp lý khách quan (*Hedonic Fair-Value Benchmark*)** kết hợp đặc trưng phần cứng (từ khâu Chuẩn hóa và EDA), điểm chuẩn hiệu năng & mật độ cạnh tranh không chứa giá (từ Đồ thị Thị trường) và đặc trưng cảm xúc thương hiệu/sản phẩm (từ Khai phá Đánh giá NLP). Hệ thống huấn luyện hai pipeline riêng biệt cho **Laptop** (4.046 mẫu sạch) và **Smartphone** (4.086 mẫu sạch) sau khi áp bộ lọc bản ghi hỏng cấu trúc (loại iMac/Mac Studio lạc vào Laptop, mâu thuẫn thương hiệu, mẫu dưới ngưỡng giá sàn).

## 7.2. Bốn chốt chặn Chống rò rỉ Dữ liệu (*Zero-Leakage Architecture*)

1. **Chia tập theo sản phẩm cha (*GroupShuffleSplit* theo *source_parent_id*, tỷ lệ 80/20):** Tách biệt hoàn toàn mọi biến thể màu sắc/cấu hình của cùng một sản phẩm cha thành tập huấn luyện (3.227 Laptop; 3.276 Smartphone) và tập kiểm thử độc lập (819 Laptop; 810 Smartphone), bảo đảm 0 nhóm giao nhau.
2. **Cấm tuyệt đối nhóm biến rò rỉ (*LEAKAGE_COLS*):** Loại bỏ hoàn toàn *original_price_vnd*, *discount_rate*, nhãn phân khúc Louvain và toàn bộ cờ kiểm toán bất thường khỏi ma trận đặc trưng đầu vào X.
3. **Đóng gói bộ kỹ thuật đặc trưng (*HardwareFeatureEngineer*) bên trong *Pipeline*:** Toàn bộ thống kê điền khuyết theo thương hiệu và chỉ số cảm xúc tiên nghiệm (*brand_sentiment_prior*) chỉ được ước lượng trên tập Train của từng fold *GroupKFold(10)*.
4. **Biến đổi mục tiêu *ln(1 + Giá)* & Chuẩn hóa suy luận:** Sử dụng *TransformedTargetRegressor* với cặp biến đổi *ln(1 + y)* và nghịch đảo *exp(y) − 1* giúp ổn định phương sai trên thang log và tự động quy đổi ngược về VNĐ, kèm chuẩn hóa chuỗi không phân biệt hoa/thường trong *predictor.py*.

## 7.3. Kết quả đối sánh 6 mô hình trên tập kiểm thử độc lập

Đối sánh ba họ thuật toán (**Ridge Regression**, **Random Forest**, **LightGBM**) trên cùng tập kiểm thử độc lập (819 Laptop và 810 Smartphone, đồng bộ hoàn toàn với Bảng 10.1 ở Phần 10):

| Ngành hàng | Mô hình | MAE (VNĐ) | MdAE (VNĐ) | RMSE (VNĐ) | MAPE (%) | MdAPE (%) | R² Score |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Laptop** (n=819) | Ridge (Baseline) | 4.279.435 | 2.633.465 | 7.035.497 | 13,61% | 10,92% | 0,8828 |
| **Laptop** (n=819) | Random Forest | 3.828.453 | 2.261.821 | 6.992.113 | 11,95% | 8,72% | 0,8843 |
| **Laptop** (n=819) | **LightGBM (Chốt)** | **3.488.936** | **2.081.740** | **6.079.915** | **11,43%** | **7,92%** | **0,9125** |
| **Smartphone** (n=810) | Ridge (Baseline) | 2.185.470 | 1.364.321 | 3.265.242 | 19,24% | 14,32% | 0,9518 |
| **Smartphone** (n=810) | Random Forest | 2.114.500 | 1.219.401 | 3.406.472 | 17,49% | 12,66% | 0,9476 |
| **Smartphone** (n=810) | **LightGBM (Chốt)** | **1.864.361** | **948.307** | **3.022.930** | **16,72%** | **10,99%** | **0,9587** |

**Đúc kết nghiệp vụ & Ý nghĩa công việc:** **LightGBM** vượt trội trên cả hai ngành hàng, giải thích tới **91,25% phương sai giá Laptop** (sai số tương đối trung vị MdAPE chỉ **7,92%**, giảm 18,5% MAE so với Ridge) và **95,87% phương sai giá Smartphone** (MdAPE = **10,99%**). Đặc biệt, mô hình chốt không đứng tách rời mà là kết quả nâng cấp qua vòng lặp phản hồi trực tiếp từ khâu đánh giá (Mục 10.5): cắt bỏ biến nhiễu *charger_watt* khỏi Smartphone sau thực nghiệm S2A, nạp điểm chuẩn CPU/GPU và cảm xúc PhoBERT sau thực nghiệm S3–S4, và bảo toàn 65 siêu phẩm flagship sau kiểm định độ nhạy S5b. Nhờ đó, lý thuyết kinh tế lượng Hedonic được chuyển hóa thành thước đo tham chiếu khách quan trên từng SKU tại Tab 4, giúp người mua và đơn vị thu mua định lượng mức độ đắt/rẻ bằng tiền VNĐ.

# 8. KHAI PHÁ TIẾNG NÓI KHÁCH HÀNG TIẾNG VIỆT BẰNG NLP (Nguyễn Trịnh Minh Hiếu — 20235078)

## 8.1. Kiểm toán Tập đánh giá và Bài toán Lạm phát 5 sao

Pipeline NLP (*src/review_nlp/*, 6 bước liên hoàn) kiểm toán toàn bộ **15.805 đánh giá** theo nguyên tắc không xóa mất dữ liệu: tách bạch **14.869 bình luận có văn bản hợp lệ (94,08%)** và cách ly kiểm toán **936 bản ghi rỗng (5,92%** gồm 489 bản ghi Viettel Store khuyết chữ và 447 bản ghi CellphoneS chỉ chứa khoảng trắng).

Phân tích cho thấy hiện tượng **lạm phát đánh giá 5 sao nghiêm trọng**: **84,79% (12.607 mẫu)** chấm 5 sao, **7,35% (1.093 mẫu)** chấm 1 sao, kéo trung bình lên **4,56★**, đồng thời phát hiện **118 ca mâu thuẫn trực diện** giữa điểm sao và sắc thái văn bản. Khi nối theo *source_parent_id* (7.051 sản phẩm cha), tỷ lệ **Cold-Start đạt 73,10%** (5.154 sản phẩm cha chưa có bình luận).

## 8.2. Tiền xử lý Tiếng Việt chuyên biệt cho miền Công nghệ

Quy trình 7 bước (*vietnamese_nlp_utils.py, preprocess.py*) xử lý chuẩn hóa Unicode NFC, loại nhiễu HTML/emoji, áp dụng **79 quy tắc teencode** thương mại điện tử, giải quyết nhập nhằng ngữ cảnh cho **26 từ viết tắt đa nghĩa** (phân biệt *"cam"* là *camera* vs. *màu cam*, *"bh"* là *bảo hành* vs. *bao giờ*, *"mh"* là *màn hình*), tách từ tiếng Việt và bảo toàn tuyệt đối các từ phủ định (*không, chẳng, chưa, kém*).

## 8.3. Phân loại Cảm xúc đa lớp: Baseline TF-IDF đối sánh PhoBERT

Đối sánh 4 mô hình truyền thống (*TF-IDF*) với mô hình Transformer tiếng Việt ***vinai/phobert-base-v2*** tinh chỉnh có trọng số lớp trên tập kiểm thử độc lập 2.974 bình luận:

| Mô hình phân loại cảm xúc | Nhóm kiến trúc | Accuracy | Macro F1 | Weighted F1 | F1 (Tiêu cực) | F1 (Trung tính) | F1 (Tích cực) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| TF-IDF + MultinomialNB (unweighted) | Học máy cổ điển | 0,9180 | 0,3415 | 0,8804 | 0,0671 | 0,0000 | 0,9573 |
| TF-IDF + ComplementNB | Học máy cổ điển | 0,8638 | 0,5226 | 0,8856 | 0,4453 | 0,1867 | 0,9359 |
| TF-IDF + Linear SVC (balanced) | Học máy cổ điển | **0,9257** | 0,5778 | 0,9227 | 0,5606 | 0,2032 | **0,9697** |
| TF-IDF + Logistic Regression (balanced) | Học máy cổ điển | 0,8981 | 0,5901 | 0,9116 | 0,5623 | 0,2526 | 0,9556 |
| **PhoBERT (*vinai/phobert-base-v2*)** | **Transformer SOTA** | 0,9223 | **0,6491** | **0,9302** | **0,6316** | **0,3472** | 0,9686 |

Trong bối cảnh dữ liệu cực kỳ mất cân bằng (84,79% là 5 sao), **PhoBERT đạt Macro F1 = 0,6491** — tăng tương đối **+10,0%** so với baseline mạnh nhất (0,5901), đặc biệt cải thiện vượt bậc khả năng phát hiện lớp thiểu số **Tiêu cực (0,6316)** và **Trung tính (0,3472)**.

*Hình 8.1: So sánh hiệu năng phân loại cảm xúc tiếng Việt giữa PhoBERT và các mô hình cơ sở TF-IDF.*

## 8.4. Khai phá Chủ đề (LDA) và Phân tích Cảm xúc theo Khía cạnh (ABSA)

Mô hình chủ đề **LDA (5 chủ đề)** chỉ ra gần **1/5 bình luận (19,09%)** thực chất bàn về *Dịch vụ cửa hàng & Giao vận* chứ không phải chất lượng phần cứng (bên cạnh *Hiệu năng* 29,61%, *Trải nghiệm dài ngày* 18,74%, *Màn hình & Camera* 16,46%, *Pin & Sạc* 16,11%). Hệ thống **ABSA 5 khía cạnh** bóc tách rõ điểm đau khách hàng:

| Khía cạnh sản phẩm (Aspect) | Số lượt đề cập | Tỷ lệ đề cập | Tích cực (%) | Trung tính (%) | Tiêu cực (%) | Hàm ý nghiệp vụ |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Dịch vụ & Giao vận** | 3.806 | 25,60% | **90,96%** | 2,84% | 6,20% | Thế mạnh vận hành của 5 chuỗi chính hãng |
| **Màn hình & Thiết kế** | 2.811 | 18,91% | **87,26%** | 4,02% | 8,72% | Hài lòng cao nhờ phổ cập tấm nền OLED/viền mỏng |
| **Pin & Sạc** | 1.987 | 13,36% | 77,50% | 7,50% | **15,00%** | Phàn nàn tụt pin nhanh & cắt giảm củ sạc đi kèm |
| **Camera & Âm thanh** | 1.067 | 7,18% | 75,16% | 6,94% | **17,90%** | Kỳ vọng ảnh đêm/video khắt khe hơn số MP quảng cáo |
| **Hiệu năng & Tản nhiệt** | 3.051 | 20,52% | 75,09% | 3,21% | **21,70%** | **Điểm đau số 1 thị trường (nóng máy, tụt xung, ồn quạt)** |

*Hình 8.2: Ma trận phân bố sắc thái cảm xúc theo 5 khía cạnh kỹ thuật (ABSA), nổi bật điểm đau Hiệu năng & Tản nhiệt (21,7%).*

## 8.5. Bàn giao Đặc trưng Cảm xúc Chống Rò Rỉ cho Mô hình Định giá

Khâu trích xuất đặc trưng NLP tổng hợp 35 đặc trưng cấp *source_parent_id* (gồm *has_review_data, review_count_usable, avg_sentiment_score, sentiment_positive_ratio, sentiment_net_score* và điểm cảm xúc từng khía cạnh). Đối với 73,10% sản phẩm chưa có bình luận, đặc trưng tiên nghiệm theo hãng (*brand_sentiment_prior*) được ước lượng duy nhất trong tập huấn luyện của mô hình định giá để loại bỏ hoàn toàn rủi ro rò rỉ dữ liệu. **Ý nghĩa công việc:** Giúp người mua nhìn xuyên qua lớp vỏ lạm phát 84,79% đánh giá 5 sao để nhận diện trước rủi ro kỹ thuật hậu mãi (như tản nhiệt 21,7% tiêu cực tại Tab 3 & Tab 4), đồng thời bổ sung tín hiệu uy tín trải nghiệm giúp giảm sai số trên cả 3 mô hình định giá Smartphone (thực nghiệm S4).

# 9. KIỂM TOÁN BẤT THƯỜNG DANH MỤC VÀ GIÁ BÁN (Nguyễn Tùng Dương — 20230024)

## 9.1. Mục tiêu và Phương pháp Kiểm toán Đa tầng theo Ngành hàng

Trên sàn thương mại điện tử, ngoại lai thống kê có thể mang hai bản chất trái ngược: **dữ liệu bẩn/sai danh mục** hoặc **siêu phẩm flagship hợp lệ hiếm gặp**. Triển khai tại *src/anomaly_detection/detect_price_anomalies.py* trên toàn bộ **10.316 bản ghi** (tách riêng Laptop và Smartphone), hệ thống hợp nhất 3 tầng kiểm toán không xóa dòng:

1. **Tầng 1 — Quy tắc nghiệp vụ & miền vật lý (*Rule-based* — 494 cờ):** Bắt giá dưới sàn EDA (Laptop < 3 triệu, Smartphone < 1 triệu), máy tính để bàn Apple (*iMac, Mac Studio, Mac mini, Mac Pro*) lẫn trong Laptop, màn hình ngoài miền vật lý (Laptop ngoài 10–20 inch, Smartphone ngoài 3–11 inch), ổ cứng Laptop < 32 GB và chuỗi giá tiền VNĐ lọt vào trường *network_type_norm*.
2. **Tầng 2 — Khoảng tứ phân vị thang Log (*Log-Price IQR* — 156 cờ):** Tính trên *ln(Giá bán)* phân nhóm theo cặp *(ngành hàng, thương hiệu)* đối với hãng có ≥ 20 mẫu hợp lệ, gắn cờ mức *review* (1,5 × IQR) và *extreme* (3,0 × IQR).
3. **Tầng 3 — Rừng cô lập đa biến (*Isolation Forest* — 172 cờ):** Chạy 300 cây (*contamination = 0,02, random_state = 42*) trên không gian giá log kết hợp cấu hình và tần suất danh mục để phát hiện các ca lệch tương quan cấu hình–giá.

## 9.2. Phân loại Ngữ nghĩa 4 Nhóm Hành động Quản trị

Hợp nhất cả 3 tầng gắn cờ **715 bản ghi (6,93%**, gồm 106 mức *extreme*, 609 mức *review*, 102 bản ghi đồng thuận ≥ 2 phương pháp) và phân rã tường minh thành 4 nhóm hành động thay vì xóa mù dữ liệu:

| Nhóm bản chất (*anomaly_type*) | Số bản ghi | Tỷ trọng / 715 cờ | Khuyến nghị hành động (*recommended_action*) | Ví dụ thực tế điển hình |
| :--- | :---: | :---: | :--- | :--- |
| ***low_price_or_category_noise*** | **401** | 56,08% | *filter_before_modeling* (Lọc khỏi định giá / chuyển danh mục) | Điện thoại 2G dưới 1 triệu, phụ kiện, iMac / Mac mini lẫn Laptop |
| ***spec_price_mismatch_review*** | **156** | 21,82% | *sensitivity_check* (Rà soát giá khuyến mãi / biến thể đặc biệt) | Cấu hình phổ thông nhưng lưu giá mở bán cao hoặc xả kho sâu |
| ***hardware_spec_error*** | **93** | 13,01% | *verify_or_correct_specs* (Chuẩn hóa lại thông số từ tiêu đề) | Parse nhầm 300 nits thành màn 300 inch, mạng chứa chuỗi VNĐ |
| ***rare_valid_flagship*** | **65** | 9,09% | *keep_with_log_transform* (Bắt buộc giữ lại kèm biến đổi log) | Siêu phẩm thật RAM ≥ 32 GB, SSD ≥ 1 TB, RTX 4080/4090 |
| **Bình thường (*none*)** | **9.601** | — | *none* (Không cần can thiệp) | Sản phẩm thuộc miền giá – cấu hình bình thường |

*Hình 9.1: Phân bố ln(giá bán) theo RAM lắp đặt cho thấy sự tách bạch giữa nhóm lỗi dưới sàn và cụm siêu phẩm flagship hợp lệ ở góc trên phải.*

## 9.3. Phối hợp Kiểm định Độ nhạy với Phân hệ Định giá & Thẩm định

Bằng chứng thực nghiệm tại thí nghiệm S5b (Phần 10) xác nhận: nếu xóa cơ học toàn bộ 715 dòng gắn cờ mà không tách nhãn *rare_valid_flagship*, tập huấn luyện Smartphone sẽ mất 10/13 mẫu siêu phẩm ≥ 80 triệu, khiến sai số định giá phân khúc cao cấp tăng gấp đôi (từ 20,0 triệu lên 40,4 triệu VNĐ). **Ý nghĩa công việc:** Cung cấp công cụ vệ sinh danh mục có định hướng hành động cho đội ngũ vận hành sàn (Tab 5), vừa bảo vệ độ chính xác phân khúc cao cấp của mô hình định giá, vừa hiển thị cảnh báo trực tiếp trên phiếu thẩm định SKU ở Tab 4 khi sản phẩm có dấu hiệu sai thông số hoặc lệch giá bất thường.

# 10. THẨM ĐỊNH ĐỘC LẬP, GIẢI THÍCH MÔ HÌNH (XAI) VÀ ỨNG DỤNG 6 TAB (Lê Trần Anh — 202416112)

## 10.1. Giao thức Đánh giá Độc lập 3 Chiều

Phân hệ Thẩm định & Ứng dụng (*src/evaluation_demo/*) đánh giá toàn diện 6 mô hình định giá trên **1.629 mẫu kiểm thử độc lập** (819 Laptop + 810 Smartphone) theo 3 chiều chuẩn khoa học dữ liệu (*Bảng 10.1*):

- **Accuracy (Độ chính xác):** LightGBM dẫn đầu toàn diện (**Laptop MAE = 3,489 triệu, MdAPE = 7,92%, R² = 0,9125**; **Smartphone MAE = 1,864 triệu, MdAPE = 10,99%, R² = 0,9587**).
- **Efficiency (Hiệu năng vận hành):** Dung lượng mô hình LightGBM rất gọn nhẹ (**2,55 MB** Laptop và **1,99 MB** Smartphone — nhỏ hơn **16–19 lần** so với Random Forest 49,48 MB / 32,19 MB) với độ trễ suy luận trung bình chỉ **~32–38 ms/mẫu**, tối ưu cho ứng dụng tương tác thời gian thực.
- **Robustness (Độ bền vững khi khuyết dữ liệu):** Khi che ngẫu nhiên 20% giá trị RAM và 20% dung lượng bộ nhớ trên tập kiểm thử, MAE của Ridge tăng ít nhất (+13,50% Laptop / +17,31% Smartphone), còn LightGBM tăng +29,60% Laptop / +18,84% Smartphone — khẳng định tầm quan trọng của bước bóc tách thông số đầy đủ ở tầng chuẩn hóa và kiểm soát đầu vào tại ứng dụng Demo.

## 10.2. Thực nghiệm Ablation (S1–S4) và Phân tích Độ nhạy Lọc ngoại lai (S5a vs. S5b)

Giữ cố định bộ siêu tham số chuẩn (200 cây, *seed = 42*) và cùng một tập kiểm thử để đo lường minh bạch giá trị gia tăng của từng giai đoạn tích hợp (kết quả với **LightGBM**):

| Bước | Cấu hình tích hợp đặc trưng & dữ liệu | Laptop MAE (VNĐ) | Laptop R² | Smartphone MAE (VNĐ) | Phone R² | Nhận xét định lượng |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **S1** | Mốc cơ sở (cấu hình phần cứng thuần) | 4.064.379 | 0,8692 | 2.468.931 | 0,8133 | Mốc đối chiếu chuẩn trước tích hợp |
| **S2** | S1 + Đặc trưng EDA (*is_out_of_stock, charger_watt*) | 3.946.469 | 0,8762 | 2.518.896 | 0,8070 | Giảm 2,90% MAE Laptop; S2A (bỏ *charger_watt*) tốt hơn cho Phone |
| **S3** | S2A + Điểm chuẩn CPU/GPU & độ phủ sàn (price-free) | **3.716.715** | 0,8874 | 2.468.912 | 0,8077 | **Giảm mạnh −8,76% MAE Laptop** so với S2A (4,074M → 3,717M) |
| **S4** | S3 + Đặc trưng Review NLP PhoBERT & ABSA | 3.725.638 | **0,8904** | **2.398.084** | **0,8417** | **Giảm MAE cả 3 mô hình Smartphone** và 6/6 mô hình ở nhóm có review |
| **S5a** | S4 + Lọc chọn lọc cờ *extreme* trên Train | 3.743.383 | 0,8967 | 2.482.899 | 0,8299 | Tác động nhẹ (+0,48% Laptop / +3,54% Phone) |
| **S5b** | S4 + Xóa mù toàn bộ *combined_flag* trên Train | 3.727.425 | 0,8737 | 2.683.557 | 0,7435 | **Xấu đi +11,90% MAE Smartphone** do mất 10/13 mẫu flagship ≥ 80 triệu |

*Hình 10.1: Diễn biến sai số MAE qua các giai đoạn Ablation S1–S4 và mức độ suy giảm khi lọc cờ bất thường (S5a so với S5b).*

## 10.3. Phân tích Sai số Đa lát cắt (*Sliced Error Analysis*)

Chẩn đoán trên 5 lát cắt nghiệp vụ (*Bảng 10.3 → Bảng 10.7*) cho thấy:
- **Theo phân khúc giá:** Ở phân khúc phổ thông < 10 triệu (443 mẫu test Smartphone), LightGBM đạt **MAE chỉ 0,934 triệu VNĐ** — rất sát thực tế mua sắm đại chúng.
- **Theo độ phủ liên sàn:** Với các cấu hình xuất hiện trên nhiều nhà bán lẻ (167 mẫu), MAE giảm còn **1,298 triệu VNĐ** so với 1,858 triệu VNĐ ở các mẫu độc quyền một sàn.
- **Kiểm toán Top-20 ca lệch lớn nhất:** Các sai số lớn nhất rơi vào các mẫu siêu đặc biệt/màn hình kép rất hiếm (như *ASUS ROG Zephyrus DUO 16 GX651AX* niêm yết 199,99 triệu vs. giá trị cấu hình 125,17 triệu) và đều đã được hệ thống kiểm toán bất thường gắn cờ cảnh báo rà soát.

## 10.4. Giải thích Mô hình (TreeSHAP quy đổi VNĐ) và Kiểm định Đơn điệu

Sử dụng *TreeExplainer* (*explainability.py*) biểu diễn đóng góp đặc trưng ở cả hai cấp độ **Toàn cục** và **Cục bộ**, đồng thời quy đổi giá trị SHAP từ không gian *ln(1 + Giá)* sang đơn vị **triệu VNĐ** bảo toàn tuyệt đối tính cộng tính (**Mức nền + ∑ ΔVNĐ(j) = Giá hợp lý**):

- **Laptop:** Vi xử lý (*cpu_model*), tương tác *RAM × Storage*, card đồ họa (*gpu_model*), phân cấp CPU và điểm chuẩn GPU dẫn dắt giá bán — khớp hoàn toàn kết luận EDA Phần 5.
- **Smartphone:** Vi xử lý SoC (*cpu_model*), dung lượng bộ nhớ (*storage_gb*), thương hiệu (*brand*), công nghệ màn hình OLED và điểm benchmark SoC là các trụ cột định giá.
- **Kiểm định đơn điệu & biên ngoại suy:** Nâng bậc thang RAM/Bộ nhớ chứng minh các mô hình cây giữ hành vi tăng đơn điệu hợp lý trong miền thực tế, đồng thời phát hiện mô hình tuyến tính Ridge vọt lên **1,81 tỷ VNĐ** nếu ép giả lập 64 GB RAM cho Smartphone (ngoài miền tối đa 24 GB) — từ đó ứng dụng khóa trần vật lý và bật cảnh báo ngoại suy an toàn.

*Hình 10.2: Biểu đồ TreeSHAP toàn cục xác định các nhân tố phần cứng chi phối giá bán Laptop.*

*Hình 10.3: Biểu đồ TreeSHAP toàn cục xác định các nhân tố chi phối giá bán Smartphone.*

## 10.5. Vòng lặp Phản hồi Khép kín: Từ Đánh giá Chẩn đoán đến Điều chỉnh và Nâng cấp Mô hình

Điểm cốt lõi bảo đảm giá trị Khoa học Dữ liệu của dự án là quá trình đánh giá mô hình không dừng lại ở việc lập bảng chấm điểm tĩnh, mà đóng vai trò **cơ chế chẩn đoán phản hồi trực tiếp để điều chỉnh đặc trưng, chiến lược lọc dữ liệu, rào chắn suy luận và giải thích XAI** qua **5 vòng nâng cấp thực chứng**:

1. **Đánh giá Ablation S2 → Cắt tỉa đặc trưng gây nhiễu theo ngành hàng (S2A):** Khi đánh giá bước S2, biến công suất sạc *charger_watt* (khuyết 90,41% toàn cục) giúp giảm **−2,90% MAE** ở Laptop (3,946M so với 4,064M do phân tách rõ máy văn phòng 65W và máy Gaming 180–240W), nhưng lại làm **tăng sai số LightGBM Smartphone từ 2,469M lên 2,519M (+2,02%)**. Từ phát hiện này, nhóm điều chỉnh tập đặc trưng thành **S2A**: loại bỏ *charger_watt* khỏi pipeline Smartphone nhưng giữ lại cho Laptop.
2. **Chẩn đoán sai số lát cắt S2A → Bổ sung đặc trưng liên phân hệ & tinh chỉnh mô hình (S3 → S4 → Mô hình chốt):** Phân tích sai số của S2A chỉ ra mô hình vấp sai số cao trên các dòng vi xử lý hiếm/tên gọi không đồng nhất giữa 5 sàn (MAE Laptop = 4,074M) và nhóm sản phẩm thiếu đánh giá. Nhóm nâng cấp mô hình bằng cách ghép điểm chuẩn hiệu năng liên tục Notebookcheck & độ phủ liên sàn *hw_seller_count* (**S3: giảm mạnh −8,76% MAE Laptop xuống 3,717M**), tích hợp cảm xúc PhoBERT kèm tiên nghiệm *brand_sentiment_prior* xử lý 73,10% Cold-Start (**S4: giảm MAE cả 3 mô hình Smartphone xuống 2,398M** và cải thiện 6/6 mô hình ở nhóm có review), sau đó tinh chỉnh cấu hình rừng cây (*n_estimators = 500, colsample_bytree = 0,8*) để đạt mốc chốt **MAE = 3,489M / R² = 0,9125** (Laptop) và **MAE = 1,864M / R² = 0,9587** (Smartphone).
3. **Kiểm định độ nhạy S5b → Điều chỉnh quy tắc lọc dữ liệu huấn luyện bảo toàn phân khúc cao cấp:** Đánh giá sai số trên lát cắt ≥ 80 triệu VNĐ phát hiện việc xóa mù toàn bộ cờ ngoại lai (S5b) làm mất 10/13 mẫu flagship điện thoại trên tập huấn luyện, khiến **MAE nhóm cao cấp tăng gấp đôi (20,0M → 40,4M, toàn tập xấu đi +11,90%)**. Nhóm cập nhật bộ lọc huấn luyện (*_is_corrupted_record*): chỉ loại bỏ nhiễu dưới giá sàn/sai danh mục và **bắt buộc giữ lại 65 siêu phẩm *rare_valid_flagship*** kết hợp biến đổi mục tiêu *ln(1 + Giá)*.
4. **Kiểm thử biên đơn điệu & ca lỗi thực tế → Nâng cấp tầng suy luận có tra cứu điểm chuẩn và rào chắn OOD:** Kiểm thử biên phát hiện hai rủi ro khi vận hành thực tế: (i) mô hình tuyến tính Ridge vọt lên **1,81 tỷ VNĐ** ở ngưỡng 64 GB RAM điện thoại; (ii) ở chế độ mô phỏng B2B với dòng máy đời cũ ngừng kinh doanh (*ASUS D415DA Ryzen 3 3250U*), việc thiếu điểm benchmark đầu vào khiến mô hình rơi về trung vị hãng và gán nhầm trạng thái máy mới (định giá 13,35M so với giá thực 8,99M, lệch +48,5%; hoặc vọt lên 26,05M khi giả lập nâng lên 16 GB / 1 TB). Từ chẩn đoán này, nhóm nâng cấp tầng suy luận (*build_simulation_frame* và *check_hardware_ood*): tự động tra cứu điểm chuẩn CPU/GPU thực tế từ tập tham chiếu, suy luận đúng vòng đời ngừng kinh doanh (**kéo dự báo *ASUS D415DA* về 8,68M, chỉ lệch −3,4%**) và áp trần RAM/SSD theo cấp CPU kèm cảnh báo **Conditional OOD** (giữ mức 12,49M thay vì 26,05M).
5. **Kiểm toán giải thích cục bộ → Nâng cấp gộp nhóm cộng tính TreeSHAP khử đa cộng tuyến:** Rà soát giải thích SHAP trên 810 mẫu kiểm thử Smartphone phát hiện **261/810 mẫu (32,2%)** xuất hiện xung đột dấu giữa tên chuỗi *cpu_model* và điểm số *cpu_benchmark_score* (một biến cộng tiền, một biến trừ tiền gây khó hiểu cho người mua). Nhóm nâng cấp thuật toán giải thích (*local_explanation*): gộp cộng tính trên thang log các đặc trưng đồng hướng thành cụm **Hiệu năng vi xử lý (CPU / SoC)** và **Hiệu năng đồ họa (GPU)** trước khi quy đổi sang VNĐ, triệt tiêu hoàn toàn hiện tượng ngược dấu mà vẫn bảo toàn 100% đẳng thức **Mức nền + ∑ ΔVNĐ(j) = Giá hợp lý**.

## 10.6. Kiến trúc Ứng dụng Hỗ trợ Quyết định 6 Tab (Streamlit), Kiểm thử Tự động và Ý nghĩa Tích hợp

Ứng dụng web tương tác (*src/evaluation_demo/app.py*, hỗ trợ bởi *market_data.py*, *demo_data.py* và trình vẽ đa nền tảng *plot_figures.py*) hợp nhất trọn vẹn tri thức của cả 8 phân hệ thành **6 Tab nghiệp vụ**, tích hợp **nút chuyển đổi nhanh Sáng / Tối (Light / Dark Mode)** ngay trên thanh tiêu đề cùng chủ đề kép trong *.streamlit/config.toml*:

1. **Tab 1 — Tổng quan & Quy luật giá:** 4 nhóm chỉ số KPI kiểm toán toàn thị trường (khảo sát thực địa **14/10 – 17/10/2026**, giải trình tỷ trọng CellphoneS 76,07% tổng lưu trữ vs. 36,2% trên 1.759 mẫu đang mở bán), mở mặc định chế độ **Tổng hợp cốt lõi (4 biểu đồ trọng tâm & bảng vị thế cạnh tranh giá 5 sàn)** kết hợp công tắc chuyển nhanh sang đầy đủ **15 biểu đồ EDA 300 DPI** và bảng CSV gốc kèm khung kể chuyện 3 bước (*Câu hỏi nghiệp vụ → Phát hiện định lượng → Quyết định hành động*).
2. **Tab 2 — Cơ hội kinh doanh:** Bộ lọc nhà bán lẻ/ngành hàng/giá, bảng cơ hội bổ sung danh mục, sản phẩm đề xuất với **giá tại nguồn** và mức phù hợp cấu hình (/100); bản đồ và đồ thị tương tác cục bộ đối chiếu nơi đang bán với đề xuất bổ sung.
3. **Tab 3 — Tiếng nói khách hàng:** Bảng đối chiếu PhoBERT, 5 chủ đề LDA (đã lọc stop-word hội thoại tiếng Việt), cảm xúc theo 5 khía cạnh ABSA và bộ chọn biểu đồ NLP chuyên sâu.
4. **Tab 4 — Thẩm định giá hợp lý:** Gồm **Chế độ 1 (Mặc định — B2C & B2B)** mở mặc định trên SKU đang kinh doanh thực tế để thẩm định Giá bán vs. Giá hợp lý kèm SHAP VNĐ gộp nhóm hiệu năng CPU/GPU, nhãn vòng đời chính xác, cờ kiểm toán bất thường, cảm xúc review và 5 máy tương đương cùng phân khúc liên sàn; cùng **Chế độ 2 (B2B)** mô phỏng định giá SKU mới tích hợp **khóa tương thích phần cứng theo tầng**, tự động tra cứu điểm chuẩn CPU/GPU thực tế và cảnh báo **ngoại suy tổ hợp có điều kiện (*Conditional OOD*)**.
5. **Tab 5 — Kiểm toán bất thường:** Phân rã 4 nhóm bản chất bất thường, biểu đồ *ln(giá)* theo RAM và bảng tra cứu toàn bộ 10.316 bản ghi.
6. **Tab 6 — Đánh giá mô hình & XAI:** Benchmark 3 chiều (định dạng tiền tệ VNĐ chuẩn), Ablation S1–S5, phân tích sai số lát cắt, Top-20 ca lệch lớn nhất, biểu đồ TreeSHAP toàn cục và kiểm định tính đơn điệu.

Toàn bộ kho mã nguồn đạt **436 kiểm thử tự động (*pytest*) PASS** (11 skipped, 0 failed), bao phủ đầy đủ cả 8 phân hệ (kiểm tra hợp đồng dữ liệu, chuẩn hóa Silver/Gold, chống rò rỉ dữ liệu, đối sánh chip Apple, truy nguyên cơ hội nhập kho đa hệ điều hành, cộng tính SHAP VNĐ gộp nhóm, đối sánh cùng phân khúc, cảnh báo Conditional OOD, chuyển đổi Sáng/Tối và kết xuất không lỗi cả 6 tab trên *AppTest*).

*Hình 10.4: Phân rã TreeSHAP cục bộ quy đổi sang triệu VNĐ cho 3 phân khúc tiêu biểu (Phổ thông, Trung cấp, Cao cấp), minh họa trực tiếp cơ chế giải thích cộng tính trên ứng dụng 6 Tab.*

# 11. KẾT LUẬN, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN

## 11.1. Tổng kết thành quả Khoa học Dữ liệu

Dự án của Nhóm 12 đã hoàn thành trọn vẹn một chu trình Khoa học Dữ liệu đầu–cuối trên dữ liệu thương mại điện tử thực tế tại Việt Nam (**10.316 sản phẩm** và **15.805 đánh giá** từ 5 chuỗi bán lẻ lớn nhất). Thay vì dừng lại ở một bài toán học máy thuần túy, dự án đã chuyển hóa dữ liệu thô phân mảnh thành 4 nhóm tri thức hành động rõ nét: (i) phát hiện đối lập cấu trúc định giá Laptop vs. Smartphone, kiểm định bản chất MSRP của giá gạch ngang trên 383 sản phẩm trùng khớp (65,3% khớp hãng ≤ 2%, 24,5% lệch cập nhật > 5%), 3 nghịch lý thông số quảng cáo và hiệu ứng trôi giá tồn kho +39,6% / +50,9%; (ii) dựng bản đồ cạnh tranh trên 4.414 sản phẩm chuẩn và chỉ ra **94 khoảng trống thị trường** kèm cấu hình nhập hàng mục tiêu; (iii) giải mã điểm đau **Hiệu năng & Tản nhiệt (21,7% tiêu cực)** sau lớp vỏ 84,79% đánh giá 5 sao bằng PhoBERT & ABSA; (iv) kiểm toán phân loại 4 nhóm bất thường bảo toàn 65 siêu phẩm hợp lệ và xây dựng công cụ **Thẩm định Giá Hợp lý (LightGBM R² = 0,9125 / 0,9587)** minh bạch bằng SHAP VNĐ trên ứng dụng 6 Tab hỗ trợ cả Light Mode và Dark Mode.

## 11.2. Hạn chế hiện tại

1. **Dữ liệu lát cắt thời điểm (*Cross-Sectional Snapshot*):** Ảnh chụp tại một thời điểm chưa ghi nhận diễn biến lịch sử giá bán và độ trễ điều chỉnh MSRP của hãng theo từng tuần/mùa vụ.
2. **Bất đối xứng độ phủ đánh giá (*Cold-Start*):** 73,10% sản phẩm cha chưa có bình luận và nguồn Hoàng Hà Mobile chưa công khai API đánh giá văn bản.
3. **Độ phủ điểm chuẩn phần cứng cho chip mới:** Một số mẫu vi xử lý di động đời rất mới hoặc ghi chung chung (*Unknown*) chưa có điểm đo trên Notebookcheck, cần kết hợp quy tắc phân tầng và cơ chế xử lý khuyết của mô hình cây.
4. **Bản chất tương quan thống kê (*Association vs. Causation*):** Các phát hiện EDA và phân rã TreeSHAP phản ánh mối liên hệ định giá gắn bó cấu hình (*bundling association*) trên thị trường, không đồng nhất với chi phí sản xuất nhân quả của từng linh kiện rời.

## 11.3. Hướng phát triển

- Mở rộng từ ảnh chụp tĩnh sang thu thập định kỳ theo tuần (*Longitudinal Price Tracking*) để theo dõi quỹ đạo trượt giá theo vòng đời sản phẩm và nhịp điều chỉnh MSRP của từng hãng.
- Mở rộng bài toán đồng nhất thực thể và kiểm toán bất thường sang các sàn mô hình chợ mở (*Marketplace* như Shopee Mall, Lazada Mall) nơi rủi ro nhiễu danh mục và chênh lệch người bán còn phức tạp hơn nhiều lần.
- Triển khai đóng gói hệ thống ứng dụng Streamlit 6 Tab lên nền tảng đám mây phục vụ tra cứu trực tuyến.

# TÀI LIỆU THAM KHẢO

1. Wang, R. Y., & Strong, D. M. (1996). *Beyond Accuracy: What Data Quality Means to Data Consumers*. Journal of Management Information Systems, 12(4), 5–33.
2. Rosen, S. (1974). *Hedonic Prices and Implicit Markets: Product Differentiation in Pure Competition*. Journal of Political Economy, 82(1), 34–55.
3. Blondel, V. D., Guillaume, J.-L., Lambiotte, R., & Lefebvre, E. (2008). *Fast unfolding of communities in large networks*. Journal of Statistical Mechanics: Theory and Experiment, 2008(10), P10008.
4. Nguyen, D. Q., & Nguyen, A. T. (2020). *PhoBERT: Pre-trained language models for Vietnamese*. Findings of the Association for Computational Linguistics: EMNLP 2020, 1037–1042.
5. Liu, F. T., Ting, K. M., & Zhou, Z.-H. (2008). *Isolation Forest*. IEEE International Conference on Data Mining (ICDM), 413–422.
6. Lundberg, S. M., & Lee, S.-I. (2017). *A Unified Approach to Interpreting Model Predictions*. Advances in Neural Information Processing Systems (NeurIPS), 30, 4765–4774.

**ĐẠI HỌC BÁCH KHOA HÀ NỘI****TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG**

---


**BÁO CÁO ĐỒ ÁN MÔN HỌC****HỌC PHẦN: IT4930 — NHẬP MÔN KHOA HỌC DỮ LIỆU**

**Đề tài:****XÂY DỰNG HỆ THỐNG PHÂN TÍCH DỮ LIỆU THỊ TRƯỜNG VÀ THẨM ĐỊNH GIÁ HỢP LÝ SẢN PHẨM CÔNG NGHỆ ĐA SÀN THƯƠNG MẠI ĐIỆN TỬ***(E-Commerce Tech Market Intelligence & Fair-Value Pricing Analytics)*

**Giảng viên hướng dẫn:** Nguyễn Văn Sơn**Nhóm thực hiện:** Nhóm 12


| **STT** | **Họ và tên** | **MSSV** | **Phân hệ phụ trách trong quy trình KHDL** | **Đóng góp** |
| --- | --- | --- | --- | --- |
| 1 | Phạm Văn Quyết | 202416331 | Phân tích nghiệp vụ & Thu thập dữ liệu đa nguồn | 12,5% |
| 2 | Hà Đức Anh | 20235001 | Quản trị chất lượng, tích hợp & chuẩn hóa 5 tầng | 12,5% |
| 3 | Hoàng Phúc Hưng | 202416216 | Phân tích khám phá dữ liệu (EDA) & kiểm định thống kê | 12,5% |
| 4 | Nguyễn Chính Minh | 202416293 | Đồ thị cạnh tranh liên sàn, Louvain & khoảng trống thị trường | 12,5% |
| 5 | Nguyễn Trịnh Minh Hiếu | 20235078 | Khai phá văn bản đánh giá tiếng Việt — PhoBERT, LDA & ABSA | 12,5% |
| 6 | Nguyễn Tùng Dương | 20230024 | Kiểm toán bất thường danh mục & giá bán đa phương pháp | 12,5% |
| 7 | Đào Duy Anh | 20235000 | Mô hình định giá hưởng lạc Hedonic Fair-Value không rò rỉ | 12,5% |
| 8 | Lê Trần Anh | 202416112 | Thẩm định 3 chiều, giải thích XAI (SHAP) & Ứng dụng 6 thẻ chức năng | 12,5% |

**Hà Nội, tháng 12 năm 2026**


# 1. PHÂN TÍCH NGHIỆP VỤ VÀ ĐỊNH HÌNH BÀI TOÁN KHOA HỌC DỮ LIỆU

### 1.1. Bối cảnh thực tế và Động lực triển khai

Thị trường bán lẻ thiết bị công nghệ thông tin — đặc biệt là hai ngành hàng chủ lực **Laptop** và **Điện thoại thông minh (Smartphone)** — tại Việt Nam trên 5 hệ thống phân phối chính hãng hàng đầu (**CellphoneS, Thế Giới Di Động, FPT Shop, Hoàng Hà Mobile và Viettel Store**) có tốc độ tăng trưởng cao nhưng tồn tại sự **bất cân xứng thông tin nghiêm trọng** ở cả phía người tiêu dùng lẫn doanh nghiệp bán lẻ:


- **Ma trận biến thể cấu hình, giá gốc đề xuất của hãng (MSRP) và nhiễu tín hiệu "% giảm giá":** Cùng một dòng sản phẩm nhưng mỗi chuỗi tách thành nhiều mã SKU theo dung lượng RAM, bộ nhớ lưu trữ, đời vi xử lý hoặc màu sắc. Qua kiểm toán thực tế trên **10.316 dòng niêm yết**, có tới **75,0% (7.737 bản ghi)** hiển thị giảm giá so với "giá gốc gạch ngang", với biên độ chiết khấu trung bình phân hóa mạnh giữa các sàn (từ **7,95%** tại FPT Shop đến **20,81%** tại Hoàng Hà Mobile). Khi kiểm định định lượng trên **383 sản phẩm chuẩn bán trùng giữa từ 2 sàn trở lên**, kết quả xác nhận giá gốc gạch ngang chủ yếu xuất phát từ **giá bán lẻ đề xuất của hãng (MSRP/RRP)** lúc ra mắt (**65,3%** khớp trong biên ≤ 2%, riêng Smartphone **81,2%**, trung vị chênh lệch toàn thị trường đúng **0,00%**). Tuy nhiên, do giá bán thực tế trượt giảm mạnh theo vòng đời linh kiện, cộng thêm **24,5% trường hợp (94/383)** các sàn cập nhật mốc giá gạch ngang không đồng bộ (lệch > 5% trên cùng mã sản phẩm) và khác biệt tỷ lệ hiển thị giá gạch giữa các chuỗi (TGDĐ chỉ hiển thị trên 37,3% danh mục toàn sàn), người tiêu dùng phổ thông vẫn không thể chỉ dựa vào con số "% giảm giá" để thẩm định mức giá thực đang hời hay đắt so với giá trị phần cứng hiện hành.
- **Lạm phát đánh giá 5 sao (*****Rating Inflation*****):** Trên các trang thương mại điện tử, điểm sao trung bình bị lệch cực đoan — tới **80,08% trong số 14.869 bình luận có văn bản là 5 sao** (trung bình **4,64/5,0**), làm che khuất các phàn nàn hậu mãi thực tế về tản nhiệt, thời lượng pin hoặc giao nhận.
- **Nhiễu danh mục và trôi giá theo vòng đời tồn kho (*****Lifecycle Price Drift*****):** Dữ liệu niêm yết trực tuyến pha trộn giữa máy đang kinh doanh với hàng đã hết tồn kho/ngừng sản xuất lưu giữ mức giá cũ lệch **39,6%–50,9%**, đi kèm các bản ghi lỗi thông số hoặc phụ kiện/máy tính để bàn lẫn vào danh mục thiết bị di động.
- **Điểm mù cạnh tranh liên sàn của nhà quản trị ngành hàng (B2B):** Do 5 chuỗi không dùng chung mã SKU công khai (GTIN/EAN), bộ phận quản trị ngành hàng (*Category Management*) thiếu công cụ định lượng để đo độ trùng lặp danh mục, xác định vị thế giá rẻ và phát hiện các phân khúc cấu hình đang bị bỏ trống.


Xuất phát từ thực tế đó, Nhóm 12 triển khai hệ thống **Phân tích Dữ liệu Thị trường & Thẩm định Giá Hợp lý Đa sàn** theo trọn vẹn chu trình Khoa học Dữ liệu của học phần IT4930.

### 1.2. Phát biểu Hệ bài toán theo Chu trình Khoa học Dữ liệu

Hệ thống triển khai trọn vẹn chu trình khoa học dữ liệu theo **4 nhóm bài toán liên kết chặt chẽ**, đi từ chuẩn hóa dữ liệu gốc đến hỗ trợ ra quyết định thực tế: 


1. **Quản trị Dữ liệu Đa nguồn & Khám phá Quy luật Thị trường (Phần 3–5):** Thu thập dữ liệu thô nguyên bản từ **5 chuỗi bán lẻ**, xây dựng quy trình xử lý 5 tầng gắn với kho dữ liệu lược đồ hình sao theo nguyên tắc chỉ gắn cờ kiểm toán chứ không xóa dòng gốc. Từ nguồn dữ liệu này, nhóm kiểm định cơ chế chiết khấu so với giá bán lẻ đề xuất của hãng (MSRP), xác định cấu trúc khuyết dữ liệu đặc thù theo từng ngành hàng, đo mức độ tác động của các thông số phần cứng tới giá bán và lượng hóa hiện tượng trôi giá theo vòng đời tồn kho. 
1. **Khai phá Cấu trúc Mạng lưới Cạnh tranh & Khoảng trống Thị trường (Phần 6):** Đồng nhất thực thể sản phẩm chuẩn giữa các sàn không dùng chung mã hàng, xây dựng đồ thị hai phía Nhà bán lẻ – Sản phẩm và đồ thị tương đồng hiệu năng. Qua đó, hệ thống đo độ trùng lặp danh mục bằng chỉ số Jaccard, phân tách phân khúc tự nhiên bằng thuật toán Louvain và chỉ ra các khoảng trống cấu hình đang bị bỏ ngỏ.
1. **Khai phá Tiếng nói Khách hàng & Kiểm toán Bất thường Danh mục (Phần 7–8):** Ứng dụng xử lý ngôn ngữ tự nhiên tiếng Việt (PhoBERT, LDA, ABSA) để bóc tách các phản ánh thực tế về trải nghiệm và hậu mãi vốn bị che lấp dưới tỷ lệ đánh giá 5 sao áp đảo; đồng thời kết hợp quy tắc vật lý, khoảng tứ phân vị thang log (Log-IQR) và Isolation Forest nhằm tách bạch dữ liệu lỗi hoặc sản phẩm gắn sai danh mục khỏi các dòng máy cao cấp hợp lệ.
1. **Thẩm định Giá trị Hợp lý theo Cấu hình & Hỗ trợ Quyết định Giải thích được (Phần 9–10):** Vận dụng **Lý thuyết định giá hưởng lạc** (định giá dựa trên tổ hợp thuộc tính cấu thành — Rosen, 1974), mô hình ước lượng giá trị tham chiếu *Giá hợp lý(xᵢ)* từ tập đặc trưng *xᵢ* của sản phẩm *i* (cấu hình phần cứng, điểm hiệu năng, độ phủ thị trường và cảm xúc thương hiệu), rồi đối chiếu với giá bán thực tế qua độ lệch **ΔP(i) = Giá niêm yết(i) − Giá hợp lý(xᵢ)** (giá trị âm cho thấy mức giá hời, giá trị dương phản ánh giá cao hơn mặt bằng cấu hình). Kết quả được giải thích trực quan theo mức đóng góp bằng tiền VNĐ của từng linh kiện (TreeSHAP) và đóng gói vào ứng dụng 6 thẻ chức năng.

### 1.3. Đối tượng sử dụng, Đầu vào – Đầu ra và Kịch bản ứng dụng

Hệ thống hỗ trợ quyết định được tổ chức thành **6 thẻ chức năng** tương ứng với các phân hệ phân tích (Quy luật giá, Cơ hội kinh doanh, Tiếng nói khách hàng, Thẩm định & Mô phỏng giá, Kiểm toán bất thường và Soát xét sai lệch lớn), phục vụ trực tiếp **4 nhóm đối tượng** cụ thể:

- **Đối tượng 1 — Người tiêu dùng cá nhân mua sắm thiết bị mới (B2C Individual Buyer):**
    - *Đầu vào & Kịch bản:* Chọn trực tiếp một trong **8.132 bản ghi sản phẩm có giá hợp lệ** trên 5 sàn tại **Thẻ 4 (Chế độ thẩm định mã hàng thực tế)**, kết hợp tra cứu **Thẻ 1 (Quy luật giá)** và **Thẻ 3 (Tiếng nói khách hàng)**.
    - *Đầu ra & Giá trị thực tiễn:* Nhận phiếu thẩm định đối chiếu giá bán thực tế với mức giá hợp lý theo cấu hình kèm biên sai số chuẩn, phân loại rõ trạng thái *Giá hời / Hợp lý / Cao hơn mặt bằng*. Hệ thống đi kèm biểu đồ phân rã đóng góp giá theo từng linh kiện (đơn vị triệu VNĐ), bảng 5 mẫu máy tương đương trên các sàn và cảnh báo nhược điểm hậu mãi thực tế (như 21,7% phản ánh nóng máy, tản nhiệt bị che lấp dưới 80,08% đánh giá 5 sao). Qua đó, người mua tránh được bẫy "% giảm giá" theo giá đề xuất cũ và các thông số quảng cáo đã bão hòa (pin 5.000 mAh, máy ảnh 108 MP).
- **Đối tượng 2 — Đơn vị thu cũ đổi mới và kinh doanh thiết bị đời cũ (C2B):**
    - *Đầu vào & Kịch bản:* Tra cứu mã máy có sẵn hoặc nhập cấu hình phần cứng cùng trạng thái vòng đời (đang mở bán hay đã ngừng kinh doanh) tại **Thẻ 4**. 
    - *Đầu ra & Giá trị thực tiễn:* Nhận mức giá tham chiếu nền đã tách bạch hiệu ứng trôi giá theo vòng đời tồn kho (giá hàng còn bán cao hơn hàng ngừng kinh doanh +39,6% ở máy tính xách tay và +50,9% ở điện thoại). Chẳng hạn, với dòng máy ngừng kinh doanh ASUS D415DA, hệ thống ước lượng mốc nền 8,68 triệu VNĐ (sát giá thực 8,99 triệu thay vì áp nhầm mặt bằng máy đời mới 13,35 triệu), giúp bộ phận thẩm định có cơ sở chính xác trước khi tính thêm khấu hao theo tình trạng ngoại hình thực tế.
- **Đối tượng 3 — Quản trị ngành hàng & Bộ phận nhập hàng bán lẻ (B2B Category & Merchandising Manager):**
    - *Đầu vào & Kịch bản:* Lọc theo chuỗi bán lẻ mục tiêu, ngành hàng và phân khúc giá tại **Thẻ 2 (Cơ hội kinh doanh)** để tìm lỗ hổng nguồn hàng; sau đó nhập cấu hình dự kiến vào **Thẻ 4 (Chế độ mô phỏng mã hàng mới)** để thăm dò khung giá.
    - *Đầu ra & Giá trị thực tiễn:* Nắm rõ vị thế cạnh tranh (tỷ lệ thắng giá đáy, mức trùng lặp danh mục theo chỉ số Jaccard) và danh sách **94 khoảng trống thị trường** kèm các mẫu máy ứng viên có nhu cầu cao và giá bán ghi nhận tại đối thủ. Ở bước mô phỏng giá nhập hàng, hệ thống tự động chặn các tổ hợp phần cứng phi vật lý (như chọn hãng Apple đi kèm vi xử lý Snapdragon hoặc đồ họa rời RTX) và cảnh báo khi cấu hình nằm ngoài vùng dữ liệu huấn luyện.
- **Đối tượng 4 — Chuyên viên kiểm toán danh mục & vận hành sàn (B2B Catalog Hygiene & Pricing Auditor):**
    - *Đầu vào & Kịch bản:* Nạp toàn bộ **10.316 bản ghi danh mục**, lọc theo từng chuỗi bán lẻ và nhóm hành động tại **Thẻ 5 (Kiểm toán bất thường)** cùng **Thẻ 6 (Kiểm toán 20 ca lệch lớn nhất)**.
    - *Đầu ra & Giá trị thực tiễn:* Khoanh vùng gọn **715 bản ghi gắn cờ (chiếm 6,93% tổng danh mục)** đã phân loại sẵn thành 4 nhóm xử lý: tách riêng **401** phụ kiện hoặc máy để bàn gắn nhầm danh mục và **93** lỗi bóc tách thông số ra khỏi **65** dòng máy cao cấp hợp lệ cùng **156** ca lệch giá do khuyến mãi hoặc tồn kho. Nhờ đó, đội ngũ vận hành giảm mạnh khối lượng rà soát thủ công và tránh xóa nhầm các mẫu máy cao cấp giá trị lớn.

### 1.4. Phạm vi và Nguyên tắc triển khai

- **Phạm vi dữ liệu và thời gian:** Nghiên cứu tập trung vào hai ngành hàng chính hãng là máy tính xách tay (**4.874** bản ghi) và điện thoại thông minh (**5.442** bản ghi) — tổng cộng **10.316** dòng niêm yết cùng **15.805** đánh giá người dùng — được thu thập cắt ngang trong giai đoạn **14/10–17/10/2026** từ 5 chuỗi bán lẻ lớn tại Việt Nam (không bao gồm thị trường hàng xách tay hoặc máy cũ trao tay).
- **Đạo đức thu thập và kỷ luật lưu trữ:** Quá trình thu thập chỉ phục vụ mục đích nghiên cứu học thuật, tích hợp cơ chế tự động điều tiết tần suất truy vấn để tránh gây quá tải máy chủ, khóa chống ghi đè đồng thời và tuyệt đối không thu thập thông tin định danh cá nhân nhạy cảm. Toàn bộ dữ liệu thô được lưu trữ bất biến và xử lý theo nguyên tắc chỉ gắn cờ kiểm toán, không xóa bỏ bản ghi gốc.
- **Nguyên tắc chống rò rỉ dữ liệu:** Toàn bộ quy trình mô hình hóa tuân thủ nghiêm ngặt việc chia tập huấn luyện và tập kiểm thử theo cụm sản phẩm cha (tránh để các biến thể màu sắc của cùng một máy lọt sang cả hai tập); loại bỏ hoàn toàn các trường mang thông tin nhãn giá (giá gốc gạch ngang, tỷ lệ giảm giá, nhãn phân cụm có dùng giá, cờ kiểm toán bất thường) khỏi đặc trưng đầu vào; đồng thời chỉ ước lượng các tham số điền khuyết và chỉ số cảm xúc tiên nghiệm trên tập huấn luyện.

## 2. KHẢO SÁT CÔNG TRÌNH KHOA HỌC, BỘ DỮ LIỆU VÀ GIẢI PHÁP KỸ THUẬT

### 2.1. Cơ sở lý thuyết và Các công trình khoa học liên quan

1. **Lý thuyết định giá hưởng lạc (Rosen, 1974):** Nền tảng kinh tế lượng chứng minh giá thị trường của các hàng hóa dị biệt (đặc biệt phù hợp với thiết bị công nghệ) được quyết định bởi một hàm theo tập hợp các thuộc tính cấu thành (vi xử lý, bộ nhớ, màn hình, thương hiệu) cùng mức giá ẩn của từng thuộc tính đó. Đây là cơ sở học thuật giúp dự án định vị mô hình hồi quy như công cụ ước lượng giá trị tham chiếu theo cấu hình thay vì bài toán dự báo chuỗi thời gian.
1. **Quản trị chất lượng dữ liệu đa chiều (Wang & Strong, 1996; DAMA, 2013):** Kế thừa nền tảng đánh giá chất lượng dữ liệu hướng người dùng của Wang & Strong và khung 6 chiều tiêu chuẩn của DAMA (*Tính đầy đủ, Tính chính xác, Tính nhất quán, Tính hợp lệ, Tính duy nhất và Khả năng truy nguyên*), nhóm thiết kế quy trình xử lý 5 tầng theo nguyên tắc chỉ gắn cờ kiểm toán, không xóa dòng gốc.
1. **Phân tích đồ thị, thuật toán Louvain (Blondel và cộng sự, 2008) và Lỗ hổng cấu trúc (Burt, 1992):** Mô hình hóa mạng lưới hai phía *Nhà bán lẻ – Sản phẩm* và mạng lưới tương đồng sản phẩm theo hiệu năng, giá bán để tối ưu hóa chỉ số phân cụm, từ đó phân tách các phân khúc cạnh tranh tự nhiên và chỉ ra các khoảng trống cấu trúc đang bị bỏ ngỏ trên thị trường.
1. **Mô hình ngôn ngữ PhoBERT (Nguyen & Nguyen, 2020) và Mô hình chủ đề LDA (Blei và cộng sự, 2003):** Kết hợp mô hình ngôn ngữ tiền huấn luyện tiếng Việt PhoBERT để xử lý hiệu quả từ lóng, viết tắt và cấu trúc phủ định trong bình luận thương mại điện tử (vượt qua giới hạn của bộ từ điển tĩnh), cùng thuật toán LDA nhằm tự động khai phá các nhóm chủ đề phàn nàn ẩn của khách hàng.
1. **Phát hiện bất thường bằng Isolation Forest (Liu và cộng sự, 2008):** Sử dụng cơ chế phân tách ngẫu nhiên để cô lập các tổ hợp cấu hình – giá bất thường mà không đòi hỏi giả định phân phối chuẩn đa biến, hỗ trợ phân tách dữ liệu lỗi khỏi các dòng sản phẩm cao cấp hợp lệ.
1. **Mô hình tăng cường độ dốc LightGBM (Ke và cộng sự, 2017) và Giải thích cộng tính TreeSHAP (Lundberg & Lee, 2017; Lundberg và cộng sự, 2020):** Khai thác thuật toán cây quyết định tăng cường độ dốc xử lý tốt dữ liệu dạng bảng có giá trị khuyết và tương tác phi tuyến để xây dựng mô hình định giá, kết hợp TreeSHAP nhằm phân rã minh bạch mức đóng góp của từng đặc trưng phần cứng về đơn vị tiền tệ VNĐ. 

### 2.2. Khảo sát bộ dữ liệu công khai và Động lực tự thu thập dữ liệu Việt Nam

Các bộ dữ liệu công khai phổ biến thường dùng cho bài toán định giá và phân tích đánh giá thiết bị công nghệ — như bộ dữ liệu giá máy tính xách tay trên Kaggle (khoảng 1.300 mẫu), các bộ dữ liệu giá điện thoại trên Kaggle/Flipkart hay kho bình luận điện tử của Amazon — đều tồn tại **3 hạn chế lớn** khiến chúng không đáp ứng được yêu cầu thực tế của đề tài:


1. **Lạc hậu thế hệ phần cứng:** Phần lớn dữ liệu cấu hình công khai được thu thập từ giai đoạn 2017–2021 (chủ yếu là bộ xử lý Intel thế hệ 6–10, ổ cứng cơ HDD, bộ nhớ 4–8 GB), thiếu vắng các nền tảng phổ biến hiện hành như Apple Silicon dòng M, Intel Core Ultra, Snapdragon 8 Elite / 8 Elite Gen 5 hay Apple A18/A19/A20 Pro.
1. **Lệch miền thị trường và ngôn ngữ:** Giá niêm yết bằng đô la Mỹ hoặc euro không phản ánh đúng cơ cấu thuế, mặt bằng giá bán lẻ đề xuất của hãng (MSRP) và chính sách bảo hành chính hãng tại Việt Nam (chẳng hạn hàng mã VN/A của Apple). Đồng thời, các kho bình luận tiếng Anh không chứa đặc thù từ lóng, viết tắt và phản ánh hậu mãi bằng tiếng Việt tại 5 chuỗi bán lẻ nội địa.
1. **Thiếu cấu trúc đa sàn và thông tin vòng đời:** Các bộ dữ liệu công khai chủ yếu lưu dạng bảng phẳng từ một nguồn đơn lẻ, tách rời bảng thông số với bảng bình luận và không ghi nhận đồng thời giá gốc gạch ngang lẫn trạng thái còn/hết hàng. Do đó, chúng không thể phục vụ các bài toán cốt lõi của đồ án như kiểm định chiết khấu liên sàn, đo hiệu ứng trôi giá tồn kho và xây dựng đồ thị cạnh tranh.


Từ ba hạn chế trên, việc tự xây dựng hệ thống thu thập dữ liệu thực địa đồng bộ cả thông số kỹ thuật lẫn đánh giá người dùng từ 5 chuỗi bán lẻ chính hãng tại Việt Nam là yêu cầu bắt buộc. 

### 2.3. Tổng quan lựa chọn công cụ và giải pháp theo 8 phân hệ KHDL

Bảng dưới đây tổng hợp các công cụ, thuật toán và lý do lựa chọn tương ứng với 8 phân hệ xuyên suốt chu trình khoa học dữ liệu của đề tài:


| **Khâu trong quy trình KHDL** | **Công cụ & Giải pháp kỹ thuật lựa chọn** | **Lý do lựa chọn phù hợp thực tế** |
| :---: | :---: | :---: |
| 1. Phân tích nghiệp vụ & Thu thập | Python Scrapy; khai thác linh hoạt GraphQL, REST API, JSON-LD và HTML kết xuất phía máy chủ; lưu trữ JSONL bất biến; cơ chế khóa tiến trình chống ghi đè. | Thích ứng 5 kiến trúc trang web khác nhau nhưng vẫn bảo đảm một hợp đồng dữ liệu thô thống nhất và truy vết nguyên bản 100%. |
| 2. Quản trị & Tích hợp dữ liệu | Quy trình xử lý 5 tầng (từ tầng thô đến tầng chuẩn hóa và dữ liệu đầu ra), kho dữ liệu lược đồ hình sao 5 bảng, 14 cổng kiểm soát chất lượng tự động. | Bảo toàn 100% dòng gốc theo nguyên tắc chỉ gắn cờ kiểm toán, tránh điền khuyết mù quáng và ngăn lỗi nhân bản dòng khi nối bảng đánh giá. |
| 3. Khám phá & Kiểm định (EDA) | Pandas, SciPy, Seaborn/Matplotlib; biến đổi logarit; tương quan Spearman (ρ), kiểm định Kruskal-Wallis (H), ANOVA thang log, Mann-Whitney U và chỉ số đa cộng tuyến VIF. | Phân phối giá lệch phải rất mạnh (độ lệch tới +7,38) nên bắt buộc dùng thang log và thống kê phi tham số; kiểm định VIF nhằm bảo đảm đặc trưng không đa cộng tuyến trước khi mô hình hóa và giải thích. |
| 4. Đồ thị Thị trường & Khoảng trống | Chuẩn hóa thông số bằng mô hình ngôn ngữ lớn có bộ nhớ đệm, đối chiếu điểm hiệu năng Notebookcheck, mã băm SHA-256 trên 7 trường phần cứng, NetworkX, thuật toán Louvain, PyVis. | Khắc phục việc 5 sàn không dùng chung mã hàng, lượng hóa mức trùng lặp danh mục bằng chỉ số Jaccard và phát hiện khoảng trống nhập hàng theo hiệu năng thực. |
| 5. Khai phá Văn bản đánh giá (NLP) | Tiền xử lý tiếng Việt 7 bước (58 quy tắc từ lóng/viết tắt tĩnh và 26 nhóm luật khử nhập nhằng ngữ cảnh), mô hình nền TF-IDF đối sánh với PhoBERT, khai phá chủ đề LDA và phân tích cảm xúc theo khía cạnh ABSA. | Bóc tách phàn nàn kỹ thuật thực tế bị che lấp dưới 80,08% đánh giá 5 sao và xử lý an toàn cho 73,10% sản phẩm chưa có bình luận văn bản. |
| 6. Kiểm toán Bất thường | Tổ hợp 3 tầng gồm bộ quy tắc miền vật lý, khoảng tứ phân vị thang log (Log-IQR) theo từng hãng và thuật toán Isolation Forest (300 cây), phân tách 4 nhóm hành động xử lý. | Không phụ thuộc giả định phân phối chuẩn, tách bạch dữ liệu lỗi và phụ kiện gắn nhầm danh mục khỏi 65 dòng máy cao cấp hợp lệ để tránh xóa nhầm dữ liệu giá trị. |
| 7. Mô hình Định giá Hợp lý | Bộ tạo đặc trưng phần cứng không rò rỉ, biến đổi mục tiêu ln(1 + Giá), chia tập theo cụm sản phẩm cha, đối sánh 6 mô hình hồi quy (3 họ thuật toán Ridge, Random Forest, LightGBM cho 2 ngành hàng). | Xây dựng thước đo giá trị tham chiếu độc lập cho máy tính xách tay và điện thoại kèm 4 chốt chặn chống rò rỉ dữ liệu nhãn giá. |
| 8. Thẩm định, XAI & Ứng dụng | Giao thức đánh giá độc lập 3 chiều (độ chính xác, hiệu năng, độ bền vững), thực nghiệm cắt bỏ đặc trưng (S1–S4) và độ nhạy lọc ngoại lai (S5a, S5b), giải thích TreeSHAP quy đổi VNĐ, ứng dụng Streamlit 6 thẻ chức năng, kiểm thử tự động pytest. | Hợp nhất kết quả 7 phân hệ thượng nguồn thành công cụ hỗ trợ quyết định trực quan, minh bạch tới từng triệu VNĐ và kiểm chứng độ tin cậy bằng 436 kịch bản kiểm thử tự động. |

*Bảng 2.1: Tổng hợp lựa chọn công cụ, thuật toán và lý do áp dụng cho 8 phân hệ Khoa học Dữ liệu.*

## 3. THU THẬP DỮ LIỆU ĐA NGUỒN BẤT BIẾN (Phạm Văn Quyết — 202416331)

### 3.1. Mục tiêu, Phạm vi và Vai trò trong quy trình Khoa học Dữ liệu

Phân hệ này đảm nhiệm hai nhiệm vụ nền tảng: (i) cùng nhóm định hình bài toán nghiệp vụ khoa học dữ liệu cho thị trường bán lẻ công nghệ tại Việt Nam; và (ii) xây dựng hệ thống thu thập dữ liệu tự động nhằm gom đầy đủ thông tin sản phẩm lẫn đánh giá khách hàng cho hai ngành hàng máy tính xách tay và điện thoại thông minh trên cả 5 chuỗi bán lẻ chính hãng (CellphoneS, Thế Giới Di Động, FPT Shop, Hoàng Hà Mobile và Viettel Store). Toàn bộ dữ liệu được thu thập cắt ngang trong giai đoạn **14/10–17/10/2026**. Ở tầng này, hệ thống tuân thủ nguyên tắc bảo toàn nguyên bản dữ liệu thô, tuyệt đối không ép kiểu hay chỉnh sửa giá trị gốc nhằm bảo đảm khả năng kiểm chứng và truy nguyên về sau.

### 3.2. Kiến trúc hệ thống thu thập thích ứng theo từng nguồn

Hệ thống được xây dựng trên nền tảng Python và khung công cụ Scrapy theo kiến trúc mô-đun hóa: một bộ điều phối trung tâm quản lý danh mục nguồn dữ liệu, kế thừa một lớp thu thập nền dùng chung và tách thành 5 bộ thu thập chuyên biệt thích ứng với cấu trúc kỹ thuật riêng của từng trang web:


- **CellphoneS:** Khai thác giao diện GraphQL cho cả danh mục sản phẩm và đánh giá người dùng; xử lý tường minh quan hệ phân cấp giữa sản phẩm cha và các biến thể cấu hình, màu sắc con, đồng thời ghi nhận đầy đủ trạng thái tồn kho và giá gốc gạch ngang.
- **Thế Giới Di Động (TGDĐ):** Kết hợp giao diện lập trình phân trang danh mục, trang chi tiết thông số kỹ thuật và nguồn giao diện đánh giá riêng biệt.
- **FPT Shop:** Khai thác giao diện tìm kiếm và phân trang danh mục kết hợp bóc tách trang chi tiết cùng dữ liệu có cấu trúc JSON-LD.
- **Viettel Store:** Truy vấn các điểm cuối tải dữ liệu bất đồng bộ (AJAX) theo danh mục, kết hợp phân tích cây cấu trúc tài liệu HTML để lấy thông số kỹ thuật và phản hồi khách hàng.
- **Hoàng Hà Mobile:** Phân tích mã HTML kết xuất phía máy chủ kết hợp JSON-LD; tích hợp bộ lọc ngữ nghĩa giá chuyên biệt nhằm tách đúng giá bán thẳng khỏi giá hội viên, giá trả góp hoặc giá phụ kiện mua kèm.

### 3.3. Hợp đồng Dữ liệu Thô và Cơ chế Đảm bảo An toàn vận hành

Mọi bản ghi thu thập đều được đóng gói thống nhất theo hai hợp đồng lược đồ bất biến lưu dưới định dạng JSONL (mỗi dòng là một đối tượng độc lập) kèm trọn vẹn gói dữ liệu phản hồi gốc từ máy chủ:

- **Hợp đồng dữ liệu sản phẩm (25 trường):** Gồm 4 nhóm thông tin cốt lõi — định danh và liên kết (nguồn bán lẻ, ngành hàng, mã sản phẩm, mã biến thể, đường dẫn), giá bán và kho (giá niêm yết gốc, giá gạch ngang gốc, trạng thái kho), đặc tính thô (tên máy, thương hiệu, tập thông số kỹ thuật nguyên bản, điểm sao, lượt đánh giá) và gói dữ liệu phản hồi nguyên mẫu.
- **Hợp đồng dữ liệu đánh giá (19 trường):** Ghi nhận mã đánh giá, mã liên kết tới sản phẩm gốc, số sao chấm điểm, nội dung văn bản bình luận, dấu thời gian đăng tải, phản hồi từ cửa hàng (nếu có) và bản lưu phản hồi gốc.


Để bảo đảm thu thập ổn định và có trách nhiệm với máy chủ đích, hệ thống tích hợp **5 lớp bảo vệ vận hành**:

1. *Chặn lặp phân trang:* Tự động dừng khi phát hiện trang lặp hoặc hết danh mục, tránh vòng lặp vô hạn.
1. *Chống trùng lặp bản ghi:* Loại bỏ các yêu cầu truy vấn và mục hàng trùng khóa ngay trong phiên chạy.
1. *Điều tiết tốc độ và thử lại tự động:* Tự động giãn nhịp truy vấn theo độ trễ máy chủ và thử lại có kiểm soát khi gặp lỗi mạng tạm thời.
1. *Khóa tiến trình nguyên tử:* Ngăn nhiều phiên thu thập chạy chồng chéo gây ghi đè dữ liệu đồng thời.
1. *Lưu trữ ảnh chụp bất biến:* Mỗi đợt thu thập được lưu thành một phiên bản độc lập gắn tường minh mã nguồn và dấu thời gian, không ghi đè lên các đợt dữ liệu trước đó.

### 3.4. Kết quả thu thập và Phát hiện rút ra ngay từ tầng Raw

Toàn bộ dữ liệu sau thu thập đạt **100% tuân thủ cấu trúc lược đồ hợp đồng** (đầy đủ 25 trường sản phẩm và 19 trường đánh giá theo quy ước, giữ nguyên giá trị rỗng tại các trường trang gốc không hiển thị). Quy mô thu thập chi tiết theo từng chuỗi bán lẻ được tổng hợp ở bảng dưới đây:


| **Nguồn bán lẻ** | **Laptop (dòng)** | **Điện thoại (dòng)** | **Tổng dòng niêm yết** | **Tỷ trọng** | **Đánh giá Laptop** | **Đánh giá Điện thoại** | **Tổng đánh giá** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CellphoneS** | 3.912 | 3.935 | **7.847** | 76,07% | 1.898 | 9.296 | **11.194** |
| **Thế Giới Di Động** | 490 | 707 | **1.197** | 11,60% | 99 | 2.329 | **2.428** |
| **FPT Shop** | 356 | 464 | **820** | 7,95% | 602 | 1.092 | **1.694** |
| **Hoàng Hà Mobile** | 93 | 192 | **285** | 2,76% | 0 | 0 | **0** |
| **Viettel Store** | 23 | 144 | **167** | 1,62% | 63 | 426 | **489** |
| **Tổng 5 sàn** | **4.874** | **5.442** | **10.316** | **100,00%** | **2.662** | **13.143** | **15.805** |

*Bảng 3.1: Quy mô thu thập dữ liệu sản phẩm và đánh giá khách hàng trên 5 chuỗi bán lẻ công nghệ tại Việt Nam.*

Từ dữ liệu tầng thô, hai phát hiện quan trọng được bàn giao ngay cho các phân hệ phía sau:


- **Giải mã tỷ trọng 76,07% của CellphoneS:** Con số này không đồng nghĩa quy mô hàng đang mở bán của CellphoneS lớn gấp hơn 6,5 lần Thế Giới Di Động, mà chủ yếu xuất phát từ **chính sách lưu trữ danh mục vòng đời dài**: CellphoneS vẫn giữ nguyên trên danh mục rất nhiều mẫu máy đời cũ đã hết tồn kho hoặc ngừng sản xuất để duy trì lượng truy cập tìm kiếm, trong khi Thế Giới Di Động và FPT Shop ẩn nhanh các mẫu ngừng kinh doanh. Bên cạnh đó, sự chênh lệch còn đến từ cơ cấu ngành hàng (Viettel Store và Hoàng Hà Mobile kinh doanh rất ít máy tính xách tay) và mức độ tách lẻ các biến thể màu sắc thành từng bản ghi riêng trong dữ liệu nguồn giữa các sàn.
- **Bất đối xứng dữ liệu đánh giá:** Ngành hàng điện thoại thu hút lượng đánh giá gấp gần 5 lần máy tính xách tay (**13.143** so với **2.662**). Đáng chú ý, Hoàng Hà Mobile không công khai nguồn bình luận văn bản (0 đánh giá), Viettel Store có **489** bản ghi chỉ lưu số sao không kèm nội dung chữ (cùng 447 bản ghi chỉ chấm sao không kèm văn bản tại 3 sàn còn lại — gồm 293 ở Thế Giới Di Động, 148 ở CellphoneS và 6 ở FPT Shop — khiến tập bình luận có văn bản thực tế là 14.869/15.805). Thực trạng này đặt cơ sở trực tiếp cho việc thiết kế cơ chế xử lý sản phẩm thiếu bình luận tại **Phần 7**.


**Ý nghĩa công việc:** Phân hệ thu thập đã xây dựng thành công bộ dữ liệu thực địa chính hãng cập nhật tại Việt Nam, khắc phục hoàn toàn điểm yếu lạc hậu thế hệ của các bộ dữ liệu quốc tế công khai, đồng thời bảo toàn 100% bằng chứng gốc để các phân hệ hạ nguồn dễ dàng truy nguyên giá tại nguồn và kiểm toán sai lệch danh mục.

## 4. QUẢN TRỊ CHẤT LƯỢNG, TÍCH HỢP VÀ CHUẨN HÓA DỮ LIỆU ĐA TẦNG (Hà Đức Anh — 20235001)

### 4.1. Mục tiêu và Thách thức dữ liệu thực tế

Tiếp nhận **10.316 bản ghi sản phẩm** và **15.805 bản ghi đánh giá** từ phân hệ thu thập, dữ liệu thô bộc lộ rõ tính không đồng nhất của thương mại điện tử đa sàn: giá bán khi thì lưu dạng số nguyên, khi là chuỗi tiền tệ `"24.990.000 ₫"`, khi lại bằng `0` (trạng thái "Liên hệ"); thông số kỹ thuật nằm rải rác trong cấu trúc JSON tiếng Việt thiếu chuẩn chung; còn giá trị số sao bằng `0` được nhiều trang dùng làm mã báo khuyết dữ liệu. Phân hệ này xây dựng quy trình chuẩn hóa theo tư duy kho dữ liệu nhằm cung cấp nguồn dữ liệu sạch, nhất quán và có cơ chế kiểm toán chất lượng cho toàn bộ 6 phân hệ phía sau.

### 4.2. Kiến trúc quy trình 5 vùng dữ liệu và Nguyên lý chỉ gắn cờ, không xóa dòng

Quy trình xử lý tự động gồm **11 bước liên hoàn** (từ tiếp nhận tệp thô, chuẩn hóa kiểu dữ liệu, bóc tách thuộc tính, hợp nhất kho hình sao đến chạy cổng kiểm toán và xuất bản dữ liệu), tổ chức thành **5 vùng lưu trữ**:

```
Dữ liệu thô (raw) → Vùng trung gian (staging) → Vùng làm sạch & chuẩn hóa (silver) → Kho dữ liệu tích hợp (gold) → Vùng xuất phẳng phục vụ mô hình hóa (processed, xuất song song từ kho tích hợp)
```
Xuyên suốt cả 5 vùng là nguyên lý **"Không xóa dòng — Chỉ gắn cờ kiểm toán"**: mọi bản ghi bị thiếu giá, lỗi chuyển đổi định dạng hay chưa có điểm đánh giá đều được giữ nguyên tại kho trung tâm kèm các cờ trạng thái tương ứng. Cách làm này giúp các phân hệ hạ nguồn tự chủ động lọc đúng tập mẫu theo từng mục tiêu phân tích mà vẫn giữ trọn khả năng truy vết về bản ghi gốc.


### 4.3. Làm sạch và Chuẩn hóa ngữ nghĩa tại tầng Silver

- **Chuẩn hóa giá bán theo từng sàn:** Chuyển đổi đồng nhất giá niêm yết và giá gốc gạch ngang về kiểu số thực (đơn vị VNĐ). Các bản ghi có giá bằng `0` được giữ nguyên giá trị gốc kèm cờ báo thiếu giá để các phân hệ thống kê và mô hình hóa phía sau lọc bỏ có kiểm soát, không làm méo mặt bằng giá.
- **Bóc tách 14 thông số phần cứng cốt lõi:** Kết hợp đối khớp nhãn thuộc tính với biểu thức chính quy cho **8 trường định lượng** và bộ luật lọc nội tuyến cho **6 trường văn bản**. Hệ thống tích hợp sẵn các luật chặn nhiễu (như ngăn chuỗi tiền tệ lọt vào trường chuẩn kết nối mạng, lọc thông số dải màu `%sRGB` khỏi trường màu sắc) và giữ nguyên giá trị rỗng khi không bóc tách được chắc chắn, tuyệt đối không điền khuyết suy đoán ở tầng nền.



| **Nhóm thuộc tính** | **Các trường chuẩn hóa tại tầng Silver** | **Ví dụ giá trị chuẩn hóa** |
| :---: | :---: | :---: |
| Bộ nhớ & Lưu trữ | *installed_ram_gb, max_ram_gb, storage_gb* | 16, 32, 512 |
| Vi xử lý & Đồ họa | *cpu_norm, gpu_norm* | Intel Core i5-1235U, NVIDIA RTX 3050 |
| Pin & Nguồn sạc | *battery_mah, battery_wh, charger_watt* | 4.500, 57,5, 65 |
| Màn hình & Camera | *screen_size_inch, display_type_norm, camera_mp* | 15,6, IPS, 50 |
| Hệ thống & Kết nối | *operating_system_norm, network_type_norm, color_norm* | Windows 11, 5G, Xanh Dương |

*Bảng 4.1: Hệ thống 14 thông số phần cứng cốt lõi được bóc tách và chuẩn hóa tại tầng Silver.*

- **Chuẩn hóa thương hiệu, trạng thái kho và điểm sao:** Gom tên thương hiệu về dạng chuẩn (ví dụ `"Asus"` và `"ASUS"` cùng ánh xạ về `"ASUS"`), thống nhất trạng thái còn hàng hoặc ngừng kinh doanh, đồng thời tách bạch giá trị `0` sao thành giá trị rỗng kèm cờ chưa có đánh giá để không kéo tụt điểm trung bình của các mẫu máy mới ra mắt.

### 4.4. Tích hợp kho dữ liệu tại tầng Gold và Kiểm soát chất lượng

Ở tầng tích hợp, quy trình thiết lập khóa định danh sản phẩm cha theo từng sàn (`source_parent_id`) để phân tách rõ cấp độ **biến thể niêm yết (10.316 dòng)** với **sản phẩm cha (7.051 sản phẩm)**. Thiết kế này ngăn chặn triệt để lỗi nhân bản tích Đề-các lên tới **45.651 dòng** (gấp gần 3 lần tập **15.805** đánh giá gốc) khi ghép nối bảng sản phẩm với bảng bình luận. Song song đó, bảng ánh xạ khóa chéo (`listing_id_crosswalk.csv`, đủ 10.316 dòng) bảo đảm đồng bộ tuyệt đối mã từng dòng niêm yết xuyên suốt toàn hệ thống.

Mô hình lưu trữ tại tầng Gold được tổ chức theo hướng lược đồ hình sao xoay quanh bảng chiều sản phẩm cha gồm 5 bảng chính:


| **Bảng tầng Gold** | **Số dòng** | **Số cột** | **Vai trò trong Kho dữ liệu Hình sao** |
| :---: | :---: | :---: | :---: |
| *fact_listings* | 10.316 | 81 | Bảng sự kiện sản phẩm đầy đủ kèm toàn bộ cờ kiểm toán |
| *fact_listings_features* | 10.316 | 31 | Khung nhìn đặc trưng chuẩn hóa phục vụ phân tích & định giá |
| *fact_reviews* | 15.805 | 40 | Bảng sự kiện đánh giá khách hàng đã chuẩn hóa |
| *dim_source_parents* | 7.051 | 11 | Bảng chiều sản phẩm cha theo nguồn & ngành hàng |
| *fact_review_replies* | 108 | 23 | Bảng phản hồi của quản trị viên / cửa hàng |

*Bảng 4.2: Kiến trúc 5 bảng trong Kho dữ liệu Hình sao (Star Schema) tại tầng Gold.*

**Kết quả kiểm toán chất lượng:** Toàn bộ **14/14 cổng kiểm soát chất lượng tự động** ở khâu nghiệm thu đều đạt yêu cầu — bảo toàn 100% số dòng gốc qua các tầng, không có bản ghi trùng khóa định danh sản phẩm hay đánh giá, điểm sao chuẩn hóa nằm gọn trong miền **`[1, 5]`** và khớp 100% khóa liên kết giữa các bảng sự kiện. Bộ dữ liệu chuẩn hóa cuối cùng được bàn giao tại *`data/processed/products_processed.jsonl`* (10.316 dòng) và *`data/processed/reviews_processed.jsonl`* (15.805 dòng).


**Ý nghĩa công việc:** Thiết lập một nguồn dữ liệu chuẩn duy nhất kết nối xuyên suốt 6 phân hệ hạ nguồn thông qua khóa sản phẩm cha và bảng ánh xạ khóa chéo, loại bỏ hoàn toàn lỗi nhân bản khi nối bảng và giữ nguyên cấu trúc dữ liệu khuyết thực tế để các mô hình phía sau không bị thiên lệch.

## 5. PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA) VÀ QUY LUẬT GIÁ THỊ TRƯỜNG (Hoàng Phúc Hưng — 202416216)

### 5.1. Mục tiêu, Dữ liệu đầu vào và Phương pháp kiểm định

Phân hệ khám phá dữ liệu thực hiện phân tích tự động hóa trên toàn bộ **10.316 bản ghi** chuẩn hóa từ tầng dữ liệu đầu ra, tổng hợp thành 5 sổ tay phân tích, 36 bảng thống kê và 15 biểu đồ trực quan độ phân giải cao. Do phân phối giá thiết bị công nghệ lệch phải rất mạnh, quy trình kết hợp nhóm **thống kê bền vững** (trung vị, khoảng tứ phân vị IQR) cùng các **chỉ số hình dáng phân phối** (độ lệch, độ nhọn); sử dụng phép biến đổi **log₁₀(Giá)** để trực quan hóa phân phối và đề xuất biến đổi mục tiêu **ln(1 + Giá)** cho mô hình định giá. Các giả thuyết thị trường được kiểm chứng bằng tương quan thứ hạng Spearman (ρ), kiểm định phi tham số Kruskal-Wallis (H), phân tích phương sai ANOVA (F) trên thang logarit, kiểm định Mann-Whitney U và kiểm toán đa cộng tuyến thông qua hệ số phóng đại phương sai (VIF).

### 5.2. Các phát hiện định lượng trọng tâm

1. **Cấu trúc thị phần tập trung ở máy tính xách tay nhưng phân mảnh ở điện thoại thông minh:**
    - Ở mảng máy tính xách tay, 7 thương hiệu dẫn đầu — ASUS (23,88%), Apple (19,72%), Lenovo (15,18%), HP (10,73%), Dell (10,16%), MSI (8,00%) và Acer (7,28%) — chiếm tới **94,95%** danh mục. Ngược lại, ở mảng điện thoại thông minh, 3 hãng đứng đầu là Samsung (17,92%), Xiaomi (17,42%) và Apple (13,27%) mới chiếm **48,61%**, phần còn lại phân tán rộng giữa OPPO, Vivo, Realme, Honor và Tecno.
    - *Quyết định thiết kế:* Tập đặc trưng thương hiệu ở mảng điện thoại cần xử lý cẩn thận nhóm hãng chiếm tỷ trọng nhỏ (gom nhóm đuôi dài hoặc mã hóa có điều chuẩn) để tránh quá khớp khi huấn luyện mô hình ở Phần 9.
1. **Phân phối giá lệch phải cực đoan và Quyết định dùng Logarithm:**
    - Trong 10.316 bản ghi có **8.548** bản ghi mang giá dương hợp lệ (4.222 máy tính xách tay, 4.326 điện thoại thông minh — trước bước lọc phụ kiện và ngoại lai ở các phần sau) cùng **1.768** bản ghi thiếu giá hoặc giá bằng 0.
    - Trên thang VNĐ gốc, máy tính xách tay có trung vị **26,84 triệu** nhưng trung bình bị kéo vọt lên **32,99 triệu** (độ lệch +2,89, đỉnh 269,99 triệu); điện thoại có trung vị **7,99 triệu** nhưng trung bình lên tới **13,99 triệu** (độ lệch +7,38, độ nhọn +170,71 do sự xuất hiện của các dòng máy siêu cao cấp và bản ghi nhiễu danh mục). Sau khi biến đổi log₁₀, độ lệch giảm mạnh về **+0,29** (máy tính xách tay) và **−0,58** (điện thoại).
    - *Quyết định thiết kế:* Bắt buộc dùng trung vị khi báo cáo mặt bằng giá, đồng thời áp dụng thang logarit cho cả kiểm toán ngoại lai theo khoảng tứ phân vị (Phần 8) lẫn biến mục tiêu của mô hình định giá (Phần 9).
1. **Bản chất giá gốc gạch ngang (MSRP của hãng) và sự phân hóa mức chiết khấu trên 5 sàn:**
    - Tính trên toàn bộ 10.316 dòng niêm yết, có tới **75,0% (7.737 bản ghi)** hiển thị giảm giá so với giá gốc gạch ngang, với biên độ chiết khấu trung bình toàn thị trường là **11,50%** (trung vị **8,34%**) và phân hóa mạnh giữa các chuỗi: Hoàng Hà Mobile 20,81%, Viettel Store 14,53%, CellphoneS 11,70%, Thế Giới Di Động 9,05% và FPT Shop 7,95% (**Hình 5.1**).
    - Để kiểm chứng nguồn gốc giá gạch ngang, nhóm đối chiếu chéo trên **383 sản phẩm chuẩn** (lọc từ 4.414 sản phẩm chuẩn ở Phần 6 đáp ứng điều kiện có mặt từ 2 sàn trở lên và cùng hiển thị giá gạch ngang). Kết quả cho thấy trung vị chênh lệch giá gạch ngang giữa các sàn bằng đúng **0,00%**, với **59,8% (229/383)** khớp tuyệt đối từng đồng và **65,3% (250/383)** chênh không quá 2% — riêng mảng điện thoại đạt 75,0% khớp tuyệt đối và 81,2% chênh không quá 2% (Xiaomi 92,6%, Honor 92,3%, OPPO 83,3%, Samsung 81,8%, Apple 72,1%). Bằng chứng này xác nhận giá gốc gạch ngang chủ yếu lấy từ giá bán lẻ đề xuất của hãng lúc mở bán, và mức giảm sâu của Hoàng Hà Mobile (15,44% trên nhóm đối đầu) bắt nguồn từ việc chuỗi này định giá bán thực tế bám sát đáy thị trường (trung vị chênh giá thực so với đáy trên nhóm đối đầu chỉ +0,24%, trong khi trung vị lệch giá gốc đúng 0,00%).
    - Dù vậy, vẫn có **24,5% (94/383)** sản phẩm chuẩn (32,3% máy tính xách tay và 13,8% điện thoại; trong đó 8,1% lệch trên 15%) có giá gạch ngang giữa các sàn vênh nhau trên 5% trên cùng một mã nhà sản xuất do cập nhật bảng giá đề xuất không đồng bộ (chẳng hạn HONOR X7d 5G 8GB/256GB ghi 7,99 triệu ở 3 sàn so với 10,49 triệu ở sàn còn lại; ASUS TUF A15 FA506NCG-HN396W ghi 32,99 triệu so với 37,99 triệu; Lenovo IdeaPad Slim 3 83RQ002NVN có tới 3 mốc 26,49 triệu, 28,99 triệu và 29,99 triệu). Cộng thêm việc Thế Giới Di Động chỉ hiển thị giá gạch ngang trên 37,3% danh mục toàn sàn (59,5% trên nhóm đối đầu, thấp hơn hẳn mức 82,6%–86,7% của 4 chuỗi còn lại), chỉ nhìn vào "% giảm giá" không đủ cơ sở để kết luận mức giá thực đang hời hay đắt.


![Hình 5.1](../../src/eda/outputs/figures/fig_1_2_discount_rate_by_source.png)

*Hình 5.1: So sánh phân bố tỷ lệ chiết khấu so với giá gốc gạch ngang (MSRP) trên 5 chuỗi bán lẻ công nghệ tại Việt Nam.*


1. **Cơ chế khuyết dữ liệu cấu trúc theo ngành hàng (*****Category-Specific MAR*****):**
    - Tỷ lệ khuyết thông số phân hóa hoàn toàn theo đặc thù sản phẩm: dung lượng pin theo đơn vị Wh khuyết **99,94%** ở điện thoại nhưng có mặt ở **40,95%** máy tính xách tay; ngược lại dung lượng pin theo mAh hiện diện ở **75,93%** điện thoại nhưng khuyết tới **99,45%** máy tính xách tay; thông số đồ họa chỉ khuyết **4,80%** ở máy tính xách tay nhưng khuyết **69,96%** ở điện thoại.
    - *Quyết định thiết kế:* Vì cấu trúc dữ liệu khuyết phụ thuộc hoàn toàn vào danh mục sản phẩm (dạng khuyết cấu trúc có điều kiện theo ngành hàng), toàn bộ quy trình kiểm toán bất thường và mô hình định giá bắt buộc tách thành hai nhánh hoàn toàn độc lập cho máy tính xách tay và điện thoại thông minh.
1. **Đối lập triết lý định giá Laptop vs. Smartphone và "Ba Nghịch lý Phần cứng":**
    - Máy tính xách tay vận hành theo logic **tài sản năng suất**: dung lượng bộ nhớ RAM dẫn dắt giá bán mạnh nhất (ρ = +0,744, trung vị giá tăng **5,12 lần** từ 18,99 triệu ở mức 8 GB lên 97,14 triệu từ 64 GB trở lên), tiếp đến là phân cấp vi xử lý (H = 2099,48; dòng Core i9/Ryzen 9 đắt gấp 4,60 lần Core i3), dung lượng pin Wh (ρ = +0,665) và công suất bộ sạc W (ρ = +0,623).
    - Điện thoại thông minh vận hành theo logic **bậc thang lưu trữ, màn hình và thương hiệu**: dung lượng lưu trữ đứng đầu (ρ = +0,703, trung vị giá tăng **11,97 lần** từ 3,49 triệu ở mức từ 64 GB trở xuống lên 41,79 triệu từ 1 TB trở lên); tấm nền OLED/AMOLED (trung vị 15,99 triệu) đắt gấp **4,21 lần** màn hình IPS/LCD (3,80 triệu, F = 2.902,99 (làm tròn 2.903,0 trên Hình 5.2)); và thương hiệu tạo phân hóa sâu (H = 2335,59; trung vị Apple đạt 25,49 triệu so với Samsung 15,84 triệu).
    - **Ba nghịch lý phần cứng** cảnh báo người tiêu dùng (**Hình 5.2**): (i) dung lượng pin 5.000 mAh đã bão hòa ở mọi tầm giá điện thoại (ρ = +0,036); (ii) số chấm máy ảnh tương quan rất yếu với giá bán (ρ = +0,179) do các dòng phổ thông chạy đua thông số 50–108 MP; và (iii) kích thước màn hình máy tính xách tay tương quan yếu (ρ = +0,143) vì dòng máy mỏng nhẹ cao cấp 13–14 inch có giá ngang bằng hoặc cao hơn máy phổ thông 15,6 inch.
    - *Quyết định thiết kế:* Kết quả này vừa được trực quan hóa trực tiếp tại Thẻ 1 để cảnh báo người mua, vừa định hướng ưu tiên xây dựng đặc trưng hiệu năng vi xử lý/đồ họa, phân loại tấm nền và công suất sạc cho mô hình định giá ở Phần 9.


![Hình 5.2](../../src/eda/outputs/figures/fig_2_2_pricing_drivers_comparison.png)

*Hình 5.2: Đối lập cấu trúc nhân tố dẫn dắt giá bán giữa Laptop và Smartphone cùng các thông số marketing bão hòa.*


1. **Hiệu ứng "Trôi giá theo vòng đời tồn kho" (*****Lifecycle Price Drift*****):**
    - Kiểm định Mann-Whitney U khẳng định nhóm hàng đang mở bán có mặt bằng giá cao hơn hẳn nhóm đã hết hàng hoặc ngừng kinh doanh (**Hình 5.3**): chênh **+9,50 triệu VNĐ (+39,6%, p = 3,98 × 10⁻³⁷)** ở máy tính xách tay và **+3,30 triệu VNĐ (+50,9%, p = 1,02 × 10⁻¹⁷)** ở điện thoại thông minh.
    - *Quyết định thiết kế:* Do các dòng máy ngừng bán lưu giữ cả mặt bằng cấu hình thế hệ cũ lẫn mức giá xả kho cuối vòng đời, biến trạng thái hết tồn kho trở thành đặc trưng đầu vào bắt buộc bàn giao cho phân hệ định giá nhằm tách bạch máy đang kinh doanh khỏi hàng cũ.


![Hình 5.3](../../src/eda/outputs/figures/fig_3_3_availability_price_comparison.png)

*Hình 5.3: So sánh phân phối giá giữa nhóm còn hàng (in_stock) và hết hàng (out_of_stock) minh họa hiện tượng trôi giá tồn kho.*

### 5.3. Kiểm toán Đa cộng tuyến (VIF) và Khuyến nghị chống rò rỉ dữ liệu

Toàn bộ các biến định lượng đưa vào kiểm toán đều đạt hệ số VIF không quá **1,58** ở máy tính xách tay và tối đa **2,98** ở điện thoại thông minh (đều nhỏ hơn ngưỡng cảnh báo 5,0). Kết quả này xác nhận tập đặc trưng đầu vào không bị đa cộng tuyến nghiêm trọng — bảo đảm độ ổn định trọng số cho mô hình hồi quy tuyến tính và tránh hiện tượng phân tán giá trị đóng góp khi giải thích bằng TreeSHAP. Song song đó, bảng kiểm toán rò rỉ dữ liệu chốt ba khuyến nghị bắt buộc cho Phần 9: loại bỏ tuyệt đối giá gốc gạch ngang và tỷ lệ giảm giá khỏi tập đặc trưng đầu vào (nhằm tránh lộ trực tiếp thông tin nhãn giá), đồng thời bổ sung trạng thái hết tồn kho và công suất bộ sạc (nhân tố tương quan mạnh +0,623 ở máy tính xách tay) vào tập biến dự báo.

**Ý nghĩa công việc:** Phân hệ khám phá dữ liệu vừa cung cấp tri thức tiêu dùng thực tiễn giúp người mua tránh bẫy "% giảm giá" và thông số quảng cáo bão hòa (trình bày tại Thẻ 1), vừa mang lại hệ thống bằng chứng thống kê quyết định trực tiếp kiến trúc kỹ thuật của toàn dự án (tách đôi quy trình hai ngành hàng, chuyển đổi biến mục tiêu sang thang logarit và kiểm soát chặt hiệu ứng vòng đời tồn kho).

## 6. **PHÂN TÍCH MẠNG LƯỚI CẠNH TRANH VÀ KHAI PHÁ CƠ HỘI KINH DOANH DỰA TRÊN ĐỒ THỊ** (Nguyễn Chính Minh — 202416293)

### 6.1. Mục tiêu và Kiến trúc Pipeline Đồ thị Thị trường

Phân hệ Đồ thị Thị trường giải quyết bài toán 5 chuỗi bán lẻ không dùng chung mã hàng công khai thông qua kiến trúc hai tầng (**Tầng 1 — Tạo nền đồ thị** xuất các tệp nền và **Tầng 2 — Phân tích cơ hội** tính nhu cầu, phát hiện điểm mù, đề xuất sản phẩm) triển khai thành **5 bước** tự động: (1) chuẩn hóa tên dòng máy sạch và thông số cấu hình bằng mô hình ngôn ngữ lớn có bộ nhớ đệm; (2) đối chiếu điểm hiệu năng độc lập từ cơ sở dữ liệu **Notebookcheck**; (3) đồng nhất thực thể sản phẩm chuẩn liên sàn bằng mã băm SHA-256 (cắt 16 ký tự hex) trên 7 trường phần cứng cốt lõi (thương hiệu, tên dòng máy sạch, vi xử lý, dung lượng RAM, bộ nhớ lưu trữ, bộ xử lý đồ họa — áp dụng cho máy tính xách tay — và kích thước màn hình làm tròn 1 chữ số thập phân); (4) phân cụm phân khúc tự nhiên bằng **thuật toán Louvain**; và (5) phát hiện các khoảng trống thị trường.

Ở bước đối chiếu hiệu năng, nhóm chuẩn hóa riêng các biến thể đặt tên vi xử lý của Apple (chẳng hạn gom hậu tố như `Apple A18 Bionic` về `Apple A18`, khớp trực tiếp **6.130 điểm** Geekbench 5 đa nhân, đưa tỷ lệ vi xử lý Apple chưa đối khớp về 0). Với thế hệ vi xử lý mới ra mắt chưa kịp cập nhật trong bảng điểm tham chiếu như `Apple A20 Pro`, hệ thống áp dụng quy tắc dự phòng theo trung vị phân tầng cao cấp (**5.433 điểm** — mang tính ước lượng bảo thủ thay vì loại bỏ hoặc gán giá trị rỗng), giúp bảo toàn đầy đủ nhóm điện thoại cao cấp trong đồ thị phân tích.

### 6.2. Cấu trúc độc quyền, Cạnh tranh và Vị thế giá trên 5 sàn

Từ **8.548** bản ghi có giá dương ở Phần 5, sau khi lọc loại 174 bản ghi sai ngành hàng (171 máy tính để bàn Apple lẫn trong danh mục máy tính xách tay và 3 bản ghi phi điện thoại) còn 8.374 bản ghi đầu vào Đồ thị Thị trường, hệ thống gom đồng nhất về **4.414 sản phẩm chuẩn**. Để tránh các ca ghép nhầm cấu hình hoặc lỗi niêm yết làm sai lệch phép so sánh giá liên sàn, nhóm áp dụng thêm bộ lọc tỷ số giá giữa các sàn cho cùng một mã chuẩn không vượt quá **3 lần**. Bảng bên dưới tổng hợp quy mô danh mục và vị thế cạnh tranh của 5 nhà bán lẻ (trong đó tỷ lệ thắng giá đáy và độ chênh giá trung bình được tính trên nhóm sản phẩm bán trùng từ 2 sàn trở lên).


| **Nhà bán lẻ** | **Laptop: SP chuẩn** | **Laptop: Độc quyền (%)** | **Laptop: Thắng giá đáy (%)** | **Laptop: Chênh giá TB** | **Điện thoại: SP chuẩn** | **Điện thoại: Độc quyền (%)** | **Điện thoại: Thắng giá đáy (%)** | **Điện thoại: Chênh giá TB** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CellphoneS** | **2.350** | **93,19%** | 69,38% | +1,80% | **1.039** | **87,10%** | 45,52% | +2,23% |
| **Thế Giới Di Động** | 397 | 66,75% | 51,52% | +2,85% | 260 | 68,08% | 39,76% | +2,76% |
| **FPT Shop** | 298 | 60,74% | 64,10% | +2,64% | 167 | 27,54% | 38,02% | +4,56% |
| **Hoàng Hà Mobile** | 87 | 66,67% | **75,86%** | **+0,55%** | 146 | 38,36% | **64,44%** | +2,25% |
| **Viettel Store** | 21 | 42,86% | 66,67% | +5,20% | 128 | 24,22% | 55,67% | +2,37% |

*Bảng 6.1: Quy mô sản phẩm chuẩn, tỷ lệ độc quyền và năng lực cạnh tranh giá của 5 nhà bán lẻ.*

**Nhận xét chiến lược:**

- **CellphoneS** dẫn đầu tuyệt đối về độ phủ mã chuẩn và tỷ lệ hàng độc quyền (**93,19%** máy tính xách tay và **87,10%** điện thoại) trong khi vẫn duy trì mức chênh giá cạnh tranh trên nhóm hàng đối đầu (**+1,80%** đến **+2,23%** so với giá đáy). Tuy nhiên, khớp với phát hiện tại Phần 3, tỷ lệ độc quyền rất cao này có phần đóng góp đáng kể từ việc chuỗi vẫn lưu giữ nhiều mã máy đời cũ đã ngừng kinh doanh trên danh mục trực tuyến.
- **Hoàng Hà Mobile** giữ vững vị thế dẫn dắt về giá thấp với tỷ lệ thắng giá đáy cao nhất toàn thị trường ở cả hai ngành hàng (**75,86%** ở máy tính xách tay và **64,44%** ở điện thoại), bám sát mức đáy (+0,55% và +2,25%).
- **Thế Giới Di Động** và **FPT Shop** duy trì mặt bằng giá cao hơn nhóm dẫn giá (**+2,64%** đến **+4,56%**), phù hợp với định vị cạnh tranh bằng độ phủ hệ thống cửa hàng vật lý và chính sách hậu mãi.
- Riêng **Viettel Store** ở mảng máy tính xách tay có quy mô danh mục rất mỏng (chỉ **21** sản phẩm chuẩn, tương ứng khoảng 12 mã bán trùng), nên dù tỷ lệ thắng giá đáy đạt **66,67%**, chỉ một vài mẫu định giá cao đã kéo mức chênh giá trung bình vọt lên **+5,20%**; con số này cần được diễn giải thận trọng do cỡ mẫu nhỏ.

### 6.3. Ma trận trùng lặp danh mục Jaccard

Chỉ số tương đồng Jaccard phơi bày hai hình thái cạnh tranh trái ngược giữa hai ngành hàng (**Hình 6.1**). Ở mảng máy tính xách tay, danh mục cực kỳ phân mảnh — mức trùng lặp cao nhất chỉ đạt **9,62%** (giữa FPT Shop và Thế Giới Di Động), các cặp còn lại chỉ dao động từ **0,21% đến 4,05%** do các hãng thường phân bổ mã cấu hình phụ riêng cho từng đại lý nhằm hạn chế đối đầu giá trực diện. Ngược lại, mảng điện thoại thông minh cạnh tranh trực diện rõ nét hơn hẳn giữa bốn chuỗi: FPT Shop – Viettel Store (**27,16%**), FPT Shop – Hoàng Hà Mobile (**23,23%**), Hoàng Hà Mobile – Viettel Store (**21,78%**) và FPT Shop – Thế Giới Di Động (**19,61%**). Riêng các cặp có CellphoneS luôn ghi nhận chỉ số Jaccard thấp (**4,3%–8,3%** ở điện thoại) do mẫu số phép hợp bị phình lớn bởi danh mục lưu trữ dài ngày của chuỗi này.


![Hình 6.1](../../data/market_graph/reports/jaccard_similarity_heatmap.png)

*Hình 6.1: Ma trận trùng lặp danh mục Jaccard giữa 5 nhà bán lẻ đối chiếu Laptop và Smartphone.*

### 6.4. Phân cụm cộng đồng Louvain và Phát hiện 94 Khoảng trống Thị trường

Áp dụng thuật toán Louvain (chọn tham số độ phân giải `2,5` để tách mịn hơn mức mặc định nhằm phân biệt rõ các phân khúc giá – cấu hình) trên đồ thị tương đồng hiệu năng (chênh không quá 15%) và giá bán (chênh không quá 20%), hệ thống phân tách thị trường thành **63 phân khúc tự nhiên (27 phân khúc máy tính xách tay với chỉ số Modularity Q = 0,5087 và 36 phân khúc điện thoại thông minh với Q = 0,6902)**. Kết hợp đối chiếu mật độ sản phẩm theo từng dải giá (**Hình 6.2** — trong đó phân khúc máy tính xách tay dưới 10 triệu tập trung hoàn toàn ở 84 mẫu lưu kho cũ của CellphoneS, còn 4 chuỗi kia bằng 0) và tổng lượng đánh giá khách hàng, hệ thống phát hiện **94 khoảng trống thị trường**:


- **72 điểm mù theo nhà bán lẻ:** Gồm **38** điểm mù máy tính xách tay và **34** điểm mù điện thoại tại những phân khúc đối thủ kinh doanh sôi động nhưng chuỗi mục tiêu chưa có sản phẩm nào (ví dụ Hoàng Hà Mobile và Viettel Store bỏ trống phân khúc máy tính xách tay đồ họa, doanh nhân cao cấp 46–110 triệu của Apple và Lenovo; FPT Shop và Thế Giới Di Động thiếu vắng các cấu hình phổ thông giá thấp của ASUS và HP).
- **22 phân khúc cầu cao, cung mỏng:** Gồm **11** phân khúc máy tính xách tay và **11** phân khúc điện thoại có tổng lượng đánh giá vượt trung vị toàn thị trường nhưng độ phủ trung bình chỉ từ **1,25 nhà bán lẻ trở xuống**, đi kèm khuyến nghị dải điểm hiệu năng vi xử lý và đồ họa mục tiêu cần nhập bổ sung.


![Hình 6.2](../../data/market_graph/reports/segment_price_heatmap.png)

*Hình 6.2: Bản đồ nhiệt phân bố số lượng sản phẩm chuẩn của 5 nhà bán lẻ theo các dải giá.*

### 6.5. Bàn giao đặc trưng không rò rỉ giá cho mô hình định giá

Để triệt tiêu nguy cơ rò rỉ nhãn giá, toàn bộ nhãn phân cụm Louvain (vốn có sử dụng thông tin giá bán khi dựng cạnh đồ thị) chỉ phục vụ phân tích chiến lược kinh doanh và bị loại bỏ hoàn toàn khỏi mô hình định giá. Phân hệ Đồ thị Thị trường chỉ bàn giao sang Phần 9 gói đặc trưng sạch hoàn toàn không chứa giá, bao gồm điểm hiệu năng vi xử lý, đồ họa từ Notebookcheck và số lượng sàn cùng bán một cấu hình phần cứng. Song song đó, bộ máy khai phá cơ hội tổng hợp mức độ quan tâm của thị trường (dựa trên lượng tương tác và đánh giá) cùng điểm phù hợp cấu hình (từ **70/100** trở lên so với dải hiệu năng mục tiêu, ưu tiên các mẫu đang mở bán tại đối thủ) để đề xuất danh sách sản phẩm nhập kho khả thi kèm giá nguồn ngay trên **Thẻ 2**.

**Ý nghĩa công việc:** Khắc phục rào cản thiếu mã hàng dùng chung giữa 5 chuỗi bán lẻ để cung cấp bản đồ cạnh tranh và danh mục nhập hàng có cơ sở định lượng cho nhà quản trị ngành hàng, đồng thời đóng góp nhóm đặc trưng hiệu năng giúp giảm mạnh **8,76%** sai số tuyệt đối trung bình (MAE) cho mô hình định giá máy tính xách tay (kiểm chứng tại thực nghiệm S3 ở Phần 10.2).

## 7. KHAI PHÁ TIẾNG NÓI KHÁCH HÀNG TIẾNG VIỆT BẰNG NLP (Nguyễn Trịnh Minh Hiếu — 20235078)

### 7.1. Kiểm toán Tập đánh giá và Bài toán Lạm phát 5 sao

Phân hệ xử lý ngôn ngữ tự nhiên triển khai quy trình 6 bước liên hoàn để kiểm toán toàn bộ **15.805 đánh giá** theo nguyên tắc bảo toàn dữ liệu gốc: tách bạch **14.869 bình luận có văn bản hợp lệ (94,08%)** và cách ly kiểm toán **936 bản ghi rỗng (5,92%**, gồm **489** bản ghi của Viettel Store chỉ lưu số sao và 447 bản ghi không kèm văn bản tại 3 sàn còn lại — gồm 293 ở Thế Giới Di Động, 148 ở CellphoneS và 6 ở FPT Shop).


Thống kê trên tập **14.869 bình luận có văn bản hợp lệ** cho thấy hiện tượng **lạm phát đánh giá và mất cân bằng cực đoan**: có tới **80,08% (11.907 mẫu)** chấm 5 sao và **11,57% (1.720 mẫu)** chấm 4 sao — đưa nhóm tích cực (4–5 sao) lên **91,65% (13.627 mẫu)** với điểm trung bình toàn tập đạt **4,64/5,0**; trong khi nhóm trung tính (3 sao) chỉ chiếm **3,55% (528 mẫu)** và nhóm tiêu cực (1–2 sao) chỉ vỏn vẹn **4,80% (714 mẫu**, gồm **411 mẫu 1 sao — 2,76%** và **303 mẫu 2 sao — 2,04%**).

Đáng chú ý, phân tích chéo theo từng nguồn bán lẻ phơi bày ba đặc thù dữ liệu cốt lõi quyết định cách thiết kế quy trình xử lý phía sau:

- **Thiên lệch chọn mẫu theo nền tảng (*Platform Selection Bias*):** Phân bố điểm sao giữa các chuỗi bán lẻ phân hóa cực mạnh. CellphoneS (**11.046** bình luận hợp lệ, chiếm **74,3%** kho) có điểm trung bình lên tới **4,87/5,0** (**88,40%** chấm 5 sao) và gần như không hiển thị đánh giá tiêu cực (chỉ **5 mẫu** 1–2 sao, tương ứng **0,05%**); FPT Shop (**1.688** mẫu) đạt trung bình **4,77/5,0** (**83,12%** chấm 5 sao). Ngược lại, Thế Giới Di Động (**2.135** mẫu, chiếm **14,4%** kho) chỉ đạt trung bình **3,34/5,0** (tỷ lệ 5 sao chỉ **34,61%**) nhưng gánh tới **95,1% (679/714)** toàn bộ bình luận tiêu cực 1–2 sao của cả thị trường (**385/411** mẫu 1 sao và **294/303** mẫu 2 sao). Trong khi đó, Viettel Store (**489** bản ghi gốc) đều là 5 sao nhưng khuyết 100% văn bản lẫn dấu thời gian (được gắn cờ nghi vấn siêu dữ liệu), còn Hoàng Hà Mobile không công khai bình luận văn bản. Thực trạng này chứng minh không thể so sánh trực tiếp điểm sao trung bình gộp giữa các sàn để đánh giá chất lượng sản phẩm.
- **Mâu thuẫn điểm sao – nội dung văn bản và đặc tính bình luận ngắn:** Quá trình kiểm toán phát hiện **118 trường hợp mâu thuẫn trực diện** giữa điểm sao và văn bản (**111 ca** chấm 4–5 sao nhưng phàn nàn lỗi kỹ thuật — chẳng hạn khách chấm 5 sao cho HP Envy X360 nhưng viết *"Tệ. Thất vọng. Tiền mất tật mang..."* hay chấm 4 sao cho MSI Modern 14 nhưng phản ánh *"dùng 1 tháng máy lỗi màn hình bị rung, tắt bất chợt..."* — cùng **7 ca** chấm 1–2 sao nhưng có cụm khen ngợi sản phẩm). Văn bản đánh giá cũng rất ngắn (trung vị chỉ **44 ký tự / 10 từ**, 75% dưới **91 ký tự / 21 từ**) và có **2.422 bình luận trùng văn bản (16,29%**; còn **12.447** văn bản độc nhất), tập trung vào các câu cửa miệng ngắn (*"Tốt"* 210 lần, *"Ok"* 128 lần, *"5 sao"* 104 lần) từ những giao dịch độc lập khác nhau. Do đó, quy trình giữ nguyên, không xóa trùng cơ học nhằm bảo toàn tín hiệu độ phổ biến sản phẩm cho phân hệ định giá.
- **Bất đối xứng độ phủ sản phẩm:** Khi ghép nối về cấp sản phẩm cha (**7.051 sản phẩm**), tỷ lệ sản phẩm chưa từng có bình luận văn bản chiếm tới **73,10% (5.154 sản phẩm)** và phân hóa mạnh theo sàn (FPT Shop 46,29%, CellphoneS 73,07%, Thế Giới Di Động 73,48%, Hoàng Hà Mobile và Viettel Store 100%), đòi hỏi cơ chế xử lý chặt chẽ trước khi đưa vào mô hình định giá.

### 7.2. Tiền xử lý Tiếng Việt chuyên biệt cho miền Công nghệ

Quy trình tiền xử lý gồm **7 bước** thiết kế riêng cho bình luận thương mại điện tử công nghệ tiếng Việt nhằm làm sạch nhiễu nhưng không phá hỏng thông số kỹ thuật hay sắc thái phàn nàn: (1) chuẩn hóa bảng mã Unicode NFC và chuyển chữ thường; (2) loại bỏ nhiễu cấu trúc (giải mã thực thể HTML, xóa thẻ HTML, đường dẫn URL, số điện thoại 10–11 chữ số và gộp dấu câu lặp); (3) ánh xạ **64 biểu tượng cảm xúc** (33 tích cực, 31 tiêu cực) sang thẻ cực tính (`pos_emoji` / `neg_emoji` thay vì xóa bỏ) và rút gọn ký tự kéo dài; (4) bảo toàn thông số phần cứng và khử nhập nhằng ngữ cảnh cho **26 nhóm viết tắt đa nghĩa chuyên miền** — tuyệt đối không thay thế mù các ký tự đơn (`a`, `c`, `e`, `m`) để giữ nguyên đơn vị kỹ thuật (USB Type C, 80 độ C, chip Apple M1–M4, màn hình TN, 120Hz, 65W), đồng thời phân biệt chính xác "cam" (máy ảnh vs. màu cam), "bh" (bảo hành vs. bao giờ), "mh" (màn hình vs. đại từ mình) hay "kg" (không vs. đơn vị khối lượng); (5) mở rộng **58 quy tắc** trong từ điển từ lóng, viết tắt thương mại điện tử tĩnh; (6) chuẩn hóa khoảng trắng và tách từ ghép tiếng Việt bằng underthesea (nối gạch dưới theo chuẩn PhoBERT); và (7) lọc **46 hư từ an toàn** nhưng bảo toàn tuyệt đối **105 từ trong danh sách trắng** gồm từ phủ định, trạng từ tăng cường và thuật ngữ lỗi phần cứng (`không`, `chẳng`, `chưa`, `kém`, `hở_sáng`, `chai_pin`, `giật_lag`, `tụt_fps`). Sau tiền xử lý, kho ngữ liệu thu được **196.819 đơn vị từ (token)** với **11.627 từ vựng độc nhất** — trong đó **56,92% (6.618 từ)** chỉ xuất hiện đúng 1 lần (*long-tail*), khẳng định vai trò thiết yếu của bước chuẩn hóa teencode và ghép cụm từ chuyên miền trước khi trích xuất đặc trưng.

### 7.3. Phân loại Cảm xúc đa lớp: Baseline TF-IDF đối sánh PhoBERT

Tập **14.869** bình luận có văn bản được phân nhãn 3 lớp cảm xúc dựa trên điểm sao gốc (1–2 sao → Tiêu cực, 3 sao → Trung tính, 4–5 sao → Tích cực) và chia phân tầng theo tỷ lệ 80/20, thu được tập kiểm thử độc lập gồm **2.974 bình luận**. **Bảng 7.1** và **Hình 7.1** tổng hợp kết quả đối sánh giữa 4 mô hình học máy cổ điển dùng đặc trưng TF-IDF với mô hình ngôn ngữ tiền huấn luyện tiếng Việt `vinai/phobert-base-v2` được tinh chỉnh kèm trọng số lớp.


| **Mô hình phân loại cảm xúc** | **Nhóm kiến trúc** | **Accuracy** | **Macro F1** | **Weighted F1** | **F1 (Tiêu cực)** | **F1 (Trung tính)** | **F1 (Tích cực)** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| TF-IDF + MultinomialNB (unweighted) | Học máy cổ điển | 0,9180 | 0,3415 | 0,8804 | 0,0671 | 0,0000 | 0,9573 |
| TF-IDF + ComplementNB | Học máy cổ điển | 0,8638 | 0,5226 | 0,8856 | 0,4453 | 0,1867 | 0,9359 |
| TF-IDF + Linear SVC (balanced) | Học máy cổ điển | **0,9257** | 0,5778 | 0,9227 | 0,5606 | 0,2032 | **0,9697** |
| TF-IDF + Logistic Regression (balanced) | Học máy cổ điển | 0,8981 | 0,5901 | 0,9116 | 0,5623 | 0,2526 | 0,9556 |
| **PhoBERT (*****vinai/phobert-base-v2*****)** | **Transformer SOTA** | 0,9223 | **0,6491** | **0,9302** | **0,6316** | **0,3472** | 0,9686 |


*Bảng 7.1: Kết quả đối sánh hiệu năng phân loại cảm xúc 3 lớp trên tập kiểm thử độc lập (2.974 bình luận).* 


Do dữ liệu mất cân bằng cực đoan (**80,08%** mẫu 5 sao và **91,65%** mẫu thuộc nhóm tích cực 4–5 sao), chỉ số độ chính xác tổng thể dễ gây ngộ nhận: ngay cả mô hình `MultinomialNB` đạt độ chính xác **0,9180** nhưng hoàn toàn bỏ sót lớp Trung tính (F1 = **0,0000**) và chỉ đạt **0,0671** ở lớp Tiêu cực; tương tự `Linear SVC` nhỉnh hơn nhẹ về độ chính xác (**0,9257**) nhưng vẫn hụt sâu ở hai lớp thiểu số. Xét theo thước đo quyết định là **Macro F1**, **PhoBERT** dẫn đầu vượt trội với **0,6491** — tăng tương đối **+10,0%** so với mô hình nền mạnh nhất là Hồi quy Logistic có cân bằng trọng số (**0,5901**), đồng thời nâng rõ rệt khả năng nhận diện phản hồi Tiêu cực (**0,6316**) và Trung tính (**0,3472**).

**Lưu ý về giới hạn nhãn đại diện (*Proxy Labels*):** Vì nhãn 3 lớp được gán gián tiếp từ điểm sao gốc — vốn chứa **118 ca mâu thuẫn nội dung** và chịu thiên lệch nền tảng khi **95,1% mẫu 1–2 sao tập trung ở Thế Giới Di Động** — kết quả phân loại sắc thái tổng thể được sử dụng làm tín hiệu chuẩn hóa văn bản và kết hợp thêm phân tích khía cạnh theo ngữ cảnh (Mục 7.4), thay vì coi điểm sao gốc là nhãn tuyệt đối.


![Hình 7.1](../../data/tv6/figures/fig_3_5_phobert_vs_baseline_comparison.png)

*Hình 7.1: So sánh hiệu năng phân loại cảm xúc tiếng Việt giữa PhoBERT và các mô hình cơ sở TF-IDF.*

### 7.4. Khai phá Chủ đề (LDA) và Phân tích Cảm xúc theo Khía cạnh (ABSA)

Mô hình chủ đề **LDA** (phân tách thành 5 chủ đề sau khi lọc từ dừng hội thoại tiếng Việt) cho thấy gần 1/5 lượng bình luận (**19,09%**) thực chất bàn về *Dịch vụ cửa hàng và Giao vận* chứ không phản ánh chất lượng phần cứng — bên cạnh bốn nhóm kỹ thuật là *Hiệu năng* (**29,61%**), *Trải nghiệm dài ngày* (**18,74%**), *Màn hình và Máy ảnh* (**16,46%**) cùng *Pin và Sạc* (**16,11%**).

Để định vị chính xác từng điểm yếu sản phẩm, hệ thống phân tích cảm xúc theo khía cạnh (**ABSA**) nhận diện 5 khía cạnh cốt lõi trong từng bình luận rồi chấm sắc thái tương ứng (**Bảng 7.2** và **Hình 7.2**; lưu ý tỷ lệ đề cập tính trên tổng 14.869 bình luận và một bình luận có thể nhắc tới nhiều khía cạnh hoặc chỉ nhận xét chung chung).


| **Khía cạnh sản phẩm (Aspect)** | **Số lượt đề cập** | **Tỷ lệ đề cập** | **Tích cực (%)** | **Trung tính (%)** | **Tiêu cực (%)** | **Hàm ý nghiệp vụ** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Dịch vụ & Giao vận** | 3.806 | 25,60% | **90,96%** | 2,84% | 6,20% | Thế mạnh vận hành của 5 chuỗi chính hãng |
| **Màn hình & Thiết kế** | 2.811 | 18,91% | **87,26%** | 4,02% | 8,72% | Hài lòng cao nhờ phổ cập tấm nền OLED/viền mỏng |
| **Pin & Sạc** | 1.987 | 13,36% | 77,50% | 7,50% | **15,00%** | Phàn nàn tụt pin nhanh & cắt giảm củ sạc đi kèm |
| **Camera & Âm thanh** | 1.067 | 7,18% | 75,16% | 6,94% | **17,90%** | Kỳ vọng ảnh đêm/video khắt khe hơn số MP quảng cáo |
| **Hiệu năng & Tản nhiệt** | 3.051 | 20,52% | 75,09% | 3,21% | **21,70%** | **Điểm đau số 1 thị trường (nóng máy, tụt xung, ồn quạt)** |

*Bảng 7.2: Phân bố lượt đề cập và tỷ lệ sắc thái cảm xúc theo 5 khía cạnh sản phẩm (ABSA).* 


![Hình 7.2](../../data/tv6/figures/fig_4_3_aspect_sentiment_matrix.png)

*Hình 7.2: Ma trận phân bố sắc thái cảm xúc theo 5 khía cạnh kỹ thuật, nổi bật điểm yếu Hiệu năng và Tản nhiệt với 21,7% phản hồi tiêu cực.*

**Đối sánh hành vi quan tâm giữa hai ngành hàng:** Phân tách kết quả ABSA theo ngành hàng cho thấy sự khác biệt rõ rệt về mối quan tâm của người mua, hoàn toàn nhất quán với cấu trúc định giá đối lập đã phát hiện ở Phần 5: người mua máy tính xách tay (**2.583** bình luận hợp lệ) tập trung áp đảo vào Hiệu năng & Tản nhiệt (**29,42%** so với **18,65%** ở điện thoại) và Màn hình & Thiết kế (**27,68%** so với **17,06%**); ngược lại, người mua điện thoại thông minh (**12.286** bình luận hợp lệ) chú trọng hơn tới Pin & Sạc (**13,88%** so với **10,92%** ở máy tính xách tay) và Camera & Âm thanh (**7,65%** so với **4,92%**).

### 7.5. Bàn giao Đặc trưng Cảm xúc Chống Rò Rỉ cho Mô hình Định giá

Từ kết quả phân tích văn bản, phân hệ tổng hợp **35 đặc trưng cấp sản phẩm cha** — bao gồm nhóm chỉ số tổng quan (cờ có dữ liệu đánh giá, số lượng bình luận hợp lệ, điểm cảm xúc trung bình, tỷ lệ tích cực/tiêu cực, điểm cảm xúc ròng), nhóm đặc trưng thời gian (vòng đời bình luận, số lượng bình luận trong 90 ngày gần nhất) và bộ chỉ số mật độ, sắc thái tách riêng cho từng khía cạnh kỹ thuật cùng 5 tỷ trọng chủ đề LDA. Trước khi bàn giao, quy trình thực hiện kiểm toán chống rò rỉ thời gian trên toàn bộ **15.316 cặp dấu thời gian hợp lệ** (từ 2019 đến 2026), xác nhận **0 vi phạm** điều kiện thời điểm bình luận không vượt quá thời điểm thu thập giá (`review_time_raw <= crawl_time`, đạt chuẩn 100%). Đối với **73,10%** sản phẩm cha chưa có bình luận, bảng bàn giao gắn cờ tường minh `has_review_data = 0` kèm giá trị trung tính an toàn, còn giá trị cảm xúc tiên nghiệm theo thương hiệu được ước lượng **duy nhất trên tập huấn luyện** bên trong quy trình định giá ở Phần 9 nhằm triệt tiêu hoàn toàn nguy cơ rò rỉ dữ liệu.

**Ý nghĩa công việc:** Phân hệ giúp người tiêu dùng nhận diện sớm các rủi ro sử dụng thực tế bị che khuất bởi tỷ lệ đánh giá 5 sao quá lớn (đặc biệt là 21,7% phản ánh tiêu cực về hiệu năng và tản nhiệt hiển thị trực tiếp tại **Thẻ 3** và **Thẻ 4**), đồng thời cung cấp tín hiệu uy tín trải nghiệm giúp giảm sai số trên cả 3 mô hình định giá điện thoại và trên toàn bộ 6/6 mô hình ở nhóm sản phẩm có bình luận (thực nghiệm S4, Phần 10.2).

## 8. KIỂM TOÁN BẤT THƯỜNG DANH MỤC VÀ GIÁ BÁN (Nguyễn Tùng Dương — 20230024)

### 8.1. Mục tiêu và Phương pháp Kiểm toán Đa tầng theo Ngành hàng

Trên các sàn thương mại điện tử, điểm ngoại lai thống kê có thể mang hai bản chất hoàn toàn trái ngược: dữ liệu lỗi, sai danh mục cần loại bỏ hoặc dòng sản phẩm siêu cao cấp hợp lệ nhưng hiếm gặp cần giữ lại. Thực hiện kiểm toán trên toàn bộ **10.316 bản ghi** (tách riêng máy tính xách tay và điện thoại thông minh theo kết luận ở Phần 5), hệ thống hợp nhất **3 tầng kiểm toán** tuân thủ nguyên tắc chỉ gắn cờ, không xóa dòng gốc:


1. **Tầng 1 — Bộ quy tắc nghiệp vụ và miền vật lý (494 cờ):** Phát hiện các bản ghi có giá dưới ngưỡng sàn xác định ở Phần 5 (máy tính xách tay dưới 3 triệu VNĐ, điện thoại dưới 1 triệu VNĐ), máy tính để bàn Apple (iMac, Mac Studio, Mac mini, Mac Pro) bị xếp lẫn vào danh mục máy tính xách tay, kích thước màn hình vượt ngoài giới hạn vật lý (máy tính xách tay ngoài khoảng 10–20 inch, điện thoại ngoài khoảng 3–11 inch), ổ cứng máy tính xách tay dưới 32 GB và các trường hợp ngoại lệ còn sót dữ liệu sai kiểu ở trường thông số kỹ thuật.
1. **Tầng 2 — Khoảng tứ phân vị thang logarit (Log-IQR — 156 cờ):** Tính trên thang ln(Giá bán) phân nhóm theo từng cặp *(ngành hàng, thương hiệu)* đối với các hãng có từ **20 mẫu hợp lệ trở lên** (các hãng ít mẫu hơn không áp dụng bước này để tránh sai lệch thống kê), gắn cờ hai ngưỡng: **cần rà soát** (ngoài [Q₁ − 1,5 × IQR, Q₃ + 1,5 × IQR]) và **bất thường nghiêm trọng** (ngoài [Q₁ − 3 × IQR, Q₃ + 3 × IQR]). 
1. **Tầng 3 — Thuật toán rừng cô lập đa biến (Isolation Forest — 172 cờ):** Huấn luyện 300 cây quyết định ngẫu nhiên (tỷ lệ ngoại lai kỳ vọng 2%, cố định hạt giống ngẫu nhiên 42) trên không gian kết hợp giá thang logarit, các thông số cấu hình đã xử lý khuyết và mật độ xuất hiện trong danh mục nhằm bắt các ca lệch tương quan giữa cấu hình và giá bán.

### 8.2. Phân loại Ngữ nghĩa 4 Nhóm Hành động Quản trị

Hợp nhất kết quả từ cả 3 tầng (tổng 822 lượt gắn cờ đơn lẻ, trong đó có **102 bản ghi** được từ 2 tầng trở lên cùng phát hiện — gồm 97 bản ghi trùng 2 tầng và 5 bản ghi trùng cả 3 tầng), hệ thống khoanh vùng chính xác **715 bản ghi bất thường (6,93% tổng danh mục)**, gồm **106** ca mức nghiêm trọng và **609** ca mức cần rà soát. Thay vì xóa cơ học toàn bộ, hệ thống áp dụng thứ tự ưu tiên ngữ nghĩa (tách lỗi danh mục và lỗi thông số trước, sau đó phân biệt máy cao cấp cấu hình tương xứng với các ca lệch giá bất thường) để phân rã thành **4 nhóm hành động quản trị** cụ thể (**Bảng 8.1** và **Hình 8.1**).


| **Nhóm bản chất bất thường** | **Số bản ghi** | **Tỷ trọng / 715 cờ** | **Khuyến nghị hành động** | **Ví dụ thực tế điển hình** |
| :---: | :---: | :---: | :---: | :---: |
| ***Nhiễu giá sàn hoặc sai danh mục*** | **401** | 56,08% | *Lọc bỏ trước khi mô hình hóa / chuyển đúng danh mục* | Điện thoại phổ thông 2G dưới 1 triệu, phụ kiện, iMac / Mac mini lẫn vào danh mục máy tính xách tay |
| ***Lệch tương quan cấu hình – giá*** | **156** | 21,82% | *Rà soát giá khuyến mãi / kiểm tra độ nhạy* | Cấu hình phổ thông nhưng lưu giá mở bán cũ quá cao hoặc xả kho quá sâu |
| ***Lỗi bóc tách thông số phần cứng*** | **93** | 13,01% | *Đối chiếu tiêu đề gốc để hiệu chỉnh lại thông số* | Nhận nhầm độ sáng 300 nits thành màn hình 300 inch, sai đơn vị ổ cứng |
| ***Siêu phẩm cao cấp hiếm nhưng hợp lệ*** | **65** | 9,09% | *Bắt buộc giữ lại kèm biến đổi thang logarit* | Máy trạm/chơi game RAM ≥ 32 GB, SSD ≥ 1 TB, RTX 4080/4090; điện thoại gập, bản siêu sang bộ nhớ lớn |
| **Bình thường** | **9.601** | — | *Không cần can thiệp* | Sản phẩm thuộc miền giá – cấu hình bình thường |

*Bảng 8.1: Phân loại 715 bản ghi gắn cờ thành 4 nhóm hành động quản trị danh mục trên tổng 10.316 bản ghi.* 



![Hình 8.1](../../src/anomaly_detection/outputs/anomaly_price_vs_ram.png)

*Hình 8.1: Phân bố* *ln(Giá bán)* *theo dung lượng RAM lắp đặt trên tập các mẫu có đầy đủ cả giá bán lẫn thông số RAM — gồm 3.757 máy tính xách tay và 3.507 điện thoại — cho thấy sự tách bạch giữa nhóm lỗi dưới sàn ở góc dưới trái và cụm siêu phẩm hợp lệ ở góc trên phải.*

### 8.3. Phối hợp Kiểm định Độ nhạy với Phân hệ Định giá & Thẩm định

Kết quả thực nghiệm độ nhạy S5b tại Phần 10.2 chứng minh giá trị trực tiếp của việc phân loại ngữ nghĩa: nếu xóa cơ học toàn bộ 715 dòng gắn cờ mà không bảo vệ nhóm **65 siêu phẩm hợp lệ**, tập huấn luyện điện thoại sẽ mất tới **10/13 mẫu siêu cao cấp có giá từ 80 triệu VNĐ trở lên**. Hệ quả là sai số tuyệt đối trung bình trên toàn tập kiểm thử điện thoại xấu đi **11,90%**, đặc biệt sai số riêng trên phân khúc từ 80 triệu trở lên tăng gấp đôi (từ **20,0 triệu** vọt lên **40,4 triệu VNĐ**).

**Ý nghĩa công việc:** Phân hệ kiểm toán cung cấp công cụ rà soát danh mục có định hướng hành động rõ ràng cho đội ngũ vận hành tại **Thẻ 5**, đồng thời bảo vệ độ chính xác của mô hình định giá ở phân khúc cao cấp và đẩy cảnh báo trực tiếp lên phiếu thẩm định từng sản phẩm tại **Thẻ 4** khi phát hiện dấu hiệu sai thông số hoặc lệch giá bất thường.

## 9. MÔ HÌNH ĐỊNH GIÁ HỢP LÝ HEDONIC FAIR-VALUE (Đào Duy Anh — 20235000)

### 9.1. Định vị vai trò và Thiết kế hai quy trình độc lập

Trong hệ thống khoa học dữ liệu của Nhóm 12, phân hệ Định giá Hợp lý xây dựng thước đo giá trị tham chiếu khách quan theo cấu hình, kết hợp đồng thời ba nguồn đặc trưng sạch: thông số phần cứng từ tầng chuẩn hóa và khám phá dữ liệu (Phần 4–5), điểm hiệu năng cùng độ phủ liên sàn không chứa thông tin giá từ Đồ thị Thị trường (Phần 6) và tín hiệu cảm xúc sản phẩm, thương hiệu từ phân hệ khai phá văn bản (Phần 7).

Từ tập 8.548 bản ghi có giá dương hợp lệ ở Phần 5 (và 8.374 bản ghi đầu vào Đồ thị sau khi loại 174 dòng sai ngành hàng ở Phần 6), sau bước lọc bổ sung 242 bản ghi dưới ngưỡng giá sàn hoặc hỏng cấu trúc (5 máy tính xách tay và 237 điện thoại phổ thông 2G dưới 1 triệu VNĐ / mâu thuẫn thông số), hệ thống thu được 8.132 bản ghi sạch. Kế thừa bằng chứng khuyết dữ liệu đặc thù theo ngành hàng ở Phần 5, nhóm huấn luyện hai quy trình hoàn toàn độc lập cho máy tính xách tay (4.046 mẫu sạch) và điện thoại thông minh (4.086 mẫu sạch).

### 9.2. Bốn chốt chặn chống rò rỉ dữ liệu

Để bảo đảm thước đo định giá phản ánh đúng giá trị cấu hình thay vì học thuộc nhãn giá, toàn bộ quy trình áp dụng bốn cơ chế kiểm soát nghiêm ngặt:

1. **Chia tập theo cụm sản phẩm cha (tỷ lệ 80/20):** Sử dụng phương pháp chia nhóm (GroupShuffleSplit) theo mã sản phẩm cha từng sàn nhằm tách biệt hoàn toàn mọi biến thể màu sắc và cấu hình con của cùng một dòng máy sang một phía — thu được tập huấn luyện (3.227 máy tính xách tay; 3.276 điện thoại) và tập kiểm thử độc lập (819 máy tính xách tay; 810 điện thoại) với 0 nhóm giao nhau.
1. **Loại bỏ tuyệt đối các biến mang thông tin giá:** Cấm hoàn toàn các trường chứa tín hiệu trực tiếp hoặc gián tiếp từ giá bán (giá gốc gạch ngang, tỷ lệ giảm giá, nhãn phân cụm Louvain có dùng giá và toàn bộ cờ kiểm toán bất thường) khỏi ma trận đặc trưng đầu vào. *(Lưu ý: tên nhà bán lẻ `seller_name` vẫn được giữ như một biến phân loại độc lập để kiểm soát chênh lệch mặt bằng niêm yết giữa các chuỗi, với tỷ trọng phân tách rất nhỏ trên mô hình LightGBM cuối: 0,59% ở máy tính xách tay và 0,88% ở điện thoại thông minh.)*
1. **Đóng gói bộ tạo đặc trưng bên trong quy trình huấn luyện:** Toàn bộ thống kê điền khuyết theo thương hiệu và giá trị cảm xúc tiên nghiệm cho sản phẩm chưa có bình luận chỉ được ước lượng duy nhất trên tập huấn luyện trong từng lượt kiểm định chéo 10 phần theo nhóm (GroupKFold) cũng như khi huấn luyện mô hình cuối, triệt tiêu rò rỉ thống kê từ tập kiểm thử.
1. **Biến đổi mục tiêu thang logarit và chuẩn hóa suy luận:** Áp dụng biến đổi mục tiêu ln(1 + Giá) khi huấn luyện và quy đổi ngược bằng phép biến đổi nghịch đảo exp(y) − 1 về đơn vị VNĐ nhằm ổn định phương sai của phân phối giá lệch phải, kết hợp chuẩn hóa chuỗi đầu vào không phân biệt chữ hoa, chữ thường ở tầng suy luận.

### 9.3. Kết quả đối sánh 6 mô hình trên tập kiểm thử độc lập

Nhóm đối sánh 6 mô hình tương ứng với ba họ thuật toán (Hồi quy Ridge làm mốc cơ sở, Rừng ngẫu nhiên Random Forest và LightGBM) trên hai ngành hàng độc lập với cùng tập kiểm thử (819 máy tính xách tay và 810 điện thoại thông minh). Kết quả chi tiết trình bày ở Bảng 9.1:


| **Ngành hàng** | **Mô hình** | **MAE (VNĐ)** | **MdAE (VNĐ)** | **RMSE (VNĐ)** | **MAPE (%)** | **MdAPE (%)** | **R² Score** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Laptop (n = 819) | Ridge (Mốc cơ sở) | 4.279.435 | 2.633.465 | 7.035.497 | 13,61% | 10,92% | 0,8828 |
| Laptop (n = 819) | Random Forest | 3.828.453 | 2.261.821 | 6.992.113 | 11,95% | 8,72% | 0,8843 |
| **Laptop (n = 819)** | **LightGBM (Chốt)** | **3.488.936** | **2.081.740** | **6.079.915** | **11,43%** | **7,92%** | **0,9125** |
| Smartphone (n = 810) | Ridge (Mốc cơ sở) | 2.185.470 | 1.364.321 | 3.265.242 | 19,24% | 14,32% | 0,9518 |
| Smartphone (n = 810) | Random Forest | 2.114.500 | 1.219.401 | 3.406.472 | 17,49% | 12,66% | 0,9476 |
| **Smartphone (n = 810)** | **LightGBM (Chốt)** | **1.864.361** | **948.307** | **3.022.930** | **16,72%** | **10,99%** | **0,9587** |

*Bảng 9.1: Kết quả đối sánh hiệu năng 6 mô hình định giá trên tập kiểm thử độc lập (819 máy tính xách tay và 810 điện thoại thông minh).*

**Đúc kết nghiệp vụ:** LightGBM dẫn đầu toàn diện ở cả hai ngành hàng, giải thích tới **91,25%** phương sai giá máy tính xách tay (sai số tương đối trung vị MdAPE chỉ **7,92%**, giảm **18,5%** MAE so với Ridge) và **95,87%** phương sai giá điện thoại thông minh (MdAPE **10,99%**, giảm **14,7%** MAE so với Ridge). Kết quả này khẳng định bất chấp nhiễu từ tín hiệu "% giảm giá", giá bán thực tế bám rất chặt vào cấu hình phần cứng và định vị thương hiệu — đủ độ tin cậy làm thước đo thẩm định đắt hay hời cho từng mã hàng.


**Ý nghĩa công việc:** Hai mô hình LightGBM chốt cuối là kết quả của vòng lặp cải tiến trực tiếp từ khâu đánh giá chẩn đoán ở Phần 10.5 (giữ công suất sạc cho máy tính xách tay nhưng cắt bỏ ở điện thoại sau bước S2, bổ sung điểm hiệu năng và cảm xúc sau S3–S4, bảo toàn 65 siêu phẩm hợp lệ sau S5b), chuyển hóa lý thuyết định giá theo thuộc tính thành công cụ định giá tham chiếu bằng tiền VNĐ trên Thẻ 4.

## 10. THẨM ĐỊNH ĐỘC LẬP, GIẢI THÍCH MÔ HÌNH (XAI) VÀ ỨNG DỤNG 6 THẺ CHỨC NĂNG (Lê Trần Anh — 202416112)

### 10.1. Giao thức đánh giá độc lập 3 chiều

Phân hệ Thẩm định và Ứng dụng đánh giá toàn diện cả 6 mô hình định giá trên **1.629 mẫu kiểm thử độc lập** (819 máy tính xách tay và 810 điện thoại thông minh) theo ba chiều tiêu chuẩn:

- **Độ chính xác:** Đối chiếu chi tiết tại Bảng 9.1 cho thấy LightGBM vượt trội toàn diện trên cả hai ngành hàng (máy tính xách tay đạt MAE 3,489 triệu VNĐ, MdAPE 7,92%, R² = 0,9125; điện thoại thông minh đạt MAE 1,864 triệu VNĐ, MdAPE 10,99%, R² = 0,9587).
- **Hiệu năng vận hành:** Tệp mô hình LightGBM rất gọn nhẹ (**2,55 MB** cho máy tính xách tay và **1,99 MB** cho điện thoại — nhỏ hơn **16–19 lần** so với Random Forest có dung lượng 49,48 MB và 32,19 MB), với độ trễ suy luận trung bình chỉ khoảng **32–38 ms/mẫu**, đáp ứng mượt mà yêu cầu tương tác thời gian thực trên ứng dụng web.
- **Độ bền vững khi khuyết dữ liệu:** Khi che ngẫu nhiên 20% thông số RAM và 20% dung lượng lưu trữ trên tập kiểm thử, MAE của Ridge tăng thấp nhất (+13,50% máy tính xách tay và +17,31% điện thoại), trong khi LightGBM tăng +29,60% ở máy tính xách tay và +18,84% ở điện thoại. Kết quả này nhấn mạnh tầm quan trọng của khâu bóc tách thông số đầy đủ ở tầng chuẩn hóa và cơ chế kiểm soát đầu vào tại giao diện ứng dụng.

### 10.2. Thực nghiệm cắt bỏ đặc trưng (S1–S4) và Phân tích độ nhạy lọc ngoại lai (S5a so với S5b)

Để đo lường minh bạch giá trị gia tăng của từng phân hệ tích hợp, nhóm cố định cấu hình siêu tham số tiêu chuẩn của LightGBM (200 cây, cố định hạt giống ngẫu nhiên 42 — trước bước tinh chỉnh 500 cây của mô hình chốt ở Bảng 9.1) và chạy đối chứng xuyên suốt các giai đoạn trên cùng tập mẫu kiểm thử đóng băng phục vụ đối chứng cắt bỏ (819 máy tính xách tay và 797 điện thoại thông minh trên ảnh chụp 4.097 mẫu trước bước lọc bổ sung 11 dòng nhiễu đồng bộ khóa chéo tạo tập kiểm thử cuối 810 mẫu ở Bảng 9.1; kết quả trình bày tại Bảng 10.1 và Hình 10.1):


| **Bước** | **Cấu hình tích hợp đặc trưng & dữ liệu** | **Laptop MAE (VNĐ)** | **Laptop R²** | **Phone MAE (VNĐ)** | **Phone R²** | **Nhận xét định lượng** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| S1 | Mốc cơ sở (cấu hình phần cứng thuần) | 4.064.379 | 0,8692 | 2.468.931 | 0,8133 | Mốc đối chiếu chuẩn trước tích hợp |
| S2 | S1 + Đặc trưng EDA (trạng thái hết hàng, công suất sạc) | 3.946.469 | 0,8762 | 2.518.896 | 0,8070 | Giảm 2,90% MAE Laptop nhưng tăng 2,02% MAE Smartphone do biến sạc nhiễu |
| S2A | S2 bỏ công suất sạc (đối chứng nhiễu biến sạc ở Smartphone) | 4.073.655 | 0,8670 | 2.457.121 | 0,8159 | Bỏ biến sạc giúp MAE Smartphone tốt hơn S1; làm mốc đối chiếu trực tiếp cho bước S3 |
| S3 | S2A + Điểm hiệu năng CPU/GPU & độ phủ sàn không chứa giá | 3.716.715 | 0,8874 | 2.468.912 | 0,8077 | Giảm mạnh 8,76% MAE Laptop so với mốc S2A (4,074 triệu → 3,717 triệu) |
| S4 | S3 + Đặc trưng cảm xúc PhoBERT & ABSA | 3.725.638 | 0,8904 | 2.398.084 | 0,8417 | Giảm MAE cả 3 mô hình Smartphone và cải thiện 6/6 mô hình ở nhóm có bình luận |
| S5a | S4 + Lọc chọn lọc cờ bất thường nghiêm trọng trên tập huấn luyện | 3.743.383 | 0,8967 | 2.482.899 | 0,8299 | Tác động nhẹ (+0,48% Laptop / +3,54% Smartphone) |
| S5b | S4 + Xóa cơ học toàn bộ cờ bất thường trên tập huấn luyện | 3.727.425 | 0,8737 | 2.683.557 | 0,7435 | Xấu đi 11,90% MAE Smartphone do mất 10/13 mẫu siêu phẩm ≥ 80 triệu VNĐ |

*Bảng 10.1: Diễn biến sai số MAE và R² qua các giai đoạn tích hợp đặc trưng (S1–S4) và thử nghiệm lọc ngoại lai (S5a so với S5b) với cấu hình LightGBM đối chứng 200 cây.*


![Hình 10.1](../../src/evaluation_demo/outputs/figures/fig_10_3_ablation_and_sensitivity_chart.png)

*Hình 10.1: Diễn biến sai số MAE qua các giai đoạn cắt bỏ đặc trưng (S1–S4) và mức độ suy giảm khi lọc cờ bất thường (S5a so với S5b) trên tập kiểm thử đồng bộ.*

### 10.3. Phân tích sai số đa lát cắt

Chẩn đoán chi tiết sai số của mô hình LightGBM trên 5 lát cắt nghiệp vụ (phân khúc giá, thương hiệu, nhà bán lẻ, độ phủ liên sàn và trạng thái tồn kho) chỉ ra ba đặc điểm quan trọng:

- **Theo phân khúc giá:** Ở phân khúc phổ thông dưới 10 triệu VNĐ (443 mẫu kiểm thử điện thoại), LightGBM đạt MAE chỉ **0,934 triệu VNĐ** — bám rất sát mặt bằng mua sắm đại chúng.
- **Theo độ phủ liên sàn:** Với các cấu hình xuất hiện đồng thời trên nhiều nhà bán lẻ (167 mẫu kiểm thử), MAE giảm sâu xuống còn **1,298 triệu VNĐ** so với **1,858 triệu VNĐ** ở nhóm mẫu chỉ bán độc quyền tại một sàn, cho thấy mặt bằng giá thị trường hội tụ rõ hơn khi có cạnh tranh trực tiếp.
- **Kiểm toán 20 ca lệch lớn nhất:** Các sai số lớn nhất tập trung vào những mẫu thiết kế đặc thù rất hiếm gặp (như mẫu máy hai màn hình *ASUS ROG Zephyrus DUO 16 GX651AX* niêm yết 199,99 triệu VNĐ so với mức định giá theo cấu hình 125,17 triệu VNĐ) và đều đã được phân hệ kiểm toán bất thường gắn cờ cảnh báo rà soát.

### 10.4. Giải thích mô hình (TreeSHAP quy đổi VNĐ) và Kiểm định đơn điệu

Hệ thống sử dụng bộ giải thích TreeExplainer để lượng hóa đóng góp của từng đặc trưng ở cả cấp độ toàn cục lẫn cục bộ từng sản phẩm, đồng thời phân bổ giá trị SHAP từ không gian ln(1 + Giá) sang đơn vị **triệu VNĐ** sao cho bảo toàn tuyệt đối tính cộng tính (**Mức nền + ∑ ΔVNĐ(j) = Giá hợp lý**):

- **Máy tính xách tay (Hình 10.2):** Mẫu vi xử lý, tổ hợp tương tác RAM × ổ cứng, bộ xử lý đồ họa, phân cấp vi xử lý và điểm hiệu năng đồ họa là các nhân tố dẫn dắt giá bán mạnh nhất — khớp hoàn toàn với kết quả khám phá dữ liệu ở Phần 5.
- **Điện thoại thông minh (Hình 10.3):** Vi xử lý tích hợp (SoC), dung lượng lưu trữ, thương hiệu, công nghệ tấm nền OLED/AMOLED và điểm hiệu năng vi xử lý chi phối chủ đạo mức giá.
- **Kiểm định tính đơn điệu và biên ngoại suy:** Thử nghiệm tăng bậc thang dung lượng RAM và bộ nhớ lưu trữ xác nhận các mô hình cây duy trì xu hướng tăng đơn điệu hợp lý trong miền dữ liệu thực tế. Ngược lại, kiểm định phát hiện mô hình tuyến tính Ridge bị bùng nổ dự báo lên **1,81 tỷ VNĐ** nếu giả lập mức 64 GB RAM cho điện thoại (vượt xa giới hạn thực tế 24 GB) — tạo cơ sở trực tiếp để nhóm khóa trần thông số vật lý và bật cảnh báo ngoại suy trên ứng dụng.


![Hình 10.2](../../src/evaluation_demo/outputs/figures/fig_10_4_shap_summary_laptop.png)

*Hình 10.2: Biểu đồ TreeSHAP toàn cục xác định 10 nhân tố phần cứng chi phối mạnh nhất giá bán máy tính xách tay.*


![Hình 10.3](../../src/evaluation_demo/outputs/figures/fig_10_5_shap_summary_smartphone.png)

*Hình 10.3: Biểu đồ TreeSHAP toàn cục xác định 10 nhân tố chi phối mạnh nhất giá bán điện thoại thông minh.*

### 10.5. Vòng lặp phản hồi khép kín: Từ đánh giá chẩn đoán đến nâng cấp mô hình

Giá trị cốt lõi của quy trình đánh giá nằm ở việc không dừng lại ở các bảng điểm tĩnh, mà đóng vai trò cơ chế chẩn đoán phản hồi trực tiếp để cải tiến đặc trưng, quy tắc lọc dữ liệu, rào chắn suy luận và thuật toán giải thích qua **5 vòng nâng cấp thực chứng**:

1. **Từ thực nghiệm S2 đến tách nhánh đặc trưng công suất sạc theo ngành hàng:** Ở bước S2, biến công suất bộ sạc (khuyết 90,41% trên toàn tập gộp) giúp giảm **2,90% MAE** ở máy tính xách tay (từ 4,064 triệu xuống 3,946 triệu VNĐ nhờ phân biệt rõ máy văn phòng 65W với máy chơi game 180–240W), nhưng lại làm MAE LightGBM ở điện thoại tăng từ 2,469 triệu lên 2,519 triệu VNĐ (+2,02%). Khi tạm bỏ công suất sạc ở bước đối chứng S2A, sai số điện thoại cải thiện còn máy tính xách tay quay về 4,074 triệu VNĐ. Từ chẩn đoán này, ở mô hình chính thức nhóm giữ biến công suất sạc cho nhánh máy tính xách tay và loại bỏ khỏi nhánh điện thoại.
1. **Từ chẩn đoán sai số lát cắt S2A đến tích hợp đặc trưng liên phân hệ và tinh chỉnh mô hình chốt:** Phân tích sai số cho thấy mô hình gặp khó với các vi xử lý hiếm, cách đặt tên thiếu đồng nhất giữa 5 sàn và nhóm máy thiếu bình luận. Nhóm lần lượt ghép điểm hiệu năng Notebookcheck cùng độ phủ liên sàn ở S3 (giảm mạnh **8,76% MAE** máy tính xách tay từ 4,074 triệu xuống 3,717 triệu VNĐ), bổ sung đặc trưng cảm xúc PhoBERT kèm tiên nghiệm thương hiệu xử lý 73,10% sản phẩm chưa có bình luận ở S4 (giảm MAE cả 3 mô hình điện thoại xuống 2,398 triệu VNĐ và cải thiện 6/6 mô hình ở nhóm có đánh giá), sau đó tinh chỉnh mô hình chốt (500 cây, tỷ lệ lấy mẫu đặc trưng 0,8) để đạt mốc cuối **MAE = 3,489 triệu VNĐ / R² = 0,9125** (máy tính xách tay) và **MAE = 1,864 triệu VNĐ / R² = 0,9587** (điện thoại).
1. **Từ kiểm định độ nhạy S5b đến quy tắc lọc bảo toàn phân khúc siêu cao cấp:** Đánh giá trên lát cắt từ 80 triệu VNĐ trở lên cho thấy việc xóa cơ học toàn bộ cờ ngoại lai (S5b) làm mất 10/13 mẫu điện thoại siêu cao cấp trong tập huấn luyện, khiến MAE nhóm này tăng gấp đôi (**20,0 triệu → 40,4 triệu VNĐ**, kéo MAE toàn tập điện thoại xấu đi 11,90%). Do đó, bộ lọc huấn luyện được cập nhật theo hướng chỉ loại bản ghi hỏng cấu trúc hoặc dưới ngưỡng giá sàn và **bắt buộc giữ lại 65 siêu phẩm hợp lệ** kết hợp biến đổi mục tiêu ln(1 + Giá).
1. **Từ kiểm thử biên đơn điệu và ca lỗi thực tế đến nâng cấp tầng suy luận có tra cứu điểm hiệu năng và rào chắn ngoại suy:** Kiểm thử biên phát hiện hai rủi ro vận hành: (i) mô hình Ridge vọt lên 1,81 tỷ VNĐ ở giả lập 64 GB RAM điện thoại; và (ii) khi mô phỏng dòng máy đời cũ ngừng kinh doanh (*ASUS D415DA Ryzen 3 3250U*), việc thiếu điểm hiệu năng tự động khiến mô hình suy luận nhầm về trung vị hãng của máy đời mới (ước lượng 13,35 triệu so với giá thực 8,99 triệu VNĐ, lệch +48,5%; hoặc vọt lên 26,05 triệu VNĐ khi giả lập nâng lên 16 GB RAM / 1 TB ổ cứng). Nhóm đã nâng cấp tầng suy luận để tự động tra cứu điểm hiệu năng CPU/GPU từ tập tham chiếu, nhận diện đúng vòng đời ngừng kinh doanh (kéo dự báo *ASUS D415DA* về **8,68 triệu VNĐ**, chỉ lệch −3,4%) và áp trần RAM/ổ cứng theo cấp vi xử lý kèm cảnh báo ngoại suy có điều kiện (giữ mức hợp lý 12,49 triệu thay vì 26,05 triệu VNĐ).
1. **Từ kiểm toán giải thích cục bộ đến gộp nhóm cộng tính TreeSHAP khử ngược dấu:** Rà soát giải thích trên 810 mẫu kiểm thử điện thoại cho thấy **261/810 mẫu (32,2%)** bị xung đột dấu giữa tên vi xử lý và điểm hiệu năng (một biến cộng tiền, một biến trừ tiền gây khó hiểu cho người dùng cuối). Nhóm nâng cấp cơ chế giải thích bằng cách gộp cộng tính trên thang logarit các đặc trưng đồng hướng thành hai cụm **Hiệu năng vi xử lý (CPU/SoC)** và **Hiệu năng đồ họa (GPU)** trước khi quy đổi sang VNĐ, triệt tiêu hoàn toàn hiện tượng ngược dấu mà vẫn giữ nguyên đẳng thức **Mức nền + ∑ ΔVNĐ(j) = Giá hợp lý**.

### 10.6. Kiến trúc ứng dụng hỗ trợ quyết định 6 thẻ chức năng, Kiểm thử tự động và Ý nghĩa tích hợp

Ứng dụng web tương tác xây dựng bằng Streamlit hợp nhất trọn vẹn tri thức của cả 8 phân hệ thành **6 thẻ chức năng**, tích hợp nút chuyển đổi chế độ giao diện Sáng / Tối trực tiếp trên thanh tiêu đề:

1. **Thẻ 1 — Tổng quan & Quy luật giá:** Trình bày 4 nhóm chỉ số kiểm toán toàn thị trường (khảo sát thực địa 14/10–17/10/2026; giải trình rõ tỷ trọng CellphoneS 76,07% tổng lưu trữ so với 32,5% (815/2.511 dòng có tồn kho dương thực tế trong tập 8.132 sạch — gồm 1.759 dòng gắn nhãn tường minh in_stock với 63 dòng CellphoneS = 3,6%, cộng 752 dòng CellphoneS có số lượng tồn 2–2.068 chiếc mang nhãn unknown tại tầng Silver)), mở mặc định ở chế độ **Tổng hợp cốt lõi** (4 biểu đồ trọng tâm và bảng vị thế cạnh tranh giá 5 sàn) kèm công tắc mở rộng sang trọn bộ **15 biểu đồ khám phá dữ liệu 300 DPI** cùng bảng số liệu gốc theo mạch 3 bước (*Câu hỏi nghiệp vụ → Phát hiện định lượng → Quyết định hành động*).
1. **Thẻ 2 — Cơ hội kinh doanh:** Cho phép lọc theo nhà bán lẻ, ngành hàng và khoảng giá trên **94 khoảng trống thị trường**, đề xuất sản phẩm nhập kho kèm giá ghi nhận tại đối thủ, điểm phù hợp cấu hình (thang 100), bản đồ cơ hội và đồ thị tương tác cục bộ.
1. **Thẻ 3 — Tiếng nói khách hàng:** Hiển thị kết quả đối sánh phân loại cảm xúc PhoBERT, 5 chủ đề LDA (đã lọc từ dừng hội thoại tiếng Việt) và ma trận 5 khía cạnh kỹ thuật ABSA.
1. **Thẻ 4 — Thẩm định giá hợp lý:** Gồm **Chế độ 1 (mặc định cho cá nhân và doanh nghiệp)** chọn trực tiếp 1 trong 8.132 mã hàng thực tế trên 5 sàn để đối chiếu giá bán với giá hợp lý kèm biểu đồ phân rã TreeSHAP quy đổi VNĐ đã gộp nhóm hiệu năng CPU/GPU (**Hình 10.4**), cờ cảnh báo bất thường, tóm tắt cảm xúc đánh giá và 5 mẫu máy tương đương cùng phân khúc; cùng **Chế độ 2 (mô phỏng nhập hàng)** cho phép thiết lập cấu hình mã hàng mới với khóa tương thích phần cứng theo tầng, tự động tra cứu điểm hiệu năng thực tế và cảnh báo ngoại suy có điều kiện.
1. **Thẻ 5 — Kiểm toán bất thường:** Phân rã 4 nhóm hành động quản trị, biểu đồ phân bố giá thang logarit theo RAM và bảng tra cứu lọc nhanh trên toàn bộ 10.316 bản ghi.
1. **Thẻ 6 — Đánh giá mô hình & XAI:** Tổng hợp kết quả đánh giá 3 chiều, thực nghiệm cắt bỏ đặc trưng S1–S5b, phân tích sai số đa lát cắt, 20 ca lệch lớn nhất, biểu đồ TreeSHAP toàn cục và kiểm định tính đơn điệu.

**Kiểm thử tự động:** Toàn bộ kho mã nguồn đạt **436 kịch bản kiểm thử tự động (pytest) thành công 100%**, bao phủ xuyên suốt cả 8 phân hệ — từ kiểm tra hợp đồng dữ liệu thô, chuẩn hóa Silver/Gold, chốt chặn chống rò rỉ dữ liệu, đối sánh vi xử lý Apple, tính cộng tính SHAP quy đổi VNĐ, khóa tương thích phần cứng, chuyển đổi chế độ Sáng/Tối, hai chế độ hiển thị của Thẻ 1 đến kiểm thử kết xuất không lỗi toàn bộ 6 thẻ trên giao diện AppTest.

**Ý nghĩa công việc:** Phân hệ thẩm định và ứng dụng đóng vai trò mắt xích hoàn thiện vòng đời khoa học dữ liệu — vừa trực tiếp thúc đẩy 5 vòng nâng cấp định lượng cho mô hình định giá, vừa chuyển hóa toàn bộ kết quả phân tích phức tạp của 7 phân hệ thượng nguồn thành công cụ minh bạch, kiểm chứng được và sẵn sàng sử dụng cho cả người mua lẫn nhà quản trị bán lẻ.


![Hình 10.4](../../src/evaluation_demo/outputs/figures/fig_10_6_shap_waterfall_examples.png)

*Hình 10.4: Phân rã TreeSHAP cục bộ quy đổi sang triệu VNĐ cho 3 phân khúc tiêu biểu (Phổ thông, Trung cấp, Cao cấp), minh họa trực tiếp cơ chế giải thích cộng tính trên ứng dụng 6 thẻ chức năng.*

## 11. KẾT LUẬN, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN

### 11.1. Tổng kết thành quả khoa học dữ liệu

Đề tài của Nhóm 12 đã hoàn thành trọn vẹn chu trình khoa học dữ liệu đầu–cuối trên bộ dữ liệu thực địa của thị trường bán lẻ thiết bị công nghệ chính hãng tại Việt Nam (**10.316 dòng niêm yết** và **15.805 đánh giá người dùng** thu thập từ 5 chuỗi bán lẻ lớn nhất). Hệ thống chuyển hóa dữ liệu thô phân mảnh thành bốn nhóm kết quả có giá trị ứng dụng rõ rệt:

- **Quy luật giá và kiểm chứng chiết khấu:** Chỉ ra cấu trúc định giá đối lập giữa máy tính xách tay và điện thoại thông minh, kiểm chứng bản chất giá bán lẻ đề xuất của giá gạch ngang trên 383 sản phẩm bán trùng (65,3% khớp hãng trong biên 2%, 24,5% lệch cập nhật trên 5%), nhận diện 3 nghịch lý thông số quảng cáo và lượng hóa hiệu ứng trôi giá tồn kho (+39,6% ở máy tính xách tay và +50,9% ở điện thoại).
- **Bản đồ cạnh tranh và cơ hội nguồn hàng:** Đồng nhất 4.414 sản phẩm chuẩn liên sàn, lượng hóa vị thế cạnh tranh của 5 chuỗi và khoanh vùng **94 khoảng trống thị trường** kèm cấu hình nhập hàng mục tiêu.
- **Khai phá tiếng nói khách hàng:** Bóc tách nhược điểm thực tế về **Hiệu năng và Tản nhiệt (21,7% phản hồi tiêu cực)** vốn bị che lấp dưới 80,08% đánh giá 5 sao bằng PhoBERT, LDA và ABSA.
- **Kiểm toán danh mục và thẩm định giá minh bạch:** Phân loại 715 bản ghi bất thường thành 4 nhóm hành động bảo toàn 65 siêu phẩm hợp lệ, xây dựng bộ mô hình định giá LightGBM không rò rỉ đạt **R² = 0,9125** (máy tính xách tay) và **R² = 0,9587** (điện thoại), đồng thời đóng gói trọn vẹn kèm giải thích TreeSHAP quy đổi VNĐ trên ứng dụng hỗ trợ quyết định 6 thẻ chức năng.

### 11.2. Hạn chế hiện tại

1. **Dữ liệu lát cắt tại một thời điểm:** Khảo sát cắt ngang trong giai đoạn 14/10–17/10/2026 chưa ghi nhận được diễn biến trượt giá theo lịch sử tuần/mùa vụ cũng như độ trễ điều chỉnh giá đề xuất của hãng. Ngoài ra, dữ liệu phản ánh mặt bằng máy chính hãng (kèm máy ngừng kinh doanh) nên chỉ đóng vai trò mốc giá nền, chưa tính trực tiếp khấu hao ngoại hình hay tình trạng pin cho máy đã qua sử dụng.
1. **Bất đối xứng độ phủ đánh giá:** Tới 73,10% sản phẩm cha chưa có bình luận văn bản và chuỗi Hoàng Hà Mobile chưa công khai nguồn đánh giá chữ, làm hạn chế phạm vi khai thác trực tiếp tín hiệu cảm xúc ở cấp từng sản phẩm.
1. **Độ phủ điểm hiệu năng với vi xử lý thế hệ mới:** Một số vi xử lý di động mới ra mắt hoặc bị ghi tên chung chung chưa có điểm đo chuẩn hóa trên Notebookcheck, đòi hỏi phải dùng quy tắc dự phòng theo phân tầng và cơ chế xử lý khuyết của mô hình cây.
1. **Bản chất tương quan cấu hình, không phải chi phí nhân quả:** Các phát hiện thống kê và giá trị phân rã TreeSHAP phản ánh mối liên hệ định giá gắn bó theo gói cấu hình trên thị trường bán lẻ, không đồng nhất với chi phí sản xuất nhân quả của từng linh kiện rời.

### 11.3. Hướng phát triển

- **Theo dõi chuỗi thời gian định kỳ:** Mở rộng từ ảnh chụp cắt ngang sang thu thập định kỳ theo tuần nhằm phân tích quỹ đạo giảm giá theo vòng đời sản phẩm và nhịp điều chỉnh giá bán lẻ đề xuất của từng thương hiệu.
- **Mở rộng nguồn dữ liệu sàn mở và đánh giá:** Áp dụng quy trình đồng nhất thực thể và kiểm toán bất thường sang các sàn thương mại điện tử mô hình chợ mở (như Shopee Mall, Lazada Mall) nơi rủi ro nhiễu danh mục và chênh lệch người bán phức tạp hơn, đồng thời bổ sung nguồn đánh giá cộng đồng để giảm tỷ lệ sản phẩm thiếu bình luận.
- **Tự động hóa cập nhật hiệu năng và triển khai trực tuyến:** Tự động đồng bộ bảng điểm hiệu năng cho các thế hệ vi xử lý mới ra mắt và triển khai ứng dụng hỗ trợ quyết định 6 thẻ chức năng lên hạ tầng đám mây phục vụ tra cứu trực tuyến lâu dài.

## TÀI LIỆU THAM KHẢO

[1] Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet Allocation. *Journal of Machine Learning Research*, 3, 993–1022.

[2] Blondel, V. D., Guillaume, J.-L., Lambiotte, R., & Lefebvre, E. (2008). Fast unfolding of communities in large networks. *Journal of Statistical Mechanics: Theory and Experiment*, 2008(10), P10008.

[3] Burt, R. S. (1992). *Structural Holes: The Social Structure of Competition*. Harvard University Press.

[4] DAMA UK Working Group. (2013). *The Six Primary Dimensions for Data Quality Assessment: Defining Data Quality Dimensions*. DAMA UK.

[5] Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., & Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems (NeurIPS)*, 30, 3146–3154.

[6] Liu, F. T., Ting, K. M., & Zhou, Z.-H. (2008). Isolation Forest. *Proceedings of the 8th IEEE International Conference on Data Mining (ICDM)*, 413–422.

[7] Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems (NeurIPS)*, 30, 4765–4774.

[8] Lundberg, S. M., Erion, G., Chen, H., DeGrave, A., Prutkin, J. M., Nair, B., Katz, R., Himmelfarb, J., Bansal, N., & Lee, S.-I. (2020). From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence*, 2(1), 56–67.

[9] Nguyen, D. Q., & Nguyen, A. T. (2020). PhoBERT: Pre-trained language models for Vietnamese. *Findings of the Association for Computational Linguistics: EMNLP 2020*, 1037–1042.

[10] Rosen, S. (1974). Hedonic prices and implicit markets: Product differentiation in pure competition. *Journal of Political Economy*, 82(1), 34–55.

[11] Wang, R. Y., & Strong, D. M. (1996). Beyond accuracy: What data quality means to data consumers. *Journal of Management Information Systems*, 12(4), 5–33.

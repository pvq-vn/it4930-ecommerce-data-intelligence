"""Data loaders and structured business annotations for the IT4930 analytics platform."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

_THIS_DIR = str(Path(__file__).resolve().parent)
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)

from prepare_test_data import REPO_ROOT, load_tv7_flags


EDA_FIG_DIR = REPO_ROOT / "src" / "eda" / "outputs" / "figures"
EDA_TABLE_DIR = REPO_ROOT / "src" / "eda" / "outputs" / "tables"
MARKET_GRAPH_DIR = REPO_ROOT / "data" / "market_graph"
TV6_DATA_DIR = REPO_ROOT / "data" / "tv6"
TV6_DOCS_DIR = REPO_ROOT / "docs" / "review_nlp"
TV7_OUT_DIR = REPO_ROOT / "src" / "anomaly_detection" / "outputs"


EDA_THEMES = {
    "market_price_discount": "1. Toàn cảnh thị phần, Phân phối giá & Chiết khấu 5 sàn",
    "missingness_profile": "2. Cấu trúc thiếu dữ liệu theo nguồn & Ngành hàng (MCAR/MAR/MNAR)",
    "pricing_drivers_paradoxes": "3. Quy luật định giá Laptop vs Smartphone & 3 Nghịch lý phần cứng",
    "data_hygiene_drift": "4. Kiểm toán ngoại lai, Đa cộng tuyến VIF & Tác động tồn kho (Price Drift)",
}


EDA_CHART_GUIDE: list[dict[str, str]] = [
    {
        "theme": "market_price_discount",
        "figure": "fig_1_1_source_category_distribution.png",
        "table": "table_1_1_source_category_counts.csv",
        "title": "Hình 1.1A · Phân bố sản phẩm theo nguồn thu thập và ngành hàng",
        "question": "Quy mô danh mục niêm yết giữa 5 chuỗi bán lẻ phân bổ ra sao giữa Laptop và Smartphone?",
        "finding": (
            "Tổng cộng 10.316 bản ghi gồm 4.874 Laptop (47,25%) và 5.442 Smartphone (52,75%). "
            "CellphoneS dẫn đầu về độ rộng danh mục với 7.847 bản ghi (76,07%: 3.912 laptop, 3.935 smartphone), "
            "tiếp theo là TGDĐ (1.197; 11,60%), FPT Shop (820; 7,95%), Hoàng Hà Mobile (285; 2,76%) và Viettel Store (167; 1,62%)."
        ),
        "action": (
            "CellphoneS giữ lưu trữ dài các biến thể màu sắc và hàng ngừng kinh doanh (long-tail catalog), "
            "trong khi các sàn khác tinh gọn danh mục đang bán. Do đó khi so sánh mặt bằng giá liên sàn bắt buộc phải "
            "đối sánh thực thể sản phẩm chuẩn và kiểm soát trạng thái tồn kho."
        ),
    },
    {
        "theme": "market_price_discount",
        "figure": "fig_1_1_brand_market_share.png",
        "table": "table_1_1_overall_brand_share.csv",
        "title": "Hình 1.1B · Thị phần Top thương hiệu ở Laptop và Smartphone",
        "question": "Mức độ tập trung thương hiệu giữa thị trường Laptop và Smartphone khác nhau như thế nào?",
        "finding": (
            "Thị trường Laptop tập trung cao khi 7 hãng đầu (ASUS 23,88%, Apple 19,72%, Lenovo 15,18%, HP 10,73%, "
            "Dell 10,16%, MSI 8,00%, Acer 7,28%) chiếm tới 95,66% tổng niêm yết. Ngược lại, Smartphone phân mảnh hơn: "
            "Top 3 hãng lớn nhất (Samsung 17,92%, Xiaomi 17,42%, Apple 13,27%) chiếm 48,61%, phần còn lại trải đều cho OPPO, Vivo, Realme, Honor."
        ),
        "action": (
            "Nhà bán lẻ mở mới danh mục Laptop chỉ cần tập trung 6–7 hãng cốt lõi là bao phủ >95% nhu cầu thị trường; "
            "trong khi mảng Smartphone đòi hỏi chiến lược chọn lọc theo phân khúc giá thay vì dàn trải thương hiệu."
        ),
    },
    {
        "theme": "market_price_discount",
        "figure": "fig_1_1_seller_market_share.png",
        "table": "table_1_1_seller_distribution.csv",
        "title": "Hình 1.1C · Tỷ trọng niêm yết của 5 hệ thống bán lẻ",
        "question": "Sự mất cân bằng kích thước mẫu giữa các nhà bán lẻ tác động gì tới phân tích thống kê và mô hình hóa?",
        "finding": (
            "Ba chuỗi lớn nhất (CellphoneS 76,07%, TGDĐ 11,60%, FPT Shop 7,95%) chiếm 95,62% số dòng niêm yết, "
            "còn Hoàng Hà Mobile và Viettel Store chiếm 4,38%."
        ),
        "action": (
            "Nếu tính trung bình toàn cục không phân tầng, kết quả sẽ bị chi phối bởi cấu trúc danh mục của CellphoneS. "
            "Vì vậy mọi phân tích cạnh tranh, kiểm toán bất thường và đánh giá sai số đều phải báo cáo kèm cỡ mẫu theo từng sàn."
        ),
    },
    {
        "theme": "market_price_discount",
        "figure": "fig_1_2_price_distribution_and_log_transform.png",
        "table": "table_1_2_price_log_transform_comparison.csv",
        "title": "Hình 1.2A · Phân phối giá niêm yết lệch phải và hiệu quả biến đổi Logarithm",
        "question": "Phân phối giá thiết bị công nghệ có tuân theo phân phối chuẩn không, và cần biến đổi toán học nào?",
        "finding": (
            "Giá gốc lệch phải rất mạnh: Laptop có Median 26,84M nhưng Mean 32,99M (Skewness +2,89, Kurtosis +13,54, đỉnh tới 269,99M); "
            "Smartphone có Median 7,99M nhưng Mean 13,99M (Skewness +7,38, Kurtosis +170,71). Sau biến đổi log10, độ lệch giảm mạnh về "
            "+0,29 (Laptop) và -0,58 (Smartphone), tiệm cận phân phối đối xứng."
        ),
        "action": (
            "Báo cáo nghiệp vụ phải dùng Trung vị (Median) và IQR thay vì Trung bình cộng để phản ánh đúng mức giá điển hình. "
            "Đồng thời, cả kiểm toán ngoại lai IQR lẫn mô hình định giá hợp lý bắt buộc hoạt động trên thang log(giá)."
        ),
    },
    {
        "theme": "market_price_discount",
        "figure": "fig_1_2_discount_rate_by_source.png",
        "table": "table_1_2_discount_rate_by_source.csv",
        "title": "Hình 1.2B · Mức chiết khấu so với giá gốc gạch ngang (MSRP) giữa 5 nhà bán lẻ",
        "question": "Mức giảm giá hiển thị so với giá gốc gạch ngang giữa 5 chuỗi bán lẻ phản ánh điều gì?",
        "finding": (
            "75,0% listing trên thị trường hiển thị giảm so với giá gốc gạch ngang (trung bình 11,50%, trung vị 8,34%: "
            "Hoàng Hà Mobile 20,81%, Viettel Store 14,53%, CellphoneS 11,70%, TGDĐ 9,05%, FPT Shop 7,95%). "
            "Kiểm định trên 383 sản phẩm chuẩn bán trùng giữa >=2 sàn cho thấy 65,3% khớp giá bán lẻ đề xuất của hãng (MSRP, chênh <=2%, "
            "riêng Smartphone 81,2%, trung vị chênh 0,0%), nhưng vẫn có 24,5% trường hợp mốc giá gạch lệch >5% giữa các sàn do độ trễ cập nhật."
        ),
        "action": (
            "Vì giá gốc gạch ngang chủ yếu là mốc MSRP lúc ra mắt của hãng (và 24,5% cập nhật không đồng bộ giữa các sàn), "
            "người mua cần đối chiếu giá thực với Giá trị Hợp lý theo cấu hình (tab Thẩm định giá hợp lý); tuyệt đối cấm đưa tỷ lệ chiết khấu hay giá gốc gạch ngang vào mô hình để tránh rò rỉ nhãn."
        ),
    },
    {
        "theme": "missingness_profile",
        "figure": "fig_1_3_overall_missingness_ranking.png",
        "table": "table_1_3_overall_missingness.csv",
        "title": "Hình 1.3A · Xếp hạng tỷ lệ khuyết dữ liệu của 32 thuộc tính",
        "question": "Những thông số kỹ thuật nào bị khuyết nhiều nhất trên dữ liệu thương mại điện tử thực tế?",
        "finding": (
            "Các trường định danh và phân loại cốt lõi (ngành hàng, nhà bán lẻ, tên sản phẩm) đầy đủ 100%, thương hiệu chỉ khuyết 0,27%, "
            "kích thước màn hình chỉ khuyết 5,06%. Ngược lại, RAM tối đa hỗ trợ (96,58%), công suất sạc (90,41%), chuẩn mạng (83,35%) và "
            "dung lượng pin Wh (80,62%) có tỷ lệ thiếu toàn cục trên 80%."
        ),
        "action": (
            "Áp dụng nguyên tắc 'gắn cờ thay vì xóa dòng' (flag-don't-drop) ở tầng dữ liệu nền: giữ nguyên bản ghi và tạo các cờ báo khuyết thông số "
            "(thiếu RAM, thiếu pin, thiếu sạc) kết hợp điền trung vị theo từng hãng chỉ trên tập huấn luyện."
        ),
    },
    {
        "theme": "missingness_profile",
        "figure": "fig_1_3_missingness_heatmap_by_source_category.png",
        "table": "table_1_3_missingness_by_source.csv",
        "title": "Hình 1.3B · Bản đồ nhiệt tỷ lệ thiếu dữ liệu theo từng sàn và ngành hàng",
        "question": "Dữ liệu bị thiếu hoàn toàn ngẫu nhiên (MCAR) hay phụ thuộc có hệ thống vào cấu trúc từng website?",
        "finding": (
            "Tỷ lệ khuyết phân bố rất khác nhau giữa các nguồn do khác biệt cấu trúc bảng thông số HTML/JSON-LD giữa TGDĐ, FPT Shop, "
            "CellphoneS, Hoàng Hà và Viettel Store (cơ chế MAR/MNAR theo nguồn thu thập)."
        ),
        "action": (
            "Không được xóa bỏ các bản ghi thiếu thông số phụ vì sẽ làm biến mất hoàn toàn dữ liệu của một số nhà bán lẻ nhỏ. "
            "Thay vào đó cần khôi phục thông số từ tiêu đề sản phẩm (Regex/LLM) và kiểm tra độ bền vững mô hình khi che 20% RAM/Storage."
        ),
    },
    {
        "theme": "missingness_profile",
        "figure": "fig_1_3_hardware_missingness_laptop_vs_phone.png",
        "table": "table_1_3_missingness_by_category.csv",
        "title": "Hình 1.3C · Đối sánh cơ chế khuyết phần cứng đặc thù Laptop vs Smartphone",
        "question": "Vì sao không nên gộp chung Laptop và Smartphone vào một ma trận đặc trưng duy nhất?",
        "finding": (
            "Dữ liệu thiếu mang tính cấu trúc theo ngành hàng (Category-specific MAR): pin tính theo Wh khuyết 99,94% ở Smartphone nhưng có ở 40,95% Laptop; "
            "ngược lại pin tính theo mAh có ở 75,93% Smartphone nhưng khuyết 99,45% ở Laptop; thông tin card đồ họa chỉ khuyết 4,80% ở Laptop nhưng khuyết 69,96% ở Smartphone."
        ),
        "action": (
            "Đây là bằng chứng thống kê trực tiếp buộc toàn bộ hệ thống (đồ thị thị trường, phát hiện bất thường và mô hình định giá) "
            "phải tách thành 2 pipeline độc lập cho Laptop và Smartphone."
        ),
    },
    {
        "theme": "pricing_drivers_paradoxes",
        "figure": "fig_2_1_hardware_correlation_heatmaps.png",
        "table": "table_2_1_laptop_correlations.csv",
        "title": "Hình 2.1A · Ma trận tương quan thứ hạng Spearman giữa thông số phần cứng và giá bán",
        "question": "Thông số phần cứng nào có mối liên hệ đơn điệu mạnh nhất với mức giá niêm yết ở từng ngành hàng?",
        "finding": (
            "Ở Laptop, RAM dẫn đầu (Spearman rho = +0,744), kế đến là pin Wh (+0,665), công suất sạc W (+0,623) và SSD (+0,521), "
            "trong khi kích thước màn hình rất yếu (+0,143). Ở Smartphone, bộ nhớ ROM dẫn đầu (rho = +0,703), kế đến là RAM (+0,646), "
            "còn camera MP (+0,179) và pin mAh (+0,036) rất yếu."
        ),
        "action": (
            "Lưu ý học thuật: Tương quan Spearman phản ánh mối liên hệ đồng biến trên thị trường (statistical association), "
            "không phải quan hệ nhân quả về chi phí sản xuất (nhà sản xuất thường đóng gói RAM/ROM lớn kèm chip và màn hình cao cấp)."
        ),
    },
    {
        "theme": "pricing_drivers_paradoxes",
        "figure": "fig_2_1_hardware_price_relationships_laptop.png",
        "table": "table_2_1_laptop_ram_price.csv",
        "title": "Hình 2.1B · Phân tầng giá Laptop theo bậc RAM, phân khúc CPU và loại GPU",
        "question": "Mức giá trung vị của Laptop nhảy bậc như thế nào khi nâng cấp RAM, CPU và card đồ họa rời?",
        "finding": (
            "Giá trung vị Laptop tăng gấp 5,12 lần theo bậc RAM: từ 18,99M (8GB) -> 29,99M (16GB) -> 52,89M (32GB) -> 97,14M (>=64GB). "
            "Theo CPU (Kruskal-Wallis H = 2099,48, p < 1e-300), Core i9/Ryzen 9 có trung vị 54,99M (gấp 4,60 lần Core i3 ở mức 11,95M), "
            "và dòng Apple Silicon đạt trung vị 44,79M."
        ),
        "action": (
            "Laptop được định giá theo năng lực tính toán và làm việc (Productivity Asset). Khi thẩm định giá hợp lý cho Laptop, "
            "tổ hợp CPU benchmark + GPU rời + tương tác RAM × Storage đóng vai trò trục định giá chính."
        ),
    },
    {
        "theme": "pricing_drivers_paradoxes",
        "figure": "fig_2_1_hardware_price_relationships_smartphone.png",
        "table": "table_2_1_phone_storage_price.csv",
        "title": "Hình 2.1C · Phân tầng giá Smartphone theo ROM, công nghệ màn hình và thương hiệu",
        "question": "Yếu tố nào tạo ra sự phân hóa giá mạnh nhất trên thị trường điện thoại thông minh?",
        "finding": (
            "Bộ nhớ trong ROM tạo biên độ giãn giá 11,97 lần: từ trung vị 3,49M (<=64GB) và 6,59M (128GB) vọt lên 16,59M (256GB), "
            "25,59M (512GB) và 41,79M (>=1TB). Màn hình OLED/AMOLED có trung vị 15,99M — đắt gấp 4,21 lần màn IPS/LCD (3,80M; ANOVA F = 2902,99). "
            "Apple có trung vị 25,49M so với 15,84M của Samsung và 4,5–9,0M của nhóm Xiaomi/OPPO/Vivo/Realme."
        ),
        "action": (
            "Các hãng smartphone sử dụng dung lượng ROM và màn hình OLED làm công cụ phân tầng biên lợi nhuận bậc thang (Tiered Upsell). "
            "Người tiêu dùng mua máy 256GB–512GB cần kiểm tra mức chênh giá giữa các sàn vì đây là vùng biên lợi nhuận dao động lớn nhất."
        ),
    },
    {
        "theme": "pricing_drivers_paradoxes",
        "figure": "fig_2_2_pricing_drivers_comparison.png",
        "table": "table_2_2_pricing_structure_matrix.csv",
        "title": "Hình 2.2 · Đối sánh cấu trúc định giá Laptop vs Smartphone & 3 Nghịch lý phần cứng",
        "question": "Vì sao người mua phổ thông dễ bị đánh lừa bởi các con số quảng cáo như Pin 5000mAh, Camera 108MP hay Màn hình 15,6 inch?",
        "finding": (
            "Dữ liệu vạch rõ 3 nghịch lý: (1) Pin Smartphone bão hòa quanh 5.000 mAh ở cả máy 2 triệu lẫn 35 triệu (rho = +0,036); "
            "(2) Camera MP chỉ tương quan yếu với giá (rho = +0,179) do máy giá rẻ chạy đua số chấm 50–108MP còn flagship tối ưu cảm biến & thuật toán; "
            "(3) Laptop 13–14 inch Ultrabook cao cấp đắt ngang hoặc hơn máy 15,6 inch phổ thông (rho = +0,143)."
        ),
        "action": (
            "Giúp người tiêu dùng tránh mua hớ vì 'thông số hào nhoáng nhưng không quyết định giá trị thực', đồng thời giải thích vì sao "
            "cần bổ sung điểm chuẩn hiệu năng SoC/CPU/GPU thực tế từ Notebookcheck thay vì chỉ đọc thông số thô."
        ),
    },
    {
        "theme": "data_hygiene_drift",
        "figure": "fig_3_1_price_outliers_and_boundaries.png",
        "table": "table_3_1_price_percentiles_boundaries.csv",
        "title": "Hình 3.1 · Nhận diện ngoại lai và ranh giới phân phối giá",
        "question": "Các điểm giá cực thấp (<1 triệu) và cực cao (>100 triệu) là lỗi dữ liệu hay sản phẩm thật?",
        "finding": (
            "Trong 10.316 bản ghi có 1.768 dòng thiếu/không có giá dương (cần loại khỏi phân tích giá). Nhóm dưới sàn (<500k: 97 mẫu) chủ yếu là "
            "điện thoại cơ bản 2G/4G hoặc phụ kiện lẫn danh mục; ngược lại 87 mẫu >100 triệu đều là Workstation/Gaming flagship thật (MacBook Pro M3/M5 Max, MSI Titan 18 HX)."
        ),
        "action": (
            "Thiết lập ngưỡng sàn nghiệp vụ thống nhất toàn dự án (Laptop >= 3 triệu, Smartphone >= 1 triệu), nhưng tuyệt đối giữ lại các flagship giá cao "
            "với phép biến đổi log(1+y) — tiền đề trực tiếp cho cơ chế phân loại 4 nhóm bất thường ở phân hệ kiểm toán danh mục."
        ),
    },
    {
        "theme": "data_hygiene_drift",
        "figure": "fig_3_2_multicollinearity_and_vif.png",
        "table": "table_3_2_multicollinearity_vif.csv",
        "title": "Hình 3.2 · Kiểm định đa cộng tuyến và hệ số phóng đại phương sai (VIF)",
        "question": "Các biến phần cứng đưa vào mô hình hồi quy có bị đa cộng tuyến nghiêm trọng làm sai lệch hệ số không?",
        "finding": (
            "Toàn bộ biến số đều nằm dưới ngưỡng cảnh báo VIF = 5,0: ở Laptop mọi biến đạt VIF <= 1,58; ở Smartphone dung lượng RAM có VIF = 2,68 "
            "(do tương quan r = +0,56 với ROM) và công suất sạc đạt VIF = 2,98."
        ),
        "action": (
            "Đảm bảo tính ổn định toán học khi sử dụng hồi quy tuyến tính có điều chuẩn L2 (Ridge Regression) làm mốc tham chiếu và "
            "giúp các đóng góp SHAP trên mô hình cây (LightGBM) không bị nhiễu cộng tuyến cực đoan."
        ),
    },
    {
        "theme": "data_hygiene_drift",
        "figure": "fig_3_3_availability_price_comparison.png",
        "table": "table_3_4_availability_hypothesis_test.csv",
        "title": "Hình 3.3 · Tác động của trạng thái tồn kho và hiện tượng trôi giá (Price Drift)",
        "question": "Giá niêm yết lưu trên web của các mẫu 'Hết hàng / Ngừng kinh doanh' có lệch so với hàng đang bán không?",
        "finding": (
            "Kiểm định Mann-Whitney U cho thấy sự chênh lệch rất có ý nghĩa thống kê: hàng đang mở bán có trung vị giá cao hơn hàng ngừng kinh doanh / hết kho "
            "tới +9,50 triệu VNĐ (+39,6%, p = 3,98e-37) ở Laptop và +3,30 triệu VNĐ (+50,9%, p = 1,02e-17) ở Smartphone."
        ),
        "action": (
            "Phần lớn mặt hàng hết kho trên sàn là thế hệ phần cứng cũ cuối vòng đời (EOL), nhưng một số trang ngừng bán vẫn lưu giá niêm yết cũ không khuyến mãi. "
            "Do đó hệ thống phải tách bạch trạng thái vòng đời với hiệu năng phần cứng thực tế để định giá công bằng cho cả máy mới lẫn máy đời cũ."
        ),
    },
]


SLIDE_OVERVIEW_ITEMS: list[dict[str, Any]] = [
    {
        "key": "pricing_drivers",
        "title": "1. Đối lập cấu trúc định giá Laptop vs. Smartphone & 3 Nghịch lý phần cứng",
        "figure_path": EDA_FIG_DIR / "fig_2_2_pricing_drivers_comparison.png",
        "table": "table_2_2_pricing_structure_matrix.csv",
        "question": "Thông số nào thực sự quyết định giá bán ở Laptop so với Smartphone, và đâu là 3 nghịch lý dễ khiến người mua đánh giá nhầm?",
        "finding": (
            "Laptop định giá theo năng lực tính toán: RAM dẫn đầu (ρ = +0,744, tăng 5,12× từ 18,99M → 97,14M), "
            "CPU (H = 2.099,48), Pin Wh (+0,665) và GPU rời. Smartphone định giá theo phân tầng trải nghiệm & thương hiệu: "
            "ROM (ρ = +0,703, tăng 11,97× từ 3,49M → 41,79M), màn OLED đắt gấp 4,21× LCD và Brand (H = 2.336). "
            "Ba nghịch lý cần cảnh báo: Pin 5.000 mAh bão hòa mọi tầm giá (ρ = +0,036); Camera MP tương quan yếu (ρ = +0,179) "
            "do máy rẻ đua 108MP; Màn hình Laptop 13–14 inch Ultrabook đắt hơn 15,6 inch (ρ = +0,143)."
        ),
        "action": (
            "Tách đôi pipeline độc lập cho Laptop & Smartphone (do battery_wh khuyết 99,94% ở Smartphone), "
            "biến đổi log(1+y) giảm độ lệch phân phối (+7,38 → −0,58), và đảm bảo đa cộng tuyến an toàn (VIF ≤ 2,98) "
            "cho mô hình tuyến tính & SHAP."
        ),
    },
    {
        "key": "price_drift",
        "title": "2. Trôi giá theo vòng đời tồn kho (Price Drift)",
        "figure_path": EDA_FIG_DIR / "fig_3_3_availability_price_comparison.png",
        "table": "table_3_4_availability_hypothesis_test.csv",
        "question": "Giá niêm yết của sản phẩm đang mở bán (in_stock) khác biệt ra sao so với hàng hết kho / ngừng kinh doanh (out_of_stock)?",
        "finding": (
            "Kiểm định Mann-Whitney U khẳng định hàng đang bán (in_stock) đắt hơn rõ rệt hàng hết kho (out_of_stock): "
            "Laptop chênh +9,50 triệu VNĐ (+39,6%, p = 3,98 × 10⁻³⁷); Smartphone chênh +3,30 triệu VNĐ (+50,9%, p = 1,02 × 10⁻¹⁷)."
        ),
        "action": (
            "Phần lớn hàng hết kho là máy đời cũ (EOL), song một số trang ngừng bán vẫn giữ giá niêm yết cũ không khuyến mãi; "
            "hệ thống tách bạch trạng thái vòng đời (is_out_of_stock) với điểm chuẩn phần cứng để định giá công bằng cả máy mới lẫn máy đời cũ."
        ),
    },
    {
        "key": "jaccard_overlap",
        "title": "3. Ma trận Jaccard Trùng lặp Danh mục giữa 5 Nhà bán lẻ",
        "figure_path": MARKET_GRAPH_DIR / "reports" / "jaccard_similarity_heatmap.png",
        "question": "Sau khi đồng nhất thực thể phần cứng về 4.414 sản phẩm chuẩn, mức độ bán trùng danh mục giữa 5 hệ thống bán lẻ khác nhau ra sao giữa Laptop và Smartphone?",
        "finding": (
            "Xuất hiện hai hình thái cạnh tranh đối lập: Laptop có độ trùng lặp cực thấp (tối đa chỉ 9,62% giữa FPT–TGDĐ) "
            "do các hãng chia mã SKU riêng theo từng chuỗi để tránh đối đầu giá; ngược lại Smartphone đối đầu trực diện khốc liệt "
            "(FPT–Viettel 27,16%, FPT–Hoàng Hà 23,23%, Hoàng Hà–Viettel 21,78%)."
        ),
        "action": (
            "So sánh giá trực tiếp giữa nhiều sàn hiệu quả nhất ở nhóm Smartphone bán trùng; với Laptop cần kết hợp mô hình định giá "
            "hợp lý theo cấu hình (Tab 4) vì phần lớn mã máy bán độc quyền theo từng chuỗi."
        ),
    },
    {
        "key": "sku_density_heatmap",
        "title": "4. Vị thế giá 5 sàn & Bản đồ nhiệt mật độ SKU theo dải giá",
        "figure_path": MARKET_GRAPH_DIR / "reports" / "segment_price_heatmap.png",
        "question": "Vị thế cạnh tranh giá và độ phủ danh mục theo từng dải giá giữa 5 nhà bán lẻ đang phân bổ và bỏ trống ở đâu?",
        "finding": (
            "Trên sản phẩm đối đầu trực tiếp, Hoàng Hà dẫn đầu tỷ lệ thắng giá đáy (75,86% Laptop; 64,44% Smartphone), "
            "còn CellphoneS áp đảo về độ rộng danh mục (2.350 Laptop; 1.039 Smartphone). Đồ thị hiệu năng (≤ 15%) & giá (≤ 20%) "
            "phân cụm thành 63 phân khúc Louvain, phát hiện 94 khoảng trống thị trường: 72 điểm mù danh mục "
            "(FPT/TGDĐ thiếu Laptop 6–17M ASUS/HP; Hoàng Hà thiếu 46–110M Apple/Lenovo) và 22 phân khúc cầu cao – ít sàn bán (độ phủ ≤ 1,25 sàn)."
        ),
        "action": (
            "Định hướng nhập hàng B2B trực tiếp vào 94 khoảng trống ở Tab 2; đồng thời chỉ xuất gói đặc trưng không chứa giá "
            "(điểm chuẩn CPU/GPU & hw_seller_count) sang mô hình định giá, tuyệt đối không đưa cụm Louvain có giá vào huấn luyện để chống rò rỉ dữ liệu."
        ),
    },
]


TV6_CHART_GUIDE: list[dict[str, str]] = [
    {
        "figure": "fig_1_1_rating_distribution_by_source.png",
        "title": "Phân bố điểm sao (1–5★) theo sàn & Thiên lệch chọn mẫu nền tảng",
        "question": "Có thể so sánh trực tiếp điểm sao trung bình gộp giữa các chuỗi bán lẻ để đánh giá chất lượng sản phẩm không?",
        "finding": (
            "Không. Trên 14.869 bình luận hợp lệ (80,08% là 5★; 91,65% là 4–5★; TB 4,64/5,0), điểm sao phân hóa cực mạnh theo nền tảng: "
            "CellphoneS (11.046 mẫu; 74,3%) đạt TB 4,87★ (88,40% 5★, chỉ 5 mẫu 1–2★ = 0,05%) và FPT Shop (1.688 mẫu) đạt TB 4,77★ (83,12% 5★), "
            "trong khi Thế Giới Di Động (2.135 mẫu; 14,4%) chỉ đạt TB 3,34★ (34,61% 5★) nhưng gánh tới 95,1% (679/714) toàn bộ bình luận tiêu cực 1–2★."
        ),
        "action": (
            "Không dùng điểm sao gộp thô làm thước đo chất lượng tuyệt đối giữa các sàn; cần kết hợp phân loại cảm xúc văn bản PhoBERT "
            "và phân tích khía cạnh ABSA để bóc tách phản ánh kỹ thuật thực chất."
        ),
    },
    {
        "figure": "fig_3_5_phobert_vs_baseline_comparison.png",
        "title": "Đối sánh hiệu năng phân loại cảm xúc PhoBERT vs các mô hình cơ sở TF-IDF",
        "question": "Vì sao không thể chọn mô hình phân loại cảm xúc theo Accuracy tổng thể trên dữ liệu đánh giá lệch 91,65% tích cực?",
        "finding": (
            "Do mất cân bằng lớp cực đoan (80,08% 5★; 91,65% nhóm 4–5★; chỉ 3,55% 3★ và 4,80% 1–2★), MultinomialNB đạt Accuracy 0,9180 "
            "nhưng hoàn toàn bỏ sót lớp Trung tính (F1 = 0,0000) và chỉ đạt 0,0671 ở lớp Tiêu cực. Xét theo thước đo quyết định Macro F1, "
            "PhoBERT (vinai/phobert-base-v2) dẫn đầu với 0,6491 (+10,0% so với Logistic Regression cân bằng trọng số 0,5901; F1 Tiêu cực 0,6316; Trung tính 0,3472)."
        ),
        "action": (
            "Sử dụng PhoBERT có trọng số lớp làm bộ chuẩn hóa sắc thái văn bản và kết hợp thêm ABSA để bù đắp giới hạn nhãn đại diện (Proxy Labels) từ điểm sao gốc."
        ),
    },
    {
        "figure": "fig_4_2_topic_distribution.png",
        "title": "Phân bổ 5 chủ đề tiềm ẩn trong đánh giá khách hàng (LDA Topic Modeling)",
        "question": "Người mua thiết bị công nghệ tại Việt Nam thực sự bàn luận về những chủ đề nào sau khi mua hàng?",
        "finding": (
            "Trên 14.869 đánh giá hợp lệ, mô hình LDA tách được 5 chủ đề rõ rệt: Hiệu năng & Tốc độ máy chiếm tỷ trọng lớn nhất (29,61%), "
            "tiếp theo là Dịch vụ shop & Giao hàng (19,09%), Trải nghiệm sử dụng & Sự cố (18,74%), Màn hình & Camera (16,46%) và Thời lượng pin & Sạc (16,11%)."
        ),
        "action": (
            "Gần 1/5 lượng thảo luận xoay quanh chất lượng phục vụ và giao vận của nhà bán lẻ chứ không riêng phần cứng; "
            "do đó điểm sao trung bình trên web phản ánh hỗn hợp cả dịch vụ cửa hàng lẫn chất lượng máy."
        ),
    },
    {
        "figure": "fig_4_3_aspect_sentiment_matrix.png",
        "title": "Ma trận sắc thái cảm xúc theo 5 khía cạnh kỹ thuật (ABSA)",
        "question": "Khía cạnh kỹ thuật nào khiến khách hàng hài lòng nhất và phàn nàn gay gắt nhất?",
        "finding": (
            "Dịch vụ & Giao vận đạt tỷ lệ tích cực cao nhất (90,96% tích cực, chỉ 6,20% tiêu cực), kế đến là Màn hình & Thiết kế (87,26% tích cực). "
            "Ngược lại, Hiệu năng & Tản nhiệt là 'điểm nóng' phàn nàn số 1 thị trường với 21,70% nhận xét tiêu cực (nóng máy, tụt xung, giật lag, quạt ồn), "
            "tiếp theo là Camera & Âm thanh (17,90% tiêu cực) và Pin & Sạc (15,00% tiêu cực)."
        ),
        "action": (
            "Nhà bán lẻ và bộ phận thu mua cần theo dõi sát tỷ lệ phàn nàn nhiệt độ/hiệu năng để cảnh báo sớm rủi ro đổi trả bảo hành; "
            "người mua máy cũ hoặc máy giảm giá sâu nên kiểm tra kỹ khía cạnh tản nhiệt và pin của dòng máy đó."
        ),
    },
    {
        "figure": "fig_4_4_aspect_by_category.png",
        "title": "Khác biệt mối quan tâm hậu mãi giữa người mua Laptop và Smartphone",
        "question": "Hành vi đánh giá sản phẩm của khách hàng Laptop khác khách hàng Smartphone như thế nào?",
        "finding": (
            "Người mua Laptop (2.583 bình luận hợp lệ) đặc biệt nhạy cảm với Hiệu năng & Tản nhiệt (29,42% số review đề cập so với 18,65% ở Smartphone) "
            "và Màn hình & Thiết kế (27,68% vs 17,06%). Trong khi đó, người mua Smartphone (12.286 bình luận hợp lệ) chú trọng hơn tới Pin & Sạc (13,88% vs 10,92%) và Camera & Âm thanh (7,65% vs 4,92%)."
        ),
        "action": (
            "Tư vấn viên ngành hàng Laptop cần minh bạch thông số tản nhiệt/công suất TGP và độ phủ màu màn hình; "
            "ngành hàng Smartphone cần tập trung truyền thông trải nghiệm pin thực tế và chất lượng camera."
        ),
    },
    {
        "figure": "fig_5_2_sentiment_vs_rating_scatter.png",
        "title": "Đối chiếu Điểm sao gốc (Rating) và Điểm cảm xúc văn bản PhoBERT",
        "question": "Có thể tin tưởng hoàn toàn vào điểm đánh giá trung bình 4,6–5 sao trên website bán lẻ hay không?",
        "finding": (
            "Thị trường có hiện tượng 'lạm phát điểm sao' rất mạnh: 80,08% (11.907 mẫu) chấm 5 sao và 91,65% thuộc nhóm 4–5 sao (trung bình 4,64/5,0), "
            "kèm 118 trường hợp mâu thuẫn trực diện (111 ca chấm 4–5 sao nhưng phàn nàn lỗi kỹ thuật nặng và 7 ca chấm 1–2 sao nhưng có cụm khen ngợi sản phẩm). "
            "PhoBERT đạt Macro F1 = 0,6491 (+10,0% so với Logistic Regression baseline) giúp chuẩn hóa lại sắc thái thực chất của văn bản."
        ),
        "action": (
            "Thay vì dùng điểm sao thô dễ nhiễu, lệch nền tảng và khuyết 73,10% sản phẩm cha (Cold-Start), hệ thống kết hợp cờ độ phủ đánh giá thực tế, "
            "điểm cảm xúc văn bản PhoBERT, ABSA và chỉ số uy tín cảm xúc theo thương hiệu học riêng trên tập huấn luyện (0 vi phạm rò rỉ thời gian trên 15.316 bản ghi)."
        ),
    },
]


ANOMALY_TYPE_LABELS = {
    "low_price_or_category_noise": "Giá dưới sàn / Sai danh mục (Phụ kiện, Desktop lẫn vào Laptop)",
    "hardware_spec_error": "Lỗi thông số phần cứng (Màn hình, bộ nhớ hoặc chuẩn mạng phi lý)",
    "rare_valid_flagship": "Siêu phẩm cấu hình cao hợp lệ (Flagship / Workstation hiếm)",
    "spec_price_mismatch_review": "Lệch tương quan Giá – Cấu hình cần rà soát",
    "none": "Bình thường (Không gắn cờ)",
}

RECOMMENDED_ACTION_LABELS = {
    "filter_before_modeling": "Loại khỏi phân tích định giá / Chuyển đúng danh mục",
    "verify_or_correct_specs": "Chuẩn hóa / Bóc tách lại thông số từ tên & nguồn",
    "keep_with_log_transform": "Giữ lại (Sản phẩm thật phân khúc cao cấp, dùng log-price)",
    "sensitivity_check": "Rà soát thủ công & Kiểm định độ nhạy (S5)",
    "none": "Không cần can thiệp",
}


def _safe_read_csv(path: Path, **kwargs: Any) -> pd.DataFrame:
    if not path.is_file():
        return pd.DataFrame()
    return pd.read_csv(path, **kwargs)


def _safe_read_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def load_platform_kpis(catalog: pd.DataFrame | None = None) -> dict[str, Any]:
    flags = _safe_read_csv(TV7_OUT_DIR / "anomaly_flags.csv", usecols=["listing_record_id", "source", "combined_flag"])
    tv6_quality = _safe_read_json(TV6_DOCS_DIR / "quality_report.json")
    canonical = _safe_read_csv(MARKET_GRAPH_DIR / "canonical_products.csv", usecols=["canonical_product_id"])
    holes = _safe_read_csv(MARKET_GRAPH_DIR / "structural_holes.csv", usecols=["gap_type"])

    total_listings = int(len(flags)) if not flags.empty else 10_316
    retailer_count = int(flags["source"].nunique()) if not flags.empty else 5
    metrics = tv6_quality.get("metrics", {})
    ratings_meta = metrics.get("ratings_and_usability", {})
    total_reviews = int(ratings_meta.get("total_reviews", metrics.get("total_records_all", 15_805)))
    usable_reviews = int(ratings_meta.get("usable_reviews", metrics.get("total_usable_reviews", 14_869)))
    clean_listings = int(len(catalog)) if catalog is not None else 8_132
    canonical_count = int(len(canonical)) if not canonical.empty else 4_414
    flagged_count = int(flags["combined_flag"].astype(str).str.lower().eq("true").sum()) if not flags.empty else 715
    blind_spots = int(holes["gap_type"].eq("retailer_blind_spot").sum()) if not holes.empty else 72
    underserved = int(holes["gap_type"].eq("underserved_high_demand").sum()) if not holes.empty else 22

    in_stock_listings = 1_759
    in_stock_cps_share = 3.6
    cps_in_stock_count = 63
    cps_unknown_qty_ge2_count = 752
    effective_in_stock_listings = 2_511
    effective_in_stock_cps_share = 32.5
    if catalog is not None and "availability_status" in catalog.columns:
        active_sub = catalog.loc[catalog["availability_status"].eq("in_stock")]
        in_stock_listings = int(len(active_sub))
        if in_stock_listings > 0 and "seller_name" in active_sub.columns:
            cps_in_stock_count = int(active_sub["seller_name"].eq("CellphoneS").sum())
            in_stock_cps_share = round(100.0 * cps_in_stock_count / in_stock_listings, 1)
            # CellphoneS GraphQL returns integer stock quantity; Silver mapped '1'->in_stock and '>=2'->unknown
            cps_unknown_qty_ge2_count = int(
                (catalog["seller_name"].eq("CellphoneS") & catalog["availability_status"].eq("unknown")).sum()
            )
            effective_in_stock_listings = in_stock_listings + cps_unknown_qty_ge2_count
            effective_in_stock_cps_share = round(
                100.0 * (cps_in_stock_count + cps_unknown_qty_ge2_count) / max(1, effective_in_stock_listings),
                1,
            )

    return {
        "total_listings": total_listings,
        "retailer_count": retailer_count,
        "total_reviews": total_reviews,
        "usable_reviews": usable_reviews,
        "clean_listings": clean_listings,
        "in_stock_listings": in_stock_listings,
        "in_stock_cps_share_pct": in_stock_cps_share,
        "cps_in_stock_count": cps_in_stock_count,
        "cps_unknown_qty_ge2_count": cps_unknown_qty_ge2_count,
        "effective_in_stock_listings": effective_in_stock_listings,
        "effective_in_stock_cps_share_pct": effective_in_stock_cps_share,
        "crawl_window": "14/10 – 17/10/2026",
        "canonical_products": canonical_count,
        "flagged_anomalies": flagged_count,
        "blind_spots": blind_spots,
        "underserved_segments": underserved,
    }


def get_slide_overview_items() -> list[dict[str, Any]]:
    return [dict(item) for item in SLIDE_OVERVIEW_ITEMS]


def load_retailer_price_position_summary() -> pd.DataFrame:
    laptop = load_retailer_stats("laptop")
    smartphone = load_retailer_stats("smartphone")
    if laptop.empty or smartphone.empty:
        return pd.DataFrame()

    lap_sub = laptop[["retailer", "total_canonical_products", "price_leader_win_rate_pct"]].rename(
        columns={
            "total_canonical_products": "Lap. SP",
            "price_leader_win_rate_pct": "Lap. Win (%)",
        }
    )
    ph_sub = smartphone[["retailer", "total_canonical_products", "price_leader_win_rate_pct"]].rename(
        columns={
            "total_canonical_products": "Ph. SP",
            "price_leader_win_rate_pct": "Ph. Win (%)",
        }
    )
    merged = pd.merge(lap_sub, ph_sub, on="retailer", how="outer")
    label_map = {
        "FPT": "FPT Shop",
        "Viettel": "Viettel Store",
        "Hoàng Hà": "Hoàng Hà",
        "CellphoneS": "CellphoneS",
        "TGDĐ": "TGDĐ",
    }
    merged["Nhà bán lẻ"] = merged["retailer"].map(lambda x: label_map.get(x, x))
    merged["Lap. SP"] = pd.to_numeric(merged["Lap. SP"], errors="coerce").fillna(0).astype(int)
    merged["Ph. SP"] = pd.to_numeric(merged["Ph. SP"], errors="coerce").fillna(0).astype(int)
    merged["Lap. Win (%)"] = pd.to_numeric(merged["Lap. Win (%)"], errors="coerce").round(2)
    merged["Ph. Win (%)"] = pd.to_numeric(merged["Ph. Win (%)"], errors="coerce").round(2)
    merged = merged.sort_values("Lap. Win (%)", ascending=False).reset_index(drop=True)
    return merged[["Nhà bán lẻ", "Lap. SP", "Lap. Win (%)", "Ph. SP", "Ph. Win (%)"]]


def get_eda_items(theme_key: str | None = None) -> list[dict[str, Any]]:
    items = []
    for entry in EDA_CHART_GUIDE:
        if theme_key and entry["theme"] != theme_key:
            continue
        items.append({
            **entry,
            "figure_path": EDA_FIG_DIR / entry["figure"],
            "table_path": EDA_TABLE_DIR / entry["table"],
        })
    return items


def load_eda_table(filename: str) -> pd.DataFrame:
    df = _safe_read_csv(EDA_TABLE_DIR / filename)
    return df.loc[:, ~df.columns.str.startswith("Unnamed")]


def load_retailer_stats(category: str) -> pd.DataFrame:
    return _safe_read_csv(MARKET_GRAPH_DIR / f"retailer_degree_stats_{category}.csv")


def load_jaccard_matrix(category: str) -> pd.DataFrame:
    df = _safe_read_csv(MARKET_GRAPH_DIR / f"jaccard_matrix_{category}.csv")
    if not df.empty and df.columns[0].startswith("Unnamed"):
        df = df.rename(columns={df.columns[0]: "Nhà bán lẻ"})
    return df


def load_louvain_segments(category: str | None = None) -> pd.DataFrame:
    df = _safe_read_csv(MARKET_GRAPH_DIR / "louvain_segments.csv")
    if category and not df.empty and "category" in df.columns:
        df = df.loc[df["category"].eq(category)].reset_index(drop=True)
    return df


def load_structural_holes(
    category: str | None = None,
    retailer: str | None = None,
    gap_type: str | None = None,
) -> pd.DataFrame:
    df = _safe_read_csv(MARKET_GRAPH_DIR / "structural_holes.csv")
    if df.empty:
        return df
    if category and category != "all":
        df = df.loc[df["category"].eq(category)]
    if retailer and retailer != "all":
        df = df.loc[df["retailer"].eq(retailer)]
    if gap_type and gap_type != "all":
        df = df.loc[df["gap_type"].eq(gap_type)]
    return df.reset_index(drop=True)


def load_bipartite_html(category: str) -> str | None:
    path = MARKET_GRAPH_DIR / "reports" / f"bipartite_market_graph_{category}.html"
    if not path.is_file():
        return None
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return None


def load_tv6_lda_topics() -> pd.DataFrame:
    df = _safe_read_csv(TV6_DATA_DIR / "tables" / "table_4_1_lda_topics.csv")
    if not df.empty and "top_keywords" in df.columns:
        df["top_keywords"] = df["top_keywords"].astype(str).str.replace("_", " ", regex=False)
    return df


def load_tv6_aspect_summary() -> pd.DataFrame:
    return _safe_read_csv(TV6_DATA_DIR / "tables" / "table_4_3_aspect_sentiment_distribution.csv")


def load_tv6_aspect_by_category() -> pd.DataFrame:
    return _safe_read_csv(TV6_DATA_DIR / "tables" / "table_4_4_category_aspect_comparison.csv")


def load_tv6_model_comparison() -> pd.DataFrame:
    return _safe_read_csv(TV6_DATA_DIR / "tables" / "table_3_4_phobert_vs_baseline.csv")


def get_tv6_charts() -> list[dict[str, Any]]:
    return [
        {**entry, "figure_path": TV6_DATA_DIR / "figures" / entry["figure"]}
        for entry in TV6_CHART_GUIDE
    ]


def load_tv7_method_summary() -> pd.DataFrame:
    return _safe_read_csv(TV7_OUT_DIR / "anomaly_method_summary.csv")


def load_tv7_full_flags() -> pd.DataFrame:
    df = _safe_read_csv(
        TV7_OUT_DIR / "anomaly_flags.csv",
        keep_default_na=False,
        dtype={"listing_record_id": str, "source_parent_id": str},
    )
    if df.empty:
        return df
    df["price_vnd"] = pd.to_numeric(df["price_vnd"], errors="coerce")
    df["isolation_score"] = pd.to_numeric(df["isolation_score"], errors="coerce")
    df["methods_agree"] = pd.to_numeric(df["methods_agree"], errors="coerce").fillna(0).astype(int)
    df["combined_flag_bool"] = df["combined_flag"].astype(str).str.lower().eq("true")
    df["anomaly_type"] = df["anomaly_type"].replace("", "none")
    df["recommended_action"] = df["recommended_action"].replace("", "none")
    df["anomaly_type_vi"] = df["anomaly_type"].map(ANOMALY_TYPE_LABELS).fillna(df["anomaly_type"])
    df["recommended_action_vi"] = df["recommended_action"].map(RECOMMENDED_ACTION_LABELS).fillna(df["recommended_action"])
    return df


def summarize_tv7_types(flags_df: pd.DataFrame) -> pd.DataFrame:
    if flags_df.empty:
        return pd.DataFrame()
    flagged = flags_df.loc[flags_df["anomaly_type"].ne("none")].copy()
    summary = (
        flagged.groupby(["anomaly_type", "recommended_action"], as_index=False)
        .agg(
            listing_count=("listing_record_id", "count"),
            extreme_count=("anomaly_severity", lambda s: int(s.eq("extreme").sum())),
            review_count=("anomaly_severity", lambda s: int(s.eq("review").sum())),
        )
        .sort_values("listing_count", ascending=False)
        .reset_index(drop=True)
    )
    summary["share_of_flagged_pct"] = (100.0 * summary["listing_count"] / max(1, len(flagged))).round(2)
    summary["anomaly_type_vi"] = summary["anomaly_type"].map(ANOMALY_TYPE_LABELS).fillna(summary["anomaly_type"])
    summary["recommended_action_vi"] = summary["recommended_action"].map(RECOMMENDED_ACTION_LABELS).fillna(summary["recommended_action"])
    return summary

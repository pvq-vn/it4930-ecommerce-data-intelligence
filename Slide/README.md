# Hướng dẫn Mở, Biên dịch và Trình chiếu Slide LaTeX (HUST Beamer Theme)

Thư mục `Slide/` chứa toàn bộ mã nguồn slide thuyết trình 15 phút của **Nhóm 12 — Học phần IT4930 (Nhập môn Khoa học Dữ liệu)**, được thiết kế hoàn toàn độc lập (*self-contained*) theo chuẩn nhận diện thương hiệu **Đại học Bách khoa Hà Nội** từ mẫu [HUST-Beamer-Theme](https://github.com/k1m1nonawa4869/HUST-Beamer-Theme).

---

## 1. Cấu trúc thư mục `Slide/`

```text
Slide/
├── main.tex                     # Tệp mã nguồn slide chính (17 khung hình — 15 phút)
├── refs.bib                     # Tài liệu tham khảo học thuật (BibLaTeX / Biber)
├── README.md                    # Hướng dẫn mở & biên dịch slide (tệp này)
├── .latexmkrc                   # Cấu hình biên dịch tự động LuaLaTeX + Biber
├── beamerthemeHUST.sty          # Gói theme chính HUST Beamer
├── hust-core.sty                # Lõi màu sắc, tọa độ & tỉ lệ 16:9 HUST
├── beamercolorthemeHUST.sty     # Bảng màu nhận diện HUST
├── beamerfontthemeHUST.sty      # Phông chữ chuẩn (Lato / Avant Garde tiếng Việt)
├── beamerinnerthemeHUST.sty     # Giao diện trang bìa, khối nội dung, danh sách
├── beamerouterthemeHUST.sty     # Thanh tiêu đề, thanh tiến trình, chân trang
├── hust-setup.tex               # Gói mở rộng học thuật (booktabs, tabularx, tikz...)
├── assets/                      # Logo, huy hiệu & hình nền chuẩn HUST 2026 (16:9)
└── figures/                     # 10 biểu đồ chọn lọc 300 DPI & ảnh giao diện của dự án (TV3–TV8)
```

> **Lưu ý quan trọng về trình biên dịch**: Bộ theme HUST sử dụng gói `fontspec` để nạp phông chữ chuẩn và tiếng Việt Unicode, nên **BẮT BUỘC** chọn trình biên dịch **LuaLaTeX** *(khuyến nghị số 1)* hoặc **XeLaTeX** (không dùng `pdfLaTeX`).

---

## 2. Cách mở & xuất file PDF trình chiếu

### Cách 1: Mở trực tuyến bằng Overleaf *(Khuyến nghị — Nhanh nhất, không cần cài đặt)*

1. Nén toàn bộ thư mục `Slide/` thành một tệp `.zip` (ví dụ `IT4930_Nhom12_Slide.zip`).
2. Truy cập [Overleaf](https://www.overleaf.com) → chọn **New Project** → **Upload Project** → tải tệp `.zip` vừa nén lên.
3. Nhấn biểu tượng **Menu** (góc trên bên trái Overleaf):
   - Tại mục **Compiler**, đổi từ `pdfLaTeX` sang **LuaLaTeX** *(hoặc XeLaTeX)*.
   - Tại mục **Main document**, chọn `main.tex`.
4. Nhấn nút **Recompile** (hoặc `Ctrl + S`) để biên dịch. Sau khi biên dịch xong, nhấn biểu tượng **Download PDF** để tải bản `main.pdf` nộp lên Drive cho giảng viên và trình chiếu trên lớp.

### Cách 2: Mở & biên dịch cục bộ bằng VS Code (`LaTeX Workshop`) hoặc TeXstudio

**Yêu cầu môi trường**: Đã cài đặt **TeX Live** *(khuyến nghị)* hoặc **MiKTeX** trên máy.

- **Với TeXstudio**:
  1. Mở tệp `Slide/main.tex` bằng TeXstudio.
  2. Vào **Options → Configure TeXstudio → Build**:
     - **Default Compiler**: chọn `LuaLaTeX` *(hoặc `XeLaTeX`)*.
     - **Default Bibliography Tool**: chọn `Biber`.
  3. Nhấn **OK**, sau đó nhấn **F5** (*Build & View*) để xuất và xem trực tiếp tệp `main.pdf`.

- **Với VS Code (Extension `LaTeX Workshop`)**:
  1. Mở thư mục `Slide/` trong VS Code.
  2. Do thư mục đã có sẵn `.latexmkrc` cấu hình `$pdf_mode = 4` (`LuaLaTeX + Biber`), chỉ cần mở `main.tex` và nhấn `Ctrl + Alt + B` (Build) rồi `Ctrl + Alt + V` (View PDF).

### Cách 3: Biên dịch nhanh qua dòng lệnh (Terminal / PowerShell)

Mở terminal tại thư mục `Slide/` và chạy:

```powershell
# Cách tự động 1 lệnh (khuyến nghị, đọc sẵn .latexmkrc dùng LuaLaTeX + Biber):
# Lưu ý: KHÔNG thêm cờ -pdf vì cờ -pdf sẽ ép chạy pdflatex gây lỗi fontspec!
latexmk main.tex

# Hoặc chỉ định rõ LuaLaTeX:
latexmk -lualatex main.tex

# Hoặc chạy thủ công từng bước:
lualatex -interaction=nonstopmode main.tex
biber main
lualatex -interaction=nonstopmode main.tex
lualatex -interaction=nonstopmode main.tex
```

Sau khi xuất `main.pdf`, có thể dọn các tệp trung gian bằng `latexmk -c` (các đuôi tệp tạm `.aux`, `.log`, `.nav`, `.snm`, `.bbl`, `.out`, `.toc` cũng đã được đưa vào `.gitignore`).

---

## 3. Tùy chỉnh nhanh (nếu nhóm muốn đổi giao diện trước khi nộp)

- **Đổi tông màu Đỏ HUST ↔ Xanh HUST**: Mở `Slide/main.tex` dòng `11`, đổi `color=red,` thành `color=blue,` rồi biên dịch lại (cả hai bộ ảnh nền 16:9 đỏ và xanh đều đã được tích hợp sẵn trong `Slide/assets/`).
- **Cập nhật tỷ lệ đóng góp thành viên**: Chỉnh trực tiếp bảng ở **Slide 1** (`Phân công công việc & Tỷ lệ đóng góp của Nhóm 12`) trong `Slide/main.tex` (hiện đang để đều `12,5%` cho cả 8 thành viên).

---

## 4. Kịch bản phân bổ đúng 15 phút theo từng Slide

| Slide | Nội dung chính | Thành viên trình bày gợi ý | Thời lượng |
|---:|---|---|---:|
| **Bìa + Slide 1** | Giới thiệu đề tài, bảng phân công & tỷ lệ đóng góp `12,5% × 8` thành viên | Đại diện mở đầu (TV1) | `00:45` |
| **Slide 2 – 4** | **Trọng tâm — Phân tích nghiệp vụ**: 4 điểm nghẽn thị trường, định vị KHDL (`IT4930` vs. `IT3190`), kịch bản B2C/B2B & kiến trúc 8 thành viên | TV1 / TV8 | `03:30` |
| **Slide 5** | Thu thập đa nguồn bất biến (`10.316` SP / `15.805` RV) & Kho 5 tầng Star Schema (`Flag-Don't-Drop`, 11/11 gates PASS) | TV1 + TV2 | `01:30` |
| **Slide 6** | EDA Quy luật giá Laptop vs. Smartphone & 3 Nghịch lý phần cứng (Pin, Camera, Màn hình) | TV3 | `01:15` |
| **Slide 7 – 8** | Trôi giá tồn kho (`+39,6% / +50,9%`), ma trận Jaccard, vị thế giá 5 sàn & **90 khoảng trống B2B** | TV3 + TV4 | `01:30` |
| **Slide 9** | Khai phá tiếng nói khách hàng: Lạm phát `84,79%` 5★, PhoBERT (`F1 = 0,6491`), điểm nóng tản nhiệt (`21,34%`) | TV6 | `01:00` |
| **Slide 10** | Kiểm toán bất thường đa tầng (`715` cờ tách 4 `anomaly_type`), bảo vệ `65` siêu phẩm flagship | TV7 | `00:45` |
| **Slide 11 – 12** | Mô hình Hedonic Fair-Value không rò rỉ, Benchmark 3D, **Ablation S1–S5** & giải thích **TreeSHAP VNĐ** | TV5 + TV8 | `02:00` |
| **Slide 13** | Ứng dụng End-User 5 Tab & **Live Demo trực tiếp** (Thẩm định SKU thật B2C + Khóa phần cứng Apple B2B + Lọc 90 khoảng trống) | TV8 | `02:00` |
| **Slide 14 – 16** | Tổng kết 4 đóng góp KHDL, hạn chế, hướng phát triển & mở đầu Q&A | Đại diện chốt | `00:45` |
| | **Tổng thời lượng toàn bài thuyết trình** | **Đủ 8/8 thành viên** | **15:00** |

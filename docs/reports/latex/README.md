# Báo cáo IT4930 Nhóm 12 bằng LaTeX

Nguồn chuyển đổi: [Báo cáo đồ án môn học IT4930.docx](../Báo%20cáo%20đồ%20án%20môn%20học%20IT4930.docx).

## Cấu trúc

- `main.tex`: file chính, cấu hình phông chữ, khổ giấy, lề và mục lục.
- `sections/00_bia.tex`: trang bìa có khung viền, logo HUST và danh sách 8 thành viên.
- `sections/00_thanh_vien.tex`: bảng phân công 8 thành viên.
- `sections/01_*.tex` đến `sections/11_*.tex`: nội dung 11 phần báo cáo.
- `figures/`: 12 hình PNG trích nguyên bản từ file Word và `hust-logo.jpeg` dùng trên bìa.
- `bao_cao_it4930_nhom12.pdf`: bản PDF đã biên dịch.

Nội dung được chuyển từ **DOCX**, không lấy từ bản Markdown cùng thư mục. Bản LaTeX giữ nội dung, số liệu, các bảng, hình và chú thích của tài liệu nguồn; bố cục được dàn lại trên giấy A4, có mục lục tự động và trang ngang cho các bảng rộng. Số trang vì vậy có thể khác bản Word.

## Biên dịch

Cần XeLaTeX và các gói LaTeX trong TeX Live, gồm hỗ trợ tiếng Việt (`babel-vietnamese`), `fontspec`, `tikz`, `titlesec`, `enumitem`, `caption`, `pdflscape`, `ragged2e` và `latexmk`. Phông chính là Times New Roman; nếu máy không có, tài liệu tự dùng TeX Gyre Termes.

Chạy trong thư mục này:

```bash
make
```

File PDF nằm tại `bao_cao_it4930_nhom12.pdf`; các file biên dịch phụ nằm trong `build/`. `make clean` chỉ xóa các file phụ trong `build/`, giữ lại PDF cuối.

Hoặc chạy trực tiếp:

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build -jobname=bao_cao_it4930_nhom12 main.tex
```

Nếu dùng Overleaf, tải toàn bộ thư mục này lên, chọn `main.tex` làm file chính và **XeLaTeX** làm trình biên dịch.

Chỉnh nội dung trực tiếp trong các file `sections/*.tex`, sau đó biên dịch lại. Các thay đổi trong DOCX không tự đồng bộ sang LaTeX.

## Biên dịch trong VS Code

Workspace đã cấu hình LaTeX Workshop dùng recipe **latexmk (XeLaTeX)**. Mở `main.tex` và chạy **LaTeX Workshop: Build LaTeX project**; bản xem trước là `main.pdf` cạnh tệp nguồn. Recipe tự chạy XeLaTeX đủ lượt để cập nhật mục lục, tham chiếu và tọa độ khung bìa TikZ. Workspace giữ tệp phụ sau build để lượt kế tiếp tái sử dụng mục lục và tham chiếu; cấu hình này ghi đè chế độ tự dọn `onBuilt` của IDE. Không chọn công cụ `xelatex` một lượt: khi thiếu tệp phụ, mục lục có thể trống và khung bìa có thể lệch khỏi trang.

`make` vẫn tạo bản nộp `bao_cao_it4930_nhom12.pdf` từ thư mục `build/`. Sau khi sửa nội dung, cần build lại đúng bản PDF đang xem.

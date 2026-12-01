# feat(tv4): integrate market opportunities and graph exploration

TV4 chuyển từ thống kê đồ thị sang luồng chọn nhà bán lẻ/phân khúc và xem cấu hình có thể bổ sung với giá tại nguồn, mức quan tâm và mức phù hợp. API/CLI V2 và bundle legacy giữ truy vết listing/snapshot; Graph bốn chế độ phân biệt quan hệ đang bán và đề xuất, lấy kết luận trước sampling, nhúng asset local và dùng fragment/lazy loading. App giữ sáu tab, TV6 riêng và Light/Dark.

Nhánh được tạo mới từ main `7c89d4c`; phần TV4/demo lấy từ `update-graph-demo` tại `03b39ca`. Danh sách nguồn chọn 97/174 file, loại 77 file lịch sử/trùng lặp và giữ nguyên kế hoạch cũ trên main. Chỉnh default manifest, đường dẫn output kiểm thử và liên kết tài liệu; không đổi scoring, mô hình, dependency hoặc dữ liệu nguồn ngoài bundle báo cáo TV4.

Kiểm chứng mới:

- **209 passed** trong bộ TV4/Graph/TV8; **81 passed** trên ứng viên độc lập. Có test trùng nhau, không cộng thành tổng.
- Chrome: **10 nhóm Graph**, **6 nhóm TV4/CSV**, **4 nhóm sáu tab/Light-Dark/TV6/fair-value** đạt; bốn CSV tải thực khớp snapshot nguồn.
- CLI V2 Viettel/Laptop: 27 thị trường, 24 cơ hội, 1.744 ứng viên, 36 đề xuất; kiểm hash/schema bundle đạt.
- Full suite nhánh mới: **418 passed, 12 skipped, 14 errors, 37 subtests passed**. Đối chứng main độc lập: 301 passed, 13 skipped, đúng **14 test ID lỗi setup NLP** đó; không assertion failure mới. Không sửa/skip test để che lỗi nền.
- Compile, JS syntax, link tài liệu và diff check đạt. Mutation đảo điều kiện hot bị test phát hiện trong bản sao riêng. Không lỗi JS/request ứng dụng; còn warning iframe framework và Pandas pricing đã có.

Chi tiết/bằng chứng: `tasks/update-graph/validation.md`. Chạy app từ root bằng Python đã cài requirements: `python -m streamlit run src/evaluation_demo/app.py`.

**Draft:** walkthrough ba người không viết Graph chưa thực hiện. Main baseline còn 14 lỗi setup NLP do thiếu dữ liệu; không coi bộ test liên quan là toàn repository xanh. Xem `tasks/update-graph/file-manifest.json` để review phạm vi và `tasks/update-graph/pr-guide.md` để tái lập thao tác PR.

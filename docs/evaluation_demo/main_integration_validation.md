# Kiểm chứng tích hợp main — 02/12/2026

Nhánh `update-graph-demo` tích hợp `origin/main` tại `7c89d4c`, từ checkpoint `9e9af6f`. Backup: `backup/update-graph-demo-before-main-20261202`.

## Phạm vi

- Giữ sáu tab, cơ hội V2, giá tại nguồn, Graph bốn chế độ và lazy fragment.
- Giữ Light/Dark, cách đặt nhãn nghiệp vụ, cập nhật benchmark/dữ liệu/dependencies và cấu trúc tài liệu mới của main.
- Giải quyết sáu file conflict: README gốc, README demo, báo cáo Phần 10, app, market_data và test giao diện.
- Xuất lại bundle legacy sau khi ba input phân khúc thay đổi hash. Kết quả: 94 cơ hội, 9.568 ứng viên, 358 đề xuất. Không bỏ kiểm tra provenance hoặc sửa mô hình/scoring để khớp số cũ.
- Tài liệu pipeline chuyển sang `docs/market_graph/market_graph_pipeline.md`; cập nhật các liên kết và mô tả sáu tab/giá tại nguồn.

## Kiểm chứng

Baseline trước merge: **206 passed**, 20 warning Pandas có sẵn trong mô hình định giá. Log: `/tmp/demo-before-main-tests.log` trên máy thực hiện.

Test tích hợp giao diện ban đầu thất bại vì tên tab còn hậu tố TV1–TV8, trong khi main yêu cầu nhãn nghiệp vụ. Bản kết hợp giữ kiểm thử sáu tab, tách Graph/NLP, hai chế độ fair-value, chuyển Light/Dark và kiểm tra không lộ hậu tố TV trong tab/KPI/subheader. Các runner browser dùng tên mới tương ứng.

| Kiểm tra | Kết quả |
|---|---|
| Bộ 10 file test liên quan sau merge | 208 passed, 20 warning Pandas có sẵn |
| Test bổ sung về màu cơ hội trên bản đồ | 6 passed trong file decision data; có ca trùng bộ trên |
| Toàn suite sau tích hợp | **418 passed, 12 skipped, 23 warnings, 14 errors, 37 subtests passed** |
| Đối chứng NLP trên main trong thư mục riêng | 4 passed, **14 lỗi setup trùng đúng các test ID** của bản tích hợp |
| Chrome: bộ lọc, CSV, tooltip, responsive, zoom/pan | 6 nhóm đạt, Laptop/Điện thoại, 320–1440 px |
| Chrome: sáu tab, Sáng/Tối, NLP và hai chế độ thẩm định | 4 nhóm đạt; bộ lọc có kiểm tra tương phản tối thiểu 4,5:1 |
| Chrome: Graph | 10 nhóm đạt: bốn chế độ, fallback, đổi target/ngành hàng, 320–1440 px và 20 chuyển tắt/bật |
| CLI V2 Viettel/Laptop | 27 thị trường, 24 mục cơ hội, 1.744 ứng viên, 36 đề xuất; hash đầu vào khớp UI |
| Legacy bundle | Tất cả hash input/output khớp; 94 cơ hội, 9.568 ứng viên, 358 đề xuất |
| Compileall và liên kết file trong tài liệu được cập nhật | Đạt |

Không cộng các bộ test có ca trùng nhau. Toàn repository chưa xanh: các lỗi setup NLP do thiếu `data/gold_v2/fact_reviews.jsonl` và `data/tv6/reviews_tv6_usable.jsonl`. Đối chứng dùng `git archive origin/main`, gồm source NLP, ba file test cùng fixture được theo dõi trong `data/tv6` và `docs/review_nlp`; không chỉ suy luận từ lịch sử. Xem [đối chiếu test ID](main_integration_validation/nlp-baseline-comparison.json).

Kiểm tra mutation trong tiến trình riêng cho thấy test cũ chưa bắt được màu bản đồ đảo hot/cold khi số phân khúc hot/cold bằng nhau. Đã bổ sung test đối chiếu màu và cờ cơ hội của từng market với engine V2. Test mới thất bại khi đảo điều kiện, đạt trên mã thật; source đang chạy không bị sửa để thử mutation.

Quan sát ảnh Chrome phát hiện nền bộ lọc Sáng còn giữ nguyên khi bật Tối trên Streamlit 1.67 (DOM mới không có `data-baseweb`). Test tương phản tái hiện **1,06:1** trước sửa; bổ sung selector theo `stSelectbox`/`stNumberInputContainer` để nền và biểu tượng khớp màu chữ. Các selector cũ được giữ cho phiên bản trước. Đây là sửa CSS, không đổi scoring hoặc mô hình.

Ảnh Sáng/Tối đã được xem trực tiếp; bộ lọc đọc được sau sửa. Console browser còn cảnh báo sandbox/Permissions Policy của iframe framework; các runner không ghi nhận lỗi JavaScript ứng dụng hoặc request thất bại. Không tuyên bố console hoàn toàn không có warning.

Snapshot V2 mới: `f51707f9cb1c0101485f`. [Hash input và bundle](main_integration_validation/input-integrity.json). Bằng chứng mới nằm tại [main_integration_validation/](main_integration_validation/). Bằng chứng cũ trong các thư mục validation khác thuộc các phiên bản/snapshot trước; không coi là kết quả chạy lại trên main mới.

## Nghiệm thu còn mở

Walkthrough với ba người không viết Graph chưa thực hiện. PR để Draft; không coi kiểm thử tự động là thay thế cho nghiệm thu này.

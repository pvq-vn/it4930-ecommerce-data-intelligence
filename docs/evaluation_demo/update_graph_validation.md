# Kiểm chứng chuyển nhánh `update-graph` — 02/12/2026

Nguồn: `update-graph-demo` tại `03b39ca4b187c5b941c72b552496c4a0957712f2`. Nền: `origin/main` đã fetch tại `7c89d4ccd475ed14dbbf44a5ca4e8054b4b8b868`; đây cũng là merge-base. Nhánh đích ở `/tmp/it4930-update-graph`; workspace gốc không đổi nhánh.

## Phạm vi và chỉnh lý

- Chuyển 97/174 file chênh lệch từ nguồn; 77 file lịch sử/trùng lặp không đưa vào PR; danh sách file bàn giao cuối nằm trong [manifest ứng viên](../../tests/fixtures/market_demo_candidate_files.json). Không mang thay đổi các kế hoạch cũ sang main. Các ảnh/bằng chứng được chọn theo tham chiếu tài liệu, không copy nguyên cả thư mục.
- Trước chỉnh lý, cả 97 file đều byte-identical với snapshot nguồn. Không conflict khi apply patch ba chiều. `louvain_segments.py`, requirements, model và source của các thành viên khác ngoài điểm tích hợp app không đổi so với main.
- Giữ sáu tab, Light/Dark, giá tại nguồn, API/CLI V2, Graph bốn chế độ, fragment/lazy loading, kiểm provenance và asset local. Không đổi scoring hoặc huấn luyện model.
- Chuyển đủ bundle legacy: 94 cơ hội, 9.568 ứng viên, 358 đề xuất; hash input/output được loader kiểm tra. Bundle này là dependency của adapter/test legacy, không đổi nội dung scoring.
- Công cụ dựng ứng viên mặc định đọc manifest mới; failure HTML của browser runner theo `MARKET_BROWSER_OUTPUT`. Sửa link kế hoạch/PR cũ và chuyển link log lịch sử không được Git theo dõi thành mô tả rõ giới hạn; không bịa log hoặc sửa số liệu lịch sử.

## Kết quả

| Kiểm tra | Kết quả |
|---|---|
| Main độc lập, full suite | 301 passed, 13 skipped, 14 lỗi setup NLP, 37 subtests passed; không assertion failure |
| TV4/Graph/TV8, 10 file test | **209 passed**, 20 warning Pandas có sẵn |
| API cơ hội | 55 passed; là tập con của bộ liên quan, không cộng vào tổng |
| Mutation bản sao riêng | Đảo `ranks >= hot_percentile` thành `<`; test `test_hot_interest_is_source_normalized_and_not_limited_to_old_gaps` thất bại như mong đợi; source nhánh đích không bị sửa |
| CLI V2 Viettel/Laptop | 27 thị trường, 24 cơ hội, 1.744 ứng viên, 36 đề xuất; snapshot `f51707f9cb1c0101485f`; kiểm hash output đạt |
| Compile, JS syntax, Markdown links, diff | Đạt trên bản cuối |
| Chrome Graph | **10 nhóm đạt**, bốn mode/context/fallback, 320–1440 px, 20 chuyển off/on; không lỗi JS/request |
| Chrome TV4/CSV | **6 nhóm đạt**, filter/Top K, tooltip, invalid/empty budget, keyboard, CSV tải thực và zoom/pan Laptop/Điện thoại |
| Chrome sáu tab/Light-Dark/TV6/fair-value | **4 nhóm đạt**; tương phản bộ lọc ≥4,5:1, biểu đồ NLP và hai chế độ giá/SHAP |
| Full suite nhánh đích | **418 passed, 12 skipped, 14 errors, 37 subtests passed**; đúng 14 test ID lỗi setup của main, không lỗi assertion mới |
| Bản ứng viên độc lập | **81 passed**, 20 warning Pandas có sẵn; tool chạy với default manifest mới, không symlink source; hash source/test khớp bản cuối |

Các kiểm tra dùng Python 3.12.3 từ môi trường dự án, source và dữ liệu tại checkout tương ứng. Có warning Pandas ở pricing và warning iframe Permissions Policy/sandbox từ framework; không tuyên bố console hoàn toàn sạch. Không sửa TV6 hoặc bỏ/skip test để đạt.

Lệnh chính được ghi ở [README demo](../../src/evaluation_demo/README.md#cơ-hội-kinh-doanh-tv4). Với checkout mới, tạo môi trường Python và cài `requirements.txt`; dữ liệu NLP thiếu cần chuẩn bị riêng theo tài liệu TV6 trước khi kỳ vọng full suite xanh. Khi kiểm chứng worktree bằng Python của môi trường gốc, cwd phải là worktree đích; không trỏ `PYTHONPATH` về nhánh demo.

## Review và giới hạn

Review đối chiếu test trước rồi source: bảo toàn listing/provenance, ngưỡng hot, dữ liệu thiếu, escape HTML/CSV, cache/context và ranh giới TV4 với pricing/NLP. Các test mutation, hash và browser hỗ trợ kết luận này; không có thay đổi dependency hoặc model. Những hạn chế đã có về review proxy và snapshot tiếp tục được mô tả trong pipeline.

Walkthrough ba người thật chưa thực hiện. Ngày 02/12/2026, người phụ trách xác nhận **không cần walkthrough**; mục này không còn là điều kiện chặn merge. Đây là quyết định miễn nghiệm thu, không phải kết quả test người thật.

## Bằng chứng được lưu

- [Graph browser](update_graph_validation/graph-report.json), [TV4/CSV browser](update_graph_validation/market-report.json), [các tab liên quan](update_graph_validation/related-tabs-report.json).
- [Kiểm hash bundle](update_graph_validation/integrity.json), [CSV parity](update_graph_validation/csv-parity.json).
- [Ảnh Graph desktop](update_graph_validation/graph-1440.png), [Graph 320 px](update_graph_validation/graph-320.png), [giao diện sáng](update_graph_validation/market-light.png), [giao diện tối](update_graph_validation/market-dark.png).
- [Log main](update_graph_validation/main-pytest.txt), [209 test liên quan](update_graph_validation/focused-pytest.txt), [mutation bị bắt](update_graph_validation/mutation.txt).

Môi trường: Python 3.12.3, Streamlit 1.67.0, pandas 3.1.1, Altair 6.3.0; phiên bản Chrome ghi trong report browser. Đã xem ảnh Graph desktop/320 px và Light/Dark; không ghi nhận phần điều khiển bị tràn khung. Không chạy lại ma trận tương thích Streamlit 1.45 trong lượt chuyển nhánh; kết quả cũ vẫn chỉ là lịch sử.

[Đối chiếu baseline và test ID](update_graph_validation/regression-comparison.json), [log full suite nhánh mới](update_graph_validation/target-pytest.txt).

[Log 81 test ứng viên](update_graph_validation/candidate-pytest.txt), [hash ứng viên](update_graph_validation/candidate-evidence.json). Tool dựng ứng viên tại HEAD `bd1f844` cộng manifest 103 file khi bắt đầu phép kiểm; sau đó chỉ bổ sung biên bản/evidence. Tại thời điểm chạy 81 test, hash `src/` và `tests/` trong ứng viên khớp bản được kiểm chứng. Sau đó chỉ đổi đường dẫn manifest của công cụ dựng ứng viên và tài liệu; không đổi logic ứng dụng. Phép kiểm dựng ứng viên không có tasks được ghi bổ sung bên dưới.

Kết luận kỹ thuật: không có assertion failure hoặc test ID lỗi mới so với baseline main. Full suite còn 14 lỗi setup do thiếu input NLP, trùng đúng baseline main. Walkthrough được người phụ trách miễn. Việc chuyển code/kiểm chứng/tài liệu hoàn tất; trạng thái push/PR cần xem trực tiếp trên GitHub.

Commit code: `118dae0` (API/bundle), `bd1f844` (demo/test), `130c493` (đường dẫn công cụ). Tài liệu, manifest và bằng chứng được lưu bằng commit riêng sau các commit code. Review năm chiều không phát hiện lỗi Critical/Required mới trong phạm vi chuyển nhánh; giới hạn NLP, quyết định miễn walkthrough và warning hiện có được giữ công khai.

Các log `.txt` trong Git giữ nguyên nội dung kiểm chứng, chỉ bỏ khoảng trắng cuối dòng để đáp ứng `git diff --check`; bản log thô vẫn nằm trong thư mục kiểm chứng tạm.

## Điều chỉnh phạm vi bàn giao — 02/12/2026

Theo yêu cầu người dùng, `tasks/` chỉ lưu local và bị bỏ khỏi Git. Tài liệu/bằng chứng kiểm chứng chia sẻ chuyển sang `docs/evaluation_demo/update_graph_validation*`; công cụ dựng ứng viên đọc `tests/fixtures/market_demo_candidate_files.json`. Không có kế hoạch, todo hoặc bản nháp PR trong cây file bàn giao. Không đổi UI, scoring, dữ liệu hoặc model.

Kiểm chứng sau điều chỉnh: đã dựng ứng viên bằng default manifest mới từ commit `3b1cb13`; đủ 120 file trong manifest, mọi hash khớp bản nguồn, không symlink source và **không có thư mục tasks** trong ứng viên. Link Markdown và diff check đạt. Không chạy lại UI/full suite vì chỉ đổi vị trí tài liệu/manifest và quy tắc ignore; logic ứng dụng, model và dữ liệu không đổi.

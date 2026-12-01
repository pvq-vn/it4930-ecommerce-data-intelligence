# Kiểm chứng demo trước PR — 02/12/2026

Lượt này sửa tương thích Streamlit và thời gian tương tác Graph, tiếp nối bản UI đơn giản hóa. Không thay scoring/rank/recommendation V2, mô hình định giá hoặc dữ liệu nguồn.

## Thay đổi và nguyên nhân

- **Tương thích:** test UI trên Streamlit 1.45 tái hiện `TypeError: 'str' object cannot be interpreted as an integer` tại dataframe `width='stretch'`. `streamlit_compat.py` kiểm tra riêng signature bảng và biểu đồ: chọn tham số hợp lệ, không nâng dependency. Các API này không đổi cùng phiên bản. Nguồn: [dataframe 1.49](https://docs.streamlit.io/1.49.0/develop/api-reference/data/st.dataframe), [Altair 1.49](https://docs.streamlit.io/1.49.0/develop/api-reference/charts/st.altair_chart).
- **Rerun:** profile trong app thật cho thấy rerun có profiler mất 10,98s; renderer Graph chiếm 2,32s, biểu đồ chi tiết TV4 chiếm 5,91s. Profiler dùng tìm bottleneck, không dùng nghiệm thu latency. Chỉ thêm fragment tại renderer Graph, nên các điều khiển Graph không chạy lại chart và tab khác. Bộ lọc parent vẫn rerun app và truyền context mới; kiểm tra nguồn/cache giữ nguyên. [API fragment 1.45](https://docs.streamlit.io/1.45.0/develop/api-reference/execution-flow/st.fragment).
- **Tài liệu/PR:** sửa README còn nói TV4 tự định giá LightGBM; chuẩn bị phiếu người mới và manifest dựng bản ứng viên độc lập với Git index.

## Probe trước/sau

Chrome 158.0.8127.88, Linux; snapshot `7780642f363c2f4ece15`, Viettel/Laptop, Priority focus cap30 (thực tế 7 product). Cùng runner và wrapper quanh app sáu tab; V2/app đã nạp. Cold xóa riêng cache Graph evidence/payload/template. Thời gian gồm xử lý server, transport và layout, không gồm khởi động app ban đầu.

| Probe | Graph cold (1 mẫu) | Warm median / max (3 mẫu) | Rerun parent trên mỗi lần bật |
|---|---:|---:|---:|
| Trước fragment | 8.228 ms | 7.040 / 8.183 ms | 1 |
| Sau fragment | 2.537 ms | 1.250 / 1.306 ms | 0 |

Đây là **probe**, không phải benchmark đủ 3 cold/10 warm ở từng cap và không có p95. Test `EXPECT_GRAPH_FRAGMENT=1` fail trước sửa và pass sau sửa; không bỏ assertion hoặc sửa threshold để làm xanh. Nhánh Python trước sửa cũng được đo riêng ở cap30/75/100/180, 3 cold/10 warm; số đó không thay thế latency trong browser.

Theo yêu cầu mới của người dùng: **“Đủ nhanh là được không cần nhanh quá”**, giữ cải thiện này và dừng tối ưu chỉ để ép warm≤1s. Budget nghiêm ngặt cũ không còn chặn PR lượt này, không tuyên bố đã đạt. Độ đúng, không treo, context/lifecycle, provenance và hồi quy vẫn phải kiểm tra. Benchmark nâng cao giữ tùy chọn khi có chậm/treo thực tế.

Đối chứng graph-off tắt fragment chỉ trong test harness: 10 warm đổi Top K có median 6.793,5 ms. Không sửa cơ chế rerun các bộ lọc parent; phép so sánh này là baseline, không được coi là kết quả sau sửa.

## Hồi quy và bằng chứng

| Kiểm tra | Kết quả |
|---|---|
| Môi trường local Streamlit 1.67: 10 file test TV4/Graph/TV8 liên quan | **206 passed**, 20 warning Pandas ở pricing hiện có; không sửa module đó |
| Môi trường riêng Streamlit 1.45: chart/Graph/UI và sáu tab/hai chế độ fair-value | **42 passed**, 2 warning môi trường Altair/Matplotlib; có test UI fail trước sửa |
| Chrome Graph trên entry point app thật | **10 nhóm đạt**, bốn mode/context/fallback, 320–1440 px và 20 chuyển off/on; không lỗi JS/request |
| Chrome TV4 | **6 nhóm đạt**: CSV tải thực, bộ lọc/Top K/invalid-empty budget, biểu đồ, zoom/pan Laptop/Điện thoại, responsive và bàn phím/sáu tab |
| Chrome tab liên quan | **3 nhóm đạt**: đổi biểu đồ TV6, thẩm định listing và mô phỏng SKU có dự đoán/SHAP |
| CSV so với bằng chứng browser trước đó | **4/4 schema và dữ liệu nghiệp vụ giữ nguyên**; giá model trống, `pricing_status=not_estimated`; xem [CSV parity](pr_readiness_validation/csv-parity.json) |
| Bản ứng viên độc lập: HEAD + manifest, không symlink source về working tree | **42 passed**, gồm Graph/chart/UI/sáu tab và cả hai chế độ fair-value; chạy từ thư mục ứng viên trên Streamlit 1.67 |

Các bộ test ở hai môi trường có ca trùng nhau, không cộng thành tổng số test độc lập. Không chạy full-suite repository trong lượt này và không tuyên bố toàn repo xanh. Artifact lượt này nằm trong [pr_readiness_validation/](pr_readiness_validation/); không ghi đè các lượt R2/UI cũ. Browser còn warning framework PermissionsPolicy/sandbox iframe, không có lỗi ứng dụng; không tuyên bố console không có warning.

[Scope audit](pr_readiness_validation/scope-audit.json) so với working tree trước lượt sửa: chỉ bảy file có sẵn đổi trong allowlist (ba module UI TV4 và bốn file tài liệu/kế hoạch), thêm helper tương thích cùng test harness/tool/tài liệu. Source scoring/model và test assertion cũ không đổi. Không sửa/xóa/skip test để làm xanh. Cặp test trước/sau gồm lỗi 1.45 tái hiện thật và assertion browser đếm rerun parent fail trước fragment, pass sau fragment.

Các lệnh chính và harness benchmark nằm trong [README demo](../../src/evaluation_demo/README.md#kiểm-chứng-bản-sửa-trước-pr). `tests/graph_benchmark_app.py` và các cờ đối chứng chỉ phục vụ test, không dùng làm entry point triển khai. Môi trường 1.45 được cài riêng trong `/tmp`, không thay `.venv` của dự án.

## Gate người thật và nội dung PR

[Phiếu walkthrough](walkthrough_validation.md) đã chuẩn bị; **chưa có kết quả từ ba người thật**. Không tự đóng gate này từ pytest/browser. Có thể chuẩn bị Draft PR, phải ghi rõ trạng thái nghiệm thu; chưa tuyên bố toàn bộ yêu cầu R2 đã hoàn tất.

Lượt kiểm chứng lịch sử này dùng `tasks/pr-files.json` và `tasks/pr-description.md` trên nhánh `update-graph-demo` tại `03b39ca`. Khi chuyển sang `update-graph`, danh sách được chọn lại trong [manifest mới](../../tasks/update-graph/file-manifest.json), cùng [bản nháp PR mới](../../tasks/update-graph/pr-description.md). Công cụ `tests/prepare_demo_candidate.py` mặc định dùng manifest mới để dựng HEAD cộng đúng danh sách file; không dùng symlink source về working tree, không stage/commit/push hoặc tạo PR. Kết quả mới được ghi trong [biên bản chuyển nhánh](../../tasks/update-graph/validation.md); không thay số liệu lịch sử ở trên bằng số mới.

Bản ứng viên đã chạy test tại `/tmp/tv4-pr-fix/candidate`; dữ liệu và sáu model nằm trong archive HEAD, không lấy source chưa khai báo ở working tree. Bản dựng cuối được kiểm tra hash để bảo đảm source giống bản đã test; thay đổi sau test chỉ là tài liệu/evidence và bỏ phép đo phụ không còn cần thiết khỏi runner benchmark, giữ đúng đường đo probe đã chạy trước/sau.

Tái lập trong thư mục tạm trống:

```bash
.venv/bin/python tests/prepare_demo_candidate.py --output /tmp/demo-pr-candidate
# Chạy pytest từ /tmp/demo-pr-candidate bằng Python của môi trường dự án;
# đặt PYTHONPATH=/tmp/demo-pr-candidate để không import source từ working tree.
```

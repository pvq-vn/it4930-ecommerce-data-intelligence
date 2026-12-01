# Checklist: nhánh `update-graph` và PR về main

Kế hoạch: [plan.md](plan.md). Ngày lập: **02/12/2026**.
Trạng thái: **đã hoàn tất chuyển nhánh, kiểm chứng và chuẩn bị PR**.

Cập nhật: T1–T13/CP1–CP4 đã kiểm chứng; **209 test liên quan**, **81 test ứng viên**, browser **10 + 6 + 4 nhóm** đạt. Full suite **418 passed, 12 skipped, 14 lỗi NLP trùng baseline main**. Walkthrough người thật còn mở; push/mở/merge PR do người dùng thực hiện. [Biên bản](validation.md). Không đánh dấu hoàn thành từ bằng chứng lịch sử của `update-graph-demo`.

## T1 — Chốt inventory và phạm vi

**Mô tả:** Sau fetch, lập allowlist từ diff nguồn/nền; phân loại code, test, docs, artifact và phần không đưa vào PR. Chạy baseline main từ checkout riêng.

**Acceptance:**
- [x] Ghi SOURCE_SHA, BASE_SHA, merge-base, trạng thái tracked/untracked và tình trạng nhánh đích local/remote.
- [x] Mỗi file có quyết định đưa/bỏ/lý do; các hunk file chung gắn mục đích TV4 hoặc dependency cụ thể.
- [x] Ghi baseline và nhu cầu dữ liệu/môi trường, không sửa source main để chạy xanh.

**Verification:** So `git diff --name-status` với allowlist; đọc các file dùng chung; lưu log test main và test ID lỗi.
**Dependencies:** Không.
**Files likely touched:** `tasks/update-graph/file-manifest.json`, `tasks/update-graph/validation.md` (tối đa 2 file tài liệu).
**Estimated scope:** S.

## T2 — Tạo branch từ main mới nhất

**Mô tả:** Tạo worktree riêng và nhánh đúng tên `update-graph`, mang hai file kế hoạch mới vào nhánh đích.

**Acceptance:**
- [x] Điểm tạo nhánh đúng BASE_SHA của `origin/main` sau fetch; không dùng main local đang cũ.
- [x] Không mất nhánh nguồn, untracked file hoặc nội dung nhánh/trang làm việc trùng tên.
- [x] Worktree có kế hoạch/checklist và đường dẫn Python tuyệt đối dùng được.

**Verification:** `git branch --show-current`, `git rev-parse HEAD`, `git worktree list`, so trạng thái workspace gốc trước/sau.
**Dependencies:** T1.
**Files likely touched:** Hai file kế hoạch trong worktree đích; Git branch/worktree metadata.
**Estimated scope:** S.

## CP1 — Nền nhánh

- [x] Nhánh đích dựa trên main đã chốt, nguồn không đổi, phạm vi được ghi thành manifest.
- [x] Nếu phạm vi phát hiện khác giả định TV4 thì làm rõ trước khi sửa các hunk ngoài phạm vi.

## Các task chuyển code T3–T8

Mỗi hàng dưới đây là **một task riêng**, tối đa 5 file. Chuyển bằng patch có binary/ba chiều theo SHA đã chốt; xử lý conflict từng hunk. Các batch liên quan import được chuyển liên tiếp, chưa commit bản thiếu dependency.

Acceptance chung cho **từng task**:

1. [x] Đủ file/hunk trong batch, không kéo file ngoài allowlist; main mới hơn được bảo toàn.
2. [x] Không tự thay scoring, schema, pricing hoặc hành vi ngoài yêu cầu khi chuyển code.
3. [x] Manifest ghi batch đã chuyển và mọi khác biệt có chủ đích so với nguồn.

Verification chung cho **từng task**: kiểm diff cached và `git diff --cached --check`; compile file Python đã chuyển. Chạy focused test ở cột Verification khi các dependency tương ứng đã đủ; nếu chưa đủ, giữ task mở tới khi kiểm chứng tại CP2. Không nhận test ở nhánh nguồn là test nhánh đích.

| Task | Kết quả | Files likely touched | Dependencies | Verification bổ sung | Scope |
|---|---|---|---|---|---|
| T3.1 | API cơ hội và xuất báo cáo V2 | `src/market_graph/market_opportunities.py`, `market_exports.py`, `cli.py`, `gaps_and_reports.py`; `tests/test_market_graph_opportunities.py` | T2 | test opportunities và CLI xuất thư mục tạm | M: 5 |
| T4.1 | Adapter snapshot/legacy và charts | `src/evaluation_demo/market_decision_data.py`, `market_opportunity_data.py`, `market_charts.py`; `tests/test_market_decision_data.py`, `test_market_opportunity_charts.py` | T3.1 | test decision data/charts | M: 5 |
| T5.1 | Tab cơ hội và nhãn/tương thích | `src/evaluation_demo/market_tab.py`, `market_labels.py`, `streamlit_compat.py`; `tests/test_tv8_market_demo.py` | T4.1 | test market demo | M: 4 |
| T6.1 | Graph evidence, embed và template | `src/evaluation_demo/market_graph_data.py`, `market_graph_embed.py`, `templates/market_graph.html`; `tests/test_market_graph_embed.py` | T4.1 | test embed, asset local | M: 4 |
| T6.2 | Renderer Graph | `src/evaluation_demo/market_graph_view.py`; `tests/test_market_graph_view.py` | T5.1, T6.1 | test view và context/fallback | S: 2 |
| T7.1 | Tích hợp app sáu tab | `src/evaluation_demo/app.py`, `market_data.py`; `tests/test_tv8_evaluation_demo.py` | T5.1, T6.2 | test evaluation demo, sáu tab và Light/Dark | M: 3 |
| T8.1 | Browser regression harness | `tests/browser_graph_visualization.cjs`, `browser_market_opportunities.cjs`, `browser_related_tabs.cjs` | T7.1 | chạy browser trên entry point thật | M: 3 |
| T8.2 | Harness đo/chuẩn bị ứng viên nếu vẫn cần | `tests/benchmark_graph_visualization.py`, `browser_graph_performance.cjs`, `graph_benchmark_app.py`, `prepare_demo_candidate.py` | T7.1 | kiểm syntax; công cụ ứng viên chạy được với manifest được chốt ở T11 | M: tối đa 4 |

Trạng thái từng batch:

- [x] T3.1 đạt acceptance và verification.
- [x] T4.1 đạt acceptance và verification.
- [x] T5.1 đạt acceptance và verification.
- [x] T6.1 đạt acceptance và verification.
- [x] T6.2 đạt acceptance và verification.
- [x] T7.1 đạt acceptance và verification.
- [x] T8.1 đạt acceptance và verification.
- [x] T8.2 đạt acceptance và verification, hoặc manifest ghi rõ file tùy chọn không đưa vào PR cùng lý do và không còn bên gọi.

## CP2 — Baseline chuyển code

- [x] App thật chạy được, không import source hoặc dùng asset từ worktree nguồn.
- [x] Test TV4/Graph/TV8 đạt; mọi khác biệt so với baseline đã được phân tích.
- [x] Review diff code trên main mới trước khi chỉnh lý; commit chỉ khi chuỗi dependency hoàn chỉnh và kiểm chứng đạt.

## T9 — Đồng bộ bundle legacy khi có bên dùng

**Mô tả:** Quyết định giữ bản main hay chuyển đủ bộ báo cáo từ nguồn dựa trên caller/hash/snapshot, không mặc định coi CSV V1 là bundle V2.

**Acceptance:**
- [x] Có quyết định về bundle trong manifest, đủ căn cứ từ caller và fingerprint input.
- [x] Nếu chuyển, manifest và toàn bộ CSV liên quan cùng snapshot; không sửa số liệu thủ công.
- [x] Thiếu input/hash không khớp được báo đúng nguyên nhân, không bỏ kiểm tra provenance.

**Verification:** Loader legacy, schema/hash output và input; CLI V2 xuất riêng thư mục tạm, không ghi đè bundle legacy.
**Dependencies:** CP2.
**Files likely touched:** 5 file trong `data/market_graph/reports/`: `market_gaps_report.md`, `market_opportunities.csv`, `market_opportunities_manifest.json`, `product_candidates.csv`, `product_recommendations.csv`.
**Estimated scope:** M: 5.

## T10 — Chỉnh tài liệu hiện hành của phần TV4

**Mô tả:** Chuyển và biên tập hướng dẫn/pipeline/báo cáo liên quan, mô tả đúng trạng thái hiện tại và giữ phần nhóm đã có trên main.

**Acceptance:**
- [x] Pipeline ở đúng `docs/market_graph/market_graph_pipeline.md`; link tương đối và lệnh chạy đúng từ root.
- [x] Phân biệt giá tại nguồn với giá mô hình; mô tả đúng sáu tab, Graph, API/CLI và dữ liệu cần có.
- [x] Báo cáo chung chỉ đổi phần liên quan; giữ ghi công, số liệu và công việc thành viên khác.

**Verification:** Đối chiếu tài liệu với source đã chuyển; kiểm các link và chạy lệnh không làm thay đổi dữ liệu nguồn.
**Dependencies:** T9.
**Files likely touched:** `README.md`, `src/evaluation_demo/README.md`, `docs/market_graph/market_graph_pipeline.md`, `docs/evaluation_demo/report_part10_evaluation_demo.md`, `docs/reports/BAO_CAO_KHOA_HOC_DU_LIEU_IT4930_NHOM12.md`.
**Estimated scope:** M: 5.

## T11 — Rà đường dẫn và chọn bằng chứng cho PR

**Mô tả:** Rà đường dẫn cá nhân/thư mục tạm, link lịch sử và manifest; chọn ảnh/log/CSV có ích thay vì chuyển tự động mọi file validation.

**Acceptance:**
- [x] Manifest mới khớp file thực tế; tool ứng viên nếu giữ có default/đối số đúng, không còn phụ thuộc `tasks/pr-files.json` bị bỏ quên.
- [x] Mọi link tài liệu còn dùng có đích hợp lệ; tài liệu lịch sử không chuyển có permalink cố định theo SOURCE_SHA nếu cần tham chiếu.
- [x] Mỗi đợt sửa đường dẫn/chuyển evidence được ghi thành task con tối đa 5 file với acceptance, verification và dependency trước khi làm.

**Verification:** Tìm `/home/`, `/tmp/`, đường pipeline cũ và đường tasks cũ trong allowlist; phân biệt output ví dụ với dependency; so danh sách file và kiểm link.
**Dependencies:** T10.
**Files likely touched:** `tasks/update-graph/file-manifest.json`, `todo.md`, `validation.md`; task con chỉ chạm các file được liệt kê mới.
**Estimated scope:** M: tối đa 3 file, chưa tính các task con phải được tách riêng.

## CP3 — Bản ứng viên để kiểm chứng cuối

- [x] Code, docs, bundle và link thống nhất; các task con T11 đã hoàn tất.
- [x] Không có `.codex/`, `.dsh/`, `tmp/`, môi trường ảo hoặc cache trong allowlist.
- [x] Diff chia thành nhóm review được; các commit tách phần chuyển code khỏi chỉnh lý độc lập.

## T12 — Hồi quy trên nhánh `update-graph`

**Mô tả:** Kiểm tra bản cuối trên worktree/checkout độc lập bằng các lệnh trong plan; lưu bằng chứng mới gắn SHA và snapshot.

**Acceptance:**
- [x] Focused test, compile và diff check đạt; full suite được chạy, lỗi còn lại đối chiếu baseline mới theo test ID.
- [x] Browser xác nhận sáu tab, Light/Dark, bộ lọc/CSV, Graph bốn chế độ, hai ngành hàng, responsive và không phụ thuộc CDN.
- [x] Không dùng source untracked/symlink từ nhánh demo; walkthrough còn mở và giới hạn môi trường được ghi đúng.

**Verification:** Các lệnh ở plan §6; kiểm ảnh/report browser; dựng ứng viên độc lập và kiểm nguồn import. Bằng chứng browser lớn giữ ngoài repo trước khi T11/task con quyết định chọn file.
**Dependencies:** CP3.
**Files likely touched:** `tasks/update-graph/validation.md` cùng tối đa 4 file báo cáo đã chọn. Nếu cần sửa code, mở task fix riêng ≤5 file và chạy lại kiểm chứng bị ảnh hưởng.
**Estimated scope:** M: tối đa 5 file.

## T13 — Chuẩn bị hướng dẫn PR cho người dùng

**Mô tả:** Review diff cuối, chuẩn bị nội dung PR và các bước push/mở PR `main ← update-graph`; người dùng thực hiện bước mở và merge theo hướng dẫn.

**Acceptance:**
- [x] PR body mô tả đúng diff cuối, kiểm chứng mới, lỗi nền và walkthrough; không dùng số test cũ làm kết quả mới.
- [x] Hướng dẫn chỉ rõ base `main`, compare/head `update-graph`, cách dùng Draft và xem Files changed.
- [x] Có lệnh push không force, CLI dùng `--body-file`, hướng dẫn cập nhật khi main tiến thêm và điều kiện chuyển Ready for review.

**Verification:** Review `git diff origin/main...HEAD`, `git log origin/main..HEAD`, trạng thái branch/working tree; đối chiếu hướng dẫn với GitHub Docs/CLI được dẫn trong plan.
**Dependencies:** T12.
**Files likely touched:** `tasks/update-graph/pr-description.md`, `pr-guide.md`, `validation.md`, `todo.md`.
**Estimated scope:** M: tối đa 4 file.

## CP4 — Bàn giao

- [x] Tất cả task triển khai và task con cần thiết hoàn tất, các giới hạn còn mở được ghi rõ.
- [x] Nhánh mới có phạm vi đã review, commit có mục đích và bằng chứng kiểm chứng thực tế.
- [x] Người dùng có hướng dẫn tạo PR và merge; không tự ghi PR đã mở/merge nếu chưa xảy ra.

## Gate trước khi triển khai

- [x] Người dùng chọn lưu kế hoạch riêng, giữ nguyên kế hoạch cũ.
- [x] Task có acceptance, verification, dependency và phạm vi file; có checkpoint giữa các giai đoạn.
- [x] Người dùng review kế hoạch và yêu cầu triển khai (“thực hiện theo kế hoạch”, 02/12/2026).

## Các task con T11 đã chốt trước khi chuyển bằng chứng

Mỗi dòng là một task tối đa 5 file. Acceptance: đúng allowlist và byte nguồn; giữ nhãn lịch sử; không link gãy. Verification: so hash với nguồn, kiểm Markdown link và diff check. Dependency: T10 (chỉ bắt đầu sau CP2/T9/T10).

- [x] **T11.1** (S/M, 5 file): `docs/evaluation_demo/browser_validation/README.md`, `docs/evaluation_demo/browser_validation/csv_validation.json`, `docs/evaluation_demo/browser_validation/fair-value-simulation.png`, `docs/evaluation_demo/browser_validation/fpt-laptop.csv`, `docs/evaluation_demo/browser_validation/fpt-smartphone-hot.csv`.
- [x] **T11.2** (S/M, 5 file): `docs/evaluation_demo/browser_validation/fpt-smartphone.csv`, `docs/evaluation_demo/browser_validation/opportunity-tooltip.png`, `docs/evaluation_demo/browser_validation/products-1440.png`, `docs/evaluation_demo/browser_validation/products-390.png`, `docs/evaluation_demo/browser_validation/pyvis-laptop-before.png`.
- [x] **T11.3** (S/M, 5 file): `docs/evaluation_demo/browser_validation/pyvis-laptop.png`, `docs/evaluation_demo/browser_validation/pyvis-smartphone-mobile.png`, `docs/evaluation_demo/browser_validation/pyvis-smartphone.png`, `docs/evaluation_demo/browser_validation/related-tabs-report.json`, `docs/evaluation_demo/browser_validation/report.json`.
- [x] **T11.4** (S/M, 5 file): `docs/evaluation_demo/browser_validation/segment-details.png`, `docs/evaluation_demo/browser_validation/top-1024.png`, `docs/evaluation_demo/browser_validation/top-1440.png`, `docs/evaluation_demo/browser_validation/top-320.png`, `docs/evaluation_demo/browser_validation/top-390.png`.
- [x] **T11.5** (S/M, 5 file): `docs/evaluation_demo/browser_validation/top-768.png`, `docs/evaluation_demo/browser_validation/tv6-chart.png`, `docs/evaluation_demo/browser_validation/viettel-laptop.csv`, `docs/evaluation_demo/graph_browser_validation/before-component-benchmark.json`, `docs/evaluation_demo/graph_browser_validation/before-profile.txt`.
- [x] **T11.6** (S/M, 5 file): `docs/evaluation_demo/graph_browser_validation/component-benchmark.json`, `docs/evaluation_demo/graph_browser_validation/csv-parity.json`, `docs/evaluation_demo/graph_browser_validation/gap-exploration.png`, `docs/evaluation_demo/graph_browser_validation/graph-320.png`, `docs/evaluation_demo/graph_browser_validation/market-regression-report.json`.
- [x] **T11.7** (S/M, 5 file): `docs/evaluation_demo/graph_browser_validation/payload-parity.json`, `docs/evaluation_demo/graph_browser_validation/priority-desktop.png`, `docs/evaluation_demo/graph_browser_validation/priority-fallback.png`, `docs/evaluation_demo/graph_browser_validation/profile.txt`, `docs/evaluation_demo/graph_browser_validation/related-tabs-report.json`.
- [x] **T11.8** (S/M, 5 file): `docs/evaluation_demo/graph_browser_validation/report.json`, `docs/evaluation_demo/graph_browser_validation/scope-audit.json`, `docs/evaluation_demo/graph_visualization_validation.md`, `docs/evaluation_demo/main_integration_validation.md`, `docs/evaluation_demo/main_integration_validation/input-integrity.json`.
- [x] **T11.9** (S/M, 5 file): `docs/evaluation_demo/main_integration_validation/nlp-baseline-comparison.json`, `docs/evaluation_demo/market_demo_validation.json`, `docs/evaluation_demo/market_demo_validation.md`, `docs/evaluation_demo/plain_language_validation.md`, `docs/evaluation_demo/plain_language_validation/csv-parity.json`.
- [x] **T11.10** (S/M, 5 file): `docs/evaluation_demo/plain_language_validation/final-smoke-report.json`, `docs/evaluation_demo/plain_language_validation/graph-1440.png`, `docs/evaluation_demo/plain_language_validation/graph-320.png`, `docs/evaluation_demo/plain_language_validation/graph-report.json`, `docs/evaluation_demo/plain_language_validation/overview-1440.png`.
- [x] **T11.11** (S/M, 5 file): `docs/evaluation_demo/plain_language_validation/products-1440.png`, `docs/evaluation_demo/plain_language_validation/scope-audit.json`, `docs/evaluation_demo/plain_language_validation/tv4-report.json`, `docs/evaluation_demo/pr_readiness_validation.md`, `docs/evaluation_demo/pr_readiness_validation/csv-parity.json`.
- [x] **T11.12** (S/M, 3 file): `docs/evaluation_demo/pr_readiness_validation/scope-audit.json`, `docs/evaluation_demo/walkthrough_validation.md`, `src/evaluation_demo/README.md`.

- [x] **T11.13** (M, 5 file): chỉnh default manifest của `tests/prepare_demo_candidate.py`, failure output của `tests/browser_market_opportunities.cjs`, link trong `docs/evaluation_demo/pr_readiness_validation.md`, `walkthrough_validation.md`, `graph_visualization_validation.md`. Acceptance: không phụ thuộc task cũ hoặc thư mục tạm có sẵn, không thay số liệu lịch sử. Verification: dựng candidate không truyền manifest, browser runner, link check. Dependency: T11.12.
- [x] **T11.14** (M, tối đa 5 file): `src/evaluation_demo/README.md`, `tasks/update-graph/plan.md`, `file-manifest.json`, `validation.md`, `pr-description.md`. Acceptance: hướng dẫn/mốc kiểm chứng đúng nhánh mới, SHA và giới hạn rõ ràng. Verification: chạy lệnh hướng dẫn, hash/manifest và link check. Dependency: T11.13.

- [x] **T11.15** (M, 5 file): lưu báo cáo mới `evidence/{graph-report,market-report,related-tabs-report,integrity,regression-comparison}.json`. Acceptance: đúng checkout/snapshot, không gán lịch sử là kết quả mới. Verification: các runner đạt, hash và test ID đối chiếu. Dependency: T12 hoàn tất từng phép kiểm.
- [x] **T11.16** (M, 4 file): chọn `evidence/{graph-1440,graph-320,market-light,market-dark}.png`. Acceptance: ảnh từ Chrome bản mới, bố cục đọc được. Verification: xem ảnh trực tiếp, so report viewport/theme. Dependency: browser Graph và related tabs đạt.
- [x] **T11.17** (M, tối đa 5 file): lưu 4 CSV tải thực và `evidence/csv-parity.json`. Acceptance: schema/dữ liệu đúng context, giá model để trống; parity theo snapshot hiện tại. Verification: so CSV với bằng chứng sau tích hợp main tại nguồn. Dependency: browser market đạt.
- [x] **T12.1** (M, 5 file): lưu `evidence/{main-pytest,target-pytest,focused-pytest,mutation}.txt` và cập nhật `validation.md`. Acceptance: kết quả đúng phiên bản/môi trường, lỗi baseline không bị giấu. Verification: so JUnit và log. Dependency: các phép kiểm tương ứng hoàn tất.

- [x] **T12.2** (S, 2 file): `evidence/candidate-pytest.txt`, `candidate-evidence.json`. Acceptance: candidate độc lập, manifest mới mặc định chạy được, không symlink source. Verification: 81 test Graph/chart/sáu tab/fair-value đạt, hash source ứng viên khớp nhánh đích; dependency T12.

# Kế hoạch: chuyển phần Market Graph sang `update-graph` và chuẩn bị PR

Ngày lập: **02/12/2026**. Checklist: [todo.md](todo.md).

## 1. Mục tiêu và phạm vi

Tạo nhánh `update-graph` từ main mới nhất, đưa phần TV4/Market Graph và demo liên quan từ `update-graph-demo` sang, chỉnh tài liệu/đường dẫn cho đúng cấu trúc dự án, kiểm chứng rồi hướng dẫn người dùng mở PR về `main`.

Kế hoạch đã được người dùng duyệt triển khai ngày **02/12/2026**. Kết quả thực hiện ghi ở [validation.md](validation.md). Người dùng đã chọn lưu riêng tại `tasks/update-graph/{plan,todo}.md`, giữ nguyên kế hoạch còn mở ở `tasks/plan.md` và `tasks/todo.md`.

Giả định phạm vi “phần của tôi”: module TV4, UI cơ hội/Graph, kiểm thử và tài liệu phục vụ các thay đổi đó. Các sửa đổi trong app tích hợp phải giữ hành vi sáu tab, Light/Dark và phần của các thành viên khác trên main. Không đổi tên/tác giả hoặc nhận phần việc của người khác chỉ vì file được chuyển sang nhánh mới.

## 2. Hiện trạng đã kiểm tra

Các SHA dưới đây là **ref local tại lúc lập kế hoạch, trước triển khai**. Khi triển khai đã fetch lại server, xác nhận main vẫn ở `7c89d4c`; xem [biên bản](validation.md).

| Nội dung | Hiện trạng |
|---|---|
| Nhánh hiện tại | `update-graph-demo`, HEAD `03b39ca4b187c5b941c72b552496c4a0957712f2` |
| Main local | `a4a6fb6`, chậm hơn ref `origin/main` 1 commit |
| Ref `origin/main` | `7c89d4ccd475ed14dbbf44a5ca4e8054b4b8b868` |
| Quan hệ nhánh | Ref `origin/main` đã là tổ tiên của nhánh demo; đã có merge tích hợp main |
| Nhánh đích | Chưa có nhánh local `update-graph`; kiểm tra cả remote trước khi tạo |
| Working tree ban đầu | Không có tracked edit; có untracked `.codex/`, `.dsh/`, `tasks/archive/`, `tmp/` |
| Diff so với ref `origin/main` | 174 file, 24.426 dòng thêm, 182 dòng xóa; nhiều file là ảnh/log/bằng chứng |
| Nhóm source | 13 file `src/evaluation_demo/`, 4 file `src/market_graph/`, 14 file `tests/` |
| Artifact báo cáo | 5 file dưới `data/market_graph/reports/`, gồm CSV và manifest legacy |
| Tài liệu | 126 file dưới `docs/evaluation_demo/`, pipeline TV4, báo cáo chung và README |
| Môi trường Python | Có `.venv/bin/python` 3.12.3; shell hiện không có lệnh `python` |

`src/market_graph/louvain_segments.py` đang mở trong IDE nhưng **không nằm trong diff này**; không sửa chỉ vì nó xuất hiện trong open tabs.

Theo [báo cáo tích hợp hiện có](../../docs/evaluation_demo/main_integration_validation.md), bản nguồn từng đạt 208 test liên quan; full suite còn 14 lỗi setup NLP đã đối chứng với main. Đây là bằng chứng lịch sử, không phải kết quả chạy trên nhánh mới. Walkthrough với ba người không viết Graph còn mở; mặc định chuẩn bị **Draft PR** và ghi rõ giới hạn.

## 3. Cách chuyển thay đổi

1. **Chốt nguồn và nền bằng SHA sau fetch.** Không lấy main local đang cũ làm nền. Ghi lại `SOURCE_SHA`, `BASE_SHA` và merge-base trong manifest.
2. **Tạo worktree riêng từ `origin/main`.** Dùng đường dẫn còn trống, chẳng hạn `/tmp/it4930-update-graph`; giữ nguyên nhánh demo và các file untracked tại workspace hiện tại. Nhánh mới dùng đúng tên `update-graph`, không tự thêm tiền tố.
3. **Chuyển diff có chọn lọc theo danh sách file.** Không merge toàn nhánh demo hoặc cherry-pick merge commit chỉ để lấy snapshot. Không copy đè nguyên `src/` hoặc `docs/` vì có thể làm mất cập nhật main.
4. **Bảo toàn thay đổi mới trên main bằng patch ba chiều.** Mỗi nhóm tạo patch `git diff --binary MERGE_BASE SOURCE_SHA -- <danh-sách-file>` rồi `git apply --3way --index <patch>` trên nhánh đích. Nếu main chưa đổi thêm thì patch ứng với diff hiện thấy; nếu đã đổi, giải quyết conflict từng hunk. Không dùng nguyên file từ demo cho file chung khi chưa đối chiếu main.
5. **Tách phần chuyển nguyên trạng khỏi chỉnh lý.** Kiểm chứng bản kết hợp trước, sau đó sửa đường dẫn/tài liệu theo nhóm nhỏ và tạo các commit có mục đích rõ ràng. Ghi trường hợp chủ động khác snapshot nguồn.

Các lệnh tạo nền nhánh dưới đây **đã thực hiện khi triển khai**; không chạy lại phần tạo worktree nếu nhánh/đường dẫn đã tồn tại:

```bash
# Chạy tại repository gốc; chỉ tiếp tục nếu fetch thành công.
git fetch origin
git rev-parse update-graph-demo
git rev-parse origin/main
git merge-base origin/main update-graph-demo
git branch --list update-graph
git ls-remote --heads origin update-graph

# Chỉ tạo khi nhánh và đường dẫn đích chưa tồn tại.
git worktree add -b update-graph /tmp/it4930-update-graph origin/main
```

Khi có nhánh/trang làm việc trùng tên, kiểm tra nội dung rồi tiếp tục nếu đúng công việc; không reset, xóa hoặc force-push để tái sử dụng tên. Lưu kế hoạch này vào nhánh đích bằng danh sách file rõ ràng vì hai file mới chưa thuộc snapshot nguồn đã chốt.

## 4. Chọn file và chỉnh lý

| Nhóm | Hướng xử lý |
|---|---|
| `src/market_graph/{market_opportunities,market_exports,cli,gaps_and_reports}.py` | Đưa API V2/CLI/xuất báo cáo liên quan sang, giữ scoring và hợp đồng dữ liệu |
| `src/evaluation_demo/market_*.py`, template Graph, helper tương thích | Đưa đủ chuỗi import và kiểm thử; giữ giá tại nguồn, Graph bốn chế độ, lazy fragment, provenance và cache |
| `app.py`, `market_data.py`, README, báo cáo chung, test UI | Review từng hunk để giữ thay đổi main và các tab TV3/TV5/TV6/TV7/TV8 |
| 5 file báo cáo legacy | Kiểm tra bên gọi và hash trước khi quyết định mang theo; manifest và CSV phải cùng bộ, không xuất lại trên dữ liệu khác để khớp số cũ |
| Tài liệu pipeline | Đường dẫn chuẩn là `docs/market_graph/market_graph_pipeline.md`; sửa liên kết/import/lệnh còn dùng vị trí cũ |
| Ảnh, CSV mẫu, log validation | Không mặc định đưa cả 126 file. Giữ bằng chứng cần cho tài liệu/PR; mọi file bỏ khỏi PR phải được ghi lý do và mọi link còn dùng phải truy cập được |
| `tasks/pr-files.json`, `prepare_demo_candidate.py` | Rà lại manifest cũ; không coi là allowlist mới mặc định. Nếu mang công cụ sang, cập nhật mặc định/manifest đồng bộ và kiểm tra không thiếu file |
| Kế hoạch/lịch sử cũ | Không ghi đè kế hoạch còn mở. Giữ lịch sử tại nhánh nguồn; chỉ đưa tài liệu cần tham chiếu hoặc giữ liên kết permalink theo SHA |
| `.codex/`, `.dsh/`, `tmp/`, môi trường ảo, cache | Không gom vào PR bằng `git add .` |

Việc chỉnh lý tập trung vào:

- Mô tả đúng phần TV4 và điểm tích hợp, giữ ghi công thành viên; cập nhật tài liệu hiện hành đang còn mô tả TV4 tự dự đoán giá nếu có. Các đoạn lịch sử phải được đánh dấu phiên bản/thời điểm, không sửa lịch sử thành kết quả mới.
- Đường dẫn dùng từ root hoặc xác định theo `__file__`; không phụ thuộc `/home/kh0ngm1nh/...` hay `/tmp` còn sót từ phiên trước. `/tmp` làm thư mục output ví dụ là hợp lệ nếu lệnh tự tạo/cấu hình được; không thay mọi chuỗi `/tmp` một cách máy móc.
- Link Markdown sau di chuyển, lệnh CLI/Streamlit, đường dẫn input/model/output và nội dung báo cáo tổng hợp. Không đổi schema, công thức điểm, source data hoặc mô hình trong một lần dọn tài liệu.
- Không thêm tính năng Graph, huấn luyện model hoặc tối ưu hiệu năng ngoài phạm vi.

## 5. Thứ tự và điểm kiểm tra

```text
T1 inventory + allowlist + baseline
  → T2 chốt SHA + tạo update-graph từ origin/main → CP1
  → T3 API V2 → T4 adapter → T5 UI → T6 Graph
  → T7 kiểm thử tích hợp → T8 browser harness → CP2
  → T9 bundle legacy (nếu cần) → T10 tài liệu chính
  → T11 chỉnh đường dẫn + bằng chứng + manifest → CP3
  → T12 hồi quy trên nhánh mới → T13 chuẩn bị hướng dẫn PR → CP4
```

T3–T8 là **nhóm task**; từng batch cụ thể được liệt kê trong [todo.md](todo.md), tối đa 5 file/task. T11 chỉ chọn bằng chứng và ghi task bổ sung; nếu cần chuyển nhiều file bằng chứng, tạo từng task con tối đa 5 file với acceptance/verification/dependency trước khi làm. Không dùng một task chung “copy toàn bộ docs”.

Các batch phụ thuộc import được áp dụng liên tiếp; không commit hoặc tuyên bố app chạy được khi mới chuyển một phần chuỗi phụ thuộc. CP2 là mốc đầu tiên nghiệm thu đầy đủ baseline chuyển code. Không cần chạy agent song song cho việc này vì các phần chia sẻ app, manifest và hợp đồng dữ liệu.

## 6. Kiểm chứng trên nhánh mới

Dùng Python môi trường dự án; với worktree riêng, trỏ `PROJECT_PYTHON` tới đường dẫn tuyệt đối của `.venv/bin/python` đã xác định ở bước đầu. Chạy với cwd là worktree đích, không đặt `PYTHONPATH` về source nhánh demo.

```bash
# Tại root worktree update-graph, PROJECT_PYTHON đã được đặt.
"$PROJECT_PYTHON" -m pytest \
  tests/test_market_graph.py \
  tests/test_market_graph_benchmarks.py \
  tests/test_market_graph_segmentation.py \
  tests/test_market_graph_opportunities.py \
  tests/test_market_decision_data.py \
  tests/test_market_opportunity_charts.py \
  tests/test_market_graph_view.py \
  tests/test_market_graph_embed.py \
  tests/test_tv8_market_demo.py \
  tests/test_tv8_evaluation_demo.py -q
"$PROJECT_PYTHON" -m compileall -q src/market_graph src/evaluation_demo
git diff --check
git diff --cached --check
"$PROJECT_PYTHON" -m pytest -q
```

- Ghi baseline main và kết quả nhánh đích riêng. Nếu lỗi NLP còn xuất hiện, đối chiếu đúng test ID và nguyên nhân với baseline mới; không suy từ con số 14 trong báo cáo cũ, không bỏ test hoặc hạ assertion.
- Khởi chạy entry point thật `src/evaluation_demo/app.py`; dùng runner browser đã chuyển sang nhánh mới. Kiểm tra sáu tab, Light/Dark, filter/selection, CSV, Graph bốn chế độ, Laptop/Điện thoại và viewport 320–1440 px. Dùng `MARKET_BROWSER_OUTPUT` để lưu bằng chứng mới, không ghi đè kết quả lịch sử.
- Kiểm tra hash input/output bundle, schema legacy/V2, parity dữ liệu nghiệp vụ, nhãn giá tại nguồn và asset Graph hoạt động không cần CDN. Không hard-code số cơ hội theo snapshot cũ.
- Kiểm tra trên bản ứng viên/checkout độc lập: source nằm ở nhánh đích, không symlink module về nhánh demo, không phụ thuộc file untracked. Nếu input dữ liệu không đi kèm Git, mô tả cách chuẩn bị thay vì giả vờ clean checkout đã có đủ.

## 7. Hướng dẫn mở PR sau khi hoàn tất

T13 tạo `tasks/update-graph/pr-description.md` theo **diff và kết quả cuối cùng**, không dùng nguyên bản nháp cũ chứa số test/snapshot cũ. Tiêu đề gợi ý: `feat(tv4): integrate market opportunities and graph exploration`.

Khi đã review diff, commit và hoàn tất kiểm chứng:

```bash
# Chạy trên nhánh update-graph; chỉ stage các file trong allowlist.
git status --short --branch
git diff origin/main...HEAD --stat
git push -u origin update-graph
```

Trên GitHub: vào repository → **Pull requests** → **New pull request** → chọn **base: main**, **compare: update-graph** → xem **Files changed** → điền tiêu đề/mô tả → chọn **Create draft pull request** nếu walkthrough còn mở. Xem [hướng dẫn chính thức của GitHub](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

Hoặc dùng GitHub CLI sau khi đã đăng nhập:

```bash
gh pr create \
  --repo pvq-vn/it4930-ecommerce-data-intelligence \
  --base main \
  --head update-graph \
  --draft \
  --title "feat(tv4): integrate market opportunities and graph exploration" \
  --body-file tasks/update-graph/pr-description.md
```

`--body-file` đọc nội dung từ file, `--base`/`--head` chọn đúng hai nhánh và `--draft` mở bản nháp theo [tài liệu GitHub CLI](https://cli.github.com/manual/gh_pr_create).

Mô tả PR gồm hành vi mới, phạm vi TV4, cách chạy, kết quả kiểm chứng thực tế, giới hạn/baseline và walkthrough còn mở. Sau review và khi đủ điều kiện của nhóm, chuyển Ready for review rồi merge bằng phương thức repository cho phép. Nếu main đổi sau khi tạo nhánh: fetch, merge `origin/main` vào nhánh đích, xử lý conflict và chạy lại kiểm chứng bị ảnh hưởng; không force-push nhánh dùng chung. Người dùng thực hiện bước mở/merge PR theo hướng dẫn; kế hoạch này không tự mở hay merge PR.

## 8. Rủi ro và xử lý

| Rủi ro | Cách xử lý |
|---|---|
| Main local cũ hoặc remote tiến thêm | Fetch lại, chốt SHA nền, dùng patch ba chiều thay copy đè |
| “Phần của tôi” bị hiểu thành sửa mọi module | Allowlist theo chức năng TV4 và dependency; ghi riêng mọi hunk file dùng chung |
| PR quá lớn do ảnh/log/CSV ứng viên | Thống kê dung lượng, chọn bằng chứng có ích và báo cáo lý do; không mất link tài liệu |
| Manifest legacy lệch CSV hoặc snapshot | Chuyển đủ bộ hoặc giữ bản main nếu hợp lệ; kiểm hash trước khi dùng |
| Bằng chứng cũ bị nhận là test trên nhánh mới | Gắn SHA, môi trường, input fingerprint và thời điểm cho kết quả mới |
| Import thiếu module/asset không nằm trong allowlist | Kiểm chuỗi dependency và chạy bản ứng viên độc lập |
| Còn gate người thật hoặc lỗi nền | Draft PR, ghi trạng thái chính xác; không tự đóng gate |

## 9. Trạng thái review kế hoạch

- [x] Người dùng chọn vị trí lưu riêng `tasks/update-graph/`.
- [x] Lượt lập kế hoạch đã khảo sát nhánh, diff, tài liệu và lệnh kiểm chứng; kết quả triển khai được ghi riêng trong biên bản.
- [x] Người dùng review kế hoạch và yêu cầu triển khai (“thực hiện theo kế hoạch”, 02/12/2026).

Không có câu hỏi bắt buộc khác để hoàn tất kế hoạch. Giả định về phạm vi TV4 được ghi rõ; T1 sẽ lập danh sách file/hunk để kiểm chứng phạm vi trước khi chuyển.

## 10. Kết quả thực hiện

Đã triển khai theo yêu cầu người dùng. [Checklist](todo.md) được cập nhật trong lúc làm; [biên bản](validation.md) ghi kiểm chứng/baseline. [Hướng dẫn PR](pr-guide.md) và [nội dung PR](pr-description.md) đã chuẩn bị. Giữ nghiệm thu người thật mở; chưa push/mở/merge PR.

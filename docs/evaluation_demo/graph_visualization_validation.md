# Graph Demo R2 — triển khai và nghiệm thu 01/12/2026

Bản sửa sau review ngày 02/12/2026 dùng fragment trong vùng Graph và sửa tương thích tham số độ rộng. Xem [kiểm chứng mới](pr_readiness_validation.md) và [phiếu walkthrough](walkthrough_validation.md); mô tả cơ chế không dùng fragment cùng số đo bên dưới được giữ làm lịch sử R2, không mô tả bản hiện tại.

Giao diện đã được đơn giản hóa tiếp theo phản hồi người dùng: Việt hóa, bỏ giá model/Giải thích ở sản phẩm, ẩn Gap Severity và so sánh trung vị độ phủ. Xem [kiểm chứng giao diện hiện tại](plain_language_validation.md). Các kết quả R2 bên dưới là lịch sử trước lượt chỉnh này.

P0/P1 đã được triển khai theo `tasks/plan.md`, dùng kết quả Opportunity Analysis V2 hiện có. Nghiệm thu cuối **chưa đóng**: thời gian rerun toàn app chưa đạt budget và chưa có walkthrough với ba người mới. Không thay ngưỡng của plan để đánh dấu hoàn thành.

## Phạm vi và luồng dữ liệu

`snapshot + analysis + view` → adapter read-only → context/mode → đối chiếu GEXF với canonical listings → sampling → iframe vis-network. `market_graph_data.py` kiểm tra contract/nguồn và dựng payload; `market_graph_view.py` giữ lazy gate/cache/state; template giữ tương tác trong browser. Không đổi scoring, trọng số, rank V2, model, API/export schema hoặc demo thành viên khác. Không thêm dependency runtime.

- **Priority Opportunity** mặc định focus phân khúc hiện chọn, nối đúng recommendation và `display_rank` của bảng TV4. Phân khúc không có cơ hội hợp lệ → Overview cùng lựa chọn, ghi lý do và không khôi phục recommendation đã bị bộ lọc loại. Ready nhưng không có recommendation vẫn giữ Priority.
- **Market Overview** giải thích bằng chứng phân phối; **Hotspot** đọc `is_hot/hot_status/hot_score`; **Gap** dùng raw opportunity audit, giữ low-interest/insufficient/unknown. Không tính Gap hoặc coverage từ sample.
- Mặc định focus 30, exploration 75, overview 100, tối đa 180 product. Không ép đủ node. Recommendation được giữ trước, sau đó bằng chứng target/peer/community; mọi observed edge của product giữ lại đều được vẽ. Full degree/metric không đổi khi thay cap hoặc bật cạnh đề xuất.
- Cạnh observed liền, không mũi tên; opportunity đứt, có mũi tên, gắn đúng candidate/listing. Cùng canonical vẫn có thể có niêm yết thực tế và đề xuất cấu hình bổ sung. Không biến opportunity thành phân phối thực tế.
- Summary chỉ gồm Hot Score, Gap Severity, review coverage, catalog share target/peer và display rank của phân khúc. Panel giải thích nguồn/reason/novelty/Fit/components; không sao chép bảng cơ hội, bảng sản phẩm hoặc tạo KPI mới.

Lazy gate thực tế là `st.toggle` và nhánh Python thông thường. Khi off không đọc/hash/build/inline/nhúng Graph; summary dùng analysis đã có. Khi on cache theo nội dung nguồn/context và xác thực provenance. Không dùng fragment, expander-open hoặc bridge iframe → Streamlit. Tắt/bật giữ mode/focus bằng state riêng vì Streamlit dọn key của widget không còn render. Expander có thể cần mở lại sau rerun của bộ lọc parent.

Đối chiếu baseline working tree trước triển khai: 525/533 file cũ giữ nguyên; tám file thay đổi nằm trong allowlist Graph/test/tài liệu. [Scope audit](graph_browser_validation/scope-audit.json) so với baseline đã lưu, không dùng diff từ HEAD vốn chứa thay đổi cũ của người dùng. Trong `gaps_and_reports.py` chỉ sửa `export_pyvis_bipartite` (cap và nhãn median); trong `market_tab.py` chỉ wiring/khu Graph. Không reset, commit hoặc push thay đổi cũ.

## Kết quả tự động

| Kiểm chứng | Kết quả |
|---|---|
| Graph adapter/render/embed mới | 37 passed /18,19 giây; contract, metric parity, gap audit, fallback, sampling cap/determinism, stale nguồn, median≠mean, dual edges, unknown, lazy gate/state, HTML an toàn/offline |
| Graph/V2/TV4/TV8 regression hiện có | 144 passed, 23 warning Pandas từ pricing ngoài phạm vi Graph |
| Ca six-tab/hai chế độ fair value + Graph/embed, chạy lại riêng | 37 passed /63,52 giây; ca fair-value timeout trong lượt toàn repo đã đạt khi chạy lại |
| Lượt toàn repo trước tinh chỉnh cuối | 400 passed, 12 skipped, 37 subtests passed; 14 errors vì thiếu dữ liệu TV6; 1 timeout AppTest ở `simulate_sku` sau 90 giây. Không skip/sửa test hoặc sửa TV6/pricing để làm xanh |
| Browser các tab liên quan | TV6 chart rerun, fair value listing và mô phỏng SKU/SHAP đạt; không lỗi JS |
| Browser regression TV4 | 6 nhóm đạt: sáu tab/bàn phím, CSV/giá tự động, bộ lọc, biểu đồ, budget invalid/empty, zoom/pan Laptop/Smartphone ở desktop/mobile |
| Browser Graph cuối sau tối ưu | 10 nhóm đạt, bốn mode/fallback/tooltip/context, 320–1440 px; 20 chuyển off/on giữ Market Gap + focus=false, đúng một iframe/canvas, không lỗi JS hoặc request |
| CSV so với bằng chứng baseline | 4 file byte-identical; [hash và kết quả](graph_browser_validation/csv-parity.json) |

Đã thử đảo điều kiện chặn recommendation trong fallback: test `test_filtered_priority_fallback_does_not_resurrect_hidden_recommendations` bắt được lỗi; sau đó khôi phục source và chạy lại cả 37 tests đạt. Không giữ mutation hoặc sửa assertion để làm xanh.

Các file thiếu của TV6: `data/gold_v2/fact_reviews.jsonl` và `data/tv6/reviews_tv6_usable.jsonl`. Lượt toàn repo có 24 warning Pandas trong `price_prediction/models/features.py:350`. Giữ nguyên các phần này. Ca fair-value chạy riêng đạt không chứng minh toàn bộ lượt full-suite đã xanh; vẫn ghi nhận timeout thay vì xóa kết quả.

Các log thô của lượt này nằm tại `graph_browser_validation/{graph-final,full-pytest,final-focused,mutation-fallback}.log` trong môi trường kiểm chứng cũ; chúng không được Git theo dõi nên không đóng gói vào nhánh mới. Các số liệu ở đây giữ vai trò lịch sử. Xem [biên bản chuyển nhánh](../../tasks/update-graph/validation.md) cho kiểm chứng chạy lại trên `update-graph`.

Lệnh kiểm chứng chính:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -p no:cacheprovider -q \
  tests/test_market_graph_view.py tests/test_market_graph_embed.py
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -p no:cacheprovider -q \
  tests/test_market_graph.py tests/test_market_graph_opportunities.py \
  tests/test_market_decision_data.py tests/test_market_opportunity_charts.py \
  tests/test_tv8_market_demo.py tests/test_tv8_evaluation_demo.py
MARKET_TEST_URL=http://127.0.0.1:8517 NODE_PATH=/tmp/market-browser-tests/node_modules \
  node tests/browser_graph_visualization.cjs
```

Playwright 1.65.1 cài riêng tại `/tmp`, Chrome hệ thống, không sửa dependency app. Browser chặn request ngoài localhost; asset PyVis được inline và asset không nhận diện bị reject. Không chạy exporter/pipeline trên dữ liệu thật; test exporter chỉ ghi thư mục tạm.

Ảnh: [Priority desktop](graph_browser_validation/priority-desktop.png), [Gap exploration](graph_browser_validation/gap-exploration.png), [fallback](graph_browser_validation/priority-fallback.png), [320 px](graph_browser_validation/graph-320.png). Report: [Graph](graph_browser_validation/report.json), [TV4 regression](graph_browser_validation/market-regression-report.json), [tab liên quan](graph_browser_validation/related-tabs-report.json). Warning PermissionsPolicy/sandbox của iframe Streamlit được giữ trong report, không che hoặc coi là lỗi ứng dụng.

## Hiệu năng và gate còn mở

Máy kiểm tra Linux x86_64, Intel i7-8565U, 8 logical CPU; Chrome 158.0.8127.88. Snapshot `7780642f363c2f4ece15`; benchmark là khảo sát trên máy này, không suy ra khả năng production. Focus cap30 của phân khúc mặc định chỉ có 7 product hợp lệ, không thêm product cho đủ quota.

Khảo sát iframe độc lập: layout cap30/75/100/180 lần lượt khoảng 170/592/712/860 ms, không timeout. Các số layout này là lượt đo chẩn đoán, chưa phải thống kê 3 cold/10 warm browser đầy đủ.

Budget không đạt đã kích hoạt profiling Python trong phạm vi Graph. Hai tối ưu có bằng chứng: index community thay việc quét lại DataFrame; gom sources/candidate audit cho retained products thay hai lần `to_dict` mỗi node. Toàn bộ payload thực tế ở bốn cap giữ nguyên, không chỉ metrics ([parity/hash](graph_browser_validation/payload-parity.json)). cProfile ở cap180 giảm `to_dict` từ 366 xuống 8 lần; thời gian có profiler từ 5,65 xuống 0,69 giây. Giữ kiểm tra provenance, không bỏ validation để đạt số đo.

Đo nhánh Python riêng, V2 đã nạp sẵn, 3 cold/10 warm mỗi cap, memory cache Streamlit bare mode:

| Cap / mode | Cold median trước → sau (ms) | Cold max sau (ms) | Warm median / max sau (ms) |
|---|---:|---:|---:|
| 30 Priority focus (7 product) | 1.114 → 1.370 | 1.565 | 198 /211 |
| 75 Gap exploration | 2.436 → 1.600 | 1.604 | 217 /230 |
| 100 Overview | 2.792 → 1.526 | 1.550 | 229 /363 |
| 180 Overview | 3.839 → 1.521 | 1.777 | 235 /293 |

Tối ưu giữ lại vì cải thiện lớn ở 75–180 product; không tuyên bố mọi trường hợp nhanh hơn: cold focus nhỏ và warm không cải thiện trong hai lượt đo. Số này loại trừ rerun/transport/browser nên không đóng gate toàn app. Dữ liệu đo [trước](graph_browser_validation/before-component-benchmark.json)/[sau](graph_browser_validation/component-benchmark.json), profile [trước](graph_browser_validation/before-profile.txt)/[sau](graph_browser_validation/profile.txt). Chạy lại độc lập, không đồng thời pytest/browser:

```bash
PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  tests/benchmark_graph_visualization.py --output /tmp/graph-python-benchmark
```

Benchmark ghi vào thư mục riêng, không ghi nguồn hoặc chạy pipeline. Python 3.12.3, Streamlit 1.67.0, Pandas 3.1.1, NetworkX 3.7; asset vis-network 9.1.2 đi kèm PyVis.

Thời gian bật Graph trong Streamlit bao gồm rerun cả sáu tab, kiểm tra nguồn, truyền HTML và layout. Lượt browser cuối mở đầu 7,63 giây (Priority focus), 10 warm ở Gap exploration/FPT/Smartphone cap75 có median 7,19 giây/max 7,81 giây; layout đầu 232 ms, không timeout. Đây là một lần mở đầu và 10 warm, chưa đủ ba cold browser. Mục tiêu cold≤3s/warm≤1s chưa đạt. Không coi tốc độ canvas hoặc nhánh Python dưới một giây là đạt gate tương tác toàn app. Giữ **GB-E mở**; cần đo tách rerun/validation/cache/transport trước tối ưu tiếp. Không đổi cơ chế sáu tab hoặc scoring để đạt số đo. Benchmark heap/GC/FPS sâu và input5k–10k không được triển khai mặc định.

Các việc nghiệm thu còn lại:

- Đạt budget cơ bản trên môi trường demo xác định; đủ 3 cold/10 warm, baseline warm TV4 để so mức tăng≤10%, search/click≤100ms. Không công bố p95 với dưới 20 warm samples.
- Walkthrough ít nhất ba người không viết Graph: 30 giây phân biệt observed/opportunity, 60 giây giải thích gap chưa actionable, hai phút truy recommendation về market/listing. Chưa có bằng chứng người dùng thật thì chưa đánh dấu đạt.
- Nếu cần kết luận regression toàn repo xanh, bổ sung đúng dữ liệu TV6 và điều tra timeout fair-value trong phạm vi công việc tương ứng; không mở rộng Graph sang demo của thành viên khác.

## Walkthrough Graph ba phút

1. Bật Graph ở Priority focus. Đọc summary, chọn một recommendation, giải thích retailer nguồn và cạnh đề xuất tới target. Mở Fit/components/listing khi cần chứng minh lý do.
2. Sang Hotspot: giải thích review là proxy mức quan tâm tích lũy, coverage và hot status. Sang Gap: phân biệt thiếu phủ danh mục với gap đủ điều kiện hành động.
3. Dùng Overview/exploration để đặt ví dụ vào bối cảnh; thay cap/focus chứng minh score/gap không đổi. Quay về bảng sản phẩm/CSV hiện có cho danh sách đầy đủ. Nếu thiếu cơ hội hợp lệ, dùng fallback có lý do, không bịa case.

Grouping, minimap, export ảnh và layout nâng cao GB14a–d giữ ngoài phạm vi. Người trình bày review trước commit/merge/publish; không tự commit toàn bộ working tree đang có thay đổi cũ.

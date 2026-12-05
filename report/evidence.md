# Nguyên liệu báo cáo — Module Market Graph V2 (TV4)

## E0. Phạm vi, phiên bản và quy ước bằng chứng

- Ngày kiểm tra: **02/12/2026**, múi giờ Asia/Ho_Chi_Minh. Repository ở nhánh `latex-report`, HEAD `5b8d0e70885cd963a78960910261b1f0aeb1f15a`.
- Trọng tâm theo yêu cầu: **Opportunity Analysis V2** trong `src/market_graph/`, cùng phần tích hợp Graph/cơ hội trong `src/evaluation_demo/`. Pipeline chuẩn hóa, benchmark, entity resolution và Louvain là nền tạo đầu vào V2. Không phân tích thành quả riêng của crawler, EDA, NLP, định giá hoặc kiểm toán bất thường.
- Đây là **nguyên liệu và sổ bằng chứng**, chưa phải chương báo cáo hoàn chỉnh. Không sửa các tệp LaTeX.
- **Code** chứng minh chức năng đã cài đặt; **tính lại** là phép đọc/chạy API trên artifact đang có; **lịch sử** là kết quả lưu trong tài liệu/log trước lượt kiểm tra này; **diễn giải kỹ thuật** là nhận xét từ cấu trúc code, không thay cho phát biểu của tác giả về động cơ lựa chọn.
- Snapshot V2 tính lại từ SHA-256 của bảy input: **`f51707f9cb1c0101485f`**. Đây là định danh nội dung, không phải ngày khảo sát hoặc phiên bản model.

Nguồn định hướng: [README — phân công TV4](../README.md), [pipeline kỹ thuật, đặc biệt §8](../docs/market_graph/market_graph_pipeline.md), [hướng dẫn demo hiện tại](../src/evaluation_demo/README.md), [biên bản chuyển nhánh ngày 02/12](../docs/evaluation_demo/update_graph_validation.md). README gán TV4 cho Nguyễn Chính Minh — 202416293; phân công này không chứng minh tác quyền từng dòng code tích hợp.

## E1. Bài toán và các chức năng thực tế

**Bài toán:** từ catalog laptop/smartphone của năm nhà bán lẻ, tìm phân khúc có mức quan tâm tương đối cao, diễn giải khoảng trống theo đối tượng và đưa ra cấu hình quan sát được để cân nhắc bổ sung. Các tên seller chuẩn: `CellphoneS`, `FPT`, `Hoàng Hà`, `TGDĐ`, `Viettel`.

| Chức năng | Trạng thái và phạm vi | Bằng chứng source/test |
|---|---|---|
| Chuẩn hóa tên dòng máy, hãng, CPU, RAM, storage, GPU, màn hình | Đã có DeepSeek JSON, Pydantic, cache, gom yêu cầu trùng và retry; không gọi lại API trong lượt này | [llm_clean.py](../src/market_graph/llm_clean.py): `CleanedSpecBatch`, `call_deepseek_batch`, `run_step1`; [test nền graph](../tests/test_market_graph.py) |
| Trích xuất và ghép benchmark | Đã có parser snapshot HTML Notebookcheck, đối sánh có phương pháp/confidence; điểm thiếu được giữ riêng | [benchmark_extract.py](../src/market_graph/benchmark_extract.py), [laptop_benchmark_match.py](../src/market_graph/laptop_benchmark_match.py), [smartphone_benchmark_match.py](../src/market_graph/smartphone_benchmark_match.py); [test benchmark](../tests/test_market_graph_benchmarks.py) |
| Hợp nhất listing và phân tích cạnh tranh | Đã có canonical ID, graph hai phía, Jaccard, độ phủ và chỉ số vị thế giá theo ngành | [bipartite_graph.py](../src/market_graph/bipartite_graph.py): `resolve_canonical_products`, `build_bipartite_graph`, `compute_jaccard_matrix`, `compute_retailer_degree_stats` |
| Phân khúc sản phẩm | Đã có graph tương đồng benchmark/giá, Louvain theo ngành, chọn resolution và nhãn phân khúc | [perf_scores.py](../src/market_graph/perf_scores.py), [louvain_segments.py](../src/market_graph/louvain_segments.py); [test segmentation](../tests/test_market_graph_segmentation.py) |
| Hồ sơ bằng chứng V2 | Đã có join exact ID/crosswalk, cấu hình trước imputation, review có missingness, benchmark khớp phần cứng | [market_opportunities.py](../src/market_graph/market_opportunities.py): `listing_profiles`, `evidence_profiles` |
| Đo mức quan tâm/hot V2 | Đã có chuẩn hóa review theo seller/ngành, khử trùng model, cohort và trạng thái thiếu bằng chứng | Cùng tệp: `_source_model_reviews`, `_model_signals`, `market_profiles`; [test V2](../tests/test_market_graph_opportunities.py) |
| Khoảng trống V2 | Đã có hai audience: `retailer` và `individual`; blind spot, underrepresented, scarcity; giữ gap chưa actionable để audit | Cùng tệp: `_context_target`, `context_opportunities` |
| Đề xuất mẫu máy V2 | Đã có fit theo thành phần, độ phủ bằng chứng, novelty, lọc ngân sách, tối đa K model/cơ hội và lời giải thích | Cùng tệp: `_fit_references`, `_scored_candidate`, `analyze_markets` |
| API/CLI và bundle V2 | Đã có API thuần trả bốn DataFrame; CLI `opportunities`; schema 2 có hash/config/filter/counts | [cli.py](../src/market_graph/cli.py), [market_exports.py](../src/market_graph/market_exports.py): `export_market_analysis` |
| Demo cơ hội | Đã tích hợp audience retailer, bộ lọc, bảng ưu tiên, giá tại nguồn, CSV, bản đồ và biểu đồ giải thích | [market_decision_data.py](../src/evaluation_demo/market_decision_data.py), [market_tab.py](../src/evaluation_demo/market_tab.py), [market_charts.py](../src/evaluation_demo/market_charts.py) |
| Graph tương tác | Đã có bốn mode, sampling, đối chiếu nguồn, cạnh đang bán/cạnh đề xuất, tìm kiếm, zoom, reset và tải khi bật | [market_graph_data.py](../src/evaluation_demo/market_graph_data.py), [market_graph_view.py](../src/evaluation_demo/market_graph_view.py), [template](../src/evaluation_demo/templates/market_graph.html), [test view](../tests/test_market_graph_view.py) |
| Bàn giao đặc trưng không đọc giá | Đã có whitelist, nguồn spec trước imputation, kiểm tra bất biến khi đổi giá; là giao diện với thành viên khác | [bipartite_graph.py](../src/market_graph/bipartite_graph.py): `build_price_free_handoff`; [test handoff](../tests/test_market_graph.py) |

**Ranh giới phiên bản:** `gaps_and_reports.py::detect_structural_holes` và `market_exports.py::export_opportunities` vẫn tồn tại cho legacy/schema 1. `run-all` chạy nền → Step 4 legacy → handoff, **không tự chạy phân tích V2**. V2 phải gọi `opportunities` hoặc `analyze_markets`. Demo hiện tại gọi V2 trong bộ nhớ; không lấy CSV schema 1 làm kết quả V2.

## E2. Kiến trúc và hợp đồng dữ liệu V2

```mermaid
flowchart TD
    A[Listing đã tiền xử lý] --> B[LLM chuẩn hóa và benchmark]
    B --> C[Entity resolution và graph nhà bán lẻ - canonical]
    C --> D[Graph tương đồng và phân khúc Louvain]
    D --> S[canonical_products_segmented.csv]
    C --> L[canonical_listings.jsonl]
    B --> K[Benchmark laptop và smartphone]
    O[products_cleaned.jsonl: cấu hình trước imputation] --> E[evidence_profiles]
    P[products_processed.jsonl và crosswalk] --> E
    L --> E
    K --> E
    S --> M[market_profiles: quan tâm và hot]
    E --> M
    M --> G[context_opportunities: retailer hoặc individual]
    E --> G
    G --> R[Fit, novelty, ngân sách và Top K]
    R --> X[Bốn bảng kết quả MarketAnalysis]
    X --> F[Exporter schema 2 và manifest]
    X --> U[Demo retailer và Graph có kiểm tra nguồn]
```

### Bảy input bắt buộc của exporter V2

| Đường dẫn | Vai trò |
|---|---|
| [canonical_products_segmented.csv](../data/market_graph/canonical_products_segmented.csv) | Canonical → category/community/segment và giá tham chiếu; mỗi canonical duy nhất |
| [canonical_listings.jsonl](../data/market_graph/canonical_listings.jsonl) | Quan hệ listing → canonical; cấu hình graph có thể đã impute |
| [laptop_benchmarks.jsonl](../data/market_graph/laptop_benchmarks.jsonl) | Điểm CPU/GPU, phương pháp ghép và confidence của listing laptop |
| [smartphone_benchmarks.jsonl](../data/market_graph/smartphone_benchmarks.jsonl) | Điểm CPU, metric và confidence của listing smartphone |
| [products_cleaned.jsonl](../data/processed/products_cleaned.jsonl) | Cấu hình/giá quan sát trước bước imputation theo giá; không tráo với canonical listing |
| [products_processed.jsonl](../data/processed/products_processed.jsonl) | Review có trạng thái thiếu và các trường bổ sung |
| [listing_id_crosswalk.csv](../data/processed/listing_id_crosswalk.csv) | Ánh xạ ID cleaned → processed; không ghép bằng tên gần đúng |

`listing_profiles` bảo toàn cấu hình/giá từ cùng một listing gốc, gắn canonical qua graph và processed qua ID/crosswalk. Missing/ambiguous có trạng thái riêng; `imputed_fields` ghi khác biệt với bản graph. `evidence_profiles` chỉ sử dụng benchmark nếu phần cứng trùng với cấu hình gốc, lineage hợp lệ, confidence high/medium và điểm/metric hợp lệ. **Lineage verified chỉ xác nhận ghép nối theo quy tắc, không chứng minh thông số/LLM đúng với sản phẩm thật.**

API chính: `analyze_markets(segmented, profiles, *, audience, target_retailer=None, category=None, price_min=None, price_max=None, top_k=5, config=None, snapshot_id='snapshot')`. Kết quả `MarketAnalysis` gồm `markets`, `opportunities`, `candidates`, `recommendations`, `config`, `snapshot_id`. API không đọc model định giá, không ghi CSV và không sửa DataFrame đầu vào.

- `markets`: toàn bộ phân khúc của ngành chọn, kể cả thiếu tín hiệu; ở API bảng này chưa bị lọc ngân sách.
- `opportunities`: các dòng hot/gap theo context, gồm cả gap chưa đủ điều kiện; lọc theo giao dải giá phân khúc với ngân sách.
- `candidates`: các listing được chấm cho cơ hội `ready`, có cả bị loại/chờ xác minh/đã có; một listing có thể lặp ở nhiều cơ hội.
- `recommendations`: tập con eligible, tối đa K model khác nhau **trong mỗi cơ hội**. Không bảo đảm duy nhất model trên toàn bảng.

Exporter xuất `market_segments.csv`, `market_opportunities.csv`, `product_candidates.csv`, `product_recommendations.csv`, `market_opportunities_report.md`, `market_opportunities_manifest.json`. Thư mục mặc định: `data/market_graph/reports/opportunity_analysis/`; không được ghi đè thư mục legacy `reports/`. Hash input/config được kiểm lại trước công bố, staging từng tệp và manifest ghi cuối. **Không phải giao dịch nguyên tử cả thư mục**; bên đọc phải đối chiếu hash. CSV escape text có thể thành công thức bảng tính. Nguồn: [market_exports.py](../src/market_graph/market_exports.py), các test `test_v2_export_manifest_roundtrip_and_does_not_touch_legacy`, `test_v2_config_mutation_during_analysis_does_not_publish_bundle`, `test_v2_csv_text_cannot_be_interpreted_as_formula`.

## E3. Phương pháp tạo phân khúc nền

### E3.1. Chuẩn hóa và đồng nhất thực thể

- LLM dùng `deepseek-chat` qua OpenAI SDK với endpoint DeepSeek, `temperature=0`, JSON object rồi kiểm tra Pydantic. Cache theo hash của tên/raw specs/brand/category, batch mặc định 25, tối đa bốn lần thử với backoff. Loại listing giá thiếu/không dương và category `other`. Đây là trích xuất thông số, không phải LLM sinh đề xuất kinh doanh.
- Canonical hash dùng bảy trường đã chuẩn hóa: hãng, model, CPU, RAM, storage, GPU, màn hình; SHA-256 lấy 16 ký tự đầu. Smartphone bỏ GPU trong hash vì gắn với SoC. Category được tách trong quá trình resolution.
- Điền khuyết chỉ từ cùng category/brand/model, `abs(donor_price-price)/min(donor_price,price) ≤ 0,10`, phần cứng đã biết không xung đột và giá trị cần điền là duy nhất trong tập donor hợp lệ. Đây là ngưỡng 10% so với giá thấp hơn, không phải giá đích cố định.
- Nếu có RAM/storage/GPU/màn hình cụ thể thì không tách cùng cấu hình chỉ vì giảm giá sâu; chỉ nhóm thiếu toàn bộ các thông số đó mới chia theo `(max_price-min_price)/min_price ≤ 20%`.
- Graph hai phía có đỉnh retailer và canonical; cạnh lưu `price_min`, `price_median`, `listing_count`. Degree=1 chỉ nghĩa **ghi nhận ở một seller trong dữ liệu**, không chứng minh hợp đồng phân phối độc quyền.
- Jaccard giữa hai seller: `|P1 ∩ P2| / |P1 ∪ P2|`, tập P là canonical cùng ngành sau sàn phân tích. Giá sàn: laptop 3 triệu, smartphone 1 triệu; canonical đầy đủ được giữ riêng để truy nguyên.

Nguồn: [llm_clean.py](../src/market_graph/llm_clean.py), [bipartite_graph.py](../src/market_graph/bipartite_graph.py). Docstring đầu `bipartite_graph.py` vẫn mô tả hash ba trường và tách giá chung; thân hàm hiện tại mới là bằng chứng áp dụng.

### E3.2. Benchmark và graph sản phẩm–sản phẩm

- Parser đọc snapshot Notebookcheck cục bộ, không scrape lại website khi phân tích V2. Laptop dùng Perf. Rating CPU/GPU. Smartphone ưu tiên Geekbench 5 multi; nếu thiếu dùng Geekbench 4 multi × **0,2475**, giữ tên metric quy đổi riêng. Không dùng PassMark làm thang khoảng cách chung.
- Tính lại trên CSV phone: 198 chip có cả GB4/GB5, median tỷ số GB5/GB4 = **0,247558**, Pearson r = **0,965878**. Đây là thống kê mô tả trên snapshot, không phải đánh giá sai số quy đổi trên tập kiểm thử độc lập.
- `perf_scores.py` gom median benchmark listing về canonical; CPU thiếu có thể dùng median cùng category/tier khi có ít nhất ba điểm đã biết; min–max normalize theo ngành. Nguồn điểm được ghi `listing_median`, `tier_median`, `missing`.
- Cạnh benchmark: giá lệch `(pmax-pmin)/pmin ≤ 0,20`; CPU lệch `|a-b|/max(a,b) ≤ 0,15` trên **`cpu_perf_score` trước min–max**, sau gộp trung vị hoặc điền khuyết. `_perf_edges` dùng riêng `cpu_perf_norm` để tính `cpu_sim`, không dùng norm cho ngưỡng 15%. Laptop kiểm tra GPU tương tự trên `gpu_perf_score` khi có đủ điểm hai phía. GPU rời không nối với phía không được phân loại là GPU rời. Thiếu CPU có fallback cùng hãng dựa tier/RAM; đây không phải toàn bộ cạnh đều có benchmark trực tiếp.
- Trọng số cạnh: `w = 0,5 × price_sim + 0,5 × spec_sim`; `price_sim=min_price/max_price`; CPU/GPU dùng `1-|norm_i-norm_j|`. Nếu đủ GPU, `spec_sim=0,7×cpu_sim+0,3×gpu_sim`, nếu không dùng CPU. Sort theo giá + `numpy.searchsorted` giới hạn cặp trong cửa sổ giá; trường hợp xấu vẫn có thể nhiều cặp bậc hai.
- Louvain dùng `nx.community.louvain_communities(weight='weight', seed=42)`. Auto thử resolution `{1, 1.5, 2, 2.5}`, ưu tiên nhiều cụm ≥5 sản phẩm và hạn chế cụm lớn nhất, không phải grid search theo nhãn chuẩn hoặc chọn modularity cao nhất giữa mọi resolution.
- Cộng đồng có ≥3 node giữ riêng; cộng đồng nhỏ hơn được gom vào nhãn `niche` theo ngành/dải giá. Vì vậy số dòng phân khúc cuối không đồng nghĩa số cộng đồng Louvain thô. Chưa kiểm chứng độ ổn định qua nhiều seed/snapshot.

Nguồn: [benchmark_extract.py](../src/market_graph/benchmark_extract.py): `parse_phone_cpu_benchmarks`; [perf_scores.py](../src/market_graph/perf_scores.py): `enrich_perf_scores`; [louvain_segments.py](../src/market_graph/louvain_segments.py): `_perf_edges`, `_select_resolution`, `detect_louvain_segments`.

**Phân biệt cần giữ:** tầng graph nền có thể dùng điểm imputed và so điểm smartphone quy đổi trên cùng trục số. Tầng fit V2 chỉ nhận benchmark đã xác minh trên phần cứng gốc, không dùng tier-imputed làm bằng chứng trực tiếp và không trộn các tên metric trong một component.

## E4. Thuật toán Opportunity Analysis V2

### E4.1. Chuẩn hóa tín hiệu quan tâm và xác định hot

1. Chỉ dùng lineage `verified`, hãng/model có tên và review quan sát không âm từ processed. Review thiếu là NA, khác 0 thật; nếu cleaned và processed khác nhau thì giữ `source_disagreement`, dùng processed cho tín hiệu.
2. Định danh model = `category|brand|model_clean`. Trong mỗi seller/category/model, lấy **max review**, không cộng các biến thể.
3. Seller/ngành cần ít nhất **5 model có review quan sát** để đủ source cohort. Trong nhóm này, review dương được xếp percentile `rank(method='average', pct=True) ×100` **trên các model review dương**; review 0 có signal 0.
4. Model interest là trung bình signal qua các seller đủ cohort; market `interest_index` là trung bình interest của các model có tín hiệu trong market. `review_coverage = số model có signal / số model trong market`.
5. Market đủ điều kiện khi có ≥5 model, ≥3 model review dương và coverage ≥0,50. Trong từng ngành cần ≥4 market đủ điều kiện. Nếu interest toàn cohort bằng nhau trả `undifferentiated`, giữ `hot_score=None` và `is_hot=False` cho cả nhóm; không áp công thức phân vị rồi gắn cờ hot. Nếu thiếu market trả `insufficient_market_cohort`; thiếu bằng chứng trả `insufficient_evidence`.
6. `hot_score` là percentile interest giữa các market đủ điều kiện cùng ngành, thang 0–100. `is_hot = hot_score ≥75 AND interest_index>0` khi `hot_status='ready'`.

Nguồn: [market_opportunities.py](../src/market_graph/market_opportunities.py): `_source_model_reviews`, `_model_signals`, `market_profiles`, `DEFAULT_ANALYSIS_CONFIG`; [test V2](../tests/test_market_graph_opportunities.py): nhóm `test_hot_*`, `test_small_source_cohort_is_explicit_in_market_evidence`.

**Diễn giải:** hot là mức quan tâm tương đối từ review tích lũy trong snapshot. Không phải số bán, tốc độ tăng trưởng, xác suất bán được hoặc dự báo “hot hôm nay”. Các biến thể không làm tăng tín hiệu bằng phép cộng nhưng model vẫn có thể thuộc nhiều community cấu hình khác nhau.

### E4.2. Khoảng trống theo đối tượng

**Retailer:** với thị trường c và nhà bán lẻ r:

```text
share(r,c) = số model khác nhau của r trong c / số model khác nhau của r trong toàn ngành
peer_share(c) = median share của các đối thủ có catalog ngành đó
blind_spot = share == 0 và market có ít nhất 5 model
underrepresented = 0 < share < 0,5 × peer_share
severity = 1 nếu blind_spot; 1 - share/peer_share nếu underrepresented; 0 nếu không
actionable_gap = (blind_spot hoặc underrepresented) và is_hot và coverage ngành target đã biết
gap_score = hot_score × severity, chỉ khi actionable
```

Median đối thủ bằng 0 không tạo underrepresentation. Target không có catalog ngành trả `unknown_coverage`, không được suy thành blind spot. Mẫu số là toàn catalog ngành của seller, không phải catalog đã lọc ngân sách hoặc số canonical. `gap_severity` chặn trong [0,1].

**Individual:** không nhận target; gap actionable khi hot và (`model_count ≤ median model_count của cohort ready cùng ngành` **hoặc** `retailer_count ≤2`).

```text
scarcity = [(1-model_count/max_model_count) + (1-retailer_count/số seller có catalog ngành)] / 2
gap_score = hot_score × scarcity, chỉ khi actionable
```

`max_model_count` lấy từ cohort ready cùng ngành. Các chỉ số này là heuristic trên catalog quan sát, chưa hiệu chỉnh theo tồn kho, giá nhập, doanh thu hoặc lợi nhuận. Hot và gap là hai loại opportunity; cùng market có thể sinh cả hai dòng. Gap lạnh/thiếu dữ liệu vẫn được giữ với lý do audit. Nguồn: `context_opportunities` trong [market_opportunities.py](../src/market_graph/market_opportunities.py).

### E4.3. Cấu hình đề xuất, fit và xếp hạng

- Pool lấy listing thuộc canonical/community, không ghép CPU/RAM của dòng này với giá dòng khác. Hard gate yêu cầu lineage verified, brand/model/CPU hợp lệ, RAM/storage dương, giá quan sát hợp lệ và trong dải giá phân khúc/ngân sách.
- Kiểm tra sự hiện diện của model/cấu hình tại target bằng **toàn catalog**, kể cả ngoài community/ngân sách. Novelty có `eligible_new_model`, `eligible_new_configuration`, `already_present`, `needs_verification`; cá nhân dùng `representative`, novelty `not_applicable`.
- `configuration_key` của novelty gồm CPU/RAM/storage, cộng GPU cho laptop; màn hình chưa nằm trong khóa này dù có mặt trong canonical hash. Không mô tả novelty là so sánh toàn bộ thuộc tính sản phẩm.
- Giá tham chiếu là median giá canonical trong market. RAM/storage lấy median cấu hình quan sát đã khử trùng; CPU/GPU lấy median trong metric có độ phủ cấu hình cao nhất, tie theo tên metric; GPU tách nhóm integrated/discrete.

| Component | Laptop | Smartphone |
|---|---:|---:|
| Giá | 0,30 | 0,35 |
| CPU | 0,30 | 0,35 |
| GPU | 0,15 | Không áp dụng |
| RAM | 0,15 | 0,15 |
| Storage | 0,10 | 0,15 |

```text
component_fit = min(value, reference) / max(value, reference), khi cả hai dương và có bằng chứng
coverage = tổng trọng số các component có fit
fit_score = 100 × tổng(weight × component_fit) / coverage
```

CPU phải có fit trên benchmark hợp lệ/cùng metric; `coverage ≥0,70` và `fit_score ≥70` mới có thể thành đề xuất. Thiếu component để NA, không tự điền; GPU laptop thiếu vẫn có thể đủ coverage. **Fit đo gần cấu hình tham chiếu**, nên không phải “càng mạnh càng tốt”, độ chính xác model hay xác suất thành công. Coverage là tổng trọng số có bằng chứng, không phải confidence xác suất.

Xếp theo fit giảm dần → coverage giảm dần → model interest giảm dần → ưu tiên model mới khi bằng các điểm trên → candidate ID. Lọc ngân sách trước chọn biến thể tốt nhất/model; tối đa K model/cơ hội, không ép đủ K. Thống kê quan tâm, cohort và catalog share tính **trước** bộ lọc category/ngân sách. Nguồn: `_fit_references`, `_scored_candidate`, `analyze_markets` trong [market_opportunities.py](../src/market_graph/market_opportunities.py); các test `test_fit_*`, `test_existing_model_anywhere_and_incomplete_target_configuration`, `test_price_filtered_pool_can_choose_another_configuration` trong [test V2](../tests/test_market_graph_opportunities.py).

## E5. Demo và Graph giải thích kết quả V2

- UI chọn target/ngành/ngân sách/loại cơ hội/Top K (3, 5, 10). API có cả hai audience nhưng UI hiện chỉ gọi `audience='retailer'`.
- `market_view` chỉ đưa cơ hội ready lên bảng ưu tiên, gộp trùng hot/gap của cùng market và ưu tiên gap actionable. Do đó số lượt đề xuất của UI có thể thấp hơn export API chứa cả hot và gap; không trộn hai mẫu số này.
- Bảng sản phẩm hiển thị **giá tại nguồn**, seller, cấu hình, fit và novelty. Không gọi `cached_prices` trong luồng render hiện tại. Helper định giá cũ còn tồn tại để tương thích; CSV giữ cột giá model trống với `pricing_status=not_estimated`. Không ghi “V2 đang tự dùng LightGBM để gợi ý giá nhập”.
- Bản đồ: X=số model, Y=`hot_score`, kích thước=số seller; target thay màu actionable, không đổi chỉ số thị trường toàn ngành. NA bị tách khỏi bản đồ, không ép về 0. Heatmap dùng share model; scatter dùng CPU verified cùng metric.
- Graph có `Priority Opportunity`, `Market Overview`, `Market Hotspot`, `Market Gap`; nhãn hiển thị tiếng Việt. Priority dùng đúng kết quả bảng ưu tiên; fallback Overview có lý do; Gap giữ cả gap chưa actionable để giải thích.
- Đối chiếu GEXF với toàn bộ canonical listing **trước sampling**: cùng tập canonical/ngành, đúng retailer-product, số listing, median/min giá và hash. Không dùng sample để tính lại hot/gap/degree.
- Mặc định focus 30, exploration 75, overview 100 product, tối đa 180. Giữ cấu hình/đề xuất ưu tiên rồi bằng chứng phân phối; mẫu có thể không đủ cap. Mỗi product giữ tất cả cạnh observed của nó. Cạnh observed liền, cạnh opportunity đứt có mũi tên; hai quan hệ có thể cùng tồn tại cho một canonical khi đề xuất biến thể bổ sung.
- Lazy toggle tắt thì không đọc/hash/build/nhúng tài nguyên Graph; `st.fragment` giới hạn rerun từ widget Graph. Cache theo nội dung/context; asset vis-network local qua PyVis, không phụ thuộc CDN. Browser hỗ trợ tìm kiếm trong mẫu, chọn node/edge, zoom/reset và danh sách quan hệ.

Nguồn: [market_tab.py](../src/evaluation_demo/market_tab.py), [market_decision_data.py](../src/evaluation_demo/market_decision_data.py), [market_charts.py](../src/evaluation_demo/market_charts.py), [market_graph_data.py](../src/evaluation_demo/market_graph_data.py), [market_graph_view.py](../src/evaluation_demo/market_graph_view.py), [market_graph_embed.py](../src/evaluation_demo/market_graph_embed.py), [template](../src/evaluation_demo/templates/market_graph.html). Kiểm thử: [decision data](../tests/test_market_decision_data.py), [charts](../tests/test_market_opportunity_charts.py), [Graph view](../tests/test_market_graph_view.py), [asset embed](../tests/test_market_graph_embed.py), [demo](../tests/test_tv8_market_demo.py).

## E6. Công nghệ và lý do lựa chọn có thể trình bày

| Lựa chọn | Cơ sở trong repository và diễn giải | Giới hạn phát biểu |
|---|---|---|
| Python + pandas/NumPy | Code xử lý JSONL/CSV, groupby/join có validate, percentile và cửa sổ giá vector hóa. Diễn giải: phù hợp pipeline phân tích bảng và đồ thị trong cùng môi trường | Chưa có so sánh định lượng với stack khác |
| DeepSeek + schema Pydantic + cache | Pipeline mô tả vấn đề tên đa sàn không thống nhất; prompt/spec batch có schema, dedup/cache tránh gọi lại cùng đầu vào | Không có benchmark chất lượng/chi phí để kết luận tốt nhất; temperature=0 không bảo đảm tái lập dịch vụ tuyệt đối |
| SHA-256 + luật phần cứng | Tạo ID cấu hình nhất quán, tách biến thể và giữ khả năng truy nguyên; luật giá chỉ dùng khi thiếu cấu hình | Hash không tự sửa sai tên hoặc chứng minh entity resolution chính xác |
| Benchmark độc lập thay cho tên tier đơn thuần | Graph mặc định nối xuyên hãng theo hiệu năng; legacy cùng hãng/tier còn làm fallback/đối chứng | Benchmark khác thiết bị/điều kiện; có alias low confidence và chuyển GB4→GB5 |
| NetworkX + Louvain | Graph hai phía và graph tương đồng có trọng số; gọi Louvain có seed và auto resolution. Diễn giải: không phải đặt trước số cụm như K-means | Chưa có so sánh với Leiden/K-means hoặc nhãn chuẩn; chọn resolution là heuristic |
| Review chuẩn hóa theo nguồn, khử trùng model | V2 tránh cộng review nhiều biến thể và lệch quy mô giữa seller; giữ missing/0/cohort riêng | Chưa chứng minh tương quan với nhu cầu mua thực tế |
| Fit theo thành phần + hard gate | Mỗi gợi ý có component/reference/weight/nguồn, tính lại được; cho phép từ chối đề xuất khi thiếu bằng chứng | Trọng số/ngưỡng chưa được học hoặc tối ưu kinh doanh |
| JSONL/CSV/GEXF + manifest SHA-256 | Phân tách compute/file/UI, giữ contract legacy/V2; hash hỗ trợ phát hiện bundle cũ hoặc thay đổi input | Hash bảo đảm nội dung khớp, không xác nhận dữ liệu thực tế đúng; chưa là kho dữ liệu có version đầy đủ |
| Streamlit + Altair + PyVis/vis-network local | Có dashboard cùng hệ dự án, chart theo dữ liệu, Graph tương tác; lazy/cache/fragment giảm công việc khi thao tác Graph | Chưa có đánh giá khả dụng người dùng thật; chưa phải kiểm thử tải production |

Các lý do mô tả trong pipeline là ý định thiết kế đã ghi nhận; phần “diễn giải” ở bảng là phân tích code của lượt khảo sát, chưa có ADR hoặc xác nhận tác giả về toàn bộ phương án đã cân nhắc. Dependency khai báo tại [requirements.txt](../requirements.txt). Runtime đo được: Python 3.12.3, pandas 3.1.1, NumPy 2.5.4, NetworkX 3.7, PyVis **0.3.2**, Pydantic 2.14.3, OpenAI SDK 3.49.0, Streamlit 1.67.0, pytest 9.2.0. **vis-network 9.1.2 là asset JS, không phải phiên bản package PyVis.** Requirements chủ yếu dùng cận dưới, chưa khóa chính xác môi trường.

## E7. Kết quả trên artifact hiện tại — tính lại ngày 02/12/2026

### E7.1. Quy mô đầu vào và phân khúc nền

| Đơn vị đếm | Laptop | Smartphone | Tổng |
|---|---:|---:|---:|
| Listing `products_llm_cleaned`/`canonical_listings` | 4.051 | 4.323 | 8.374 |
| Canonical đầy đủ | 2.906 | 1.508 | 4.414 |
| Canonical sau sàn phân tích, đầu vào segmented V2 | 2.902 | 1.392 | 4.294 |
| Phân khúc cuối, kể cả niche | 27 | 36 | 63 |
| Resolution lưu trong `louvain_segments.csv` | 2,5 | 2,5 | — |

Nguồn: [canonical_products.csv](../data/market_graph/canonical_products.csv), [canonical_products_segmented.csv](../data/market_graph/canonical_products_segmented.csv), [louvain_segments.csv](../data/market_graph/louvain_segments.csv), [canonical_listings.jsonl](../data/market_graph/canonical_listings.jsonl). Sàn loại 4 canonical laptop và 116 canonical smartphone; không gọi đây là số listing bị loại.

Snapshot benchmark có 1.267 CPU laptop, 251 GPU, 549 CPU phone; phone có 249 GB5 trực tiếp, 76 GB4 quy đổi và 224 chưa có score chung. Trên listing benchmark: laptop 3.538/4.051 có CPU Perf. Rating, 2.128/4.051 có GPU Perf. Rating; smartphone 2.735/4.323 có CPU score/rating. Đây là **có điểm trong artifact**, chưa qua gate xác minh V2.

Trên 4.294 canonical segmented, nguồn CPU: laptop `listing_median=2.533`, `tier_median=208`, `missing=161`; smartphone lần lượt `1.007`, `115`, `270`. GPU laptop `listing_median=1.811`, `missing=1.091`. Nguồn: các CSV benchmark và cột source trong segmented; không gộp điểm imputed vào độ phủ benchmark trực tiếp.

### E7.2. Chất lượng hồ sơ bằng chứng V2

Tính bằng `evidence_profiles` trên đủ bảy input, trước lọc ngành/ngân sách:

| Loại trạng thái | Số listing |
|---|---:|
| Lineage `verified` | 8.374 |
| Review `observed` | 7.269 |
| Review `missing` | 1.105 |
| CPU benchmark `verified` | 6.111 |
| CPU `hardware_mismatch` | 1.435 |
| CPU `unverified_match` | 561 |
| CPU `missing_score` | 267 |
| GPU `verified` (laptop) | 2.020 |
| GPU `not_applicable` (smartphone) | 4.323 |
| GPU `unverified_match` / `hardware_mismatch` / `missing_score` | 1.470 / 560 / 1 |

Các trạng thái CPU cộng về 8.374; GPU cũng vậy. `hardware_mismatch` không tự chứng minh benchmark sai hoặc LLM sai; nó cho biết phần cứng benchmark không trùng bản gốc theo quy tắc hiện tại và bị từ chối làm bằng chứng fit. Không có `source_disagreement` trong snapshot này nhưng code/test đã xử lý trường hợp đó.

### E7.3. Kết quả chính V2, mặc định và không giới hạn ngân sách

Config là `DEFAULT_ANALYSIS_CONFIG`, Top K=5. Retailer target là **Viettel**, không đại diện cho mọi seller. “Gap actionable” chỉ đếm dòng `opportunity_type='gap' AND is_actionable_gap`; “opportunity” bao gồm hot/gap kể cả gap audit chưa ready.

| Audience | Ngành | Market | Hot | Gap actionable | Dòng opportunity | Dòng candidate | Lượt recommendation | Model được gợi ý duy nhất trong cả bảng |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Individual | Laptop | 27 | 5 | 3 | 23 | 1.631 | 36 | 23 |
| Individual | Smartphone | 36 | 7 | 2 | 32 | 1.626 | 37 | 31 |
| Retailer — Viettel | Laptop | 27 | 5 | 3 | 24 | 1.744 | 36 | 23 |
| Retailer — Viettel | Smartphone | 36 | 7 | 1 | 19 | 1.469 | 32 | 30 |

Laptop có 19 market `ready` và 8 `insufficient_evidence`; smartphone có 25 `ready` và 11 `insufficient_evidence`. Đó là trạng thái đánh giá hot; `ready` không đồng nghĩa tất cả đều hot.

Viettel/laptop: pool 1.744 dòng có 1.354 `eligible_new_model`, 6 `eligible_new_configuration`, 5 `already_present`, 242 `needs_verification`, 137 `excluded`. Có 1.360 dòng listing eligible trước khử trùng/Top K, không phải 1.360 model mới hay 1.360 đề xuất cuối.

**Nguồn và phép kiểm:** gọi trực tiếp `evidence_profiles` → `analyze_markets` bốn context ở E11; gọi CLI Viettel/laptop xuất schema 2 ra thư mục tạm cho kết quả 27/24/1.744/36, snapshot khớp trên. Đã kiểm hash mọi input/output của bundle; đối chiếu **36/36** dòng recommendation Viettel/laptop về listing cleaned theo giá, CPU, RAM, storage, model, seller và tính lại fit/coverage từ component. Hash bảy input sau kiểm tra vẫn khớp khi thu thập. Không gọi LLM hoặc ghi lại artifact đầu vào. Đầu ra V2 tạm không được coi là bộ artifact sẵn được version trong Git.

### E7.4. Hai ví dụ truy nguyên để viết case study

| Context | Cấu hình quan sát | Nguồn/giá quan sát | Fit / coverage | Community và listing nguồn |
|---|---|---|---|---|
| Viettel/laptop | Apple MacBook Pro 14 M5, Apple M5, RAM 24 GB, storage 1.024 GB | CellphoneS, 57.990.000 đ | 99,8485 / 0,85 | `laptop_c10`; `4028f51e4ca9a55276e9012f96e945ec6b675c5abf85fb6f9d5304dceffa7c39` |
| Individual/smartphone | Xiaomi 13, Snapdragon 8 Gen 2, RAM 8 GB, storage 256 GB | CellphoneS, 16.490.000 đ | 100 / 1,00 | `smartphone_c11`; `b859933cfa0be28a6f7cbeffcd9beea136ff95e6fe34d993343786d1c2141f13` |

Các dòng lấy từ recommendations V2 tính lại, truy về [products_cleaned.jsonl](../data/processed/products_cleaned.jsonl) và [canonical_listings.jsonl](../data/market_graph/canonical_listings.jsonl) theo listing ID. Case laptop thiếu component GPU vẫn đủ coverage 0,85; không được diễn giải coverage 85% thành xác suất đúng 85%. Case Xiaomi có fit 100 do gần các tham chiếu sử dụng, không chứng minh sản phẩm tốt nhất. Một cấu hình có thể xuất hiện trong nhiều opportunity hoặc chọn seller khác khi tie, nên phải giữ context/listing ID.

### E7.5. Số liệu graph bổ trợ, không phải đầu ra chấm cơ hội

| Chỉ số | Laptop | Smartphone |
|---|---:|---:|
| Node graph hai phía, kể cả 5 seller | 2.907 | 1.397 |
| Cạnh đang bán trong GEXF | 3.153 | 1.740 |
| Canonical degree=1 / degree>1 | 2.703 / 199 | 1.215 / 177 |
| Node graph tương đồng dựng lại từ segmented | 2.902 | 1.392 |
| Cạnh tương đồng, tolerance mặc định | 169.150 | 24.415 |
| Cạnh xuyên hãng | 135.105 | 18.606 |
| Nhãn cạnh benchmark / imputed / fallback | 137.517 / 28.195 / 3.438 | 18.927 / 3.522 / 1.966 |

Nguồn: [GEXF laptop](../data/market_graph/bipartite_market_graph_laptop.gexf), [GEXF smartphone](../data/market_graph/bipartite_market_graph_smartphone.gexf); product graph tính lại bằng `build_product_similarity_graph` trên segmented đã lưu, không chạy lại LLM/ER/Louvain. Nhãn `benchmark` là nhãn thuật toán graph nền, không đồng nghĩa đã qua mọi gate evidence V2.

Jaccard lớn nhất: laptop FPT–TGDĐ **9,6215%**; smartphone FPT–Viettel **27,1552%**. Nguồn: [matrix laptop](../data/market_graph/jaccard_matrix_laptop.csv), [matrix smartphone](../data/market_graph/jaccard_matrix_smartphone.csv). Có thể mô tả chênh độ trùng lặp trong catalog quan sát; không có bằng chứng để quy nguyên nhân cho chiến lược chia SKU hoặc hậu mãi của doanh nghiệp.

### E7.6. Kiểm tra cuối chương 6 và độ nhạy resolution

Tái lập bằng `PYTHONHASHSEED=0 .venv/bin/python report/analysis/check_chapter6.py`. [Script](analysis/check_chapter6.py) chỉ đọc bảy đầu vào và các GEXF/ma trận, không gọi LLM hoặc ghi lại artifact pipeline. [Kết quả chi tiết](analysis/chapter6_checks.json) ghi thời điểm chạy, phiên bản thư viện và SHA-256 bảy input; snapshot vẫn là `f51707f9cb1c0101485f`. Hash trước/sau không đổi. Các kết quả sau được kiểm bằng công cụ/source; chưa ghi nhận người chịu trách nhiệm xác nhận claim.

- Ma trận Jaccard tính lại từ hai GEXF khớp CSV lưu sẵn (sai số dưới `1e-12`). Cặp lớn nhất: laptop FPT–TGDĐ 9,621451%; smartphone FPT–Viettel 27,155172%. Hồ sơ `evidence_profiles` có 6.111/8.374 CPU `verified` = 72,975878%; không đồng nhất chỉ tiêu này với số bản ghi có điểm thô hoặc điểm điền khuyết.
- `analyze_markets`, retailer Viettel/laptop, Top 5, không giới hạn ngân sách: ba khoảng trống đều `is_actionable_gap=True`. `laptop_niche_<10M`: 7 dòng máy, `hot_score=100`; `laptop_c3`, ASUS/Lenovo 14–43 triệu: 154 dòng, 89,473684; `laptop_c10`, Apple/MSI 23–198 triệu: 51 dòng, 78,947368. Dải giá trong nhãn được làm tròn; không phải giới hạn tuyệt đối của các ngành hàng.
- MacBook listing `4028f51e4ca9a55276e9012f96e945ec6b675c5abf85fb6f9d5304dceffa7c39` xuất hiện trong recommendations của cơ hội `hot`, `laptop_c10`, hạng 1, `status=novelty_status=eligible_new_model`, fit 99,848497, coverage 0,85. Cùng phân khúc cũng có cơ hội `gap`, nhưng dòng recommendation này không được ghi là lấy từ gap.
- Bảng thu thập ở [Chương 3](../docs/reports/latex/sections/03_thu_thap_du_lieu.tex) có 23 listing laptop Viettel; profiles hiện tại cũng có 23 dòng Viettel/laptop. Đây là kích thước mẫu quan sát, không xác nhận đã thu thập đầy đủ danh mục thực tế. Độ phủ thu thập là một cách giải thích thay thế cho điểm mù.

[CSV độ nhạy](analysis/chapter6_resolution_sensitivity.csv) ghi bốn resolution `{1,1.5,2,2.5}`, seed 42, ngưỡng giá 0,20 và hiệu năng 0,15. Đồ thị được dựng từ segmented hiện tại: laptop 2.902 đỉnh/169.150 cạnh, smartphone 1.392 đỉnh/24.415 cạnh. Mỗi dòng đếm **cụm thô trước gộp ngách**, không so trực tiếp với 27/36 phân khúc cuối. Modularity tính tại **cùng gamma=1** cho tất cả phân hoạch để có cùng hàm đánh giá; không trộn với giá trị mục tiêu ở gamma khác nhau. Mức 2,5 có nhiều cụm ≥5 đỉnh nhất trong bốn lựa chọn và cụm lớn nhất dưới 25%, phù hợp tiêu chí `_select_resolution`; Q thấp hơn mức 1. Các ngưỡng còn lại chưa được khảo sát độ nhạy. Đây là phân tích mô tả trên một snapshot và một seed, không chứng minh phân khúc đúng hay tham số tối ưu.

## E8. Bằng chứng kiểm thử và kết quả lịch sử

### E8.1. Lượt kiểm tra hiện tại

Lệnh tái chạy gồm 10 file graph và tích hợp, trong đó có test phần định giá để bảo vệ điểm tích hợp với demo; không xem kết quả model của các test đó là đóng góp TV4:

```bash
.venv/bin/python -m pytest \
  tests/test_market_graph.py tests/test_market_graph_benchmarks.py \
  tests/test_market_graph_segmentation.py tests/test_market_graph_opportunities.py \
  tests/test_market_graph_view.py tests/test_market_graph_embed.py \
  tests/test_market_decision_data.py tests/test_market_opportunity_charts.py \
  tests/test_tv8_market_demo.py tests/test_tv8_evaluation_demo.py -q
```

Kết quả chạy trên checkout hiện tại: **209 passed, 20 warnings in 153.43s (0:02:33)**, không có failed/skipped trong bộ được chọn. Cả 20 warning là `Pandas4Warning` tại `src/price_prediction/models/features.py:350`, liên quan `fillna('unknown')` trên cột float trong test tích hợp; không sửa module đó. Đây là thời gian của bộ test, không phải thời gian chạy pipeline hay latency UI. Log thô của lượt này ở `/tmp/graph-report-pytest.log` trên máy thực hiện; kết quả được ghi ở đây để không phụ thuộc việc thư mục tạm được giữ lại. Những kiểm tra dữ liệu/API/CLI ở E7 là phép kiểm độc lập. Không chạy lại full suite hoặc browser trong lượt này.

### E8.2. Những gì bộ test thực sự bảo vệ

| Nhóm | Bằng chứng và ý nghĩa |
|---|---|
| Nền graph | [test_market_graph.py](../tests/test_market_graph.py): không trộn RAM/GPU/màn hình xung đột, giảm giá sâu, Jaccard, floor, premium guard, handoff whitelist/bất biến giá |
| Benchmark/segmentation | [test_market_graph_benchmarks.py](../tests/test_market_graph_benchmarks.py), [test_market_graph_segmentation.py](../tests/test_market_graph_segmentation.py): parser/alias/điểm suy ra, cạnh xuyên hãng, GPU rời/tích hợp, ngưỡng giá/hiệu năng, imputation |
| V2 | [test_market_graph_opportunities.py](../tests/test_market_graph_opportunities.py): missing khác 0, không tăng interest bởi biến thể trùng, cohort nhỏ/tie, share toàn catalog, unknown coverage, fit tính lại được, metric không tương thích, hard gate và biên threshold, ngân sách trước chọn model, hash/config/output bảo toàn |
| UI/Graph | [test_market_decision_data.py](../tests/test_market_decision_data.py), [test_market_graph_view.py](../tests/test_market_graph_view.py), [test_tv8_market_demo.py](../tests/test_tv8_market_demo.py): cache invalidation theo nội dung, màu/cờ V2, sampling không đổi score, giá median, phân biệt cạnh thực/cạnh đề xuất, fallback, escape payload và màn hình không gọi model giá |

Các test chủ yếu chứng minh quy tắc được cài đặt và hợp đồng tích hợp, **không đo precision/recall entity resolution, chất lượng phân cụm hoặc hiệu quả kinh doanh của recommendation**.

### E8.3. Kết quả lưu trước lượt khảo sát này

Nguồn mới nhất được lưu: [biên bản update-graph](../docs/evaluation_demo/update_graph_validation.md), [log focused](../docs/evaluation_demo/update_graph_validation/focused-pytest.txt), [log full suite](../docs/evaluation_demo/update_graph_validation/target-pytest.txt), [integrity](../docs/evaluation_demo/update_graph_validation/integrity.json).

- Focused: **209 passed, 20 warnings**, 141,76 giây ở checkout kiểm chứng trước đó. Đây không phải thời gian pipeline V2 hoặc latency UI.
- Full suite nhánh đích: **418 passed, 12 skipped, 14 errors, 37 subtests passed**; các lỗi setup NLP trùng baseline theo [regression comparison](../docs/evaluation_demo/update_graph_validation/regression-comparison.json). Không kết luận toàn repository xanh; chưa chạy lại full suite trong lượt chuẩn bị nguyên liệu.
- [Mutation log](../docs/evaluation_demo/update_graph_validation/mutation.txt): đảo dấu điều kiện hot làm test mong đợi thất bại. Đây là kiểm chứng có chủ đích, không phải lỗi còn tồn tại của code thật.
- Browser lưu: [Graph report](../docs/evaluation_demo/update_graph_validation/graph-report.json) có 10 nhóm kiểm tra, [market/CSV report](../docs/evaluation_demo/update_graph_validation/market-report.json) có 6 nhóm, [related tabs report](../docs/evaluation_demo/update_graph_validation/related-tabs-report.json) có 4 nhóm. Bao gồm 320–1440 px, bốn mode, context/fallback và 20 chuyển off/on; không có lỗi ứng dụng/request trong runner, còn warning framework iframe. **Không mở browser/chạy lại các runner trong lượt này.**
- [Probe fragment lịch sử](../docs/evaluation_demo/pr_readiness_validation.md), snapshot cũ `7780642f363c2f4ece15`: cold một mẫu 8.228→2.537 ms; warm median ba mẫu 7.040→1.250 ms, không còn rerun parent khi bật Graph. Chỉ dùng như minh họa cải thiện trong điều kiện ghi nhận, không phải benchmark chuẩn của snapshot hiện tại hoặc p95.
- Walkthrough ba người thật chưa thực hiện. Biên bản mới nhất ghi người phụ trách **miễn yêu cầu** ngày 02/12; điều đó không phải kết quả thực nghiệm người dùng đạt.

## E9. Những nội dung cũ cần tách khỏi báo cáo V2

| Nội dung hiện có | Cách dùng đúng khi chuẩn bị báo cáo |
|---|---|
| README/LaTeX nêu 94 structural holes = 72 blind spot +22 underserved | Đúng với artifact legacy [structural_holes.csv](../data/market_graph/structural_holes.csv), không phải số actionable V2. Bundle schema 1 hiện có 94/9.568/358 opportunity/candidate/recommendation, hash input/output đã đối chiếu khớp |
| Pipeline §8.6 nêu snapshot `778064...`, individual phone 3 gap/42 đề xuất, 12 market thiếu bằng chứng | Số lịch sử 29/11; hiện tại `f517...` là **2 gap/37 đề xuất/11 market thiếu bằng chứng**. Không chép số cũ hoặc sensitivity cũ thành kết quả mới |
| Pipeline nêu kiểm chứng 24.556 cạnh phone giữ nguyên khi bổ sung rating | Là thí nghiệm lịch sử; graph dựng lại từ segmented hiện tại có **24.415 cạnh**. Chưa lặp lại thí nghiệm bất biến rating trên snapshot mới |
| Pipeline §8.8 nêu demo tự đề xuất giá LightGBM | Đã được §8.9 và code hiện tại thay bằng giá tại nguồn. Helper giá legacy không chứng minh UI V2 còn chạy định giá |
| [Phần 6 LaTeX](../docs/reports/latex/sections/06_do_thi_thi_truong.tex) chủ yếu trình bày legacy | Cần thêm mức quan tâm, audience gap, fit, provenance, kết quả V2. Tránh “phát hiện chính xác” nếu chưa có nhãn kiểm chứng; không suy động cơ cạnh tranh từ bảng giá/Jaccard |
| [Phần 10 LaTeX](../docs/reports/latex/sections/10_tham_dinh_ung_dung.tex) còn tab ghép Graph/Review | Demo hiện tại sáu tab, tách Cơ hội kinh doanh/Tiếng nói khách hàng; chỉ ghi nhận lệch tài liệu, không sửa ngoài phạm vi yêu cầu |
| Tài liệu R2/main cũ còn gate walkthrough và budget tốc độ | Đọc biên bản update-graph mới hơn: walkthrough được miễn, yêu cầu tốc độ được điều chỉnh. Không nói đã thực hiện người dùng thật hoặc đạt budget cũ |

Lịch sử Git: code V2 gần nhất `118dae0`, UI `bd1f844`; pipeline cập nhật sau đó ở `7cfaded`. Dù tài liệu được sửa sau code, từng mục lịch sử vẫn giữ snapshot cũ có chủ đích; không đánh đồng toàn bộ tài liệu là kết quả hiện tại.

## E10. Đóng góp có thể khẳng định và ranh giới triển khai

### Đóng góp kỹ thuật trong phạm vi đồ án

1. **Chuỗi biểu diễn catalog đa sàn đến thị trường:** cấu hình chuẩn → canonical → graph cạnh tranh → cộng đồng tương đồng; hỗ trợ truy nguyên từ phân khúc về listing. Bằng chứng E1–E3, E7.1/E7.5.
2. **Định nghĩa cơ hội V2 có kiểm soát bằng chứng:** tách mức quan tâm, độ phủ review, hot, gap theo audience và trạng thái chưa đủ dữ liệu; giảm việc cộng trùng review biến thể và so raw review khác nguồn. Bằng chứng E4.1–E4.2, E7.2–E7.3.
3. **Đề xuất cấu hình giải thích được:** cùng listing gốc cho giá/spec, benchmark khớp phần cứng/metric, novelty trên toàn catalog, component fit/coverage và hard gate từ chối khi thiếu bằng chứng. Bằng chứng E4.3, E7.4 và test V2.
4. **API/CLI có thể audit và tái lập theo nội dung:** bốn bảng có schema, context/config, stable IDs, hash snapshot/bundle, giữ riêng legacy và đặc trưng bàn giao không đọc giá. Bằng chứng E2/E11, test manifest/handoff.
5. **Graph phục vụ giải thích quyết định:** lấy V2 làm nguồn quyết định, kiểm tra quan hệ phân phối trước sampling, phân biệt cạnh quan sát/đề xuất và giữ chỉ số toàn tập khi giới hạn node hiển thị. Bằng chứng E5/E8.

Đây là đóng góp ứng dụng và kỹ thuật tích hợp có code/test, **không phải tuyên bố phát minh Louvain/Jaccard hay chứng minh lợi nhuận tăng**. Quy phần UI/handoff cho cá nhân cần xác nhận phạm vi cộng tác, không nhận kết quả định giá/NLP của thành viên khác.

### Tình trạng tính năng

| Nhóm | Đã có | Chưa có bằng chứng đã triển khai/đánh giá |
|---|---|---|
| Cơ hội | API/CLI cho retailer + individual | UI chuyển audience individual |
| Mức quan tâm | Review proxy trong snapshot, missing/cohort/hot | Dữ liệu thời gian, doanh số, Google Trends tham gia engine V2, hot thời gian thực |
| Đề xuất | Fit/coverage/novelty và Top K | Mô hình học xếp hạng, kiểm chứng relevance độc lập, tối ưu giá nhập/tồn kho/lợi nhuận |
| Graph | Bốn mode, sample, local asset, search/zoom/reset | Grouping, minimap, xuất ảnh và layout nâng cao được tài liệu ghi ngoài phạm vi |
| Đánh giá | Test quy tắc, integrity, browser runner lịch sử | Nhãn ER/phân khúc chuẩn, multi-seed stability, khảo sát người dùng thật, benchmark tải production |

Các ô “chưa có” là giới hạn hoặc hướng nghiên cứu, không tự coi là roadmap đã cam kết. Danh sách thông tin cần bổ sung ở [missing-information.md](missing-information.md).

## E11. Tái lập các kết quả và nguồn dữ liệu

Chạy từ gốc repository, có môi trường cài requirements và đủ bảy input. Để tránh ghi đè dữ liệu hiện có, xuất V2 vào thư mục tạm mới:

```bash
.venv/bin/python -m src.market_graph.cli opportunities \
  --audience retailer --target-retailer Viettel --category laptop \
  --top-k 5 --output-dir /tmp/graph-report-v2-viettel-laptop
```

Kết quả đã quan sát: `{'markets': 27, 'opportunities': 24, 'candidates': 1744, 'recommendations': 36}; snapshot=f51707f9cb1c0101485f`. Thời điểm xuất bundle mới không thay thế ngày khảo sát. Không cần chạy `run-all` hoặc gọi DeepSeek để tái lập bảng V2 trên artifact sẵn có.

Đoạn Python sau tái lập bốn context ở E7.3 (chạy từ gốc repository qua `.venv/bin/python`):

```python
import hashlib, json
from pathlib import Path
import pandas as pd
from src.market_graph.market_exports import PROCESSED_INPUTS, file_hash, read_jsonl
from src.market_graph.market_opportunities import evidence_profiles, analyze_markets

w, p = Path('data/market_graph'), Path('data/processed')
names = ['canonical_products_segmented.csv', 'canonical_listings.jsonl',
         'laptop_benchmarks.jsonl', 'smartphone_benchmarks.jsonl']
paths = {**{f'market/{n}': w/n for n in names},
         **{f'processed/{n}': p/n for n in PROCESSED_INPUTS}}
hashes = {k: file_hash(v) for k, v in paths.items()}
sid = hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()[:20]
segmented = pd.read_csv(w/names[0])
profiles = evidence_profiles(
    read_jsonl(w/names[1]), read_jsonl(p/'products_cleaned.jsonl'),
    read_jsonl(p/'products_processed.jsonl'),
    pd.read_csv(p/'listing_id_crosswalk.csv', dtype=str, keep_default_na=False),
    read_jsonl(w/names[2]) + read_jsonl(w/names[3]))
print('snapshot', sid)
for audience in ['individual', 'retailer']:
    for category in ['laptop', 'smartphone']:
        b = analyze_markets(segmented, profiles, audience=audience,
            target_retailer='Viettel' if audience == 'retailer' else None,
            category=category, top_k=5, snapshot_id=sid)
        gaps = b.opportunities.opportunity_type.eq('gap') & b.opportunities.is_actionable_gap
        print(audience, category, len(b.markets), int(b.markets.is_hot.sum()),
              int(gaps.sum()), len(b.opportunities), len(b.candidates),
              len(b.recommendations), b.recommendations.model_key.nunique())
```

SHA-256 bảy input dùng trong lượt kiểm tra:

| Input key | SHA-256 |
|---|---|
| `market/canonical_products_segmented.csv` | `0665bfa63bccca75b0c377fa8e346ce49f5e82b08cafa278bbe3b73a99bb890d` |
| `market/canonical_listings.jsonl` | `063fbcf9c7f21db5bcb1d90ec6f14f200a74e8086835a39276959d7984c8f8ee` |
| `market/laptop_benchmarks.jsonl` | `076a2d70799404e8036046bcfd8778aa6c02aacda0aaff06bf94d48b7b682818` |
| `market/smartphone_benchmarks.jsonl` | `e4198e5b949ca4ebfc6b364ffc514e29e3b200a83eaddbf21f9fcf8481880b8c` |
| `processed/products_cleaned.jsonl` | `2cd52dcd0897167f82bee09421ed495ef5943bfc54691addf87a4179faf835a7` |
| `processed/products_processed.jsonl` | `df919e14648889b203d7921bc667e3169d76baed27b72ff0ffdf4d03e1532cd9` |
| `processed/listing_id_crosswalk.csv` | `d0011b144e4745e0fca4fb4a2db680e52663c91ab04e048118d12bf2cae7221f` |

Đổi bất kỳ input nào thì tính lại snapshot và số liệu, không giữ nguyên bảng E7 theo trí nhớ. Tính lại V2 không đồng nghĩa tái lập end-to-end LLM/crawl hoặc đánh giá khoa học đầy đủ.

### E7.7. Rà soát bản 5 trang ngày 06/12/2026

Phạm vi: sáu nhận xét về Top K, lý do chọn Louvain, dải giá cộng đồng, heuristic, ví dụ điểm phù hợp và nhãn trục tung. Không sửa thuật toán hoặc đầu vào pipeline. Nhánh hiện tại là `latex-only`, không chứa nguồn/dữ liệu pipeline trong working tree; đã đọc và trích riêng commit `5b8d0e70885cd963a78960910261b1f0aeb1f15a` vào thư mục tạm. Cả bảy SHA-256 đầu vào khớp E11 và `chapter6_checks.json`; snapshot vẫn là `f51707f9cb1c0101485f`.

Kiểm tra có thể chạy lại bằng `report/analysis/check_chapter6_revision.py --snapshot-root <thu-muc-trich-snapshot>` qua `.venv/bin/python`. Script đối chiếu đủ bảy hash trước/sau, chạy `evidence_profiles` và `analyze_markets` với Viettel, Top K=5, không giới hạn ngân sách, rồi lưu `report/analysis/chapter6_revision_checks.json`. Không chạy lại LLM, crawler hay phân cụm.

| Ngành | Cơ hội hot ready | Cơ hội gap ready | Lượt hot | Lượt gap | Tổng lượt | Model duy nhất |
|---|---:|---:|---:|---:|---:|---:|
| Laptop | 5 | 3 | 23 | 13 | 36 | 23 |
| Smartphone | 7 | 1 | 31 | 1 | 32 | 30 |

`context_opportunities` tạo dòng hot và gap riêng, có thể cùng `market_id`. `analyze_markets` loại trùng theo `(opportunity_id, model_key)`, xếp hạng trong từng `opportunity_id` rồi lấy rank <= 5. Đã kiểm từng nhóm, không chỉ tổng <= 40: laptop/hot có số lượt 3,5,5,5,5; laptop/gap có 3,5,5; smartphone/hot có 5,5,5,1,5,5,5; smartphone/gap có 1. Không cộng số model duy nhất của từng loại để suy ra số duy nhất toàn bảng.

Listing MacBook `4028f51e4ca9a55276e9012f96e945ec6b675c5abf85fb6f9d5304dceffa7c39`, cơ hội `hot`, `laptop_c10`:

| Thành phần | Ứng viên | Tham chiếu | Fit chưa làm tròn | Trọng số |
|---|---:|---:|---:|---:|
| Giá (VND) | 57.990.000 | 58.240.000 | 0,9957074175824175 | 0,30 |
| CPU (Notebookcheck Perf. Rating) | 64,1 | 64,1 | 1 | 0,30 |
| GPU | Thiếu điểm xác minh | Không xác định | Không chấm | 0,15 |
| RAM (GB) | 24 | 24 | 1 | 0,15 |
| Lưu trữ (GB) | 1.024 | 1.024 | 1 | 0,10 |

Tính lại từ các thành phần được chấm: coverage = 0,85 và fit = 99,84849709114415, khớp đầu ra pipeline. GPU có tên phần cứng nhưng thiếu điểm có bằng chứng nên không được chấm. Bảng minh họa là Bảng 6.1; bảng kết quả chuyển thành Bảng 6.2 theo thứ tự xuất hiện.

Lý do lựa chọn Louvain là diễn giải thiết kế, chưa phải kết quả đối chứng. Đối chiếu tài liệu chính thức ngày 06/12/2026: [NetworkX Louvain](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html) mô tả thuật toán cộng đồng trên đồ thị có trọng số và tham số resolution; [scikit-learn KMeans](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html) định nghĩa `n_clusters` là số cụm cần tạo. Bổ sung nguồn KMeans vào tài liệu tham khảo; không khẳng định Louvain tốt hơn qua thực nghiệm.

Giải thích dải giá rộng là hệ quả của điều kiện cục bộ trên cạnh, không phải ràng buộc mọi cặp trong cộng đồng. Không thêm chuỗi sản phẩm minh họa rồi trình bày như dữ liệu thực nghiệm. Kiểm tra nguồn `analyze_markets`: ngân sách loại listing trước chọn cấu hình/model và Top K, không tái phân cụm hoặc đổi tham chiếu phân khúc.

Hình 6.2 được tái tạo từ cùng snapshot; CSV `chapter6_figure_markets.csv` giữ nguyên từng byte. Chỉ sửa nhãn tung thành “Phân vị mức quan tâm (0–100)”, giữ nguyên 19 điểm đủ bằng chứng, 8 phân khúc thiếu và ba điểm mù. Cập nhật cả SVG/PDF nguồn, script và PDF chèn vào LaTeX. Giữ diễn giải heuristic cho ngưỡng/trọng số, không coi là tham số tối ưu.

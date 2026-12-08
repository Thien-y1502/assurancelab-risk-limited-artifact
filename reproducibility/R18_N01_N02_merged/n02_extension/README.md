# AL-Q1-N02 — Adversarial Observability Assurance

## Trạng thái khoa học

- `research_state`: `IN_PROGRESS`
- `candidate_state`: `CANDIDATE`
- `novelty_state`: `SURVIVES_DOCUMENTED_SEARCH_BOUNDARY`
- `method_state`: `HYPOTHESIZED`
- `theory_state`: `CONJECTURED`
- `experiment_state`: `CONDITIONAL_PASS_FOR_BOUNDED_DOCKER_STRESS_TIER`
- `human_gate`: cần PI duyệt trước khi tạo module và chạy benchmark

Đây là hồ sơ định hướng và kiểm toán novelty cho phát súng Q1 tiếp theo. Chưa có kết quả thực nghiệm nào được đưa vào hồ sơ. Không được gọi đây là Q1-ready, submission-ready, hay một phương pháp đã chứng minh.

## Ý tưởng trung tâm

Tên làm việc: **Adversarial Observability Certificates for Continuous Cyber Assurance (AOCCA)**.

Bài AL-Q1-N01 trả lời câu hỏi: làm sao phát hành PASS ở thời điểm bất kỳ mà vẫn khống chế lifetime false-PASS khi evidence được giả định là hợp lệ. AL-Q1-N02 mở đúng điểm yếu đó: trong hệ thống thật, telemetry có thể bị thiếu, trễ, replay, chọn lọc hoặc bị sửa bởi nguồn quan sát. Một e-process hợp lệ trên dữ liệu bị đánh tráo không còn là assurance cho hệ thống thật.

AOCCA không cố biến một anomaly detector thành audit. Nó xây một **adversarial observability envelope**: tập các trạng thái thực của hệ thống còn có thể xảy ra sau khi đã tính đến chất lượng bằng chứng, sau đó chạy một chứng chỉ tuần-tự-hợp-lệ trên toàn bộ tập bất định đó. Quyết định cuối cùng có bốn trạng thái:

```text
PASS              statistical bound và evidence-integrity bound đều đạt
FAIL              evidence hợp lệ cho thấy control/business objective không đạt
UNKNOWN           không đủ quan sát để phân biệt an toàn và không an toàn
INTEGRITY_BREACH  provenance, replay, clock hoặc coverage contract bị phá
```

## Vì sao đây là một bài độc lập

| Bài | Obstruction chính | Technical object | Đầu ra |
|---|---|---|---|
| AL-Q1-N01 | optional stopping tạo lifetime false-PASS | Anytime Assurance Certificate/e-process | PASS/FAIL/UNKNOWN dưới evidence hợp lệ |
| AL-Q1-N02 | observed telemetry không đồng nhất với latent control state | Adversarial Observability Envelope + robust sequential certificate | PASS/FAIL/UNKNOWN/INTEGRITY_BREACH dưới contamination/missingness/replay |

Đây không phải đổi tên `anytime.py`. N02 chỉ được giữ lại nếu theorem, code và benchmark chứng minh rằng envelope làm thay đổi quyết định trong những regime mà N01 sai hoặc buộc phải abstain.

## Chuỗi novelty phải giữ nguyên

```text
typed observability attack
  -> latent-state non-identifiability under corrupted evidence
  -> ambiguity set over admissible evidence/state paths
  -> minimax robust e-process / confidence envelope
  -> fail-closed decision with separate statistical and integrity budgets
  -> measurable reduction of false-PASS, with explicit abstention cost
```

Nếu sau khi chứng minh, object trên chỉ là một ứng dụng trực tiếp của Huber-robust confidence sequences hoặc một provenance gate thông thường, candidate phải `MERGE`, `RESCOPE` hoặc `DROP`.

## Phạm vi được phép tuyên bố

Đợt đầu chỉ kiểm tra simulator Docker có seed, adversarial evidence generator, provenance verifier và các service/fault scenario đã có. Không tuyên bố enterprise deployment, ISO/NIST conformity, production security, hay cryptographic security mới. Cross-host/cloud chỉ là replication evidence nếu được chạy lại; không phải bằng chứng doanh nghiệp.

## Bộ hồ sơ

- `PROBLEM_AND_SIGNIFICANCE.md`: problem reconstruction và giá trị khoa học
- `LITERATURE_SEARCH_LOG.md`: biên tìm kiếm, nguồn và terminology map
- `CLOSEST_WORK_MATRIX.md`: forensic comparison và collision classes
- `NOVELTY_AUDIT.md`: falsification và trạng thái novelty
- `FORMAL_OBJECT.md`: biến, ambiguity set, decision rule, theorem targets
- `BASELINE_LEDGER.md`: baseline roles và fair-compute policy
- `EXPERIMENT_CONTRACT.md`: frozen design trước khi chạy code
- `ASSUMPTION_LEDGER.md`: giả định, cách kiểm tra và failure modes
- `CLAIM_LEDGER.md`: claim được phép / chưa được phép
- `REDTEAM.md`: reviewer attacks và drop criteria
- `PI_DECISION.md`: cổng duyệt của PI
- `EXECUTION_STATUS.md`: kết quả host/Docker và các gate còn mở


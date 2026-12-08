# Vị trí cần chỉnh sau khi nhận ZIP chạy lại

1. **Method / Theorem mapping**: phân biệt `AdversarialObservabilityCertificate` (shift) và `ExactEnvelope` (mới). Bổ sung equation-code map và pseudocode tính `inf` trên từng prefix; không đổi định nghĩa của theorem để phù hợp số liệu.
2. **Adversarial observation**: mô tả missing chọn theo latent loss, giới hạn số sự kiện toàn horizon, giới hạn contamination accepted, và nguồn cung cấp event slots; làm rõ oracle chỉ dùng để tạo stress/scoring, không dùng để tính PASS.
3. **Evaluation protocol**: đặc tả FP_any vs final status, seed mới, R theo trajectory, Wilson/pair difference, safe power và stopping steps; mô tả nested host/Docker và do not pool dependent seeds.
4. **Results**: bảng C0–C3 với N01, impute-1, shifted AOCCA, Huber, serial và Exact trên cùng trajectory. Giữ negative results, kể cả Exact abstention cao hoặc baseline đơn giản tương đương.
5. **Integrity semantics**: phân biệt earlier PASS vs later breach, bổ sung bảng tần suất `late_breach_after_pass` và mô tả irreversibility của historical issuance.
6. **Discussion / Limitations / Conclusion**: gọn một đoạn cho mỗi mục; chỉ nói time-uniform validity dưới latent-null và admissible schedule/budgets. Không biến `eta_C` thành 0 nếu chưa chứng minh; không dùng mô phỏng làm bằng chứng chuẩn ISO/NIST hay thực địa.

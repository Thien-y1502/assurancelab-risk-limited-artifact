# Problem reconstruction and significance

## 1. Surface request

Tiếp bài Q1 tiếp theo của chương trình AssuranceLab, với một hướng đủ mạnh để tạo module Docker tái sử dụng cho các bài sau.

## 2. Scientific objective

Xác định liệu một hệ thống audit liên tục có thể đưa ra assurance có giới hạn rủi ro khi chính kênh quan sát bị đối kháng hay không. Đối tượng không phải là phát hiện tấn công nói chung, mà là **độ đúng của kết luận audit** khi evidence không còn là quan sát sạch của latent control state.

## 3. Abstraction

Cho latent stream `Y_t` mô tả kết quả thật của control/business objective và observed stream `X_t` được tạo qua coverage, delay, replay và corruption operators. Auditor chỉ thấy `X_t` cùng provenance metadata. Mục tiêu là tạo một decision process không phát hành PASS nếu có một latent path còn phù hợp với evidence nhưng vẫn unsafe.

## 4. Technical obstruction

AL-Q1-N01 kiểm soát thời gian dừng nhưng giả định conditional validity của evidence. Provenance-only systems có thể phát hiện sửa log nhưng không định lượng phần latent state chưa được quan sát. Robust confidence sequences xử lý một lớp contamination thống kê, nhưng chưa cung cấp semantics cho replay/missingness/coverage của audit evidence và chưa nối bound đó với business-aware PASS.

## 5. Significance audit

- **Importance:** false assurance do evidence bị chọn lọc có thể khiến doanh nghiệp giữ nguyên một control không hiệu quả.
- **Technical difficulty:** phải đồng thời xử lý latent state, observation ambiguity, sequential inference và fail-closed semantics.
- **Generality:** cùng object có thể dùng cho access-control effectiveness, backup/restore, incident response, payment continuity và supply-chain attestations.
- **Negative-result value:** nếu không thể đảm bảo khi contamination không quan sát được, bài vẫn có thể chứng minh boundary/impossibility và đưa ra điều kiện tối thiểu để audit có nghĩa.
- **Reuse:** ambiguity set, typed adversary generator, integrity state machine và envelope verifier có thể trở thành module cho những bài sau.

## 6. Không được mở rộng thành

- hệ thống SIEM/IDS mới;
- lời hứa phát hiện mọi attacker;
- chứng nhận ISO/NIST;
- quantum advantage hoặc post-quantum security;
- bằng chứng production/enterprise khi chưa có external data.


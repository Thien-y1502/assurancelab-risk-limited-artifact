# AL-Q1-N01/N02 — Hướng dẫn chạy lại đúng phần còn thiếu

**Trạng thái:** kế hoạch và mã thực nghiệm bổ sung; không thay thế dữ liệu gốc. Không chạy lại N01 E1 hoặc sửa `results.json`/`docker_results`/`azure_results` cũ.

## Vấn đề khoa học chính

Phiên bản AOCCA hiện có chỉ dùng ngưỡng `tau_unsafe-(epsilon+mu)` và cập nhật e-process trên dòng đã nhận; tỷ lệ thiếu `mu` tính theo toàn bộ `T` không đủ bảo đảm null của dòng đã nhận dưới cơ chế MNAR. Bản bài IEEE 29 trang bổ sung chứng minh cho **exact pathwise lower envelope** nhưng các số thực nghiệm cũ vẫn thuộc **AOCCA shifted**, chưa đo envelope mới. Mã chấm điểm cũ trong `adversarial_observability.py::_aocca` còn trả về false sau một breach xuất hiện muộn, kể cả khi đã từng có PASS.

## Phạm vi bổ sung tối thiểu

**Không chạy lại:** N01 clean host 2,000, N01 Docker 500, Azure, bộ công cụ bảo mật tổng quát, hoặc toàn bộ 6 kịch bản N02 lịch sử.

**Chạy có ghép cặp các phương pháp trên cùng chuỗi:** N01; N01 + thay mỗi missing bằng `loss=1` (ablation đơn giản); AOCCA cũ (`shifted`); Huber; Huber + provenance (serial); Huber + thay missing bằng `loss=1` (diagnostic); và **Exact-Envelope AOCCA mới**. 2 dạng loss tiềm ẩn: unsafe `p=0.20`, safe `p=0.025`. Một đơn vị thống kê = một **quỹ đạo đầy đủ**; không dùng mỗi event làm mẫu độc lập.

### Các kịch bản bắt buộc

| Mã | Kịch bản | epsilon | mu | Tại sao cần |
|---|---|---:|---:|---|
| C0 | `clean` | 0 | 0 | exact phải khớp N01; phát hiện overhead và hồi quy |
| C1 | `missingness_0p05` | 0 | .05 | cô lập tác động thiếu quan sát được chọn theo latent loss |
| C2 | `contamination_missingness_0p05` | .05 | .05 | vấn đề trung tâm, đồng thời so Huber/serial |
| C3 | `missing_first_high_0p05` | 0 | .05 | kẻ tấn công che giấu **10 lỗi đầu tiên**, đúng ngân sách T=200 |
| C4 (nên chạy) | `contamination_0p05` | .05 | 0 | đối chứng: đóng góp đến từ coverage, không phải Huber nói chung |

Các kịch bản `missingness_0p05` và `contamination_missingness_0p05` dùng **bộ sinh nguyên gốc** trong ZIP. `missing_first_high_0p05` là bài kiểm thử mới có quy tắc tấn công định nghĩa trước. `expected_events=200` và mọi slot đều tồn tại có id độc lập ngay cả khi không nhận được loss. Dữ liệu latent cho thống kê chỉ hiện trong bản ghi chấm điểm, **không truyền vào input của bất kỳ phương pháp**.

### Cấu hình khóa

- `T=200`, `tau_unsafe=.20`, `tau_safe=.05`, `alpha_pass=alpha_fail=.05`, `lambda_pass=lambda_fail=.5` (Huber pass dùng dấu âm phù hợp nguồn).
- `replicates=2000` quỹ đạo **trên host cho mỗi kịch bản × mỗi regime**; khóa seed mới `20261101` (khác lịch sử `20261031`).
- Có thể chạy kiểm tra Docker 500 quỹ đạo với **seed độc lập mới**, không gộp host/Docker nếu dùng chung seed.
- **Không tuning ngưỡng, lambda, ngân sách hoặc tập kịch bản sau khi thấy kết quả.** Nếu sửa, gắn nhãn `exploratory` và cần holdout mới để kết luận độc lập.

## Chạy trên Windows PowerShell

Giải nén `assurancelab_AL-Q1-N01_N02_merged_evidence_handoff_2026-10-31(1).zip` vào một thư mục, ví dụ `reproducibility/R20_N02_targeted_MNAR/input_plan/results`. Giải nén **ZIP này** vào cùng thư mục hoặc giữ ngoài rồi trỏ chính xác `--project-root` đến thư mục chứa cả `source_snapshot/` lẫn `n02_extension/`.

Kiểm tra đại số và logic trước (không chạy chiến dịch):

```powershell
py -3 targeted_mnar_runner.py --project-root "reproducibility/R20_N02_targeted_MNAR/input_plan/results" --smoke
```

Chạy phần bổ sung (không cần N01 E1 cũ):

```powershell
py -3 targeted_mnar_runner.py --project-root "reproducibility/R20_N02_targeted_MNAR/input_plan/results" --replicates 2000 --horizon 200 --seed 20261101 --save-traces --out-dir "reproducibility/R20_N02_targeted_MNAR/input_plan/results"
```

Nếu chỉ muốn **tối thiểu C0–C3** (bỏ đối chứng C4), thêm:

```text
--scenarios clean,missingness_0p05,contamination_missingness_0p05,missing_first_high_0p05
```

Mã dùng thư viện chuẩn Python và nguồn AssuranceLab từ chính ZIP; **không sửa mã cũ** và không ghi đè kết quả đã có. Trước khi chạy chiến dịch mới cần xem/khóa mã `targeted_mnar_runner.py`, vì đây là cánh tay thực nghiệm bổ sung chứ chưa phải bản độc lập được kiểm chứng bên ngoài.

## Chỉ số cần nộp (bắt buộc)

1. `FP_any` (primary): tỷ lệ quỹ đạo latent unsafe **có bất cứ lần PASS** tại một thời điểm, kể cả nếu sau đó chuyển UNKNOWN/INTEGRITY_BREACH.
2. `first_pass_step`: vị trí event của PASS đầu tiên; p50 và p90 **chỉ trong nhóm có PASS**, báo cả n; nếu không có PASS ghi n=0/undefined.
3. `final_status`: bốn trạng thái cuối, nhưng **không lấy thay cho FP_any**.
4. `late_breach_after_pass`: số quỹ đạo đã từng PASS rồi sau đó mới bị phát hiện replay, delay, hoặc budget breach.
5. `safe_pass_rate`: tỷ lệ có PASS trong quỹ đạo safe (`p=.025`); `safe_fail_rate` và `UNKNOWN`/breach để đo trade-off.
6. Paired difference `Exact−AOCCA shifted`, khoảng tin cậy trên các cặp quỹ đạo **không bootstrap theo event**; Wilson 95% cho từng tỷ lệ.
7. `runtime` và bộ nhớ trong cùng điều kiện, **chỉ xem là thống kê hệ thống cục bộ**, không diễn giải thành latency sản xuất. Đo riêng peak memory bằng công cụ profiling nếu muốn đưa phát biểu về tài nguyên.
8. Thống kê các quỹ đạo không thuộc hợp đồng: schedule không hoàn chỉnh, thiếu vượt ngân sách, verifier/provenance không tin cậy; kết quả phải `UNKNOWN`/`INTEGRITY_BREACH` hoặc `NOT_COVERED`, không được xem là proof of calibration.

**Điều kiện thành công đúng:** tính phù hợp theorem → code phải qua kiểm tra deterministic; dưới null, các thử nghiệm độc lập được dùng để quan sát calibration nhưng **không thay chứng minh**. Nếu `Exact` hoàn toàn UNKNOWN khi `p=.025`, phải báo trung thực. Khi không có trusted schedule và giới hạn nhiễm bẩn kiểm chứng được, theorem **không** áp dụng; một ngân sách `eta_C` không tự xuất hiện từ việc đếm missing. Nếu simple impute-1 trùng Exact trong cell chỉ missing, đây là ablation đúng và phải giữ.

## Bài kiểm thử integrity ít tốn chi phí, không cần 2.000 seed

- `late replay`: cố tình cho PASS sớm rồi thêm bản ghi replay; báo `FP_any=1`, `final_status=INTEGRITY_BREACH`, `late_breach_after_pass=1`. Bài kiểm thử khẳng định **không xóa lịch sử phát hành**.
- `late delay violation`: tương tự, delay vượt `max_delay_seconds=2` sau khi đã PASS.
- `silent slot disappearance`: xóa hẳn một slot mà không gửi `coverage=False`; nếu không có lịch sự kiện độc lập, không thể cấp chứng nhận với bảo đảm theorem. Lịch slot đáng tin cậy phải là nguồn độc lập với kênh log có thể bị tấn công.
- `zero budget`: C0 Exact khớp N01 trong cùng trace.
- `corruption budget exceeded`: từ chối vận hành nếu khả năng vi phạm ngân sách không được xác minh; không tạo PASS dựa trên assumed bound bị phá vỡ.

## Gói ZIP gửi lại sau khi chạy

Gửi **một ZIP mới** (không sửa ZIP gốc), gồm thư mục `targeted_mnar_host/` với:

- `summary.json`
- `trajectory_metrics.csv` (một hàng trên mỗi method × quỹ đạo, có `first_pass_step`, `late_breach_after_pass`)
- `raw_input_trajectories.jsonl.gz` (nếu dùng `--save-traces`)
- `run_manifest.json`
- Source/commit của method Exact và runner; log unit tests và proof smoke; log lỗi/failed seeds (nếu có).
- Nếu chạy Docker độc lập: `targeted_mnar_docker/`, Dockerfile, image digest và metadata; **không gộp mẫu phụ thuộc**.

Các số đã chạy của N01 và N02 được giữ nguyên trong bài cũ; ZIP mới chỉ bổ sung cơ sở thực nghiệm cho định lý MNAR, so sánh công bằng và phát hiện PASS sớm.

## Phân loại còn thiếu sau gói này

- **Được xử lý:** theorem–algorithm–experiment mismatch về exact envelope; nguyên nhân false PASS do MNAR; trade-off safe power/abstention; first-vs-final verdict.
- **Còn điều kiện giả định, không thể “chạy cho biến mất”:** mức tin cậy của trusted event schedule, xác suất thất bại hợp đồng `eta_C`, giới hạn corruption không quan sát được. Chúng phải được coi là hợp đồng của hệ thống hoặc kiểm tra bằng nguồn độc lập.
- **Không bắt buộc chạy để hoàn thiện phiên bản bằng chứng hiện tại:** Azure/real enterprise, multi-organization, các loại attack chưa được nêu, toàn bộ N01 clean gốc. Chỉ cần bỏ phát biểu vượt bằng chứng.

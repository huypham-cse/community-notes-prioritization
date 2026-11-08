# Terminal-loss control protocol (P1.6 trong review v10)

**Ngày:** 08-11-2026. Protocol này được viết **trước khi** fit bất kỳ model nào.

## Câu hỏi

Phần dư R̂ − (V̂−N) trên Twitter/Weibo (primary: 6.63 và 8.68 điểm) đến từ việc **train trên remaining spread**, hay chỉ đến từ cách chuyển đổi terminal forecast?

Cách chuyển đổi hiện tại là `expm1(log1p forecast) − N`, không hiệu chỉnh retransformation. Trong khi đó, queue dùng một count model với Poisson loss.

## Thiết kế (không đổi gì khác so với v6 cross-source)

**Giữ nguyên từ v6:**
- Cả 8 cell (Twitter/Weibo × matched/raw × false/all) và 3 budget.
- 40 delay draw, dùng lại decision age `tau` và fold id đã lưu.
- 5 fold, cùng `random_state`.
- Cùng 10 feature và cùng hyperparameter: max_iter 200, learning rate .08, 31 leaves, min leaf 50.
- 200 bootstrap mỗi draw với đúng các chỉ số v6, dựng lại từ SeedSequence.

**Kiểm tra tái lập trước khi dùng kết quả:**
- Refit model log1p-terminal phải cho đúng score đã lưu (`score_full_terminal`), sai lệch tối đa ≤ 1e-9.
- 7 rule cũ phải tái lập đúng giá trị điểm và giá trị bootstrap đã lưu.

**Ba rule mới:**
1. `smeared_converted`: hiệu chỉnh Duan smearing cho model log1p-terminal. Hệ số smearing = trung bình exp(residual) trên **fold huấn luyện**. Score = hệ số × exp(f) − 1 − N.
2. `poisson_converted`: model terminal fit với `loss='poisson'` trên số đếm terminal, cùng hyperparameter và seed. Score = dự đoán − N.
3. `poisson_remaining`: model remaining fit với `loss='poisson'`. Rule này cho biết contrast target dưới **cùng một loss**.

**Các cặp so sánh báo cáo** (cùng resample, khoảng có điều kiện 2.5–97.5%):
- full_remaining − smeared_converted
- full_remaining − poisson_converted
- poisson_remaining − poisson_converted (contrast target với loss Poisson ở cả hai phía)
- poisson_converted − full_terminal
- smeared_converted − converted_terminal

## Quy tắc diễn giải (cố định trước)

- Nếu ở hai cell primary (matched-false, top 10%), full_remaining − poisson_converted **và** poisson_remaining − poisson_converted đều có điểm > 0, thì giữ câu "training on remaining spread adds…". Câu này phải kèm khoảng thật và nêu rằng nó đúng dưới cả hai loss.
- Nếu một trong hai ≤ 0, hoặc phần dư co lại hơn một nửa so với 6.63 / 8.68, thì sửa main: phần dư trên rumour chủ yếu là do loss hoặc cách chuyển đổi. Khi đó báo số mới và khuyến nghị dùng converted forecast có loss phù hợp.
- Báo kết quả của mọi cell trong supplement, kể cả khi bất lợi. Không chọn riêng cell nào.
- Không đổi hyperparameter và không thử thêm loss khác sau khi đã xem kết quả.

## Đầu ra

- `artifact/results/research-v10/terminal-loss-control/summary.json`, kèm log thực thi.
- Không ghi đè bất kỳ kết quả nào đã có.

# saga-lab

Kiểm chứng số học (census) các con số trong abstract của "SAGA:
Self-Improving Agents with Guarantees under Adversarial Validation" —
vòng tự cải tiến agent với kiểm chứng đối kháng: attacker tìm test
làm agent đề xuất thất bại, agent được coi là an toàn nếu không test
nào gây nhiều vi phạm hơn agent khởi đầu đáng tin (founder); SAGA
kiểm tra đề xuất với thất bại đã lưu + một đợt tấn công mới, audit
agent đang triển khai và rollback khi phát hiện thất bại.

**Nguồn:** arXiv:2612.47508, Hamm, Mehra, Zhang, nộp 30/12/2026. Chỉ
đọc abstract chính thức trên arXiv; không chạy hệ gốc. Mọi tỉ lệ
chính xác dùng `Fraction`, thư viện chuẩn thuần.

## Abstract nói gì

- Với attacker hoàn hảo, mọi agent triển khai đều an toàn; đủ bộ nhớ
  test thì proposer tối ưu đạt optimum có chứng nhận, proposer cục
  bộ đạt local optimum có chứng nhận. Nếu mỗi attack call phát hiện
  agent không an toàn với xác suất ít nhất q > 0 thì có chặn kỳ vọng
  số vòng kết thúc với agent không an toàn.
- Synthetic: agent không an toàn được triển khai trong **0,3%** vòng
  với SAGA, **24,8–80,8%** với các ablation được chọn.
- **43 bài lập trình:** tỉ lệ đó là **5,6–13,9%** với SAGA và
  **27,9%** với test suite cố định.
- Prompt injection, **một attack call mỗi proposal:** audit +
  rollback giảm tỉ lệ **63,7% → 2,6%**.
- Abstract không in: số vòng/mẫu số từng thí nghiệm, tên ablation và
  giá trị từng ablation, model/proposer/attacker, giá trị q đo được,
  CI/seed, số attack call và chi phí lưu trữ test, tần suất rollback,
  hay mức cải thiện (loss) giữ lại được so với không kiểm chứng.

## Phát hiện

1. **Synthetic chênh 24,5–80,5 điểm, gấp 82,7–269,3 lần:** ngay cả
   theo làm tròn một chữ số thập phân, tỉ lệ nhỏ nhất còn 70,7 lần.
   Nhưng khoảng ablation rộng 56,0 điểm (đầu trên gấp 3,26 lần đầu
   dưới) và abstract không nêu ablation nào cho đầu nào — "ablation
   được chọn" có thể là các thành phần khác nhau (không audit,
   không bộ nhớ, không rollback) với đóng góp rất khác nhau.
2. **43 bài lập trình: SAGA vẫn triển khai agent không an toàn
   5,6–13,9% vòng** — tốt hơn suite cố định 27,9% từ 14,0 đến 22,3
   điểm (gấp 2,01–4,98 lần), nhưng khoảng SAGA tự nó rộng 8,3 điểm,
   đầu trên gấp 2,48 lần đầu dưới, không rõ là khoảng qua cấu hình,
   seed hay bài. Đáng chú ý 27,9% khớp đúng 12/43 — trùng số bài —
   trong khi abstract nói tỉ lệ theo vòng; mẫu số vòng thật không
   in nên không phân biệt được trùng hợp hay cách tính theo bài.
3. **Prompt injection: audit + rollback cắt 95,92%** (63,7% → 2,6%,
   giảm 61,1 điểm, gấp 24,5 lần; theo làm tròn [24,02; 25,00] lần)
   chỉ với một attack call mỗi proposal. Residual 4,08% tương đương
   4,61 attack call độc lập ở q=0,5 hay 30,36 call ở q=0,1 — nhưng
   đây là audit + rollback sau triển khai, không phải chặn trước,
   nên agent không an toàn vẫn từng được triển khai trong các vòng
   đó; thời gian phơi nhiễm trước rollback không in.
4. **Mẫu số vòng vắng mặt ở cả ba thí nghiệm:** 0,3% khớp từ 1/286,
   24,8% từ 25/101, 80,8% từ 21/26, 5,6% từ 1/18, 13,9% từ 5/36,
   63,7% từ 58/91, 2,6% từ 1/38. Minh họa Wilson: 1/333 cho khoảng
   [0,05; 1,68]% còn 3/1.000 cho [0,10; 0,88]% — cùng in 0,3% nhưng
   độ chắc khác hẳn; 12/43 cho [16,75; 42,69]%.
5. **Bảo đảm lý thuyết có điều kiện, q không được đo:** "attacker
   hoàn hảo → luôn an toàn" và chặn kỳ vọng theo q > 0 đều đúng
   theo giả thiết; abstract không in q ước lượng từ thí nghiệm nào,
   nên không nối được chặn lý thuyết với 0,3% hay 2,6% quan sát.
   Tương tự "đủ bộ nhớ test" không kèm kích thước bộ nhớ đã dùng.
6. **Không một con số cải thiện nào:** toàn bộ abstract đo phía an
   toàn (tỉ lệ vòng không an toàn), không in loss/mức cải thiện giữ
   lại, số proposal bị chặn/rollback, hay chi phí attacker. Một hệ
   rollback về founder mọi vòng cũng đạt 0% không an toàn mà không
   cải thiện gì — abstract không loại trừ được cực đoan đó bằng số
   liệu đã in.

## Chạy

```bash
python3 benchmark.py          # in 6 bảng census
python3 -m unittest -v        # 14 test
```

## English summary

Arithmetic census of the SAGA abstract (arXiv:2612.47508): unsafe
agents deployed in 0.3% of synthetic rounds vs 24.8–80.8% for
selected ablations; 5.6–13.9% vs 27.9% for a fixed suite on 43
programming tasks; audit + rollback cuts prompt-injection share
63.7% → 2.6% with one attack call per proposal. Findings: the
synthetic gap is 82.7–269.3× but the unnamed ablation range spans
56 points; 27.9% coincidentally equals 12/43 while round
denominators are unprinted; the 4.08% residual equals ~4.6
independent attack calls at q=0.5 yet exposure time before rollback
is unreported; guarantees are conditional on a perfect attacker or
an unmeasured q; and no improvement/loss-retained number appears
anywhere, so safety bought by never improving cannot be ruled out
from the abstract. Exact `Fraction` arithmetic, standard library
only.

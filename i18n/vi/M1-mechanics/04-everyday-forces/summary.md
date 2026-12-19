---
title: Tóm tắt
source: content/M1-mechanics/04-everyday-forces/summary.md
source_hash: "16c5448a"
translator: agent:m1ch04
reviewed_by: ""
---

Phần tóm tắt này bao gồm các lực của các Mục 4.1 đến 4.6, cách dùng chúng trong chuyển động tròn và hai bài thí nghiệm.

- Trọng lượng của một vật là lực hút của Trái Đất lên vật đó, $\mathbf{F}_g = m\mathbf{g}$ (@eq:weight). Nó là một lực, đo bằng niutơn, không phải khối lượng đo bằng kilôgam. Gần mặt đất, $g$ thay đổi chưa đến 1 phần trăm từ nơi này sang nơi khác.
- Phản lực pháp tuyến $\mathbf{F}_N$ của một bề mặt là một lực liên kết. Nó hướng ra khỏi bề mặt, không bao giờ âm, và có độ lớn đúng bằng mức mà chuyển động của vật đòi hỏi. Nó chỉ bằng trọng lượng khi vật nằm yên hoặc chuyển động với vận tốc không đổi trên mặt nằm ngang, và không có lực thẳng đứng nào khác.
- Cân đo phản lực pháp tuyến, không đo trọng lượng. Trong thang máy có gia tốc theo phương thẳng đứng $a_y$, trọng lượng biểu kiến là $F_N = m(g + a_y)$ (@eq:apparent-weight), và nó bằng không khi rơi tự do.
- Mô hình ma sát khô (@mod:dry-friction): lực ma sát nghỉ có thể có độ lớn bất kì, tối đa bằng $\mu_s F_N$ (@eq:static-friction), còn lực ma sát trượt có độ lớn $\mu_k F_N$ và ngược chiều trượt (@eq:kinetic-friction), với $\mu_k < \mu_s$ cho hầu hết các cặp vật liệu. Các hệ số ma sát được đo chứ không tính ra, và chúng không phụ thuộc vào diện tích tiếp xúc biểu kiến, vì diện tích tiếp xúc thực tăng theo $F_N$.
- Mô hình không đúng với cao su, với hiện tượng dính-trượt (stick-slip), với bề mặt được bôi trơn và với kim loại sạch trong chân không. Các hệ số của nó thay đổi một lượng cỡ vài lần 0,01 theo tốc độ và theo thời gian tiếp xúc.
- Một vật trên mặt phẳng nghiêng đứng yên chừng nào $\tan\theta \le \mu_s$ (@eq:repose). Góc nghiêng lớn nhất như vậy là góc nghỉ.
- Trên mặt phẳng nghiêng, chọn các trục dọc theo và vuông góc với mặt nghiêng. Trọng lượng có thành phần $mg\sin\theta$ dọc theo mặt nghiêng và $mg\cos\theta$ ép vào mặt nghiêng (@eq:slope-components). Không có ma sát, $a = g\sin\theta$; có ma sát trượt, $a = g(\sin\theta - \mu_k\cos\theta)$ (@eq:slope-friction). Trong cả hai trường hợp, khối lượng triệt tiêu.
- Sợi dây kéo chếch lên một góc $\phi$ so với mặt đất nâng bớt một phần trọng lượng. Lực kéo để vật đi đều nhỏ nhất khi $\tan\phi = \mu_k$ (@eq:sledge-best).
- Định luật Hooke (@mod:hooke): một lò xo bị dời đi một đoạn $x$ khỏi vị trí tự nhiên kéo ngược lại bằng lực $F_x = -kx$ (@eq:hooke), cho tới giới hạn đàn hồi. Khi đủ gần một vị trí cân bằng, mọi lực trơn đều là một lực Hooke.
- Các lò xo mắc nối tiếp cùng chịu một lực, và $1/k = 1/k_1 + 1/k_2$ (@eq:springs-series). Các lò xo mắc song song có cùng độ giãn, và $k = k_1 + k_2$ (@eq:springs-parallel).
- Vật gắn với lò xo tuân theo $m\ddot{x} = -kx$, và chuyển động theo $x = A\cos(\omega t - \varphi)$ với $\omega = \sqrt{k/m}$ (@der:oscillator-solution). Chu kì $2\pi\sqrt{m/k}$ không phụ thuộc vào biên độ.
- Lực căng của dây là lực kéo của phần dây này lên phần dây kế tiếp. Dây lí tưởng (@mod:ideal-rope) có lực căng như nhau tại mọi điểm, và ròng rọc lí tưởng chỉ đổi hướng của nó. Với $n$ đoạn dây trên khối ròng rọc động, lực kéo bằng $W/n$.
- Một sợi dây quấn quanh cọc giữ được tải tới $F_{T,2}e^{\mu_s\theta}$, theo phương trình tời (@eq:capstan). Mỗi vòng nhân tải lên cùng một thừa số, và bán kính của cọc không ảnh hưởng.
- Lực cản ngược chiều với vận tốc so với chất lưu. Nó là bậc nhất, $F_D = bv$, với vật nhỏ chuyển động chậm, và bậc hai, $F_D = \tfrac12 C_\mathrm{D}\rho A v^2$, với vật lớn chuyển động nhanh (@mod:drag). Số Reynolds $\rho v d/\eta$ cho biết định luật nào áp dụng.
- Một vật đang rơi tiến dần tới tốc độ giới hạn, tại đó lực cản bằng trọng lượng; với lực cản bậc hai $v_t = \sqrt{2mg/(C_\mathrm{D}\rho A)}$ (@eq:terminal-speed). Khi rơi không vận tốc đầu, $v = v_t\tanh(gt/v_t)$ (@eq:fall-tanh), nên sau vài lần $v_t/g$ vật rơi với tốc độ $v_t$.
- Một vật chuyển động trên đường tròn với tốc độ không đổi cần hợp lực $mv^2/r$ hướng vào tâm (@eq:centripetal-force). Lực hướng tâm này không phải một lực mới: nó là tổng các lực của chương này.
- Trên khúc cua phẳng, lực ma sát nghỉ là lực hướng tâm, và $v_\text{max} = \sqrt{\mu_s g r}$ (@eq:flat-curve-vmax). Một khúc cua nghiêng góc $\theta$ không cần lực ma sát ở tốc độ thiết kế, tại đó $\tan\theta = v^2/(gr)$ (@eq:banked-curve). Ở đỉnh vòng nhào lộn, toa bám đường ray khi $v \ge \sqrt{gr}$ (@eq:loop-top).
- Thí nghiệm tấm ván nghiêng (@lab:friction-tilt) cho $\mu_s = 0{,}46 \pm 0{,}01$ và $\mu_k = 0{,}355 \pm 0{,}016$ trong bản ghi mẫu mô phỏng, nên $\mu_k < \mu_s$. Bản ghi mô phỏng của thí nghiệm tờ lọc (@lab:coffee-filters) cho $v_t \propto m^p$ với $p = 0{,}495 \pm 0{,}009$, khớp với lực cản bậc hai và loại bỏ lực cản bậc nhất.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Ở đâu |
| --- | --- | --- |
| $m$ | khối lượng | @sec:weight-and-normal-force |
| $\mathbf{g}$ | gia tốc rơi tự do; $g > 0$ là độ lớn của nó | @sec:weight-and-normal-force |
| $\mathbf{F}_g$ | trọng lượng, $m\mathbf{g}$; là lực, không bao giờ là khối lượng | @sec:weight-and-normal-force |
| $\mathbf{F}_N$ | phản lực pháp tuyến; không viết N, vì N được đọc là niutơn | @sec:weight-and-normal-force |
| $\mathbf{F}_f$ | lực ma sát | @sec:friction |
| $F_{f,s}$ | lực ma sát nghỉ | @sec:friction |
| $F_{f,k}$ | lực ma sát trượt | @sec:friction |
| $\mu_s$ | hệ số ma sát nghỉ | @sec:friction |
| $\mu_k$ | hệ số ma sát trượt | @sec:friction |
| $\theta$ | một góc; ở đây là góc nghiêng của mặt phẳng nghiêng so với phương ngang | @sec:slopes |
| $k$ | độ cứng của lò xo | @sec:springs |
| $F_T$ | lực căng; $T$ vẫn dành cho chu kì | @sec:tension |
| $\mathbf{F}_D$ | lực cản; bậc nhất $bv$, bậc hai $\tfrac12 C_\mathrm{D}\rho A v^2$ | @sec:drag |
| $C_\mathrm{D}$ | hệ số cản | @sec:drag |
| $\rho$ | khối lượng riêng | @sec:drag |
| $v_t$ | tốc độ giới hạn | @sec:drag |
| $r$ | bán kính của quỹ đạo tròn | @sec:forces-in-circles |
| $v$ | tốc độ | @sec:forces-in-circles |

@fig:summary-forces-table vẽ sáu lực của chương cạnh nhau, mỗi lực với màu mũi tên và định luật của nó.

::: figure fig:summary-forces-table {fig=m1-04-summary-forces-table width=1.0}
Sáu lực của chương này. Mỗi hình vẽ một lực tác dụng lên một vật, với mũi tên có màu mà sách dùng cho lực đó, và định luật của lực bên dưới. Trọng lượng, lực lò xo, lực ma sát trượt và lực cản có công thức cho độ lớn của chúng từ trạng thái của vật. Phản lực pháp tuyến, lực ma sát nghỉ và lực căng nhận độ lớn mà chuyển động đòi hỏi.
:::

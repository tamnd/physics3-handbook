---
title: Các bài toán đã giải được
source: content/Q2-quantum-mechanics/99-back/04-q2-solved-problems.md
source_hash: "7b9f5977"
translator: agent
reviewed_by: ""
---

Trong cơ học lượng tử, ít bài toán có lời giải viết ra được thành công thức. Trang này gom lại những bài như thế trong cuốn sách. Khi gặp một bài toán mới, hãy xem ở đây trước: nhiều khi nó chính là một trong các bài này, hoặc là một bài trong số đó có thêm một thay đổi nhỏ.

| Bài toán | Các mức, hoặc kết quả | Trạng thái và điều kiện |
| --- | --- | --- |
| hạt tự do | mọi $E = \hbar^2k^2/(2m)$ | @eq:wfn-plane |
| hộp có tường cứng | $E_n = n^2h^2/(8ma^2)$ | @eq:sst-box |
| giếng sâu hữu hạn | từ $\zeta = z\tan z$ hoặc $\zeta = -z\cot z$, với $z^2 + \zeta^2 = z_0^2$ | @eq:sst-branches; số mức @eq:sst-count |
| hai trạng thái liên kết với nhau | $E_0 \pm \sqrt{(\Delta/2)^2 + (d\mathcal{E})^2}$ | @eq:brk-ammonia-field, @eq:ptb-two-levels |
| bậc | $R = (k_1 - k_2)^2/(k_1 + k_2)^2$ | @eq:tnl-step-rt |
| rào có tường thẳng đứng | $T$ tính từ $\sinh^2\kappa a$ khi ở dưới đỉnh, từ $\sin^2k_2a$ khi ở trên đỉnh | @eq:tnl-barrier, @eq:tnl-over |
| dao động tử | $E_n = (n + \frac12)\hbar\omega$ | @eq:qho-states; quả đồi đu đưa @eq:qho-coherent |
| hộp ba chiều | tổng của ba hộp | @eq:agm-box |
| vòng tròn | $E = \hbar^2m_l^2/(2mR^2)$ | @eq:agm-ring-levels |
| phân tử quay | $E_l = \hbar^2l(l + 1)/(2I)$ | @eq:agm-turning, với các hàm cầu của @sec:agm-harmonics |
| hộp hình cầu, $l = 0$ | $E = n^2h^2/(8mR^2)$ | @eq:agm-round-zero |
| hiđrô | $E_n = -E_\mathrm{R}/n^2$, có $n^2$ trạng thái | @eq:hyd-series, @eq:hyd-recursion |
| spin một nửa trong từ trường | hai mức cách nhau $\hbar\lvert\gamma\rvert B$ | @eq:spn-n-state, @eq:spn-larmor |
| hai spin liên kết | triplet $+\frac14\hbar^2$, singlet $-\frac34\hbar^2$ | @eq:spn-triplet, @eq:spn-scalar |
| hai trạng thái trong một trường dao động | $P_2$ lên xuống với $\sqrt{\Omega^2 + \delta^2}$ | @eq:tdp-rabi |

: Các bài toán có lời giải chính xác. Bài cuối cùng chỉ chính xác khi ta giữ riêng phần của trường quay cùng với trạng thái. {#tbl:q2-solved}

Với mọi bài toán khác, bạn cần một phương pháp. Hãy bắt đầu bằng một hình vẽ của $U(x)$ và một ước lượng thô từ hệ thức bất định. Rồi lần lượt hỏi những câu sau.

| Câu hỏi | Khi đó hãy dùng | Ở đâu |
| --- | --- | --- |
| Đây có phải một bài toán đã giải, thêm một thay đổi nhỏ không? | bậc một: giá trị trung bình của thay đổi | @eq:ptb-first |
| Bậc một bằng không, hoặc bạn cần thêm chữ số? | bậc hai: các mức khác đẩy mức này | @eq:ptb-second |
| Có nhiều trạng thái cùng chung mức ấy không? | bảng số của thay đổi giữa các trạng thái này | @eq:ptb-table |
| Bạn chỉ cần mức thấp nhất? | một hàm thử: năng lượng trung bình của nó không bao giờ quá thấp | @eq:vwk-bound |
| $U(x)$ có thay đổi chậm trên một bước sóng không? | quy tắc WKB cho các mức | @eq:vwk-rule |
| Hạt có phải vượt một cái rào hình dạng bất kì không? | tích phân của $\kappa$ | @eq:tnl-gamow, @eq:vwk-tunnel |
| Có gì đó thay đổi theo thời gian, và nó yếu? | bậc một theo thời gian | @eq:tdp-first |
| Trạng thái có gặp một dải dày đặc các trạng thái khác không? | quy tắc vàng | @eq:tdp-golden |
| Bạn cần những con số, cho $U(x)$ bất kì? | một cái lưới và một ma trận | @eq:sst-grid |

: Các phương pháp cho một bài toán không có lời giải chính xác. {#tbl:q2-methods}

Khi nào có thể, hãy dùng hai phương pháp. Nếu một hàm thử và một cái lưới cho cùng kết quả, bạn tin được cả hai. Nếu chúng không khớp, bạn đã tìm ra một chỗ sai trước khi có ai khác tìm ra nó.

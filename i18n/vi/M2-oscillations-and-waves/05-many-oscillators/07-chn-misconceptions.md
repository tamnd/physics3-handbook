---
title: Các quan niệm sai
source: content/M2-oscillations-and-waves/05-many-oscillators/07-chn-misconceptions.md
source_hash: "e15a4a43"
translator: agent:e1ch02
reviewed_by: ""
---

Năm [ý sai]{.idx key="quan niệm sai!về các chuỗi"} về các chuỗi là phổ biến, kể cả ở những học sinh tìm được các mode. Mỗi ý dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:chn-infinite-modes (Một chuỗi có nhiều mode như một sợi dây)
Một chuỗi gồm $N$ khối lượng có $N$ mode, không hơn (@sec:chn-sine-modes). Dạng của mode $N + 1$ bằng không tại mọi khối lượng, và mode $N + 2$ là mode $N$ đổi dấu. Một sợi dây có một mode cho mỗi $n$, vì nó có một điểm ở mọi vị trí.
:::

::: misconception mis:chn-harmonics (Các mode của một sợi dây xâu hạt là bội số của mode thấp nhất)
Trên một sợi dây trơn, $f_n = nf_1$. Trên một chuỗi, $f_n$ tăng theo $\sin(n\pi/(2(N + 1)))$ (@eq:chn-omega-n), nên các mode cao bị tụt lại. Với năm hạt của bài thực hành ở @sec:chn-beaded-string, lý thuyết cho $f_5 = 3.73f_1$, và các số đọc mô phỏng cho $3.71f_1$, không phải $5f_1$.
:::

::: misconception mis:chn-any-frequency (Một chuỗi truyền được sóng ở mọi tần số)
Không mode nào nhanh hơn $\omega_\mathrm{max} = 2\sqrt{\kappa/m}$ (@eq:chn-cut-off). Lắc đầu một chuỗi ở tần số cao hơn giá trị đó, và dao động giảm theo một hệ số cố định từ mỗi khối lượng sang khối lượng kế tiếp. Không có gì truyền dọc theo chuỗi (@sec:chn-dispersion).
:::

::: misconception mis:chn-short-fast (Một sóng ngắn hơn luôn có tần số cao hơn)
Trên một chuỗi, điều này chỉ đúng tới $ka = \pi$, tức bước sóng $2a$. Một sóng ngắn hơn cho cùng các độ dịch chuyển tại các khối lượng như sóng dài hơn với $2\pi/a - k$, nên nó là cùng một chuyển động, ở tần số thấp hơn (@sec:chn-dispersion, @fig:chn-mis-short-waves). Một sóng có bước sóng $1.5a$ chuyển động như một sóng $3a$, với $\omega = 1.73\,\omega_0$, thấp hơn $2\omega_0$ của sóng $2a$.
:::

::: figure fig:chn-mis-short-waves {fig=m2-05-mis-short-waves width=0.75}
Đường cong tán sắc của một chuỗi, vẽ qua khỏi tần số cắt tới $ka = 2\pi$. Hai chấm có cùng tần số: sóng có $ka = 4\pi/3$, bước sóng $1.5a$, là cùng một chuyển động với sóng có $ka = 2\pi/3$, bước sóng $3a$. Đường đứt nét là một sợi dây trơn, trên đó một sóng ngắn hơn luôn có tần số cao hơn.
:::

::: misconception mis:chn-mode-drive (Một mode cần được kích thích liên tục để tiếp tục)
Một [mode chuẩn]{.idx key="mode chuẩn!là chuyển động tự do"} là một chuyển động tự do. Cho các khối lượng bắt đầu theo dạng của mode $n$, và chúng giữ dạng đó ở $\omega_n$ mà không cần lực nào từ bên ngoài (@eq:chn-superposition). Trong bài thực hành ở @sec:chn-beaded-string, bàn tay chỉ khởi động mode, và máy quay ghi lại dao động tự do. Ma sát làm nó tắt dần chậm.
:::

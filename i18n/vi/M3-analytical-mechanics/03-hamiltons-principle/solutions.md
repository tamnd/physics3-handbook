---
title: Lời giải
source: content/M3-analytical-mechanics/03-hamiltons-principle/solutions.md
source_hash: "64ee554b"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:act-ready
1. $\int_0^T t(T - t)\,\mathrm{d}t = T^3/2 - T^3/3 = T^3/6$, và $\int_0^T (T - 2t)^2\,\mathrm{d}t = T^3/3$.
2. Nó quay về sau $T = 2v_0/g$, nên $v_0 = \tfrac12 gT = \qty{4.91}{m/s}$. Độ cao lớn nhất của nó là $v_0^2/(2g) = gT^2/8 = \qty{1.23}{m}$.
3. Cả hai đều bằng $T/2$: tổng của chúng là $T$, và chúng bằng nhau do tính đối xứng của nửa sóng.
4. $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 kx^2$, nên $m\ddot x + kx = 0$.
5. Sau nửa chu kì, \qty{1.0}{s}. Không: $x = (v_0/\omega_0)\sin\omega_0 t$ bằng không tại $t = \pi/\omega_0$ với mọi $v_0$.
:::

::: answer chk:act-action
1. Một jun là $\mathrm{kg\,m^2/s^2}$, nên một jun giây là $\mathrm{kg\,m^2/s}$, đơn vị của $mvr$.
2. Với $v_x = 0$ và $a = 1$, $S = -mg^2T^3/24 = \qty{-4.81}{J.s}$. Một quả bóng được giữ yên ở độ cao của bàn tay có $K = U = 0$, nên $S = 0$. Đường đi thật có tác dụng nhỏ hơn.
3. $\qty{0.370}{J.s/m^2} \times (\qty{0.20}{m})^2 = \qty{0.0148}{J.s}$.
4. Mọi đường đi có cùng chuyển động theo phương ngang, $x = v_xt$, và phần ngang của $K$ không phụ thuộc vào độ cao.
:::

::: answer chk:act-principle
1. Các đường đi phải bắt đầu và kết thúc ở nơi chuyển động bắt đầu và kết thúc, tại các thời điểm cho trước. Nếu $\eta$ không bằng không ở đó, số hạng $[(\partial\mathcal{L}/\partial\dot q)\,\eta]$ ở hai đầu sẽ còn lại.
2. $\partial\mathcal{L}/\partial x = -kx$ và $\frac{\mathrm{d}}{\mathrm{d}t}(\partial\mathcal{L}/\partial\dot x) = m\ddot x$, nên $m\ddot x = -kx$.
3. $\delta S = +\qty{0.937}{J.s/m} \times \qty{0.010}{m} = \qty{0.0094}{J.s}$: tác dụng tăng.
4. $v_x = \qty{6.0}{m}/\qty{1.2}{s} = \qty{5.0}{m/s}$ theo phương ngang, và $\tfrac12 gT = \qty{5.89}{m/s}$ hướng lên.
:::

::: answer chk:act-minimum
1. Với $U = mgz$, $U'' = 0$, nên độ biến thiên là $\tfrac12 m\int\dot\eta^2\,\mathrm{d}t$, dương với mọi độ uốn và mọi thời gian bay.
2. Nửa chu kì của dao động nhỏ, $\pi\sqrt{l/g} = \qty{1.00}{s}$.
3. Độ uốn $n$ làm giảm tác dụng nếu $n < \omega_0 T/\pi$. Với $T = \qty{1.5}{s}$ chỉ có $n = 1$; với $T = \qty{2.5}{s}$, có $n = 1$ và $n = 2$.
4. Tại $x = 0$, sau nửa chu kì, $t = \qty{1.0}{s}$, bất kể tốc độ của chúng.
:::

::: answer chk:act-why
1. $\varepsilon_\hbar = \sqrt{4\hbar T/(\pi^2 m)}$ với $m = \qty{1.0e-9}{kg}$ cho \qty{2.1e-13}{m}, một phần năm trăm kích thước của một nguyên tử.
2. $S/h = \qty{0.599}{J.s}/\qty{6.63e-34}{J.s} = 9{,}0 \times 10^{32}$ vòng.
3. Xa đường đi dừng, tác dụng đổi nhiều $\hbar$ giữa các đường đi lân cận, nên các mũi tên của chúng chỉ mọi hướng. Gần nó tác dụng không có biến thiên bậc nhất, nên các mũi tên lân cận chỉ gần như cùng một hướng.
4. Đường đi thật là dừng, không phải lúc nào cũng nhỏ nhất. Một nguyên lí về đường đi chỉ nói rằng biến thiên bậc nhất bằng không.
:::

::: answer chk:act-constraints
1. Liên kết chỉ đi vào $S'$ dưới dạng $\lambda f$, nên một độ uốn $\delta\lambda$ làm $S'$ đổi một lượng $\int f\,\delta\lambda\,\mathrm{d}t$. Lượng này bằng không với mọi $\delta\lambda$ chỉ khi $f = 0$ tại mọi thời điểm.
2. Mọi độ dài gấp đôi so với @ex:act-chain, và đường dây xích giữ nguyên hình dạng khi mọi độ dài cùng co giãn. Vậy độ võng là $2 \times \qty{0.265}{m} = \qty{0.531}{m}$.
3. $F = mgtz$, vì $\mathrm{d}F/\mathrm{d}t = mgz + mgt\dot z$.
4. Ở đây $A = \qty{-2.0}{m/s^2}$, nên quả bóng rơi với gia tốc $g + A = \qty{7.8}{m/s^2}$.
:::

::: answer chk:act-numerical
1. $(t + \Delta t)^2 - 2t^2 + (t - \Delta t)^2 = 2\,\Delta t^2$, như nhau tại mọi $t$. Vậy một hàm bậc hai thỏa mãn đúng quy tắc lưới của trọng trường đều.
2. $m\delta^2/\Delta t = \qty{0.15}{kg} \times (\qty{0.10}{m})^2/\qty{0.05}{s} = \qty{0.030}{J.s}$.
3. $q_2 = 2 \times \qty{0.4415}{m} - 0 - g\,(\qty{0.1}{s})^2 = \qty{0.7849}{m}$. Parabol cho $\tfrac12 g \times \qty{0.2}{s} \times \qty{0.8}{s} = \qty{0.7848}{m}$, như nhau đến mức làm tròn của $q_1$.
4. Quá nửa chu kì, đường đi thật là một điểm yên ngựa: một số độ uốn làm giảm tác dụng của nó. Hồi phục chỉ đi xuống dốc, nên nó trượt đi theo một độ uốn như vậy, và $S_\mathrm{d}$ giảm mãi không dừng.
:::

::: answer chk:act-lab
1. Độ uốn đi vào số hạng động năng dưới dạng bình phương, nên độ cong là $\pi^2 m/(4T)$ với mọi đường đi theo dõi được. Độ dốc tại $\varepsilon = 0$ là biến thiên bậc nhất, và nó chỉ bằng không nếu đường đi quay được làm tác dụng dừng.
2. Độ tản mát của các dấu thêm vào bình phương tốc độ một độ lệch hệ thống tăng theo $1/\Delta t$. Khi dùng mọi khung hình nó là \qty{5.8}{mJ.s}, và khi dùng một trong bốn chỉ còn \qty{0.6}{mJ.s}.
3. Mọi số trong bảng tăng $1/58$, tức 1,7 phần trăm. Đáy ở nguyên chỗ cũ, vì mọi tác dụng nhân với cùng một thừa số.
:::

## Bài tập

::: answer exr:act-earth-orbit
(a) \qty{2.5e41}{J.s}. (b) $2{,}4 \times 10^{75}\,\hbar$.
:::

::: solution exr:act-earth-orbit
(a) Động năng là $\tfrac12 Mv^2 = \tfrac12 (\qty{5.97e24}{kg})(\qty{2.98e4}{m/s})^2 = \qty{2.65e33}{J}$. Với $U = -2K$, $\mathcal{L} = K - U = 3K$, như nhau tại mọi thời điểm. Vậy $S = 3KT = 3 \times \qty{2.65e33}{J} \times \qty{3.156e7}{s} = \qty{2.5e41}{J.s}$. (b) Chia cho \qty{1.055e-34}{J.s}: $2{,}4 \times 10^{75}$. Quỹ đạo của Trái Đất xa cơ học lượng tử hết mức có thể.
:::

::: answer exr:act-triangle
(a) $S = 2mh^2/T - \tfrac12 mghT$. (b) $h = gT^2/8 = \qty{1.23}{m}$, và $S = -mg^2T^3/32 = \qty{-0.451}{J.s}$. (c) Đường đi thật có \qty{-0.601}{J.s}, thấp hơn \qty{0.150}{J.s}.
:::

::: solution exr:act-triangle
(a) Tốc độ là $2h/T$ trên cả hai nửa, nên $\int\dot z^2\,\mathrm{d}t = 4h^2/T$. Độ cao tăng và giảm theo các đoạn thẳng, nên giá trị trung bình của nó là $h/2$ và $\int z\,\mathrm{d}t = hT/2$. Khi đó $S = \tfrac12 m(4h^2/T) - mg(hT/2) = 2mh^2/T - \tfrac12 mghT$. (b) $\mathrm{d}S/\mathrm{d}h = 4mh/T - \tfrac12 mgT = 0$ cho $h = gT^2/8$, đỉnh của đường đi thật. Khi đó $S = 2m g^2T^3/64 - mg^2T^3/16 = -mg^2T^3/32$. Với $m = \qty{0.15}{kg}$ và $T = \qty{1.0}{s}$ giá trị này là \qty{-0.451}{J.s}. (c) Đường đi thật có $-mg^2T^3/24 = \qty{-0.601}{J.s}$. Ngay cả đường đi tốt nhất có dạng này cũng thua parabol, như nguyên lí Hamilton nói là phải thế.
:::

::: answer exr:act-wrong-sign
(a) $\ddot z = +g$. (b) Nó sẽ tăng tốc hướng lên, ra xa mặt đất, với gia tốc \const{g}.
:::

::: solution exr:act-wrong-sign
(a) Với $\mathcal{L}' = \tfrac12 m\dot z^2 + mgz$, $\partial\mathcal{L}'/\partial z = +mg$ và $\frac{\mathrm{d}}{\mathrm{d}t}(\partial\mathcal{L}'/\partial\dot z) = m\ddot z$, nên $m\ddot z = +mg$. (b) Quả bóng sẽ không bao giờ rơi xuống: nó tăng tốc hướng lên nhanh như một quả bóng thật tăng tốc hướng xuống. Dấu của $U$ trong $\mathcal{L}$ là thứ làm cho lực hướng xuống theo độ dốc của thế năng.
:::

::: answer exr:act-lemma
(c) $f = 0$ tại mọi thời điểm giữa hai đầu.
:::

::: solution exr:act-lemma
(a) Vì $f$ liên tục và $f(t_0) > 0$, nó vẫn lớn hơn $\tfrac12 f(t_0)$ trên một khoảng $a < t < b$ nào đó quanh $t_0$. (b) Hàm $(t - a)^2(b - t)^2$ và đạo hàm bậc nhất của nó bằng không tại $a$ và tại $b$. Vậy $\eta$ và $\dot\eta$ liên tục qua hai đầu của khoảng, và đó là tất cả những gì phép tích phân từng phần cần. Trên khoảng đó cả $f$ và $\eta$ đều dương, và bên ngoài $\eta = 0$, nên $\int f\eta\,\mathrm{d}t > 0$. Điều này mâu thuẫn với giả thiết. (c) Vậy $f(t_0) > 0$ là không thể, và cùng lập luận với $-f$ loại trừ $f(t_0) < 0$. Do đó $f = 0$ ở mọi nơi giữa hai đầu.
:::

::: answer exr:act-free-end
(b) $z = gTt - \tfrac12 gt^2$: quả bóng bắt đầu với $gT = \qty{7.85}{m/s}$ và ở đỉnh của nó, \qty{3.14}{m}, tại $T$. (c) $S(v_0) = \tfrac12 mv_0^2 T - mgv_0T^2 + \tfrac13 mg^2T^3$, nhỏ nhất tại $v_0 = gT$, với $S = -mg^2T^3/6 = \qty{-1.23}{J.s}$.
:::

::: hint exr:act-free-end
Làm lại phép suy dẫn của @der:act-euler-lagrange, nhưng giữ lại biểu thức trong ngoặc tại $t_2$, nơi $\eta(t_2)$ không nhất thiết bằng không. Các độ uốn với $\eta(t_2) = 0$ vẫn được phép, và chúng cho phương trình Lagrange. Khi đó biểu thức trong ngoặc phải tự triệt tiêu. Với (b), $\partial\mathcal{L}/\partial\dot z = m\dot z$.
:::

::: solution exr:act-free-end
(a) Khi chỉ có $\eta(t_1) = 0$, phép tích phân từng phần để lại $\delta S = \varepsilon(\partial\mathcal{L}/\partial\dot q)\,\eta\,|_{t_2} + \varepsilon\int(\partial\mathcal{L}/\partial q - \frac{\mathrm{d}}{\mathrm{d}t}\partial\mathcal{L}/\partial\dot q)\,\eta\,\mathrm{d}t$. Các độ uốn với $\eta(t_2) = 0$ nằm trong số các độ uốn được phép, và chúng làm tích phân triệt tiêu chỉ khi phương trình Lagrange được thỏa mãn. Khi đó một độ uốn với $\eta(t_2) \ne 0$ để lại số hạng thứ nhất, số hạng này triệt tiêu với mọi độ uốn như vậy chỉ khi $\partial\mathcal{L}/\partial\dot q = 0$ tại $t_2$. (b) Phương trình Lagrange cho $\ddot z = -g$, nên $z = v_0 t - \tfrac12 gt^2$. Điều kiện ở đầu cuối là $m\dot z(T) = 0$, nên $v_0 = gT = \qty{7.85}{m/s}$ với $T = \qty{0.80}{s}$. Độ cao tại $T$ là $\tfrac12 gT^2 = \qty{3.14}{m}$, đỉnh của cú ném. (c) Với $\dot z = v_0 - gt$, $\int_0^T\dot z^2\,\mathrm{d}t = v_0^2T - v_0gT^2 + \tfrac13 g^2T^3$ và $\int_0^T z\,\mathrm{d}t = \tfrac12 v_0T^2 - \tfrac16 gT^3$. Vậy $S = \tfrac12 mv_0^2T - mgv_0T^2 + \tfrac13 mg^2T^3$. Độ dốc của nó $mT(v_0 - gT)$ bằng không tại $v_0 = gT$, và đạo hàm bậc hai $mT$ dương, nên đây là một cực tiểu. Tại đó $S = -\tfrac16 mg^2T^3 = \qty{-1.23}{J.s}$ với $m = \qty{0.15}{kg}$.
:::

::: answer exr:act-pendulum-focus
(a) $\pi\sqrt{l/g} = \qty{0.709}{s}$. (b) Một điểm yên ngựa, vì nó kết thúc sau tiêu điểm động học đầu tiên.
:::

::: solution exr:act-pendulum-focus
(a) Với dao động nhỏ $\omega_0 = \sqrt{g/l} = \qty{4.43}{rad/s}$, và tiêu điểm đầu tiên đến sau nửa chu kì, $\pi/\omega_0 = \qty{0.709}{s}$. Mọi dao động nhỏ rời vị trí thấp nhất cùng lúc đều trở lại đó cùng nhau sau thời gian này. (b) Đường đi \qty{1.0}{s} chạy qua khỏi tiêu điểm, nên độ uốn $\sin(\pi t/T)$ làm giảm tác dụng của nó, theo @eq:act-osc-bend với $\omega_0 T = 4{,}43 > \pi$. Tác dụng của nó là một điểm yên ngựa, không phải cực tiểu.
:::

::: answer exr:act-osc-action
(c) Đường đi thật có $S = 0$, và đường đi thẳng có $S = \qty{0.00178}{J.s}$. (d) Biên độ tăng không giới hạn, và $S$ giảm không giới hạn; tại nửa chu kì không đường đi thật nào tới được $X \ne 0$.
:::

::: hint exr:act-osc-action
Với (b), viết $\dot x^2 = \frac{\mathrm{d}}{\mathrm{d}t}(x\dot x) - x\ddot x$ và dùng $\ddot x = -\omega_0^2 x$. Khi đó hàm dưới dấu tích phân là một đạo hàm toàn phần, và chỉ hai đầu được tính. Với đường đi thẳng dùng $\int_0^T t^2\,\mathrm{d}t = T^3/3$.
:::

::: solution exr:act-osc-action
(a) Các nghiệm của $\ddot x = -\omega_0^2 x$ với $x(0) = 0$ là $x = A\sin\omega_0 t$. Đầu cuối $x(T) = X$ cho $A = X/\sin\omega_0 T$, tồn tại nếu $\sin\omega_0 T \ne 0$. (b) Dọc theo một đường đi thật, $\dot x^2 = \frac{\mathrm{d}}{\mathrm{d}t}(x\dot x) + \omega_0^2 x^2$. Vậy $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 m\omega_0^2 x^2 = \tfrac12 m\,\frac{\mathrm{d}}{\mathrm{d}t}(x\dot x)$, và $S = \tfrac12 m\,x\dot x\,|_0^T = \tfrac12 mX\dot x(T)$. Với $\dot x(T) = X\omega_0\cos\omega_0 T/\sin\omega_0 T$ giá trị này là $\tfrac12 m\omega_0 X^2\cot\omega_0 T$. (c) Ở đây $\omega_0 T = \pi/2$ và $\cot(\pi/2) = 0$, nên $S = 0$. Đường đi thẳng có $\dot x = X/T$, và $S = \tfrac12 mX^2/T - \tfrac16 m\omega_0^2X^2T = \qty{0.0100}{J.s} - \qty{0.00822}{J.s} = \qty{0.00178}{J.s}$. Đường đi thật có tác dụng nhỏ hơn, vì $T$ ngắn hơn nửa chu kì. (d) Khi $\omega_0 T$ tiến tới $\pi$, $\sin\omega_0 T$ tiến về không. Đường đi thật vươn ra ngày càng xa trước khi quay về $X$, và $\cot\omega_0 T$ giảm về âm vô cùng. Tại nửa chu kì mọi đường đi thật từ $x = 0$ đều trở lại $x = 0$, tiêu điểm động học, và không đường nào tới được $X \ne 0$.
:::

::: answer exr:act-mixed-bend
(b) $\varepsilon_2/\varepsilon_1 = \pm 0{,}415$. (c) Dọc theo hai đường nét đứt qua tâm của @fig:act-saddle (b), giữa các hyperbol.
:::

::: solution exr:act-mixed-bend
(a) Các số hạng chéo chứa $\int_0^T\sin(\pi t/T)\sin(2\pi t/T)\,\mathrm{d}t$ và $\int_0^T\cos(\pi t/T)\cos(2\pi t/T)\,\mathrm{d}t$, cả hai đều bằng không, như với chuỗi Fourier. Vậy $\Delta S = \Delta S_1 + \Delta S_2$. (b) Theo @eq:act-osc-bend với $m = \qty{1.0}{kg}$, $\omega_0 = \pi$ tính theo $\mathrm{rad/s}$ và $T = \qty{1.2}{s}$, $\Delta S = -0{,}905\,\varepsilon_1^2 + 5{,}26\,\varepsilon_2^2$ tính theo $\mathrm{J\,s/m^2}$. Nó bằng không với $\varepsilon_2/\varepsilon_1 = \pm\sqrt{0{,}905/5{,}26} = \pm 0{,}415$. (c) Đây là hai đường thẳng qua điểm yên ngựa, nơi tác dụng không tăng cũng không giảm.
:::

::: answer exr:act-globe
(a) $200^\circ$ về phía đông và $160^\circ$ về phía tây. (c) Điểm đối diện thị trấn thứ nhất, cách $180^\circ$ về phía đông.
:::

::: solution exr:act-globe
(a) Hai đường dọc xích đạo cộng lại thành $360^\circ$, nên đường phía tây là $160^\circ$. (b) Đường phía đông chạy qua khỏi điểm đối diện thị trấn thứ nhất. Mọi đường tròn lớn từ thị trấn thứ nhất gặp lại nhau ở đó. Vậy một độ uốn nhỏ của đường đi gần điểm đó không tốn gì ở bậc hai, và qua khỏi nó các độ uốn làm đường đi ngắn lại. (c) Điểm đối diện thị trấn thứ nhất, cách $180^\circ$, là tiêu điểm của các đường tròn lớn từ điểm xuất phát. Điểm cuối của nửa chu kì đóng cùng vai trò đó đối với dao động tử.
:::

::: answer exr:act-buckyball
(a) \qty{4.2e-7}{m}. (b) Khoảng 400 lần kích thước của phân tử. (c) Có.
:::

::: solution exr:act-buckyball
(a) Chuyến bay kéo dài $T = \qty{1.0}{m}/\qty{200}{m/s} = \qty{5.0e-3}{s}$. Khi đó $\varepsilon_\hbar = \sqrt{4\hbar T/(\pi^2 m)} = \sqrt{4 \times \qty{1.055e-34}{J.s} \times \qty{5.0e-3}{s}/(9{,}87 \times \qty{1.2e-24}{kg})} = \qty{4.2e-7}{m}$. (b) Giá trị này khoảng 400 lần kích thước của phân tử. (c) Các đường đi cộng lại trải ra xa hơn nhiều so với chính phân tử. Vậy một phân tử được gửi qua hai khe cách nhau vài trăm nanômét có thể đi qua cả hai. Các phân tử như vậy quả thật cho các vân giao thoa.
:::

::: answer exr:act-lift
(a) $(g + A)T^2/8 = \qty{0.905}{m}$. (b) $gT^2/8 = \qty{0.785}{m}$.
:::

::: solution exr:act-lift
(a) Theo @eq:act-lift quả bóng chuyển động trong thang máy như thể trọng trường là $g + A = \qty{11.31}{m/s^2}$. Một quả bóng được bắt ở độ cao của cú ném sau $T$ lên tới $(g + A)T^2/8 = \qty{11.31}{m/s^2} \times (\qty{0.80}{s})^2/8 = \qty{0.905}{m}$. (b) Trong một thang máy đứng yên, $gT^2/8 = \qty{0.785}{m}$. Để ở trên không lâu như vậy trong thang máy đang đi lên, quả bóng phải được tung nhanh hơn, và nó lên cao hơn so với bàn tay.
:::

::: answer exr:act-gauge-throw
(a) $F = mgtz$. (c) $S' - S = \qty{1.47}{J.s}$ với mọi đường đi.
:::

::: solution exr:act-gauge-throw
(a) $\mathrm{d}(mgtz)/\mathrm{d}t = mgz + mgt\dot z$, nên $\mathcal{L} + \mathrm{d}F/\mathrm{d}t = \tfrac12 m\dot z^2 + mgt\dot z = \mathcal{L}'$. (b) Theo @eq:act-total-derivative, $S' - S = F(z_2, t_2) - F(z_1, t_1) = mgt_2z_2 - 0$, vì $t_1 = 0$. Với $z_2 = 0$ hiệu này bằng không. (c) Bây giờ $S' - S = mgTz_2 = \qty{0.15}{kg} \times \qty{9.81}{m/s^2} \times \qty{1.0}{s} \times \qty{1.0}{m} = \qty{1.47}{J.s}$. Nó như nhau với mọi đường đi giữa hai đầu này, nên đường đi làm $S$ dừng cũng làm $S'$ dừng. Cả hai cho cùng một cú ném.
:::

::: answer exr:act-dido
(a) Một cung tròn bán kính $\lambda$. (b) Nửa đường tròn, có diện tích $\ell^2/(2\pi)$. (c) \qty{1590}{m^2} với nửa đường tròn và \qty{1250}{m^2} với hình chữ nhật $25 \times 50 \times 25$ mét.
:::

::: hint exr:act-dido
(a) Làm cho $\int\bigl(y - \lambda\sqrt{1 + y'^2}\bigr)\,\mathrm{d}x$ dừng, với một số $\lambda$, và tích phân phương trình Lagrange một lần. (b) Một cung tròn bán kính $r$ và nửa góc $\theta$ có chiều dài $2r\theta$, và diện tích giữa nó và dây cung của nó là $r^2(\theta - \sin\theta\cos\theta)$.
:::

::: solution exr:act-dido
(a) Chiều dài $\int\sqrt{1 + y'^2}\,\mathrm{d}x = \ell$ áp dụng cho cả hàng rào, nên nhân tử là một số. Phương trình Lagrange cho $G = y - \lambda\sqrt{1 + y'^2}$ là $\frac{\mathrm{d}}{\mathrm{d}x}\bigl(-\lambda y'/\sqrt{1 + y'^2}\bigr) - 1 = 0$. Tích phân một lần: $y'/\sqrt{1 + y'^2} = -(x - x_0)/\lambda$. Giải ra $y'$ và tích phân lần nữa: $(x - x_0)^2 + (y - y_0)^2 = \lambda^2$, một đường tròn bán kính $\lambda$. (b) Với $r = \ell/(2\theta)$ diện tích là $A(\theta) = \ell^2(\theta - \sin\theta\cos\theta)/(4\theta^2)$. Độ dốc của nó là $\ell^2\cos\theta\,(\sin\theta - \theta\cos\theta)/(2\theta^3)$. Biểu thức trong ngoặc dương với $0 < \theta < \pi$, nên độ dốc chỉ bằng không tại $\theta = \pi/2$: nửa đường tròn. Diện tích của nó là $\pi r^2/2 = \ell^2/(2\pi)$. (c) Với $r = \ell/\pi = \qty{31.8}{m}$, nửa đường tròn bao \qty{1590}{m^2}. Một hình chữ nhật có các cạnh $x$, $\ell - 2x$ và $x$ bao $x(\ell - 2x)$, lớn nhất tại $x = \ell/4$: $\qty{25}{m} \times \qty{50}{m} = \qty{1250}{m^2}$. Nửa đường tròn hơn hơn một phần tư.
:::

::: answer exr:act-damped
(b) $\partial\mathcal{L}/\partial\dot x = \mathrm{e}^{\gamma t}m\dot x$, tăng theo thời gian khi tốc độ không đổi.
:::

::: hint exr:act-damped
Thừa số $\mathrm{e}^{\gamma t}$ phụ thuộc vào $t$, nên đạo hàm theo thời gian của $\partial\mathcal{L}/\partial\dot x$ có hai số hạng.
:::

::: solution exr:act-damped
(a) $\partial\mathcal{L}/\partial\dot x = \mathrm{e}^{\gamma t}m\dot x$, và đạo hàm theo thời gian của nó là $\mathrm{e}^{\gamma t}(m\ddot x + m\gamma\dot x)$. Với $\partial\mathcal{L}/\partial x = -\mathrm{e}^{\gamma t}kx$, phương trình Lagrange là $\mathrm{e}^{\gamma t}(m\ddot x + m\gamma\dot x + kx) = 0$. Thừa số không bao giờ bằng không, nên $m\ddot x + m\gamma\dot x + kx = 0$. (b) Đại lượng $\mathrm{e}^{\gamma t}m\dot x$ không phải là động lượng: với cùng tốc độ nó tăng theo thời gian. Hàm Lagrange cũng không phải là $K - U$, và giá trị của nó không phải là một năng lượng. (c) Mẹo này dùng được cho một lực cản tỉ lệ với tốc độ, nhờ một thừa số được chọn cho khớp với nó. Nó không cho quy tắc nào cho ma sát nói chung, và năng lượng mà lực cản lấy đi không xuất hiện ở đâu trong nó. Quy tắc chung vẫn là @eq:act-nonpotential.
:::

::: answer exr:act-two-steps
(a) $S_\mathrm{d} = mq_1^2/\Delta t - mg\,\Delta t\,q_1$. (b) $q_1 = \tfrac12 g\,\Delta t^2 = \qty{1.226}{m}$ và $S_\mathrm{d} = \qty{-0.451}{J.s}$. (c) Cùng đường đi và cùng tác dụng như hình tam giác tốt nhất.
:::

::: solution exr:act-two-steps
(a) Với $q_0 = q_2 = 0$, mỗi bước trong hai bước có tốc độ $\pm q_1/\Delta t$ và độ cao trung bình $q_1/2$. Vậy $S_\mathrm{d} = 2\,\Delta t\bigl(\tfrac12 m q_1^2/\Delta t^2 - \tfrac12 mgq_1\bigr) = mq_1^2/\Delta t - mg\,\Delta t\,q_1$. (b) Độ dốc $2mq_1/\Delta t - mg\,\Delta t$ bằng không tại $q_1 = \tfrac12 g\,\Delta t^2 = \qty{1.226}{m}$, đỉnh của parabol thật. Tại đó $S_\mathrm{d} = -\tfrac14 mg^2\Delta t^3 = \qty{-0.451}{J.s}$. (c) Đường đi hai bước trên lưới là hình tam giác của @exr:act-triangle, với $h = gT^2/8$. Vì $U$ tuyến tính theo độ cao, trung bình của hai giá trị ở hai đầu là chính xác, và hai tác dụng bằng nhau.
:::

::: answer exr:act-euler-energy
(a) Sau 176 bước, tại \qty{3.52}{s}. (b) Khoảng \qty{1.0e-4}{s}, tức 100 000 bước.
:::

::: solution exr:act-euler-energy
(a) Mỗi bước nhân năng lượng với $1 + \omega_0^2\Delta t^2 = 1 + (\pi \times 0{,}02)^2 = 1{,}00395$. Nó tăng gấp đôi sau $\ln 2/\ln 1{,}00395 = 176$ bước, tức \qty{3.52}{s}. (b) Trong khoảng thời gian $t$ thừa số vào khoảng $\mathrm{e}^{\omega_0^2\Delta t\,t}$. Với 1 phần trăm, $\omega_0^2\Delta t \times \qty{10}{s} = \ln 1{,}01 = 0{,}00995$, nên $\Delta t = 0{,}00995/(\pi^2 \times 10)$ tính bằng giây, tức \qty{1.0e-4}{s}. Khi đó cần 100 000 bước cho \qty{10}{s}, trong khi quy tắc nhảy cóc làm tốt hơn với 500.
:::

::: answer exr:act-leapfrog-energy
(c) $E_\mathrm{d} = 0{,}99901$ lần năng lượng lúc đầu.
:::

::: solution exr:act-leapfrog-energy
(a) Trừ đi $E_\mathrm{d}$ tại bước trước. Các số hạng động năng cho $\frac{m}{2\Delta t^2}\bigl[(x_{k+1} - x_k)^2 - (x_k - x_{k-1})^2\bigr] = \frac{m}{2\Delta t^2}(x_{k+1} - x_{k-1})(x_{k+1} - 2x_k + x_{k-1})$. Các số hạng thế năng cho $\tfrac12 k\,x_k(x_{k+1} - x_{k-1})$. Gộp lại chúng là $\tfrac12(x_{k+1} - x_{k-1})\bigl[m(x_{k+1} - 2x_k + x_{k-1})/\Delta t^2 + kx_k\bigr]$. Biểu thức trong ngoặc bằng không theo @eq:act-grid-rule, nên $E_\mathrm{d}$ không đổi. (b) Khi $\Delta t \to 0$, $(x_{k+1} - x_k)/\Delta t$ tiến tới tốc độ và $x_kx_{k+1}$ tiến tới $x^2$, nên $E_\mathrm{d}$ tiến tới $\tfrac12 mv^2 + \tfrac12 kx^2$. (c) Với $k = m\omega_0^2 = \qty{9.87}{N/m}$, $x_0 = \qty{0.10}{m}$ và $x_1 = x_0(1 - \tfrac12\omega_0^2\Delta t^2) = \qty{0.099803}{m}$, phần động năng là \qty{4.9e-5}{J} và phần thế năng là \qty{0.049251}{J}. Vậy $E_\mathrm{d} = \qty{0.049300}{J}$, trong khi năng lượng lúc đầu là $\tfrac12 kx_0^2 = \qty{0.049348}{J}$. Tỉ số của chúng là 0,99901, giá trị thấp nhất của năng lượng nhảy cóc trên @fig:act-energy.
:::

::: answer exr:act-leapfrog-period
(b) \qty{1.739}{s}. (c) Không có $\Omega$ thực nào, và các bước tăng không giới hạn.
:::

::: hint exr:act-leapfrog-period
Dùng $\cos(a + b) + \cos(a - b) = 2\cos a\cos b$, rồi $1 - \cos\theta = 2\sin^2(\theta/2)$.
:::

::: solution exr:act-leapfrog-period
(a) Với $U' = m\omega_0^2x$ quy tắc là $x_{k+1} + x_{k-1} = (2 - \omega_0^2\Delta t^2)\,x_k$. Thay $x_k = \cos k\theta$, với $\theta = \Omega\,\Delta t$. Vế trái là $2\cos\theta\cos k\theta$, nên quy tắc đúng nếu $2\cos\theta = 2 - \omega_0^2\Delta t^2$. Tức là $1 - \cos\theta = \omega_0^2\Delta t^2/2$, hay $\sin(\theta/2) = \omega_0\Delta t/2$. (b) $\sin(\theta/2) = \pi/4$ cho $\theta = 1{,}807$, nên $\Omega = \theta/\Delta t = 3{,}613$ tính bằng $\mathrm{rad/s}$. Chu kì là $2\pi/\Omega = \qty{1.739}{s}$, so với \qty{2}{s} của dao động tử. (c) Với $\omega_0\Delta t/2 > 1$ không có $\theta$ thực nào, vì khi đó $\cos\theta = 1 - \omega_0^2\Delta t^2/2 < -1$. Khi đó các nghiệm là lũy thừa của một số có độ lớn lớn hơn 1, đổi dấu xen kẽ, và chúng tăng không giới hạn. Quy tắc nhảy cóc chỉ ổn định khi $\Delta t < 2/\omega_0$.
:::

::: answer exr:act-lab-scale
(b) $b = 2mT(a' - g)/\pi$ và $c = \pi^2 m/(4T)$. (c) $\varepsilon^* = \qty{0.081}{m}$.
:::

::: solution exr:act-lab-scale
(a) Các độ cao thật theo $z = v_zt - \tfrac12 gt^2$, nếu bỏ qua lực cản. Mọi độ cao theo dõi được là $0{,}9z = 0{,}9v_zt - \tfrac12(0{,}9\,g)t^2$, một parabol với gia tốc hướng xuống $a' = 0{,}9\,g$. (b) Độ uốn chỉ đổi độ cao, nên $S(\varepsilon) - S(0) = \int\bigl(m\dot z\,\dot\eta\,\varepsilon + \tfrac12 m\dot\eta^2\varepsilon^2 - mg\,\eta\,\varepsilon\bigr)\,\mathrm{d}t$, với $\eta = \sin(\pi t/T)$. Tích phân từng phần số hạng đầu: $b = \int(-m\ddot z - mg)\,\eta\,\mathrm{d}t = m(a' - g)\int_0^T\sin(\pi t/T)\,\mathrm{d}t = 2mT(a' - g)/\pi$. Số hạng thứ hai cho $c = \tfrac12 m\int\dot\eta^2\,\mathrm{d}t = \pi^2m/(4T)$. Đáy nằm tại $\varepsilon^* = -b/(2c) = 4T^2(g - a')/\pi^3$. (c) Với $g - a' = \qty{0.981}{m/s^2}$ và $T = \qty{0.800}{s}$, $\varepsilon^* = 4 \times \qty{0.64}{s^2} \times \qty{0.981}{m/s^2}/31{,}0 = \qty{0.081}{m}$. Khối lượng triệt tiêu, và thang đo phải đúng tới một phần nghìn để giữ đáy trong vòng một milimét.
:::

::: answer exr:act-lab-drag
(a) Hướng xuống khi nó đi lên, hướng lên khi nó rơi xuống. (c) Độ uốn $\sin(2\pi t/T)$.
:::

::: solution exr:act-lab-drag
(a) Lực cản ngược chiều vận tốc. Khi quả bóng đi lên, thành phần thẳng đứng của nó hướng xuống; khi quả bóng rơi xuống, hướng lên. (b) Độ dốc của tác dụng tại đường đi quay được là tích phân của lực cản thẳng đứng nhân với độ uốn. Độ uốn $\sin(\pi t/T)$ có cùng dấu trên hai nửa, còn lực cản đổi dấu ở đỉnh. Hai nửa gần như triệt tiêu nhau. Chúng không triệt tiêu hoàn toàn, vì lực cản làm quả bóng chậm lại và lúc rơi chậm hơn lúc lên một chút. (c) Một độ uốn có dấu ngược nhau trên hai nửa, như $\sin(2\pi t/T)$, cộng hai nửa lại. Trong mô hình của bài thực hành đáy của nó dời \qty{3.1}{mm}, xa gấp mười ba lần.
:::

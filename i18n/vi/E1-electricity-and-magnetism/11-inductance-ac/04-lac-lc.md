---
title: Mạch LC và mạch RLC
source: content/E1-electricity-and-magnetism/11-inductance-ac/04-lac-lc.md
source_hash: "7fb683cc"
translator: agent
reviewed_by: ""
---

Tích điện cho một tụ điện, rồi nối nó với một cuộn dây. Tụ điện bắt đầu phóng điện qua cuộn dây, nhưng dòng điện của cuộn dây không thể dừng lại khi tụ điện hết điện tích. Nó tiếp tục chạy và tích điện cho tụ điện theo chiều ngược lại. Sau đó dòng điện đổi chiều, và chu trình lặp lại. Một cuộn dây và một tụ điện tạo thành một **mạch LC**, và điện tích trong mạch dao động qua lại như một vật nặng gắn vào lò xo, @fig:lac-lc-cycle. Trong mục này, ta tìm tần số của dao động, và thấy một điện trở làm dao động tắt dần như thế nào.

::: figure fig:lac-lc-cycle {fig=e1-11-lc-cycle width=1 interactive=lc-oscillator}
Một chu kì của mạch LC tại $t = 0$, $T/4$, $T/2$ và $3T/4$, bên cạnh một vật nặng gắn vào lò xo. $q$ là điện tích trên bản phía trên của tụ điện, và mũi tên chỉ chiều của dòng điện. Các cột là năng lượng của tụ điện và năng lượng của cuộn dây. Tổng của chúng không đổi (đường nét đứt). Vật nặng chuyển động giống như điện tích.
:::

## Mạch LC lí tưởng

::: derivation der:lac-lc (Tần số của mạch LC)
Gọi $q$ là điện tích trên bản phía trên của tụ điện, và coi dòng điện $I$ dương khi nó chạy vào bản đó, nên $I = \mathrm{d}q/\mathrm{d}t$. Tụ điện có điện áp $q/C$ (@eq:cap-capacitance), và cuộn dây có điện áp $L\,\mathrm{d}I/\mathrm{d}t$ (@eq:lac-inductor-voltage). Vòng mạch không có nguồn và không có điện trở, nên theo quy tắc vòng mạch của Kirchhoff
$$ L\frac{\mathrm{d}^2q}{\mathrm{d}t^2} + \frac{q}{C} = 0 . $$ {#eq:lac-lc-ode}
Đây là phương trình của một vật nặng gắn vào lò xo, $m\ddot{x} + kx = 0$, với $L$ thay cho $m$ và $1/C$ thay cho $k$. Nghiệm của nó với điện tích $q_0$ và không có dòng điện tại $t = 0$ là $q = q_0\cos(\omega_0t)$, với tần số góc
$$ \omega_0 = \frac{1}{\sqrt{LC}} . $$ {#eq:lac-lc-omega}
Dòng điện là $I = -q_0\omega_0\sin(\omega_0t)$. Năng lượng của tụ điện là $q^2/(2C)$ (Chương 5), và năng lượng của cuộn dây là $\tfrac12 LI^2$ (@eq:lac-inductor-energy). Với $L\omega_0^2 = 1/C$, tổng của chúng là
$$ U = \frac{q^2}{2C} + \frac12 LI^2 = \frac{q_0^2}{2C}\left(\cos^2\omega_0t + \sin^2\omega_0t\right) = \frac{q_0^2}{2C} . $$ {#eq:lac-lc-energy}
Năng lượng không đổi.
:::

::: lean der:lac-lc
Lean kiểm tra nghiệm với $L > 0$, $C > 0$ và mọi điện tích $q_0$. Với $\omega_0 = 1/\sqrt{LC}$, nó chỉ ra rằng $q = q_0\cos(\omega_0t)$ có đạo hàm $I = -q_0\omega_0\sin(\omega_0t)$, rằng $I$ có đạo hàm $-q_0\omega_0^2\cos(\omega_0t)$, và $q$ là nghiệm của @eq:lac-lc-ode. Nó cũng kiểm tra lúc đầu, $q(0) = q_0$ và $I(0) = 0$, và @eq:lac-lc-energy tại mọi thời điểm.
:::

Kiểm tra đơn vị của $\omega_0$: $\mathrm{H\,F} = (\mathrm{V\,s/A})(\mathrm{C/V}) = \mathrm{s}$, vì $\mathrm{C/A} = \mathrm{s}$. Vậy $1/\sqrt{LC}$ có đơn vị $\mathrm{s^{-1}}$, đúng như một tần số góc.

@fig:lac-lc-curves (a) vẽ điện tích và dòng điện. Dòng điện lớn nhất khi tụ điện hết điện tích, và bằng không khi điện tích lớn nhất: dòng điện sớm pha hơn điện tích một phần tư chu kì. @fig:lac-lc-curves (b) vẽ hai năng lượng. Chúng thay phiên nhau, và mỗi năng lượng có giá trị trung bình $q_0^2/(4C)$ trong một chu kì, bằng một nửa tổng năng lượng.

::: figure fig:lac-lc-curves {fig=e1-11-lc-curves width=1}
(a) Điện tích $q$ và dòng điện $I$ của một mạch LC, mỗi đại lượng chia cho giá trị lớn nhất của nó, theo $t/T$. Dòng điện sớm hơn điện tích một phần tư chu kì. (b) Năng lượng của tụ điện, $U_E$ (nét liền), và của cuộn dây, $U_B$ (nét đứt), chia cho tổng năng lượng. Chúng thay phiên nhau, và tổng của chúng không đổi.
:::

Bạn đã gặp chuyển động này: đó là chuyển động của một [vật nặng gắn vào lò xo]{.idx sub="và mạch LC"} (M1, Chương 6). Trong bảng, mỗi dòng của cơ học ứng với một dòng của mạch điện.

| Vật nặng gắn vào lò xo | Mạch LC |
|---|---|
| vị trí $x$ | điện tích $q$ |
| vận tốc $v = \dot{x}$ | dòng điện $I = \dot{q}$ |
| khối lượng $m$ | độ tự cảm $L$ |
| độ cứng của lò xo $k$ | $1/C$ |
| động năng $\tfrac12 mv^2$ | năng lượng của cuộn dây $\tfrac12 LI^2$ |
| năng lượng của lò xo $\tfrac12 kx^2$ | năng lượng của tụ điện $q^2/(2C)$ |
| $\omega_0 = \sqrt{k/m}$ | $\omega_0 = 1/\sqrt{LC}$ |

Một khối lượng lớn cho một dao động chậm, và một độ tự cảm lớn cũng vậy. Một lò xo cứng cho một dao động nhanh, và một điện dung nhỏ, vốn cần một điện áp lớn cho một điện tích nhỏ, đóng vai trò một lò xo cứng.

::: example ex:lac-radio (Dò đài một máy thu thanh)
Một cuộn dây $L = \qty{1.0}{mH}$ được nối với một tụ điện $C = \qty{100}{pF}$. Tìm tần số và chu kì của dao động.

Ước lượng trước: $LC = \qty{1e-13}{s^2}$, nên $\sqrt{LC}$ cỡ $\qty{3e-7}{s}$, và $\omega_0$ cỡ $\qty{3e6}{rad/s}$. Chia cho $2\pi$ để được tần số: khoảng nửa megahéc.

@eq:lac-lc-omega cho
$$ \omega_0 = \frac{1}{\sqrt{LC}} = \qty{3.16e6}{rad/s} , $$
nên tần số và chu kì là
$$ f = \frac{\omega_0}{2\pi} = \qty{503}{kHz} , $$
$$ T = \frac{1}{f} = \qty{1.99}{\mu s} . $$
Một [máy thu thanh]{.idx sub="dò đài"} dò đài bằng một tụ điện thay đổi được, thường từ khoảng $\qty{30}{pF}$ tới $\qty{365}{pF}$. Với cuộn dây này, tần số khi đó đi từ $\qty{919}{kHz}$ xuống $\qty{263}{kHz}$. Tần số thay đổi theo $1/\sqrt{C}$, nên một khoảng điện dung gấp 12 lần chỉ cho một khoảng tần số gấp 3,5 lần.
:::

[Dải sóng trung]{.idx key="dải sóng trung"} của phát thanh đi từ $\qty{531}{kHz}$ tới $\qty{1602}{kHz}$ ở châu Âu, châu Phi, châu Á và châu Úc [@itu1975]. Với cuộn dây của @ex:lac-radio, máy không bắt được phần lớn dải này. Với cuộn dây $\qty{0.246}{mH}$, điện dung lớn nhất, $\qty{365}{pF}$, ứng với $\qty{531}{kHz}$, và mạch cần $\qty{40.1}{pF}$ cho $\qty{1602}{kHz}$, @fig:lac-radio-tuning. Tỉ số của hai tần số là 3,02, nên tỉ số của hai điện dung phải là bình phương của nó, 9,10.

::: figure fig:lac-radio-tuning {fig=e1-11-radio-tuning width=0.8}
Tần số $f = 1/(2\pi\sqrt{LC})$ của một mạch LC theo $C$, với một cuộn dây $\qty{1.0}{mH}$ (nét đứt) và $\qty{0.246}{mH}$ (nét liền). Dải tô màu là dải sóng trung, $\qty{531}{kHz}$ tới $\qty{1602}{kHz}$. Với $\qty{0.246}{mH}$, một tụ điện từ $\qty{40.1}{pF}$ tới $\qty{365}{pF}$ phủ hết dải này.
:::

## Điện trở làm dao động tắt dần

Mọi cuộn dây thật đều có điện trở của dây quấn, và điện trở biến một phần năng lượng thành nhiệt trong mỗi chu kì. Mắc một điện trở $R$ nối tiếp với cuộn dây và tụ điện. Đây là **mạch RLC** nối tiếp.

::: derivation der:lac-rlc-free (Mạch RLC tự do)
Điện trở thêm điện áp $RI = R\,\mathrm{d}q/\mathrm{d}t$ vào vòng mạch của @eq:lac-lc-ode:
$$ L\frac{\mathrm{d}^2q}{\mathrm{d}t^2} + R\frac{\mathrm{d}q}{\mathrm{d}t} + \frac{q}{C} = 0 . $$ {#eq:lac-rlc-ode}
Chia cho $L$, và viết [hệ số tắt dần]{.idx}
$$ \gamma = \frac{R}{2L} , $$ {#eq:lac-gamma}
và $\omega_0 = 1/\sqrt{LC}$. Phương trình trở thành $\ddot{q} + 2\gamma\dot{q} + \omega_0^2q = 0$. Nó là phương trình tuyến tính với hệ số hằng, nên thử $q = e^{st}$ (math3:N4, Chương 2). Mỗi lần lấy đạo hàm cho một thừa số $s$, nên $s^2 + 2\gamma s + \omega_0^2 = 0$, và
$$ s = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2} . $$ {#eq:lac-rlc-roots}
Tổng của hai hàm mũ, mỗi hàm nhân với một hằng số, là nghiệm tổng quát. Có ba trường hợp.

[Tắt dần yếu]{.idx key="tắt dần yếu"}, $\gamma < \omega_0$. Căn bậc hai là số ảo, và $s = -\gamma \pm i\omega_\mathrm{d}$ với $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$. Với $e^{i\theta} = \cos\theta + i\sin\theta$ (math3:N1, Chương 16), các nghiệm thực là
$$ q = q_0e^{-\gamma t}\cos(\omega_\mathrm{d}t + \varphi) , $$
một dao động có biên độ giảm theo $e^{-\gamma t}$. Các hằng số $q_0$ và $\varphi$ được xác định từ điện tích và dòng điện tại $t = 0$.

[Tắt dần tới hạn]{.idx key="tắt dần tới hạn"}, $\gamma = \omega_0$. Hai giá trị của $s$ bằng nhau, và các nghiệm là $e^{-\omega_0t}$ và $te^{-\omega_0t}$. Điện tích trở về không mà không dao động.

[Tắt dần mạnh]{.idx key="tắt dần mạnh"}, $\gamma > \omega_0$. Cả hai giá trị của $s$ đều thực và âm. Điện tích giảm từ từ về không mà không dao động, với tốc độ chậm hơn $\gamma - \sqrt{\gamma^2 - \omega_0^2}$.
:::

@fig:lac-rlc-regimes vẽ ba trường hợp. Ở trường hợp tới hạn, điện tích trở về không nhanh nhất mà không vượt quá. Trường hợp này cần $\gamma = \omega_0$, nên $R = 2\sqrt{L/C}$. Có thể bạn nghĩ rằng điện trở lớn hơn nữa sẽ làm điện tích về không sớm hơn, nhưng nó lại về chậm hơn. Khi $\gamma$ lớn, tốc độ giảm chậm gần bằng $\omega_0^2/(2\gamma)$, càng nhỏ khi $R$ càng lớn, vì điện trở lớn chỉ cho dòng điện nhỏ chạy qua. @fig:lac-roots vẽ hai giá trị của $s$ trong mặt phẳng phức khi $R$ tăng.

::: figure fig:lac-rlc-regimes {fig=e1-11-rlc-regimes width=0.8 interactive=rlc-regimes}
Điện tích của một mạch RLC nối tiếp bắt đầu với $q_0$ và không có dòng điện, theo $\omega_0t$. Tắt dần yếu, $\gamma = 0{,}1\,\omega_0$ (đường màu): nó dao động với biên độ giảm dần. Tắt dần tới hạn, $\gamma = \omega_0$ (nét liền): trở về nhanh nhất mà không vượt quá. Tắt dần mạnh, $\gamma = 3\,\omega_0$ (nét đứt): trở về chậm.
:::

::: figure fig:lac-roots {fig=e1-11-roots width=0.8}
Hai giá trị của $s$ trong @eq:lac-rlc-roots trên mặt phẳng phức, theo đơn vị $\omega_0$, khi $R$ tăng từ không. Khi $\gamma < \omega_0$, chúng nằm trên đường tròn $|s| = \omega_0$. Chúng gặp nhau tại $-\omega_0$ khi $\gamma = \omega_0$. Với $\gamma$ lớn hơn, chúng tách nhau ra dọc theo trục thực, một giá trị tiến về không và một giá trị đi xa khỏi nó. Các chấm đánh dấu $\gamma/\omega_0 = 0{,}1$, 0,5, 1 và 2.
:::

## Hệ số phẩm chất

Một mạch cộng hưởng tốt dao động nhiều lần trước khi dao động tắt hẳn, như một quả chuông tốt ngân rất lâu. Ta đo điều này bằng một con số. [Hệ số phẩm chất]{.idx key="hệ số phẩm chất!của mạch RLC"} của một mạch RLC nối tiếp là
$$ Q = \frac{\omega_0}{2\gamma} = \frac{\omega_0L}{R} . $$ {#eq:lac-q}
Nó là một số thuần túy. @sec:dmp-energy-q định nghĩa hệ số phẩm chất của mọi vật dao động tắt dần bằng @eq:dmp-q. Ở đó $\gamma$ là tốc độ giảm của năng lượng, gấp đôi $\gamma$ của mạch điện, nên hai dạng này trùng nhau.

Khi tắt dần yếu, $Q \gg 1$, năng lượng tỉ lệ với bình phương biên độ, nên nó giảm theo $e^{-2\gamma t}$. Trong một chu kì $2\pi/\omega_0$, nó mất một phần $2\gamma\times2\pi/\omega_0 = 2\pi/Q$. Vậy $Q$ bằng $2\pi$ nhân với tỉ số giữa năng lượng tích trữ và năng lượng mất đi trong một chu kì, đúng dạng @eq:dmp-q-energy áp dụng cho mọi vật dao động tắt dần yếu. Biên độ giảm đi $e$ lần trong thời gian $1/\gamma$, tức là $Q/\pi$ chu kì. Một mạch có $Q = 100$ dao động khoảng 30 chu kì, và một mạch có $Q = 0{,}5$ là tắt dần tới hạn. @sec:lac-ac cho thấy cũng hệ số $Q$ đó quyết định một mạch được kích thích chọn lọc tần số tốt đến mức nào.

::: example ex:lac-ringing (Một mạch dao động)
Một cuộn dây $L = \qty{10}{mH}$ có điện trở $R = \qty{2.0}{\Omega}$ được nối với một tụ điện đã tích điện $C = \qty{1.0}{\mu F}$. Tìm tần số, hệ số tắt dần, hệ số phẩm chất, và điện trở làm cho mạch tắt dần tới hạn.

Ước lượng trước: $LC = \qty{1e-8}{s^2}$, nên $\omega_0$ là $\qty{1e4}{rad/s}$, và tần số cỡ $\qty{1.6}{kHz}$.

@eq:lac-lc-omega, @eq:lac-gamma và @eq:lac-q cho
$$ \omega_0 = \frac{1}{\sqrt{LC}} = \qty{1.00e4}{rad/s} , $$
$$ f_0 = \frac{\omega_0}{2\pi} = \qty{1.59}{kHz} , $$
$$ \gamma = \frac{R}{2L} = \qty{100}{s^-1} , $$
$$ Q = \frac{\omega_0}{2\gamma} = \qty{50}{} . $$
Sự tắt dần là yếu, và $\omega_\mathrm{d}$ khác $\omega_0$ chưa tới 1 phần $10^4$. Biên độ giảm còn $1/e$ giá trị ban đầu sau $1/\gamma = \qty{10}{ms}$, tức là sau $Q/\pi$, hay khoảng 16 chu kì, @fig:lac-rlc-decay (a). Điện trở tới hạn là
$$ R_\mathrm{c} = 2\sqrt{\frac{L}{C}} = \qty{200}{\Omega} . $$
Kiểm tra đơn vị: $\mathrm{H/F} = (\mathrm{V\,s/A})/(\mathrm{A\,s/V}) = \mathrm{V^2/A^2} = \Omega^2$.
:::

::: figure fig:lac-rlc-decay {fig=e1-11-rlc-decay width=1}
Điện tích của mạch trong @ex:lac-ringing, chia cho giá trị ban đầu, theo thời gian. (a) Với $R = \qty{2.0}{\Omega}$, $Q = 50$: biên độ giảm bên trong các đường nét đứt $\pm e^{-\gamma t}$, còn 0,37 giá trị ban đầu sau $\qty{10}{ms}$. (b) Với $R = \qty{20}{\Omega}$, $Q = 5$: dao động tắt hẳn sau vài chu kì.
:::

::: check chk:lac-lc
1. Trong một mạch LC, năng lượng được chia đều giữa tụ điện và cuộn dây. Khi đó điện tích bằng bao nhiêu phần của $q_0$?
2. Tại thời điểm tụ điện của một mạch LC hết điện tích, năng lượng ở đâu?
3. Một cuộn dây $\qty{50}{mH}$ được nối với một tụ điện $\qty{2.0}{\mu F}$. Điện trở nối tiếp nào làm cho mạch tắt dần tới hạn?
:::

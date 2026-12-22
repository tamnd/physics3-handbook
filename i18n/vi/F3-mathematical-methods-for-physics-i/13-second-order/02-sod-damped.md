---
title: Dao động tử tắt dần
source: content/F3-mathematical-methods-for-physics-i/13-second-order/02-sod-damped.md
source_hash: "28182a29"
translator: agent
reviewed_by: ""
---

Một chiếc ô tô lăn qua một gờ giảm tốc thì nảy lên trên các lò xo của nó, và bộ giảm xóc dập tắt cú nảy trong vòng một hoặc hai giây. Lò xo và bộ giảm xóc cho phương trình của @sec:sod-constant-coefficients với các hệ số vật lí. Phần này đọc ba loại nghiệm như ba loại chuyển động, đo độ cản của một chiếc ô tô từ sự tắt dần của nó, và tìm thấy cùng phương trình đó trong một mạch điện.

## Một vật nặng, một lò xo và một bộ cản

Một vật khối lượng $m$ trên một lò xo độ cứng $k$ chịu lực $-kx$ khi nó cách vị trí nghỉ một khoảng $x$, và một bộ cản, một pít-tông trong dầu, thêm một lực $-b\dot x$ ngược chiều vận tốc. Định luật Newton $m\ddot x = -kx - b\dot x$ là @eq:sod-homogeneous với $a = m$. Chia cho $m$ và đặt tên cho hai hằng số quan trọng:
$$ \ddot x + 2\gamma\,\dot x + \omega_0^2\,x = 0 , \qquad \gamma = \frac{b}{2m} , \qquad \omega_0 = \sqrt{\frac{k}{m}} . $$ {#eq:sod-damped}
*Tốc độ tắt dần* $\gamma$ có đơn vị nghịch đảo giây, và $\omega_0$ là tần số góc mà vật sẽ có nếu không có bộ cản, *tần số riêng* của nó. Các nghiệm của phương trình đặc trưng là $s = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2}$, và việc so sánh $\gamma$ với $\omega_0$ cho ba trường hợp (@fig:sod-three-cases).

- *Cản yếu*, $\gamma < \omega_0$: nghiệm phức, và theo @eq:sod-complex-roots vật dao động bên trong đường bao $e^{-\gamma t}$ với tần số góc
$$ \omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} . $$ {#eq:sod-damped-frequency}
- *Cản tới hạn*, $\gamma = \omega_0$: một nghiệm kép, và $x = (C_1 + C_2 t)\,e^{-\omega_0 t}$ theo @eq:sod-double-root.
- *Cản mạnh*, $\gamma > \omega_0$: hai nghiệm thực âm, và vật bò trở về mà không dao động. Nghiệm chậm hơn, $-\gamma + \sqrt{\gamma^2 - \omega_0^2}$, tiến gần tới không khi $\gamma$ tăng, nên một vật bị cản nhiều hơn hẳn sẽ mất nhiều thời gian hơn để trở về.

Trong các chuyển động bắt đầu từ trạng thái nghỉ, chuyển động tới hạn trở về nhanh nhất mà không vượt qua điểm không. Bộ giảm xóc, kim của đồng hồ đo và những cánh cửa tự đóng được đặt dưới mức đó nhưng gần nó, nơi một dao động nhỏ vượt qua vị trí nghỉ được chấp nhận để đổi lấy sự trở về nhanh hơn.

::: figure fig:sod-three-cases {fig=f3-13-three-cases width=0.8}
Các nghiệm của @eq:sod-damped với $\omega_0 = 2\pi\,\unit{s^{-1}}$, chu kì một giây khi không có cản, từ $x(0) = 1$ ở trạng thái nghỉ. Cản yếu với $\gamma = 0{,}1\,\omega_0$ (nét liền), cản tới hạn với $\gamma = \omega_0$ (nét đứt), và cản mạnh với $\gamma = 4\,\omega_0$ (nét chấm).
:::

## Đọc độ cản từ một sự tắt dần

Trong trường hợp cản yếu, các đỉnh của dao động nằm gần đường bao $e^{-\gamma t}$, và các đỉnh liên tiếp cùng một phía cách nhau một chu kì $T_\mathrm{d} = 2\pi/\omega_\mathrm{d}$. Tỉ số của hai đỉnh như vậy là $e^{\gamma T_\mathrm{d}}$, và lôgarit của nó là *giảm lượng lôga*
$$ \delta = \ln\frac{x_n}{x_{n+1}} = \gamma\,T_\mathrm{d} . $$ {#eq:sod-decrement}
Một bản ghi dao động cho $T_\mathrm{d}$ từ thời gian giữa các đỉnh và $\delta$ từ độ cao của chúng, nên nó cho $\gamma$, và sau đó $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2}$ theo @eq:sod-damped-frequency. Một con số duy nhất đo mức độ cản nhẹ của một hệ, *hệ số phẩm chất*
$$ Q = \frac{\omega_0}{2\gamma} . $$ {#eq:sod-quality}
Với cản nhẹ, $Q$ bằng $\pi$ nhân với số dao động mà trong đó biên độ giảm đi $e$ lần, vì điều đó mất thời gian $1/\gamma = 2Q/\omega_0$. Một âm thoa ở \qty{440}{Hz} có biên độ giảm $e$ lần trong mười giây thực hiện 4400 dao động trong thời gian đó, nên $Q$ của nó vào khoảng $\pi \times 4400$, trên mười nghìn, còn một chiếc ô tô trên các lò xo của nó có $Q$ gần bằng một.

::: figure fig:sod-envelope {fig=f3-13-envelope width=0.8}
Độ cao của thân xe trong @ex:sod-car so với vị trí nghỉ sau khi nó bị ấn xuống rồi thả ra. Hai đỉnh đầu tiên là \qty{40}{mm} và \qty{6.0}{mm} (các chấm), cách nhau một chu kì \qty{0.84}{s}. Các đường bao $\pm(\qty{40}{mm})\,e^{-\gamma(t - t_1)}$ với $\gamma = \qty{2.258}{s^{-1}}$ (nét đứt) đi qua chúng.
:::

::: example ex:sod-car (Độ cản của một chiếc ô tô)
Một góc của một chiếc ô tô mang khối lượng \qty{350}{kg}. Một bánh xe được giữ yên, thân xe phía trên nó bị ấn xuống rồi thả ra, và một bản ghi độ cao của nó cho thấy đỉnh đầu tiên cao \qty{40}{mm} trên vị trí nghỉ và đỉnh kế tiếp cùng phía cao \qty{6.0}{mm}, sau đó \qty{0.84}{s} (@fig:sod-envelope). Tìm tốc độ tắt dần, hệ số $b$ của bộ cản, tần số riêng, độ cứng của lò xo và $Q$.

*Ước lượng.* Dao động mất một thừa số gần 7 trong một chu kì, nên $\gamma T_\mathrm{d}$ gần 2 và $\gamma$ gần \qty{2}{s^{-1}}. Chu kì gần một giây, nên $\omega_0$ gần \qty{7}{s^{-1}}, và $Q$ gần 2.

*Độ cản.* Theo @eq:sod-decrement, $\delta = \ln(40/6{,}0) = 1{,}89712$ và $\gamma = \delta/T_\mathrm{d} = 1{,}89712/\qty{0.84}{s} = \qty{2.25848}{s^{-1}}$. Khi đó $b = 2m\gamma = 2 \times \qty{350}{kg} \times \qty{2.25848}{s^{-1}} = \qty{1580.9}{kg/s}$.

*Các tần số.* $\omega_\mathrm{d} = 2\pi/\qty{0.84}{s} = \qty{7.47998}{s^{-1}}$, nên $\omega_0 = \sqrt{7{,}47998^2 + 2{,}25848^2}\,\unit{s^{-1}} = \qty{7.81350}{s^{-1}}$.

*Lò xo.* $k = m\omega_0^2 = \qty{350}{kg} \times (\qty{7.81350}{s^{-1}})^2 = \qty{21368}{N/m}$, khoảng \qty{21.4}{kN/m}.

*Phẩm chất.* $Q = \omega_0/(2\gamma) = 7{,}81350/4{,}51695 = 1{,}730$.

*Kiểm tra.* Độ cản chỉ làm tần số giảm xuống $\omega_\mathrm{d}/\omega_0 = 0{,}957$, dù dao động mất 85 phần trăm độ cao trong mỗi chu kì: độ cản thể hiện ở biên độ nhiều hơn hẳn so với ở chu kì. Tỉ số $\gamma/\omega_0 = 0{,}289$ nhỏ hơn một, nên chiếc xe là cản yếu, đúng như dao động vượt qua vị trí nghỉ đã cho thấy.
:::

## Cùng phương trình trong một mạch điện

Một cuộn dây độ tự cảm $L$, một điện trở $R$ và một tụ điện $C$ trong một vòng, không có nguồn, tuân theo quy tắc Kirchhoff rằng các điện áp quanh vòng cộng lại bằng không. Với điện tích $q$ trên tụ và dòng điện $I = \dot q$, các điện áp là $L\dot I$ trên cuộn dây, $RI$ trên điện trở và $q/C$ trên tụ:
$$ L\,\ddot q + R\,\dot q + \frac{q}{C} = 0 . $$ {#eq:sod-rlc}
Đây là @eq:sod-damped, từng số hạng một (@fig:sod-spring-rlc), với
$$ \gamma = \frac{R}{2L} , \qquad \omega_0 = \frac{1}{\sqrt{LC}} . $$ {#eq:sod-rlc-constants}
Độ tự cảm đóng vai khối lượng, vì nó cản trở sự thay đổi của dòng điện như khối lượng cản trở sự thay đổi của vận tốc; điện trở đóng vai bộ cản, vì nó biến năng lượng thành nhiệt với tốc độ $RI^2$ như bộ cản làm với $b\dot x^2$; và $1/C$ đóng vai độ cứng, vì năng lượng $q^2/(2C)$ của tụ có dạng $kx^2/2$ của năng lượng một lò xo. Sự tương ứng không phải là một sự giống nhau ngẫu nhiên: cả hai hệ trao đổi một năng lượng chuyển động dự trữ với một năng lượng vị trí dự trữ và mất một phần của nó trong mỗi dao động, và cùng phương trình suy ra từ cùng cách tính sổ sách đó. Trường hợp tới hạn $\gamma = \omega_0$ của mạch xảy ra ở điện trở $R_\mathrm{c} = 2\sqrt{L/C}$.

::: figure fig:sod-spring-rlc {fig=f3-13-spring-rlc width=1}
(a) Một vật nặng $m$ trên một lò xo $k$ với một bộ cản $b$. (b) Một cuộn dây $L$, một điện trở $R$ và một tụ điện $C$ trong một vòng. Mỗi số hạng của $m\ddot x + b\dot x + kx = 0$ có số hạng tương ứng trong $L\ddot q + R\dot q + q/C = 0$; mỗi phương trình được viết bên dưới hình vẽ của nó.
:::

::: example ex:sod-critical (Điện trở tới hạn)
Một cuộn dây \qty{10}{mH} và một tụ điện \qty{1.0}{\micro F} tạo thành một vòng với một điện trở. Tìm tần số riêng, điện trở làm vòng cản tới hạn, và tốc độ tắt dần, tần số và $Q$ với một điện trở \qty{20}{Ω}.

*Ước lượng.* $LC = 10^{-8}$ tính bằng giây bình phương, nên $\omega_0$ là $10^4$ trên giây, và $\sqrt{L/C} = \sqrt{10^4}$ ôm là \qty{100}{Ω}.

*Tần số riêng.* Theo @eq:sod-rlc-constants, $\omega_0 = 1/\sqrt{(\qty{0.010}{H})(\qty{1.0e-6}{F})} = \qty{1.0000e4}{s^{-1}}$, hay $f_0 = \omega_0/(2\pi) = \qty{1591.5}{Hz}$.

*Điện trở tới hạn.* $R_\mathrm{c} = 2\sqrt{L/C} = 2\sqrt{\qty{1.0e4}{Ω^2}} = \qty{200}{Ω}$.

*Với \qty{20}{Ω}.* $\gamma = R/(2L) = \qty{20}{Ω}/\qty{0.020}{H} = \qty{1000}{s^{-1}}$, nên $\omega_\mathrm{d} = \sqrt{10^8 - 10^6}\,\unit{s^{-1}} = \qty{9949.87}{s^{-1}}$ và $Q = \omega_0/(2\gamma) = 5{,}000$.

*Kiểm tra.* Về đơn vị: một henry là một ôm giây, nên $R/L$ là nghịch đảo giây, và một fara là một giây trên ôm, nên $LC$ là giây bình phương. Điện trở \qty{20}{Ω} bằng một phần mười $R_\mathrm{c}$, nên $\gamma = \omega_0/10$, và tần số chỉ giảm nửa phần trăm.
:::

::: check chk:sod-damped
1. Một vật \qty{0.50}{kg} treo trên một lò xo \qty{200}{N/m} với một bộ cản \qty{4.0}{kg/s}. Tìm $\gamma$, $\omega_0$ và trường hợp cản.
2. Hai đỉnh liên tiếp cùng một phía là \qty{12}{mm} và \qty{9.0}{mm}, cách nhau \qty{0.40}{s}. Tìm $\gamma$.
3. Trong một mạch RLC, đại lượng nào đóng vai khối lượng, và vì sao?
4. Tìm điện trở tới hạn cho một cuộn dây \qty{0.10}{H} và một tụ điện \qty{40}{\micro F}.
:::

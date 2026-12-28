---
title: Bài tập
source: content/M3-analytical-mechanics/03-hamiltons-principle/exercises.md
source_hash: "51df97f3"
translator: agent:m1ch12
reviewed_by: ""
---

## Tác dụng của một đường đi

::: exercise exr:act-earth-orbit {level=1 kind=computation}
Trái Đất, khối lượng \qty{5.97e24}{kg}, chuyển động quanh Mặt Trời với tốc độ \qty{29.8}{km/s} trên một quỹ đạo gần tròn, trong một năm \qty{3.156e7}{s}. Trên một quỹ đạo tròn thế năng là $U = -2K$. (a) Tìm tác dụng của một năm quỹ đạo. (b) Viết nó theo đơn vị $\hbar = \const{hbar}$.
:::

::: exercise exr:act-triangle {level=2 kind=computation}
Một quả bóng \qty{0.15}{kg} được ném thẳng lên và được bắt lại ở cùng độ cao sau $T = \qty{1.0}{s}$. Thử đường đi đi lên với tốc độ đều đến độ cao $h$ tại $T/2$, rồi rơi lại với cùng tốc độ (@fig:act-exr-triangle). (a) Tìm tác dụng của đường đi này như một hàm của $h$. (b) Tìm $h$ làm nó nhỏ nhất, và tác dụng nhỏ nhất đó. (c) So sánh nó với đường đi thật của @eq:act-throw với $v_x = 0$.
:::

::: figure fig:act-exr-triangle {fig=m3-03-exr-triangle width=0.6}
Một đường đi thử cho một quả bóng ném lên và được bắt lại sau $T$ (đậm). Nó đi lên với tốc độ đều đến độ cao $h$ tại $T/2$, rồi đi xuống lại. Parabol thật có cùng đỉnh được vẽ nét đứt.
:::

::: exercise exr:act-wrong-sign {level=1 kind=context}
Một sinh viên viết tác dụng của một quả bóng trong trọng trường đều là tích phân của $K + U$ thay vì $K - U$. (a) Giá trị dừng của tích phân này cho phương trình chuyển động nào? (b) Một quả bóng tuân theo phương trình đó sẽ chuyển động thế nào sau khi rời tay?
:::

## Nguyên lí Hamilton

::: exercise exr:act-lemma {level=2 kind=derivation}
Cho $f(t)$ liên tục trên $t_1 \le t \le t_2$, với $\int_{t_1}^{t_2} f\eta\,\mathrm{d}t = 0$ với mọi hàm trơn $\eta$ bằng không ở cả hai đầu. (a) Giả sử $f(t_0) > 0$ tại một thời điểm giữa hai đầu. Chứng tỏ rằng $f > 0$ trên một khoảng $a < t < b$ nào đó quanh $t_0$. (b) Lấy $\eta = (t - a)^2(b - t)^2$ trên khoảng đó và $\eta = 0$ bên ngoài. Chứng tỏ rằng nó đủ trơn, và nó cho một tích phân dương. (c) Từ đó suy ra gì về $f$?
:::

::: exercise exr:act-free-end {level=3 kind=derivation}
Trong nguyên lí Hamilton cả hai đầu đều cố định. Bây giờ cho vị trí cuối tại $t_2$ được tự do, để $\eta(t_2)$ có thể nhận giá trị bất kì. (a) Chứng tỏ rằng khi đó một tác dụng dừng cần phương trình Lagrange và cả $\partial\mathcal{L}/\partial\dot q = 0$ tại $t_2$. (b) Một quả bóng \qty{0.15}{kg} rời tay hướng lên tại $t = 0$, và độ cao của nó tại $T = \qty{0.80}{s}$ được tự do (@fig:act-exr-free-end). Tìm đường đi có tác dụng dừng, tốc độ ban đầu của nó và độ cao của nó tại $T$. (c) Tính tác dụng của các đường đi thật $z = v_0 t - \tfrac12 gt^2$ như một hàm của $v_0$, và kiểm tra rằng nó nhỏ nhất tại tốc độ của (b).
:::

::: figure fig:act-exr-free-end {fig=m3-03-exr-free-end width=0.6}
Các cú ném cùng rời tay tại $t = 0$, với các tốc độ ban đầu khác nhau, được theo dõi đến $t = T$ (xám). Khi độ cao cuối được tự do, tác dụng dừng với cú ném lên tới đỉnh tại $T$ (đậm).
:::

## Dừng, không phải lúc nào cũng nhỏ nhất

::: exercise exr:act-pendulum-focus {level=1 kind=computation}
Một con lắc dài \qty{0.50}{m} dao động nhỏ. (a) Sau bao lâu thì tiêu điểm động học đầu tiên của một điểm xuất phát ở vị trí thấp nhất đến? (b) Một đường đi thật rời vị trí thấp nhất và trở lại đó sau \qty{1.0}{s}. Tác dụng của nó là cực tiểu hay điểm yên ngựa?
:::

::: exercise exr:act-osc-action {level=3 kind=derivation}
Một dao động tử khối lượng $m$ và tần số góc $\omega_0$ đi từ $x = 0$ tại $t = 0$ đến $x = X$ tại $t = T$. (a) Chứng tỏ rằng đường đi thật của nó là $x = X\sin\omega_0 t/\sin\omega_0 T$, với $\omega_0 T$ không phải là bội của $\pi$. (b) Chứng tỏ rằng tác dụng của nó là $S = \tfrac12 m\omega_0 X^2\cot\omega_0 T$. (c) Với $m = \qty{1.0}{kg}$, $\omega_0 = \pi$ tính theo $\mathrm{rad/s}$, $X = \qty{0.10}{m}$ và $T = \qty{0.50}{s}$, so sánh $S$ với tác dụng của đường đi thẳng $x = Xt/T$. (d) Điều gì xảy ra với đường đi thật và với $S$ khi $T$ tiến tới nửa chu kì?
:::

::: exercise exr:act-mixed-bend {level=2 kind=computation}
Uốn đường đi của dao động tử trong @ex:act-oscillator với $T = \qty{1.2}{s}$ bởi $\eta = \varepsilon_1\sin(\pi t/T) + \varepsilon_2\sin(2\pi t/T)$. (a) Chứng tỏ rằng các số hạng chéo giữa hai hàm sin triệt tiêu trong @eq:act-second-variation. (b) Tìm tỉ số $\varepsilon_2/\varepsilon_1$ để tác dụng không đổi đến bậc hai. (c) Các độ uốn này nằm ở đâu trong @fig:act-saddle?
:::

::: exercise exr:act-globe {level=1 kind=context}
Hai thị trấn nằm trên xích đạo, thị trấn thứ hai cách thị trấn thứ nhất $200^\circ$ kinh độ về phía đông. (a) Đường đi dọc xích đạo về phía đông dài bao nhiêu, tính bằng độ cung, và đường về phía tây dài bao nhiêu? (b) Đường phía đông là một đường tròn lớn, nên nó thẳng trên mặt cầu. Vì sao nó không phải là đường ngắn nhất? (c) Điểm nào trên nó đóng vai trò tiêu điểm động học?
:::

## Vì sao lại là một nguyên lí về đường đi

::: exercise exr:act-buckyball {level=2 kind=computation}
Một phân tử carbon 60, khối lượng \qty{1.2e-24}{kg}, bay \qty{1.0}{m} với tốc độ \qty{200}{m/s} trong chân không. (a) Tìm $\varepsilon_\hbar$ của @eq:act-eps-hbar cho chuyến bay của nó. (b) So sánh nó với kích thước của phân tử, khoảng \qty{1}{nm}. (c) Bạn có chờ đợi các phân tử như vậy biểu hiện độ nhòe của cơ học lượng tử không? Nêu một lí do.
:::

## Liên kết và hàm Lagrange tương đương

::: exercise exr:act-lift {level=1 kind=computation}
Một thang máy đi lên với gia tốc không đổi $A = \qty{1.5}{m/s^2}$. Một quả bóng được tung thẳng lên trong đó, và được bắt lại ở cùng độ cao so với sàn sau \qty{0.80}{s} (@fig:act-exr-lift). (a) Dùng @eq:act-lift để tìm nó lên cao bao nhiêu so với bàn tay. (b) Với cùng thời gian bay, nó sẽ lên cao bao nhiêu trong một thang máy đứng yên?
:::

::: figure fig:act-exr-lift {fig=m3-03-exr-lift width=0.5}
Một quả bóng được tung lên và bắt lại trong một thang máy đang tăng tốc đi lên với gia tốc $A$. Đường đi của nó trên bàn tay được vẽ như thang máy thấy (nét mực), bên cạnh đường đi với cùng thời gian trong một thang máy đứng yên (nét đứt).
:::

::: exercise exr:act-gauge-throw {level=2 kind=computation}
Một quả bóng \qty{0.15}{kg} được gán hàm Lagrange $\mathcal{L}' = \tfrac12 m\dot z^2 + mgt\dot z$ thay cho $\mathcal{L} = \tfrac12 m\dot z^2 - mgz$. (a) Tìm $F(z, t)$ với $\mathcal{L}' = \mathcal{L} + \mathrm{d}F/\mathrm{d}t$. (b) Chứng tỏ rằng $S' = S$ với mọi đường đi bắt đầu tại $z = 0$ lúc $t = 0$ và kết thúc tại $z = 0$. (c) Một quả bóng được ném từ bàn tay tại $z = 0$ lên một cái kệ cao hơn \qty{1.0}{m}, trong \qty{1.0}{s} (@fig:act-exr-shelf). Tìm $S' - S$ cho mọi đường đi giữa hai đầu này, và nói vì sao cả hai hàm Lagrange cho cùng một cú ném.
:::

::: figure fig:act-exr-shelf {fig=m3-03-exr-shelf width=0.5}
Một quả bóng được ném từ bàn tay ở độ cao $z = 0$ lên một cái kệ cao hơn. Đường đi thật (nét mực) và hai đường đi khác giữa cùng hai đầu tại cùng các thời điểm (màu xám).
:::

::: exercise exr:act-dido {level=3 kind=derivation}
Một hàng rào dài $\ell$ chạy từ một điểm của một bờ biển thẳng đến một điểm khác, và phần đất giữa hàng rào và bờ có diện tích $\int y\,\mathrm{d}x$ (@fig:act-exr-dido). (a) Hai đầu cố định. Dùng một nhân tử để chứng tỏ rằng hàng rào có diện tích lớn nhất với chiều dài của nó là một cung tròn. (b) Cho hai đầu di chuyển dọc theo bờ. Trong các cung tròn dài $\ell$, chứng tỏ rằng nửa đường tròn bao được nhiều nhất. (c) Với $\ell = \qty{100}{m}$, so sánh nửa đường tròn với hình chữ nhật ba cạnh tốt nhất.
:::

::: figure fig:act-exr-dido {fig=m3-03-exr-dido width=0.6}
Các hàng rào cùng chiều dài dọc theo một bờ biển thẳng: ba cung tròn với các đầu khác nhau (màu xám và nét mực), và một hình chữ nhật ba cạnh (nét đứt). Nửa đường tròn được vẽ bằng nét mực.
:::

::: exercise exr:act-damped {level=3 kind=derivation}
Xét hàm Lagrange $\mathcal{L} = \mathrm{e}^{\gamma t}\bigl(\tfrac12 m\dot x^2 - \tfrac12 kx^2\bigr)$, với $\gamma$ là một hằng số. (a) Chứng tỏ rằng phương trình Lagrange cho $m\ddot x + m\gamma\dot x + kx = 0$, dao động tử có lực cản tỉ lệ với tốc độ. (b) Tìm $\partial\mathcal{L}/\partial\dot x$. Nó khác động lượng $m\dot x$ thế nào? (c) Vì sao hàm Lagrange này không bác bỏ được @mis:act-covers-friction?
:::

## Đường đi trên một lưới

::: exercise exr:act-two-steps {level=1 kind=computation}
Đặt cú ném của @ex:act-grid-throw lên một lưới chỉ có $N = 2$ bước $\Delta t = \qty{0.5}{s}$, với một điểm bên trong $q_1$ (@fig:act-exr-two-step). (a) Viết $S_\mathrm{d}$ như một hàm của $q_1$. (b) Tìm $q_1$ làm nó dừng, và giá trị của $S_\mathrm{d}$ tại đó. (c) So sánh cả hai với @exr:act-triangle.
:::

::: figure fig:act-exr-two-step {fig=m3-03-exr-two-step width=0.6}
(a) Một đường đi hai bước trên lưới cho một cú ném: hai đầu cố định và một điểm $q_1$ ở giữa tự do (nét mực), với parabol trơn vẽ nét đứt. (b) Tác dụng rời rạc theo $q_1$: một parabol có bề lõm hướng lên.
:::

::: exercise exr:act-euler-energy {level=1 kind=computation}
Xét quy tắc Euler cho dao động tử của @ex:act-two-rules, với $\Delta t = \qty{0.02}{s}$. (a) Sau bao nhiêu bước thì năng lượng tăng gấp đôi, và vào thời điểm nào? (b) Bước nào sẽ giữ mức tăng năng lượng dưới 1 phần trăm trong \qty{10}{s}? Khi đó cần bao nhiêu bước?
:::

::: exercise exr:act-leapfrog-energy {level=2 kind=derivation}
Áp dụng quy tắc nhảy cóc @eq:act-leapfrog cho một dao động tử, $U = \tfrac12 kx^2$. (a) Chứng tỏ rằng đại lượng $E_\mathrm{d} = \tfrac12 m\bigl((x_{k+1} - x_k)/\Delta t\bigr)^2 + \tfrac12 k\,x_k x_{k+1}$ như nhau tại mọi bước. (b) Chứng tỏ rằng $E_\mathrm{d}$ tiến tới năng lượng khi $\Delta t \to 0$. (c) Tìm $E_\mathrm{d}$ cho điểm xuất phát của @ex:act-two-rules, và so sánh nó với năng lượng lúc đầu.
:::

::: exercise exr:act-leapfrog-period {level=3 kind=derivation}
(a) Chứng tỏ rằng $x_k = \cos(k\,\Omega\,\Delta t)$ là nghiệm của quy tắc nhảy cóc cho một dao động tử có tần số góc $\omega_0$, nếu $\sin(\Omega\,\Delta t/2) = \omega_0\Delta t/2$. (b) Với $\omega_0 = \pi$ tính bằng $\mathrm{rad/s}$ và $\Delta t = \qty{0.5}{s}$, tìm chu kì của quy tắc nhảy cóc (@fig:act-exr-leapfrog). (c) Điều gì xảy ra khi $\Delta t > 2/\omega_0$?
:::

::: figure fig:act-exr-leapfrog {fig=m3-03-exr-leapfrog width=0.7}
Một dao động tử có chu kì \qty{2}{s} (nét đứt) và quy tắc nhảy cóc với các bước \qty{0.5}{s} (các chấm). Các chấm nằm trên một đường cosin có chu kì ngắn hơn (nét mực), và chúng đi trước dao động thật.
:::

## Thực hành: tác dụng của một quả bóng được ném

::: exercise exr:act-lab-scale {level=2 kind=computation}
Trong bài thực hành của @sec:act-thrown-ball-lab thang đo bị đặt nhỏ đi 10 phần trăm, nên mọi độ dài theo dõi được bằng 0,9 lần độ dài thật. (a) Chứng tỏ rằng khi đó các độ cao theo dõi được nằm trên một parabol với gia tốc hướng xuống $a' = 0{,}9\,g$. (b) Dùng tác dụng trơn với $g$ để tìm độ dốc $b$ và độ cong $c$ của $S(\varepsilon)$ với độ uốn $\varepsilon\sin(\pi t/T)$. Chứng tỏ rằng đáy nằm tại $\varepsilon^* = 4T^2(g - a')/\pi^3$. (c) Tìm $\varepsilon^*$ với $T = \qty{0.800}{s}$.
:::

::: exercise exr:act-lab-drag {level=1 kind=context}
Lực cản của không khí lên một quả bóng tennis ở \qty{5}{m/s} vào khoảng một phần hai mươi trọng lượng của nó. Thế nhưng trong bài thực hành nó chỉ dời đáy của tác dụng một lượng \qty{0.24}{mm}. (a) Thành phần thẳng đứng của lực cản hướng về đâu khi quả bóng đi lên, và khi nó rơi xuống? (b) Vì sao hai nửa chuyến bay gần như triệt tiêu nhau với độ uốn $\sin(\pi t/T)$? (c) Độ uốn nào sẽ cho thấy lực cản rõ hơn?
:::

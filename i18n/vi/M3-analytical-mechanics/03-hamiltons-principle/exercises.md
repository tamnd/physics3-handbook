---
title: Bài tập
source: content/M3-analytical-mechanics/03-hamiltons-principle/exercises.md
source_hash: "d52907ab"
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

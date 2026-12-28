---
title: Khi rào trong suốt như thuỷ tinh
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/04-tnl-resonances.md
source_hash: "9f6725fb"
translator: agent
reviewed_by: ""
---

Chuyện gì xảy ra ở phía trên đỉnh rào? Một quả bóng đủ nhanh thì luôn sang được bên kia. Các electron $\qty{2.5}{eV}$ gặp một rào $\qty{2.0}{eV}$ và $\qty{0.50}{nm}$ thì không: 43 % trong số đó quay lại, vì mỗi mép là một bậc. Nhưng ở $\qty{3.5}{eV}$, tất cả đều đi qua, dù hai mép vẫn còn đó. Mục này cho thấy vì sao hai lần phản xạ có thể cộng lại thành không.

## Phía trên đỉnh rào

Khi $E > U_0$, trong rào có sóng, với $k_2$ của @eq:tnl-wave-numbers. Ta dùng lại được @eq:tnl-barrier nếu viết $-ik_2$ thay cho $\kappa$. Hàm sin hypebolic trở thành hàm sin thường, $\sinh^2\kappa a = -\sin^2k_2a$, và $U_0 - E$ cũng đổi dấu:
$$ T = \left[1 + \frac{U_0^2}{4E(E - U_0)}\sin^2k_2a\right]^{-1} . $$ {#eq:tnl-over}
Khi năng lượng tăng, hàm sin lên rồi xuống. Mỗi lần nó bằng không thì $T = 1$. Điều đó xảy ra khi $k_2a = n\pi$, tức là khi rào chứa vừa đúng một số nguyên nửa sóng:
$$ E_n = U_0 + \frac{n^2h^2}{8ma^2} , \qquad n = 1, 2, 3, \dots $$ {#eq:tnl-clear}
Bạn đã quen với phần thứ hai. Nó là năng lượng của một hạt trong hộp rộng $a$ (@eq:sst-box), tính từ đỉnh rào.

Với rào của ta, $h^2/(8ma^2) = \qty{1.504}{eV}$. Vậy nó trong suốt ở 3,50 và ở $\qty{8.02}{eV}$, @fig:tnl-clear. Giữa hai năng lượng ấy, $T$ xuống đến 0,94. Trong một rào rộng gấp đôi có chỗ cho nhiều nửa sóng hơn, và các năng lượng trong suốt nằm gần nhau hơn. Những chỗ trũng giữa chúng sâu nhất ở gần đỉnh rào.

::: figure fig:tnl-clear {fig=q2-03-clear width=1}
(a) Xác suất truyền qua của electron ở các rào $\qty{2.0}{eV}$, rộng $\qty{0.50}{nm}$ (nét liền) và rộng $\qty{1.0}{nm}$ (nét đứt). Hai chấm là hai năng lượng trong suốt đầu tiên của rào hẹp. (b) Một giếng $\qty{10}{eV}$ và $\qty{0.50}{nm}$ cũng trả electron về, trừ ở một số năng lượng (chấm).
:::

## Hai phản xạ triệt tiêu nhau

Mỗi mép đều trả về một sóng. Làm sao cả hai cùng nhau lại không trả về gì? Hãy đi theo sóng trên đường qua rào, @fig:tnl-echoes.

Ở mép trước, phần $r = (k_1 - k_2)/(k_1 + k_2)$ phản xạ ngay. Ở $\qty{3.504}{eV}$, nó bằng 0,208. Phần còn lại đi vào. Ở mép sau, sóng gặp một bậc ngược lại, và phần phản xạ ở đó là $-r$. Nó quay về mép trước, và phần lớn ra ngoài. Như vậy nó đi qua mép trước hai lần, và điều này cho thừa số $1 - r^2$. Một phần nhỏ còn ở lại bên trong và đi thêm một vòng, rồi một vòng nữa.

::: figure fig:tnl-echoes {fig=q2-03-echoes width=0.75}
Các sóng mà một rào trả về ở một năng lượng trong suốt, $\qty{3.504}{eV}$ với rào $\qty{2.0}{eV}$ và $\qty{0.50}{nm}$. Sóng tới có biên độ 1. Mọi đường đi đều nằm trên một đường thẳng. Chúng được vẽ đường này dưới đường kia để bạn phân biệt được.
:::

Đường đến mép sau rồi trở lại dài $2a$. Ở một năng lượng trong suốt, nó bằng một số nguyên bước sóng. Vậy mọi sóng ra sau đều về với cùng một pha, và ta được cộng chúng như các số thường:
$$ r - r(1 - r^2) - r^3(1 - r^2) - r^5(1 - r^2) - \dots = r - \frac{r(1 - r^2)}{1 - r^2} = 0 . $$ {#eq:tnl-echoes}
Với các con số của ta, đó là $0{,}208 - 0{,}199 - 0{,}009 - \dots = 0$. Tất cả các sóng khác cùng nhau triệt tiêu sóng từ mép trước.

Lớp phủ mỏng trên thấu kính cũng hoạt động như vậy (@sec:ifr-films). Ở đó hai phản xạ cùng dấu, nên lớp phủ phải dày một phần tư bước sóng (@eq:ifr-quarter-wave). Rào của ta có hai phản xạ trái dấu, và nó cần nửa bước sóng. Với ánh sáng giữa hai tấm gương, E3 tìm được một công thức cùng dạng với @eq:tnl-over (@eq:fpi-airy-lossless). Đó cũng là một tổng của các đường đi như thế.

## Một nguyên tử mà electron không thấy

Lập luận này không cần đến một cái rào. Giếng cũng có hai mép. Hãy viết $-U_0$ thay cho $U_0$ trong @eq:tnl-over, và bạn có xác suất truyền qua một giếng sâu $U_0$. Các electron chậm gần như đều quay lại, dù giếng hút chúng vào. Ở một số năng lượng thì tất cả đi qua, @fig:tnl-clear (b).

Năm 1921, Carl Ramsauer thấy một điều như vậy trong chất khí [@ramsauer1921]. Ông cho các electron chậm đi qua khí argon và đo xem chúng va vào nguyên tử thường xuyên đến mức nào. Người ta chờ đợi rằng electron càng chậm thì càng dễ bị hất khỏi đường đi. Dưới vài electronvôn, điều ngược lại xảy ra. Electron càng chậm thì đường đi càng thoáng, như thể các nguyên tử không có ở đó. Những phép đo về sau đặt chỗ thoáng nhất ở gần $\qty{0.25}{eV}$. Ở đó, một nguyên tử argon tán xạ yếu hơn nhiều lần so với ở $\qty{1}{eV}$ [@buckman1997]. Đó là **hiệu ứng Ramsauer-Townsend**. Sinh viên có thể thấy nó ngay trên bàn, với một chiếc đèn chứa đầy khí xenon, ở khoảng $\qty{1}{eV}$ [@kukolich1968].

Đối với electron chậm, nguyên tử là một cái giếng nhỏ. Ở năng lượng trong suốt, sóng vừa khít với giếng đến mức nó rời đi như thể chưa từng có giếng nào. Một giếng vuông trên đường thẳng chỉ là một mô hình thô của nguyên tử tròn. Nó cho bạn biết vì sao có một khoảng trong suốt, nhưng không cho biết khoảng ấy nằm ở đâu. Năng lượng ấy phải lấy từ một phép tính trong ba chiều.

## Hai bức tường chặn ít hơn một

Bây giờ hãy đặt hai rào liên tiếp, có một khe hở ở giữa. Mỗi rào cho một ít electron đi qua. Quả bóng qua được một rào với xác suất $T_1$ thì phải qua đến hai lần, nên hai rào phải chặn nhiều hơn một rào. Với sóng, điều này sai ở một số năng lượng.

::: example ex:tnl-double (Một mức nằm giữa hai bức tường)
Trong một tinh thể, các electron có khối lượng $0{,}067\,m_\mathrm{e}$ gặp hai rào $\qty{0.30}{eV}$. Mỗi rào rộng $\qty{3.0}{nm}$, và khe giữa chúng rộng $\qty{5.0}{nm}$. Năng lượng là $\qty{0.0886}{eV}$. Hãy so sánh bóng và sóng.

Ở năng lượng này, một rào có $T_1 = 0{,}083$ (@eq:tnl-barrier). Quả bóng ở trong khe có thể nảy qua nảy lại nhiều lần trước khi ra ngoài. Xác suất của mọi cách đi cộng lại thành
$$ T_1^2(1 + R_1^2 + R_1^4 + \dots) = \frac{T_1^2}{1 - R_1^2} = \frac{T_1}{2 - T_1} = 0.043 . $$
Đó là khoảng một nửa $T_1$. Với sóng, ta cộng các biên độ chứ không cộng xác suất. Một chương trình ngắn khớp sóng ở bốn mép và cho $T = 1{,}000$. Ở $\qty{0.050}{eV}$, nó cho 0,00087, ít hơn 47 lần so với khi chỉ có một rào.
:::

$\qty{0.0886}{eV}$ có gì đặc biệt? Hãy làm cho hai tường ngoài dày vô hạn, và khe hở trở thành một giếng hữu hạn. Vòng lặp của @eq:sst-iterate cho nó một mức thấp, ở $\qty{0.0896}{eV}$. Vậy electron đi qua khi năng lượng của chúng khớp với mức nằm giữa hai tường, @fig:tnl-double. Đó là **hiệu ứng đường hầm cộng hưởng**.

::: figure fig:tnl-double {fig=q2-03-double width=0.8}
Xác suất truyền qua hai rào của @ex:tnl-double (nét liền) và qua một rào trong số đó (nét đứt). Ở nửa chiều cao, đỉnh rộng $\qty{4.7}{meV}$.
:::

@fig:tnl-inside cho thấy điều này diễn ra thế nào. Ở năng lượng của mức, mỗi sóng đi qua đi lại một lượt trong khe thì trở về cùng nhịp với sóng tiếp theo. Sóng trong khe lớn dần, đến khi mật độ của nó gấp 46 lần mật độ của chùm hạt. Mỗi bên đều rò ra một chút. Ở phía trước, phần rò ra triệt tiêu sóng mà rào thứ nhất trả về, như trong @eq:tnl-echoes. Ở phía bên kia, nó mạnh bằng chùm tới. Ở một năng lượng khác, các sóng trong khe lệch nhịp nhau, và không có gì tích lại được.

::: figure fig:tnl-inside {fig=q2-03-inside width=1}
Mật độ trong @ex:tnl-double, với $|A|^2 = 1$ và các rào tô xám. (a) Khi cộng hưởng, sóng dồn đầy khe. Hãy để ý thang chia. (b) Ở ngoài cộng hưởng, hầu như không có gì vào được khe.
:::

Năm 1974, Leroy Chang, Leo Esaki và Raphael Tsu làm ra cấu trúc này từ các lớp gali arsenua và nhôm gali arsenua [@chang1974]. Khi họ tăng điện áp, dòng điện lớn dần đến một đỉnh rồi giảm. Điện áp đã kéo mức ấy ra khỏi tầm với của các electron. Một linh kiện mà điện áp lớn hơn lại cho dòng điện nhỏ hơn thì có thể nuôi một mạch dao động. Ngày nay, những điôt có hai rào phát ra sóng có tần số đến $\qty{1.98}{THz}$ ở nhiệt độ phòng [@asada2021].

::: check chk:tnl-resonances
1. Một rào cao $\qty{2.0}{eV}$ và rộng $\qty{0.25}{nm}$. Tìm năng lượng thấp nhất mà ở đó nó cho mọi electron đi qua.
2. Hai rào giống nhau, ở một năng lượng nào đó mỗi rào có $T_1 = 0{,}10$. Bao nhiêu phần số quả bóng qua được cả hai? Với sóng, phần lớn nhất có thể có là bao nhiêu?
3. Các electron có cùng một năng lượng đi qua một giếng mà không bị phản xạ. Bạn làm giếng rộng thêm một chút. Năng lượng phải tăng hay giảm để đường đi lại trong suốt?
:::

---
title: Rào vuông
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/03-tnl-barrier.md
source_hash: "c44bbe40"
translator: agent
reviewed_by: ""
---

Cái đuôi dưới một bậc cao tắt dần, và mọi electron trở về. Bây giờ hãy cắt bậc ấy ở phía sau, trước khi cái đuôi tắt hẳn. Ở đó thế năng lại thấp, và phần còn lại của cái đuôi trở thành một sóng chạy đi. Electron hiện ra ở phía bên kia một bức tường mà chúng không đủ năng lượng để leo qua. Đây là hiệu ứng đường hầm của Q1. Ở đây ta tính nó một cách chính xác.

## Ba miền

Rào có độ cao $U_0$ và kéo dài từ $x = 0$ đến $x = a$, @fig:tnl-barrier. Năng lượng $E$ thấp hơn đỉnh rào. Phía trước lại có sóng tới $A$ và sóng phản xạ $B$. Phía sau chỉ có một sóng đi sang phải, $\psi = Fe^{ik_1x}$, với cùng số sóng như ở phía trước. Electron đã có lại động năng cũ của mình.

::: figure fig:tnl-barrier {fig=q2-03-barrier width=1 interactive=tnl-barrier}
Phía trên: một rào $U_0 = \qty{2.0}{eV}$ và $a = \qty{0.30}{nm}$, các electron $E = \qty{1.0}{eV}$, và ba sóng ở ngoài rào. Phía dưới: mật độ, với $|A|^2 = 1$. Sau rào, nó bằng $T = 0{,}169$. Trong hình động, hãy thay đổi năng lượng, độ cao và bề rộng, rồi xem $T$ thay đổi thế nào.
:::

Trong rào, các nghiệm là $e^{-\kappa x}$ và $e^{\kappa x}$, với $\kappa$ của @eq:tnl-kappa. Lần này nghiệm tăng được phép ở lại, vì rào kết thúc trước khi nó kịp lớn. Vậy có bốn biên độ chưa biết, và mỗi mép cho hai điều kiện.

Tốc độ ở hai bên như nhau, nên xác suất truyền qua là
$$ T = \frac{|F|^2}{|A|^2} . $$

## Bắt đầu từ phía bên kia

Bốn phương trình trông như một phép tính dài. Nó ngắn lại nếu ta bắt đầu ở nơi sóng đơn giản nhất: phía sau rào, nơi chỉ có một sóng. Từ đó ta đi ngược về phía trước.

::: derivation der:tnl-barrier (Xác suất truyền qua chính xác)
Gọi giá trị của $\psi$ tại $x = a$ là $\psi_a$. Ở đó, sóng sau rào có độ dốc $ik_1\psi_a$. Trong rào, nghiệm có giá trị này và độ dốc này là
$$ \psi = \psi_a\left[\cosh\kappa(a - x) - \frac{ik_1}{\kappa}\sinh\kappa(a - x)\right] . $$
Bạn có thể thử lại: tại $x = a$, dấu ngoặc bằng 1, và độ dốc của nó bằng $ik_1$. Cả hai hàm đều là nghiệm của $\psi'' = \kappa^2\psi$, và không có nghiệm nào khác vừa với hai điều kiện ấy.

Bây giờ hãy đến mép trước. Tại $x = 0$, sóng ở phía trước có giá trị $A + B$ và độ dốc $ik_1(A - B)$. Vậy
$$ A + B = \psi_a\left[\cosh\kappa a - \frac{ik_1}{\kappa}\sinh\kappa a\right] , \qquad A - B = \psi_a\left[\cosh\kappa a + \frac{i\kappa}{k_1}\sinh\kappa a\right] . $$
Một nửa của tổng cho $A$, và một nửa của hiệu cho $B$:
$$ A = \psi_a\left[\cosh\kappa a + \frac i2\left(\frac{\kappa}{k_1} - \frac{k_1}{\kappa}\right)\sinh\kappa a\right] , \qquad B = -\psi_a\,\frac i2\left(\frac{\kappa}{k_1} + \frac{k_1}{\kappa}\right)\sinh\kappa a . $$
Ta cần bình phương của các giá trị tuyệt đối. Với $\cosh^2 = 1 + \sinh^2$, bình phương thứ nhất trở thành
$$ \frac{|A|^2}{|\psi_a|^2} = 1 + \frac14\left(\frac{\kappa}{k_1} + \frac{k_1}{\kappa}\right)^2\sinh^2\kappa a , $$
và bình phương thứ hai cũng thế, chỉ thiếu số 1. Dấu ngoặc bằng $(\kappa^2 + k_1^2)/(k_1\kappa)$. Vì $\kappa^2 \propto U_0 - E$ và $k_1^2 \propto E$, bình phương của nó là $U_0^2/[E(U_0 - E)]$.
:::

Sóng ở phía sau có độ lớn như nhau ở mọi chỗ, $|F|^2 = |\psi_a|^2$. Vậy ta có cả hai xác suất. Xác suất truyền qua là
$$ T = \left[1 + \frac{U_0^2}{4E(U_0 - E)}\sinh^2\kappa a\right]^{-1} . $$ {#eq:tnl-barrier}
Phép dẫn ấy còn cho $|A|^2 = |F|^2 + |B|^2$, tức là lại có $R + T = 1$.

@fig:tnl-barrier có một câu đố nhỏ. Trong rào, mật độ giảm từ 1,83 xuống 0,17, vậy mà chùm hạt vẫn chảy đều. Có electron nào bị mất trên đường không? Không hạt nào cả. Dòng đi qua mỗi chỗ trong rào đều bằng nhau. Phần giảm và phần tăng cùng nhau mang dòng ấy, dù mỗi phần riêng ra thì không có dòng. Ở nơi có nhiều electron, số hạt đi lùi cũng gần bằng số hạt đi tới.

## Công thức gọn

Với phần lớn các rào, $\kappa a$ lớn hơn 1. Khi đó $\sinh\kappa a \approx \frac12e^{\kappa a}$, và số 1 trong dấu ngoặc nhỏ không đáng kể. Còn lại
$$ T \approx 16\,\frac{E}{U_0}\left(1 - \frac{E}{U_0}\right)e^{-2\kappa a} . $$ {#eq:tnl-thick}
Sai số tỉ đối của nó nhiều nhất vào khoảng $2e^{-2\kappa a}$. Vậy ngay từ khi $\kappa a$ bằng 2, công thức gọn đã đúng đến 4 %.

Thừa số đứng trước nhiều nhất bằng 4. Hàm mũ mới làm phần việc chính: $2\kappa a$ là bề dày của rào, đếm bằng độ sâu $1/(2\kappa)$ của mục trước.

::: example ex:tnl-barrier (Một trong 42 electron)
Các electron $\qty{1.0}{eV}$ gặp một rào $U_0 = \qty{2.0}{eV}$ và $a = \qty{0.50}{nm}$. Bao nhiêu hạt qua được? Chùm hạt mang dòng điện $\qty{1.0}{nA}$.

Với $m = \const{m_e}$ và $U_0 - E = \qty{1.0}{eV}$, ta có $\kappa = \qty{5.123e9}{m^{-1}}$ và $\kappa a = 2{,}562$. Khi đó $\sinh^2\kappa a = 41{,}5$. Phân số đứng trước nó là $4/4 = 1$. Vậy
$$ T = \frac{1}{1 + 41.5} = 0.0235 , $$
tức là 42 electron thì một hạt qua được. Công thức gọn cho $4e^{-5{,}123} = 0{,}0238$, lớn hơn 1,2 %.

Dòng điện $\qty{1.0}{nA}$ là $6{,}2 \times 10^9$ electron mỗi giây. Trong số đó, mỗi giây có $1{,}5 \times 10^8$ hạt hiện ra ở sau rào. Một quả bóng chỉ có nửa số năng lượng cần thiết thì không bao giờ sang được.
:::

Sau rào, các electron vẫn có $\qty{1.0}{eV}$. Chúng ít hơn, nhưng không hạt nào chậm hơn. Trạng thái này có một năng lượng ở mọi chỗ, và trong rào không có gì lấy bớt năng lượng.

$T$ thay đổi thế nào theo bề dày? @tbl:tnl-width cho câu trả lời, và @fig:tnl-barrier-graphs vẽ nó ra. Cứ thêm $\qty{0.1}{nm}$, $T$ lại nhỏ đi gần ba lần. Rào dày gấp đôi không làm $T$ còn một nửa: nó tụt từ 0,0235 xuống 0,000142. Trong $10\,000$ electron, 235 hạt qua được rào thứ nhất, và một hay hai hạt qua được rào thứ hai.

| $a$, tính bằng nm | $T$, chính xác | $T$, công thức gọn |
| --- | --- | --- |
| 0,1 | 0,777 | 1,44 |
| 0,2 | 0,404 | 0,515 |
| 0,3 | 0,169 | 0,185 |
| 0,5 | 0,0235 | 0,0238 |
| 1,0 | $1{,}42 \times 10^{-4}$ | $1{,}42 \times 10^{-4}$ |
| 2,0 | $5{,}0 \times 10^{-9}$ | $5{,}0 \times 10^{-9}$ |

: Các electron $\qty{1.0}{eV}$ ở một rào $\qty{2.0}{eV}$. Với rào mỏng, công thức gọn cho kết quả sai, có khi còn lớn hơn 1. {#tbl:tnl-width}

::: figure fig:tnl-barrier-graphs {fig=q2-03-barrier-graphs width=1}
Xác suất truyền qua một rào $\qty{2.0}{eV}$, trên thang logarit. (a) Theo năng lượng, chính xác (nét liền) và theo công thức gọn (nét đứt). Chấm là @ex:tnl-barrier. Ở gần đỉnh, $\kappa a$ nhỏ và công thức gọn không dùng được. (b) Theo bề dày ở $E = \qty{1.0}{eV}$, với electron (e) và proton (p).
:::

## Vì sao tường đứng vững

Bây giờ hãy bắn các proton có cùng năng lượng vào chính cái rào ấy. Proton nặng gấp 1836 lần, nên $\kappa$ lớn hơn 42,9 lần. Với $\qty{0.50}{nm}$, số mũ $2\kappa a$ tăng từ 5,12 lên 220, và
$$ T \approx 4e^{-220} \approx 2 \times 10^{-95} . $$
Cho mỗi giây có số proton đi tới bằng số electron trong chùm của ta, và để chùm ấy chạy từ thuở vũ trụ bắt đầu, suốt 13,8 tỉ năm. Đã có khoảng $3 \times 10^{27}$ proton đi tới. Khả năng để có lấy một hạt qua được là khoảng 1 phần $10^{67}$.

Vì thế hiệu ứng đường hầm là chuyện hằng ngày của electron, và hầu như không thấy ở những vật nặng hơn. Electron dễ dàng vượt qua khoảng trống giữa hai nguyên tử. Proton chỉ làm được điều đó trên vài phần trăm nanômét, như trong @exr:tnl-hydrogen. Hạt cát thì không bao giờ.

Số mũ còn giải thích vì sao những thay đổi nhỏ lại quan trọng đến thế. Nó chứa bề dày, căn bậc hai của khối lượng và căn bậc hai của phần năng lượng còn thiếu $U_0 - E$. Khi số mũ lớn, chỉ cần một trong các đại lượng ấy thêm bớt vài phần trăm là $T$ thay đổi nhiều lần. Ở Mục 6, số mũ của mẩu thori trong ngăn kéo lớn hơn của poloni 212 rất nhiều.

::: check chk:tnl-barrier
1. Các electron gặp một rào dày. Năng lượng của chúng thấp hơn đỉnh rào $\qty{1.0}{eV}$. Rào phải dày thêm bao nhiêu để số hạt qua được giảm mười lần?
2. Sau một rào, sóng có biên độ bằng 0,15 biên độ của sóng tới. Các electron đến với $\qty{0.80}{eV}$. Tìm $T$ và năng lượng của các electron ở sau rào.
3. Với $E = U_0/2$ và $\kappa a = 0{,}5$, công thức gọn cho 1,47. Vì sao điều này không thể xảy ra? Tìm giá trị đúng.
:::

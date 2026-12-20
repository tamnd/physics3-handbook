---
title: Dao động như những mũi tên quay
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/06-vec-oscillations.md
source_hash: "fd93cd13"
translator: agent
reviewed_by: ""
---

Một vật nặng gắn trên lò xo, một con lắc dao động với biên độ nhỏ, điện áp của lưới điện và áp suất trong một sóng âm đều biến đổi theo thời gian như một hàm côsin:
$$ x(t) = A\cos(\omega t - \varphi) . $$ {#eq:vec-oscillation}
Biên độ $A$ là giá trị lớn nhất, tần số góc $\omega$ bằng $2\pi$ nhân với số chu kì trong một giây, và pha ban đầu $\varphi$ cho biết khi nào đỉnh đến: tại $t = \varphi/\omega$. Một dao động loại này là dao động điều hoà; Chương 1 của M2 tìm ra nguồn gốc của nó, nhưng mục này chỉ cần hàm côsin.

## Cái bóng của một mũi tên quay

Hãy cho một mũi tên độ dài $A$ quay ngược chiều kim đồng hồ quanh gốc tọa độ của mặt phẳng phức, với tốc độ không đổi $\omega$, và cho nó ở góc $-\varphi$ tại $t = 0$. Tại thời điểm $t$ nó là số phức
$$ z(t) = Ae^{i(\omega t - \varphi)} = \tilde{x}\,e^{i\omega t} , \qquad \tilde{x} = Ae^{-i\varphi} . $$ {#eq:vec-turning-arrow}
Phần thực của nó là $A\cos(\omega t - \varphi)$, chính là @eq:vec-oscillation. Dao động là cái bóng của mũi tên quay trên trục thực (@fig:vec-turning-arrow). Đây là **biểu diễn phức** của một dao động: viết đại lượng dao động thành phần thực của một số phức quay,
$$ x(t) = \operatorname{Re}\bigl(\tilde{x}\,e^{i\omega t}\bigr) , $$ {#eq:vec-complex-representation}
và tính toán với số phức đó. Biên độ phức $\tilde{x}$ chứa hai thông tin trong một số: môđun của nó là biên độ $A$, và acgumen của nó là $-\varphi$, cho biết thời điểm.

::: figure fig:vec-turning-arrow {fig=f3-01-turning-arrow width=1 interactive=turning-arrow}
(a) Một mũi tên độ dài $A$ quay ngược chiều kim đồng hồ với tốc độ $\omega$ trong mặt phẳng phức. Bóng của nó trên trục thực là $A\cos(\omega t - \varphi)$. (b) Cái bóng theo thời gian: một hàm côsin có đỉnh đầu tiên tại $t = \varphi/\omega$. Các chấm đánh dấu mũi tên và bóng của nó tại một thời điểm.
:::

Tại sao phải làm vậy? Vì hai phép toán trở nên dễ. Đạo hàm của $e^{i\omega t}$ là $i\omega e^{i\omega t}$, nên một đạo hàm theo thời gian nhân biên độ phức với $i\omega$: vận tốc có biên độ $\omega A$ và đi trước vị trí một phần tư vòng. Và hai dao động cùng tần số cộng với nhau như hai mũi tên, như phần tiếp theo cho thấy. Hai quy tắc này biến các phương trình vi phân của dao động tử và mạch điện thành đại số, trong Chương 13 của cuốn sách này và trong Chương 11 của E1.

## Cộng hai dao động cùng tần số

Hai dao động cùng $\omega$ có các mũi tên quay cùng nhau, hợp với nhau một góc cố định. Tổng của chúng quay cùng chúng, nên nó là một dao động cùng tần số. Biên độ phức của nó là tổng của hai biên độ phức:
$$ \operatorname{Re}\bigl(\tilde{x}_1 e^{i\omega t}\bigr) + \operatorname{Re}\bigl(\tilde{x}_2 e^{i\omega t}\bigr) = \operatorname{Re}\bigl((\tilde{x}_1 + \tilde{x}_2)\,e^{i\omega t}\bigr) . $$ {#eq:vec-add-oscillations}
Hãy cộng các mũi tên theo quy tắc nối đuôi, như trong @sec:vec-adding, và đọc ra biên độ và pha của tổng.

::: example ex:vec-one-cosine (Một hàm côsin từ một hàm côsin và một hàm sin)
Viết $x(t) = 3\cos\omega t + 4\sin\omega t$, tính bằng xentimét, thành một hàm côsin $A\cos(\omega t - \varphi)$.

*Ước lượng.* Biên độ lớn hơn 4 và không quá 7. Hàm sin lớn hơn, nên đỉnh đến gần đỉnh của hàm sin, một phần tư chu kì sau $t = 0$, hơn là gần đỉnh của hàm côsin.

*Các biên độ phức.* Hàm côsin có $\tilde{x}_1 = 3$. Hàm sin là một hàm côsin trễ một phần tư chu kì, $\sin\omega t = \cos(\omega t - \pi/2)$, nên nó có $\tilde{x}_2 = 4e^{-i\pi/2} = -4i$. Tổng là
$$ \tilde{x} = 3 - 4i = 5e^{-i\,0.927} , $$
vì $\sqrt{3^2 + 4^2} = 5$ và $\arctan(4/3) = \qty{0.927}{rad} = 53{,}1^\circ$.

*Kết quả.* $x(t) = 5\cos(\omega t - 0{,}927)$, tính bằng xentimét: $A = \qty{5}{cm}$ và $\varphi = \qty{0.927}{rad}$.

*Kiểm tra.* Tại $t = 0$ công thức cho $5\cos(-0{,}927) = 3$, giống như $3 + 0$. Tại $\omega t = \pi/2$ nó cho $5\cos(0{,}644) = 4$, giống như $0 + 4$. Pha, $53{,}1^\circ$, gần $90^\circ$ hơn là gần $0^\circ$, như ước lượng đã nói. @fig:vec-two-oscillations cho thấy các mũi tên và các đường cong.
:::

::: figure fig:vec-two-oscillations {fig=f3-01-two-oscillations width=1}
(a) Các biên độ phức của @ex:vec-one-cosine: $\tilde{x}_1 = 3$ và $\tilde{x}_2 = -4i$ nối đuôi nhau, và tổng của chúng $\tilde{x} = 3 - 4i$, có môđun 5 ở góc $-0{,}927$. (b) $3\cos\omega t$, $4\sin\omega t$ và tổng của chúng $5\cos(\omega t - 0{,}927)$ theo $\omega t$.
:::

Cùng quy tắc đó cho kết quả tổng quát. Với $C\cos\omega t + S\sin\omega t$, biên độ phức là $C - iS$, nên
$$ C\cos\omega t + S\sin\omega t = \sqrt{C^2 + S^2}\,\cos(\omega t - \varphi) , \qquad \cos\varphi = \frac{C}{\sqrt{C^2 + S^2}} , \quad \sin\varphi = \frac{S}{\sqrt{C^2 + S^2}} . $$ {#eq:vec-cos-sin-sum}
Dùng dấu của $C$ và $S$ để đặt $\varphi$ vào đúng góc phần tư, như với góc của một vectơ trong @sec:vec-adding.

Hai sóng âm từ hai loa cùng phát một nốt nhạc cho thấy quy tắc này hoạt động. Tại một điểm mà mỗi sóng riêng nó cho biên độ áp suất $p_0$, và sóng thứ hai đến trễ hơn một pha $\delta$, hai mũi tên có cùng độ dài và hợp với nhau góc $\delta$. Tổng của chúng có độ dài $2p_0\cos(\delta/2)$. Với $\delta = 0$ các sóng cộng lại thành biên độ gấp đôi; với $\delta = \pi$ chúng triệt tiêu nhau, và điểm đó yên lặng. @exr:vec-speakers hỏi các con số.

## Lấy phần thực ở cuối cùng

Biểu diễn phức dùng được vì các phép toán của mục này là tuyến tính: phép cộng, phép nhân với số thực và đạo hàm theo thời gian. Với các phép toán này, phần thực của kết quả là kết quả cho các phần thực, nên bạn có thể lấy phần thực ở cuối cùng. Tích của hai đại lượng dao động không tuyến tính theo chúng, và ở đó phải lấy phần thực trước. Công suất trong một mạch điện là tích của một cường độ dòng điện và một điện áp: $\operatorname{Re}(\tilde{I}e^{i\omega t}) \cdot \operatorname{Re}(\tilde{V}e^{i\omega t})$ không bằng $\operatorname{Re}(\tilde{I}\tilde{V}e^{2i\omega t})$. @sec:vec-misconceptions quay lại điều này. Chương 11 của E1 và các sóng của M2 dùng biểu diễn phức với một lưu ý duy nhất này.

::: check chk:vec-oscillations
1. Viết các biên độ phức của $2\cos\omega t$, của $-3\sin\omega t$ và của $\cos(\omega t + \pi/4)$.
2. Viết $\cos\omega t - \sin\omega t$ thành một hàm côsin.
3. Một vị trí là $x = \operatorname{Re}(\tilde{x}e^{i\omega t})$ với $\tilde{x} = \qty{2.0}{cm}$ và $\omega = \qty{10}{rad/s}$. Tìm biên độ phức của vận tốc, và tốc độ lớn nhất.
:::

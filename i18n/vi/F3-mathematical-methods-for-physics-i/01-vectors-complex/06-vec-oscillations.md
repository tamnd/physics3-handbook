---
title: Dao động như những mũi tên quay
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/06-vec-oscillations.md
source_hash: "011c348d"
translator: agent
reviewed_by: ""
---

Hãy treo một vật nặng vào lò xo, kéo xuống một chút rồi thả ra. Vị trí của vật biến đổi theo thời gian như một hàm côsin. Góc lệch của một con lắc dao động với biên độ nhỏ, điện áp của lưới điện và áp suất trong một âm thuần cũng vậy:
$$ x(t) = A\cos(\omega t - \varphi) . $$ {#eq:vec-oscillation}
Biên độ $A$ là giá trị lớn nhất, còn tần số góc $\omega$ bằng $2\pi$ nhân với số chu kì trong một giây. Pha ban đầu $\varphi$ cho biết lúc nào dao động lên đến đỉnh: tại $t = \varphi/\omega$. Dao động như vậy gọi là dao động điều hòa. Chương 1 của M2 tìm hiểu vì sao có dao động này; ở đây ta chỉ cần hàm côsin.

## Cái bóng của một mũi tên quay

Hãy vẽ một mũi tên dài $A$ từ gốc tọa độ của mặt phẳng phức, và cho mũi tên quay ngược chiều kim đồng hồ với tốc độ không đổi $\omega$. Tại $t = 0$ mũi tên ở góc $-\varphi$. Tại thời điểm $t$, mũi tên là số phức
$$ z(t) = Ae^{i(\omega t - \varphi)} = \tilde{x}\,e^{i\omega t} , \qquad \tilde{x} = Ae^{-i\varphi} . $$ {#eq:vec-turning-arrow}
Phần thực của số này là $A\cos(\omega t - \varphi)$, chính là @eq:vec-oscillation. Dao động là hình chiếu của mũi tên quay lên trục thực, giống như cái bóng của mũi tên (@fig:vec-turning-arrow). Đây là **biểu diễn phức** của một dao động: viết đại lượng dao động thành phần thực của một số phức quay,
$$ x(t) = \operatorname{Re}\bigl(\tilde{x}\,e^{i\omega t}\bigr) , $$ {#eq:vec-complex-representation}
và tính toán với số phức đó. Biên độ phức $\tilde{x}$ chứa hai thông tin trong một số: môđun là biên độ $A$, còn acgumen là $-\varphi$, cho biết thời điểm.

::: figure fig:vec-turning-arrow {fig=f3-01-turning-arrow width=1 interactive=turning-arrow}
(a) Một mũi tên độ dài $A$ quay ngược chiều kim đồng hồ với tốc độ $\omega$ trong mặt phẳng phức. Cái bóng trên trục thực là $A\cos(\omega t - \varphi)$. (b) Cái bóng theo thời gian: một hàm côsin có đỉnh đầu tiên tại $t = \varphi/\omega$. Các chấm đánh dấu mũi tên và cái bóng tại một thời điểm.
:::

Cách viết này làm cho hai phép toán trở nên dễ. Thứ nhất là đạo hàm theo thời gian. Đạo hàm của $e^{i\omega t}$ là $i\omega e^{i\omega t}$, nên lấy đạo hàm chỉ là nhân biên độ phức với $i\omega$. Vận tốc có biên độ $\omega A$ và sớm pha hơn vị trí một phần tư vòng. Thứ hai là phép cộng: hai dao động cùng tần số cộng với nhau như hai mũi tên, như phần tiếp theo cho thấy. Hai quy tắc này biến các phương trình vi phân của dao động tử và mạch điện thành đại số, trong Chương 13 của cuốn sách này và trong Chương 11 của E1.

## Cộng hai dao động cùng tần số

Hai dao động cùng $\omega$ có các mũi tên quay cùng nhau, hợp với nhau một góc cố định. Mũi tên tổng quay cùng với chúng, nên tổng cũng là một dao động có tần số đó. Biên độ phức của tổng bằng tổng hai biên độ phức:
$$ \operatorname{Re}\bigl(\tilde{x}_1 e^{i\omega t}\bigr) + \operatorname{Re}\bigl(\tilde{x}_2 e^{i\omega t}\bigr) = \operatorname{Re}\bigl((\tilde{x}_1 + \tilde{x}_2)\,e^{i\omega t}\bigr) . $$ {#eq:vec-add-oscillations}
Hãy cộng các mũi tên theo quy tắc nối đuôi, như trong @sec:vec-adding, và đọc ra biên độ và pha của tổng.

::: example ex:vec-one-cosine (Một hàm côsin từ một hàm côsin và một hàm sin)
Viết $x(t) = 3\cos\omega t + 4\sin\omega t$, tính bằng xentimét, thành một hàm côsin $A\cos(\omega t - \varphi)$.

*Ước lượng.* Biên độ lớn hơn 4 và không quá 7. Hàm sin lớn hơn, nên đỉnh của tổng gần đỉnh của hàm sin, ở một phần tư chu kì sau $t = 0$, hơn là gần đỉnh của hàm côsin.

*Các biên độ phức.* Hàm côsin có $\tilde{x}_1 = 3$. Hàm sin là một hàm côsin trễ một phần tư chu kì, $\sin\omega t = \cos(\omega t - \pi/2)$, nên có $\tilde{x}_2 = 4e^{-i\pi/2} = -4i$. Tổng là
$$ \tilde{x} = 3 - 4i = 5e^{-i\,0.927} , $$
vì $\sqrt{3^2 + 4^2} = 5$ và $\arctan(4/3) = \qty{0.927}{rad} = 53{,}1^\circ$.

*Kết quả.* $x(t) = 5\cos(\omega t - 0{,}927)$, tính bằng xentimét: $A = \qty{5}{cm}$ và $\varphi = \qty{0.927}{rad}$.

*Kiểm tra.* Tại $t = 0$ công thức cho $5\cos(-0{,}927) = 3$, giống như $3 + 0$. Tại $\omega t = \pi/2$ công thức cho $5\cos(0{,}644) = 4$, giống như $0 + 4$. Pha, $53{,}1^\circ$, gần $90^\circ$ hơn là gần $0^\circ$, đúng như ước lượng. @fig:vec-two-oscillations cho thấy các mũi tên và các đường cong.
:::

::: figure fig:vec-two-oscillations {fig=f3-01-two-oscillations width=1}
(a) Các biên độ phức của @ex:vec-one-cosine: $\tilde{x}_1 = 3$ và $\tilde{x}_2 = -4i$ nối đuôi nhau, và tổng của chúng $\tilde{x} = 3 - 4i$, có môđun 5 ở góc $-0{,}927$. (b) $3\cos\omega t$, $4\sin\omega t$ và tổng của chúng $5\cos(\omega t - 0{,}927)$ theo $\omega t$.
:::

Cũng theo quy tắc đó, ta có kết quả tổng quát. Với $C\cos\omega t + S\sin\omega t$, biên độ phức là $C - iS$, nên
$$ C\cos\omega t + S\sin\omega t = \sqrt{C^2 + S^2}\,\cos(\omega t - \varphi) , \qquad \cos\varphi = \frac{C}{\sqrt{C^2 + S^2}} , \quad \sin\varphi = \frac{S}{\sqrt{C^2 + S^2}} . $$ {#eq:vec-cos-sin-sum}
Hãy dùng dấu của $C$ và $S$ để chọn đúng góc phần tư cho $\varphi$, như với góc của một vectơ trong @sec:vec-adding.

Hãy cho hai loa phát cùng một nốt nhạc, và đứng ở một điểm mà tại đó mỗi sóng, khi chỉ có một mình, có biên độ áp suất $p_0$. Sóng thứ hai đến trễ hơn một pha $\delta$. Khi đó hai mũi tên dài bằng nhau và hợp với nhau góc $\delta$, và tổng của chúng có độ dài $2p_0\cos(\delta/2)$. Với $\delta = 0$ hai sóng cộng lại thành biên độ gấp đôi. Với $\delta = \pi$ hai sóng triệt tiêu nhau, và ở điểm đó ta không nghe thấy gì. @exr:vec-speakers yêu cầu bạn tính bằng số.

## Lấy phần thực ở bước cuối cùng

Biểu diễn phức dùng được vì các phép toán của mục này là tuyến tính: phép cộng, phép nhân với số thực và đạo hàm theo thời gian. Với các phép toán này, tính trước rồi lấy phần thực hay lấy phần thực trước rồi tính đều ra cùng kết quả, nên bạn có thể để phần thực đến bước cuối. Tích của hai đại lượng dao động thì không tuyến tính, và khi đó phải lấy phần thực trước. Công suất trong một mạch điện là tích của cường độ dòng điện và điện áp: $\operatorname{Re}(\tilde{I}e^{i\omega t}) \cdot \operatorname{Re}(\tilde{V}e^{i\omega t})$ không bằng $\operatorname{Re}(\tilde{I}\tilde{V}e^{2i\omega t})$. @sec:vec-misconceptions quay lại điều này. Chương 11 của E1 và phần sóng của M2 dùng biểu diễn phức, và chỉ cần nhớ lưu ý này.

::: check chk:vec-oscillations
1. Viết các biên độ phức của $2\cos\omega t$, của $-3\sin\omega t$ và của $\cos(\omega t + \pi/4)$.
2. Viết $\cos\omega t - \sin\omega t$ thành một hàm côsin.
3. Một vị trí là $x = \operatorname{Re}(\tilde{x}e^{i\omega t})$ với $\tilde{x} = \qty{2.0}{cm}$ và $\omega = \qty{10}{rad/s}$. Tìm biên độ phức của vận tốc, và tốc độ lớn nhất.
:::

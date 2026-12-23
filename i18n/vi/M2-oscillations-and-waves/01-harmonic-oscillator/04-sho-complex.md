---
title: Biên độ phức
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/04-sho-complex.md
source_hash: "724f07df"
translator: agent:m1ch10
reviewed_by: ""
---

Tính toán với hàm côsin khá bất tiện. Lấy đạo hàm thì côsin thành sin, còn cộng hai hàm côsin lệch pha thì phải biến đổi lượng giác mất nhiều dòng. Đường tròn tham chiếu chỉ ra một cách dễ hơn, vì nó biến một dao động thành một điểm chạy trên đường tròn. Số phức biến hình ảnh này thành đại số. Vì vậy trong tập sách này, ta viết mỗi dao động, và sau này mỗi sóng, là phần thực của một số phức quay. Lấy đạo hàm của một số như vậy là làm một phép nhân, nên phương trình vi phân trở thành phương trình đại số. Chương 3 cho thấy cách này đỡ tốn công đến mức nào. Mục này xây dựng phương pháp trên dao động tử đơn giản, nơi bạn có thể kiểm tra từng bước với các kết quả của @sec:sho-solution.

## Những mũi tên quay

Một [số phức]{.idx} $z = a + ib$, với $i^2 = -1$, là một điểm của mặt phẳng, hay một mũi tên từ gốc tọa độ đến điểm đó (math3:S23). Độ lớn của nó là $|z| = \sqrt{a^2 + b^2}$. [Công thức Euler]{.idx key="công thức Euler"}
$$ e^{i\theta} = \cos\theta + i\sin\theta $$
cho mũi tên có độ lớn 1 hợp với trục thực một góc $\theta$. Mỗi số phức có thể được viết là $z = |z|e^{i\theta}$. Ở dạng này phép nhân rất dễ: nhân với $e^{i\alpha}$ là quay mũi tên một góc $\alpha$. Đặc biệt, $i = e^{i\pi/2}$, nên nhân với $i$ là quay một phần tư vòng, ngược chiều kim đồng hồ.

Bây giờ hãy cho góc tăng theo thời gian: $e^{i\omega_0 t}$ là một mũi tên có độ lớn 1 quay ngược chiều kim đồng hồ với tốc độ góc $\omega_0$. Phần thực của nó là $\cos\omega_0 t$. Đây lại là đường tròn tham chiếu, với trục thực là trục $x$.

## Biên độ phức

Với chuyển động $x = A\cos(\omega_0 t - \varphi)$ của @eq:sho-solution, hãy định nghĩa **biên độ phức**
$$ \tilde{x} = A e^{-i\varphi} . $$
Khi đó $\tilde{x}e^{i\omega_0 t} = Ae^{i(\omega_0 t - \varphi)}$, có phần thực là $A\cos(\omega_0 t - \varphi)$. Vậy
$$ x(t) = \operatorname{Re}\left(\tilde{x}\,e^{i\omega_0 t}\right) . $$ {#eq:sho-complex}
Một số phức chứa hai số thực: độ lớn của nó là biên độ, $|\tilde{x}| = A$, và góc của nó là số đối của pha ban đầu. Phần thực và phần ảo của $\tilde{x}$ là các số $C$ và $S$ của @eq:sho-cs: $\tilde{x} = A\cos\varphi - iA\sin\varphi = C - iS$. @fig:sho-complex-arrow cho thấy mũi tên $\tilde{x}e^{i\omega_0 t}$ tại một thời điểm, và bóng của nó trên trục thực. Tập sách này dùng cùng quy ước với các mạch điện của Chương 11 của E1: đại lượng vật lí là phần thực, và thời gian đi vào dưới dạng $e^{i\omega t}$.

::: figure fig:sho-complex-arrow {fig=m2-01-complex-arrow width=0.75}
Mũi tên $\tilde{x}e^{i\omega_0 t}$ trong mặt phẳng phức. Tại $t = 0$ nó là $\tilde{x}$, nằm dưới trục thực một góc $-\varphi$ (nét đứt). Theo thời gian nó quay ngược chiều kim đồng hồ với $\omega_0$. Phần thực của nó, bóng trên trục thực, là vị trí $x(t)$.
:::

## Đạo hàm trở thành phép nhân

Muốn lấy đạo hàm của một hàm phức theo thời gian, ta lấy đạo hàm từng phần: nếu $z(t) = a(t) + ib(t)$ thì $\dot{z} = \dot{a} + i\dot{b}$. Vậy [phần thực]{.idx key="số phức!phần thực"} của đạo hàm là đạo hàm của phần thực.

::: derivation der:sho-complex-derivative (Đạo hàm của một mũi tên quay)
Cho $z(t) = \tilde{x}e^{i\omega_0 t}$, với $\tilde{x} = Ae^{-i\varphi}$, sao cho $z = A\cos(\omega_0 t - \varphi) + iA\sin(\omega_0 t - \varphi)$. Lấy đạo hàm từng phần:
$$ \dot{z} = -A\omega_0\sin(\omega_0 t - \varphi) + iA\omega_0\cos(\omega_0 t - \varphi) = i\omega_0\left[A\cos(\omega_0 t - \varphi) + iA\sin(\omega_0 t - \varphi)\right] = i\omega_0 z . $$
Bước ở giữa dùng $i \cdot i = -1$. Phần thực của $\dot{z}$ là $-A\omega_0\sin(\omega_0 t - \varphi)$, chính là $\dot{x}$ theo @eq:sho-velocity. Vậy
$$ \dot{x} = \operatorname{Re}\left(i\omega_0\tilde{x}\,e^{i\omega_0 t}\right) , \qquad \ddot{x} = \operatorname{Re}\left(-\omega_0^2\tilde{x}\,e^{i\omega_0 t}\right) . $$
:::

Mỗi lần lấy đạo hàm theo thời gian là nhân biên độ phức với $i\omega_0$. Trong mặt phẳng, nhân với $i\omega_0$ kéo dài mũi tên $\omega_0$ lần và quay nó một phần tư vòng. Vậy mũi tên vận tốc đi trước mũi tên vị trí một phần tư vòng, và mũi tên gia tốc đi trước nửa vòng, hướng theo chiều ngược lại (@fig:sho-complex-derivs). Đây là sự lệch pha vuông góc của @fig:sho-xva, trong một hình.

::: figure fig:sho-complex-derivs {fig=m2-01-complex-derivs width=0.75}
Biên độ phức của vị trí, vận tốc và gia tốc, vẽ với $\omega_0 = 1{,}5$ trên một đơn vị thời gian. Mỗi đạo hàm kéo dài mũi tên $\omega_0$ lần và quay nó một phần tư vòng ngược chiều kim đồng hồ. Cả ba mũi tên cùng quay với $\omega_0$, và các bóng trên trục thực là $x$, $\dot{x}$ và $\ddot{x}$.
:::

Bây giờ hãy thay nghiệm thử $x = \operatorname{Re}(\tilde{x}e^{i\omega t})$ với $\omega$ chưa biết vào $\ddot{x} = -\omega_0^2 x$. Hai vế là phần thực của $-\omega^2\tilde{x}e^{i\omega t}$ và của $-\omega_0^2\tilde{x}e^{i\omega t}$. Chúng bằng nhau tại mọi thời điểm khi $\omega^2 = \omega_0^2$, với mọi $\tilde{x}$. Phương trình vi phân đã trở thành một dòng đại số. Khi có sự tắt dần (Chương 2) và lực cưỡng bức (Chương 3), bước này vẫn cho kết quả trong vài dòng, còn với dạng thực ta phải viết cả một trang.

Có một chỗ cần cẩn thận. Phần thực của một tổng là tổng các phần thực, và phần thực của tích với một số thực là tích đó. Nhưng phần thực của tích hai số phức không phải là tích các phần thực. Năng lượng chứa $x^2$, và $x^2$ không phải là $\operatorname{Re}\left((\tilde{x}e^{i\omega_0 t})^2\right)$. Với các tích, hãy lấy phần thực trước, rồi mới nhân. Với giá trị trung bình của một bình phương, @der:sho-means cho một quy tắc ngắn: $\langle x^2 \rangle = \tfrac12 A^2 = \tfrac12|\tilde{x}|^2$.

## Cộng các dao động cùng tần số

Hai dao động có cùng tần số góc cộng lại thành một dao động có tần số đó. Các biên độ phức cho thấy ngay điều này:
$$ x_1 + x_2 = \operatorname{Re}\left(\tilde{x}_1 e^{i\omega t}\right) + \operatorname{Re}\left(\tilde{x}_2 e^{i\omega t}\right) = \operatorname{Re}\left((\tilde{x}_1 + \tilde{x}_2)\,e^{i\omega t}\right) . $$ {#eq:sho-sum}
Biên độ phức của tổng là tổng các biên độ phức, một phép cộng các mũi tên, như với các vectơ. Hai mũi tên quay cùng nhau, nên mũi tên tổng giữ nguyên độ lớn và quay cùng chúng.

::: example ex:sho-sum (Một hàm côsin từ hai hàm)
Viết $x(t) = 3\cos\omega t + 4\sin\omega t$, tính bằng xentimét, dưới dạng một hàm côsin $A\cos(\omega t - \varphi)$.

*Lời giải.* Số hạng thứ nhất có $\tilde{x}_1 = 3$. Số hạng thứ hai là $4\cos(\omega t - \pi/2)$, nên $\tilde{x}_2 = 4e^{-i\pi/2} = -4i$. Theo @eq:sho-sum, $\tilde{x} = 3 - 4i$. Độ lớn của nó là $A = \sqrt{3^2 + 4^2} = 5$, và góc của nó là $-\varphi$ với $\cos\varphi = 3/5$ và $\sin\varphi = 4/5$, nên $\varphi = \qty{0.927}{rad}$, hay $53{,}1^\circ$. Vậy $x(t) = (\qty{5}{cm})\cos(\omega t - 0{,}927)$. @fig:sho-complex-sum vẽ các mũi tên.

*Kiểm tra.* Tại $t = 0$ tổng bằng $3$, và $5\cos(0{,}927) = 5 \times 0{,}600 = 3{,}00$. @eq:sho-cs với $C = 3$ và $S = 4$ cho cùng các số đó.
:::

::: figure fig:sho-complex-sum {fig=m2-01-complex-sum width=1 interactive=sho-complex-sum}
(a) Các biên độ phức $\tilde{x}_1 = 3$ và $\tilde{x}_2 = -4i$, và tổng của chúng, vẽ nối đuôi nhau. (b) Hai dao động và tổng của chúng theo pha $\omega t$. Tổng đi qua không ở những chỗ mà không thành phần nào đi qua không. Trên trang web, bạn đặt độ dài và góc của mỗi mũi tên và pha $\omega t$ bằng các thanh trượt; các mũi tên quay cùng nhau, và mũi tên tổng cùng bóng của nó đi theo.
:::

Các dao động có tần số khác nhau không cộng lại thành một dao động. Các mũi tên của chúng quay với tốc độ khác nhau, nên mũi tên tổng thay đổi độ lớn khi góc giữa chúng thay đổi. Trong Chương 4, ta nghe thấy điều này: đó là phách.

::: check chk:sho-complex
1. Tìm biên độ phức của $x = 2\cos(\omega t + \pi/4)$. Pha ban đầu của nó là bao nhiêu?
2. Một dao động tử có $\tilde{x} = \qty{0.030}{m}$ và $\omega_0 = \qty{10}{rad/s}$. Tìm biên độ phức của vận tốc và của gia tốc của nó.
3. Cộng $2\cos\omega t$ và $2\cos(\omega t - 2\pi/3)$ bằng cách vẽ các mũi tên của chúng.
:::

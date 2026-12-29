---
title: Con quay đối xứng nặng
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/02-gyr-lagrangian.md
source_hash: "0823a2f0"
translator: agent:m1ch12
reviewed_by: ""
---

Con quay tự do giữ nguyên mômen động lượng, và Chương 7 đã giải nó bằng các phương trình Euler. Con quay trên bàn còn chịu trọng lượng của nó. Trọng lượng kéo khối tâm và gây ra một mômen lực quanh mũi. Các phương trình Euler có thêm mômen lực ấy rất khó giải trong các trục gắn với vật. Hàm Lagrange viết theo các góc Euler làm tốt hơn, vì hai trong ba góc biến mất khỏi nó.

## Các năng lượng

**Con quay đối xứng nặng** là vật có hai mômen quán tính chính bằng nhau, một điểm cố định trên trục đối xứng, và chịu tác dụng của trọng lực. Đặt điểm cố định tại mũi $O$ và khối tâm $C$ trên trục, cách mũi $l$ (@fig:gyr-heavy). Mũi không chuyển động, nên động năng là động năng của phép quay quanh $O$, với các mômen chính quanh $O$ (@sec:rgd-principal-axes). Gọi chúng là $I_1 = I_2$ theo phương vuông góc với trục và $I_3$ dọc theo trục. Mômen theo phương vuông góc với trục lớn hơn mômen quanh $C$ một lượng $ml^2$ (@eq:rgd-parallel).

::: figure fig:gyr-heavy {fig=m3-08-top width=0.7}
Con quay đối xứng nặng. Mũi $O$ cố định, và khối tâm $C$ nằm trên trục $\mathbf{e}_3$, cách mũi $l$. Trục nghiêng khỏi phương thẳng đứng một góc $\theta$, đánh dấu ở đầu trên của trục con quay. Trọng lượng $mg$ đặt tại $C$. Mômen lực $\boldsymbol\tau$ của nó quanh $O$ nằm dọc theo đường nút $n$, vuông góc với cả $z$ và $\mathbf{e}_3$.
:::

Với $I_1 = I_2$, @eq:gyr-omega-across và dòng thứ ba của @eq:gyr-omega cho

$$ K = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 . $$ {#eq:gyr-kinetic}

Khối tâm ở độ cao $l\cos\theta$ trên mũi, nên $U = mgl\cos\theta$. Hàm Lagrange $\mathcal{L} = K - U$ là

$$ \mathcal{L} = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 - mgl\cos\theta . $$ {#eq:gyr-lagrangian}

Góc $\psi$ không xuất hiện ở đâu trong đó, vì hai mômen theo phương vuông góc với trục bằng nhau. Nếu $I_1 \ne I_2$, tổng $I_1\omega_1^2 + I_2\omega_2^2$ sẽ đưa $\psi$ vào qua @eq:gyr-omega.

## Hai động lượng bảo toàn

Cả $\phi$ lẫn $\psi$ đều không có mặt trong @eq:gyr-lagrangian, nên cả hai là tọa độ cyclic và cả hai động lượng giữ nguyên (@eq:noe-cyclic):

$$ p_\psi = \frac{\partial\mathcal{L}}{\partial\dot\psi} = I_3\left(\dot\psi + \dot\phi\cos\theta\right) = I_3\omega_3 , \qquad p_\phi = \frac{\partial\mathcal{L}}{\partial\dot\phi} = I_1\dot\phi\sin^2\theta + I_3\omega_3\cos\theta . $$ {#eq:gyr-momenta}

Vậy tốc độ tự quay $\omega_3$ giữ nguyên, dù trục làm gì đi nữa. Mỗi động lượng là một phần của mômen động lượng: trong các trục gắn với vật $\mathbf{L} = (I_1\omega_1, I_1\omega_2, I_3\omega_3)$, nên $p_\psi = \mathbf{L}\cdot\mathbf{e}_3$. Với $\hat{\mathbf{z}}$ trong các trục gắn với vật lấy từ @sec:gyr-euler-angles, tổng $\mathbf{L}\cdot\hat{\mathbf{z}}$ bằng $I_1\sin\theta\,(\omega_1\sin\psi + \omega_2\cos\psi) + I_3\omega_3\cos\theta$. Theo @eq:gyr-omega, biểu thức trong ngoặc bằng $\dot\phi\sin\theta$, nên $p_\phi = L_z$.

Vì sao hai phần này giữ nguyên? Mômen lực của trọng lượng quanh mũi là

$$ \boldsymbol\tau = l\,\mathbf{e}_3\times(-mg\,\hat{\mathbf{z}}) = mgl\sin\theta\ \mathbf{n} , $$ {#eq:gyr-torque}

theo @eq:gyr-axis. Nó nằm dọc theo đường nút, nằm ngang và vuông góc với trục. Nó không có phần dọc theo $z$, nên $L_z$ giữ nguyên, và cũng không có phần dọc theo $\mathbf{e}_3$. Trục cũng chuyển động, nhưng với con quay đối xứng $\mathbf{L}\cdot\dot{\mathbf{e}}_3 = 0$, nên $\mathbf{L}\cdot\mathbf{e}_3$ cũng giữ nguyên. Mômen lực đẩy $\mathbf{L}$ sang ngang dọc theo $n$, vòng quanh phương thẳng đứng, và không bao giờ đẩy xuống. Đây là nửa đầu của câu trả lời cho câu hỏi của chương.

## Năng lượng

Hàm Lagrange không chứa thời gian, nên hàm năng lượng của @eq:noe-energy-function không đổi. Ở đây $K$ là bậc hai theo các tốc độ, nên hàm năng lượng là $K + U$:

$$ E = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \frac{p_\psi^2}{2I_3} + mgl\cos\theta . $$ {#eq:gyr-energy}

Số hạng ở giữa là năng lượng của sự tự quay, và riêng nó cũng không đổi. Giờ ba hằng số $p_\psi$, $p_\phi$ và $E$ ràng buộc một hệ có ba bậc tự do. Mục sau dùng chúng để đưa chuyển động về một tọa độ.

## Phương trình của độ nghiêng

Phương trình Lagrange cho $\theta$ (@eq:lag-euler-lagrange) có $\partial\mathcal{L}/\partial\dot\theta = I_1\dot\theta$, còn $\partial\mathcal{L}/\partial\theta$ có ba số hạng. Dùng $p_\psi = I_3\omega_3$ trong một số hạng:

$$ I_1\ddot\theta = I_1\dot\phi^2\sin\theta\cos\theta - I_3\omega_3\,\dot\phi\sin\theta + mgl\sin\theta . $$ {#eq:gyr-theta}

Số hạng cuối là trọng lượng, nó làm trục nghiêng thêm. Số hạng đầu là sự lượn của trục quanh phương thẳng đứng, nó hất trục ra ngoài. Số hạng giữa chứa sự tự quay: khi $\omega_3\dot\phi > 0$ nó nâng trục lên, và với tốc độ tự quay lớn thì một $\dot\phi$ nhỏ cũng đỡ được trọng lượng. Với hai động lượng, tốc độ của hai góc kia suy ra từ $\theta$:

$$ \dot\phi = \frac{p_\phi - p_\psi\cos\theta}{I_1\sin^2\theta} , \qquad \dot\psi = \frac{p_\psi}{I_3} - \dot\phi\cos\theta . $$ {#eq:gyr-phidot}

::: example ex:gyr-model-top (Con quay mẫu)
*Bài toán.* Con quay của chương này là một đĩa đồng chất \qty{50}{g}, bán kính \qty{3.0}{cm}, gắn trên trục nhẹ, tâm đĩa cách mũi \qty{3.0}{cm}. Tìm $I_3$, $I_1$ quanh mũi, và $mgl$. Ở 100 vòng mỗi giây, tìm $p_\psi$, và so sánh năng lượng tự quay với $mgl$.

*Ước lượng.* Năng lượng tự quay là $\tfrac12 I_3\omega_3^2$ với $I_3$ cỡ $mR^2/2$, nên nó vào khoảng $\tfrac14 mR^2\omega_3^2$, vài jun khi $R\omega_3 \approx \qty{19}{m/s}$. Trọng lượng chỉ giải phóng được nhiều nhất $mgl$, năng lượng của một lần hạ \qty{3}{cm}, cỡ một phần trăm jun.

*Lời giải.* Quanh trục $I_3 = \tfrac12 mR^2 = \qty{2.250e-5}{kg m^2}$. Theo phương vuông góc, đĩa có $\tfrac14 mR^2$ quanh tâm của nó, và @eq:rgd-parallel thêm $ml^2$:
$$ I_1 = \tfrac14 mR^2 + ml^2 = (1.125 + 4.500)\times10^{-5}\ \unit{kg m^2} = \qty{5.625e-5}{kg m^2} . $$
Trọng lượng cho $mgl = 0{,}050 \times 9{,}807 \times 0{,}030\ \unit{J} = \qty{0.01471}{J}$. Với $\omega_3 = 2\pi \times \qty{100}{s^-1} = \qty{628.3}{rad/s}$,
$$ p_\psi = I_3\omega_3 = \qty{0.01414}{kg m^2/s} , \qquad \frac{p_\psi^2}{2I_3} = \qty{4.441}{J} = 302\,mgl . $$
Sự tự quay giữ năng lượng gấp ba trăm lần năng lượng mà trọng lượng có thể giải phóng khi lật con quay từ thẳng đứng xuống nằm ngang.

*Kiểm tra.* Ở đây $I_1 = 2{,}5\,I_3$, nên quanh mũi con quay hành xử như một vật dài, dù đĩa thì dẹt. Đơn vị khớp nhau: $I_3\omega_3$ tính bằng $\unit{kg m^2/s}$, còn $I_3\omega_3^2$ tính bằng jun.
:::

::: check chk:gyr-lagrangian
1. Một con quay có ba mômen khác nhau và mũi cố định. Động lượng nào trong $p_\phi$ và $p_\psi$ vẫn không đổi?
2. Con quay mẫu được giữ ở $30^\circ$, không tự quay, rồi thả ra. $p_\phi$ và $p_\psi$ bằng bao nhiêu, và con quay làm gì?
3. Trong @eq:gyr-theta, số hạng nào đổi dấu khi con quay tự quay theo chiều ngược lại?
:::

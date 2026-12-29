---
title: Góc Euler
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/01-gyr-euler-angles.md
source_hash: "52b0a4e0"
translator: agent:m1ch12
reviewed_by: ""
---

Cần bao nhiêu con số để xác định con quay bị xoay ra sao? Mũi của nó đứng yên tại một điểm, nên nó có ba bậc tự do (@sec:cns-degrees-of-freedom). Ma trận quay có chín phần tử, nhưng chúng thỏa sáu điều kiện, nên còn lại ba con số. Với con quay, ba con số tự nhiên là độ nghiêng của trục, phép quay của trục quanh phương thẳng đứng, và phép quay quanh chính trục của nó. Mục này dựng ba góc ấy, viết vận tốc góc theo chúng, và tìm chỗ duy nhất mà chúng hỏng.

## Ba phép quay

Bắt đầu với các trục gắn với vật nằm dọc theo các trục $x$, $y$ và $z$ của phòng, rồi quay vật ba lần (@fig:gyr-turns). Trước hết quay nó một góc $\phi$ quanh $z$: trục $x$ đi tới một đường mới $n$ trên sàn, và $y$ đi tới $y'$. Tiếp theo quay nó một góc $\theta$ quanh $n$. Phép quay này lật trục $z$ nghiêng sang $\mathbf{e}_3$ và đưa $y'$ tới $y''$. Cuối cùng quay nó một góc $\psi$ quanh $\mathbf{e}_3$, sao cho $n$ đi tới $\mathbf{e}_1$ và $y''$ tới $\mathbf{e}_2$. Đường $n$ nằm trên sàn và trong mặt phẳng của $\mathbf{e}_1$ và $\mathbf{e}_2$, và nó được gọi là đường nút. Ba góc $\phi$, $\theta$ và $\psi$ là các **góc Euler** của vật.

::: figure fig:gyr-turns {fig=m3-08-turns width=1}
Ba phép quay của các góc Euler. Các trục màu xám là vật trước mỗi phép quay, các trục màu đen là vật sau phép quay. (a) Phép quay góc $\phi$ quanh $z$ đưa $x$ tới đường nút $n$. (b) Phép quay góc $\theta$ quanh $n$ lật $z$ nghiêng sang $\mathbf{e}_3$. (c) Phép quay góc $\psi$ quanh $\mathbf{e}_3$ đưa $n$ tới $\mathbf{e}_1$.
:::

Mỗi phép quay sau phép đầu tiên đều quanh một trục mà các phép quay trước đã dời đi. Phép quay quanh một trục đã dời là phép quay cũ nhìn trong hệ trục đã dời, $\mathsf{A}\,\mathsf{R}_x(\theta)\,\mathsf{A}^\mathsf{T}$ với $\mathsf{A} = \mathsf{R}_z(\phi)$. Nhân nó vào $\mathsf{A}$ thì thừa số $\mathsf{A}^\mathsf{T}\mathsf{A}$ biến mất, nên các ma trận đứng theo đúng thứ tự của các phép quay (math3:A2),

$$ \mathsf{R} = \mathsf{R}_z(\phi)\,\mathsf{R}_x(\theta)\,\mathsf{R}_z(\psi) . $$ {#eq:gyr-euler-matrix}

Ở đây $\mathsf{R}_z(\alpha)$ quay một góc $\alpha$ ngược chiều kim đồng hồ quanh $z$, nhìn từ đầu mút của trục, và $\mathsf{R}_x$ làm điều tương tự quanh $x$. Các cột của $\mathsf{R}$ là các trục gắn với vật viết theo thành phần trong phòng, và cột thứ ba là trục của con quay,

$$ \mathbf{e}_3 = (\sin\theta\sin\phi,\ -\sin\theta\cos\phi,\ \cos\theta) , \qquad \mathbf{n} = (\cos\phi,\ \sin\phi,\ 0) . $$ {#eq:gyr-axis}

Góc $\theta$ chạy từ $0$ đến $\pi$, còn $\phi$ và $\psi$ chạy vòng từ $0$ đến $2\pi$. Các sách chọn trục thứ hai khác nhau. Goldstein dùng $z$, $x$, $z$ như ở đây [@goldstein2002classical], cơ học lượng tử thường dùng $z$, $y$, $z$, còn phi công dùng ba trục khác nhau: hướng, chúc ngóc và nghiêng cánh. Vật lí thì như nhau trong mọi cách chọn.

## Các góc của con quay

Mỗi góc có nghĩa gì với con quay trên bàn? Đặt mũi ở gốc tọa độ, $z$ hướng thẳng lên và $\mathbf{e}_3$ dọc theo trục con quay (@fig:gyr-angles). Khi đó $\theta$ là độ nghiêng của trục so với phương thẳng đứng. Đường nút là đường nằm ngang đi qua mũi và vuông góc với trục, và $\phi$ cho hướng của nó. Trục nghiêng về hướng $\phi - 90^\circ$, như @eq:gyr-axis cho thấy. Góc $\psi$ là phép quay của con quay quanh chính trục của nó, đo từ $n$ tới một vạch dấu $\mathbf{e}_1$ trên đĩa.

::: figure fig:gyr-angles {fig=m3-08-angles width=1}
Các góc Euler trên con quay có mũi tại $O$. (a) Trục $\mathbf{e}_3$ nghiêng khỏi $z$ một góc $\theta$. Đường nút $n$ nằm trên sàn, hợp với $x$ góc $\phi$. Vạch dấu $\mathbf{e}_1$ trên đĩa hợp với hướng của $n$ góc $\psi$. (b) Ba tốc độ cộng nối đuôi nhau thành vận tốc góc $\boldsymbol\omega$.
:::

Ba loại chuyển động của M1 giờ đã có tên. Thay đổi của $\phi$ mang trục đi vòng quanh phương thẳng đứng, đó là tuế sai. Thay đổi của $\theta$ là sự gật của trục, tức chương động, còn thay đổi của $\psi$ là sự tự quay.

## Vận tốc góc

Tốc độ thay đổi của mỗi góc là một phép quay quanh trục riêng của nó: $\dot\phi$ quay vật quanh $z$, $\dot\theta$ quanh $n$, và $\dot\psi$ quanh $\mathbf{e}_3$. Các vận tốc góc cộng được (@sec:rgd-angular-velocity), nên

$$ \boldsymbol\omega = \dot\phi\,\hat{\mathbf{z}} + \dot\theta\,\mathbf{n} + \dot\psi\,\mathbf{e}_3 . $$ {#eq:gyr-omega-sum}

Ba trục này không vuông góc với nhau, vì $z$ và $\mathbf{e}_3$ hợp với nhau góc $\theta$. Để tính động năng, ta cần $\boldsymbol\omega$ trong các trục gắn với vật, nơi các mômen quán tính không đổi. Các thành phần của $\hat{\mathbf{z}}$ trong vật là hàng thứ ba của $\mathsf{R}$, $(\sin\theta\sin\psi, \sin\theta\cos\psi, \cos\theta)$. Đường nút là $\mathbf{n} = \cos\psi\,\mathbf{e}_1 - \sin\psi\,\mathbf{e}_2$, vì phép quay cuối cùng đưa nó tới $\mathbf{e}_1$. Thay cả hai vào @eq:gyr-omega-sum:

$$ \begin{aligned} \omega_1 &= \dot\phi\sin\theta\sin\psi + \dot\theta\cos\psi , \\ \omega_2 &= \dot\phi\sin\theta\cos\psi - \dot\theta\sin\psi , \\ \omega_3 &= \dot\phi\cos\theta + \dot\psi . \end{aligned} $$ {#eq:gyr-omega}

Với con quay đối xứng, chỉ hai tổng là quan trọng. Phần vuông góc với trục có

$$ \omega_1^2 + \omega_2^2 = \dot\theta^2 + \dot\phi^2\sin^2\theta , $$ {#eq:gyr-omega-across}

không còn $\psi$ trong đó, và hai số hạng của nó là sự gật và sự lượn của trục quanh phương thẳng đứng. Phần dọc theo trục, $\omega_3$, là sự tự quay cộng với phần của tuế sai chiếu lên trục.

::: example ex:gyr-omega (Vận tốc góc của con quay đang tuế sai)
*Bài toán.* Con quay của chương này tự quay với $\omega_3 = \qty{628.3}{rad/s}$, tức 100 vòng mỗi giây. Trục của nó giữ ở $30^\circ$ và đi vòng quanh phương thẳng đứng với $\dot\phi = \qty{1.044}{rad/s}$. Tìm $\dot\psi$, độ lớn của $\boldsymbol\omega$, và góc giữa $\boldsymbol\omega$ với trục.

*Ước lượng.* Tuế sai chậm hơn sự tự quay sáu trăm lần, nên $\dot\psi$ phải gần bằng $\omega_3$ và $\boldsymbol\omega$ phải gần trục.

*Lời giải.* Với $\dot\theta = 0$, @eq:gyr-omega cho $\dot\psi = \omega_3 - \dot\phi\cos\theta = 628{,}32 - 0{,}90 = \qty{627.41}{rad/s}$. Phần vuông góc với trục là $\dot\phi\sin\theta = \qty{0.522}{rad/s}$, theo @eq:gyr-omega-across. Vậy
$$ \lvert\boldsymbol\omega\rvert = \sqrt{628.32^2 + 0.522^2}\ \unit{rad/s} = \qty{628.32}{rad/s} , \qquad \tan\theta_\omega = \frac{0.522}{628.32} , \quad \theta_\omega = 0.0476^\circ . $$
Vận tốc góc nằm dọc trục con quay, lệch chưa tới một phần hai mươi độ.

*Kiểm tra.* Hãy dùng các trục của phòng, với trục con quay nghiêng về phía $y$. @eq:gyr-omega-sum cho phần thẳng đứng $\dot\phi + \dot\psi\cos\theta = 1{,}04 + 543{,}36 = \qty{544.40}{rad/s}$ và phần nằm ngang $\dot\psi\sin\theta = \qty{313.71}{rad/s}$. Bình phương của chúng cộng lại bằng $628{,}32^2$, như trên.
:::

## Khóa gimbal

Có phải mọi vận tốc góc đều tạo được từ ba tốc độ này không? @eq:gyr-omega là một ánh xạ tuyến tính từ $(\dot\phi, \dot\theta, \dot\psi)$ tới $(\omega_1, \omega_2, \omega_3)$. Ma trận của nó có định thức

$$ \det\begin{pmatrix} \sin\theta\sin\psi & \cos\psi & 0 \\ \sin\theta\cos\psi & -\sin\psi & 0 \\ \cos\theta & 0 & 1 \end{pmatrix} = -\sin\theta . $$ {#eq:gyr-gimbal-det}

Định thức bằng không tại $\theta = 0$ và $\theta = \pi$, nơi $\mathbf{e}_3$ nằm dọc theo $z$ và phép quay đầu với phép quay cuối cùng quanh một đường thẳng. Ở đó chỉ $\phi + \psi$ có nghĩa, và mất một góc. Tại $\theta = 0$, @eq:gyr-omega cho $\omega_1 = \dot\theta\cos\psi$ và $\omega_2 = -\dot\theta\sin\psi$. Vậy vật quay được quanh $n$ nhưng không quay được quanh đường nằm ngang vuông góc với $n$. Muốn quay theo cách ấy, $\phi$ phải nhảy tức thì tới một giá trị mới.

Con quay hồi chuyển lắp trên giá các-đăng làm cho các góc này thành vật thật (@fig:gyr-gimbal). Vòng ngoài quay quanh $z$ một góc $\phi$, và vòng trong quay trong vòng ngoài quanh $n$ một góc $\theta$. Rôto tự quay trong vòng trong quanh $\mathbf{e}_3$ một góc $\psi$. Khi trục rôto thẳng hàng với trục của vòng ngoài, hai vòng nằm trong một mặt phẳng. Lúc đó giá đã mất một hướng mà nó có thể quay tự do. Hiện tượng này gọi là khóa gimbal, và các bệ dẫn đường dựng trên ba vòng các-đăng phải tránh xa nó. Các hệ thống hiện đại lưu phép quay dưới dạng một ma trận hoặc bốn con số gọi là quaternion, những cách này không bao giờ bị khóa.

::: figure fig:gyr-gimbal {fig=m3-08-gimbal width=1}
Rôto trên giá các-đăng. Vòng ngoài quay quanh $z$, vòng trong quanh $n$, và rôto quanh $\mathbf{e}_3$. (a) Tại $\theta = 50^\circ$ ba trục chỉ ba hướng. (b) Tại $\theta = 0$ trục rôto nằm dọc theo $z$ và hai vòng chung một mặt phẳng. Không vòng nào quay được quanh đường nằm ngang vuông góc với $n$.
:::

Với con quay, chỗ khóa nằm ở vị trí thẳng đứng, khi con quay ngủ. Chuyển động ở đó không có gì sai, chỉ các tọa độ hỏng, như tọa độ cực hỏng ở gốc. Vì lí do này, các phương trình theo $\theta$ cần được dùng cẩn thận gần $\theta = 0$.

::: check chk:gyr-euler-angles
1. Một vật được quay $90^\circ$ quanh trục $x$ của phòng. Cho biết các góc Euler của nó.
2. Một con quay ngủ thẳng đứng và tự quay với tốc độ $\Omega$ quanh $z$. Những tốc độ $\dot\phi$ và $\dot\psi$ nào mô tả nó?
3. Một con quay gật trong khi $\phi$ và $\psi$ giữ cố định. $\omega_1^2 + \omega_2^2$ bằng bao nhiêu, và $\omega_3$ bằng bao nhiêu?
:::

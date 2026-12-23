---
title: Hai vật liên kết
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/02-eig-two-masses.md
source_hash: "5603aa51"
translator: agent
reviewed_by: ""
---

Hai xe trên một đường ray được nối với nhau bằng lò xo. Kéo một xe lệch đi rồi thả, và chẳng mấy chốc cả hai xe cùng chạy, không theo nhịp nào mà bạn gõ tay theo được. Thế nhưng có hai cách thả đặc biệt cho một dao động gọn gàng, cứ thế lặp lại mãi. Tập M2, Chương 4 đã tìm ra chúng cho hai vật. Ở đây ta viết các lực thành một ma trận, và hai cách thả đặc biệt đó chính là các vectơ riêng của ma trận này.

## Hai xe và ba lò xo

Hai xe có khối lượng $m$ lăn trên một đường ray thẳng giữa hai bức tường, như trong @fig:eig-carts. Một lò xo có hằng số $k$ nối mỗi xe với bức tường của nó, và một lò xo thứ ba, cũng có hằng số $k$, nối hai xe với nhau. Gọi $x_1$ và $x_2$ là độ dịch chuyển của các xe khỏi vị trí cân bằng, dương về bên phải. Lò xo trái kéo xe 1 bằng lực $-kx_1$. Lò xo giữa bị giãn một đoạn $x_2 - x_1$, và nó kéo xe 1 sang phải và xe 2 sang trái bằng lực $k(x_2 - x_1)$. Vậy
$$ m\ddot{x}_1 = -2kx_1 + kx_2 , \qquad m\ddot{x}_2 = kx_1 - 2kx_2 . $$
Ở dạng của @eq:cpl-matrix, đây là $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ với
$$ \mathsf{M} = \begin{pmatrix} m & 0 \\ 0 & m \end{pmatrix} , \qquad \mathsf{K} = \begin{pmatrix} 2k & -k \\ -k & 2k \end{pmatrix} . $$ {#eq:eig-carts}
Bạn cũng có thể viết ngay $\mathsf{K}$ khi nhìn các lò xo. Phần tử $K_{ij}$ là lực tác dụng lên xe $i$, lấy với dấu trừ, khi xe $j$ dịch chuyển một đơn vị độ dài và xe kia được giữ yên. Quy tắc này dùng được cho mọi hệ lò xo. Ma trận này đối xứng, $K_{12} = K_{21}$, vì lò xo giữa kéo hai xe bằng hai lực có độ lớn bằng nhau, theo định luật 3 Newton.

::: figure fig:eig-carts {fig=f3-11-carts width=1}
Hai xe khối lượng $m$ giữa hai bức tường, nối bằng ba lò xo có hằng số $k$. Các độ dịch chuyển $x_1$ và $x_2$ được đo từ vị trí cân bằng, dương về bên phải. Lò xo giữa (màu nhấn) liên kết hai xe: nó bị giãn một đoạn $x_2 - x_1$.
:::

## Các mode là các vectơ riêng

Một [[normal mode|mode chuẩn]] là một chuyển động trong đó cả hai xe dao động với cùng một tần số góc $\omega$, cùng pha hoặc ngược pha. Thử $\mathbf{x}(t) = \mathbf{a}\cos(\omega t)$. Khi đó $\ddot{\mathbf{x}} = -\omega^2\mathbf{x}$, và $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ trở thành
$$ \mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a} . $$ {#eq:eig-generalized}
Thời gian đã biến mất, chỉ còn lại bài toán tìm một phương. Cột $\mathbf{a}$ cho biết trong mode đó mỗi phần của hệ dịch chuyển bao xa, và gọi là **dạng mode**. Với các khối lượng bằng nhau, $\mathsf{M} = m\mathsf{I}$, và phương trình là $\mathsf{K}\mathbf{a} = m\omega^2\,\mathbf{a}$. Vậy dạng mode là một vectơ riêng của $\mathsf{K}$, với trị riêng $\lambda = m\omega^2$. Với các khối lượng khác nhau, @eq:eig-generalized là một bài toán rộng hơn một chút. Điều kiện của nó là @eq:cpl-det, $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$, và @sec:eig-tower dùng điều kiện này.

::: example ex:eig-carts (Hai xe và ba lò xo)
Hai xe \qty{0.50}{kg} được nối bằng ba lò xo \qty{20}{N/m} như trong @fig:eig-carts. Tìm các tần số và dạng của hai mode.

*Ước lượng.* Nếu bỏ lò xo giữa, mỗi xe dao động với $\sqrt{k/m} = \qty{6.3}{rad/s}$. Lò xo giữa chỉ có thể làm hệ cứng thêm, nên không mode nào có tần số góc nhỏ hơn giá trị này.

*Trị riêng.* $\mathsf{K} = k\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$. Ma trận trong ngoặc có vết 4 và định thức 3. @eq:eig-char2 cho các trị riêng 1 và 3, nên $\lambda = k$ và $3k$. Khi đó $m\omega^2 = \lambda$ cho
$$ \omega_1 = \sqrt{\frac{k}{m}} = \qty{6.32}{rad/s} , \qquad \omega_2 = \sqrt{\frac{3k}{m}} = \qty{10.95}{rad/s} , $$
tức là các tần số \qty{1.01}{Hz} và \qty{1.74}{Hz}.

*Dạng mode.* Với $\lambda = k$, hàng thứ nhất của $\mathsf{K} - k\mathsf{I}$ cho $kx_1 - kx_2 = 0$, nên $\mathbf{a}_1 = (1, 1)$: hai xe chuyển động cùng nhau. Với $\lambda = 3k$, hàng đó cho $-kx_1 - kx_2 = 0$, nên $\mathbf{a}_2 = (1, -1)$: hai xe chuyển động ngược pha.

*Kiểm tra.* Trong mode thứ nhất, lò xo giữa giữ nguyên chiều dài, nên mỗi xe chỉ chịu tác dụng của lò xo nối với tường, và $\omega_1 = \sqrt{k/m}$. Trong mode thứ hai, điểm giữa của lò xo giữa đứng yên. Khi đó mỗi xe chịu tác dụng của một nửa lò xo đó, có độ cứng $2k$, và của lò xo nối tường có độ cứng $k$, nên $\omega_2 = \sqrt{3k/m}$.
:::

Ma trận trong ngoặc là ma trận tấm cao su của @eq:eig-sheet với dấu của các phần tử ngoài đường chéo bị đổi. Nó có cùng các vectơ riêng, với hai trị riêng đổi chỗ cho nhau. Mode 1 là chuyển động của cách thả A trong @fig:eig-predict, và mode 2 là cách thả B. Mỗi cách thả giữ nguyên dạng ban đầu mãi mãi, và B nhanh hơn $\sqrt{3}$ lần.

## Mọi chuyển động là tổng của các mode

Cách thả C của @fig:eig-predict không phải là một mode. Nhưng dạng ban đầu $(1, 0)$ là tổng của hai dạng mode: $(1, 0) = \tfrac{1}{2}(1, 1) + \tfrac{1}{2}(1, -1)$. Mỗi phần dao động với tần số riêng, nên
$$ x_1 = \tfrac{1}{2}\cos(\omega_1 t) + \tfrac{1}{2}\cos(\omega_2 t) , \qquad x_2 = \tfrac{1}{2}\cos(\omega_1 t) - \tfrac{1}{2}\cos(\omega_2 t) , $$ {#eq:eig-start-c}
tính bằng xentimét. Tại $t = 0$ các biểu thức này cho $(1, 0)$, và chúng là nghiệm của các phương trình vì mỗi phần đều là nghiệm. Xe phải, lúc đầu được giữ yên, bắt đầu chuyển động. @fig:eig-cart-modes cho thấy hai mode và chuyển động này. Vì $\omega_2/\omega_1 = \sqrt{3}$ là một số vô tỉ, chuyển động của C không bao giờ lặp lại chính xác.

::: figure fig:eig-cart-modes {fig=f3-11-cart-modes width=1 interactive=two-carts}
Các xe của @ex:eig-carts. (a) Hai dạng mode: trong mode 1 hai xe chuyển động cùng nhau với tần số \qty{1.01}{Hz}, trong mode 2 chúng chuyển động ngược pha với tần số \qty{1.74}{Hz}. (b) Các độ dịch chuyển $x_1$ (màu mực) và $x_2$ (màu nhấn) với cách thả C của @fig:eig-predict, theo @eq:eig-start-c, trong \qty{5}{s}. Không xe nào chuyển động với một tần số duy nhất.
:::

## Hai con lắc và phách

Treo hai con lắc giống nhau có chiều dài $L$ và khối lượng $m$ cạnh nhau, và nối hai quả nặng bằng một lò xo yếu $k_\mathrm{c}$, như trong @fig:eig-pendulums. Với các dao động nhỏ, trọng lực kéo mỗi quả nặng trở lại bằng lực $-(mg/L)\,x$, giống như một lò xo có hằng số $mg/L$. Vậy ma trận độ cứng có dạng của @eq:eig-carts với $mg/L$ thay cho các lò xo nối tường:
$$ \mathsf{K} = \begin{pmatrix} mg/L + k_\mathrm{c} & -k_\mathrm{c} \\ -k_\mathrm{c} & mg/L + k_\mathrm{c} \end{pmatrix} , \qquad \omega_1 = \sqrt{\frac{g}{L}} , \qquad \omega_2 = \sqrt{\frac{g}{L} + \frac{2k_\mathrm{c}}{m}} . $$ {#eq:eig-pendulums}
Các vectơ riêng lại là $(1, 1)$ và $(1, -1)$. Trong mode 1 lò xo giữ nguyên chiều dài, và các con lắc dao động như thể không có nó.

::: figure fig:eig-pendulums {fig=f3-11-pendulums width=0.8}
Hai con lắc chiều dài $L$ với các quả nặng khối lượng $m$, nối bằng một lò xo yếu có hằng số $k_\mathrm{c}$ (màu nhấn). Các độ dịch chuyển $x_1$ và $x_2$ của các quả nặng được đo từ vị trí cân bằng.
:::

Kéo quả nặng thứ nhất lệch sang một bên rồi thả ra, trong khi quả thứ hai đứng yên. Đây lại là cách thả C, nên @eq:eig-start-c vẫn đúng với các tần số mới. Khi $\omega_1$ và $\omega_2$ gần nhau, tổng của hai hàm côsin là một sóng chậm nhân với một sóng nhanh, như trong @eq:cpl-beats:
$$ x_1 = A\cos\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big)\cos\Big(\frac{\omega_1 + \omega_2}{2}\,t\Big) . $$
Quả nặng thứ nhất dao động yếu dần, còn quả thứ hai mạnh dần lên. Sau đó dao động lại chuyển ngược về. Đây là hiện tượng phách. Một phách trọn vẹn, tính từ lúc một quả nặng ngừng dao động đến lần kế tiếp nó ngừng, kéo dài $T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1)$, chính là chu kì của @eq:cpl-beat-period.

::: example ex:eig-beat (Phách của hai con lắc)
Hai con lắc dài \qty{0.50}{m} với các quả nặng \qty{0.20}{kg} được nối bằng một lò xo \qty{0.10}{N/m}. Tìm chu kì phách, và thời gian từ lúc thả quả nặng thứ nhất cho đến khi quả nặng thứ hai nhận toàn bộ dao động.

*Ước lượng.* "Lò xo" trọng lực của mỗi quả nặng có $mg/L = \qty{3.92}{N/m}$, nên độ liên kết chỉ bằng phần $\varepsilon = k_\mathrm{c}/(mg/L) = 0{,}026$ của nó. Với liên kết yếu, $\omega_2 \approx \omega_1(1 + \varepsilon)$, nên $\omega_2 - \omega_1 \approx \varepsilon\omega_1$. Vậy một phách kéo dài khoảng $1/\varepsilon \approx 40$ dao động, mỗi dao động khoảng \qty{1.4}{s}, tức là gần \qty{55}{s}.

*Tần số.* @eq:eig-pendulums cho $\omega_1 = \sqrt{9{,}81/0{,}50} = \qty{4.429}{rad/s}$ và $\omega_2 = \sqrt{19{,}62 + 1{,}00} = \qty{4.541}{rad/s}$.

*Phách.* $\omega_2 - \omega_1 = \qty{0.1115}{rad/s}$, nên $T_\mathrm{b} = 2\pi/0{,}1115 = \qty{56.4}{s}$. Quả nặng thứ hai nhận toàn bộ dao động sau nửa phách, tức là \qty{28}{s}.

*Kiểm tra.* Ước lượng cho khoảng \qty{55}{s}. Hai tần số chênh nhau \qty{2.5}{\%}, nên trong \qty{28}{s}, khoảng 20 dao động, hai mode lệch nhau nửa chu kì, và hai quả nặng đổi vai cho nhau.
:::

@fig:eig-beat cho thấy hai quả nặng và năng lượng của mỗi quả. Năng lượng toàn phần không đổi, nhưng nó chuyển từ quả nặng này sang quả nặng kia rồi quay lại.

::: figure fig:eig-beat {fig=f3-11-beat width=1 interactive=beat}
Các con lắc của @ex:eig-beat, với quả nặng thứ nhất được thả từ \qty{2}{cm} và quả thứ hai đứng yên. (a) Các độ dịch chuyển $x_1$ (màu mực) và $x_2$ (màu nhấn) trong \qty{60}{s}. Các đường bao chậm (nét đứt) là $\cos$ và $\sin$ của $(\omega_2 - \omega_1)t/2$. (b) Phần năng lượng ở mỗi quả nặng. Tại \qty{28}{s} quả nặng thứ hai có toàn bộ năng lượng.
:::

::: check chk:eig-two-masses
1. Viết $\mathsf{M}$ và $\mathsf{K}$ cho hai xe \qty{0.50}{kg} nối với các bức tường bằng các lò xo \qty{20}{N/m} và nối với nhau bằng một lò xo \qty{5}{N/m}. Tìm hai tần số mode.
2. Trong @ex:eig-beat lò xo được thay bằng một lò xo cứng gấp bốn lần. Tìm chu kì phách mới mà không giải lại bài toán.
3. Vì sao dạng $(1, 1)$ là một mode của hai con lắc giống nhau với mọi lò xo liên kết?
:::

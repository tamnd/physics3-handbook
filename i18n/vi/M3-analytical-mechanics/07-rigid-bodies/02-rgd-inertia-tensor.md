---
title: Tenxơ quán tính
source: content/M3-analytical-mechanics/07-rigid-bodies/02-rgd-inertia-tensor.md
source_hash: "0a9b1084"
translator: agent:m1ch12
reviewed_by: ""
---

Các phương trình Lagrange cần động năng của hệ viết theo các tọa độ và tốc độ biến đổi của chúng. Với một vật đang quay, các tốc độ quay là các thành phần của $\boldsymbol\omega$. Vì vậy việc đầu tiên là viết động năng theo $\boldsymbol\omega$. Kết quả là một bảng chín con số thuộc về vật. Đó chính là bảng mà F4 đã tìm từ mômen động lượng (@eq:tns-inertia). Thấy nó hiện ra từ năng lượng, ta hiểu vì sao nó nối mômen động lượng với sự quay.

## Năng lượng từ sự quay

Cho vật quay quanh một điểm cố định $O$, và đặt gốc tọa độ ở đó. Một phần tử khối lượng $m$ tại $\mathbf{r}$ chuyển động với vận tốc $\boldsymbol\omega\times\mathbf{r}$, theo @eq:rgd-velocity với $\mathbf{v}_O = \mathbf{0}$. Bình phương tốc độ của nó là

$$ \lvert\boldsymbol\omega\times\mathbf{r}\rvert^2 = \omega^2r^2 - (\boldsymbol\omega\cdot\mathbf{r})^2 , $$

vì độ lớn của tích có hướng là $\omega r\sin\theta$ và $\sin^2\theta = 1 - \cos^2\theta$. Viết cả hai số hạng theo thành phần, với $\omega^2 = \omega_i\omega_j\delta_{ij}$ và $(\boldsymbol\omega\cdot\mathbf{r})^2 = \omega_ix_i\,x_j\omega_j$, lấy tổng theo $i$ và $j$. Rồi cộng trên mọi phần tử của vật. Động năng là

$$ K = \tfrac12\,\omega_iI_{ij}\,\omega_j = \tfrac12\,\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega , \qquad I_{ij} = \sum m\,(r^2\delta_{ij} - x_ix_j) . $$ {#eq:rgd-energy}

**Tenxơ quán tính** $\mathsf{I}$ chỉ phụ thuộc vào cách khối lượng của vật phân bố quanh $O$. Với vật có khối lượng phân bố liên tục, tổng trở thành tích phân theo $\mathrm{d}m$. Động năng là một dạng bậc hai của các tốc độ $\omega_i$, như với mọi hệ có liên kết cố định (@eq:sml-kinetic). $\mathsf{I}$ đóng vai ma trận khối lượng.

Mômen động lượng suy ra từ năng lượng theo cùng cách với động lượng của một hạt, $p = \partial K/\partial v$. Xét tốc độ $\omega_k$ trong @eq:rgd-energy. Nó xuất hiện một lần dưới dạng $\omega_i$ và một lần dưới dạng $\omega_j$, và $\mathsf{I}$ đối xứng, nên

$$ L_k = \frac{\partial K}{\partial\omega_k} = I_{kj}\,\omega_j , \qquad \mathbf{L} = \mathsf{I}\boldsymbol\omega . $$ {#eq:rgd-momentum}

F4 đã tìm ra cùng kết quả trực tiếp từ $\mathbf{L} = \sum m\,\mathbf{r}\times(\boldsymbol\omega\times\mathbf{r})$. Ở đây nó suy ra từ năng lượng, nên $K = \tfrac12\boldsymbol\omega\cdot\mathbf{L}$, dạng quay của $K = \tfrac12\mathbf{p}\cdot\mathbf{v}$.

## Ý nghĩa của các phần tử

Các phần tử trên đường chéo là mômen quán tính. $I_{11} = \sum m\,(x_2^2 + x_3^2)$ cộng mỗi khối lượng nhân với bình phương khoảng cách của nó tới trục $x_1$. Đó là mômen quanh trục ấy, như trong M1 (@eq:moment-of-inertia). Các phần tử ngoài đường chéo, như $I_{12} = -\sum m\,x_1x_2$, là các tích quán tính đổi dấu. Chúng bằng không khi khối lượng phân bố đều ở hai bên mặt phẳng $x_1 = 0$ hoặc mặt phẳng $x_2 = 0$. Chính chúng làm $\mathbf{L}$ lệch khỏi $\boldsymbol\omega$: một sự quay $\boldsymbol\omega = (0, 0, \omega)$ cho $\mathbf{L} = (I_{13}, I_{23}, I_{33})\,\omega$, vectơ này nghiêng khỏi trục trừ khi $I_{13}$ và $I_{23}$ bằng không.

Tenxơ này dương. Theo định nghĩa, $\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega$ bằng hai lần động năng, mà động năng là một tổng các bình phương. Nó chỉ có thể bằng không khi mọi phần tử khối lượng nằm trên đường thẳng qua $O$ dọc theo $\boldsymbol\omega$. Một thanh mảnh quay quanh chính chiều dài của nó là trường hợp như vậy.

## Hệ trục gắn với vật và hệ trục của phòng

Các phần tử của $\mathsf{I}$ phụ thuộc vào hệ trục dùng để viết chúng. Nên dùng hệ trục nào? Trong hệ trục gắn với vật, chúng giữ nguyên khi vật quay, vì khối lượng không di chuyển trong hệ trục ấy. Trong hệ trục của phòng, chúng thay đổi. Nếu $\mathsf{I}_\mathrm{b}$ là bảng trong hệ trục gắn với vật, thì bảng trong hệ trục của phòng là

$$ \mathsf{I}(t) = \mathsf{R}(t)\,\mathsf{I}_\mathrm{b}\,\mathsf{R}(t)^\mathsf{T} , $$ {#eq:rgd-room}

đó là quy tắc biến đổi tenxơ của F4 (@eq:tns-tensor-rule), với phép quay của vật đóng vai phép đổi trục. Đó là lí do từ đây ta làm việc trong hệ trục gắn với vật. Cái giá phải trả là các trục ấy quay, và các phương trình Euler của @sec:rgd-euler-equations sẽ xử lí điều đó.

Quả tạ đôi nghiêng của M1 (@ex:tilted-dumbbell) cho thấy quy tắc này hoạt động. Thanh quay quanh một trục cố định, nên trong hệ trục của phòng bảng quay theo thanh, và $\mathbf{L}$ cũng vậy. Các ổ trục phải cung cấp mômen lực $\mathrm{d}\mathbf{L}/\mathrm{d}t$ để quay nó. Một vật lắp hơi lệch trên trục cũng thế, và lực đẩy có thể lớn (@fig:rgd-disc).

::: figure fig:rgd-disc {fig=m3-07-disc width=0.8}
Một đĩa mỏng trên trục, lắp lệch $1{,}0^\circ$ (góc được vẽ lớn hơn). Sự quay $\boldsymbol\omega$ nằm dọc theo trục. Mômen động lượng $\mathbf{L}$ nằm giữa trục và trục của đĩa. Nó quét quanh một mặt nón quanh trục khi đĩa quay. Các ổ trục phải cung cấp mômen lực để quay nó.
:::

::: example ex:rgd-crooked-disc (Chiếc đĩa lắp lệch)
*Bài toán.* Coi đĩa của máy mài cầm tay là một đĩa mỏng đồng chất có $M = \qty{0.10}{kg}$ và bán kính $R = \qty{62.5}{mm}$. Đĩa được lắp lên trục với trục của đĩa lệch $\alpha = 1{,}0^\circ$ so với trục máy, và quay 11 000 vòng mỗi phút. Tìm góc giữa $\mathbf{L}$ và trục máy, và mômen lực mà các ổ trục phải cung cấp.

*Ước lượng.* Theo phương vuông góc với trục máy, đĩa giống một quả tạ đôi nghiêng, có mômen động lượng $(I_3 - I_1)\,\omega\alpha$ ứng với hiệu hai mômen quán tính của nó. Phần này quay với tốc độ góc $\omega$. Vậy mômen lực vào khoảng $(I_3 - I_1)\,\omega^2\alpha$.

*Lời giải.* Trong hệ trục gắn với vật, với $x_3$ dọc trục của đĩa, các mômen là $I_3 = \tfrac12MR^2 = \qty{1.95e-4}{kg m^2}$ và, theo định lí trục vuông góc, $I_1 = I_2 = \tfrac14MR^2 = \qty{9.77e-5}{kg m^2}$. Các tích quán tính bằng không do đối xứng. Tốc độ góc là $\omega = 11\,000\times2\pi/\qty{60}{s} = \qty{1152}{rad/s}$, dọc theo trục máy. Trong hệ trục gắn với vật $\boldsymbol\omega = \omega(\sin\alpha, 0, \cos\alpha)$, nên theo @eq:rgd-momentum
$$ \mathbf{L} = \omega\,(I_1\sin\alpha, 0, I_3\cos\alpha) = (1.96\times10^{-3}, 0, 0.225)\,\unit{kg m^2/s} . $$
Vectơ này nghiêng khỏi trục của đĩa một góc $\arctan(1{,}96\times10^{-3}/0{,}225) = 0{,}50^\circ$, về phía trục máy. Vì trục máy lệch $1{,}0^\circ$ so với trục đĩa, $\mathbf{L}$ cũng cách trục máy $0{,}50^\circ$, đúng nửa đường. Phần vuông góc với trục máy của nó là
$$ L_\perp = (I_3 - I_1)\,\omega\sin\alpha\cos\alpha = \qty{1.96e-3}{kg m^2/s} , $$
và phần này quay quanh trục máy với tốc độ góc $\omega$. Các ổ trục phải cung cấp mômen lực $\omega L_\perp = \qty{2.26}{N m}$, có hướng quay vòng 183 lần mỗi giây.

*Kiểm tra.* Với đĩa mỏng $I_3 = 2I_1$, nên góc của $\mathbf{L}$ so với trục đĩa thỏa $\tan\beta = \tfrac12\tan\alpha$, và với góc nhỏ $\beta = \alpha/2$, như đã tìm được. Ước lượng cho $(I_3 - I_1)\,\omega^2\alpha = \qty{9.77e-5}{kg m^2}\times(\qty{1152}{rad/s})^2\times0{,}0175 = \qty{2.27}{N m}$, khớp trong phạm vi nửa phần trăm. Đơn vị: $\unit{kg m^2}\,\unit{s^{-2}} = \unit{N m}$.
:::

Một mômen lực \qty{2.26}{N m} quay vòng 183 lần mỗi giây làm dụng cụ cầm tay rung mạnh. Đó là một lí do khiến đĩa phải áp phẳng vào mặt bích. Cùng hiệu ứng ấy làm bánh ô tô có lốp lắp lệch rung lên khi chạy nhanh. Đây là sự mất cân bằng động của M1 (@sec:l-not-parallel-to-omega).

::: check chk:rgd-inertia-tensor
1. Từ @eq:rgd-energy, chứng tỏ rằng vết $I_{11} + I_{22} + I_{33}$ bằng $2\sum m\,r^2$.
2. Một thanh mảnh nằm dọc $x_1$, tâm ở gốc tọa độ. Những phần tử nào của tenxơ quán tính của nó bằng không?
3. Lấy một hình trụ đặc có chiều dài bằng đường kính, cùng khối lượng và bán kính với đĩa của @ex:rgd-crooked-disc. Khi lắp lệch $1^\circ$, nó cần mômen lực lớn hơn hay nhỏ hơn?
:::

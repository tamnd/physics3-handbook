---
title: Mômen động lượng là một toán tử
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/02-agm-operators.md
source_hash: "db0abcc3"
translator: agent
reviewed_by: ""
---

Một phân tử cacbon monoxit trôi trong không gian trống và quay. Không có gì đẩy nó, nên mômen động lượng của nó phải giữ nguyên. Trong cơ học, đó là mũi tên $\mathbf{L} = \mathbf{r} \times \mathbf{p}$ của @eq:angular-momentum, có ba thành phần mà bạn có thể đọc ra bất cứ lúc nào (@fig:agm-arrow). Mũi tên ấy sẽ ra sao khi $\mathbf{r}$ và $\mathbf{p}$ là toán tử? Bạn sẽ thấy rằng ta không còn có được trọn vẹn nó nữa.

## Ba toán tử

Đặt các toán tử vào tích có hướng, từng thành phần một:
$$ \hat{L}_x = \hat{y}\hat{p}_z - \hat{z}\hat{p}_y , \qquad \hat{L}_y = \hat{z}\hat{p}_x - \hat{x}\hat{p}_z , \qquad \hat{L}_z = \hat{x}\hat{p}_y - \hat{y}\hat{p}_x . $$ {#eq:agm-components}
Bạn chỉ cần nhớ một trong ba. Thay $x$ bằng $y$, $y$ bằng $z$ và $z$ bằng $x$, bạn được toán tử tiếp theo.

::: figure fig:agm-arrow {fig=q2-07-arrow width=1}
Mômen động lượng trong cơ học. (a) Một hạt ở $\mathbf{r}$ có động lượng $\mathbf{p}$ chạy quanh một tâm. Mũi tên $\mathbf{L}$ đứng vuông góc với mặt phẳng của đường đi. (b) Mũi tên có ba thành phần, mỗi trục một thành phần.
:::

Ở Chương 6, thứ tự của vị trí và động lượng gây ra rắc rối. Ở đây thì không. Mỗi tích gồm vị trí theo một phương và động lượng theo một phương khác, và hai thứ này giao hoán (@sec:cmt-compatible). Vậy @eq:agm-components chỉ có một nghĩa, và cả ba toán tử đều là toán tử Hermite.

Đơn vị của mômen động lượng là $\mathrm{J\,s}$. Đó cũng là đơn vị của $\hbar$. Vậy lần đầu tiên tự nhiên cho ta một thước đo có sẵn cho một đại lượng, trong đó không có khối lượng, cũng không có độ dài nào. Một bánh xe đạp mỗi giây quay một vòng có chừng $\qty{1}{J.s}$, tức là $10^{34}\,\hbar$. Một nguyên tử có vài $\hbar$.

Hãy cho toán tử tác dụng lên vài hàm. Viết bằng các đạo hàm riêng,
$$ \hat{L}_z = -i\hbar\left(x\,\frac{\partial}{\partial y} - y\,\frac{\partial}{\partial x}\right) . $$ {#eq:agm-lz}

::: example ex:agm-three-functions (Những hàm nào có $L_z$ xác định?)
Cho $f(r)$ là một hàm bất kì của khoảng cách $r = \sqrt{x^2 + y^2 + z^2}$ đến tâm. Hãy cho $\hat{L}_z$ tác dụng lên $f$, $zf$, $xf$ và $(x + iy)f$.

*Hàm $f(r)$.* Vì $\partial r/\partial x = x/r$, các đạo hàm là $\partial f/\partial x = f'x/r$ và $\partial f/\partial y = f'y/r$. Dấu ngoặc là $xyf'/r - yxf'/r = 0$. Vậy $\hat{L}_z f = 0$. Giá trị xác định, và nó bằng không. Theo quy tắc đạo hàm của một tích, một thừa số $f(r)$ cũng đi qua $\hat{L}_z$ mà không bị đụng đến.

*Hàm $zf$.* Trong thừa số $z$ không có $x$, cũng không có $y$. Vậy $\hat{L}_z\,(zf) = 0$, lại xác định.

*Hàm $xf$.* Bây giờ $\partial x/\partial x = 1$, và $\hat{L}_z\,(xf) = i\hbar\,yf$. Đó không phải là một số nhân với $xf$. Vậy $L_z$ không xác định. Cũng như thế, $\hat{L}_z\,(yf) = -i\hbar\,xf$.

*Hàm $(x + iy)f$.* Cộng hai kết quả vừa rồi, kết quả thứ hai có thêm thừa số $i$:
$$ \hat{L}_z\,(x + iy)f = (i\hbar\,y + \hbar\,x)f = \hbar\,(x + iy)f . $$
Giá trị xác định, và nó là $+\hbar$. Với $x - iy$ bạn được $-\hbar$.

*Trở lại $xf$.* Vì $x = \frac12(x + iy) + \frac12(x - iy)$, trạng thái này chứa cả hai giá trị với phần bằng nhau. Một phép đo cho $+\hbar$ hoặc $-\hbar$, mỗi giá trị trong một nửa số lần.
:::

## Các thành phần không giao hoán

$L_x$ và $L_y$ có thể cùng xác định không? Giao hoán tử sẽ cho ta biết. Ta chỉ cần quy tắc cho một tích và $[\hat{z}, \hat{p}_z] = i\hbar$.

::: derivation der:agm-commutator (Giao hoán tử của hai thành phần)
Viết cả hai toán tử ra:
$$ [\hat{L}_x, \hat{L}_y] = \bigl[\hat{y}\hat{p}_z - \hat{z}\hat{p}_y ,\; \hat{z}\hat{p}_x - \hat{x}\hat{p}_z\bigr] . $$
Đó là bốn giao hoán tử. Hãy xét từng cái một.

*Thứ nhất với thứ nhất.* Trong $[\hat{y}\hat{p}_z, \hat{z}\hat{p}_x]$ chỉ có $\hat{p}_z$ và $\hat{z}$ thuộc về cùng một phương. Các toán tử khác đưa ra ngoài được, và còn lại $\hat{y}\,[\hat{p}_z, \hat{z}]\,\hat{p}_x = -i\hbar\,\hat{y}\hat{p}_x$.

*Thứ nhất với thứ hai.* Trong $[\hat{y}\hat{p}_z, \hat{x}\hat{p}_z]$ mọi thứ đều giao hoán. Nó bằng không. *Thứ hai với thứ nhất.* $[\hat{z}\hat{p}_y, \hat{z}\hat{p}_x]$ bằng không vì cùng lí do.

*Thứ hai với thứ hai.* Hai dấu trừ thành một dấu cộng, và $[\hat{z}\hat{p}_y, \hat{x}\hat{p}_z] = \hat{x}\,[\hat{z}, \hat{p}_z]\,\hat{p}_y = i\hbar\,\hat{x}\hat{p}_y$.

Tổng là $i\hbar\,(\hat{x}\hat{p}_y - \hat{y}\hat{p}_x)$, và dấu ngoặc chính là $\hat{L}_z$.
:::

Hai hệ thức kia suy ra khi bạn dời các chữ đi một chỗ:
$$ [\hat{L}_x, \hat{L}_y] = i\hbar\,\hat{L}_z , \qquad [\hat{L}_y, \hat{L}_z] = i\hbar\,\hat{L}_x , \qquad [\hat{L}_z, \hat{L}_x] = i\hbar\,\hat{L}_y . $$ {#eq:agm-algebra}
Ba dòng này là trái tim của cả chương. Toàn bộ mục sau không dùng gì khác.

::: example ex:agm-lz-lx (Tính trọn giao hoán tử cuối)
Hãy kiểm tra $[\hat{L}_z, \hat{L}_x] = i\hbar\,\hat{L}_y$ theo một cách khác.

*Từng mảnh.* Trước hết lấy $\hat{L}_z$ với một vị trí và với một động lượng. Trong $[\hat{x}\hat{p}_y - \hat{y}\hat{p}_x, \hat{y}]$ chỉ có $\hat{p}_y$ và $\hat{y}$ gặp nhau:
$$ [\hat{L}_z, \hat{y}] = -i\hbar\,\hat{x} , \qquad [\hat{L}_z, \hat{x}] = i\hbar\,\hat{y} , \qquad [\hat{L}_z, \hat{z}] = 0 . $$ {#eq:agm-lz-place}
Các động lượng cũng xử sự như thế: $[\hat{L}_z, \hat{p}_y] = -i\hbar\,\hat{p}_x$, $[\hat{L}_z, \hat{p}_x] = i\hbar\,\hat{p}_y$ và $[\hat{L}_z, \hat{p}_z] = 0$.

*Ghép lại.* Trong $\hat{L}_x = \hat{y}\hat{p}_z - \hat{z}\hat{p}_y$, toán tử $\hat{L}_z$ gặp $\hat{y}$ ở tích thứ nhất và $\hat{p}_y$ ở tích thứ hai:
$$ [\hat{L}_z, \hat{L}_x] = -i\hbar\,\hat{x}\hat{p}_z + i\hbar\,\hat{z}\hat{p}_x = i\hbar\,(\hat{z}\hat{p}_x - \hat{x}\hat{p}_z) = i\hbar\,\hat{L}_y . $$
:::

## Lí do: hai phép quay nhỏ

Ở Mục 1 của Chương 6, bạn đã xoay rồi lật một quyển sách, và thứ tự là quan trọng (@fig:cmt-book). Đó chính là điều @eq:agm-algebra nói, và đây là lí do.

Động lượng là toán tử của một phép dời nhỏ (@eq:cmt-small-move). Mômen động lượng là toán tử của một phép quay nhỏ. Hãy xoay một hàm sóng một góc nhỏ $\varepsilon$ quanh trục $z$. Giá trị tại $(x, y)$ bây giờ là giá trị trước đó đứng ở $(x + \varepsilon y,\; y - \varepsilon x)$. Khi $\varepsilon$ nhỏ, các đạo hàm cho ta phần thay đổi:
$$ \psi_\mathrm{new} = \psi + \varepsilon\left(y\,\frac{\partial\psi}{\partial x} - x\,\frac{\partial\psi}{\partial y}\right) = \left(1 - \frac{i\varepsilon}{\hbar}\hat{L}_z\right)\psi . $$ {#eq:agm-small-turn}

Bây giờ làm hai phép quay nhỏ cùng một góc, một quanh $x$ và một quanh $y$, theo cả hai thứ tự. Khi bạn trừ hai kết quả cho nhau, các số 1 và các phép quay đơn lẻ mất đi. Còn lại $-\varepsilon^2/\hbar^2$ nhân với giao hoán tử, và theo @eq:agm-algebra đó là
$$ -\frac{\varepsilon^2}{\hbar^2}\,[\hat{L}_x, \hat{L}_y] = -\frac{i\,\varepsilon^2}{\hbar}\,\hat{L}_z . $$ {#eq:agm-two-turns}
Hãy so với @eq:agm-small-turn. Hai thứ tự khác nhau một phép quay quanh trục thứ ba, và góc của nó là $\varepsilon^2$.

Bạn có thể thử điều này với một tấm thẻ. Với các phép quay $10°$, tức là $0{,}1745$ radian, $\varepsilon^2$ bằng $0{,}0305$, hay $1{,}75°$. Tính chính xác thì được $1{,}74°$. Với $30°$, hai tấm thẻ lệch nhau $15{,}4°$, và @fig:agm-turns cho thấy mắt nhìn ra được. Với $1°$ thì chỉ còn một phần sáu mươi độ. Góc quay càng nhỏ thì thứ tự càng ít quan trọng.

::: figure fig:agm-turns {fig=q2-07-turns width=1}
Một tấm thẻ sau hai phép quay $30°$, một quanh trục $x$ và một quanh trục $y$. Các trục đứng yên trong không gian. (a) Quanh $x$ trước. (b) Quanh $y$ trước. (c) Hai kết quả chồng lên nhau. Một phép quay $15{,}4°$, gần như quanh trục $z$, đưa kết quả này đến kết quả kia.
:::

Vậy các giao hoán tử của mômen động lượng không phải là một quy tắc kì lạ dành cho những vật nhỏ. Chúng là hình học của các phép quay trong không gian, nhân với $\hbar$. Với một củ khoai tây, chúng cũng y như thế.

## Những gì có thể cùng xác định

Không có hai thành phần nào tương thích với nhau. Nhưng hãy xem bình phương của cả mũi tên,
$$ \hat{L}^2 = \hat{L}_x^2 + \hat{L}_y^2 + \hat{L}_z^2 . $$ {#eq:agm-square}

::: theorem thm:agm-square (Bình phương giao hoán với từng thành phần) {lean="none: Physlib has the commutators of the angular momentum; the box for this handbook is not written yet"}
$$ [\hat{L}^2, \hat{L}_x] = [\hat{L}^2, \hat{L}_y] = [\hat{L}^2, \hat{L}_z] = 0 . $$ {#eq:agm-square-commutes}
:::

::: derivation der:agm-square (Hai phần triệt tiêu nhau)
Làm cho $\hat{L}_z$ là đủ. $\hat{L}_z^2$ giao hoán với $\hat{L}_z$. Với hai bình phương kia, hãy dùng quy tắc cho một tích và @eq:agm-algebra:
$$ [\hat{L}_x^2, \hat{L}_z] = \hat{L}_x\,[\hat{L}_x, \hat{L}_z] + [\hat{L}_x, \hat{L}_z]\,\hat{L}_x = -i\hbar\,(\hat{L}_x\hat{L}_y + \hat{L}_y\hat{L}_x) , $$
$$ [\hat{L}_y^2, \hat{L}_z] = \hat{L}_y\,[\hat{L}_y, \hat{L}_z] + [\hat{L}_y, \hat{L}_z]\,\hat{L}_y = +i\hbar\,(\hat{L}_y\hat{L}_x + \hat{L}_x\hat{L}_y) . $$
Tổng bằng không.
:::

Đằng sau điều này cũng có một hình ảnh. Một phép quay quanh $z$ làm đổi hướng của mũi tên, nhưng không làm đổi độ dài của nó.

Vậy ta có thể biết cùng lúc độ dài của mũi tên và một thành phần của nó. Ta chọn thành phần theo $z$. Đó chỉ là thói quen, trong không gian chẳng có gì chỉ theo $z$ cả. Với hai thành phần kia, @thm:cmt-robertson đặt ra một giới hạn:
$$ \Delta L_x\,\Delta L_y \ge \frac{\hbar}{2}\,\bigl|\langle L_z\rangle\bigr| . $$ {#eq:agm-spreads}

Có trạng thái nào mà cả ba cùng xác định không? Giả sử có. Khi đó, theo @eq:cmt-one-state, mỗi giao hoán tử phải biến trạng thái ấy thành không. Theo @eq:agm-algebra, cả ba thành phần đều bằng không. Vậy chỉ có một cách: không có mômen động lượng nào hết. Bạn đã gặp những trạng thái như thế, đó là các hàm $f(r)$ của @ex:agm-three-functions. Nhìn từ phía nào chúng cũng như nhau. Hễ có một chút mômen động lượng, mũi tên của nó không còn hướng xác định.

Năng lượng cũng hợp với bộ này. Cho một hạt chuyển động trong một lực luôn hướng về một tâm. Khi đó $U$ chỉ phụ thuộc vào khoảng cách $r$. Nếu bạn quay cả hàm sóng quanh tâm, động năng không đổi và $U(r)$ cũng không đổi. Vậy $\hat{H}$ giao hoán với mọi phép quay nhỏ, nghĩa là với $\hat{L}_x$, $\hat{L}_y$ và $\hat{L}_z$. Đó là lí do mômen động lượng được bảo toàn (@eq:cmt-rate). Điều này cũng cho ta tên của các trạng thái, @fig:agm-compatible: năng lượng, bình phương mômen động lượng, và một thành phần. Bây giờ ta đi tìm các giá trị có thể có của hai đại lượng sau.

::: figure fig:agm-compatible {fig=q2-07-compatible width=0.8}
Những đại lượng nào có thể cùng xác định, nếu lực luôn hướng về một tâm. Mỗi đường nối hai đại lượng giao hoán với nhau. Hãy chọn một tam giác: ba giá trị của nó có thể làm tên cho một trạng thái.
:::

::: check chk:agm-operators
1. Tìm $\hat{L}_z\,(x + iy)^2$. Giá trị có xác định không?
2. $[\hat{L}_y, \hat{L}_x]$ và $[\hat{L}_z, \hat{L}_y]$ bằng gì?
3. Một trạng thái chắc chắn có $L_x = \hbar$. Trong trạng thái ấy, $L_y$ có thể chắc chắn bằng không không?
:::

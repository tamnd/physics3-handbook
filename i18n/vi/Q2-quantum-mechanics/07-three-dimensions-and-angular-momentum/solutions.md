---
title: Lời giải
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/solutions.md
source_hash: "592fb400"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:agm-box
1. $14 = 1 + 4 + 9$. Các số 1, 2 và 3 có thể đứng theo sáu thứ tự: 123, 132, 213, 231, 312 và 321. Độ suy biến là 6.
2. 123 và 213 có cùng năng lượng, vì bạn đổi chỗ $x$ và $y$ được. 123 và 132 có thể khác nhau, vì chiều cao không bằng hai cạnh kia.
3. $\varepsilon_0$ còn một phần tư. Thể tích lớn gấp 8 lần, và số trạng thái cũng thế.
:::

::: answer chk:agm-operators
1. $\hat{L}_z\,(x + iy)^2 = 2\hbar\,(x + iy)^2$. Giá trị xác định, và nó là $2\hbar$.
2. $-i\hbar\,\hat{L}_z$ và $-i\hbar\,\hat{L}_x$. Đổi chỗ hai toán tử thì dấu đổi.
3. Không. Nếu $L_x$ và $L_y$ cùng xác định, giao hoán tử của chúng sẽ biến trạng thái thành không. Khi ấy $L_z$ chắc chắn bằng không, và cả ba cùng xác định. Điều đó chỉ xảy ra khi không có mômen động lượng nào, mà ở đây $L_x = \hbar$.
:::

::: answer chk:agm-ladder
1. $-3\hbar$, $-2\hbar$, $-\hbar$, 0, $\hbar$, $2\hbar$ và $3\hbar$. Độ dài là $\sqrt{12} = 3{,}46$.
2. $2l + 1 = 4$ cho $l = \frac32$. Các giá trị là $\pm\frac12\hbar$ và $\pm\frac32\hbar$.
3. Không. Độ dài của mũi tên là $\sqrt6\,\hbar$. Hai thành phần kia chia nhau $6\hbar^2$, nên $\langle L_x^2\rangle = 3\hbar^2$.
:::

::: answer chk:agm-angles
1. $L_z = \hbar$. $\hat{L}_+$ cho $-\hbar\sin^2\theta\,e^{2i\phi}$. Kết quả khác không, nên còn một bậc cao hơn. Trạng thái này thuộc về $l = 2$.
2. $\cos 2\phi$ và $\sin^2\phi$. Sau trọn một vòng, $\cos\frac{\phi}{2}$ mang dấu ngược lại, còn $\phi$ thì nhảy một bước.
3. Gần hai cực, vì mật độ tỉ lệ với $\cos^2\theta$. Trong vùng cách trục chưa đến $45°$ có 29 % của mọi hướng, nhưng có 65 % xác suất. Hạt không đứng yên. $L^2 = 2\hbar^2$, và chỉ thành phần theo $z$ bằng không.
:::

::: answer chk:agm-harmonics
1. Năm vòng, và hai vòng trong số đó đi qua hai cực. $(-1)^5 = -1$, nên dấu ngược lại.
2. Đo $L_z$. Một nam châm phân loại các nguyên tử làm được việc này (@sec:agm-sum). Đo vị trí hết lần này đến lần khác thì không giúp được gì, vì các mật độ bằng nhau.
3. Ở $45°$ và $135°$. Mũi tên dài $\sqrt6\,\hbar$ và có thành phần $\hbar$, nên nó nghiêng $66°$. Quỹ đạo cũng nghiêng một góc như thế, và luôn cách hai cực ít nhất $24°$. Điều này khớp. Nhưng mật độ còn bằng không ở xích đạo, và không mũi tên nào giải thích được điều ấy. Đó là một nút.
:::

::: answer chk:agm-radial
1. Trong $\psi$ có $u/r$. Nếu $u$ không tiến đến không, $\psi$ sẽ vô cùng lớn ở tâm. Nếu $u$ tiến đến không như $r$ thì $u/r$ vẫn hữu hạn và không nhất thiết bằng không.
2. Có, số hạng ấy là $3\hbar^2/mr^2$. Không có lực nào tác dụng. Số hạng này là động năng của chuyển động quanh tâm.
3. Mức tách ra. Trạng thái có $m_l = 0$ có hai thuỳ nằm dọc theo trục ngắn. Nó bị ép lại và đi lên. Hai trạng thái có $m_l = \pm 1$ vẫn chung một năng lượng, vì quả cầu vẫn tròn quanh $z$.
:::

::: answer chk:agm-molecule
1. Dời xuống. Khối lượng rút gọn và mômen quán tính tăng, mà tần số tỉ lệ với $1/I$.
2. Hai nguyên tử của phân tử nitơ giống nhau, và hai nguyên tử của phân tử oxi cũng thế. Không đầu nào dương, nên khi chúng quay không có điện tích đung đưa. Ở nước, phải có một phía dương và một phía khác âm.
3. Nó có nhiều trạng thái hơn. Mức $l$ có $2l + 1$ trạng thái, và mỗi trạng thái nhận thừa số Boltzmann của riêng nó.
:::

::: answer chk:agm-sum
1. $+\hbar$ và $-\hbar$, mỗi giá trị trong một nửa số lần. $p_y$ có thành phần bằng không dọc theo $y$, mà $x$ thì vuông góc với $y$. Chuyện này giống như $L_z$ trong $p_x$.
2. $p_x^2 + p_y^2 \propto \sin^2\theta$. Đó là một vành đai quanh xích đạo, giống như với $m_l = \pm 1$. Nó tròn quanh $z$ và có một chỗ trống ở mỗi cực.
3. $\frac14 \cdot 1{,}5^2 = 0{,}5625$, $\frac12 \cdot 0{,}75 = 0{,}375$ và $\frac14 \cdot 0{,}5^2 = 0{,}0625$. Tổng bằng 1.
:::

::: answer chk:agm-lab
1. Các điểm nằm trên một đường cong. Từ điểm này sang điểm kế tiếp, độ giảm lớn dần: 2,2; 3,7; 5,1 MHz, và cứ thế.
2. Chỉ có $r_0$. Với $a$, $b$ và $f$, bạn không cần gì ngoài các tần số. Mômen quán tính cũng không cần đến khối lượng, nhưng bước từ $I$ sang $r_0$ thì cần.
3. Lớn hơn. Theo @eq:agm-lab-line, $b$ tỉ lệ với $1/(r_0^2k)$, mà $k$ thì nhỏ. Còn một liên kết dài sẽ làm $b$ nhỏ đi.
:::

## Những chiếc hộp

::: answer exr:agm-flat-box
(a) $\varepsilon = \qty{0.0940}{eV}$. (b) 0,564 (1 trạng thái); 0,846 (2); 1,128 (1); 1,316 (2) và $\qty{1.598}{eV}$ (2). (c) 112, và có năm mức nằm dưới nó. (d) Xem lời giải đầy đủ.
:::

::: solution exr:agm-flat-box
(a) Với $a = b = 2c$, dấu ngoặc trong @eq:agm-box là $(n_1^2 + n_2^2 + 4n_3^2)/a^2$. Vậy $\varepsilon = h^2/(8ma^2)$ với $a = \qty{2}{nm}$. Đó là một phần tư của $\qty{0.376}{eV}$.

(b) Các mức thấp nhất có $n_3 = 1$, và nó thêm 4 vào tổng.

| Các số | Tổng | Số trạng thái | Năng lượng, tính bằng eV |
| --- | --- | --- | --- |
| 111 | 6 | 1 | 0,564 |
| 211, 121 | 9 | 2 | 0,846 |
| 221 | 12 | 1 | 1,128 |
| 311, 131 | 14 | 2 | 1,316 |
| 321, 231 | 17 | 2 | 1,598 |

(c) Trạng thái 112 có tổng $1 + 1 + 16 = 18$ và năng lượng $\qty{1.692}{eV}$. Năm mức của bảng nằm dưới nó.

(d) Trong một chiếc hộp dẹt hơn nhiều, bậc từ $n_3 = 1$ lên $n_3 = 2$ rất lớn. Mọi trạng thái mà electron với tới được đều có $n_3 = 1$. Chuyển động theo $z$ cộng cùng một năng lượng vào tất cả các trạng thái ấy và không thể thay đổi. Vậy electron xử sự như thể không có phương thứ ba. Đó là điều người ta muốn nói khi nhắc đến electron trong hai chiều.
:::

::: answer exr:agm-which-box
(a) A có cạnh dài hơn, B có cạnh ngắn hơn, C là hình lập phương. (b) $\qty{1.1}{nm}$. (c) A: 0,9; 0,9 và $\qty{1.4}{nm}$. B: 1,3; 1,3 và $\qty{0.8}{nm}$. (d) Trong A, với $\qty{2.15}{\micro m}$.
:::

::: solution exr:agm-which-box
(a) Trạng thái kích thích đầu tiên làm thay đổi con số của cạnh dài nhất. Hình lập phương có ba cạnh như thế, nên mức này có ba trạng thái: đó là C. Nếu chỉ một cạnh dài hơn các cạnh kia thì có một trạng thái: A. Nếu hai cạnh bằng nhau là dài nhất thì có hai trạng thái: B.

(b) Bậc ấy là $3\varepsilon_0 = 1{,}86 - 0{,}93 = \qty{0.93}{eV}$, nên $\varepsilon_0 = \qty{0.31}{eV}$. Vì $\varepsilon_0 = \qty{0.376}{eV}$ với $\qty{1}{nm}$, cạnh là $\sqrt{0{,}376/0{,}31} = \qty{1.10}{nm}$.

(c) *Hộp A.* Bậc đầu tiên thuộc về cạnh dài $c$: $3 \times 0{,}376/c^2 = 0{,}58$ cho $c = \qty{1.4}{nm}$. Mức thứ hai trên mức thấp nhất có hai trạng thái, nên nó thuộc về hai cạnh bằng nhau: $3 \times 0{,}376/a^2 = 2{,}51 - 1{,}12$ cho $a = \qty{0.90}{nm}$. *Hộp B.* Bậc đầu tiên thuộc về hai cạnh bằng nhau: $3 \times 0{,}376/a^2 = 0{,}67$ cho $a = \qty{1.3}{nm}$. Năng lượng của 111 là $0{,}376\,(2/a^2 + 1/c^2) = 1{,}03$. Còn lại $0{,}376/c^2 = 0{,}585$, nên $c = \qty{0.80}{nm}$.

(d) Bước sóng dài nhất thuộc về bậc nhỏ nhất. Đó là hộp A với $\qty{0.576}{eV}$, và $\lambda = 1240/0{,}576 = \qty{2150}{nm}$. Cạnh dài nhất làm ra bậc nhỏ nhất. Hình lập phương có $\qty{1.33}{\micro m}$, còn hộp B có $\qty{1.86}{\micro m}$.
:::

::: answer exr:agm-layer-count
(a) Một phần tư hình tròn bán kính $R$. (b) 67 so với 78. (c) Trong mặt phẳng nó tăng như $E$, trong không gian như $E^{3/2}$. (d) $2{,}1 \times 10^6$ cho mỗi electronvôn, ở mọi $E$.
:::

::: solution exr:agm-layer-count
(a) Một trạng thái có hai số dương, và mỗi chấm có một ô vuông diện tích 1. Năng lượng là $\varepsilon_0(n_1^2 + n_2^2)$. Các trạng thái dưới $E$ nằm trong một phần tư hình tròn bán kính $R = \sqrt{E/\varepsilon_0}$. Diện tích của nó là $\pi R^2/4$.

(b) Các hàng có $n_2$ từ 1 đến 9 lần lượt có 9, 9, 9, 9, 8, 7, 7, 5 và 4 chấm, cộng lại là 67. Công thức với $R^2 = 99$ cho 77,8. Con số này quá lớn, vì ở hai cạnh thẳng có những ô vuông bị cắt.

(c) $N = \frac{\pi}{4}\,E/\varepsilon_0$ tăng tỉ lệ với $E$. Trong không gian, $N$ tăng như $R^3$, tức là như $E^{3/2}$. Ở đó các trạng thái càng dày đặc khi năng lượng càng cao, còn trong mặt phẳng thì không.

(d) Đạo hàm của $N$ là hằng số:
$$ \frac{\mathrm{d}N}{\mathrm{d}E} = \frac{\pi}{4\varepsilon_0} = \frac{2\pi m a^2}{h^2} . $$
Với $a^2 = \qty{1e-12}{m^2}$, đó là $1{,}30 \times 10^{25}$ cho mỗi jun, hay $2{,}1 \times 10^6$ cho mỗi electronvôn. Vậy có $2{,}1 \times 10^6\,\mathrm{d}E/\mathrm{eV}$ trạng thái, và năng lượng $E$ không ảnh hưởng gì.
:::

::: answer exr:agm-nitrogen
(a) $\varepsilon_0 = \qty{1.18e-40}{J}$ và $R = 7{,}3 \times 10^9$. (b) $2{,}0 \times 10^{29}$. (c) Khoảng 8 triệu. (d) Ở khoảng $\qty{7}{mK}$. Nitơ đã đông đặc từ lâu trước đó.
:::

::: solution exr:agm-nitrogen
(a) $\varepsilon_0 = h^2/(8ma^2) = (6{,}63 \times 10^{-34})^2/(8 \times 4{,}65 \times 10^{-26} \times 0{,}01) = \qty{1.18e-40}{J}$. Năng lượng là $\frac32 k_\mathrm{B}T = \qty{6.21e-21}{J}$. Vậy $R = \sqrt{6{,}21 \times 10^{-21}/1{,}18 \times 10^{-40}} = 7{,}26 \times 10^9$.

(b) $N = \frac{\pi}{6}R^3 = 2{,}0 \times 10^{29}$.

(c) $2{,}0 \times 10^{29}/2{,}4 \times 10^{22} = 8{,}3 \times 10^6$. Hầu như không bao giờ hai phân tử cùng muốn một trạng thái. Vì thế cơ học Newton dùng rất tốt cho không khí.

(d) $N$ tăng như $T^{3/2}$. Nó phải giảm đi $8{,}3 \times 10^6$ lần, nên $T$ giảm đi $(8{,}3 \times 10^6)^{2/3} = 4{,}1 \times 10^4$ lần. Ta được $\qty{7.3}{mK}$. Nhưng nitơ hoá lỏng ở $\qty{77}{K}$ và đông đặc ở $\qty{63}{K}$. Muốn thấy nhiều nguyên tử ở cùng một trạng thái, người ta dùng những chất khí loãng hơn nhiều bậc luỹ thừa của mười.
:::

::: answer exr:agm-spring-ball
(b) 1, 3, 6 và 10. (c) 2, 8 và 20. (d) Các proton ngồi trong các mức, và hạt nhân bền khi một mức đầy.
:::

::: solution exr:agm-spring-ball
(a) Đặt $\psi = X(x)\,Y(y)\,Z(z)$ vào rồi chia cho nó. Thế năng là tổng của ba phần, nên mỗi phần đi về phương của nó. Với $X$, còn lại $-\frac{\hbar^2}{2m}X'' + \frac12 m\omega^2x^2X = E_xX$, chính là dao động tử của Chương 4 với $E_x = \hbar\omega(n_1 + \frac12)$. Ba năng lượng cộng lại được $\hbar\omega(n_1 + n_2 + n_3 + \frac32)$. Ở đây các số bắt đầu từ 0.

(b) Hãy đếm số cách viết tổng $n$ bằng ba số. Với 0 có một cách. Với 1 có ba cách: 100, 010, 001. Với 2 có sáu cách: 200, 020, 002, 110, 101, 011. Với 3 có mười cách: ba cách kiểu 300, sáu cách kiểu 210, và 111.

(c) Mỗi trạng thái hai proton: 2, rồi $2 + 6 = 8$, rồi $8 + 12 = 20$.

(d) Các proton của hạt nhân ngồi trong những mức khá giống các mức của lò xo này, và một mức đầy làm cho hạt nhân bền. Con số tiếp theo của mô hình là 40, nhưng ở hạt nhân thật là 28. Vậy hình ảnh này mới là khởi đầu, chưa phải toàn bộ câu chuyện.
:::

## Các toán tử

::: answer exr:agm-lz-shapes
(a) Xác định, 0. (b) Không xác định. (c) Không xác định. (d) Xác định, $2\hbar$. (e) $\frac12(x + iy)^2 + \frac12(x - iy)^2$. Các kết quả là $2\hbar$ và $-2\hbar$, mỗi kết quả có xác suất $\frac12$.
:::

::: solution exr:agm-lz-shapes
Dùng $\hat{L}_z = -i\hbar\,(x\,\partial/\partial y - y\,\partial/\partial x)$.

(a) $-i\hbar\,(2xy - 2xy) = 0$. Giá trị chắc chắn bằng không.

(b) $-i\hbar\,(x^2 - y^2)$. Đây không phải là một số nhân với $xy$.

(c) $-i\hbar\,(-2xy - 2xy) = 4i\hbar\,xy$. Đây không phải là một số nhân với $x^2 - y^2$.

(d) $-i\hbar\,\bigl(2ix(x + iy) - 2y(x + iy)\bigr) = 2\hbar\,(x + iy)^2$. Giá trị là $2\hbar$.

(e) $(x + iy)^2 = x^2 - y^2 + 2ixy$, còn với dấu trừ thì số hạng cuối đổi dấu. Một nửa tổng của hai hàm là $x^2 - y^2$. Hai phần lớn bằng nhau, nên $2\hbar$ và $-2\hbar$ hiện ra với số lần như nhau. Hình $xy$ cho kết quả y như vậy, vì nó là cùng hình ấy xoay đi $45°$.
:::

::: answer exr:agm-vector-rule
(a) $[\hat{L}_z, \hat{p}_y] = -i\hbar\,\hat{p}_x$, $[\hat{L}_z, \hat{p}_x] = i\hbar\,\hat{p}_y$, $[\hat{L}_z, \hat{p}_z] = 0$. (d) Mũi tên $\mathbf{L}$ vuông góc với $\mathbf{r}$.
:::

::: solution exr:agm-vector-rule
(a) Trong $[\hat{x}\hat{p}_y - \hat{y}\hat{p}_x, \hat{p}_x]$ chỉ có $\hat{x}$ và $\hat{p}_x$ gặp nhau. Ta được $[\hat{x}, \hat{p}_x]\,\hat{p}_y = i\hbar\,\hat{p}_y$.

(b) Theo quy tắc cho một tích, $[\hat{L}_z, \hat{x}^2] = \hat{x}\,(i\hbar\,\hat{y}) + (i\hbar\,\hat{y})\,\hat{x} = 2i\hbar\,\hat{x}\hat{y}$. Cũng như thế, $[\hat{L}_z, \hat{y}^2] = -2i\hbar\,\hat{x}\hat{y}$. Tổng bằng không.

(c) $\hat{z}$ giao hoán với $\hat{L}_z$, nên $\hat{r}^2 = \hat{x}^2 + \hat{y}^2 + \hat{z}^2$ cũng giao hoán với nó. Với $\hat{p}^2$, các bước y như vậy, dùng các quy tắc của (a). Cả $\hat{r}^2$ lẫn $\hat{p}^2$ đều không ưu tiên phương nào. Vậy bạn có thể dời các chữ đi một chỗ, và kết quả cũng đúng cho $\hat{L}_x$ và $\hat{L}_y$.

(d) Viết ra đầy đủ:
$$ \hat{x}\,(\hat{y}\hat{p}_z - \hat{z}\hat{p}_y) + \hat{y}\,(\hat{z}\hat{p}_x - \hat{x}\hat{p}_z) + \hat{z}\,(\hat{x}\hat{p}_y - \hat{y}\hat{p}_x) = 0 . $$
Mỗi tích xuất hiện hai lần với hai dấu ngược nhau. Với các mũi tên, một tổng như thế là tích vô hướng $\mathbf{r} \cdot \mathbf{L}$, nên $\mathbf{L}$ vuông góc với $\mathbf{r}$. Trong cơ học cũng đúng như vậy.
:::

::: answer exr:agm-card
(a) $0{,}070°$ và $0{,}44°$. (b) Khoảng 14. (c) Phép quay $120°$ quanh một đường chéo của hình lập phương.
:::

::: solution exr:agm-card
(a) $\varepsilon = 2°$ là 0,0349 radian. Bình phương là 0,00122, tức là $0{,}070°$. Với $5°$ bạn được $0{,}0873^2 = 0{,}00762$, hay $0{,}44°$.

(b) Hai phép quay đầu là "$x$ trước, rồi $y$". Hai phép quay cuối xoá đi "$y$ trước, rồi $x$". Vậy một lượt để lại đúng phần khác nhau của hai thứ tự, là phép quay $0{,}070°$ quanh $z$. Bạn cần $1/0{,}070 = 14$ lượt. Nếu vệ tinh xoay sai chiều, hãy bắt đầu bằng $y$.

(c) Lấy phép quay $90°$ quanh $x$ đưa $y$ đến $z$, và phép quay $90°$ quanh $y$ đưa $z$ đến $x$. Hãy theo dõi cạnh lúc đầu chỉ theo $x$. Quay quanh $x$ trước rồi quanh $y$, nó kết thúc theo $-z$. Theo thứ tự kia, nó kết thúc theo $y$. Cạnh lúc đầu chỉ theo $y$ kết thúc theo $x$ hoặc theo $z$, còn cạnh thứ ba theo $-y$ hoặc theo $x$. Vậy phép quay duy nhất ấy đưa $-z$ đến $y$, $x$ đến $z$ và $-y$ đến $x$. Các trục đổi chỗ cho nhau theo vòng. Đó là phép quay $120°$ quanh một đường chéo của hình lập phương. Với góc lớn, quy tắc $\varepsilon^2$ chỉ là một ước lượng.
:::

::: hint exr:agm-two-particles
Trong (a) có bốn giao hoán tử, và hai trong số đó bằng không. Trong (d), hãy cho $\hat{J}_+$ tác dụng lên trạng thái, rồi dùng @eq:agm-down-up.
:::

::: answer exr:agm-two-particles
(b) $J^2 = j(j + 1)\hbar^2$ với $j = 0, \frac12, 1, \dots$, và $J_z$ đi từ $-j\hbar$ đến $j\hbar$ theo từng bước $\hbar$. (d) $J^2 = 6\hbar^2$.
:::

::: solution exr:agm-two-particles
(a) Các toán tử của hạt 1 giao hoán với các toán tử của hạt 2. Vậy $[\hat{J}_x, \hat{J}_y] = [\hat{L}_{1x}, \hat{L}_{1y}] + [\hat{L}_{2x}, \hat{L}_{2y}] = i\hbar\,(\hat{L}_{1z} + \hat{L}_{2z}) = i\hbar\,\hat{J}_z$. Hai hệ thức kia có được khi bạn dời các chữ đi.

(b) Cái thang chỉ dùng đúng ba giao hoán tử này. Vậy cả @thm:agm-values đúng cho tổng, với một số mới là $j$.

(c) Bây giờ dấu trừ xuất hiện hai lần trong giao hoán tử thứ hai, nên nó mất đi. $[\hat{L}_{1x} - \hat{L}_{2x},\, \hat{L}_{1y} - \hat{L}_{2y}] = i\hbar\,(\hat{L}_{1z} + \hat{L}_{2z})$. Ở vế phải là tổng chứ không phải hiệu. Vậy hiệu không phải là một mômen động lượng.

(d) Cả hai hạt đều ở bậc trên cùng của mình, nên $\hat{L}_{1+}$ và $\hat{L}_{2+}$ cho không, và $\hat{J}_+$ cũng cho không. $J_z$ là $\hbar + \hbar = 2\hbar$. Theo @eq:agm-down-up, $\hat{J}^2 = \hat{J}_-\hat{J}_+ + \hat{J}_z^2 + \hbar\hat{J}_z$, và đó là $0 + 4\hbar^2 + 2\hbar^2 = 6\hbar^2$. Vậy $j = 2$. Trạng thái này là đầu trên của một cái thang năm bậc.
:::

## Cái thang

::: answer exr:agm-list
(a) Từ $-3\hbar$ đến $3\hbar$ theo từng bước $\hbar$, và $\sqrt{12}\,\hbar = 3{,}46\,\hbar$. (b) $30{,}0°$; $54{,}7°$; $73{,}2°$; $90°$; $106{,}8°$; $125{,}3°$ và $150{,}0°$. (c) $\sqrt6$, $\sqrt{10}$, $\sqrt{12}$, $\sqrt{12}$, $\sqrt{10}$, $\sqrt6$ nhân với $\hbar$. (d) Với $m_l = 0$.
:::

::: solution exr:agm-list
(a) $m_l$ đi từ $-3$ đến 3, nên có bảy giá trị. Độ dài là $\sqrt{3 \times 4}\,\hbar$.

(b) Côsin là $m_l/\sqrt{12}$. Với $m_l = 3$ nó là 0,866; với 2 là 0,577; với 1 là 0,289. Các số âm cho những góc nằm phía dưới mặt phẳng.

(c) Thừa số là $\sqrt{12 - m_l(m_l + 1)}$. Với $m_l = -3$ nó là $\sqrt{12 - 6}$, với $-2$ là $\sqrt{12 - 2}$, với $-1$ và 0 là $\sqrt{12}$, rồi nó lại giảm. Các bước ở giữa là lớn nhất.

(d) $L_x$ và $L_y$ chia nhau $(12 - m_l^2)\hbar^2$. Phần này lớn nhất khi $m_l = 0$. Ở đó $\Delta L_x = \sqrt6\,\hbar$.
:::

::: answer exr:agm-one-half
(b) $\hat{L}_x$, $\hat{L}_y$ và $\hat{L}_z$ là $\frac{\hbar}{2}$ nhân với $\hat{B}$, $\hat{C}$ và $\hat{A}$ của Chương 6. (d) $\pm\frac{\hbar}{2}$, mỗi giá trị có xác suất $\frac12$. (e) Có.
:::

::: solution exr:agm-one-half
(a) Bước lên duy nhất đi từ $-\frac12$ đến $\frac12$. Thừa số của nó là $\hbar\sqrt{\frac34 + \frac14} = \hbar$. Viết trạng thái trên trước, ta có
$$ \hat{L}_+ = \hbar\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} , \qquad \hat{L}_- = \hbar\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} . $$

(b) $\hat{L}_x$ là một nửa của tổng, và $\hat{L}_y = (\hat{L}_+ - \hat{L}_-)/2i$:
$$ \hat{L}_x = \frac{\hbar}{2}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \quad \hat{L}_y = \frac{\hbar}{2}\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} , \quad \hat{L}_z = \frac{\hbar}{2}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$

(c) Đó là các bảng của hai tinh thể và của đại lượng $\hat{C}$, mỗi bảng nhân với $\frac{\hbar}{2}$. Photon và cột có một nửa dùng chung một thứ toán học. Ở Chương 9 bạn sẽ dùng nó cho electron.

(d) Bảng của $\hat{L}_x$ có các giá trị $\pm\frac{\hbar}{2}$ với các dãy $(1, \pm1)/\sqrt2$. Trạng thái trên là $(1, 0)$, và cả hai bình phương đều là $\frac12$.

(e) Trung bình của $L_x$ bằng không, còn $L_x^2 = \hbar^2/4$ một cách chắc chắn. Vậy cả hai độ tản đều là $\frac{\hbar}{2}$, và tích là $\hbar^2/4$. Giới hạn là $\frac{\hbar}{2} \cdot \frac{\hbar}{2}$, đúng bằng thế.
:::

::: answer exr:agm-mixed-lines
(a) 48,99; 97,98; 146,97; 195,95; 244,94; 293,91 và 342,88. Họ thứ hai: 88,63; 177,26; 265,89 và 354,51. Họ thứ ba: 115,27; 230,54 và 345,80. (b) 1, 2, 3, cứ thế trong mỗi họ. (c) $\qty{3.43e-46}{kg.m^2}$, $\qty{1.89e-46}{kg.m^2}$ và $\qty{1.46e-46}{kg.m^2}$. (d) CS, HCN, CO. (e) Ở $\qty{230.5}{GHz}$.
:::

::: solution exr:agm-mixed-lines
(a) Các vạch của một phân tử đứng ở những bội số nguyên của vạch đầu tiên của nó. Vạch thấp nhất trong tất cả là 48,99. Hãy lấy các bội số của nó ra. Vạch thấp nhất còn lại là 88,63, và lần này đến lượt các bội số của nó. Còn ba vạch, và chúng là bội số của 115,27.

(b) Mức trên của vạch thứ $l$ có số lượng tử $l$. Bậc từ $l - 1$ lên $l$ cần $\frac{\hbar^2}{2I}\bigl(l(l + 1) - (l - 1)l\bigr) = \hbar^2 l/I$.

(c) Với vạch đầu tiên $h\nu_1 = \hbar^2/I$, nên $I = \hbar/(2\pi\nu_1)$. Với $\nu_1 = \qty{48.99e9}{Hz}$, đó là $\qty{3.43e-46}{kg.m^2}$. Hai giá trị kia tính tương tự.

(d) Một cái que nặng và dài có $I$ lớn nhất và các vạch sít nhau nhất. Lưu huỳnh là nguyên tử nặng nhất ở đây, nên họ thứ nhất là CS. HCN có một cái que CN, nặng gần bằng CO, và một nguyên tử hiđrô ở tít bên ngoài. Vì vậy $I$ của nó lớn hơn của CO một chút. Họ có các bậc rộng nhất là CO.

(e) Nếu vạch này là vạch thứ ba của CO, vạch thứ hai phải đứng ở hai phần ba tần số ấy, tức là ở $\qty{230.5}{GHz}$. Hai phân tử kia không có vạch nào ở đó. Một vạch chỉ là phỏng đoán, còn hai vạch với tỉ số đúng thì gần như là chứng minh.
:::

::: answer exr:agm-middle-state
(a) $\hbar$ và $-\hbar$, mỗi giá trị có xác suất $\frac12$. Số không chẳng bao giờ hiện ra. (b) Cả hai đều là $\hbar$. (c) $\hbar$, 0 và $-\hbar$ với các xác suất $\frac14$, $\frac12$ và $\frac14$. (d) Không.
:::

::: solution exr:agm-middle-state
(a) Trạng thái này là dãy $(0, 1, 0)$. Dấu ngoặc của nó với ba dãy trong @ex:agm-l-one là $\frac{1}{\sqrt2}$ cho $+\hbar$, 0 cho 0, và $-\frac{1}{\sqrt2}$ cho $-\hbar$.

(b) Trung bình bằng không, và trung bình của bình phương là $\hbar^2$. Vậy $\Delta L_x = \hbar$, và $\Delta L_y$ cũng thế vì không có gì ưu tiên $x$. Tích là $\hbar^2$, còn giới hạn là $\frac{\hbar}{2}|\langle L_z\rangle| = 0$. Trạng thái này ở xa giới hạn.

(c) Trạng thái mới là dãy $(1, \sqrt2, 1)/2$. Các bình phương là $\frac14$, $\frac12$ và $\frac14$. Số không chắc chắn theo $z$ đã mất.

(d) Trung bình của cả ba thành phần đều bằng không. Thành phần dọc theo một trục khác bất kì là tổng của ba thành phần ấy, mỗi thành phần nhân với một thừa số. Vậy trung bình của nó cũng bằng không. Một giá trị chắc chắn thì phải bằng trung bình, nên nó chỉ có thể là không. Trạng thái $\lvert 1, 0\rangle$ không phải là $\lvert 1, 1\rangle$ đặt nghiêng.
:::

::: answer exr:agm-any-spread
(c) Nhỏ nhất khi $m_l = \pm l$, lớn nhất khi $m_l = 0$. (d) Chỉ khi $m_l = \pm l$. (e) $1/\sqrt2$.
:::

::: solution exr:agm-any-spread
(a) $\hat{L}_x$ là một nửa tổng của $\hat{L}_+$ và $\hat{L}_-$. Mỗi toán tử đưa đến một bậc khác, mà các bậc khác nhau thì trực giao. Vậy dấu ngoặc với trạng thái cũ bằng không. Với $\hat{L}_y$ cũng thế.

(b) $\langle L_x^2\rangle + \langle L_y^2\rangle = \hbar^2\bigl(l(l + 1) - m_l^2\bigr)$. Một phép quay quanh $z$ chỉ nhân trạng thái với một thừa số pha, nên hai phần bằng nhau. Vì các trung bình bằng không, căn của một nửa chính là độ tản.

(c) $m_l^2$ càng lớn thì độ tản càng nhỏ.

(d) Tích là $\frac{\hbar^2}{2}\bigl(l(l + 1) - m_l^2\bigr)$, và giới hạn là $\frac{\hbar^2}{2}|m_l|$. Chúng bằng nhau nếu $l(l + 1) = |m_l|\,(|m_l| + 1)$, tức là $|m_l| = l$.

(e) Với $m_l = 0$, tỉ số là $\sqrt{l(l + 1)/2}/\sqrt{l(l + 1)} = 1/\sqrt2$. Nếu một mũi tên nằm ngang và mọi hướng có khả năng như nhau, trung bình của $\cos^2\phi$ là $\frac12$. Ta cũng được $1/\sqrt2$ như thế. Bánh xe có một hướng mà ta không biết. Trạng thái có $m_l = 0$ thì không có hướng nào.
:::

## Các góc

::: answer exr:agm-ring-functions
(a) $\pm\hbar$, mỗi giá trị $\frac12$. (b) Không được phép. (c) 0 với $\frac23$, $\pm2\hbar$ mỗi giá trị $\frac16$. (d) $2\hbar$ với $\frac15$, $-\hbar$ với $\frac45$. (e) Được phép. Mọi giá trị đều có thể hiện ra, và 0 có xác suất $\frac56$.
:::

::: solution exr:agm-ring-functions
(a) $\cos\phi = \frac12(e^{i\phi} + e^{-i\phi})$ có hai phần bằng nhau, với $m_l = 1$ và $-1$.

(b) Sau trọn một vòng, $\frac{3\phi}{2}$ đã tăng thêm $3\pi$, và sin mang dấu ngược lại.

(c) $\cos^2\phi = \frac12 + \frac14e^{2i\phi} + \frac14e^{-2i\phi}$. Các bình phương là $\frac14$, $\frac1{16}$ và $\frac1{16}$, nên tỉ số là 4 : 1 : 1.

(d) Các bình phương là 1 và 4.

(e) Tại $\phi = 0$ và tại $\phi = 2\pi$ giá trị đều là 0, nên nó khép kín. Ở đó nó có một góc nhọn, giống như cái lều ở Chương 2, và điều đó được phép với một trạng thái không có năng lượng xác định. Phần có $m_l = 0$ là trung bình trên cả vòng, $\frac23\pi^2$. Bình phương của nó chia cho trung bình của bình phương, $\frac{8}{15}\pi^4$, là $\frac56$. Mọi số nguyên khác chia nhau phần còn lại, và các xác suất giảm như $1/m_l^4$.
:::

::: answer exr:agm-ring-electrons
(c) $\qty{323}{nm}$ và $\qty{582}{nm}$. (d) Từ $N = 14$ trở đi. (e) Xem lời giải đầy đủ.
:::

::: solution exr:agm-ring-electrons
(a) Mức thấp nhất chứa 2 electron, và mỗi mức cao hơn chứa 4. Các số là 2, 6, 10, 14 và 18.

(b) Nếu mức đầy trên cùng có $|m_l| = k$ thì $N = 2 + 4k$. Bước nhảy lên $k + 1$ cần $(k + 1)^2 - k^2 = 2k + 1$ đơn vị, và đó là $N/2$.

(c) Cái vòng có chu vi $Nd = 2\pi R$, với $d = \qty{0.140}{nm}$. Vậy năng lượng của bước nhảy là
$$ E = \frac{N}{2} \cdot \frac{h^2}{2mN^2d^2} = \frac{h^2}{4md^2N} , \qquad \lambda = \frac{hc}{E} = \frac{4mcd^2}{h}\,N = \qty{32.3}{nm} \times N . $$
Ta được 323 và $\qty{582}{nm}$. Với $N = 6$ công thức cho 194, không phải $\qty{212}{nm}$ như trong @ex:agm-benzene. Ở đó vòng tròn đi qua các đỉnh. Nó dài hơn một chút so với sáu cạnh thẳng cộng lại.

(d) Ánh sáng nhìn thấy bắt đầu ở gần $\qty{400}{nm}$, nên $N$ phải lớn hơn 12,4. Cái vòng đầu tiên có mức đầy là $N = 14$ với $\qty{452}{nm}$.

(e) Mô hình đúng về xu hướng và về độ lớn. Vòng lớn hơn hấp thụ sóng dài hơn, và vòng có 18 nguyên tử thì có màu. Nhưng các năng lượng không khớp. Mô hình cho $\qty{2.13}{eV}$, còn cái vòng hấp thụ ánh sáng ở 2,73 và $\qty{3.31}{eV}$. Mô hình có một vạch, còn cái vòng thật có một vạch yếu và một vạch mạnh. Cũng như ở benzen, các electron đẩy nhau, và bốn bước nhảy bằng nhau bị tách ra.
:::

::: answer exr:agm-test-functions
(a) $2\hbar^2$, $l = 1$. (b) $6\hbar^2$, $l = 2$. (c) $L^2$ không xác định. $\cos^2\theta = \frac13(3\cos^2\theta - 1) + \frac13$ là tổng của $l = 2$ và $l = 0$.
:::

::: solution exr:agm-test-functions
Không hàm nào phụ thuộc vào $\phi$, nên chỉ số hạng thứ nhất của toán tử có tác dụng.

(a) $\sin\theta$ nhân với đạo hàm là $-\sin^2\theta$. Đạo hàm của nó là $-2\sin\theta\cos\theta$. Chia cho $\sin\theta$ và nhân với $-\hbar^2$: $2\hbar^2\cos\theta$. Vậy $l(l + 1) = 2$.

(b) Đạo hàm là $-6\cos\theta\sin\theta$. Nhân với $\sin\theta$ ta được $-6\cos\theta\sin^2\theta$, có đạo hàm là $6\sin^3\theta - 12\cos^2\theta\sin\theta$. Chia cho $\sin\theta$ và dùng $\sin^2\theta = 1 - \cos^2\theta$: $6 - 18\cos^2\theta$. Nhân với $-\hbar^2$ ta được $6\hbar^2(3\cos^2\theta - 1)$. Vậy $l(l + 1) = 6$.

(c) Hằng số $-1$ trong (b) không cho gì cả, nên toán tử biến $\cos^2\theta$ thành $\frac13 \cdot 6\hbar^2(3\cos^2\theta - 1)$. Đây không phải là một bội số của nó. Phần $\frac13$ có $l = 0$, còn phần kia có $l = 2$.
:::

::: answer exr:agm-l-two
(a) $-4\hbar\sin\theta\cos\theta\,e^{i\phi}$, rồi $4\hbar^2(3\cos^2\theta - 1)$. (c) Ở $54{,}7°$ và $125{,}3°$. (d) 4 lần.
:::

::: solution exr:agm-l-two
(a) Với $\sin^2\theta\,e^{2i\phi}$, số hạng thứ nhất trong dấu ngoặc của @eq:agm-ladder-angles cho $-2\sin\theta\cos\theta$. Số hạng thứ hai cho $i \cdot \frac{\cos\theta}{\sin\theta} \cdot 2i\sin^2\theta = -2\sin\theta\cos\theta$. Cộng lại ta được $-4\hbar\sin\theta\cos\theta\,e^{i\phi}$. Ở bước tiếp theo, hãy cho $\hat{L}_-$ tác dụng lên $\sin\theta\cos\theta\,e^{i\phi}$:
$$ \hbar\,\bigl(-(\cos^2\theta - \sin^2\theta) - \cos^2\theta\bigr) = \hbar\,(1 - 3\cos^2\theta) . $$
Nhân với $-4\hbar$ ta được $4\hbar^2(3\cos^2\theta - 1)$.

(b) Đây là hàm của @exr:agm-test-functions (b), với $6\hbar^2 = 2 \times 3\,\hbar^2$.

(c) $\cos^2\theta = \frac13$ cho $\theta = 54{,}7°$ và $125{,}3°$. Đó là hai mặt nón quanh trục.

(d) Ở hai cực hàm là $3 - 1 = 2$, ở xích đạo là $-1$. Các bình phương là 4 và 1.
:::

::: hint exr:agm-square-angles
Đạo hàm của $\cot\theta$ là $-1/\sin^2\theta$, và $1 + \cot^2\theta = 1/\sin^2\theta$. Trong (b), hàm mà bạn bước xuống từ đó mang số $m_l + 1$.
:::

::: answer exr:agm-square-angles
(c) $\hat{L}^2\psi = \hbar^2\,\bigl(-\Theta'' - \cot\theta\,\Theta' + \frac{m_l^2}{\sin^2\theta}\,\Theta\bigr)\,e^{im_l\phi}$. (e) Bước (c). Ở đó bạn phải trừ đi $\hbar\hat{L}_z$.
:::

::: solution exr:agm-square-angles
(a) Đạo hàm theo $\phi$ cho thừa số $im_l$, và $i \cdot i = -1$. Thừa số $e^{i\phi}$ nâng con số lên một.

(b) Gọi dấu ngoặc là $\chi = \Theta' - m_l\cot\theta\,\Theta$. Trong $\hat{L}_-$, đạo hàm theo $\phi$ bây giờ cho thừa số $i(m_l + 1)$:
$$ \hat{L}_-\hat{L}_+\psi = \hbar^2\,\bigl(-\chi' - (m_l + 1)\cot\theta\,\chi\bigr)\,e^{im_l\phi} . $$
Thay $\chi$ vào. Các số hạng có $m_l\cot\theta\,\Theta'$ triệt tiêu, và bạn được
$$ \hbar^2\Bigl(-\Theta'' - \cot\theta\,\Theta' - \frac{m_l}{\sin^2\theta}\,\Theta + m_l(m_l + 1)\cot^2\theta\,\Theta\Bigr)\,e^{im_l\phi} . $$

(c) $\hat{L}_z^2 + \hbar\hat{L}_z$ thêm vào $\hbar^2m_l(m_l + 1)\,\Theta$. Với $1 + \cot^2\theta = 1/\sin^2\theta$, các số hạng cuối trở thành $\bigl(m_l(m_l + 1) - m_l\bigr)/\sin^2\theta = m_l^2/\sin^2\theta$.

(d) $\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\sin\theta\,\Theta' = \Theta'' + \cot\theta\,\Theta'$, và $\partial^2/\partial\phi^2$ cho $-m_l^2$.

(e) $\hat{L}_+\hat{L}_- = \hat{L}^2 - \hat{L}_z^2 + \hbar\hat{L}_z$. Vậy ở bước (c) bạn phải cộng $\hat{L}_z^2 - \hbar\hat{L}_z$. Nếu cộng tổng cũ, kết quả sẽ thừa ra $2m_l\hbar^2\,\Theta$.
:::

## Những bức hình trên quả cầu

::: answer exr:agm-read-balls
(a) A: $l = 2$, $|m_l| = 1$. B: $l = 3$, $|m_l| = 3$. C: $l = 3$, $|m_l| = 1$. D: $l = 4$, $|m_l| = 2$. (b) B và C. (c) $\sqrt6\,\hbar$, $\sqrt{12}\,\hbar$, $\sqrt{12}\,\hbar$, $\sqrt{20}\,\hbar$. (d) A và C.
:::

::: solution exr:agm-read-balls
(a) Các vòng tròn đi qua hai cực cho $|m_l|$. Các vòng tròn quanh trục cho phần còn lại, $l - |m_l|$. A có mỗi loại một vòng. B có ba vòng qua hai cực và không vòng nào quanh trục. C có một vòng qua hai cực và hai vòng quanh trục. D có hai và hai.

(b) Dấu là $(-1)^l$, nên nó đổi khi $l$ lẻ.

(c) Độ dài là $\sqrt{l(l + 1)}\,\hbar$.

(d) $l$ phải thay đổi một đơn vị. Vậy còn lại A với B hoặc C, và D với B hoặc C. Thừa số $\cos\theta$ không chứa $\phi$, nên sóng quanh trục giữ nguyên, và $m_l$ không đổi. Chỉ A và C có cùng $|m_l|$. Ánh sáng có điện trường dọc theo $x$ chứa thừa số $\sin\theta\cos\phi$, và nó làm $m_l$ thay đổi một đơn vị.
:::

::: answer exr:agm-six-products
(a) Cùng dấu, nên $l$ chẵn: 0 hoặc 2. (b) $\frac12\sin^2\theta\sin 2\phi$, với $L_z = \pm 2\hbar$, mỗi giá trị $\frac12$. (c) $x^2 + y^2 + z^2$. (d) Năm. (e) Mười tích: bảy trạng thái có $l = 3$ và ba trạng thái có $l = 1$.
:::

::: solution exr:agm-six-products
(a) Hai thừa số đều đổi dấu, nên tích không đổi dấu. Hai thừa số cho nhiều nhất $l = 2$.

(b) $\sin^2\theta\cos\phi\sin\phi = \frac12\sin^2\theta\sin 2\phi$. Hàm sin này gồm $e^{2i\phi}$ và $e^{-2i\phi}$ với hai phần bằng nhau.

(c) $(x^2 + y^2 + z^2)/r^2 = 1$. Đó là hàm hằng.

(d) Sáu hàm này độc lập với nhau. Một tổng của chúng có $l = 0$, nên còn lại năm cho $l = 2$. Đó chính là $2l + 1$. Các nhà hoá học dùng $xy$, $yz$, $zx$, $x^2 - y^2$ và $3z^2 - r^2$.

(e) Có mười tích: ba tích kiểu $x^3$, sáu tích kiểu $x^2y$, và $xyz$. Ở phía đối diện dấu đổi, nên $l$ là 3 hoặc 1. Tổng $x(x^2 + y^2 + z^2)$, và hai tổng như thế với $y$ và $z$ đứng trước, thật ra là $x$, $y$ và $z$ trá hình. Chúng có $l = 1$. Còn lại bảy, và $2 \times 3 + 1 = 7$.
:::

## Khoảng cách

::: answer exr:agm-round-one
(d) 4,4934 rồi 7,7253. (e) 2,046 và 6,047. Đó là 1p và 2p.
:::

::: solution exr:agm-round-one
(a) Viết $\rho = kr$. Đạo hàm bậc nhất của $\sin\rho/\rho$ là $\cos\rho/\rho - \sin\rho/\rho^2$. Đạo hàm bậc hai là $-\sin\rho/\rho - 2\cos\rho/\rho^2 + 2\sin\rho/\rho^3$. Đạo hàm bậc hai của $-\cos\rho$ là $\cos\rho$. Vậy
$$ u'' = k^2\left(\cos\rho - \frac{\sin\rho}{\rho} + \frac{2}{\rho^2}\Bigl(\frac{\sin\rho}{\rho} - \cos\rho\Bigr)\right) = -k^2u + \frac{2}{r^2}\,u . $$
Nhân với $-\hbar^2/2m$. Chuyển số hạng cuối sang vế kia thì nó thành hàng rào có $l(l + 1) = 2$, và còn lại $E = \hbar^2k^2/2m$.

(b) $\sin\rho/\rho \approx 1 - \rho^2/6$ và $\cos\rho \approx 1 - \rho^2/2$. Hiệu của chúng là $\rho^2/3$.

(c) $u(R) = 0$ nghĩa là $\sin kR = kR\cos kR$.

(d) Bắt đầu với 4,5. Các bước cho 4,4937; 4,4934 và 4,4934. Với nghiệm kế tiếp, hãy dùng $2\pi + \arctan kR$ và bắt đầu với 7,8. Nó cho 7,7265 và 7,7253.

(e) $(4{,}4934/\pi)^2 = 2{,}046$ và $(7{,}7253/\pi)^2 = 6{,}047$.
:::

::: answer exr:agm-ball-or-cube
(a) $1{,}612\,R$. (b) Quả cầu 1, hình lập phương 1,155. Quả cầu. (c) Quả cầu 2,046; hình lập phương 2,309; mỗi mức có ba trạng thái. (d) Không.
:::

::: solution exr:agm-ball-or-cube
(a) $a = (4\pi/3)^{1/3}R = 1{,}612\,R$.

(b) Với quả cầu, @eq:agm-round-zero cho 1. Với hình lập phương, $E = 3h^2/8ma^2$, và $3/1{,}612^2 = 1{,}155$. Sóng phải bằng không trên toàn bộ bức tường. Trong các hình có cùng thể tích, quả cầu có bề mặt nhỏ nhất, và nó không có góc nào làm sóng lịm đi. Vậy sóng có nhiều chỗ hơn và ít bị uốn cong hơn.

(c) Hình lập phương có $6/1{,}612^2 = 2{,}309$, với các trạng thái 211, 121 và 112. Quả cầu có 1p, cũng ba trạng thái. Trong cả hai hình, sóng có thêm một mặt nút phẳng, và mặt này có thể nằm theo ba hướng.

(d) Theo @eq:agm-count, số trạng thái dưới một năng lượng phụ thuộc vào thể tích. Vậy mức đầy cao nhất gần như bằng nhau. Phần chênh nhỏ còn lại đến từ bề mặt.
:::

::: answer exr:agm-sodium-clusters
(a) 2, 8, 18, 20, 34, 40, 58, 68, 90, 92. (b) Các bước nhảy lớn nhất đến sau 92, 58 và 8, rồi sau 34 và 2. (c) 8, 58 và 92 khớp tốt. 20 và 40 là các mức đầy, nhưng bước nhảy ở đó không phải là lớn nhất. Đáng lẽ phải thấy 34 nhưng không thấy. (d) Trạng thái có $l$ lớn. Khoảng cách nhỏ đi.
:::

::: solution exr:agm-sodium-clusters
(a) Một mức có chỗ cho $2(2l + 1)$ electron: 2, 6, 10, 14, 18 và 22 cho s, p, d, f, g và h. Hãy cộng chúng theo thứ tự trong hình.

(b) Theo đơn vị là mức thấp nhất, bước nhảy lớn nhất là 2,00 sau 92. Rồi đến 1,60 sau 58; 1,32 sau 8; 1,10 sau 34 và 1,05 sau 2. Sau 20 là 0,95, và sau 40 là 0,74. Ở một giọt có mức đầy, electron cuối cùng có năng lượng thấp. Thêm một nguyên tử nữa là thêm một electron phải lên cao hơn nhiều, và nó liên kết yếu hơn. Vì thế giọt ngừng lớn ở đó, hoặc trở lại kích thước này.

(c) Cả năm con số đo được đều là những mức đầy. Với một mô hình đơn giản như thế thì đó là nhiều. Nhưng thứ tự lớn nhỏ của các bước nhảy không đúng, và phép đo hoàn toàn không có 34.

(d) Hàng rào giữ các trạng thái có $l$ lớn ở xa tâm, nên chúng sống gần rìa. Ở đó, thế năng tăng từ từ nâng chúng lên. Các trạng thái có $l$ nhỏ và nhiều nút hơn thì hay ở phía trong hơn. Vậy 1f dời lên về phía 2p. Bước nhảy sau 34 co lại, còn bước nhảy sau 40 lớn lên. Cũng như thế, 1d dời lên về phía 2s, và 18 nhường chỗ cho 20. Trong một lò xo tròn, @exr:agm-spring-ball, hai mức của mỗi cặp ấy thậm chí có năng lượng bằng nhau.
:::

::: hint exr:agm-first-bound
Ở miệng hố, $u$ và $u'$ phải khớp với nhau (@sec:sst-finite-well). Với $l = 1$, hãy nhìn vào tích $r\,u$. Ở bên ngoài, độ dốc của nó bằng bao nhiêu? Khi $E = 0$, sóng ở bên trong có $K^2 = 2mU_0/\hbar^2$.
:::

::: answer exr:agm-first-bound
(a) Ở bên ngoài $u$ không đổi, và $KR = \pi/2$. (c) $KR = \pi$, nên $U_0 = \pi^2\hbar^2/2mR^2$. (d) Không. Muốn thế phải có $\qty{93}{MeV}$.
:::

::: solution exr:agm-first-bound
(a) Ở bên ngoài $u'' = 0$, nên $u$ là một đường thẳng. Trạng thái liên kết không được phép lớn dần, mà một đường thẳng đi xuống sẽ cắt số không rồi lớn dần ở phía bên kia. Vậy nó nằm ngang. Ở ngay dưới $E = 0$ thì nó giảm từ từ. Ở bên trong $u = \sin Kr$. Độ dốc của nó tại $R$ phải bằng không, và lần đầu tiên điều này xảy ra là ở $KR = \pi/2$. Vậy $U_0 = \hbar^2K^2/2m = \pi^2\hbar^2/8mR^2$.

(b) $(1/r)'' = 2/r^3$, và đó là $\frac{2}{r^2} \cdot \frac1r$. Thừa số 2 chính là $l(l + 1)$.

(c) Ở bên ngoài $r\,u$ không đổi, nên độ dốc của nó bằng không. Ở bên trong
$$ r\,u = \frac{\sin Kr}{K} - r\cos Kr , \qquad (r\,u)' = \cos Kr - \cos Kr + Kr\sin Kr = Kr\sin Kr . $$
Tại $R$, đại lượng này bằng không lần đầu tiên khi $KR = \pi$. Đó là hai lần giá trị ở (a), mà độ sâu tỉ lệ với bình phương của nó.

(d) Theo (a), độ sâu nhỏ nhất cho $l = 0$ là $\qty{23}{MeV}$. Với $l = 1$ nó là $4 \times 23{,}2 = \qty{93}{MeV}$. Cái hố chỉ có 34. Chưa ai tìm thấy một deuteron có $l = 1$.
:::

## Các phân tử

::: answer exr:agm-isotope
(a) 7,172 đơn vị. (b) $\qty{110.189}{GHz}$. (c) 7,200 đơn vị và $\qty{109.769}{GHz}$. (d) Ngắn hơn 0,005 %, hay $\qty{0.006}{pm}$. (e) Khoảng $\qty{13000}{km/s}$. Không.
:::

::: solution exr:agm-isotope
(a) $13{,}003 \times 15{,}995/28{,}998 = 7{,}172$.

(b) Tần số tỉ lệ với $1/\mu$. Vậy $\nu = 115{,}271 \times 6{,}856/7{,}172 = \qty{110.19}{GHz}$, hay 110,189 nếu các khối lượng có nhiều chữ số hơn.

(c) $12{,}000 \times 17{,}999/29{,}999 = 7{,}200$, và $115{,}271 \times 6{,}856/7{,}200 = \qty{109.77}{GHz}$.

(d) $\nu$ tỉ lệ với $1/(\mu r_0^2)$. Vạch đo được của ${}^{13}$CO cao hơn theo thừa số $110{,}201/110{,}189 = 1{,}00011$. Vậy $r_0$ nhỏ hơn một nửa mức ấy, tức là 0,005 %. Phân tử nặng hơn có bậc $\hbar\omega$ nhỏ hơn, và ở trạng thái thấp nhất nó nằm thấp hơn trong giếng. Phía ngoài của giếng rộng hơn. Vậy càng xuống dưới, khoảng cách trung bình càng ngắn đi một chút.

(e) Tần số thấp hơn một phần bằng $5{,}070/115{,}271 = 0{,}044$. Vậy quy tắc đơn giản cho chuyển động chậm cho 4,4 % tốc độ ánh sáng, khoảng $\qty{13000}{km/s}$. Quy tắc đầy đủ của thuyết tương đối cho 4,5 %. Các đám mây trong thiên hà của ta đi nhanh nhất cũng chỉ vài trăm kilômét mỗi giây. Ở đây không bao giờ nhầm được hai vạch. Với một thiên hà ở xa thì một vạch chưa đủ.
:::

::: answer exr:agm-two-clouds
(a) A: $\qty{12}{K}$. B: khoảng $\qty{40}{K}$. (b) $\qty{12}{K}$. (c) A: 5 %. B: khoảng 20 %. Các mức cao hơn thì tốt hơn. (d) 28 %.
:::

::: solution exr:agm-two-clouds
(a) Tỉ số là $p_2/p_1 = \frac53e^{-11{,}06/T}$, với $T$ tính bằng kelvin. Vậy $T = 11{,}06/\ln\frac{5p_1}{3p_2}$. Với A: $0{,}268/0{,}404 = 0{,}663$, và $11{,}06/0{,}921 = 12{,}0$. Với B: $0{,}223/0{,}177 = 1{,}26$, và $11{,}06/0{,}280 = 39{,}5$. Các con số trong hình đã làm tròn, nên 40 cũng khớp.

(b) $p_1/p_0 = 3e^{-5{,}53/T}$. $0{,}404/0{,}213 = 1{,}897$, nên $T = 5{,}53/\ln(3/1{,}897) = 12{,}1$.

(c) Sai 5 % ở tỉ số làm logarit thay đổi 0,05. Với A, đó là 0,05 trên 0,92. Với B, đó là 0,05 trên 0,28, và nhiệt độ có thể nằm từ 34 đến $\qty{48}{K}$. Ở đó, bậc giữa hai mức nhỏ so với $k_\mathrm{B}T$, nên tỉ số gần bằng $\frac53$ và hầu như không phụ thuộc vào $T$. Hãy lấy hai mức xa nhau hơn, chẳng hạn 2 và 6.

(d) $p_1/p_0 = 3e^{-5{,}53/2{,}73} = 0{,}395$ và $p_2/p_0 = 5e^{-16{,}6/2{,}73} = 0{,}011$. Vậy $p_1 = 0{,}395/1{,}406 = 0{,}28$. Ánh sáng yếu ớt của bầu trời giữ cho hơn một phần tư số phân tử luôn quay.
:::

## Những chùm hạt

::: answer exr:agm-three-magnets
(a) 0,5625; 0,375 và 0,0625. (b) $\frac38$, $\frac14$ và $\frac38$. (c) Mọi nguyên tử đều có $m_l = 1$. (d) 87 %. Chỉ một nam châm thì cho 25 %.
:::

::: solution exr:agm-three-magnets
(a) Đặt $\beta = 60°$ vào @eq:agm-tilted.

(b) Chùm giữa là quả tạ $p_{\mathbf{n}} = \sin 60°\,p_x + \cos 60°\,p_z$. Xác suất cho $m_l = 0$ là $\cos^2 60° = \frac14$. Phần có $p_x$ mang xác suất $\frac34$, và nó gồm $m_l = 1$ và $-1$ với hai phần bằng nhau. Nam châm thứ hai đã đặt một câu hỏi mới, và câu trả lời cho nó không tương thích với câu trả lời cũ. Trạng thái sau đó là một trạng thái mới và không còn nhớ chùm đầu tiên.

(c) Khi không ai nhìn, ba biên độ lại cộng thành trạng thái cũ. Đó là tổng trên một cơ sở đầy đủ. Vậy lần nào nam châm thứ ba cũng tìm thấy $m_l = 1$.

(d) Với mỗi nam châm, $P_+ = \cos^4 5° = 0{,}9849$. Chín cái cho $0{,}9849^9 = 0{,}87$. Một nam châm đặt ở $90°$ cho $\cos^4 45° = \frac14$. Bằng nhiều bước nhỏ, bạn quay được trạng thái theo mình mà hầu như không mất gì.
:::

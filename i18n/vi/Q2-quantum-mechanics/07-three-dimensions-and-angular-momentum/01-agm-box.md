---
title: Chiếc hộp có ba cạnh
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/01-agm-box.md
source_hash: "150d81b5"
translator: agent
reviewed_by: ""
---

Người ta có thể làm một tinh thể bán dẫn nhỏ đến mức cả chiều dài, chiều rộng và chiều cao của nó chỉ vài nanômét. Electron trong đó không có đường thẳng nào để chạy dọc theo, cũng không có lớp nào để trải ra. Nó bị nhốt ở cả sáu mặt. Đây là trường hợp ba chiều đơn giản nhất, và nó được ghép từ những phần bạn đã biết. Nhưng có một điều mới. Những trạng thái khác nhau có thể có cùng năng lượng, và từ nay trở đi đó sẽ là chuyện thường.

## Phương trình trong không gian

Trong không gian, hàm sóng phụ thuộc vào ba số, $\psi(x, y, z)$. Bình phương của nó là xác suất trên một đơn vị thể tích. Xác suất tìm thấy hạt trong một khối nhỏ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$ là
$$ \mathrm{d}P = |\psi(x, y, z)|^2\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z . $$ {#eq:agm-density}
Tất cả các khối cộng lại phải được 1. Vậy $|\psi|^2$ có đơn vị $1/\mathrm{m}^3$, chứ không phải $1/\mathrm{m}$ như trên đường thẳng.

Động lượng có ba thành phần, mỗi thành phần thuộc về phương của nó:
$$ \hat{p}_x = -i\hbar\,\frac{\partial}{\partial x} , \qquad \hat{p}_y = -i\hbar\,\frac{\partial}{\partial y} , \qquad \hat{p}_z = -i\hbar\,\frac{\partial}{\partial z} . $$ {#eq:agm-momenta}
Chữ $\partial$ tròn là kí hiệu của đạo hàm riêng. Với $\partial/\partial x$, bạn thay đổi $x$ và giữ nguyên $y$ và $z$ (math3:N2). Động năng là $(p_x^2 + p_y^2 + p_z^2)/2m$, nên phương trình cho một trạng thái có năng lượng xác định trở thành
$$ -\frac{\hbar^2}{2m}\left(\frac{\partial^2\psi}{\partial x^2} + \frac{\partial^2\psi}{\partial y^2} + \frac{\partial^2\psi}{\partial z^2}\right) + U(x, y, z)\,\psi = E\,\psi . $$ {#eq:agm-tise}

Nó trông khó hơn @eq:sst-tise, và nói chung thì đúng là khó hơn. Riêng với chiếc hộp, nó rã ra thành ba mảnh dễ.

## Mỗi phương một sóng

Lấy một chiếc hộp có các cạnh $a$, $b$ và $c$. Bên trong hộp $U = 0$, còn ở các vách $\psi = 0$. Nếu hạt là một viên bi nhỏ, chuyển động theo $x$ của nó chẳng bận tâm gì đến chuyển động theo $y$. Vậy hãy thử một hàm sóng dạng tích, mỗi phương một thừa số.

::: derivation der:agm-product (Chiếc hộp tách ra)
Đặt $\psi = X(x)\,Y(y)\,Z(z)$ vào @eq:agm-tise. Đạo hàm theo $x$ chỉ tác dụng lên $X$, hai thừa số kia đứng yên. Chia cả phương trình cho $XYZ$:
$$ -\frac{\hbar^2}{2m}\frac{X''}{X} - \frac{\hbar^2}{2m}\frac{Y''}{Y} - \frac{\hbar^2}{2m}\frac{Z''}{Z} = E . $$
Số hạng thứ nhất chỉ phụ thuộc $x$, số hạng thứ hai chỉ phụ thuộc $y$, số hạng thứ ba chỉ phụ thuộc $z$. Bây giờ hãy đi dọc theo $x$ và giữ nguyên $y$ và $z$. Số hạng thứ hai và thứ ba không đổi, $E$ cũng không đổi. Vậy số hạng thứ nhất cũng không thể đổi. Nó là một hằng số, và ta gọi nó là $E_x$. Hai số hạng kia cũng thế, và $E = E_x + E_y + E_z$.

Phần còn lại cho $X$ là $-\frac{\hbar^2}{2m}X'' = E_x X$, với $X = 0$ tại $x = 0$ và $x = a$. Đây là chiếc hộp của @eq:sst-box. Các nghiệm của nó là $\sin(n_1\pi x/a)$ với $E_x = h^2n_1^2/(8ma^2)$ và $n_1 = 1, 2, 3, \dots$
:::

Vậy một trạng thái của hộp có tên là ba số nguyên dương:
$$ \psi = \sqrt{\frac{8}{abc}}\,\sin\frac{n_1\pi x}{a}\,\sin\frac{n_2\pi y}{b}\,\sin\frac{n_3\pi z}{c} , \qquad E = \frac{h^2}{8m}\left(\frac{n_1^2}{a^2} + \frac{n_2^2}{b^2} + \frac{n_3^2}{c^2}\right) . $$ {#eq:agm-box}
Thừa số đứng trước là tích của ba thừa số $\sqrt{2/a}$, $\sqrt{2/b}$ và $\sqrt{2/c}$. Không số nào trong ba số được bằng không, vì khi ấy sóng sẽ bằng không ở mọi nơi.

Không phải hàm sóng nào trong hộp cũng là một tích. Nhưng hàm nào cũng là tổng của những tích như thế, giống như ở @eq:sst-sum. Vậy ta không bỏ sót trạng thái nào.

## Hình lập phương: các trạng thái chung một mức

Bây giờ cho ba cạnh bằng nhau, $a = b = c$. Khi ấy chỉ còn tổng của ba bình phương là quan trọng:
$$ E = \varepsilon_0\,\bigl(n_1^2 + n_2^2 + n_3^2\bigr) , \qquad \varepsilon_0 = \frac{h^2}{8ma^2} . $$ {#eq:agm-cube}

::: example ex:agm-cube-levels (Năm mức đầu của hình lập phương)
Một electron ở trong hình lập phương có cạnh $\qty{1.00}{nm}$. Hãy tìm năm mức đầu tiên và số trạng thái của mỗi mức.

*Đơn vị.* $\varepsilon_0 = h^2/(8ma^2) = \qty{0.376}{eV}$, như với chiếc hộp trên đường thẳng.

*Các tổng.* Tổng nhỏ nhất là $1 + 1 + 1 = 3$. Tiếp theo là một số 2 và hai số 1, $4 + 1 + 1 = 6$. Số 2 có thể đứng ở ba chỗ. Cứ thế mà đi tiếp:

| Tổng | Các số | Số trạng thái | Năng lượng, tính bằng eV |
| --- | --- | --- | --- |
| 3 | 111 | 1 | 1,13 |
| 6 | 211, 121, 112 | 3 | 2,26 |
| 9 | 221, 212, 122 | 3 | 3,38 |
| 11 | 311, 131, 113 | 3 | 4,14 |
| 12 | 222 | 1 | 4,51 |

*Ánh sáng.* Để nâng electron từ mức thấp nhất lên mức thứ hai, photon cần có $3\varepsilon_0 = \qty{1.13}{eV}$. Bước sóng của nó là $\qty{1.10}{\micro m}$, thuộc vùng hồng ngoại.
:::

Ba trạng thái 211, 121 và 112 có cùng năng lượng, nhưng chúng không phải là một trạng thái. @fig:agm-cube-states vẽ hai trong số đó. Ở trạng thái này electron nằm bên trái hoặc bên phải, ở trạng thái kia nó nằm phía trước hoặc phía sau.

::: figure fig:agm-cube-states {fig=q2-07-cube-states width=1}
Một electron trong hình lập phương, nhìn từ trên xuống. Độ đậm là mật độ trong mặt phẳng ở giữa, còn các dấu là dấu của hàm sóng. (a) Trạng thái 211. (b) Trạng thái 121. (c) Tổng của chúng chia cho $\sqrt2$. Cả ba có cùng năng lượng.
:::

Hình (c) vẽ trạng thái thứ ba, là tổng của hai trạng thái đầu. Theo @eq:agm-tise, tổng của hai nghiệm có cùng $E$ lại là một nghiệm với chính $E$ ấy. Vậy có vô số trạng thái mang năng lượng này. Nhưng tất cả đều được ghép từ ba trạng thái. Để đếm, ta hỏi cần bao nhiêu trạng thái để mọi trạng thái khác là tổng của chúng. Con số ấy gọi là **độ suy biến** của mức. Một mức gọi là *suy biến* nếu con số ấy lớn hơn một. Từ này nghe như một căn bệnh, nhưng nó chẳng có ý gì xấu.

Điều này thay đổi cách ta gọi tên các trạng thái. Trên đường thẳng, năng lượng là tên của một trạng thái trong giếng. Bây giờ một phép đo năng lượng có thể cho $\qty{2.26}{eV}$ mà bạn vẫn chưa biết trạng thái là gì. Bạn cần thêm tên, giống như với bốn cái giếng ở @fig:cmt-labels.

## Vì sao các trạng thái chung một mức

Ba trạng thái có cùng năng lượng có phải là tình cờ không? Hãy lấy trạng thái 211 và xoay hình lập phương một phần tư vòng quanh trục $z$. Hình lập phương trông như cũ, nên về năng lượng không thể có gì thay đổi. Nhưng trạng thái đã thành 121. Nếu một phép quay để chiếc hộp y nguyên mà lại biến trạng thái này thành trạng thái kia, thì hai trạng thái ấy phải có cùng năng lượng.

Vậy việc chung mức đến từ tính đối xứng của chiếc hộp. Hãy làm hỏng tính đối xứng, và các mức phải tách ra. @fig:agm-cube-levels cho thấy điều gì xảy ra khi một cạnh dài thêm 20 %.

::: figure fig:agm-cube-levels {fig=q2-07-cube-levels width=1}
Các mức đầu tiên của một electron trong hình lập phương cạnh $\qty{1}{nm}$, và trong chiếc hộp có cạnh theo $z$ dài $\qty{1.2}{nm}$. Các vạch ngắn ở mỗi mức là các trạng thái của nó. Các con số là $n_1n_2n_3$.
:::

Cạnh dài hơn làm cho các sóng theo $z$ dài ra, và mọi năng lượng đều giảm. Trạng thái 112 được lợi nhiều nhất, vì phần lớn năng lượng của nó nằm trong chuyển động theo $z$. Nó xuống đến $\qty{1.80}{eV}$, còn hai trạng thái kia vẫn ở cùng nhau tại $\qty{2.14}{eV}$. Hình lập phương đã mất một phần tính đối xứng, không mất hết. Bạn vẫn đổi chỗ $x$ và $y$ được.

Lập luận này dùng được theo cả hai chiều. Nếu bạn ép một tinh thể từ một phía và một vạch phổ tách thành hai, thì một tính đối xứng đã bị phá. Nếu bạn thấy các mức có chung năng lượng, hãy tìm một tính đối xứng đứng sau nó. Trong các mục tới, đó là tính đối xứng lớn nhất có thể có, vì một phân tử trong không gian trống có thể quay quanh trục nào cũng được.

Ở đây cần một lời nhắc nhỏ. Các số 333 và 511 đều có tổng 27, mà không phép quay nào của hình lập phương biến trạng thái này thành trạng thái kia. Ở đây các số nguyên đã tình cờ gặp nhau. Có những cặp như vậy, nhưng bạn không thể trông chờ vào chúng.

## Đếm nhiều trạng thái

Dưới một năng lượng nào đó, electron có bao nhiêu trạng thái? Với vài mức đầu, bạn có thể lập danh sách. Với một hạt kim loại, bạn cần một cách hay hơn.

Hãy vẽ mỗi trạng thái thành một chấm. Ba số của nó là vị trí của nó trong một không gian có các trục $n_1$, $n_2$ và $n_3$, @fig:agm-dots. Theo @eq:agm-cube, năng lượng chỉ phụ thuộc vào khoảng cách từ chấm đến góc. Mọi trạng thái có năng lượng dưới $E$ đều nằm trong một quả cầu bán kính
$$ R = \sqrt{E/\varepsilon_0} . $$

::: figure fig:agm-dots {fig=q2-07-dots width=1}
Đếm trạng thái. (a) Các chấm của lớp $n_3 = 1$. Mỗi chấm có một ô vuông của riêng nó. Cung tròn là năng lượng $100\,\varepsilon_0$, và các chấm đỏ nằm dưới năng lượng ấy. (b) Số trạng thái của cả hình lập phương có năng lượng dưới $R^2\varepsilon_0$: đường bậc thang là số đếm chính xác, đường cong là $\pi R^3/6$.
:::

::: derivation der:agm-count (Số trạng thái dưới một năng lượng)
Cho mỗi chấm một hình lập phương nhỏ có cạnh 1. Các hình lập phương ấy lấp kín không gian, nên số chấm gần bằng thể tích. Ba số đều dương. Vì vậy ta không cần cả quả cầu mà chỉ cần một trong tám phần của nó:
$$ N \approx \frac18 \cdot \frac{4\pi}{3}R^3 = \frac{\pi}{6}\,R^3 . $$ {#eq:agm-count}
Với $R^2 = 8ma^2E/h^2$ và thể tích $V = a^3$, ta được
$$ N \approx \frac{\pi}{6}\,V\left(\frac{8mE}{h^2}\right)^{3/2} . $$ {#eq:agm-count-volume}
:::

Với $R = 10$, công thức cho 524, còn đếm chính xác thì được 410. Sai số nằm ở ba mặt phẳng, nơi quả cầu cắt ngang nhiều hình lập phương nhỏ. Với $R = 30$ sai số chỉ còn 8 %, và nó giảm như $1/R$. Trong một mẩu vật chất bình thường, $R$ lớn đến mức bạn có thể quên nó đi.

::: example ex:agm-one-centimetre (Electron trong hình lập phương một xentimét)
Trong một hình lập phương rỗng cạnh $\qty{1}{cm}$, electron có bao nhiêu trạng thái dưới $\qty{1}{eV}$?

*Đơn vị năng lượng.* Cạnh dài gấp $10^7$ lần cạnh trong @ex:agm-cube-levels, nên $\varepsilon_0 = \qty{3.76e-15}{eV}$.

*Bán kính.* $R = \sqrt{1/(3{,}76 \times 10^{-15})} = 1{,}63 \times 10^7$.

*Số trạng thái.* $N = \frac{\pi}{6}R^3 = 2{,}3 \times 10^{21}$.

*Khoảng cách.* Nếu chúng trải đều, hai trạng thái cạnh nhau sẽ cách nhau $\qty{4e-22}{eV}$. Không dụng cụ nào thấy được khoảng ấy. Các mức vẫn ở đó, nhưng trông chúng như một dải liên tục.
:::

Hãy nhìn lại @eq:agm-count-volume. Cạnh $a$ đã biến mất, chỉ còn thể tích. Khi các số lớn, ngay cả hình dạng của chiếc hộp cũng không quan trọng. Electron còn có một tính chất nữa là spin, và nó làm số trạng thái tăng gấp đôi. Bạn sẽ gặp nó ở Chương 9.

::: check chk:agm-box
1. Những trạng thái nào của hình lập phương có tổng 14? Độ suy biến của mức này là bao nhiêu?
2. Một chiếc hộp có đáy vuông và chiều cao khác cạnh đáy. Các trạng thái 123 và 213 có thể có năng lượng khác nhau không? Còn 123 và 132?
3. Bạn làm cả ba cạnh của hình lập phương dài gấp đôi. $\varepsilon_0$ thay đổi thế nào, và số trạng thái dưới $\qty{1}{eV}$ thay đổi thế nào?
:::

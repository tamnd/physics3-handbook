---
title: Giá trị trung bình và một sự cân bằng
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/07-hyd-means.md
source_hash: "2c022688"
translator: agent
reviewed_by: ""
---

Trạng thái cơ bản có năng lượng $-\qty{13.6}{eV}$. Đó là tổng của hai phần, năng lượng của lực hút và năng lượng của chuyển động. Tổng ấy chia ra như thế nào? Có một quy tắc cho việc này, và nó đúng với mọi trạng thái của nguyên tử. Bạn không cần hàm sóng nào để tìm ra nó.

## Trung bình của một chia r

Thế năng của electron là $-e^2/4\pi\varepsilon_0r$, tức là $-2/\rho$ theo đơn vị $E_\mathrm{R}$. Người ta gặp electron ở nhiều khoảng cách, nên ta cần trung bình của $1/\rho$.

::: example ex:hyd-one-over (Hai số trung bình không khớp nhau)
Ở trạng thái cơ bản, khoảng cách trung bình là $1{,}5\,a$. Vậy trung bình của $1/r$ có phải là $1/(1{,}5\,a)$ không?

*Tính.* Dùng @eq:hyd-shell theo đơn vị $a$,
$$ \langle 1/\rho\rangle = \int_0^\infty \frac1\rho\;4\rho^2e^{-2\rho}\,\mathrm{d}\rho = 4\int_0^\infty \rho\,e^{-2\rho}\,\mathrm{d}\rho = 4 \times \frac14 = 1 . $$
Vậy trung bình của $1/r$ là $1/a$, gấp rưỡi $1/(1{,}5\,a)$.

*Vì sao.* Hãy lấy hai phép đo, ở $0{,}5\,a$ và ở $2{,}5\,a$. Khoảng cách trung bình là $1{,}5\,a$. Trung bình của $1/\rho$ là $\frac12(2 + 0{,}4) = 1{,}2$. Những lần electron ở gần proton có trọng lượng lớn hơn nhiều trong trung bình của $1/r$.

*Năng lượng.* Thế năng trung bình là $-2E_\mathrm{R} = -\qty{27.2}{eV}$. Tổng là $-\qty{13.6}{eV}$, nên động năng trung bình là $+\qty{13.6}{eV}$.
:::

Vậy bạn không được đặt khoảng cách trung bình vào công thức năng lượng. Năng lượng có số trung bình riêng của nó. Và hãy nhìn kết quả: lực hút cho gấp đôi năng lượng toàn phần, còn chuyển động trả lại một nửa. Trên các đường tròn của Bohr cũng đúng như thế (@exr:bhr-virial). Điều này có đúng với mọi trạng thái không?

## Sự cân bằng

Hãy lấy một trạng thái bất kì có năng lượng xác định rồi kéo giãn đám mây của nó theo thừa số $b$, như ở @fig:hyd-size. Mọi sóng dài ra $b$ lần, và mọi khoảng cách cũng thế.

::: derivation der:hyd-balance (Lực hút và chuyển động chia nhau năng lượng thế nào)
*Kéo giãn.* Động năng có bình phương bước sóng ở mẫu số. Vậy giá trị trung bình $\langle T\rangle$ của nó thành $\langle T\rangle/b^2$. Thế năng biến đổi như $1/r$, nên giá trị trung bình $\langle U\rangle$ của nó thành $\langle U\rangle/b$. Năng lượng toàn phần là
$$ E(b) = \frac{\langle T\rangle}{b^2} + \frac{\langle U\rangle}{b} . $$

*Kéo giãn một chút thì không đổi gì.* Với $b = 1 + s$ và $s$ nhỏ, hàm sóng thành $\psi + s\,\chi$, trong đó $\chi$ là một hàm nào đó. Khi ấy năng lượng trung bình thay đổi $2s\,\mathrm{Re}\,\langle\chi|\hat{H}\psi\rangle$, không kể các số hạng có $s^2$. Nhưng $\hat{H}\psi = E\psi$, nên lượng này là $2sE\,\mathrm{Re}\,\langle\chi|\psi\rangle$. Chuẩn của trạng thái đã kéo giãn vẫn bằng 1, nên $\mathrm{Re}\,\langle\chi|\psi\rangle = 0$. Vậy độ đổi bậc nhất của năng lượng bằng không.

*Kết quả.* Độ dốc của $E(b)$ tại $b = 1$ bằng không:
$$ -2\langle T\rangle - \langle U\rangle = 0 , \qquad \langle U\rangle = -2\langle T\rangle . $$ {#eq:hyd-balance}
:::

Cùng với $\langle T\rangle + \langle U\rangle = E_n$, bạn có cả hai phần:
$$ \langle T\rangle = -E_n = \frac{E_\mathrm{R}}{n^2} , \qquad \langle U\rangle = 2E_n = -\frac{2E_\mathrm{R}}{n^2} . $$ {#eq:hyd-parts}
Và vì $\langle U\rangle = -2E_\mathrm{R}\,\langle1/\rho\rangle$, trung bình của $1/\rho$ là $1/n^2$ ở mọi trạng thái, bất kể $l$ là bao nhiêu. Còn khoảng cách trung bình thì phụ thuộc $l$. Vì thế 3s, 3p và 3d có thể to nhỏ khác nhau mà vẫn cùng năng lượng.

Bạn đã gặp loại cân bằng này rồi. Một vệ tinh bị không khí loãng cản lại thì hạ thấp xuống và chạy nhanh lên (@eq:orbit-energy-axis). Cũng vậy, một electron rơi từ $n = 2$ xuống $n = 1$ mất $\qty{20.4}{eV}$ thế năng. Một nửa, $\qty{10.2}{eV}$, đi vào chuyển động của nó. Nửa kia rời nguyên tử dưới dạng một photon.

::: figure fig:hyd-balance {fig=q2-08-balance width=1}
(a) Động năng trung bình, thế năng trung bình và tổng của chúng cho ba mức đầu tiên. (b) Động năng chia cho chuyển động ra vào và chuyển động quanh proton như thế nào, với sáu trạng thái.
:::

## Nhanh chừng nào?

Động năng trung bình cũng cho một tốc độ. Với trạng thái cơ bản, hãy đặt $\frac12\mu v^2 = \qty{13.6}{eV}$. Kết quả là $v = \qty{2.19e6}{m/s}$. Đây là tốc độ của Bohr trên đường tròn thứ nhất (@eq:bhr-speed), và nó bằng $\alpha c = c/137$. Ở đây nó không phải là tốc độ trên một đường đi. Nó là căn của trung bình của $v^2$ qua nhiều phép đo động lượng. Ở Mục 9, bạn sẽ thấy người ta làm các phép đo ấy ra sao.

Tỉ số $v/c$ nhỏ, và bình phương của nó chỉ là $5{,}3 \times 10^{-5}$. Từ đầu đến giờ ta vẫn dùng động năng của Newton. Vậy các mức của ta phải sai chừng một phần $10^5$. Mục 10 đi tìm sai lệch này trong các vạch đã đo.

## Ra vào, hay đi quanh?

Với $l = 0$, electron không đi quanh proton. Vậy toàn bộ động năng của nó nằm trong chuyển động ra vào. Với $l \ge 1$, một phần thuộc về chuyển động đi quanh. Phần này là trung bình của quả đồi, $l(l + 1)\langle1/\rho^2\rangle$ theo đơn vị $E_\mathrm{R}$. Để có nó, bạn cần thêm một giá trị trung bình nữa.

::: derivation der:hyd-one-over-square (Trung bình của một chia r bình phương)
*Một số hạng nhỏ thêm vào.* Hãy cộng $-\beta/\rho^2$ vào năng lượng như ở @der:hyd-defect, nhưng với $\beta$ rất nhỏ. Hàm sóng thay đổi một chút. Theo lập luận của @der:hyd-balance, một thay đổi như thế không ảnh hưởng đến năng lượng trung bình ở bậc nhất. Vậy mức dời đi đúng bằng giá trị trung bình của số hạng mới, $-\beta\,\langle1/\rho^2\rangle$.

*Câu trả lời chính xác.* Theo @eq:hyd-defect, mức là $-1/(n - \delta)^2$. Với $\delta$ rất nhỏ, nó là $-1/n^2 - 2\delta/n^3$, và $\delta = \beta/(2l + 1)$.

*So sánh.* Hai độ dời phải bằng nhau:
$$ \langle1/\rho^2\rangle = \frac{2}{n^3\,(2l + 1)} . $$ {#eq:hyd-one-over-square}
:::

Với 2p, số này là $\frac1{12}$, và quả đồi cho $2 \times \frac1{12} = \frac16$. Toàn bộ động năng là $\frac14$. Vậy hai phần ba của nó nằm trong chuyển động quanh proton. Với 3p thì là 44 phần trăm, với 3d là 80 phần trăm, @fig:hyd-balance (b). Với $l$ lớn nhất của một mức, $l = n - 1$, tỉ lệ này là
$$ \frac{2(n - 1)}{2n - 1} . $$ {#eq:hyd-around}
Nó bằng 0 với $n = 1$, bằng 95 phần trăm với $n = 10$, và càng lúc càng gần 1. Vậy với $n$ lớn, các trạng thái có $l$ lớn nhất hầu như chỉ đi quanh. Chúng là các đường tròn của Bohr. Bức tranh của ông kém nhất ở trạng thái cơ bản, dù chính ở đó các con số của ông trở nên nổi tiếng. Nó tốt nhất ở những nguyên tử khổng lồ của mục sau.

::: check chk:hyd-means
1. Động năng trung bình và thế năng trung bình của trạng thái 3d là bao nhiêu electronvôn?
2. Một electron rơi từ $n = 3$ xuống $n = 2$. Tính trung bình thì nó nhanh lên hay chậm đi? Photon nhận được bao nhiêu năng lượng?
3. Trạng thái 2s và 2p có cùng trung bình của $1/r$. Trạng thái nào có trung bình của $1/r^2$ lớn hơn? Hãy dựa vào @fig:hyd-shells để nêu lí do, không dùng công thức.
:::

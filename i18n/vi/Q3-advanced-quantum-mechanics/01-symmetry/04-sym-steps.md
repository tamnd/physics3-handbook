---
title: Từ bước nhỏ đến bước lớn
source: content/Q3-advanced-quantum-mechanics/01-symmetry/04-sym-steps.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Bạn dời được một trạng thái đi một mét, một milimét hay một phần tỉ milimét. Một cái gương thì khác. Hoặc có nó, hoặc không. Mục này nói về những phép biến đổi có thể lớn nhỏ tuỳ ý. Chúng có một tính chất tuyệt vời: biết bước nhỏ nhất là biết tất cả. Và bước nhỏ nhất chứa một đại lượng mà bạn đo được.

## Bước nhỏ nhất

Hãy lấy một họ biến đổi $\hat{U}(s)$, trong đó số $s$ cho biết độ lớn của bước: độ dài của một phép dời, góc của một phép quay, thời gian của một lần chờ. Với $s = 0$ không có gì xảy ra, và hai bước liên tiếp là một bước có độ lớn bằng tổng. Một phép biến đổi như thế có một nửa của nó, nên $\hat{U}(s)$ là unita. Với $s$ rất nhỏ, nó khác 1 một lượng rất nhỏ, tỉ lệ với $s$. Ta viết điều đó thành
$$ \hat{U}(s) \approx 1 - \frac{i}{\hbar}\,s\,\hat{G} . $$ {#eq:sym-small}
Toán tử $\hat{G}$ cho biết các trạng thái bắt đầu thay đổi theo cách nào. Nó là **phần tử sinh của phép đối xứng** trong họ ấy, gọi tắt là phần tử sinh. Thừa số $-i/\hbar$ chỉ là một thói quen, nhưng là một thói quen khôn ngoan, như bạn thấy ngay sau đây.

::: derivation der:sym-generator (Phần tử sinh là một đại lượng quan sát được)
$\hat{U}(s)$ là unita, nên $\hat{U}^\dagger\hat{U} = 1$. Hãy đặt bước nhỏ vào. Trong $\hat{U}^\dagger$, chữ $i$ nhận dấu sao của nó:
$$ \Bigl(1 + \frac{i}{\hbar}\,s\,\hat{G}^\dagger\Bigr)\Bigl(1 - \frac{i}{\hbar}\,s\,\hat{G}\Bigr) = 1 + \frac{i}{\hbar}\,s\,\bigl(\hat{G}^\dagger - \hat{G}\bigr) + \ldots $$
Các dấu chấm thay cho một số hạng có $s^2$, nhỏ hơn rất nhiều khi $s$ rất nhỏ. Tổng phải bằng 1. Vậy ngoặc bằng không:
$$ \hat{G}^\dagger = \hat{G} . $$ {#eq:sym-hermitian}
:::

Vậy $\hat{G}$ là Hermite, và nó ứng với một đại lượng có giá trị thực. Mỗi họ biến đổi đều giấu trong nó một thứ đo được. Bạn đã gặp ba cặp như thế. Một phép dời nhỏ chứa động lượng (@eq:cmt-small-move), và một phép quay nhỏ chứa mômen động lượng (@eq:agm-small-turn). Một lần chờ ngắn chứa năng lượng, vì đó chính là phương trình Schrödinger. @tbl:sym-generators tập hợp cả ba. Trong @eq:sym-small có $\hbar$ để phần tử sinh mang đơn vị quen thuộc của nó. Tích của $s$ và $G$ luôn có đơn vị của $\hbar$.

| Phép biến đổi | Độ lớn $s$ | Phần tử sinh | Toán tử |
| --- | --- | --- | --- |
| dời dọc theo $x$ | độ dài $b$ | động lượng $\hat{p}$ | $\hat{T}(b) = e^{-ib\hat{p}/\hbar}$ |
| quay quanh $z$ | góc $\alpha$ | mômen động lượng $\hat{L}_z$, với spin là $\hat{S}_z$ | $e^{-i\alpha\hat{L}_z/\hbar}$, $e^{-i\alpha\hat{S}_z/\hbar}$ |
| chờ | thời gian $t$ | năng lượng $\hat{H}$ | $\hat{U}(t) = e^{-it\hat{H}/\hbar}$ |

: Ba họ biến đổi và phần tử sinh của chúng. {#tbl:sym-generators}

## Nhiều bước nhỏ

Bây giờ hãy đi một quãng dài bằng $N$ bước, mỗi bước có độ lớn $s/N$. Bước nhỏ được dùng $N$ lần:
$$ \hat{U}(s) \approx \Bigl(1 - \frac{i}{\hbar}\,\frac{s}{N}\,\hat{G}\Bigr)^N . $$
Cho nó tác dụng lên một trạng thái mà trong đó $G$ có giá trị xác định $g$. Khi ấy toán tử là một con số, và ta vẽ được nó. Với $\theta = sg/\hbar$, mỗi bước nhân với $1 - i\theta/N$. Trên trang giấy, đó là một bước nhỏ vuông góc với kim, @fig:sym-steps. Một bước duy nhất đi ra rất xa đường tròn. Càng nhiều bước, đường đi càng ôm sát đường tròn, và ở giới hạn, kim đã quay đi góc $\theta$ mà vẫn giữ nguyên độ dài. Con số ấy là $e^{-i\theta}$. Điều này đúng với mọi giá trị $g$, nên nó đúng với toán tử:
$$ \hat{U}(s) = e^{-is\hat{G}/\hbar} . $$ {#eq:sym-finite}

::: figure fig:sym-steps {fig=q3-01-steps width=0.8}
Một phần tư vòng quay bằng những bước nhỏ, với $\theta = 90°$. Các đường đi cho thấy đầu kim sau mỗi bước, khi có 1, 3 và 10 bước. Lúc cuối, kim dài gấp 1,86 lần, 1,44 lần và 1,13 lần lúc đầu. Cung tròn mảnh là giới hạn khi có rất nhiều bước.
:::

Hàm mũ của một toán tử được định nghĩa qua các giá trị của toán tử, như trong @eq:brk-function. Bạn cũng dùng được chuỗi
$$ e^{-is\hat{G}/\hbar} = 1 - \frac{is}{\hbar}\,\hat{G} + \frac{1}{2}\Bigl(\frac{is}{\hbar}\Bigr)^2\hat{G}^2 - \ldots $$ {#eq:sym-series}
Với phép dời, đây là một người quen cũ. Với $\hat{p} = -i\hbar\,\mathrm{d}/\mathrm{d}x$, chuỗi trở thành $\psi(x) - b\,\psi'(x) + \frac12b^2\,\psi''(x) - \ldots$, và đó là chuỗi Taylor của $\psi(x - b)$.

::: example ex:sym-gaussian (Một phép dời lớn từ các đạo hàm)
Hãy dời hình chuông $\psi(x) = e^{-x^2/2}$ sang phải một đoạn $b = 1$, mà chỉ dùng các đạo hàm của nó. Chuỗi có tìm ra giá trị mới tại $x = 0$ không?

*Điều chờ đợi.* Hình chuông đã dời là $e^{-(x-1)^2/2}$. Tại $x = 0$, nó có giá trị $e^{-1/2} = 0{,}6065$.

*Các đạo hàm.* Tại $x = 0$, hình chuông có giá trị 1. Các đạo hàm bậc hai, bậc bốn và bậc sáu của nó ở đó là $-1$, $3$ và $-15$. Các đạo hàm bậc lẻ bằng không.

*Lấy tổng.* Các số hạng là
$$ 1 - \frac12 + \frac{3}{24} - \frac{15}{720} + \ldots = 1 - 0.5 + 0.125 - 0.0208 + \ldots $$
Tổng sau mỗi số hạng lần lượt là 1; 0,5; 0,625 và 0,6042. Số hạng tiếp theo đưa nó đến 0,6068.

*Đọc kết quả.* Hình chuông biết các đạo hàm của nó tại một điểm, và từ đó toán tử tìm ra hình chuông ở một chỗ khác. @fig:sym-push cho thấy cả đường cong. Gần giữa hình chuông, vài số hạng đã đủ tốt, còn ở hai bên sườn thì cần nhiều số hạng hơn.
:::

::: figure fig:sym-push {fig=q3-01-push width=1}
Một phép dời dựng từ các đạo hàm. Hình chuông tô màu là lúc đầu, và hình chuông đứt nét là hình đã dời, với $b = 1$. (a) Một bước nhỏ bị kéo quá xa: chỉ riêng tổng $\psi - b\,\psi'$. (b) Chuỗi với mọi số hạng đến $b^2$ (đường mảnh) và đến $b^6$ (đường đậm).
:::

## Đại lượng được bảo toàn

Cho đến giờ ta mới dùng phép thử thứ nhất. Bây giờ hãy cho phép biến đổi vượt qua cả phép thử thứ hai. Theo @eq:sym-test-two, biến đổi trước hay chờ trước cũng như nhau. Vậy $\hat{U}(s)$ giao hoán với toán tử của việc chờ, với mọi thời gian $t$. Hãy lấy một thời gian rất ngắn, và bạn thấy nó giao hoán với $\hat{H}$.

::: derivation der:sym-conserved (Đối xứng và bảo toàn là cùng một khẳng định)
*Từ đối xứng đến đại lượng.* $\hat{U}(s)$ giao hoán với $\hat{H}$ với mọi $s$. Hãy lấy $s$ rất nhỏ. Số 1 trong @eq:sym-small giao hoán với mọi thứ, nên $\hat{G}$ phải giao hoán với $\hat{H}$. Theo @eq:cmt-rate, trung bình của $G$ không đổi ở mọi trạng thái, và theo @sec:cmt-conserved, xác suất của từng giá trị của nó cũng không đổi.

*Từ đại lượng đến đối xứng.* Cho $\hat{G}$ giao hoán với $\hat{H}$. Khi ấy mỗi số hạng của chuỗi @eq:sym-series giao hoán với $\hat{H}$, và cả $\hat{U}(s)$ cũng thế.
:::

Nói gọn lại:
$$ \hat{U}(s)\,\hat{H} = \hat{H}\,\hat{U}(s) \;\text{ với mọi } s \qquad \Longleftrightarrow \qquad [\hat{G}, \hat{H}] = 0 . $$ {#eq:sym-noether}
Trong cơ học cổ điển, đi từ một đối xứng đến một đại lượng bảo toàn phải tốn chút công sức [@noether1918]. Ở đây, cả hai là cùng một dòng, đọc từ trái sang hay từ phải sang. Toán tử làm phép biến đổi *chính là* đại lượng bảo toàn, chỉ cách nhau một hàm mũ.

Hãy dùng nó như một công thức nấu ăn. Nhìn vào một hệ và hỏi những phép biến đổi nào để yên định luật của nó. Một electron ở gần một sợi dây dài và thẳng có thể được dời dọc theo dây và quay quanh dây. Vậy $p_z$ và $L_z$ được bảo toàn, còn $p_x$ và $L_x$ thì không. Một electron trong trường của một proton đứng yên có thể được quay quanh trục bất kì, nên cả ba thành phần của $\hat{\mathbf{L}}$ được bảo toàn. Không được dời nó, nên động lượng của nó thay đổi luôn luôn.

Cái gương không có bước nhỏ, nên nó không có phần tử sinh. Phép quay vòng nguyên tử đi $120°$ cũng không có, vì phép quay $1°$ không phải là đối xứng của vòng. Với những phép biến đổi như vậy, chính toán tử đứng vào chỗ của phần tử sinh. Nó giao hoán với $\hat{H}$, và các giá trị của nó không đổi theo thời gian. Với cái gương, đó là $+1$ và $-1$. Với phép quay của vòng, đó là ba số phức, như bạn thấy ngay sau đây.

## Những năng lượng dùng chung

Đối xứng cũng nói điều gì đó về các mức. Cho $\hat{U}$ giao hoán với $\hat{H}$, và cho $\lvert E\rangle$ là một trạng thái có năng lượng xác định $E$. Khi đó
$$ \hat{H}\,\bigl(\hat{U}\,\lvert E\rangle\bigr) = \hat{U}\hat{H}\,\lvert E\rangle = E\,\bigl(\hat{U}\,\lvert E\rangle\bigr) . $$ {#eq:sym-shared}
Trạng thái đã biến đổi có cùng năng lượng. Hoặc nó lại là trạng thái cũ, chỉ khác một thừa số. Hoặc nó là một trạng thái mới, và khi ấy hai trạng thái có chung năng lượng này, tức là mức có [[degeneracy|suy biến]]. Hãy xem cả hai trường hợp trong vòng nguyên tử.

::: example ex:sym-ring (Tìm các mức của vòng từ đối xứng của nó)
Một electron có thể nằm ở một trong ba nguyên tử xếp thành vòng. Từ mỗi nguyên tử, nó đi được sang hai nguyên tử bên cạnh, và biên độ của việc này được mô tả bằng một số $A > 0$. Trong $\hat{H}$, điều đó đặt $-A$ vào mọi chỗ ngoài đường chéo. Hãy tìm các mức mà không giải phương trình nào.

*Định luật viết bằng phép quay.* Phép quay $\hat{R}$ đưa electron tiến một nguyên tử, còn $\hat{R}^\dagger$ đưa nó lùi một nguyên tử. Hai phép ấy cùng nhau đến được cả hai nguyên tử bên cạnh. Vậy
$$ \hat{H} = -A\,\bigl(\hat{R} + \hat{R}^\dagger\bigr) . $$

*Các trạng thái của phép quay.* Quay ba lần thì như không quay, $\hat{R}^3 = 1$. Vậy các giá trị của $\hat{R}$ là ba số có luỹ thừa ba bằng 1. Chúng có độ lớn 1 và có các góc $0°$ và $\pm120°$. Các trạng thái là
$$ \lvert k\rangle = \frac{1}{\sqrt3}\,\bigl(1,\; e^{2\pi ik/3},\; e^{4\pi ik/3}\bigr) , \qquad \hat{R}\,\lvert k\rangle = e^{-2\pi ik/3}\,\lvert k\rangle , \qquad k = 0, +1, -1 . $$
Đó là các cột của @fig:sym-table. Với $k = 0$, ba kim chỉ cùng một hướng. Với $k = \pm1$, kim quay $120°$ từ nguyên tử này sang nguyên tử kế tiếp, sang trái hoặc sang phải. Electron chạy quanh vòng theo chiều này hoặc theo chiều kia.

*Các năng lượng.* $\hat{R}$ và $\hat{R}^\dagger$ cho một số và liên hợp của nó, và tổng của hai số ấy là hai lần cosin:
$$ E_k = -2A\cos\frac{2\pi k}{3} : \qquad E_0 = -2A , \qquad E_{+1} = E_{-1} = +A . $$ {#eq:sym-ring-levels}

*Kiểm tra.* Tổng ba năng lượng bằng không, như tổng trên đường chéo của $\hat{H}$. Đó cũng là các giá trị của @exr:cmt-ring.

*Đọc kết quả.* Vì sao hai mức có chung một năng lượng? Cái gương biến một electron chạy sang trái thành một electron chạy sang phải. Nó tạo ra một trạng thái mới, và theo @eq:sym-shared, năng lượng không đổi. Trạng thái có $k = 0$ không chạy đi đâu cả, và cả sáu phép biến đổi đều để yên nó.
:::

@fig:sym-levels cho thấy các mức, và cho thấy điều gì xảy ra khi mất đối xứng. Ở (b), nguyên tử 1 được thay bằng một nguyên tử khác loại, và năng lượng ở đó tăng thêm $\varepsilon$. Phép quay không còn là đối xứng nữa, và mức dùng chung tách thành hai. Một trong hai trạng thái của nó vẫn ở chỗ cũ. Đó là trạng thái $(0, 1, -1)/\sqrt2$, trạng thái không bao giờ có mặt ở nguyên tử 1.

::: figure fig:sym-levels {fig=q3-01-levels width=1}
Các mức của một electron trên vòng ba nguyên tử. (a) Ba nguyên tử giống nhau. Các kim cho thấy ba biên độ của mỗi trạng thái. (b) Năng lượng ở nguyên tử 1 được nâng lên $\varepsilon$. Mức dùng chung tách ra, và các đường cho cả ba năng lượng.
:::

Bạn dùng được điều này theo cả hai chiều. Nếu biết đối xứng, bạn biết những mức nào phải có chung năng lượng. Nếu thấy những mức có chung năng lượng mà không biết lí do, bạn hãy tìm một đối xứng mà mình đã bỏ sót. Các mức của hiđrô chính là một trường hợp như thế. Trạng thái 2s và 2p có chung năng lượng, mà không phép quay nào biến trạng thái này thành trạng thái kia. Đằng sau đó là một đối xứng ẩn, chính đối xứng giữ cho các elip của hành tinh nằm yên một chỗ (@sec:hyd-counting).

::: check chk:sym-steps
1. Hai hạt hút nhau bằng một lực chỉ phụ thuộc vào khoảng cách giữa chúng. Toán tử nào dời cả hai hạt một đoạn $b$? Đại lượng nào được bảo toàn?
2. Một electron ở trong điện trường đều dọc theo $z$. Những thành phần nào của $\hat{\mathbf{p}}$ và của $\hat{\mathbf{L}}$ được bảo toàn?
3. Một mức chỉ có một trạng thái, và $\hat{U}$ giao hoán với $\hat{H}$. $\hat{U}$ có thể làm gì với trạng thái này?
:::

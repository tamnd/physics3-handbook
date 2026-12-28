---
title: Lên và xuống một chiếc thang
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/05-qho-ladder.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chuỗi luỹ thừa cho ta các bậc bằng nhau ở cuối một phép tính dài. Có một con đường ngắn hơn, và nó xuất phát từ chính các bậc. Hai chỉ dẫn nhỏ nâng một trạng thái lên một bậc hoặc hạ nó xuống một bậc. Từ chúng, bạn tìm lại được mọi mức và mọi trạng thái, hầu như không phải giải phương trình nào. Ở mục sau, cũng hai chỉ dẫn ấy cho ta các giá trị kì vọng chỉ trong vài dòng.

## Gần như một hiệu hai bình phương

Hãy nhân @eq:qho-unitless với $-\frac12$ rồi sắp xếp lại. Theo đơn vị $\hbar\omega$, năng lượng trên lò xo đến từ
$$ \tfrac12\Bigl(\xi^2 - \frac{\mathrm{d}^2}{\mathrm{d}\xi^2}\Bigr)\,\psi = \varepsilon\,\psi . $$
Trong ngoặc là một hiệu hai bình phương. Với các số thì bạn biết phải làm gì: $a^2 - b^2 = (a - b)(a + b)$. Ở đây có làm thế được không?

Đây không phải là các số. Chúng là toán tử, tức là những chỉ dẫn cho biết phải làm gì với một hàm, như toán tử $\hat{p}$ của @eq:wfn-p-operator. $\xi$ bảo "nhân với $\xi$", còn $\mathrm{d}/\mathrm{d}\xi$ bảo "lấy đạo hàm". Một tích có nghĩa là: làm chỉ dẫn bên phải trước, rồi đến chỉ dẫn bên trái. Với các chỉ dẫn, thứ tự có thể quan trọng. Đi tất rồi đi giày thì khác với đi giày rồi đi tất. Hãy thử bằng quy tắc đạo hàm của một tích:
$$ \frac{\mathrm{d}}{\mathrm{d}\xi}\bigl(\xi\psi\bigr) = \psi + \xi\,\frac{\mathrm{d}\psi}{\mathrm{d}\xi} . $$
Hai thứ tự khác nhau đúng bằng $\psi$. Vậy tích của hai ngoặc có thêm một số hạng so với trường hợp các số:
$$ \Bigl(\xi - \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr)\Bigl(\xi + \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr)\psi = \xi^2\psi + \xi\psi' - (\xi\psi)' - \psi'' = \xi^2\psi - \psi'' - \psi . $$
Ta đặt tên cho hai ngoặc này, và thêm vào phía trước một thừa số để các công thức về sau được gọn:
$$ \hat{a} = \frac{1}{\sqrt2}\Bigl(\xi + \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr) , \qquad \hat{a}^\dagger = \frac{1}{\sqrt2}\Bigl(\xi - \frac{\mathrm{d}}{\mathrm{d}\xi}\Bigr) . $$ {#eq:qho-ladder}
Đó là các **toán tử bậc thang**. Toán tử thứ hai đọc là "a đa-gơ", vì dấu $\dagger$ trong tiếng Anh gọi là dagger, con dao găm. Theo phép tính vừa rồi, $\hat{a}^\dagger\hat{a}\,\psi$ bằng $\frac12(\xi^2\psi - \psi'' - \psi)$. Theo thứ tự ngược lại, dấu cuối cùng là dấu cộng. Vậy
$$ \hat{a}\,\hat{a}^\dagger - \hat{a}^\dagger\,\hat{a} = 1 . $$ {#eq:qho-order}
Mọi điều trong mục này đều suy ra từ một dòng ấy.

Bây giờ hãy viết $\hat{H}$ cho toàn bộ vế trái của @eq:qho-tise, tức là toán tử năng lượng. Khi đó phương trình Schrödinger là $\hat{H}\psi = E\psi$, và
$$ \hat{H} = \hbar\omega\,\bigl(\hat{a}^\dagger\hat{a} + \tfrac12\bigr) . $$ {#eq:qho-hamiltonian}
Lại là $\frac12$. Lần này nó là cái giá phải trả vì đã đổi thứ tự của hai chỉ dẫn.

## Lên một bậc

Hãy lấy một trạng thái $\psi$ bất kì có năng lượng $E$. Ta không hỏi nó trông ra sao. Cho $\hat{a}^\dagger$ tác dụng lên nó. Kết quả có năng lượng bao nhiêu?

::: derivation der:qho-step (Năng lượng tăng một bậc)
Cho $\hat{H}$ tác dụng lên $\hat{a}^\dagger\psi$. Theo @eq:qho-hamiltonian,
$$ \hat{H}\,\hat{a}^\dagger\psi = \hbar\omega\,\bigl(\hat{a}^\dagger\,\hat{a}\,\hat{a}^\dagger + \tfrac12\hat{a}^\dagger\bigr)\,\psi . $$
Ở giữa là $\hat{a}\,\hat{a}^\dagger$. Theo @eq:qho-order, nó bằng $\hat{a}^\dagger\hat{a} + 1$. Thế là ở bên trái mỗi số hạng đều có một $\hat{a}^\dagger$:
$$ \hat{H}\,\hat{a}^\dagger\psi = \hat{a}^\dagger\,\hbar\omega\,\bigl(\hat{a}^\dagger\hat{a} + \tfrac12 + 1\bigr)\,\psi = \hat{a}^\dagger\,\bigl(\hat{H} + \hbar\omega\bigr)\,\psi = (E + \hbar\omega)\,\hat{a}^\dagger\psi . $$
Với $\hat{a}$, cũng các bước ấy cho $-1$ thay cho $+1$.
:::

Vậy
$$ \hat{H}\,\bigl(\hat{a}^\dagger\psi\bigr) = (E + \hbar\omega)\,\hat{a}^\dagger\psi , \qquad \hat{H}\,\bigl(\hat{a}\psi\bigr) = (E - \hbar\omega)\,\hat{a}\psi . $$ {#eq:qho-step}
Nếu $\psi$ là nghiệm của phương trình Schrödinger thì $\hat{a}^\dagger\psi$ cũng là nghiệm, cao hơn một bậc. Còn $\hat{a}\psi$ là nghiệm thấp hơn một bậc. Các trạng thái đứng trên một chiếc thang, @fig:qho-ladder. Các bậc cách nhau $\hbar\omega$ ở mọi chỗ, vì trong phép tính không có gì hỏi bạn đang đứng ở bậc nào.

::: figure fig:qho-ladder {fig=q2-04-ladder width=1 interactive=qho-ladder}
Chiếc thang. (a) $\hat{a}^\dagger$ biến mỗi trạng thái thành trạng thái cao hơn kế tiếp, còn $\hat{a}$ biến nó thành trạng thái thấp hơn kế tiếp. Các con số là thừa số trong @eq:qho-roots. Dưới trạng thái thấp nhất không có gì. (b) Bước lên với $n = 1$ diễn ra thế nào: hàm $\xi\psi_1$ (đường đứt nét), đạo hàm $\psi_1'$ (đường chấm chấm) và hiệu của chúng (đường liền), bằng $\sqrt2$ nhân với $\hat{a}^\dagger\psi_1$. Nó có hai nút, nhiều hơn $\psi_1$ một nút. Trong hình động, hãy chọn một trạng thái khác, rồi chuyển từ từ từ bước lên sang bước xuống.
:::

## Bậc thấp nhất

Hãy bắt đầu từ một bậc bất kì và đi xuống. Mỗi bước lấy đi $\hbar\omega$. Sau đủ nhiều bước, năng lượng sẽ xuống dưới $\frac12\hbar\omega$, mà theo @eq:qho-floor thì ở đó không có trạng thái nào. Vậy chiếc thang phải có chỗ hết. Nhưng $\hat{a}\psi$ lúc nào cũng là nghiệm của phương trình, dù $\psi$ là gì. Chỉ có một lối ra: ở bậc thấp nhất, kết quả bằng không ở mọi nơi,
$$ \hat{a}\,\psi_0 = 0 . $$ {#eq:qho-bottom}
Số không ấy chẳng phải là một trạng thái. Nó nói rằng không có sóng nào cả.

@eq:qho-bottom là một phương trình đơn giản, $\psi_0' = -\xi\,\psi_0$. Nghiệm duy nhất của nó là $e^{-\xi^2/2}$, với một thừa số tuỳ ý đứng trước. Đó là hàm Gauss của chúng ta. Năng lượng của nó có ngay từ @eq:qho-hamiltonian, không cần tính gì. Số hạng thứ nhất cho số không, và còn lại $\frac12\hbar\omega$.

Bên cạnh chiếc thang này có thể có một chiếc thang thứ hai, với các bậc nằm xen vào giữa không? Nó cũng sẽ có một bậc thấp nhất, và ở đó @eq:qho-bottom cũng đúng. Nhưng phương trình này chỉ có một nghiệm. Vậy hai chiếc thang xuất phát từ cùng một trạng thái, và chúng là một. Ta đã tìm lại được mọi mức, $E_n = (n + \frac12)\hbar\omega$, và không sót mức nào.

## Sóng mới lớn bao nhiêu?

$\hat{a}^\dagger\psi_n$ có hình dạng của $\psi_{n+1}$, nhưng không có độ cao của nó. Muốn tìm thừa số, ta cần tính xem bình phương của sóng mới có tích phân bằng bao nhiêu. Ta gọi tích phân ấy là chuẩn của sóng.

::: derivation der:qho-roots (Thừa số của một bước)
Cho $f$ và $g$ là hai hàm thực tiến đến không ở xa. Tích phân từng phần cho $\int fg'\,\mathrm{d}\xi = -\int f'g\,\mathrm{d}\xi$. Vậy đạo hàm có thể chuyển từ hàm này sang hàm kia, và nó trả bằng một dấu trừ. Trong @eq:qho-ladder, dấu trừ ấy biến $\hat{a}$ thành $\hat{a}^\dagger$:
$$ \int(\hat{a}f)\,g\,\mathrm{d}\xi = \int f\,(\hat{a}^\dagger g)\,\mathrm{d}\xi . $$
Bây giờ lấy $f = \psi_n$ và $g = \hat{a}\psi_n$. Năng lượng của $\psi_n$ là $(n + \frac12)\hbar\omega$, nên @eq:qho-hamiltonian nói rằng $\hat{a}^\dagger\hat{a}\,\psi_n = n\,\psi_n$. Khi đó
$$ \int(\hat{a}\psi_n)^2\,\mathrm{d}x = \int\psi_n\,\hat{a}^\dagger\hat{a}\,\psi_n\,\mathrm{d}x = n . $$
Cũng như vậy, chuẩn của $\hat{a}^\dagger\psi_n$ suy ra từ $\hat{a}\,\hat{a}^\dagger = \hat{a}^\dagger\hat{a} + 1$, và nó bằng $n + 1$.
:::

Chuẩn tăng theo bình phương của độ cao, nên
$$ \hat{a}\,\psi_n = \sqrt n\;\psi_{n-1} , \qquad \hat{a}^\dagger\,\psi_n = \sqrt{n + 1}\;\psi_{n+1} . $$ {#eq:qho-roots}
Dưới dấu căn là số lớn hơn trong hai số của hai trạng thái, đi lên cũng thế mà đi xuống cũng thế. Dọc đường ta đã gặp một máy đếm: $\hat{a}^\dagger\hat{a}$ tác dụng lên $\psi_n$ cho ra $n$, số bậc mà hạt đã leo.

::: example ex:qho-climb (Hai bước từ dưới lên)
Hãy bắt đầu với $\psi_0 \propto e^{-\xi^2/2}$ rồi leo lên. Đạo hàm của $\psi_0$ là $-\xi\psi_0$, nên
$$ \psi_1 = \hat{a}^\dagger\psi_0 = \frac{1}{\sqrt2}\,(\xi + \xi)\,\psi_0 = \sqrt2\,\xi\,\psi_0 . $$
Thêm một bước nữa. Đạo hàm của $\xi\psi_0$ là $(1 - \xi^2)\,\psi_0$, nên
$$ \hat{a}^\dagger\psi_1 = \xi^2\psi_0 - (1 - \xi^2)\,\psi_0 = (2\xi^2 - 1)\,\psi_0 . $$
Theo @eq:qho-roots, đó là $\sqrt2\,\psi_2$. Kết quả khớp với @tbl:qho-hermite và @eq:qho-states, kể cả hệ số chuẩn hoá. Ta không phải tính một tích phân nào.
:::

Bằng cách ấy, từ trạng thái thấp nhất bạn đến được mọi trạng thái. Mỗi bước trong $n$ bước đem theo một căn, và gộp lại chúng là $\sqrt{n!}$:
$$ \psi_n = \frac{1}{\sqrt{n!}}\,\bigl(\hat{a}^\dagger\bigr)^n\,\psi_0 . $$ {#eq:qho-all}
Đây chính là cái dòng duy nhất mà ta đã hứa cho hệ số chuẩn hoá trong @eq:qho-states. Mỗi bước biến luỹ thừa cao nhất $\xi^n$ thành $\frac{2}{\sqrt2}\,\xi^{n+1}$. Vậy $\psi_n$ bắt đầu bằng $2^{n/2}\,\xi^n/\sqrt{n!}$, còn $H_n$ bắt đầu bằng $2^n\xi^n$. Thừa số giữa chúng là $1/\sqrt{2^n\,n!}$.

Chiếc thang này sẽ còn trở lại. Các dao động tử của ánh sáng cũng có một chiếc thang, và ở đó lên một bậc nghĩa là thêm một photon.

::: check chk:qho-ladder
1. $\hat{a}^\dagger\hat{a}$ làm gì với $\psi_5$, và $\hat{a}\,\hat{a}^\dagger$ làm gì với nó?
2. Một người bạn tìm ra trên lò xo một sóng có năng lượng $2\hbar\omega$. Hãy dùng chiếc thang để chỉ cho bạn ấy thấy là đã có sai sót.
3. Hãy tự tay cho $\hat{a}$ tác dụng lên $\psi_1 = \sqrt2\,\xi\,\psi_0$. Bạn có được đúng điều mà @eq:qho-roots nói không?
:::

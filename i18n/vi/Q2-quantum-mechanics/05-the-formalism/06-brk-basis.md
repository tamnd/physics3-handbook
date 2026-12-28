---
title: Đổi cơ sở
source: content/Q2-quantum-mechanics/05-the-formalism/06-brk-basis.md
source_hash: "3c392813"
translator: agent
reviewed_by: ""
---

Một tấm bản đồ có thể đặt hướng bắc lên trên, hoặc đặt con phố của bạn lên trên. Thành phố vẫn thế, nhưng một trong hai tấm dễ đọc hơn hẳn. Với trạng thái và toán tử cũng vậy. Một cơ sở tốt có thể tách một bài toán khó thành hai bài toán dễ. Mục này cho thấy một bảng số trông ra sao trong một cơ sở khác, rồi đem dùng cho một phân tử.

## Toán tử là tổng của các phép chiếu

Trong @der:brk-mean, toán tử $\hat{A}$ tách trạng thái ra từng phần, nhân mỗi phần với giá trị của nó, rồi cộng các phần lại. Cách làm này dùng được cho mọi trạng thái. Vậy ta có thể viết riêng công thức ấy ra, không cần đến trạng thái:
$$ \hat{A} = \sum_n a_n\,\lvert a_n\rangle\langle a_n\rvert . $$ {#eq:brk-spectral}
Một toán tử Hermite là tổng của các phép chiếu, mỗi phép chiếu nhân với giá trị của nó. Nếu mọi giá trị đều bằng 1, trạng thái nào đi vào cũng đi ra y như cũ:
$$ \sum_n \lvert a_n\rangle\langle a_n\rvert = 1 . $$ {#eq:brk-closure}
Số 1 ở đây là toán tử không làm thay đổi gì.

Bảng số của một phép chiếu trông ra sao? Số ở hàng $j$ và cột $k$ là thành phần thứ $j$ của ket nhân với thành phần thứ $k$ có dấu sao. Với trạng thái $(0{,}894;\ 0{,}447)$ của @ex:brk-eigen, bốn tích là 0,8; 0,4; 0,4 và 0,2. @fig:brk-sum dựng cả dụng cụ từ hai trạng thái của nó theo cách này.

::: figure fig:brk-sum {fig=q2-05-sum width=1}
Bảng của @ex:brk-eigen là tổng của hai phép chiếu. Phép chiếu thứ nhất ứng với giá trị $+1$, phép chiếu thứ hai ứng với $-1$, nên nó bị trừ đi. Ô có màu là số dương, ô xám là số âm, và ô càng đậm thì số càng lớn.
:::

@eq:brk-closure là một công cụ bạn sẽ dùng đi dùng lại. Bạn được phép đặt số 1 này vào giữa bất kì tích trong nào:
$$ \langle\phi\vert\psi\rangle = \sum_n \langle\phi\vert a_n\rangle\,\langle a_n\vert\psi\rangle . $$ {#eq:brk-ways}
Nói bằng lời: muốn đi từ $\lvert\psi\rangle$ đến $\lvert\phi\rangle$, hãy cộng biên độ của mọi con đường qua các trạng thái ở giữa. Một tấm phim chỉ để ngỏ một trong các con đường ấy, như trong @eq:brk-chain. Bây giờ, thay cho tấm phim, hãy đặt một tinh thể vào giữa hai tấm bắt chéo, rồi nhập hai chùm của nó lại bằng một tinh thể thứ hai lắp ngược. Nếu không có gì đánh dấu con đường, hai biên độ $\sin\theta\cos\theta$ và $-\sin\theta\cos\theta$ cộng lại bằng không, và mọi thứ vẫn tối. Chặn một trong hai chùm thì ánh sáng đi qua. Tấm phim thứ ba làm đúng việc ấy.

## Hàm của một toán tử

Nếu một đại lượng có các giá trị $a_n$ thì bình phương của nó có các giá trị $a_n^2$, với cùng các trạng thái và cùng các xác suất. Căn bậc hai hay bất kì hàm nào khác cũng thế. Vậy với một hàm $f$, ta định nghĩa
$$ f(\hat{A}) = \sum_n f(a_n)\,\lvert a_n\rangle\langle a_n\rvert . $$ {#eq:brk-function}
Đối với bình phương, định nghĩa này khớp với tích của bảng với chính nó. Hãy thử với các hàng $(0{,}6;\ 0{,}8)$ và $(0{,}8;\ -0{,}6)$. Các giá trị là $+1$ và $-1$, nên bình phương phải là toán tử 1. Và đúng thế, trên đường chéo ta có $0{,}6^2 + 0{,}8^2 = 1$, còn ngoài đường chéo là $0{,}6 \times 0{,}8 - 0{,}8 \times 0{,}6 = 0$.

::: example ex:brk-root (Căn bậc hai của một bảng)
Hãy tìm căn bậc hai của bảng có các hàng $(3, 1)$ và $(1, 3)$.

Các giá trị riêng là 4 và 2, với các trạng thái $(1, 1)/\sqrt2$ và $(1, -1)/\sqrt2$ (@chk:brk-observables). Phép chiếu thứ nhất có mọi số bằng $\frac12$. Phép chiếu thứ hai có $\frac12$ trên đường chéo và $-\frac12$ ở ngoài. Vậy các số của căn bậc hai là
$$ \tfrac12(\sqrt4 + \sqrt2) = 1.707 \;\text{ trên đường chéo}, \qquad \tfrac12(\sqrt4 - \sqrt2) = 0.293 \;\text{ ở ngoài}. $$
Hãy thử lại: $1{,}707^2 + 0{,}293^2 = 3{,}00$ và $2 \times 1{,}707 \times 0{,}293 = 1{,}00$. Căn của một bảng không phải là bảng của các căn.
:::

## Bảng số của một phép xoay

Bạn biết các thành phần $\langle a_n\vert\psi\rangle$ trong một cơ sở, và muốn có chúng trong một cơ sở khác $\lvert b_m\rangle$. Hãy đặt số 1 của cơ sở cũ vào giữa tích trong:
$$ \langle b_m\vert\psi\rangle = \sum_n U_{mn}\,\langle a_n\vert\psi\rangle , \qquad U_{mn} = \langle b_m\vert a_n\rangle . $$ {#eq:brk-change}
Vậy đổi cơ sở là một ma trận, và các phần tử của nó là tích trong của các trạng thái mới với các trạng thái cũ. Với các tấm phim xoay, đây chính là @eq:brk-turn, có các hàng $(\cos\beta, \sin\beta)$ và $(-\sin\beta, \cos\beta)$. Với các trạng thái tròn, các hàng là hai bra $(1, -i)/\sqrt2$ và $(1, i)/\sqrt2$.

Mọi người quan sát phải tính ra cùng những tích trong. Điều này đặt một điều kiện lên bảng số. Hãy viết $\hat{U}^\dagger$ cho bảng mà bạn có được khi lấy đối xứng $\hat{U}$ qua đường chéo rồi đặt dấu sao vào mỗi số. Ta đã gặp kí hiệu này ở các toán tử bậc thang. Nếu $\hat{U}$ tác dụng lên một ket thì $\hat{U}^\dagger$ tác dụng lên bra của nó. Vậy tích trong của các danh sách mới là $\langle\phi\rvert\,\hat{U}^\dagger\hat{U}\,\lvert\psi\rangle$, và nó bằng tích trong cũ đối với mọi trạng thái nếu
$$ \hat{U}^\dagger\hat{U} = 1 . $$ {#eq:brk-unitary}
Một ma trận như thế gọi là *unita*. Nó xoay không gian các trạng thái mà giữ nguyên mọi độ dài và mọi góc. Một ma trận Hermite thì bằng chính $\hat{A}^\dagger$ của nó. Còn với ma trận unita, $\hat{U}^\dagger$ là phép làm ngược lại.

Toán tử cũng có một bảng mới. Hãy trở về cơ sở cũ, cho toán tử tác dụng, rồi quay lại cơ sở mới:
$$ \hat{A}' = \hat{U}\,\hat{A}\,\hat{U}^\dagger . $$ {#eq:brk-new-table}
Các phần tử thay đổi, nhưng các giá trị riêng thì không. Chúng là những gì đồng hồ đo chỉ ra. Cơ sở tốt nhất cho một đại lượng là cơ sở gồm chính các vectơ riêng của nó. Ở đó, bảng có các giá trị nằm trên đường chéo, và mọi chỗ khác bằng không.

## Amoniac trong hai cơ sở

Phân tử amoniac của @sec:sst-double-well là chỗ tốt để dùng những điều này. Với cặp mức thấp nhất của nó, hai trạng thái là đủ. Trong $\lvert\mathrm{a}\rangle$, nguyên tử nitơ ở trên mặt phẳng của các nguyên tử hiđrô, còn trong $\lvert\mathrm{b}\rangle$, nó ở dưới. Cả hai có cùng năng lượng $E_0$. Hiệu ứng đường hầm dẫn từ trạng thái này sang trạng thái kia, nên bảng năng lượng có những số nằm ngoài đường chéo:
$$ \hat{H} = \begin{pmatrix} E_0 & -\Delta/2 \\ -\Delta/2 & E_0 \end{pmatrix} . $$ {#eq:brk-ammonia}
Bạn đã biết các vectơ riêng của nó. Đó là $\lvert\mathrm{e}\rangle = (1, 1)/\sqrt2$ có năng lượng $E_0 - \Delta/2$, và $\lvert\mathrm{o}\rangle = (1, -1)/\sqrt2$ có năng lượng $E_0 + \Delta/2$. Chúng là trạng thái chẵn và trạng thái lẻ của Chương 2. Khoảng cách hai mức là $\Delta = \qty{98.7}{\micro eV}$, nên số nằm ngoài đường chéo có độ lớn $\qty{49.4}{\micro eV}$. Trong cơ sở của năng lượng, $\hat{H}$ chỉ còn hai mức nằm trên đường chéo.

Bây giờ hãy hỏi nguyên tử nitơ ở phía nào, với $+1$ cho phía trên và $-1$ cho phía dưới. Trong cơ sở của vị trí, bảng của đại lượng này có 1 và $-1$ trên đường chéo. Trong cơ sở của năng lượng, nó có các hàng $(0, 1)$ và $(1, 0)$. Vậy mỗi cơ sở làm cho một trong hai câu hỏi trở nên dễ. Không cơ sở nào làm cho cả hai cùng dễ.

Một điện trường $\mathcal{E}$ khiến hai câu hỏi tranh nhau. Đầu nitơ của phân tử hơi âm, nên phân tử là một lưỡng cực có $d = \qty{4.92e-30}{C.m}$ [@shimizu1970]. Ta giữ trục của nó dọc theo điện trường. Khi đó, hai vị trí có các năng lượng $E_0 + d\mathcal{E}$ và $E_0 - d\mathcal{E}$ trên đường chéo. Điều kiện định thức @eq:brk-det cho các mức
$$ E = E_0 \pm \sqrt{(\Delta/2)^2 + (d\mathcal{E})^2} . $$ {#eq:brk-ammonia-field}

::: figure fig:brk-ammonia {fig=q2-05-ammonia width=1}
Amoniac trong một điện trường dọc theo trục của nó. (a) Hai mức, tính từ $E_0$. Các đường đứt nét là năng lượng của hai vị trí khi không có hiệu ứng đường hầm. (b) Xác suất tìm thấy nguyên tử nitơ ở phía có lợi, trong trạng thái dưới. Phân tử đi từ cơ sở của năng lượng sang cơ sở của vị trí.
:::

@fig:brk-ammonia cho thấy hệ quả. Khi không có điện trường, cả hai trạng thái đều có một nửa ở trên và một nửa ở dưới. Trong điện trường yếu, các mức hầu như không nhúc nhích. Ở $\qty{1.6}{MV/m}$, hai số hạng dưới dấu căn bằng nhau. Trong điện trường mạnh hơn nhiều, nguyên tử nitơ của trạng thái dưới nằm hẳn về một phía. Khi đó các mức đi theo những đường thẳng của một lưỡng cực cố định. Phân tử thật còn quay trong không gian, và vì thế tác dụng của điện trường nhỏ hơn.

Mức trên đi lên theo điện trường, còn mức dưới đi xuống. Hãy lấy một điện trường yếu ở trên trục và mạnh dần ra phía ngoài. Nó đẩy những phân tử ở trạng thái trên về phía trục và kéo những phân tử kia ra xa. Năm 1954, James Gordon, Herbert Zeiger và Charles Townes phân loại một chùm amoniac theo cách ấy. Các phân tử được chọn tự phát ra một sóng vô tuyến đều đặn, trong chiếc maser đầu tiên [@gordon1954].

::: check chk:brk-basis
1. Hãy viết phép chiếu lên trạng thái $\lvert\mathrm{C}_+\rangle$ dưới dạng một bảng. Kiểm tra rằng nó là Hermite và bình phương của nó bằng chính nó.
2. Một đại lượng có các giá trị 0 và 2, và toán tử của nó là $\hat{A}$. Viết $\hat{A}^3$ qua $\hat{A}$ như thế nào?
3. Một điện trường $\qty{0.30}{MV/m}$ nâng mức trên của amoniac lên bao nhiêu? So sánh với $\Delta$.
:::

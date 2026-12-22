---
title: Khi một hệ phương trình nhạy cảm
source: content/F3-mathematical-methods-for-physics-i/10-matrices/06-mtx-ill-conditioned.md
source_hash: "5a5da676"
translator: agent
reviewed_by: ""
---

Một hệ phương trình có định thức khác không thì có một nghiệm. Nhưng dữ liệu của vật lí là dữ liệu đo, và mỗi giá trị có một sai số. Một số hệ giữ nghiệm ở gần khi dữ liệu thay đổi một chút. Những hệ khác đẩy nghiệm đi xa chỉ vì một thay đổi nhỏ của dữ liệu. Trong mục này chúng ta thấy vì sao, và chúng ta tìm một con số giúp phân biệt hai loại hệ đó.

## Hai đường thẳng gần song song

Xét hệ phương trình
$$ x + y = 2.00 , \qquad x + 1.01\,y = 2.01 . $$ {#eq:mtx-near-parallel}
Nghiệm của nó là $x = 1$, $y = 1$. Hai đường thẳng có hệ số góc $-1$ và $-0{,}990$, nên chúng gần song song, như trong @fig:mtx-near-parallel a. Định thức là $1{,}01 - 1 = 0{,}01$, nhỏ nhưng khác không.

::: figure fig:mtx-near-parallel {fig=f3-10-near-parallel width=1 interactive=two-lines}
Hai đường thẳng gần song song. (a) Các đường thẳng của @eq:mtx-near-parallel cắt nhau tại $(1, 1)$ (chấm rỗng). Một thay đổi 1 phần trăm ở vế phải của đường thẳng thứ hai dời nó đi một chút (nét đứt), và giao điểm nhảy tới $(-1{,}01; 3{,}01)$ (chấm đặc). (b) Giá trị $y$ tại giao điểm theo thay đổi của vế phải đó, tính bằng phần trăm: một thay đổi 1 phần trăm của dữ liệu cho một thay đổi 201 phần trăm của $y$.
:::

::: example ex:mtx-fragile (Một thay đổi 1 phần trăm)
Vế phải 2,01 của @eq:mtx-near-parallel đến từ một phép đo, và nó thấp hơn giá trị thật 1 phần trăm. Giá trị thật là $2{,}01 \times 1{,}01 = 2{,}0301$. Tìm nghiệm mới.

*Ước lượng.* Các đường thẳng gần song song, nên một dịch chuyển nhỏ của một đường thẳng dời giao điểm đi rất xa dọc theo đường thẳng kia.

*Lời giải.* Lấy phương trình thứ hai trừ phương trình thứ nhất: $0{,}01\,y = 2{,}0301 - 2{,}00 = 0{,}0301$, nên $y = 3{,}01$ và $x = 2{,}00 - 3{,}01 = -1{,}01$.

*Kiểm tra.* Thế nghiệm trở lại: $-1{,}01 + 1{,}01 \times 3{,}01 = 2{,}0301$. Dữ liệu thay đổi 1 phần trăm, còn $y$ thay đổi từ 1 thành 3,01, tức là 201 phần trăm.
:::

Nghiệm này không sai: nó là nghiệm đúng của dữ liệu mới. Vấn đề nằm ở hệ phương trình. Mỗi đường thẳng được xác định tốt, nhưng giao điểm của hai đường thẳng gần song song thì được xác định kém. Một hệ như vậy là hệ có điều kiện xấu.

## Số điều kiện

Một ma trận kéo giãn một số vectơ nhiều hơn những vectơ khác. Gọi $\sigma_\mathrm{max}$ là hệ số lớn nhất mà $\mathsf{A}$ kéo giãn một vectơ, và $\sigma_\mathrm{min}$ là hệ số nhỏ nhất. Một thay đổi $\delta\mathbf{b}$ của dữ liệu làm nghiệm thay đổi một lượng $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$. Ma trận nghịch đảo kéo giãn nhiều nhất $1/\sigma_\mathrm{min}$ lần. Khi đó tỉ số giữa thay đổi tương đối của nghiệm và thay đổi tương đối của dữ liệu không vượt quá
$$ \kappa = \frac{\sigma_\mathrm{max}}{\sigma_\mathrm{min}} , \qquad \frac{\lvert \delta\mathbf{x} \rvert}{\lvert \mathbf{x} \rvert} \le \kappa\, \frac{\lvert \delta\mathbf{b} \rvert}{\lvert \mathbf{b} \rvert} . $$ {#eq:mtx-condition}
Số $\kappa$ là số điều kiện của $\mathsf{A}$. Nó bằng 1 với một phép quay, vì phép quay không kéo giãn gì cả. Nó không đổi khi bạn nhân ma trận với một số, nên nó đo hình dạng của ánh xạ chứ không đo độ lớn của nó. @fig:mtx-condition cho thấy nó trong một hình. Một đường tròn các thay đổi của dữ liệu biến thành một elip các thay đổi của nghiệm, và tỉ số các trục của elip là $\kappa$.

::: figure fig:mtx-condition {fig=f3-10-condition width=1}
Số điều kiện trong một hình, cho ma trận đối xứng $\mathsf{A}$ có các hàng $(1; 0{,}8)$ và $(0{,}8; 1)$. (a) Một đường tròn các thay đổi $\delta\mathbf{b}$ có độ lớn 1. (b) Các thay đổi $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$ của nghiệm tạo thành một elip có các bán trục 5,0 và 0,56. Tỉ số của chúng là số điều kiện, $\kappa = 9$.
:::

Với một ma trận đối xứng, các hệ số kéo giãn là độ lớn của các trị riêng của nó, chủ đề của Chương 11. Với @eq:mtx-near-parallel, chúng là 2,005 và 0,00499, nên $\kappa = 402$. Khi đó một thay đổi 1 phần trăm của dữ liệu có thể làm nghiệm thay đổi tới 400 phần trăm. Quy tắc kinh nghiệm là: với số điều kiện $10^k$, bạn có thể mất tới $k$ chữ số của dữ liệu trong nghiệm. Dữ liệu đúng tới ba chữ số và $\kappa = 400$ để lại một nghiệm chỉ vừa đủ đúng ở chữ số đầu tiên.

## Điều gì làm một hệ phương trình nhạy cảm

Một mạch điện có điều kiện tốt khi các điện trở của nó có độ lớn gần nhau. Một mạng điện trộn \qty{10}{Ω} với \qty{1}{MΩ} cho một ma trận có $\kappa$ lớn. Một giàn có hai thanh gần nằm trên một đường thẳng cũng có điều kiện xấu. Khi đó một tải nhỏ vuông góc với hai thanh cần các lực lớn trong chúng. Điều này giống như một sợi dây kéo căng chỉ võng ít dưới một vật nặng nhưng chịu một lực căng lớn.

Một phép khớp có thể có điều kiện xấu do cách chọn biến. Trong @ex:mtx-co2 chúng ta lấy $x$ là số năm sau 1990. Khi đó ma trận của @eq:mtx-normal có $\kappa = 1170$. Hãy lấy $x$ là số năm sau 2005, điểm giữa của dữ liệu, và khi đó $\sum x_i = 0$. Ma trận là ma trận đường chéo, với các phần tử 31 và 2480, và $\kappa = 80$. Khi đó mỗi phương trình trong hai phương trình của hệ phương trình chuẩn chỉ chứa một ẩn. Với $x$ là chính năm đo, từ 1990 tới 2020, $\kappa$ vào khoảng $2 \times 10^{11}$. Một chương trình dùng độ chính xác kép làm việc với khoảng 16 chữ số, và khi đó nó có thể mất 11 chữ số. Vì vậy, hãy lấy điểm giữa của dữ liệu làm gốc của $x$ trước khi khớp.

Hai thói quen giúp ích. Hãy kiểm tra nghiệm bằng cách thế nó trở lại, và xem phần dư của @eq:mtx-residual. Một phần dư nhỏ cho biết nghiệm khớp với dữ liệu, nhưng nó không cho biết nghiệm là tốt. Với một hệ có điều kiện xấu, một phần dư nhỏ và một sai số lớn có thể đi cùng nhau. Vì vậy, hãy thay đổi dữ liệu theo sai số của chúng, giải lại, và xem nghiệm dịch đi bao xa.

::: check chk:mtx-ill-conditioned
1. Tìm số điều kiện của ma trận có các hàng $(2, 0)$ và $(0; 0{,}5)$.
2. Một hệ phương trình có $\kappa = 10^6$, và dữ liệu của nó đúng tới 0,1 phần trăm. Bạn có thể tin nghiệm tới 1 phần trăm không?
3. Một phần dư nhỏ có chứng tỏ rằng một nghiệm gần với nghiệm thật không?
:::

---
title: Khi một hệ phương trình nhạy cảm
source: content/F3-mathematical-methods-for-physics-i/10-matrices/06-mtx-ill-conditioned.md
source_hash: "8a633b03"
translator: agent
reviewed_by: ""
---

Đặt hai cây thước vuông góc với nhau rồi đẩy một cây sang ngang một milimét. Chỗ hai cây thước cắt nhau cũng dịch đi một milimét. Bây giờ đặt chúng gần song song và làm lại: chỗ cắt nhau chạy dọc theo thước tới hàng xentimét. Một hệ phương trình tuyến tính cũng có thể như vậy. Dữ liệu của vật lí là dữ liệu đo, và giá trị nào cũng có sai số. Có những hệ mà nghiệm hầu như không bị sai số này ảnh hưởng, và có những hệ mà nghiệm chạy đi rất xa. Trong mục này chúng ta xem vì sao, và tìm một con số phân biệt hai loại hệ đó.

## Hai đường thẳng gần song song

Xét hệ phương trình
$$ x + y = 2.00 , \qquad x + 1.01\,y = 2.01 . $$ {#eq:mtx-near-parallel}
Nghiệm của nó là $x = 1$, $y = 1$. Hai đường thẳng có hệ số góc $-1$ và $-0{,}990$, nên chúng gần song song, như trong @fig:mtx-near-parallel a. Định thức là $1{,}01 - 1 = 0{,}01$, nhỏ nhưng khác không.

::: figure fig:mtx-near-parallel {fig=f3-10-near-parallel width=1 interactive=two-lines}
Hai đường thẳng gần song song. (a) Các đường thẳng của @eq:mtx-near-parallel cắt nhau tại $(1, 1)$ (chấm rỗng). Một thay đổi 1 phần trăm ở vế phải của đường thẳng thứ hai dời nó đi một chút (nét đứt), và giao điểm nhảy tới $(-1{,}01; 3{,}01)$ (chấm đặc). (b) Giá trị $y$ tại giao điểm theo thay đổi của vế phải đó, tính bằng phần trăm: một thay đổi 1 phần trăm của dữ liệu cho một thay đổi 201 phần trăm của $y$.
:::

::: example ex:mtx-fragile (Một thay đổi 1 phần trăm)
Vế phải 2,01 của @eq:mtx-near-parallel là kết quả của một phép đo, và nó thấp hơn giá trị thật 1 phần trăm. Giá trị thật là $2{,}01 \times 1{,}01 = 2{,}0301$. Tìm nghiệm mới.

*Ước lượng.* Các đường thẳng gần song song, nên một dịch chuyển nhỏ của một đường thẳng dời giao điểm đi rất xa dọc theo đường thẳng kia.

*Lời giải.* Lấy phương trình thứ hai trừ phương trình thứ nhất: $0{,}01\,y = 2{,}0301 - 2{,}00 = 0{,}0301$, nên $y = 3{,}01$ và $x = 2{,}00 - 3{,}01 = -1{,}01$.

*Kiểm tra.* Thế nghiệm trở lại: $-1{,}01 + 1{,}01 \times 3{,}01 = 2{,}0301$. Dữ liệu thay đổi 1 phần trăm, còn $y$ thay đổi từ 1 thành 3,01, tức là 201 phần trăm.
:::

Bạn không hề tính sai: mỗi nghiệm đều đúng với dữ liệu của nó. Vấn đề nằm ở hệ phương trình. Bạn biết rõ từng đường thẳng, nhưng lại biết rất kém chỗ cắt nhau của hai đường thẳng gần song song. Một hệ như vậy là hệ có điều kiện xấu.

## Số điều kiện

Làm sao đo độ nhạy của một hệ bằng một con số? Một ma trận kéo giãn một số vectơ nhiều hơn những vectơ khác. Gọi $\sigma_\mathrm{max}$ là hệ số lớn nhất mà $\mathsf{A}$ kéo giãn một vectơ, và $\sigma_\mathrm{min}$ là hệ số nhỏ nhất. Một thay đổi $\delta\mathbf{b}$ của dữ liệu làm nghiệm thay đổi một lượng $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$, và ma trận nghịch đảo kéo giãn nhiều nhất $1/\sigma_\mathrm{min}$ lần. Vậy $\lvert \delta\mathbf{x} \rvert \le \lvert \delta\mathbf{b} \rvert/\sigma_\mathrm{min}$, trong khi $\lvert \mathbf{b} \rvert \le \sigma_\mathrm{max}\lvert \mathbf{x} \rvert$. Nhân hai bất đẳng thức với nhau, ta thấy thay đổi tương đối của nghiệm không vượt quá $\kappa$ lần thay đổi tương đối của dữ liệu:
$$ \kappa = \frac{\sigma_\mathrm{max}}{\sigma_\mathrm{min}} , \qquad \frac{\lvert \delta\mathbf{x} \rvert}{\lvert \mathbf{x} \rvert} \le \kappa\, \frac{\lvert \delta\mathbf{b} \rvert}{\lvert \mathbf{b} \rvert} . $$ {#eq:mtx-condition}
Số $\kappa$ là số điều kiện của $\mathsf{A}$. Nó bằng 1 với một phép quay, vì phép quay không kéo giãn gì cả. Khi bạn nhân ma trận với một số, cả hai hệ số thay đổi như nhau và $\kappa$ giữ nguyên, nên số điều kiện đo hình dạng của ánh xạ chứ không đo độ lớn. Bạn thấy tất cả trong @fig:mtx-condition: một đường tròn các thay đổi của dữ liệu trở thành một elip các thay đổi của nghiệm, và tỉ số hai trục của elip là $\kappa$.

::: figure fig:mtx-condition {fig=f3-10-condition width=1}
Số điều kiện trong một hình, cho ma trận đối xứng $\mathsf{A}$ có các hàng $(1; 0{,}8)$ và $(0{,}8; 1)$. (a) Một đường tròn các thay đổi $\delta\mathbf{b}$ có độ lớn 1. (b) Các thay đổi $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$ của nghiệm tạo thành một elip có các bán trục 5,0 và 0,56. Tỉ số của chúng là số điều kiện, $\kappa = 9$.
:::

Với một ma trận đối xứng, các hệ số kéo giãn là độ lớn của các trị riêng, chủ đề của Chương 11. Với @eq:mtx-near-parallel, chúng là 2,005 và 0,00499, nên $\kappa = 402$. Khi đó một thay đổi 1 phần trăm của dữ liệu có thể làm nghiệm thay đổi tới 400 phần trăm. Theo kinh nghiệm, số điều kiện $10^k$ có thể làm bạn mất tới $k$ chữ số. Với dữ liệu đúng tới ba chữ số và $\kappa = 400$, nghiệm có thể chỉ vừa đủ đúng ở chữ số đầu tiên.

## Điều gì làm một hệ phương trình nhạy cảm

Một mạch điện có điều kiện tốt khi các điện trở có độ lớn gần nhau. Một mạng điện trộn \qty{10}{Ω} với \qty{1}{MΩ} cho một ma trận có $\kappa$ lớn. Một giàn có hai thanh gần nằm trên một đường thẳng cũng có điều kiện xấu. Khi đó một tải nhỏ vuông góc với hai thanh cũng gây ra những lực lớn trong thanh. Một sợi dây căng ngang cũng vậy: nó chỉ võng xuống ít dưới một vật nặng, nhưng lực căng dây lại lớn.

Một phép khớp có thể có điều kiện xấu do cách chọn biến. Trong @ex:mtx-co2 chúng ta lấy $x$ là số năm sau 1990. Khi đó ma trận của @eq:mtx-normal có $\kappa = 1170$. Hãy lấy $x$ là số năm sau 2005, điểm giữa của dữ liệu, thì $\sum x_i = 0$. Khi đó ma trận là ma trận đường chéo, với các phần tử 31 và 2480, và $\kappa = 80$. Mỗi phương trình chuẩn chỉ chứa một ẩn, và sai số ở phương trình này không lan sang phương trình kia. Với $x$ là chính năm đo, từ 1990 tới 2020, $\kappa$ vào khoảng $2 \times 10^{11}$. Một chương trình dùng độ chính xác kép làm việc với khoảng 16 chữ số, và khi đó nó có thể mất 11 chữ số. Vì vậy, trước khi khớp, hãy dời gốc của $x$ tới điểm giữa của dữ liệu.

Có hai thói quen giúp bạn tránh bị lừa. Thói quen thứ nhất bạn đã biết: thế nghiệm trở lại và xem phần dư của @eq:mtx-residual. Phần dư nhỏ cho biết nghiệm khớp với dữ liệu, nhưng với một hệ có điều kiện xấu, một nghiệm khác xa giá trị thật cũng có thể khớp. Vì vậy hãy tập thêm thói quen thứ hai: thay đổi dữ liệu một lượng bằng sai số của chúng, giải lại, và xem nghiệm dịch đi bao xa.

::: check chk:mtx-ill-conditioned
1. Tìm số điều kiện của ma trận có các hàng $(2, 0)$ và $(0; 0{,}5)$.
2. Một hệ phương trình có $\kappa = 10^6$, và dữ liệu đúng tới 0,1 phần trăm. Bạn có thể tin nghiệm tới 1 phần trăm không?
3. Một phần dư nhỏ có chứng tỏ rằng một nghiệm gần với nghiệm thật không?
:::

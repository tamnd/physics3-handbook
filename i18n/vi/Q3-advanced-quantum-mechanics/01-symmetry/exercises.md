---
title: Bài tập
source: content/Q3-advanced-quantum-mechanics/01-symmetry/exercises.md
source_hash: "d084bd70"
translator: agent
reviewed_by: ""
---

Bài mức 1 dùng một ý của một mục, còn bài mức 2 nối hai hoặc ba ý. Bài mức 3 cần một kế hoạch của riêng bạn. Lời giải ở cuối chương. Các điểm trong @fig:sym-ex-map là số mô phỏng, còn các đường cong trong @fig:sym-ex-flux là số tính ra.

## Đối xứng là gì

::: exercise exr:sym-square (Bốn nguyên tử xếp thành hình vuông) {level=1 kind=computation}
Bốn nguyên tử giống nhau nằm ở bốn đỉnh của một hình vuông, @fig:sym-ex-square (a). (a) Có bao nhiêu cách đặt hình vuông chồng khít lên chính nó? Hãy mô tả các cách ấy. (b) Có bao nhiêu cách đánh số lại bốn chỗ? Hãy nêu một cách không phải là đối xứng, và nói khoảng cách nào cho thấy điều đó. (c) Trước hết quay một phần tư vòng sang trái, rồi soi vào cái gương hoán đổi trái và phải. Cả hai gộp lại là phép nào? Làm theo thứ tự ngược lại thì được gì? (d) Bây giờ bốn nguyên tử nằm ở bốn đỉnh của một hình chữ nhật, @fig:sym-ex-square (b). Những phép nào của bạn còn lại?
:::

::: figure fig:sym-ex-square {fig=q3-01-ex-square width=0.8}
Bốn nguyên tử giống nhau ở các đỉnh của một hình vuông và của một hình chữ nhật. Dùng cho @exr:sym-square.
:::

## Hai loại toán tử

::: exercise exr:sym-three-tables (Ba bảng số) {level=1 kind=computation}
Hãy nhìn các bảng
$$ \hat{A} = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} , \qquad \hat{B} = \frac12\begin{pmatrix} 1 + i & 1 - i \\ 1 - i & 1 + i \end{pmatrix} , \qquad \hat{C} = \begin{pmatrix} 0.8 & 0.6i \\ 0.6 & 0.8i \end{pmatrix} . $$
(a) Bảng nào là unita? (b) Đổi một dấu trong bảng không unita để nó thành unita. (c) Tính $\hat{B}\hat{B}$. Toán tử $\hat{B}$ làm gì khi nó tác dụng hai lần lên $\lvert{+z}\rangle$? Nam châm dọc theo $z$ cho thấy gì khi nó chỉ tác dụng một lần?
:::

::: exercise exr:sym-four-maps (Bốn phép biến đổi một spin) {level=2 kind=derivation}
Đây là bốn phép biến đổi trạng thái $(a, b)$ của một spin một nửa: P cho $(b, a)$, Q cho $(b^*, a^*)$, R cho $(|a|, |b|)$, còn S cho $(a, ib)$. (a) Một phép không vượt qua phép thử của @eq:sym-test-one. Hãy tìm phép ấy, và tìm hai trạng thái cho thấy điều đó. (b) Với mỗi phép trong ba phép còn lại, hãy nói nó unita hay phản unita. (c) Hãy tìm xem mỗi phép trong ba phép ấy đưa các hướng $x$, $y$ và $z$ đến đâu, rồi mô tả nó trên quả cầu. (d) Làm Q hai lần thì được gì?
:::

::: exercise exr:sym-map (Hai phép biến đổi nhìn từ số liệu) {level=2 kind=data}
Người ta thử hai phép biến đổi trạng thái của một spin. Các spin được chuẩn bị dọc theo $x$, dọc theo $y$ và dọc theo $z$. Sau phép biến đổi, ba nam châm đo spin trung bình dọc theo ba trục. @fig:sym-ex-map cho thấy kết quả theo đơn vị $\frac12\hbar$. (a) Phép A đưa ba hướng đến đâu, và phép B đưa chúng đến đâu? (b) Phép nào là phản unita? (c) Hãy tìm trục và góc của phép kia, rồi viết bảng số của nó. (d) Mỗi phép đưa một spin dọc theo hướng $(1, 1, 0)/\sqrt2$ đến đâu? (e) Một phép do từ trường làm, còn phép kia chỉ là sự so sánh giữa hai nhóm spin. Phép nào là phép nào?
:::

::: figure fig:sym-ex-map {fig=q3-01-ex-map width=1}
Ba thành phần của spin trung bình sau hai phép biến đổi, theo đơn vị $\frac12\hbar$. Mỗi nhóm ứng với một hướng trước phép biến đổi. Đây là số liệu mô phỏng, với 400 spin cho mỗi cột. Dùng cho @exr:sym-map.
:::

## Những bước nhỏ

::: exercise exr:sym-step-count (Cần bao nhiêu bước?) {level=2 kind=estimation}
Trong @fig:sym-steps, một phần tư vòng quay được làm bằng $N$ bước có dạng $1 - i\theta/N$. (a) Hãy chỉ ra rằng kim dài thêm theo thừa số $(1 + \theta^2/N^2)^{N/2}$, và khi $N$ lớn, thừa số này vào khoảng $1 + \theta^2/2N$. (b) Bạn cần bao nhiêu bước để độ dài chỉ sai 1 phần trăm? (c) Một máy tính phải theo dõi một sóng trong một triệu bước, và độ dài không được tăng lên. Có người đề nghị bước $(1 - i\theta/2N)/(1 + i\theta/2N)$. Hãy chỉ ra rằng độ dài của nó đúng bằng 1. (d) Với $\theta = 90°$, kim quay đi góc nào sau 10 bước như thế?
:::

::: exercise exr:sym-kick (Dời động lượng) {level=3 kind=derivation}
Toán tử $\hat{W}(q) = e^{iq\hat{x}/\hbar}$ nhân hàm sóng với $e^{iqx/\hbar}$. (a) Hãy chỉ ra rằng nó cộng thêm $q$ vào động lượng. Nếu $q$ là độ lớn của bước thì phần tử sinh của họ này là gì? (b) Phép này có vượt qua phép thử thứ nhất không? Với một hạt tự do, nó có vượt qua phép thử thứ hai không? (c) Trước hết dời một đoạn $b$, rồi cho một cú đẩy $q$. Sau đó làm theo thứ tự ngược lại. Hãy chỉ ra rằng $\hat{W}\hat{T} = e^{iqb/\hbar}\,\hat{T}\hat{W}$. (d) Với những cú đẩy nào thì thứ tự không quan trọng? Hãy tìm cú đẩy nhỏ nhất khi $b = \qty{0.50}{nm}$, tính bằng động lượng và bằng vận tốc của một electron. (e) Một tinh thể trở lại y như cũ sau mỗi bước dời $b$. Bạn biết gì về những electron bị tinh thể tán xạ, và điều đó khớp với câu (d) thế nào?
:::

::: exercise exr:sym-hexagon (Vòng benzen) {level=2 kind=computation}
Trong benzen, sáu electron chuyển động quanh một vòng gồm sáu nguyên tử cacbon giống nhau, mỗi trạng thái của vòng chứa hai electron. Electron đi sang nguyên tử bên cạnh với biên độ như trong @ex:sym-ring. (a) Hãy chỉ ra rằng các năng lượng là $-2A\cos(2\pi k/6)$, rồi liệt kê cả sáu. (b) Có một mẹo để tìm chúng mà không cần công thức. Hãy vẽ vòng thành một lục giác trong đường tròn có bán kính $2A$, với một đỉnh ở dưới cùng, @fig:sym-ex-hexagon. Độ cao của các đỉnh là các năng lượng. Vì sao mẹo này đúng? (c) Những mức nào có chung năng lượng, và do đối xứng nào? (d) Hãy xếp sáu electron vào từ dưới lên. Năng lượng của chúng thấp hơn bao nhiêu so với ba cặp, khi mỗi cặp chỉ có hai nguyên tử cho riêng mình?
:::

::: figure fig:sym-ex-hexagon {fig=q3-01-ex-hexagon width=0.8}
Một lục giác trong đường tròn có bán kính $2A$, và độ cao của các đỉnh. Dùng cho @exr:sym-hexagon.
:::

::: exercise exr:sym-flux (Từ trường xuyên qua vòng) {level=3 kind=data}
Từ trường xuyên qua vòng của @ex:sym-ring cho electron một pha ở mỗi bước quanh vòng. Năng lượng trở thành $\hat{H} = -A\,(e^{i\varphi}\hat{R} + e^{-i\varphi}\hat{R}^\dagger)$, trong đó $\varphi$ tăng tỉ lệ với từ trường. @fig:sym-ex-flux cho thấy các mức. (a) Những đối xứng nào của vòng còn lại? (b) Hãy tìm năng lượng của trạng thái $\lvert k\rangle$, và nói đường cong nào ứng với $k$ nào. (c) Vì sao từ trường yếu tách mức dùng chung? Khi $\varphi$ nhỏ, độ tách lớn bao nhiêu? (d) Hãy đọc trên hình xem ở những $\varphi$ nào khác, hai mức có chung năng lượng. (e) Tại $\varphi = 120°$, các mức giống như khi không có từ trường. Hãy tìm lí do. (Gợi ý: những số nào là căn bậc ba của 1 sau khi bạn nhân tất cả với $e^{i\varphi}$?)
:::

::: figure fig:sym-ex-flux {fig=q3-01-ex-flux width=0.85}
Ba mức của một vòng ba nguyên tử trong từ trường, theo pha $\varphi$ của mỗi bước. Dùng cho @exr:sym-flux.
:::

## Tính chẵn lẻ

::: exercise exr:sym-signs (Lẻ hay chẵn?) {level=1 kind=computation}
Với mỗi đại lượng, hãy nói nó có đổi dấu khi cả không gian bị nghịch đảo không: (a) mômen lực, (b) vận tốc của ánh sáng trong một chùm, (c) dòng điện trong một sợi dây, (d) tích $\mathbf{d}\cdot\mathbf{E}$, (e) tích $\boldsymbol{\mu}\cdot\mathbf{B}$, (f) tích $\mathbf{S}\cdot\mathbf{E}$, (g) tích $\mathbf{L}\cdot\mathbf{r}$. (h) Trong các tích từ (d) đến (g), tích nào có thể có mặt trong năng lượng của một nguyên tử có gương?
:::

::: exercise exr:sym-coil (Nam châm trong gương) {level=2 kind=context}
Một dòng điện chạy quanh một vòng dây, và một kim la bàn nhỏ treo ở giữa vòng, @fig:sym-ex-coil. Kim chỉ dọc theo từ trường của vòng. Gương đặt song song với trục của vòng. (a) Trong ảnh, dòng điện chạy theo chiều nào? (b) Nếu coi kim là một mũi tên vẽ bằng sơn, kim trong ảnh chỉ về đâu? (c) Theo định luật về từ trường, một chiếc kim trong vòng dây của ảnh phải chỉ về đâu? (d) Câu trả lời (b) và (c) không khớp nhau. Thí nghiệm này có phá vỡ cái gương không? Hãy nghĩ xem bên trong nam châm có gì trước khi trả lời.
:::

::: figure fig:sym-ex-coil {fig=q3-01-ex-coil width=0.85}
Một vòng dây có dòng điện và một kim la bàn ở trước gương. Ảnh trong gương không được vẽ. Dùng cho @exr:sym-coil.
:::

::: exercise exr:sym-zero (Cái nào bằng không?) {level=1 kind=computation}
Các trạng thái $\lvert n\rangle$ là những trạng thái của một hạt trên lò xo, và $\lvert n\rangle$ có tính chẵn lẻ $(-1)^n$. (a) Tích trong nào sau đây bằng không vì tính chẵn lẻ: $\langle0\rvert\,\hat{x}^3\,\lvert0\rangle$, $\langle1\rvert\,\hat{x}\hat{p}\,\lvert2\rangle$, $\langle1\rvert\,\hat{p}\,\lvert2\rangle$, $\langle3\rvert\,\hat{x}^4\,\lvert1\rangle$, $\langle0\rvert\,\hat{x}^2\,\lvert4\rangle$? (b) Trong những cái còn lại, có một cái bằng không vì một lí do khác. Cái nào, và vì sao? (Hãy nghĩ đến các bậc của chiếc thang.) (c) Thay lò xo bằng một lực có $U = c\,x^4$. Với những câu trả lời nào, bạn không cần tính lại?
:::

::: exercise exr:sym-four-wells (Bốn giếng thành một hàng) {level=2 kind=computation}
Một electron có thể nằm trong một trong bốn giếng giống nhau xếp thành hàng. Theo một đơn vị thích hợp, $\hat{H}$ có $-1$ giữa hai giếng cạnh nhau và số không ở mọi chỗ khác. @fig:sym-ex-wells cho thấy bốn trạng thái có năng lượng xác định, không theo thứ tự nào. (a) Hãy chọn một cơ sở gồm hai trạng thái chẵn và hai trạng thái lẻ. (b) Viết $\hat{H}$ trong cơ sở này. (c) Tìm bốn năng lượng. (d) Ghép các năng lượng với các trạng thái trong hình. (e) Từ mức thấp nhất đến mức cao nhất, tính chẵn lẻ thay đổi thế nào?
:::

::: figure fig:sym-ex-wells {fig=q3-01-ex-wells width=1}
Biên độ của bốn trạng thái ở bốn giếng. Dùng cho @exr:sym-four-wells.
:::

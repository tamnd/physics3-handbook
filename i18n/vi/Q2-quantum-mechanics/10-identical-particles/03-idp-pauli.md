---
title: Không có hai hạt trong một trạng thái
source: content/Q2-quantum-mechanics/10-identical-particles/03-idp-pauli.md
source_hash: "dab85508"
translator: agent
reviewed_by: ""
---

Điều gì xảy ra nếu bạn thử đặt hai electron vào cùng một trạng thái? Không có gì đẩy chúng ra, và không có gì nổ. Toán học của mục trước có một câu trả lời đơn giản: không có trạng thái như thế.

## Nguyên lí

Lấy trạng thái phản đối xứng @eq:idp-pair và cho trạng thái thứ hai bằng trạng thái thứ nhất, $b = a$:
$$ \psi_-(x_1, x_2) = \frac{a(x_1)\,a(x_2) - a(x_1)\,a(x_2)}{\sqrt2} = 0 . $$ {#eq:idp-zero}
Hàm bằng không ở khắp nơi. Đây không phải là một trạng thái có xác suất nhỏ. Một hàm sóng bằng không ở khắp nơi không mô tả gì cả.

::: law law:idp-pauli (Nguyên lí loại trừ Pauli) {evidence=xp:idp-copper lean="none: the case of two particles is a target of the Lean list of Q2, not written yet"}
Hai fermion đồng nhất không bao giờ ở cùng một trạng thái.
:::

Đây là **nguyên lí loại trừ Pauli**. Wolfgang Pauli phát biểu nó năm 1925, trước khi có một hàm sóng nào để suy ra nó [@pauli1925]. Ông đã nghiên cứu các bảng vạch quang phổ và thấy rằng một số mức đáng lẽ phải có thì luôn vắng mặt. Một quy tắc giải thích được mọi chỗ trống: không có hai electron nào của một nguyên tử giống nhau về mọi mặt.

Hãy để ý chữ *trạng thái*. Trạng thái của một electron bao gồm cả spin của nó. Hai electron có thể dùng chung một hàm của vị trí, như $\psi_1$ trong hộp hay 1s trong nguyên tử. Một electron phải có spin hướng lên và electron kia có spin hướng xuống. Khi ấy trạng thái của chúng khác nhau. Electron thứ ba không còn chỗ ở đó, vì spin một nửa chỉ có hai trạng thái độc lập. Vậy mỗi hàm của vị trí có chỗ cho hai electron.

Và hãy để ý chữ *cùng*. Trạng thái 1s quanh một hạt nhân ở đây và trạng thái 1s quanh một hạt nhân ở kia là hai trạng thái khác nhau. Chúng trông giống nhau, nhưng chúng ở hai nơi khác nhau. Một gam muối ăn có $4 \times 10^{22}$ electron ở 1s, mỗi hạt nhân hai electron, và nguyên lí vẫn được thoả mãn.

Có một cách thứ hai để đọc dấu trừ. Đặt cả hai electron ở cùng một vị trí $x$, với cùng spin. Khi đó @eq:idp-sign nói rằng $\psi(x, x) = -\psi(x, x)$, nên $\psi(x, x) = 0$. Không bao giờ tìm thấy hai electron có cùng spin ở cùng một vị trí, dù trạng thái của chúng là gì. Đó là đường trắng trong @fig:idp-densities (c).

## Hỏi khối đồng

Người ta biết điều này chắc đến mức nào? Phép thử tốt nhất đi tìm một điều không được phép xảy ra. Nguyên tử đồng có hai electron ở 1s. Giả sử một electron từ bên ngoài đôi khi có thể phớt lờ quy tắc. Nó sẽ rơi vào mức 1s đã đầy, và một tia X sẽ bay ra, @fig:idp-copper.

::: experiment xp:idp-copper (Đi tìm electron thứ ba)
Đồng phát ra tia X có năng lượng $\qty{8.04}{keV}$ khi một electron từ 2p rơi vào một lỗ trống ở 1s. Nếu ở đó đã có hai electron, electron thứ ba cảm thấy hạt nhân yếu hơn, và tia X của nó chỉ có $\qty{7.73}{keV}$. Hai vạch này dễ phân biệt.

Các electron vốn có sẵn trong đồng từ đầu không chứng minh được gì. Nếu chúng rơi được thì chúng đã rơi từ lâu. Vì thế Erik Ramberg và George Snow cho những electron mới chạy qua kim loại, bằng một dòng điện mạnh [@ramberg1990]. Năm 2005, một nhóm ở phòng thí nghiệm Frascati của Ý lặp lại phép thử với một máy đếm tốt hơn [@bartalucci2006]. Trong mười ngày, dòng $\qty{40}{A}$ chạy qua một ống bằng lá đồng mỏng, và trong mười ngày nữa, dòng điện được ngắt. Khi có dòng điện, đáng lẽ phải có nhiều số đếm hơn ở $\qty{7.73}{keV}$. Không có số đếm dôi ra nào mà sự ngẫu nhiên không giải thích được. Nếu electron có lúc phá vỡ quy tắc, thì điều đó xảy ra chưa tới một lần trong $10^{27}$ lần.
:::

::: figure fig:idp-copper {fig=q2-10-copper width=1}
Phép thử với đồng. (a) Tia X thông thường cần một lỗ trống ở 1s. (b) Một electron mới từ dòng điện sẽ rơi vào mức 1s đã đầy. Tia X này chưa bao giờ được thấy. Khoảng cách giữa các mức không vẽ theo đúng tỉ lệ.
:::

Đây cũng là bằng chứng tốt nhất cho thấy các electron là đồng nhất. Nếu một electron mới khác các electron cũ ở điểm nào đó, dù nhỏ đến đâu, thì cái dấu không áp dụng cho cặp. Quy tắc sẽ không bảo vệ mức 1s, và mọi vật chất sẽ phát tia X cho đến khi mọi electron đã rơi xuống.

## Ba electron trong một bảng

Với ba fermion, hàm phải đổi dấu khi *bất kì* hai hạt nào trong chúng được hoán đổi. Làm sao dựng một hàm như thế từ ba trạng thái $a$, $b$ và $c$? Bạn cần mọi thứ tự của cả ba, tất cả là sáu tích, và mỗi tích phải có dấu đúng. Có một bảng tự làm được việc này. Đó là một định thức:
$$ \psi(x_1, x_2, x_3) = \frac{1}{\sqrt6}\begin{vmatrix} a(x_1) & a(x_2) & a(x_3) \\ b(x_1) & b(x_2) & b(x_3) \\ c(x_1) & c(x_2) & c(x_3) \end{vmatrix} . $$ {#eq:idp-determinant}
Mỗi hàng thuộc về một trạng thái, và mỗi cột thuộc về một hạt. Đây là một **định thức Slater**, đặt theo tên John Slater. Hai quy tắc về định thức làm hết mọi việc:

- Hoán đổi hai cột, và định thức đổi dấu. Đây là việc hoán đổi hai hạt.
- Nếu hai hàng bằng nhau, định thức bằng không. Đây là nguyên lí Pauli.

::: figure fig:idp-determinant {fig=q2-10-determinant width=1}
Sáu số hạng của định thức cho ba electron. Trong mỗi hình vuông, một chấm cho biết hạt nào (cột) ở trạng thái nào (hàng). Mỗi hàng và mỗi cột có một chấm. Dấu là cộng nếu bạn đi đến thứ tự ấy bằng một số chẵn lần hoán đổi, và là trừ nếu bạn cần một số lẻ.
:::

Với $N$ electron, bảng có $N$ hàng và $N$ cột, và số dưới dấu căn là $N! = 1 \times 2 \times \dots \times N$. Đó cũng là số các số hạng. Mười electron của neon cần $10! = 3\,628\,800$ số hạng. Không ai viết chúng ra. Bạn chỉ cần biết những hàng nào có trong bảng, nghĩa là những trạng thái nào đã được lấp đầy.

## Năm electron trong một cái hộp

::: example ex:idp-five (Năng lượng của năm hạt)
Một cái hộp dài $\qty{1.00}{nm}$ chứa năm electron. Hãy bỏ qua lực đẩy giữa chúng. (a) Năng lượng thấp nhất là bao nhiêu? (b) Nó sẽ là bao nhiêu với năm boson có cùng khối lượng?

*Cách làm.* Các mức là $E_n = n^2E_1$, với $E_1 = h^2/8m_\mathrm{e}L^2 = \qty{0.376}{eV}$ (@eq:sst-box). Lấp chúng từ dưới lên. Mỗi mức nhận hai electron, mỗi hướng của spin một electron.

*(a)* Hai electron vào mức 1, hai electron vào mức 2, và electron thứ năm phải lên mức 3, @fig:idp-five. Tổng là $2 \times 1 + 2 \times 4 + 9 = 19$ đơn vị $E_1$, tức $\qty{7.14}{eV}$.

*(b)* Các boson đều được phép ngồi ở trạng thái thấp nhất. Tổng là $5E_1 = \qty{1.88}{eV}$.

*Đọc kết quả.* Năm electron cần năng lượng lớn gần gấp bốn lần, mà trong phép tính không có lực nào giữa chúng. Năng lượng trung bình của một electron là $3{,}8\,E_1$. Thêm electron thứ sáu, và mức 3 vẫn còn chỗ. Electron thứ bảy phải trả giá cho mức 4.
:::

::: figure fig:idp-five {fig=q2-10-five width=0.9}
Năm hạt trong một cái hộp, ở trạng thái có năng lượng thấp nhất. (a) Electron. Các mũi tên chỉ hai hướng của spin. (b) Boson có spin 0.
:::

Ở đây bạn thấy vì sao vật chất chiếm chỗ. Mỗi electron mới phải lên một mức cao hơn hoặc tìm một chỗ mới. Nếu bạn ép cái hộp lại, mọi mức đều đi lên theo $1/L^2$, và cái hộp đã được lấp đầy chống lại.

## Trở lại với neon

Bây giờ bạn nói được có gì sai ở một nguyên tử mà mọi electron đều ở 1s. Đường màu đen trong @fig:idp-no-rule được tính cho những nguyên tử như thế. Nó có tính đến lực đẩy, theo cách của một bài tập ở cuối chương (@exr:idp-all-in-one). Với heli, quy tắc không làm khác đi điều gì, và giá trị tính được $\qty{23}{eV}$ gần với giá trị đo $\qty{24.6}{eV}$. Đến liti thì hai bên tách ra. Electron thứ ba của nó đáng lẽ phải được giữ với $\qty{34}{eV}$, mà thực tế chỉ cần $\qty{5.4}{eV}$ để lấy nó đi. Ở natri, tỉ số đã tăng lên 31.

::: figure fig:idp-no-rule {fig=q2-10-no-rule width=0.9}
Năng lượng lấy đi một electron. Các chấm là giá trị đo [@kramida2026]. Đường nối là giá trị tính cho những nguyên tử mà mọi electron đều được ngồi ở 1s.
:::

Trong neon, mười electron lấp đầy các trạng thái thấp nhất: hai ở 1s, hai ở 2s và sáu ở 2p. Electron thứ mười một của natri thấy tất cả đều đã có chủ. Nó phải lên 3s, ở tít phía ngoài, và ở đó nó dễ bị lấy đi. Còn lại hai câu hỏi. Vì sao 2s và 2p cùng nhau làm thành một lớp đầy? Và vì sao electron này được giữ với $\qty{5.1}{eV}$, chứ không phải với $\qty{1.5}{eV}$ của mức 3 trong hiđrô? @sec:idp-screening và @sec:idp-periodic-table sẽ trả lời.

::: check chk:idp-pauli
1. Hai electron trong một nguyên tử có thể giống nhau ở $n$, $l$ và $m_l$ không? Ba electron thì sao?
2. Ba electron ở trong một cái hộp, và cả ba có spin hướng lên. Chúng lấp những mức nào, và năng lượng là bao nhiêu theo đơn vị $E_1$?
3. Hai neutron và hai proton ngồi ở trạng thái thấp nhất của một hạt nhân. Điều này có phá vỡ nguyên lí không?
:::

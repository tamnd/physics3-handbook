---
title: Đối xứng là gì
source: content/Q3-advanced-quantum-mechanics/01-symmetry/01-sym-what.md
source_hash: "f00f2996"
translator: agent
reviewed_by: ""
---

Bạn tỉnh dậy trong một phòng thí nghiệm không có cửa sổ. Có thể trong đêm ai đó đã dời toà nhà đi một kilômét, hoặc xoay nó một chút. Bạn có đủ mọi dụng cụ mình muốn. Bạn có tìm ra được chuyện gì đã xảy ra không?

Bạn đo các mức của hiđrô. Bạn cho một vật nặng dao động trên lò xo. Bạn bắn electron qua một tinh thể rồi nhìn hoa văn hiện ra. Kết quả nào cũng giống hệt hôm qua. Các định luật của tự nhiên không nói chúng đúng ở đâu, và không nêu tên một hướng nào. Nhưng trên bàn có một la bàn, và bây giờ kim của nó chỉ vào một bức tường khác. Vậy là rốt cuộc bạn vẫn nhận ra phép quay. Lí do là kim la bàn cảm thấy Trái Đất, mà Trái Đất thì không ai xoay.

Đó là bài học đầu tiên. Một phép biến đổi chỉ không bị phát hiện khi nó được làm với tất cả những gì tham gia. Đối xứng là một phép biến đổi mà không thí nghiệm nào *bên trong* hệ đã biến đổi nhận ra được.

## Phép thử thứ nhất: xác suất

Một thí nghiệm có thể nhận ra được điều gì? Trong cơ học lượng tử, câu trả lời lúc nào cũng là một. Một dụng cụ chuẩn bị trạng thái $\lvert\psi\rangle$. Dụng cụ thứ hai hỏi hệ có ở trạng thái $\lvert\phi\rangle$ không. Câu trả lời "có" đến với xác suất $|\langle\phi\vert\psi\rangle|^2$.

Bây giờ hãy biến đổi cả hai dụng cụ theo cùng một cách, chẳng hạn xoay chúng. Dụng cụ thứ nhất chuẩn bị một trạng thái mới $\lvert\psi'\rangle$, và dụng cụ thứ hai hỏi về một trạng thái mới $\lvert\phi'\rangle$. Nếu không thể nhận ra phép quay, xác suất phải như cũ:
$$ |\langle\phi'\vert\psi'\rangle|^2 = |\langle\phi\vert\psi\rangle|^2 . $$ {#eq:sym-test-one}
Điều này phải đúng với mọi cặp trạng thái. @fig:sym-devices minh hoạ nó với spin. Xoay cả hai nam châm, và phần nguyên tử đi qua vẫn như cũ. Chỉ xoay một nam châm, và phần ấy thay đổi. Chẳng có gì lạ, vì khi đó có thứ đã bị bỏ lại.

::: figure fig:sym-devices {fig=q3-01-devices width=1}
Hai nam châm nối tiếp nhau, nhìn dọc theo chùm. Nguyên tử ra khỏi nam châm thứ nhất với spin dọc theo mũi tên của nó. Cột bên cạnh cho biết phần nguyên tử qua được cả nam châm thứ hai. (a) Hai mũi tên làm thành góc $60°$. (b) Cả hai nam châm được xoay đi $40°$. (c) Chỉ nam châm thứ hai được xoay đi $40°$. Các vạch ngắn đánh dấu hướng cũ.
:::

## Phép thử thứ hai: định luật

Giữa hai dụng cụ, thời gian trôi và trạng thái chuyển động. Thí nghiệm nhờ thế có cơ hội thứ hai để nhận ra phép biến đổi. Hãy lấy trạng thái, biến đổi nó, rồi để nó chạy trong thời gian $t$. Hoặc để nó chạy trước rồi mới biến đổi. Nếu hệ đã biến đổi vẫn theo định luật cũ, cả hai cách dẫn đến cùng một trạng thái:
$$ \hat{U}(t)\,\lvert\psi'\rangle = \bigl(\hat{U}(t)\,\lvert\psi\rangle\bigr)' . $$ {#eq:sym-test-two}
Ở đây $\hat{U}(t)$ là toán tử đưa trạng thái đi một khoảng thời gian $t$ (@eq:brk-evolution), còn dấu phẩy chỉ phép biến đổi. Bạn đã thấy cảnh này ở @fig:cmt-symmetry. Ở đó, một bó sóng được dời đi trước rồi mới chờ, hoặc ngược lại.

Một phép biến đổi của mọi trạng thái vượt qua cả hai phép thử gọi là một **phép biến đổi đối xứng** của hệ. Từ *mọi* rất quan trọng. Bạn phải nói điều gì xảy ra với từng trạng thái, chứ không chỉ với trạng thái mình thích.

Hai phép thử độc lập với nhau. Hãy lấy electron của nguyên tử hiđrô và dời hàm sóng của nó sang bên $\qty{0.1}{nm}$, nhưng để proton ở yên chỗ cũ. Mọi tích trong giữa các trạng thái của electron vẫn như trước, nên phép thử thứ nhất được vượt qua. Nhưng electron ở trạng thái cơ bản thì sẽ đứng yên mãi, còn electron bị dời thì rơi trở lại về phía proton. Phép thử thứ hai thất bại. Bây giờ hãy dời cả electron lẫn proton. Cả hai phép thử đều được vượt qua.

Phép thử thứ nhất chỉ nói về các trạng thái và xác suất của chúng. Hai mục sau tìm xem những phép biến đổi nào vượt qua nó. Phép thử thứ hai nói về định luật. Bạn cần đến nó từ Mục 4.

::: example ex:sym-stretch (Phóng to mọi thứ được không?)
Hãy tưởng tượng qua một đêm, mọi nguyên tử đều rộng ra gấp đôi. Bạn có nhận ra được không?

*Phép biến đổi.* Hàm sóng $\psi(x)$ trở thành hàm $\psi'(x) = \psi(x/2)/\sqrt2$. Nó giữ nguyên hình dạng và rộng gấp đôi. Thừa số $1/\sqrt2$ giữ cho xác suất toàn phần bằng 1.

*Phép thử thứ nhất.* Trong tích trong của hai hàm đã biến đổi, đặt $x = 2u$:
$$ \int_{-\infty}^{\infty}\frac{\phi^*(x/2)}{\sqrt2}\,\frac{\psi(x/2)}{\sqrt2}\,\mathrm{d}x = \int_{-\infty}^{\infty}\phi^*(u)\,\psi(u)\,\mathrm{d}u . $$
Mọi tích trong đều giữ nguyên, nên phép thử thứ nhất được vượt qua.

*Phép thử thứ hai.* Trạng thái cơ bản của hiđrô đứng yên. Một trạng thái rộng gấp đôi thì không có năng lượng xác định. Nó bắt đầu chuyển động ngay, nên phép thử thứ hai thất bại.

*Đọc kết quả.* Nguyên tử có kích thước của riêng nó, do $\hbar$, khối lượng và điện tích của electron quy định. Vậy "mọi thứ to gấp đôi" không phải là một đối xứng của tự nhiên. Sáng dậy bạn sẽ nhận ra.
:::

Thêm một lời về cách nói. Sách này luôn biến đổi *vật* và để yên các trục. Một phép dời $b$ đưa trạng thái sang phải. Có những sách để yên vật và dời các trục sang trái. Cuối cùng các con số như nhau, nhưng dấu trong những công thức dọc đường thì ngược nhau. Khi so hai quyển sách, hãy xem điều này trước tiên.

## Một vòng ba nguyên tử

Trong chất khí loãng giữa các vì sao có một phân tử gồm ba nguyên tử hiđrô đã mất một electron. Takeshi Oka là người đầu tiên thấy quang phổ hồng ngoại của nó trong phòng thí nghiệm [@oka1980], và về sau người ta tìm thấy nó trong những đám mây giữa các vì sao [@geballe1996]. Ba proton của nó nằm ở đỉnh của một tam giác đều có cạnh dài chừng $\qty{0.09}{nm}$. Vòng này cho phép những phép biến đổi nào?

Định luật của phân tử chỉ biết các khoảng cách giữa các hạt của nó. Vậy một phép biến đổi của vòng được chấp nhận nếu nó giữ nguyên mọi khoảng cách. Bạn đếm được chúng trên đầu ngón tay, @fig:sym-ring. Bạn có thể không làm gì cả. Bạn có thể quay vòng đi $120°$ hoặc $240°$. Và bạn có thể lấy đối xứng nó qua một trong ba đường thẳng, mỗi đường đi qua một đỉnh. Tất cả là sáu.

::: figure fig:sym-ring {fig=q3-01-ring width=1}
Sáu đối xứng của một vòng ba nguyên tử giống nhau. Các số cho biết mỗi nguyên tử đã đi đến đâu. Hàng trên là vòng lúc đầu, phép quay $120°$ và phép quay $240°$. Hàng dưới là ba phép lấy đối xứng gương. Đường đứt nét là đường của gương.
:::

Bây giờ hãy cho vòng một electron, như trong @exr:cmt-ring. Trạng thái của nó là danh sách ba biên độ $(u, v, w)$, mỗi nguyên tử một biên độ. Phép quay $\hat{R}$ đưa biên độ của nguyên tử 1 đến chỗ 2. Biên độ của 2 đi đến chỗ 3, và biên độ của 3 đi đến chỗ 1. Gương $\hat{M}_3$ để yên nguyên tử 3 và hoán đổi hai nguyên tử kia. Viết thành bảng số, chúng là
$$ \hat{R} = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} , \qquad \hat{M}_3 = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:sym-ring-tables}

Hãy làm liên tiếp hai trong sáu phép ấy. Không thí nghiệm nào nhận ra phép thứ nhất, cũng không thí nghiệm nào nhận ra phép thứ hai, nên không thí nghiệm nào nhận ra cả hai. Kết quả lại phải là một trong sáu phép. Hãy thử xem. Gương trước rồi quay sau biến $(u, v, w)$ thành $(w, v, u)$, và đó là cái gương để yên nguyên tử 2. Quay trước rồi gương sau cho $(u, w, v)$, tức là gương của nguyên tử 1. Vậy thứ tự là quan trọng. Mỗi phép cũng được làm ngược lại bằng một trong sáu phép. Các nhà toán học gọi một tập hợp như thế là một *nhóm*, và họ biết rất nhiều điều về nó (math3:A3).

## Định luật có đối xứng, không phải từng trạng thái

Đặt electron lên nguyên tử 1. Trạng thái $(1, 0, 0)$ của nó chẳng đối xứng chút nào. Phép quay biến nó thành một trạng thái khác, $(0, 1, 0)$. Như thế có phải tính đối xứng của vòng đã bị phá vỡ không?

Không. Đối xứng không nói rằng trạng thái nào cũng trông như cũ sau phép biến đổi. Nó nói rằng trạng thái đã biến đổi cũng có thể có, và mọi điều nó làm là bản sao đã biến đổi của điều mà trạng thái cũ làm. Giả sử electron ở nguyên tử 1 cần một thời gian nào đó để đến nguyên tử 2. Khi ấy electron ở nguyên tử 2 cần đúng thời gian đó để đến nguyên tử 3. Lực của Mặt Trời như nhau theo mọi hướng, vậy mà không hành tinh nào chạy trên một đường tròn đúng nghĩa. Quỹ đạo của nó có thể nằm theo hướng bất kì, và đó mới là điều mà đối xứng hứa hẹn.

Có những trạng thái mà cả sáu phép đều để yên, chẳng hạn $(1, 1, 1)/\sqrt3$. Một trạng thái như thế là đặc biệt. Trong vòng này, nó là trạng thái cơ bản, như bạn sẽ thấy ở Mục 4.

::: check chk:sym-what
1. Phòng thí nghiệm của bạn bị lật nghiêng $90°$, và bức tường cũ bây giờ là sàn. Những thí nghiệm nào nhận ra điều đó? Lẽ ra phải lật thêm cái gì?
2. Làm phép quay $\hat{R}$ bốn lần liên tiếp. Đó là phép nào trong sáu phép?
3. Một electron chuyển động trong một chiếc hộp. Bạn dời hàm sóng của nó sang bên một phần mười chiều dài hộp, còn hộp thì đứng yên. Phép thử nào trong hai phép thử thất bại?
:::

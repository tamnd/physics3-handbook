---
title: Đếm các trạng thái
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/04-hyd-counting.md
source_hash: "1618bd0d"
translator: agent
reviewed_by: ""
---

Trên một mức, nguyên tử hiđrô có bao nhiêu trạng thái khác nhau? Trong hình lập phương, sáu mức đầu tiên có 1, 3, 3, 3, 1 và 6 trạng thái, và chẳng thấy quy tắc đơn giản nào (@sec:agm-box). Hiđrô thì có một quy tắc đơn giản. Đơn giản đến mức bạn nên hỏi vì sao.

## Các số lẻ ghép thành hình vuông

Với mức $n$, số $l$ đi từ 0 đến $n - 1$. Mỗi $l$ mang theo $2l + 1$ giá trị của $m_l$. Vậy mức $n = 3$ có $1 + 3 + 5 = 9$ trạng thái: một 3s, ba 3p và năm 3d. Các số $2l + 1$ là các số lẻ. Cộng $n$ số lẻ đầu tiên thì luôn được một số chính phương:
$$ \sum_{l = 0}^{n - 1}(2l + 1) = n^2 . $$ {#eq:hyd-squares}
Bạn nhìn ra điều này mà không cần đại số, @fig:hyd-squares. Quanh một hình vuông $l \times l$ ô, bạn đặt được một đường viền gồm $2l + 1$ ô, và thế là có hình vuông kế tiếp.

::: figure fig:hyd-squares {fig=q2-08-squares width=1}
Mỗi ô là một trạng thái. Mỗi giá trị mới của $l$ đặt một đường viền quanh hình vuông trước đó. Mức $n$ có $n \times n$ trạng thái.
:::

Electron còn có spin với hai khả năng (@sec:stg-spin). Lực Coulomb không để ý gì đến nó. Vậy kể cả spin thì có $2n^2$ trạng thái: 2, 8, 18, 32, và cứ thế. Có thể bạn đã gặp những số này trong hoá học. Chúng trở lại ở Chương 10, khi nhiều electron cùng phải tìm chỗ.

## Hai lí do cho một năng lượng

Vì sao chín trạng thái có chung một năng lượng? Với một số trạng thái thì lí do đã biết. Mọi trạng thái có cùng $l$ chỉ khác nhau ở hướng của mômen động lượng. Tự nguyên tử không có hướng nào cả, nên năng lượng không thể phụ thuộc vào hướng. Điều này đúng cho mọi lực hướng về một tâm.

Nhưng vì sao 3s, 3p và 3d lại trùng nhau? Các hàm của khoảng cách của chúng chẳng giống nhau chút nào. Các giếng của chúng trong @fig:hyd-wells cũng khác nhau, cái có đồi, cái không. Không phép quay nào biến được 3s thành 3p. Trong giếng tròn, các mức có $l$ khác nhau quả thật khác nhau (@fig:agm-round-well). Vậy sự trùng nhau thứ hai này cần một lí do thứ hai, và lí do ấy phải dính đến lực $1/r^2$.

Cơ học cũng từng có câu đố này, và ở đó bạn nhìn thấy được lí do. Lấy một hành tinh đi trên đường tròn và một hành tinh khác đi trên đường elip. Chúng có cùng năng lượng nếu trục dài của elip dài bằng đường kính của đường tròn. Elip có mômen động lượng nhỏ hơn. Vậy một năng lượng đi với nhiều giá trị của mômen động lượng. Hơn nữa, elip khép kín: sau một vòng, hành tinh trở về đúng chỗ cũ, và trục dài của nó mãi mãi chỉ về cùng một ngôi sao, @fig:hyd-ellipses. Đứng sau điều này là một đại lượng, vectơ tâm sai (@eq:eccentricity-vector). Nó chỉ dọc theo trục dài và không thay đổi.

::: figure fig:hyd-ellipses {fig=q2-08-ellipses width=1}
(a) Với lực $1/r^2$, đường elip khép kín, dù nó có hình dạng nào. Hai quỹ đạo ở đây có cùng năng lượng. Đường tròn có mômen động lượng lớn hơn. (b) Thêm một lực hút nhỏ ở gần tâm. Quỹ đạo không khép kín nữa, và trục dài của nó quay.
:::

Trong cơ học lượng tử cũng có vectơ ấy, dưới dạng một toán tử. Nó giao hoán với hàm Hamilton của hiđrô, nhưng không giao hoán với $\hat{L}^2$. Vậy nó dẫn được từ một trạng thái 3s sang một trạng thái 3p mà không làm năng lượng thay đổi. Đó là lí do thứ hai. Bây giờ hãy làm lực sai lệch đi một chút. Elip bắt đầu quay, vectơ không còn là hằng số, và các mức hẳn phải tách xa nhau. Có đúng thế không?

## Natri: cùng cái giếng ấy, sâu hơn ở giữa

Nguyên tử natri có mười một electron. Mười electron tạo thành một cái lõi nhỏ, còn electron cuối cùng chủ yếu chuyển động ở bên ngoài. Ở đó nó chịu điện tích $+e$, như trong hiđrô. Nhưng khi lặn vào lõi, nó chịu tác dụng của hạt nhân nhiều hơn. Ở gần tâm, lực hút mạnh hơn trường hợp $1/r$.

Điều đó làm các mức thay đổi ra sao? Dạng thật của phần hút thêm này rất rắc rối. Vậy hãy lấy một dạng đơn giản mà ta không phải tính lại từ đầu: thêm số hạng $-\beta/\rho^2$ với một số nhỏ $\beta$.

::: derivation der:hyd-defect (Lực hút thêm ở gần tâm)
*Một số l mới.* Dấu ngoặc của @eq:hyd-unitless bây giờ là $\frac{l(l + 1) - \beta}{\rho^2} - \frac2\rho$. Viết tử số thành $l'(l' + 1)$, với một số $l'$ nhỏ hơn $l$ một chút. Gọi hiệu của chúng là $\delta$, tức là $l' = l - \delta$.

*Lời giải cũ.* Phương trình có dạng như trước, chỉ thay $l$ bằng $l'$. Trong Mục 3, không chỗ nào ta dùng đến việc $l$ là số nguyên. Vậy chuỗi dừng nếu $\kappa\,(k + l' + 1) = 1$.

*Các mức.* Bây giờ $k + l' + 1 = k + l + 1 - \delta = n - \delta$. Vậy
$$ \varepsilon = -\frac{1}{(n - \delta)^2} . $$ {#eq:hyd-defect}
:::

Số $\delta$ là độ hụt lượng tử của @eq:bhr-quantum-defect. Rydberg đã tìm ra nó từ các vạch của natri vào năm 1890. Mô hình đơn giản của ta nói hai điều về nó. Thứ nhất, $\delta$ phụ thuộc vào $l$, vì $\beta = \delta\,(2l + 1 - \delta)$: với cùng một $\beta$, $l$ lớn hơn thì $\delta$ nhỏ hơn. Thứ hai, $\delta$ không phụ thuộc vào $n$.

::: example ex:hyd-sodium (Độ hụt có như nhau ở mọi mức không?)
Electron cuối cùng của natri có năng lượng liên kết 5,139, 3,035 và $\qty{1.522}{eV}$ ở 3s, 3p và 3d. Ở 4s, 4p và 4d, các năng lượng ấy là 1,948, 1,386 và $\qty{0.856}{eV}$ (@tbl:bhr-sodium-defects). Hãy kiểm tra hai điều nói trên.

*Cách làm.* Theo @eq:hyd-defect, $n - \delta = \sqrt{\qty{13.606}{eV}/|E|}$.

*Với $n = 3$.* Các căn là 1,627, 2,117 và 2,990. Vậy $\delta = 1{,}373$, 0,883 và 0,010 cho s, p và d.

*Với $n = 4$.* Các căn là 2,643, 3,133 và 3,987. Vậy $\delta = 1{,}357$, 0,867 và 0,013.

*So sánh.* Đi từ s đến d, độ hụt giảm gần như về không. Từ $n = 3$ đến $n = 4$, với s và p nó chỉ thay đổi khoảng 1 hay 2 phần trăm. Vậy cả hai điều đều đúng.

*Giới hạn.* Độ lớn của độ hụt lại là chuyện khác. Với $l = 0$, mô hình này không cho $\delta$ nào lớn hơn $\frac12$, dù $\beta$ là bao nhiêu, còn natri có 1,37. Cái lõi thật lớn hơn một sai lệch nhỏ rất nhiều.
:::

@fig:hyd-sodium cho thấy lí do ngay trong các hàm sóng. Quả đồi của @fig:hyd-wells giữ electron có $l = 2$ ở ngoài lõi. Electron có $l = 0$ không gặp quả đồi nào trước mặt, và nó đi vào. Trong trạng thái 3s của hiđrô, electron ở gần hơn $a$ trong 10 trên 1000 phép đo. Ở 3p thì chỉ 1 trên 1000, còn ở 3d thì hầu như không bao giờ. Vậy 3s nằm thấp nhất, rồi đến 3p, rồi đến 3d. Vì thế đèn natri có màu vàng: ánh sáng ấy đến từ bước nhảy từ 3p xuống 3s, mà trong hiđrô thì không có bước nhảy này.

::: figure fig:hyd-sodium {fig=q2-08-sodium width=1}
(a) Khả năng gặp electron ở khoảng cách $r$, với các trạng thái 3s, 3p và 3d của hiđrô. Dải xám kéo ra đến $a$. Phần lớn lõi của natri nằm trong đó. (b) Các mức $n = 3$ của hiđrô và của natri.
:::

Vậy có đủ $n^2$ trạng thái trên một mức là dấu hiệu của một electron duy nhất và một lực hút $1/r$ thuần tuý. Mọi nguyên tử khác đều phá quy tắc này. Ngay cả hiđrô cũng phá nó, nhưng chỉ vài phần trong $10^5$. Bạn sẽ biết vì sao ở Chương 11.

::: check chk:hyd-counting
1. Mức $n = 5$ có bao nhiêu trạng thái, kể cả spin? Trong số đó, bao nhiêu trạng thái có $l = 3$?
2. Với giếng nào trong ba giếng của @fig:agm-centrifugal thì năng lượng phụ thuộc vào $m_l$?
3. Quỹ đạo của một hành tinh quay chậm trong mặt phẳng của nó. Bạn biết được gì về lực?
:::

---
title: Cách hạt nhân bao xa?
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/05-hyd-radial.md
source_hash: "f755008b"
translator: agent
reviewed_by: ""
---

Trong nguyên tử hiđrô, electron ở cách proton bao xa? Nghe thì câu hỏi này chỉ có một câu trả lời, và vào năm 1913 thì đúng là như thế. Trong cơ học lượng tử, bạn gặp được electron ở mọi khoảng cách. Vậy phải hỏi cho chính xác hơn, và có vài cách để làm việc đó. Với trạng thái cơ bản, bốn câu hỏi hay có bốn câu trả lời khác nhau.

## Mật độ tại một điểm, hay khả năng trong một lớp vỏ

Hãy nhìn lại bức hình mở đầu. Các chấm dày nhất ở proton. Mật độ $|\psi|^2 = e^{-2\rho}/\pi a^3$ lớn nhất tại $\rho = 0$, rồi từ đó giảm dần. Vậy nếu bạn giữ một chiếc hộp tí hon ở đâu đó để chờ electron thì chỗ tốt nhất để đặt hộp là ở proton.

Bây giờ hãy hỏi theo cách khác. Đừng để ý đến hướng, chỉ ghi lại khoảng cách. Khi đó bạn gom mọi electron trong một lớp vỏ mỏng quanh proton. Ở gần proton, lớp vỏ nhỏ và chứa được ít chỗ. Ở xa thì nhiều chỗ, nhưng đám mây loãng. Ở giữa có một khoảng cách tốt nhất, @fig:hyd-point-shell.

Xác suất cho mỗi đoạn khoảng cách gọi là **mật độ xác suất theo bán kính**. Theo @eq:agm-shell, nó bằng $|u|^2$. Với trạng thái cơ bản, nó là
$$ |u|^2 = \frac{4}{a}\,\rho^2\,e^{-2\rho} . $$ {#eq:hyd-shell}
Thừa số $\rho^2$ đến từ chỗ trống trong lớp vỏ, còn $e^{-2\rho}$ đến từ mật độ. Giá trị lớn nhất nằm ở nơi đạo hàm của $\rho^2e^{-2\rho}$ bằng không, tức là ở $\rho = 1$. Vậy khoảng cách dễ gặp nhất là $a$. Người ta gặp electron nhiều nhất ở khoảng cách của đường tròn Bohr, dù nó không chạy trên đường tròn ấy.

::: figure fig:hyd-point-shell {fig=q2-08-point-shell width=1 interactive=hyd-shell}
Trạng thái cơ bản qua ba đường cong. (a) Mật độ tại một điểm lớn nhất ở proton. (b) Khả năng trong một lớp vỏ bằng không ở proton và lớn nhất ở $r = a$. (c) Phần của mọi phép đo rơi vào trong quả cầu bán kính $r$. Trong hình động, hãy chọn một trạng thái rồi đổi kích thước quả cầu.
:::

## Phần nằm trong một quả cầu

Hãy cộng các lớp vỏ từ proton ra đến khoảng cách $\rho$. Tích phân của @eq:hyd-shell tính được bằng hai lần tích phân từng phần, và kết quả là
$$ P(\rho) = 1 - (1 + 2\rho + 2\rho^2)\,e^{-2\rho} . $$ {#eq:hyd-share}

::: example ex:hyd-share (Bên trong đường tròn Bohr)
Bao nhiêu lần thì electron ở trong quả cầu có bán kính bằng đường tròn Bohr? Quả cầu phải lớn chừng nào để chứa nó trong 90 trên 100 phép đo?

*Bên trong $a$.* $P(1) = 1 - 5\,e^{-2} = 1 - 5 \times 0{,}1353 = 0{,}323$. Vậy là 32 trên 100 phép đo.

*Chín mươi phần trăm.* Giải $P(\rho) = 0{,}9$ bằng cách thử. $P(2{,}5) = 0{,}875$, $P(3) = 0{,}938$ và $P(2{,}7) = 0{,}905$. Bớt đi một chút, $\rho = 2{,}66$ cho 0,900. Quả cầu có bán kính $2{,}66\,a = \qty{141}{pm}$.

*Phía ngoài điểm quay lại.* Một quả bóng có năng lượng của trạng thái cơ bản không thể đi xa hơn $2a$. $P(2) = 1 - 13\,e^{-4} = 0{,}762$. Vậy trong 24 trên 100 phép đo, người ta gặp electron ở vùng cấm.
:::

Con số 32 phần trăm có khớp với @fig:hyd-opening không? Ở đó khoảng một nửa số chấm nằm trong đường tròn đỏ. Nhưng bức hình cho thấy đám mây nhìn từ một phía. Nhiều chấm trong số ấy nằm ở trước hoặc sau quả cầu.

Bây giờ bạn gom được các câu trả lời:

| Câu hỏi | Trả lời cho trạng thái cơ bản |
| --- | --- |
| Mật độ lớn nhất ở chỗ nào? | ở proton, $r = 0$ |
| Khoảng cách nào hay gặp nhất? | $r = a$ |
| Một nửa số phép đo nằm trong khoảng cách nào? | $r = 1{,}34\,a$ |
| Trung bình của mọi khoảng cách là bao nhiêu? | $r = 1{,}5\,a$ |

: Bốn câu hỏi về khoảng cách, và bốn câu trả lời. {#tbl:hyd-distances}

Không câu trả lời nào là khoảng cách "thật". Mỗi câu thuộc về một cách riêng để dùng các số bạn đã đo. Vì thế, một câu như "bán kính của nguyên tử là $\qty{53}{pm}$" cần thêm một câu thứ hai, cho biết người ta đã hỏi điều gì.

## Sáu hàm đầu tiên

Với cỗ máy của @eq:hyd-recursion, bạn viết ra được trạng thái nào cũng được. Thừa số của khoảng cách trong $\psi$ là $R = u/r$, và $\psi = R\,Y_l^{m_l}$. @tbl:hyd-radial ghi sáu hàm đầu tiên, có cả thừa số đứng trước để tổng xác suất bằng 1.

| Trạng thái | $R$ theo đơn vị $a^{-3/2}$ | Số nút của $u$ | Khoảng cách trung bình |
| --- | --- | --- | --- |
| 1s | $2\,e^{-\rho}$ | 0 | $1{,}5\,a$ |
| 2s | $\frac{1}{\sqrt2}\,\bigl(1 - \frac12\rho\bigr)\,e^{-\rho/2}$ | 1 | $6\,a$ |
| 2p | $\frac{1}{2\sqrt6}\,\rho\,e^{-\rho/2}$ | 0 | $5\,a$ |
| 3s | $\frac{2}{3\sqrt3}\,\bigl(1 - \frac23\rho + \frac{2}{27}\rho^2\bigr)\,e^{-\rho/3}$ | 2 | $13{,}5\,a$ |
| 3p | $\frac{8}{27\sqrt6}\,\rho\,\bigl(1 - \frac16\rho\bigr)\,e^{-\rho/3}$ | 1 | $12{,}5\,a$ |
| 3d | $\frac{4}{81\sqrt{30}}\,\rho^2\,e^{-\rho/3}$ | 0 | $10{,}5\,a$ |

: Sáu hàm đầu tiên của khoảng cách, với $\rho = r/a$. {#tbl:hyd-radial}

::: figure fig:hyd-radial {fig=q2-08-radial width=1}
Sáu hàm $R$ đầu tiên. Chỉ các hàm s khác không ở proton. Ở đó chúng khởi đầu với cùng một chỗ gãy, còn các hàm khác khởi đầu như $\rho^{\,l}$. Mỗi ô có thang độ cao riêng.
:::

::: figure fig:hyd-shells {fig=q2-08-shells width=1}
Mật độ xác suất theo bán kính $|u|^2$ của cùng sáu trạng thái ấy. Mọi ô có cùng một thang. Các đường đứt nét là các bán kính của Bohr $a$, $4a$ và $9a$. Với 1s, 2p và 3d, giá trị lớn nhất nằm đúng ở đó.
:::

@fig:hyd-radial vẽ các hàm, còn @fig:hyd-shells cho thấy điều đáng kể khi nói về khoảng cách. Từ hình thứ hai, bạn đọc ra được bốn điều.

*Kích thước tăng như $n^2$.* Các trạng thái có $n = 2$ vươn xa gấp khoảng bốn lần trạng thái cơ bản. Với $n = 3$ thì khoảng chín lần. Năng lượng giảm như $1/n^2$, còn lực hút ở một khoảng cách cho năng lượng như $1/r$. Vậy các khoảng cách phải tăng như $n^2$. Giá trị trung bình chính xác là
$$ \langle r\rangle = \frac a2\,\bigl(3n^2 - l(l + 1)\bigr) . $$ {#eq:hyd-mean-r}
Ta lấy công thức này từ tài liệu [@landau1977]. Bạn kiểm tra được nó bằng @tbl:hyd-radial, và với 2p thì trong @exr:hyd-two-p.

*Có mặt các bán kính của Bohr.* Với $l$ lớn nhất của mỗi mức, @eq:hyd-top cho $|u|^2 \propto \rho^{2n}e^{-2\rho/n}$. Giá trị lớn nhất của nó nằm đúng ở $\rho = n^2$. Vậy cả danh sách bán kính của Bohr quay lại, trong vai khoảng cách dễ gặp nhất của các trạng thái có $l = n - 1$. Những trạng thái này không có nút, chỉ có một bướu, và chúng gần với các đường tròn của ông nhất.

*Cùng $n$, $l$ nhỏ thì ở xa hơn.* Khoảng cách trung bình của 2s là $6a$, còn của 2p là $5a$. Điều này gây ngạc nhiên, vì $l = 0$ đâu có quả đồi nào giữ electron ở xa.

*Thế mà $l$ nhỏ cũng có nghĩa là vào gần hơn.* Trạng thái 2s có một bướu nhỏ thứ hai ở gần proton. Trong 3,4 trên 100 phép đo, electron ở bên trong $a$. Với 2p thì con số ấy là 0,4 trên 100. Electron s là khách ở cả hai nơi, tít ngoài xa và sát bên trong. Một sao chổi trên đường elip hẹp cũng làm như vậy. Chính cái bướu nhỏ này cảm thấy lõi của natri.

::: example ex:hyd-second-node (Qua khoảng trống)
Ở trạng thái 2s, không bao giờ gặp electron tại $r = 2a$. Bao nhiêu lần thì gặp nó ở bên trong khoảng cách này? Và nó đi từ trong ra ngoài bằng cách nào?

*Phần bên trong.* Với $u = \frac{1}{\sqrt2}\,\rho\,(1 - \frac12\rho)\,e^{-\rho/2}$, tích phân của $u^2$ từ 0 đến 2 là $1 - 7\,e^{-2} = 0{,}053$. Vậy electron ở bên trong trong 5 trên 100 phép đo.

*Đường đi qua.* Câu hỏi ngầm coi electron là một viên bi nhỏ, phải đi qua mọi điểm giữa hai nơi. Trong một trạng thái dừng thì không có gì đi qua cả. Sóng có mặt ở cả hai phía cùng một lúc, như sợi dây dao động thành hai phần với một điểm đứng yên ở giữa. Phép đo tìm thấy electron ở phía này hoặc ở phía kia. Nếu bạn hỏi nó đã đi đường nào, trong trạng thái không có gì trả lời.
:::

Vậy câu đố ở phần mở đầu đã được giải một phần. Đường tròn của Bohr đánh dấu khoảng cách dễ gặp nhất, và các mức của ông là các mức chính xác. Cả hai đến từ cùng hai đơn vị, $a$ và $E_\mathrm{R}$. Còn các số nguyên thì đến từ những con sóng buộc phải tắt ở xa. Thứ không còn tồn tại là đường đi.

::: check chk:hyd-radial
1. Ở trạng thái cơ bản, $|\psi|^2$ lớn nhất tại proton, còn $|u|^2$ thì bằng không ở đó. Vì sao đây không phải là mâu thuẫn?
2. Dùng @eq:hyd-mean-r cho trạng thái có $n = 10$ và $l = 9$, rồi cho trạng thái có $l = 0$. Trạng thái nào vươn xa hơn, và gấp mấy lần?
3. Hai trạng thái nào của @fig:hyd-shells có phần gần proton lớn nhất? Chúng có gì chung?
:::

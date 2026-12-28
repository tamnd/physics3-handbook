---
title: "Thực hành: đọc giới hạn từ những phân tử thật"
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/08-cmt-molecules-lab.md
source_hash: "a03505dc"
translator: agent
reviewed_by: ""
---

Ở nhà bạn không có lò nung cho C70. Nhưng các bề rộng đo được của chùm thì ai cũng xem được, và hằng số Planck nằm ngay trong đó. Trong bài thực hành này, bạn sẽ gỡ chúng ra: bao nhiêu là bóng, và bao nhiêu là sóng? Một máy tính bỏ túi và tờ giấy có hai thang lôgarit là đủ.

::: lab lab:cmt-molecules (Động lượng phía sau khe) {kind=data data=nairz2002}
*Mục tiêu.* Tìm độ tản của động lượng phía sau năm khe, và kiểm tra $a \cdot \Delta p \approx h$. Tìm hiểu xem bạn có thể tin phương pháp của chính mình đến đâu.

*Các con số từ đâu ra?* Một chùm laser quét qua các phân tử ở $L = \qty{1.33}{m}$ phía sau khe và đếm chúng tại từng chỗ. Kết quả là một cái bướu, và @tbl:cmt-beam ghi bề rộng toàn phần $W$ của nó ở nửa chiều cao cho năm khe [@nairz2002]. Cái bóng $S$ được tính ra: đó là bề rộng mà những viên bi nhỏ sẽ cho, đã kể cả khe thứ nhất và chùm laser. Cột cuối cũng được tính ra, cho sóng. Bạn chỉ cần đến nó ở bước 6.

| Khe $a$ (µm) | $W$ đo được (µm) | Bóng $S$ (µm) | Sóng (µm) |
| --- | --- | --- | --- |
| 0,067 | $42{,}0 \pm 5{,}9$ | 16,02 | 42,74 |
| 0,269 | $22{,}45 \pm 0{,}46$ | 16,03 | 19,18 |
| 0,479 | $18{,}25 \pm 0{,}23$ | 16,04 | 17,47 |
| 0,667 | $17{,}55 \pm 0{,}21$ | 16,05 | 17,00 |
| 1,371 | $16{,}64 \pm 0{,}23$ | 16,15 | 16,55 |

: Chùm C70 phía sau năm khe. {#tbl:cmt-beam}

*Các bước làm.*

1. Nhìn vào cột $S$. Vì sao nó gần như không đổi, dù khe rộng ra 20 lần?
2. Lấy phần bóng ra. Hai nguyên nhân không liên quan gì đến nhau thì cộng theo bình phương, nên $q = \sqrt{W^2 - S^2}$. Hãy làm cho từng hàng.
3. Một phân tử rơi cách điểm giữa một khoảng $q$ thì đã nhận động lượng ngang $p\,q/L$, với $p = mv = \qty{2.79e-22}{kg.m/s}$. Nhưng $q$ là bề rộng ở nửa chiều cao. Muốn được khoảng đến chỗ tối đầu tiên, hãy chia cho 0,89. Vậy $\Delta p = p\,q/(0{,}89\,L)$.
4. Vẽ $\Delta p$ theo $a$, cả hai trên thang lôgarit. Vẽ đường $\Delta p = h/a$ vào cùng đồ thị.
5. Tính $a\,\Delta p/h$ cho từng khe. Ước lượng sai số của nó từ sai số của $W$: một lần lấy $W$ ở đầu trên, một lần lấy ở đầu dưới.
6. Kiểm tra phương pháp của bạn. Đặt các số của cột cuối vào chỗ của $W$, rồi làm lại các bước 2, 3 và 5. Những số này đến từ lí thuyết sóng thuần tuý, nên bạn biết kết quả đúng phải là bao nhiêu.
:::

## Bạn sẽ thấy gì

Bốn khe đầu cho động lượng từ 9 đến $\qty{1.7e-27}{kg.m/s}$. Khép khe lại thì động lượng tăng, @fig:cmt-lab-momentum. Những viên bi nhỏ thì sẽ có cùng một động lượng ngang sau mọi khe. Bây giờ đến các tích.

| Khe $a$ (µm) | $q$ (µm) | $\Delta p$ ($10^{-27}\,\unit{kg.m/s}$) | $a\,\Delta p/h$ | Kiểm tra với sóng |
| --- | --- | --- | --- | --- |
| 0,067 | 38,8 | 9,15 | $0{,}93 \pm 0{,}15$ | 0,94 |
| 0,269 | 15,7 | 3,70 | $1{,}5 \pm 0{,}1$ | 1,0 |
| 0,479 | 8,7 | 2,05 | $1{,}5 \pm 0{,}1$ | 1,2 |
| 0,667 | 7,1 | 1,67 | $1{,}7 \pm 0{,}1$ | 1,3 |
| 1,371 | 4,0 | 0,94 | $2{,}0 \pm 0{,}5$ | 1,8 |

: Kết quả cho năm khe, tính từ các số của @tbl:cmt-beam. {#tbl:cmt-lab-result}

::: figure fig:cmt-lab-momentum {fig=q2-06-lab-momentum width=1}
Độ tản của động lượng phía sau khe. Các chấm đặc là kết quả của @tbl:cmt-lab-result, các chấm rỗng là của các tác giả. Đường thẳng là $\Delta p = h/a$.
:::

Hằng số Planck hiện ra ở đó, đo bằng một cái khe và một chùm laser, sai không quá hai lần. Khe thay đổi 20 lần, còn tích chỉ thay đổi 2 lần.

*Vì sao tích cứ trôi dần lên?* Cột cuối cho câu trả lời. Ở đó bạn đã đưa sóng thuần tuý vào phương pháp của mình, mà nó cũng trôi, lên đến 1,8. Vậy phần lớn sự trôi này là do phương pháp. Cộng theo bình phương thì chính xác với độ lệch chuẩn, nhưng bạn đã dùng bề rộng ở nửa chiều cao. Chừng nào $q$ còn lớn hơn $S$ nhiều thì không sao. Khi $q$ nhỏ so với $S$, bạn đem hai số lớn gần bằng nhau trừ cho nhau, và mỗi chỗ sai nhỏ của phương pháp thành ra lớn. Với khe rộng, bạn không nên tin phương pháp này.

*Còn lại gì?* Ở $\qty{0.27}{\micro m}$, phép đo cho 1,5, còn phép kiểm tra cho 1,0. Chùm rộng hơn kết quả tính của ta $\qty{3}{\micro m}$, nhiều hơn hẳn sai số 0,5 của nó. Các tác giả cho biết bề rộng của khe có thể lệch $\qty{0.03}{\micro m}$. Điều đó làm chùm tính được thay đổi khoảng $\qty{1}{\micro m}$, không đủ để lấp khoảng chênh. Phép tính của ta còn thiếu gì nữa thì ta không biết. Một bản báo cáo trung thực phải nói ra điều ấy.

*Các tác giả đã làm gì?* Họ không trừ các bề rộng. Họ dùng hình dạng của cả cái bướu để loại chùm laser ra trước, và cũng trừ đi bề rộng của khe. Với các khe từ 0,07 đến $\qty{1.4}{\micro m}$, họ được những tích nằm giữa 0,7 và 1,2. Với toàn bộ các điểm đo, họ xác nhận $a\,\Delta p \approx h$.

*Phép đo này có kiểm tra giới hạn $\hbar/2$ không?* Không. Tích của các bề rộng này là $h$, mà $h$ lớn gấp 12,6 lần $\hbar/2$. Chưa ai tìm thấy một trạng thái nào ở dưới giới hạn, nhưng thí nghiệm này cũng không thể tìm ra trạng thái như thế. Nó kiểm tra xem sóng vật chất loe ra thế nào sau một mép sắc.

::: check chk:cmt-lab
1. Vì sao $p\,q/L$ là động lượng ngang? Trong đó có giả thiết nào về góc?
2. Lấy khe $\qty{0.067}{\micro m}$. Bề rộng thật của nó có thể nhỏ hơn $\qty{0.03}{\micro m}$. Điều đó làm tích thay đổi thế nào?
3. Nhóm muốn kiểm tra $h$ đến mức 5 %. Họ nên dùng khe hẹp hơn hay rộng hơn, và khó khăn sẽ là gì?
:::

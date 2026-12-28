---
title: Góc đo bằng radian
source: content/S15-energy-momentum-and-rotation/10-turning-motion/01-rot-angle.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Đồng hồ đo tốc độ của xe đạp đếm số vòng quay của bánh trước, nhờ một nam châm nhỏ gắn trên một nan hoa. Mỗi vòng quay, xe đạp lăn về phía trước một đoạn bằng chu vi lốp. Từ số vòng và kích thước bánh xe, đồng hồ tính ra quãng đường và tốc độ. Để đi từ góc tới quãng đường, ta cần một cách đo góc ăn khớp với độ dài. Mục này xây dựng cách đo đó.

## Radian

Hãy quay một bán kính của đường tròn quanh tâm, @fig:rot-radian. Đầu mút của bán kính chuyển động dọc theo đường tròn và vạch ra một cung. Góc gấp đôi thì cung gấp đôi, nên độ dài cung có thể dùng để đo góc. Tuy vậy, với cùng một góc, đường tròn lớn hơn cho cung dài hơn, nên ta chia độ dài cung cho bán kính.

Cho một góc có đỉnh ở tâm đường tròn bán kính $r$, chắn một cung có độ dài $s$. Số đo của góc theo radian là độ dài cung chia cho bán kính [@urone2022, Section 6.1; @ling2016, Section 10.1]:
$$ \theta = \frac{s}{r} . $$ {#eq:rot-radian}
Công thức này đúng khi đỉnh của góc ở tâm, và khi $s$ được đo dọc theo đường tròn, không phải theo đường thẳng. Đơn vị của cách đo này là **radian** (rad). Một radian là góc chắn cung có độ dài bằng bán kính (math3:S19, Chương 6).

Đặt một đoạn dây dài bằng bán kính dọc theo đường tròn, đoạn dây sẽ đánh dấu một góc \qty{1}{rad}, nhỏ hơn \qty{60}{°} một chút. Trong hình động, bạn có thể quay bán kính và quan sát cung và góc thay đổi, theo radian và theo độ.

::: figure fig:rot-radian {fig=s15-10-radian width=0.45 interactive=rot-radian}
Đường tròn có một bán kính quay được một radian. Hãy nhìn cung tô màu: cung này dài bằng bán kính.
:::

Cung và bán kính đều là độ dài, nên tỉ số của chúng không có đơn vị. Vậy góc đo bằng radian chỉ là một con số. Chữ rad chỉ cho biết con số đó là một góc đo bằng radian. Với một góc cho trước, cung và bán kính tăng theo cùng một tỉ lệ, nên radian có cùng độ lớn trên mọi đường tròn.

## Độ, radian và vòng

Một vòng trọn vẹn bằng bao nhiêu radian? Trong một vòng, cung là cả chu vi đường tròn, bằng $2\pi r$ theo hình học. Theo @eq:rot-radian, góc của một vòng là $2\pi r / r = 2\pi$ radian. Một vòng cũng bằng \qty{360}{°}, và vòng quay đôi khi được kí hiệu là rev, nên
$$ 2\pi\ \mathrm{rad} = \qty{360}{°} , \qquad \qty{1}{rad} \approx \qty{57.3}{°} . $$ {#eq:rot-turn}
Hệ thức thứ hai suy ra từ hệ thức thứ nhất: chia \qty{360}{°} cho $2\pi$, vào khoảng 6,28.

@fig:rot-dial (a) vẽ một mặt chia độ có cả hai thang đo. Nửa vòng là $\pi\ \mathrm{rad}$, một phần tư vòng là $\pi/2\ \mathrm{rad}$, còn \qty{45}{°} là $\pi/4\ \mathrm{rad}$. Một vòng lớn hơn sáu radian một chút, nên một radian nhỏ hơn một phần sáu vòng một chút.

Để đổi đơn vị, hãy nhân với một thừa số bằng một, như ở @sec:msr-units. Từ @eq:rot-turn, thừa số đổi từ độ sang radian là
$$ \frac{2\pi\ \mathrm{rad}}{\qty{360}{°}} = 1 . $$
Để đổi số vòng sang radian, hãy nhân số vòng với $2\pi\ \mathrm{rad}$. Trong chương này, bạn đổi góc bằng tay với $\pi$, nên chế độ của máy tính không quan trọng. Chế độ chỉ quan trọng khi tính sin hoặc cos của một góc. Khi đó hãy đặt máy tính theo đơn vị của góc đó.

::: example ex:rot-convert (Đổi độ và số vòng sang radian)
Cánh cửa mở ra một góc \qty{45}{°}, và bánh xe đạp quay được 2,5 vòng. Hãy cho biết mỗi góc theo radian, và tìm mỗi góc trên @fig:rot-dial.

Dữ kiện: góc \qty{45}{°}, và 2,5 vòng, mỗi vòng $2\pi\ \mathrm{rad}$.

Ước lượng: một radian vào khoảng \qty{57}{°}, nên \qty{45}{°} nhỏ hơn một radian một chút, khoảng \qty{0.8}{rad}. Một vòng lớn hơn \qty{6}{rad} một chút, nên 2,5 vòng vào khoảng \qty{15}{rad}.

*Góc tính bằng độ.* Nhân với thừa số suy ra từ @eq:rot-turn:
$$ \theta_1 = \qty{45}{°} \times \frac{2\pi\ \mathrm{rad}}{\qty{360}{°}} = \frac{\pi}{4}\ \mathrm{rad} = \qty{0.785}{rad} . $$

*Góc tính bằng vòng.* Mỗi vòng là $2\pi\ \mathrm{rad}$:
$$ \theta_2 = 2.5 \times 2\pi\ \mathrm{rad} = 5\pi\ \mathrm{rad} = \qty{15.7}{rad} . $$
Vậy \qty{45}{°} bằng $\pi/4\ \mathrm{rad}$, hay \qty{0.785}{rad}, còn 2,5 vòng bằng $5\pi\ \mathrm{rad}$, hay \qty{15.7}{rad}.

Đơn vị: trong thừa số, độ ở tử số và ở mẫu số triệt tiêu nhau, chỉ còn lại rad.

Kiểm tra: cả hai giá trị đều gần với ước lượng. Cùng thừa số đó đổi \qty{360}{°} thành $2\pi\ \mathrm{rad}$, đúng như phải có, và 0 vòng cho \qty{0}{rad}. Trên mặt chia độ, $\pi/4$ là vạch đầu tiên sau số 0. Góc $5\pi$ gồm hai vòng trọn vẹn và thêm nửa vòng, nên đường xoắn ốc ở @fig:rot-dial (b) kết thúc tại vạch $\pi$.
:::

::: figure fig:rot-dial {fig=s15-10-dial width=0.85}
(a) Mặt chia độ có thang độ ở ngoài và thang radian ở trong; góc tô màu là \qty{45}{°}, hay $\pi/4$ rad. (b) Đường xoắn ốc 2,5 vòng, ứng với góc $5\pi$ rad.
:::

## Độ dài cung

Mọi điểm của vật đang quay đều chuyển động trên một cung, và @eq:rot-radian cho độ dài cung đó. Nhân cả hai vế với $r$:
$$ s = r\theta . $$ {#eq:rot-arc}
Ở đây góc phải đo bằng radian, vì radian được định nghĩa từ chính tỉ số này. Nếu góc đo bằng độ, con số sẽ lớn gấp 57,3 lần. Đơn vị rad mất đi trong tích, nên bán kính tính bằng mét cho độ dài cung tính bằng mét.

Hãy nhìn lại cánh cửa của Chương 9 từ trên xuống, khi cửa mở một phần tư vòng, @fig:rot-door. Một phần tư vòng bằng $\pi/2 = 1{,}571$ radian. Tay nắm cửa, cách bản lề \qty{0.75}{m}, chuyển động trên một cung dài
$$ s = r\theta = \qty{0.75}{m} \times 1.571 = \qty{1.18}{m} . $$
Điểm giữa cửa, cách bản lề \qty{0.40}{m}, chỉ đi được $\qty{0.40}{m} \times 1{,}571 = \qty{0.63}{m}$. Cánh cửa là vật rắn, nên mọi điểm của cửa quay được cùng một góc. Cung của các điểm tăng tỉ lệ với khoảng cách tới trục quay, còn bản lề thì đứng yên.

::: figure fig:rot-door {fig=s15-10-door width=0.55}
Cánh cửa nhìn từ trên xuống, mở một phần tư vòng quanh bản lề. Tay nắm và điểm giữa cửa quay được cùng một góc, nhưng tay nắm đi trên cung dài hơn.
:::

Cũng quy tắc này cho quãng đường mà đồng hồ xe đạp hiển thị. Bánh xe có đường kính \qty{0.67}{m} thì có bán kính \qty{0.335}{m}. Trong một vòng, một điểm trên lốp đi được $\qty{0.335}{m} \times 2\pi = \qty{2.10}{m}$, bằng chu vi. Nếu lốp không trượt, xe đạp lăn về phía trước đúng đoạn này trong mỗi vòng. Trong 2,5 vòng, tức \qty{15.7}{rad}, xe lăn được $\qty{0.335}{m} \times 15{,}7 = \qty{5.26}{m}$.

## Góc quay của vật

Để nói vật đã quay được bao nhiêu, ta cần một con số chung cho cả vật. Hãy vẽ trên vật một đường thẳng từ trục quay ra ngoài, như một nan hoa trên bánh xe. Khi vật rắn quay quanh một trục cố định, mọi đường thẳng như vậy đều quay được cùng một góc. Góc mà vật quay được quanh một trục là **độ dịch chuyển góc** $\Delta\theta$ của vật, tính bằng radian. Trong chuyển động quay, đại lượng này đóng vai trò của độ dịch chuyển $\Delta x$ trên một đường thẳng.

Độ dịch chuyển góc có thể lớn hơn một vòng. Bánh xe quay được 2,5 vòng có $\Delta\theta = 5\pi\ \mathrm{rad}$, và phép đếm không bắt đầu lại sau mỗi vòng trọn vẹn. Đồng hồ xe đạp cũng đếm như vậy.

Độ dịch chuyển góc cũng có dấu, như mômen lực ở @sec:trq-turning-effect. Hãy chọn phía mà từ đó bạn nhìn dọc theo trục quay, và nói rõ phía đó. Nhìn từ phía đó, chuyển động quay ngược chiều kim đồng hồ là dương, còn quay cùng chiều kim đồng hồ là âm. Nhìn từ trên xuống, cánh cửa ở @fig:rot-door quay ngược chiều kim đồng hồ, nên $\Delta\theta = +\pi/2\ \mathrm{rad}$. Khi đóng lại, cửa quay được $-\pi/2\ \mathrm{rad}$, và độ dịch chuyển góc tổng cộng bằng không.

Vậy góc thuộc về cả vật, còn cung thuộc về từng điểm và tăng theo khoảng cách từ điểm đó tới trục quay. @sec:rot-angular-velocity chia độ dịch chuyển góc cho thời gian quay, và tìm xem vật quay nhanh đến đâu.

::: check chk:rot-angle
1. Đổi \qty{60}{°} sang radian, dưới dạng bội của $\pi$ và dưới dạng số thập phân.
2. Đổi \qty{3.0}{rad} sang độ.
3. Mũi khoan quay được 4 vòng trọn vẹn. Tìm độ dịch chuyển góc của mũi khoan theo radian.
4. Một điểm trên đĩa cách trục quay \qty{0.20}{m}, và đĩa quay được \qty{2.0}{rad}. Tìm độ dài cung mà điểm đó đi được. Rồi tìm khoảng cách tới trục của điểm đi được quãng đường gấp đôi.
5. Nhìn từ trên xuống, mâm xoay quay một phần tư vòng cùng chiều kim đồng hồ. Cho biết độ dịch chuyển góc của mâm theo radian, kèm theo dấu.
:::

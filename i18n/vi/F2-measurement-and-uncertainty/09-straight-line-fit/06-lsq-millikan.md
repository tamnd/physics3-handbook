---
title: Hằng số Planck từ năm 1916
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/06-lsq-millikan.md
source_hash: "d98df4f5"
translator: agent
reviewed_by: ""
---

Năm 1916, Robert Millikan công bố các hiệu điện thế hãm của ánh sáng chiếu lên natri, để kiểm tra định luật quang điện của Einstein [@millikan1916]. Định luật này là một đường thẳng, $V = (h/e)\nu - \phi/e$, với hệ số góc $h/e$. Các số đọc của ông xác định hệ số góc ấy tốt đến đâu, và phép khớp nên cân chúng thế nào?

## Hai giai đoạn khớp

Millikan chiếu sáu vạch của đèn thủy ngân lên một bề mặt natri mới cạo sạch. Với mỗi vạch, ông đặt bốn hoặc năm điện thế $P$ lên natri và đọc dòng điện qua độ lệch $D$ của điện kế. Dòng điện giảm về không tại số đọc hãm $P_\mathrm{s}$, và gần điểm đó $\sqrt{D}$ gần như là một đường thẳng theo $P$. Vì thế, phép khớp đầu tiên của $\sqrt{D}$ theo $P$ cho $P_\mathrm{s} = -A_1/B_1$, nơi đường thẳng cắt không. Tập Q1 làm đúng như vậy trong chương về hiệu ứng quang điện (@sec:pho-millikan). Tập đó tìm được cùng sáu số đọc: $-2{,}029$, $-1{,}462$, $-1{,}294$, $-0{,}887$, $-0{,}332$ và $+0{,}595$ V.

Các phép khớp đầu tiên còn cho độ bất định của mỗi $P_\mathrm{s}$, điều mà Tập Q1 không dùng đến. Mỗi phép khớp có trọng số bằng nhau, nên $u(A_1)$, $u(B_1)$ và $u(A_1, B_1)$ đến từ độ tản của nó theo @eq:lsq-s. $P_\mathrm{s}$ là tỉ số của hai tham số, nên
$$ u^2(P_\mathrm{s}) = \frac{u^2(A_1) + P_\mathrm{s}^2\, u^2(B_1) + 2 P_\mathrm{s}\, u(A_1, B_1)}{B_1^2} . $$ {#eq:lsq-u-ps}
Sáu giá trị của $u(P_\mathrm{s})$ nằm giữa 0,014 và 0,034 V, và chính Millikan ước sai số của một số đọc hãm vào khoảng 0,02 V. Bỏ số hạng hiệp phương sai, sáu giá trị sẽ là 0,05 đến 0,26 V, lớn gấp mười đến hai mươi lần với ba vạch đầu. Các số đọc nằm xa $P = 0$, nên $A_1$ và $B_1$ gần như tương quan hoàn toàn, và chỉ hiệp phương sai mới triệt tiêu được sai số chung đó.

Mỗi phép khớp đầu tiên chỉ có 2 hoặc 3 bậc tự do, nên bản thân các $u(P_\mathrm{s})$ này bất định từ 40 đến 50 phần trăm. Chúng vẫn dùng được để đặt trọng số, vì đường thẳng khớp chỉ phụ thuộc vào tỉ số giữa các trọng số.

## Phép khớp có trọng số

Các tần số đến từ bước sóng trong không khí, $\nu = c/\lambda$, và được biết chính xác hơn $P_\mathrm{s}$ rất nhiều, nên điều kiện thứ nhất của @sec:lsq-weighted được thỏa mãn. @fig:lsq-millikan cho thấy cả hai giai đoạn.

::: figure fig:lsq-millikan {fig=f2-09-millikan width=1}
Các số đọc của Millikan với natri, năm 1916. (a) Giai đoạn thứ nhất: $\sqrt{D}$ theo $P$ cho sáu vạch thủy ngân. Mỗi nhóm bốn hoặc năm điểm có đường bình phương tối thiểu riêng, kéo dài tới trục $\sqrt{D} = 0$. Các giao điểm là sáu số đọc hãm. (b) Giai đoạn thứ hai: các số đọc hãm theo tần số, từ $5{,}49 \times 10^{14}$ Hz đến $11{,}83 \times 10^{14}$ Hz, cùng đường thẳng có trọng số. Các thanh, bằng một độ bất định chuẩn lấy từ các phép khớp đầu tiên, nhỏ hơn các chấm. (c) Các phần dư của hình (b) theo đơn vị độ bất định của chúng, giữa $-2{,}3$ và $+1{,}3$.
:::

Phép khớp không trọng số lặp lại kết quả của Tập Q1: $h/e = (4{,}1712 \pm 0{,}0565) \times 10^{-15}$ V s, trong đó $u$ đến từ độ tản, $s = 0{,}028$ V. Với giá trị $e$ hiện nay, kết quả đó là $h = (6{,}683 \pm 0{,}091) \times 10^{-34}$ J s.

::: example ex:lsq-millikan (h/e từ phép đo natri của Millikan)
Khớp $P_\mathrm{s} = A + B\nu$ cho sáu số đọc với các trọng số $1/u^2(P_\mathrm{s})$. Tìm $h/e$ cùng độ bất định, và so sánh với giá trị chính xác.

*Ước lượng.* Từ vạch đầu đến vạch cuối, $P_\mathrm{s}$ tăng 2,62 V trong khi $\nu$ tăng $6{,}34 \times 10^{14}$ Hz. Hệ số góc vào khoảng $4{,}1 \times 10^{-15}$ V s.

*Giải.* Các trọng số chia cho sáu vạch lần lượt 26,7; 18,9; 10,7; 21,9; 17,4 và 4,5 phần trăm của tổng, theo thứ tự tần số. Vạch 2535 Å có $u$ lớn nhất và nhận trọng số nhỏ nhất. Theo @eq:lsq-b-w và @eq:lsq-u-b,
$$ B = h/e = (4.1588 \pm 0.0429) \times 10^{-15}\ \mathrm{V\,s} , \qquad A = (-4.3234 \pm 0.0332)\ \mathrm{V} , $$
với $r(A, B) = -0{,}976$. Từ năm 2019, giá trị chính xác là $h/e = 4{,}135668 \times 10^{-15}$ V s.

*Kiểm tra.* Hiệu là $0{,}0231 \times 10^{-15}$ V s, tức 0,54 lần $u(B)$. Các phần dư, theo đơn vị $u(P_\mathrm{s})$, là $+0{,}78$, $-0{,}73$, $-2{,}33$, $+1{,}33$, $+0{,}13$ và $-0{,}01$. Tổng bình phương có trọng số của chúng là 8,35 với 4 bậc tự do.

*Ý nghĩa.* Hệ số góc có trọng số cao hơn giá trị chính xác 0,56 phần trăm, còn hệ số góc không trọng số cao hơn 0,86 phần trăm. Cả hai đều nằm trong độ bất định của mình. Tổng 8,35 lớn hơn con số 4 mà các sai số độc lập với $u$ đúng sẽ cho trung bình. Vậy có thể các $u(P_\mathrm{s})$ quá nhỏ. Tỉ số Birge của Chương 8, 1,45, sẽ nâng $u(B)$ lên $0{,}062 \times 10^{-15}$ V s, và Chương 10 làm cho phép kiểm tra này chặt chẽ.
:::

Tung độ gốc và hệ số góc tương quan mạnh, $r = -0{,}976$, vì các tần số nằm xa $\nu = 0$. Tung độ gốc bằng $-\phi_\mathrm{C}/e$, do công thoát của cực góp bằng đồng quyết định, còn công thoát của natri thì bị khử, như Tập Q1 chỉ ra.

## Kiểm tra bằng các đáp số được chứng nhận

Phép khớp do chương trình tính, và chương trình có thể sai. Làm sao biết chương trình của bạn đúng? NIST công bố các bộ dữ liệu có kết quả được chứng nhận, tính bằng số học với 500 chữ số [@nist-strd-norris]. Bộ Norris, lấy từ việc hiệu chuẩn các máy đo ozon, có 36 điểm với $x$ từ 0,2 đến 999,0. Đường thẳng được chứng nhận của nó có tung độ gốc $-0{,}262323073774029$ và hệ số góc $1{,}00211681802045$, với các độ bất định chuẩn $u = 0{,}232818234301152$ và $u = 0{,}000429796848199937$, cùng $s = 0{,}884796396144373$.

Phép khớp của chương này, với trọng số bằng nhau và @eq:lsq-s, cho $-0{,}26232307377404$ và $1{,}00211681802045$, với $u = 0{,}23281823430115$ và $u = 0{,}00042979684819994$, cùng $s = 0{,}88479639614438$. Mọi giá trị đều khớp với giá trị được chứng nhận đến ít nhất 13 chữ số có nghĩa (@fig:lsq-norris). Một chương trình qua được phép kiểm tra này tính đúng các công thức của @sec:lsq-parameter-uncertainty. Nó không nói gì về việc đường thẳng có phải là mô hình đúng cho dữ liệu của bạn hay không. Nó cũng không nói rằng trọng số bằng nhau hợp với Norris. Các phần dư của bộ này nằm giữa $-0{,}66$ và $+0{,}56$ dưới $x = 20$, nhưng nằm giữa $-2{,}35$ và $+1{,}79$ trên $x = 700$. Đó là hình phễu của @sec:lsq-residuals, và các trọng số giảm dần theo $x$ sẽ hợp với dữ liệu này hơn. NIST chứng nhận phép khớp với trọng số bằng nhau, nên phép so sánh chỉ kiểm tra phần số học.

::: figure fig:lsq-norris {fig=f2-09-norris width=1}
Bộ dữ liệu Norris của NIST. (a) 36 điểm và đường thẳng khớp; ở thang này, mọi điểm đều nằm trên đường thẳng. (b) Các phần dư theo $x$, giữa $-2{,}35$ và $+1{,}79$. Độ tản của chúng tăng theo $x$, từ khoảng $\pm 0{,}6$ gần $x = 0$ đến khoảng $\pm 2$ gần $x = 1000$. (c) Năm giá trị được chứng nhận là tung độ gốc $A$, hệ số góc $B$, các độ bất định chuẩn $u(A)$ và $u(B)$ của chúng, và $s$. Với mỗi giá trị, một cột cho biết số chữ số có nghĩa mà phép khớp của chương này lặp lại được, từ 13,3 đến 14,4. Một đường ở mức 15 đánh dấu số chữ số mà NIST in ra.
:::

Norris là bộ dễ nhất trong các bộ của NIST, và ngay cả công thức @eq:lsq-ab, không tính quanh trọng tâm, cũng cho hệ số góc của nó đến 14 chữ số. Các bộ khó hơn có $x$ lớn với độ trải nhỏ. Ở đó các tổng không tính quanh trọng tâm mất phần lớn chữ số, nên hãy dùng @eq:lsq-b-centred.

::: check chk:lsq-millikan
1. Vì sao $u(P_\mathrm{s})$ cần hiệp phương sai của $A_1$ và $B_1$, và vì sao hiệp phương sai ấy lớn như vậy ở đây?
2. Vạch nào của Millikan nhận trọng số nhỏ nhất, và vì sao?
3. Một chương trình lặp lại được Norris đến 14 chữ số. Điều đó có chứng tỏ một đường thẳng hợp với dữ liệu của bạn không?
:::

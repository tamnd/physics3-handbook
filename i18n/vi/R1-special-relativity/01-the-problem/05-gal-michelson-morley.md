---
title: Câu trả lời năm 1887
source: content/R1-special-relativity/01-the-problem/05-gal-michelson-morley.md
source_hash: "271cd9ed"
translator: agent
reviewed_by: ""
---

@sec:gal-ether-wind hứa hẹn độ dịch 0,40 vân khi dụng cụ xoay $90^\circ$. Tháng Bảy năm 1887, Albert Michelson và Edward Morley tìm độ dịch ấy ở Cleveland [@michelson1887]. Phép thử của họ ngày nay gọi là **thí nghiệm Michelson-Morley**. Mục này đọc các con số của họ. Hệ vân đã làm gì, và điều đó nói gì về tốc độ của Trái Đất xuyên qua ête?

## Dụng cụ phải cho thấy điều gì

E3, Chương 7, mô tả dụng cụ, một giao thoa kế Michelson đặt trên một khối đá. Khối đá nổi trên thủy ngân, để nó có thể xoay chậm và êm. Mỗi nhánh được các gương gấp lại thành $L = \qty{11}{m}$. Ánh sáng từ một ngọn đèn chạy dọc theo cả hai nhánh, và hai chùm sáng gặp lại nhau trong một kính ngắm. Người quan sát đọc vị trí của một vân trên một con vít khi khối đá xoay. Mười sáu dấu quanh bồn cho biết góc xoay.

Gọi $\varphi$ là góc giữa một nhánh và gió ête. Ở $\varphi = 0$ nhánh ấy nằm dọc theo gió, còn nhánh kia vuông góc với gió. Theo @eq:gal-difference, ánh sáng dọc theo gió chậm hơn một quãng đường $c(t_\parallel - t_\perp) = L\beta^2$. Ở $\varphi = 90^\circ$ hai nhánh đổi chỗ và độ chậm đổi dấu. Ở giữa hai vị trí đó, một nhánh hợp góc $\varphi$ với gió cần thời gian đi và về $(2L/c)\,[1 + \tfrac12\beta^2(1 + \cos^2\varphi)]$, chính xác tới bậc $\beta^2$. Ở $\varphi = 0$ và $90^\circ$, biểu thức này cho lại $t_\parallel$ và $t_\perp$ của @sec:gal-ether-wind. Với nhánh kia, $\sin^2\varphi$ thay cho $\cos^2\varphi$. Vì $\cos^2\varphi - \sin^2\varphi = \cos 2\varphi$, độ chậm giữa hai nhánh là $L\beta^2\cos 2\varphi$. Tính bằng đơn vị bước sóng $\lambda$, hệ vân phải dịch đi

$$
N(\varphi) = \frac{L\beta^2}{\lambda}\cos 2\varphi .
$$ {#eq:gal-swing}

Hệ vân phải dao động qua lại hai lần trong mỗi vòng xoay, với biên độ $A = L\beta^2/\lambda$. Với $L = \qty{11}{m}$, $\beta = 10^{-4}$ và $\lambda = \qty{550}{nm}$, biên độ là 0,20 vân. Từ đầu này tới đầu kia của dao động là 0,40 vân, độ dịch của @ex:gal-ether-size. Dao động hai lần mỗi vòng là dấu hiệu của ête. Nhiệt, ứng suất và sự trôi chậm của ánh sáng không lặp lại sau mỗi nửa vòng.

## Các số đọc năm 1887

Michelson và Morley xoay khối đá sáu vòng mỗi lần và đọc con vít khi mỗi dấu đi qua. Mỗi bộ số đọc là trung bình của sáu vòng ở mỗi dấu. Họ đo ba bộ vào gần trưa, các ngày 8, 9 và 11 tháng Bảy, và ba bộ vào khoảng sáu giờ chiều, các ngày 8, 9 và 12 tháng Bảy. Sáu bộ được giữ trong sách thành một bộ dữ liệu, cùng với bảng ở trang 340 trong bài báo của họ.

Mỗi bộ trôi đều lên hoặc xuống trong suốt vòng xoay, tới 0,65 vân. Sự trôi đến từ những thay đổi chậm của nhiệt độ trong khối đá và trong không khí. Nó đi theo một chiều suốt cả vòng, nên nó không phải dao động hai lần mỗi vòng. E3, Chương 7, bỏ sự trôi đi bằng một đường thẳng và khớp một dao động với phần còn lại. Với trung bình các bộ buổi trưa, biên độ khớp được là 0,008 vân, và với các bộ buổi chiều là 0,012 vân. Các số đọc tản mát quanh đường khớp khoảng 0,018 vân.

@fig:gal-mm-swing đặt hai giá trị trung bình cạnh dao động mà quỹ đạo của Trái Đất dự đoán. Đường dự đoán lên tới 0,20 vân và xuống tới $-0{,}20$ hai lần mỗi vòng. Các số đọc nằm trong vài phần trăm vân quanh số không, và chúng không cho thấy dao động nào như thế.

::: figure fig:gal-mm-swing {fig=r1-01-mm-swing width=1 interactive=gal-swing}
Các số đọc của Michelson và Morley tháng Bảy năm 1887 theo dấu của vòng xoay, đã bỏ sự trôi thẳng của mỗi bộ [@michelson1887]. Các chấm là trung bình của ba bộ buổi trưa, các vòng tròn là trung bình của ba bộ buổi chiều, tính bằng vân. Đường nét đứt là dao động của @eq:gal-swing ứng với tốc độ \qty{29.8}{km/s} xuyên qua ête, biên độ 0,20 vân. Đường liền là dao động ứng với \qty{9.4}{km/s}, biên độ 0,02 vân. Trong hình động, hãy đặt tốc độ xuyên qua ête và so sánh dao động của nó với các số đọc.
:::

## Nhanh bao nhiêu xuyên qua ête?

Các số đọc đặt một cận trên cho dao động. Một dao động 0,02 vân sẽ nổi lên khỏi độ tản mát của trung bình ba bộ, và không có dao động nào như thế. Vậy biên độ nhỏ hơn khoảng 0,02 vân, một phần mười của 0,20 dự kiến. Biên độ tăng theo bình phương tốc độ, và điều đó biến cận của dao động thành cận của tốc độ.

::: example ex:gal-mm-bound (Tốc độ xuyên qua ête mà các số đọc cho phép)
*Bài toán.* Dao động năm 1887 nhỏ hơn 0,02 vân. Ở tốc độ \qty{29.8}{km/s} xuyên qua ête, nó sẽ là 0,20 vân. Hãy tìm tốc độ lớn nhất xuyên qua ête mà các số đọc cho phép.

*Lời giải.* Theo @eq:gal-swing, biên độ tỉ lệ với $\beta^2$, tức là với $v^2$. Biên độ bằng một phần mười nghĩa là tốc độ nhỏ hơn $\sqrt{0{,}1}$ lần:

$$
v < \qty{29.8}{km/s} \times \sqrt{\frac{0.02}{0.20}} = \qty{9.4}{km/s} .
$$

*Kiểm tra.* Ở \qty{9.4}{km/s}, $\beta = 3{,}1 \times 10^{-5}$ và $\beta^2 = 9{,}8 \times 10^{-10}$. Khi đó $L\beta^2/\lambda = \qty{11}{m} \times 9{,}8 \times 10^{-10}/\qty{550e-9}{m} = 0{,}020$ vân, đúng như yêu cầu.
:::

@fig:gal-mm-bound vẽ cùng lập luận ấy. Michelson và Morley đọc các đường của họ chặt hơn. Họ viết rằng tốc độ của Trái Đất xuyên qua ête có lẽ nhỏ hơn một phần sáu tốc độ của nó trên quỹ đạo. Nó chắc chắn nhỏ hơn một phần tư [@michelson1887]. Dù theo cách nào, gió ête của @sec:gal-ether-wind cũng không có ở đó.

::: figure fig:gal-mm-bound {fig=r1-01-mm-bound width=0.8}
Biên độ dao động của @eq:gal-swing theo tốc độ xuyên qua ête, với các nhánh \qty{11}{m} và ánh sáng \qty{550}{nm}. Đường cong tăng theo bình phương tốc độ, tới 0,20 vân ở tốc độ quỹ đạo của Trái Đất, \qty{29.8}{km/s}. Các số đọc năm 1887 đặt biên độ dưới 0,02 vân, dải tô màu. Vậy tốc độ xuyên qua ête nhỏ hơn \qty{9.4}{km/s}.
:::

## Các mùa và các phép thử về sau

Có thể nào Trái Đất tình cờ đứng yên trong ête vào tháng Bảy năm 1887? Vận tốc của nó trên quỹ đạo quay trọn một vòng mỗi năm. Nửa năm sau nó hướng theo chiều ngược lại, và khác đi $2 \times \qty{29.8}{km/s} = \qty{59.6}{km/s}$. Vậy vào một mùa nào đó, Trái Đất phải chuyển động xuyên qua ête với tốc độ \qty{29.8}{km/s} hoặc hơn, dù ête làm gì đi nữa. Vì lẽ đó Michelson và Morley định lặp lại các phép đọc mỗi ba tháng. Những người khác về sau xoay dụng cụ của họ vào các mùa khác và ở các nơi khác, và cũng không thấy dao động nào.

Các phép thử ngày càng tinh hơn. Các phiên bản hiện đại dùng laser khóa vào các hốc quang học, những khối thủy tinh có gương ở hai đầu. Chúng xoay trên một cái bàn và so sánh tần số của hai hốc vuông góc với nhau. Năm 1887, cận của hiệu hai chuyến đi và về là khoảng một phần $10^9$. Năm 2009, một cặp hốc xoay không thấy hiệu nào ở mức một phần $10^{17}$ [@herrmann2009]. Năm 2015, cận đạt tới một phần $10^{18}$ [@nagel2015]. Tốc độ ánh sáng theo chiều dọc và chiều ngang như nhau, vào bất kì lúc nào trong năm, tới mười tám chữ số.

::: check chk:gal-michelson-morley
1. Vì sao ête cho dao động hai lần trong mỗi vòng xoay, chứ không phải một lần?
2. Sự trôi 0,65 vân trong một vòng lớn hơn dao động mà họ tìm. Vì sao nó không che mất dao động?
3. Các nhánh dài \qty{1.2}{m}, như trong dụng cụ của Michelson năm 1881, và ánh sáng \qty{550}{nm}. Hãy tìm biên độ dao động với $\beta = 10^{-4}$.
4. Một dụng cụ về sau đặt dao động dưới 0,005 vân, so với 0,20 dự kiến. Hãy tìm tốc độ lớn nhất xuyên qua ête mà nó cho phép.
:::

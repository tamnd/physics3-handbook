---
title: Michelson và Morley
source: content/E3-optics/07-optical-interference/05-ifr-michelson-morley.md
source_hash: "c0830a01"
translator: agent
reviewed_by: ""
---

Vào thế kỉ 19, ánh sáng là sóng, và sóng dường như cần môi trường để truyền. Các nhà vật lí gọi môi trường này là ête, và cho rằng nó lấp đầy không gian và đứng yên. Trái Đất chuyển động quanh Mặt Trời với tốc độ \qty{29.8}{km/s}, nên nó phải chuyển động qua ête, và ête phải chảy qua Trái Đất. Khi đó ánh sáng gửi dọc theo dòng chảy này rồi quay về phải mất thời gian lâu hơn một chút so với ánh sáng gửi ngang qua dòng. Năm 1887, Albert Michelson và Edward Morley tìm độ trễ này bằng giao thoa kế [@michelson1887]. Mục này xem thí nghiệm của họ là một phép đo độ dài, và hỏi các số đọc của họ cho phép kết luận điều gì.

## Độ dịch vân dự kiến

Cho dụng cụ chuyển động qua ête với tốc độ $v$, và cho một nhánh có độ dài $L$ hướng theo chuyển động. Ánh sáng trong nhánh này đi ngược dòng lúc đi và xuôi dòng lúc về. Nhánh kia, cùng độ dài, nằm ngang chuyển động.

::: derivation der:ifr-mm-times (Thời gian trong hai nhánh)
Trong hệ quy chiếu của dụng cụ, ête chảy qua với tốc độ $v$. Ánh sáng trong nhánh dọc theo chuyển động có tốc độ $c - v$ lúc đi và $c + v$ lúc về. Vậy chuyến đi và về mất
$$ t_\parallel = \frac{L}{c - v} + \frac{L}{c + v} = \frac{2L}{c}\,\frac{1}{1 - \beta^2} , \qquad \beta = \frac{v}{c} . $$
Ánh sáng trong nhánh kia phải hướng hơi ngược dòng, để dòng chảy không mang nó lệch khỏi gương. Khi đó tốc độ của nó dọc theo nhánh là $\sqrt{c^2 - v^2}$ cả lúc đi và lúc về, và
$$ t_\perp = \frac{2L}{c}\,\frac{1}{\sqrt{1 - \beta^2}} . $$
Vì $\beta$ nhỏ, $1/(1 - \beta^2) \approx 1 + \beta^2$ và $1/\sqrt{1 - \beta^2} \approx 1 + \beta^2/2$. Do đó hiệu đường đi là
$$ c\,(t_\parallel - t_\perp) \approx L\beta^2 . $$
:::

Hiệu đường đi $L\beta^2$ không đổi khi dụng cụ đứng yên, nên nó chỉ dịch các vân một lượng cố định. Nhưng nếu quay dụng cụ $90^\circ$, hai nhánh đổi chỗ cho nhau. Hiệu đường đi trở thành $-L\beta^2$, và các vân dịch đi
$$ N = \frac{2L\beta^2}{\lambda} $$ {#eq:ifr-mm-shift}
vân. Ở góc $\varphi$ giữa nhánh và chuyển động, cùng các bước tính cho hiệu đường đi $L\beta^2\cos 2\varphi$. Vì vậy khi dụng cụ quay, các vân phải dao động qua lại hai lần trong mỗi vòng, với biên độ $L\beta^2/\lambda$ (@fig:ifr-mm-layout (b)).

::: figure fig:ifr-mm-layout {fig=e3-07-mm-layout width=1}
Dụng cụ của Michelson và Morley. (a) Sơ đồ phiến đá nhìn từ trên xuống, không theo tỉ lệ. Ánh sáng từ đèn tách ra ở bản b. Các gương ở các góc phiến đá gửi mỗi chùm qua lại trên phiến đá trước khi nó trở về. Bản bù nằm trên một chùm, và ống ngắm nhận cả hai chùm. (b) Độ dịch vân dự kiến theo góc quay $\varphi$, với $L = \qty{11}{m}$, $v = \qty{29.8}{km/s}$ và $\lambda = \qty{550}{nm}$. Nó dao động 0,4 vân, hai lần trong mỗi vòng.
:::

::: example ex:ifr-mm-expected (Độ dịch mà Michelson và Morley dự kiến)
Michelson và Morley gấp mỗi nhánh bằng gương tới độ dài $L = \qty{11}{m}$, khoảng $2 \times 10^7$ bước sóng của ánh sáng vàng. Họ lấy $v$ là tốc độ của Trái Đất trên quỹ đạo, nên $\beta = 10^{-4}$. Tìm độ dịch vân dự kiến khi quay $90^\circ$, và hiệu đường đi tương ứng.

*Ước lượng.* Ở đây $\beta^2 = 10^{-8}$, và $10^{-8}$ của $2 \times 10^7$ bước sóng là 0,2 bước sóng. Quay dụng cụ làm con số này gấp đôi.

*Lời giải.* Bước sóng là $\lambda = \qty{11}{m}/(2 \times 10^7) = \qty{550}{nm}$. @eq:ifr-mm-shift cho
$$ N = \frac{2 \times \qty{11}{m} \times 10^{-8}}{\qty{550e-9}{m}} = 0{,}40 . $$
Hiệu đường đi ở mỗi vị trí là $L\beta^2 = \qty{110}{nm}$, bằng một phần năm bước sóng.

*Kiểm tra.* Với $v = \qty{29.8}{km/s}$, $\beta = 0{,}994 \times 10^{-4}$ và $N = 0{,}395$, như nhau tới hai chữ số. Trong dụng cụ đầu tiên năm 1881, Michelson có các nhánh dài 2 triệu bước sóng, và độ dịch chỉ là 0,04 vân.
:::

## Giao thoa kế trên phiến đá

Độ dịch 0,4 vân dễ thấy. Nhưng dụng cụ phải quay mà không bị uốn, và biến dạng hay rung động nhỏ nhất cũng làm xáo trộn vân. Michelson và Morley gắn các dụng cụ quang học lên phiến sa thạch vuông cạnh khoảng \qty{1.5}{m}, dày \qty{0.3}{m} [@michelson1887]. Phiến đá đặt trên vòng gỗ nổi trên thủy ngân trong máng sắt. Thỉnh thoảng đẩy nhẹ là giữ được phiến đá quay chậm. Bốn gương ở mỗi góc gấp ánh sáng qua lại, nên mỗi nhánh dài \qty{11}{m} trên phiến đá \qty{1.5}{m} (@fig:ifr-mm-layout (a)). Nắp gỗ che gió lùa.

Phiến đá quay một vòng trong sáu phút. Mười sáu vạch được đánh quanh máng. Khi mỗi vạch đi qua, người quan sát đặt dây chữ thập của trắc vi kế lên một vân và đọc vít. Mỗi loạt số đọc gồm sáu vòng, và các bảng cho trung bình của sáu số đọc ở mỗi vạch. Bề rộng của một vân vào khoảng 50 vạch chia của vít, nên một vạch chia ứng với 0,02 bước sóng.

## Các số đọc năm 1887

Các bảng năm 1887 cho sáu loạt. Ba loạt gần trưa, vào ngày 8, 9 và 11 tháng Bảy, và ba loạt gần sáu giờ tối, vào ngày 8, 9 và 12 tháng Bảy. @fig:ifr-mm-data vẽ các số đọc của mỗi loạt dưới dạng độ dịch vân theo vạch. Có hai điều nổi bật. Trong mỗi loạt, các số đọc trôi đều lên hoặc xuống, tới 0,65 vân trong một vòng. Và không loạt nào có dao động 0,4 vân, hai lần trong mỗi vòng.

::: figure fig:ifr-mm-data {fig=e3-07-mm-data width=1}
Các số đọc của Michelson và Morley (1887), đổi ra vân, theo vạch của vòng quay. (a) Sáu loạt như đã in, gần trưa và buổi tối, mỗi loạt có độ trôi chậm riêng. (b) Trung bình buổi trưa và buổi tối sau khi bỏ độ trôi theo đường thẳng. Đường cong dự kiến có biên độ 0,20 vân, và các đường cong khớp có biên độ 0,008 và 0,012 vân. Các thanh sai số là độ tản mát quanh đường khớp, khoảng 0,018 vân.
:::

Độ trôi không phải là ête. Nó đi theo một chiều suốt cả vòng, còn ête sẽ cho dao động lặp lại sau mỗi nửa vòng. Nó đến từ những thay đổi chậm của nhiệt độ trong phiến đá và trong không khí, làm thay đổi độ dài của các nhánh. Độ dài của một nhánh thay đổi 1 phần $10^8$ đã dịch các vân 0,4. Lượng này bằng cả hiệu ứng mà họ tìm kiếm. Vì vậy ta khớp mỗi loạt với đường thẳng cho độ trôi cộng với dao động $A\cos 2(\varphi - \varphi_0)$, và đọc ra biên độ $A$.

| Loạt | Trưa, 8 tháng Bảy | Trưa, 9 tháng Bảy | Trưa, 11 tháng Bảy | Tối, 8 tháng Bảy | Tối, 9 tháng Bảy | Tối, 12 tháng Bảy |
| --- | --- | --- | --- | --- | --- | --- |
| Độ trôi trong một vòng (vân) | $-0{,}65$ | $+0{,}34$ | $-0{,}36$ | $+0{,}20$ | $+0{,}37$ | $-0{,}25$ |
| Biên độ $A$ (vân) | 0,011 | 0,010 | 0,017 | 0,009 | 0,009 | 0,031 |
| Sai số của $A$ (vân) | 0,008 | 0,010 | 0,009 | 0,012 | 0,007 | 0,016 |

: Dao động hai lần trong mỗi vòng trong sáu loạt năm 1887, khớp cùng đường thẳng cho độ trôi. Sai số của $A$ suy ra từ độ tản mát của các số đọc quanh đường khớp. Biên độ dự kiến là 0,20 vân. {#tbl:ifr-mm-fits}

Trung bình của ba loạt buổi trưa và của ba loạt buổi tối cho $A = 0{,}008 \pm 0{,}007$ và $A = 0{,}012 \pm 0{,}006$ vân (@tbl:ifr-mm-fits). Nhiễu có cùng độ tản mát mà không có dao động nào cũng cho biên độ khoảng 0,007 do ngẫu nhiên. Vậy các số đọc không cho thấy dao động, và chúng đặt biên độ của nó dưới khoảng 0,02 vân, bằng một phần mười của 0,20 dự kiến. Tính theo độ dài, 0,01 vân là \qty{5.5}{nm} quang lộ trong các nhánh \qty{11}{m}, tức 5 phần $10^{10}$.

## Ý nghĩa của kết quả

Độ dịch tăng theo $v^2$, nên một phần mười biên độ dự kiến nghĩa là tốc độ nhỏ hơn $\sqrt{0{,}1} \approx 0{,}3$ lần tốc độ quỹ đạo, tức khoảng \qty{9}{km/s}. Michelson và Morley đọc đường cong của họ chặt hơn. Họ viết rằng độ dịch chắc chắn nhỏ hơn một phần hai mươi của 0,4 vân và có lẽ nhỏ hơn một phần bốn mươi. Khi đó tốc độ của Trái Đất qua ête có lẽ nhỏ hơn một phần sáu tốc độ quỹ đạo và chắc chắn nhỏ hơn một phần tư [@michelson1887].

Liệu Trái Đất có tình cờ đứng yên trong ête vào những ngày đó? Vận tốc trên quỹ đạo của nó quay trọn một vòng mỗi năm, nên vào mùa nào đó nó phải chuyển động qua ête với tốc độ \qty{30}{km/s} hoặc hơn. Vì lí do này, Michelson và Morley dự định lặp lại các số đọc sau mỗi ba tháng. Nhiều thí nghiệm về sau, dùng laser thay cho đèn, cũng không thấy dao động nào.

Ête trở nên khó giữ. George FitzGerald và Hendrik Lorentz đề xuất rằng nhánh chuyển động dọc theo chiều dài của nó co lại theo thừa số $\sqrt{1 - \beta^2}$, làm hai thời gian bằng nhau. Năm 1905, Albert Einstein đi một bước táo bạo hơn [@einstein1905d]. Ông bỏ ête và coi tốc độ ánh sáng là như nhau với mọi người quan sát chuyển động đều. Khi đó thí nghiệm không cần giải thích gì: ánh sáng mất cùng thời gian trong hai nhánh, dù dụng cụ quay thế nào. R1 xây dựng thuyết tương đối hẹp trên nguyên lí này và đọc lại thí nghiệm.

::: check chk:ifr-mm
1. Tìm độ dịch của @eq:ifr-mm-shift với các nhánh \qty{1.2}{m}, $\beta = 10^{-4}$ và $\lambda = \qty{590}{nm}$.
2. Vì sao Michelson và Morley tìm dao động lặp lại hai lần trong mỗi vòng, chứ không phải một lần?
3. Phép khớp cho dao động có biên độ 0,005 vân, so với 0,20 dự kiến khi $v = \qty{30}{km/s}$. Tìm tốc độ lớn nhất qua ête mà kết quả này cho phép.
:::

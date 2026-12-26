---
title: Hiệu suất
source: content/S15-energy-momentum-and-rotation/05-power-and-efficiency/03-pwr-efficiency.md
source_hash: "6680f361"
translator: agent
reviewed_by: ""
---

Chạm vào bộ sạc điện thoại sau một giờ sạc, hay nắp ca-pô ô tô sau một chuyến đi, bạn thấy cả hai đều ấm. Bộ sạc phải nạp đầy pin, còn động cơ phải làm xe chạy. Nhưng một phần năng lượng đã thành nhiệt năng mà không ai cần tới. Mục này gán một con số cho phần năng lượng làm đúng việc cần làm.

## Năng lượng có ích và năng lượng hao phí

Máy nhận năng lượng vào rồi trả năng lượng ra dưới những dạng khác. Động cơ điện nâng vật nhận năng lượng từ nguồn điện. Động cơ cho vật thế năng trọng trường, và đó là việc bạn cần làm. Động cơ cũng làm ấm các cuộn dây và ổ trục, và nhiệt năng đó tản vào không khí. Phần thứ nhất là năng lượng *có ích*, còn phần thứ hai là năng lượng *hao phí*. Công việc quyết định phần nào có ích: nhiệt năng của bóng đèn là hao phí, còn lò sưởi được làm ra để tỏa nhiệt.

Ta kí hiệu hiệu suất bằng chữ cái Hi Lạp eta, $\eta$. **Hiệu suất** của máy là năng lượng có ích đi ra chia cho năng lượng đi vào:
$$ \eta = \frac{E_\text{out}}{E_\text{in}} . $$ {#eq:pwr-efficiency}

Ở đây $E_\text{out}$ chỉ là phần có ích của năng lượng đi ra. Cả hai năng lượng đều tính bằng jun, nên $\eta$ không có đơn vị. Bạn có thể viết hiệu suất dưới dạng số thập phân, như 0,65, hoặc dưới dạng phần trăm, 65 %.

Máy chạy đều nhận năng lượng vào và trả năng lượng có ích ra trong cùng khoảng thời gian $\Delta t$. Chia cả tử số và mẫu số của @eq:pwr-efficiency cho $\Delta t$, tỉ số vẫn giữ nguyên. Vậy hiệu suất cũng là công suất có ích đi ra chia cho công suất đi vào:
$$ \eta = \frac{P_\text{out}}{P_\text{in}} . $$ {#eq:pwr-efficiency-power}

Máy có thể trả ra năng lượng có ích nhiều hơn năng lượng nhận vào không? Theo @law:cen-energy, năng lượng rời máy chạy đều, gồm cả phần có ích và phần hao phí, bằng năng lượng đi vào máy. Phần có ích không thể lớn hơn toàn bộ, nên $\eta$ không bao giờ lớn hơn 1. Mọi máy thật khi sinh công đều nóng lên một chút, nên hiệu suất của nó luôn nhỏ hơn 1.

::: example ex:pwr-motor (Động cơ điện nâng vật)
Động cơ điện nâng vật \qty{10}{kg} lên cao \qty{2.0}{m} với tốc độ không đổi, @fig:pwr-ex-motor. Trong \qty{4.0}{s}, động cơ nhận \qty{300}{J} năng lượng từ nguồn điện. Tìm hiệu suất, công suất đầu vào và công suất có ích đầu ra của động cơ.

Dữ kiện: $m = \qty{10}{kg}$; $h = \qty{2.0}{m}$; $E_\text{in} = \qty{300}{J}$; $t = \qty{4.0}{s}$; $g = \const{g}$.

Ước lượng: với $g \approx \qty{10}{m/s^2}$, vật nhận khoảng $10 \times 10 \times 2 = \qty{200}{J}$. Vậy hiệu suất gần $200 / 300$, khoảng hai phần ba.

*Năng lượng có ích.* Vật đi lên với tốc độ không đổi, nên động năng của vật không đổi. Năng lượng có ích đi ra là độ tăng $U_g$ của vật (@eq:kpe-gravity):
$$ E_\text{out} = m g h = \qty{10}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{196.2}{J} . $$

*Hiệu suất.* Theo @eq:pwr-efficiency,
$$ \eta = \frac{E_\text{out}}{E_\text{in}} = \frac{\qty{196.2}{J}}{\qty{300}{J}} = 0.654 , $$
tức khoảng 65 phần trăm. Phần còn lại, $\qty{300}{J} - \qty{196.2}{J} = \qty{103.8}{J}$, làm ấm động cơ và không khí xung quanh.

*Các công suất.* Công suất đầu vào của động cơ là
$$ P_\text{in} = \frac{E_\text{in}}{t} = \frac{\qty{300}{J}}{\qty{4.0}{s}} = \qty{75}{W} , $$
còn công suất đầu ra là
$$ P_\text{out} = \frac{E_\text{out}}{t} = \frac{\qty{196.2}{J}}{\qty{4.0}{s}} = \qty{49.05}{W} \approx \qty{49}{W} . $$
Tỉ số của chúng lại là $\eta = P_\text{out} / P_\text{in} = 0{,}654$, đúng như @eq:pwr-efficiency-power cho biết.

Đơn vị: kilôgam nhân $\mathrm{m/s^2}$ nhân mét là jun. Jun chia cho jun không có đơn vị, còn jun trên giây là oát.

Kiểm tra: $\eta$ nhỏ hơn 1, đúng như phải thế. Động cơ hoàn hảo, với $\eta = 1$, chỉ cần \qty{196.2}{J}. Động cơ cùng hiệu suất mà nâng vật chậm hơn sẽ nhận cùng năng lượng, nhưng với công suất thấp hơn.
:::

::: figure fig:pwr-ex-motor {fig=s15-05-ex-motor width=1}
Động cơ điện của @ex:pwr-motor. (a) Động cơ quấn dây và nâng vật \qty{10}{kg} lên cao \qty{2.0}{m}. (b) Biểu đồ Sankey của lần nâng vật, vẽ theo tỉ lệ. Trong \qty{300}{J} từ nguồn điện, \qty{196}{J} (65 %) trở thành $U_g$ của vật, còn \qty{104}{J} (35 %) trở thành nhiệt năng.
:::

## Động cơ, đèn và cơ bắp

Hiệu suất của các máy thật trải trên một khoảng rộng, @tbl:pwr-efficiencies. Động cơ xăng biến khoảng 30 phần trăm năng lượng hóa học của nhiên liệu thành công làm xe chạy [@urone2022]. Phần 70 phần trăm còn lại làm ấm động cơ, khí thải và nước làm mát, @fig:pwr-car. Vào mùa đông, máy sưởi của xe dùng một phần nhiệt năng hao phí này để sưởi ấm người ngồi trong xe.

| Máy hoặc cơ thể | Hiệu suất |
| --- | --- |
| động cơ điện lớn | khoảng 98 % |
| nhà máy điện than | khoảng 42 % |
| động cơ xăng | khoảng 30 % |
| cơ bắp, khi đạp xe hoặc leo | khoảng 20 % |
| đèn LED | khoảng 25 % |
| đèn sợi đốt | khoảng 8 % |

: Hiệu suất điển hình. Giá trị của đèn LED lấy từ một báo cáo năm 2022 của Bộ Năng lượng Hoa Kỳ [@doe2022ssl], còn các giá trị khác lấy từ @urone2022. {#tbl:pwr-efficiencies}

::: figure fig:pwr-car {fig=s15-05-car width=0.9}
Biểu đồ Sankey của động cơ xăng, cho mỗi \qty{100}{J} năng lượng hóa học trong nhiên liệu. Khoảng \qty{30}{J} trở thành công làm xe chạy, và khoảng \qty{70}{J} trở thành nhiệt năng của động cơ, khí thải và nước làm mát.
:::

Đèn sợi đốt kiểu cũ \qty{60}{W} chỉ phát ra khoảng \qty{5}{W} dưới dạng ánh sáng. Phần \qty{55}{W} còn lại làm ấm bóng đèn và căn phòng [@urone2022]. Vậy hiệu suất của đèn là $\qty{5}{W} / \qty{60}{W} = 0{,}083$, khoảng 8 phần trăm. Các nhà sản xuất đèn đo ánh sáng bằng lumen. Một đèn LED thông dụng phát ra 81 lumen cho mỗi oát mà nó nhận vào. Ánh sáng trắng cùng màu với nó mang 323 lumen trong mỗi oát, nên 81 lumen ứng với $81 / 323 = 0{,}25$ oát ánh sáng. Cứ mỗi oát đưa vào đèn thì có một phần tư oát phát ra dưới dạng ánh sáng: đèn biến khoảng 25 phần trăm công suất nhận vào thành ánh sáng, và phần còn lại làm ấm đèn [@doe2022ssl]. Đèn LED cần công suất nhỏ hơn nhiều cho cùng lượng ánh sáng, và vẫn đủ mát để chạm tay vào (@fig:pwr-lamps).

::: figure fig:pwr-lamps {fig=s15-05-lamps width=1}
Biểu đồ Sankey của hai loại đèn, cho mỗi \qty{100}{J} điện năng. (a) Đèn sợi đốt phát ra khoảng \qty{8}{J} dưới dạng ánh sáng, còn lại dưới dạng nhiệt năng. (b) Đèn LED phát ra khoảng \qty{25}{J} dưới dạng ánh sáng, gấp ba lần đèn sợi đốt.
:::

Cơ bắp của bạn hoạt động như một động cơ đốt thức ăn. Khi bạn đạp xe hoặc leo, cơ bắp biến khoảng 20 phần trăm năng lượng hóa học của thức ăn thành công [@urone2022]. Phần 80 phần trăm còn lại làm ấm cơ thể, nên bạn nóng lên trên chặng leo dài. Các động cơ đốt nhiên liệu ở @tbl:pwr-efficiencies hao phí quá nửa năng lượng, còn động cơ điện lớn chỉ hao phí vài phần trăm. Vì sao các động cơ này kém như vậy? Động cơ chạy bằng nhiệt nhận nhiệt ở nhiệt độ cao và nhả nhiệt ở nhiệt độ thấp hơn. Hai nhiệt độ này đặt ra giới hạn cho hiệu suất của động cơ, và với các động cơ thật, giới hạn này thấp hơn 100 phần trăm rất nhiều. Tập T1 cho thấy vì sao.

## Chuỗi máy

Động cơ điện của @ex:pwr-motor chạy bằng điện, và điện đến từ nhà máy điện. Nhà máy điện than biến khoảng 42 phần trăm năng lượng hóa học của than thành điện năng [@urone2022]. Rồi dây tải điện mất khoảng 5 phần trăm điện năng thành nhiệt năng của dây, nên hiệu suất của chúng là 0,95 [@eia2023td]. Mỗi máy trong chuỗi chỉ chuyển tiếp một phần năng lượng mà nó nhận được, nên các hiệu suất nhân với nhau:
$$ \eta = \eta_1 \eta_2 \eta_3 . $$ {#eq:pwr-chain}

::: example ex:pwr-chain (Từ than tới vật được nâng)
Động cơ điện của @ex:pwr-motor lấy năng lượng từ nhà máy điện than có $\eta_1 = 0{,}42$, qua dây tải điện có $\eta_2 = 0{,}95$. Tìm hiệu suất của cả chuỗi, và năng lượng hóa học của than mà một lần nâng cần.

Dữ kiện: $\eta_1 = 0{,}42$; $\eta_2 = 0{,}95$; $\eta_3 = 0{,}654$ (động cơ); $E_\text{out} = \qty{196.2}{J}$ (năng lượng có ích của lần nâng).

Ước lượng: $0{,}4 \times 1 \times 0{,}65 = 0{,}26$, khoảng một phần tư.

*Cả chuỗi.* Theo @eq:pwr-chain,
$$ \eta = \eta_1 \eta_2 \eta_3 = 0.42 \times 0.95 \times 0.654 = 0.261 \approx 0.26 . $$

*Than.* Theo @eq:pwr-efficiency áp dụng cho cả chuỗi,
$$ E_\text{in} = \frac{E_\text{out}}{\eta} = \frac{\qty{196.2}{J}}{0.260946} = \qty{751.88}{J} \approx \qty{752}{J} . $$

*Từng bước.* Nhà máy đưa $0{,}42 \times \qty{751.88}{J} = \qty{315.79}{J}$ vào dây tải điện, và hao phí $\qty{751.88}{J} - \qty{315.79}{J} = \qty{436.09}{J}$. Dây tải điện chuyển tiếp $0{,}95 \times \qty{315.79}{J} = \qty{300.0}{J}$ tới động cơ, và hao phí \qty{15.79}{J}. Động cơ hao phí \qty{103.8}{J}, và \qty{196.2}{J} cuối cùng thành $U_g$ của vật.

Đơn vị: mỗi $\eta$ không có đơn vị, nên $E_\text{in}$ tính bằng jun, như $E_\text{out}$.

Kiểm tra: bốn phần cộng lại được $\qty{436.09}{J} + \qty{15.79}{J} + \qty{103.8}{J} + \qty{196.2}{J} = \qty{751.88}{J}$, nên phép đếm không bỏ sót năng lượng nào. Ngay cả khi $\eta_2 = 1$, chuỗi cũng chỉ có hiệu suất $0{,}42 \times 0{,}654 = 0{,}275$, thấp hơn máy kém nhất của nó.
:::

Trong @fig:pwr-chain, vẽ theo tỉ lệ, dải đi ra từ than rất rộng, và phần lớn dải rẽ đi ngay tại nhà máy điện. Vậy nhà máy điện quyết định hiệu suất của chuỗi, hơn nhiều so với dây tải điện hay động cơ. Trong hình động của @fig:pwr-chain, bạn đặt hiệu suất của từng máy, và biểu đồ cùng hiệu suất toàn phần cập nhật theo.

::: figure fig:pwr-chain {fig=s15-05-chain width=1 interactive=pwr-sankey}
Biểu đồ Sankey của chuỗi ở @ex:pwr-chain, vẽ theo tỉ lệ. Trong \qty{752}{J} năng lượng hóa học của than, nhà máy điện hao phí \qty{436}{J}, dây tải điện \qty{15.8}{J} và động cơ \qty{104}{J}. Phần \qty{196}{J} còn lại, 26 %, cuối cùng thành $U_g$ của vật.
:::

Tập S19 cho thấy cách tìm công suất điện mà động cơ điện hay bóng đèn nhận vào. Ta tính nó từ cường độ dòng điện và hiệu điện thế của nguồn.

::: check chk:pwr-efficiency
1. Động cơ nhận \qty{500}{J} và trả ra \qty{400}{J} năng lượng có ích. Tìm hiệu suất của động cơ.
2. Bóng đèn nhận \qty{10}{W} và phát ra \qty{2.0}{W} dưới dạng ánh sáng. Tìm hiệu suất của đèn, và công suất làm ấm căn phòng.
3. Người bán hàng nói động cơ của ông có hiệu suất 110 phần trăm. Vì sao điều này không thể đúng?
4. Hai máy trong chuỗi có hiệu suất 0,50 và 0,80. Tìm hiệu suất của chuỗi.
5. Trong biểu đồ Sankey của bóng đèn, dải đi vào rộng \qty{4.0}{cm}, còn dải ánh sáng rộng \qty{0.8}{cm}. Tìm hiệu suất của đèn.
:::

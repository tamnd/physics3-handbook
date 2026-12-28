---
title: Một người dùng bao nhiêu
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/02-enu-one-person.md
source_hash: "233fab3b"
translator: agent
reviewed_by: ""
---

Một nước trăm triệu dân dùng một nghìn teraoát giờ, và con số ấy chẳng gợi cho ai điều gì. Hãy chia nó cho số dân và cho số giờ của năm, nó sẽ thành một công suất, cỡ công suất của một ấm đun nước hay một bóng đèn. Mục này làm phép chia đó, rồi so sánh kết quả với công suất của thức ăn mà cơ thể đốt.

## Công suất của thức ăn

Suốt cả ngày, cơ thể biến thức ăn thành nhiệt và công. Một người lớn ăn 2000 kcal mỗi ngày, tức $\qty{8370}{kJ}$ với $\qty{1}{kcal} = \qty{4.184}{kJ}$, hoạt động với công suất trung bình
$$ P_\text{food} = \frac{2000 \times \qty{4184}{J}}{\qty{86400}{s}} = \qty{96.9}{W} . $$ {#eq:enu-food}
Như vậy mỗi người là một nguồn nhiệt khoảng $\qty{100}{W}$, như một bóng đèn sợi đốt kiểu cũ. Thức ăn của một ngày là $\qty{2.32}{kW h}$, chấm thức ăn trên @fig:enu-scale. Phần còn lại của mục này đo năng lượng của một nước bằng thước $\qty{97}{W}$ ấy.

## Năng lượng bình quân đầu người

Năng lượng của một nước đi vào nhà máy, xe tải, nhà ở, cửa hàng và nhà máy điện. Phần lớn nó không bao giờ qua tay một người cụ thể nào. Dù vậy, muốn so sánh công bằng một nước 100 triệu dân với một nước 1,4 tỉ dân, ta chia cho số dân.

::: definition def:enu-per-person (Năng lượng bình quân đầu người)
**Năng lượng bình quân đầu người** của một nước là năng lượng sơ cấp của nước đó trong một năm chia cho dân số. Viết dưới dạng công suất trung bình,
$$ p = \frac{E}{N\, \Delta t} , $$ {#eq:enu-per-person}
trong đó $E$ là năng lượng sơ cấp của năm, $N$ là số người và $\Delta t$ là một năm, 8760 giờ.
:::

Năng lượng sơ cấp là năng lượng của nhiên liệu và các nguồn khác trước mọi khâu biến đổi, và @sec:enu-primary-final định nghĩa nó cẩn thận. Trong @eq:enu-per-person, năng lượng tính bằng kilôoát giờ chia cho thời gian tính bằng giờ cho công suất tính bằng kilôoát. Cũng có thể viết $p$ bằng kW h mỗi ngày nhờ @eq:enu-kwh-day.

::: example ex:enu-vietnam (Một người Việt Nam)
Năm 2025 Việt Nam dùng $\qty{1305.3}{TW h}$ năng lượng sơ cấp và có 101,6 triệu dân [@owid2026energy]. Tìm năng lượng bình quân đầu người theo kW h mỗi năm, dưới dạng công suất trung bình và theo kW h mỗi ngày. So sánh nó với công suất của thức ăn.

*Ước lượng.* Một nghìn teraoát giờ chia cho một trăm triệu người là mười nghìn kilôoát giờ mỗi người. Một năm có gần mười nghìn giờ, nên công suất vào khoảng $\qty{1}{kW}$.

*Lời giải.* Năng lượng của một người trong năm là
$$ \frac{E}{N} = \frac{1305.3 \times 10^{9}\ \mathrm{kW\,h}}{101.6 \times 10^{6}} = \qty{12847}{kW h} . $$
Chia cho 8760 giờ của năm, @eq:enu-per-person cho
$$ p = \frac{\qty{12847}{kW h}}{\qty{8760}{h}} = \qty{1.47}{kW} . $$
Mỗi ngày là $12\,847/365 = 35{,}2$ kW h. Tỉ số so với thức ăn là $1470/96{,}9 = 15$.

*Kiểm tra.* Theo @eq:enu-kwh-day, $35{,}2 \times \qty{41.7}{W} = \qty{1.47}{kW}$, đúng công suất trên. Mỗi người Việt Nam có năng lượng của khoảng 15 cơ thể làm việc cho mình, cả ngày lẫn đêm.
:::

Cũng phép chia ấy cho thế giới năm 2025 là $\qty{166754}{TW h}$ trên 8,232 tỉ người, mỗi người $\qty{20257}{kW h}$, tức $\qty{2.31}{kW}$. Con số này gấp 24 lần công suất của thức ăn. @fig:enu-opening cho thấy sự chênh lệch giữa các nước. Một người Mỹ dùng $\qty{8.57}{kW}$, một người Trung Quốc $\qty{3.63}{kW}$ và một người Ấn Độ $\qty{0.85}{kW}$. Việt Nam, với $\qty{1.47}{kW}$, nằm dưới mức trung bình thế giới và trên Ấn Độ.

## Sáu mươi năm tăng trưởng

@fig:enu-per-person theo dõi năng lượng bình quân đầu người từ năm 1965. Trục là trục logarit, nên những bước lên bằng nhau là những thừa số bằng nhau, và một đường đi lên thẳng là một tốc độ tăng trưởng đều.

::: figure fig:enu-per-person {fig=b2-01-per-person width=0.92 interactive=enu-per-person}
Năng lượng sơ cấp bình quân đầu người dưới dạng công suất trung bình, từ 1965 tới 2025, trên trục logarit [@owid2026energy]. Đường nét đứt là công suất của thức ăn, $\qty{96.9}{W}$. Số liệu tính nhiên liệu thương mại và điện, không tính củi mà người dân tự kiếm. Trong hình động, một thanh trượt chọn năm cuối cùng được vẽ, và ô số đọc cho công suất bình quân đầu người trong năm đó.
:::

Trên đồ thị có ba kiểu lịch sử. Mỹ và Anh đã giàu từ năm 1965, và từ khoảng năm 2000 mỗi người dùng ít đi. Mỹ giảm từ $\qty{10.6}{kW}$ năm 2000 xuống $\qty{8.57}{kW}$, còn Anh từ $\qty{5.16}{kW}$ năm 2000 xuống $\qty{2.87}{kW}$, gần một nửa. Đỉnh của Anh là $\qty{5.41}{kW}$ vào năm 1973. Cả hai nước dùng năng lượng ít lãng phí hơn, và cả hai nhập hàng hoá sản xuất ở nơi khác. Trung Quốc tăng từ $\qty{236}{W}$ năm 1965 lên $\qty{761}{W}$ năm 1990 và $\qty{3.63}{kW}$ năm 2025. Nước này vượt Anh vào năm 2021.

Việt Nam là kiểu thứ ba. Qua chiến tranh và những năm khó khăn sau đó, năng lượng bình quân đầu người ở trong khoảng từ 90 tới $\qty{250}{W}$. Năm 1990 nó là $\qty{116}{W}$, chỉ nhỉnh hơn công suất của thức ăn một chút. Từ đó tới nay nó đã tăng hơn mười lần, nhanh hơn mọi nước khác trên đồ thị. Trong cùng thời gian, mức trung bình thế giới tăng chậm, từ $\qty{1.42}{kW}$ năm 1965 lên $\qty{2.31}{kW}$.

## Điện năng bình quân đầu người

Điện là phần năng lượng mà mỗi người gặp thường xuyên nhất, ở ổ cắm. @fig:enu-electricity cho điện năng sản xuất ở mỗi nước, chia cho số dân, dưới dạng công suất trung bình.

::: figure fig:enu-electricity {fig=b2-01-electricity width=0.92}
Điện năng sản xuất bình quân đầu người dưới dạng công suất trung bình, từ 1985 tới 2025, trên trục logarit [@owid2026energy]. Đường nét đứt là công suất của thức ăn, $\qty{96.9}{W}$. Việt Nam vượt qua nó trong khoảng từ 2008 tới 2009.
:::

Năm 1985 mỗi người Việt Nam có $\qty{9.8}{W}$ điện, ít hơn một bóng đèn nhỏ. Tới năm 2025 con số này là $\qty{348}{W}$, từ $\qty{310}{TW h}$ sản xuất trong năm. Đường của Việt Nam vượt công suất của thức ăn trong khoảng từ 2008 tới 2009. Trung Quốc tăng từ $\qty{44}{W}$ lên $\qty{853}{W}$ và vượt Anh vào năm 2018. Mức trung bình thế giới là $\qty{441}{W}$.

Ở Việt Nam, điện năng bình quân đầu người bằng một phần tư năng lượng bình quân đầu người, vì $348/1467 = 0{,}24$. Phần còn lại là than và dầu đốt trong nhà máy điện, nhà máy, động cơ và bếp. Một phần than còn dùng để làm ra chính điện năng ấy, và @sec:enu-primary-final đếm phần đó.

## Những con người sau giá trị trung bình

Một giá trị trung bình có thể che giấu sự chênh lệch. @fig:enu-population vẽ mỗi nước năm 2024 thành một thanh. Bề rộng của thanh là dân số, chiều cao là năng lượng bình quân đầu người, nên diện tích của thanh là năng lượng của cả nước. Các thanh được xếp từ thấp nhất tới cao nhất.

::: figure fig:enu-population {fig=b2-01-population width=0.95}
Các nước năm 2024, xếp theo năng lượng sơ cấp bình quân đầu người [@owid2026energy]. Bề rộng của mỗi thanh là dân số, chiều cao là công suất của mỗi người, còn diện tích là năng lượng của cả nước. Đường nét đứt là mức trung bình thế giới, $\qty{2.29}{kW}$. Các thanh cao hơn $\qty{12}{kW}$, là những nước nhỏ như Iceland và Qatar, bị cắt bớt.
:::

Mức trung bình thế giới năm 2024 là $\qty{2.29}{kW}$, và 61 phần trăm dân số sống ở những nước dưới mức đó. Một nửa nghèo hơn của dân số, ở các nước tính tới Indonesia, dùng 13 phần trăm năng lượng. Đầu trên có vài nước nhỏ với điện rẻ và công nghiệp nặng. Iceland luyện nhôm bằng điện từ thuỷ điện và địa nhiệt, và dùng $\qty{25}{kW}$ cho mỗi người. Một giá trị trung bình cũng che giấu sự chênh lệch ngay trong một nước. Một gia đình ở thành phố có ô tô và máy điều hoà dùng năng lượng gấp nhiều lần một gia đình ở nông thôn. @fig:enu-population không thể cho thấy điều đó.

Ở đầu dưới, các con số xuống thấp hơn cả công suất của thức ăn. Burundi chỉ có $\qty{32}{W}$ mỗi người, còn Cộng hoà Dân chủ Congo $\qty{36}{W}$. Người dân ở đó không sống bằng một phần ba khẩu phần thức ăn của một ngày. Thống kê chỉ tính nhiên liệu được mua bán, và bỏ qua củi và than củi mà các gia đình tự kiếm hay tự làm để nấu ăn. Ở những nước như vậy, phần lớn năng lượng người dân dùng chính là củi, và số liệu bỏ sót nó. Vì thế đầu bên trái của @fig:enu-population quá thấp, và một con số dưới $\qty{97}{W}$ là dấu hiệu có một nguồn bị bỏ sót khỏi phép đếm.

::: check chk:enu-one-person
1. Năm 2025 Thái Lan có 71,6 triệu dân và năng lượng bình quân đầu người $\qty{2.22}{kW}$. Tìm năng lượng sơ cấp của nước này trong năm, tính bằng TW h.
2. Đổi mức trung bình thế giới năm 2025, $\qty{2.31}{kW}$, ra kW h mỗi ngày.
3. Dựa vào @fig:enu-per-person, hãy nêu tên nước có năng lượng bình quân đầu người giảm khoảng một nửa từ 2000 tới 2025.
4. Giải thích vì sao năng lượng bình quân đầu người của Burundi trong số liệu thấp hơn công suất của thức ăn.
:::

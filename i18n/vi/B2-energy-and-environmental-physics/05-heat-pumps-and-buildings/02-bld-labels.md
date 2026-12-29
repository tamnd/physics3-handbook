---
title: Hiệu quả theo mùa và nhãn năng lượng
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/02-bld-labels.md
source_hash: "d5153c8d"
translator: agent
reviewed_by: ""
---

Hệ số của @sec:bld-cop được đo ở một điểm, với đường phố ở $\qty{35}{°C}$ và máy chạy hết công suất. Một mùa hè thật có ít giờ như thế. Phần lớn thời gian đường phố mát hơn, căn phòng cần ít lạnh hơn mức máy có thể cho, và máy chạy non tải. Một nhãn công bằng với người mua phải lấy trung bình trên cả mùa. Mục này cho thấy các tiêu chuẩn làm điều đó thế nào, và các ngôi sao trên nhãn của Việt Nam có nghĩa gì.

## Công suất lạnh, tải và non tải

::: figure fig:bld-capacity {fig=b2-05-capacity width=0.85}
Công suất lạnh tối đa và công suất điện của máy ở @tbl:bld-daikin theo nhiệt độ ngoài trời, cho một căn phòng ở $\qty{27}{°C}$. Đường thẳng là tải của mùa chuẩn trong ISO 16358-1: bằng không ở $\qty{20}{°C}$, tăng tới công suất lạnh tối đa ở $\qty{35}{°C}$. Dưới $\qty{35}{°C}$, máy có thể cho nhiều hơn mức căn phòng cần.
:::

@fig:bld-capacity đặt công suất lạnh tối đa của máy cạnh nhiệt độ ngoài trời. Khi đường phố ấm lên, công suất lạnh giảm và công suất điện tăng. Căn phòng lại cần điều ngược lại: nhiều lạnh hơn vào ngày nóng hơn, vì nhiều nhiệt hơn đi vào qua tường, cửa sổ và mái. Tiêu chuẩn ISO 16358-1 mô hình hóa nhu cầu đó bằng một đường thẳng [@iso2013cspf, cl. 6.3]. Tải bằng không ở $\qty{20}{°C}$ và bằng công suất lạnh tối đa ở $\qty{35}{°C}$:
$$ L(t) = \phi_{35}\, \frac{t - 20}{35 - 20} , $$ {#eq:bld-load}
trong đó $\phi_{35}$ là công suất lạnh tối đa ở $\qty{35}{°C}$ và $t$ là nhiệt độ ngoài trời tính bằng độ C. Ở $\qty{25}{°C}$ căn phòng cần $\qty{1.17}{kW}$, chỉ bằng 0,30 của $\qty{3.85}{kW}$ mà máy có thể cho.

Một máy cũ có máy nén một tốc độ đáp ứng một tải nhỏ bằng cách bật rồi tắt. Mỗi lần khởi động tốn năng lượng. Các dàn phải lạnh trở lại, áp suất phải tăng lên, còn các quạt thì chạy suốt. Tiêu chuẩn tính tổn thất đó bằng một hệ số non tải,
$$ \mathrm{PLF} = 1 - C_\mathrm{D}\,(1 - X) , $$ {#eq:bld-plf}
trong đó $X$ là tải chia cho công suất lạnh tối đa và $C_\mathrm{D}$ là một hệ số tổn thất, bằng 0,25 khi không đo [@iso2013cspf]. Hệ số ở non tải bằng hệ số ở đầy tải nhân với hệ số này. Ở $\qty{25}{°C}$, $X = 0{,}30$ và $\mathrm{PLF} = 0{,}83$, nên hệ số giảm từ 4,70 xuống 3,88.

Một máy biến tần thì thay đổi tốc độ của máy nén. Ở nửa tốc độ, nó chuyển một nửa lượng nhiệt qua cùng các dàn, nên các khoảng chênh ở các dàn giảm còn khoảng một nửa. Trong bậc thang của @fig:bld-ladder, khoảng chênh $\qty{17}{K}$ trong nhà và $\qty{10}{K}$ ngoài trời trở thành $\qty{8.5}{K}$ và $\qty{5}{K}$. Độ nâng giảm từ $\qty{35}{K}$ xuống $\qty{21.5}{K}$, và giới hạn của các dàn tăng từ 8,1 lên 13,6. Ở non tải, máy biến tần được lợi đúng ở chỗ máy cũ bị thiệt. Có một cái giá: dàn lạnh giờ ở $\qty{18.5}{°C}$, cao hơn điểm sương của căn phòng, và nó không còn làm khô không khí.

## Hệ số hiệu quả theo mùa

::: definition def:bld-spf (Hệ số hiệu quả theo mùa)
**Hệ số hiệu quả theo mùa** của một bơm nhiệt hay máy điều hòa là lượng nhiệt mà nó chuyển trong một mùa chia cho điện năng mà nó dùng trong cùng mùa đó. Với việc làm lạnh, nó được gọi là hệ số hiệu quả năng lượng theo mùa làm lạnh, CSPF.
:::

T1 đã gặp cùng hệ số này cho các bơm nhiệt sưởi ấm nhà, đo bằng công tơ trong một năm (T1, @sec:frg-real). Một nhãn không thể chờ một năm. Thay vào đó, tiêu chuẩn tính hệ số từ các phép thử. Nó chia mùa thành các khoảng một độ, từ $\qty{21}{°C}$ đến $\qty{35}{°C}$, và cho số giờ $n_j$ của mỗi khoảng. Trong khoảng $j$, căn phòng cần tải $L_j$ của @eq:bld-load, và máy đáp ứng nó với hệ số $K_j$, đã gồm hệ số của @eq:bld-plf. Nhiệt trong khoảng là $n_j L_j$ và điện năng là $n_j L_j / K_j$. Vậy
$$ \mathrm{CSPF} = \frac{\sum_j n_j L_j}{\sum_j n_j L_j / K_j} . $$ {#eq:bld-cspf}
Đây là một trung bình điều hòa có trọng số của các hệ số, với nhiệt của mỗi khoảng làm trọng số. Một khoảng có hệ số thấp kéo trung bình xuống nhiều hơn mức một khoảng có hệ số cao đẩy nó lên.

::: figure fig:bld-bins {fig=b2-05-bins width=0.85}
Số giờ của mùa trong các khoảng một độ. Các cột là mùa chuẩn của ISO 16358-1, tổng cộng 1817 giờ [@iso2013cspf, tbl. 3]. Các chấm là số giờ năm 2024 ở sân bay Nội Bài, Hà Nội, 6494 giờ từ $\qty{21}{°C}$ đến $\qty{35}{°C}$ [@smith2011]. Hà Nội còn có 103 giờ trên $\qty{35}{°C}$.
:::

@fig:bld-bins so sánh mùa chuẩn với một năm thật ở Hà Nội. Mùa chuẩn có 1817 giờ, với đỉnh ở $\qty{26}{°C}$. Năm 2024, Hà Nội có số giờ trong cùng khoảng nhiều hơn ba lần, và chúng nằm ấm hơn, với trung bình $\qty{27.3}{°C}$ so với $\qty{26.1}{°C}$. Một máy ở Hà Nội làm việc lâu hơn nhiều so với trong mùa chuẩn. Tuy vậy, hệ số là một tỉ số, và nó thay đổi ít hơn nhiều.

::: example ex:bld-cspf (Hệ số theo mùa của một máy)
Coi máy của @tbl:bld-daikin như thể nó có máy nén một tốc độ. Tìm CSPF của nó trên mùa chuẩn, với các hệ số ở đầy tải lấy từ bảng và $C_\mathrm{D} = 0{,}25$.

*Ước lượng.* Hệ số ở đầy tải đi từ khoảng 4,0 ở $\qty{21}{°C}$ xuống 3,67 ở $\qty{35}{°C}$. Nhiệt lớn nhất ở gần $\qty{27}{°C}$, nơi hệ số khoảng 3,8 trước tổn thất do bật tắt.

*Lời giải.* Trong mỗi khoảng, đọc công suất lạnh và công suất điện từ bảng, nối các hàng của nó bằng các đoạn thẳng. Ở $\qty{27}{°C}$, công suất lạnh là $\qty{3.78}{kW}$ và công suất điện là $\qty{0.848}{kW}$. Tải là $3{,}52 \times 7/15 = \qty{1.64}{kW}$, nên $X = 0{,}43$ và $\mathrm{PLF} = 0{,}86$. Khi đó máy dùng $\qty{1.64}{kW}/(4{,}46 \times 0{,}86) = \qty{0.43}{kW}$. Các tổng trên cả mười lăm khoảng cho nhiệt $\qty{2581}{kW.h}$ và điện năng $\qty{675}{kW.h}$, nên
$$ \mathrm{CSPF} = \frac{\qty{2581}{kW.h}}{\qty{675}{kW.h}} = 3.82 . $$
Không có tổn thất do bật tắt, cũng các tổng đó cho 4,40. Với số giờ của Hà Nội năm 2024 thay cho số giờ chuẩn, hệ số là 3,79.

*Kiểm tra.* TCVN 7830 cho phép nhà sản xuất máy một tốc độ bỏ qua các khoảng và nhân hệ số ở $\qty{35}{°C}$ với 1,062 [@tcvn2021ac]. Cách đó cho $3{,}67 \times 1{,}062 = 3{,}90$, gần 3,82. Hệ số 1,062 là kết quả các khoảng cho với độ dốc mặc định của tiêu chuẩn, trong đó công suất lạnh tăng nhanh hơn một chút vào ngày mát so với máy này.
:::

Thực ra máy này là máy biến tần, và nhà sản xuất của nó ghi hệ số theo mùa 21,0 đơn vị nhiệt Anh cho mỗi oát giờ theo phép thử của Mỹ, tức 6,15 [@daikin2024, p. 4]. Phép thử đó dùng các khoảng khác và các căn phòng khác, nên không thể đặt trực tiếp 6,15 cạnh 3,82. Nó cho thấy máy biến tần được lợi bao nhiêu ở non tải.

## Nhãn và sao

Từ ngày 1 tháng 7 năm 2013, mọi máy điều hòa bán ở Việt Nam đều phải dán nhãn năng lượng [@nguyen2026, p. 21]. Con số trên nhãn là CSPF của TCVN 7830, tính với mùa chuẩn, và mức của máy được biểu thị bằng một đến năm sao. @tbl:bld-tcvn cho các mức của bản năm 2021, có hiệu lực từ ngày 1 tháng 1 năm 2025 [@tcvn2021ac; @nguyen2026, p. 24]. Mức 1 là mức tối thiểu: máy dưới mức này không được bán.

| Loại và công suất lạnh tối đa | 1 sao | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Một cụm, mọi cỡ | 2,80 | 3,00 | 3,20 | 3,40 | 3,60 |
| Hai cụm, dưới $\qty{4.5}{kW}$ | 3,10 | 3,40 | 3,60 | 4,80 | 5,20 |
| Hai cụm, $\qty{4.5}{kW}$ đến $\qty{7}{kW}$ | 3,00 | 3,20 | 3,40 | 4,60 | 5,00 |
| Hai cụm, $\qty{7}{kW}$ đến $\qty{12}{kW}$ | 2,80 | 3,00 | 3,20 | 4,40 | 4,80 |

: CSPF thấp nhất cho mỗi số sao trên nhãn của Việt Nam, theo TCVN 7830:2021 [@tcvn2021ac, tbl. 1]. Tiêu chuẩn áp dụng cho các máy tới $\qty{12}{kW}$. {#tbl:bld-tcvn}

::: figure fig:bld-stars {fig=b2-05-stars width=0.85}
Hai thang hệ số làm lạnh theo mùa. Thanh trên cho các sao của TCVN 7830:2021 với máy hai cụm dưới $\qty{4.5}{kW}$ [@tcvn2021ac]. Thanh dưới cho các hạng của nhãn châu Âu, từ G đến A+++ [@eu2011ac]. Các vạch là CSPF 3,82 của @ex:bld-cspf và giá trị 3,67 của phép thử ở $\qty{35}{°C}$. Hai thang dùng các mùa khác nhau, nên chỉ so sánh được một cách đại khái.
:::

Bước nhảy từ ba sao lên bốn sao là lớn. Theo bản năm 2015, một máy hai cụm cần 4,20 để đạt năm sao, và bản năm 2021 nâng con số đó lên 5,20, nhiều hơn một phần tư [@nguyen2026, p. 24]. Theo quy tắc 1,062, một máy một tốc độ cần hệ số 4,52 ở $\qty{35}{°C}$ để đạt bốn sao, và ít máy làm được. Máy của @ex:bld-cspf, chạy một tốc độ, đạt ba sao. Các mức này đẩy người mua sang máy biến tần, loại đã chiếm 70 phần trăm trong 2,3 triệu máy bán ra năm 2022 [@nguyen2026, p. 9].

Liên minh châu Âu dùng một nhãn tương tự với các chữ cái [@eu2011ac]. Hệ số theo mùa SEER của nó dùng các khoảng của châu Âu và nhiệt độ thiết kế $\qty{35}{°C}$. Một máy cần ít nhất 8,50 để đạt A+++, 6,10 để đạt A++ và 5,60 để đạt A+. Nó cũng cho bơm nhiệt một hệ số mùa đông, SCOP, với nhiệt độ thiết kế $\qty{-10}{°C}$ cho khí hậu trung bình. Các khoảng và các quy tắc khác với của TCVN, nên một máy A++ của châu Âu và một máy năm sao của Việt Nam gần nhau nhưng không như nhau.

::: example ex:bld-season (Giá trị của hai sao)
Máy điều hòa của một phòng ngủ chạy 1200 giờ một năm và chuyển trung bình $\qty{2.0}{kW}$ nhiệt, tổng cộng $\qty{2400}{kW.h}$. So sánh điện năng của một máy có CSPF 3,10, vừa đủ một sao, với một máy có 5,00, ở mức bốn sao.

*Ước lượng.* Máy tốt hơn có hệ số lớn hơn khoảng 1,6 lần, nên nó dùng khoảng 0,6 lần điện năng.

*Lời giải.* Điện năng bằng nhiệt chia cho hệ số:
$$ E_{3.10} = \frac{\qty{2400}{kW.h}}{3.10} = \qty{774}{kW.h} , \qquad E_{5.00} = \frac{\qty{2400}{kW.h}}{5.00} = \qty{480}{kW.h} . $$
Máy tốt hơn tiết kiệm $\qty{294}{kW.h}$ mỗi năm. Với giá tròn 3000 đồng cho mỗi kilôoát giờ, đó là khoảng 0,9 triệu đồng mỗi năm.

*Kiểm tra.* $480/774 = 0{,}62$, gần ước lượng 0,6.
:::

Khoản tiết kiệm tăng theo số giờ. Một máy ở Hà Nội chạy nhiều giờ như các chấm của @fig:bld-bins chuyển lượng nhiệt gấp mấy lần mùa chuẩn, và tiết kiệm được gấp mấy lần.

::: check chk:bld-labels
1. Với tải của @eq:bld-load, tìm tải ở $\qty{30}{°C}$ cho một máy có $\phi_{35} = \qty{3.52}{kW}$.
2. Một máy một tốc độ đáp ứng một tải bằng 0,40 công suất lạnh của nó. Tìm hệ số non tải.
3. Hai khoảng mang cùng một lượng nhiệt. Trong khoảng này hệ số là 3, trong khoảng kia là 6. Tìm hệ số của cả hai.
4. Một máy hai cụm $\qty{3.5}{kW}$ có CSPF 4,5. Nó đạt mấy sao theo TCVN 7830:2021?
:::

---
title: Áp suất không khí
source: content/B1-physics-of-everyday-things/11-weather-at-home/01-wth-air-pressure.md
source_hash: "2786e97b"
translator: agent
reviewed_by: ""
---

Ứng dụng thời tiết hiện một con số như $\qty{1008}{hPa}$ bên cạnh nhiệt độ, và phần lớn mọi người bỏ qua nó. Thế nhưng con số đó là trọng lượng của toàn bộ cột không khí trên mỗi mét vuông quanh bạn, và sự thay đổi của nó có thể báo trước một cơn bão từ một ngày trước. Muốn đọc nó cho đúng, ta cần ba điều. Ta cần biết khí áp kế đo gì, con số dao động thế nào vào một ngày yên tĩnh, và nó giảm thế nào khi bão tới.

## Khí áp kế chỉ gì

Chương 7 đã thấy rằng không khí ở mặt đất đỡ trọng lượng của cả cột khí phía trên (@sec:bol-pressure). Mỗi mét vuông đỡ khoảng mười tấn không khí (@ex:bol-air-mass). Bản tin thời tiết cho áp suất theo héctôpascan: $\qty{1}{hPa} = \qty{100}{Pa}$, nên áp suất chuẩn $\qty{101.325}{kPa}$ bằng $\qty{1013.25}{hPa}$. [Héctôpascan]{.idx} chính là milibar cũ mang tên mới, nên sách cũ và ứng dụng mới cho cùng một con số.

Khí áp kế đo áp suất ở chỗ nó đặt, gọi là áp suất trạm. Áp suất này giảm khi bạn lên cao, theo @eq:bol-hydrostatic. Không khí ở $\qty{30}{°C}$ gần mặt đất có khối lượng riêng $\qty{1.16}{kg/m^3}$, nên cứ lên một mét thì áp suất giảm $\rho g = \qty{11.4}{Pa}$, khoảng $\qty{0.11}{hPa}$. Một chiếc điện thoại mang từ tầng trệt lên tầng mười thấy áp suất giảm khoảng $\qty{3}{hPa}$. Một trạm ở Đà Lạt, cao $\qty{1500}{m}$, ngày nào cũng đọc được gần $\qty{850}{hPa}$.

Vậy không thể so trực tiếp số đọc của hai trạm ở hai độ cao khác nhau. Các cơ quan khí tượng đổi mỗi số đọc ra áp suất mà trạm sẽ có nếu nó ở mực nước biển. Họ coi lớp không khí bên dưới trạm có nhiệt độ của trạm. Áp suất đó là con số mà bản đồ và sân bay dùng. Sân bay gọi nó là QNH, và đó là con số trong các bản tin METAR của chương này. Với một trạm ở độ cao $z$, không khí có một nhiệt độ của @eq:bol-isothermal cho
$$ p_0 = p\,e^{z/H} , \qquad H = \frac{RT}{Mg} , $$ {#eq:wth-sea-level}
trong đó $p$ là áp suất trạm và $H$ là độ cao thang của @eq:bol-scale-height.

::: example ex:wth-sea-level (Khí áp kế trên cao trong một toà tháp)
Một chiếc điện thoại ở tầng bốn mươi của một toà tháp ở Hà Nội, cao $\qty{120}{m}$ so với mực nước biển, đọc được $\qty{1000.0}{hPa}$. Không khí ở $\qty{30}{°C}$. Áp suất ở mực nước biển là bao nhiêu?

*Ước lượng.* Với khoảng $\qty{0.11}{hPa}$ cho mỗi mét, $\qty{120}{m}$ không khí thêm khoảng $\qty{13}{hPa}$. Đáp số gần $\qty{1013}{hPa}$.

*Lời giải.* Độ cao thang ở $T = \qty{303.15}{K}$ là
$$ H = \frac{RT}{Mg} = \frac{\const{R} \times \qty{303.15}{K}}{\qty{0.02896}{kg/mol} \times \qty{9.807}{m/s^2}} = \qty{8874}{m} . $$
Khi đó @eq:wth-sea-level cho
$$ p_0 = \qty{1000.0}{hPa} \times e^{120/8874} = \qty{1000.0}{hPa} \times 1.01362 = \qty{1013.6}{hPa} . $$

*Kiểm tra.* Khí quyển chuẩn của @eq:bol-standard cho $\qty{1014.4}{hPa}$, và không khí ở $\qty{15}{°C}$ cho $\qty{1014.3}{hPa}$. Với một cột khí ngắn như vậy, nhiệt độ của cột làm đáp số thay đổi chưa tới $\qty{1}{hPa}$.
:::

## Áp cao và áp thấp

Bản đồ thời tiết vẽ các đường nối những nơi có cùng áp suất mực nước biển, cách nhau $\qty{4}{hPa}$. Các đường đó là [đường đẳng áp]{.idx}, và @fig:wth-map phác một bản đồ có chúng. Nơi áp suất cao hơn mọi chỗ xung quanh, bản đồ ghi chữ H, kí hiệu quốc tế của vùng áp cao. Nơi áp suất thấp hơn, bản đồ ghi chữ L cho vùng áp thấp. Không khí bị đẩy từ chỗ áp suất cao về chỗ áp suất thấp, mạnh hơn ở nơi các đường đẳng áp sít nhau.

::: figure fig:wth-map {fig=b1-11-map width=0.9}
Hình vẽ phác một bản đồ thời tiết, không phải của một ngày có thật. Các đường đẳng áp cách nhau $\qty{4}{hPa}$ bao quanh một vùng áp thấp (L) và một vùng áp cao (H). Các mũi tên cho thấy gió gần mặt đất. Ở nửa phía bắc của Trái Đất, gió quay ngược chiều kim đồng hồ quanh vùng áp thấp và theo chiều kim đồng hồ quanh vùng áp cao. Gió cắt các đường đẳng áp dưới một góc nhỏ, hướng về vùng áp thấp.
:::

Không khí không chảy thẳng xuống theo dốc áp suất. Trái Đất quay bên dưới nó, và ở nửa phía bắc của Trái Đất, điều này làm không khí đang chuyển động lệch sang phải. Rốt cuộc gió thổi gần như dọc theo các đường đẳng áp, ngược chiều kim đồng hồ quanh vùng áp thấp và theo chiều kim đồng hồ quanh vùng áp cao. Gần mặt đất, ma sát làm gió chậm lại, và gió cắt các đường đẳng áp dưới một góc nhỏ về phía vùng áp thấp. Vậy gần mặt đất, không khí chảy vào vùng áp thấp và phải bốc lên ở đó. Không khí bốc lên tạo thành mây, như @sec:wth-lapse-rate cho thấy, và vì thế vùng áp thấp mang tới thời tiết xấu.

Hà Nội nằm giữa hai hệ khí áp lớn thay phiên nhau. Mùa đông, không khí lạnh và đặc trên Siberia và Trung Quốc tạo thành một vùng áp cao rộng lớn, và Hà Nội ở rìa phía nam của nó. Mùa hè, lục địa châu Á nóng lên, và một vùng áp thấp rộng nằm trên lục địa. Các bản tin METAR của Nội Bài, sân bay của Hà Nội, cho thấy sự thay phiên này [@smith2011]. Áp suất trung bình của tháng 1 năm 2024 là $\qty{1019.8}{hPa}$, và của tháng 7 là $\qty{1002.6}{hPa}$. Hiệu số, $\qty{17}{hPa}$, ứng với khoảng $\qty{175}{kg}$ không khí nhiều hơn trên mỗi mét vuông vào mùa đông.

## Thuỷ triều hằng ngày của không khí

Hãy theo dõi một khí áp kế vào một ngày lặng gió, kim của nó không đứng yên. @fig:wth-tide cho thấy điều đó trên các bản tin của cả một năm. Với mỗi tháng, ta lấy áp suất trung bình của từng giờ trong ngày rồi trừ đi giá trị trung bình của tháng. Phần còn lại là dao động lặp lại mỗi ngày.

::: figure fig:wth-tide {fig=b1-11-tide width=1}
Thuỷ triều hằng ngày của áp suất ở Nội Bài, Hà Nội, năm 2024 [@smith2011]. Với tháng 1, tháng 4 và tháng 7, mỗi đường cho áp suất trung bình (QNH) của từng giờ địa phương trừ đi giá trị trung bình của tháng. Áp suất cao nhất gần 9:00 và thấp nhất gần 16:00, với một đỉnh thứ hai nhỏ hơn gần 22:00.
:::

Dạng dao động giống nhau ở mọi tháng. Áp suất cao nhất lúc 9:00 tới 10:00 và thấp nhất lúc 16:00. Một đỉnh thứ hai nhỏ hơn tới gần 22:00 tới 23:00, và một đáy nông trước rạng sáng. Từ giờ cao nhất tới giờ thấp nhất, biên độ là $\qty{4.2}{hPa}$ vào tháng 1, $\qty{5.2}{hPa}$ vào tháng 4 và $\qty{3.3}{hPa}$ vào tháng 7. Tính cả năm, đỉnh trung bình là $+\qty{2.1}{hPa}$ lúc 9:00 và đáy trung bình là $-\qty{2.3}{hPa}$ lúc 16:00.

Đây là [thuỷ triều khí quyển]{.idx}, nhưng Mặt Trăng không gây ra nó. Các đỉnh của nó tới vào cùng những giờ đồng hồ suốt năm, nên chúng đi theo Mặt Trời. Mỗi sáng, ánh nắng làm ấm không khí, ở mặt đất và cả trên cao, nơi ôzôn và hơi nước hấp thụ nó. Cả bầu khí quyển ngân lên như một quả chuông được gõ mỗi ngày một lần, và nó ngân mạnh nhất với chu kì 12 giờ. Bản đồ từ các trạm khí tượng khắp thế giới cho thấy thuỷ triều mười hai giờ này [@dai1999]. Ở vùng nhiệt đới, nó dao động từ 1 tới $\qty{1.3}{hPa}$ về mỗi phía, với các đỉnh gần 10:00 và 22:00. Trên đất liền, một dao động mỗi ngày một lần cộng thêm vào, và cùng nhau chúng tạo ra các đường của @fig:wth-tide.

Thuỷ triều này quan trọng khi bạn đọc khí áp kế. Áp suất giảm $\qty{4}{hPa}$ từ 10:00 tới 16:00 là một buổi chiều bình thường ở Hà Nội, không phải một cơn bão. Muốn thấy thời tiết, hãy so số đọc với số đọc vào cùng giờ hôm trước.

## Một đợt không khí lạnh tháng Giêng

Bây giờ hãy xem một tuần mà thời tiết thay đổi. @fig:wth-week cho thấy các bản tin của Nội Bài từ ngày 18 tới ngày 26 tháng 1 năm 2024.

::: figure fig:wth-week {fig=b1-11-week width=1}
Một đợt không khí lạnh ở Nội Bài, 18 tới 26 tháng 1 năm 2024, giờ địa phương [@smith2011]. (a) Áp suất. (b) Nhiệt độ $T$ và điểm sương $T_\mathrm{d}$. Cuối ngày 20 tháng 1, gió đổi từ hướng đông nam sang hướng đông bắc, không khí lạnh đi và khô đi, và áp suất tăng suốt ba ngày.
:::

Cho tới tối ngày 20 tháng 1, gió đông nam mang không khí ấm và ẩm từ biển vào. Nhiệt độ dao động giữa $\qty{20}{°C}$ ban đêm và $\qty{27}{°C}$ buổi chiều. Áp suất lên xuống theo thuỷ triều hằng ngày, trong khoảng từ $\qty{1011}{hPa}$ tới $\qty{1018}{hPa}$. Số đọc thấp nhất rơi vào 15:00 ngày 19 tháng 1, đúng giờ áp suất xuống thấp nhất của thuỷ triều buổi chiều. Từ 21:00 tới nửa đêm ngày 20 tháng 1, gió chuyển sang hướng đông bắc, có mưa nhỏ, và không khí lạnh đi 4 độ. Tới đêm ngày 22 tháng 1, nhiệt độ là $\qty{11}{°C}$, và áp suất ở mức $\qty{1028}{hPa}$. Nó lên tới $\qty{1032}{hPa}$ lúc 9:30 ngày 24 tháng 1.

Ranh giới giữa khối không khí ấm và khối không khí lạnh là một [frông lạnh]{.idx}. Phía sau nó, không khí lạnh từ vùng áp cao trên Trung Quốc tràn xuống phía nam sát mặt đất. Ở cùng áp suất, không khí lạnh đặc hơn không khí ấm, nên một cột không khí lạnh nặng hơn. Mức tăng $\qty{21}{hPa}$ đi từ một đáy của thuỷ triều ngày tới một đỉnh, và khoảng $\qty{4}{hPa}$ trong đó là thuỷ triều. Phần còn lại, $\qty{17}{hPa}$, ứng với khoảng $\qty{170}{kg}$ không khí nhiều hơn trên mỗi mét vuông. Điểm sương cũng giảm, từ $\qty{20}{°C}$ xuống khoảng $\qty{4}{°C}$, điều mà @sec:wth-humidity giải thích. @sec:wth-storms sẽ trở lại với frông này.

## Bão Yagi

Bão Yagi là xoáy thuận nhiệt đới mạnh nhất năm 2024 [@wmo2025asia]. Lúc mạnh nhất, ngày 5 tháng 9 trên Biển Đông, tâm bão có áp suất $\qty{915}{hPa}$, và gió thổi với tốc độ 105 hải lí mỗi giờ. Bão đi qua đảo Hải Nam và đổ bộ vào miền Bắc Việt Nam ngày 7 tháng 9, rồi suy yếu nhanh trên đất liền. @fig:wth-yagi cho thấy những gì sân bay Hà Nội ghi được.

::: figure fig:wth-yagi {fig=b1-11-yagi width=1 interactive=wth-yagi}
Bão Yagi ở Nội Bài, 6 tới 9 tháng 9 năm 2024, giờ địa phương [@smith2011]. (a) Áp suất (nét liền), và áp suất sau khi trừ đi thuỷ triều hằng ngày của tháng 9 (nét đứt). Số đọc thấp nhất là $\qty{985}{hPa}$ lúc 18:00 và 18:30 ngày 7 tháng 9. (b) Gió trung bình (đường) và gió giật (chấm).
:::

Ngày 6 tháng 9, áp suất vẫn dao động theo thuỷ triều, trong khoảng từ $\qty{997}{hPa}$ tới $\qty{1002}{hPa}$. Sáng ngày 7 tháng 9, nó đọc $\qty{997}{hPa}$ lúc 9:00. Rồi nó giảm khoảng $\qty{1}{hPa}$ mỗi giờ, xuống $\qty{985}{hPa}$ lúc 18:00. Gió trung bình tăng lên $\qty{15.4}{m/s}$, và gió giật đạt $\qty{24.7}{m/s}$, khoảng $\qty{90}{km/h}$. Khi bão đi qua, gió đổi từ hướng tây bắc qua hướng bắc sang hướng đông. Tới đêm ngày 8 tháng 9, áp suất đã trở lại trên $\qty{1000}{hPa}$.

Một phần của sự sụt áp đó là thuỷ triều. Thuỷ triều trung bình của tháng 9 là $+\qty{1.9}{hPa}$ lúc 9:00 và $-\qty{1.9}{hPa}$ lúc 18:00. Vậy ngay cả một ngày yên tĩnh cũng mất $\qty{3.8}{hPa}$ giữa hai giờ này. Đường nét đứt của @fig:wth-yagi a đã trừ đi thuỷ triều, và sự sụt áp do chính cơn bão hiện rõ ra.

::: example ex:wth-yagi-fall (Lượng không khí mà cơn bão lấy đi)
Áp suất ở Nội Bài giảm từ $\qty{997}{hPa}$ lúc 9:00 xuống $\qty{985}{hPa}$ lúc 18:00 ngày 7 tháng 9 năm 2024. Bao nhiêu phần của sự sụt áp đó là do cơn bão, và bão đã lấy đi bao nhiêu không khí khỏi cột khí trên mỗi mét vuông?

*Ước lượng.* Thuỷ triều chiếm khoảng $\qty{4}{hPa}$ của sự sụt áp, nên cơn bão chiếm khoảng $\qty{8}{hPa}$. Mỗi héctôpascan là $\qty{100}{Pa}$, trọng lượng của khoảng $\qty{10}{kg}$ trên một mét vuông. Cơn bão đã lấy đi khoảng $\qty{80}{kg}$ trên mỗi mét vuông.

*Lời giải.* Áp suất giảm $\qty{12}{hPa}$. Thuỷ triều đổi từ $+\qty{1.9}{hPa}$ sang $-\qty{1.9}{hPa}$, chiếm $\qty{3.8}{hPa}$ trong đó. Phần của cơn bão là $\Delta p = 12 - 3{,}8 = \qty{8.2}{hPa} = \qty{820}{Pa}$. Áp suất là trọng lượng của cột khí trên mỗi mét vuông, nên khối lượng đã rời khỏi mỗi mét vuông là
$$ \frac{\Delta p}{g} = \frac{\qty{820}{Pa}}{\qty{9.807}{m/s^2}} = \qty{84}{kg/m^2} . $$

*Kiểm tra.* Ở $\qty{985}{hPa}$, cột khí vẫn còn $\qty{98500}{Pa}/g = \qty{10040}{kg}$ trên mỗi mét vuông. Cơn bão ở Hà Nội lấy đi chưa tới một phần trăm lượng không khí. Trong mắt bão trên biển, $\qty{915}{hPa}$ nghĩa là khoảng một phần mười không khí đã mất đi.
:::

::: check chk:wth-pressure
1. Một chiếc điện thoại ở tầng trệt đọc được $\qty{1008.0}{hPa}$. Ở tầng mười, cao hơn $\qty{30}{m}$, nó đọc được bao nhiêu, trong không khí ở $\qty{30}{°C}$?
2. Một khí áp kế ở Hà Nội đọc $\qty{1010}{hPa}$ lúc 10:00 và $\qty{1006}{hPa}$ lúc 16:00. Có phải bão sắp tới không? Số đọc nào sẽ cho bạn biết nhiều hơn?
3. Vì sao bản đồ thời tiết dùng áp suất mực nước biển mà không dùng áp suất mà mỗi trạm đọc được?
:::

---
title: Bài tập
source: content/B1-physics-of-everyday-things/11-weather-at-home/exercises.md
source_hash: "5a5af53e"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Trừ khi bài nói khác, hãy lấy $g = \qty{9.807}{m/s^2}$, $M = \qty{0.02896}{kg/mol}$ cho không khí khô và $M_\mathrm{w} = \qty{0.018015}{kg/mol}$ cho nước. Hãy dùng công thức Magnus @eq:wth-magnus cho áp suất bão hoà.

## Áp suất không khí

::: exercise exr:wth-dalat (Khí áp kế ở Đà Lạt) {level=1 kind=computation}
Một khí áp kế ở Đà Lạt, cao $\qty{1500}{m}$ so với mực nước biển, đọc $\qty{850}{hPa}$ vào một buổi sáng không khí ở $\qty{18}{°C}$. (a) Tìm độ cao thang $H$ của không khí ở nhiệt độ này. (b) Dùng @eq:wth-sea-level để tìm áp suất mực nước biển mà cơ quan khí tượng báo cáo. (c) Bao nhiêu phần không khí của Trái Đất nằm thấp hơn Đà Lạt?
:::

::: exercise exr:wth-air-mass (Sức nặng của một vùng áp thấp) {level=1 kind=computation}
(a) Tìm khối lượng không khí trên mỗi mét vuông ở $\qty{1013}{hPa}$ và ở $\qty{985}{hPa}$, mức áp suất thấp nhất của bão Yagi ở Nội Bài. (b) Vùng áp thấp chứa ít không khí hơn bao nhiêu phần trăm? (c) Tìm độ thay đổi của lực mà không khí ép lên một mái nhà rộng $\qty{60}{m^2}$. Vì sao mái nhà không bị nhấc lên?
:::

::: exercise exr:wth-tide-rule (Quy tắc bị thuỷ triều đánh lừa) {level=2 kind=data}
Một quy tắc kinh nghiệm nói rằng áp suất giảm hơn $\qty{3}{hPa}$ trong ba giờ là dấu hiệu thời tiết xấu. Vào tháng 9, thuỷ triều hằng ngày ở Nội Bài (@fig:wth-tide) là $+\qty{1.23}{hPa}$ lúc 11:00, $-\qty{1.52}{hPa}$ lúc 14:00 và $-\qty{1.94}{hPa}$ lúc 17:00. (a) Riêng thuỷ triều làm số đọc giảm bao nhiêu từ 11:00 tới 14:00? (b) Một khí áp kế giảm $\qty{4}{hPa}$ từ 11:00 tới 14:00. Bao nhiêu phần của sự sụt áp đó là do thời tiết? (c) Nó giảm thêm $\qty{4}{hPa}$ nữa từ 14:00 tới 17:00. Bao nhiêu phần của lần giảm này là do thời tiết? Lần giảm nào đáng lo hơn?
:::

::: exercise exr:wth-yagi-back (Sau cơn bão) {level=2 kind=data}
Sau bão Yagi, áp suất ở Nội Bài tăng từ $\qty{985}{hPa}$ lúc 18:00 ngày 7 tháng 9 năm 2024 lên $\qty{994}{hPa}$ lúc nửa đêm (@fig:wth-yagi). Thuỷ triều tháng 9 là $-\qty{1.86}{hPa}$ lúc 18:00 và $+\qty{0.79}{hPa}$ lúc nửa đêm. (a) Tìm tốc độ tăng trung bình theo héctôpascan mỗi giờ. (b) Bao nhiêu phần của mức tăng là do thuỷ triều, và bao nhiêu là do thời tiết? (c) Bao nhiêu không khí đã trở lại trên mỗi mét vuông? So sánh với $\qty{84}{kg}$ đã rời đi trong chín giờ trước khi áp suất xuống thấp nhất (@ex:wth-yagi-fall).
:::

## Nước trong không khí

::: exercise exr:wth-twenty (Căn phòng mát) {level=1 kind=computation}
Không khí trong một căn phòng ở $\qty{20}{°C}$ với độ ẩm tương đối $50\,\%$. (a) Tìm áp suất bão hoà và áp suất hơi nước. (b) Tìm điểm sương bằng @eq:wth-dew-point. (c) Trên bàn có một lon nước lấy từ tủ lạnh ra ở $\qty{5}{°C}$ và một cốc nước máy ở $\qty{15}{°C}$. Nước đọng trên vật nào?
:::

::: exercise exr:wth-afternoon (Buổi chiều nóng) {level=1 kind=data}
Lúc 14:00 ngày 5 tháng 7 năm 2024, Nội Bài báo cáo $\qty{35}{°C}$ với điểm sương $\qty{24}{°C}$. (a) Tìm độ ẩm tương đối. (b) Buổi tối, không khí giữ nguyên lượng hơi nước và nguội đi còn $\qty{30}{°C}$. Khi đó độ ẩm tương đối là bao nhiêu? (c) So sánh các đáp án của bạn với @fig:wth-day.
:::

::: exercise exr:wth-magnus-cc (Magnus gặp Clausius và Clapeyron) {level=3 kind=derivation}
(a) Lấy lôgarit của @eq:wth-magnus và chứng tỏ rằng hệ số góc của nó là
$$ \frac{\mathrm{d}\ln p_\mathrm{s}}{\mathrm{d}t} = \frac{17.625 \times 243.04}{(243.04 + t)^2} , $$
trong đó $t$ là nhiệt độ tính bằng độ C mà @eq:wth-magnus gọi là $T$. (b) Hệ số góc @eq:bol-cc-slope của Clausius và Clapeyron cho $\mathrm{d}\ln p_\mathrm{s}/\mathrm{d}T = L_\mathrm{v}M_\mathrm{w}/(RT^2)$. So sánh hai hệ số góc ở $\qty{0}{°C}$, $\qty{20}{°C}$ và $\qty{40}{°C}$, khi $L_\mathrm{v}$ lần lượt là $2{,}501$, $2{,}453$ và $\qty{2.406}{MJ/kg}$. (c) Với $L_\mathrm{v}$ không đổi, hệ số góc sẽ giảm theo $1/T^2$. Chứng tỏ rằng hệ số góc của Magnus giảm nhanh hơn, và giải thích từ các giá trị của $L_\mathrm{v}$ vì sao điều đó hợp với dữ liệu.
:::

::: exercise exr:wth-nom (Tường ẩm) {level=2 kind=data}
@fig:wth-exr-nom cho thấy nhiệt độ và điểm sương ở Nội Bài từ ngày 23 tháng 1 tới ngày 2 tháng 2 năm 2024. Điểm sương trung bình ngày là $\qty{10.2}{°C}$ vào ngày 29 tháng 1, $\qty{13.0}{°C}$ vào ngày 30 tháng 1, $\qty{15.6}{°C}$ vào ngày 31 tháng 1 và $\qty{17.8}{°C}$ vào ngày 1 tháng 2. Giả sử tường dày và sàn lát gạch của một ngôi nhà vẫn ở $\qty{12}{°C}$ sau tuần lạnh. (a) Nước bắt đầu đọng trên chúng vào ngày nào? (b) Vào ngày 1 tháng 2, tìm áp suất hơi nước của không khí và áp suất bão hoà ở mặt tường. Không khí nhả ra bao nhiêu phần hơi nước của nó khi nguội đi ở mặt tường? (c) Có nên mở cửa sổ vào một ngày như thế không? Nêu một lí do dựa vào đồ thị.
:::

::: figure fig:wth-exr-nom {fig=b1-11-exr-nom width=1}
Nhiệt độ (đường trên) và điểm sương (đường dưới) ở Nội Bài từ ngày 23 tháng 1 tới ngày 2 tháng 2 năm 2024 [@smith2011]. Sau một tuần lạnh, không khí ấm và ẩm tràn tới, và điểm sương tăng khoảng $\qty{10}{K}$ trong bốn ngày. Thanh ngang đánh dấu những ngày có sương mù.
:::

::: exercise exr:wth-ac-water (Nước từ máy điều hoà) {level=2 kind=computation}
Một máy điều hoà hút không khí trong phòng ở $\qty{30}{°C}$ với độ ẩm tương đối $70\,\%$. Mỗi giờ có khoảng $\qty{150}{m^3}$ không khí này đi sát qua dàn lạnh, và rời dàn ở trạng thái bão hoà ở $\qty{12}{°C}$. (a) Tìm khối lượng hơi nước trong mỗi mét khối không khí trong phòng, với $\rho_\mathrm{v} = p_\mathrm{v}M_\mathrm{w}/(RT)$. (b) Áp suất giữ nguyên, nên tỉ lệ số phân tử là nước giảm theo tỉ số $p_\mathrm{s}(\qty{12}{°C})/p_\mathrm{v}$. Bao nhiêu phần hơi nước còn lại trong không khí? (c) Mỗi giờ có bao nhiêu lít nước chảy ra khỏi ống thoát?
:::

::: exercise exr:wth-heat (Buổi chiều nào khó chịu hơn) {level=1 kind=data}
Dùng @fig:wth-heat-index. (a) Đọc chỉ số nhiệt ở $\qty{32}{°C}$ và $80\,\%$. (b) Một buổi chiều ở $\qty{36}{°C}$ và $40\,\%$, một buổi chiều khác ở $\qty{32}{°C}$ và $70\,\%$. Ước lượng chỉ số nhiệt của mỗi buổi. Buổi nào nặng nề hơn với cơ thể? (c) Vì sao vào một ngày ẩm, quạt giúp ít hơn so với vào một ngày khô ở cùng nhiệt độ?
:::

## Không khí bốc lên

::: exercise exr:wth-two-bases (Hai ngày, hai bầu trời) {level=1 kind=computation}
(a) Dùng @eq:wth-cloud-base để tìm chân mây trong hai ngày. Ngày thứ nhất, không khí ở $\qty{30}{°C}$ với điểm sương $\qty{22}{°C}$. Ngày thứ hai, nó ở $\qty{25}{°C}$ với điểm sương $\qty{24}{°C}$. (b) Bầu trời ngày thứ hai trông thế nào? (c) Một phi công dù lượn cưỡi các bọt khí bốc lên tới chân mây. Ngày nào tốt hơn cho một chuyến bay dài?
:::

::: exercise exr:wth-parcel-rise (Một khối khí lúc 13:00) {level=2 kind=computation}
Lúc 13:00 ngày 5 tháng 7 năm 2024, một khối khí rời mặt đất ở $\qty{34}{°C}$ với điểm sương $\qty{24}{°C}$. Lấy $\Gamma_\mathrm{dp} = \qty{1.9}{K/km}$. (a) Tìm nhiệt độ và điểm sương của nó ở độ cao $\qty{500}{m}$. (b) Chúng gặp nhau ở độ cao nào? (c) Nhiệt độ của khối khí ở đó là bao nhiêu? (d) So sánh độ cao bạn tìm được với chân mây $\qty{1250}{m}$ mà sân bay báo cáo.
:::

::: exercise exr:wth-cp (Nhiệt dung từ hình dạng phân tử) {level=2 kind=derivation}
(a) Với khí lí tưởng, $c_p - c_V = R/M$ và $\gamma = c_p/c_V$. Chứng tỏ rằng $c_p = \gamma R/((\gamma - 1)M)$, và tìm $c_p$ của không khí khô với $\gamma = 1{,}4$. (b) Tìm gradien đoạn nhiệt khô của một bầu khí quyển toàn argon, với $\gamma = 5/3$ và $M = \qty{0.03995}{kg/mol}$, ở cùng $g$. (c) Argon khác không khí ở hai điểm: nguyên tử của nó nặng hơn phân tử không khí, và chúng không thể quay. Giải thích bằng lời vì sao mỗi điểm làm gradien lớn hơn.
:::

::: exercise exr:wth-mountain (Gió Lào) {level=3 kind=computation}
Đầu mùa hè, một luồng gió tây vượt dãy Trường Sơn từ Lào sang miền Trung Việt Nam. Người ta gọi nó là gió Lào, và nó nóng và khô. @fig:wth-exr-mountain phác đường đi của nó. Không khí bắt đầu ở chân núi, cao $\qty{200}{m}$, ở $\qty{27}{°C}$ với điểm sương $\qty{23}{°C}$. Nó leo lên đỉnh ở $\qty{1700}{m}$ rồi đi xuống bờ biển ở mực nước biển. Trong mây, không khí bốc lên chỉ nguội đi khoảng $\qty{5}{K/km}$, vì hơi nước ngưng tụ nhả ra ẩn nhiệt. Mưa rơi xuống ở sườn núi. (a) Mây hình thành ở độ cao nào, và nhiệt độ ở đó là bao nhiêu? (b) Tìm nhiệt độ ở đỉnh. (c) Không khí đi xuống thì quang mây, nên nó ấm lên theo gradien khô. Tìm nhiệt độ của nó ở bờ biển. (d) Ở đỉnh, điểm sương bằng nhiệt độ. Trên đường đi xuống, điểm sương tăng khoảng $\qty{1.8}{K/km}$. Tìm độ ẩm tương đối ở bờ biển, và so sánh với độ ẩm ở chân núi.
:::

::: figure fig:wth-exr-mountain {fig=b1-11-exr-mountain width=0.85}
Không khí ẩm vượt qua một dãy núi. Nó bắt đầu ở chân núi, cao $\qty{200}{m}$, ở $\qty{27}{°C}$ với điểm sương $\qty{23}{°C}$. Nó bốc lên qua đỉnh ở $\qty{1700}{m}$ rồi đi xuống bờ biển ở mực nước biển. Một đám mây nằm trên sườn đón gió, và mưa rơi từ đám mây đó. Hình vẽ không theo tỉ lệ.
:::

## Mây và sương mù

::: exercise exr:wth-kelvin (Giọt nước không có nhân) {level=1 kind=computation}
Một giọt nước tinh khiết bán kính $r$ chỉ lớn lên trong không khí có áp suất hơi nước vượt mức bão hoà một phần bằng $\qty{1.1}{nm}/r$ (@sec:wth-clouds). (a) Tìm phần đó, theo phần trăm, với $r = \qty{0.05}{µm}$, $\qty{0.5}{µm}$ và $\qty{5}{µm}$. (b) Không khí trong mây vượt mức bão hoà $0{,}5\,\%$. Giọt nước tinh khiết nhỏ nhất có thể lớn lên trong đó là bao nhiêu? (c) Giọt nước bắt đầu trên những hạt muối biển nhỏ hơn nhiều so với đáp án (b) của bạn. Muối có vai trò gì?
:::

::: exercise exr:wth-bottle-hard (Bóp mạnh hơn) {level=2 kind=computation}
Làm lại @ex:wth-bottle với một lần bóp mạnh hơn. Không khí bão hoà ở $\qty{25.0}{°C}$ được giữ ở $\qty{108.0}{kPa}$ rồi xả nhanh về $\qty{101.3}{kPa}$. (a) Tìm nhiệt độ sau khi xả. (b) Tìm áp suất hơi nước và điểm sương sau khi xả. (c) Không khí thấp hơn điểm sương của nó bao nhiêu kelvin? So sánh với lần bóp nhẹ hơn trong ví dụ. (d) Bây giờ chai được mở từ từ, nên không khí giữ ở $\qty{25.0}{°C}$. Sau khi xả, độ ẩm tương đối của nó là bao nhiêu, và mây có hình thành không?
:::

::: exercise exr:wth-fog-night (Một đêm sương mù) {level=2 kind=data}
@fig:wth-exr-fog cho thấy các bản tin của Nội Bài từ 18:00 ngày 1 tháng 2 tới 12:00 ngày 2 tháng 2 năm 2024. Suốt đêm, gió chỉ $\qty{2.1}{m/s}$ hoặc yếu hơn. (a) Lúc 18:00, không khí ở $\qty{21}{°C}$ với điểm sương $\qty{18}{°C}$. Tìm chân mây theo @eq:wth-cloud-base và so sánh với giá trị $\qty{427}{m}$ trong bản tin. (b) Từ 2:00 tới 9:00, sân bay báo có sương mù. Quy tắc cho kết quả gì khi $T = T_\mathrm{d}$, và sân bay đã báo gì? (c) Lúc 12:00, không khí ở $\qty{23}{°C}$ với điểm sương $\qty{20}{°C}$, và chân mây được báo ở $\qty{305}{m}$. Giải thích trong một hai câu sương mù đã tan như thế nào.
:::

::: figure fig:wth-exr-fog {fig=b1-11-exr-fog width=1}
Một đêm sương mù ở Nội Bài, 1 tới 2 tháng 2 năm 2024, giờ địa phương [@smith2011]. (a)~Nhiệt độ $T$ và điểm sương $T_\mathrm{d}$ trong các bản tin hằng giờ. (b)~Độ cao của lớp mây thấp nhất trong bản tin. Dải tô bóng đánh dấu những giờ có sương mù, khi sân bay không nhìn thấy bầu trời và báo độ cao mà nó nhìn lên được.
:::

::: exercise exr:wth-thunder-climb (Mây dông vươn lên nhanh tới đâu) {level=3 kind=estimation}
Không khí trong mây rời chân mây ở $\qty{1}{km}$ với nhiệt độ bằng không khí xung quanh, $\qty{24}{°C}$. Trong mây, nó nguội đi $\qty{4.5}{K/km}$, còn không khí xung quanh nguội đi $\qty{6.0}{K/km}$. (a) Ở $\qty{5}{km}$, không khí trong mây ấm hơn không khí xung quanh bao nhiêu? (b) Lực đẩy lên trên mỗi kilôgam không khí ấm vào khoảng $g\,\Delta T/T$. Tìm lực đó ở $\qty{5}{km}$. (c) Ước lượng công thực hiện trên mỗi kilôgam từ $\qty{1}{km}$ tới $\qty{5}{km}$, và tốc độ mà nó đạt được nếu không mất chút công nào. (d) Gió hướng lên đo được trong các cơn dông thường là 10 tới $\qty{20}{m/s}$. Nêu một yếu tố lấy đi một phần tốc độ.
:::

## Frông và bão

::: exercise exr:wth-surge-depth (Bề dày của đợt không khí lạnh tháng 1) {level=2 kind=data}
Trong đợt không khí lạnh tháng 1 năm 2024 (@fig:wth-week), áp suất ở Nội Bài tăng $\qty{21}{hPa}$ trong ba ngày. Nó đi từ khoảng $\qty{1011}{hPa}$ lúc đáy buổi chiều của thuỷ triều tới $\qty{1032}{hPa}$ gần đỉnh buổi sáng của nó. Khoảng $\qty{4}{hPa}$ của mức tăng là thuỷ triều. Nhiệt độ ban đêm giảm $\qty{9}{K}$, xuống $\qty{11}{°C}$. (a) Dùng mô hình của @ex:wth-front-depth để tìm bề dày của lớp không khí lạnh. (b) So sánh với bề dày của frông ngày 19 tháng 3. (c) Ở đây mô hình một lớp cho bề dày quá lớn. Nêu hai điều mà nó bỏ qua.
:::

::: exercise exr:wth-front-slope (Dưới cái nêm) {level=1 kind=computation}
Một frông lạnh cao lên $\qty{1}{m}$ cho mỗi $\qty{80}{m}$ dọc theo mặt đất. (a) Lớp không khí lạnh dày $\qty{1.5}{km}$ ở cách frông tại mặt đất bao xa về phía sau? (b) Frông di chuyển với tốc độ $\qty{30}{km/h}$. Bao lâu sau khi frông đi qua nhà bạn thì lớp không khí lạnh phía trên bạn dày như vậy? (c) Vì sao mây và mưa của frông lạnh kéo dài ngắn hơn của frông nóng?
:::

::: exercise exr:wth-yagi-where (Bão Yagi ở đâu?) {level=2 kind=data}
Ở Nội Bài ngày 7 và 8 tháng 9 năm 2024, gió thổi từ hướng $300°$ lúc 14:00, từ $350°$ lúc 20:00, từ $50°$ lúc 22:00 và từ $120°$ lúc 6:00 sáng hôm sau (@fig:wth-yagi-turn). (a) Dùng quy tắc Buys Ballot, với gió lệch $30°$ vào phía vùng áp thấp, để tìm hướng của vùng áp thấp ở mỗi thời điểm. (b) Phác đường đi của vùng áp thấp ngang qua sân bay. (c) Nếu tâm bão đi qua phía bắc sân bay, gió sẽ đổi hướng theo chiều nào?
:::

::: exercise exr:wth-typhoon-rain (Nhiệt trong nước mưa) {level=2 kind=computation}
Một cơn bão đổ $\qty{100}{mm}$ mưa trong một ngày xuống một hình tròn bán kính $\qty{100}{km}$. (a) Tìm khối lượng nước mưa. (b) Tìm ẩn nhiệt toả ra khi chừng ấy hơi nước ngưng tụ, với $L = \qty{2.45}{MJ/kg}$. (c) Tìm công suất trung bình theo oát. Cần bao nhiêu nhà máy điện $\qty{1}{GW}$ để có công suất đó?
:::

## Bài thực hành

::: exercise exr:wth-lab-cup (Cái cốc tốt tới đâu?) {level=2 kind=data}
Dùng các số đọc mẫu của @lab:wth-home-station, hoặc số đọc của chính bạn. (a) Với mỗi ngày, tìm số đọc của cốc trừ điểm sương của sân bay. Tìm giá trị trung bình và độ lệch chuẩn. (b) Cốc đọc thấp vì thành cốc ấm hơn nước. Nếu bù giá trị trung bình ở (a) vào mỗi số đọc, chân mây tính từ cốc thay đổi thế nào? (c) Tìm giá trị trung bình của hiệu giữa chân mây đã hiệu chỉnh và chân mây trong bản tin. Cốc hay việc làm tròn trong bản tin của sân bay là nguồn sai số lớn hơn?
:::

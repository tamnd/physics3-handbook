---
title: Bài tập
source: content/B1-physics-of-everyday-things/11-weather-at-home/exercises.md
source_hash: "0eb4461b"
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

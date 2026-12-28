---
title: Ước lượng và so sánh
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/05-enu-estimates.md
source_hash: "88b70d69"
translator: agent
reviewed_by: ""
---

Số liệu của một quốc gia là giá trị trung bình trên hàng triệu người. Một lần dùng năng lượng có thể được ước lượng từ vài con số tròn, rồi đặt ước lượng ấy cạnh giá trị trung bình. Mục này làm bốn ước lượng như thế và so sánh từng ước lượng với số liệu. Cuối mục là dòng năng lượng lớn nhất, ánh nắng chiếu xuống đất nước.

## Bốn ước lượng

Mỗi ước lượng dưới đây dựa trên các giá trị mô hình: những con số tròn, tiêu biểu, không phải số đo. Mục tiêu là đúng cỡ, sai không quá hai lần.

::: example ex:enu-estimates (Một ngày, một lần tắm, một chuyến bay và một mùa hè)
Hãy ước lượng năng lượng của từng việc, với các giá trị mô hình sau.

- Một xe máy chở một học sinh đi $\qty{10}{km}$ mỗi ngày, đến trường và về nhà. Xe tốn $\qty{2.0}{L}$ xăng cho $\qty{100}{km}$, và một lít xăng chứa $\qty{32}{MJ}$.
- Một lần tắm dùng $\qty{40}{L}$ nước, được một bình nóng lạnh có hiệu suất $90\,\%$ đun từ $\qty{25}{°C}$ lên $\qty{40}{°C}$.
- Một máy bay chở khách 200 ghế bay từ Hà Nội vào Thành phố Hồ Chí Minh, $\qty{1160}{km}$ theo đường tròn lớn. Máy bay đốt $\qty{3600}{kg}$ nhiên liệu phản lực, mỗi kilôgam chứa $\qty{43}{MJ}$.
- Một chiếc điều hoà tiêu thụ $\qty{1.0}{kW}$ trong $\qty{8}{h}$ mỗi đêm, suốt 120 đêm mùa hè.

*Ước lượng.* Xe máy đốt một phần năm lít xăng mỗi ngày, gần $\qty{6}{MJ}$, dưới $\qty{2}{kW h}$ một chút. Lần tắm làm $\qty{40}{kg}$ nước nóng thêm $\qty{15}{K}$, gần $\qty{2.5}{MJ}$, dưới $\qty{1}{kW h}$. Một đêm chạy điều hoà là $\qty{8}{kW h}$. Chuyến bay đốt gần $\qty{150}{GJ}$, chia cho 200 người.

*Lời giải.* Xe máy đốt $\qty{0.20}{L}$ mỗi ngày, nên
$$ E = \qty{0.20}{L} \times \qty{32}{MJ/L} = \qty{6.4}{MJ} = \qty{1.78}{kW h} , $$
tức $\qty{0.178}{kW h}$ cho mỗi kilômét. Nước tắm nhận $mc\Delta T = \qty{40}{kg} \times \qty{4.19}{kJ/(kg.K)} \times \qty{15}{K} = \qty{2514}{kJ}$, hay $\qty{0.698}{kW h}$ (T1, @eq:cal-specific). Bình nóng lạnh tiêu thụ $\qty{0.698}{kW h}/0{,}90 = \qty{0.776}{kW h}$. Chuyến bay đốt $3600 \times \qty{43}{MJ} = \qty{154.8}{GJ} = \qty{43000}{kW h}$. Tức là $\qty{215}{kW h}$ cho mỗi hành khách, và $\qty{0.185}{kW h}$ cho mỗi hành khách trên mỗi kilômét. Điều hoà dùng $\qty{8.0}{kW h}$ mỗi đêm và $\qty{960}{kW h}$ trong một mùa hè.

*Kiểm tra.* Tính theo kilômét, chuyến bay tốn năng lượng gấp $0{,}185/0{,}178 = 1{,}04$ lần xe máy, mà nhanh gấp hai mươi lần. Một đêm chạy điều hoà gần bằng lượng điện của một người Việt Nam trung bình trong một ngày, $\qty{3051}{kW h}/365 = \qty{8.36}{kW h}$ năm 2025 [@owid2026energy].
:::

## Ước lượng so với số liệu

Một ước lượng có giá trị hơn khi kiểm tra được. Cân bằng năng lượng ở @sec:enu-flows cho các giá trị trung bình. Năm 2023, Việt Nam có 100,35 triệu dân [@owid2026energy]. Giao thông đường bộ dùng $\qty{153.0}{TW h}$, tức $\qty{4.18}{kW h}$ mỗi người mỗi ngày, và các chuyến bay nội địa dùng $\qty{14.33}{TW h}$, tức $\qty{0.391}{kW h}$ mỗi ngày. Các hộ gia đình dùng $\qty{85.7}{TW h}$ điện, tức $\qty{2.34}{kW h}$ mỗi người mỗi ngày [@unsd2025balances].

::: figure fig:enu-estimates {fig=b2-01-estimates width=0.95}
Các ước lượng ở @ex:enu-estimates, tính thành năng lượng cho mỗi người mỗi ngày, so với giá trị trung bình của Việt Nam năm 2023 theo cân bằng năng lượng [@unsd2025balances]. Chuyến bay là một chuyến khứ hồi mỗi năm, còn điều hoà được một nhà bốn người dùng chung quanh năm. Các ước lượng dựa trên giá trị mô hình.
:::

@fig:enu-estimates đặt mỗi ước lượng cạnh giá trị trung bình của nó. Xe máy đi học bằng $1{,}78/4{,}18 = 0{,}43$ phần giao thông đường bộ của một người. Điều đó hợp lí, vì giá trị trung bình còn gồm cả xe tải, xe buýt và ô tô. Một chuyến bay khứ hồi mỗi năm là $2 \times 215/365 = \qty{1.18}{kW h}$ mỗi ngày, gấp ba giá trị trung bình của các chuyến bay nội địa. Phần đông người Việt Nam không bay mỗi năm, nên giá trị trung bình thấp hơn. Tắm mỗi ngày, $\qty{0.776}{kW h}$, bằng một phần ba lượng điện của một người ở nhà. Chiếc điều hoà dùng chung cho bốn người là $960/(4 \times 365) = \qty{0.658}{kW h}$ mỗi ngày, hơn một phần tư một chút.

Một ước lượng là đủ tốt khi sai hai lần cũng không làm thay đổi quyết định mà nó phục vụ. Các ước lượng của ta đủ để quyết định nên xem xét chiếc điều hoà hay bộ sạc điện thoại trước. Chúng không đủ để nói xe máy hay máy bay tốn ít năng lượng hơn cho một kilômét, vì hai con số chỉ chênh nhau 4 phần trăm. Để chọn cỡ dây điện cho một ngôi nhà, chúng cũng quá thô, và phải đọc công suất của từng thiết bị trên nhãn của nó. Hãy tin ước lượng mà bạn kiểm tra được đầu vào, và đối chiếu nó với giá trị trung bình bất cứ khi nào có.

## Ánh nắng chiếu xuống Việt Nam

Mỗi mét vuông đất Việt Nam nhận từ khoảng $\qty{1330}{kW h}$ ánh nắng mỗi năm ở Hà Nội tới $\qty{1850}{kW h}$ ở Buôn Ma Thuột, trên Tây Nguyên, trên một mặt nằm ngang [@gsa2026]. Hãy lấy $\qty{1600}{kW h/m^2}$ mỗi năm làm giá trị mô hình cho cả nước. Diện tích cả nước là $\qty{331338.3}{km^2}$, hay $\qty{3.31338e11}{m^2}$ [@nso2025yearbook]. Ánh nắng chiếu xuống diện tích đó trong một năm là
$$ E_\text{sun} = \qty{1600}{kW h/m^2} \times \qty{3.31338e11}{m^2} = \qty{5.30e5}{TW h} . $$
Con số này bằng $5{,}30 \times 10^{5}/1305{,}3 = 406$ lần năng lượng sơ cấp của cả nước năm 2025, khoảng 400 lần.

::: figure fig:enu-sunlight {fig=b2-01-sunlight width=0.7}
Hai hình vuông vẽ đúng tỉ lệ. Hình lớn có diện tích bằng Việt Nam, $\qty{331338}{km^2}$. Hình nhỏ, $\qty{816}{km^2}$, nhận lượng ánh nắng trong một năm bằng năng lượng sơ cấp của Việt Nam năm 2025, với giá trị mô hình $\qty{1600}{kW h/m^2}$ mỗi năm [@gsa2026; @nso2025yearbook]. Cạnh của chúng chênh nhau 20 lần.
:::

@fig:enu-sunlight vẽ diện tích nhận được năng lượng sơ cấp của năm 2025, $331\,338/406 = \qty{816}{km^2}$, một hình vuông cạnh $\qty{28.6}{km}$. Tấm pin biến $20\,\%$ ánh nắng thành điện sẽ cần diện tích gấp năm lần, bằng $1{,}2\,\%$ diện tích cả nước. Chương 6 cho thấy điều gì giới hạn con số $20\,\%$ đó, và Chương 13 đưa ánh nắng vào một kế hoạch cho cả nước.

::: check chk:enu-estimates
1. Một ô tô tốn $\qty{7.0}{L}$ xăng cho $\qty{100}{km}$ và chở một người. Hãy tìm năng lượng cho mỗi kilômét, và so sánh với xe máy ở @ex:enu-estimates.
2. Giải thích vì sao ước lượng một chuyến bay khứ hồi mỗi năm cho mỗi người lớn hơn giá trị trung bình của các chuyến bay nội địa của Việt Nam.
3. Ánh nắng chiếu xuống Việt Nam trong một năm lớn khoảng 400 lần năng lượng sơ cấp của cả nước. Giải thích vì sao đất nước vẫn đốt than.
:::

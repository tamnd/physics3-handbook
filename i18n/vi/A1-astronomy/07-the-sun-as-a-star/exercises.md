---
title: Bài tập
source: content/A1-astronomy/07-the-sun-as-a-star/exercises.md
source_hash: "901edd0b"
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Với Mặt Trời, lấy $\qty{1}{au} = \const{au}$, $F_\oplus = \qty{1361}{W/m^2}$, $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.988e30}{kg}$, $GM_\odot = \qty{1.3271e20}{m^3/s^2}$ và $T_\mathrm{eff} = \qty{5772}{K}$, và lấy $\qty{1}{yr} = \qty{3.156e7}{s}$, trừ khi bài tập cho giá trị khác.

## Hằng số mặt trời

::: exercise exr:str-langley (Ngoại suy về khối khí quyển bằng không) {level=2 kind=data}
Vào một buổi sáng quang đãng trên một ngọn núi cao, một bức xạ kế hướng về Mặt Trời đo được các thông lượng của @fig:str-exr-langley ở bốn khối khí quyển $X$: $\qty{1067}{W/m^2}$ ở $X = 1.20$, $\qty{1008}{W/m^2}$ ở 1,50, $\qty{916}{W/m^2}$ ở 2,00 và $\qty{758}{W/m^2}$ ở 3,00. Không khí làm chùm sáng yếu đi theo cùng một thừa số cho mỗi khối khí quyển, nên $F = F_0 e^{-\tau X}$. (a) Vẽ $\ln F$ theo $X$, hoặc dùng hình, và tìm $\tau$ và $F_0$. (b) Khi Mặt Trời ở thiên đỉnh, phần ánh sáng phía trên không khí đến được mặt đất là bao nhiêu? (c) $F_0$ tìm được nhỏ hơn $\qty{1361}{W/m^2}$. Nêu hai lí do từ @sec:str-solar-constant.
:::

::: figure fig:str-exr-langley {fig=a1-07-exr-langley width=0.8}
Thông lượng ánh sáng Mặt Trời trên một ngọn núi ở bốn khối khí quyển, trên thang lôgarit của thông lượng (@exr:str-langley). Đường nét đứt cần được kéo dài về khối khí quyển bằng không.
:::

::: exercise exr:str-pouillet (Trực xạ kế của Pouillet) {level=2 kind=computation}
Một trực xạ kế kiểu Pouillet có một mặt bôi đen diện tích $\qty{78.5}{cm^2}$ quay thẳng góc về phía Mặt Trời. Nước và hộp cùng có nhiệt dung $\qty{500}{J/K}$. Vào buổi trưa, nước ấm lên $\qty{4.2}{K}$ trong $\qty{5.0}{min}$. (a) Tìm thông lượng ánh sáng Mặt Trời ở mặt đất. (b) Hộp cũng mất nhiệt ra không khí xung quanh trong khi nó ấm lên. Điều này làm thông lượng đo được quá cao hay quá thấp? (c) Giá trị $\qty{1230}{W/m^2}$ phía trên không khí của Pouillet thấp hơn giá trị ngày nay bao nhiêu phần trăm?
:::

::: exercise exr:str-aperture (Một lỗ chính xác đến phần nhỏ của micrômét) {level=2 kind=computation}
Một bức xạ kế có một lỗ chính xác hình tròn diện tích $\qty{0.500}{cm^2}$. (a) Tìm đường kính của nó, và công suất của ánh sáng Mặt Trời đi qua nó ở thông lượng $F_\oplus$. (b) Chỉ riêng từ diện tích, thông lượng phải được biết đến 30 phần triệu. Đường kính phải được biết đến tỉ lệ nào, và đến bao nhiêu micrômét? (c) Công suất điện được đo đến $\qty{1}{\micro W}$. Đó là bao nhiêu phần của công suất ở (a)?
:::

::: exercise exr:str-year (Ánh sáng Mặt Trời trong một năm) {level=2 kind=data}
@fig:str-exr-year cho thấy thông lượng ánh sáng Mặt Trời phía trên không khí ở khoảng cách của Trái Đất trong một năm. (a) Đọc thông lượng lớn nhất và nhỏ nhất cùng ngày của chúng. (b) Thông lượng giảm theo $1/r^2$, và khoảng cách chạy từ $a(1 - e)$ đến $a(1 + e)$. Từ các số đọc của bạn, tìm tâm sai $e$ của quỹ đạo Trái Đất. (c) Giá trị trung bình của $1/r^2$ trên một quỹ đạo là $1/(a^2\sqrt{1 - e^2})$. Thông lượng trung bình trong năm khác thông lượng ở $\qty{1}{au}$ bao nhiêu oát trên mét vuông? So sánh nó với độ bất định của TIM.
:::

::: figure fig:str-exr-year {fig=a1-07-exr-year width=0.8}
Thông lượng ánh sáng Mặt Trời phía trên không khí ở khoảng cách của Trái Đất trong suốt năm, với một Mặt Trời không đổi, theo ngày trong năm (@exr:str-year). Đường nét đứt đánh dấu $\qty{1361}{W/m^2}$.
:::

::: exercise exr:str-earth-share (Một giờ ánh sáng Mặt Trời) {level=2 kind=estimation}
Trái Đất nhận $\qty{1.74e17}{W}$ ánh sáng Mặt Trời (@ex:str-luminosity). Giả sử con người dùng khoảng $\qty{6e20}{J}$ năng lượng mỗi năm, từ mọi nguồn. (a) Ánh sáng Mặt Trời phải chiếu xuống Trái Đất trong bao lâu để mang đến lượng năng lượng đó? (b) Nêu hai lí do vì sao lượng đến được mặt đất và dùng được lại ít hơn thế rất nhiều.
:::

## Kích thước, khối lượng và nhiệt độ

::: exercise exr:str-angle-year (Góc của Mặt Trời trong một năm) {level=2 kind=computation}
Đường kính góc của Mặt Trời là $\qty{32.52}{′}$ ở điểm cận nhật, ở khoảng cách 0,9833 au, và $\qty{31.45}{′}$ ở điểm viễn nhật, ở 1,0167 au. (a) Tìm bán kính Mặt Trời từ mỗi cặp giá trị. Chúng có khớp nhau không? (b) Tìm tâm sai của quỹ đạo Trái Đất chỉ từ hai góc, không dùng các khoảng cách.
:::

::: exercise exr:str-surface-gravity (Trọng lực ở bề mặt) {level=1 kind=computation}
(a) Tìm gia tốc trọng trường ở bề mặt Mặt Trời, và so sánh nó với $\qty{9.81}{m/s^2}$. (b) Tìm tốc độ thoát từ bề mặt, $\sqrt{2GM_\odot/R_\odot}$. (c) Một người $\qty{70}{kg}$ sẽ có trọng lượng bao nhiêu ở đó, tính bằng niutơn?
:::

::: exercise exr:str-hot-star (Một ngôi sao nóng hơn) {level=2 kind=computation}
Một ngôi sao phát ra độ trưng gấp 25 lần Mặt Trời từ bán kính gấp 1,7 lần bán kính Mặt Trời. (a) Tìm nhiệt độ hiệu dụng của nó, chỉ dùng $T_\mathrm{eff}$ của Mặt Trời và các tỉ số. (b) Đường cong của một vật đen ở nhiệt độ này đạt đỉnh ở bước sóng nào? Đó là phần nào của phổ?
:::

::: exercise exr:str-black-earth (Nhiệt độ của một Trái Đất đen) {level=2 kind=derivation}
Một quả cầu đen ở khoảng cách $d$ từ Mặt Trời nhận ánh sáng Mặt Trời chiếu lên đĩa của nó và phát ra $\sigma T^4$ từ toàn bộ bề mặt của nó. (a) Chứng tỏ rằng $T = (F/4\sigma)^{1/4}$, với $F$ là thông lượng tại quả cầu, và tìm $T$ ở $\qty{1}{au}$. (b) Chứng tỏ rằng cũng có $T = T_\mathrm{eff} \sqrt{R_\odot/(2d)}$, và kiểm tra nó với các số liệu của Mặt Trời. (c) Trái Đất phản xạ 30 phần trăm ánh sáng Mặt Trời. Khi đó tìm nhiệt độ của nó. Nhiệt độ trung bình ở mặt đất vào khoảng $\qty{15}{°C}$. Điều gì có thể bù cho chênh lệch này?
:::

## Điều gì có thể nuôi Mặt Trời?

::: exercise exr:str-isochron-fit (Đường thẳng của Patterson) {level=2 kind=data}
Năm thiên thạch của Patterson có các tỉ số chì sau [@patterson1956]:

| Thiên thạch | ${}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ | ${}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ |
| --- | --- | --- |
| Nuevo Laredo | 50,28 | 34,86 |
| Forest City | 19,27 | 15,95 |
| Modoc | 19,48 | 15,76 |
| Henbury | 9,55 | 10,38 |
| Canyon Diablo | 9,46 | 10,34 |

(a) Khớp một đường thẳng với năm điểm bằng phương pháp bình phương tối thiểu, và tìm hệ số góc của nó. (b) Với $\lambda_8 = \qty{1.55125e-10}{yr^{-1}}$, $\lambda_5 = \qty{9.8485e-10}{yr^{-1}}$ và $k = 137.88$, tính vế phải của @eq:str-isochron cho $t = 4.4$, 4,5 và 4,6 tỉ năm, và tìm tuổi ứng với hệ số góc của bạn. (c) Một sai số 1 phần trăm ở hệ số góc làm tuổi thay đổi bao nhiêu triệu năm?
:::

::: exercise exr:str-meteors (Một Mặt Trời được nuôi bằng sao băng) {level=2 kind=estimation}
Trước thuyết co lại của Helmholtz, có người đề xuất rằng các sao băng rơi vào Mặt Trời nuôi nó. (a) Một kilôgam vật chất rơi từ rất xa xuống bề mặt Mặt Trời. Nó cho bao nhiêu năng lượng, nếu toàn bộ động năng của nó trở thành nhiệt? So sánh với than. (b) Mỗi giây, và mỗi năm, phải có bao nhiêu khối lượng rơi xuống để giữ cho Mặt Trời sáng với độ trưng $L_\odot$? So sánh khối lượng mỗi năm với khối lượng của Mặt Trăng, $\qty{7.35e22}{kg}$. (c) Trong 4,57 tỉ năm sẽ có bao nhiêu khối lượng rơi xuống, tính theo khối lượng Mặt Trời?
:::

::: exercise exr:str-kh-stars (Thời gian Kelvin-Helmholtz của các ngôi sao khác) {level=2 kind=computation}
Dùng @eq:str-kh và các tỉ số so với Mặt Trời, với $t_\mathrm{KH} = \qty{3.14e7}{yr}$ cho Mặt Trời. (a) Một ngôi sao nặng có khối lượng gấp 10 lần Mặt Trời, bán kính gấp 5 lần và độ trưng gấp 5000 lần. Tìm $t_\mathrm{KH}$ của nó. (b) Một ngôi sao nhỏ có khối lượng bằng 0,2 lần Mặt Trời, bán kính bằng 0,2 lần và độ trưng bằng 0,005 lần. Tìm $t_\mathrm{KH}$ của nó. (c) Hấp dẫn có thể nuôi ngôi sao nào lâu hơn? Những ngôi sao nào cần một nhiên liệu bền lâu nhất?
:::

::: exercise exr:str-condensed (Một quả cầu đặc hơn ở tâm) {level=3 kind=derivation}
Một quả cầu khối lượng $M$, bán kính $R$ có khối lượng riêng $\rho(r) = \rho_\mathrm{c}(1 - r/R)$, lớn nhất ở tâm và bằng không ở mép. (a) Tìm khối lượng $m(r)$ của nó bên trong bán kính $r$, và chứng tỏ rằng $M = \pi \rho_\mathrm{c} R^3/3$. (b) Dựng quả cầu từng lớp vỏ một như ở @der:str-contraction, và chứng tỏ rằng $U = -\frac{26}{35} G M^2/R$. (c) So sánh thừa số này với $\frac{3}{5}$ của một quả cầu đồng chất. Mặt Trời có thể sáng với độ trưng $L_\odot$ trong bao lâu bằng cách co lại thành hình dạng này, nếu một nửa của $|U|$ được bức xạ đi?
:::

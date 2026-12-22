---
title: Bài tập
source: content/A1-astronomy/07-the-sun-as-a-star/exercises.md
source_hash: 2abaf1aa
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa bằng số chữ số có nghĩa của dữ liệu. Nếu bài không cho giá trị khác, lấy $\qty{1}{au} = \const{au}$, và với Mặt Trời lấy $F_\oplus = \qty{1361}{W/m^2}$, $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.988e30}{kg}$, $GM_\odot = \qty{1.3271e20}{m^3/s^2}$ và $T_\mathrm{eff} = \qty{5772}{K}$, cùng $\qty{1}{yr} = \qty{3.156e7}{s}$.

## Hằng số mặt trời

::: exercise exr:str-langley (Ngoại suy về khối khí quyển bằng không) {level=2 kind=data}
Một buổi sáng trời quang trên núi cao, bức xạ kế hướng về Mặt Trời đo được các thông lượng trong @fig:str-exr-langley ở bốn khối khí quyển $X$. Máy cho $\qty{1067}{W/m^2}$ ở $X = 1.20$, $\qty{1008}{W/m^2}$ ở 1,50, $\qty{916}{W/m^2}$ ở 2,00 và $\qty{758}{W/m^2}$ ở 3,00. Mỗi khối khí quyển làm chùm sáng yếu đi theo cùng một thừa số, nên $F = F_0 e^{-\tau X}$. (a) Vẽ $\ln F$ theo $X$, hoặc dùng hình, rồi tìm $\tau$ và $F_0$. (b) Khi Mặt Trời ở thiên đỉnh, bao nhiêu phần ánh sáng phía trên không khí xuống được tới mặt đất? (c) $F_0$ tính ra nhỏ hơn $\qty{1361}{W/m^2}$. Dựa vào @sec:str-solar-constant, nêu hai lí do.
:::

::: figure fig:str-exr-langley {fig=a1-07-exr-langley width=0.8}
Thông lượng ánh sáng Mặt Trời đo trên núi ở bốn khối khí quyển, trục thông lượng chia theo thang lôgarit (@exr:str-langley). Hãy kéo dài đường nét đứt về khối khí quyển bằng không.
:::

::: exercise exr:str-pouillet (Trực xạ kế của Pouillet) {level=2 kind=computation}
Trực xạ kế kiểu Pouillet có mặt bôi đen diện tích $\qty{78.5}{cm^2}$, đặt vuông góc với tia nắng. Nước và hộp có tổng nhiệt dung $\qty{500}{J/K}$. Buổi trưa, nước ấm lên $\qty{4.2}{K}$ trong $\qty{5.0}{min}$. (a) Tìm thông lượng ánh sáng Mặt Trời ở mặt đất. (b) Trong lúc ấm lên, hộp còn mất nhiệt ra không khí xung quanh. Vì thế thông lượng đo được bị cao hơn hay thấp hơn thực tế? (c) Giá trị phía trên không khí $\qty{1230}{W/m^2}$ của Pouillet thấp hơn giá trị ngày nay bao nhiêu phần trăm?
:::

::: exercise exr:str-aperture (Lỗ chính xác đến phần nhỏ của micrômét) {level=2 kind=computation}
Bức xạ kế có lỗ chính xác hình tròn, diện tích $\qty{0.500}{cm^2}$. (a) Tìm đường kính lỗ, và công suất ánh sáng Mặt Trời lọt qua lỗ khi thông lượng là $F_\oplus$. (b) Riêng phần sai số do diện tích không được làm thông lượng lệch quá 30 phần triệu. Vậy phải biết đường kính chính xác đến bao nhiêu phần, tức bao nhiêu micrômét? (c) Công suất điện đo được chính xác đến $\qty{1}{\micro W}$. Con số đó bằng bao nhiêu phần công suất ở câu (a)?
:::

::: exercise exr:str-year (Ánh sáng Mặt Trời trong một năm) {level=2 kind=data}
@fig:str-exr-year vẽ thông lượng ánh sáng Mặt Trời phía trên không khí, ở khoảng cách Trái Đất, trong suốt một năm. (a) Đọc thông lượng lớn nhất, nhỏ nhất và ngày ứng với mỗi giá trị. (b) Thông lượng giảm theo $1/r^2$, còn khoảng cách biến thiên từ $a(1 - e)$ đến $a(1 + e)$. Từ số đọc, tìm tâm sai $e$ của quỹ đạo Trái Đất. (c) Trung bình của $1/r^2$ trên một vòng quỹ đạo là $1/(a^2\sqrt{1 - e^2})$. Thông lượng trung bình năm chênh với thông lượng ở $\qty{1}{au}$ bao nhiêu oát trên mét vuông? So với độ bất định của TIM thì sao?
:::

::: figure fig:str-exr-year {fig=a1-07-exr-year width=0.8}
Thông lượng ánh sáng Mặt Trời phía trên không khí ở khoảng cách Trái Đất theo ngày trong năm, giả sử Mặt Trời không đổi (@exr:str-year). Đường nét đứt ứng với $\qty{1361}{W/m^2}$.
:::

::: exercise exr:str-earth-share (Một giờ ánh sáng Mặt Trời) {level=2 kind=estimation}
Trái Đất nhận $\qty{1.74e17}{W}$ ánh sáng Mặt Trời (@ex:str-luminosity). Giả sử mỗi năm loài người dùng khoảng $\qty{6e20}{J}$ năng lượng từ mọi nguồn. (a) Ánh sáng Mặt Trời phải chiếu xuống Trái Đất bao lâu mới mang tới chừng ấy năng lượng? (b) Nêu hai lí do khiến phần xuống tới mặt đất và dùng được ít hơn thế rất nhiều.
:::

## Kích thước, khối lượng và nhiệt độ

::: exercise exr:str-angle-year (Góc nhìn Mặt Trời trong năm) {level=2 kind=computation}
Ở điểm cận nhật, cách 0,9833 au, đường kính góc của Mặt Trời là $\qty{32.52}{′}$, còn ở điểm viễn nhật, cách 1,0167 au, là $\qty{31.45}{′}$. (a) Tính bán kính Mặt Trời từ mỗi cặp giá trị. Hai kết quả có khớp nhau không? (b) Chỉ dùng hai góc, không dùng khoảng cách, tìm tâm sai quỹ đạo Trái Đất.
:::

::: exercise exr:str-surface-gravity (Trọng lực ở bề mặt) {level=1 kind=computation}
(a) Tìm gia tốc trọng trường ở bề mặt Mặt Trời rồi so với $\qty{9.81}{m/s^2}$. (b) Tìm tốc độ thoát từ bề mặt, $\sqrt{2GM_\odot/R_\odot}$. (c) Ở đó, người nặng $\qty{70}{kg}$ có trọng lượng bao nhiêu niutơn?
:::

::: exercise exr:str-hot-star (Ngôi sao nóng hơn) {level=2 kind=computation}
Một ngôi sao có bán kính gấp 1,7 lần Mặt Trời và độ trưng gấp 25 lần. (a) Chỉ dùng $T_\mathrm{eff}$ của Mặt Trời và các tỉ số, tìm nhiệt độ hiệu dụng của sao. (b) Đường cong vật đen ở nhiệt độ này đạt đỉnh ở bước sóng nào, thuộc vùng nào của phổ?
:::

::: exercise exr:str-black-earth (Nhiệt độ của Trái Đất đen) {level=2 kind=derivation}
Quả cầu đen cách Mặt Trời $d$ hấp thụ ánh sáng chiếu lên đĩa của nó và phát ra $\sigma T^4$ trên toàn bộ bề mặt. (a) Chứng tỏ $T = (F/4\sigma)^{1/4}$, với $F$ là thông lượng tại quả cầu, rồi tính $T$ ở $\qty{1}{au}$. (b) Chứng tỏ cũng có $T = T_\mathrm{eff} \sqrt{R_\odot/(2d)}$, và kiểm lại bằng số liệu Mặt Trời. (c) Trái Đất phản xạ 30 phần trăm ánh sáng Mặt Trời. Khi đó nhiệt độ là bao nhiêu? Nhiệt độ trung bình ở mặt đất vào khoảng $\qty{15}{°C}$, vậy điều gì có thể bù phần chênh lệch?
:::

## Điều gì có thể nuôi Mặt Trời?

::: exercise exr:str-isochron-fit (Đường thẳng của Patterson) {level=2 kind=data}
Năm thiên thạch của Patterson có các tỉ số chì như sau [@patterson1956]:

| Thiên thạch | ${}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ | ${}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ |
| --- | --- | --- |
| Nuevo Laredo | 50,28 | 34,86 |
| Forest City | 19,27 | 15,95 |
| Modoc | 19,48 | 15,76 |
| Henbury | 9,55 | 10,38 |
| Canyon Diablo | 9,46 | 10,34 |

(a) Dùng phương pháp bình phương tối thiểu, khớp năm điểm bằng một đường thẳng và tìm hệ số góc. (b) Với $\lambda_8 = \qty{1.55125e-10}{yr^{-1}}$, $\lambda_5 = \qty{9.8485e-10}{yr^{-1}}$ và $k = 137.88$, tính vế phải của @eq:str-isochron khi $t = 4.4$, 4,5 và 4,6 tỉ năm, rồi tìm tuổi cho đúng hệ số góc vừa tìm. (c) Hệ số góc sai 1 phần trăm thì tuổi lệch bao nhiêu triệu năm?
:::

::: exercise exr:str-meteors (Mặt Trời nuôi bằng sao băng) {level=2 kind=estimation}
Trước khi Helmholtz đưa ra thuyết co lại, có người cho rằng Mặt Trời được nuôi bằng sao băng rơi vào nó. (a) Một kilôgam vật chất rơi từ rất xa xuống bề mặt Mặt Trời. Nếu toàn bộ động năng biến thành nhiệt, nó cho bao nhiêu năng lượng? So với than thì sao? (b) Mỗi giây và mỗi năm phải có bao nhiêu khối lượng rơi xuống thì Mặt Trời mới giữ được độ trưng $L_\odot$? So khối lượng rơi mỗi năm với khối lượng Mặt Trăng, $\qty{7.35e22}{kg}$. (c) Sau 4,57 tỉ năm, tổng khối lượng rơi xuống bằng bao nhiêu lần khối lượng Mặt Trời?
:::

::: exercise exr:str-kh-stars (Thời gian Kelvin-Helmholtz của các sao khác) {level=2 kind=computation}
Dùng @eq:str-kh và các tỉ số so với Mặt Trời, lấy $t_\mathrm{KH} = \qty{3.14e7}{yr}$ cho Mặt Trời. (a) Một sao nặng có khối lượng gấp 10 lần Mặt Trời, bán kính gấp 5 lần và độ trưng gấp 5000 lần. Tìm $t_\mathrm{KH}$ của sao. (b) Một sao nhỏ có khối lượng bằng 0,2 lần Mặt Trời, bán kính 0,2 lần và độ trưng 0,005 lần. Tìm $t_\mathrm{KH}$ của sao. (c) Hấp dẫn nuôi được sao nào lâu hơn? Những sao nào cần nhiên liệu bền nhất?
:::

::: exercise exr:str-condensed (Quả cầu đặc hơn ở tâm) {level=3 kind=derivation}
Quả cầu khối lượng $M$, bán kính $R$ có khối lượng riêng $\rho(r) = \rho_\mathrm{c}(1 - r/R)$, lớn nhất ở tâm và bằng không ở mép. (a) Tìm khối lượng $m(r)$ nằm trong bán kính $r$, và chứng tỏ $M = \pi \rho_\mathrm{c} R^3/3$. (b) Dựng quả cầu từng lớp vỏ một như trong @der:str-contraction, và chứng tỏ $U = -\frac{26}{35} G M^2/R$. (c) So thừa số này với $\frac{3}{5}$ của quả cầu đồng chất. Nếu Mặt Trời co lại thành hình dạng này và bức xạ đi một nửa $|U|$, nó sáng được bao lâu với độ trưng $L_\odot$?
:::

## Nhiệt hạch trong lõi

::: exercise exr:str-barrier-heat (Vượt bức tường nhờ nhiệt) {level=1 kind=computation}
Muốn kết hợp, hai proton phải đến gần nhau trong khoảng $\qty{2}{fm}$, nơi thế năng đẩy giữa chúng là $\qty{1.15e-13}{J}$ (@eq:str-coulomb-barrier). (a) Ở nhiệt độ nào thì $k_\mathrm{B} T$ bằng năng lượng này? (b) Nhiệt độ đó nóng gấp bao nhiêu lần tâm Mặt Trời, $\qty{1.56e7}{K}$? (c) Điều gì giúp Mặt Trời tổng hợp được hiđrô ở nhiệt độ thật của nó?
:::

::: exercise exr:str-pp-energy (Năng lượng của một kilôgam hiđrô) {level=2 kind=computation}
Nguyên tử hiđrô-1 có khối lượng $\qty{1.00782503}{u}$, nguyên tử heli-4 có khối lượng $\qty{4.00260325}{u}$, và $\qty{1}{u}$ ứng với $\qty{931.494}{MeV}$. (a) Tìm năng lượng tỏa ra khi bốn nguyên tử hiđrô trở thành một nguyên tử heli, tính bằng MeV. (b) Năng lượng này bằng bao nhiêu phần khối lượng? (c) Tìm năng lượng do $\qty{1}{kg}$ hiđrô tỏa ra, tính bằng jun, rồi so với $\qty{3e7}{J/kg}$ của than.
:::

::: exercise exr:str-ms-lifetimes (Thời gian sống trên dãy chính) {level=2 kind=estimation}
Với các sao trên dãy chính, độ trưng tăng gần đúng theo $L \propto M^{3.5}$. Mỗi sao đốt cùng một phần khối lượng như Mặt Trời, vốn sống được $\qty{1.05e10}{yr}$ (@ex:str-lifetime). (a) Chứng tỏ thời gian sống tỉ lệ với $M^{-2.5}$. (b) Tìm thời gian sống của các sao nặng 0,5, 2 và 10 lần Mặt Trời. (c) Sao nào trong số đó có thể đã hình thành cùng những thiên hà đầu tiên, cách đây hơn 13 tỉ năm, mà đến nay vẫn còn đốt hiđrô trong lõi?
:::

## Bên trong Mặt Trời

::: exercise exr:str-model-balance (Mô hình ở trạng thái cân bằng) {level=2 kind=data}
Ba hàng trong bảng của mô hình B16-GS98 [@vinyoles2017] cho áp suất $\qty{4.434e13}{Pa}$ ở $r = 0.540\,R_\odot$ và $\qty{3.926e13}{Pa}$ ở $0.550\,R_\odot$. Ở giữa hai điểm ấy, tại $0.545\,R_\odot$, khối lượng bên trong là $0.9175\,M_\odot$ và khối lượng riêng là $\qty{862}{kg/m^3}$. Mô hình lấy $R_\odot = \qty{6.9598e8}{m}$ và $M_\odot = \qty{1.989e30}{kg}$. (a) Từ hai giá trị áp suất, tìm $\mathrm{d}P/\mathrm{d}r$. (b) Tìm $G m \rho / r^2$ tại $0.545\,R_\odot$. (c) Mô hình có tuân theo @eq:str-hydrostatic không? Sát đến mức nào?
:::

::: exercise exr:str-photon-walk (Bước dài và bước ngắn) {level=2 kind=computation}
(a) Nếu mỗi bước dài $\qty{1}{cm}$, photon cần bao nhiêu bước để đi ra khỏi Mặt Trời, và mất bao lâu? (b) Làm lại với bước dài $\qty{0.1}{mm}$. (c) Các mô hình cho khoảng 170 000 năm. Thời gian ấy ứng với độ dài bước trung bình bằng bao nhiêu?
:::

::: exercise exr:str-homestake (Nguyên tử agon ở Homestake) {level=3 kind=estimation}
Bể ở Homestake chứa $\qty{615}{t}$ tetracloetylen, $\mathrm{C_2Cl_4}$, có khối lượng mol $\qty{165.8}{g/mol}$. Trong các nguyên tử clo, 24,2 phần trăm là clo-37. Tốc độ đo được là 2,56 SNU, trong đó một đơn vị neutrino Mặt Trời là $10^{-36}$ lần bắt trên mỗi nguyên tử bia trong mỗi giây [@cleveland1998]. (a) Trong bể có bao nhiêu nguyên tử clo-37? (b) Mỗi ngày neutrino tạo ra bao nhiêu nguyên tử agon-37? (c) Agon-37 phân rã với chu kì bán rã 35 ngày. Vì sao Davis không chờ một năm rồi mới đếm?
:::

::: exercise exr:str-sno (SNO đếm được gì) {level=1 kind=computation}
Bằng phản ứng chỉ thấy neutrino electron, SNO đo được thông lượng neutrino bo-8 là $\qty{1.76e6}{cm^-2 s^-1}$, còn bằng phản ứng thấy mọi loại, SNO đo được $\qty{5.09e6}{cm^-2 s^-1}$ [@ahmad2002]. (a) Bao nhiêu phần neutrino đến Trái Đất dưới dạng neutrino electron? (b) Thông lượng đến dưới dạng hai loại kia là bao nhiêu? (c) Mô hình dự đoán $\qty{5.46e6}{cm^-2 s^-1}$ với sai số 12 phần trăm. Mặt Trời có tạo ra đúng số neutrino mà mô hình nói không?
:::

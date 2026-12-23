---
title: Lời giải
source: content/A1-astronomy/04-light-and-telescopes/solutions.md
source_hash: "86f6da72"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tel-ready
1. $4\pi \times (\qty{2.0}{m})^2 = \qty{50}{m^2}$. Diện tích tỉ lệ với $r^2$, nên nó tăng 4 lần khi bán kính tăng gấp đôi.
2. $\log_{10} 1000 = 3$, $\log_{10} 0{,}01 = -2$ và $\log_{10} 2 = 0{,}301$.
3. $\log_{10}(ab) = \log_{10} a + \log_{10} b$, $\log_{10}(a/b) = \log_{10} a - \log_{10} b$ và $\log_{10}(a^n) = n \log_{10} a$. Nếu $\log_{10} x = 0{,}4$ thì $x = 10^{0{,}4} = 2{,}51$.
4. $\lambda = c/\nu = \const[3]{c} / \qty{5.0e14}{Hz} = \qty{6.0e-7}{m} = \qty{600}{nm}$, ánh sáng màu cam.
5. $I = \qty{1.0}{W} / (4\pi \times (\qty{2.0}{m})^2) = \qty{0.020}{W/m^2}$.
6. $(1{,}017/0{,}983)^2 = 1{,}07$, tức nhiều hơn 7 phần trăm.
:::

::: answer chk:tel-flux-and-luminosity
1. Thông lượng tỉ lệ với $1/r^2$, nên $r = \sqrt{1361/100} \times \qty{1}{au} = \qty{3.69}{au}$.
2. $\qty{1361}{W/m^2} / (10^6)^2 = \qty{1.36e-9}{W/m^2}$.
3. Khoảng cách gấp đôi cho một phần tư thông lượng: $\qty{10}{lx}$.
4. Bóng đèn dài so với khoảng cách, nên nó không phải là một nguồn điểm. Ở gần bóng đèn, ánh sáng trải ra trên một mặt trụ diện tích $2\pi r \ell$ quanh bóng đèn có chiều dài $\ell$, và thông lượng giảm theo $1/r$. Ở xa bóng đèn, gấp nhiều lần chiều dài của nó, định luật nghịch đảo bình phương lại đúng.
:::

::: answer chk:tel-magnitudes
1. $10^{0{,}4 \times 7{,}5} = 10^3 = 1000$.
2. $-2{,}5 \log_{10} 50 = -4{,}25$: sao sáng hơn có cấp sao nhỏ hơn 4,25.
3. $B - V = 6{,}2 - 5{,}0 = 1{,}2$, lớn hơn của Vega, nên ngôi sao đỏ hơn.
4. Điểm không được đặt gần Vega, một trong những sao sáng nhất. Một sao sáng hơn điểm không có cấp sao âm, và Mặt Trời và Sirius sáng hơn Vega.
:::

::: answer chk:tel-light-gathering
1. Gấp $(70/7)^2 = 100$ lần ánh sáng, và theo @eq:tel-gain là độ lợi $5 \log_{10} 10 = 5$ cấp sao.
2. Cả hai cho thấy những ngôi sao mờ như nhau, vì chúng có cùng khẩu độ nên thu cùng một lượng ánh sáng từ một ngôi sao. Kính dài hơn có tiêu cự dài hơn, và theo @eq:tel-image-scale nó cho ảnh Mặt Trăng lớn hơn.
3. Quy tắc này đúng cho một nguồn điểm, mà toàn bộ ánh sáng rơi vào một ảnh nhỏ. Một tinh vân cho một ảnh lớn dần theo tiêu cự và độ phóng đại. Ánh sáng của nó trải trên ảnh ấy, nên độ sáng trên một đơn vị diện tích không chỉ phụ thuộc vào khẩu độ.
:::

::: answer chk:tel-resolution
1. Khẩu độ gấp đôi làm giới hạn nhiễu xạ giảm một nửa, @eq:tel-rayleigh. Bước sóng gấp đôi làm nó tăng gấp đôi.
2. Giới hạn nhiễu xạ ở $\qty{550}{nm}$ là $1{,}22 \times \qty{550e-9}{m}/\qty{4}{m} = \qty{1.68e-7}{rad} = \qty{0.035}{″}$. Độ nhòe $\qty{0.8}{″}$ lớn hơn 23 lần, nên không khí giới hạn chi tiết.
3. Chi tiết nhỏ nhất của cặp kính do đường đáy quyết định, @eq:tel-interferometer, nên hai kính thiên văn cách nhau $\qty{100}{m}$ phân giải như một khẩu độ $\qty{100}{m}$. Ánh sáng chúng thu được chỉ là ánh sáng qua hai khẩu độ của chính chúng, nên chúng không cho thấy sao nào mờ hơn những sao mà cả hai kính gộp lại cho thấy.
:::

::: answer chk:tel-across-spectrum
1. Từ mực nước biển, một kính thiên văn có thể quan sát cửa sổ quang học, từ khoảng $\qty{300}{nm}$ đến $\qty{1}{\mu m}$, và cửa sổ vô tuyến, từ khoảng $\qty{1}{cm}$ đến $\qty{20}{m}$, cùng với vài dải hẹp của hồng ngoại. Tia gamma, tia X, tử ngoại dưới $\qty{300}{nm}$, phần lớn hồng ngoại và các sóng vô tuyến dài nhất cần một kính thiên văn ở trên không khí.
2. Theo @eq:tel-air-column, cột không khí tỉ lệ với áp suất, nên phần đó là $\qty{54.0}{kPa}$ chia cho $\const{atm}$, tức 0,533. Gần một nửa không khí, và phần lớn hơi nước của nó, nằm dưới ALMA.
3. Kính thiên văn, mái vòm của nó và không khí có nhiệt độ khoảng $\qty{300}{K}$, và theo định luật Wien chúng phát sáng mạnh nhất gần $\qty{10}{\mu m}$. Trong hồng ngoại, ánh sáng này lấn át các nguồn mờ, nên kính thiên văn và máy ảnh của nó được làm lạnh. Ánh sáng nhìn thấy có bước sóng ngắn hơn 20 lần, ở đó một vật ở $\qty{300}{K}$ gần như không phát ra gì.
:::

## Bài tập

::: answer exr:tel-mercury
(a) $\qty{1.44e4}{W/m^2}$ ở điểm cận nhật và $\qty{6.24e3}{W/m^2}$ ở điểm viễn nhật. (b) 2,31. (c) 10,6 lần.
:::

::: solution exr:tel-mercury
(a) Theo @eq:tel-inverse-square, thông lượng là $F_\oplus (\qty{1}{au}/r)^2$. Ở điểm cận nhật $F = \qty{1361}{W/m^2} / 0{,}307^2 = \qty{1.44e4}{W/m^2}$, và ở điểm viễn nhật $F = \qty{1361}{W/m^2} / 0{,}467^2 = \qty{6.24e3}{W/m^2}$. (b) Tỉ số là $(0{,}467/0{,}307)^2 = 2{,}31$. Ánh sáng Mặt Trời trên Sao Thủy tăng hơn gấp đôi từ điểm viễn nhật đến điểm cận nhật, trong khi trên Trái Đất nó chỉ thay đổi 7 phần trăm. (c) $1/0{,}307^2 = 10{,}6$.
:::

::: answer exr:tel-solar-panel
(a) $\qty{144}{W}$. (b) $\qty{3.16}{au}$. (c) $\qty{27.1}{m^2}$.
:::

::: solution exr:tel-solar-panel
(a) Công suất tỉ lệ với $1/r^2$, nên $\qty{400}{W} / 1{,}666^2 = \qty{144}{W}$. (b) Một phần mười công suất cần khoảng cách gấp $\sqrt{10}$ lần, tức $\qty{3.16}{au}$. (c) Ở $\qty{5.203}{au}$, mỗi mét vuông cho $\qty{400}{W} / 5{,}203^2 = \qty{14.8}{W}$, nên con tàu cần $5{,}203^2 \times \qty{1.00}{m^2} = \qty{27.1}{m^2}$.
:::

::: answer exr:tel-torch
(a) Có, nó giảm theo $1/r^2$. (b) $\qty{2.6}{W/m^2}$, gấp 132 lần $\qty{0.0199}{W/m^2}$ của đèn. (c) Xem gợi ý.
:::

::: hint exr:tel-torch
(a) Cắt chỏm thành những vành mỏng quanh trục. Vành ở góc $\theta$ tính từ trục có bán kính $r \sin\theta$ và bề rộng $r\,d\theta$, nên diện tích của nó là $2\pi r^2 \sin\theta \, d\theta$. Lấy tích phân từ 0 đến $\alpha$. Cùng một công suất rơi trên một chỏm có diện tích tăng theo $r^2$. (b) $1 - \cos\qty{10}{°} = 0{,}0152$. Tỉ số so với đèn là $4\pi r^2 / (2\pi r^2 (1 - \cos\alpha)) = 2/(1 - \cos\alpha)$. (c) Với $\alpha = \qty{180}{°}$, $1 - \cos\alpha = 2$.
:::

::: solution exr:tel-torch
(a) Vành ở góc $\theta$ tính từ trục có diện tích $2\pi r^2 \sin\theta \, d\theta$, và
$$ \int_0^\alpha 2\pi r^2 \sin\theta \, d\theta = 2\pi r^2 (1 - \cos\alpha) . $$
Công suất $P$ rơi đều trên chỏm này, nên $F = P / (2\pi r^2 (1 - \cos\alpha))$. Góc cố định, nên thông lượng vẫn giảm theo $1/r^2$; đèn pin chỉ dồn nhiều công suất hơn vào mỗi hướng trong hình nón của nó. (b) $F = \qty{1.0}{W} / (2\pi \times (\qty{2.0}{m})^2 \times 0{,}0152) = \qty{2.6}{W/m^2}$. Đèn cho $\qty{1.0}{W} / (4\pi \times (\qty{2.0}{m})^2) = \qty{0.0199}{W/m^2}$, và tỉ số là $2/(1 - \cos\alpha) = 132$. (c) Với $\alpha = \qty{180}{°}$, chỏm là cả mặt cầu, diện tích $2\pi r^2 \times 2 = 4\pi r^2$, và thông lượng là @eq:tel-inverse-square với $L = P$.
:::

::: answer exr:tel-rigel-betelgeuse
(a) Rigel, gấp 1,42 lần. (b) Rigel, gấp 8,02 lần. (c) Giảm 3,0 lần.
:::

::: solution exr:tel-rigel-betelgeuse
(a) Các cấp sao khác nhau $0{,}50 - 0{,}12 = 0{,}38$, và theo @eq:tel-flux-ratio, Rigel cho thông lượng gấp $10^{0{,}4 \times 0{,}38} = 1{,}42$ lần Betelgeuse trong dải $V$. (b) Trong dải $B$, chúng khác nhau $2{,}35 - 0{,}09 = 2{,}26$, một hệ số $10^{0{,}4 \times 2{,}26} = 8{,}02$. Betelgeuse đỏ, nên nó thua Rigel nhiều hơn trong dải lam. (c) $10^{0{,}4 \times 1{,}2} = 3{,}0$.
:::

::: answer exr:tel-occultation
(a) 4,21 với sao bị che trước, và 2,05 với sao kia. (b) 7,33. (c) 2,4 giây cung.
:::

::: solution exr:tel-occultation
(a) Sao thứ nhất cho $1 - 0{,}880 = 0{,}120$ tổng ánh sáng, và sao thứ hai cho 0,880. Theo @eq:tel-zero-point với tổng làm mốc, sao thứ nhất có $m_V = 1{,}91 - 2{,}5 \log_{10} 0{,}120 = 4{,}21$, và sao thứ hai $m_V = 1{,}91 - 2{,}5 \log_{10} 0{,}880 = 2{,}05$. Sao mờ hơn tình cờ bị che trước. (b) $0{,}880/0{,}120 = 7{,}33$, một hiệu 2,16 cấp sao. (c) Trong 4,4 s, mép Mặt Trăng di chuyển $\qty{0.549}{″} \times 4{,}4 = \qty{2.4}{″}$. Hai sao cách nhau chừng ấy theo phương chuyển động của Mặt Trăng; theo phương vuông góc, chúng có thể cách nhau xa hơn. Các cấp sao là của Alnitak và sao đồng hành của nó trong Danh mục Sao sáng [@hoffleit1991], nhưng Mặt Trăng không bao giờ đi qua trước Alnitak, và đường cong ánh sáng là một mô hình.
:::

::: answer exr:tel-sun-moon
(a) $3{,}56 \times 10^5$ lần. (b) 2070 lần. (c) 597 au.
:::

::: solution exr:tel-sun-moon
(a) Các cấp sao khác nhau $-12{,}86 - (-26{,}74) = 13{,}88$, một hệ số $10^{0{,}4 \times 13{,}88} = 3{,}56 \times 10^5$. (b) $-4{,}57 - (-12{,}86) = 8{,}29$ cấp sao, một hệ số $10^{0{,}4 \times 8{,}29} = 2070$. (c) Thông lượng của Mặt Trời tỉ lệ với $1/r^2$, nên nó giảm đi $3{,}56 \times 10^5$ lần ở khoảng cách gấp $\sqrt{3{,}56 \times 10^5} = 597$ lần khoảng cách của Trái Đất, tức $\qty{597}{au}$, xa hơn Sao Hải Vương rất nhiều.
:::

::: answer exr:tel-many-stars
(a) Xem gợi ý. (b) $10^{10}$. (c) 3,5; có.
:::

::: hint exr:tel-many-stars
(a) Thông lượng của nhóm gấp $N$ lần thông lượng của một sao; đưa điều này vào @eq:tel-magnitude-difference. (b) Hiệu là 25 cấp sao, và $2{,}5 \log_{10} N = 25$. (c) $\log_{10} 1000 = 3$.
:::

::: solution exr:tel-many-stars
(a) Các thông lượng cộng lại, nên nhóm cho $N F_{X,1}$. Theo @eq:tel-magnitude-difference, $m_X - m_{X,1} = -2{,}5 \log_{10}(N F_{X,1} / F_{X,1}) = -2{,}5 \log_{10} N$. (b) Từ cấp 31 đến cấp 6 là 25 cấp sao, nên $\log_{10} N = 10$ và $N = 10^{10}$. (c) $m_V = 11 - 2{,}5 \times 3 = 3{,}5$. Trong bầu trời tối, mắt thấy đến chừng cấp 6, nên mắt thấy được quần tinh này.
:::

::: answer exr:tel-exit-pupil
(a) $\qty{7.1}{mm}$ và $\qty{5.0}{mm}$. (b) 0,49. (c) 4,2 và 5,0 cấp sao.
:::

::: solution exr:tel-exit-pupil
(a) $d = \qty{50}{mm}/7 = \qty{7.1}{mm}$ với ống nhòm 7 × 50 và $\qty{50}{mm}/10 = \qty{5.0}{mm}$ với ống nhòm 10 × 50. (b) Chùm $\qty{7.1}{mm}$ đều, nên đồng tử $\qty{5}{mm}$ nhận phần $(5/7{,}14)^2 = 0{,}49$ của nó. Phần ánh sáng còn lại đi trượt khỏi mắt. (c) Với ống nhòm 7 × 50, chỉ phần giữa của vật kính, rộng $\qty{50}{mm} \times 5/7{,}14 = \qty{35}{mm}$, gửi ánh sáng vào mắt, nên độ lợi là $5 \log_{10}(35/5) = 4{,}2$ cấp sao. Với ống nhòm 10 × 50 toàn bộ ánh sáng đi vào mắt, và độ lợi là $5 \log_{10}(50/5) = 5{,}0$ cấp sao. Với người quan sát này, ống nhòm 10 × 50 cho thấy những sao mờ hơn.
:::

::: answer exr:tel-limit-dark-sky
(a) 6,41 cấp sao. (b) 11,4 ở thành phố và 12,9 ở nơi trời tối. (c) 2,0 lần.
:::

::: solution exr:tel-limit-dark-sky
(a) Không có hao hụt, @eq:tel-gain cho $5 \log_{10}(150/7) = 6{,}655$ cấp sao. Mất 20 phần trăm ánh sáng làm giảm $2{,}5 \log_{10}(1/0{,}8) = 0{,}242$ cấp sao theo @eq:tel-magnitude-difference, nên độ lợi là 6,41 cấp sao. (b) $5{,}0 + 6{,}41 = 11{,}4$ ở thành phố và $6{,}5 + 6{,}41 = 12{,}9$ ở nơi trời tối. Đây là một mô hình với giới hạn cố định của mắt, như trong @ex:tel-20cm. (c) Bầu trời tối đáng giá 1,5 cấp sao, và $5 \log_{10} k = 1{,}5$ cho $k = 10^{0{,}3} = 2{,}0$. Một kính thiên văn $\qty{30}{cm}$ ở thành phố cho thấy gần như những gì một kính $\qty{15}{cm}$ cho thấy ở nơi trời tối.
:::

::: answer exr:tel-moon-sensor
(a) $\qty{103.1}{″}$ trên milimét và $\qty{0.388}{″}$ trên điểm ảnh. (b) $\qty{18.09}{mm}$; nó không vừa theo cạnh ngắn. (c) Giới hạn nhiễu xạ, $\qty{0.692}{″}$, trải trên 1,8 điểm ảnh.
:::

::: solution exr:tel-moon-sensor
(a) Theo @eq:tel-image-scale, $\theta = s/f$, nên $\qty{1}{mm}$ trên mặt phẳng tiêu ứng với $\qty{1}{mm}/\qty{2000}{mm} = \qty{5.0e-4}{rad} = \qty{103.1}{″}$. Một điểm ảnh $\qty{3.76e-3}{mm}$ ứng với $\qty{0.388}{″}$. (b) $\qty{31.1}{′} = \qty{9.047e-3}{rad}$, nên ảnh rộng $\qty{2000}{mm} \times \qty{9.047e-3}{rad} = \qty{18.09}{mm}$. Nó vừa theo cạnh $\qty{23.5}{mm}$, nhưng không vừa theo cạnh $\qty{15.6}{mm}$: phần trên và phần dưới của Mặt Trăng bị cắt mất. (c) Theo @eq:tel-rayleigh, $1{,}22 \times \qty{550e-9}{m}/\qty{0.2}{m} = \qty{3.36e-6}{rad} = \qty{0.692}{″}$, tức $0{,}692/0{,}388 = 1{,}8$ điểm ảnh. Số điểm ảnh này gần với hai điểm ảnh cho mỗi chi tiết nhỏ nhất mà một bản ghi sắc nét cần, và độ nhòe của không khí còn lớn hơn nữa.
:::

::: answer exr:tel-headlights
(a) $\qty{15}{km}$. (b) $\qty{4.8}{km}$. (c) Đáp số thứ hai.
:::

::: solution exr:tel-headlights
(a) $\theta_\mathrm{R} = 1{,}22 \times \qty{550e-9}{m}/\qty{7e-3}{m} = \qty{9.59e-5}{rad}$, nên khoảng cách là $\qty{1.4}{m}/\qty{9.59e-5}{rad} = \qty{14.6}{km}$, khoảng $\qty{15}{km}$. (b) Một phút cung là $\qty{2.909e-4}{rad}$, và $\qty{1.4}{m}/\qty{2.909e-4}{rad} = \qty{4.8}{km}$. (c) Mắt không đạt tới giới hạn nhiễu xạ của một đồng tử mở rộng: thủy tinh thể làm nhòe ảnh, và các tế bào của võng mạc có kích thước hữu hạn. Vì vậy hai đèn nhập làm một ở khoảng cách vài kilômét, chứ không phải mười lăm.
:::

::: answer exr:tel-radio-dish
(a) Khoảng $\qty{1000}{km}$. (b) $\qty{8.8}{′}$. (c) Bằng các giao thoa kế có đường đáy hàng nghìn kilômét.
:::

::: solution exr:tel-radio-dish
(a) Hubble phân giải $\qty{2.54e-7}{rad}$. Theo @eq:tel-rayleigh, $D = 1{,}22 \times \qty{0.21}{m}/\qty{2.54e-7}{rad} = \qty{1.0e6}{m}$, khoảng $\qty{1000}{km}$. (b) $1{,}22 \times \qty{0.21}{m}/\qty{100}{m} = \qty{2.56e-3}{rad} = \qty{8.8}{′}$, hơn một phần tư đường kính của Trăng tròn. (c) Không thể xây một chảo $\qty{1000}{km}$, nhưng có thể nối các chảo cách nhau $\qty{1000}{km}$. Theo @eq:tel-interferometer, đường đáy của chúng quyết định chi tiết, như với Kính thiên văn Chân trời Sự kiện.
:::

::: answer exr:tel-seeing-ao
(a) $\qty{0.59}{m}$. (b) $\qty{1.03}{″}$ so với $\qty{0.0126}{″}$ ở $\qty{500}{nm}$, và $\qty{0.77}{″}$ so với $\qty{0.055}{″}$ ở $\qty{2.2}{\mu m}$. (c) 10 000 và khoảng 290.
:::

::: solution exr:tel-seeing-ao
(a) $r_0 = \qty{0.10}{m} \times (2{,}2/0{,}5)^{6/5} = \qty{0.10}{m} \times 5{,}92 = \qty{0.59}{m}$. (b) Ở $\qty{500}{nm}$, $\lambda/r_0 = \qty{5.0e-6}{rad} = \qty{1.03}{″}$, và giới hạn nhiễu xạ là $1{,}22 \times \qty{500e-9}{m}/\qty{10}{m} = \qty{0.0126}{″}$, nhỏ hơn 82 lần. Ở $\qty{2.2}{\mu m}$, $\lambda/r_0 = \qty{3.72e-6}{rad} = \qty{0.77}{″}$, và giới hạn nhiễu xạ là $\qty{0.055}{″}$, nhỏ hơn 14 lần. (c) $(D/r_0)^2 = (10/0{,}10)^2 = 10\,000$ mảng ở $\qty{500}{nm}$ và $(10/0{,}592)^2 \approx 290$ ở $\qty{2.2}{\mu m}$. Ở vùng hồng ngoại gương cần ít hơn 35 lần số bộ chấp hành, và khoảng cách giữa độ nhòe và giới hạn nhiễu xạ nhỏ hơn, nên một hiệu chỉnh từng phần được lợi nhiều hơn. Các mảng cũng thay đổi chậm hơn, vì chúng lớn hơn.
:::

::: answer exr:tel-airy-grid
(a) 317 điểm. (c) Với bước $D/20$, không điểm đầu tiên ở $u = 1{,}197$ và vòng sáng đầu tiên có 0,023 của đỉnh tại $u = 1{,}63$. Với $D/40$ là 1,213 và 0,019. Các lưới mịn hơn tiến tới 1,220 và 0,0175. (d) Hình vuông 21 × 21 điểm cho không điểm đầu tiên ở $u = 0{,}952$.
:::

::: hint exr:tel-airy-grid
Theo hướng đã chọn, chỉ tọa độ $y$ của mỗi điểm là quan trọng, và tổng là số thực do tính đối xứng: $\sum \cos(2\pi y u/D)$. Để tìm không điểm, tăng $u$ từng bước 0,001 gần 1,2 và tìm giá trị nhỏ nhất. Một lưới bước $D/20$ có 21 điểm theo bề ngang hình vuông, và mỗi điểm đại diện cho một ô rộng $D/20$. Vì vậy hình vuông tác dụng như một hình vuông rộng $21D/20$, và không điểm đầu tiên của nó ở $u = 20/21$. Hình tròn cũng có hiệu ứng mép như vậy.
:::

::: answer exr:tel-balloon
(a) $\qty{29.3}{kg/m^2}$. (b) 0,355 ở $\qty{30}{keV}$ và 0,637 ở $\qty{100}{keV}$. (c) 0,126. (d) $10^{-159}$, không có photon nào.
:::

::: solution exr:tel-balloon
(a) Theo @eq:tel-air-column, $\Sigma = p/g = \qty{287}{Pa}/\const{g} = \qty{29.3}{kg/m^2}$, bằng 0,28 phần trăm cột không khí ở mực nước biển. (b) Ở $\qty{30}{keV}$, $\kappa = \qty{0.03538}{m^2/kg}$ và $\kappa\Sigma = 1{,}035$, nên theo @eq:tel-attenuation phần còn lại là $e^{-1{,}035} = 0{,}355$. Ở $\qty{100}{keV}$, $\kappa\Sigma = 0{,}01541 \times 29{,}27 = 0{,}451$ và $e^{-0{,}451} = 0{,}637$. (c) Cột không khí trên đường xiên lớn gấp đôi, nên phần còn lại là $e^{-2{,}071} = 0{,}355^2 = 0{,}126$. Một nguồn thấp trên bầu trời mất phần lớn photon của nó ngay cả ở độ cao của khí cầu. (d) Ở mực nước biển $\Sigma = \qty{10329}{kg/m^2}$, $\kappa\Sigma = 365{,}4$, và $e^{-365{,}4} = 10^{-158{,}7}$. Không một photon nào tới được.
:::

::: answer exr:tel-which-band
(a) $\qty{5.87e-6}{eV}$, từ mặt đất. (b) $\qty{10.20}{eV}$, từ không gian. (c) $\qty{1.46e-3}{eV}$, từ một nơi cao và khô như nơi đặt ALMA, hoặc từ không gian. (d) $\lambda = \qty{0.194}{nm}$, từ không gian.
:::

::: solution exr:tel-which-band
Tích $hc$ bằng $\qty{1239.8}{eV}$ nhân với $\qty{1}{nm}$. (a) $E = \qty{1239.8}{eV} \times \qty{1e-9}{m}/\qty{0.21106}{m} = \qty{5.87e-6}{eV}$. Bước sóng này nằm trong cửa sổ vô tuyến, và các chảo trên mặt đất như FAST quan sát được nó. (b) $E = \qty{1239.8}{eV}/121{,}567 = \qty{10.20}{eV}$. Ôzôn, ôxi và nitơ chặn mọi ánh sáng dưới $\qty{300}{nm}$, nên vạch này cần một kính thiên văn trong không gian như Hubble, kính xuống tới $\qty{115}{nm}$. (c) $E = \qty{1239.8}{eV}/850000 = \qty{1.46e-3}{eV}$. Bước sóng này nằm trong cửa sổ trong một phần của các sóng milimét, nơi hơi nước hấp thụ nhiều ánh sáng. ALMA quan sát nó từ độ cao $\qty{5000}{m}$ trong một sa mạc khô, và Herschel đã quan sát nó từ không gian. (d) $\lambda = \qty{1.2398}{nm} \times (\qty{1}{keV}/\qty{6.4}{keV}) = \qty{0.194}{nm}$. Theo @fig:tel-xray-depth, một nửa số photon này mất đi ở giữa độ cao $\qty{68}{km}$ và $\qty{74}{km}$, cao hơn mọi khí cầu rất nhiều. Vạch này cần một kính thiên văn trong không gian như Chandra.
:::

## Thí nghiệm: bầu trời của bạn tối đến mức nào?

::: answer exr:tel-lab-dusk
(a) Khoảng 10,2 phút. (b) Từ $\qty{6.7}{°}$ đến $\qty{7.7}{°}$. (c) $\qty{2.5}{°}$ ở Thành phố Hồ Chí Minh và $\qty{2.4}{°}$ ở Hà Nội. (d) 2,4.
:::

::: solution exr:tel-lab-dusk
(a) Từ 453 lx đến 5 lx ánh sáng giảm $\log_{10}(453/5) = 1{,}96$ lần mười trong 20 phút, nên một lần giảm 10 lần mất $20/1{,}96 = 10{,}2$ phút. Đường thẳng khớp với sáu số đọc từ 3 đến 500 lx cho 10,1 phút. (b) Điện thoại đọc 1 lx ở phút 24 và 0 ở phút 28, nên nó chạm ngưỡng dưới ở giữa hai thời điểm đó. Khi đó Mặt Trời ở dưới đường chân trời từ $\qty{0.83}{°} + \qty{14.7}{°} \times 24/60 = \qty{6.7}{°}$ đến $\qty{0.83}{°} + \qty{14.7}{°} \times 28/60 = \qty{7.7}{°}$. (c) Ở Thành phố Hồ Chí Minh $\qty{14.7}{°} \times 10{,}2/60 = \qty{2.5}{°}$, và ở Hà Nội $\qty{13.0}{°} \times 11{,}0/60 = \qty{2.4}{°}$. Ở cả hai thành phố, ánh sáng giảm 10 lần ứng với mỗi $\qty{2.4}{°}$ đến $\qty{2.5}{°}$ mà Mặt Trời hạ xuống: ánh sáng đi theo độ cao của Mặt Trời. Hoàng hôn ở Thành phố Hồ Chí Minh vào tháng 3 nhanh hơn vì ở đó Mặt Trời hạ xuống dốc hơn. (d) $\log_{10}(0{,}5/0{,}002) = \log_{10} 250 = 2{,}4$.
:::

::: answer exr:tel-lab-dipper
(a) $\delta$ UMi: $X = 2{,}55$ và 0,43 cấp sao; $\eta$ UMi: $X = 1{,}87$ và 0,24 cấp sao. (b) Từ 4,79 đến 5,19. (c) Từ 4,36 đến 4,95. (d) 0,52 cấp sao, một tỉ số 1,6.
:::

::: solution exr:tel-lab-dipper
(a) Theo @eq:tel-airmass, với $\cos z = \sin\qty{23.1}{°}$ cho $\delta$ UMi, $X = 1/\sin\qty{23.1}{°} = 2{,}549$ và độ mờ đi là $0{,}28 \times 1{,}549 = 0{,}434$ cấp sao. Với $\eta$ UMi, $X = 1/\sin\qty{32.4}{°} = 1{,}866$ và độ mờ đi là $0{,}28 \times 0{,}866 = 0{,}243$ cấp sao. (b) Bạn đọc thấy $\delta$ UMi ở cấp 4,36 qua 2,55 khối khí quyển, nên ở thiên đỉnh mắt đạt ít nhất tới $4{,}36 + 0{,}434 = 4{,}79$. Bạn đọc không thấy $\eta$ UMi, nên giới hạn ở thiên đỉnh sáng hơn $4{,}95 + 0{,}243 = 5{,}19$. (c) Từ 4,36 đến 4,95, sáng quá 0,43 ở đầu dưới và 0,24 ở đầu trên. (d) $X = 1/\sin\qty{20.4}{°} = 2{,}869$, và $0{,}28 \times 1{,}869 = 0{,}52$ cấp sao. Theo @eq:tel-magnitude-difference, đó là một tỉ số thông lượng $10^{0{,}4 \times 0{,}52} = 1{,}6$.
:::

::: answer exr:tel-lab-count
(a) 4,5 và 6,0. (b) 4,0 lần. (c) Khoảng 10,3. (d) Bảng dừng ở cấp 6,5.
:::

::: solution exr:tel-lab-count
(a) Số đếm 10 là hàng 4,5, và số đếm 44 là hàng 6,0. (b) Hiệu là 1,5 cấp sao, nên theo @eq:tel-magnitude-difference tỉ số thông lượng là $10^{0{,}4 \times 1{,}5} = 10^{0{,}6} = 3{,}98$, khoảng 4,0. (c) Theo @eq:tel-gain, ống nhòm được thêm $5\log_{10}(50/7) = 4{,}27$ cấp sao, nên người bạn đạt tới $6{,}0 + 4{,}27 = 10{,}3$. Đây là mô hình của @eq:tel-gain cho một ngôi sao trên nền trời tối; bầu trời của người bạn và con mắt quyết định giới hạn thật. (d) Bảng đếm các ngôi sao của danh mục Bright Star Catalogue, danh mục dừng gần cấp 6,5. Với ống nhòm, người bạn cần một danh mục các ngôi sao mờ hơn và một vùng trời nhỏ hơn.
:::

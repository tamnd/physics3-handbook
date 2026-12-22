---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/solutions.md
source_hash: "59673026"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fer-ready
1. $3.6 \times 2.5 = 9.0$ và $10^{4} \times 10^{-2} = 10^{2}$, nên tích là $9.0 \times 10^{2}$.
2. Lần tắm dùng $8 \times 5 = 40$ lít, tức $\qty{0.040}{m^3}$.
3. $\ln 6 = \ln 2 + \ln 3 = 1.792$ và $\ln 1.5 = \ln 3 - \ln 2 = 0.406$.
4. $\sqrt{10^{4}} = 100$ và $\sqrt{16} = 4$.
5. Một năm có $365.25 \times 86400 = 3.16 \times 10^{7}$ giây, khoảng $3.2 \times 10^{7}$.
:::

::: answer chk:fer-first-estimate
1. Thành phố ăn $2 \times 10^{6}$ kg trong một ngày, tức 2000 tấn.
2. Tỉ lệ mới là $\sqrt{\tfrac15 \times \tfrac13} = 0.258$, bằng $\sqrt{20} = 4.472$ lần tỉ lệ cũ, $\sqrt{1/300} = 0.0577$. Ước lượng trở thành $156.8 \times 4.472 = 701$, khoảng 700 thợ lên dây.
3. Bước kiểm tra. Ước lượng chưa được so với số liệu hay với một cây thứ hai. @sec:fer-checking làm việc đó.
:::

::: answer chk:fer-factors
1. Số chữ = số trang × số dòng trên mỗi trang × số chữ trên mỗi dòng. Với 30 đến 40 dòng trên một trang và 8 đến 12 chữ trên một dòng, cuốn sách có $300 \times 34.6 \times 9.80 = 1.0 \times 10^{5}$ chữ. Các đơn vị: trang nhân dòng trên trang nhân chữ trên dòng cho số chữ.
2. $L W H/\rho$ có đơn vị $\mathrm{m^3}/(\mathrm{kg/m^3}) = \mathrm{m^6/kg}$, không phải kg. Khối lượng riêng phải nhân với thể tích.
3. Tiết diện tỉ lệ với $d^2$, nên hệ số là $2^2 = 4$.
:::

::: answer chk:fer-bounds
1. $\sqrt{3 \times 300} = \sqrt{900} = 30$. $\sqrt{(2 \times 10^{2}) \times (5 \times 10^{4})} = \sqrt{10^{7}} = \sqrt{10} \times 10^{3} = 3.2 \times 10^{3}$.
2. Nếu giá trị thật là 0,1, giá trị 5 lớn gấp 50 lần. Hãy lấy trung bình nhân, 1, giá trị này trong trường hợp xấu nhất cách giá trị thật một hệ số 10.
3. Cận $\qty{-10}{°C}$ là số âm, và căn của một tích âm không phải là một nhiệt độ. Điểm không của thang Celsius được đặt theo một lựa chọn, nên tỉ số của hai nhiệt độ tính bằng °C không có ý nghĩa. Hãy dùng trung bình cộng, $\qty{10}{°C}$; trên thang kelvin, hai giá trị trung bình khác nhau ít hơn 0,3 %.
:::

::: answer chk:fer-errors-cancel
1. Giá trị là $\sqrt{20 \times 80} = 40$, độ trải là $s = \tfrac12 \ln 4 = 0.693$, và hệ số bất định là $\mathrm{e}^{s} = 2$.
2. Các độ trải là $\ln 2$, $\ln 2$ và $\ln 4 = 2 \ln 2$, nên $s = \ln 2 \times \sqrt{1 + 1 + 4} = 1.70$ và hệ số là $\mathrm{e}^{1.70} = 5.5$. Trường hợp xấu nhất là $2 \times 2 \times 4 = 16$.
3. Thể tích bất định một hệ số $1.5^{3} = 3.4$. Ba thừa số $L$ là một giá trị đoán, với $\rho = 1$ giữa mỗi cặp, nên các độ trải của chúng cộng lại thành $3 s_L$, không phải $\sqrt 3\, s_L$.
:::

::: answer chk:fer-checking
1. $2.5 \times 10^{6}/60000 = 42$ thợ lên dây, với khoảng từ $42/2.64 = 16$ đến $42 \times 2.64 = 110$.
2. Tỉ số là $79/40 = 1.98$, nhỏ hơn hệ số bất định 2,64, nên đây không phải là một lần trượt.
3. Quá nhỏ: số đếm bỏ sót các thợ lên dây tự làm chủ. Quá lớn: nó đếm thợ sửa chữa mọi nhạc cụ, không chỉ thợ lên dây đàn piano.
:::

## Bài tập

::: answer exr:fer-predict-check
Đáp số phụ thuộc vào các giá trị đoán của bạn. Một giá trị đoán tốt nhất giữa 50 và 450 nằm trong phạm vi một hệ số 3 quanh số đếm.
:::

::: solution exr:fer-predict-check
(a) Đọc hai cận của bạn và so chúng với 157 và 150. (b) Chia số lớn hơn trong giá trị đoán của bạn và 150 cho số nhỏ hơn. (c) Phần lớn mọi người đặt giá trị đoán tốt nhất gần điểm giữa của hai cận xét như những con số, và trên trục logarit điểm đó gần cận trên. @sec:fer-bounds giải thích vì sao điểm giữa trên trục logarit là lựa chọn tốt hơn.
:::

::: answer exr:fer-hair-growth
Khoảng \qty{34}{m} tóc trong một ngày, bất định một hệ số 2,1.
:::

::: solution exr:fer-hair-growth
Một sợi tóc mọc dài thêm $\sqrt{0.3 \times 0.4} = \qty{0.346}{mm}$ trong một ngày, với độ trải $\tfrac12 \ln(4/3) = 0.144$. Số sợi tóc là $N = 9.8 \times 10^{4}$, với độ trải $\sqrt{(\tfrac12 \ln 1.5)^2 + (\tfrac12 \ln 4)^2} = 0.722$. Tổng là $9.8 \times 10^{4} \times \qty{0.346}{mm} = \qty{3.4e4}{mm}$, tức \qty{34}{m}. Độ trải là $\sqrt{0.144^2 + 0.722^2} = 0.736$, một hệ số $\mathrm{e}^{0.736} = 2.1$.
:::

::: answer exr:fer-crowd
(a) 50 người, 2 người trên mỗi mét vuông. (b) 16 000 người. (c) Trung bình nhân của hai cận là 2 người trên mỗi mét vuông, nên 16 000 người, bất định một hệ số 2.
:::

::: solution exr:fer-crowd
(a) Mẫu có 50 cái đầu trên $\qty{25}{m^2}$, nên 2 người trên mỗi mét vuông. (b) Quảng trường có $\qty{100}{m} \times \qty{80}{m} = \qty{8000}{m^2}$, và $8000 \times 2 = 16000$ người. (c) $\sqrt{1 \times 4} = 2$, với độ trải $\tfrac12 \ln 4 = 0.693$ và hệ số 2. Đám đông có 8000 đến 32 000 người, với tỉ lệ cược hai ăn một. Diện tích được biết rõ, nên mật độ quyết định độ bất định.
:::

::: answer exr:fer-bad-tree
(a) Sĩ số lớp nhân vào gốc, nên gốc có đơn vị học sinh² giáo viên/lớp², không phải giáo viên. (b) Chia cho sĩ số lớp. (c) Khoảng 6700 giáo viên, bất định một hệ số 1,4.
:::

::: solution exr:fer-bad-tree
(a) Số người × số học sinh trên mỗi người × số học sinh trên mỗi lớp × số giáo viên trên mỗi lớp cho học sinh² × giáo viên/lớp², không phải giáo viên. Ô số học sinh trong một lớp phải là phép chia. (b) Số giáo viên = số người × (số học sinh trên mỗi người) / (số học sinh trên mỗi lớp) × (số giáo viên trên mỗi lớp). Các đơn vị: học sinh chia cho học sinh trên lớp cho số lớp, và số lớp nhân giáo viên trên lớp cho số giáo viên. (c) Các giá trị là $\sqrt{0.15 \times 0.2} = 0.173$ học sinh cho mỗi người, $\sqrt{25 \times 40} = 31.6$ học sinh trong một lớp và $\sqrt{1 \times 1.5} = 1.22$ giáo viên cho mỗi lớp. Vậy $10^{6} \times 0.173/31.6 \times 1.22 = 6700$ giáo viên. Các độ trải là $\tfrac12 \ln(4/3) = 0.144$, $\tfrac12 \ln 1.6 = 0.235$ và $\tfrac12 \ln 1.5 = 0.203$, cho $s = 0.342$ và hệ số 1,4.
:::

::: answer exr:fer-fuel
(b) Khoảng $4.1 \times 10^{10}$ lít trong một năm, bất định một hệ số 2,0. (c) Quãng đường của một ô tô trong một năm.
:::

::: solution exr:fer-fuel
(a) Số ô tô cho mỗi người: $\sqrt{0.3 \times 0.7} = 0.458$, tính bằng ô tô trên người. Quãng đường: $\sqrt{8000 \times 20000} = 12650$ km cho mỗi ô tô trong một năm. Xăng: $\sqrt{5 \times 10} = 7.07$ lít cho mỗi 100 km, nên 0,0707 lít cho mỗi km. (b) $10^{8} \times 0.458 \times 12650 \times 0.0707 = 4.1 \times 10^{10}$ lít trong một năm. Các đơn vị: người nhân ô tô trên người nhân km trên ô tô mỗi năm nhân lít trên km cho lít trên năm. Các độ trải là $\tfrac12 \ln(7/3) = 0.424$, $\tfrac12 \ln 2.5 = 0.458$ và $\tfrac12 \ln 2 = 0.347$, nên $s = 0.714$ và hệ số là $\mathrm{e}^{0.714} = 2.0$. (c) Quãng đường có độ trải lớn nhất, 0,458, nhưng số ô tô cho mỗi người chỉ kém một chút. Một cuộc điều tra về một trong hai đại lượng sẽ giúp nhiều nhất.
:::

::: answer exr:fer-sea-drops
Khoảng $2.5 \times 10^{25}$ giọt, bất định một hệ số 1,9, với độ sâu 3 đến 5 km và một giọt 0,03 đến 0,1 mL.
:::

::: hint exr:fer-sea-drops
Một ống nhỏ giọt cho 20 đến 30 giọt cho mỗi mililít. Biển sâu hơn độ cao của những ngọn núi cao nhất, nhưng không sâu hơn nhiều.
:::

::: solution exr:fer-sea-drops
(a) Diện tích là $0.7 \times \qty{5.1e14}{m^2} = \qty{3.6e14}{m^2}$. Lấy độ sâu giữa 3 và 5 km, với trung bình nhân \qty{3.87}{km}. Thể tích là $\qty{1.38e18}{m^3}$. (b) Một giọt 0,03 đến 0,1 mL có trung bình nhân 0,0548 mL, $\qty{5.48e-8}{m^3}$. (c) $1.38 \times 10^{18}/5.48 \times 10^{-8} = 2.5 \times 10^{25}$ giọt. Các độ trải là $\tfrac12 \ln(5/3) = 0.255$ và $\tfrac12 \ln(10/3) = 0.602$, nên $s = 0.654$ và hệ số là 1,9. Thể tích của biển theo các bản đồ độ sâu là khoảng $\qty{1.3e18}{m^3}$.
:::

::: answer exr:fer-log-axis
(a) A = 3, B = 300, C = 200, D = 50 000. (b) 30 và khoảng 3200. (c) Các điểm giữa là các trung bình nhân, 30 và 3162. Các trung bình cộng là 151,5 và 25 100.
:::

::: solution exr:fer-log-axis
(a) Mỗi lũy thừa của mười có cùng một độ dài, nên hãy đọc lũy thừa của mười ở bên trái mỗi điểm và phần quãng đường đến lũy thừa tiếp theo. (b) Điểm giữa của A và B cao hơn A một lũy thừa của mười, ở 30. Điểm giữa của C và D ở $10^{3.5}$, khoảng 3200. (c) $\sqrt{3 \times 300} = 30$ và $\sqrt{200 \times 50000} = \sqrt{10^{7}} = 3162$, trùng với các điểm giữa. Các trung bình cộng, $(3 + 300)/2 = 151.5$ và $(200 + 50000)/2 = 25100$, nằm gần các điểm phía trên của trục.
:::

::: answer exr:fer-class-guesses
(a) Trung bình cộng là 3100, trung vị là 175 và trung bình nhân là 219. (b) Trung vị hoặc trung bình nhân. (c) 11 trong 30 giá trị đoán.
:::

::: solution exr:fer-class-guesses
(a) Tổng các giá trị đoán là 93 075, nên trung bình cộng là 3102. Giá trị đoán thứ 15 và thứ 16 là 150 và 200, nên trung vị là 175. Trung bình của các logarit tự nhiên là 5,389, nên trung bình nhân là $\mathrm{e}^{5.389} = 219$. (b) Trung bình cộng do vài giá trị đoán lớn nhất quyết định: riêng giá trị đoán 50 000 đã thêm 1667 vào nó. Trung vị và trung bình nhân nằm gần giữa các giá trị đoán trên trục logarit, và cả hai đều nằm trong phạm vi một hệ số 1,5 quanh số đếm, 150. (c) Các giá trị đoán từ 80 đến 300 nằm trong khoảng, tổng cộng 11. Các giá trị đoán từng lần của lớp trải trên một hệ số 10 000, nhiều hơn rất nhiều so với ước lượng có phương pháp.
:::

::: answer exr:fer-air-spread
Một hệ số 1,28. Chiều dài của phòng đóng góp nhiều nhất.
:::

::: solution exr:fer-air-spread
Các độ trải là $\tfrac12 \ln(10/7) = 0.178$ với $L$, $\tfrac12 \ln(8/6) = 0.144$ với $W$ và $\tfrac12 \ln(3.3/2.7) = 0.100$ với $H$. Vậy $s = \sqrt{0.178^2 + 0.144^2 + 0.100^2} = 0.250$, và hệ số là $\mathrm{e}^{0.250} = 1.28$. Khối lượng là 160 đến 270 kg với tỉ lệ cược hai ăn một. Chiều dài, có độ trải lớn nhất, đóng góp một nửa phương sai.
:::

::: answer exr:fer-square-floor
(a) 1,50. (b) 1,33, quá nhỏ vì hai thừa số là một giá trị đoán. (c) $s^2 p^2$.
:::

::: solution exr:fer-square-floor
(a) $s_L = \tfrac12 \ln 1.5 = 0.203$. Giá trị đoán được dùng hai lần với $\rho = 1$, nên độ trải của diện tích là $2 s_L = 0.405$, và hệ số là $\mathrm{e}^{0.405} = 1.50$. Kết quả này trùng với hai cận của diện tích, 16 và 36 mét vuông: $\sqrt{36/16} = 1.5$. (b) $\sqrt 2\, s_L = 0.287$ cho hệ số 1,33. Khi $L$ quá lớn, cả hai thừa số đều quá lớn, nên các sai số không bù trừ nhau. (c) Với $p$ độ trải bằng nhau $s$ và $\rho = 1$ cho mỗi cặp trong $p(p-1)/2$ cặp, @eq:fer-spread-cov cho $p s^2 + 2 \times \tfrac12 p (p-1) s^2 = p^2 s^2$, nên độ trải là $p\,s$.
:::

::: answer exr:fer-monte-carlo
(a) Khoảng 0,68. (b) Khoảng $3^{\sqrt 7} = 18$. (c) Cặp này triệt tiêu nhau, và hệ số giảm xuống $3^{\sqrt 3} = 6.7$.
:::

::: hint exr:fer-monte-carlo
Rút mỗi logarit bằng `rng.normal(0, s)` với NumPy, hoặc bằng `s * random.gauss(0, 1)` trong Python thuần, và lấy hàm mũ của tổng. Một hệ số $3^{\sqrt 5}$ quanh 1 là $\sqrt 5 \ln 3$ quanh 0 trên thang logarit.
:::

::: solution exr:fer-monte-carlo
(a) Logarit của tích là tổng của năm số có phân bố chuẩn, mỗi số có độ trải $\ln 3$. Tổng có phân bố chuẩn với độ trải $\sqrt 5 \ln 3$, nên tỉ lệ nằm trong phạm vi một độ trải quanh không là 0,683, và một lượt 10 000 lần chạy cho 0,68 với sai lệch khoảng 0,005. (b) Với hai thừa số đầu bằng nhau, @eq:fer-spread-cov cho $s^2 (5 + 2) = 7 s^2$, nên hệ số là $3^{\sqrt 7} = 18.3$. (c) Thừa số ở tử số và cùng thừa số đó ở mẫu số triệt tiêu nhau trong mỗi lần rút, và còn lại ba thừa số độc lập: $3^{\sqrt 3} = 6.70$. Theo ngôn ngữ của @eq:fer-spread-cov, số hạng $2 \rho s_i s_j$ là âm, vì hai thừa số đi vào với dấu ngược nhau.
:::

::: answer exr:fer-tuner-ratios
(b) Trung bình nhân của các tỉ số là 1,10, và độ trải của logarit của chúng là 0,29, một hệ số 1,34. (c) Không.
:::

::: solution exr:fer-tuner-ratios
(a) Các tỉ số chạy từ 0,67 ở Washington đến 1,98 ở Riverside, với Chicago ở 1,05 và New York ở 1,07. (b) Trung bình của các logarit là 0,094, nên trung bình nhân là 1,10. Độ lệch chuẩn của các logarit là 0,29. (c) Một sai số chuẩn tương đối 19 % đến 40 % là một độ trải khoảng 0,18 đến 0,34 trên thang logarit. Độ tản mát của các tỉ số không lớn hơn nhiễu của các số đếm, nên số liệu không thể cho thấy một khác biệt thật giữa các thành phố.
:::

::: answer exr:fer-nyc-water
(a) Năm 2020, với 111,42 galông tức 422 lít cho mỗi người. (b) Lượng nước dùng cho mỗi người đã giảm một hệ số 1,80, và tổng lượng nước dùng giảm một hệ số 1,51. (c) Sự giảm của lượng nước dùng cho mỗi người, từ một lá $u$ nhỏ hơn hoặc một tỉ số $r$ nhỏ hơn.
:::

::: solution exr:fer-nyc-water
(a) Giá trị thấp nhất trong bộ số liệu là 111,42 galông Mỹ năm 2020, tức $111.42 \times 3.785 = 422$ lít. (b) Lượng nước dùng cho mỗi người đi từ 212,95 xuống 118,19 galông, một hệ số 1,80. Tổng đi từ 1512,4 xuống 1002,0 triệu galông một ngày, một hệ số 1,51. Dân số đã tăng một hệ số 1,19. (c) Trong cây A, tổng là $P u r$. Với $P$ tăng 1,19 lần và tổng giảm 1,51 lần, tích $u r$ đã giảm một hệ số 1,80. Ít nước hơn ở nhà, như các bồn cầu tốn ít nước hơn cho mỗi lần xả, làm $u$ nhỏ hơn. Ít rò rỉ hơn trong các đường ống làm $r$ nhỏ hơn. Bộ số liệu không nói cái nào đã thay đổi.
:::

::: answer exr:fer-meter-feet
408 lít cho cả nhà, 136 lít cho mỗi người. Có, nó nằm trong hai cận.
:::

::: solution exr:fer-meter-feet
Đồng hồ đã chạy $2318.9 - 2304.5 = 14.4$ foot khối. Đó là $14.4 \times \qty{28.3}{L} = \qty{408}{L}$ trong ngày, và $408/3 = \qty{136}{L}$ cho mỗi người. Giá trị nằm trong hai cận 100 đến 300 lít, với tỉ số 0,78 so với trung bình nhân \qty{173}{L}.
:::

::: answer exr:fer-shower-jug
(a) \qty{0.12}{L/s}. (b) \qty{130}{L}. (c) Các lần tắm: \qty{130}{L} so với \qty{90}{L} cho bồn cầu.
:::

::: solution exr:fer-shower-jug
(a) Nước trong ca có khối lượng $\qty{1.45}{kg} - \qty{0.25}{kg} = \qty{1.20}{kg}$, tức \qty{1.20}{L}. Trong \qty{10}{s}, đó là lưu lượng \qty{0.12}{L/s}. (b) Một lần tắm 6 phút là \qty{360}{s} và tốn $\qty{0.12}{L/s} \times \qty{360}{s} = \qty{43.2}{L}$. Ba lần tắm tốn \qty{130}{L}. (c) Bồn cầu tốn $3 \times 5 \times \qty{6}{L} = \qty{90}{L}$ một ngày, nên các lần tắm dùng nhiều hơn. Trong nhà này, cách dùng cái ca tìm ra hai việc dùng nước lớn nhất, nhưng nó bỏ sót nhà bếp, máy giặt và máy rửa bát.
:::

::: answer exr:fer-water-week
(a) 626, 679, 569, 724, 588, 841 và 602 lít. (b) 656 lít, 164 lít cho mỗi người, và 0,138. (c) Có: mọi ngày đều nằm trong phạm vi một hệ số 1,3 so với trung bình, và độ trải là một hệ số 1,15. Một tuần của một nhà không kiểm tra được các nhà của một thành phố khác nhau bao nhiêu.
:::

::: solution exr:fer-water-week
(a) Lượng nước của mỗi ngày là hiệu của hai số đọc: $1308.902 - 1308.276 = \qty{0.626}{m^3}$, tức 626 lít, rồi 679, 569, 724, 588, 841 và 602 lít. Cả tuần dùng 4629 lít. (b) Trung bình của các logarit cho trung bình nhân 656 lít, tức $656/4 = 164$ lít cho mỗi người. Trung bình cộng là 661 lít, gần với nó, vì các ngày khác nhau những hệ số nhỏ. Độ lệch chuẩn của các logarit là 0,138, một hệ số 1,15. (c) Ngày của bài thực hành, 634 lít, có tỉ số 0,97 so với trung bình, và ngày lớn nhất, 841 lít, có tỉ số 1,28. Mọi ngày đều nằm trong phạm vi một hệ số 1,3 so với trung bình, nên hệ số 1,5 đủ lớn cho các ngày của nhà này. Lá đó còn phải chứa sự khác nhau giữa các nhà của một thành phố: số người, tuổi của các bồn cầu, một khu vườn. Một nhà không kiểm tra được phần đó.
:::

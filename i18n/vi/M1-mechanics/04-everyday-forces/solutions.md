---
title: Lời giải
source: content/M1-mechanics/04-everyday-forces/solutions.md
source_hash: "a1631f39"
translator: agent:m1ch04
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:weight-and-normal-force
1. Cái hộp đứng yên, nên tổng các lực tác dụng lên nó bằng không: $F_N = mg + \qty{15}{N} = \qty{2.0}{kg} \times \const{g} + \qty{15}{N} = \qty{34.6}{N}$, hướng lên.
2. Chọn trục $y$ hướng lên. Thang máy đi xuống và nhanh dần, nên $a_y = \qty{-2.0}{m/s^2}$. Theo @eq:apparent-weight, $F_N = m(g + a_y) = \qty{60}{kg} \times (\const{g} - \qty{2.0}{m/s^2}) = \qty{468.6}{N}$. Cân chia cho $g$ và chỉ $\qty{468.6}{N} / \const{g} = \qty{47.8}{kg}$.
3. Lực đi cặp với trọng lượng là lực hút của quyển sách lên Trái Đất, hướng lên, đặt vào Trái Đất. Lực đi cặp với phản lực pháp tuyến là lực ép của quyển sách lên mặt bàn, hướng xuống, đặt vào mặt bàn.
4. Không. Từ $\qty{33}{kg} \times g = \qty{30}{kg} \times (g + a_y)$ ta được $a_y = +0{,}10\,g = \qty{+0.981}{m/s^2}$: gia tốc hướng lên. Thang máy hoặc đi lên và nhanh dần, hoặc đi xuống và chậm dần. Cân đo gia tốc, không đo vận tốc.
:::

::: answer chk:friction
1. Lực ma sát nghỉ lớn nhất là $\mu_s F_N = 0{,}50 \times \qty{20}{kg} \times \const{g} = \qty{98.1}{N}$. Lực đẩy 60 N nhỏ hơn, nên cái hộp không chuyển động, và lực ma sát bằng 60 N, ngược chiều lực đẩy.
2. Bây giờ lực đẩy lớn hơn 98,1 N, nên cái hộp trượt. Lực ma sát là $F_{f,k} = \mu_k F_N = 0{,}40 \times \qty{196.2}{N} = \qty{78.5}{N}$, và $a = (120 - 78{,}5)\ \mathrm{N} / \qty{20}{kg} = \qty{2.08}{m/s^2}$.
3. Theo @eq:repose, $\mu_s = \tan 17° = 0{,}31$.
4. Hướng về phía trước, cùng chiều chuyển động. Các bánh chủ động đẩy mặt đường về phía sau; mặt đường đẩy các bánh về phía trước bằng lực ma sát nghỉ. Đây là lực làm xe tăng tốc.
:::

::: answer chk:slopes
1. $a = g\sin 20° = \const{g} \times 0{,}342 = \qty{3.36}{m/s^2}$, hướng xuống dọc mặt nghiêng.
2. Theo @eq:slope-friction, $a = \const{g} \times (0{,}342 - 0{,}20 \times 0{,}940) = \qty{1.51}{m/s^2}$.
3. Không khối nào. Trong @eq:slope-friction khối lượng triệt tiêu, nên hai khối có cùng gia tốc.
4. $\mu_s \ge \tan 12° = 0{,}21$. Trọng lượng, phản lực pháp tuyến và lực ma sát lớn nhất đều tỉ lệ với $m$, nên $m$ triệt tiêu khỏi điều kiện $mg\sin\theta \le \mu_s mg\cos\theta$.
:::

::: answer chk:springs
1. Lò xo giữ trọng lượng $\qty{0.20}{kg} \times \const{g} = \qty{1.962}{N}$ ở độ giãn 0,040 m, nên $k = \qty{1.962}{N} / \qty{0.040}{m} = \qty{49}{N/m}$.
2. Cả lò xo là hai nửa mắc nối tiếp. Theo @eq:springs-series, $1/k = 2/k_\text{half}$, nên $k_\text{half} = 2k = \qty{98}{N/m}$. Dưới cùng một lực, mỗi nửa giãn một nửa.
3. Theo @eq:springs-parallel, $k = 98 + 98 = \qty{196}{N/m}$, gấp bốn lần độ cứng của cả lò xo.
4. $T = 2\pi\sqrt{m/k} = 2\pi\sqrt{0{,}20/49{,}05}\ \mathrm{s} = \qty{0.40}{s}$.
:::

::: answer chk:tension
1. $F_T = ma = \qty{10}{kg} \times \qty{2.0}{m/s^2} = \qty{20}{N}$. Dây lí tưởng không có khối lượng, nên lực căng ở hai đầu dây như nhau, dù dây có gia tốc.
2. Ba đoạn dây giữ khối ròng rọc động, nên $3F_T = \qty{600}{N}$ và lực kéo bằng 200 N.
3. @eq:capstan cho $\theta = \ln 10 / 0{,}20 = \qty{11.5}{rad} = 1{,}83$ vòng. Vậy cần hai vòng đủ.
:::

::: answer chk:drag
1. Bằng không. Ở tốc độ giới hạn, lực cản bằng trọng lượng. Quả bóng chuyển động với vận tốc không đổi và không có gia tốc.
2. Theo @eq:terminal-speed, $v_t$ tăng theo $\sqrt{m}$, nên nó lớn gấp $\sqrt{4} = 2$ lần.
3. $\mathrm{Re} = \rho v d/\eta = 1{,}204 \times 10 \times 0{,}01 / (1{,}81 \times 10^{-5}) = 6{,}7 \times 10^3$. Số này nằm trong khoảng từ $10^3$ đến $10^5$, nên lực cản là bậc hai.
4. Theo @eq:terminal-speed, $v_t$ tăng theo $1/\sqrt{A}$, nên nó lớn gấp $\sqrt{2} = 1{,}41$ lần.
:::

::: answer chk:forces-in-circles
1. Lực ma sát nghỉ của mặt đường lên lốp xe.
2. Tăng 4 lần, vì lực đó bằng $mv^2/r$.
3. $\sqrt{gr} = \sqrt{\const{g} \times \qty{0.90}{m}} = \qty{2.97}{m/s}$.
4. Hai chu kì bằng nhau, vì $T = 2\pi\sqrt{L\cos\alpha/g}$ không chứa khối lượng. Lực căng $mg/\cos\alpha$ của quả bóng nặng hơn lớn gấp đôi.
:::

## Bài tập

::: answer exr:box-at-rest
1. Cái hộp đứng yên; lực ma sát bằng 80 N. 2. Cái hộp trượt với $a = \qty{3.06}{m/s^2}$.
:::

::: solution exr:box-at-rest
Các lực tác dụng lên cái hộp là trọng lượng hướng xuống, phản lực pháp tuyến hướng lên, lực đẩy sang phải và lực ma sát sang trái. Theo phương thẳng đứng, $F_N = mg = \qty{25}{kg} \times \const{g} = \qty{245.3}{N}$.

1. Lực ma sát nghỉ lớn nhất là $\mu_s F_N = 0{,}45 \times \qty{245.3}{N} = \qty{110.4}{N}$. Lực đẩy 80 N nhỏ hơn, nên cái hộp vẫn đứng yên, và lực ma sát bằng 80 N, hướng sang trái.
2. 150 N lớn hơn 110,4 N, nên cái hộp trượt. Lực ma sát là $F_{f,k} = 0{,}30 \times \qty{245.3}{N} = \qty{73.6}{N}$, và $a = (150 - 73{,}6)\ \mathrm{N} / \qty{25}{kg} = \qty{3.06}{m/s^2}$.
:::

::: answer exr:slope-30
$a = \qty{2.78}{m/s^2}$; sau 2,0 s, tốc độ 5,56 m/s và quãng đường 5,56 m.
:::

::: solution exr:slope-30
Chọn trục $x$ hướng xuống dọc mặt nghiêng. Như ở @eq:slope-friction, $a = g(\sin 30° - \mu_k\cos 30°) = \const{g} \times (0{,}500 - 0{,}25 \times 0{,}866) = \qty{2.78}{m/s^2}$. Sau 2,0 s, tốc độ là $at = \qty{5.56}{m/s}$ và quãng đường là $\tfrac12 at^2 = \qty{5.56}{m}$.
:::

::: answer exr:sand-pile
$\theta_r \approx 34°$ và $\mu_s \approx 0{,}67$.
:::

::: solution exr:sand-pile
Sườn đống cát cao lên 0,30 m trên bán kính 0,45 m, nên $\tan\theta_r = 0{,}30 / 0{,}45 = 0{,}67$ và $\theta_r = 34°$. Theo @eq:repose, $\mu_s \approx 0{,}67$. Đây chỉ là ước lượng. Sườn của một đống cát thật không phải là đường thẳng, và khó đo chiều cao cũng như đáy chính xác hơn vài xentimét. Các hạt cát cũng lăn chứ không chỉ trượt.
:::

::: answer exr:lift-reading
$a_y = \qty{1.07}{m/s^2}$, hướng lên; thang máy đi lên và đang nhanh dần.
:::

::: solution exr:lift-reading
Cân chỉ $F_N / g$. Vậy $F_N = \qty{61}{kg} \times g$, và theo @eq:apparent-weight, $a_y = (61/55 - 1)\,g = \qty{1.07}{m/s^2}$, hướng lên. Gia tốc hướng lên. Lúc bắt đầu chuyến đi, thang máy nhanh dần, nên nó đang đi lên. Một thang máy đang đi xuống chỉ có gia tốc hướng lên khi nó chậm dần, lúc cuối chuyến đi.
:::

::: answer exr:parallel-springs
Độ giãn là 7,36 cm; hai lò xo kéo với lực 11,0 N và 18,4 N.
:::

::: solution exr:parallel-springs
Thanh luôn nằm ngang, nên hai lò xo có cùng độ giãn $x$, và theo @eq:springs-parallel cặp lò xo có $k = \qty{150}{N/m} + \qty{250}{N/m} = \qty{400}{N/m}$. Thanh đứng yên, nên các lò xo giữ trọng lượng $\qty{3.0}{kg} \times \const{g} = \qty{29.43}{N}$, và $x = \qty{29.43}{N} / \qty{400}{N/m} = \qty{7.36}{cm}$. Các lực là $\qty{150}{N/m} \times \qty{0.0736}{m} = \qty{11.0}{N}$ và $\qty{250}{N/m} \times \qty{0.0736}{m} = \qty{18.4}{N}$. Tổng của chúng bằng trọng lượng, và lò xo cứng hơn chịu lực lớn hơn.
:::

::: answer exr:cyclist-drag
Khoảng 17 N và 140 W.
:::

::: solution exr:cyclist-drag
Tốc độ là $30/3{,}6 = \qty{8.3}{m/s}$. @eq:drag-quadratic cho $F_D = \tfrac12 \times 1{,}2 \times 0{,}4 \times 8{,}3^2\ \mathrm{N} \approx \qty{17}{N}$. Công suất là $F_D v \approx \qty{17}{N} \times \qty{8.3}{m/s} \approx \qty{140}{W}$, cỡ mức mà một người khỏe có thể duy trì trong một giờ. Vận động viên đua cúi rạp người xuống làm $A$ nhỏ đi, và $C_\mathrm{D}A$ giảm còn khoảng 0,3 m². Ở cùng một tốc độ, lực cản giảm theo cùng tỉ lệ, và công suất cũng giảm theo.
:::

::: answer exr:flat-curve
18,5 m/s (66,7 km/h) trên mặt đường khô và 15,7 m/s (56,4 km/h) trên mặt đường ướt; khối lượng triệt tiêu.
:::

::: solution exr:flat-curve
Trên khúc cua phẳng, lực ma sát nghỉ là lực duy nhất hướng vào tâm, nên $mv^2/r \le \mu_s mg$, và @eq:flat-curve-vmax cho $v_\text{max} = \sqrt{\mu_s g r}$. Trên mặt đường khô, $v_\text{max} = \sqrt{0{,}70 \times \const{g} \times \qty{50}{m}} = \qty{18.5}{m/s}$, tức là 66,7 km/h. Trên mặt đường ướt, $v_\text{max} = \sqrt{0{,}50 \times \const{g} \times \qty{50}{m}} = \qty{15.7}{m/s}$, tức là 56,4 km/h. Khối lượng có mặt ở cả hai vế của bất đẳng thức và triệt tiêu, nên một xe tải nặng và một xe con nhẹ có cùng loại lốp có cùng tốc độ lớn nhất.
:::

::: answer exr:hold-on-slope
Từ 12,9 N đến 32,2 N.
:::

::: solution exr:hold-on-slope
Chọn trục $x$ hướng lên dọc mặt nghiêng. Các lực là trọng lượng, phản lực pháp tuyến $F_N = mg\cos 35° = \qty{32.14}{N}$, lực đẩy $F$ hướng lên dọc mặt nghiêng và lực ma sát nghỉ. Thành phần trọng lượng hướng xuống dọc mặt nghiêng là $mg\sin 35° = \qty{22.51}{N}$, và lực ma sát lớn nhất là $\mu_s F_N = \qty{9.64}{N}$.

Với lực đẩy nhỏ nhất, khối gỗ sắp trượt xuống, nên lực ma sát hướng lên dọc mặt nghiêng và đạt giá trị giới hạn: $F + \qty{9.64}{N} = \qty{22.51}{N}$, và $F = \qty{12.9}{N}$. Với lực đẩy lớn nhất, khối gỗ sắp trượt lên, nên lực ma sát hướng xuống dọc mặt nghiêng và đạt giá trị giới hạn: $F = \qty{22.51}{N} + \qty{9.64}{N} = \qty{32.2}{N}$. Với mỗi lực đẩy nằm giữa hai giá trị này, lực ma sát nghỉ tự lấy độ lớn và chiều cần thiết để giữ khối gỗ.
:::

::: answer exr:wet-road
79,6 m và 6,37 s trên đường ướt, 45,5 m trên đường khô; khối lượng bị triệt tiêu.
:::

::: solution exr:wet-road
Các lực tác dụng lên ô tô là trọng lượng, phản lực pháp tuyến $F_N = mg$ và lực ma sát trượt $\mu_k mg$ hướng về phía sau. Vậy xe chậm dần với $a = \mu_k g$, và $m$ triệt tiêu. Trên đường ướt, $a = 0{,}40 \times \const{g} = \qty{3.92}{m/s^2}$. Quãng đường dừng là $v^2/(2a) = (\qty{25}{m/s})^2 / (2 \times \qty{3.92}{m/s^2}) = \qty{79.6}{m}$, và thời gian dừng là $v/a = \qty{6.37}{s}$. Trên đường khô, $a = \qty{6.87}{m/s^2}$ và quãng đường dừng là 45,5 m. Xe nặng hơn cần lực lớn hơn để dừng, nhưng nó cũng ép mạnh hơn lên mặt đường, và hai hiệu ứng này triệt tiêu nhau. Phanh chống bó cứng (ABS) giữ cho bánh xe vẫn quay, để lực ma sát vẫn là ma sát nghỉ, vốn lớn hơn ma sát trượt.
:::

::: answer exr:book-on-wall
$F \ge mg/\mu_s = \qty{19.6}{N}$.
:::

::: solution exr:book-on-wall
Các lực tác dụng lên quyển sách là trọng lượng $mg$ hướng xuống, lực đẩy $F$ hướng vào tường, phản lực pháp tuyến $F_N$ của tường hướng ra khỏi tường, và lực ma sát nghỉ $F_{f,s}$ dọc theo tường. Theo phương ngang, $F_N = F$. Theo phương thẳng đứng, $F_{f,s} = mg$, hướng lên. Quyển sách đứng yên chừng nào $F_{f,s} \le \mu_s F_N$, tức là $mg \le \mu_s F$, hay $F \ge mg/\mu_s$. Với $m = \qty{0.80}{kg}$ và $\mu_s = 0{,}40$, điều kiện này là $F \ge \qty{19.6}{N}$. Đẩy mạnh hơn làm tăng lực ma sát lớn nhất có thể có, nhưng bản thân lực ma sát vẫn bằng $mg$, vì đó là giá trị giữ được quyển sách.
:::

::: answer exr:spring-in-lift
1. 7,85 cm khi đứng yên, 9,05 cm trong thang máy. 2. $a_y = \qty{-2.31}{m/s^2}$, hướng xuống.
:::

::: solution exr:spring-in-lift
Chọn trục $y$ hướng lên. Các lực tác dụng lên vật là trọng lượng $mg$ hướng xuống và lực lò xo $kx$ hướng lên, nên $kx - mg = ma_y$ và $x = m(g + a_y)/k$.

1. Khi đứng yên, $x = \qty{2.0}{kg} \times \const{g} / \qty{250}{N/m} = \qty{7.85}{cm}$. Với $a_y = \qty{+1.5}{m/s^2}$, $x = \qty{2.0}{kg} \times \qty{11.31}{m/s^2} / \qty{250}{N/m} = \qty{9.05}{cm}$.
2. $a_y = kx/m - g = (\qty{250}{N/m} \times \qty{0.060}{m} / \qty{2.0}{kg} - \const{g}) = \qty{-2.31}{m/s^2}$. Gia tốc hướng xuống. Thang máy hoặc đi xuống và nhanh dần, hoặc đi lên và chậm dần. Lò xo không cho biết là trường hợp nào. Cái cân ở @sec:weight-and-normal-force cũng không cho biết được.
:::

::: answer exr:rope-over-bar
430 N để kéo xô lên, 89,5 N để hạ xô xuống.
:::

::: solution exr:rope-over-bar
Trọng lượng của cái xô là $\qty{20}{kg} \times \const{g} = \qty{196.2}{N}$, và góc ôm là $\pi$. Để nâng xô, đầu tự do là đầu kéo mạnh hơn, nên @eq:capstan cho $F = \qty{196.2}{N} \times e^{0{,}25\pi} = \qty{196.2}{N} \times 2{,}193 = \qty{430}{N}$, hơn hai lần trọng lượng. Để hạ xô, đầu treo xô kéo mạnh hơn, và $F = \qty{196.2}{N} \times e^{-0{,}25\pi} = \qty{89.5}{N}$, chưa tới một nửa trọng lượng. Một thanh cố định là ròng rọc tồi để nâng vật nhưng là cái phanh tốt để hạ vật.
:::

::: answer exr:parachute
1. $v_t = \qty{5.7}{m/s}$. 2. Khoảng 75 kN, và gia tốc khoảng $94\,g$ hướng lên.
:::

::: solution exr:parachute
1. Trọng lượng của chị là $\qty{80}{kg} \times \const{g} = \qty{785}{N}$. @eq:terminal-speed cho $v_t = \sqrt{2 \times \qty{785}{N} / (\qty{1.20}{kg/m^3} \times \qty{40}{m^2})} = \qty{5.7}{m/s}$.
2. Lực cản là $\tfrac12 C_\mathrm{D}\rho A v^2$, và ở $v_\text{new}$ nó bằng trọng lượng. Vậy ở tốc độ $v_\text{old}$ nó bằng $(v_\text{old}/v_\text{new})^2 = (55{,}8/5{,}72)^2 \approx 95$ lần trọng lượng, khoảng 75 kN. Khi đó hợp lực là $94\,mg$ hướng lên, và gia tốc của chị là $94\,g \approx \qty{920}{m/s^2}$, hướng lên.
3. Một gia tốc 94 $g$ sẽ làm chị bị thương và có thể xé rách tán dù. Một chiếc dù mở trong 2 đến 3 s cho chị chậm dần trong khi lực cản tăng lên, để gia tốc lớn nhất chỉ còn vài $g$.
:::

::: answer exr:raindrops
$C_\mathrm{D} = 0{,}67$; 0,51; 0,50 và 0,66 cho các giọt 1, 2, 3 và 5 mm.
:::

::: solution exr:raindrops
Ở tốc độ giới hạn $mg = \tfrac12 C_\mathrm{D}\rho A v_t^2$, với $m = \rho_\text{water}\pi d^3/6$ và $A = \pi d^2/4$. Khi đó $C_\mathrm{D} = 2mg/(\rho A v_t^2) = 4\rho_\text{water}gd/(3\rho v_t^2)$. Với bốn giọt: $C_\mathrm{D} = 0{,}67$ với 1,0 mm, 0,51 với 2,0 mm, 0,50 với 3,0 mm và 0,66 với 5,0 mm. $C_\mathrm{D}$ gần như không đổi, cỡ 0,5, từ 2 mm đến 3 mm, nơi định luật bậc hai đúng tốt. Giọt nhỏ vẫn còn gần vùng mà độ nhớt góp thêm vào lực cản. Giọt lớn bị dẹt lại khi rơi, nên diện tích của nó tăng và hình dạng không còn là quả cầu; khi đó công thức cho quả cầu cho một $C_\mathrm{D}$ lớn hơn.
:::

::: answer exr:tanh-fall
$y = (v_t^2/g)\ln\cosh(gt/v_t)$; vật bị tụt lại một đoạn $(v_t^2/g)\ln 2$.
:::

::: solution exr:tanh-fall
1. Với $z = gt/v_t$, $\dot{v} = v_t (g/v_t)(1 - \tanh^2 z) = g(1 - v^2/v_t^2)$, chính là @eq:fall-drag. Ngoài ra $v(0) = 0$.
2. $y = \int_0^t v\,\mathrm{d}t' = v_t\int_0^t \tanh(gt'/v_t)\,\mathrm{d}t' = (v_t^2/g)\ln\cosh(gt/v_t)$, vì đạo hàm của $\ln\cosh z$ là $\tanh z$, và $\ln\cosh 0 = 0$.
3. Khi $z$ lớn, $\cosh z \approx e^z/2$, nên $\ln\cosh z \approx z - \ln 2$ và $y \approx v_t t - (v_t^2/g)\ln 2$. Vật bị chậm lại một quãng $(v_t^2/g)\ln 2 = 0{,}69\,v_t^2/g$, là quãng đường mất đi trong lúc nó tăng tốc.
:::

::: answer exr:swing-ride
$r = \qty{5.87}{m}$, $v = \qty{6.35}{m/s}$, một vòng quay mất 5,81 s, và lực căng 838 N.
:::

::: solution exr:swing-ride
Ghế ở xa hơn mép đĩa một đoạn $\qty{5.0}{m} \times \sin 35° = \qty{2.87}{m}$, nên $r = \qty{3.0}{m} + \qty{2.87}{m} = \qty{5.87}{m}$. Các lực tác dụng lên người chơi và ghế là trọng lượng và lực căng dọc theo sợi xích, như với con lắc nón trên @fig:conical-pendulum. Theo phương thẳng đứng $F_T\cos 35° = mg$, và theo phương hướng vào trục $F_T\sin 35° = mv^2/r$. Tỉ số của chúng cho $\tan 35° = v^2/(gr)$, nên $v = \sqrt{gr\tan 35°} = \sqrt{\const{g} \times \qty{5.87}{m} \times 0{,}700} = \qty{6.35}{m/s}$. Một vòng quay mất $2\pi r/v = \qty{5.81}{s}$, khoảng 10 vòng mỗi phút. Lực căng là $F_T = mg/\cos 35° = \qty{70}{kg} \times \const{g} / 0{,}819 = \qty{838}{N}$, gấp 1,22 lần trọng lượng. Công thức $T = 2\pi\sqrt{L\cos\alpha/g}$ của @eq:conical-pendulum không đúng ở đây, vì sợi xích treo ở một điểm cách trục 3,0 m, chứ không treo trên trục.
:::


::: answer exr:filter-steps
1. Các giá trị tính theo bước là $v = 0{,}490;\ 0{,}884;\ 1{,}058;\ \qty{1.095}{m/s}$ và $y = 0;\ 0{,}025;\ 0{,}069;\ \qty{0.122}{m}$.
2. Các giá trị chính xác là $v = 0{,}460;\ 0{,}784;\ 0{,}958;\ \qty{1.040}{m/s}$ và $y = 0{,}012;\ 0{,}044;\ 0{,}088;\ \qty{0.138}{m}$. Giá trị $v$ tính theo bước quá lớn, còn giá trị $y$ tính theo bước quá nhỏ.
3. Các bước cho 1,908 s so với giá trị chính xác 1,896 s, sai số 0,012 s. Với $\Delta t = \qty{0.025}{s}$ các bước cho 1,901 s: sai số giảm một nửa.
:::

::: solution exr:filter-steps
1. Mỗi bước dùng các giá trị ở đầu bước. Tại $t = 0$, $v = 0$, nên $v_1 = g\Delta t = \const{g} \times \qty{0.05}{s} = \qty{0.4905}{m/s}$ và $y_1 = 0$. Sau đó $v_2 = \qty{0.4905}{m/s} + \const{g} \times (1 - 0{,}4905^2/1{,}10^2) \times \qty{0.05}{s} = \qty{0.8835}{m/s}$ và $y_2 = \qty{0.4905}{m/s} \times \qty{0.05}{s} = \qty{0.0245}{m}$. Tương tự, $v_3 = \qty{1.0576}{m/s}$, $y_3 = \qty{0.0687}{m}$, $v_4 = \qty{1.0947}{m/s}$ và $y_4 = \qty{0.1216}{m}$.
2. Với $v_t/g = \qty{0.1121}{s}$, @eq:fall-tanh cho $v = 0{,}4604$; $0{,}7835$; $0{,}9582$ và $\qty{1.0396}{m/s}$. Quãng đường là $y = 0{,}0119$; $0{,}0437$; $0{,}0877$ và $\qty{0.1379}{m}$. Giá trị $v$ tính theo bước quá lớn, vì mỗi bước dùng gia tốc ở đầu bước, mà gia tốc giảm trong suốt bước. Giá trị $y$ tính theo bước quá nhỏ, vì mỗi bước dùng tốc độ ở đầu bước, mà tốc độ tăng trong suốt bước.
3. Các bước vượt qua 2,0 m trong khoảng từ 1,90 s đến 1,95 s. Nội suy tuyến tính giữa hai bước cho 1,908 s. Thời gian chính xác là $t = (v_t/g)\,\mathrm{arccosh}\,e^{gh/v_t^2} = \qty{1.896}{s}$. Sai số là 0,012 s, dưới 1 phần trăm, vì tờ lọc rơi với $v_t$ trong phần lớn thời gian. Với $\Delta t = \qty{0.025}{s}$, thời gian là 1,901 s, sai số 0,005 s. Với $\Delta t = \qty{0.01}{s}$, thời gian là 1,898 s. Sai số gần như tỉ lệ với $\Delta t$, như với mọi phương pháp thuộc loại này.
:::


::: answer exr:ice-slope
1. $\mu_s \ge \tan 15° = 0{,}27$.
2. Không. Ngay cả giá trị $\mu_s$ cao nhất của băng, khoảng 0,2, cũng nhỏ hơn 0,27, nên xe trượt.
3. 2,9° với $\mu_s = 0{,}05$; 5,7° với 0,10 và 11,3° với 0,20.
4. Không. Trong lúc trượt, lực ma sát là $\mu_k F_N$ với $\mu_k < \mu_s < \tan 15°$, nên xe tăng tốc xuống dốc.
:::

::: solution exr:ice-slope
1. Ba lực tác dụng lên xe: trọng lượng $\mathbf{F}_g$, phản lực pháp tuyến $\mathbf{F}_N$ của mặt đường, hướng ra khỏi mặt đường, và lực ma sát nghỉ hướng lên dọc dốc. Theo phương vuông góc với mặt dốc, $F_N = mg\cos 15°$. Dọc theo mặt dốc, xe đứng yên khi $mg\sin 15° = F_{f,s} \le \mu_s mg\cos 15°$. Khối lượng triệt tiêu, và $\mu_s \ge \tan 15° = 0{,}268$. Đây là góc nghỉ của @eq:repose.
2. Giá trị cao nhất với băng là khoảng 0,2, dưới 0,268. Vì thế con phố không thể giữ xe trên bất kì loại băng nào, và xe trượt xuống dốc.
3. Độ dốc lớn nhất là $\theta = \arctan\mu_s$: $\arctan 0{,}05 = 2{,}9°$, $\arctan 0{,}10 = 5{,}7°$ và $\arctan 0{,}20 = 11{,}3°$. Trên băng ướt, ngay cả một con dốc 3° cũng có thể quá dốc.
4. Khi xe đã trượt, lực ma sát trượt tác dụng. Với lốp xe trên băng, $\mu_k$ nhỏ hơn $\mu_s$, mà $\mu_s$ nhỏ hơn 0,268. Hợp lực hướng xuống dốc là $mg(\sin 15° - \mu_k\cos 15°) > 0$, nên xe tăng tốc. Với $\mu_k = 0{,}10$, gia tốc là $\const{g} \times (0{,}259 - 0{,}10 \times 0{,}966) = \qty{1.6}{m/s^2}$. Xe chỉ chậm dần ở chỗ mặt dốc thoải hơn $\arctan\mu_k$.
:::


::: answer exr:lab-mu
1. $\bar\theta_s = 24{,}6°$, $\sigma = 1{,}2°$, sai số chuẩn $0{,}4°$; $\mu_s = 0{,}458 \pm 0{,}008$, nên $\mu_s = 0{,}46 \pm 0{,}01$.
2. Nó đứng yên, vì $\tan 22° = 0{,}40 < 0{,}46$. Sau cú đẩy nó tăng tốc, vì $0{,}40 > \mu_k$.
3. Không. $\tan 20° = 0{,}364$ nằm trong phạm vi một độ bất định của $\mu_k = 0{,}355 \pm 0{,}016$.
:::

::: solution exr:lab-mu
1. Tổng của mười góc là 246,1°, nên $\bar\theta_s = 24{,}61°$. Tổng bình phương các độ lệch khỏi giá trị trung bình là 13,41, nên $\sigma = \sqrt{13{,}41/9} = 1{,}22°$. Sai số chuẩn là $\sigma/\sqrt{10} = 0{,}39°$. Theo @eq:repose, $\mu_s = \tan 24{,}61° = 0{,}458$. Độ bất định là $0{,}39° \times (\pi/180)/\cos^2 24{,}61° = 0{,}0068/0{,}826 = 0{,}008$. Vậy $\mu_s = 0{,}46 \pm 0{,}01$.
2. Khi đứng yên, điện thoại ở lại chỗ cũ nếu $\tan\theta \le \mu_s$. Ở đây $\tan 22° = 0{,}404$, thấp hơn hẳn $0{,}46$, nên nó đứng yên. Khi đã trượt, gia tốc xuống dọc tấm ván là $g(\sin 22° - \mu_k\cos 22°) = \const{g} \times (0{,}375 - 0{,}355 \times 0{,}927) = \qty{0.45}{m/s^2}$. Giá trị này dương, nên điện thoại tăng tốc và trượt đến cuối tấm ván.
3. Ở 20°, gia tốc là $\const{g} \times (0{,}342 - \mu_k \times 0{,}940)$. Với $\mu_k = 0{,}355$, nó bằng $\qty{+0.08}{m/s^2}$, nên điện thoại tăng tốc chậm. Nhưng $\tan 20° = 0{,}364$ nằm trong độ bất định của $\mu_k$. Với $\mu_k = 0{,}371$, gia tốc là $\qty{-0.06}{m/s^2}$, và điện thoại dừng lại. Bản ghi không thể quyết định. Để quyết định, hãy đo $\mu_k$ chính xác hơn, hoặc làm phép thử trực tiếp ở 20°.
:::

::: answer exr:sledge-up-slope
Góc tốt nhất là góc của @eq:sledge-best; 80,1 N khi kéo dọc mặt dốc, 79,7 N khi kéo ở góc 5,7°.
:::

::: hint exr:sledge-up-slope
Chọn trục $x$ hướng lên dọc mặt nghiêng và trục $y$ hướng ra khỏi mặt nghiêng. Sợi dây cho thành phần $F_T\cos\phi$ theo trục $x$ và $F_T\sin\phi$ theo trục $y$. Khi đó $F_N = mg\cos\theta - F_T\sin\phi$, và điều kiện để tốc độ không đổi là $F_T\cos\phi = mg\sin\theta + \mu_k F_N$. Giải ra $F_T$; tử số không phụ thuộc vào $\phi$, nên góc tốt nhất là góc của @eq:sledge-best. Với các số liệu đã cho, lực kéo khi dây dọc theo mặt nghiêng là 80,1 N, và lực kéo khi dây chếch 5,7° là 79,7 N.
:::

::: answer exr:throw-up-drag
$t_\text{up} = \qty{1.80}{s}$, $h = \qty{16.9}{m}$, tốc độ cuối 16,6 m/s.
:::

::: hint exr:throw-up-drag
Khi đi lên, cả trọng lượng và lực cản đều hướng xuống, nên $m\dot{v} = -mg - Bv^2$ với $B = mg/v_t^2$. Tách biến và dùng $\int \mathrm{d}u/(1 + u^2) = \arctan u$. Để tìm độ cao, viết $\dot{v} = v\,\mathrm{d}v/\mathrm{d}y$ rồi lấy tích phân $v\,\mathrm{d}v/(1 + v^2/v_t^2) = -g\,\mathrm{d}y$. Khi đi xuống, dùng @eq:fall-drag theo cùng cách, và dùng độ cao $h$ của ý 1. Kết quả số: $t_\text{up} = \qty{1.80}{s}$, $h = \qty{16.9}{m}$ và tốc độ cuối 16,6 m/s, so với 2,04 s, 20,4 m và 20 m/s khi không có lực cản.
:::

::: answer exr:heavy-rope-capstan
1. Cân bằng lực của một đoạn dây theo phương vuông góc với thanh và dọc theo thanh cho phương trình.
2. $F_T = C e^{\mu\phi} + \lambda gR\,\big[(1 - \mu^2)\cos\phi + 2\mu\sin\phi\big]/(1 + \mu^2)$, và từ đó suy ra kết quả.
3. Với $\mu = 0$, $L_2 = L_1$. Với $R \to 0$, $L_2 = L_1 e^{\mu\pi}$, tức là @eq:capstan.
4. $k = \qty{0.0275}{m}$ và $L_2 = \qty{2.66}{m}$, so với $L_1 e^{0{,}30\pi} = \qty{2.57}{m}$.
:::

::: hint exr:heavy-rope-capstan
Đặt đoạn dây tại điểm $R(\sin\phi, \cos\phi)$. Trọng lượng của nó là $\lambda gR\,\mathrm{d}\phi$, hướng xuống. Theo phương hướng ra khỏi thanh, phản lực pháp tuyến $\mathrm{d}F_N$ cân bằng với lực kéo $F_T\,\mathrm{d}\phi$ của hai lực căng và với thành phần $\lambda gR\cos\phi\,\mathrm{d}\phi$ của trọng lượng ép vào thanh. Dọc theo sợi dây, $\mathrm{d}F_T$ và thành phần $\lambda gR\sin\phi\,\mathrm{d}\phi$ của trọng lượng hướng sang phải được cân bằng bởi lực ma sát lớn nhất, $\mu\,\mathrm{d}F_N$, hướng sang trái. Với ý 2, thử $F_T = A\cos\phi + B\sin\phi$ để tìm một nghiệm riêng. Bạn được $A = \lambda gR(1 - \mu^2)/(1 + \mu^2)$ và $B = \lambda g k$, và $C$ suy ra từ lực căng tại $\phi = -\pi/2$. Hãy kiểm tra thêm rằng $\mathrm{d}F_N/\mathrm{d}\phi = F_T + \lambda gR\cos\phi$ luôn dương, để sợi dây ép lên thanh ở mọi chỗ. Với ý 4, $e^{0{,}30\pi} = 2{,}566$, nên $L_2 = \qty{1.0275}{m} \times 2{,}566 + \qty{0.0275}{m} = \qty{2.664}{m}$. Phần dây trên thanh thêm khoảng 0,10 m, tức là 4 phần trăm.
:::

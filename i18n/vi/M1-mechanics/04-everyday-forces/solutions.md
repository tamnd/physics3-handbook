---
title: Lời giải
source: content/M1-mechanics/04-everyday-forces/solutions.md
source_hash: "a9cfd3e6"
translator: agent:m1ch04
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:weight-and-normal-force
1. Cái hộp đứng yên, nên tổng các lực tác dụng lên nó bằng không: $F_N = mg + 15\ \mathrm{N} = 2{,}0 \times 9{,}81\ \mathrm{N} + 15\ \mathrm{N} = 34{,}6\ \mathrm{N}$, hướng lên.
2. Chọn trục $y$ hướng lên. Thang máy đi xuống và nhanh dần, nên $a_y = -2{,}0\ \mathrm{m/s^2}$. Theo @eq:apparent-weight, $F_N = m(g + a_y) = 60 \times (9{,}81 - 2{,}0)\ \mathrm{N} = 468{,}6\ \mathrm{N}$. Cân chia cho $g$ và chỉ $468{,}6 / 9{,}81 = 47{,}8\ \mathrm{kg}$.
3. Lực đi cặp với trọng lượng là lực hút của quyển sách lên Trái Đất, hướng lên, đặt vào Trái Đất. Lực đi cặp với phản lực pháp tuyến là lực ép của quyển sách lên mặt bàn, hướng xuống, đặt vào mặt bàn.
4. Không. Từ $33\ \mathrm{kg} \times g = 30\ \mathrm{kg} \times (g + a_y)$ ta được $a_y = +0{,}10\,g = +0{,}981\ \mathrm{m/s^2}$: gia tốc hướng lên. Thang máy hoặc đi lên và nhanh dần, hoặc đi xuống và chậm dần. Cân đo gia tốc, không đo vận tốc.
:::

::: answer chk:friction
1. Lực ma sát nghỉ lớn nhất là $\mu_s F_N = 0{,}50 \times 20 \times 9{,}81\ \mathrm{N} = 98{,}1\ \mathrm{N}$. Lực đẩy 60 N nhỏ hơn, nên cái hộp không chuyển động, và lực ma sát bằng 60 N, ngược chiều lực đẩy.
2. Bây giờ lực đẩy lớn hơn 98,1 N, nên cái hộp trượt. Lực ma sát là $f_k = \mu_k F_N = 0{,}40 \times 196{,}2\ \mathrm{N} = 78{,}5\ \mathrm{N}$, và $a = (120 - 78{,}5)\ \mathrm{N} / 20\ \mathrm{kg} = 2{,}08\ \mathrm{m/s^2}$.
3. Theo @eq:repose, $\mu_s = \tan 17° = 0{,}31$.
4. Hướng về phía trước, cùng chiều chuyển động. Các bánh chủ động đẩy mặt đường về phía sau; mặt đường đẩy các bánh về phía trước bằng lực ma sát nghỉ. Đây là lực làm xe tăng tốc.
:::

::: answer chk:slopes
1. $a = g\sin 20° = 9{,}81 \times 0{,}342\ \mathrm{m/s^2} = 3{,}36\ \mathrm{m/s^2}$, hướng xuống dọc mặt nghiêng.
2. Theo @eq:slope-friction, $a = 9{,}81 \times (0{,}342 - 0{,}20 \times 0{,}940)\ \mathrm{m/s^2} = 1{,}51\ \mathrm{m/s^2}$.
3. Không khối nào. Trong @eq:slope-friction khối lượng triệt tiêu, nên hai khối có cùng gia tốc.
4. $\mu_s \ge \tan 12° = 0{,}21$. Trọng lượng, phản lực pháp tuyến và lực ma sát lớn nhất đều tỉ lệ với $m$, nên $m$ triệt tiêu khỏi điều kiện $mg\sin\theta \le \mu_s mg\cos\theta$.
:::

## Bài tập

::: solution exr:box-at-rest
Các lực tác dụng lên cái hộp là trọng lượng hướng xuống, phản lực pháp tuyến hướng lên, lực đẩy sang phải và lực ma sát sang trái. Theo phương thẳng đứng, $F_N = mg = 25 \times 9{,}81\ \mathrm{N} = 245{,}3\ \mathrm{N}$.

1. Lực ma sát nghỉ lớn nhất là $\mu_s F_N = 0{,}45 \times 245{,}3\ \mathrm{N} = 110{,}4\ \mathrm{N}$. Lực đẩy 80 N nhỏ hơn, nên cái hộp vẫn đứng yên, và lực ma sát bằng 80 N, hướng sang trái.
2. 150 N lớn hơn 110,4 N, nên cái hộp trượt. Lực ma sát là $f_k = 0{,}30 \times 245{,}3\ \mathrm{N} = 73{,}6\ \mathrm{N}$, và $a = (150 - 73{,}6)\ \mathrm{N} / 25\ \mathrm{kg} = 3{,}06\ \mathrm{m/s^2}$.
:::

::: solution exr:slope-30
Chọn trục $x$ hướng xuống dọc mặt nghiêng. Như ở @eq:slope-friction, $a = g(\sin 30° - \mu_k\cos 30°) = 9{,}81 \times (0{,}500 - 0{,}25 \times 0{,}866)\ \mathrm{m/s^2} = 2{,}78\ \mathrm{m/s^2}$. Sau 2,0 s, tốc độ là $at = 5{,}56\ \mathrm{m/s}$ và quãng đường là $\tfrac12 at^2 = 5{,}56\ \mathrm{m}$.
:::

::: solution exr:sand-pile
Sườn đống cát cao lên 0,30 m trên bán kính 0,45 m, nên $\tan\theta_r = 0{,}30 / 0{,}45 = 0{,}67$ và $\theta_r = 34°$. Theo @eq:repose, $\mu_s \approx 0{,}67$. Đây chỉ là ước lượng. Sườn của một đống cát thật không phải là đường thẳng, và khó đo chiều cao cũng như đáy chính xác hơn vài xentimét. Các hạt cát cũng lăn chứ không chỉ trượt.
:::

::: solution exr:lift-reading
Cân chỉ $F_N / g$. Vậy $F_N = 61\ \mathrm{kg} \times g$, và theo @eq:apparent-weight, $a_y = (61/55 - 1)\,g = 1{,}07\ \mathrm{m/s^2}$, hướng lên. Gia tốc hướng lên. Lúc bắt đầu chuyến đi, thang máy nhanh dần, nên nó đang đi lên. Một thang máy đang đi xuống chỉ có gia tốc hướng lên khi nó chậm dần, lúc cuối chuyến đi.
:::

::: solution exr:hold-on-slope
Chọn trục $x$ hướng lên dọc mặt nghiêng. Các lực là trọng lượng, phản lực pháp tuyến $F_N = mg\cos 35° = 32{,}14\ \mathrm{N}$, lực đẩy $F$ hướng lên dọc mặt nghiêng và lực ma sát nghỉ. Thành phần trọng lượng hướng xuống dọc mặt nghiêng là $mg\sin 35° = 22{,}51\ \mathrm{N}$, và lực ma sát lớn nhất là $\mu_s F_N = 9{,}64\ \mathrm{N}$.

Với lực đẩy nhỏ nhất, khối gỗ sắp trượt xuống, nên lực ma sát hướng lên dọc mặt nghiêng và đạt giá trị giới hạn: $F + 9{,}64\ \mathrm{N} = 22{,}51\ \mathrm{N}$, và $F = 12{,}9\ \mathrm{N}$. Với lực đẩy lớn nhất, khối gỗ sắp trượt lên, nên lực ma sát hướng xuống dọc mặt nghiêng và đạt giá trị giới hạn: $F = 22{,}51\ \mathrm{N} + 9{,}64\ \mathrm{N} = 32{,}2\ \mathrm{N}$. Với mỗi lực đẩy nằm giữa hai giá trị này, lực ma sát nghỉ tự lấy độ lớn và chiều cần thiết để giữ khối gỗ.
:::

::: solution exr:wet-road
Các lực tác dụng lên ô tô là trọng lượng, phản lực pháp tuyến $F_N = mg$ và lực ma sát trượt $\mu_k mg$ hướng về phía sau. Vậy xe chậm dần với $a = \mu_k g$, và $m$ triệt tiêu. Trên đường ướt, $a = 0{,}40 \times 9{,}81\ \mathrm{m/s^2} = 3{,}92\ \mathrm{m/s^2}$. Quãng đường dừng là $v^2/(2a) = (25\ \mathrm{m/s})^2 / (2 \times 3{,}92\ \mathrm{m/s^2}) = 79{,}6\ \mathrm{m}$, và thời gian dừng là $v/a = 6{,}37\ \mathrm{s}$. Trên đường khô, $a = 6{,}87\ \mathrm{m/s^2}$ và quãng đường dừng là 45,5 m. Xe nặng hơn cần lực lớn hơn để dừng, nhưng nó cũng ép mạnh hơn lên mặt đường, và hai hiệu ứng này triệt tiêu nhau. Phanh chống bó cứng (ABS) giữ cho bánh xe vẫn quay, để lực ma sát vẫn là ma sát nghỉ, vốn lớn hơn ma sát trượt.
:::

::: solution exr:book-on-wall
Các lực tác dụng lên quyển sách là trọng lượng $mg$ hướng xuống, lực đẩy $F$ hướng vào tường, phản lực pháp tuyến $F_N$ của tường hướng ra khỏi tường, và lực ma sát nghỉ $f_s$ dọc theo tường. Theo phương ngang, $F_N = F$. Theo phương thẳng đứng, $f_s = mg$, hướng lên. Quyển sách đứng yên chừng nào $f_s \le \mu_s F_N$, tức là $mg \le \mu_s F$, hay $F \ge mg/\mu_s$. Với $m = 0{,}80\ \mathrm{kg}$ và $\mu_s = 0{,}40$, điều kiện này là $F \ge 19{,}6\ \mathrm{N}$. Đẩy mạnh hơn làm tăng lực ma sát lớn nhất có thể có, nhưng bản thân lực ma sát vẫn bằng $mg$, vì đó là giá trị giữ được quyển sách.
:::

::: hint exr:sledge-up-slope
Chọn trục $x$ hướng lên dọc mặt nghiêng và trục $y$ hướng ra khỏi mặt nghiêng. Sợi dây cho thành phần $F_T\cos\phi$ theo trục $x$ và $F_T\sin\phi$ theo trục $y$. Khi đó $F_N = mg\cos\theta - F_T\sin\phi$, và điều kiện để tốc độ không đổi là $F_T\cos\phi = mg\sin\theta + \mu_k F_N$. Giải ra $F_T$; tử số không phụ thuộc vào $\phi$, nên góc tốt nhất là góc của @eq:sledge-best. Với các số liệu đã cho, lực kéo khi dây dọc theo mặt nghiêng là 80,1 N, và lực kéo khi dây chếch 5,7° là 79,7 N.
:::

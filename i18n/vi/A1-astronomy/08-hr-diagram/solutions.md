---
title: Lời giải
source: content/A1-astronomy/08-hr-diagram/solutions.md
source_hash: "19fa2209"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hrd-ready
1. P sáng hơn. Năm cấp sao ứng với thừa số $10^{0{,}4 \times 5} = 100$ về thông lượng.
2. $M_V = 5{,}0 - 5 \log_{10}(\qty{100}{pc}/\qty{10}{pc}) = 0{,}0$.
3. $\lambda_\mathrm{max} = \const{b} / \qty{6000}{K} = \qty{483}{nm}$, ở vùng lam lục.
4. $\qty{13.6}{eV} \times (1 - 1/4) = \qty{10.2}{eV}$ để nâng nó lên $n = 2$, và $\qty{13.6}{eV}$ để bứt nó ra.
5. Ở cùng bán kính, $L \propto T_\mathrm{eff}^4$, nên gấp $2^4 = 16$ lần.
:::

::: answer chk:hrd-colour-temperature
1. P nóng hơn, vì $B - V$ của nó nhỏ hơn. Q phát nhiều ánh sáng trong $V$ hơn cho mỗi đơn vị trong $B$: nó là sao đỏ hơn.
2. Thông lượng của nó giảm 4 lần, nên $m_V$ tăng $2{,}5 \log_{10} 4 = 1{,}51$. Cả hai dải giảm cùng một tỉ lệ, nên $B - V$ không đổi.
3. Ánh sáng của nó đạt đỉnh ở $b/T = \qty{72}{nm}$, nên cả hai dải nằm xa về phía bước sóng dài của đỉnh. Ở đó hình dạng đường cong Planck hầu như không đổi theo nhiệt độ, và $B - V$ chỉ đổi vài phần trăm đơn vị qua hàng nghìn kelvin.
4. $M_\mathrm{bol} = 1{,}0 - 2{,}0 = -1{,}0$, và $L/L_\odot = 10^{-0{,}4\,(-1{,}0 - 4{,}74)} = 10^{2{,}30} = 200$.
:::

::: answer chk:hrd-spectral-classes
1. B5, A0, F2, G8, K2, M5.
2. Ở $\qty{30000}{K}$ gần như toàn bộ hiđrô bị ion hoá, và một ion không có electron để hấp thụ vạch Balmer. Ở $\qty{4000}{K}$ hiđrô trung hoà, nhưng gần như không nguyên tử nào có electron ở $n = 2$.
3. Loại O. Chỉ các sao nóng nhất mới nâng được electron của $\text{He}^+$ lên mức hấp thụ vạch ấy.
4. Sao khổng lồ K0 III lớn hơn. Chất khí của nó loãng hơn và các nguyên tử ít va chạm hơn, nên nó có vạch hẹp hơn.
:::

::: answer chk:hrd-the-diagram
1. Một sao lạnh, có độ trưng lớn nằm ở phía trên bên phải, giữa các sao khổng lồ. Một sao nóng, mờ nằm ở phía dưới bên trái, giữa các sao lùn trắng.
2. Một sao có độ trưng lớn trông sáng từ xa, nên nó được thấy từ một thể tích lớn hơn nhiều so với một sao mờ. Vì vậy danh sách các sao sáng nhất gom các sao có độ trưng lớn của một thể tích khổng lồ.
3. Ở cùng nhiệt độ, $R \propto \sqrt{L}$, nên gấp $\sqrt{400} = 20$ lần.
4. $R/R_\odot = \sqrt{4 \times 10^{-4}} \times (5772/11544)^2 = 0{,}02 \times 0{,}25 = 0{,}005$, khoảng $\qty{3500}{km}$. Nó nóng và mờ, nằm ở phía dưới bên trái, giữa các sao lùn trắng.
:::

## Bài tập

::: answer exr:hrd-two-colours
(a) Sao có $B - V = 0{,}30$. (b) $\qty{7460}{K}$ và $\qty{5280}{K}$. (c) Loại F và G, sao thứ nhất gần ranh giới với A và sao thứ hai gần ranh giới với K.
:::

::: solution exr:hrd-two-colours
(a) $B - V$ nhỏ hơn nghĩa là nhiều ánh sáng lam hơn, nên sao có 0,30 nóng hơn. (b) Với $B - V = 0{,}30$, $0{,}92 \times 0{,}30 = 0{,}276$, và
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{1.976} + \frac{1}{0.896} \right) = \qty{4600}{K} \times (0.5061 + 1.1161) = \qty{7460}{K} . $$
Với $B - V = 0{,}80$, $0{,}92 \times 0{,}80 = 0{,}736$, và
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{2.436} + \frac{1}{1.356} \right) = \qty{4600}{K} \times (0.4105 + 0.7375) = \qty{5280}{K} . $$
(c) Theo bảng, F đi từ 6000 đến $\qty{7500}{K}$ và G từ 5200 đến $\qty{6000}{K}$. Sao thứ nhất là một sao F sớm, sao thứ hai là một sao G muộn. Công thức khớp chỉ đúng tới vài phần trăm, nên sao thứ nhất cũng có thể là một sao A muộn.
:::

::: answer exr:hrd-bv-limit
(a) 0,60, $-0{,}27$ và $-0{,}37$. (b) 0,10 khi nhiệt độ tăng 3,3 lần, và 0,22 khi nhiệt độ tăng 1,2 lần. (c) Cả hai dải nằm về phía bước sóng dài của đỉnh, nơi hình dạng đường cong không còn thay đổi.
:::

::: solution exr:hrd-bv-limit
(a) Đường cong chỉ 0,60 ở $\qty{5772}{K}$, $-0{,}27$ ở $\qty{30000}{K}$ và $-0{,}37$ ở $\qty{100000}{K}$. (b) Từ $\qty{30000}{K}$ đến $\qty{100000}{K}$, nhiệt độ tăng 3,3 lần, $B - V$ chỉ giảm 0,10. Từ $\qty{5000}{K}$ đến $\qty{6000}{K}$, nhiệt độ tăng 1,2 lần, nó giảm từ 0,78 xuống 0,56, tức 0,22. Chỉ số màu là một nhiệt kế tốt cho các sao lạnh và ấm, và là một nhiệt kế kém cho các sao nóng nhất. Một sai số nhỏ về $B - V$, hay một chút bụi, làm nhiệt độ của một sao nóng lệch đi hàng nghìn kelvin. (c) Theo định luật Wien, đỉnh nằm ở $b/T = \qty{97}{nm}$ với $\qty{30000}{K}$ và $\qty{29}{nm}$ với $\qty{100000}{K}$. Các dải $B$ và $V$, gần 440 và $\qty{550}{nm}$, nằm xa về phía bước sóng dài của cả hai đỉnh. Ở đó đường cong Planck có cùng hình dạng ở mọi nhiệt độ, và chỉ độ cao của nó tăng lên. Khi đó tỉ số thông lượng trong hai dải tiến tới một giá trị cố định, là đường nét đứt ở $-0{,}41$.
:::

::: answer exr:hrd-bolometric
(a) P: $M_\mathrm{bol} = -4{,}5$ và $L = 5{,}0 \times 10^3 L_\odot$. Q: $M_\mathrm{bol} = 7{,}8$ và $L = 0{,}060\,L_\odot$. (b) Nhỏ hơn 10 lần với P và 3,0 lần với Q.
:::

::: solution exr:hrd-bolometric
(a) Với P, $M_\mathrm{bol} = -2{,}0 - 2{,}5 = -4{,}5$ và
$$ \frac{L}{L_\odot} = 10^{-0.4\,(-4.5 - 4.74)} = 10^{3.70} = 5.0 \times 10^3 . $$
Với Q, $M_\mathrm{bol} = 9{,}0 - 1{,}2 = 7{,}8$ và $L/L_\odot = 10^{-0{,}4\,(7{,}8 - 4{,}74)} = 10^{-1{,}22} = 0{,}060$. (b) Dùng $M_V$ làm cấp sao lớn hơn đúng $-BC_V$. Khi đó độ trưng thấp đi $10^{-0{,}4\,BC_V}$ lần: $10^{1{,}0} = 10$ với P và $10^{0{,}48} = 3{,}0$ với Q. Cả hai sao phát nhiều ánh sáng ra ngoài dải $V$, sao nóng ở vùng tử ngoại và sao lạnh ở vùng hồng ngoại.
:::

::: answer exr:hrd-four-spectra
(a) 3, 2, 1, 4. (b) Sao 3 là một sao O, sao 2 là một sao A, sao 1 là một sao K và sao 4 là một sao M. Hình được vẽ cho O7, A2, K0 và M4.
:::

::: solution exr:hrd-four-spectra
Chỉ có sao 3 cho thấy vạch heli ion hoá ở $\qty{468.6}{nm}$ và các vạch heli trung hoà, với các vạch hiđrô mảnh. Nó nóng nhất, thuộc loại O. Sao 2 có các vạch Balmer rộng nhất và chỉ có các vạch canxi mảnh, nên nó là một sao A. Sao 1 không có vạch Balmer, có các vạch H và K rộng của canxi ion hoá, và một vạch của canxi trung hoà. Nó lạnh hơn Mặt Trời, là một sao K. Ở sao 4, vạch canxi trung hoà rộng nhất, canxi ion hoá yếu hơn và không có hiđrô. Nó lạnh nhất, là một sao M. Thứ tự từ nóng đến lạnh là 3, 2, 1, 4.
:::

::: answer exr:hrd-hot-hydrogen
(a) $2{,}7 \times 10^{-3}$ ở $\qty{20000}{K}$ và $5{,}0 \times 10^{-6}$ ở $\qty{9700}{K}$, gấp khoảng 540 lần. (b) Ở $\qty{20000}{K}$ gần như toàn bộ hiđrô bị ion hoá.
:::

::: solution exr:hrd-hot-hydrogen
(a) $k_\mathrm{B} T = \qty{1.723}{eV}$ ở $\qty{20000}{K}$, nên $\Delta E / k_\mathrm{B} T = 5{,}918$ và $e^{-5{,}918} = 2{,}69 \times 10^{-3}$. Ở $\qty{9700}{K}$, $k_\mathrm{B} T = \qty{0.8359}{eV}$, $\Delta E / k_\mathrm{B} T = 12{,}20$ và $e^{-12{,}20} = 5{,}0 \times 10^{-6}$. Thừa số ở sao B lớn hơn 540 lần. (b) Thừa số chỉ đếm các nguyên tử trung hoà. Các va chạm trong một chất khí $\qty{20000}{K}$ bứt electron khỏi gần như mọi nguyên tử hiđrô, vì $\qty{13.6}{eV}$ chỉ bằng 8 lần $k_\mathrm{B} T$. Vậy còn lại ít nguyên tử trung hoà, và ở sao B có ít nguyên tử hấp thụ hơn ở sao A0, như trong @fig:hrd-line-strength.
:::

::: answer exr:hrd-two-k0
(a) 120 lần. (b) 11 lần. (c) Sao khổng lồ.
:::

::: solution exr:hrd-two-k0
(a) Cùng một hiệu chỉnh toàn phần làm tỉ số của $L$ bằng tỉ số trong $V$: $10^{0{,}4 \times (5{,}9 - 0{,}7)} = 10^{2{,}08} = 120$. (b) Ở cùng nhiệt độ $R \propto \sqrt{L}$, nên $\sqrt{120} = 11$. (c) Sao khổng lồ trải khối lượng của nó trên một thể tích lớn hơn. Khí ở bề mặt có áp suất thấp hơn, các nguyên tử ít va chạm hơn, và vạch của nó hẹp hơn.
:::

::: answer exr:hrd-five-stars
(a) A là sao lùn trắng, B sao khổng lồ, C sao siêu khổng lồ, D và E thuộc dãy chính. (b) A $0{,}0026$, B 36, C 1200, D 1,0 và E $0{,}23\,R_\odot$. (c) D có bán kính gần bằng Mặt Trời. C sẽ vươn quá quỹ đạo của Trái Đất.
:::

::: solution exr:hrd-five-stars
(a) A nóng và mờ, nằm xa bên dưới dãy chính, nên là một sao lùn trắng. B nằm phía trên dãy chính ở nhiệt độ thấp, giữa các sao khổng lồ. C ở gần góc trên bên phải, là một sao siêu khổng lồ. D và E nằm trên dãy chính. (b) Theo @eq:hrd-radius: A, $\sqrt{0{,}001} \times (5772/20000)^2 = 0{,}0316 \times 0{,}0833 = 0{,}0026$; B, $\sqrt{300} \times (5772/4000)^2 = 17{,}3 \times 2{,}08 = 36$; C, $\sqrt{2 \times 10^5} \times (5772/3500)^2 = 447 \times 2{,}72 = 1200$; D, $\sqrt{1{,}2} \times (5772/6000)^2 = 1{,}10 \times 0{,}925 = 1{,}0$; E, $\sqrt{0{,}005} \times (5772/3200)^2 = 0{,}0707 \times 3{,}25 = 0{,}23$. (c) D là một ngôi sao giống Mặt Trời. C có $1200\,R_\odot$, và một bán kính Mặt Trời bằng $0{,}004651$ au, nên C vươn tới $\qty{5.6}{au}$, vượt cả quỹ đạo của Sao Mộc.
:::

::: answer exr:hrd-how-far
(a) $\qty{5.5}{pc}$, $\qty{17}{pc}$ và $\qty{3800}{pc}$. (b) Khoảng $3 \times 10^8$. (c) Các sao gần là một cuộc điều tra toàn bộ một thể tích nhỏ; các sao sáng đến từ một thể tích lớn hơn hàng trăm triệu lần.
:::

::: solution exr:hrd-how-far
(a) Từ @eq:dst-distance-modulus, $d = \qty{10}{pc} \times 10^{(m - M)/5}$. Với sao lùn K5, $10^{(6 - 7{,}3)/5} = 10^{-0{,}26}$, nên $d = \qty{5.5}{pc}$. Với Mặt Trời, $10^{1{,}19/5} = 1{,}73$, nên $\qty{17}{pc}$. Với Rigel, $10^{12{,}9/5} = 380$, nên $\qty{3800}{pc}$. (b) Thể tích tỉ lệ với $d^3$: $(3800/5{,}5)^3 = 3{,}3 \times 10^8$. (c) Mắt chỉ thấy một sao lùn K5 trong một quả cầu nhỏ quanh Mặt Trời, nhưng thấy một ngôi sao như Rigel trên phần lớn Thiên Hà. Vậy các sao sáng nhất trên bầu trời phần lớn là những sao hiếm, có độ trưng lớn, còn một cuộc điều tra một thể tích nhỏ thấy các sao lùn mờ (@fig:hrd-russell). Bụi trong mặt phẳng Thiên Hà làm mờ các sao ở xa hàng nghìn parsec, nên tầm nhìn thật tới Rigel ngắn hơn.
:::

::: answer exr:hrd-equal-radius
(a) $4^4 = 256$. (b) Xem lời giải. (c) 4.
:::

::: solution exr:hrd-equal-radius
(a) Ở cùng bán kính $L \propto T_\mathrm{eff}^4$, nên sao nóng hơn có độ trưng lớn hơn $(12000/3000)^4 = 256$ lần. (b) Lấy lôgarit của $L = 4 \pi R^2 \sigma T_\mathrm{eff}^4$:
$$ \log_{10} L = 4 \log_{10} T_\mathrm{eff} + 2 \log_{10} R + \log_{10} (4 \pi \sigma) . $$
Với $R$ cố định, hai số hạng cuối là hằng số, nên $\log_{10} L$ tăng 4 khi $\log_{10} T_\mathrm{eff}$ tăng 1, tức hệ số góc bằng 4. (c) Số hạng $2 \log_{10} R$ thay đổi $2 \times 2 = 4$ từ $1\,R_\odot$ đến $100\,R_\odot$.
:::

::: answer exr:hrd-betelgeuse-angle
(a) $\qty{0.042}{″}$. (b) Khoảng 24 lần. (c) $\qty{5.5e-5}{″}$.
:::

::: hint exr:hrd-betelgeuse-angle
Đổi đường kính và khoảng cách ra mét. Tỉ số của chúng là góc tính bằng radian, và một radian bằng $\qty{206265}{″}$.
:::

::: solution exr:hrd-betelgeuse-angle
(a) Đường kính là $2 \times 764 \times \const{R_sun} = \qty{1.063e12}{m}$, và khoảng cách là $168 \times \qty{3.0857e16}{m} = \qty{5.184e18}{m}$. Góc là $\qty{1.063e12}{m} / \qty{5.184e18}{m} = \qty{2.05e-7}{rad}$, và với $\qty{206265}{″}$ trong một radian, là $\qty{0.042}{″}$. (b) $1/0{,}042 = 24$. Không khí làm đĩa nhoè thành một vết rộng gấp 24 lần, nên một kính thiên văn trên mặt đất cần các phương pháp đặc biệt để đo nó. (c) Mặt Trời nhỏ hơn 764 lần: $\qty{0.0423}{″}/764 = \qty{5.5e-5}{″}$.
:::

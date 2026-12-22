---
title: Cân Mặt Trời và các hành tinh
source: content/A1-astronomy/03-planets-and-keplers-laws/05-kep-weighing.md
source_hash: "91f43841"
translator: agent:m1ch08
reviewed_by: ""
---

Làm sao cân được một ngôi sao hay một hành tinh? Một quỹ đạo là một chiếc cân. Kích thước và chu kì của nó cho khối lượng giữ vật trên quỹ đạo, qua định luật thứ ba có chứa khối lượng, @eq:kepler-third-law. M1 dùng nó để cân Mặt Trời bằng Trái Đất và cân Sao Mộc bằng các vệ tinh của nó, tính bằng kilôgam (M1, @sec:weighing). Một nhà thiên văn cần gì để làm việc đó? Câu trả lời có hai bước. Các góc và các khoảng thời gian cho khối lượng của các hành tinh dưới dạng phân số của khối lượng Mặt Trời. Chỉ có đơn vị thiên văn tính bằng mét và hằng số $G$ mới biến các phân số đó thành kilôgam.

## Khối lượng theo đơn vị Mặt Trời

Làm sao một vệ tinh cân được hành tinh của nó so với Mặt Trời? Áp dụng @eq:kepler-third-law hai lần. Một hành tinh đi quanh Mặt Trời với $a_\mathrm{p}$ và $T_\mathrm{p}$, và một vệ tinh đi quanh hành tinh với $a$ và $T$.

::: derivation der:kep-mass-ratio (Khối lượng của một hành tinh từ vệ tinh của nó)
Coi vệ tinh nhẹ hơn hành tinh rất nhiều, và hành tinh nhẹ hơn Mặt Trời rất nhiều. Khi đó @eq:kepler-third-law cho $GM_\odot = 4\pi^2a_\mathrm{p}^3/T_\mathrm{p}^2$ với hành tinh và $GM = 4\pi^2a^3/T^2$ với vệ tinh. Chia đẳng thức thứ hai cho đẳng thức thứ nhất. Các hằng số $G$ và $4\pi^2$ triệt tiêu:
$$ \frac{M}{M_\odot} = \left(\frac{a}{a_\mathrm{p}}\right)^3 \left(\frac{T_\mathrm{p}}{T}\right)^2 . $$ {#eq:kep-mass-ratio}
Bản thân Trái Đất có $a_\mathrm{p} = \qty{1}{au}$ và $T_\mathrm{p} = \qty{1}{yr}$. Vậy với $a$ tính bằng đơn vị thiên văn và $T$ tính bằng năm, hành tinh biến mất khỏi @eq:kep-mass-ratio. Khi đó $M/M_\odot = a^3/T^2$ chỉ với các số liệu của vệ tinh, như trong M1, @ex:binary-masses.
:::

Mọi thừa số trong @eq:kep-mass-ratio đến từ một kính thiên văn và một chiếc đồng hồ. Chu kì của vệ tinh được đo thời gian. Tỉ số $a/a_\mathrm{p}$ là góc lớn nhất giữa vệ tinh và hành tinh của nó nếu nhìn từ Mặt Trời. Góc nhìn từ Trái Đất được hiệu chỉnh bằng các khoảng cách tính theo đơn vị thiên văn, mà Copernicus và Kepler đã có. Không có độ dài nào tính bằng mét tham gia.

::: example ex:kep-jupiter-ratio (Cân Sao Mộc so với Mặt Trời)
Callisto, vệ tinh lớn ở ngoài cùng của Sao Mộc, đi quanh nó với $a = \qty{1.8827e6}{km}$ trong $T = \qty{16.689}{d}$ (M1, @sec:weighing). Tính bằng đơn vị thiên văn và năm, các giá trị này là $a = \qty{0.012585}{au}$ và $T = \qty{0.045691}{yr}$. Nhìn từ Mặt Trời, $a$ chắn một góc $\qty{499}{″}$. Tìm khối lượng của Sao Mộc dưới dạng phân số của khối lượng Mặt Trời.

Theo @eq:kep-mass-ratio với $a$ tính bằng au và $T$ tính bằng năm,
$$ \frac{M_\mathrm{J}}{M_\odot} = \frac{0.012585^3}{0.045691^2} = 9.548 \times 10^{-4} = \frac{1}{1047} . $$
Sao Mộc bằng một phần nghìn Mặt Trời. Các tàu vũ trụ bay qua Sao Mộc cho $1/1047{,}6$ chỉ riêng cho hành tinh [@jplplanphys2026]. Callisto còn cân cả ba vệ tinh ở bên trong quỹ đạo của nó, chúng thêm 2 phần vạn (M1, @fig:jupiter-moons).
:::

Newton đã làm phép tính này trong cuốn Principia, từ các ly giác của các vệ tinh do James Pound và những người khác đo [@newton1999]. Lần xuất bản thứ ba năm 1726 cho Sao Mộc, Sao Thổ và Trái Đất bằng $1/1067$, $1/3021$ và $1/169\,282$ khối lượng Mặt Trời (@fig:kep-masses). Sao Mộc lệch 2 phần trăm và Sao Thổ 16 phần trăm, do các góc nhỏ. Trái Đất là trường hợp lạ: Trái Đất của Newton nặng gấp đôi giá trị thật, vốn bằng $1/332\,946$ khối lượng Mặt Trời.

## Trái Đất cần đơn vị thiên văn

Vì sao Trái Đất là trường hợp lạ? Với Trái Đất, vệ tinh là Mặt Trăng của chúng ta, và tỉ số $a/a_\mathrm{p}$ là khoảng cách đến Mặt Trăng tính bằng đơn vị thiên văn. Khoảng cách đến Mặt Trăng đã được biết rõ từ thị sai của nó: 60,3 bán kính Trái Đất. Theo @eq:kep-solar-parallax, bán kính Trái Đất tính bằng đơn vị thiên văn chính là thị sai Mặt Trời. Vậy $a/a_\mathrm{p} = 60{,}3\,\pi_\odot$, và theo @eq:kep-mass-ratio khối lượng Trái Đất tỉ lệ với lập phương của thị sai Mặt Trời. Newton thấy điều đó. Ông lấy thị sai bằng $\qty{10.5}{″}$. Ông viết rằng nếu nó lớn hơn hay nhỏ hơn thì khối lượng Trái Đất phải thay đổi theo lập phương của tỉ số [@newton1999]. Thị sai thật là $\qty{8.794}{″}$. Lập phương của $10{,}5/8{,}794$ là 1,7, nên thị sai đã làm Trái Đất của ông nặng gấp 1,7 lần giá trị thật. Đó là sai số lớn nhất trong bảng khối lượng của ông, và phải cần đến các lần đi qua của Sao Kim ở thế kỉ sau mới loại bỏ được nó.

::: figure fig:kep-masses {fig=a1-03-masses width=1}
Khối lượng dưới dạng phân số của khối lượng Mặt Trời, trên một thang logarit. Các giá trị của Newton năm 1726 là vòng tròn rỗng [@newton1999], còn các giá trị ngày nay là chấm đặc [@jplplanphys2026; @jplsatphys2026; @prsa2016]. Giá trị của Pluto gồm cả Charon. Newton không có giá trị nào cho Pluto.
:::

## Từ phân số đến kilôgam

Để có khối lượng tính bằng kilôgam, giải @eq:kepler-third-law theo các khối lượng, với $a$ tính bằng mét:
$$ M + m = \frac{4\pi^2a^3}{GT^2} . $$ {#eq:kep-mass}
Có hai số tham gia mà các góc không cho: đơn vị thiên văn tính bằng mét, từ mục trước, và $G = \qty{6.674e-11}{N.m^2/kg^2}$ từ phòng thí nghiệm [@mohr2025]. Trái Đất, với $a = \qty{1.496e11}{m}$ và $T = \qty{3.156e7}{s}$, cho $M_\odot = \qty{1.988e30}{kg}$. Khi đó các phân số cho mọi hành tinh. Sao Mộc có khối lượng $\qty{1.898e27}{kg}$, gấp 318 lần khối lượng Trái Đất.

Riêng các quỹ đạo chỉ xác định được các tích $GM$, và các tích này được biết chính xác hơn các khối lượng nhiều. Tích $GM_\odot = \qty{1.3271244e20}{m^3/s^2}$ [@prsa2016] được xác định đến khoảng một phần $10^{10}$ nhờ theo dõi các tàu vũ trụ. Hằng số $G$ chỉ được biết đến 2 phần $10^5$. Vì vậy mọi khối lượng trong Hệ Mặt Trời tính bằng kilôgam có độ bất định 2 phần $10^5$ (M1, @sec:weighing). Vì lí do này các bảng lịch thiên văn của JPL Horizons liệt kê $GM$ của mỗi vật, chứ không liệt kê $M$.

::: example ex:kep-pluto-mass (Cân Pluto bằng Charon)
Charon đi quanh Pluto với $a = \qty{19600}{km}$ trong $T = \qty{6.387}{d}$ [@jplsatelem2026]. Tìm khối lượng của Pluto và Charon cộng lại, tính bằng kilôgam và dưới dạng phân số của khối lượng Mặt Trời.

Với $a = \qty{1.960e7}{m}$ và $T = \qty{5.518e5}{s}$, @eq:kep-mass cho
$$ M + m = \frac{4\pi^2 \times (\qty{1.960e7}{m})^3}{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{5.518e5}{s})^2} = \qty{1.46e22}{kg} . $$
Đó là $7{,}34 \times 10^{-9}$ khối lượng Mặt Trời, 0,0024 khối lượng Trái Đất, và một phần năm khối lượng Mặt Trăng.
:::

Trước năm 1978 khối lượng của Pluto chỉ có thể đoán, từ độ sáng của nó và từ lực kéo được cho là của nó lên Sao Thiên Vương và Sao Hải Vương. Các dự đoán trải từ vài lần khối lượng Trái Đất xuống đến một phần nhỏ của nó. Năm 1978 James Christy tìm ra Charon như một chỗ lồi trên ảnh của Pluto trong các bức ảnh chụp ở Đài Thiên văn Hải quân Hoa Kỳ [@christy1978]. Quỹ đạo của Charon lập tức cân được cặp này, và Pluto hóa ra nhẹ hơn Mặt Trăng. Charon không nhẹ so với Pluto: khối lượng của nó bằng 12 phần trăm khối lượng Pluto [@jplsatphys2026]. Hai vật đi quanh một khối tâm nằm giữa chúng, bên ngoài Pluto (M1, @chk:orbit-third-law). Với một cặp như vậy @eq:kep-mass chỉ cho tổng, và việc tách tổng cần chuyển động của mỗi vật quanh khối tâm.

Sao Thủy và Sao Kim không có vệ tinh, vậy người ta cân chúng thế nào? Chúng được cân nhờ lực kéo nhỏ của chúng lên các hành tinh khác và lên các sao chổi. Khối lượng của chúng vẫn còn bất định cho đến khi các tàu vũ trụ bay qua: Mariner 2 bay qua Sao Kim năm 1962 và Mariner 10 bay qua Sao Thủy năm 1974.

::: check chk:kep-weighing
1. Một vệ tinh đi quanh hành tinh của nó ở $a = \qty{0.02}{au}$ trong $T = \qty{0.05}{yr}$. Hành tinh bằng bao nhiêu phần khối lượng Mặt Trời?
2. Vì sao định luật thứ ba có thể cân Mặt Trời bằng Trái Đất, nhưng không thể cân Trái Đất bằng Mặt Trời?
3. Thị sai Mặt Trời của Newton lớn hơn giá trị thật 19 phần trăm. Vì sao điều đó làm Trái Đất của ông quá nặng so với Mặt Trời, mà không làm Sao Mộc của ông quá nặng?
4. Vì sao $GM_\odot$ được biết đến khoảng 10 chữ số còn $M_\odot$ chỉ đến 5 chữ số?
:::

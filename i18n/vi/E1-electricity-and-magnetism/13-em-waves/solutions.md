---
title: Lời giải
source: content/E1-electricity-and-magnetism/13-em-waves/solutions.md
source_hash: "897a0858"
translator: agent:e1ch13
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:emw-ready
1. $\partial f/\partial z = k\cos(kz - \omega t)$, $\partial f/\partial t = -\omega\cos(kz - \omega t)$, $\partial^2 f/\partial z^2 = -k^2 f$ và $\partial^2 f/\partial t^2 = -\omega^2 f$.
2. $\partial g/\partial z = g'(s)$ và $\partial g/\partial t = -c\,g'(s)$.
3. $\nabla\cdot\mathbf{E} = 0$, $\nabla\cdot\mathbf{B} = 0$, $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ và $\nabla\times\mathbf{B} = \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$. Hai phương trình rôta liên hệ $\mathbf{E}$ với $\mathbf{B}$.
4. $u = \varepsilon_0E^2/2 = \qty{4.43e-6}{J/m^3}$.
5. $v = f\lambda = \qty{2.0}{m/s}$.
:::

::: answer chk:emw-wave-equation
1. Với một mặt đầu sóng đứng yên, diện tích phía sau mặt đầu sóng trong vòng $C_1$ không đổi, nên thông lượng của $\mathbf{B}$ không đổi. Khi đó định luật Faraday nói rằng lưu số $E\ell$ bằng không, nên $E = 0$. Tương tự, định luật Ampère-Maxwell cho $B = 0$. Một mặt đầu sóng có trường phải chuyển động.
2. $\sin(kz - kct)$, $(z - ct)^3$ và $\sin(kz)\cos(kct)$ là nghiệm. $z^2 - c^2t^2$ cho $2$ ở vế trái và $-2$ ở vế phải, và $\mathrm{e}^{-z^2}\cos(kct)$ cũng không phải nghiệm.
3. $B_y = -E_x/c = \qty{-1.0e-8}{T}$: độ lớn là \qty{10}{nT}, và $\mathbf{B}$ hướng theo $-y$.
4. $\mathrm{N/A^2} \times \mathrm{C^2/(N\,m^2)} = \mathrm{C^2/(A^2\,m^2)} = \mathrm{s^2/m^2}$, vì $\mathrm{C} = \mathrm{A\,s}$. Một chia cho căn bậc hai có đơn vị m/s.
:::

::: answer chk:emw-plane-waves
1. Theo $+y$: $\hat{\mathbf{k}}\times\hat{\mathbf{E}} = (-\hat{\mathbf{x}})\times\hat{\mathbf{z}} = \hat{\mathbf{y}}$.
2. $f = c/\lambda = \qty{5.45e14}{Hz}$.
3. Kính thứ nhất cho qua $I_\mathrm{u}/2$, kính thứ hai cho qua $\cos^2 60° = 1/4$ của lượng đó, nên còn $I_\mathrm{u}/8$.
4. Một lưới hoạt động khi các dây của nó gần nhau hơn bước sóng. Các dây cách nhau \qty{1}{mm} gần nhau hơn nhiều so với \qty{12}{cm} của vi sóng, nhưng rộng gấp hai nghìn lần bước sóng ánh sáng, nên ánh sáng đi qua các khe như qua một cửa sổ mở.
:::

::: answer chk:emw-energy
1. Không phần nào: chúng bằng nhau tại mọi điểm và mọi thời điểm.
2. $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{27}{V/m}$.
3. $\mathbf{E}$ hướng sang phải, theo dòng điện. $\mathbf{B}$ hướng ra khỏi trang ở phía trên dây. $\mathbf{S} = \mathbf{E}\times\mathbf{B}/\mu_0$ hướng xuống, vào trong dây.
4. Trong một điện trở, $\mathbf{J}$ cùng hướng với $\mathbf{E}$, nên $\mathbf{J}\cdot\mathbf{E} > 0$ và số hạng âm: các trường mất năng lượng thành nhiệt. Trong một pin, dòng điện chạy từ cực âm sang cực dương, ngược chiều $\mathbf{E}$, nên số hạng dương: pin truyền năng lượng cho các trường.
:::

::: answer chk:emw-momentum
1. $F = P/c = \qty{5.0e-3}{W}/\const{c} = \qty{1.7e-11}{N}$.
2. Tấm đen chặn động lượng của ánh sáng lại. Gương chặn nó lại rồi gửi nó trở về, nên động lượng của ánh sáng thay đổi gấp đôi.
3. Cả hai đều giảm còn một phần tư: cường độ ánh nắng và lực hút hấp dẫn đều giảm theo $1/r^2$.
4. $F = P/c = \qty{3.3e-9}{N}$, ngược chiều chùm sáng: ánh sáng mang động lượng về phía trước, nên đèn pin giật lùi về phía sau.
:::

::: answer chk:emw-spectrum
1. $\lambda = c/f = \qty{12.2}{cm}$, thuộc vùng vi sóng.
2. Thẳng lên trên và thẳng xuống dưới, dọc theo ăng ten.
3. Không khí hấp thụ tia X từ lâu trước khi chúng đến được mặt đất.
4. $\lambda = c/f = \qty{12.5}{cm}$, nên ăng ten dài \qty{6.2}{cm}.
:::

## Bài tập

::: answer exr:emw-units-c
(a) $\const[4]{c}$. (b) 7,5 lần.
:::

::: solution exr:emw-units-c
(a) $\mu_0\varepsilon_0 = \const[5]{mu_0} \times \const[5]{epsilon_0} = \qty{1.1127e-17}{s^2/m^2}$, nên $1/\sqrt{\mu_0\varepsilon_0} = \const[4]{c}$. Các đơn vị được tính trong đáp án của @chk:emw-wave-equation. (b) Trong một giây ánh sáng đi được $\const[4]{c} \times \qty{1}{s}$, và $\const[4]{c} \times \qty{1}{s}/\qty{4.00e7}{m} = 7{,}5$.
:::

::: answer exr:emw-pulse-later
(a) Ở $z = \qty{6.0}{m}$. (b) $B_y = \qty{4.0e-8}{T}$. (c) $B_y = \qty{-4.0e-8}{T}$.
:::

::: solution exr:emw-pulse-later
(a) Đỉnh chuyển động với tốc độ $c$: $ct = \const{c} \times \qty{20e-9}{s} = \qty{6.0}{m}$. (b) Theo @eq:emw-b-equals-e-over-c, $B_y = E_x/c = (\qty{12}{V/m})/\const{c} = \qty{4.0e-8}{T}$, theo $+y$. (c) Với một sóng truyền theo $-z$, $B_y = -E_x/c = \qty{-4.0e-8}{T}$: $\mathbf{B}$ hướng theo $-y$, để $\mathbf{E}\times\mathbf{B}$ hướng theo $-z$.
:::

::: answer exr:emw-which-solution
(a) Có, một khuôn mẫu sang phải. (b) Có, tổng của hai khuôn mẫu. (c) Không. (d) Không. (e) Không.
:::

::: solution exr:emw-which-solution
(a) Nó là $f(z - ct)$ với $f(s) = E_0\mathrm{e}^{-s^2/w^2}$: một xung truyền theo $+z$. (b) $\partial^2/\partial z^2$ cho $-k^2$ nhân với hàm và $(1/c^2)\partial^2/\partial t^2$ cũng cho $-k^2$ nhân với hàm, nên nó là một nghiệm. Vì $\sin a\sin b = \tfrac{1}{2}[\cos(a - b) - \cos(a + b)]$, nó là tổng của một sóng sang phải và một sóng sang trái. (c) Vế trái là $2E_0/w^2$ và vế phải là $-2E_0/w^2$. (d) Nó chuyển động với tốc độ $2c$: vế trái là $-k^2$ nhân với hàm còn vế phải là $-4k^2$ nhân với hàm. (e) Vế trái là $(4z^2/w^4 - 2/w^2)$ nhân với hàm và vế phải là $(4c^2t^2/w^4 - 2/w^2)$ nhân với hàm; hai vế khác nhau trừ khi $z^2 = c^2t^2$.
:::

::: answer exr:emw-standing
(c) $\mathbf{B}$ lớn nhất ở nơi $\mathbf{E}$ bằng không, cả theo không gian lẫn theo thời gian: hình (b). (d) Một sóng dừng không phải là một sóng phẳng truyền theo một hướng.
:::

::: solution exr:emw-standing
(a) $\cos(a - b) + \cos(a + b) = 2\cos a\cos b$ với $a = kz$ và $b = \omega t$. (b) Sóng truyền theo $+z$ có $B_y = (E_0/c)\cos(kz - \omega t)$, và sóng truyền theo $-z$ có $B_y = -(E_0/c)\cos(kz + \omega t)$. Với $\cos(a - b) - \cos(a + b) = 2\sin a\sin b$, tổng là $(2E_0/c)\sin(kz)\sin(\omega t)$. (c) $E_x$ lớn nhất ở $kz = 0, \pi, \dots$, nơi $B_y = 0$, và $B_y$ lớn nhất ở $kz = \pi/2, \dots$, nơi $E_x = 0$. Theo thời gian, chúng lệch nhau một phần tư chu kì. Vậy sóng dừng hợp với hình (b) của @fig:emw-predict, và ở đây năng lượng đúng là chuyển qua lại giữa $\mathbf{E}$ và $\mathbf{B}$, như ở con lắc. (d) @sec:emw-plane-waves đã chỉ ra rằng $\mathbf{E}$ và $\mathbf{B}$ cùng pha với một sóng truyền theo một hướng. Một sóng dừng là tổng của hai sóng như vậy, và với mỗi sóng các trường cùng pha. Tính trung bình, nó không mang năng lượng: hai sóng mang năng lượng bằng nhau theo hai hướng ngược nhau.
:::

::: answer exr:emw-frequencies
(a) \qty{300}{m}. (b) \qty{6.0}{cm}. (c) \qty{4.61e14}{Hz}. (d) \qty{3.0e18}{Hz}.
:::

::: solution exr:emw-frequencies
Theo @eq:emw-c-f-lambda: (a) $\lambda = c/f = \const{c}/(\qty{1.0e6}{Hz}) = \qty{300}{m}$. (b) $\const{c}/(\qty{5.0e9}{Hz}) = \qty{0.060}{m}$. (c) $f = c/\lambda = \const{c}/(\qty{650e-9}{m}) = \qty{4.61e14}{Hz}$. (d) $\const{c}/(\qty{1.0e-10}{m}) = \qty{3.0e18}{Hz}$.
:::

::: answer exr:emw-b-from-e
(a) Theo $-x$. (b) $\lambda = \qty{1.00}{m}$, $f = \qty{3.00e8}{Hz}$. (c) $\mathbf{B} = -(\qty{2.0e-8}{T})\,\hat{\mathbf{z}}\cos(kx + \omega t)$.
:::

::: solution exr:emw-b-from-e
(a) Pha $kx + \omega t$ giữ không đổi khi $x$ giảm trong lúc $t$ tăng, nên sóng truyền theo $-x$. (b) $\lambda = 2\pi/k = \qty{1.00}{m}$ và $f = c/\lambda = \qty{3.00e8}{Hz}$. (c) Theo @eq:emw-b0, $\mathbf{B}_0 = \hat{\mathbf{k}}\times\mathbf{E}_0/c$ với $\hat{\mathbf{k}} = -\hat{\mathbf{x}}$ và $\mathbf{E}_0 = (\qty{6.0}{V/m})\,\hat{\mathbf{y}}$. Vì $-\hat{\mathbf{x}}\times\hat{\mathbf{y}} = -\hat{\mathbf{z}}$, $\mathbf{B}_0 = -(\qty{2.0e-8}{T})\,\hat{\mathbf{z}}$, và $\mathbf{B}$ cùng pha với $\mathbf{E}$.
:::

::: answer exr:emw-wave-direction
(a) Vào trang. (b) Xuống dưới. (c) Sang phải.
:::

::: solution exr:emw-wave-direction
Sóng truyền theo $\mathbf{E}\times\mathbf{B}$. Lấy $\hat{\mathbf{x}}$ hướng sang phải, $\hat{\mathbf{y}}$ hướng lên và $\hat{\mathbf{z}}$ hướng ra khỏi trang. (a) $\hat{\mathbf{y}}\times\hat{\mathbf{x}} = -\hat{\mathbf{z}}$: vào trang. (b) $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$: xuống dưới. (c) $(-\hat{\mathbf{z}})\times\hat{\mathbf{y}} = \hat{\mathbf{x}}$: sang phải.
:::

::: answer exr:emw-circular
(b) Theo chiều kim đồng hồ. (c) $\mathbf{B} = (E_0/c)\left(-\sin(kz - \omega t)\,\hat{\mathbf{x}} + \cos(kz - \omega t)\,\hat{\mathbf{y}}\right)$. (d) $I = c\varepsilon_0E_0^2$, gấp đôi cường độ của một sóng phân cực thẳng có cùng $E_0$.
:::

::: solution exr:emw-circular
Viết $\phi = kz - \omega t$. (a) $|\mathbf{E}|^2 = E_0^2(\cos^2\phi + \sin^2\phi) = E_0^2$. (b) Tại $z = 0$, $\mathbf{E} = E_0(\cos\omega t, -\sin\omega t)$: nó bắt đầu theo $+x$ và quay về phía $-y$. Nhìn từ phía $+z$, hướng về nguồn, với $x$ sang phải và $y$ hướng lên, đây là chiều kim đồng hồ. (c) Sóng là tổng của hai sóng phân cực thẳng truyền theo $z$, nên theo @eq:emw-b0, $\mathbf{B} = \hat{\mathbf{z}}\times\mathbf{E}/c$, và ta được đáp án. Khi đó $\mathbf{E}\cdot\mathbf{B} = (E_0^2/c)(-\cos\phi\sin\phi + \sin\phi\cos\phi) = 0$. (d) $\mathbf{E}\times\mathbf{B} = (E_0^2/c)(\cos^2\phi + \sin^2\phi)\,\hat{\mathbf{z}}$, nên $\mathbf{S} = (E_0^2/(\mu_0c))\,\hat{\mathbf{z}} = c\varepsilon_0E_0^2\,\hat{\mathbf{z}}$ tại mọi thời điểm. Một sóng phân cực thẳng có giá trị trung bình $\tfrac{1}{2}c\varepsilon_0E_0^2$; sóng tròn là hai sóng như vậy, mỗi sóng có biên độ $E_0$.
:::

::: answer exr:emw-three-polarizers
(a) $I_\mathrm{u}/2$, $I_\mathrm{u}/4$ và $I_\mathrm{u}/8$. (b) Bằng không. (c) Ở $45°$.
:::

::: solution exr:emw-three-polarizers
(a) Kính phân cực thứ nhất cho qua một nửa ánh sáng không phân cực. Mỗi kính tiếp theo xoay $45°$, và $\cos^2 45° = \tfrac{1}{2}$, nên mỗi kính lại làm cường độ giảm một nửa. (b) Trục của kính đầu và kính cuối hợp với nhau góc $90°$, và $\cos^2 90° = 0$. (c) Với trục của kính giữa ở góc $\theta$, ánh sáng đi qua là $\tfrac{1}{2}I_\mathrm{u}\cos^2\theta\cos^2(90° - \theta) = \tfrac{1}{8}I_\mathrm{u}\sin^2 2\theta$. Giá trị này lớn nhất khi $\theta = 45°$.
:::

::: answer exr:emw-many-polarizers
(b) $0{,}250\,I_0$, $0{,}781\,I_0$ và $0{,}976\,I_0$.
:::

::: solution exr:emw-many-polarizers
(a) Mỗi kính phân cực xoay $\pi/(2N)$ so với hướng của $\mathbf{E}$ đi ra khỏi kính trước nó, nên mỗi kính cho qua tỉ lệ $\cos^2(\pi/(2N))$, theo @eq:emw-malus. Ánh sáng đi ra khỏi nó phân cực theo trục của nó, và bước tiếp theo giống hệt. Sau $N$ bước, $I = I_0\cos^{2N}(\pi/(2N))$. (b) Với $N = 2$, $(\cos 45°)^4 = 0{,}250$. Với $N = 10$, $(\cos 9°)^{20} = 0{,}781$. Với $N = 100$, $(\cos 0{,}9°)^{200} = 0{,}976$. (c) $\ln(I/I_0) = 2N\ln\cos(\pi/(2N)) \approx -2N \times \tfrac{1}{2}(\pi/(2N))^2 = -\pi^2/(4N)$, tiến tới không, nên $I \to I_0$.
:::

::: answer exr:emw-lab-malus
(b) 200. (c) Khoảng $4°$. (d) Từ các điểm nửa cực đại.
:::

::: solution exr:emw-lab-malus
(a) Màn hình phát ánh sáng phân cực theo một hướng nào đó. Ở góc $\theta$ so với trục của tròng kính, phần dọc theo trục và phần vuông góc với trục có cường độ $I_\mathrm{A}\cos^2\theta$ và $I_\mathrm{A}\sin^2\theta$. Tròng kính cho qua tỉ lệ $a$ của phần thứ nhất và $b$ của phần thứ hai, nên $I = I_\mathrm{A}(a\cos^2\theta + b\sin^2\theta) = I_\mathrm{A}(b + (a - b)\cos^2\theta)$. (b) $I_\mathrm{max}/I_\mathrm{min} = a/b = 200$. (c) Gấp đôi cực tiểu nghĩa là $(a - b)\cos^2\theta = b$, nên $\cos\theta = \sqrt{b/(a - b)} = 0{,}071$ và $\theta = 85{,}9°$: cách cực tiểu khoảng $4°$. (d) Gần cực tiểu, đường cong phẳng: xoay $4°$ chỉ làm số đọc thay đổi $b I_\mathrm{A}$, lượng này lẫn vào mức tối và nhiễu. Ở nửa cực đại, gần $45°$, đường cong dốc nhất, và xoay $2°$ làm số đọc thay đổi khoảng 7 phần trăm của $I_\mathrm{max}$. Điểm giữa của hai góc nửa cực đại cho $\theta_0 + 90°$ khá chính xác.
:::

::: answer exr:emw-sun-mars
$I = \qty{589}{W/m^2}$, $E_0 = \qty{666}{V/m}$, $B_0 = \qty{2.22}{\mu T}$.
:::

::: solution exr:emw-sun-mars
Công suất của Mặt Trời trải ra trên một mặt cầu, nên cường độ giảm theo $1/r^2$: $I = (\qty{1361}{W/m^2})/1{,}52^2 = \qty{589}{W/m^2}$. Theo @eq:emw-intensity, $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{666}{V/m}$, và $B_0 = E_0/c = \qty{2.22e-6}{T}$.
:::

::: answer exr:emw-phone
(a) \qty{0.016}{W/m^2} và \qty{3.5}{V/m}. (b) \qty{1.6}{W/m^2} và \qty{35}{V/m}. (c) Ánh nắng có cường độ gấp khoảng 900 lần cường độ ở (b).
:::

::: solution exr:emw-phone
(a) $I = P/(4\pi r^2) = (\qty{0.2}{W})/(4\pi \times (\qty{1.0}{m})^2) = \qty{0.016}{W/m^2}$, và $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{3.5}{V/m}$. (b) Khoảng cách bằng một phần mười cho cường độ gấp 100 lần, \qty{1.6}{W/m^2}, và trường gấp 10 lần, \qty{35}{V/m}. (c) $1361/1{,}6 \approx 900$. Riêng cường độ không nói lên sóng làm gì trong cơ thể. Sóng vô tuyến đi vào mô vài xentimét và làm nó ấm lên, trong khi phần lớn năng lượng của ánh nắng bị hấp thụ gần da. Phần tử ngoại của ánh nắng gây hại cho tế bào bằng cách tác động lên từng phân tử, một tác động phụ thuộc vào tần số, không phụ thuộc vào cường độ (Tập Q1, Vật lí hiện đại, giải thích vì sao). Một phép so sánh công bằng dùng công suất bị hấp thụ trên mỗi kilôgam mô, cùng với tần số.
:::

::: answer exr:emw-energy-box
(a) \qty{4.54}{\mu J}. (b) \qty{3.34}{ns}.
:::

::: solution exr:emw-energy-box
(a) Năng lượng trung bình trên một đơn vị thể tích là $\bar u = I/c = (\qty{1361}{W/m^2})/\const{c} = \qty{4.54e-6}{J/m^3}$, nên một khối \qty{1}{m^3} chứa \qty{4.54}{\mu J}. (b) $t = (\qty{1}{m})/\const{c} = \qty{3.34e-9}{s}$. Trong thời gian này toàn bộ năng lượng của khối lập phương đi ra qua một mặt \qty{1}{m^2}, nên $I = (\qty{4.54e-6}{J})/(\qty{1}{m^2} \times \qty{3.34e-9}{s}) = \qty{1361}{W/m^2}$.
:::

::: answer exr:emw-poynting-coax
(c) $S = VI/(2\pi r^2\ln(b/a))$ dọc theo cáp, từ pin đến điện trở. (d) Không có.
:::

::: solution exr:emw-poynting-coax
(a) Với điện tích $\lambda$ trên một đơn vị chiều dài của dây, định luật Gauss cho $E = \lambda/(2\pi\varepsilon_0 r)$, và điện áp giữa dây và ống là $V = \lambda\ln(b/a)/(2\pi\varepsilon_0)$, như với tụ điện đồng trục ở Chương 5. Vậy $E = V/(r\ln(b/a))$, hướng ra xa trục nếu dây ở điện thế cao hơn. (b) Một đường tròn bán kính $r$ giữa chúng bao quanh dòng điện $I$ của dây, nên $B = \mu_0I/(2\pi r)$, bao quanh trục. (c) $\mathbf{E}$ hướng theo bán kính và $\mathbf{B}$ bao quanh trục, nên $\mathbf{E}\times\mathbf{B}$ hướng dọc theo trục, theo chiều dòng điện trong dây: từ pin đến điện trở. $S = EB/\mu_0 = VI/(2\pi r^2\ln(b/a))$. Qua một vành bán kính $r$ và bề rộng $\mathrm{d}r$, công suất là $S \cdot 2\pi r\,\mathrm{d}r$, nên tổng là
$$ \int_a^b \frac{VI}{2\pi r^2\ln(b/a)}\,2\pi r\,\mathrm{d}r = \frac{VI}{\ln(b/a)}\int_a^b\frac{\mathrm{d}r}{r} = VI . $$
(d) Trong một dây không có điện trở, $\mathbf{E} = 0$ bên trong kim loại, nên ở đó $\mathbf{S} = 0$. Toàn bộ công suất chảy trong khoảng không gian giữa dây và ống.
:::

::: answer exr:emw-charging-capacitor
(a) $E = Q/(\varepsilon_0\pi R^2)$, cắt ngang khe. (b) $B = \mu_0I/(2\pi R)$, bao quanh trục. (c) $S = EB/\mu_0$, hướng về trục. (d) Qua mặt bên của khe.
:::

::: hint exr:emw-charging-capacitor
(a) $E = Q/(\varepsilon_0\pi R^2)$, đều. (b) Thông lượng của $\mathbf{E}$ qua đường tròn là $Q/\varepsilon_0$, nên dòng điện dịch qua nó là $I$, và $B = \mu_0I/(2\pi R)$ ở mép. (c) $\mathbf{E}$ hướng cắt ngang khe và $\mathbf{B}$ bao quanh trục; hãy kiểm tra bằng quy tắc bàn tay phải rằng $\mathbf{E}\times\mathbf{B}$ hướng về trục. (d) Nhân $S = EB/\mu_0$ với diện tích $2\pi Rd$ của mặt bên, và dùng $Ed = Q/C$ và $I = \mathrm{d}Q/\mathrm{d}t$. Năng lượng đi vào qua mặt bên của khe, không phải dọc theo các dây.
:::

::: answer exr:emw-laser-pointer
(a) \qty{2.8e3}{W/m^2} và \qty{1.5}{kV/m}. (b) Khoảng \qty{3e7}{W/m^2}. (c) Mặt Trời cho khoảng \qty{4e5}{W/m^2} trên võng mạc, nên laser hại hơn khoảng 80 lần.
:::

::: solution exr:emw-laser-pointer
(a) Diện tích chùm tia là $\pi(\qty{0.75}{mm})^2 = \qty{1.77e-6}{m^2}$, nên $I = (\qty{5e-3}{W})/(\qty{1.77e-6}{m^2}) = \qty{2.8e3}{W/m^2}$, gấp đôi ánh nắng, và $E_0 = \sqrt{2I/(c\varepsilon_0)} = \qty{1.5}{kV/m}$. (b) Toàn bộ \qty{5}{mW} đi vào một chấm có diện tích $\pi(\qty{7.5}{\mu m})^2 = \qty{1.8e-10}{m^2}$, nên $I \approx \qty{3e7}{W/m^2}$. (c) Con ngươi nhận $\qty{1000}{W/m^2} \times \pi(\qty{1.5}{mm})^2 = \qty{7}{mW}$, lượng này trải trên một ảnh có diện tích $\pi(\qty{0.08}{mm})^2 = \qty{2e-8}{m^2}$: khoảng \qty{4e5}{W/m^2}. Laser hại hơn khoảng 80 lần, vì ánh sáng của nó song song và hội tụ thành một chấm nhỏ hơn nhiều, dù công suất của nó nhỏ hơn. Cả hai đều có thể làm bỏng võng mạc.
:::

::: answer exr:emw-current-sheet
(b) $B = \mu_0K/2$ và $E = \mu_0cK/2$. (c) Cả hai đều bằng $\mu_0cK^2/2$ trên một đơn vị diện tích.
:::

::: hint exr:emw-current-sheet
(a) Ngay sau $t = 0$, dòng điện tạo ra $\mathbf{B}$ gần tấm, và theo lập luận của @der:emw-step-speed, một mặt đầu sóng có các trường đều phía sau nó không thể đứng yên. Do đối xứng, hai mặt đầu sóng đi ra xa tấm với tốc độ $c$. (b) Lấy một vòng chữ nhật mỏng có hai cạnh dài $\ell$ song song với tấm, mỗi cạnh ở một phía. Thông lượng của $\mathbf{E}$ qua vòng tiến tới không khi vòng mỏng dần, nên lưu số $2B\ell$ bằng $\mu_0K\ell$, và $B = \mu_0K/2$. Khi đó $E = cB = \mu_0cK/2$. (c) Mỗi mặt đầu sóng mang $EB/\mu_0$ trên một đơn vị diện tích. Hãy so sánh tổng với công suất $EK$ mà nguồn phải cung cấp, trên một đơn vị diện tích, để giữ dòng điện $K$ chạy ngược chiều $E$. Tìm cả hướng của $\mathbf{E}$ tại tấm.
:::

::: answer exr:emw-radar-pulse
(a) \qty{0.10}{J}. (b) \qty{300}{m}. (c) \qty{3.3e-10}{kg m/s}, bằng động lượng giật lùi của radar.
:::

::: solution exr:emw-radar-pulse
(a) $U = Pt = \qty{100}{kW} \times \qty{1.0}{\mu s} = \qty{0.10}{J}$. (b) Đầu xung đi được $ct = \const{c} \times \qty{1.0e-6}{s} = \qty{300}{m}$ trước khi đuôi xung rời radar. (c) Theo @eq:emw-momentum, $p = U/c = \qty{0.10}{J}/\const{c} = \qty{3.3e-10}{kg m/s}$. Động lượng được bảo toàn, nên radar nhận cùng động lượng đó theo chiều ngược lại. Với một radar nặng một tấn, đó là tốc độ $\qty{3.3e-13}{m/s}$.
:::

::: answer exr:emw-tilted-sail
(c) $\tan\theta = 1/\sqrt{2}$, nên $\theta = 35{,}3^\circ$.
:::

::: solution exr:emw-tilted-sail
(a) Nhìn dọc theo chùm sáng, cánh buồm nghiêng che diện tích $A\cos\theta$, nên nó lấy công suất $IA\cos\theta$. (b) Trong thời gian $t$, ánh sáng chiếu vào cánh buồm mang động lượng $p = IA\cos\theta\,t/c$ dọc theo chùm sáng. Tách nó thành phần $p\cos\theta$ dọc theo pháp tuyến, hướng vào cánh buồm, và phần $p\sin\theta$ dọc theo cánh buồm. Ánh sáng phản xạ có cùng phần dọc theo cánh buồm và phần ngược lại dọc theo pháp tuyến. Vậy chỉ phần dọc theo pháp tuyến thay đổi, một lượng $2p\cos\theta$, và lực là $F = 2p\cos\theta/t = 2IA\cos^2\theta/c$, dọc theo pháp tuyến. (c) Pháp tuyến hợp với chùm sáng góc $\theta$, nên phần của $\mathbf{F}$ vuông góc với chùm sáng là $F\sin\theta = (2IA/c)\cos^2\theta\sin\theta$. Đạo hàm của $\cos^2\theta\sin\theta$ là $\cos^3\theta - 2\cos\theta\sin^2\theta = \cos\theta(\cos^2\theta - 2\sin^2\theta)$, bằng không khi $\tan^2\theta = 1/2$, tại $\theta = 35{,}3^\circ$. Ở đó $\cos^2\theta\sin\theta = 0{,}385$, nên cánh buồm nhận 38 phần trăm lực mà nó sẽ nhận nếu quay mặt về phía Mặt Trời.
:::

::: answer exr:emw-comet-grain
(a) $\beta = 0{,}11$. (b) \qty{28.0}{km/s}, chậm hơn Trái Đất khoảng 6 phần trăm. (c) Các hạt nhỏ hơn khoảng \qty{1.1}{\mu m}.
:::

::: solution exr:emw-comet-grain
(a) @eq:emw-beta cho $\beta = (\qty{0.57}{\mu m})/s$ với \qty{1000}{kg/m^3}, và $\beta$ tỉ lệ nghịch với $\rho$. Vậy $\beta = 0{,}574/(2{,}5 \times 2{,}0) = 0{,}11$. (b) Trên một đường tròn, $v^2/r = (1 - \beta)GM_\odot/r^2$, nên $v = \sqrt{(1 - \beta)GM_\odot/r} = \sqrt{0{,}885} \times \qty{29.8}{km/s} = \qty{28.0}{km/s}$. (c) Vật chuyển động với $v^2 = GM_\odot/r$. Với hạt, Mặt Trời có khối lượng $(1 - \beta)M_\odot$, và hạt thoát ra nếu động năng của nó lớn hơn độ sâu của giếng thế này: $\frac{1}{2}v^2 > (1 - \beta)GM_\odot/r$, tức $\frac{1}{2} > 1 - \beta$, hay $\beta > 1/2$. Với \qty{1000}{kg/m^3}, điều này là $s < \qty{0.574}{\mu m}/0{,}5 = \qty{1.1}{\mu m}$. Những hạt như thế rời sao chổi trên các quỹ đạo hở và bị thổi ra khỏi hệ Mặt Trời.
:::

::: answer exr:emw-flashlight
(a) \qty{3.3e-9}{N}. (b) \qty{3.0e8}{s}, khoảng mười năm. (c) \qty{1.2e-4}{m/s}.
:::

::: solution exr:emw-flashlight
(a) $F = P/c = \qty{1.0}{W}/\const{c} = \qty{3.3e-9}{N}$, về phía trước. (b) $a = F/m = \qty{3.3e-9}{m/s^2}$, nên $t = v/a = \qty{3.0e8}{s}$, tức 9,5 năm. (c) Ánh sáng mang động lượng $U/c = \qty{3.6e4}{J}/\const{c} = \qty{1.2e-4}{kg m/s}$, và tàu nhận cùng động lượng đó, nên $v = \qty{1.2e-4}{m/s}$, khoảng một phần mười milimét mỗi giây. Ánh sáng là một tên lửa kém: nó mang nhiều năng lượng so với động lượng của nó.
:::

::: answer exr:emw-dipole-receivers
(a) A, rồi C, rồi B: $1 : \tfrac{1}{2} : 0$. (b) Thẳng đứng, dọc theo ăng ten.
:::

::: solution exr:emw-dipole-receivers
(a) Ở cùng khoảng cách, cường độ đi theo $\sin^2\theta$, trong đó $\theta$ là góc tính từ trục của ăng ten. A ở $90^\circ$, C ở $45^\circ$ và B ở $0^\circ$, nên các cường độ theo tỉ lệ $1 : \tfrac{1}{2} : 0$. (b) Ở A, sóng truyền theo phương ngang và $\mathbf{E}$ của nó thẳng đứng, song song với ăng ten phát. Trường chỉ đẩy các electron của thanh dọc theo thanh khi thanh nằm dọc theo $\mathbf{E}$, nên thanh phải thẳng đứng. Một thanh nằm ngang không nhận được tín hiệu.
:::

::: answer exr:emw-dipole-distance
(a) \qty{0.010}{V/m}. (b) \qty{0.015}{V/m}. (c) 9.
:::

::: solution exr:emw-dipole-distance
Biên độ đi theo $\sin\theta/r$. (a) Xa gấp ba, theo cùng hướng: $\qty{0.030}{V/m}/3 = \qty{0.010}{V/m}$. (b) Ở cùng khoảng cách và $\theta = 30^\circ$: $\qty{0.030}{V/m} \times \sin 30^\circ = \qty{0.015}{V/m}$. (c) Cường độ đi theo $E^2$, nên nó nhỏ hơn $3^2 = 9$ lần.
:::

::: answer exr:emw-oven-lab
(a) $d = \qty{6.13}{cm}$, $c = \qty{3.01e8}{m/s}$. (b) $c = (3{,}01 \pm 0{,}08) \times 10^{8}$ m/s. (c) \qty{3.43e8}{m/s}. Hãy tin khoảng cách nhỏ hơn.
:::

::: solution exr:emw-oven-lab
(a) $d = (\qty{19.9}{cm} - \qty{1.5}{cm})/3 = \qty{6.13}{cm}$, và @eq:emw-oven-c cho $c = 2 \times \qty{0.0613}{m} \times \qty{2.45e9}{Hz} = \qty{3.01e8}{m/s}$. (b) Mỗi vị trí ở hai đầu có sai số \qty{0.3}{cm}, nên hiệu của chúng có sai số $\sqrt{2} \times \qty{0.3}{cm} = \qty{0.42}{cm}$, và $d$ có một phần ba sai số đó, \qty{0.14}{cm}, tức 2,3 phần trăm. Với 1 phần trăm cho tần số, tổng là $\sqrt{2{,}3^2 + 1^2} = 2{,}5$ phần trăm, nên $c = (3{,}01 \pm 0{,}08) \times 10^{8}$ m/s. (c) $c = 2 \times \qty{0.070}{m} \times \qty{2.45e9}{Hz} = \qty{3.43e8}{m/s}$, quá lớn. Trong một cái hộp, các điểm không bao giờ gần nhau hơn $\lambda/2$, và chúng xa nhau hơn theo một hướng mà sóng chạy xiên (@sec:emw-microwave-lab). Vậy khoảng cách nhỏ hơn là số đo tốt hơn của $\lambda/2$.
:::

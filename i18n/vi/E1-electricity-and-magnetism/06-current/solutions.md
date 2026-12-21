---
title: Lời giải
source: content/E1-electricity-and-magnetism/06-current/solutions.md
source_hash: "df4fe7e5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cur-ready
1. $W = q\,\Delta V = \qty{3.0e-6}{C} \times \qty{12}{V} = \qty{3.6e-5}{J}$. Công này dương, vì một điện tích dương đi tới nơi có điện thế thấp hơn.
2. $E = \Delta V/d = \qty{6.0}{V}/\qty{2.0e-3}{m} = \qty{3.0e3}{V/m}$.
3. Gia tốc bằng $F/m$, nên $v = Ft/m$.
4. $P = W/t = \qty{600}{J}/\qty{4.0}{s} = \qty{150}{W}$.
:::

::: answer chk:cur-current
1. Trong một phút, điện lượng $Q = It = \qty{2.0}{A} \times \qty{60}{s} = \qty{120}{C}$ đi qua, nên $N = Q/e = \qty{120}{C}/\const[4]{e} = 7{,}5 \times 10^{20}$ electron.
2. Không có điện tích nào dồn lại ở điểm nối, nên tổng dòng điện đi vào bằng tổng dòng điện đi ra. Dây 3 mang dòng điện $\qty{3.0}{A} - \qty{1.2}{A} = \qty{1.8}{A}$ đi ra khỏi điểm nối.
3. Theo @eq:cur-drift, $v_\mathrm{d} = I/(neA)$. Với cùng $I$ và $A$, tốc độ trôi trong dây A bằng một nửa tốc độ trôi trong dây B.
:::

::: answer chk:cur-ohm
1. Thể tích $LA$ không đổi, nên khi $L$ tăng gấp đôi thì $A$ giảm một nửa. Theo @eq:cur-wire-resistance, $R$ tăng $2 \times 2 = 4$ lần, thành $\qty{16}{Ω}$.
2. $R = \qty{5.0}{V}/\qty{0.25}{A} = \qty{20}{Ω}$, nên $I = \qty{12}{V}/\qty{20}{Ω} = \qty{0.60}{A}$.
3. Theo @eq:cur-drude-sigma, $\sigma = ne^2\tau/m$, nên độ dẫn điện tăng gấp đôi và điện trở suất giảm một nửa.
:::

::: answer chk:cur-emf
1. Điện trở trong lấy mất $\qty{1.60}{V} - \qty{1.40}{V} = \qty{0.20}{V}$, nên $r = \qty{0.20}{V}/\qty{0.50}{A} = \qty{0.40}{Ω}$.
2. $R = V^2/P = (\qty{230}{V})^2/\qty{60}{W} = \qty{880}{Ω}$. Ở một nửa hiệu điện thế, $P = V^2/R$ chỉ còn một phần tư, tức $\qty{15}{W}$. Thực ra ở $\qty{115}{V}$ dây tóc nguội hơn, nên điện trở của nó nhỏ hơn và công suất lớn hơn $\qty{15}{W}$ một chút.
3. Tải $R = r = \qty{2.0}{Ω}$ nhận công suất lớn nhất, $\mathcal{E}^2/4r = (\qty{12}{V})^2/(4 \times \qty{2.0}{Ω}) = \qty{18}{W}$.
:::

## Dòng điện và mật độ dòng điện

::: answer exr:cur-charger
(a) $\qty{1.1e4}{C}$. (b) $6{,}7 \times 10^{22}$ electron.
:::

::: solution exr:cur-charger
(a) $Q = It = \qty{2.0}{A} \times 1{,}5 \times \qty{3600}{s} = \qty{1.08e4}{C}$.

(b) $N = Q/e = \qty{1.08e4}{C}/\const[4]{e} = 6{,}7 \times 10^{22}$. Con số này vào khoảng một phần mười mol electron. Các electron không bị dùng hết: cũng chừng ấy electron quay về bộ sạc qua dây kia.
:::

::: answer exr:cur-beam
(a) $6{,}2 \times 10^{15}$ electron mỗi giây. (b) $2{,}1 \times 10^{8}$ electron trên mỗi mét.
:::

::: solution exr:cur-beam
(a) Mỗi giây có điện lượng $\qty{1.0e-3}{C}$ tới cuối ống, nên $N = \qty{1.0e-3}{C}/\const[4]{e} = 6{,}2 \times 10^{15}$ electron.

(b) Các electron tới trong một giây trải trên $\qty{3.0e7}{m}$ chùm. Vậy mỗi mét chứa $6{,}2 \times 10^{15}/(3{,}0 \times 10^{7}) = 2{,}1 \times 10^{8}$ electron. Đây là cùng lập luận như ở @der:cur-drift, với mật độ dài thay cho mật độ hạt: $I = \lambda e v$, trong đó $\lambda$ là số electron trên mỗi mét.
:::

::: answer exr:cur-step
(a) $\qty{1.6e6}{A/m^2}$ và $\qty{6.4e6}{A/m^2}$. (b) $\qty{1.2e-4}{m/s}$ và $\qty{4.7e-4}{m/s}$. (c) $\qty{0.027}{V/m}$ và $\qty{0.11}{V/m}$. (d) Do phương trình liên tục.
:::

::: solution exr:cur-step
(a) Dây to có $A = \pi(\qty{1.0e-3}{m})^2 = \qty{3.14e-6}{m^2}$, và $J = I/A = \qty{1.6e6}{A/m^2}$. Dây nhỏ có tiết diện bằng một phần tư, nên $J = \qty{6.4e6}{A/m^2}$.

(b) $v_\mathrm{d} = J/(ne)$. Với dây to, $\qty{1.59e6}{A/m^2}/(\qty{8.47e28}{m^-3} \times \const[4]{e}) = \qty{1.2e-4}{m/s}$, và với dây nhỏ thì gấp bốn lần, $\qty{4.7e-4}{m/s}$.

(c) $E = \rho J$: $\qty{1.68e-8}{Ω m} \times \qty{1.59e6}{A/m^2} = \qty{0.027}{V/m}$ trong dây to và $\qty{0.11}{V/m}$ trong dây nhỏ.

(d) Ở trạng thái dừng, điện tích nằm giữa hai tiết diện bất kì không thay đổi. Theo @eq:cur-continuity, dòng điện đi vào một mặt kín bao quanh chỗ nối bằng dòng điện đi ra khỏi nó. Các electron đi nhanh hơn trong dây nhỏ, giống như nước chảy nhanh hơn ở chỗ hẹp của một đường ống.
:::

::: answer exr:cur-aluminium-drift
(a) $\qty{1.81e29}{m^-3}$. (b) $\qty{1.1e-4}{m/s}$. (c) Nhỏ hơn, vào khoảng một nửa.
:::

::: solution exr:cur-aluminium-drift
(a) Một mét khối chứa $\qty{2.70e3}{kg}/\qty{0.02698}{kg/mol} = \qty{1.001e5}{mol}$ nguyên tử, tức là $\qty{1.001e5}{mol} \times \const[4]{N_A} = 6{,}03 \times 10^{28}$ nguyên tử. Mỗi nguyên tử góp ba electron, nên $n = \qty{1.81e29}{m^-3}$.

(b) $A = \pi(\qty{1.0e-3}{m})^2 = \qty{3.14e-6}{m^2}$, và $v_\mathrm{d} = I/(neA) = \qty{10}{A}/(\qty{1.81e29}{m^-3} \times \const[4]{e} \times \qty{3.14e-6}{m^2}) = \qty{1.1e-4}{m/s}$.

(c) Đồng có $n = \qty{8.47e28}{m^-3}$, nên cùng dòng điện đó cần tốc độ trôi $\qty{2.3e-4}{m/s}$ trong đồng, lớn gấp khoảng hai lần. Nhôm có nhiều electron tự do hơn trong mỗi mét khối, nên mỗi electron chỉ cần trôi chậm hơn mà vẫn chuyển được cùng một điện lượng mỗi giây.
:::

::: answer exr:cur-leaky-sphere
(a) $I = \sigma Q/\epsilon_0$. (c) $Q = Q_0\,\mathrm{e}^{-t/\tau}$, với $\tau \approx \qty{900}{s}$, tức là 15 phút.
:::

::: hint exr:cur-leaky-sphere
Theo định luật Gauss, thông lượng của $\mathbf{E}$ qua một mặt cầu bất kì bao quanh điện tích bằng $Q/\epsilon_0$, dù bán kính của mặt cầu là bao nhiêu. Nhân với $\sigma$ để được thông lượng của $\mathbf{J}$, chính là dòng điện đi ra. Dòng điện đi ra là tốc độ giảm của $Q$. Với câu (d), hãy nghĩ tới bề mặt của các vật cách điện, chứ không phải tới không khí.
:::

## Điện trở và điện trở suất

::: answer exr:cur-pt100
(a) $\qty{100}{°C}$. (b) $\qty{24.9}{°C}$. (c) Cao hơn thực tế khoảng $\qty{1}{K}$.
:::

::: solution exr:cur-pt100
(a) Từ $R = R_0(1 + \alpha\,\Delta T)$ ta có $\Delta T = (R/R_0 - 1)/\alpha = 0{,}385/\qty{3.85e-3}{1/K} = \qty{100}{K}$, nên nhiệt độ là $\qty{100}{°C}$. Đây chính là điểm dùng để định ra $\alpha$ cho loại nhiệt kế này.

(b) $\Delta T = 0{,}096/\qty{3.85e-3}{1/K} = \qty{24.9}{K}$, nên nhiệt độ là $\qty{24.9}{°C}$.

(c) Mỗi kelvin làm điện trở thay đổi $\qty{100}{Ω} \times \qty{3.85e-3}{1/K} = \qty{0.385}{Ω/K}$. Vậy $\qty{0.4}{Ω}$ dây thừa được đọc thành $\qty{1.0}{K}$ cao hơn thực tế. Các máy đo tốt đo hiệu điện thế bằng một cặp dây thứ hai không có dòng điện chạy qua.
:::

::: answer exr:cur-filament
(a) $\qty{880}{Ω}$. (b) $\qty{59}{Ω}$; $\qty{3.9}{A}$ và $\qty{900}{W}$. (c) Khoảng $\qty{0.8}{m}$.
:::

::: solution exr:cur-filament
(a) $R = V^2/P = (\qty{230}{V})^2/\qty{60}{W} = \qty{882}{Ω}$.

(b) Khi nguội, điện trở suất nhỏ hơn 15 lần, nên $R = \qty{882}{Ω}/15 = \qty{59}{Ω}$. Ở thời điểm bật đèn, $I = \qty{230}{V}/\qty{59}{Ω} = \qty{3.9}{A}$ và $P = (\qty{230}{V})^2/\qty{59}{Ω} = \qty{900}{W}$, lớn gấp 15 lần công suất bình thường. Dây tóc nóng lên trong vài phần trăm giây, và dòng điện giảm về giá trị bình thường của nó, $\qty{0.26}{A}$.

(c) Điện trở suất khi nóng là $15 \times \qty{5.28e-8}{Ω m} = \qty{7.9e-7}{Ω m}$, và tiết diện là $\pi(\qty{15e-6}{m})^2 = \qty{7.1e-10}{m^2}$. Theo @eq:cur-wire-resistance, $L = RA/\rho = \qty{882}{Ω} \times \qty{7.1e-10}{m^2}/\qty{7.9e-7}{Ω m} = \qty{0.79}{m}$. Một dây tóc thẳng dài như vậy không vừa trong bóng đèn. Ngoài ra, khi cuộn thành lò xo, mỗi vòng sưởi ấm các vòng bên cạnh, nên ít nhiệt bị mất hơn và dây tóc cần ít công suất hơn để giữ nóng.
:::

::: answer exr:cur-drude-aluminium
(a) $\qty{7.4e-15}{s}$. (b) $\qty{15}{nm}$, khoảng 60 lần khoảng cách giữa các nguyên tử.
:::

::: solution exr:cur-drude-aluminium
(a) Theo @eq:cur-drude-sigma, $\tau = m/(ne^2\rho) = \const[4]{m_e}/(\qty{1.81e29}{m^-3} \times (\const[4]{e})^2 \times \qty{2.65e-8}{Ω m}) = \qty{7.4e-15}{s}$.

(b) $\ell = v\tau = \qty{2.0e6}{m/s} \times \qty{7.4e-15}{s} = \qty{1.5e-8}{m}$. Mỗi mét khối có $n_\mathrm{a} = 6{,}03 \times 10^{28}$ nguyên tử, nên $n_\mathrm{a}^{-1/3} = \qty{2.6e-10}{m}$. Giữa hai va chạm, electron đi qua khoảng 60 nguyên tử. Cũng như với đồng, các electron không va vào từng ion: lí thuyết lượng tử chỉ ra rằng một mạng ion hoàn hảo hoàn toàn không làm tán xạ electron.
:::

::: answer exr:cur-tapered
(a) $R = \rho L/(\pi ab)$. (c) $\qty{1.1e-3}{Ω}$.
:::

::: hint exr:cur-tapered
Bán kính tại $x$ là $a + (b - a)x/L$, và lát mỏng có điện trở $\rho\,\mathrm{d}x/(\pi(a + (b - a)x/L)^2)$. Lấy tích phân từ $0$ tới $L$ với biến mới $u = a + (b - a)x/L$. Với câu (d), hãy nghĩ về hướng của dòng điện ở gần thành nghiêng của thanh.
:::

## Suất điện động và công suất

::: answer exr:cur-extension-cord
(a) $\qty{0.45}{Ω}$. (b) $\qty{4.5}{V}$. (c) $\qty{45}{W}$.
:::

::: solution exr:cur-extension-cord
(a) Dòng điện đi qua $\qty{40}{m}$ dây đồng, nên $R = \rho L/A = \qty{1.68e-8}{Ω m} \times \qty{40}{m}/\qty{1.5e-6}{m^2} = \qty{0.45}{Ω}$.

(b) $V = IR = \qty{10}{A} \times \qty{0.45}{Ω} = \qty{4.5}{V}$, khoảng 2 phần trăm của $\qty{230}{V}$.

(c) $P = I^2R = (\qty{10}{A})^2 \times \qty{0.45}{Ω} = \qty{45}{W}$.

(d) Công suất $\qty{45}{W}$ làm nóng dây nối. Khi được tháo ra hết, dây truyền nhiệt này cho không khí dọc theo cả $\qty{20}{m}$ chiều dài. Khi còn trên lô cuốn, các vòng dây nằm chồng lên nhau, nhiệt bị giữ lại bên trong, và lớp nhựa có thể chảy.
:::

::: answer exr:cur-ohm-formula
(a) $a = k\mathcal{E}A/\rho$ và $b = rA/\rho$. (b) Suất điện động phụ thuộc vào các nhiệt độ; các điện trở thì không.
:::

::: solution exr:cur-ohm-formula
(a) Dây thử có điện trở $\rho x/A$. Theo @eq:cur-loop-current, $I = \mathcal{E}/(r + \rho x/A)$. Nhân cả tử và mẫu với $A/\rho$:
$$ X = kI = \frac{k\mathcal{E}A/\rho}{rA/\rho + x} . $$
Đây là công thức của Ohm với $a = k\mathcal{E}A/\rho$ và $b = rA/\rho$. Vậy $b$ là chiều dài của đoạn dây thử có điện trở bằng điện trở của cặp nhiệt điện cùng phần còn lại của mạch.

(b) Suất điện động của một cặp nhiệt điện phụ thuộc vào hiệu nhiệt độ giữa các mối hàn của nó, nên $a$ thay đổi theo các nhiệt độ đó. Các điện trở $r$ và $\rho x/A$ hầu như không phụ thuộc vào nhiệt độ của các mối hàn, nên $b$ giữ nguyên.
:::

::: answer exr:cur-cell-record
(a) $\qty{9.8}{A}$ và $\qty{3.9}{W}$. (b) $\qty{0.50}{A}$, $\qty{0.75}{W}$ và 95 %. (c) $\qty{0.43}{W}$.
:::

::: solution exr:cur-cell-record
(a) $I = \mathcal{E}/r = \qty{1.582}{V}/\qty{0.161}{Ω} = \qty{9.8}{A}$. Theo @eq:cur-max-power, $P_\mathrm{max} = \mathcal{E}^2/4r = (\qty{1.582}{V})^2/(4 \times \qty{0.161}{Ω}) = \qty{3.9}{W}$, với tải $\qty{0.161}{Ω}$.

(b) $I = \qty{1.582}{V}/(\qty{3.0}{Ω} + \qty{0.161}{Ω}) = \qty{0.50}{A}$, $P = I^2R = \qty{0.75}{W}$, và $\eta = R/(R + r) = 3{,}0/3{,}161 = 0{,}95$.

(c) $I = \qty{1.48}{V}/\qty{3.9}{Ω} = \qty{0.38}{A}$ và $P = I^2R = \qty{0.43}{W}$, lớn hơn một nửa một chút. Bóng đèn tối hơn nhiều, dù hiệu điện thế khi hở mạch của hai pin chỉ chênh nhau 7 %.
:::

::: answer exr:cur-two-loads
(b) $\qty{4.0}{Ω}$. (c) $\mathcal{E} = \qty{8.5}{V}$; hiệu suất là 33 % với tải $\qty{1.0}{Ω}$ và 67 % với tải $\qty{4.0}{Ω}$.
:::

::: hint exr:cur-two-loads
Đặt $R_1/(R_1 + r)^2 = R_2/(R_2 + r)^2$, khai triển, rồi chuyển mọi số hạng sang một vế. Thừa số $R_2 - R_1$ sẽ xuất hiện. Với câu (c), trước hết hãy tìm cường độ dòng điện qua tải $\qty{1.0}{Ω}$ từ $P = I^2R$.
:::

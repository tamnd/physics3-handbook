---
title: Lời giải
source: content/E1-electricity-and-magnetism/06-current/solutions.md
source_hash: "64620171"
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

::: answer chk:cur-circuits
1. Cặp mắc song song có $(\qty{3.0}{Ω} \times \qty{6.0}{Ω})/\qty{9.0}{Ω} = \qty{2.0}{Ω}$, và khi mắc nối tiếp với $\qty{4.0}{Ω}$ thì cho $\qty{6.0}{Ω}$.
2. Theo @eq:cur-divider, $V_\text{out} = \qty{12}{V} \times 2{,}2/6{,}9 = \qty{3.8}{V}$.
3. Ampe kế là một đoản mạch qua hai cực của ắc quy: $I = \qty{12}{V}/(\qty{0.05}{Ω} + \qty{0.02}{Ω}) \approx \qty{170}{A}$. Đồng hồ nhận $I^2R \approx \qty{1.5}{kW}$. Cầu chì của nó đứt ngay, hoặc, nếu không có cầu chì, đồng hồ bị cháy. Ampe kế phải mắc nối tiếp, không bao giờ mắc vào hai cực của một nguồn.
:::

::: answer chk:cur-rc
1. $RC = \qty{47e-6}{F} \times \qty{22e3}{Ω} = \qty{1.03}{s}$, và để đạt 90 % cần $2{,}30\,RC = \qty{2.4}{s}$.
2. Toàn bộ năng lượng của tụ điện, $\frac12 CV^2 = \frac12 \times \qty{10e-6}{F} \times (\qty{100}{V})^2 = \qty{0.050}{J}$, biến thành nhiệt. Nó không phụ thuộc vào $R$: một $R$ nhỏ lấy năng lượng đó nhanh, và một $R$ lớn lấy nó chậm.
3. Tụ điện đã được nạp đầy, nên $I = 0$. Hiệu điện thế giữa hai đầu $R$ bằng $IR = 0$, và tụ điện có toàn bộ suất điện động $\mathcal{E}$.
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

(b) $v_\mathrm{d} = J/(ne)$. Với dây to, $\qty{1.59e6}{A/m^2}/(\qty{8.47e28}{m^-3} \times \const[4]{e}) = \qty{1.17e-4}{m/s}$, và với dây nhỏ thì gấp bốn lần, $\qty{4.7e-4}{m/s}$.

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
(a) $I = \sigma Q/\epsilon_0$. (b) Dòng điện đi ra là tốc độ giảm của điện tích, $I = -\mathrm{d}Q/\mathrm{d}t$, nên $\mathrm{d}Q/\mathrm{d}t = -\sigma Q/\epsilon_0 = -Q/\tau$. (c) $Q = Q_0\,\mathrm{e}^{-t/\tau}$, với $\tau = \epsilon_0/\sigma \approx \qty{900}{s}$, tức là 15 phút. (d) Vào một ngày ẩm, một lớp nước mỏng phủ lên bề mặt của các vật cách điện giữ thanh kim loại và các lá. Lớp nước này dẫn điện tốt hơn nhiều so với không khí, nên điện tích thoát đi dọc theo các bề mặt đó.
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
(a) $R = \rho L/(\pi ab)$. (b) Với $b = a$, kết quả là $\rho L/(\pi a^2)$, đúng với dây dẫn của @eq:cur-wire-resistance. (c) $\qty{1.1e-3}{Ω}$. (d) Không. Ở gần thành nghiêng, dòng điện chạy dọc theo thành, nên nó có một thành phần theo bán kính, và mật độ dòng điện không đều trên một lát. Kết quả là một phép gần đúng tốt khi bán kính thay đổi chậm, $|b - a| \ll L$.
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
(a) Một tải $R$ nhận $P = \mathcal{E}^2R/(R + r)^2$. Hai công suất bằng nhau cho $R_1(R_2 + r)^2 = R_2(R_1 + r)^2$, tức là $(R_2 - R_1)(R_1R_2 - r^2) = 0$. Vậy với $R_1 \neq R_2$, hai công suất bằng nhau khi và chỉ khi $R_1R_2 = r^2$. (b) $\qty{4.0}{Ω}$. (c) $\mathcal{E} = \qty{8.5}{V}$; hiệu suất là 33 % với tải $\qty{1.0}{Ω}$ và 67 % với tải $\qty{4.0}{Ω}$.
:::

::: hint exr:cur-two-loads
Đặt $R_1/(R_1 + r)^2 = R_2/(R_2 + r)^2$, khai triển, rồi chuyển mọi số hạng sang một vế. Thừa số $R_2 - R_1$ sẽ xuất hiện. Với câu (c), trước hết hãy tìm cường độ dòng điện qua tải $\qty{1.0}{Ω}$ từ $P = I^2R$.
:::

## Mạch điện

::: answer exr:cur-network
(a) $\qty{9.0}{Ω}$. (b) $\qty{1.33}{A}$. (c) $R_1$: $\qty{1.33}{A}$ và $\qty{10.7}{W}$; $R_2$: $\qty{0.33}{A}$ và $\qty{1.3}{W}$; $R_3$: $\qty{1.0}{A}$ và $\qty{4.0}{W}$.
:::

::: solution exr:cur-network
(a) Theo @eq:cur-parallel, cặp điện trở có $(\qty{12}{Ω} \times \qty{4.0}{Ω})/\qty{16}{Ω} = \qty{3.0}{Ω}$. Khi mắc nối tiếp với $R_1$, @eq:cur-series cho $R_\text{eq} = \qty{9.0}{Ω}$.

(b) $I = \qty{12}{V}/\qty{9.0}{Ω} = \qty{1.33}{A}$.

(c) Toàn bộ dòng điện này đi qua $R_1$, điện trở này lấy $\qty{1.33}{A} \times \qty{6.0}{Ω} = \qty{8.0}{V}$ và nhận công suất $I^2R_1 = \qty{10.7}{W}$. Cặp điện trở có $\qty{4.0}{V}$ còn lại. Vậy $R_2$ mang $\qty{4.0}{V}/\qty{12}{Ω} = \qty{0.33}{A}$ với $\qty{1.3}{W}$, và $R_3$ mang $\qty{4.0}{V}/\qty{4.0}{Ω} = \qty{1.0}{A}$ với $\qty{4.0}{W}$. Các dòng điện của cặp cộng lại bằng $\qty{1.33}{A}$, đúng như quy tắc nút đòi hỏi, và các công suất cộng lại bằng $\qty{16}{W} = \qty{12}{V} \times \qty{1.33}{A}$.
:::

::: answer exr:cur-meter-design
(a) $\qty{0.050}{Ω}$. (b) $\qty{9.95}{kΩ}$. (c) Ampe kế có $\qty{0.050}{Ω}$ và vôn kế có $\qty{10.0}{kΩ}$.
:::

::: solution exr:cur-meter-design
(a) Khi lệch hết thang đo, cuộn dây nhận $\qty{1.0}{mA}$ và có hiệu điện thế $\qty{1.0e-3}{A} \times \qty{50}{Ω} = \qty{0.050}{V}$. Điện trở mắc song song có cùng hiệu điện thế và phải nhận phần dòng điện còn lại, $\qty{0.999}{A}$. Vậy nó bằng $\qty{0.050}{V}/\qty{0.999}{A} = \qty{0.050}{Ω}$.

(b) Khi lệch hết thang đo, cường độ dòng điện là $\qty{1.0}{mA}$ ứng với $\qty{10}{V}$, nên điện trở tổng cộng là $\qty{10}{V}/\qty{1.0e-3}{A} = \qty{10.0}{kΩ}$, và điện trở mắc nối tiếp là $\qty{10.0}{kΩ} - \qty{50}{Ω} = \qty{9.95}{kΩ}$.

(c) Ampe kế gồm $\qty{50}{Ω}$ và $\qty{0.050}{Ω}$ mắc song song, tức là $\qty{0.050}{Ω}$. Giá trị này nhỏ, nên dụng cụ đo làm thay đổi rất ít dòng điện của một nhánh. Vôn kế có $\qty{10.0}{kΩ}$. Giá trị này lớn so với phần lớn các điện trở của một mạch, nên nó lấy rất ít dòng điện. Một đồng hồ số $\qty{10}{MΩ}$ tốt hơn một nghìn lần.
:::

::: answer exr:cur-bridge
(b) $\qty{330}{Ω}$.
:::

::: solution exr:cur-bridge
(a) Khi không có dòng điện qua đồng hồ, mỗi cặp là một mạch chia điện áp không tải. Theo @eq:cur-divider, hai điểm có hiệu điện thế $\mathcal{E}R_2/(R_1 + R_2)$ và $\mathcal{E}R_4/(R_3 + R_4)$ so với cực âm. Không có dòng điện chạy khi và chỉ khi hai giá trị này bằng nhau, tức là $R_2/(R_1 + R_2) = R_4/(R_3 + R_4)$. Lấy nghịch đảo và trừ 1 ở mỗi vế: $R_1/R_2 = R_3/R_4$.

(b) $R_4 = R_2R_3/R_1 = \qty{150}{Ω} \times \qty{220}{Ω}/\qty{100}{Ω} = \qty{330}{Ω}$.

(c) Điều kiện chỉ chứa bốn điện trở. Suất điện động nhân cả hai hiệu điện thế với cùng một thừa số, và khi không có dòng điện chạy qua thì đồng hồ không tham gia vào mạch. Vì vậy một nguồn rẻ tiền và một đồng hồ nhạy có điện trở bất kì so sánh được một điện trở chưa biết với các điện trở đã biết với độ chính xác cao.
:::

::: answer exr:cur-mixed-cells
(a) Pin mới cung cấp $\qty{0.731}{A}$, pin cũ nhận $\qty{4.6}{mA}$ theo chiều ngược, và bóng đèn có $\qty{0.727}{A}$. (b) $\qty{0.15}{A}$; các điện trở trong lãng phí $\qty{0.023}{W}$, và pin mới mất $\qty{0.24}{W}$.
:::

::: hint exr:cur-mixed-cells
Gọi $V$ là hiệu điện thế giữa hai đầu bóng đèn. Viết dòng điện của mỗi viên pin theo $V$, rồi dùng quy tắc nút tại đầu trên của bóng đèn.
:::

::: solution exr:cur-mixed-cells
(a) Gọi $V$ là hiệu điện thế giữa hai đầu bóng đèn. Các dòng điện đi ra từ các cực dương là $I_1 = (\mathcal{E}_1 - V)/r_1$ và $I_2 = (\mathcal{E}_2 - V)/r_2$, và quy tắc nút cho $I_1 + I_2 = V/R$, như trong @ex:cur-two-loop. Vậy
$$ V = \frac{\mathcal{E}_1/r_1 + \mathcal{E}_2/r_2}{1/r_1 + 1/r_2 + 1/R} . $$
Với các suất điện động tính bằng vôn và các điện trở tính bằng ôm, biểu thức này bằng $(8{,}000 + 1{,}8125)/(5{,}00 + 1{,}25 + 0{,}50) = 1{,}4537$, nên $V = \qty{1.4537}{V}$. Khi đó $I_1 = (\qty{1.60}{V} - \qty{1.4537}{V})/\qty{0.20}{Ω} = \qty{0.731}{A}$, $I_2 = (\qty{1.45}{V} - \qty{1.4537}{V})/\qty{0.80}{Ω} = \qty{-4.6}{mA}$, và bóng đèn có $\qty{1.4537}{V}/\qty{2.0}{Ω} = \qty{0.727}{A}$. Pin cũ không cung cấp gì: một dòng điện nhỏ đi vào cực dương của nó.

(b) Khi không có bóng đèn, chỉ còn một mạch vòng, với hai suất điện động ngược nhau: $I = (\qty{1.60}{V} - \qty{1.45}{V})/(\qty{0.20}{Ω} + \qty{0.80}{Ω}) = \qty{0.15}{A}$. Các điện trở trong nhận $I^2(r_1 + r_2) = \qty{0.023}{W}$. Pin mới cung cấp $\mathcal{E}_1I = \qty{0.24}{W}$, và pin cũ nhận $\mathcal{E}_2I = \qty{0.22}{W}$, phần này chỉ làm nó nóng lên, vì một pin khô không thể nạp điện được.

(c) Pin cũ không góp thêm gì cho bóng đèn và làm cạn pin mới ngay cả khi đèn pin đã tắt. Với $\qty{0.15}{A}$, một pin AA mới có khoảng $\qty{2.5}{A h}$ sẽ hết điện trong chưa tới một ngày, và một pin khô bị ép nhận dòng điện có thể bị chảy nước.
:::

## Mạch RC

::: answer exr:cur-wiper
(a) $\qty{4.7}{s}$. (b) $\qty{3.3}{s}$. (c) $\qty{310}{kΩ}$.
:::

::: solution exr:cur-wiper
(a) $RC = \qty{100e3}{Ω} \times \qty{47e-6}{F} = \qty{4.7}{s}$.

(b) Theo @eq:cur-rc-charge, $1 - e^{-t/RC} = 1/2$ cho $t = RC\ln 2 = \qty{3.3}{s}$.

(c) $R = t/(C\ln 2) = \qty{10}{s}/(\qty{47e-6}{F} \times 0{,}693) = \qty{310}{kΩ}$. Núm chỉnh thời gian trễ là một biến trở.
:::

::: answer exr:cur-rc-record
(a) $\qty{1.07}{s}$. (b) $\qty{0.74}{s}$. (c) $\qty{1.34}{mJ}$ và $\qty{0.21}{mJ}$; phần chênh lệch đã biến thành nhiệt trong điện trở.
:::

::: solution exr:cur-rc-record
(a) Theo @eq:cur-rc-discharge, $N_0/N = e^{t/RC}$, nên $RC = t/\ln(N_0/N) = \qty{2.0}{s}/\ln(1023/157) = \qty{1.07}{s}$. Hai số đọc cho một giá trị phụ thuộc vào sai số ngẫu nhiên của chính hai số đọc đó. Phép khớp dùng 66 số đọc, nên các sai số của chúng bù trừ nhau một phần, và đồ thị cho thấy các điểm có nằm trên một đường thẳng hay không, điều này kiểm tra mô hình.

(b) $V$ giảm một nửa sau $RC\ln 2 = \qty{1.071}{s} \times 0{,}693 = \qty{0.74}{s}$. Sau hai khoảng thời gian như vậy, $\qty{1.48}{s}$, số đọc phải giảm còn $1023/4 = 256$; bảng số liệu cho 251 tại $\qty{1.5}{s}$.

(c) Theo @eq:cap-energy, $\frac12 CV^2 = \frac12 \times \qty{107e-6}{F} \times (\qty{5.00}{V})^2 = \qty{1.34}{mJ}$ lúc đầu, và $\frac12 \times \qty{107e-6}{F} \times (\qty{1.965}{V})^2 = \qty{0.21}{mJ}$ tại $\qty{1.0}{s}$. Phần chênh lệch, $\qty{1.13}{mJ}$, đã biến thành nhiệt trong điện trở, và một phần nhỏ trong chân ra của bo mạch.
:::

::: answer exr:cur-rc-steps
(b) $\frac14 C\mathcal{E}^2$, bằng một nửa nhiệt lượng của một bước. (c) Nạp điện chậm, với một nguồn có hiệu điện thế tăng lên cao hơn hiệu điện thế của tụ điện một chút.
:::

::: hint exr:cur-rc-steps
Trong (a), hiệu điện thế giữa hai đầu điện trở bắt đầu từ $V_b - V_a$ và giảm theo $e^{-t/RC}$. Lấy tích phân của $I^2R$ theo thời gian, như trong @der:cur-rc-energy.
:::

::: solution exr:cur-rc-steps
(a) Hiệu điện thế giữa hai đầu điện trở bắt đầu từ $V_b - V_a$ và giảm theo $e^{-t/RC}$, theo cùng các bước như trong @der:cur-rc-charge. Vậy $I = [(V_b - V_a)/R]\,e^{-t/RC}$, và nhiệt lượng là $\int_0^\infty I^2R\,\mathrm{d}t = [(V_b - V_a)^2/R] \times RC/2 = \frac12 C(V_b - V_a)^2$. Với $V_a = 0$ và $V_b = \mathcal{E}$, đây chính là @eq:cur-rc-heat.

(b) Mỗi bước có $V_b - V_a = \mathcal{E}/2$, nên mỗi bước cho $\frac12 C\mathcal{E}^2/4$, và hai bước cho $\frac14 C\mathcal{E}^2$. Con số này bằng một nửa nhiệt lượng của một bước duy nhất, trong khi cuối cùng tụ điện có cùng năng lượng $\frac12 C\mathcal{E}^2$.

(c) Mỗi bước trong $N$ bước có $V_b - V_a = \mathcal{E}/N$, nên nhiệt lượng là $N \times \frac12 C(\mathcal{E}/N)^2 = \frac12 C\mathcal{E}^2/N$. Nó tiến tới không khi $N$ tăng. Một nguồn luôn cao hơn hiệu điện thế của tụ điện một chút, và tăng chậm theo nó, hầu như không gây hao phí. Một số mạch cần dùng ít năng lượng nạp điện cho các tụ điện của chúng theo cách này.
:::

::: answer exr:cur-pwm
(a) $\qty{0.10}{s}$ và $\qty{2.04}{ms}$. (b) $\qty{2.513}{V}$ và $\qty{2.487}{V}$. (c) $\qty{25.5}{mV}$ theo cả hai cách.
:::

::: solution exr:cur-pwm
(a) $RC = \qty{10e3}{Ω} \times \qty{10e-6}{F} = \qty{0.10}{s}$, và $T_\mathrm{p} = 1/\qty{490}{Hz} = \qty{2.04e-3}{s}$.

(b) $\beta = e^{-T_\mathrm{p}/(2RC)} = e^{-0{,}0102} = 0{,}98985$. Theo @eq:cur-rc-square, $V_\text{max} = \qty{5.0}{V}/1{,}98985 = \qty{2.513}{V}$ và $V_\text{min} = \qty{2.513}{V} \times 0{,}98985 = \qty{2.487}{V}$.

(c) Độ thay đổi là $V_\text{max} - V_\text{min} = \qty{25.5}{mV}$, và $V_0T_\mathrm{p}/(4RC) = \qty{5.0}{V} \times \qty{2.04e-3}{s}/\qty{0.40}{s} = \qty{25.5}{mV}$. Hai giá trị khớp nhau tốt hơn 0,1 %, vì $T_\mathrm{p}$ nhỏ hơn $RC$ rất nhiều. Lối ra là một hiệu điện thế ổn định $\qty{2.5}{V}$ với một độ gợn nhỏ, bằng giá trị trung bình của sóng vuông. Khi thời gian bật dài hơn thời gian tắt, giá trị trung bình cao hơn: đây là cách một vi điều khiển tạo ra một hiệu điện thế ổn định từ một chân chỉ có thể bật hoặc tắt.
:::

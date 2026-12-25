---
title: Lời giải
source: content/Q1-modern-physics/10-space-quantization/solutions.md
source_hash: "99c6a25e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stg-atomic-magnets
1. Mômen động lượng $m_\mathrm{e}vr$ giữ nguyên nên tốc độ giảm một nửa. Một vòng dài gấp đôi mà tốc độ chỉ còn một nửa, nên mất thời gian gấp bốn, và dòng điện giảm còn một phần tư. Diện tích tăng bốn lần, nên mômen $IA$ không đổi, đúng như @eq:stg-orbital-moment.
2. $B = k_\mathrm{B}T/\mu_\mathrm{B} = \qty{0.02585}{eV}/\qty{5.788e-5}{eV/T} = \qty{447}{T}$, cỡ mười lần từ trường không đổi mạnh nhất trong phòng thí nghiệm.
3. Theo @eq:stg-larmor, $\omega_\mathrm{L} = \qty{8.794e10}{C/kg} \times \qty{0.5}{T} = \qty{4.397e10}{rad/s}$. Một vòng mất $2\pi/\omega_\mathrm{L} = \qty{1.43e-10}{s}$, tức $\qty{0.143}{ns}$.
:::

::: answer chk:stg-gradient
1. Nó chỉ làm mômen quay. Lực lên hai cực bằng nhau và ngược chiều, nên lực tổng bằng không, @eq:stg-force.
2. Lực tăng gấp đôi, gia tốc và độ lệch cũng vậy, vì thời gian trong nam châm không đổi.
3. $\mu_z > \mu/2$ nghĩa là $\cos\theta > \tfrac12$. Theo @eq:stg-uniform-cos, $\cos\theta$ trải đều trên một khoảng dài 2, và phần này dài $\tfrac12$. Vậy một phần tư số mômen thoả mãn.
:::

::: answer chk:stg-experiment
1. Trong chất khí, các nguyên tử va chạm liên tục, làm quay cả mômen lẫn đường đi của chúng. Cú đẩy ngang của từ trường sẽ mất hút giữa các va chạm. Trong một chùm ở chân không, mỗi nguyên tử bay thẳng, và độ lệch của nó cho thấy chính $\mu_z$ của nó.
2. Theo @eq:stg-splitting với $K = 2k_\mathrm{B}T$, độ tách tỉ lệ với $1/T$. Nó tăng lên $\qty{0.281}{mm} \times 1323/1000 = \qty{0.372}{mm}$. Lò nguội hơn cũng cho ít nguyên tử hơn, nên tấm kính cần phơi lâu hơn.
3. Lưỡi dao nằm phía trên chỗ giữa khe. Các nguyên tử ở hai đầu khe bay xa lưỡi dao hơn, nơi gradient yếu hơn, nên bị lệch ít hơn.
:::

::: answer chk:stg-spin
1. Bảy chùm, mỗi chùm ứng với một giá trị $m_l$ từ $-3$ đến $3$.
2. Electron của hiđrô có spin với $m_s = \pm\tfrac12$ và mômen từ cỡ một magneton Bohr, @eq:stg-spin-moment. Hai giá trị của $\mu_z$ cho hai chùm, dù quỹ đạo không có mômen từ.
3. Vẫn hai dải, nhưng với $\mu_z = \pm\tfrac12\mu_\mathrm{B}$. Vậy chúng chỉ cách nhau một nửa, cỡ $\qty{0.10}{mm}$ ở giữa vết.
:::

::: answer chk:stg-filters
1. Theo @eq:stg-tilted, $\cos^2 30^\circ = \tfrac34$ số nguyên tử đi qua.
2. Một nửa số nguyên tử qua bộ lọc $+x$. Bộ lọc $-x$ quay $180^\circ$ so với $+x$, nên không nguyên tử nào trong số ấy qua được nó. Tỉ lệ là $\tfrac12 \times 0 = 0$.
3. Nam châm $x$ cho mỗi nguyên tử một trong hai kết quả, $S_x = +\tfrac12\hbar$ hoặc $-\tfrac12\hbar$, và mỗi kết quả là một cú đẩy về một phía. Không nguyên tử nào cho $S_x = 0$, nên không nguyên tử nào bay thẳng.
:::

::: answer chk:stg-zeeman
1. Theo @eq:stg-zeeman-df, $\Delta f = \qty{14.0}{GHz/T} \times \qty{2.0}{T} = \qty{28.0}{GHz}$.
2. Trong mỗi bước nhảy, $m_l$ của mức con trên trừ $m_l$ của mức con dưới bằng $0$ hoặc $\pm 1$. Cả hai mức có cùng khoảng cách $\mu_\mathrm{B}B$, nên năng lượng photon bằng $E_\mathrm{ph}$ cộng với hiệu này nhân $\mu_\mathrm{B}B$, và chỉ nhận ba giá trị. Năm mức con cho chín bước nhảy, nhưng chỉ ba mức năng lượng.
3. Từ trường của vết đen hướng gần dọc theo đường ngắm, nên Hale nhìn dọc theo từ trường. Nhìn theo hướng ấy thì vạch giữa biến mất, chỉ còn hai vạch ngoài, phân cực tròn theo hai chiều ngược nhau.
:::

::: answer chk:stg-magnet-lab
1. Theo @eq:stg-axis-gradient, gradient biến thiên theo $1/z^4$, và lực $\mu'G$ cũng vậy. Khoảng cách tăng gấp đôi thì lực chỉ còn $\tfrac1{16}$.
2. Khi bị lật ngược, mômen từ thứ hai hướng theo từ trường, và hai nam châm hút nhau. Nam châm trên kéo nam châm dưới lên, nên cân chịu ít hơn lúc được chỉnh về không.
3. Nam châm biến thép thành nam châm và bị hút xuống thép. Lực ấy lớn hơn nhiều so với lực từ nam châm trên, và thép còn làm thay đổi từ trường quanh nam châm. Chiếc cốc thuỷ tinh úp ngược giữ thép ở xa.
:::

## Bài tập

::: answer exr:stg-coil
(a) $\qty{3.14e-3}{A.m^2}$. (b) $3{,}39 \times 10^{20}$ magneton Bohr.
:::

::: solution exr:stg-coil
(a) Mỗi vòng có diện tích $\pi r^2 = \qty{3.142e-4}{m^2}$, nên mômen là $NI\pi r^2 = 100 \times \qty{0.10}{A} \times \qty{3.142e-4}{m^2} = \qty{3.14e-3}{A.m^2}$. (b) Chia cho $\mu_\mathrm{B} = \qty{9.274e-24}{A.m^2}$ được $3{,}39 \times 10^{20}$. Một cuộn dây cầm vừa tay có mômen bằng cỡ $6 \times 10^{-4}$ mol nam châm nguyên tử, tất cả cùng một hướng.
:::

::: answer exr:stg-orbit-n
(a) Dòng điện giảm theo $1/n^3$, còn diện tích tăng theo $n^4$. (b) Mômen tăng theo $n$, nên bằng $n\mu_\mathrm{B}$.
:::

::: solution exr:stg-orbit-n
(a) Một vòng dài $2\pi n^2a_0$ và tốc độ là $v_1/n$, nên mất thời gian gấp $n^3$ lần so với quỹ đạo thứ nhất. Dòng điện, bằng $e$ chia cho chu kì, giảm theo $1/n^3$. Diện tích $\pi n^4a_0^2$ tăng theo $n^4$. (b) Mômen $IA$ tăng theo $n^4/n^3 = n$. Ở quỹ đạo thứ nhất nó bằng $\mu_\mathrm{B}$ (@ex:stg-bohr-orbit), nên ở quỹ đạo $n$ nó bằng $n\mu_\mathrm{B}$. (c) Mômen động lượng là $m_\mathrm{e}(v_1/n)(n^2a_0) = n\,m_\mathrm{e}v_1a_0 = n\hbar$. Khi đó @eq:stg-orbital-moment cho $(e/2m_\mathrm{e})n\hbar = n\mu_\mathrm{B}$.
:::

::: answer exr:stg-earth-larmor
(a) $\qty{0.700}{MHz}$. (b) $\qty{1.43}{\micro s}$. (c) Trong dải sóng trung của radio AM.
:::

::: solution exr:stg-earth-larmor
(a) Theo @eq:stg-larmor, $\omega_\mathrm{L} = \qty{8.794e10}{C/kg} \times \qty{5.0e-5}{T} = \qty{4.397e6}{rad/s}$, nên $\omega_\mathrm{L}/(2\pi) = \qty{0.700}{MHz}$. (b) Một vòng mất $1/\qty{0.700}{MHz} = \qty{1.43}{\micro s}$. (c) Các đài sóng trung phát trong khoảng từ cỡ 0,53 đến $\qty{1.7}{MHz}$, nên tần số này nằm trong dải ấy.
:::

::: answer exr:stg-force-edge
$F_z = \qty{2.18e-20}{N}$ và $a = \qty{1.22e5}{m/s^2}$.
:::

::: solution exr:stg-force-edge
Theo @eq:stg-force-z, $F_z = \qty{9.274e-24}{J/T} \times \qty{2350}{T/m} = \qty{2.18e-20}{N}$. Gia tốc là $F_z/m_\mathrm{Ag} = \qty{2.18e-20}{N}/\qty{1.791e-25}{kg} = \qty{1.22e5}{m/s^2}$, lớn hơn gia tốc rơi tự do hơn mười nghìn lần.
:::

::: answer exr:stg-bar-magnet
(a) Yếu hơn 72 lần. (b) Cách nhau cỡ $\qty{0.004}{mm}$. (c) Khoảng cách ấy nhỏ hơn bề rộng của vết từ 15 đến 25 lần, nên độ tách sẽ không hiện ra.
:::

::: solution exr:stg-bar-magnet
(a) $\qty{1810}{T/m}/\qty{25}{T/m} = 72{,}4$. (b) Độ tách tỉ lệ với gradient, @eq:stg-splitting. Vậy nó giảm từ $\qty{0.281}{mm}$ xuống $\qty{0.281}{mm}/72{,}4 = \qty{0.0039}{mm}$. (c) Vết khi không có từ trường rộng từ 0,06 đến $\qty{0.10}{mm}$. Một độ dời $\qty{0.004}{mm}$ nhỏ hơn từ 15 đến 25 lần và lẫn vào trong vạch. Stern cần đến lưỡi dao.
:::

::: answer exr:stg-classical-middle
Số nguyên tử trên một đơn vị chiều dài là $n(z) \propto \int_0^{c/|z|} K^2 e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K$ với $c = \mu GD^2/4$. Nó giảm khi $|z|$ tăng, nên lớn nhất tại $z = 0$.
:::

::: hint exr:stg-classical-middle
Trước hết hãy xét các nguyên tử có cùng động năng $K$. Chúng rơi ở đâu, và trải ra thế nào? Sau đó cộng các động năng lại với trọng số của chúng.
:::

::: solution exr:stg-classical-middle
Nguyên tử có động năng $K$ và thành phần $\mu_z$ rơi tại $z = \mu_zGD^2/(4K)$. Với cùng một $K$, các giá trị của $\mu_z$ trải đều giữa $-\mu$ và $\mu$ (@der:stg-classical-band). Vậy các nguyên tử rơi đều giữa $-c/K$ và $c/K$, với $c = \mu GD^2/4$. Số nguyên tử trên một đơn vị chiều dài ở đó bằng $K/(2c)$ lần số nguyên tử ấy. Bây giờ cộng các động năng với trọng số $K e^{-K/(k_\mathrm{B}T)}$. Nguyên tử có động năng $K$ chỉ tới được điểm $z$ khi $c/K > |z|$, nên
$$
n(z) \propto \int_0^{c/|z|} \frac{K}{2c}\,K e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K.
$$
Hàm dưới dấu tích phân dương, và cận trên thu nhỏ lại khi $|z|$ tăng. Vậy $n(z)$ giảm dần từ tâm ra ngoài. Tại $z = 0$ cận trên là vô cùng và tích phân bằng $(k_\mathrm{B}T)^3/c$, một giá trị hữu hạn. Dải dày nhất ở tâm và không có khe trống.
:::

::: answer exr:stg-fast-atom
(a) $\qty{3.89e-5}{s}$. (b) Cách nhau $\qty{0.106}{mm}$.
:::

::: solution exr:stg-fast-atom
(a) $t = \qty{0.035}{m}/\qty{900}{m/s} = \qty{3.89e-5}{s}$. (b) Gia tốc là $\mu_\mathrm{B}G/m_\mathrm{Ag} = \qty{9.274e-24}{J/T} \times \qty{1360}{T/m}/\qty{1.791e-25}{kg} = \qty{7.04e4}{m/s^2}$. Trong thời gian $t$, mỗi chùm dời ngang $\qty{0.0532}{mm}$, nên hai chùm rơi cách nhau $\qty{0.106}{mm}$.
:::

::: answer exr:stg-moment-data
(a) 0,82; 1,07; 1,42 và $1{,}72\,\mu_\mathrm{B}$. (b) $\qty{1.93}{T/mm}$. (c) Giữa 0,150 và $\qty{0.201}{mm}$, ở cỡ $\qty{0.190}{mm}$.
:::

::: solution exr:stg-moment-data
(a) Theo @ex:stg-moment-1922, $\mu = 6k_\mathrm{B}Tb/(GD^2)$. Với $6k_\mathrm{B}Tb = \qty{2.192e-23}{J}$ và $D^2 = \qty{1.225e-3}{m^2}$, ta được $\mu = \qty{1.789e-20}{J/(T.m)}/G$. Bốn gradient 2350; 1810; 1360 và $\qty{1120}{T/m}$ cho 0,82; 1,07; 1,42 và $1{,}72\,\mu_\mathrm{B}$. (b) Đặt $\mu = \mu_\mathrm{B}$ được $G = \qty{1.789e-20}{J/(T.m)}/\mu_\mathrm{B} = \qty{1929}{T/m}$. (c) Nó nằm giữa $\qty{2.35}{T/mm}$ ở $\qty{0.150}{mm}$ và $\qty{1.81}{T/mm}$ ở $\qty{0.201}{mm}$. Một đường thẳng nối hai điểm ấy đạt $\qty{1.93}{T/mm}$ ở $\qty{0.190}{mm}$.
:::

::: answer exr:stg-peak
(a) $\langle K \rangle = 2k_\mathrm{B}T$. (b) $n(z) \propto z^{-3}e^{-c/(k_\mathrm{B}Tz)}$. (c) Cực đại nằm tại $z = c/(3k_\mathrm{B}T)$, chỗ rơi của các nguyên tử có $K = 3k_\mathrm{B}T$.
:::

::: hint exr:stg-peak
Ở (b), đổi biến từ $K$ sang $z$. Các nguyên tử có động năng giữa $K$ và $K + \mathrm{d}K$ rơi giữa $z$ và $z + \mathrm{d}z$, nên $n(z)\,|\mathrm{d}z| = n(K)\,|\mathrm{d}K|$.
:::

::: solution exr:stg-peak
(a) Với $\int_0^\infty K^n e^{-K/(k_\mathrm{B}T)}\,\mathrm{d}K = n!\,(k_\mathrm{B}T)^{n+1}$, giá trị trung bình là $\langle K \rangle = 2(k_\mathrm{B}T)^3/(k_\mathrm{B}T)^2 = 2k_\mathrm{B}T$. (b) Với $K = c/z$ ta có $|\mathrm{d}K/\mathrm{d}z| = c/z^2$. Vậy
$$
n(z) \propto \frac{c}{z}\,e^{-c/(k_\mathrm{B}Tz)}\,\frac{c}{z^2} \propto z^{-3}e^{-c/(k_\mathrm{B}Tz)}.
$$
(c) Logarit $-3\ln z - c/(k_\mathrm{B}Tz)$ có đạo hàm $-3/z + c/(k_\mathrm{B}Tz^2)$. Đạo hàm bằng không tại $z = c/(3k_\mathrm{B}T)$, nơi $K = c/z = 3k_\mathrm{B}T$. Phần dày nhất của mỗi dải chứa các nguyên tử nhanh hơn trung bình, và nằm ở hai phần ba độ lệch ứng với $2k_\mathrm{B}T$.
:::

::: answer exr:stg-hydrogen
(a) $\qty{3150}{m/s}$. (b) $\qty{0.504}{mm}$. (c) Độ tách phụ thuộc vào động năng, không phụ thuộc vào tốc độ hay khối lượng.
:::

::: solution exr:stg-hydrogen
(a) $K = 2k_\mathrm{B}T = \qty{8.284e-21}{J}$ và $m_\mathrm{H} = \qty{1.674e-27}{kg}$, nên $v = \sqrt{2K/m_\mathrm{H}} = \qty{3146}{m/s}$. (b) Theo @eq:stg-splitting, $\Delta = \mu_\mathrm{B}GD^2/(4k_\mathrm{B}T) = \qty{9.274e-24}{J/T} \times \qty{1000}{T/m} \times (\qty{0.030}{m})^2/\qty{1.657e-20}{J} = \qty{0.504}{mm}$. (c) Nguyên tử nhẹ chịu gia tốc $F/m$ lớn hơn, nhưng đi qua nam châm nhanh hơn, trong thời gian $D/v$. Tích $(F/m)(D/v)^2$ bằng $FD^2/(mv^2) = FD^2/(2K)$, nên khối lượng bị triệt tiêu.
:::

::: answer exr:stg-spots-count
(a) Bảy chùm với $\mu_z = 3, 2, 1, 0, -1, -2$ và $-3$ magneton Bohr. (b) Ba chùm với $l = 1$, và hai chùm với bạc. (c) Mômen từ quỹ đạo cho $2l + 1$ chùm, và $l$ là số nguyên.
:::

::: solution exr:stg-spots-count
(a) Theo @eq:stg-lz, $m_l$ chạy từ $-3$ đến $3$, tức bảy giá trị. Theo @eq:stg-muz-orbit chúng mang $\mu_z = -m_l\mu_\mathrm{B}$, từ $-3\mu_\mathrm{B}$ đến $3\mu_\mathrm{B}$ theo từng bước $\mu_\mathrm{B}$. (b) Với $l = 1$, các giá trị $m_l = -1, 0, 1$ cho ba chùm. Bạc không có mômen từ quỹ đạo, và spin của nó cho hai chùm, @fig:stg-spots. (c) Với $l$ nguyên, $2l + 1$ là số lẻ. Chỉ một số lượng tử bán nguyên, như spin $s = \tfrac12$, mới cho số chẵn chùm.
:::

::: answer exr:stg-two-filters
(a) 0,933 ở $30^\circ$ và 0,067 ở $150^\circ$. (b) Ở $120^\circ$.
:::

::: solution exr:stg-two-filters
(a) Theo @eq:stg-tilted, $\cos^2 15^\circ = 0{,}933$ và $\cos^2 75^\circ = 0{,}067$. Hai số cộng lại bằng 1, vì $\cos^2 75^\circ = \sin^2 15^\circ$. (b) $\cos^2(\theta/2) = \tfrac14$ cho $\cos(\theta/2) = \tfrac12$, nên $\theta/2 = 60^\circ$ và $\theta = 120^\circ$.
:::

::: answer exr:stg-filter-chain
(a) $\tfrac9{16} = 0{,}5625$. (b) Một bộ lọc duy nhất ở $120^\circ$ cho qua 0,25. (c) $\tfrac{27}{64} = 0{,}42$, trong khi một bộ lọc duy nhất ở $180^\circ$ không cho nguyên tử nào qua.
:::

::: solution exr:stg-filter-chain
(a) Mỗi bộ lọc quay trục đi $60^\circ$ so với bộ lọc trước. Các nguyên tử ra khỏi một bộ lọc thuộc về chùm của nó, nên bộ lọc kế tiếp cho qua $\cos^2 30^\circ = \tfrac34$ số đó. Hai bước cho qua $\left(\tfrac34\right)^2 = \tfrac9{16}$. (b) Một bộ lọc ở $120^\circ$ cho qua $\cos^2 60^\circ = \tfrac14$. Đi từng bước nhỏ mất ít nguyên tử hơn một bước lớn. (c) Ba bước cho qua $\left(\tfrac34\right)^3 = \tfrac{27}{64} = 0{,}42$. Một bộ lọc duy nhất ở $180^\circ$ chính là bộ lọc $-z$, và nó không cho nguyên tử nào qua.
:::

::: answer exr:stg-many-filters
(a) Mỗi bộ lọc trong $N$ bộ lọc cho qua $\cos^2(\pi/2N)$ số nguyên tử đến từ bộ lọc trước. (b) 0,250; 0,781 và 0,976. (c) $\ln\left[\cos^{2N}(\pi/2N)\right] \approx -\pi^2/(4N)$.
:::

::: hint exr:stg-many-filters
Ở câu (c), lấy logarit của tỉ lệ rồi dùng $\cos x \approx 1 - x^2/2$ và $\ln(1 - y) \approx -y$ khi $x$ và $y$ nhỏ (math3:N1, Chương 9).
:::

::: solution exr:stg-many-filters
(a) Các nguyên tử ra khỏi một bộ lọc đều thuộc chùm $+$ của nó. Bộ lọc kế tiếp quay $\pi/N$ so với nó, nên theo @eq:stg-tilted nó cho qua tỉ lệ $\cos^2(\pi/2N)$. Điều đó đúng ở cả $N$ bước, và các tỉ lệ nhân với nhau thành $\cos^{2N}(\pi/2N)$. (b) $N = 2$ cho $\left(\cos^2 45^\circ\right)^2 = 0{,}250$, như trong @ex:stg-zxz. $N = 10$ cho $\left(\cos^2 9^\circ\right)^{10} = 0{,}781$, còn $N = 100$ cho 0,976. (c) Đặt $x = \pi/(2N)$,
$$
\ln\left(\cos^{2N} x\right) = 2N\ln\cos x \approx 2N\ln\left(1 - \frac{x^2}{2}\right) \approx -N x^2 = -\frac{\pi^2}{4N}.
$$
Vậy tỉ lệ vào khoảng $e^{-\pi^2/(4N)} \approx 1 - \pi^2/(4N)$, và phần bị mất vào khoảng $\pi^2/(4N)$. Với $N = 100$, ước lượng cho 0,0247, còn giá trị đúng là 0,0244. Với nhiều bước nhỏ, các bộ lọc quay gần như mọi nguyên tử từ $+z$ sang $-z$.
:::

::: answer exr:stg-cadmium
(a) $\qty{5.79e-5}{eV}$. (b) $\qty{14.0}{GHz}$. (c) $\qty{0.0194}{nm}$.
:::

::: solution exr:stg-cadmium
(a) Theo @eq:stg-zeeman-levels, các mức con cách nhau $\mu_\mathrm{B}B = \qty{5.788e-5}{eV/T} \times \qty{1.00}{T} = \qty{5.79e-5}{eV}$. (b) $\Delta f = \mu_\mathrm{B}B/h = \qty{14.0}{GHz}$, @eq:stg-zeeman-df. (c) $\Delta\lambda = \lambda^2\Delta f/c = (\qty{6.43847e-7}{m})^2 \times \qty{1.3996e10}{Hz}/\qty{2.998e8}{m/s} = \qty{1.94e-11}{m}$, tức $\qty{0.0194}{nm}$. Đó là ba phần một trăm nghìn của bước sóng.
:::

::: answer exr:stg-zeeman-em
(a) $\qty{1.759e11}{C/kg}$. (b) Nó khớp với $e/m_\mathrm{e}$ tới dưới một phần mười phần trăm, và lớn gấp 1830 lần tỉ số của ion hiđrô. (c) Bề rộng của một vạch bị mở rộng vào khoảng hai lần độ dịch.
:::

::: solution exr:stg-zeeman-em
(a) Giải @eq:stg-zeeman-dl theo $e/m$ ta được
$$
\frac{e}{m} = \frac{4\pi c\,\Delta\lambda}{B\lambda^2} = \frac{4\pi(\qty{2.998e8}{m/s})(\qty{9.68e-12}{m})}{(\qty{0.500}{T})(\qty{6.43847e-7}{m})^2} = \qty{1.759e11}{C/kg}.
$$
(b) Giá trị ngày nay là $e/m_\mathrm{e} = \qty{1.7588e11}{C/kg}$, nên hai số khớp nhau tới 0,03 phần trăm. So với ion hiđrô, tỉ số là $\qty{1.759e11}{C/kg}/\qty{9.6e7}{C/kg} = 1830$. Điện tích phát ra ánh sáng là electron. (c) Hai vạch ngoài nằm cách tâm $\Delta\lambda$ về mỗi phía. Một vạch mở rộng mà chưa tách trải ra cỡ $2\Delta\lambda$, nên bề rộng của nó cho $\Delta\lambda$ sai không quá chừng hai lần. Vì $e/m$ tỉ lệ với $\Delta\lambda$, nó cũng chính xác cỡ ấy.
:::

::: answer exr:stg-sunspot-field
(a) Cỡ $\qty{0.03}{T}$ đối với máy quang phổ; chính bề rộng của vạch nâng giới hạn lên cỡ $\qty{0.1}{T}$. (b) Không: $\qty{1e-4}{T}$ yếu hơn chừng 300 lần, ngay cả so với $\qty{0.03}{T}$.
:::

::: hint exr:stg-sunspot-field
Hai vạch phân biệt được khi chúng cách nhau ít nhất $\delta\lambda$. Nhìn dọc theo từ trường, vạch tách thành hai phần. Chúng cách nhau bao nhiêu, tính theo độ dịch $\Delta\lambda$?
:::

::: solution exr:stg-sunspot-field
(a) Nhìn dọc theo từ trường chỉ thấy hai vạch ngoài, ở $\pm\Delta\lambda$ quanh tâm, nên chúng cách nhau $2\Delta\lambda$. Độ dịch bằng $g_\mathrm{eff}$ nhân với @eq:stg-zeeman-dl. Đặt $2\Delta\lambda = \delta\lambda = \lambda/(2{,}0 \times 10^5)$ ta được
$$
B_\mathrm{min} = \frac{2\pi m_\mathrm{e}c}{g_\mathrm{eff}\,e\lambda}\,\frac{\delta\lambda}{\lambda} = \frac{2\pi(\qty{9.109e-31}{kg})(\qty{2.998e8}{m/s})}{2.5\,(\qty{1.602e-19}{C})(\qty{6.3025e-7}{m})(2.0 \times 10^5)} = \qty{0.034}{T}.
$$
Vậy $\qty{0.034}{T}$ là giới hạn của máy quang phổ. Bản thân vạch phổ trong khí nóng của Mặt Trời cũng có bề rộng. Nguyên tử sắt ở $\qty{5500}{K}$ chuyển động với tốc độ có xác suất lớn nhất $\sqrt{2k_\mathrm{B}T/m_\mathrm{Fe}} = \qty{1.3}{km/s}$, còn khí tự nó chuyển động cỡ $\qty{1}{km/s}$. Hai chuyển động ngẫu nhiên này cộng theo căn của tổng bình phương, được $v = \qty{1.6}{km/s}$. Ước lượng theo hiệu ứng Doppler, vạch có độ rộng tại nửa cực đại $2\sqrt{\ln 2}\,\lambda v/c = \qty{5.7}{pm}$, gần gấp đôi $\delta\lambda = \qty{3.2}{pm}$. Hai phần sẽ nhoè vào nhau nếu $2\Delta\lambda$ chưa đạt cỡ bề rộng ấy, nên giới hạn tăng lên cỡ $\qty{0.06}{T}$. Va chạm và độ mạnh của vạch làm vạch thật còn rộng hơn, và giới hạn lên gần $\qty{0.1}{T}$. Từ trường của vết đen, cỡ $\qty{0.2}{T}$, vẫn lớn hơn ngưỡng ấy. (b) Từ trường $\qty{1e-4}{T}$ yếu hơn $B_\mathrm{min}$ chừng 300 lần, và độ tách của nó sẽ chìm trong bề rộng vạch. Từ trường yếu hơn lộ ra qua sự phân cực. Hai thành phần phân cực tròn dịch theo hai chiều ngược nhau, và hiệu của chúng cho thấy một độ dịch nhỏ hơn nhiều so với bề rộng vạch.
:::

::: answer exr:stg-lab-distance
(a) Từ trường còn 0,296 giá trị cũ, còn gradient và lực còn 0,198. (b) Bộ số liệu cho 0,285 với từ trường và 0,196 với lực.
:::

::: solution exr:stg-lab-distance
(a) Khoảng cách tăng $\tfrac32$ lần. Theo @eq:stg-axis-field, từ trường đổi $\left(\tfrac23\right)^3 = 0{,}296$ lần. Theo @eq:stg-axis-gradient, gradient $3B/z$ đổi $\left(\tfrac23\right)^4 = 0{,}198$ lần, và lực $\mu'G$ cũng vậy. (b) Trong @tbl:stg-magnet-record, từ trường giảm từ $\qty{1821}{\micro T}$ xuống $\qty{519}{\micro T}$, tức còn 0,285 lần. Số đọc khi hai cực cùng tên đối diện giảm từ $\qty{4.48}{g}$ xuống $\qty{0.88}{g}$, tức còn 0,196 lần. Sai $\qty{0.3}{mm}$ trên khoảng cách $\qty{30}{mm}$ đã làm từ trường lệch 3 phần trăm, đủ để giải thích chênh lệch ấy.
:::

::: answer exr:stg-lab-moment
(a) $\qty{0.240}{A.m^2}$. (b) $G = \qty{0.0563}{T/m}$, $F = \qty{13.7}{mN}$ và $\mu' = \qty{0.244}{A.m^2}$. (c) $2{,}63 \times 10^{22}$ magneton Bohr.
:::

::: solution exr:stg-lab-moment
(a) Theo @eq:stg-axis-field, $\mu = 2\pi Bz^3/\mu_0 = 2\pi(\qty{7.51e-4}{T})(\qty{0.040}{m})^3/\qty{1.2566e-6}{T.m/A} = \qty{0.240}{A.m^2}$. (b) Theo @eq:stg-axis-gradient, $G = 3B/z = 3 \times \qty{7.51e-4}{T}/\qty{0.040}{m} = \qty{0.0563}{T/m}$. Số đọc $\qty{1.40}{g}$ ứng với $F = \qty{1.40e-3}{kg} \times \qty{9.81}{m/s^2} = \qty{13.7}{mN}$. Khi đó $\mu' = F/G = \qty{0.244}{A.m^2}$. Một hàng số liệu có sai số lớn hơn đường khớp qua cả bảy hàng, vốn cho $\qty{0.238}{A.m^2}$. (c) $\qty{0.244}{A.m^2}/\qty{9.274e-24}{A.m^2} = 2{,}63 \times 10^{22}$.
:::

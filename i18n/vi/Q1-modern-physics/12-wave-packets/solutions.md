---
title: Lời giải
source: content/Q1-modern-physics/12-wave-packets/solutions.md
source_hash: "060caba6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wpk-packets
1. Các số sóng chênh nhau $\delta k = \qty{0.5}{nm^{-1}}$. Theo @eq:wpk-two-waves, các đỉnh cách nhau $2\pi/\delta k = \qty{12.6}{nm}$.
2. Chậm hơn. Các đỉnh sóng chuyển động với tốc độ $v_\mathrm{p} = v/2$, còn bó sóng với tốc độ $v$. Nhìn từ bó sóng, các đỉnh sóng trôi về phía sau: chúng xuất hiện ở đầu và tắt dần ở đuôi.
3. Theo @thm:wpk-gaussian, nó bằng $1/(2\sigma) = \qty{1.0}{nm^{-1}}$.
:::

::: answer chk:wpk-widths
1. Theo @eq:wpk-gauss-widths, $\Delta k = 1/(2 \times \qty{2}{nm}) = \qty{0.25}{nm^{-1}}$.
2. Nén $\psi(x)$ đi 2 lần thì $\phi(k)$ giãn ra 2 lần, nên $\Delta k$ tăng gấp đôi. Tích $\Delta x\,\Delta k$ không đổi, vì nó chỉ phụ thuộc hình dạng.
3. Không. Tích sẽ bằng $0{,}40$, nhỏ hơn giới hạn $1/2$ của @eq:wpk-width-bound.
:::

::: answer chk:wpk-heisenberg
1. Theo @eq:wpk-heisenberg, $\Delta v \geq \hbar/(2m_\mathrm{e}\Delta x) = \qty{5.8e4}{m/s}$, khoảng 58 km/s, nhỏ hơn mười lần so với @ex:wpk-atom-electron.
2. Không. Hệ thức chỉ liên hệ $x$ với $p_x$. Nó không đặt giới hạn nào cho $\Delta x\,\Delta p_y$.
3. Góc của các chỗ tối đầu tiên, $\lambda/a$, tăng gấp đôi, nên đỉnh trung tâm trên tường rộng gấp đôi.
:::

::: answer chk:wpk-spreading
1. $\tau = 2m_\mathrm{e}\sigma_0^2/\hbar = 2 \times \qty{9.109e-31}{kg} \times (\qty{1.0e-9}{m})^2/\qty{1.0546e-34}{J.s} = \qty{1.73e-14}{s}$, gấp một trăm lần giá trị ứng với $\qty{0.1}{nm}$.
2. Theo @eq:wpk-doubling, thời gian tỉ lệ với $\sigma_0^2$, nên nó tăng bốn lần.
3. Không có lực nào tác dụng lên hạt tự do, nên động lượng của từng sóng phẳng được bảo toàn. Các biên độ $\phi(k)$ chỉ được nhân với thừa số $e^{-i\omega(k)t}$ có môđun bằng 1, nên $|\phi|^2$ và $\Delta p_x$ không đổi.
:::

## Bài tập

::: answer exr:wpk-beats
(a) $\qty{25.5}{nm}$. (b) Khoảng 50. (c) Nó tăng gấp đôi, thành $\qty{50.5}{nm}$.
:::

::: solution exr:wpk-beats
(a) Hiệu các số sóng là $\delta k = 2\pi(1/\lambda_1 - 1/\lambda_2)$, nên khoảng cách giữa hai đỉnh là $2\pi/\delta k = \lambda_1\lambda_2/(\lambda_2 - \lambda_1) = (0{,}500 \times 0{,}510)/0{,}010\ \mathrm{nm} = \qty{25.5}{nm}$. (b) Số sóng trung bình là $\bar{k} = \pi(1/\lambda_1 + 1/\lambda_2)$, và bước sóng của nó là $2\pi/\bar{k} = \qty{0.505}{nm}$. Vậy giữa hai đỉnh có $\qty{25.5}{nm}/\qty{0.505}{nm} = 50{,}5$ đỉnh sóng. (c) Bây giờ $\lambda_2 - \lambda_1 = \qty{0.005}{nm}$, và khoảng cách là $(0{,}500 \times 0{,}505)/0{,}005\ \mathrm{nm} = \qty{50.5}{nm}$. Giảm hiệu các số sóng đi một nửa thì phách dài ra gần gấp đôi.
:::

::: answer exr:wpk-neutron-velocities
(a) $\qty{2.20}{km/s}$. (b) $\qty{1.10}{km/s}$, và $\qty{4.09e13}{m/s}$ khi tính cả năng lượng nghỉ. (c) $\qty{4.55}{ms}$, dùng vận tốc nhóm.
:::

::: solution exr:wpk-neutron-velocities
(a) $v = h/(m_\mathrm{n}\lambda) = \qty{6.626e-34}{J.s}/(\qty{1.6749e-27}{kg} \times \qty{1.80e-10}{m}) = \qty{2198}{m/s}$. (b) @eq:wpk-free cho $v/2 = \qty{1099}{m/s}$. Khi tính cả năng lượng nghỉ, $c^2/v = (\qty{2.998e8}{m/s})^2/\qty{2198}{m/s} = \qty{4.09e13}{m/s}$, tức là $136\,000\,c$. (c) Xung là một bó sóng, và nó chuyển động với vận tốc nhóm, tức là tốc độ $v$. Thời gian là $\qty{10.0}{m}/\qty{2198}{m/s} = \qty{4.55}{ms}$. Không vận tốc pha nào có mặt ở đây.
:::

::: answer exr:wpk-relativistic-group
(a) $v_\mathrm{g} = c^2k/\omega = pc^2/E = v$, và $v_\mathrm{p}v_\mathrm{g} = c^2$. (b) Hai số hạng đầu của khai triển nhị thức. (c) Cả hai đều cho $v_\mathrm{g} = \hbar k/m$, còn $v_\mathrm{p}$ là $c^2/v$ so với $v/2$; hằng số $mc^2/\hbar$ trong $\omega$ chỉ làm thay đổi vận tốc pha.
:::

::: hint exr:wpk-relativistic-group
Hãy lấy đạo hàm của $\omega^2 = c^2k^2 + (mc^2/\hbar)^2$ thay vì của chính $\omega$. Với câu (b), viết $\omega = (mc^2/\hbar)\sqrt{1 + u}$ với $u = (\hbar k/mc)^2$, và dùng $\sqrt{1 + u} \approx 1 + u/2$ khi $u$ nhỏ.
:::

::: solution exr:wpk-relativistic-group
(a) Lấy đạo hàm $\omega^2 = c^2k^2 + (mc^2/\hbar)^2$: $2\omega\,\mathrm{d}\omega = 2c^2k\,\mathrm{d}k$, nên $v_\mathrm{g} = c^2k/\omega$. Với $k = p/\hbar$ và $\omega = E/\hbar$, đó là $pc^2/E$, tức là tốc độ $v$ theo @eq:fst-velocity. Vận tốc pha là $\omega/k$, nên $v_\mathrm{p}v_\mathrm{g} = (\omega/k)(c^2k/\omega) = c^2$. (b) Với $u = (\hbar k/mc)^2 \ll 1$, $\omega = (mc^2/\hbar)\sqrt{1 + u} \approx (mc^2/\hbar)(1 + u/2) = mc^2/\hbar + \hbar k^2/2m$. (c) Từ (b), $\mathrm{d}\omega/\mathrm{d}k = \hbar k/m$, như trong @eq:wpk-free. Nhưng $\omega/k \approx mc^2/(\hbar k) + \hbar k/2m$, và số hạng đầu là $c^2/v$, lớn hơn $v/2$ rất nhiều với một hạt chậm. Hai tần số chênh nhau một hằng số $mc^2/\hbar$. Một hằng số không làm thay đổi hệ số góc của $\omega(k)$, nên vận tốc nhóm như nhau. Nhưng nó làm thay đổi $\omega/k$. Pha của $\psi$ không bao giờ đo được riêng rẽ, nên cả hai vận tốc pha mô tả cùng một thực tế vật lí.
:::

::: answer exr:wpk-gauss-check
(a) $\qty{2.0e9}{m^{-1}}$. (b) 3,9 phần trăm của $k_0$. (c) $\qty{2.11e-25}{kg.m/s}$.
:::

::: solution exr:wpk-gauss-check
(a) Theo @eq:wpk-gauss-widths, $\Delta k = 1/(2 \times \qty{0.25e-9}{m}) = \qty{2.0e9}{m^{-1}}$. (b) Với $k_0 = \qty{5.12e10}{m^{-1}}$, $\Delta k/k_0 = 0{,}039$. Bó sóng hẹp hơn bốn lần so với @ex:wpk-dk-1nm có dải rộng hơn bốn lần. (c) $\hbar\,\Delta k = \qty{1.0546e-34}{J.s} \times \qty{2.0e9}{m^{-1}} = \qty{2.11e-25}{kg.m/s}$, bằng 3,9 phần trăm động lượng trung bình $\qty{5.40e-24}{kg.m/s}$.
:::

::: answer exr:wpk-triangle
(a) $C = \sqrt{3/(2b)}$. (b) và (c) như đề bài. (d) $\sqrt{3/10} = 0{,}548$, lớn hơn $1/2$.
:::

::: solution exr:wpk-triangle
(a) $\int_{-b}^{b}(1 - |x|/b)^2\,\mathrm{d}x = 2\int_0^b(1 - x/b)^2\,\mathrm{d}x = 2b/3$, nên $C^2 = 3/(2b)$. (b) Do đối xứng, giá trị trung bình bằng 0. Khi đó $(\Delta x)^2 = 2C^2\int_0^b x^2(1 - x/b)^2\,\mathrm{d}x = 2C^2b^3\left(\tfrac{1}{3} - \tfrac{2}{4} + \tfrac{1}{5}\right) = 2C^2b^3/30 = b^2/10$. (c) Đạo hàm bằng $\mp C/b$ trên hai nửa, và $\psi$ không có bước nhảy, nên $\int|\psi'|^2\,\mathrm{d}x = 2b \times C^2/b^2 = 3/b^2$. Bó sóng là hàm thực và chẵn, nên $\langle k\rangle = 0$, và @eq:wpk-dk-derivative cho $(\Delta k)^2 = 3/b^2$. (d) $\Delta x\,\Delta k = \sqrt{b^2/10}\sqrt{3/b^2} = \sqrt{3/10} = 0{,}548$. Giá trị này lớn hơn giới hạn $1/2$ chừng 10 phần trăm, giới hạn mà chỉ hàm Gauss đạt được.
:::

::: answer exr:wpk-exponential
(a) $b/\sqrt{2}$. (b) $1/b$. (c) $1/\sqrt{2} = 0{,}707$; đỉnh nhọn tại $x = 0$.
:::

::: hint exr:wpk-exponential
Hãy chuẩn hoá trước: $C^2 = 1/b$. Để tính $\Delta x$, dùng $\int_0^\infty x^2e^{-x/s}\,\mathrm{d}x = 2s^3$. Để tính $\Delta k$, dùng @eq:wpk-dk-derivative: $\psi' = \mp\psi/b$ ở hai phía, và $\psi$ không có bước nhảy tại 0.
:::

::: solution exr:wpk-exponential
(a) $\int C^2e^{-2|x|/b}\,\mathrm{d}x = C^2b$, nên $C^2 = 1/b$. Giá trị trung bình bằng 0. Khi đó $(\Delta x)^2 = (2/b)\int_0^\infty x^2e^{-2x/b}\,\mathrm{d}x = (2/b) \times 2(b/2)^3 = b^2/2$, nên $\Delta x = b/\sqrt{2}$. (b) Đạo hàm là $\psi' = \mp\psi/b$, nên $|\psi'|^2 = |\psi|^2/b^2$ và $\int|\psi'|^2\,\mathrm{d}x = 1/b^2$. Bó sóng là hàm thực và chẵn, nên $\langle k\rangle = 0$, và $\Delta k = 1/b$. (c) $\Delta x\,\Delta k = 1/\sqrt{2} = 0{,}707$, lớn hơn $0{,}548$ của bó sóng tam giác. Bó sóng có một điểm nhọn tại $x = 0$, nơi hệ số góc của nó nhảy từ $C/b$ xuống $-C/b$. Một điểm nhọn cần nhiều sóng có $k$ lớn, và biến đổi Fourier $\phi \propto 1/(1 + b^2k^2)$ của nó giảm chậm.
:::

::: answer exr:wpk-billiard
(a) $\qty{3.1e-28}{m/s}$. (b) Khoảng $\qty{1e-11}{m}$. (c) Không.
:::

::: solution exr:wpk-billiard
(a) $\Delta v \geq \hbar/(2m\Delta x) = \qty{1.0546e-34}{J.s}/(2 \times \qty{0.17}{kg} \times \qty{1.0e-6}{m}) = \qty{3.1e-28}{m/s}$. (b) Một tỉ năm là $\qty{3.16e16}{s}$. Với tốc độ ấy, quả bi đi được $\qty{9.8e-12}{m}$, bằng một phần mười kích thước nguyên tử. (c) Không. Mặt bàn, cây cơ và bàn tay kém chính xác hơn mức này rất nhiều. Hệ thức đúng cho quả bi cũng như cho electron, nhưng độ trải của nó nhỏ hơn hẳn mọi thứ có ý nghĩa trong ván bi.
:::

::: answer exr:wpk-electron-slit
(a) $\qty{0.123}{nm}$. (b) $\qty{1.23e-4}{rad}$. (c) $\qty{0.123}{mm}$. (d) $\qty{6.63e-28}{kg.m/s}$, bằng $1{,}23 \times 10^{-4}$ lần $p$.
:::

::: solution exr:wpk-electron-slit
(a) Từ @ex:wpk-electron-100, $\lambda = 2\pi/k_0 = \qty{0.1226}{nm}$. (b) $\sin\theta_1 = \lambda/a = \qty{0.1226e-9}{m}/\qty{1.0e-6}{m} = \qty{1.23e-4}{rad}$. (c) Hai chỗ tối đầu tiên cách nhau $2L\theta_1 = 2 \times \qty{0.50}{m} \times \qty{1.226e-4}{rad} = \qty{0.123}{mm}$. (d) $p_y \approx h/a = \qty{6.63e-28}{kg.m/s}$. Với $p = \qty{5.40e-24}{kg.m/s}$, tỉ số là $\lambda/a = 1{,}23 \times 10^{-4}$. Hình nhiễu xạ hẹp, nhưng một máy dò tốt vẫn phân giải được.
:::

::: answer exr:wpk-gamma-microscope
(a) $\qty{124}{keV}$. (b) $\Delta x \approx \qty{10}{pm}$, $\Delta p_x \approx \qty{6.6e-23}{kg.m/s}$. (c) Khoảng $\qty{7e7}{m/s}$. (d) Không.
:::

::: solution exr:wpk-gamma-microscope
(a) $E = hc/\lambda = \qty{1.986e-25}{J.m}/\qty{1.0e-11}{m} = \qty{1.99e-14}{J} = \qty{124}{keV}$. (b) Với $\sin 30^\circ = 0{,}5$, @eq:wpk-microscope cho $\Delta x \approx \lambda/(2 \times 0{,}5) = \qty{10}{pm}$ và $\Delta p_x \approx 2h \times 0{,}5/\lambda = h/\lambda = \qty{6.6e-23}{kg.m/s}$. Tích của chúng bằng $h$. (c) $\Delta p_x/m_\mathrm{e} = \qty{7.3e7}{m/s}$, khoảng một phần tư tốc độ ánh sáng, nên công thức không tương đối tính chỉ cho một ước lượng thô. (d) Động năng của một độ giật lùi như vậy vào cỡ $(\Delta p_x)^2/(2m_\mathrm{e}) = \qty{15}{keV}$, gấp một nghìn lần năng lượng liên kết. Cái nhìn xác định vị trí của electron tới $\qty{10}{pm}$ cũng hất nó ra khỏi nguyên tử.
:::

::: answer exr:wpk-sodium
(a) $\tau = \qty{0.72}{ms}$, $t_2 = \qty{1.25}{ms}$. (b) $\qty{14}{\micro m}$.
:::

::: solution exr:wpk-sodium
(a) $m = 23{,}0 \times \qty{1.6605e-27}{kg} = \qty{3.82e-26}{kg}$. Khi đó $\tau = 2m\sigma_0^2/\hbar = 2 \times \qty{3.82e-26}{kg} \times (\qty{1.0e-6}{m})^2/\qty{1.0546e-34}{J.s} = \qty{7.24e-4}{s}$, và $t_2 = \sqrt{3}\,\tau = \qty{1.25}{ms}$. (b) $t/\tau = 13{,}8$, nên $\sigma = \qty{1.0}{\micro m} \times \sqrt{1 + 13{,}8^2} = \qty{13.8}{\micro m}$. Các thí nghiệm với nguyên tử lạnh quan sát những đám mây như thế lớn dần sau khi tắt bẫy. Trong thực tế, độ trải tốc độ do nhiệt độ của đám mây cộng thêm vào độ trải của @eq:wpk-spreading.
:::

::: answer exr:wpk-electron-beam
(a) $\qty{84.3}{ns}$ và $\qty{1.73e-14}{s}$. (b) $\qty{4.9}{mm}$. (c) $\qty{0.82}{ns}$.
:::

::: solution exr:wpk-electron-beam
(a) Từ @ex:wpk-electron-100, $v = \qty{5.93e6}{m/s}$, nên $T = \qty{0.50}{m}/v = \qty{84.3}{ns}$. Từ @chk:wpk-spreading, $\tau = \qty{1.73e-14}{s}$. (b) $T/\tau = 4{,}88 \times 10^6$, nên áp dụng được @eq:wpk-late và $\sigma(T) = \sigma_0T/\tau = \qty{1.0e-9}{m} \times 4{,}88 \times 10^6 = \qty{4.9}{mm}$. Trên đường đi, bó sóng dài ra gấp năm triệu lần. (c) $\sigma(T)/v = \qty{4.88e-3}{m}/\qty{5.93e6}{m/s} = \qty{0.82}{ns}$. Khoảng ấy vẫn ngắn so với thời gian bay.
:::

::: answer exr:wpk-best-width
(a) $\sigma_0 = \sqrt{\hbar T/(2m)}$. (b) $\qty{0.24}{\micro m}$ và $\qty{0.34}{\micro m}$. (c) $\qty{0.23}{nm}$ và $\qty{0.32}{nm}$.
:::

::: hint exr:wpk-best-width
Bình phương @eq:wpk-spreading và viết $\sigma(T)^2$ thành hàm của $u = \sigma_0^2$. Hàm này có dạng $u + A^2/u$ với một hằng số $A$. Tìm $u$ làm nó nhỏ nhất.
:::

::: solution exr:wpk-best-width
(a) Với $u = \sigma_0^2$ và $A = \hbar T/(2m)$, @eq:wpk-spreading cho $\sigma(T)^2 = u + A^2/u$. Đạo hàm $1 - A^2/u^2$ của nó bằng không tại $u = A$, nên $\sigma_0 = \sqrt{\hbar T/(2m)}$, và khi đó $\sigma(T)^2 = 2A = 2\sigma_0^2$. Xuất phát hẹp hơn thì nhoè quá nhanh, còn xuất phát rộng hơn thì đã quá rộng ngay từ đầu. Với độ rộng tốt nhất, $T$ bằng đúng thời gian $\tau$ của bó sóng. (b) $\sigma_0 = \sqrt{\qty{1.0546e-34}{J.s} \times \qty{1.0e-9}{s}/(2 \times \qty{9.109e-31}{kg})} = \qty{2.41e-7}{m}$, và $\sigma(T) = \qty{3.40e-7}{m}$. (c) $\sigma_0 = \sqrt{\qty{1.0546e-34}{J.s} \times \qty{1.0}{s}/(2 \times \qty{1.0e-15}{kg})} = \qty{2.30e-10}{m}$, và $\sigma(T) = \qty{3.25e-10}{m}$, cỡ kích thước một nguyên tử.
:::

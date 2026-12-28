---
title: Lời giải
source: content/Q1-modern-physics/12-wave-packets/solutions.md
source_hash: "765025ca"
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

::: answer chk:wpk-estimates
1. Hệ thức là một cận, còn các bước $\Delta x \approx r$ và $p \approx \hbar/r$ là phỏng đoán. Chúng xác định được độ dài duy nhất mà $\hbar$, $m_\mathrm{e}$ và $e^2/(4\pi\varepsilon_0)$ có thể tạo ra, tức là $a_0$, nhưng không xác định được con số đứng trước: cận của Kennard với cùng các bước ấy cho $a_0/4$.
2. $\omega = \sqrt{k_\mathrm{s}/m}$ tăng $\sqrt{2}$ lần, và $\frac{1}{2}\hbar\omega$ cũng vậy: tăng 1,41 lần.
3. Theo @eq:wpk-linewidth, $\Delta f = 1/(2\pi \times \qty{1}{ns}) = \qty{159}{MHz}$, cỡ $\qty{160}{MHz}$.
4. Không. $\Delta t$ là khoảng thời gian trạng thái thay đổi, ở đây là thời gian sống. Không phép đo nào trên hạt cho kết quả là thời gian.
:::

::: answer chk:wpk-neutron-slit
1. Độ trải tỉ lệ với $1/a$, nên nó tăng $21/4{,}1 = 5{,}1$ lần.
2. Tinh thể chọn hướng, nên nó đọc trực tiếp độ trải của $p_y$ với độ chính xác vài giây cung. Một màn sẽ phải đặt rất xa, $L \gg a^2/\lambda = \qty{1.0}{m}$ với khe $\qty{21}{\micro m}$, và cần một chùm mà chính các hướng của nó cũng sắc nét đến mức ấy.
3. Các độ rộng trong phép thử là bề rộng toàn phần ở nửa chiều cao. Độ lệch chuẩn của hình ảnh nhiễu xạ qua khe là vô hạn, nên cận $\hbar/2$ cho các độ lệch chuẩn không nói gì về nó. Phép thử xác nhận $a\,\Delta p_y = 0{,}886\,h$ với mọi khe.
:::

::: answer chk:wpk-tone-bursts
1. Theo @eq:wpk-burst-width, $\Delta f = 0{,}886/\qty{0.025}{s} = \qty{35.4}{Hz}$.
2. Các tích của những xung dài nhất dựa trên số đọc đến $\qty{1}{Hz}$ trong những độ rộng chỉ vài héc. Lấy trung bình thông thường sẽ cho chúng trọng số như các phổ rộng, vốn được đọc với sai số tương đối nhỏ hơn nhiều. Phép khớp qua gốc gán cho mỗi điểm trọng số $(1/T)^2$, nên các phổ rộng được tính nhiều nhất.
3. $D_3$ tỉ lệ với $1/a$, nên khe rộng gấp đôi cho khoảng cách bằng một nửa: $\qty{10}{mm}$.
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

::: answer exr:wpk-muonic
(a) $\qty{256}{fm}$ và $\qty{-2.81}{keV}$. (b) Cỡ 300 lần bán kính của proton.
:::

::: solution exr:wpk-muonic
(a) Bán kính tỉ lệ với $1/m$, nên $a_\mu = (\hbar c)^2/(m_\mu c^2 \times e^2/(4\pi\varepsilon_0)) = (\qty{197.327}{eV.nm})^2/(\qty{105.66e6}{eV} \times \qty{1.43996}{eV.nm}) = \qty{2.559e-4}{nm} = \qty{256}{fm}$. Năng lượng là $-e^2/(8\pi\varepsilon_0 a_\mu) = \qty{-2813}{eV}$, gấp 207 lần năng lượng của nguyên tử hiđrô thường. (b) $\qty{256}{fm}/\qty{0.84}{fm} = 305$. Muon vẫn ở rất xa bên ngoài proton, nhưng nó tới gần proton hơn electron 207 lần. Vì thế nguyên tử hiđrô muon đo kích thước của proton tốt hơn nguyên tử hiđrô thường.
:::

::: answer exr:wpk-lyman-width
(a) $\qty{1.60}{ns}$. (b) $\qty{99.7}{MHz}$ và $\qty{4.12e-7}{eV}$. (c) $\qty{4.9e-6}{nm}$. (d) $\qty{1.50e-3}{nm}$, cỡ 300 lần độ rộng tự nhiên.
:::

::: solution exr:wpk-lyman-width
(a) $\tau = 1/A = \qty{1.596}{ns}$. (b) Theo @eq:wpk-linewidth, $\Delta f = 1/(2\pi \times \qty{1.596e-9}{s}) = \qty{99.7}{MHz}$ và $\Gamma = \hbar/\tau = \qty{6.582e-16}{eV.s}/\qty{1.596e-9}{s} = \qty{4.12e-7}{eV}$. (c) $f_0 = c/\lambda = \qty{2.466e15}{Hz}$, nên $\Delta\lambda = \lambda\,\Delta f/f_0 = \qty{121.567}{nm} \times 4{,}04 \times 10^{-8} = \qty{4.9e-6}{nm}$. (d) $v = c\sqrt{2k_\mathrm{B}T/(m_\mathrm{a}c^2)} = \qty{2.998e8}{m/s} \times \sqrt{2 \times \qty{0.02585}{eV}/\qty{938.8e6}{eV}} = \qty{2225}{m/s}$. Khi đó $\Delta\lambda_\mathrm{D} = 2\sqrt{\ln 2}\,(v/c)\,\lambda = \qty{1.50e-3}{nm}$, tức là $\qty{30.5}{GHz}$ theo tần số, gấp 306 lần độ rộng tự nhiên. Thời gian sống của mức 2p ngắn hơn của mức natri mười lần, nên độ rộng tự nhiên của nó lớn hơn mười lần, nhưng các nguyên tử nhẹ chuyển động nhanh.
:::

::: answer exr:wpk-bouncing
(a) $z = (\hbar^2/(m^2g))^{1/3} = \qty{7.4}{\micro m}$ và $E = \qty{1.14}{peV}$. (b) Phép ước lượng bằng 0,81 lần giá trị chính xác. (c) $\qty{13.7}{\micro m}$.
:::

::: hint exr:wpk-bouncing
Viết $E(z) = \hbar^2/(2mz^2) + mgz$ và cho $\mathrm{d}E/\mathrm{d}z = 0$, như với nguyên tử hiđrô ở @eq:wpk-h-radius. Tại giá trị nhỏ nhất, phần động năng bằng một nửa phần thế năng.
:::

::: solution exr:wpk-bouncing
(a) $\mathrm{d}E/\mathrm{d}z = -\hbar^2/(mz^3) + mg = 0$ cho $z^3 = \hbar^2/(m^2g)$. Với $m = \qty{1.675e-27}{kg}$ và $g = \qty{9.81}{m/s^2}$, ta có $z^3 = (\qty{1.0546e-34}{J.s})^2/((\qty{1.675e-27}{kg})^2 \times \qty{9.81}{m/s^2}) = \qty{4.04e-16}{m^3}$, nên $z = \qty{7.39e-6}{m}$. Khi đó $\hbar^2/(2mz^2) = \frac{1}{2}mgz$, và $E = \frac{3}{2}mgz = \qty{1.82e-31}{J} = \qty{1.14}{peV}$. (b) $1{,}14/1{,}41 = 0{,}81$. Phép ước lượng cho đúng thang đo vài micrômét và vài peV, nhưng sai hệ số đứng trước, như với nguyên tử hiđrô. (c) $z_1 = E_1/(mg) = \qty{1.41}{peV} \times \qty{1.602e-31}{J/peV}/(\qty{1.675e-27}{kg} \times \qty{9.81}{m/s^2}) = \qty{13.7}{\micro m}$. Một neutron ở trạng thái thấp nhất phần lớn được tìm thấy ở độ cao dưới $\qty{20}{\micro m}$ phía trên gương, chỉ bằng một phần bề dày của một sợi tóc.
:::

::: answer exr:wpk-cold-slit
(a) $\qty{2.0e-5}{rad}$, tức là $4{,}1''$. (b) $\qty{0.20}{mm}$. (c) $\qty{89}{\micro m}$.
:::

::: solution exr:wpk-cold-slit
(a) $\theta_1 = \lambda/a = \qty{2.0e-9}{m}/\qty{1.0e-4}{m} = \qty{2.0e-5}{rad}$, và $\qty{2.0e-5}{rad}/\qty{4.848e-6}{rad} = 4{,}1''$. (b) $2\theta_1L = 2 \times \qty{2.0e-5}{rad} \times \qty{5.0}{m} = \qty{0.20}{mm}$. (c) $\Delta\theta\,L = 0{,}886 \times \qty{2.0e-5}{rad} \times \qty{5.0}{m} = \qty{89}{\micro m}$. Vùng xa đòi hỏi $L \gg a^2/\lambda = \qty{5}{m}$, nên ở $\qty{5}{m}$ hình ảnh mới chỉ gần với dạng ở xa. Ở đó cần tính đầy đủ hình ảnh ở vùng gần, như Zeilinger và các cộng sự đã làm.
:::

::: answer exr:wpk-shull-momentum
(a) $\qty{1.50e-24}{kg.m/s}$ và $\qty{893}{m/s}$. (b) $\qty{9.57e-5}{rad}$, tức là $19{,}7''$. (c) $\qty{0.085}{m/s}$. (d) 0,886. (e) $\qty{0.19}{mm}$.
:::

::: solution exr:wpk-shull-momentum
(a) $p = h/\lambda = \qty{6.626e-34}{J.s}/\qty{4.43e-10}{m} = \qty{1.50e-24}{kg.m/s}$, và $v = p/m_\mathrm{n} = \qty{893}{m/s}$. (b) Theo @eq:wpk-slit-width, $\Delta\theta = 0{,}886 \times \qty{4.43e-10}{m}/\qty{4.1e-6}{m} = \qty{9.57e-5}{rad}$, tức là $19{,}7''$. (c) $v\,\Delta\theta = \qty{893}{m/s} \times \qty{9.57e-5}{rad} = \qty{0.085}{m/s}$. (d) $\Delta p_y = p\,\Delta\theta = \qty{1.43e-28}{kg.m/s}$, nên $a\,\Delta p_y/h = \qty{4.1e-6}{m} \times \qty{1.43e-28}{kg.m/s}/\qty{6.626e-34}{J.s} = 0{,}886$, như nhau với mọi khe. (e) $\Delta\theta \times \qty{2.0}{m} = \qty{0.19}{mm}$.
:::

::: answer exr:wpk-half-width
(a) Cường độ bằng một nửa giá trị đỉnh ở chỗ $(\sin u/u)^2 = 1/2$. (b) $u = 1{,}392$. (c) $\Delta\theta = 2u\lambda/(\pi a) = 0{,}886\,\lambda/a$. (d) 0,443.
:::

::: hint exr:wpk-half-width
Phương pháp Newton cho $g(u) = \sin u/u - 1/\sqrt{2}$ dùng $u_{n+1} = u_n - g(u_n)/g'(u_n)$, với $g'(u) = (u\cos u - \sin u)/u^2$. Bắt đầu từ $u_0 = 1{,}4$.
:::

::: solution exr:wpk-half-width
(a) $I = I_0/2$ ở chỗ $(\sin u/u)^2 = 1/2$. Trong đỉnh trung tâm $\sin u/u$ dương, nên $\sin u/u = 1/\sqrt{2}$. (b) Từ $u_0 = 1{,}4$, ta có $g(1{,}4) = -0{,}003214$ và $g'(1{,}4) = -0{,}3814$, nên $u_1 = 1{,}39157$. Thêm một bước nữa cho $u_2 = 1{,}39156$, vậy $u = 1{,}392$ với bốn chữ số. (c) Các điểm nửa chiều cao nằm tại $\theta = \pm u\lambda/(\pi a)$, nên $\Delta\theta = 2u\lambda/(\pi a) = 2 \times 1{,}3916/\pi \times \lambda/a = 0{,}886\,\lambda/a$. (d) Hai điểm không đầu tiên cách nhau $2\lambda/a$, nên bề rộng bằng $0{,}886/2 = 0{,}443$ lần khoảng cách đó.
:::

::: answer exr:wpk-burst-40
(a) 40. (b) $\qty{975}{Hz}$ và $\qty{1025}{Hz}$. (c) $\qty{22.1}{Hz}$.
:::

::: solution exr:wpk-burst-40
(a) $\qty{1000}{Hz} \times \qty{0.040}{s} = 40$ chu kì. (b) Các điểm không đầu tiên nằm tại $f_0 \pm 1/T = \qty{1000}{Hz} \pm \qty{25}{Hz}$. (c) Theo @eq:wpk-burst-width, $\Delta f = 0{,}886/\qty{0.040}{s} = \qty{22.1}{Hz}$.
:::

::: answer exr:wpk-lab-lambda
(a) $\qty{625}{nm}$. (b) $\pm\qty{33}{nm}$, tức là 5,2 phần trăm. (c) Hai giá trị khớp nhau. (d) Sai số của bề rộng khe.
:::

::: solution exr:wpk-lab-lambda
(a) $\lambda = aD_3/(6L) = \qty{1.00e-4}{m} \times \qty{0.075}{m}/(6 \times \qty{2.00}{m}) = \qty{6.25e-7}{m}$. (b) Các sai số tương đối là 5 phần trăm từ $a$, 1,3 phần trăm từ $D_3$ và 0,5 phần trăm từ $L$. Ba sai số này đến từ các phép đo riêng rẽ, nên chúng độc lập và cộng theo căn của tổng bình phương: $\sqrt{5^2 + 1{,}33^2 + 0{,}5^2} = 5{,}2$ phần trăm, tức là $\qty{33}{nm}$. (c) Hiệu so với nhãn là $\qty{25}{nm}$, còn hai sai số gộp lại cho $\sqrt{33^2 + 10^2} = \qty{34}{nm}$. Hai giá trị khớp nhau. (d) Bề rộng của khe gây ra gần hết sai số. Đo hai dải giấy đã dùng, bằng thước lá hoặc bằng một chồng mười dải như thế, sẽ làm sai số nhỏ đi. Các khe khác trong bảng cũng giúp ích, như phép khớp trong bài thí nghiệm cho thấy.
:::

::: answer exr:wpk-gauss-burst
(a) $(2\sqrt{2\ln 2})^2\sigma_t\sigma_f = 8\ln 2/(4\pi) = 0{,}441$. (b) Hàm chữ nhật cho 0,886, gấp đôi. (c) Công suất của nó còn kéo dài thành hai đuôi thoai thoải ra ngoài bề rộng ở nửa chiều cao, nên xung dài hơn con số của bề rộng ấy, và nó không có mép sắc để tạo ra các đỉnh phụ trong phổ.
:::

::: hint exr:wpk-gauss-burst
Một hàm Gauss có độ lệch chuẩn $\sigma$ giảm xuống một nửa giá trị đỉnh tại $\pm\sigma\sqrt{2\ln 2}$, nên bề rộng toàn phần ở nửa chiều cao của nó là $2\sqrt{2\ln 2}\,\sigma = 2{,}355\,\sigma$.
:::

::: solution exr:wpk-gauss-burst
(a) Các bề rộng toàn phần là $2{,}355\,\sigma_t$ theo thời gian và $2{,}355\,\sigma_f$ theo tần số. Tích của chúng là $8\ln 2\,\sigma_t\sigma_f = 8\ln 2/(4\pi) = 2\ln 2/\pi = 0{,}441$. (b) Một xung chữ nhật dài $T$ có công suất rộng $T$ theo thời gian, và theo @eq:wpk-burst-width phổ của nó rộng $0{,}886/T$. Tích bằng 0,886, gấp đôi tích của hàm Gauss. (c) Hàm Gauss đạt cận $\sigma_t\sigma_f = 1/(4\pi)$ của @sec:fou-bound. Công suất của nó còn kéo dài thành hai đuôi thoai thoải ra ngoài bề rộng toàn phần ở nửa chiều cao. Sóng kéo dài lâu hơn con số của bề rộng ấy, mà sóng dài hơn thì có phổ hẹp hơn. Hàm chữ nhật dừng đột ngột ở hai mép, nên theo thời gian nó không có đuôi như vậy. Thay vào đó, mép sắc của nó đưa phần đuôi vào phổ, dưới dạng các đỉnh phụ giảm chậm.
:::

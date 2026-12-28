---
title: Ước lượng bằng hệ thức bất định
source: content/Q1-modern-physics/12-wave-packets/05-wpk-estimates.md
source_hash: "1f118942"
translator: agent
reviewed_by: ""
---

Hệ thức bất định là một cận, không phải công thức cho ra một con số. Dù vậy, nếu dùng cẩn thận, nó vẫn cho biết kích thước của các vật. Đặt một hạt vào một vùng rộng $\Delta x$ thì động lượng của nó phải trải ra cỡ $\hbar/\Delta x$. Độ trải ấy mang theo động năng, và năng lượng toàn phần nhỏ nhất quyết định kích thước. Theo cách đó, mục này tìm kích thước của nguyên tử hiđrô, năng lượng nhỏ nhất của một lò xo và độ rộng của một vạch phổ.

## Một nguyên tử lớn đến đâu?

Một electron liên kết với một proton được tìm thấy trong khoảng cách cỡ $r$ tính từ proton. Lấy $\Delta x \approx r$, thì động lượng trải ra cỡ $\hbar/r$. Động lượng trung bình bằng không, vì trung bình electron đứng yên một chỗ. Khi đó động năng trung bình của nó cỡ $\hbar^2/(2m_\mathrm{e}r^2)$, còn thế năng cỡ $-e^2/(4\pi\varepsilon_0 r)$. Năng lượng toàn phần
$$
E(r) = \frac{\hbar^2}{2m_\mathrm{e}r^2} - \frac{e^2}{4\pi\varepsilon_0 r}
$$ {#eq:wpk-h-energy}
gồm hai phần kéo về hai phía ngược nhau, @fig:wpk-hydrogen-energy. Nguyên tử nhỏ thì động năng lớn, nguyên tử lớn thì lực hút yếu. Năng lượng nhỏ nhất nằm ở chỗ $\mathrm{d}E/\mathrm{d}r = 0$, tức là tại
$$
r = \frac{4\pi\varepsilon_0\hbar^2}{m_\mathrm{e}e^2} = a_0, \qquad E = -\frac{e^2}{8\pi\varepsilon_0 a_0}.
$$ {#eq:wpk-h-radius}
Đây là bán kính Bohr của Chương 8 (@eq:bhr-radius), nhưng giờ không cần quy tắc nào về quỹ đạo.

::: figure fig:wpk-hydrogen-energy {fig=q1-12-hydrogen-energy width=0.8}
Ước lượng @eq:wpk-h-energy cho nguyên tử hiđrô. Động năng $\hbar^2/(2m_\mathrm{e}r^2)$ của độ trải động lượng tăng lên khi electron bị ép lại. Thế năng $-e^2/(4\pi\varepsilon_0 r)$ giảm xuống. Tổng của chúng nhỏ nhất, bằng $\qty{-13.6}{eV}$, tại $r = a_0 = \qty{0.0529}{nm}$.
:::

::: example ex:wpk-hydrogen (Kích thước và năng lượng của nguyên tử hiđrô)
Tìm $a_0$ và $E$ từ @eq:wpk-h-radius. Dùng $\hbar c = \qty{197.327}{eV.nm}$, $m_\mathrm{e}c^2 = \qty{510999}{eV}$ và $e^2/(4\pi\varepsilon_0) = \qty{1.43996}{eV.nm}$.

Nhân cả tử và mẫu của $a_0$ với $c^2$:
$$
a_0 = \frac{(\hbar c)^2}{m_\mathrm{e}c^2 \times e^2/(4\pi\varepsilon_0)} = \frac{(\qty{197.327}{eV.nm})^2}{\qty{510999}{eV} \times \qty{1.43996}{eV.nm}} = \qty{0.0529}{nm}.
$$
Khi đó $E = -\qty{1.43996}{eV.nm}/(2 \times \qty{0.0529177}{nm}) = \qty{-13.61}{eV}$. Cả hai đều khớp với kích thước đo được và năng lượng ion hoá của nguyên tử hiđrô, $\qty{13.6}{eV}$ (@sec:bhr-bohr-model).
:::

Sự khớp này tốt hơn mức mà phép ước lượng xứng đáng được hưởng. Cận của Kennard với $\Delta x = r$ cho $\Delta p_x \geq \hbar/(2r)$, tức là động năng chỉ bằng một phần tư. Khi đó cùng các bước ấy cho $r = a_0/4$ và $E = \qty{-54.4}{eV}$. Phương pháp này xác định thang đo, chứ không xác định hệ số đứng trước. Nó buộc phải cho một bội số của $a_0$, vì $a_0$ là độ dài duy nhất mà $\hbar$, $m_\mathrm{e}$ và $e^2/(4\pi\varepsilon_0)$ có thể tạo ra. Ở trạng thái cơ bản mà Q2 sẽ tính, giá trị trung bình của $p^2$ đúng bằng $\hbar^2/a_0^2$ và giá trị trung bình của $1/r$ bằng $1/a_0$. Phép đoán $p \approx \hbar/r$ tình cờ trúng cả hai.

Phép ước lượng này cũng trả lời câu hỏi mà mẫu Bohr còn bỏ ngỏ. Một electron cổ điển sẽ xoắn ốc rơi vào proton. Một sóng thì không thể, vì ép sóng lại làm động năng tăng theo $1/r^2$, nhanh hơn mức lực hút làm năng lượng giảm theo $1/r$. Hệ thức bất định giữ cho nguyên tử khỏi sụp đổ.

## Năng lượng nhỏ nhất của một lò xo

Một hạt khối lượng $m$ gắn vào một lò xo có độ cứng $k_\mathrm{s}$ dao động với $\omega = \sqrt{k_\mathrm{s}/m}$. Theo vật lí cổ điển, nó có thể nằm yên ở đáy mà không có năng lượng nào. Một sóng thì không thể. Xét một trạng thái có vị trí trung bình và động lượng trung bình bằng không. Năng lượng trung bình của nó là $(\Delta p_x)^2/2m + \frac{1}{2}m\omega^2(\Delta x)^2$, và @thm:wpk-heisenberg cho $\Delta p_x \geq \hbar/(2\Delta x)$. Vì vậy
$$
E \geq \frac{\hbar^2}{8m(\Delta x)^2} + \frac{1}{2}m\omega^2(\Delta x)^2 \geq \frac{1}{2}\hbar\omega.
$$ {#eq:wpk-zero-point}
Bước thứ hai tìm giá trị nhỏ nhất theo $\Delta x$, đạt tại $(\Delta x)^2 = \hbar/(2m\omega)$, @fig:wpk-zero-point (a). Một vị trí trung bình hay một động lượng trung bình khác không chỉ làm tăng thêm năng lượng, nên cận này đúng cho mọi trạng thái. Ở đây phép ước lượng là chính xác. Hàm Gauss đạt dấu bằng ở cả hai bước, và Q2 tìm ra $\frac{1}{2}\hbar\omega$ là mức thấp nhất của dao động tử. Năng lượng nhỏ nhất này là **năng lượng điểm không**. Dao động tử vẫn giữ nó ngay cả ở nhiệt độ không tuyệt đối.

::: figure fig:wpk-zero-point {fig=q1-12-zero-point width=1}
Năng lượng điểm không của một lò xo, tính theo đơn vị $\hbar\omega$, với $x_0 = \sqrt{\hbar/(2m\omega)}$. (a) Năng lượng nhỏ nhất của một trạng thái có độ rộng $\Delta x$, @eq:wpk-zero-point: phần động năng $\hbar^2/(8m(\Delta x)^2)$ và phần thế năng $\frac{1}{2}m\omega^2(\Delta x)^2$. Tổng của chúng nhỏ nhất, bằng $\frac{1}{2}\hbar\omega$, tại $\Delta x = x_0$. (b) Thế năng $\frac{1}{2}m\omega^2x^2$, mức $\frac{1}{2}\hbar\omega$ và mật độ $|\psi|^2$ của trạng thái cơ bản dạng Gauss, vẽ trên mức ấy với một thang đo riêng.
:::

::: example ex:wpk-hcl (Dao động của phân tử HCl)
Trong một phân tử H35Cl, hai nguyên tử dao động dọc theo liên kết với số sóng điều hoà $\qty{2990.9}{cm^{-1}}$ [@huber1979]. Khối lượng rút gọn là $\qty{0.9796}{u}$. Tìm năng lượng điểm không và độ rộng $\Delta x$ của độ dài liên kết ở trạng thái cơ bản.

Tần số góc là $\omega = 2\pi c\tilde{\nu} = 2\pi \times \qty{2.998e10}{cm/s} \times \qty{2990.9}{cm^{-1}} = \qty{5.634e14}{s^{-1}}$. Vậy
$$
\frac{1}{2}\hbar\omega = \frac{\qty{1.0546e-34}{J.s} \times \qty{5.634e14}{s^{-1}}}{2} = \qty{2.971e-20}{J} = \qty{0.185}{eV}.
$$
Với $m = \qty{0.9796}{u} = \qty{1.6267e-27}{kg}$, ta có $\Delta x = \sqrt{\hbar/(2m\omega)} = \qty{7.6}{pm}$. Con số này bằng 6 phần trăm độ dài liên kết $\qty{127}{pm}$. Năng lượng điểm không gấp 7 lần năng lượng nhiệt $k_\mathrm{B}T = \qty{0.026}{eV}$ ở nhiệt độ phòng. Vì thế gần như mọi phân tử HCl trong không khí của một căn phòng đều ở trạng thái thấp nhất, và vẫn dao động.
:::

Với một vật $\qty{0.10}{kg}$ gắn vào một lò xo $\qty{10}{N/m}$, ta có $\omega = \qty{10}{s^{-1}}$. Khi đó năng lượng điểm không là $\qty{5.3e-34}{J}$, và $\Delta x = \qty{7.3e-18}{m}$, nhỏ hơn nhiều so với kích thước của một proton. Năng lượng nhiệt ở nhiệt độ phòng lớn hơn $10^{13}$ lần. Chuyển động điểm không của một lò xo lớn là có thật, nhưng chuyển động nhiệt che lấp nó.

## Không có electron trong hạt nhân

Trước khi neutron được tìm ra vào năm 1932, nhiều nhà vật lí cho rằng hạt nhân chứa proton và electron. Hệ thức bất định loại bỏ các electron ấy. Ép một electron vào một hạt nhân bán kính $r = \qty{5}{fm}$ thì động lượng của nó trải ra cỡ $p = \hbar/r$. Khi đó $pc = \qty{197.3}{MeV.fm}/\qty{5}{fm} = \qty{39.5}{MeV}$, lớn hơn nhiều so với $m_\mathrm{e}c^2$. Động năng là $\sqrt{(pc)^2 + (m_\mathrm{e}c^2)^2} - m_\mathrm{e}c^2 = \qty{39.0}{MeV}$.

Không gì có thể giữ được một electron như vậy. Với 50 proton, năng lượng điện của nó ở mép hạt nhân là $-Ze^2/(4\pi\varepsilon_0 r) = \qty{-14.4}{MeV}$, và ở tâm là $\qty{-21.6}{MeV}$. Các electron của phân rã beta bay ra với vài MeV, chứ không phải hàng chục MeV (@sec:dcy-energy). Một proton hay một neutron có cùng động lượng ấy có động năng $(pc)^2/(2mc^2) = \qty{0.83}{MeV}$. Con số này nhỏ hơn năng lượng liên kết cỡ $\qty{8}{MeV}$ cho mỗi nucleon (@sec:rth-protons-neutrons), nên nucleon thì nằm vừa trong hạt nhân, còn electron thì không. Một electron beta được tạo ra ngay lúc phân rã. Nó chưa bao giờ ở bên trong hạt nhân.

## Năng lượng và thời gian

Một sóng $e^{-i\omega t}$ kéo dài mãi mãi có một tần số duy nhất, nên có một năng lượng duy nhất $E = \hbar\omega$. Một trạng thái chỉ tồn tại trong thời gian $\Delta t$ là một bó sóng theo thời gian. Định lí $\sigma_t\sigma_f \geq 1/(4\pi)$ của M2 (@sec:fou-bound), cùng với $E = hf$, cho
$$
\Delta E\,\Delta t \geq \frac{\hbar}{2}.
$$ {#eq:wpk-energy-time}
Đây là **hệ thức bất định giữa năng lượng và thời gian**. Điều kiện của nó khác với điều kiện của @thm:wpk-heisenberg. $\Delta E$ là độ trải của năng lượng, một độ lệch chuẩn trên nhiều bản sao. $\Delta t$ không phải độ trải của một thời gian đo được. Nó là khoảng thời gian trong đó trạng thái thay đổi rõ rệt, chẳng hạn độ dài của một xung hay thời gian sống của một mức. Đồng hồ đọc được thời gian, nhưng không phép đo nào trên hạt cho kết quả là $t$.

Một nguyên tử ở một mức kích thích sống trong thời gian trung bình $\tau$ rồi phát ra một photon. Xác suất để nó vẫn còn ở trạng thái kích thích sau thời gian $t$ là $e^{-t/\tau}$. Vì vậy biên độ ánh sáng của nó tắt dần theo $e^{-t/(2\tau)}$, @fig:wpk-natural-width (a). Theo biến đổi Fourier, phổ công suất của một sóng như vậy là một đỉnh có dạng $1/((f - f_0)^2 + (4\pi\tau)^{-2})$. Bề rộng toàn phần ở nửa chiều cao của nó là
$$
\Delta f = \frac{1}{2\pi\tau}, \qquad \Gamma = h\,\Delta f = \frac{\hbar}{\tau}.
$$ {#eq:wpk-linewidth}
Mọi vạch phổ đều rộng ít nhất chừng ấy, đó là **độ rộng tự nhiên của vạch phổ**. Mức nào sống lâu hơn thì cho vạch sắc nét hơn. Một vạch chỉ sắc nét khi cả hai mức của nó đều sống lâu.

::: figure fig:wpk-natural-width {fig=q1-12-natural-width width=1}
Độ rộng tự nhiên của vạch D2 của natri, với thời gian sống $\tau = \qty{16.2}{ns}$. (a) Biên độ ánh sáng của một nguyên tử tắt dần theo $e^{-t/(2\tau)}$, nét đứt. Dao động được vẽ chậm hơn thực tế một triệu lần. (b) Phổ công suất của nó, một đỉnh có bề rộng toàn phần $\Delta f = 1/(2\pi\tau) = \qty{9.8}{MHz}$ ở nửa chiều cao, @eq:wpk-linewidth.
:::

::: example ex:wpk-na-width (Độ rộng của vạch vàng natri)
Mức trên của vạch D2 của natri ở $\qty{588.995}{nm}$ phân rã với tốc độ $A = \qty{6.16e7}{s^{-1}}$ [@kramida2026]. Tìm thời gian sống của mức ấy, độ rộng tự nhiên theo tần số và theo năng lượng, và độ rộng tính theo phần của tần số.

Thời gian sống là $\tau = 1/A = \qty{16.2}{ns}$. Theo @eq:wpk-linewidth,
$$
\Delta f = \frac{1}{2\pi \times \qty{16.234e-9}{s}} = \qty{9.80}{MHz}, \qquad \Gamma = \frac{\hbar}{\tau} = \frac{\qty{6.582e-16}{eV.s}}{\qty{16.234e-9}{s}} = \qty{4.05e-8}{eV}.
$$
Tần số của vạch là $f_0 = c/\lambda = \qty{5.090e14}{Hz}$, nên $\Delta f/f_0 = 1{,}93 \times 10^{-8}$. Theo bước sóng, độ rộng là $\qty{1.13e-5}{nm}$.
:::

Vạch vàng trong ngọn lửa rộng hơn thế rất nhiều. Trong ngọn lửa ở $\qty{2000}{K}$, các nguyên tử chuyển động, và hiệu ứng Doppler làm vạch trải ra trên $\qty{3.4}{GHz}$, cỡ 350 lần độ rộng tự nhiên. Ánh sáng laser cắt vuông góc qua một chùm mảnh các nguyên tử tránh được phần lớn độ dịch Doppler, và có thể phân giải những độ rộng gần với độ rộng tự nhiên.

::: check chk:wpk-estimates
1. Vì sao phép ước lượng cho nguyên tử hiđrô cho đúng thang đo nhưng không cho một hệ số đứng trước đáng tin cậy?
2. Một lò xo được làm cứng gấp đôi, khối lượng giữ nguyên. Năng lượng điểm không của nó thay đổi bao nhiêu lần?
3. Một mức sống trong $\qty{1}{ns}$. Hãy ước lượng độ rộng tự nhiên của các vạch của nó theo MHz.
4. $\Delta t$ trong @eq:wpk-energy-time có phải là độ lệch chuẩn của các thời gian đo được không?
:::

---
title: Dựng một bó sóng từ các sóng
source: content/Q1-modern-physics/12-wave-packets/01-wpk-packets.md
source_hash: "c0aa7b08"
translator: agent
reviewed_by: ""
---

Một sóng phẳng $e^{i(kx - \omega t)}$ có một số sóng $k$ duy nhất, nên cũng có một động lượng duy nhất. Mật độ $|\psi|^2 = 1$ của nó như nhau ở mọi điểm trên đường thẳng, nên một hạt ở trạng thái này có thể được tìm thấy ở bất cứ đâu. Một electron thật thì rời catôt và được ghi nhận trong một máy dò. Mục này dựng một sóng khu trú như thế từ các sóng phẳng và tìm tốc độ chuyển động của nó.

## Hằng số Planck rút gọn

Với số sóng $k = 2\pi/\lambda$ và tần số góc $\omega = 2\pi\nu$, các hệ thức de Broglie (@eq:dbw-de-broglie) có dạng gọn hơn:
$$
p = \hbar k, \qquad E = \hbar\omega, \qquad \hbar = \frac{h}{2\pi} = \qty{1.0546e-34}{J.s}.
$$ {#eq:wpk-hbar}
Hằng số $\hbar$ đọc là "h gạch". Nó giúp bớt một thừa số $2\pi$ trong hầu hết các công thức của chương này. Sóng có số sóng $k$ ứng với động lượng $\hbar k$, và động lượng hướng theo chiều dương của trục $x$ khi $k$ dương.

## Hai sóng và hiện tượng phách

Cộng hai sóng phẳng có cùng biên độ tại $t = 0$, với các số sóng $k_1$ và $k_2 = k_1 + \delta k$. Kí hiệu $\bar{k}$ là trung bình của chúng. Khi đó
$$
e^{ik_1x} + e^{ik_2x} = 2\cos\!\left(\frac{\delta k\,x}{2}\right)e^{i\bar{k}x}, \qquad |\psi|^2 = 2\bigl(1 + \cos(\delta k\,x)\bigr).
$$ {#eq:wpk-two-waves}
Sóng nhanh $e^{i\bar{k}x}$ nằm trong một đường bao biến đổi chậm. Mật độ có các đỉnh cách nhau $2\pi/\delta k$, đó là hiện tượng phách của M2 nhưng xảy ra trong không gian (@eq:dsp-two-wave-sum). Hai sóng có số sóng gần nhau cho các phách dài, @fig:wpk-sum-waves (a).

::: figure fig:wpk-sum-waves {fig=q1-12-sum-waves width=1 interactive=wpk-sum}
Tổng của các sóng phẳng tại $t = 0$; hình vẽ phần thực. (a) Hai sóng cùng biên độ có số sóng chênh nhau $\delta k$. Đường bao (nét đứt) lặp lại sau mỗi khoảng $2\pi/\delta k$. (b) Năm sóng cách nhau $\delta k$, biên độ giảm dần từ sóng ở giữa ra hai bên. Các chớp sóng hẹp hơn, và chúng vẫn lặp lại sau mỗi khoảng $2\pi/\delta k$. Vị trí tính theo đơn vị $2\pi/\delta k$.
:::

Càng nhiều sóng thì các đỉnh càng hẹp. Lấy năm sóng cách nhau $\delta k$, với biên độ giảm dần từ sóng ở giữa. Các chớp sóng của chúng trên @fig:wpk-sum-waves (b) hẹp hơn nhiều so với các phách của hai sóng. Chúng vẫn lặp lại sau mỗi khoảng $2\pi/\delta k$, vì ở những chỗ đó cả năm sóng lại cùng pha. Muốn có một chớp sóng duy nhất, ta cần các sóng ở mọi số sóng trong một dải, không bỏ sót chỗ nào. Khi đó tổng trở thành tích phân.

## Tích phân Fourier

Một sóng $\psi(x)$ trên đường thẳng là tổng của các sóng phẳng với các biên độ $\phi(k)$:
$$
\psi(x) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\phi(k)\,e^{ikx}\,\mathrm{d}k, \qquad \phi(k) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\psi(x)\,e^{-ikx}\,\mathrm{d}x.
$$ {#eq:wpk-fourier}
Đây là biến đổi Fourier của M2 và F4 (@eq:fou-transform; @eq:ftr-transform), viết trong không gian, với số sóng thay cho tần số. Thừa số $1/\sqrt{2\pi}$ đứng trước cả hai tích phân chia đều $2\pi$ của @eq:ftr-inverse cho hai vế. Với cách chọn đó, đẳng thức Parseval (@eq:ftr-parseval; math3:N8, Chương 3) không có thừa số nào:
$$
\int_{-\infty}^{\infty}|\psi(x)|^2\,\mathrm{d}x = \int_{-\infty}^{\infty}|\phi(k)|^2\,\mathrm{d}k.
$$ {#eq:wpk-parseval}
Vậy khi $\psi$ đã chuẩn hoá thì $\phi$ cũng được chuẩn hoá. Theo quy tắc Born, $|\psi|^2\,\mathrm{d}x$ là xác suất tìm thấy hạt trong $\mathrm{d}x$ (@law:dbw-born-rule). Tương tự, $|\phi(k)|^2\,\mathrm{d}k$ là xác suất để phép đo động lượng cho một giá trị nằm giữa $\hbar k$ và $\hbar(k + \mathrm{d}k)$. Cơ học lượng tử coi điều này là một quy tắc, và Q2 phát biểu nó cho mọi trạng thái. Trong chương này ta dùng nó và kiểm tra các hệ quả của nó.

Một **bó sóng vật chất** là một sóng $\psi$ mà các biên độ $\phi(k)$ chỉ lớn ở gần một số sóng $k_0$. Khi đó mật độ $|\psi|^2$ của nó chỉ lớn trong một vùng giới hạn. Dải số sóng càng hẹp thì vùng ấy càng rộng, như các phách của hai sóng gần nhau đã cho thấy.

## Bó sóng Gauss

Có một bó sóng tính được bằng tay, và hoá ra nó là bó sóng tốt nhất theo một nghĩa mà Mục 2 sẽ làm cho chính xác.

::: theorem thm:wpk-gaussian (Biến đổi Fourier của một bó sóng Gauss) {lean="none: Mathlib has the Gaussian integral and the Fourier transform of a Gaussian; the link to this normalized packet is a target of the Lean list of Q1 that is not written yet"}
Cho $\sigma > 0$ và $k_0$ là một số thực bất kì. Bó sóng
$$
\psi(x) = \left(2\pi\sigma^2\right)^{-1/4}e^{-x^2/(4\sigma^2)}\,e^{ik_0x}
$$ {#eq:wpk-gauss-x}
có các biên độ
$$
\phi(k) = \left(\frac{2\sigma^2}{\pi}\right)^{1/4}e^{-\sigma^2(k - k_0)^2}.
$$ {#eq:wpk-gauss-k}
Cả hai đều đã chuẩn hoá. Mật độ $|\psi|^2$ là một phân bố chuẩn có trung bình 0 và độ lệch chuẩn $\sigma$. Mật độ $|\phi|^2$ là một phân bố chuẩn có trung bình $k_0$ và độ lệch chuẩn $1/(2\sigma)$.
:::

Để thấy điều đó, thay @eq:wpk-gauss-x vào tích phân thứ hai của @eq:wpk-fourier. Số mũ là $-x^2/(4\sigma^2) - i(k - k_0)x$. Đưa về dạng bình phương đủ theo $x$ rồi dùng $\int e^{-a(x + b)^2}\,\mathrm{d}x = \sqrt{\pi/a}$, công thức này vẫn đúng khi độ dời $b$ là số phức (math3:N2, Chương 10). Với $a = 1/(4\sigma^2)$, tích phân bằng $2\sigma\sqrt{\pi}\,e^{-\sigma^2(k - k_0)^2}$. Các hằng số đứng trước cho ta @eq:wpk-gauss-k. Các bình phương là $|\psi|^2 \propto e^{-x^2/(2\sigma^2)}$ và $|\phi|^2 \propto e^{-(k - k_0)^2/(2(1/2\sigma)^2)}$, hai phân bố chuẩn.

Thừa số $e^{ik_0x}$ là một sóng phẳng có động lượng $\hbar k_0$. Hàm Gauss đứng trước cho nó một vị trí. Biến đổi Fourier của nó là một hàm Gauss có tâm tại $k_0$, nên bó sóng chứa các động lượng gần $\hbar k_0$ và không chứa động lượng nào khác. Bó sóng hẹp có biến đổi Fourier rộng, bó sóng rộng có biến đổi Fourier hẹp: hai độ rộng $\sigma$ và $1/(2\sigma)$ biến đổi ngược chiều nhau. Trên @fig:wpk-opening (c) và (d), $\sigma = \qty{1}{nm}$ và $k_0 = 2\pi/\qty{0.2}{nm}$.

## Vận tốc nhóm

Mỗi sóng phẳng chuyển động riêng rẽ. Sóng có số sóng $k$ có tần số $\omega(k) = E/\hbar$, trong đó $E$ là năng lượng ứng với động lượng $\hbar k$. Bó sóng tại thời điểm $t$ là
$$
\psi(x, t) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\phi(k)\,e^{i(kx - \omega(k)t)}\,\mathrm{d}k.
$$ {#eq:wpk-packet-t}
Chỉ các số sóng gần $k_0$ là đáng kể. Gần $k_0$, viết $\omega(k) \approx \omega_0 + v_\mathrm{g}(k - k_0)$ với $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ tại $k_0$, tức là hai số hạng đầu của chuỗi Taylor (@eq:dsp-taylor). Pha trở thành $kx - \omega t \approx k(x - v_\mathrm{g}t) + (k_0v_\mathrm{g} - \omega_0)t$. Số hạng cuối như nhau với mọi $k$ và ra khỏi tích phân thành một thừa số có môđun bằng 1. Do đó
$$
\psi(x, t) \approx e^{i(k_0v_\mathrm{g} - \omega_0)t}\,\psi(x - v_\mathrm{g}t, 0), \qquad v_\mathrm{g} = \left.\frac{\mathrm{d}\omega}{\mathrm{d}k}\right|_{k_0}.
$$ {#eq:wpk-group}
Mật độ $|\psi|^2$ chuyển động với vận tốc nhóm $v_\mathrm{g}$ mà không đổi hình dạng. Số hạng của chuỗi Taylor mà ta đã bỏ, $\frac{1}{2}\omega''(k - k_0)^2$, làm bó sóng nhoè ra, và Mục 4 sẽ giữ lại số hạng ấy.

Với một hạt tự do chuyển động chậm so với ánh sáng, $E = p^2/(2m)$. Cùng với @eq:wpk-hbar, điều này cho tần số của từng sóng:
$$
\omega(k) = \frac{\hbar k^2}{2m}, \qquad v_\mathrm{g} = \frac{\hbar k_0}{m} = \frac{p}{m} = v, \qquad v_\mathrm{p} = \frac{\omega}{k_0} = \frac{\hbar k_0}{2m} = \frac{v}{2}.
$$ {#eq:wpk-free}
Bó sóng chuyển động với tốc độ $v$ của hạt, đúng như kết quả tương đối tính ở Chương 11 (@eq:dbw-group-velocity). @fig:wpk-dispersion đọc hai vận tốc trên đồ thị của $\omega(k)$. Vận tốc nhóm là hệ số góc của tiếp tuyến tại $k_0$. Vận tốc pha là hệ số góc của đường thẳng nối gốc toạ độ với điểm đó.

::: figure fig:wpk-dispersion {fig=q1-12-dispersion width=1}
Tần số góc theo số sóng. (a) Ánh sáng trong chân không, $\omega = ck$. Đường thẳng từ gốc toạ độ và tiếp tuyến trùng nhau, nên vận tốc pha và vận tốc nhóm đều bằng $c$. (b) Một electron tự do, $\omega = \hbar k^2/2m$. Tiếp tuyến tại $k_0$ (nét đứt) có hệ số góc $v_\mathrm{g} = v$. Đường thẳng từ gốc toạ độ (nét chấm) có hệ số góc bằng một nửa, $v_\mathrm{p} = v/2$.
:::

Các đỉnh sóng chuyển động với tốc độ $v/2$, chậm bằng một nửa bó sóng. Chúng xuất hiện ở đầu bó sóng, trôi dần về phía sau qua bó sóng, rồi tắt ở đuôi, @fig:wpk-moving-packet. Chương 11 tìm được vận tốc pha $c^2/v$, lớn hơn tốc độ ánh sáng (@eq:dbw-phase-velocity). Cả hai câu trả lời đều đúng, vì mỗi cách tính năng lượng từ một mốc khác nhau. Chương 11 lấy năng lượng toàn phần, có cả năng lượng nghỉ $mc^2$. Ở đây $E$ chỉ là động năng. Cộng thêm một hằng số $C$ vào năng lượng thì mọi $\omega(k)$ tăng thêm $C/\hbar$. Điều đó nhân $\psi$ với thừa số $e^{-iCt/\hbar}$ có môđun bằng 1, làm thay đổi vận tốc pha nhưng không đổi hệ số góc $\mathrm{d}\omega/\mathrm{d}k$ và mật độ $|\psi|^2$. Không thí nghiệm nào thấy được pha của một sóng vật chất riêng lẻ, nên vận tốc pha không có giá trị đo được. Vận tốc nhóm mới là tốc độ mà ta thấy hạt chuyển động.

::: figure fig:wpk-moving-packet {fig=q1-12-moving-packet width=1}
Một bó sóng electron tự do tại $t = 0$ và tại một thời điểm sau đó $t_1$, với đường bao (nét đứt) và phần thực của $\psi$. Tâm của đường bao dời đi một quãng $vt_1$. Một đỉnh sóng được đánh dấu chỉ dời đi $vt_1/2$, nên nó tụt lại sau tâm. Bó sóng cũng rộng ra một chút, đó là hiệu ứng của Mục 4.
:::

::: example ex:wpk-electron-100 (Một bó sóng 100 eV)
Một bó sóng electron có động năng trung bình $\qty{100}{eV}$. Tìm vận tốc nhóm, số sóng trung bình và vận tốc pha của nó.

Động năng là $K = \qty{1.602e-17}{J}$. Tốc độ là $v = \sqrt{2K/m_\mathrm{e}} = \qty{5.93e6}{m/s}$, đó cũng là vận tốc nhóm. Động lượng là $p = m_\mathrm{e}v = \qty{5.40e-24}{kg.m/s}$, nên
$$
k_0 = \frac{p}{\hbar} = \frac{\qty{5.403e-24}{kg.m/s}}{\qty{1.0546e-34}{J.s}} = \qty{5.12e10}{m^{-1}},
$$
và bước sóng là $2\pi/k_0 = \qty{0.123}{nm}$. Vận tốc pha theo @eq:wpk-free là $v/2 = \qty{2.97e6}{m/s}$. Nếu tính cả năng lượng nghỉ thì nó bằng $c^2/v = 50{,}5\,c$. Dù tính cách nào, một máy dò đặt cách $\qty{0.50}{m}$ cũng thấy bó sóng đến sau $\qty{0.50}{m}/v = \qty{84.3}{ns}$.
:::

Ánh sáng trong chân không có $\omega = ck$, một đường thẳng qua gốc toạ độ. Mọi sóng phẳng của một xung sáng đều chuyển động với tốc độ $c$, nên vận tốc pha và vận tốc nhóm bằng nhau, và xung giữ nguyên hình dạng (@sec:dsp-no-spreading). Electron thì khác, vì đường $\omega(k)$ của nó bị uốn cong.

::: check chk:wpk-packets
1. Hai sóng phẳng có số sóng $\qty{10.0}{nm^{-1}}$ và $\qty{10.5}{nm^{-1}}$. Các đỉnh của mật độ cách nhau bao xa?
2. Trong một bó sóng electron, các đỉnh sóng chuyển động nhanh hơn hay chậm hơn bó sóng? Chúng trôi qua bó sóng theo chiều nào?
3. Một bó sóng Gauss có $\sigma = \qty{0.5}{nm}$. Độ lệch chuẩn của các số sóng của nó bằng bao nhiêu?
:::

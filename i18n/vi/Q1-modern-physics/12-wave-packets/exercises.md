---
title: Bài tập
source: content/Q1-modern-physics/12-wave-packets/exercises.md
source_hash: "3e09d3c2"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hay ba ý. Bài tập mức 3 cần bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Dựng một bó sóng từ các sóng

::: exercise exr:wpk-beats (Phách của hai sóng vật chất) {level=1 kind=computation}
Hai sóng phẳng cùng biên độ có bước sóng $\qty{0.500}{nm}$ và $\qty{0.510}{nm}$. (a) Tìm khoảng cách giữa hai đỉnh liền nhau của mật độ của sóng tổng, @eq:wpk-two-waves. (b) Giữa hai đỉnh có bao nhiêu đỉnh của sóng trung bình? (c) Bước sóng thứ hai được đổi thành $\qty{0.505}{nm}$. Khoảng cách ở câu (a) thay đổi thế nào?
:::

::: exercise exr:wpk-neutron-velocities (Các vận tốc của một neutron) {level=2 kind=computation}
Một neutron có bước sóng $\qty{0.180}{nm}$. (a) Tìm tốc độ của nó. (b) Tìm vận tốc pha của sóng của nó theo @eq:wpk-free, và theo @eq:dbw-phase-velocity khi tính cả năng lượng nghỉ. (c) Một xung neutron như vậy bay $\qty{10.0}{m}$ từ một bộ ngắt chùm tới một máy dò. Nó mất bao lâu, và bạn đã dùng vận tốc nào?
:::

::: exercise exr:wpk-relativistic-group (Vận tốc nhóm theo thuyết tương đối) {level=3 kind=derivation}
Một hạt tự do khối lượng $m$ có $E^2 = (pc)^2 + (mc^2)^2$, nên sóng của nó có $\omega(k) = \sqrt{c^2k^2 + (mc^2/\hbar)^2}$. (a) Chứng minh rằng $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ bằng tốc độ $v = pc^2/E$ của hạt, và $v_\mathrm{p}v_\mathrm{g} = c^2$. (b) Khi $\hbar k \ll mc$, chứng minh rằng $\omega \approx mc^2/\hbar + \hbar k^2/2m$. (c) So sánh $v_\mathrm{g}$ và $v_\mathrm{p}$ tìm từ (b) với @eq:wpk-free. Giải thích vì sao hai vận tốc pha khác nhau nhiều như vậy trong khi các vận tốc nhóm lại trùng nhau.
:::

## Độ rộng trong không gian và độ rộng theo số sóng

::: exercise exr:wpk-gauss-check (Một bó sóng hẹp) {level=1 kind=computation}
Một electron $\qty{100}{eV}$ ở trong một bó sóng Gauss có $\Delta x = \qty{0.25}{nm}$. (a) Tìm $\Delta k$. (b) So sánh $\Delta k$ với số sóng trung bình của @ex:wpk-electron-100. (c) Tìm độ trải $\hbar\,\Delta k$ của động lượng.
:::

::: exercise exr:wpk-triangle (Bó sóng tam giác) {level=2 kind=derivation}
Lấy $\psi = C(1 - |x|/b)$ khi $|x| < b$ và $\psi = 0$ ở ngoài, với $b > 0$. (a) Tìm $C$ để $\psi$ được chuẩn hoá. (b) Chứng minh rằng $(\Delta x)^2 = b^2/10$. (c) Dùng @eq:wpk-dk-derivative để chứng minh rằng $(\Delta k)^2 = 3/b^2$. (d) Tìm $\Delta x\,\Delta k$ và so sánh với @eq:wpk-width-bound.
:::

::: exercise exr:wpk-exponential (Một bó sóng có đỉnh nhọn) {level=3 kind=derivation}
Lấy $\psi = C e^{-|x|/b}$ với $b > 0$. (a) Tìm $\Delta x$. (b) Tìm $\Delta k$. (c) Tìm tích $\Delta x\,\Delta k$, và cho biết đặc điểm nào của $\psi$ làm tích này lớn hơn tích của bó sóng tam giác.
:::

## Hệ thức Heisenberg

::: exercise exr:wpk-billiard (Một quả bi-a) {level=1 kind=computation}
Tâm của một quả bi-a $\qty{0.17}{kg}$ được biết tới $\Delta x = \qty{1.0}{\micro m}$. (a) Tìm độ trải nhỏ nhất của tốc độ của nó. (b) Một quả bi có tốc độ ấy sẽ đi được bao xa trong một tỉ năm? (c) Hệ thức có hạn chế một ván bi-a không?
:::

::: exercise exr:wpk-electron-slit (Electron qua một khe) {level=2 kind=computation}
Các electron $\qty{100}{eV}$ đi qua một khe rộng $\qty{1.0}{\micro m}$, và một màn đặt sau khe $\qty{0.50}{m}$. (a) Tìm bước sóng của chúng. (b) Tìm góc của các chỗ tối đầu tiên. (c) Tìm khoảng cách giữa hai chỗ tối đầu tiên trên màn. (d) Tìm $p_y \approx h/a$ và so sánh với $p$.
:::

::: exercise exr:wpk-gamma-microscope (Kính hiển vi dùng tia gamma) {level=2 kind=estimation}
Kính hiển vi Heisenberg dùng tia gamma bước sóng $\qty{10}{pm}$ và một thấu kính có nửa góc mở $\alpha = 30^\circ$. (a) Tìm năng lượng của một photon theo keV. (b) Ước lượng $\Delta x$ và $\Delta p_x$ theo @eq:wpk-microscope. (c) Ước lượng tốc độ mà độ giật lùi có thể truyền cho electron. (d) Electron có thể ở lại trong một nguyên tử hiđrô, nơi nó bị liên kết bởi $\qty{13.6}{eV}$, không?
:::

## Sự nhoè của một bó sóng tự do

::: exercise exr:wpk-sodium (Một nguyên tử lạnh) {level=1 kind=computation}
Một nguyên tử natri khối lượng $\qty{23.0}{u}$ được thả ra khỏi một bẫy trong một bó sóng Gauss với $\sigma_0 = \qty{1.0}{\micro m}$. (a) Tìm $\tau$ và thời gian để rộng gấp đôi. (b) Tìm độ rộng của nó sau $\qty{10}{ms}$.
:::

::: exercise exr:wpk-electron-beam (Một electron trên đường tới màn) {level=2 kind=computation}
Một electron $\qty{100}{eV}$ bắt đầu trong một bó sóng Gauss với $\sigma_0 = \qty{1.0}{nm}$ dọc theo đường đi và bay $\qty{0.50}{m}$ tới một màn. (a) Tìm thời gian bay và $\tau$. (b) Tìm độ rộng của bó sóng dọc theo đường đi khi nó tới nơi. (c) Chia cho tốc độ để tìm độ trải của thời điểm đến.
:::

::: exercise exr:wpk-best-width (Độ rộng ban đầu tốt nhất) {level=3 kind=derivation}
Một hạt tự do khối lượng $m$ phải được tìm thấy trong một độ rộng nhỏ nhất có thể sau một khoảng thời gian cố định $T$. (a) Tìm độ rộng ban đầu $\sigma_0$ của bó sóng Gauss làm cho $\sigma(T)$ nhỏ nhất, và chứng minh rằng khi đó $\sigma(T) = \sqrt{2}\,\sigma_0$. (b) Tìm $\sigma_0$ và $\sigma(T)$ cho một electron với $T = \qty{1.0}{ns}$. (c) Tìm chúng cho một hạt bụi $\qty{1.0e-15}{kg}$ với $T = \qty{1.0}{s}$.
:::

## Ước lượng bằng hệ thức bất định

::: exercise exr:wpk-muonic (Nguyên tử hiđrô với một muon) {level=1 kind=estimation}
Muon có điện tích như electron và năng lượng nghỉ $\qty{105.66}{MeV}$, gấp 207 lần năng lượng nghỉ của electron. Trong nguyên tử hiđrô muon, nó thế chỗ electron. (a) Dùng @eq:wpk-h-radius để ước lượng bán kính và năng lượng của trạng thái cơ bản, coi proton đứng yên. (b) So sánh bán kính ấy với bán kính của proton, $\qty{0.84}{fm}$.
:::

::: exercise exr:wpk-lyman-width (Độ rộng của vạch Lyman alpha) {level=2 kind=computation}
Mức 2p của nguyên tử hiđrô phân rã về 1s với tốc độ $A = \qty{6.265e8}{s^{-1}}$ và phát ra ánh sáng $\qty{121.567}{nm}$ [@kramida2026]. (a) Tìm thời gian sống. (b) Tìm độ rộng tự nhiên theo tần số và theo năng lượng. (c) Tìm độ rộng tự nhiên theo bước sóng. (d) Dùng @eq:bhr-doppler-width với $m_\mathrm{a}c^2 = \qty{938.8}{MeV}$, tìm độ rộng Doppler của vạch phát ra từ một chất khí gồm các nguyên tử hiđrô ở $\qty{300}{K}$, rồi so sánh hai độ rộng.
:::

::: exercise exr:wpk-bouncing (Một neutron trên một tấm gương) {level=3 kind=estimation}
Một neutron chậm rơi xuống một tấm gương phẳng nằm ngang và bị gương phản xạ. Một neutron cổ điển có thể nằm yên trên gương mà không có năng lượng nào. (a) Ước lượng độ cao $z$ của trạng thái thấp nhất và năng lượng của nó từ giá trị nhỏ nhất của $mgz + \hbar^2/(2mz^2)$. (b) Q2 giải chính xác bài toán này và tìm được năng lượng thấp nhất $\qty{1.41}{peV}$. Hãy so sánh. (c) Tìm độ cao mà tại đó một neutron cổ điển có đúng năng lượng ấy sẽ quay đầu.
:::

## Neutron của Shull đi qua một khe

::: exercise exr:wpk-cold-slit (Neutron lạnh qua một khe rộng) {level=1 kind=computation}
Các neutron có $\lambda = \qty{2.0}{nm}$ đi qua một khe rộng $\qty{0.10}{mm}$. (a) Tìm góc của những chỗ tối đầu tiên, theo radian và theo giây cung. (b) Tìm khoảng cách giữa hai chỗ tối đầu tiên ở sau khe $\qty{5.0}{m}$. (c) Tìm bề rộng toàn phần ở nửa chiều cao của đỉnh trung tâm tại đó, theo @eq:wpk-slit-width.
:::

::: exercise exr:wpk-shull-momentum (Sau khe hẹp nhất của Shull) {level=2 kind=computation}
Các neutron có $\lambda = \qty{0.443}{nm}$ đi qua một khe rộng $\qty{4.1}{\micro m}$. (a) Tìm động lượng và tốc độ của chúng. (b) Tìm bề rộng toàn phần $\Delta\theta$ ở nửa chiều cao của đỉnh trung tâm, theo radian và theo giây cung. (c) Tìm bề rộng toàn phần ở nửa chiều cao của tốc độ theo phương ngang. (d) Tìm $a\,\Delta p_y/h$. (e) Ở sau khe $\qty{2.0}{m}$, hai điểm nửa chiều cao cách nhau bao xa?
:::

::: exercise exr:wpk-half-width (Hệ số 0,886) {level=3 kind=derivation}
(a) Chứng minh rằng nửa chiều cao của @eq:wpk-slit-pattern nằm ở chỗ $\sin u/u = 1/\sqrt{2}$. (b) Tìm giá trị $u$ này với bốn chữ số. (c) Chứng minh rằng bề rộng toàn phần ở nửa chiều cao là $\Delta\theta = 0{,}886\,\lambda/a$. (d) Bề rộng này bằng bao nhiêu phần khoảng cách giữa hai điểm không đầu tiên?
:::

## Thí nghiệm: xung âm ngắn và khe hẹp

::: exercise exr:wpk-burst-40 (Một xung dài 40 ms) {level=1 kind=computation}
Một xung $\qty{1000}{Hz}$ kéo dài $\qty{40}{ms}$. (a) Nó chứa bao nhiêu chu kì? (b) Tìm tần số của các điểm không đầu tiên trong phổ của nó. (c) Tìm bề rộng toàn phần ở nửa chiều cao của phổ.
:::

::: exercise exr:wpk-lab-lambda (Bước sóng từ một khe) {level=2 kind=data}
Với khe một tờ trong @tbl:wpk-lab-slits, lấy $D_3 = (75 \pm 1)\ \mathrm{mm}$, $a = (0{,}100 \pm 0{,}005)\ \mathrm{mm}$ và $L = (2{,}00 \pm 0{,}01)\ \mathrm{m}$, là ba phép đo riêng rẽ. (a) Tìm $\lambda$ từ @eq:wpk-lab-d3. (b) Tìm sai số của nó. (c) So sánh với nhãn, $(650 \pm 10)\ \mathrm{nm}$. (d) Sai số nào lớn nhất, và làm thế nào để giảm nó?
:::

::: exercise exr:wpk-gauss-burst (Một xung có đường bao Gauss) {level=3 kind=derivation}
Công suất của một xung tăng rồi giảm theo thời gian dạng hàm Gauss với độ lệch chuẩn $\sigma_t$. Khi đó phổ công suất của nó là một hàm Gauss với $\sigma_f = 1/(4\pi\sigma_t)$ (@sec:fou-bound). (a) Chứng minh rằng tích của các bề rộng toàn phần ở nửa chiều cao của công suất theo thời gian và theo tần số là $2\ln 2/\pi = 0{,}441$. (b) Một xung chữ nhật dài $T$ có công suất rộng $T$ theo thời gian. So sánh tích của nó với tích ở câu (a). (c) Vì sao tích của hàm Gauss nhỏ hơn?
:::

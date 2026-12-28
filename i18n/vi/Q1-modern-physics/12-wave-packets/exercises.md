---
title: Bài tập
source: content/Q1-modern-physics/12-wave-packets/exercises.md
source_hash: "d306c010"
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

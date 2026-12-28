---
title: Bài tập
source: content/Q1-modern-physics/13-schrodinger-equation/exercises.md
source_hash: "385fe948"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hay ba ý. Bài tập mức 3 cần bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Một phương trình cho sóng vật chất

::: exercise exr:sch-plane-check (Sóng phẳng của một electron) {level=1 kind=computation}
Một electron tự do có sóng phẳng với $k = \qty{1.00e10}{m^{-1}}$. (a) Tìm bước sóng của nó. (b) Tìm $\omega$ từ @eq:sch-free và năng lượng của electron tính bằng êlectronvôn. (c) Tìm vận tốc pha $\omega/k$ và tốc độ $p/m_\mathrm{e}$ của electron. (d) Giá trị của $\Psi$ tại một chỗ mất bao lâu để quay hết một vòng?
:::

::: exercise exr:sch-linear (Tổng và bình phương) {level=2 kind=derivation}
(a) Chứng tỏ rằng $\Psi = Ae^{i(kx - \omega t)} + Ae^{i(-kx - \omega t)}$ là nghiệm của @eq:sch-free khi $\hbar\omega = \hbar^2k^2/(2m)$. (b) Viết $\Psi$ thành tích của một hàm của $x$ và một hàm của $t$, rồi tìm mật độ $|\Psi|^2$ của nó. Mật độ bằng không ở đâu? (c) Chứng tỏ rằng bình phương của sóng phẳng @eq:sch-plane là một sóng phẳng không thoả mãn @eq:sch-free. Tần số của nó sai bao nhiêu lần?
:::

::: exercise exr:sch-klein-gordon (Phương trình mà Schrödinger gác lại) {level=3 kind=derivation}
Một hạt tự do có $E^2 = (pc)^2 + (mc^2)^2$ ở mọi tốc độ. (a) Thay $E \to i\hbar\,\partial/\partial t$ và $p \to -i\hbar\,\partial/\partial x$ vào hệ thức này, rồi viết phương trình cho $\Psi$ thu được. (b) Tìm điều kiện để một sóng phẳng là nghiệm của nó, và chứng tỏ rằng $\omega$ có thể dương hoặc âm. (c) Thay $\Psi = e^{-imc^2t/\hbar}\,\phi(x, t)$ vào phương trình ở câu (a). Giả sử $\phi$ thay đổi theo thời gian chậm hơn nhiều so với thừa số đứng trước, và chứng tỏ rằng $\phi$ tuân theo @eq:sch-free. (d) Phương trình ở câu (a) cần bao nhiêu điều kiện ban đầu, so với @eq:sch-free?
:::

## Ý nghĩa của hàm sóng

::: exercise exr:sch-normalize-exp (Một đỉnh nhọn) {level=1 kind=computation}
Ở một thời điểm, một hạt có $\Psi = Ne^{-|x|/b}$ với $b > 0$. (a) Tìm $N$. (b) Tìm xác suất tìm thấy hạt với $|x| < b$. (c) Tìm $\langle x\rangle$.
:::

::: exercise exr:sch-ramp (Một đường dốc giữa hai bức tường) {level=2 kind=computation}
Ở một thời điểm, một hạt có $\Psi = Nx$ với $0 < x < L$ và $\Psi = 0$ ở bên ngoài. (a) Tìm $N$. (b) Tìm $\langle x\rangle$ và xác suất tìm thấy hạt ở nửa bên phải. (c) Vì sao đây không thể là hàm sóng của một hạt bị giữ bởi các bức tường vô hạn tại $x = 0$ và $x = L$?
:::

::: exercise exr:sch-node-gauss (Một nút ở giữa) {level=3 kind=computation}
Ở một thời điểm, một hạt có $\Psi = Nx\,e^{-x^2/(2b^2)}$ với $b > 0$. (a) Tìm $N^2$. (b) Tìm $\langle x\rangle$, và mật độ tại chỗ đó. (c) Tìm những chỗ hay tìm thấy hạt nhất. (d) Tìm xác suất để $|x| < b$. Lấy $\mathrm{erf}(1) = 0{,}8427$, trong đó $\mathrm{erf}(z) = (2/\sqrt{\pi})\int_0^ze^{-s^2}\,\mathrm{d}s$.
:::

## Trạng thái dừng

::: exercise exr:sch-phase-period (Sự quay không nhìn thấy được) {level=1 kind=computation}
Trạng thái thấp nhất của hiđrô có $E = \qty{-13.6}{eV}$, và trạng thái kế tiếp có $\qty{-3.4}{eV}$. (a) $\Psi$ của trạng thái thấp nhất mất bao lâu để quay hết một vòng? (b) Tính cả năng lượng nghỉ $\qty{511}{keV}$ của electron vào $E$ rồi tìm lại thời gian ấy. (c) Tìm chu kì của mật độ của tổng hai trạng thái. Thời gian nào trong ba thời gian trên đo được, và đo bằng cách nào?
:::

::: exercise exr:sch-step-tail (Hai bậc thế) {level=2 kind=computation}
Một electron với $E = \qty{2.0}{eV}$ gặp một bậc thế. (a) Tìm $1/\kappa$ với bậc thế $\qty{3.0}{eV}$ và với bậc thế $\qty{6.0}{eV}$. (b) Với mỗi bậc thế, tìm độ sâu tại đó $|\psi|^2$ giảm còn một phần trăm giá trị của nó tại mặt bậc. (c) Một proton với $E = \qty{2.0}{eV}$ gặp bậc thế $\qty{3.0}{eV}$. Tìm $1/\kappa$ của nó, và so sánh với kích thước của một nguyên tử.
:::

::: exercise exr:sch-oscillator-check (Một hàm Gauss trên lò xo) {level=2 kind=derivation}
Một hạt khối lượng $m$ gắn với lò xo có $U = \frac{1}{2}m\omega^2x^2$. (a) Thay $\psi = e^{-x^2/(2b^2)}$ vào @eq:sch-tise. Chứng tỏ rằng nó là nghiệm với một giá trị của $b$ và tìm giá trị đó. (b) Tìm năng lượng của trạng thái này. (c) So sánh kết quả với năng lượng điểm không của lò xo trong Chương 12 (@eq:wpk-zero-point).
:::

## Hạt trong hộp thế

::: exercise exr:sch-box-levels (Một hộp hẹp) {level=1 kind=computation}
Một electron bị giữ trong một hộp bề rộng $\qty{0.50}{nm}$. (a) Tìm $E_1$, $E_2$ và $E_3$ tính bằng êlectronvôn. (b) Tìm bước sóng của photon phát ra khi electron chuyển từ $n = 3$ xuống $n = 1$. Photon ấy thuộc vùng nào của phổ?
:::

::: exercise exr:sch-box-widths (Độ rộng của các trạng thái trong hộp) {level=2 kind=derivation}
(a) Chứng tỏ rằng trạng thái $\psi_n$ của một hộp có $\langle x\rangle = L/2$ và $(\Delta x)^2 = L^2\left(\frac{1}{12} - \frac{1}{2n^2\pi^2}\right)$. Dùng $\int_0^\pi u^2\sin^2(nu)\,\mathrm{d}u = \pi^3/6 - \pi/(4n^2)$. (b) Với $\Delta p_x = n\pi\hbar/L$, tìm $\Delta x\,\Delta p_x$ với $n = 1$ và $n = 2$, rồi so sánh với @eq:wpk-heisenberg. (c) Khi $n$ lớn, $\Delta x$ trở thành bao nhiêu? So sánh với viên bi cổ điển có khả năng ở mọi chỗ trong hộp như nhau.
:::

::: exercise exr:sch-box-quarter (Phần tư bên trái) {level=2 kind=computation}
(a) Chứng tỏ rằng xác suất tìm thấy một hạt ở trạng thái $\psi_n$ trong phần tư bên trái của hộp, $0 < x < L/4$, bằng $\frac{1}{4} - \sin(n\pi/2)/(2n\pi)$. (b) Tính giá trị đó với $n = 1$, 2 và 3. (c) Giới hạn của nó khi $n$ lớn là bao nhiêu, và nó minh hoạ nguyên lí nào của Chương 8?
:::

::: exercise exr:sch-box-sloshing (Một electron dồn qua dồn lại) {level=3 kind=computation}
Một electron trong hộp bề rộng $\qty{1.0}{nm}$ ở trạng thái @eq:sch-two-states. (a) Tìm chu kì chuyển động của nó. (b) Tìm giá trị nhỏ nhất và lớn nhất của $\langle x\rangle$. (c) Tìm xác suất tìm thấy electron ở nửa bên trái như một hàm của thời gian, cùng giá trị nhỏ nhất và lớn nhất của nó. (d) Tìm tần số dao động của điện tích, và bước sóng của ánh sáng có tần số ấy.
:::

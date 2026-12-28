---
title: Bài tập
source: content/Q1-modern-physics/13-schrodinger-equation/exercises.md
source_hash: "03b40ee3"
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

## Giếng thế hữu hạn và hiệu ứng đường hầm

::: exercise exr:sch-well-count (Có bao nhiêu mức) {level=1 kind=computation}
Dùng quy tắc đếm mức của @sec:sch-finite-well cho một electron. Có bao nhiêu mức trong (a) một giếng rộng $\qty{0.50}{nm}$ và sâu $\qty{5.0}{eV}$, (b) một giếng rộng $\qty{2.0}{nm}$ và sâu $\qty{5.0}{eV}$, (c) một giếng rộng $\qty{1.0}{nm}$ và sâu $\qty{20}{eV}$?
:::

::: exercise exr:sch-shoot-run (Chạy chương trình bắn) {level=2 kind=computation}
Gõ hàm `shoot(E)` của @sec:sch-finite-well vào Python. (a) Tìm mức thứ hai của giếng bằng cách chia đôi khoảng từ $\qty{0.8}{eV}$ đến $\qty{1.3}{eV}$ bốn mươi lần, rồi so với $\qty{1.077}{eV}$. (b) Giảm bước $h$ đi một nửa và tăng gấp đôi số bước. Kết quả thay đổi thế nào? (c) Thu hẹp giếng còn $\qty{0.50}{nm}$ và tìm mức thấp nhất của nó. So sánh với mức thấp nhất của hộp cùng bề rộng.
:::

::: exercise exr:sch-barrier-energy (Thêm một chút năng lượng) {level=2 kind=computation}
Electron của @ex:sch-tunnel-electron có $\qty{1.5}{eV}$ thay vì $\qty{1.0}{eV}$, trước cùng hàng rào cao $\qty{2.0}{eV}$ và dày $\qty{1.0}{nm}$. (a) Tìm $\kappa$ và $\kappa a$, và kiểm tra rằng dùng được @eq:sch-tunnel. (b) Tìm $T$. (c) Nửa electronvôn thêm vào đã làm $T$ tăng bao nhiêu lần?
:::

::: exercise exr:sch-stm-gap (Giữ khe không đổi) {level=1 kind=computation}
Dòng điện của một kính hiển vi xuyên hầm có mũi vonfram, $\phi = \qty{4.5}{eV}$, được giữ không đổi với sai lệch 2 phần trăm. Khi đó khe được giữ trong phạm vi bao nhiêu? So sánh với kích thước một nguyên tử, khoảng $\qty{0.25}{nm}$.
:::

::: exercise exr:sch-gamow-u238 (Chu kì bán rã của urani) {level=3 kind=computation}
$^{238}\mathrm{U}$ phân rã thành $^{234}\mathrm{Th}$, $Z_\mathrm{d} = 90$, với $Q = \qty{4.270}{MeV}$. Dùng mô hình Gamow của @sec:sch-finite-well với cùng quy tắc cho $R$ và lấy năng lượng của hạt alpha bằng $Q$. Tìm $R$, $b$, $2G$ và chu kì bán rã, rồi so với kết quả đo $4{,}468 \times 10^9$ năm [@kondev2021].
:::

## Hộp thế trong tự nhiên: chất màu và chấm lượng tử

::: exercise exr:sch-dye-ten (Một chất màu dài hơn) {level=1 kind=computation}
Một chất màu xianin của Kuhn có $N = 10$ electron π và một hộp gồm 10 liên kết dài $\qty{0.139}{nm}$. (a) Tìm $E_1$ và bước nhảy từ mức đầy trên cùng lên mức trống thấp nhất. (b) Tìm bước sóng của dải hấp thụ. Nó hấp thụ màu nào?
:::

::: exercise exr:sch-dye-fit (Đường thẳng của các xianin) {level=2 kind=data}
Dùng bốn dải của bộ dữ liệu `cyanine-dyes`, $\qty{313}{nm}$, $\qty{416}{nm}$, $\qty{519}{nm}$ và $\qty{625}{nm}$ ứng với $k$ từ 0 đến 3. (a) Tìm chiều dài hộp mà mỗi dải đòi hỏi, với $N = 2k + 6$. (b) Khớp một đường thẳng $L = L_0 + sk$ bằng bình phương tối thiểu, và cho biết $L_0$, $s$ và các phần dư. (c) Dự đoán dải của chất màu kế tiếp, $k = 4$.
:::

::: exercise exr:sch-dot-colour (Chấm cho hai màu) {level=1 kind=computation}
Dùng đường khớp @eq:sch-yu của Yu và cộng sự. (a) Tìm đường kính của các chấm cađimi selenua có đỉnh thứ nhất ở $\qty{520}{nm}$ và ở $\qty{600}{nm}$. (b) Mỗi đỉnh nằm trên độ rộng vùng cấm $\qty{1.74}{eV}$ bao nhiêu?
:::

::: exercise exr:sch-polyene-gap (Một hộp có khe) {level=3 kind=data}
Trong một polyen có $N$ electron π, lấy hộp của Kuhn $L = (N + 1)l$ với $l = \qty{0.1405}{nm}$. Sự xen kẽ của các liên kết cộng thêm một khe cố định $E_\mathrm{g}$ vào bước nhảy của @eq:sch-dye. (a) Chứng tỏ rằng bước nhảy của riêng hộp giảm theo $1/(N + 1)$. (b) Tìm $E_\mathrm{g}$ từ β-caroten, $N = 22$, có dải ở $\qty{451}{nm}$. (c) Dự đoán dải của butađien, $N = 4$, và của đehiđrolycopen, $N = 30$, rồi so với bảng của Kuhn, lần lượt là $\qty{217}{nm}$ và $\qty{504}{nm}$ [@kuhn1949].
:::

## Thêm hai kết quả, và bước sang Q2

::: exercise exr:sch-oscillator-first (Trạng thái kích thích thứ nhất của lò xo) {level=2 kind=derivation}
(a) Chứng tỏ rằng $\psi_1 = x\,e^{-x^2/(2b^2)}$ với $b^2 = \hbar/(m\omega)$ là nghiệm của @eq:sch-tise với $U = \frac{1}{2}m\omega^2x^2$, và tìm năng lượng của nó. (b) $\psi_1$ có bao nhiêu nút? (c) Kiểm tra rằng kết quả khớp với @eq:sch-oscillator.
:::

::: exercise exr:sch-radial (Sóng chỉ phụ thuộc khoảng cách) {level=2 kind=derivation}
Cho $\psi$ chỉ phụ thuộc vào $r = \sqrt{x^2 + y^2 + z^2}$. (a) Dùng $\partial r/\partial x = x/r$ để chứng tỏ rằng $\partial^2\psi/\partial x^2 = (x^2/r^2)\,\psi'' + (1/r - x^2/r^3)\,\psi'$, trong đó các dấu phẩy trên chỉ đạo hàm theo $r$. (b) Cộng ba số hạng theo $x$, $y$ và $z$, và chứng tỏ rằng tổng bằng $\psi'' + (2/r)\psi'$. (c) Chứng tỏ rằng biểu thức này bằng $(1/r)\,\mathrm{d}^2(r\psi)/\mathrm{d}r^2$.
:::

::: exercise exr:sch-h-shells (Electron của hiđrô ở đâu) {level=1 kind=computation}
Dùng @eq:sch-h-radial và $\int_X^\infty u^2e^{-u}\,\mathrm{d}u = (X^2 + 2X + 2)\,e^{-X}$. (a) Chứng tỏ rằng tổng các xác suất bằng 1. (b) Tìm xác suất tìm thấy electron ở xa proton hơn $a_0$, và xa hơn $2a_0$.
:::

::: exercise exr:sch-he-ion (Ion heli) {level=1 kind=computation}
Ion He⁺ có một electron quanh một hạt nhân mang điện tích $2e$. (a) Tìm chiều dài $a$ và năng lượng của trạng thái thấp nhất theo @sec:sch-oscillator-hydrogen. (b) Khối lượng rút gọn của electron là $m_\mathrm{e}/(1 + m_\mathrm{e}/m_\mathrm{He})$, với $m_\mathrm{He}/m_\mathrm{e} = 7294{,}3$ cho hạt nhân. Tìm năng lượng giải phóng electron, rồi so với kết quả đo $\qty{54.418}{eV}$ [@kramida2026].
:::

## Thí nghiệm: màu của cà rốt

::: exercise exr:sch-lab-extract (Bao nhiêu chất màu đã tan ra) {level=2 kind=data}
Trong bản ghi mẫu mô phỏng của @lab:sch-carrot-colour, $A_1 = 0{,}529$ ở đỉnh, qua $\qty{6.5}{cm}$ dầu. (a) Dùng độ hấp thụ 2 592 của $\qty{1}{g}$ trong $\qty{100}{mL}$ qua bề dày $\qty{1}{cm}$ để tìm khối lượng β-caroten trong $\qty{100}{mL}$ dầu ở trong cốc. (b) Cốc chứa $\qty{255}{mL}$, và chất màu trong đó đến từ một thìa cà phê $\qty{5}{mL}$. Tìm khối lượng trong $\qty{100}{mL}$ dầu màu cam. (c) Bao nhiêu phần của $\qty{4.1}{mg}$ trong cà rốt đã tan vào dầu?
:::

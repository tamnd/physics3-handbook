---
title: Lời giải
source: content/Q1-modern-physics/13-schrodinger-equation/solutions.md
source_hash: "1b9685b6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sch-equation
1. Với một hạt tự do, toàn bộ năng lượng là động năng, và $E = \hbar\omega$, nên động năng bằng $\qty{2.0}{eV}$.
2. Có, vì phương trình tuyến tính và cho phép mọi hệ số phức. Bình phương $\Psi_1^2$ nói chung không phải là nghiệm.
3. Với $\Psi$ thực, vế trái của @eq:sch-free là số ảo còn vế phải là số thực. Khi đó cả hai phải bằng không, nên $\partial\Psi/\partial t = 0$ và $\Psi$ không thay đổi.
:::

::: answer chk:sch-born
1. Không xác suất nào thay đổi. Mọi xác suất đều phụ thuộc vào $|\Psi|^2$, và $|e^{i\pi/3}| = 1$.
2. Tích phân trở thành 4, nên hàm mới không còn được chuẩn hoá.
3. Mật độ đối xứng qua $L/2$, nên phần tư bên phải có cùng xác suất với phần tư bên trái, bằng $0{,}104$.
:::

::: answer chk:sch-stationary
1. Giá trị ấy quay với $\omega = E/\hbar$, nên quay hết một vòng trong $h/E = \qty{4.136e-15}{eV.s}/\qty{2.0}{eV} = \qty{2.07}{fs}$.
2. Động lượng là $\sqrt{2m_\mathrm{e}(E - U)} = \qty{1.081e-24}{kg.m/s}$, nên $\lambda = h/p = \qty{0.613}{nm}$.
3. Không. Tại một bậc thế hữu hạn, cả $\psi$ và độ dốc của nó đều liên tục, nên đồ thị không có góc gãy.
:::

::: answer chk:sch-box
1. $E_1$ tỉ lệ với $1/L^2$, nên nó giảm còn $1/9$ giá trị cũ.
2. Bốn nút, vì $\psi_n$ có $n - 1$ nút bên trong hộp.
3. $E_3 - E_2 = (9 - 4)E_1 = 5E_1$.
:::

::: answer chk:sch-finite-well
1. Nằm dưới. Sóng lấn vào tường, nên dài hơn một chút và uốn ít hơn. Trong giếng của @fig:sch-finite-well, mức ấy là $\qty{0.272}{eV}$, còn trong hộp là $\qty{0.376}{eV}$.
2. Nó được bình phương, vì số mũ tăng gấp đôi.
3. Nhờ hiệu ứng đường hầm qua bức tường. Cơ hội ở mỗi lần đập rất nhỏ, cỡ $e^{-33}$ với $^{212}\mathrm{Po}$, nhưng hạt alpha đập vào tường khoảng $10^{21}$ lần mỗi giây.
:::

::: answer chk:sch-nature
1. Sáu electron lấp các mức 1, 2 và 3, mỗi mức hai electron. Bước nhảy yếu nhất nâng một electron từ mức 3 lên mức 4.
2. Trong một xianin, các liên kết đôi có thể nằm ở hai chỗ với quyền ngang nhau, nên mọi liên kết của chuỗi đều giống nhau và đáy hộp phẳng. Trong β-caroten, các liên kết vẫn lần lượt ngắn và dài. Các gợn của thế năng mở ra một khe mà hộp không có.
3. Về phía đỏ. Chấm lớn hơn có các mức thấp hơn, nên nó hấp thụ và phát sáng ở bước sóng dài hơn.
:::

::: answer chk:sch-oscillator-hydrogen
1. Chênh nhau $\hbar\omega$, như nhau với mọi cặp. Sóng trong parabol phải uốn cong, và uốn cong thì tốn động năng, nên mức thấp nhất là $\frac{1}{2}\hbar\omega$.
2. Các số hạng chứa $1/r$ phải triệt tiêu, vì năng lượng là một hằng số. Điều đó cố định $a = a_0$. Các số hạng hằng còn lại cho $E$.
3. Nhiều nhất ở $r = a_0$, nơi $P(r)$ đạt đỉnh. Mật độ $|\psi|^2$ lớn nhất tại proton, nhưng các lớp vỏ ở đó rất nhỏ.
:::

## Bài tập

::: answer exr:sch-plane-check
(a) $\qty{0.628}{nm}$. (b) $\omega = \qty{5.79e15}{s^{-1}}$, $E = \qty{3.81}{eV}$. (c) $\qty{5.79e5}{m/s}$ và $\qty{1.16e6}{m/s}$. (d) $\qty{1.09}{fs}$.
:::

::: solution exr:sch-plane-check
(a) $\lambda = 2\pi/k = \qty{6.28e-10}{m} = \qty{0.628}{nm}$. (b) Theo @eq:sch-free, $\omega = \hbar k^2/(2m_\mathrm{e}) = \qty{1.0546e-34}{J.s} \times (\qty{1.00e10}{m^{-1}})^2/(2 \times \qty{9.109e-31}{kg}) = \qty{5.79e15}{s^{-1}}$. Năng lượng là $\hbar\omega = \qty{6.10e-19}{J} = \qty{3.81}{eV}$. (c) $\omega/k = \qty{5.79e5}{m/s}$, còn $p/m_\mathrm{e} = \hbar k/m_\mathrm{e} = \qty{1.16e6}{m/s}$, gấp đôi vận tốc pha, như trong @eq:wpk-free. (d) $2\pi/\omega = \qty{1.09e-15}{s} = \qty{1.09}{fs}$.
:::

::: answer exr:sch-linear
(a) Mỗi số hạng là nghiệm của phương trình, và phương trình tuyến tính. (b) $\Psi = 2A\cos(kx)\,e^{-i\omega t}$ và $|\Psi|^2 = 4|A|^2\cos^2kx$, bằng không tại $x = \pi/(2k) + j\pi/k$ với $j$ nguyên. (c) Tần số của nó là $2\omega$, bằng một nửa giá trị $4\omega$ mà số sóng $2k$ của nó đòi hỏi.
:::

::: solution exr:sch-linear
(a) Số hạng thứ nhất là sóng phẳng @eq:sch-plane. Số hạng thứ hai là sóng phẳng với $-k$ thay cho $k$, và $(-k)^2 = k^2$, nên nó là nghiệm của @eq:sch-free với cùng điều kiện. Nhờ tính tuyến tính, tổng của chúng cũng là nghiệm. (b) Đặt thừa số chung $e^{-i\omega t}$ ra ngoài: $\Psi = A(e^{ikx} + e^{-ikx})\,e^{-i\omega t} = 2A\cos(kx)\,e^{-i\omega t}$. Mật độ của nó là $4|A|^2\cos^2kx$, không thay đổi theo thời gian. Mật độ bằng không nơi $\cos kx = 0$, tức là tại $kx = \pi/2, 3\pi/2, \ldots$. (c) $\Psi^2 = A^2e^{i(2kx - 2\omega t)}$ là một sóng phẳng có số sóng $2k$ và tần số góc $2\omega$. Muốn là nghiệm của @eq:sch-free, nó cần $\hbar(2k)^2/(2m) = 4\omega$. Tần số của nó nhỏ hơn hai lần, nên nó không phải là nghiệm.
:::

::: answer exr:sch-klein-gordon
(a) $-\hbar^2\,\partial^2\Psi/\partial t^2 = -\hbar^2c^2\,\partial^2\Psi/\partial x^2 + m^2c^4\,\Psi$. (b) $\hbar^2\omega^2 = \hbar^2c^2k^2 + m^2c^4$, nên $\omega = \pm\sqrt{c^2k^2 + (mc^2/\hbar)^2}$. (c) $i\hbar\,\partial\phi/\partial t = -(\hbar^2/2m)\,\partial^2\phi/\partial x^2$. (d) Hai điều kiện, sóng và tốc độ biến đổi của nó, so với một.
:::

::: hint exr:sch-klein-gordon
Hai lần đạo hàm theo thời gian của toán tử biến $E^2$ thành $-\hbar^2\,\partial^2/\partial t^2$. Với câu (c), cho đạo hàm theo thời gian tác dụng hai lần lên tích. Sau đó so sánh độ lớn của ba số hạng: $\partial^2\phi/\partial t^2$ nhỏ hơn nhiều so với $(mc^2/\hbar)\,\partial\phi/\partial t$.
:::

::: solution exr:sch-klein-gordon
(a) Mỗi $E$ trở thành $i\hbar\,\partial/\partial t$, và hai lần như vậy cho $(i\hbar)^2\,\partial^2/\partial t^2 = -\hbar^2\,\partial^2/\partial t^2$. Tương tự, $p^2$ trở thành $-\hbar^2\,\partial^2/\partial x^2$. Vậy $-\hbar^2\,\partial^2\Psi/\partial t^2 = -\hbar^2c^2\,\partial^2\Psi/\partial x^2 + m^2c^4\,\Psi$. (b) Sóng phẳng cho $\hbar^2\omega^2\Psi = \hbar^2c^2k^2\Psi + m^2c^4\Psi$. Căn bậc hai có hai dấu, nên phương trình cho phép những sóng có tần số âm, ứng với năng lượng âm. (c) Đặt $M = mc^2/\hbar$. Khi đó $\partial\Psi/\partial t = e^{-iMt}(\partial\phi/\partial t - iM\phi)$ và $\partial^2\Psi/\partial t^2 = e^{-iMt}(\partial^2\phi/\partial t^2 - 2iM\,\partial\phi/\partial t - M^2\phi)$. Trong phương trình, các số hạng $\hbar^2M^2\phi$ và $m^2c^4\phi$ triệt tiêu nhau, và thừa số $e^{-iMt}$ biến mất. Phần còn lại là $2i\hbar^2M\,\partial\phi/\partial t - \hbar^2\,\partial^2\phi/\partial t^2 = -\hbar^2c^2\,\partial^2\phi/\partial x^2$. Nếu $\phi$ thay đổi chậm so với $e^{-iMt}$, số hạng thứ hai ở vế trái nhỏ so với số hạng thứ nhất. Bỏ nó đi và chia cho $2mc^2$, ta được @eq:sch-free cho $\phi$. Năng lượng nghỉ chỉ thêm một sự quay nhanh, mà không xác suất nào thể hiện. (d) Với hai lần đạo hàm theo thời gian, phương trình cần $\Psi$ và $\partial\Psi/\partial t$ lúc ban đầu, giống như một sợi dây. @eq:sch-free chỉ cần $\Psi$. Schrödinger đã thử phương trình tương đối tính này trước, cho hiđrô. Cấu trúc tinh tế mà nó cho không khớp với các vạch đo được, vì phương trình bỏ qua spin, và ông gác nó lại.
:::

::: answer exr:sch-normalize-exp
(a) $N = 1/\sqrt{b}$. (b) $1 - e^{-2} = 0{,}865$. (c) $\langle x\rangle = 0$.
:::

::: solution exr:sch-normalize-exp
(a) Mật độ $N^2e^{-2|x|/b}$ đối xứng, nên $\int|\Psi|^2\,\mathrm{d}x = 2N^2\int_0^\infty e^{-2x/b}\,\mathrm{d}x = 2N^2 \times b/2 = N^2b$. Cho giá trị này bằng 1 ta được $N = 1/\sqrt{b}$. (b) $P = (2/b)\int_0^be^{-2x/b}\,\mathrm{d}x = 1 - e^{-2} = 0{,}865$. (c) Mật độ tại $x$ và $-x$ bằng nhau, nên phần đóng góp của hai phía vào @eq:sch-mean triệt tiêu nhau, và $\langle x\rangle = 0$.
:::

::: answer exr:sch-ramp
(a) $N = \sqrt{3/L^3}$. (b) $\langle x\rangle = 3L/4$, và $7/8$. (c) $\Psi(L) = NL$ khác không, trong khi $\Psi$ phải bằng không tại mặt của một bức tường vô hạn.
:::

::: solution exr:sch-ramp
(a) $N^2\int_0^Lx^2\,\mathrm{d}x = N^2L^3/3 = 1$, nên $N = \sqrt{3/L^3}$. (b) $\langle x\rangle = (3/L^3)\int_0^Lx^3\,\mathrm{d}x = 3L/4$. Xác suất của nửa bên trái là $(3/L^3)(L/2)^3/3 = 1/8$, nên xác suất của nửa bên phải là $7/8$. (c) Bên trong một bức tường vô hạn $\Psi = 0$, và $\Psi$ không bị đứt, nên nó cũng phải bằng không tại $x = L$ (@sec:sch-stationary). Hàm $\Psi$ này nhảy từ $NL$ xuống không tại đó.
:::

::: answer exr:sch-node-gauss
(a) $N^2 = 2/(\sqrt{\pi}\,b^3)$. (b) $\langle x\rangle = 0$, nơi mật độ bằng không. (c) $x = \pm b$. (d) $\mathrm{erf}(1) - 2/(e\sqrt{\pi}) = 0{,}428$.
:::

::: hint exr:sch-node-gauss
Đổi biến $x = bs$. Tích phân từng phần với $s^2e^{-s^2} = s \cdot (se^{-s^2})$, ta được $\int s^2e^{-s^2}\,\mathrm{d}s = -\frac{1}{2}se^{-s^2} + \frac{1}{2}\int e^{-s^2}\,\mathrm{d}s$. Trên cả đường thẳng, $\int e^{-s^2}\,\mathrm{d}s = \sqrt{\pi}$.
:::

::: solution exr:sch-node-gauss
(a) Với $x = bs$, $\int|\Psi|^2\,\mathrm{d}x = N^2b^3\int s^2e^{-s^2}\,\mathrm{d}s$. Theo gợi ý, tích phân trên cả đường thẳng bằng $\sqrt{\pi}/2$, vì số hạng $-\frac{1}{2}se^{-s^2}$ triệt tiêu ở cả hai đầu. Vậy $N^2b^3\sqrt{\pi}/2 = 1$, và $N^2 = 2/(\sqrt{\pi}\,b^3)$. (b) Mật độ $N^2x^2e^{-x^2/b^2}$ tại $x$ và $-x$ bằng nhau, nên $\langle x\rangle = 0$. Ở đó mật độ bằng không: giá trị trung bình là một chỗ không bao giờ tìm thấy hạt. (c) Đạo hàm của $x^2e^{-x^2/b^2}$ là $2x(1 - x^2/b^2)\,e^{-x^2/b^2}$, bằng không tại $x = 0$ và tại $x = \pm b$. Mật độ bằng không tại 0 và lớn nhất tại $\pm b$. (d) Theo gợi ý, $\int_{-1}^1s^2e^{-s^2}\,\mathrm{d}s = -e^{-1} + \frac{1}{2}\sqrt{\pi}\,\mathrm{erf}(1)$. Nhân với $N^2b^3 = 2/\sqrt{\pi}$, ta được $P = \mathrm{erf}(1) - 2/(e\sqrt{\pi}) = 0{,}8427 - 0{,}4151 = 0{,}428$.
:::

::: answer exr:sch-phase-period
(a) $\qty{0.304}{fs}$. (b) $\qty{8.09e-21}{s}$. (c) $\qty{0.405}{fs}$. Chỉ thời gian (c) đo được, qua tần số của ánh sáng phát ra khi electron chuyển giữa hai trạng thái.
:::

::: solution exr:sch-phase-period
(a) $h/|E| = \qty{4.136e-15}{eV.s}/\qty{13.6}{eV} = \qty{3.04e-16}{s} = \qty{0.304}{fs}$. (b) Bây giờ $E = \qty{511}{keV} - \qty{13.6}{eV}$, và $h/E = \qty{8.09e-21}{s}$. Sự quay nhanh hơn $4 \times 10^4$ lần, mà không phép đo nào thay đổi, nên cả hai thời gian đều không phải là một tính chất của nguyên tử. (c) Theo @eq:sch-two-density, mật độ dao động với chu kì $h/(E_2 - E_1) = \qty{4.136e-15}{eV.s}/\qty{10.2}{eV} = \qty{0.405}{fs}$. Hiệu năng lượng không phụ thuộc vào cách chọn mốc năng lượng. Tần số $1/T$ là tần số của vạch $\qty{122}{nm}$ mà hiđrô phát ra khi chuyển từ trạng thái thứ hai xuống trạng thái thứ nhất.
:::

::: answer exr:sch-step-tail
(a) $\qty{0.195}{nm}$ và $\qty{0.098}{nm}$. (b) $\qty{0.45}{nm}$ và $\qty{0.22}{nm}$. (c) $\qty{4.6}{pm}$, khoảng một phần mười bán kính của một nguyên tử nhỏ.
:::

::: solution exr:sch-step-tail
(a) Với $U_0 - E = \qty{1.0}{eV} = \qty{1.602e-19}{J}$, @eq:sch-kappa cho $\kappa = \sqrt{2 \times \qty{9.109e-31}{kg} \times \qty{1.602e-19}{J}}/\qty{1.0546e-34}{J.s} = \qty{5.12e9}{m^{-1}}$, nên $1/\kappa = \qty{0.195}{nm}$. Với $U_0 - E = \qty{4.0}{eV}$, $\kappa$ lớn gấp đôi, và $1/\kappa = \qty{0.098}{nm}$, như trong @ex:sch-step-tail. (b) $|\psi|^2$ giảm còn một phần trăm tại $\ln 100/(2\kappa)$: $\qty{0.45}{nm}$ và $\qty{0.22}{nm}$. Bậc thế cao hơn năng lượng gấp bốn lần cho cái đuôi ngắn bằng một nửa. (c) Khối lượng vào $\kappa$ dưới dạng $\sqrt{m}$, nên $\kappa$ tăng $\sqrt{1836} = 42{,}8$ lần, và $1/\kappa = \qty{4.6}{pm}$. Một nguyên tử có bề ngang khoảng $\qty{0.1}{nm}$, nên cái đuôi của proton ngắn hơn bán kính của một nguyên tử nhỏ khoảng mười lần. Các hạt nặng hầu như không đi vào những miền có $E < U$.
:::

::: answer exr:sch-oscillator-check
(a) $b^2 = \hbar/(m\omega)$. (b) $E = \frac{1}{2}\hbar\omega$. (c) Đó là năng lượng điểm không của Chương 12, giờ là một mức năng lượng chính xác.
:::

::: solution exr:sch-oscillator-check
(a) Các đạo hàm là $\psi' = -(x/b^2)\psi$ và $\psi'' = (x^2/b^4 - 1/b^2)\psi$. Thay vào @eq:sch-tise và chia cho $\psi$, phương trình có dạng $-(\hbar^2/2m)(x^2/b^4 - 1/b^2) + \frac{1}{2}m\omega^2x^2 = E$. Nó phải đúng với mọi $x$, nên các số hạng chứa $x^2$ phải triệt tiêu nhau: $\hbar^2/(2mb^4) = \frac{1}{2}m\omega^2$, từ đó $b^2 = \hbar/(m\omega)$. (b) Các số hạng không đổi cho $E = \hbar^2/(2mb^2) = \frac{1}{2}\hbar\omega$. (c) Chương 12 tìm được $\frac{1}{2}\hbar\omega$ là năng lượng nhỏ nhất mà hệ thức bất định cho phép, và chỉ ra rằng một hàm Gauss đạt tới nó (@eq:wpk-zero-point). Phương trình Schrödinger xác nhận rằng hàm Gauss này là một trạng thái dừng, với năng lượng $\frac{1}{2}\hbar\omega$.
:::

::: answer exr:sch-box-levels
(a) $\qty{1.50}{eV}$, $\qty{6.02}{eV}$ và $\qty{13.5}{eV}$. (b) $\qty{103}{nm}$, trong vùng tử ngoại xa.
:::

::: solution exr:sch-box-levels
(a) Hộp rộng bằng một nửa hộp trong @ex:sch-box-electron, nên $E_1$ lớn gấp bốn: $4 \times \qty{0.37603}{eV} = \qty{1.504}{eV}$. Khi đó $E_2 = 4E_1 = \qty{6.016}{eV}$ và $E_3 = 9E_1 = \qty{13.54}{eV}$. (b) Photon mang năng lượng $E_3 - E_1 = 8E_1 = \qty{12.03}{eV}$, và $\lambda = hc/(E_3 - E_1) = \qty{1239.8}{eV.nm}/\qty{12.03}{eV} = \qty{103}{nm}$. Không khí hấp thụ ánh sáng như vậy.
:::

::: answer exr:sch-box-widths
(a) Xem lời giải. (b) $0{,}568\,\hbar$ và $1{,}67\,\hbar$, cả hai đều lớn hơn $\hbar/2$. (c) $L/\sqrt{12} = 0{,}289\,L$, đúng giá trị của viên bi cổ điển.
:::

::: solution exr:sch-box-widths
(a) Mật độ $(2/L)\sin^2(n\pi x/L)$ đối xứng qua $L/2$, nên $\langle x\rangle = L/2$. Với $u = \pi x/L$, trung bình của $x^2$ là $(2L^2/\pi^3)\int_0^\pi u^2\sin^2(nu)\,\mathrm{d}u = L^2\left(\frac{1}{3} - \frac{1}{2n^2\pi^2}\right)$. Trừ đi $(L/2)^2$ ta được $(\Delta x)^2 = L^2\left(\frac{1}{12} - \frac{1}{2n^2\pi^2}\right)$. (b) Với $n = 1$, $\Delta x = 0{,}1808\,L$ và $\Delta x\,\Delta p_x = \pi \times 0{,}1808\,\hbar = 0{,}568\,\hbar$. Với $n = 2$, $\Delta x = 0{,}2658\,L$ và tích bằng $2\pi \times 0{,}2658\,\hbar = 1{,}67\,\hbar$. Cả hai đều lớn hơn cận $\hbar/2$. (c) Số hạng thứ hai biến mất, và $\Delta x \to L/\sqrt{12} = 0{,}289\,L$. Một viên bi có khả năng ở mọi chỗ trong hộp như nhau có mật độ phẳng $1/L$, với độ lệch chuẩn $L/\sqrt{12}$.
:::

::: answer exr:sch-box-quarter
(a) Xem lời giải. (b) $0{,}091$; $0{,}250$ và $0{,}303$. (c) $1/4$, giá trị cổ điển: nguyên lí tương ứng.
:::

::: solution exr:sch-box-quarter
(a) Với $\sin^2\theta = (1 - \cos 2\theta)/2$, $P = (2/L)\int_0^{L/4}\sin^2(n\pi x/L)\,\mathrm{d}x = \frac{1}{4} - \frac{1}{2n\pi}\sin\frac{n\pi}{2}$. (b) Với $n = 1$, $P = 1/4 - 1/(2\pi) = 0{,}091$. Với $n = 2$, $\sin\pi = 0$ và $P = 0{,}250$. Với $n = 3$, $\sin(3\pi/2) = -1$ và $P = 1/4 + 1/(6\pi) = 0{,}303$. (c) Số hạng thứ hai giảm như $1/n$, nên $P \to 1/4$, giá trị của viên bi cổ điển. Ở các số lượng tử lớn, hộp cho kết quả cổ điển, đúng như nguyên lí tương ứng của Chương 8 đòi hỏi.
:::

::: answer exr:sch-box-sloshing
(a) $\qty{3.67}{fs}$. (b) $0{,}320\,L$ và $0{,}680\,L$. (c) $P = \frac{1}{2} + \frac{4}{3\pi}\cos(2\pi t/T)$, giữa $0{,}076$ và $0{,}924$. (d) $\qty{2.73e14}{Hz}$, $\qty{1099}{nm}$.
:::

::: hint exr:sch-box-sloshing
Lấy tích phân @eq:sch-two-density trên nửa bên trái. Do $\psi_1^2$ và $\psi_2^2$ đối xứng qua $L/2$, mỗi hàm cho $\frac{1}{2}$ trên nửa ấy. Với số hạng cuối, dùng $\sin 2u = 2\sin u\cos u$.
:::

::: solution exr:sch-box-sloshing
(a) $E_2 - E_1 = 3E_1 = \qty{1.128}{eV}$, nên $T = h/(E_2 - E_1) = \qty{3.67e-15}{s}$. (b) Theo @eq:sch-two-mean, $\langle x\rangle$ dao động giữa $L/2 - 16L/(9\pi^2) = 0{,}320\,L$ và $L/2 + 16L/(9\pi^2) = 0{,}680\,L$. (c) Hai số hạng đầu của @eq:sch-two-density cho $\frac{1}{2} \times \frac{1}{2} + \frac{1}{2} \times \frac{1}{2} = \frac{1}{2}$ trên nửa bên trái. Với số hạng cuối, đặt $u = \pi x/L$, $\int_0^{L/2}\psi_1\psi_2\,\mathrm{d}x = (2/\pi)\int_0^{\pi/2}2\sin^2u\cos u\,\mathrm{d}u = 4/(3\pi) = 0{,}424$. Vậy $P = \frac{1}{2} + 0{,}424\cos(2\pi t/T)$, giữa $0{,}076$ và $0{,}924$. (d) Tần số là $1/T = \qty{2.73e14}{Hz}$, và ánh sáng có tần số ấy có $\lambda = cT = \qty{1099}{nm}$, đúng bước sóng trong @ex:sch-box-electron.
:::

::: answer exr:sch-well-count
(a) 2. (b) 8. (c) 8.
:::

::: solution exr:sch-well-count
Số $L\sqrt{8m_\mathrm{e}U_0}/h$ bằng $3{,}65$ với giếng $\qty{1.0}{nm}$ và $\qty{5.0}{eV}$, và nó tăng theo $L\sqrt{U_0}$. (a) Bề rộng giảm một nửa cho $1{,}82$, nên giếng có 2 mức. (b) Bề rộng gấp đôi cho $7{,}29$, nên có 8 mức. (c) Độ sâu gấp bốn làm $\sqrt{U_0}$ gấp đôi và lại cho $7{,}29$, nên có 8 mức. Một giếng rộng gấp đôi và một giếng sâu gấp bốn có cùng số mức.
:::

::: answer exr:sch-shoot-run
(a) $\qty{1.079}{eV}$, cao hơn mức thật $\qty{0.002}{eV}$. (b) $\qty{1.078}{eV}$: sai số giảm một nửa. (c) $\qty{0.816}{eV}$, còn trong hộp là $\qty{1.504}{eV}$.
:::

::: solution exr:sch-shoot-run
(a) Ở $\qty{0.8}{eV}$ và $\qty{1.3}{eV}$, đầu sóng vọt về hai phía ngược nhau, nên giữa chúng có một mức. Chia đôi bốn mươi lần cho $\qty{1.0791}{eV}$. Mức chính xác là $\qty{1.0774}{eV}$, nên chương trình cao hơn $\qty{0.0017}{eV}$. Đạo hàm bậc hai trên lưới chỉ gần đúng với đạo hàm thật. (b) Với $h = \qty{0.0005}{nm}$ và 6 000 bước, chương trình cho $\qty{1.0782}{eV}$, và sai số giảm một nửa. (c) Với `U = 0.0 if 0 < x < 0.5 else 5.0`, chương trình cho $\qty{0.816}{eV}$; mức chính xác là $\qty{0.814}{eV}$. Hộp $\qty{0.50}{nm}$ có $E_1 = 4 \times \qty{0.376}{eV} = \qty{1.504}{eV}$. Giếng hẹp để sóng lấn vào tường nhiều hơn, nên mức của nó nằm thấp hơn hẳn mức của hộp.
:::

::: answer exr:sch-barrier-energy
(a) $\kappa = \qty{3.62e9}{m^{-1}}$, $\kappa a = 3{,}62$. (b) $T = 2{,}1 \times 10^{-3}$. (c) Tăng 15 lần.
:::

::: solution exr:sch-barrier-energy
(a) Giờ $U_0 - E = \qty{0.50}{eV}$, và $\kappa = \sqrt{2m_\mathrm{e}(U_0 - E)}/\hbar = \qty{3.62e9}{m^{-1}}$. Vậy $\kappa a = 3{,}62$, đủ lớn cho một ước lượng. (b) $e^{-2\kappa a} = 7{,}14 \times 10^{-4}$, và thừa số phía trước là $16 \times 0{,}75 \times 0{,}25 = 3$. Vậy $T = 2{,}14 \times 10^{-3}$, và lời giải đầy đủ cho cùng kết quả với ba chữ số. (c) $2{,}14 \times 10^{-3}/1{,}42 \times 10^{-4} = 15$. Số mũ giảm từ $10{,}2$ xuống $7{,}2$, và điều đó quyết định gần như toàn bộ sự thay đổi.
:::

::: answer exr:sch-stm-gap
Trong phạm vi $\qty{0.92}{pm}$, cỡ $1/270$ kích thước một nguyên tử.
:::

::: solution exr:sch-stm-gap
Dòng điện tỉ lệ với $e^{-2\kappa a}$, nên một thay đổi nhỏ $\delta a$ làm nó thay đổi một tỉ lệ $2\kappa\,\delta a$. Với $1/\kappa = \qty{0.092}{nm}$, tỉ lệ 0,02 cần $\delta a = 0{,}02/(2\kappa) = \qty{9.2e-4}{nm} = \qty{0.92}{pm}$. Đó là $1/270$ của $\qty{0.25}{nm}$. Kính hiển vi thấy được những độ cao nhỏ hơn một nguyên tử rất nhiều.
:::

::: answer exr:sch-gamow-u238
$R = \qty{9.3}{fm}$, $b = \qty{60.7}{fm}$, $2G = 88{,}7$, $t_{1/2} = 9{,}9 \times 10^9$ năm, gấp 2,2 lần kết quả đo.
:::

::: hint exr:sch-gamow-u238
Với $x = R/b$, tích phân của @eq:sch-gamow là $2G = (2b/\hbar)\sqrt{2m_\alpha E}\,\bigl[\arccos\sqrt{x} - \sqrt{x(1 - x)}\bigr]$. Dùng $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$ và $m_\alpha c^2 = \qty{3727.4}{MeV}$.
:::

::: solution exr:sch-gamow-u238
Bán kính là $R = \qty{1.2}{fm} \times (234^{1/3} + 4^{1/3}) = \qty{9.30}{fm}$, và hạt alpha gặp lại tường tại $b = 2 \times 90 \times \qty{1.440}{MeV.fm}/\qty{4.270}{MeV} = \qty{60.7}{fm}$. Vậy $x = 0{,}153$, và biểu thức trong ngoặc là $1{,}1686 - 0{,}3602 = 0{,}8084$. Với $\sqrt{2m_\alpha E} = \qty{178.4}{MeV}/c$ và $\hbar c = \qty{197.33}{MeV.fm}$, $2G = 2 \times \qty{60.7}{fm} \times 178{,}4 \times 0{,}8084/\qty{197.33}{fm} = 88{,}7$. Tốc độ là $v = \sqrt{2E/m_\alpha} = 0{,}0479\,c$, nên hạt alpha đập vào tường $v/(2R) = \qty{7.7e20}{s^{-1}}$ lần mỗi giây. Khi đó $\lambda = \qty{7.7e20}{s^{-1}} \times e^{-88{,}7} = \qty{2.2e-18}{s^{-1}}$, và $t_{1/2} = \ln 2/\lambda = \qty{3.1e17}{s} = 9{,}9 \times 10^9$ năm. Kết quả gấp 2,2 lần giá trị đo, nằm trong khoảng lệch từ 1,4 đến 22 lần của các đồng vị poloni. Số mũ gấp 2,7 lần số mũ của $^{212}\mathrm{Po}$, và chu kì bán rã dài hơn 24 bậc độ lớn.
:::

::: answer exr:sch-dye-ten
(a) $E_1 = \qty{0.195}{eV}$, và bước nhảy từ 5 lên 6 là $11E_1 = \qty{2.14}{eV}$. (b) $\qty{579}{nm}$; nó hấp thụ ánh sáng vàng.
:::

::: solution exr:sch-dye-ten
(a) $L = 10 \times \qty{0.139}{nm} = \qty{1.39}{nm}$, nên $E_1 = h^2/(8m_\mathrm{e}L^2) = \qty{0.1946}{eV}$. Mười electron lấp các mức từ 1 đến 5. Bước nhảy từ 5 lên 6 cần $(36 - 25)E_1 = 11E_1 = \qty{2.141}{eV}$. (b) $\lambda = hc/\Delta E = \qty{1239.8}{eV.nm}/\qty{2.141}{eV} = \qty{579}{nm}$. Chất màu hấp thụ ánh sáng vàng, và phần ánh sáng còn lại trông có màu từ lam tới tím. Thêm hai electron và hai liên kết đã dời dải từ $\qty{453}{nm}$ tới $\qty{579}{nm}$.
:::

::: answer exr:sch-dye-fit
(a) $\qty{0.815}{nm}$, $\qty{1.066}{nm}$, $\qty{1.316}{nm}$, $\qty{1.570}{nm}$. (b) $L_0 = \qty{0.814}{nm}$, $s = \qty{0.251}{nm}$, các phần dư không quá $\qty{0.0015}{nm}$. (c) $\qty{728}{nm}$.
:::

::: solution exr:sch-dye-fit
(a) $L = \sqrt{\lambda h(N + 1)/(8m_\mathrm{e}c)}$ với $N + 1 = 7$, 9, 11 và 13 cho $\qty{0.8152}{nm}$, $\qty{1.0656}{nm}$, $\qty{1.3159}{nm}$ và $\qty{1.5698}{nm}$. (b) Với $\bar{k} = 1{,}5$, độ dốc bình phương tối thiểu là $s = \sum(k - \bar{k})(L - \bar{L})/\sum(k - \bar{k})^2 = \qty{0.2514}{nm}$, và $L_0 = \bar{L} - s\bar{k} = \qty{0.8145}{nm}$. Các phần dư là $+0{,}0007$; $-0{,}0003$; $-0{,}0015$ và $+0{,}0011$, tính bằng nanômét. (c) Với $k = 4$, $L = \qty{1.820}{nm}$ và $N = 14$, nên $\lambda = 8m_\mathrm{e}cL^2/(15h) = \qty{728}{nm}$, ở rìa đỏ xa của vùng nhìn thấy.
:::

::: answer exr:sch-dot-colour
(a) $\qty{2.56}{nm}$ và $\qty{4.58}{nm}$. (b) $\qty{0.644}{eV}$ và $\qty{0.326}{eV}$.
:::

::: solution exr:sch-dot-colour
(a) Thay $\lambda = 520$ và $\lambda = 600$ vào @eq:sch-yu: $D = \qty{2.56}{nm}$ và $D = \qty{4.58}{nm}$. (b) Các photon ở đỉnh mang $\qty{1239.8}{eV.nm}/\qty{520}{nm} = \qty{2.384}{eV}$ và $\qty{2.066}{eV}$. Trừ đi độ rộng vùng cấm $\qty{1.74}{eV}$, còn lại $\qty{0.644}{eV}$ và $\qty{0.326}{eV}$. Chấm lớn hơn 1,8 lần có năng lượng trên vùng cấm bằng một nửa, chứ không phải một phần ba như quy luật $1/D^2$ đòi hỏi.
:::

::: answer exr:sch-polyene-gap
(a) $\Delta E = h^2/(8ml^2(N + 1))$. (b) $E_\mathrm{g} = \qty{1.92}{eV}$. (c) $\qty{216}{nm}$ và $\qty{489}{nm}$, lệch không quá 3 phần trăm.
:::

::: hint exr:sch-polyene-gap
Thay $L = (N + 1)l$ vào @eq:sch-dye. Bước nhảy của β-caroten là $hc/\qty{451}{nm}$, còn riêng hộp với $N = 22$ cho $\qty{1497}{nm}$.
:::

::: solution exr:sch-polyene-gap
(a) Với $L = (N + 1)l$, $\Delta E = h^2(N + 1)/(8m(N + 1)^2l^2) = h^2/(8ml^2(N + 1))$. Chuỗi càng dài thì bước nhảy càng nhỏ, không có giới hạn dưới. (b) Với $N = 22$, hộp cho $\qty{1239.8}{eV.nm}/\qty{1497}{nm} = \qty{0.8282}{eV}$, còn dải đo được cho $\qty{1239.8}{eV.nm}/\qty{451}{nm} = \qty{2.749}{eV}$. Vậy $E_\mathrm{g} = \qty{1.921}{eV}$. (c) Phần của hộp tỉ lệ với $23/(N + 1)$. Với butađien, phần ấy là $\qty{0.8282}{eV} \times 23/5 = \qty{3.810}{eV}$, nên $\Delta E = \qty{5.731}{eV}$ và $\lambda = \qty{216}{nm}$, so với $\qty{217}{nm}$. Với đehiđrolycopen, phần ấy là $\qty{0.614}{eV}$, nên $\Delta E = \qty{2.535}{eV}$ và $\lambda = \qty{489}{nm}$, ngắn hơn $\qty{504}{nm}$ 3 phần trăm. Năm polyen còn lại của bảng cũng lệch không quá 3 phần trăm. Khi chuỗi dài ra, bước nhảy giảm dần về $E_\mathrm{g}$, và các dải chững lại gần $\qty{645}{nm}$.
:::

::: answer exr:sch-oscillator-first
(a) $E = \frac{3}{2}\hbar\omega$. (b) Một nút, tại $x = 0$. (c) Đó là @eq:sch-oscillator với $n = 1$.
:::

::: solution exr:sch-oscillator-first
(a) Đặt $g = e^{-x^2/(2b^2)}$. Khi đó $\psi_1' = (1 - x^2/b^2)g$ và $\psi_1'' = (-3x/b^2 + x^3/b^4)g = (x^2/b^4 - 3/b^2)\psi_1$. Thay vào @eq:sch-tise rồi chia cho $\psi_1$, phương trình thành $-(\hbar^2/2m)(x^2/b^4 - 3/b^2) + \frac{1}{2}m\omega^2x^2 = E$. Các số hạng chứa $x^2$ triệt tiêu với cùng $b^2 = \hbar/(m\omega)$ như trong @exr:sch-oscillator-check. Các số hạng hằng cho $E = 3\hbar^2/(2mb^2) = \frac{3}{2}\hbar\omega$. (b) $\psi_1$ chỉ bằng không tại $x = 0$, nên nó có một nút. (c) $(1 + \frac{1}{2})\hbar\omega = \frac{3}{2}\hbar\omega$, cao hơn mức thấp nhất đúng một bậc $\hbar\omega$.
:::

::: answer exr:sch-radial
(a) và (b) suy ra từ quy tắc đạo hàm hàm hợp; (c) $(1/r)(r\psi)'' = (1/r)(2\psi' + r\psi'') = \psi'' + (2/r)\psi'$.
:::

::: solution exr:sch-radial
(a) Theo quy tắc đạo hàm hàm hợp, $\partial\psi/\partial x = \psi'\,x/r$. Đạo hàm lần thứ hai tác dụng lên $\psi'$ và lên $x/r$. Phần thứ nhất cho $\psi''\,x^2/r^2$. Phần thứ hai cho $\psi'\,\partial(x/r)/\partial x = \psi'(1/r - x^2/r^3)$, vì $\partial(1/r)/\partial x = -x/r^3$. (b) Các số hạng theo $y$ và $z$ có $y$ và $z$ thay cho $x$. Với $x^2 + y^2 + z^2 = r^2$, tổng là $\psi'' + (3/r - 1/r)\psi' = \psi'' + (2/r)\psi'$. (c) $(r\psi)' = \psi + r\psi'$ và $(r\psi)'' = 2\psi' + r\psi''$. Chia cho $r$ ta được $\psi'' + (2/r)\psi'$.
:::

::: answer exr:sch-h-shells
(a) Tích phân bằng $\frac{1}{2} \times 2 = 1$. (b) $5e^{-2} = 0{,}677$ ở xa hơn $a_0$, và $13e^{-4} = 0{,}238$ ở xa hơn $2a_0$.
:::

::: solution exr:sch-h-shells
(a) Đặt $u = 2r/a_0$, vậy $r = a_0u/2$ và $\mathrm{d}r = a_0\,\mathrm{d}u/2$. Khi đó $P(r)\,\mathrm{d}r = \frac{1}{2}u^2e^{-u}\,\mathrm{d}u$, và với $X = 0$ tích phân cho $\frac{1}{2} \times 2 = 1$. (b) Xác suất ở xa hơn khoảng cách $R$ là $\frac{1}{2}(X^2 + 2X + 2)e^{-X}$ với $X = 2R/a_0$. Với $R = a_0$, $X = 2$ và xác suất là $5e^{-2} = 0{,}677$, nên 32 phần trăm nằm bên trong $a_0$, như ở @sec:sch-oscillator-hydrogen. Với $R = 2a_0$, $X = 4$ và xác suất là $13e^{-4} = 0{,}238$. Trong gần một phần tư số lần đo, electron được tìm thấy ở xa hơn hai lần bán kính Bohr.
:::

::: answer exr:sch-he-ion
(a) $a = \qty{0.0265}{nm}$, $E = \qty{-54.42}{eV}$. (b) $\qty{54.415}{eV}$, thấp hơn kết quả đo $\qty{0.002}{eV}$.
:::

::: solution exr:sch-he-ion
(a) Với $2e^2$ thay cho $e^2$ trong @eq:sch-h-check, các số hạng chứa $1/r$ triệt tiêu khi $a = a_0/2 = \qty{0.0265}{nm}$. Các số hạng hằng cho $E = -\hbar^2/(2m_\mathrm{e}a^2) = -4 \times \qty{13.606}{eV} = \qty{-54.42}{eV}$. (b) $E$ tỉ lệ với khối lượng, nên khối lượng rút gọn cho $\qty{54.4228}{eV}/(1 + 1/7294{,}3) = \qty{54.415}{eV}$. Kết quả đo $\qty{54.418}{eV}$ [@kramida2026] cao hơn $\qty{0.002}{eV}$, tức 0,005 phần trăm. Phần chênh nhỏ còn lại đến từ thuyết tương đối và những hiệu ứng nhỏ khác mà phương trình này bỏ qua.
:::

::: answer exr:sch-lab-extract
(a) $\qty{0.031}{mg}$. (b) $\qty{1.6}{mg}$. (c) Khoảng 39 phần trăm.
:::

::: solution exr:sch-lab-extract
(a) Qua bề dày $\qty{1}{cm}$, $A = 0{,}529/6{,}5 = 0{,}0814$. Theo định luật Beer và Lambert, khối lượng là $0{,}0814/2592 \times \qty{1}{g} = \qty{3.14e-5}{g}$, tức $\qty{0.031}{mg}$ trong $\qty{100}{mL}$. (b) Thìa dầu đã được pha loãng $255/5 = 51$ lần, nên dầu màu cam chứa $51 \times \qty{0.0314}{mg} = \qty{1.60}{mg}$ trong $\qty{100}{mL}$. (c) $\qty{100}{mL}$ dầu đã lấy $\qty{1.60}{mg}$ trong số $\qty{4.14}{mg}$ có trong cà rốt, khoảng 39 phần trăm. Các số đọc là mô phỏng, nên tỉ lệ này đến từ mô hình; với số đọc của chính bạn, nó cho biết việc chiết của bạn hiệu quả đến đâu.
:::

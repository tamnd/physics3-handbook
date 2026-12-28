---
title: Lời giải
source: content/Q1-modern-physics/13-schrodinger-equation/solutions.md
source_hash: "2f0dc55e"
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

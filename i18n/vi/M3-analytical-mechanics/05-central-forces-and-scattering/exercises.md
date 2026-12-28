---
title: Bài tập
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/exercises.md
source_hash: "ebccc003"
translator: agent:m1ch12
reviewed_by: ""
---

## Hai vật thành một

::: exercise exr:orb-hydrogen {level=1 kind=context}
Nguyên tử hiđrô gồm một electron và một proton, còn nguyên tử đơteri gồm một electron và một đơteron. Proton có khối lượng gấp 1836,153 lần khối lượng electron, và đơteron gấp 3670,483 lần. Năng lượng của mỗi mức của nguyên tử tỉ lệ với khối lượng rút gọn của cặp hạt, nên mỗi vạch phổ có bước sóng tỉ lệ nghịch với nó. (a) Tìm khối lượng rút gọn của mỗi nguyên tử, tính theo khối lượng electron. (b) Vạch đỏ của hiđrô ở \qty{656.47}{nm}. Vạch tương ứng của đơteri ở đâu? (c) Năm 1932, Harold Urey tìm ra đơteri dưới dạng một vạch thứ hai mờ nằm cạnh vạch đỏ của hiđrô. Vạch thứ hai nằm ở phía nào của vạch đỏ?
:::

::: exercise exr:orb-energy-split {level=2 kind=derivation}
Hai vật có khối lượng $m_1$ và $m_2$. (a) Chứng tỏ rằng mômen động lượng toàn phần của chúng đối với gốc tọa độ là $M\mathbf{R}\times\dot{\mathbf{R}} + \mu\mathbf{r}\times\dot{\mathbf{r}}$, với các tọa độ của @eq:orb-cm-coordinates. (b) Trong hệ quy chiếu khối tâm, chứng tỏ rằng động năng của hai vật có tỉ số $m_2 : m_1$. (c) Với Trái Đất và Mặt Trăng, $m_\mathrm{M}/m_\mathrm{E} = 0{,}012300$. Trái Đất chiếm bao nhiêu phần động năng của chuyển động tương đối?
:::

## Thế năng hiệu dụng

::: exercise exr:orb-creep {level=2 kind=derivation}
@sec:orb-effective đã tìm ra rằng một vật đến một điểm quay lui trong một thời gian hữu hạn. (a) Cho $U_\mathrm{eff}$ có cực đại tại $r_0$, và cho năng lượng đúng bằng $E = U_\mathrm{eff}(r_0)$. Gần $r_0$, $E - U_\mathrm{eff} \approx \tfrac12|U_\mathrm{eff}''(r_0)|\,(r - r_0)^2$. Chứng tỏ rằng thời gian trong @eq:orb-quadrature để đến $r_0$ không có giới hạn. (b) Chứng tỏ rằng gần $r_0$, khoảng cách $r - r_0$ giảm theo $e^{-\lambda t}$, và tìm $\lambda$. (c) Với đường cong $n = -4$ của @fig:orb-stability, $\mu = 1$ và $U_\mathrm{eff} = 1/(2r^2) - 1/(3r^3)$. Tìm $\lambda$. Quỹ đạo trông như thế nào khi vật bò dần về phía $r_0$?
:::

::: exercise exr:orb-yukawa {level=2 kind=derivation}
Thế năng $U = -(\kappa/r)\,e^{-r/a}$, với $\kappa > 0$ và $a > 0$, là một lực hút Coulomb bị cắt ở khoảng cách $a$. Nó mô tả một điện tích trong plasma, nơi các điện tích khác che chắn nó, và nó là mô hình đầu tiên của Yukawa cho lực hút giữa các nucleon. (a) Chứng tỏ rằng có một quỹ đạo tròn ở mọi bán kính $r_0$. (b) Dùng @eq:orb-ratio để chứng tỏ rằng đường tròn chỉ bền khi $r_0 < \tfrac12(1 + \sqrt5)\,a = 1{,}618\,a$. (c) Vì sao hợp lí khi một lực hút giảm nhanh ở $r$ lớn không có đường tròn bền nào ở đó?
:::

## Hình dạng của quỹ đạo

::: exercise exr:orb-hooke {level=2 kind=derivation}
Với lò xo $U = \tfrac12 kr^2$, @eq:orb-energy-u cho hình dạng của quỹ đạo. (a) Viết $U$ theo $u = 1/r$, và đặt $w = u^2$. Chứng tỏ rằng $w'^2 = 4\left(2\mu Ew/\ell^2 - \mu k/\ell^2 - w^2\right)$. (b) Chứng tỏ rằng $w = A + B\cos 2(\phi - \varpi)$ là nghiệm, với $A = \mu E/\ell^2$ và $B^2 = A^2 - \mu k/\ell^2$. (c) Kiểm tra rằng $A = \tfrac12(1/X^2 + 1/Y^2)$ với elip @eq:orb-hooke có các bán trục $X$ và $Y$.
:::

::: exercise exr:orb-circle {level=2 kind=derivation}
Một vật chuyển động trên một đường tròn bán kính $a$ đi qua tâm lực $O$ (@fig:orb-exr-circle). Trong tọa độ cực với $O$ ở gốc, đường tròn là $r = 2a\cos\phi$. (a) Dùng @eq:orb-binet để chứng tỏ rằng lực là $F = -8\ell^2a^2/(\mu r^5)$, một lực kéo tăng theo $1/r^5$. (b) Tìm $U(r)$, với $U = 0$ ở rất xa, và chứng tỏ rằng năng lượng của quỹ đạo bằng không. (c) Tốc độ thay đổi thế nào khi vật đến $O$? Đây có phải là một chuyển động mà một vật thật có thể đi theo không?
:::

::: figure fig:orb-exr-circle {fig=m3-05-exr-circle width=0.45}
Một đường tròn bán kính $a$ đi qua tâm lực $O$. Một điểm $P$ trên đường tròn cách $O$ một khoảng $r = 2a\cos\phi$.
:::

::: exercise exr:orb-capture {level=3 kind=derivation}
Một vật đi vào từ rất xa với tốc độ $v_0$ và tham số va chạm $b$, nên $\ell = \mu v_0b$. Lực là lực kéo $-C/r^3$, với $U = -C/(2r^2)$, như trong @ex:orb-spiral. (a) Chứng tỏ rằng phương trình quỹ đạo là $u'' + (1 - \mu C/\ell^2)\,u = 0$. (b) Với $\ell^2 > \mu C$, chứng tỏ rằng vật đi vào, quay đầu rồi lại đi ra, và tìm khoảng cách nhỏ nhất của nó. (c) Với $\ell^2 < \mu C$, chứng tỏ rằng nó đi theo đường xoắn ốc vào tâm. (d) Chứng tỏ rằng vật bị bắt khi $b < \sqrt{C/\mu}/v_0$. Diện tích nào của chùm hạt đi tới bị bắt?
:::

::: exercise exr:orb-120 {level=2 kind=computation}
(a) Với lũy thừa $n$ nào của lực $-kr^n$ thì một quỹ đạo gần tròn có góc cận viễn $\psi = 120^\circ$? (b) Phác họa một quỹ đạo như vậy. Nó khép kín sau bao nhiêu vòng, và nó có bao nhiêu điểm gần? (c) Với cùng lực đó, quỹ đạo từ $r_1 = 1$ đến $r_2 = 3$ có $\psi = 117{,}0^\circ$, theo @eq:orb-psi-integral. Quỹ đạo đó có khép kín không? Định lí Bertrand nói gì về nó?
:::

## Quỹ đạo quay

::: exercise exr:orb-extra-circle {level=2 kind=derivation}
Lấy thế năng @eq:orb-extra và một quỹ đạo tròn bán kính $r_0$. Đặt $\delta = \beta/(\kappa r_0^2)$, một số nhỏ. (a) Dùng @eq:orb-ratio để chứng tỏ rằng $\omega_r^2/\dot\phi^2 = 1 - 6\delta$ đến bậc nhất theo $\delta$. (b) Chứng tỏ rằng điểm gần tiến lên $6\pi\delta$ trong mỗi vòng quỹ đạo, như @eq:orb-turn cho với $p = r_0$. (c) Tại chỗ, lực giảm theo $r^n$ với $n = \mathrm{d}\ln|F|/\mathrm{d}\ln r$. Tìm $n$ tại $r_0$, và chứng tỏ rằng @eq:orb-psi-circle với $n$ này cho cùng sự quay.
:::

::: exercise exr:orb-exact-turn {level=2 kind=derivation}
Thêm một số hạng $1/r^2$ nhỏ vào thế năng Kepler: $U = -\kappa/r - \gamma/r^2$. (a) Chứng tỏ rằng phương trình quỹ đạo là $u'' + \nu^2u = 1/p$, với $\nu^2 = 1 - 2\mu\gamma/\ell^2$ và $p = \ell^2/(\mu\kappa)$. (b) Giải phương trình đó. Chứng tỏ rằng $r$ là cùng một hàm của $\nu\phi$ như $r$ của một elip Kepler là hàm của $\phi$, nên điểm gần quay $2\pi/\nu - 2\pi$ trong mỗi vòng quỹ đạo, không cần gần đúng nào. (c) Với $\gamma$ nhỏ, chứng tỏ rằng sự quay là $2\pi\gamma/(\kappa p)$. Nó quay theo hướng nào khi $\gamma > 0$? Newton đã tìm ra kết quả này trong Quyển I của *Principia*.
:::

::: exercise exr:orb-ring {level=2 kind=derivation}
Một hành tinh khối lượng $m_\mathrm{p}$ được trải thành một vành bán kính $a_\mathrm{p}$ quanh Mặt Trời. Bên trong vành, gần Mặt Trời, nó thêm $\delta U = -Gm_\mathrm{p}\mu r^2/(4a_\mathrm{p}^3)$ vào thế năng của Sao Thủy. (a) Dùng @eq:orb-ratio cho một quỹ đạo tròn bán kính $a$ để chứng tỏ rằng $\omega_r^2/\dot\phi^2 = 1 - 6\varepsilon$, với $\varepsilon = (m_\mathrm{p}/4M_\odot)(a/a_\mathrm{p})^3$. (b) Rút ra @eq:orb-ring. (c) Tìm phần đóng góp của Sao Thổ, với $m_\mathrm{p}/M_\odot = 1/3497{,}9$, $a_\mathrm{p} = \qty{9.537}{au}$ và 415,2 vòng quỹ đạo của Sao Thủy mỗi thế kỉ, và so sánh nó với con số 7,30 giây cung mỗi thế kỉ của Clemence.
:::

::: exercise exr:orb-gr-planets {level=1 kind=computation}
(a) Dùng @eq:orb-gr để tìm sự quay của điểm cận nhật Sao Kim do thuyết tương đối rộng, tính bằng giây cung mỗi thế kỉ. Sao Kim có $a = \qty{0.72334}{au}$, $e = 0{,}00678$ và chu kì \qty{224.70}{d} [@standish1992]. (b) Chứng tỏ rằng với các quỹ đạo có $e$ nhỏ, sự quay trong một thế kỉ tỉ lệ với $a^{-5/2}$. (c) Sao Thủy có $a = \qty{0.38710}{au}$ và $e = 0{,}20564$. Dùng (b) và các tâm sai để tìm tỉ số giữa sự quay của Sao Thủy và của Sao Kim, và kiểm tra nó bằng 42,98 và câu trả lời của bạn cho (a).
:::

::: exercise exr:orb-moon {level=3 kind=context}
Mặt Trời kéo Trái Đất và Mặt Trăng. Qua một năm, lực kéo của nó lên Mặt Trăng, so với Trái Đất, tính trung bình bằng lực kéo của một vành mang khối lượng Mặt Trời quanh Trái Đất ở khoảng cách \qty{1}{au}. (a) Dùng @eq:orb-ring với Trái Đất thay cho Mặt Trời để chứng tỏ rằng điểm gần địa của Mặt Trăng quay $(3\pi/2)(T_\mathrm{m}/T_\mathrm{y})^2$ trong mỗi tháng, trong đó $T_\mathrm{m}$ là tháng và $T_\mathrm{y}$ là năm. (b) Với $T_\mathrm{m} = \qty{27.321662}{d}$ và $T_\mathrm{y} = \qty{365.25636}{d}$, tìm sự quay tính bằng độ. (c) Điểm cận địa trở lại sau \qty{27.554550}{d}, tức tháng cận điểm [@espenak2026]. Tìm sự quay quan sát được trong mỗi tháng, và thời gian để điểm gần địa quay trọn một vòng. (d) Năm 1747, Clairaut tìm ra kết quả của (a) và cho rằng định luật hấp dẫn của Newton sai. Hai năm sau ông tìm ra chỗ sai. Theo bạn đó là chỗ sai nào?
:::

::: exercise exr:orb-mercury-data {level=2 kind=data}
Dùng bản trích `clemence1947.csv` của bộ dữ liệu `mercury-perihelion` [@clemence1947; @berche2024]. (a) Cộng các phần của các hành tinh, của Mặt Trời và của tuế sai chung, và so sánh tổng với tổng in trong bảng 5557,18. (b) Phần còn lại là sự quay quan sát được trừ đi tổng. Độ bất định của nó đến từ độ bất định 0,41 của phép quan sát và 0,85 của tổng, hai độ bất định độc lập với nhau. Tìm nó. (c) Phần còn lại cách giá trị 43,03 của Clemence và giá trị 42,98 của Nobili và Will [@nobili1986] bao nhiêu lần độ bất định? (d) Nếu khối lượng Sao Kim lớn hơn một phần trăm so với giá trị Clemence đã dùng, phần còn lại thay đổi bao nhiêu? So sánh nó với độ bất định của (b).
:::

## Góc lệch

::: exercise exr:orb-coulomb-integral {level=2 kind=derivation}
Với $U = k/r$, $k > 0$, tích phân @eq:orb-deflection là $\phi_0 = \int_0^{u_\mathrm{max}} b\,\mathrm{d}u/\sqrt{1 - du - b^2u^2}$, với $u = 1/r$ và $d = k/E$. (a) Đưa về bình phương đủ: viết $1 - du - b^2u^2 = A^2 - w^2$ với $w = b\,(u + d/(2b^2))$, và tìm $A$. (b) Chứng tỏ rằng $\phi_0 = \pi/2 - \arcsin(d/(2bA))$. (c) Chứng tỏ rằng $\Theta = \pi - 2\phi_0$ cho $\tan(\Theta/2) = d/(2b)$, @eq:orb-coulomb-angle.
:::

::: exercise exr:orb-hyperbola {level=2 kind=derivation}
Với lực đẩy $U = k/r$, phương trình quỹ đạo @eq:orb-binet là $u'' + u = -\mu k/\ell^2$. (a) Dùng @eq:orb-far-constants, chứng tỏ rằng $\mu k/\ell^2 = d/(2b^2)$. (b) Chứng tỏ rằng quỹ đạo là $u = (d/2b^2)\,(e\cos(\phi - \phi_\mathrm{m}) - 1)$, trong đó $\phi_\mathrm{m}$ là hướng của điểm gần. Chứng tỏ rằng điều kiện $u \to 0$ ở rất xa cho $e = \sqrt{1 + 4b^2/d^2}$. (c) Chứng tỏ rằng $e = 1/\sin(\Theta/2)$, nên đường đi là một hypebol. Tâm nằm ở tiêu điểm nào? (d) Với đường đi bị lệch $90^\circ$ trong @ex:orb-closest, tìm $e$.
:::

::: exercise exr:orb-inverse-cube {level=2 kind=derivation}
Một vật bị đẩy ra xa một tâm bởi lực $2C/r^3$, nên $U = C/r^2$ với $C > 0$. (a) Chứng tỏ rằng tích phân @eq:orb-deflection tính được chính xác, và $\Theta = \pi\left(1 - b/\sqrt{b^2 + C/E}\right)$. (b) Tìm $\Theta$ khi $b \to 0$ và khi $b^2 \gg C/E$. (c) Chứng tỏ rằng ở các góc nhỏ $\mathrm{d}\sigma/\mathrm{d}\Omega \approx \pi C/(4E\,\Theta^2\sin\Theta)$. Đại lượng này tăng theo $\Theta^{-3}$, chậm hơn $\Theta^{-4}$ của @eq:orb-rutherford. Vì sao một lực giảm nhanh hơn lại cho ít hạt hơn ở các góc nhỏ?
:::

::: exercise exr:orb-well {level=2 kind=derivation}
Một quả cầu bán kính $a$ chỉ kéo hạt vào ở bề mặt của nó: $U = -U_0$ bên trong và $U = 0$ bên ngoài, với $U_0 > 0$ (@fig:orb-exr-well). (a) Ở bề mặt, lực hướng dọc theo bán kính. Dùng mômen động lượng để chứng tỏ rằng hạt bị bẻ cong như một tia sáng, với $\sin\alpha = n\sin\beta$ và $n = \sqrt{1 + U_0/E}$. Ở đây $\alpha$ và $\beta$ là các góc so với bán kính ở bên ngoài và bên trong. (b) Chứng tỏ rằng $\sin\alpha = b/a$ và $\Theta = 2(\alpha - \beta)$. (c) Với $U_0 = 3E$, tìm $\Theta$ khi $b = a/2$, và góc lớn nhất trong mọi trường hợp. (d) Vì sao không có hạt nào ở ngoài góc đó?
:::

::: figure fig:orb-exr-well {fig=m3-05-exr-well width=0.6}
Các đường đi qua một quả cầu kéo hạt vào ở bề mặt của nó, $U_0 = 3E$, với các tham số va chạm $0{,}2a$, $0{,}4a$, $0{,}6a$, $0{,}8a$ và $0{,}95a$. Mỗi đường bị bẻ cong về phía bán kính khi đi vào và ra xa bán kính khi đi ra, như một tia sáng qua một quả cầu thủy tinh.
:::

## Tiết diện tán xạ

::: exercise exr:orb-sigma-integral {level=2 kind=derivation}
(a) Lấy tích phân @eq:orb-rutherford trên góc khối của mọi hướng có $\Theta > \Theta_0$, và chứng tỏ rằng kết quả là @eq:orb-sigma-beyond. Dùng $\sin\Theta = 2\sin(\Theta/2)\cos(\Theta/2)$ và $x = \sin(\Theta/2)$. (b) Làm tương tự với quả cầu cứng, và kiểm tra câu trả lời của bạn cho @chk:orb-cross-section.
:::

::: exercise exr:orb-silver-bound {level=1 kind=computation}
Các hạt alpha \qty{7.69}{MeV} đập vào bạc, có $Z = 47$ và khối lượng \qty{107.87}{u}. (a) Tìm năng lượng của chuyển động tương đối và $d$. (b) Tìm khoảng cách gần nhất của một hạt alpha bị lệch $150^\circ$. (c) Bán kính hạt nhân gần bằng $(\qty{1.2}{fm})A^{1/3}$, với $A$ là số khối. So sánh cận trên này với bán kính của bạc, $A = 108$, và cận trên của @sec:orb-geiger-marsden với bán kính của vàng, $A = 197$.
:::

## Các số đếm năm 1913

::: exercise exr:orb-gm-series2 {level=2 kind=data}
Loạt đo thứ hai trong Bảng II của Geiger và Marsden dùng một lá vàng mỏng hơn, \qty{0.1}{cm} không khí, và một chùm hẹp hơn, và đo xuống tới $5^\circ$ [@geiger1913]. Các số đếm của nó với vàng, theo đơn vị khác với loạt thứ nhất, là 3,1; 8,4; 48,2; 200; 607 và 3320 ở $30^\circ$, $22{,}5^\circ$, $15^\circ$, $10^\circ$, $7{,}5^\circ$ và $5^\circ$. Chúng nằm trong tệp `data/Q1/geiger-marsden1913/extract/table2-angle.csv`. (a) Khớp $A$ trong $N = A/\sin^4(\Theta/2)$ với cả sáu điểm bằng @eq:orb-fit. (b) Tìm các phần dư theo phần trăm và độ tản $s$. (c) Các phần dư có tăng dần về phía các góc nhỏ không, như các phần dư của loạt thứ nhất dưới $45^\circ$? Điều đó nói gì về sự tăng trong @fig:orb-gm-fit?
:::

## Tán xạ nhìn từ phòng thí nghiệm

::: exercise exr:orb-recoil {level=2 kind=derivation}
(a) Trong hệ quy chiếu khối tâm, bia chuyển động với tốc độ $(m_1/M)\,v$ trước và sau va chạm, và hướng của nó quay một góc $\Theta$. Cộng thêm vận tốc của khối tâm và chứng tỏ rằng trong hệ phòng thí nghiệm bia bay đi theo góc $(180^\circ - \Theta)/2$ so với chùm, với năng lượng @eq:orb-recoil. (b) Một hạt alpha \qty{7.7}{MeV} bị một hạt nhân đứng yên làm bật thẳng trở lại. Tìm năng lượng của nó sau va chạm nếu hạt nhân là vàng, \qty{196.97}{u}, và nếu là nhôm, \qty{26.98}{u}. (c) Vì sao một người quan sát năm 1913 có thể phân biệt một lá nhẹ với một lá nặng nhờ độ sáng của các chớp sáng ở góc lớn?
:::

::: exercise exr:orb-lab-cross-section {level=3 kind=derivation}
Một máy đếm trong phòng thí nghiệm thấy góc khối $\mathrm{d}\Omega_1$ quanh góc $\theta_1$. Góc khối này ứng với góc khối $\mathrm{d}\Omega$ quanh $\Theta$ trong hệ quy chiếu khối tâm. Cùng những hạt đó đi qua cả hai, nên $(\mathrm{d}\sigma/\mathrm{d}\Omega_1)\,\mathrm{d}\Omega_1 = (\mathrm{d}\sigma/\mathrm{d}\Omega)\,\mathrm{d}\Omega$. (a) Với $\gamma = m_1/m_2$ và @eq:orb-lab-angle, chứng tỏ rằng
$$ \frac{\mathrm{d}\Omega}{\mathrm{d}\Omega_1} = \frac{(1 + 2\gamma\cos\Theta + \gamma^2)^{3/2}}{|1 + \gamma\cos\Theta|} . $$
(b) Với hai khối lượng bằng nhau, chứng tỏ rằng thừa số này bằng $4\cos\theta_1$. (c) Với các hạt alpha tới vàng, tìm thừa số đó ở $\Theta = 30^\circ$, $90^\circ$ và $150^\circ$. (d) Ở mỗi góc đó, so sánh $\mathrm{d}\sigma/\mathrm{d}\Omega_1$ với @eq:orb-rutherford lấy tại góc $\theta_1$ trong hệ phòng thí nghiệm và với $d = k/K$ của một hạt nhân cố định. Bạn tìm thấy gì?
:::

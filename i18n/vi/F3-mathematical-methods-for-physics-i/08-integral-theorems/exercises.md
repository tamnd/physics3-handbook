---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/exercises.md
source_hash: "4c9e9eaf"
translator: agent
reviewed_by: ""
---

## Định lí Gauss và định luật Gauss

::: exercise exr:ith-box-sphere {level=1 kind=computation}
Lấy $\mathbf{F} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$ bằng các số thuần túy. (a) Tìm thông lượng của nó ra khỏi hộp $1 \le x \le 2$, $0 \le y \le 2$, $0 \le z \le 1$ theo từng mặt, rồi bằng định lí divergence. (b) Chứng tỏ rằng nó bằng divergence tại tâm nhân với thể tích. Vì sao điều này đúng ở đây, mà không đúng với mọi trường? (c) Không dùng tích phân mặt, tìm thông lượng ra khỏi các mặt cầu đơn vị có tâm tại gốc và tại $(1, 1, 1)$.
:::

::: exercise exr:ith-cone-volume {level=1 kind=derivation}
Dùng @eq:ith-volume. (a) Một hình nón hay hình chóp có đỉnh tại gốc và một đáy phẳng diện tích $A$ cách đỉnh một khoảng $h$. Chứng tỏ rằng $V = Ah/3$, dù đáy có hình dạng nào. (b) Làm tương tự với một hình lập phương cạnh $\ell$ có một đỉnh tại gốc. (c) Chứng tỏ rằng kết quả không phụ thuộc vào gốc. Kiểm tra trên một quả cầu bán kính $a$, với gốc ở tâm và trên mặt cầu.
:::

::: exercise exr:ith-cloud-layer {level=1 kind=context}
Mô hình hóa lớp điện tích dương của một đám mây dông như một tấm rộng có bề dày $2d$, với $d = \qty{500}{m}$ và $\rho_q = \qty{1.0}{nC/m^3}$ đều, và không có điện tích nào khác ở gần. (a) Dùng một hộp cắt ngang lớp, và tính đối xứng, để tìm trường bên trong và bên ngoài theo độ cao $z$ tính từ giữa lớp. (b) Tìm trường tại mép lớp và tại $z = \qty{250}{m}$ (@fig:ith-exr-slab). (c) Kiểm tra trường bên trong bằng dạng vi phân của định luật Gauss. (d) Lớp thực có bề ngang khoảng \qty{5}{km}. Tìm điện tích của nó, và trường của nó tại \qty{20}{km}, nơi nó trông như một điểm. Mô hình tấm rộng đúng ở đâu?
:::

::: figure fig:ith-exr-slab {fig=f3-08-exr-slab width=0.7}
Trường $E_z$ của một lớp điện tích dày \qty{1}{km} với $\rho_q = \qty{1.0}{nC/m^3}$, theo độ cao $z$ tính từ giữa lớp. Bên trong (tô xám), trường tăng theo một đường thẳng từ \qty{-5.65e4}{V/m} đến \qty{5.65e4}{V/m} (màu nhấn); bên ngoài, trường không đổi. Chấm đánh dấu \qty{2.82e4}{V/m} tại $z = \qty{250}{m}$.
:::

::: exercise exr:ith-shell-hole {level=3 kind=derivation}
Một vỏ cầu mỏng bán kính $R = \qty{0.15}{m}$ mang điện tích $Q = \qty{10}{nC}$, phân bố đều. Một lỗ tròn bán kính $b = \qty{1.0}{cm}$ được khoét trên vỏ, và điện tích trên mẩu bị khoét cũng mất theo (@fig:ith-exr-shell-hole). (a) Một mặt cầu bên trong vỏ, có tâm tại tâm của vỏ, vẫn có thông lượng bằng không. Chứng tỏ rằng dù vậy trường bên trong không bằng không, và cho biết bước nào của lập luận cho vỏ nguyên vẹn không còn đúng. (b) Tìm độ lớn và hướng của trường tại tâm. (c) Tìm trường tại tâm của lỗ, và so sánh với trường ngay bên ngoài vỏ nguyên vẹn.
:::

::: figure fig:ith-exr-shell-hole {fig=f3-08-exr-shell-hole width=0.6}
Một mặt cắt qua một vỏ tích điện bán kính \qty{0.15}{m} với một lỗ ở đỉnh, vẽ lớn hơn bán kính \qty{1.0}{cm} của nó. Trường tại tâm là \qty{4.44}{V/m}, hướng về phía lỗ (mũi tên màu nhấn). Trong lỗ, trường là \qty{1997}{V/m}, hướng ra ngoài, bằng một nửa của \qty{3994}{V/m} ngay bên ngoài vỏ nguyên vẹn.
:::

::: exercise exr:ith-core-planet {level=3 kind=derivation}
Mô hình hóa Trái Đất như một nhân đồng chất bán kính $r_c = \qty{3.48e6}{m}$, khối lượng riêng $\rho_c$, nằm trong một lớp manti đồng chất có khối lượng riêng $\rho_m$, với khối lượng nhân $M_c = \qty{1.940e24}{kg}$ của PREM (@ex:ith-earth-gravity). Dùng $GM = \const{GM_E}$, $R = \const{R_E_mean}$ và $G = \const{G}$. (a) Tìm $\rho_c$ và $\rho_m$. (b) Chứng tỏ từ định luật Gauss cho trọng trường rằng $\mathrm{d}g/\mathrm{d}r = 4\pi G(\rho - \tfrac23\bar\rho)$, với $\rho$ là khối lượng riêng tại $r$ và $\bar\rho$ là khối lượng riêng trung bình bên trong $r$. (c) Ngay phía trên nhân, $g$ tăng hay giảm? Trong lớp manti, $g$ nhỏ nhất ở đâu, và nhỏ đến mức nào (@fig:ith-exr-two-layer)? (d) So sánh với PREM trong @fig:ith-earth-gravity. Mô hình bỏ qua điều gì?
:::

::: figure fig:ith-exr-two-layer {fig=f3-08-exr-two-layer width=0.8}
Gia tốc trọng trường bên trong một Trái Đất mô hình gồm hai lớp đồng chất, theo khoảng cách tới tâm (màu nhấn). Nó tăng theo một đường thẳng đến \qty{10.69}{m/s^2} tại nhân, ở \qty{3480}{km}, giảm xuống \qty{9.30}{m/s^2} tại \qty{4987}{km} và tăng lên \qty{9.82}{m/s^2} tại bề mặt. Đường nét đứt là một Trái Đất đồng chất.
:::

## Tính liên tục

::: exercise exr:ith-capacitor {level=2 kind=derivation}
Hai bản vuông diện tích $A = \qty{0.010}{m^2}$ cách nhau $d = \qty{1.0}{mm}$. Từ $t = 0$, dòng điện $I = I_0 e^{-t/\tau}$, với $I_0 = \qty{8.0}{nA}$ và $\tau = \qty{0.10}{s}$, chạy vào một bản và rời khỏi bản kia. (a) Với một mặt kín bao quanh bản thứ nhất, tìm $Q(t)$, $Q(\tau)$ và điện tích cuối cùng. (b) Với một hộp dẹt có một mặt trong kim loại và một mặt trong khe, chứng tỏ rằng $E = Q/(\varepsilon_0 A)$. Bạn đã giả thiết những gì? Tìm trường cuối cùng và hiệu điện thế $Ed$. (c) Chứng tỏ rằng $\varepsilon_0 A\,\partial E/\partial t = I$, và tìm $\partial E/\partial t$ tại $t = 0$. Điều này giải quyết thế nào câu đố về hai mặt ở cuối @sec:ith-faraday-ampere?
:::

## Green, Stokes, Faraday và Ampère

::: exercise exr:ith-field-area {level=2 kind=computation}
Một điện thoại ghi lại đường bạn đi vòng quanh một thửa ruộng, tính bằng mét về phía đông và phía bắc của cổng: $(0, 0)$, $(60, 0)$, $(80, 40)$, $(30, 70)$, $(-10, 40)$ rồi trở về, theo các cạnh thẳng. (a) Chứng tỏ từ @eq:ith-area rằng một cạnh từ $(x_1, y_1)$ đến $(x_2, y_2)$ đóng góp $\tfrac12(x_1 y_2 - x_2 y_1)$. Do đó một đa giác có các đỉnh $(x_i, y_i)$ theo thứ tự có $A = \tfrac12 \sum_i (x_i y_{i+1} - x_{i+1} y_i)$. (b) Tìm diện tích. (c) Tổng cho gì nếu đi theo chiều ngược lại? (d) Điện thoại đặt $(80, 40)$ lệch về phía đông \qty{3}{m}. Diện tích thay đổi bao nhiêu? Những sai số nào của một đỉnh quan trọng nhất?
:::

::: exercise exr:ith-vortex {level=2 kind=derivation}
Trường $\mathbf{F} = (-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, bằng các số thuần túy, xác định ở mọi nơi trừ tại gốc. (a) Chứng tỏ rằng rôta của nó bằng không ở mọi nơi nó xác định. (b) Tìm lưu số của nó ngược chiều kim đồng hồ quanh hình vuông có các đỉnh $(\pm 1, \pm 1)$, theo từng cạnh. (c) Làm tương tự với hình vuông $2 \le x \le 3$, $0 \le y \le 1$, và kiểm tra bằng định lí Green. (d) Áp dụng định lí Green cho miền giữa hình vuông của (b) và một đường tròn nhỏ quanh gốc. Giải thích vì sao mọi vòng đi một lần quanh gốc đều cho cùng một lưu số (@fig:ith-exr-vortex-loops).
:::

::: figure fig:ith-exr-vortex-loops {fig=f3-08-exr-vortex-loops width=0.7}
Các mũi tên của $(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$ xoay quanh gốc và dài ra khi tới gần gốc. Hình vuông có các đỉnh $(\pm 1, \pm 1)$ chứa gốc và có lưu số $2\pi$ (màu nhấn), cũng như đường tròn nét đứt bán kính 0,4. Hình vuông $2 \le x \le 3$, $0 \le y \le 1$ không chứa gốc, và có lưu số 0.
:::

::: exercise exr:ith-bowl {level=2 kind=computation}
Lấy $\mathbf{F} = -y^3\,\hat{\mathbf{x}} + x^3\,\hat{\mathbf{y}}$ bằng các số thuần túy. Đường tròn đơn vị trong mặt phẳng $z = 0$ là biên của đĩa đơn vị và của cái bát, tức nửa trên của mặt cầu đơn vị. (a) Tìm lưu số quanh đường tròn, ngược chiều kim đồng hồ khi nhìn từ phía $+z$. (b) Tìm rôta, và thông lượng của nó đi lên qua đĩa. (c) Tìm thông lượng của nó đi ra qua cái bát, trong tọa độ cầu. (d) Thêm $xz\,\hat{\mathbf{y}}$ vào trường. Chứng tỏ rằng lưu số và các thông lượng qua đĩa và qua cái bát không đổi, dù rôta trên cái bát thay đổi.
:::

::: figure fig:ith-exr-coax {fig=f3-08-exr-coax width=0.8}
(a) Một mặt cắt qua một cáp đồng trục. Dây bán kính \qty{0.50}{mm} mang \qty{2.0}{A} hướng ra khỏi trang, ống bán kính \qty{2.3}{mm} mang dòng điện đó trở lại, và một đường tròn nét đứt của định luật Ampère nằm giữa chúng. (b) Trường theo khoảng cách tới trục. Nó tăng theo một đường thẳng đến \qty{8.0e-4}{T} tại dây, giảm theo $1/s$ xuống \qty{1.74e-4}{T} tại ống (màu nhấn), và bằng không ở bên ngoài.
:::

::: exercise exr:ith-coax {level=2 kind=computation}
Một cáp đồng trục có một dây bán kính $a = \qty{0.50}{mm}$ nằm trong một ống mỏng bán kính $b = \qty{2.3}{mm}$. Dòng điện $I = \qty{2.0}{A}$ chạy dọc theo dây, phân bố đều, và chạy ngược lại dọc theo ống. (a) Dùng định luật Ampère để tìm $B$ tại khoảng cách $s$ tính từ trục, bên trong dây, trong khe và bên ngoài. (b) Tìm $B$ tại $s = a/2$, $a$ và $b$, và so sánh với từ trường của Trái Đất, khoảng \qty{5e-5}{T} (@fig:ith-exr-coax). (c) Tìm từ thông trên một mét cáp qua một dải từ dây đến ống, trong một mặt phẳng chứa trục. (d) Vì sao cáp không làm quay một la bàn đặt bên cạnh, trong khi một dây dẫn đơn mang cùng dòng điện thì có?
:::

## Không có từ tích, dữ liệu và tính toán

::: exercise exr:ith-magnet-end {level=2 kind=context}
Một nam châm hình trụ bán kính $a = \qty{5.0}{mm}$ có từ trường khoảng \qty{0.40}{T} bên trong, dọc theo trục từ S đến N. Một mặt cầu bao quanh đầu bắc cắt ngang nam châm ở giữa (@fig:ith-exr-magnet-end). (a) Các đường sức rời mặt cầu qua phần nằm bên ngoài nam châm. Tìm từ thông đó, và cho biết các đường sức đi vào trở lại ở đâu. (b) Một mô hình có một từ tích ở mỗi đầu, giống như một lưỡng cực điện, cho trường bên trong hướng từ N sang S. Mô hình đó cho từ thông ra khỏi mặt cầu bằng bao nhiêu? Phép đo nào phân biệt được hai mô hình? (c) Một điện thoại được mang đi trên phần mặt cầu bên ngoài nam châm tìm được \qty{3.1e-5}{Wb} đi ra. Điều này có chứng tỏ có một từ tích không?
:::

::: figure fig:ith-exr-magnet-end {fig=f3-08-exr-magnet-end width=0.7}
Một nam châm hình trụ với các đường sức rời đầu N, vòng ra bên ngoài và đi vào đầu S; bên trong, chúng chạy từ S đến N. Một mặt cầu nét đứt bao quanh đầu bắc cắt ngang nam châm ở giữa. Từ thông \qty{3.14e-5}{Wb} đi vào mặt cầu qua mặt cắt, bên trong nam châm (màu nhấn), và đi ra qua phần còn lại.
:::

::: exercise exr:ith-wmm-hemisphere {level=2 kind=data}
Tệp `br-sphere.csv` của `wmm2025` cho $B_r$ và diện tích các ô trên mặt cầu $r = a = \qty{6371.2}{km}$, với các ô 5 độ. (a) Cộng $B_r\,\Delta A$ trên nửa bắc và trên nửa nam. (b) Mô hình chỉ đúng ở bên ngoài Trái Đất. Chứng tỏ rằng thông lượng phía bắc xác định thông lượng qua đĩa xích đạo, đĩa này đi qua nhân. Bạn giả thiết điều gì? (c) Tại $r = a$, các số hạng bậc $n$ và cấp 0 cho $B_r = (n + 1)\,g_n^0\,P_n(\cos\theta)$, với $P_1(\mu) = \mu$ và $P_3(\mu) = (5\mu^3 - 3\mu)/2$. Chứng tỏ rằng cấp $m \ne 0$ và $n$ chẵn không cho thông lượng nào qua nửa bắc. Tìm thông lượng từ $n = 1$ và 3, với $g_1^0 = \qty{-29351.8}{nT}$ và $g_3^0 = \qty{1361.0}{nT}$ lấy từ `wmm2025-coefficients.csv`. (d) Các ô có $B_r > 0$ cho \qty{7.855e9}{Wb} đi ra (@ex:ith-earth-flux). Vì sao giá trị này lớn hơn độ lớn của thông lượng phía nam?
:::

## Bài thực hành hộp nam châm

::: exercise exr:ith-lab-earth {level=1 kind=estimation}
Trong @lab:ith-magnet-box, từ trường của Trái Đất là \qty{50}{\mu T}, hướng 60° dưới phương nằm ngang, và mỗi mặt có diện tích \qty{0.01}{m^2}. (a) Giữ hộp đứng yên và mang điện thoại quanh nó, mặt lưng lần lượt áp lên từng mặt. Chứng tỏ rằng từ trường của Trái Đất thêm một từ thông vào mỗi mặt nhưng không thêm gì vào từ thông tổng. (b) Trong bài thực hành, hộp xoay dưới một điện thoại nằm phẳng ở trên. Nếu bỏ bước trừ nền, từ trường của Trái Đất thêm bao nhiêu vào mỗi mặt và vào từ thông tổng? So sánh với độ bất định \qty{0.061}{\mu Wb} của bài thực hành. (c) Thép trong một điện thoại làm nó đọc thừa \qty{5}{\mu T} dọc theo trục $z$ của nó. Điều này ảnh hưởng thế nào đến từ thông tổng khi đo theo cách của (a), và khi đo như trong bài thực hành? Bước nào của bài thực hành loại bỏ nó?
:::

::: exercise exr:ith-lab-touch {level=2 kind=derivation}
Dán nam châm của @lab:ith-magnet-box nằm phẳng ở phía trong của mặt đáy, trục của nó dọc theo pháp tuyến hướng ra ngoài. Mô hình hóa nó, một cách thô, như một lưỡng cực điểm $m = \qty{0.25}{A.m^2}$ ở độ sâu $d = \qty{6}{mm}$ dưới mặt ngoài của mặt đáy, với $\mu_0 = \const{mu_0}$. Trên mặt đáy, coi là một mặt phẳng với pháp tuyến hướng ra ngoài $\hat{\mathbf{z}}$, thành phần pháp tuyến của trường tại khoảng cách $s$ tính từ điểm ngay trên nam châm là
$$ B_z = \frac{\mu_0 m}{4\pi}\,\frac{2d^2 - s^2}{(s^2 + d^2)^{5/2}} . $$
(a) Chứng tỏ rằng từ thông đi ra qua đĩa bán kính $s$ quanh điểm đó là $\Phi(s) = \mu_0 m s^2/\bigl(2(s^2 + d^2)^{3/2}\bigr)$. (b) Tìm nơi $\Phi(s)$ lớn nhất, và giá trị của nó. Tìm trường tại tâm, và so sánh với thang đo của một điện thoại, vài nghìn micrôtesla. (c) Khi $s$ lớn, $\Phi(s)$ thay đổi thế nào? Vì sao từ thông tổng ra khỏi hộp vẫn bằng không, dù nam châm chạm vào một mặt? (d) Một lưới mịn cho \qty{9.57}{\mu Wb} qua ô \qty{2}{cm} nằm trên nam châm. Quy tắc điểm giữa cho gì, và điều đó nói gì về bài thực hành?
:::

::: exercise exr:ith-lab-grid {level=3 kind=computation}
Lấy mô hình của @lab:ith-magnet-box không có nhiễu và không có sai số vị trí: một lưỡng cực \qty{0.25}{A.m^2} tại $(1{,}5;\ 0{,}5;\ -1{,}0)$ cm tính từ tâm hộp, nghiêng 30° từ $+z$ về phía $+x$. Một lưới mịn cho \qty{-1.26275}{\mu Wb} qua hình vuông cạnh \qty{10}{cm} nằm ở \qty{4}{mm} bên ngoài mặt $-z$. (a) Với một chương trình, tìm từ thông này bằng quy tắc điểm giữa trên $n$ nhân $n$ ô, với $n = 5$, 10 và 20, và sai số của mỗi kết quả. Sai số giảm theo thừa số nào khi $n$ tăng gấp đôi? (b) Mỗi điểm lưới lệch \qty{2}{mm} theo mỗi hướng. Chứng tỏ rằng phần này của độ bất định giảm theo $1/n$, và tìm nó với $n = 10$ và 20 từ \qty{0.038}{\mu Wb} tại $n = 5$. (c) Bạn có thời gian cho 600 số đọc: 10 nhân 10 điểm trên mỗi mặt, hoặc 5 nhân 5 điểm đọc bốn lần, mỗi lần đặt lại điện thoại. Với các phần của từ thông tổng trong bảng của bài thực hành, lựa chọn nào làm độ bất định của từ thông tổng giảm một nửa?
:::

---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/exercises.md
source_hash: "391d3b61"
translator: agent
reviewed_by: ""
---

## Định lí Gauss và định luật Gauss

::: exercise exr:ith-box-sphere {level=1 kind=computation}
Trường $\mathbf{F} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$ được cho bằng các số thuần túy. (a) Tìm thông lượng của nó ra khỏi hộp $1 \le x \le 2$, $0 \le y \le 2$, $0 \le z \le 1$ theo từng mặt, rồi bằng định lí divergence. (b) Chứng tỏ rằng kết quả bằng divergence tại tâm của hộp nhân với thể tích của hộp. Vì sao điều này đúng với trường này, mà không đúng với mọi trường? (c) Không dùng tích phân mặt, tìm thông lượng ra khỏi mặt cầu bán kính 1 có tâm tại gốc, và ra khỏi mặt cầu bán kính 1 có tâm tại điểm $(1, 1, 1)$.
:::

::: exercise exr:ith-cone-volume {level=1 kind=derivation}
Dùng @eq:ith-volume. (a) Một hình nón hay một hình chóp có đỉnh tại gốc và một đáy phẳng có diện tích $A$ nằm trong một mặt phẳng cách đỉnh một khoảng $h$. Chứng tỏ rằng thể tích của nó là $V = Ah/3$, dù đáy có hình dạng thế nào. (b) Tìm thể tích của một hình lập phương cạnh $\ell$ có một góc tại gốc theo cùng cách đó. (c) Chứng tỏ rằng công thức cho cùng một thể tích dù gốc ở đâu. Kiểm tra điều đó trên một quả cầu bán kính $a$, trước hết với gốc ở tâm, rồi với gốc trên mặt cầu.
:::

::: exercise exr:ith-cloud-layer {level=1 kind=context}
Một đám mây dông chứa một lớp điện tích dương. Hãy mô hình hóa nó như một tấm phẳng có bề dày $2d$, với $d = \qty{500}{m}$ và mật độ điện tích đều $\rho_q = \qty{1.0}{nC/m^3}$, trải rộng theo cả hai phương nằm ngang. Bỏ qua mặt đất và các điện tích khác của đám mây. (a) Dùng một hộp cắt ngang lớp điện tích, và tính đối xứng, để tìm trường bên trong và bên ngoài lớp theo độ cao $z$ tính từ giữa lớp. (b) Tìm trường tại mép của lớp và tại $z = \qty{250}{m}$ (@fig:ith-exr-slab). (c) Kiểm tra trường bên trong bằng dạng vi phân của định luật Gauss. (d) Lớp điện tích thực có bề ngang khoảng \qty{5}{km}. Tìm điện tích của nó, và trường của nó tại \qty{20}{km}, nơi nó trông như một điểm. Mô hình một tấm rộng đúng ở đâu?
:::

::: figure fig:ith-exr-slab {fig=f3-08-exr-slab width=0.7}
Trường thẳng đứng $E_z$ của một lớp điện tích dày \qty{1}{km} với $\rho_q = \qty{1.0}{nC/m^3}$, theo độ cao $z$ tính từ giữa lớp. Bên trong lớp (tô xám), trường tăng theo một đường thẳng từ \qty{-5.65e4}{V/m} đến \qty{5.65e4}{V/m} (màu nhấn). Bên ngoài, trường không đổi. Chấm đánh dấu \qty{2.82e4}{V/m} tại $z = \qty{250}{m}$.
:::

::: exercise exr:ith-geiger {level=2 kind=context}
Một ống đếm Geiger là một ống kim loại bán kính $b = \qty{1.0}{cm}$ với một sợi dây mảnh bán kính $a = \qty{25}{µm}$ nằm trên trục, chứa đầy một chất khí. Sợi dây được giữ ở điện thế cao hơn ống $V_0 = \qty{500}{V}$, và các điện tích nằm trên bề mặt của hai kim loại. Gọi $\lambda$ là điện tích trên một đơn vị chiều dài của sợi dây. (a) Dùng định luật Gauss trên một hình trụ bán kính $s$ và chiều dài $\ell$ quanh trục để chứng tỏ rằng $E = \lambda/(2\pi\varepsilon_0 s)$ giữa sợi dây và ống, ở xa trục. Vì sao điện tích của ống không xuất hiện? (b) Hiệu điện thế là tích phân của $E$ từ $a$ đến $b$. Tìm $\lambda$, và trường tại bề mặt sợi dây và tại ống. (c) Giả sử rằng một electron chỉ gây ra một thác ion ở nơi $E > \qty{1.0e6}{V/m}$. Nó phải ở gần trục đến mức nào? Vì sao sợi dây mảnh?
:::

::: exercise exr:ith-shell-hole {level=3 kind=derivation}
Một vỏ cầu mỏng bán kính $R = \qty{0.15}{m}$ mang điện tích $Q = \qty{10}{nC}$, phân bố đều. Một lỗ tròn nhỏ bán kính $b = \qty{1.0}{cm}$ được khoét trên vỏ, và điện tích của mẩu bị khoét được lấy đi (@fig:ith-exr-shell-hole). (a) Định luật Gauss trên một mặt cầu bên trong vỏ, có tâm tại tâm của vỏ, vẫn cho thông lượng bằng không. Chứng tỏ rằng dù vậy trường bên trong không bằng không, và cho biết bước nào của lập luận cho vỏ nguyên vẹn không còn đúng. (b) Tìm trường tại tâm của vỏ, độ lớn và hướng của nó. (c) Tìm trường tại tâm của lỗ, và so sánh nó với trường ngay bên ngoài vỏ nguyên vẹn.
:::

::: figure fig:ith-exr-shell-hole {fig=f3-08-exr-shell-hole width=0.6}
Một mặt cắt qua một vỏ tích điện bán kính \qty{0.15}{m} với một lỗ ở đỉnh (vẽ lớn hơn bán kính \qty{1.0}{cm} của nó). Trường tại tâm là \qty{4.44}{V/m}, hướng về phía lỗ (mũi tên màu nhấn). Trường trong lỗ là \qty{1997}{V/m}, hướng ra ngoài, bằng một nửa của \qty{3994}{V/m} ngay bên ngoài vỏ nguyên vẹn.
:::

::: exercise exr:ith-core-planet {level=3 kind=derivation}
Hãy mô hình hóa Trái Đất như một nhân bán kính $r_c = \qty{3.48e6}{m}$ với khối lượng riêng đều $\rho_c$, nằm trong một lớp manti có khối lượng riêng đều $\rho_m$. Nhân có khối lượng $M_c = \qty{1.940e24}{kg}$ của PREM, như trong @ex:ith-earth-gravity. Toàn bộ Trái Đất có $GM = \const{GM_E}$ và bán kính $R = \const{R_E_mean}$, với $G = \const{G}$. (a) Tìm $\rho_c$ và $\rho_m$. (b) Chứng tỏ từ định luật Gauss cho trọng trường rằng $\mathrm{d}g/\mathrm{d}r = 4\pi G(\rho - \tfrac23\bar\rho)$, với $\rho$ là khối lượng riêng tại bán kính $r$ và $\bar\rho$ là khối lượng riêng trung bình bên trong bán kính đó. (c) Ngay phía trên nhân, $g$ tăng hay giảm? Tìm bán kính tại đó $g$ nhỏ nhất trong lớp manti, và giá trị của nó ở đó (@fig:ith-exr-two-layer). (d) So sánh với đường cong của PREM trong @fig:ith-earth-gravity. Mô hình bỏ qua điều gì?
:::

::: figure fig:ith-exr-two-layer {fig=f3-08-exr-two-layer width=0.8}
Gia tốc trọng trường bên trong một Trái Đất mô hình gồm hai lớp đồng chất, theo khoảng cách tới tâm (màu nhấn). Nó tăng theo một đường thẳng đến \qty{10.69}{m/s^2} tại nhân, ở \qty{3480}{km}. Nó giảm xuống \qty{9.30}{m/s^2} tại \qty{4987}{km} và tăng lên \qty{9.82}{m/s^2} tại bề mặt. Đường nét đứt là một Trái Đất đồng chất.
:::

::: exercise exr:ith-earth-charge {level=1 kind=estimation}
Khi trời đẹp, không khí gần mặt đất có một điện trường khoảng \qty{100}{V/m}, hướng xuống. (a) Coi Trái Đất là một quả cầu bán kính \const{R_E_mean} với trường này ở khắp bề mặt, và tìm điện tích của Trái Đất. (b) Ở độ cao \qty{10}{km}, trường khoảng \qty{5}{V/m}. Có bao nhiêu điện tích trong không khí dưới độ cao đó, và mật độ trung bình của nó là bao nhiêu? (c) Khi trời đẹp, một mật độ dòng điện khoảng \qty{2}{pA/m^2} chạy xuống qua không khí ở khắp nơi. Tìm toàn bộ dòng điện, và thời gian mà nó cần để đưa điện tích của Trái Đất về không. Câu trả lời của bạn cho biết điều gì?
:::

## Tính liên tục

::: exercise exr:ith-blood {level=1 kind=estimation}
Tim bơm máu vào động mạch chủ, có bán kính khoảng \qty{1.2}{cm}, với tốc độ trung bình khoảng \qty{0.20}{m/s}. Trong các mao mạch, những mạch máu hẹp nhất, có bán kính khoảng \qty{4}{µm}, máu chuyển động với tốc độ khoảng \qty{0.5}{mm/s}. (a) Tìm thể tích máu mà tim bơm mỗi giây và mỗi phút. (b) Coi tất cả các mao mạch gộp lại như một ống, và dùng phương trình liên tục cho một chất lỏng để tìm tổng tiết diện của chúng. Có bao nhiêu mao mạch? (c) Một mao mạch dài khoảng \qty{1}{mm}. Có bao nhiêu máu trong các mao mạch tại một thời điểm? Bạn đã đưa ra những giả thiết nào?
:::

::: exercise exr:ith-traffic {level=2 kind=context}
Trên một con đường có một làn xe, gọi $n$ là số xe trên một kilômét và $j = nv$ là số xe trong một giờ đi qua một điểm. (a) Lấy đoạn đường giữa $x$ và $x + \Delta x$ làm miền, và chứng tỏ rằng $\partial n/\partial t + \partial j/\partial x = 0$ ở nơi không có xe nào nhập vào hay rời khỏi đường. (b) Các xe chạy với tốc độ \qty{90}{km/h}, với 20 xe trên một kilômét. Rồi một tai nạn ở phía trước \qty{0.50}{km} chỉ cho 1200 xe mỗi giờ đi qua, trong khi vẫn có 1800 xe mỗi giờ đi tới. Có bao nhiêu xe được thêm vào đoạn đường trong \qty{6.0}{min}, và khi đó số xe trung bình trên một kilômét của đoạn đường là bao nhiêu? (c) Nếu 1200 xe mỗi giờ rời khỏi chỗ tắc với mật độ này, chúng chuyển động trong đó nhanh đến mức nào? (d) Định luật phải thay đổi thế nào tại một lối ra?
:::

::: exercise exr:ith-capacitor {level=2 kind=derivation}
Hai bản vuông có diện tích $A = \qty{0.010}{m^2}$ đối diện nhau, cách nhau một khoảng $d = \qty{1.0}{mm}$. Từ $t = 0$, dòng điện $I = I_0 e^{-t/\tau}$, với $I_0 = \qty{8.0}{nA}$ và $\tau = \qty{0.10}{s}$, chạy vào một bản, và cùng dòng điện đó rời khỏi bản kia. (a) Dùng một mặt kín bao quanh bản thứ nhất để tìm điện tích $Q(t)$ của nó, giá trị của nó tại $t = \tau$ và giá trị cuối cùng của nó. (b) Dùng định luật Gauss trên một hộp dẹt có một mặt trong kim loại của bản và một mặt trong khe để chứng tỏ rằng $E = Q/(\varepsilon_0 A)$ giữa hai bản. Cho biết bạn giả thiết điều gì. Tìm trường cuối cùng và hiệu điện thế $Ed$. (c) Chứng tỏ rằng $\varepsilon_0 A\,\partial E/\partial t = I$ tại mọi thời điểm, và tìm $\partial E/\partial t$ tại $t = 0$. Điều này giải quyết thế nào câu đố về hai mặt ở cuối @sec:ith-faraday-ampere?
:::

## Green, Stokes, Faraday và Ampère

::: exercise exr:ith-square-circulation {level=1 kind=computation}
Trường $\mathbf{F} = xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ được cho bằng các số thuần túy. (a) Tìm lưu số của nó theo chiều ngược chiều kim đồng hồ quanh hình vuông đơn vị $0 \le x, y \le 1$, theo từng cạnh, rồi bằng định lí Green. (b) Chứng tỏ rằng một hình vuông cạnh $\ell$, với các cạnh dọc theo các trục và tâm tại $(x_0, y_0)$, có lưu số $x_0\ell^2$. (c) Trên trục $x$, trường là $x^2\,\hat{\mathbf{y}}$, và các đường sức của nó là các đường thẳng. Vì sao dù vậy một bánh xe cánh gạt nhỏ ở đó vẫn quay, và quay theo chiều nào?
:::

::: exercise exr:ith-field-area {level=2 kind=computation}
Bạn đi bộ vòng quanh một thửa ruộng với một điện thoại ghi lại vị trí của bạn, tính bằng mét về phía đông và về phía bắc của cổng: $(0, 0)$, $(60, 0)$, $(80, 40)$, $(30, 70)$ và $(-10, 40)$, rồi trở về cổng, theo các cạnh thẳng (@fig:ith-exr-field-polygon). (a) Chứng tỏ từ @eq:ith-area rằng một cạnh thẳng từ $(x_1, y_1)$ đến $(x_2, y_2)$ đóng góp $\tfrac12(x_1 y_2 - x_2 y_1)$, sao cho một đa giác có các đỉnh $(x_i, y_i)$ theo thứ tự có diện tích $A = \tfrac12 \sum_i (x_i y_{i+1} - x_{i+1} y_i)$. (b) Tìm diện tích của thửa ruộng. (c) Tổng cho kết quả gì nếu bạn đi vòng theo chiều ngược lại? (d) Điện thoại đặt đỉnh $(80, 40)$ lệch quá về phía đông \qty{3}{m}. Diện tích thay đổi bao nhiêu? Những sai số nào của một đỉnh quan trọng nhất?
:::

::: figure fig:ith-exr-field-polygon {fig=f3-08-exr-field-polygon width=0.6}
Một thửa ruộng được đi vòng từ cổng tại $(0, 0)$ qua các đỉnh $(60, 0)$, $(80, 40)$, $(30, 70)$ và $(-10, 40)$, tính bằng mét, theo chiều ngược chiều kim đồng hồ (các mũi tên). Diện tích của nó là \qty{4350}{m^2}. Đỉnh $(80, 40)$ dời về phía đông \qty{3}{m} (vòng tròn rỗng, các cạnh nét đứt) thêm vào một dải mỏng \qty{105}{m^2} (màu nhấn).
:::

::: exercise exr:ith-vortex {level=2 kind=derivation}
Trường $\mathbf{F} = (-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, bằng các số thuần túy, xác định ở mọi nơi trừ tại gốc. (a) Chứng tỏ rằng rôta của nó bằng không ở mọi nơi mà nó xác định. (b) Tìm lưu số của nó theo chiều ngược chiều kim đồng hồ quanh hình vuông có các đỉnh $(\pm 1, \pm 1)$, theo từng cạnh. (c) Làm tương tự với hình vuông $2 \le x \le 3$, $0 \le y \le 1$, và kiểm tra kết quả bằng định lí Green. (d) Áp dụng định lí Green cho miền nằm giữa hình vuông của (b) và một đường tròn nhỏ quanh gốc. Giải thích vì sao mọi vòng đi một lần quanh gốc đều cho cùng một lưu số (@fig:ith-exr-vortex-loops).
:::

::: figure fig:ith-exr-vortex-loops {fig=f3-08-exr-vortex-loops width=0.7}
Các mũi tên của trường $(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, chúng xoay quanh gốc và dài ra khi tới gần gốc. Hình vuông có các đỉnh $(\pm 1, \pm 1)$ chứa gốc và có lưu số $2\pi$ (màu nhấn), cũng như đường tròn nét đứt bán kính 0,4 bên trong nó. Hình vuông $2 \le x \le 3$, $0 \le y \le 1$ không chứa gốc và có lưu số 0.
:::

::: exercise exr:ith-bowl {level=2 kind=computation}
Trường $\mathbf{F} = -y^3\,\hat{\mathbf{x}} + x^3\,\hat{\mathbf{y}}$ được cho bằng các số thuần túy. Đường tròn đơn vị trong mặt phẳng $z = 0$ là biên của đĩa đơn vị và của nửa trên của mặt cầu đơn vị, tức là cái bát. (a) Tìm lưu số quanh đường tròn, ngược chiều kim đồng hồ khi nhìn từ phía $+z$. (b) Tìm rôta, và thông lượng của nó đi lên qua đĩa. (c) Tìm thông lượng của nó đi ra qua cái bát, trong tọa độ cầu. (d) Thêm số hạng $xz\,\hat{\mathbf{y}}$ vào trường. Chứng tỏ rằng lưu số và thông lượng qua đĩa không thay đổi. Chứng tỏ rằng thông lượng qua cái bát cũng không thay đổi, dù rôta trên cái bát thay đổi.
:::

::: exercise exr:ith-coax {level=2 kind=computation}
Một cáp đồng trục có một dây trong bán kính $a = \qty{0.50}{mm}$ và một ống ngoài mỏng bán kính $b = \qty{2.3}{mm}$. Dòng điện $I = \qty{2.0}{A}$ chạy dọc theo dây, phân bố đều trên tiết diện của nó, và chạy ngược lại dọc theo ống. (a) Dùng định luật Ampère trên các đường tròn quanh trục để tìm trường $B$ tại khoảng cách $s$ tính từ trục, bên trong dây, giữa dây và ống, và bên ngoài. (b) Tìm $B$ tại $s = a/2$, $a$ và $b$, và so sánh với từ trường của Trái Đất, khoảng \qty{5e-5}{T} (@fig:ith-exr-coax). (c) Tìm từ thông trên một mét cáp qua một dải đi từ dây đến ống, trong một mặt phẳng chứa trục. (d) Vì sao cáp không làm quay một la bàn đặt bên cạnh, trong khi một dây dẫn đơn mang cùng dòng điện thì có?
:::

::: figure fig:ith-exr-coax {fig=f3-08-exr-coax width=0.8}
(a) Một mặt cắt qua một cáp đồng trục. Dây bán kính \qty{0.50}{mm} mang \qty{2.0}{A} hướng ra khỏi trang, và ống bán kính \qty{2.3}{mm} mang dòng điện đó trở lại. Một đường tròn nét đứt của định luật Ampère nằm giữa chúng. (b) Trường theo khoảng cách tới trục. Nó tăng theo một đường thẳng đến \qty{8.0e-4}{T} tại bề mặt của dây, giảm theo $1/s$ xuống \qty{1.74e-4}{T} tại ống (màu nhấn), và bằng không ở bên ngoài.
:::

## Không có từ tích, dữ liệu và tính toán

::: exercise exr:ith-magnet-end {level=2 kind=context}
Một nam châm có dạng một hình trụ bán kính $a = \qty{5.0}{mm}$. Bên trong nó, trường khoảng $B = \qty{0.40}{T}$, dọc theo trục, từ đầu nam đến đầu bắc. Lấy một mặt cầu chỉ bao quanh đầu bắc, sao cho mặt cầu cắt ngang nam châm ở giữa (@fig:ith-exr-magnet-end). (a) Các đường sức rời mặt cầu qua phần nằm bên ngoài nam châm. Tìm thông lượng đi ra qua phần đó, và cho biết các đường sức đi vào trở lại ở đâu. (b) Một mô hình có một từ tích ở mỗi đầu, giống như một lưỡng cực điện, cho một trường bên trong nam châm hướng từ bắc sang nam. Mô hình đó sẽ cho thông lượng ra khỏi mặt cầu bằng bao nhiêu? Phép đo nào quyết định giữa hai mô hình? (c) Một điện thoại được mang đi trên phần mặt cầu bên ngoài nam châm tìm được thông lượng \qty{3.1e-5}{Wb}, đi ra khỏi mặt cầu. Điều này có chứng tỏ có một từ tích không?
:::

::: figure fig:ith-exr-magnet-end {fig=f3-08-exr-magnet-end width=0.7}
Một nam châm hình trụ (các đầu S và N) với các đường sức rời đầu bắc, vòng ra bên ngoài và đi vào đầu nam. Bên trong nam châm, chúng chạy từ S đến N. Một mặt cầu (nét đứt) bao quanh đầu bắc cắt ngang nam châm ở giữa. Thông lượng \qty{3.14e-5}{Wb} đi vào mặt cầu qua mặt cắt, bên trong nam châm (màu nhấn), và đi ra qua phần còn lại của mặt cầu.
:::

::: exercise exr:ith-wmm-hemisphere {level=2 kind=data}
Tệp `br-sphere.csv` của bộ dữ liệu `wmm2025` cho $B_r$ trên mặt cầu bán kính $a = \qty{6371.2}{km}$, trên các ô 5 độ, cùng với diện tích của chúng. (a) Cộng $B_r\,\Delta A$ trên các ô của nửa bắc và trên các ô của nửa nam. (b) Mô hình chỉ đúng ở bên ngoài Trái Đất. Chứng tỏ rằng thông lượng phía bắc xác định thông lượng qua đĩa xích đạo, đĩa này đi qua nhân, và cho biết bạn giả thiết điều gì. (c) Các số hạng bậc $n$ và cấp 0 của mô hình cho $B_r = (n + 1)\,g_n^0\,P_n(\cos\theta)$ tại $r = a$, với $P_1(\mu) = \mu$ và $P_3(\mu) = (5\mu^3 - 3\mu)/2$. Chứng tỏ rằng các số hạng cấp $m \ne 0$ và các số hạng có $n$ chẵn không cho thông lượng nào qua nửa bắc. Tìm thông lượng từ $n = 1$ và $n = 3$, với $g_1^0 = \qty{-29351.8}{nT}$ và $g_3^0 = \qty{1361.0}{nT}$ lấy từ tệp `wmm2025-coefficients.csv`. (d) Các ô có $B_r > 0$ cho thông lượng \qty{7.855e9}{Wb} đi ra (@ex:ith-earth-flux). Vì sao giá trị này lớn hơn độ lớn của thông lượng qua nửa nam?
:::

::: exercise exr:ith-go-cube {level=2 kind=computation}
Viết một chương trình tìm thông lượng của một trường ra khỏi hình lập phương $-1 \le x, y, z \le 1$ theo ba cách, với $n$ phần dọc theo mỗi cạnh. (i) Cắt mỗi mặt thành $n \times n$ hình vuông, lấy giá trị tại tâm của chúng. (ii) Cộng các thông lượng ra khỏi $n^3$ hình lập phương nhỏ, mỗi hình có sáu mặt lấy giá trị tại tâm của chúng. (iii) Cộng $(\nabla\cdot\mathbf{F})\,\Delta V$ tại tâm của các hình lập phương nhỏ. (a) Với trường $(x^3, y^3, z^3)$, tính ba tổng với $n = 2$, 8 và 32. Chứng tỏ rằng (i) và (ii) khớp nhau đến sai số làm tròn với mọi $n$, và giải thích vì sao. (b) Sai số của (iii) giảm theo $n$ như thế nào? (c) Với trường $(\mathbf{r} - \mathbf{p})/\lvert\mathbf{r} - \mathbf{p}\rvert^3$ của một điện tích điểm tại $\mathbf{p} = (0{,}13;\ 0{,}21;\ 0{,}37)$, tính (i) với $n = 4$, 16 và 64, và so sánh với $4\pi$ (@fig:ith-exr-go-cube). (iii) cho kết quả gì, và điều kiện nào của @thm:ith-divergence không được thỏa mãn?
:::

::: figure fig:ith-exr-go-cube {fig=f3-08-exr-go-cube width=0.8}
Sai số của hai tổng trên hình lập phương theo số phần $n$ dọc theo một cạnh, từ 2 đến 64, trên các trục logarit. Tổng của divergence của $(x^3, y^3, z^3)$ hụt so với 24 một lượng $24/n^2$, từ 6 đến $5{,}9 \times 10^{-3}$ (các chấm). Thông lượng của một điện tích điểm qua các mặt lệch khỏi $4\pi$ 0,564 tại $n = 2$ và $7{,}6 \times 10^{-4}$ tại $n = 64$ (các hình vuông màu nhấn). Cả hai đều theo độ dốc nét đứt của $1/n^2$.
:::

## Bài thực hành hộp nam châm

::: exercise exr:ith-lab-earth {level=1 kind=estimation}
Từ trường của Trái Đất trong @lab:ith-magnet-box có độ lớn \qty{50}{\mu T} và hướng xuống 60° dưới phương nằm ngang, và mỗi mặt của hộp có diện tích \qty{0.01}{m^2}. (a) Giữ hộp đứng yên và mang điện thoại quanh nó, với mặt lưng của điện thoại lần lượt áp lên từng mặt. Chứng tỏ rằng từ trường của Trái Đất cộng thêm một từ thông vào mỗi mặt nhưng không thêm gì vào từ thông tổng. (b) Trong bài thực hành, hộp xoay và điện thoại nằm phẳng ở trên. Từ trường của Trái Đất cộng thêm bao nhiêu từ thông vào mỗi mặt, và vào từ thông tổng, nếu bạn không trừ nền? So sánh với độ bất định \qty{0.061}{\mu Wb} của bài thực hành. (c) Một điện thoại đọc thừa \qty{5}{\mu T} dọc theo trục $z$ của nó, do một mẩu thép bên trong nó. Điều này làm gì với từ thông tổng theo cách của (a), và theo cách của bài thực hành? Bước nào của bài thực hành loại bỏ nó?
:::

::: exercise exr:ith-lab-touch {level=2 kind=derivation}
Bạn dán nam châm của @lab:ith-magnet-box nằm phẳng ở phía trong của mặt đáy, với trục của nó dọc theo pháp tuyến hướng ra ngoài. Mô hình hóa nó như một lưỡng cực điểm có mômen $m = \qty{0.25}{A.m^2}$ ở độ sâu $d = \qty{6}{mm}$ dưới mặt ngoài của mặt đáy; ở gần như vậy, đây là một mô hình thô. Dùng $\mu_0 = \const{mu_0}$. Coi mặt đáy là một mặt phẳng, với pháp tuyến $\hat{\mathbf{z}}$ hướng ra khỏi hộp. Tại khoảng cách $s$ tính từ điểm nằm ngay trên nam châm, thành phần pháp tuyến của trường trên mặt phẳng là
$$ B_z = \frac{\mu_0 m}{4\pi}\,\frac{2d^2 - s^2}{(s^2 + d^2)^{5/2}} . $$
(a) Chứng tỏ rằng từ thông đi ra qua đĩa bán kính $s$ quanh điểm đó là $\Phi(s) = \mu_0 m s^2/\bigl(2(s^2 + d^2)^{3/2}\bigr)$. (b) Tìm bán kính tại đó $\Phi(s)$ lớn nhất, và giá trị lớn nhất đó. Tìm trường tại tâm của đĩa, và so sánh nó với thang đo của một điện thoại, vài nghìn micrôtesla. (c) Khi $s$ lớn, $\Phi(s)$ thay đổi thế nào? Vì sao từ thông tổng ra khỏi hộp vẫn bằng không, dù nam châm chạm vào một mặt? (d) Một lưới mịn cho từ thông \qty{9.57}{\mu Wb} qua ô \qty{2}{cm} nằm trên nam châm. Quy tắc điểm giữa cho gì với ô này, và điều đó nói gì về bài thực hành?
:::

::: exercise exr:ith-lab-grid {level=3 kind=computation}
Lấy mô hình của @lab:ith-magnet-box không có nhiễu và không có sai số vị trí. Một lưỡng cực \qty{0.25}{A.m^2}, nghiêng 30° từ $+z$ về phía $+x$, nằm tại $(1{,}5;\ 0{,}5;\ -1{,}0)$ cm tính từ tâm hộp. Lấy hình vuông cạnh \qty{10}{cm} nằm ở \qty{4}{mm} bên ngoài mặt $-z$; một lưới mịn cho từ thông qua nó là \qty{-1.26275}{\mu Wb}. (a) Viết một chương trình tìm từ thông bằng quy tắc điểm giữa trên $n$ nhân $n$ ô, với $n = 5$, 10 và 20, và sai số của mỗi kết quả. Sai số giảm theo thừa số nào mỗi khi $n$ tăng gấp đôi? (b) Mỗi điểm lưới có một sai số vị trí \qty{2}{mm} theo mỗi hướng. Chứng tỏ rằng phần của độ bất định đến từ sai số đó giảm theo $1/n$, và tìm nó với $n = 10$ và 20 từ \qty{0.038}{\mu Wb} tại $n = 5$. (c) Bạn có thời gian cho 600 số đọc. So sánh một lưới 10 nhân 10 điểm trên mỗi mặt với lưới 5 nhân 5 điểm đọc bốn lần, mỗi lần đặt lại điện thoại. Dùng các phần của từ thông tổng trong bảng của bài thực hành. Lựa chọn nào làm độ bất định của từ thông tổng giảm một nửa?
:::

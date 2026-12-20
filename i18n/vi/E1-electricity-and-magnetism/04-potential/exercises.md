---
title: Bài tập
source: content/E1-electricity-and-magnetism/04-potential/exercises.md
source_hash: "0cfcc8a3"
translator: agent
reviewed_by: ""
---

Lấy $k = \qty{8.99e9}{N m^2/C^2}$ và các hằng số ở cuối sách. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Công và thế năng

::: exercise exr:pot-square {level=1 kind=computation}
Bốn điện tích, mỗi điện tích $q = \qty{2.0}{nC}$, nằm ở bốn đỉnh của một hình vuông cạnh $a = \qty{10}{cm}$, như @fig:pot-exr-square cho thấy. (a) Tìm điện thế tại tâm $O$ của hình vuông. (b) Bạn phải thực hiện một công bằng bao nhiêu để đưa thật chậm một điện tích $q_0 = \qty{1.0}{nC}$ từ rất xa tới $O$? (c) Trong cùng quá trình đó, lực điện của bốn điện tích sinh công bao nhiêu trên $q_0$?
:::

::: figure fig:pot-exr-square {fig=e1-04-exr-square width=0.45}
Bốn điện tích bằng nhau ở bốn đỉnh của một hình vuông, và tâm $O$ của nó (@exr:pot-square).
:::

::: exercise exr:pot-alpha {level=2 kind=computation}
Năm 1911 Rutherford giải thích vì sao các hạt alpha bị bật ngược lại từ một lá vàng mỏng. Một hạt alpha (điện tích $2e$) có động năng $K_0 = \qty{5.0}{MeV}$ chuyển động thẳng về phía một hạt nhân vàng (điện tích $79e$). Coi hạt nhân là một điện tích điểm đứng yên. @fig:pot-exr-alpha vẽ các năng lượng. (a) Hạt alpha dừng lại và quay ngược ở khoảng cách $r_\text{min}$ bằng bao nhiêu? (b) Bán kính của hạt nhân vàng vào khoảng $\qty{7}{fm}$. Hạt alpha có chạm vào hạt nhân không?
:::

::: figure fig:pot-exr-alpha {fig=e1-04-exr-alpha width=0.7}
Thế năng $U(r)$ của một hạt alpha ở gần một hạt nhân vàng, và năng lượng toàn phần $K_0$ của nó (@exr:pot-alpha). Hạt quay ngược tại $r_\text{min}$, nơi $U = K_0$.
:::

::: exercise exr:pot-loop {level=3 kind=derivation}
Một điện trường trong mặt phẳng có các thành phần $E_x = -E_0 y/a$ và $E_y = E_0 x/a$, với $E_0$ và $a$ là các hằng số. (a) Tìm công mà điện trường này sinh ra trên một điện tích $q$ đi hết một vòng quanh một hình vuông cạnh $L$ có tâm ở gốc toạ độ, theo chiều ngược chiều kim đồng hồ. (b) Điện trường này có thể là điện trường của các điện tích đứng yên không? Dùng @eq:pot-loop. (c) Chương 10 chỉ ra một cách tạo ra điện trường như thế. Ở đó, cái gì thay đổi theo thời gian?
:::

## Điện thế

::: exercise exr:pot-aa-cell {level=1 kind=context}
Một pin AA ghi $\qty{1.5}{V}$, và nhà sản xuất nói rằng nó có thể cung cấp $\qty{2500}{mA h}$ (miliampe giờ) trước khi hết. Một ampe giờ là điện lượng $\qty{3600}{C}$. (a) Trong suốt thời gian sử dụng, pin đưa bao nhiêu điện tích đi qua mạch? (b) Nó cung cấp bao nhiêu năng lượng? (c) Điện tích ấy ứng với bao nhiêu electron? (d) Năng lượng này nâng được một vật khối lượng $\qty{1.0}{kg}$ lên độ cao bao nhiêu?
:::

::: exercise exr:pot-xray {level=1 kind=context}
Một ống tia X nha khoa tăng tốc các electron từ trạng thái nghỉ qua hiệu điện thế $\qty{70}{kV}$. (a) Động năng của một electron khi tới anốt là bao nhiêu, tính bằng keV và bằng jun? (b) So sánh nó với năng lượng nghỉ của electron, $m_e c^2 = \qty{511}{keV}$. (c) Công thức $K = \tfrac12 m v^2$ cho tốc độ bao nhiêu? Công thức này có đủ tốt ở đây không?
:::

::: exercise exr:pot-zero-points {level=2 kind=computation}
Một điện tích $+3q$ đặt ở gốc toạ độ, và một điện tích $-q$ đặt tại $x = \qty{40}{cm}$. (a) Tìm hai điểm trên trục $x$ tại đó $V = 0$. (b) Chứng tỏ rằng mọi điểm của mặt phẳng tại đó $V = 0$ nằm trên một đường tròn, và tìm tâm và bán kính của nó. (c) Tại điểm của câu (a) nằm giữa hai điện tích, điện trường có bằng không không?
:::

::: exercise exr:pot-dipole-field {level=2 kind=derivation}
Đặt một lưỡng cực $\mathbf{p} = p\,\hat{\mathbf{z}}$ ở gốc toạ độ. Ở xa, điện thế của nó là $V = kpz/r^3$, tức là @eq:pot-dipole với $\cos\theta = z/r$. Dùng @eq:pot-gradient để tìm điện trường (a) trên trục $z$ và (b) trong mặt phẳng $z = 0$. So sánh kết quả với @eq:efl-dipole-axis và @eq:efl-dipole-bisector của Chương 2.
:::

## Mặt đẳng thế và điện trường

::: exercise exr:pot-rank-map {level=1 kind=context}
@fig:pot-exr-rank-map là bản đồ các đường đẳng thế của hai điện tích do máy tính vẽ, cứ $\qty{200}{V}$ một đường, trên một lưới ô $\qty{1}{cm}$. (a) Đường đẳng thế $V = 0$ khép kín quanh một điện tích. Điện tích nào có độ lớn lớn hơn? (b) Xếp các điểm $A$, $B$, $C$ và $D$ theo độ lớn của điện trường, từ lớn nhất. (c) Tại $A$ điện trường hướng về phía nào? (d) Trên đường thẳng qua hai điện tích, các đường đẳng thế $\qty{800}{V}$ và $\qty{400}{V}$ nằm ở hai bên của $B$. Đọc khoảng cách giữa chúng trên bản đồ, và ước lượng điện trường tại $B$.
:::

::: figure fig:pot-exr-rank-map {fig=e1-04-exr-rank-map width=1}
Các đường đẳng thế của $+\qty{4.0}{nC}$ và $-\qty{2.0}{nC}$, cứ $\qty{200}{V}$ một đường, tính từ @eq:pot-superposition, với bốn điểm từ $A$ đến $D$ (@exr:pot-rank-map). Đường đẳng thế $V = 0$ được vẽ đậm hơn.
:::

::: exercise exr:pot-from-v {level=1 kind=computation}
Trong một miền không gian, điện thế là $V = a x^2 - b x y + c z$, với $a = \qty{5.0}{V/m^2}$, $b = \qty{3.0}{V/m^2}$ và $c = \qty{2.0}{V/m}$. Tìm điện trường tại điểm $(x, y, z) = (\qty{1.0}{m}, \qty{2.0}{m}, 0)$, và độ lớn của nó.
:::

::: exercise exr:pot-plates-proton {level=2 kind=computation}
Hai bản phẳng song song rộng đặt cách nhau $d = \qty{2.0}{cm}$, và hiệu điện thế giữa chúng là $\Delta V = \qty{500}{V}$. Một proton rời bản dương từ trạng thái nghỉ. (a) Tìm điện trường giữa hai bản. (b) Tìm tốc độ của proton khi nó tới bản âm. (c) Ở khoảng cách bao nhiêu tính từ bản dương thì động năng của nó bằng $\qty{200}{eV}$?
:::

## Điện tích phân bố liên tục

::: exercise exr:pot-ring-electron {level=1 kind=computation}
Một electron bắt đầu từ trạng thái nghỉ trên trục của vòng trong @ex:pot-ring, cách tâm của vòng $\qty{10}{cm}$. (a) Trên đường tới tâm, nó đi qua một hiệu điện thế bằng bao nhiêu? (b) Nó đi qua tâm với tốc độ bao nhiêu? (c) Nó lại dừng ở đâu, và sau đó nó làm gì?
:::

::: exercise exr:pot-disc-limits {level=2 kind=derivation}
Xuất phát từ điện thế trên trục của một đĩa, @eq:pot-disc. (a) Lấy $E_z = -\mathrm{d}V/\mathrm{d}z$ và chứng tỏ rằng nó cho @eq:efl-disc của Chương 2. (b) Chứng tỏ rằng $E_z$ tiến tới $\sigma/2\varepsilon_0$ khi $z \to 0$ và tới $kQ/z^2$ khi $z \to \infty$. (c) Khai triển $V$ theo lũy thừa của $R/z$ tới số hạng thứ hai, và chứng tỏ rằng $V \approx (kQ/z)\,(1 - R^2/4z^2)$. Dùng kết quả đó để giải thích con số 0,3 % trong @ex:pot-disc.
:::

::: exercise exr:pot-rod-axis {level=2 kind=computation}
Thanh trong @ex:efl-rod có chiều dài $L = \qty{20}{cm}$ và điện tích trên một đơn vị chiều dài $\lambda = \qty{5.0e-8}{C/m}$. (a) Dùng @eq:pot-continuous để tìm điện thế trên đường thẳng chứa thanh, ở khoảng cách $d$ phía ngoài một đầu thanh. (b) Kiểm tra kết quả bằng @eq:pot-rod. (c) Tìm $V$ và điện trường tại $d = \qty{5.0}{cm}$. (d) Chứng tỏ rằng $V \approx kQ/d$ khi $d \gg L$.
:::

::: exercise exr:pot-rod-ellipse {level=3 kind=derivation}
Đặt một thanh dài $L$, có điện tích $\lambda$ trên một đơn vị chiều dài, trên trục $x$ từ $-L/2$ tới $L/2$, và lấy một điểm P tại $(x, y)$. Gọi $r_1$ và $r_2$ là khoảng cách từ P tới hai đầu thanh tại $-L/2$ và $L/2$. (a) Dùng $\int \mathrm{d}u/\sqrt{u^2 + y^2} = \ln\left(u + \sqrt{u^2 + y^2}\right)$ để chứng tỏ rằng
$$ V = k\lambda\ln\frac{L/2 - x + r_2}{-L/2 - x + r_1} . $$
(b) Dùng $r_1^2 - r_2^2 = 2xL$ để chứng tỏ rằng biểu thức này bằng @eq:pot-rod. (c) Giải thích vì sao các mặt đẳng thế là những elip có tiêu điểm ở hai đầu thanh. (d) Chứng tỏ rằng $V \approx k\lambda L/r$ ở xa thanh.
:::

::: exercise exr:pot-geiger {level=2 kind=context}
Một ống đếm Geiger là một ống kim loại bán kính $b = \qty{1.0}{cm}$ chứa đầy khí, với một sợi dây mảnh bán kính $a = \qty{25}{\mu m}$ dọc theo trục. Dây được giữ ở điện thế cao hơn ống $\qty{1000}{V}$. (a) Dùng @eq:pot-line để tìm điện tích trên một đơn vị chiều dài của dây. (b) Tìm điện trường tại bề mặt dây và tại mặt trong của ống. (c) Một electron được giải phóng trong khí chỉ nhận đủ năng lượng để giải phóng thêm electron ở nơi điện trường mạnh. Lấy ngưỡng là $\qty{1e6}{V/m}$, cỡ giá trị cho các chất khí thường dùng trong ống đếm ở áp suất khí quyển [@knoll2000], và tìm miền này kéo dài tới bao xa tính từ trục. (d) Vì sao ống đếm dùng một sợi dây mảnh mà không dùng một thanh to?
:::

## Năng lượng của các điện tích và của điện trường

::: exercise exr:pot-three-in-line {level=1 kind=computation}
Các điện tích $\qty{+3.0}{nC}$, $\qty{-2.0}{nC}$ và $\qty{+1.0}{nC}$ nằm trên trục $x$ tại $x = 0$, $\qty{5.0}{cm}$ và $\qty{10}{cm}$. (a) Tìm năng lượng của hệ bằng @eq:pot-system-energy. (b) Kiểm tra lại bằng @eq:pot-half-sum. (c) Bạn phải thực hiện một công bằng bao nhiêu để đưa điện tích ở giữa ra rất xa, trong khi giữ cố định hai điện tích kia?
:::

::: exercise exr:pot-ion-chain {level=3 kind=derivation}
Một hàng dài các ion lần lượt có điện tích $+e$ và $-e$, mỗi ion cách ion bên cạnh một khoảng $a$. (a) Chứng tỏ rằng điện thế tại một ion do tất cả các ion khác gây ra là $V = \mp(2ke/a)\left(1 - \tfrac12 + \tfrac13 - \tfrac14 + \dots\right)$, với dấu trừ tại một ion dương. (b) Tổng trong ngoặc bằng $\ln 2$. Dùng @eq:pot-half-sum để tìm năng lượng của mỗi cặp ion. (c) Lấy $a = \qty{0.282}{nm}$, khoảng cách trong một tinh thể muối ăn, và cho kết quả theo electronvôn. (d) Với tinh thể muối ăn có dạng lập phương, cùng một tổng cho $1{,}748$ thay cho $2\ln 2$ [@kittel2005]. Tinh thể liên kết chặt hơn hay lỏng hơn hàng ion?
:::

::: exercise exr:pot-ball-inside-energy {level=2 kind=derivation}
Lấy một quả cầu tích điện đều bán kính $R$ và điện tích $Q$. (a) Lấy tích phân mật độ năng lượng $u_E$ của @eq:pot-energy-density trên phần bên trong quả cầu, và chứng tỏ rằng phần này bằng $kQ^2/(10R)$. (b) Lấy tích phân $u_E$ trên phần bên ngoài, và chứng tỏ rằng phần này bằng $kQ^2/(2R)$, năng lượng của một vỏ cầu. (c) Kiểm tra rằng tổng của chúng là @eq:pot-ball-energy. (d) Cho giá trị của hai phần với quả cầu trong @ex:pot-ball.
:::

::: exercise exr:pot-proton-energy {level=2 kind=computation}
CODATA cho bán kính điện tích của proton là $\qty{0.84075}{fm}$ [@mohr2025]. (a) Coi proton là một quả cầu tích điện đều có điện tích $e$ và bán kính này, và tìm năng lượng điện của nó theo MeV bằng @eq:pot-ball-energy. (b) Năng lượng này là bao nhiêu phần của năng lượng nghỉ của proton, $\qty{938.3}{MeV}$? (c) Neutron không có điện tích, nhưng năng lượng nghỉ của nó lớn hơn của proton $\qty{1.29}{MeV}$ [@mohr2025]. Điều đó cho bạn biết gì về các phần khác của năng lượng của hai hạt?
:::

::: exercise exr:pot-dome-spark {level=1 kind=context}
Một máy phát Van de Graaff có một quả cầu bán kính $R = \qty{0.15}{m}$ được tích điện tới $V = \qty{300}{kV}$. (a) Tìm điện tích trên quả cầu. (b) Tìm năng lượng mà nó giữ. (c) Tìm điện trường và mật độ năng lượng $u_E$ ngay bên ngoài quả cầu. (d) So sánh chúng với điện trường đánh thủng và mật độ năng lượng lớn nhất mà không khí giữ được, theo @est:pot-storm-energy. Bạn có thể tích điện cho quả cầu này tới $\qty{500}{kV}$ không?
:::

## Phương trình Laplace và phương pháp hồi phục

::: exercise exr:pot-laplace-check {level=1 kind=derivation}
(a) Dùng $\partial(1/r)/\partial x = -x/r^3$ từ @der:pot-point-field để chứng tỏ rằng $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5$. Cộng ba đạo hàm bậc hai, và chứng tỏ rằng $V = kQ/r$ thoả mãn phương trình Laplace, @eq:pot-laplace, ở mọi chỗ trừ tại $r = 0$. (b) Điện thế $V = x^2 - y^2$, với $x$ và $y$ tính bằng mét và $V$ tính bằng vôn, thoả mãn phương trình Laplace trong mặt phẳng. Kiểm tra @eq:pot-mean-value tại nút $(1; 1)$ với bước $h = 0{,}5$.
:::

::: exercise exr:pot-poisson-slab {level=2 kind=derivation}
Một bản phẳng rộng, $-a \le x \le a$, mang điện tích $\rho$ trên một đơn vị thể tích, phân bố đều. Điện thế chỉ phụ thuộc vào $x$, và ta đặt $V = 0$ tại $x = 0$. (a) Giải @eq:pot-poisson bên trong bản, và chứng tỏ rằng $V = -\rho x^2/(2\varepsilon_0)$. (b) Tìm điện trường bên trong từ @eq:pot-gradient. Kiểm tra nó bằng định luật Gauss với một hộp có các mặt tại $-x$ và $x$. (c) Lấy $\rho = \qty{1.0e-6}{C/m^3}$ và $a = \qty{1.0}{cm}$. Tìm $V$ và $E$ tại mặt $x = a$.
:::

::: exercise exr:pot-relax-two {level=2 kind=computation}
Một hộp vuông có $2 \times 2$ nút tự do bên trong. Cạnh trên của nó được giữ ở \qty{80}{V} và ba cạnh kia ở \qty{0}{V}. (a) Do đối xứng, hai nút trên có cùng một giá trị $a$ và hai nút dưới có cùng một giá trị $b$. Bắt đầu với \qty{0}{V} tại các nút tự do và làm hai lượt quét như trong @ex:pot-relax-hand. (b) Viết @eq:pot-mean-value cho một nút trên và cho một nút dưới, rồi giải tìm $a$ và $b$. (c) Kiểm tra kết quả bằng lập luận của @ex:pot-relax-hand: lần lượt đặt mỗi cạnh ở \qty{80}{V}, và cộng bốn giá trị của một nút.
:::

::: exercise exr:pot-earnshaw {level=3 kind=derivation}
Tám điện tích dương bằng nhau nằm ở các đỉnh của một hình lập phương. Một điện tích thử dương nhỏ nằm ở tâm, nơi điện trường bằng không. (a) Điện tích thử có ở cân bằng bền không? Dùng giá trị trung bình của điện thế trên một mặt cầu nhỏ quanh tâm. (b) Chứng tỏ bằng định luật Gauss rằng không có điểm nào trong khoảng không có thể có điện trường hướng vào trong từ mọi phía. (c) Vì sao một hệ điện tích cố định đứng yên không bao giờ giữ được một điện tích ở cân bằng bền?
:::

## Thí nghiệm và các quan niệm sai

::: exercise exr:pot-tray-lab {level=2 kind=context}
Trong thí nghiệm của @sec:pot-tray-lab, pin chỉ \qty{9.00}{V}. Với que đo nhúng trong nước sát các vỏ lon, đồng hồ chỉ $V_+ = \qty{7.86}{V}$ và $V_- = \qty{0.92}{V}$. Trên đường giữa, nó chỉ \qty{4.96}{V} tại $x = \qty{14}{cm}$, \qty{4.39}{V} tại $x = \qty{15}{cm}$ và \qty{3.82}{V} tại $x = \qty{16}{cm}$. (a) Số đọc ở tâm có đúng như tính đối xứng dự đoán không? (b) Tìm điện trường ở tâm từ các số đọc tại $x = 14$ và $\qty{16}{cm}$. (c) Đổi thang hai số đọc như trong @sec:pot-tray-lab, và tìm lại điện trường. So sánh nó với giá trị của mô hình, \qty{0.73}{V/cm}. (d) Mỗi vỏ lon làm mất bao nhiêu vôn?
:::

::: exercise exr:pot-mis-zero {level=1 kind=computation}
Một điện tích $+q$ nằm tại $x = 0$ và một điện tích $-2q$ tại $x = d$. (a) Tìm điểm giữa chúng mà tại đó $V = 0$. (b) Tìm điện trường tại điểm đó. (c) Tìm điểm trên trục $x$ mà tại đó $\mathbf{E} = \mathbf{0}$, và điện thế ở đó.
:::

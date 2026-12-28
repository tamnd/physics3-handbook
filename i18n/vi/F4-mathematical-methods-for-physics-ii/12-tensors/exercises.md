---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/exercises.md
source_hash: "dec78225"
translator: agent
reviewed_by: ""
---

## Phần mở đầu

::: exercise exr:tns-predict-check {level=1 kind=computation}
Quay lại @fig:tns-predict và dự đoán của bạn. Khối lập phương cạnh \qty{5.0}{cm}, làm bằng gỗ dẻ gai có khối lượng riêng \qty{680}{kg/m^3}, hai sợi chỉ cách nhau \qty{6.0}{cm} và dài \qty{50}{cm}. (a) Tìm khối lượng của khối, và các mômen quán tính chính đối với tâm của nó theo @eq:tns-box. (b) Dùng @eq:tns-moment-axis để tìm mômen quán tính của khối đối với đường thẳng qua tâm hai mặt đối diện, đối với đường chéo của một mặt và đối với đường chéo nối hai đỉnh đối diện. (c) Tìm chu kì dao động trên hai sợi chỉ quanh mỗi đường thẳng ấy. (d) Dự đoán của bạn có đúng không? Bảng của khối lập phương trông như thế nào trong một hệ trục bất kì đi qua tâm của nó?
:::

## Kí hiệu chỉ số

::: exercise exr:tns-symbols {level=1 kind=derivation}
Dùng các quy tắc của @sec:tns-index. (a) Chứng minh rằng $\varepsilon_{ijk}\delta_{jk} = 0$. (b) Đặt $l = j$ trong @eq:tns-eps-delta và chứng minh rằng $\varepsilon_{ijk}\varepsilon_{ijm} = 2\delta_{km}$. (c) Từ đó chứng minh rằng $\varepsilon_{ijk}\varepsilon_{ijk} = 6$. (d) Chỉ dựa vào dấu của $\varepsilon_{ijk}$, chứng minh rằng $\mathbf{a}\cdot(\mathbf{a}\times\mathbf{b}) = 0$ với mọi $\mathbf{a}$ và $\mathbf{b}$.
:::

::: exercise exr:tns-lagrange {level=1 kind=derivation}
(a) Dùng @eq:tns-eps-delta để chứng minh rằng $\lvert\mathbf{a}\times\mathbf{b}\rvert^2 = \lvert\mathbf{a}\rvert^2\lvert\mathbf{b}\rvert^2 - (\mathbf{a}\cdot\mathbf{b})^2$. (b) Kiểm tra đẳng thức với $\mathbf{a} = (2, 1, 0)$ và $\mathbf{b} = (0, 1, 3)$. (c) Viết hai vế theo góc $\theta$ giữa hai vectơ, và chứng tỏ rằng đẳng thức chính là $\sin^2\theta + \cos^2\theta = 1$.
:::

::: exercise exr:tns-div-cross {level=2 kind=derivation}
(a) Dùng kí hiệu chỉ số, chứng minh rằng $\nabla\cdot(\mathbf{a}\times\mathbf{b}) = \mathbf{b}\cdot(\nabla\times\mathbf{a}) - \mathbf{a}\cdot(\nabla\times\mathbf{b})$ với hai trường $\mathbf{a}$ và $\mathbf{b}$. (b) Áp dụng đẳng thức này cho $\mathbf{a} = \boldsymbol{\Omega}\times\mathbf{r}$ và $\mathbf{b} = \mathbf{r}$, cùng với @eq:tns-curl-rigid, để tìm $\nabla\cdot\bigl((\boldsymbol{\Omega}\times\mathbf{r})\times\mathbf{r}\bigr)$. (c) Kiểm tra kết quả bằng cách khác: khai triển $(\boldsymbol{\Omega}\times\mathbf{r})\times\mathbf{r}$ theo @eq:tns-bac-cab trước, rồi mới lấy divergence.
:::

::: exercise exr:tns-storm-spin {level=1 kind=computation}
Thành phần thẳng đứng của rôta vận tốc mặt đất là $2\Omega\sin\lambda$, với $\Omega = \qty{7.292e-5}{rad/s}$. (a) Tính nó ở Sydney, tại vĩ độ $33{,}9^\circ$ nam, và tại vĩ độ $5^\circ$ bắc. (b) Dấu của nó ở Sydney cho biết các cơn bão ở đó xoay theo chiều nào? (c) Một cơn bão hút không khí từ một vòng tròn đường kính \qty{500}{km} vào một vòng tròn đường kính \qty{50}{km}. Nếu không khí giữ nguyên mômen động lượng đối với tâm, thì tốc độ xoay của nó tăng lên bao nhiêu lần?
:::

## Quay các trục

::: exercise exr:tns-crosswind {level=1 kind=computation}
Một đường băng hướng thẳng về phía tây, và gió thổi với tốc độ \qty{12.0}{m/s} từ hướng $300^\circ$, lệch một chút về phía bắc so với hướng tây (@fig:tns-exr-runway). (a) Viết vận tốc gió theo hai thành phần đông và bắc. (b) Dùng @eq:tns-vector-rule để tìm gió ngược và gió ngang. Gió ngang thổi tới từ phía nào? (c) Với giới hạn gió ngang \qty{7}{m/s}, máy bay có được phép hạ cánh không? (d) Đường băng phải hướng theo phương nào thì hoàn toàn không có gió ngang?
:::

::: figure fig:tns-exr-runway {fig=f4-12-exr-runway width=0.8}
Đường băng của @exr:tns-crosswind, hướng thẳng về phía tây, và gió \qty{12.0}{m/s} thổi từ hướng $300^\circ$, đo theo chiều kim đồng hồ từ hướng bắc.
:::

::: exercise exr:tns-flux-trace {level=1 kind=derivation}
Thông lượng động lượng của gió trong @ex:tns-runway, viết theo hai trục đông và bắc, có $\Pi_{22} = \qty{120}{Pa}$ và mọi thành phần khác bằng không. (a) Dùng @eq:tns-tensor-rule và @eq:tns-turn-plane để tìm $\Pi'_{11}$, $\Pi'_{12}$ và $\Pi'_{22}$ trong hệ trục quay đi một góc $\phi$ bất kì. (b) Chứng minh rằng vết bằng \qty{120}{Pa} với mọi $\phi$. (c) Với $\phi$ nào thì $\Pi'_{12}$ lớn nhất, và giá trị lớn nhất ấy là bao nhiêu?
:::

::: exercise exr:tns-not-tensor {level=2 kind=derivation}
Từ một vectơ $\mathbf{v}$ trong mặt phẳng, một công thức lập ra bảng $A_{ij} = v_i + v_j$ trong mọi hệ trục. (a) Viết bảng ấy cho $\mathbf{v} = (1, 0)$. (b) Quay các trục đi $90^\circ$. Tìm $\mathbf{v}'$ và bảng mà công thức cho trong hệ trục mới. (c) Tìm bảng mà @eq:tns-tensor-rule cho từ kết quả của (a). Hai bảng có trùng nhau không? (d) Chứng minh rằng vết của bảng do công thức lập ra là $2(v_1 + v_2)$, và giải thích vì sao chỉ điều đó cũng đủ cho thấy bảng này không phải là một tenxơ.
:::

## Tenxơ quán tính

::: exercise exr:tns-book {level=1 kind=computation}
Một cuốn sách \qty{0.80}{kg} có kích thước \qty{24}{cm} nhân \qty{17}{cm} nhân \qty{3.0}{cm}. Coi nó là một hộp đồng chất. (a) Tìm các mômen quán tính chính của cuốn sách đối với tâm của nó. (b) Tìm mômen quán tính đối với đường chéo của mặt lớn. (c) Kiểm tra rằng vết không đổi khi một trong các trục là đường chéo của mặt ấy. (d) Lần lượt tung cuốn sách cho nó xoay quanh trục song song với từng cạnh. Quanh trục nào cuốn sách lắc lư nhiều nhất? Hãy tìm đọc về định lí vợt tennis.
:::

::: exercise exr:tns-dumbbell-axes {level=2 kind=computation}
Lấy tenxơ quán tính của quả tạ đôi trong @fig:tns-dumbbell, viết theo các trục dùng trong bài. (a) Quay các trục đi $30^\circ$ quanh $x_2$ để $x'_3$ nằm dọc theo thanh. Viết ma trận $\mathsf{R}$. (b) Tính $\mathsf{I}' = \mathsf{R}\,\mathsf{I}\,\mathsf{R}^\mathsf{T}$ và chứng tỏ rằng nó là ma trận chéo. (c) Mômen quán tính chính nào bằng không, và vì sao? (d) Từ $\boldsymbol{\omega}'$, tìm $\mathbf{L}$ trong hệ trục mới, và kiểm tra rằng độ lớn của nó là \qty{0.200}{kg m^2/s}.
:::

::: exercise exr:tns-coin {level=3 kind=computation}
Một đồng xu \qty{8.5}{g} được dán vào mặt sau chiếc điện thoại của @ex:tns-phone, cách tâm \qty{6.0}{cm} theo cạnh dài và \qty{3.0}{cm} theo cạnh ngắn (@fig:tns-exr-coin). Coi đồng xu là một chất điểm và bỏ qua bề dày của điện thoại. (a) Tìm khối tâm mới. (b) Tìm các mômen quán tính và tích quán tính trong mặt phẳng của mặt máy, đối với khối tâm mới. (c) Tìm trục chính có mômen quán tính nhỏ nhất, và góc giữa nó với cạnh dài. (d) Tìm chu kì dao động trên hai sợi chỉ quanh trục ấy, và so sánh với \qty{0.98}{s}.
:::

::: figure fig:tns-exr-coin {fig=f4-12-exr-coin width=0.8}
Chiếc điện thoại của @exr:tns-coin, mặt sau có dán một đồng xu, cách tâm \qty{6.0}{cm} và \qty{3.0}{cm} theo hai cạnh. Trục chính có mômen quán tính nhỏ nhất (nét đứt) nghiêng nhẹ về phía đồng xu.
:::

::: exercise exr:tns-ellipsoid {level=2 kind=derivation}
(a) Đặt $\mathbf{x} = \hat{\mathbf{n}}/\sqrt{I_{\hat{n}}}$. Dùng @eq:tns-moment-axis để chứng minh rằng $x_iI_{ij}x_j = 1$. (b) Trong hệ trục chính, viết mặt này dưới dạng $I_1x_1^2 + I_2x_2^2 + I_3x_3^2 = 1$ và cho biết ba bán trục của nó. (c) Với khối lập phương của @exr:tns-predict-check thì mặt này là mặt gì?
:::

## Ứng suất

::: exercise exr:tns-scarf {level=2 kind=computation}
Hai tấm ván có tiết diện \qty{20}{mm} nhân \qty{100}{mm} được dán nối đầu với nhau theo một mặt cắt xiên dài, gọi là mối nối vát, cứ đi dọc tấm ván \qty{8}{mm} thì mặt cắt nhô lên \qty{1}{mm} (@fig:tns-exr-scarf). Mối nối bị kéo bằng lực \qty{12}{kN}. (a) Tìm ứng suất $\sigma_0$ trong tấm ván. (b) Tìm góc giữa pháp tuyến của đường keo và trục tấm ván. (c) Tìm ứng suất pháp và ứng suất tiếp trên lớp keo. (d) So sánh với một mối nối dán vuông góc với tấm ván. Vì sao thợ mộc làm mối nối vát dài?
:::

::: figure fig:tns-exr-scarf {fig=f4-12-exr-scarf width=0.8}
Mối nối vát của @exr:tns-scarf: hai tấm ván dán theo một mặt cắt có độ dốc 1 trên 8, bị kéo bằng lực \qty{12}{kN}. Chiều cao được vẽ phóng to gấp đôi.
:::

::: exercise exr:tns-chalk {level=1 kind=derivation}
Có thể bẻ gãy một viên phấn bằng cách uốn hoặc bằng cách vặn xoắn nó (@fig:tns-exr-chalk). Khi uốn, bề mặt viên phấn chịu một lực kéo $\sigma_{11}$ dọc theo chiều dài. Khi vặn xoắn, nó chịu ứng suất tiếp $\sigma_{12} = \tau_0$. (a) Dùng @eq:tns-principal-stress để tìm các ứng suất chính và phương của chúng trong từng trường hợp. (b) Phấn gãy theo mặt vuông góc với lực kéo lớn nhất. Trong mỗi trường hợp, vết gãy chạy theo hướng nào? (c) Hãy thử xem.
:::

::: figure fig:tns-exr-chalk {fig=f4-12-exr-chalk width=0.8}
Hai cách bẻ gãy viên phấn của @exr:tns-chalk. (a) Khi uốn, phấn gãy thẳng ngang. (b) Khi vặn xoắn, phấn gãy theo một đường xoắn ốc.
:::

::: exercise exr:tns-pipe {level=2 kind=computation}
Một ống nước bằng đồng có đường kính ngoài \qty{15}{mm} và thành dày \qty{0.7}{mm}. Đồng mềm bị phá hủy ở ứng suất khoảng \qty{220}{MPa}. Nước đóng băng trong ống và đẩy lên thành ống. (a) Dùng bán kính trung bình để tìm áp suất mà tại đó ứng suất theo vòng quanh ống đạt \qty{220}{MPa}. (b) Khi ấy ứng suất dọc ống bằng bao nhiêu? (c) Ống bị nứt dọc theo đường nào?
:::

::: exercise exr:tns-mohr-circle {level=2 kind=derivation}
(a) Dùng @eq:tns-cauchy với $\hat{\mathbf{n}} = (\cos\theta, \sin\theta)$ để suy ra @eq:tns-mohr. (b) Chứng minh rằng $(\sigma_\mathrm{n} - \sigma_\mathrm{c})^2 + \tau^2$ không phụ thuộc vào $\theta$. (c) Với cái lon trong @ex:tns-can, hãy vẽ vòng tròn Mohr, rồi đánh dấu trên đó vết xước nghiêng $30^\circ$ và vết xước dọc theo trục.
:::

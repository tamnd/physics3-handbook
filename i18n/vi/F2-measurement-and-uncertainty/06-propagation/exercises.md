---
title: Bài tập
source: content/F2-measurement-and-uncertainty/06-propagation/exercises.md
source_hash: "a1355083"
translator: agent
reviewed_by: ""
---

## Một đầu vào và định luật

::: exercise exr:prp-predict-check {level=1 kind=context}
Quay lại các dự đoán của bạn ở đầu chương. (a) Cạnh của một hình vuông biết tới 1 phần trăm. Tìm độ bất định chuẩn tương đối của diện tích của nó. (b) Bạn nên đứng ở đâu để ngắm một cái cây, và vì sao? Hãy dùng @eq:prp-best-angle. (c) Với một chiều dài biết tới 0,25 phần trăm và một chu kì biết tới 0,11 phần trăm, tìm thành phần của mỗi đại lượng trong $u_\mathrm{r}(g)$, và cho biết thành phần nào lớn hơn.
:::

::: exercise exr:prp-functions {level=1 kind=computation}
@fig:prp-exr-functions vẽ bốn hàm, mỗi hàm có đánh dấu ước lượng của đầu vào. Tìm $y$ và $u(y)$ theo @eq:prp-one-input với (a) $y = \ln x$ tại $x = 2{,}00$ với $u(x) = 0{,}05$; (b) $y = e^x$ tại $x = 1{,}50$ với $u(x) = 0{,}05$; (c) $y = x^3$ tại $x = 2{,}00$ với $u(x) = 0{,}05$; (d) $y = \cos\theta$ tại $\theta = 60^\circ$ với $u(\theta) = 1^\circ$. (e) Hàm nào trong bốn hàm có độ bất định chuẩn tương đối của đầu ra lớn nhất?
:::

::: figure fig:prp-exr-functions {fig=f2-06-exr-functions width=1}
Bốn hàm cho @exr:prp-functions, mỗi hàm có một chấm tại ước lượng của đầu vào. (a) $y = \ln x$ từ 0,5 đến 4, với chấm tại $x = 2$. (b) $y = e^x$ từ 0 đến 2,5, với chấm tại $x = 1{,}5$. (c) $y = x^3$ từ 0 đến 3, với chấm tại $x = 2$. (d) $y = \cos\theta$ từ 0 đến 90 độ, với chấm tại 60 độ.
:::

::: exercise exr:prp-resistor {level=1 kind=computation}
Một điện trở $R = \qty{100.0}{\Omega}$, với $u(R) = \qty{0.5}{\Omega}$, có một hiệu điện thế $V = \qty{5.00}{V}$, đọc với $u(V) = \qty{0.02}{V}$ trên một đồng hồ đo riêng (@fig:prp-exr-circuit). (a) Tìm công suất $P = V^2/R$ và các hệ số độ nhạy của nó, cùng đơn vị của chúng. (b) Tìm $u_\mathrm{c}(P)$ theo @eq:prp-law và một lần nữa theo @eq:prp-power, và kiểm tra rằng chúng khớp nhau. (c) Đầu vào nào chiếm ưu thế, và với tỉ phần bao nhiêu?
:::

::: figure fig:prp-exr-circuit {fig=f2-06-exr-circuit width=0.8}
Mạch điện của @exr:prp-resistor: một nguồn pin, một điện trở $R$, và một vôn kế $V$ mắc song song với điện trở.
:::

::: exercise exr:prp-ramp {level=2 kind=computation}
Một chiếc xe đẩy bắt đầu từ trạng thái nghỉ và lăn $s = \qty{1.000}{m}$ xuống một máng nghiêng trong $t = \qty{1.52}{s}$, với $u(s) = \qty{0.002}{m}$ và $u(t) = \qty{0.02}{s}$ (@fig:prp-exr-ramp). Gia tốc của nó là $a = 2s/t^2$. (a) Tìm $a$, $c_s$ và $c_t$. (b) Tìm hai thành phần, $u_\mathrm{c}(a)$ và tỉ phần của thời gian. (c) $u(t)$ phải nhỏ đến đâu để thời gian đóng góp không nhiều hơn quãng đường? (d) Một chiếc điện thoại nghe được lúc bắt đầu và lúc kết thúc cho $u(t) = \qty{1}{ms}$. Tìm $u_\mathrm{r}(a)$ với nó.
:::

::: figure fig:prp-exr-ramp {fig=f2-06-exr-ramp width=0.8}
Máng nghiêng của @exr:prp-ramp: một chiếc xe đẩy ở đầu trên của một đường ray nghiêng thẳng, và quãng đường $s$ dọc theo đường ray tới một vạch gần đầu dưới.
:::

::: exercise exr:prp-product-exact {level=2 kind=derivation}
Với một tích $Y = X_1 X_2$ của các đầu vào độc lập, sai số của đầu ra đúng bằng $(x_1 + \delta_1)(x_2 + \delta_2) - x_1 x_2 = x_2 \delta_1 + x_1 \delta_2 + \delta_1 \delta_2$. (a) Chứng tỏ rằng phương sai của nó là $x_2^2 u_1^2 + x_1^2 u_2^2 + u_1^2 u_2^2$, với $u_i = u(x_i)$, nếu các sai số có trung bình không. (b) @eq:prp-law bỏ đi số hạng nào? (c) Tìm cả hai giá trị với $x_1 = 3{,}0$, $u_1 = 0{,}3$, $x_2 = 4{,}0$ và $u_2 = 0{,}4$, và chênh lệch tương đối. (d) Với các độ bất định tương đối nào thì số hạng bị bỏ nhỏ hơn 1 phần trăm phần còn lại?
:::

## Tích và thiết kế

::: exercise exr:prp-cylinder {level=1 kind=computation}
Một hình trụ kim loại có khối lượng $m = \qty{123.5}{g}$, đường kính $D = \qty{20.00}{mm}$ và chiều cao $h = \qty{50.0}{mm}$, với $u(m) = \qty{0.1}{g}$, $u(D) = \qty{0.02}{mm}$ và $u(h) = \qty{0.1}{mm}$ (@fig:prp-exr-cylinder). (a) Viết khối lượng riêng của nó dưới dạng một tích của các lũy thừa. (b) Tìm $\rho$, $u_\mathrm{r}(\rho)$ và $u_\mathrm{c}(\rho)$ theo @eq:prp-power. (c) Cho biết tỉ phần của mỗi đầu vào. Bạn sẽ cải thiện dụng cụ nào?
:::

::: figure fig:prp-exr-cylinder {fig=f2-06-exr-cylinder width=0.7}
Hình trụ của @exr:prp-cylinder, có đánh dấu đường kính $D$ và chiều cao $h$, bên cạnh một panme và một cái cân.
:::

::: exercise exr:prp-refraction {level=2 kind=computation}
Một tia sáng đi vào một khối thủy tinh với góc $i = 40^\circ$ so với pháp tuyến và đi tiếp với góc $r = 25^\circ$, mỗi góc đọc trên một thước đo góc với $u = 0{,}5^\circ$ (@fig:prp-exr-refraction). Chiết suất là $n = \sin i/\sin r$. (a) Tìm $n$ và các hệ số $c_i$ và $c_r$, với các góc tính bằng radian. (b) Tìm $u_\mathrm{c}(n)$ và $u_\mathrm{r}(n)$. (c) Vì sao $r$ đóng góp nhiều hơn $i$, dù cả hai được đọc với cùng một độ bất định?
:::

::: figure fig:prp-exr-refraction {fig=f2-06-exr-refraction width=0.8}
Sự khúc xạ trong @exr:prp-refraction: một tia sáng từ phía trên bên trái gặp mặt phẳng của một khối thủy tinh. Góc $i$ được đánh dấu giữa tia sáng và pháp tuyến trong không khí, và góc $r$ giữa tia sáng và pháp tuyến trong thủy tinh.
:::

::: exercise exr:prp-phone-pendulum {level=2 kind=computation}
Một chiếc điện thoại tự bấm giờ con lắc của nó với $u(T) = \qty{0.1}{ms}$ (Chương 5), và một thước dây cho $u(L) = \qty{1}{mm}$. (a) Tìm hai thành phần của $u_\mathrm{r}(g)$ với $L = 0{,}25$, 0,8 và 2,5 m. (b) Đầu vào nào chiếm ưu thế ở mọi chiều dài? (c) Điều đó nói gì về chiều dài tốt nhất, so với một con lắc bấm giờ bằng tay trong @sec:prp-design?
:::

::: exercise exr:prp-two-angles {level=3 kind=derivation}
Bạn không thể tới được chân của một tòa tháp, nên bạn ngắm đỉnh của nó ở góc $\theta_1$, đi thẳng lùi lại một khoảng $b$, và ngắm lại ở góc $\theta_2$ (@fig:prp-exr-two-angles). (a) Chứng tỏ rằng chiều cao so với mắt là $H = b/(\cot\theta_2 - \cot\theta_1)$. (b) Tìm các hệ số độ nhạy của $b$, $\theta_1$ và $\theta_2$. (c) Với $b = \qty{20.00}{m}$, $\theta_1 = 50^\circ$ và $\theta_2 = 30^\circ$, mỗi góc có $u = 0{,}5^\circ$ và $u(b) = \qty{0.03}{m}$, tìm $H$ và $u_\mathrm{c}(H)$. (d) So sánh với việc ngắm từ một khoảng cách đã đo ở 45 độ.
:::

::: figure fig:prp-exr-two-angles {fig=f2-06-exr-two-angles width=0.9}
Tòa tháp của @exr:prp-two-angles, được ngắm từ hai điểm trên mặt đất bằng phẳng cách nhau một khoảng $b$, cả hai ở cùng một phía của tòa tháp. Điểm gần hơn thấy đỉnh ở góc $\theta_1$, điểm xa hơn ở góc $\theta_2$, và chiều cao so với mắt là $H$.
:::

## Nơi đường thẳng thất bại, G và bài thực hành

::: exercise exr:prp-tan-steps {level=1 kind=computation}
Với $y = \tan\theta$ và $u(\theta) = 0{,}5^\circ$ (@fig:prp-exr-tan), tìm giá trị của định luật $u(\theta)/\cos^2\theta$ và hai bước $\tan(\theta + u) - \tan\theta$ và $\tan\theta - \tan(\theta - u)$ ở 60, 70, 80 và 88 độ. (a) Cho hiệu của hai bước dưới dạng phần trăm của giá trị của định luật. (b) Từ góc nào trong các góc này trở lên thì phép kiểm tra của @sec:prp-nonlinear nói rằng đường thẳng thất bại?
:::

::: figure fig:prp-exr-tan {fig=f2-06-exr-tan width=0.8}
Đường cong $y = \tan\theta$ từ 0 đến 88 độ cho @exr:prp-tan-steps, với các chấm ở 60, 70, 80 và 88 độ. Mỗi chấm có một dải $\pm 0{,}5$ độ vẽ trên trục ngang.
:::

::: exercise exr:prp-second-order-derive {level=3 kind=derivation}
Suy ra @eq:prp-second-order. (a) Khai triển $f(x + \delta)$ tới bậc ba theo $\delta$. (b) Dùng $\mathrm{E}[\delta] = 0$, $\mathrm{E}[\delta^2] = u^2$, $\mathrm{E}[\delta^3] = 0$ và $\mathrm{E}[\delta^4] = 3u^4$ cho một sai số có phân bố chuẩn, và tìm trung bình của $f(x + \delta)$ tới bậc $u^2$. (c) Tìm phương sai tới bậc $u^4$. (d) Kiểm tra kết quả với $f(x) = x^2$, khi đó nó phải chính xác.
:::

::: exercise exr:prp-gm {level=2 kind=computation}
Các vệ tinh cho $GM = \qty{3.986004418e14}{m^3/s^2}$ đối với Trái Đất, với một độ bất định tương đối dưới $10^{-9}$. (a) Chứng tỏ rằng $G = 3GM/(4\pi R^3 \rho)$. (b) Tìm $G$ và $u_\mathrm{r}(G)$ từ đó, với $R$ và $\rho$ của @sec:prp-cavendish-g. (c) Đầu vào nào đóng góp nhiều hơn ở đây so với trong @eq:prp-big-g, và vì sao? (d) Tìm $GM/R^2$, và so sánh nó với $g$ đã dùng trong @sec:prp-cavendish-g.
:::

::: exercise exr:prp-lab-result {level=1 kind=computation}
Dùng kết quả mô phỏng của bài thực hành ở 15 m: $H_\mathrm{tree} = \qty{16.595}{m}$ với $u_\mathrm{c} = \qty{0.143}{m}$, và $u(\theta) = 0{,}263^\circ$ (@sec:prp-height-lab). (a) Tìm độ bất định chuẩn tương đối của chiều cao. (b) Nếu 20 lần ngắm có cùng $s = 0{,}444^\circ$, tìm $u(\theta)$ và $u_\mathrm{c}$ mới. (c) Khi đó đầu vào nào giới hạn kết quả, và bạn sẽ cải thiện nó thế nào?
:::

::: exercise exr:prp-lab-own {level=2 kind=context}
Làm bài thực hành của @sec:prp-height-lab với điện thoại của chính bạn và một cái cây hoặc một tòa nhà gần bạn. (a) Cho bảng các góc của bạn và bảng tổng hợp của bạn ở ba khoảng cách. (b) Cho biết $u_\mathrm{c}$ nhỏ nhất ở khoảng cách nào, và so sánh với @eq:prp-best-angle. (c) Ước lượng ngọn cây nằm cách điểm phía trên gốc mà bạn đo tới bao xa, và thêm nó vào như một đầu vào.
:::

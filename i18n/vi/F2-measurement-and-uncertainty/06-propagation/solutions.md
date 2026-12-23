---
title: Lời giải
source: content/F2-measurement-and-uncertainty/06-propagation/solutions.md
source_hash: "69a7a5c1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prp-ready
1. $3x^2$, $1/(2\sqrt{x})$, $-1/x^2$ và $1/\cos^2 x$.
2. $u(y) = 5 \times 0{,}2 = 1{,}0$.
3. $\sqrt{0{,}24^2 + 0{,}22^2} = 0{,}326$.
4. 0,839, 1,000 và 11,4.
5. $0{,}040/5{,}483 = 0{,}73$ phần trăm.
:::

::: answer chk:prp-one-input
1. $\pi \times 50{,}0^2\ \mathrm{mm^2} = \qty{7854}{mm^2}$, và $2\pi \times \qty{50.0}{mm} \times \qty{0.2}{mm} = \qty{62.8}{mm^2}$.
2. 1 phần trăm với $\sqrt{x}$ và 2 phần trăm với $1/x$.
3. Đạo hàm của $\sin$ hay $\tan$ tính trên một radian, nên $u(\theta)$ phải tính bằng radian: $0{,}5 \times \pi/180 = 0{,}008727$.
:::

::: answer chk:prp-law
1. $c_s = 1/t = \qty{1.25}{s^{-1}}$ và $c_t = -s/t^2 = \qty{-3.125}{m/s^2}$.
2. $\sqrt{0{,}30^2 + 0{,}40^2} = 0{,}50$: dấu bị bình phương làm mất đi.
3. Tính độc lập: sai số của thừa số thang đo là chung cho cả hai chiều dài, nên các sai số của chúng tương quan.
:::

::: answer chk:prp-products
1. $\sqrt{(2 \times 0{,}5)^2 + 0{,}3^2} = 1{,}04$ phần trăm.
2. $\sqrt{0{,}1^2 + 0{,}4^2} = 0{,}41$ phần trăm.
3. $u_\mathrm{r}$ chia cho ước lượng, mà ước lượng bằng không. Hãy dùng @eq:prp-law với chính $u$.
:::

::: answer chk:prp-design
1. $n \ge 0{,}0707/0{,}001 = 70{,}7$, nên 71 chu kì.
2. Ở khoảng 30 m, nơi góc là 45 độ. Góc đóng góp $2u(\theta) = 2 \times 0{,}01745 = 3{,}5$ phần trăm.
3. Bấm giờ 40 chu kì: nó cho $\sqrt{0{,}400^2 + 0{,}249^2} = 0{,}471$ phần trăm, so với $\sqrt{0{,}200^2 + 0{,}498^2} = 0{,}537$ phần trăm với thước dây tốt hơn.
:::

::: answer chk:prp-nonlinear
1. Định luật cho $u(y) = 0$, vì độ dốc bằng không. Cả hai bước đều cho $+0{,}01$.
2. $\tfrac{1}{2} f''(0) u^2 = \tfrac{1}{2} \times 0{,}04 = 0{,}02$.
3. Các bước là $+0{,}03544$ và $-0{,}03439$, so với $\pm 0{,}03491$ từ định luật. Chúng khác nhau 3 phần trăm, nên định luật đúng.
:::

::: answer chk:prp-cavendish
1. $g = GM/R^2$ với $M = \tfrac{4}{3}\pi R^3\rho$ cho $g = \tfrac{4}{3}\pi G R\rho$; giải ra $G$.
2. $\sqrt{0{,}362^2 + 0{,}059^2 + 0{,}095^2} = 0{,}379$ phần trăm.
3. $G = \qty{6.754e-11}{N m^2/kg^2}$.
:::

::: answer chk:prp-lab
1. $c_\theta \times 0{,}173^\circ = \qty{30.19}{m/rad} \times \qty{0.003023}{rad} = \qty{0.091}{m}$.
2. $u_d = \tan\theta\, u(d)$, và $\tan\theta$ giảm từ 1,91 ở 62 độ xuống 0,37 ở 20 độ.
3. Góc, thành phần cho 0,268 trong 0,269 m. Hãy ngắm nhiều lần hơn, hoặc tiến lại gần hơn, tới gần 45 độ.
:::

## Một đầu vào và định luật

::: answer exr:prp-predict-check
(a) 2 phần trăm. (b) Ở nơi góc gần 45 độ. (c) 0,250 phần trăm từ chiều dài và 0,223 phần trăm từ chu kì; chiều dài lớn hơn.
:::

::: solution exr:prp-predict-check
(a) Theo @eq:prp-power với số mũ 2, $u_\mathrm{r}(A) = 2 \times 1\ \% = 2\ \%$. (b) Góc đóng góp $2u(\theta)/\sin 2\theta$ vào $u_\mathrm{r}(H)$, nhỏ nhất ở nơi $\sin 2\theta = 1$, tức ở 45 độ: hãy đứng ở một khoảng cách gần bằng chiều cao. (c) Chiều dài cho $1 \times 0{,}250 = 0{,}250$ phần trăm và chu kì $2 \times 0{,}1115 = 0{,}223$ phần trăm. Chiều dài lớn hơn, nhưng với một khoảng cách nhỏ, và $u_\mathrm{r}(g) = 0{,}335$ phần trăm.
:::

::: answer exr:prp-functions
(a) $0{,}6931 \pm 0{,}0250$. (b) $4{,}482 \pm 0{,}224$. (c) $8{,}00 \pm 0{,}60$. (d) $0{,}5000 \pm 0{,}0151$. (e) $x^3$, với 7,5 phần trăm.
:::

::: solution exr:prp-functions
(a) $y = \ln 2 = 0{,}6931$ và $f' = 1/x$, nên $u(y) = 0{,}05/2 = 0{,}0250$, 3,6 phần trăm của $y$. (b) $y = e^{1{,}5} = 4{,}482$ và $f' = e^x$, nên $u(y) = 4{,}482 \times 0{,}05 = 0{,}224$, 5 phần trăm. (c) $y = 8{,}00$ và $f' = 3x^2 = 12$, nên $u(y) = 0{,}60$, 7,5 phần trăm. (d) $y = \cos 60^\circ = 0{,}5000$ và $f' = -\sin\theta$, nên $u(y) = 0{,}866 \times 0{,}017453 = 0{,}0151$, 3,0 phần trăm. (e) Hàm bậc ba, với 7,5 phần trăm: ba lần 2,5 phần trăm của $x$.
:::

::: answer exr:prp-resistor
(a) $P = \qty{0.2500}{W}$, $c_V = \qty{0.100}{W/V}$, $c_R = \qty{-0.00250}{W/\Omega}$. (b) $u_\mathrm{c}(P) = \qty{0.00236}{W}$. (c) Hiệu điện thế, 72 phần trăm.
:::

::: solution exr:prp-resistor
(a) $P = 5{,}00^2/100{,}0\ \mathrm{W} = \qty{0.2500}{W}$. $c_V = 2V/R = \qty{0.100}{W/V}$ và $c_R = -V^2/R^2 = \qty{-0.00250}{W/\Omega}$. (b) Các thành phần là $0{,}100 \times 0{,}02 = \qty{0.00200}{W}$ và $0{,}00250 \times 0{,}5 = \qty{0.00125}{W}$, nên $u_\mathrm{c}(P) = \qty{0.002358}{W}$. Theo các số mũ, $u_\mathrm{r}(P) = \sqrt{(2 \times 0{,}4\ \%)^2 + (0{,}5\ \%)^2} = 0{,}9434$ phần trăm, và $0{,}009434 \times \qty{0.2500}{W} = \qty{0.002358}{W}$. (c) Hiệu điện thế chiếm $0{,}00200^2/0{,}002358^2 = 72$ phần trăm phương sai.
:::

::: answer exr:prp-ramp
(a) $a = \qty{0.8657}{m/s^2}$, $c_s = \qty{0.8657}{s^{-2}}$, $c_t = \qty{-1.139}{m/s^3}$. (b) 0,00173 và 0,0228 m/s²; $u_\mathrm{c}(a) = \qty{0.0228}{m/s^2}$; thời gian chiếm 99,4 phần trăm. (c) 1,5 ms. (d) 0,24 phần trăm.
:::

::: solution exr:prp-ramp
(a) $a = 2 \times 1{,}000/1{,}52^2\ \mathrm{m/s^2} = \qty{0.86565}{m/s^2}$. $c_s = 2/t^2 = \qty{0.86565}{s^{-2}}$ và $c_t = -4s/t^3 = \qty{-1.13901}{m/s^3}$. (b) $u_s(a) = 0{,}86565 \times 0{,}002 = \qty{0.001731}{m/s^2}$ và $u_t(a) = 1{,}13901 \times 0{,}02 = \qty{0.022780}{m/s^2}$. Vậy $u_\mathrm{c}(a) = \qty{0.022846}{m/s^2}$, 2,64 phần trăm, và thời gian chiếm 99,4 phần trăm phương sai. (c) $2u(t)/t \le u(s)/s$ cho $u(t) \le 1{,}52 \times 0{,}002/2\ \mathrm{s} = \qty{1.52}{ms}$. (d) Thời gian cho $2 \times 0{,}001/1{,}52 = 0{,}132$ phần trăm và quãng đường 0,200 phần trăm, nên $u_\mathrm{r}(a) = 0{,}240$ phần trăm.
:::

::: answer exr:prp-product-exact
(b) $u_1^2 u_2^2$. (c) 1,6971 và 1,7013, chênh lệch 0,25 phần trăm. (d) Với các độ bất định tương đối bằng nhau, dưới khoảng 14 phần trăm.
:::

::: solution exr:prp-product-exact
(a) Ba số hạng có hiệp phương sai bằng không với nhau khi $\delta_1$ và $\delta_2$ độc lập với trung bình không: chẳng hạn, $\mathrm{E}[x_2\delta_1 \cdot \delta_1\delta_2] = x_2 \mathrm{E}[\delta_1^2]\mathrm{E}[\delta_2] = 0$. Vậy phương sai là $x_2^2 u_1^2 + x_1^2 u_2^2 + \mathrm{E}[\delta_1^2]\mathrm{E}[\delta_2^2] = x_2^2 u_1^2 + x_1^2 u_2^2 + u_1^2 u_2^2$. (b) Số hạng cuối, là số hạng bậc hai theo các sai số. (c) Định luật cho $\sqrt{1{,}2^2 + 1{,}2^2} = 1{,}6971$; giá trị chính xác là $\sqrt{1{,}44 + 1{,}44 + 0{,}0144} = 1{,}7013$, lớn hơn 0,25 phần trăm. (d) Chia cho $x_1^2 x_2^2$, tỉ số của số hạng bị bỏ với phần còn lại là $u_\mathrm{r1}^2 u_\mathrm{r2}^2/(u_\mathrm{r1}^2 + u_\mathrm{r2}^2)$. Với $u_\mathrm{r}$ bằng nhau nó là $u_\mathrm{r}^2/2$, dưới 0,01 khi $u_\mathrm{r} < 0{,}14$.
:::

## Tích và thiết kế

::: answer exr:prp-cylinder
(a) $\rho = (4/\pi)\, m D^{-2} h^{-1}$. (b) $\rho = \qty{7862}{kg/m^3}$, $u_\mathrm{r}(\rho) = 0{,}294$ phần trăm, $u_\mathrm{c}(\rho) = \qty{23}{kg/m^3}$. (c) 8, 46 và 46 phần trăm; hãy cải thiện cả hai dụng cụ đo chiều dài.
:::

::: solution exr:prp-cylinder
(a) $V = \pi D^2 h/4$, nên $\rho = m/V = (4/\pi)\, m D^{-2} h^{-1}$. (b) $\rho = 4 \times 0{,}1235/(\pi \times 0{,}02000^2 \times 0{,}0500)\ \mathrm{kg/m^3} = \qty{7862.3}{kg/m^3}$. Các độ bất định tương đối là 0,0810 phần trăm cho $m$, $2 \times 0{,}100 = 0{,}200$ phần trăm cho $D$ và 0,200 phần trăm cho $h$. Vậy $u_\mathrm{r}(\rho) = 0{,}2942$ phần trăm và $u_\mathrm{c}(\rho) = \qty{23.1}{kg/m^3}$. (c) Các tỉ phần là 7,6, 46,2 và 46,2 phần trăm. Đường kính và chiều cao chia đều bảng tổng hợp, nên chỉ cải thiện một trong hai thì lợi được ít. Cái cân không cần cải thiện gì.
:::

::: answer exr:prp-refraction
(a) $n = 1{,}5210$, $c_i = 1{,}813$, $c_r = -3{,}262$ trên một radian. (b) $u_\mathrm{c}(n) = 0{,}033$, 2,1 phần trăm. (c) Hệ số của nó lớn hơn 1,8 lần.
:::

::: solution exr:prp-refraction
(a) $n = \sin 40^\circ/\sin 25^\circ = 1{,}52097$. $c_i = \cos i/\sin r = 1{,}81262$ và $c_r = -\sin i \cos r/\sin^2 r = -3{,}26172$, trên một radian. (b) Với $u = \qty{0.0087266}{rad}$, các thành phần là 0,015818 và 0,028464, nên $u_\mathrm{c}(n) = 0{,}032564$, 2,14 phần trăm. (c) $\lvert c_r \rvert/c_i = \cot r \tan i$, bằng 1,80. Một góc $r$ nhỏ nằm ở nơi $\sin r$ thay đổi nhanh nhất so với chính nó, nên sai số của nó quan trọng hơn.
:::

::: answer exr:prp-phone-pendulum
(a) Chiều dài 0,40, 0,125 và 0,040 phần trăm; chu kì 0,020, 0,011 và 0,006 phần trăm. (b) Chiều dài. (c) Hãy làm con lắc dài nhất có thể; chu kì không bao giờ là giới hạn.
:::

::: solution exr:prp-phone-pendulum
(a) Chiều dài cho $\qty{1}{mm}/L$: 0,400, 0,125 và 0,040 phần trăm. Các chu kì là 1,003, 1,794 và 3,172 s, nên chu kì cho $2 \times 0{,}0001/T$: 0,020, 0,011 và 0,006 phần trăm. (b) Chiều dài, lớn hơn từ 6 đến 20 lần. (c) Với một chiếc điện thoại, chu kì không bao giờ là vấn đề, nên chiều dài tốt nhất là chiều dài lớn nhất mà bạn đo được tốt. Khi bấm giờ bằng tay, chu kì chiếm ưu thế khi chiều dài vượt quá 0,32 m, và bấm thêm chu kì có lợi hơn tăng thêm chiều dài.
:::

::: hint exr:prp-two-angles
Trong (a), điểm gần cách chân tháp $H\cot\theta_1$ và điểm xa cách $H\cot\theta_2$, nên $b = H(\cot\theta_2 - \cot\theta_1)$. Trong (b), đạo hàm của $\cot\theta$ là $-1/\sin^2\theta$. Trong (c), $H$ gần 22,4 m, và góc $\theta_2$ chiếm ưu thế.
:::

## Nơi đường thẳng thất bại, G và bài thực hành

::: answer exr:prp-tan-steps
(a) 3,0, 4,8, 9,9 và 53 phần trăm. (b) Trên 80 độ.
:::

::: solution exr:prp-tan-steps
Mỗi góc dưới đây cho giá trị của định luật, bước lên và bước xuống. Ở 60 độ, 0,03491, 0,03544 và 0,03439; ở 70, 0,07460, 0,07644 và 0,07286. Ở 80 độ, 0,2894, 0,3045 và 0,2758; ở 88, 7,165, 9,552 và 5,732. (a) Các bước khác nhau 3,0, 4,8, 9,9 và 53 phần trăm giá trị của định luật. (b) Ngưỡng khoảng 10 phần trăm của phép kiểm tra đạt tới ở 80 độ, và bị vượt quá khi góc lớn hơn.
:::

::: hint exr:prp-second-order-derive
Trong (b), lấy kì vọng từng số hạng một. Trong (c), phương sai là $\mathrm{E}[(y - \bar{y})^2]$, trong đó $y - \bar{y} = f'\delta + \tfrac{1}{2} f''(\delta^2 - u^2) + \tfrac{1}{6} f'''\delta^3$; giữ các tích có kì vọng bậc $u^4$, và dùng $\mathrm{E}[\delta^4] = 3u^4$. Trong (d), $f'' = 2$ và $f''' = 0$, và phương sai chính xác của $(x + \delta)^2$ với $\delta$ có phân bố chuẩn là $4x^2 u^2 + 2u^4$.
:::

::: answer exr:prp-gm
(b) $G = \qty{6.7107e-11}{N m^2/kg^2}$, $u_\mathrm{r}(G) = 0{,}778$ phần trăm. (c) Bán kính, do số mũ 3 của nó. (d) 9,820 m/s², bằng $g$ đã dùng.
:::

::: solution exr:prp-gm
(a) $M = \tfrac{4}{3}\pi R^3\rho$, nên $G = GM/M = 3GM/(4\pi R^3\rho)$. (b) $G = 3 \times 3{,}986004418 \times 10^{14}/(4\pi \times (6{,}371 \times 10^6)^3 \times 5483{,}5) = \qty{6.7107e-11}{N m^2/kg^2}$. Các số mũ cho $u_\mathrm{r}(G) = \sqrt{0{,}7240^2 + (3 \times 0{,}0952)^2}$ phần trăm $= 0{,}778$ phần trăm. (c) Bán kính cho 0,285 phần trăm, gấp ba lần phần của nó trong @eq:prp-big-g, vì nó đi vào dưới dạng lũy thừa bậc ba. Lực hút $g$ của @eq:prp-big-g đã giấu một lũy thừa của $R$ bên trong nó. (d) $GM/R^2 = \qty{9.8203}{m/s^2}$, nằm trong khoảng từ 9,81 đến 9,83 m/s² đã lấy cho $g$.
:::

::: answer exr:prp-lab-result
(a) 0,86 phần trăm. (b) $u(\theta) = 0{,}200^\circ$ và $u_\mathrm{c} = \qty{0.111}{m}$. (c) Số không của phép đo độ nghiêng; hãy thử số không cẩn thận hơn.
:::

::: solution exr:prp-lab-result
(a) $0{,}143/16{,}595 = 0{,}86$ phần trăm. (b) $u(\theta) = \sqrt{0{,}444^2/20 + 0{,}173^2} = 0{,}1996^\circ$. Nhân với $c_\theta = \qty{30.19}{m/rad}$, điều này cho 0,1052 m, nên $u_\mathrm{c} = \sqrt{0{,}020^2 + 0{,}029^2 + 0{,}105^2}\ \mathrm{m} = \qty{0.111}{m}$. (c) Trong phương sai của $u(\theta)$, số không bây giờ chiếm 75 phần trăm. Lặp lại phép thử số không trên một mặt phẳng hơn, hoặc đọc nó nhiều lần hơn, và góc sẽ giảm thêm.
:::

::: answer exr:prp-lab-own
Các số đọc của chính bạn. $u_\mathrm{c}$ nhỏ nhất sẽ ở khoảng cách mà góc gần 45 độ nhất, trừ khi độ tản của các lần ngắm của bạn thay đổi nhiều theo góc.
:::

::: solution exr:prp-lab-own
(a) Cho năm góc, $\bar{\theta}$, $s$ và $u(\theta)$ ở mỗi khoảng cách, và một dòng bảng tổng hợp với $u_{h_\mathrm{e}}$, $u_d$, $u_\theta$ và $u_\mathrm{c}$ như trong @sec:prp-height-lab. (b) Theo @eq:prp-best-angle, góc đóng góp ít nhất gần 45 độ. Nếu các lần ngắm của bạn tản nhiều hơn ở các góc dốc, nơi bạn phải ngả người ra sau, khoảng cách tốt nhất dịch ra xa hơn. (c) Một tán lá rộng nhìn từ gần cho thấy một ngọn gần bạn hơn điểm phía trên gốc. Một độ dịch $\pm 0{,}5$ m dưới dạng một phân bố chữ nhật thêm $\tan\theta \times \qty{0.29}{m}$ vào bảng tổng hợp, lớn nhất ở khoảng cách gần.
:::

---
title: Lời giải
source: content/F2-measurement-and-uncertainty/11-monte-carlo/solutions.md
source_hash: "46e51d5b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcp-ready
1. Mỗi điện trở có $u = 1/\sqrt{3}\ \Omega = \qty{0.577}{\ohm}$, nên $u(R) = \sqrt{2} \times \qty{0.57735}{\ohm} = \qty{0.816}{\ohm}$.
2. 95,0 phần trăm.
3. $120/(1000 \times 0{,}5) = 0{,}24$ trên một đơn vị của biến.
4. Hiệp phương sai là phương sai của sai số chung, $0{,}5^2/3\ \mathrm{mm^2} = \qty{0.0833}{mm^2}$.
:::

::: answer chk:mcp-idea
1. Ước lượng là 0 Ω và $u = \qty{0.8165}{\ohm}$, như với tổng. Biểu đồ tần suất là một hình tam giác từ $-2$ Ω đến $+2$ Ω.
2. Cỡ $u/\sqrt{M} = \qty{0.80}{\ohm}/100 = \qty{0.008}{\ohm}$.
3. Chỉ bước 1, tức lần rút $R_1$. Mô hình và các lần lặp giữ nguyên.
:::

::: answer chk:mcp-method
1. $x = \qty{9.98}{m} + \qty{0.04}{m} \times 0{,}25 = \qty{9.99}{m}$. Với $U_1 = U_2 = 0{,}5$, căn là $\sqrt{-2\ln 0{,}5} = 1{,}1774$, nên $z_1 = \cos\pi \times 1{,}1774 = -1{,}1774$ và $z_2 = \sin\pi \times 1{,}1774 = 0$.
2. Với một chữ số, $u = 4 \times 10^{-2}$ mm và $\delta = \qty{0.005}{mm}$. Với hai chữ số, $u = 37 \times 10^{-3}$ mm và $\delta = \qty{0.0005}{mm}$.
3. Ít đầu ra nằm gần một đầu, nên chỉ cần thêm hay bớt vài lần thử ở đuôi là đầu dịch đi. Với một đầu ra chuẩn, một đầu tản cỡ $2{,}67\,u/\sqrt{M}$, so với $u/\sqrt{M}$ của giá trị trung bình.
:::

::: answer chk:mcp-coverage
1. $q = 0{,}95 \times 200\,000 = 190\,000$ và $r = 5000$, nên các đầu là $y_{(5000)}$ và $y_{(195\,000)}$.
2. Khoảng ngắn nhất nằm ở nơi các đầu ra dày đặc nhất, và điều đó phụ thuộc vào dạng của phân bố. Giá trị trung bình và độ lệch chuẩn không xác định được dạng đó.
3. 98 trong $10^5$ tỉ số, khoảng 0,1 phần trăm. 4,9 phần trăm còn lại nằm trên đầu trên.
:::

::: answer chk:mcp-nonlinear
1. Lớn hơn $47{,}2182 - 45{,}3661 = \qty{1.85}{m}$ ở đầu dưới và $70{,}7414 - 68{,}0595 = \qty{2.68}{m}$ ở đầu trên.
2. Có, khá sát. Khi đó $u(t)/t$ là 4 phần trăm thay vì 20 phần trăm. Vậy $1/t$ cong ít trên độ trải của $t$, và một $t$ phân bố chuẩn hầu như không bao giờ đến gần không.
3. $v = s/t$ giảm đều khi $t$ tăng, nên một nửa số tốc độ nằm trên $s$ chia cho thời gian trung vị, 0,050 s. Giá trị trung bình bị kéo lên bởi đuôi dài của các thời gian ngắn.
:::

::: answer chk:mcp-correlated
1. Với $r = 1$, $x_2 = \mu_2 + u_2 z_1$: mọi cặp nằm trên một đường thẳng đi lên. Với $r = -1$, $x_2 = \mu_2 - u_2 z_1$: mọi cặp nằm trên một đường thẳng đi xuống.
2. $\rho$ giảm khi một trong hai chiều dài tăng, nên cả hai hệ số độ nhạy đều âm. Một sai số của số không làm cả hai chiều dài quá lớn sẽ hạ $\rho$ qua cả hai, và hai hiệu ứng cộng lại. Số hạng chéo $2 c_D c_H\, u(D, H)$ là dương.
3. Nó cho khoảng 0,0456 g/cm³, giá trị của luật lan truyền không có hiệp phương sai. Nó bỏ sót số không chung, sai số cộng vào cả hai chiều dài cùng lúc.
:::

::: answer chk:mcp-validation
1. Khoảng của luật lan truyền chạy từ 4,804 đến 5,196, nên $d_\mathrm{low} = 0{,}006$ và $d_\mathrm{high} = 0{,}009$. Tới hai chữ số, $u = 0{,}10$ cho $\delta = 0{,}005$, và luật lan truyền không đạt. Tới một chữ số, nó sẽ đạt với $\delta = 0{,}05$.
2. Hai đầu ra có cùng $u$ có thể có các khoảng khác nhau, vì khoảng phụ thuộc vào dạng phân bố. Các điện trở của @ex:mcp-resistors có $u$ đúng theo luật lan truyền, nhưng khoảng thì không đúng.
3. Không. Phép kiểm tra chỉ đúng cho các đầu vào nó đã dùng. Với $u(\theta) = 3^\circ$, hàm tang cong nhiều hơn trên độ trải của góc, và luật lan truyền cần một phép kiểm tra mới.
:::

## Số ngẫu nhiên và lần thử

::: answer exr:mcp-predict-check
(a) Một hình tam giác từ 198 Ω đến 202 Ω. (b) Độ tản của $\tilde{y}$ giảm từ 0,06 m xuống 0,006 m, trong khi $u(\tilde{y})$ vẫn gần 6,03 m. (c) Ngắn hơn: hai điện trở, $\pm 1{,}552$ Ω so với $\pm 1{,}600$ Ω. Dài hơn: tòa tháp ở 80 độ, dài hơn 0,83 m.
:::

::: solution exr:mcp-predict-check
(a) Hai hình chữ nhật bằng nhau cộng lại thành một hình tam giác (@ex:mcp-resistors). Các tổng gần 200 Ω xuất hiện theo nhiều cách, còn các tổng gần 198 Ω hoặc 202 Ω theo ít cách. (b) Độ lệch chuẩn của các đầu ra là độ trải của các chiều cao mà các đầu vào cho phép. Nó không phụ thuộc vào $M$: $10^4$ lần thử cho 6,027 m và $10^6$ lần thử cho 6,028 m. Độ tản của giá trị trung bình từ lượt chạy này sang lượt chạy khác là $u/\sqrt{M}$, và nó giảm mười lần (@mis:mcp-more-trials). (c) Các trường hợp ngắn hơn khác là tổng có một hình chữ nhật rộng, $\pm 17{,}0$ so với $\pm 19{,}9$ (@sec:mcp-validation), và đồng xu với số không chung rút từ phân bố chữ nhật. Các trường hợp dài hơn khác là tốc độ của viên bi và đầu trên của cường độ tính từ một mức (@mis:mcp-wider). Luật lan truyền giả định một đầu ra chuẩn, nên nó sai theo cả hai chiều.
:::

::: answer exr:mcp-inverse
(b) $x = -\tau \ln(1 - U) = \qty{2.626}{s}$. (c) $x = -1 + \sqrt{2U}$ với $U \le 1/2$ và $x = 1 - \sqrt{2(1 - U)}$ với $U \ge 1/2$; $U = 0{,}731$ cho $x = 0{,}2665$, từ một số ngẫu nhiên đều thay vì hai.
:::

::: solution exr:mcp-inverse
(a) $G$ liên tục và tăng, nên $G^{-1}(U) \le x$ đúng khi và chỉ khi $U \le G(x)$. Với một $U$ phân bố đều, $P(U \le c) = c$ với mọi $c$ giữa 0 và 1. Vậy $P(X \le x) = P(U \le G(x)) = G(x)$.

(b) Đặt $U = 1 - e^{-x/\tau}$ rồi giải: $e^{-x/\tau} = 1 - U$, nên $x = -\tau \ln(1 - U)$. Với $\tau = \qty{2.0}{s}$ và $U = 0{,}731$, $x = -\qty{2.0}{s} \times \ln 0{,}269 = \qty{2.626}{s}$.

(c) Với $U \le 1/2$, $(1 + x)^2 = 2U$ và $x = -1 + \sqrt{2U}$. Với $U \ge 1/2$, $(1 - x)^2 = 2(1 - U)$ và $x = 1 - \sqrt{2(1 - U)}$. Vì $0{,}731 > 1/2$, $x = 1 - \sqrt{0{,}538} = 0{,}2665$. Quy tắc này cần một số ngẫu nhiên đều và một phép khai căn, còn @eq:mcp-rect-tri cần hai số và một phép cộng. Cả hai cho cùng một phân bố.
:::

::: answer exr:mcp-trials-needed
(a) $5{,}8 \times 10^4$. (c) $4{,}2 \times 10^5$. (d) $2 \times 10^5$ và $10^6$.
:::

::: solution exr:mcp-trials-needed
(a) $2u/\sqrt{M} \le \delta$ cho $M \ge (2u/\delta)^2 = (2 \times 6{,}03/0{,}05)^2 = 58\,177$, khoảng $5{,}8 \times 10^4$.

(b) Đầu mút $\eta$ của một khoảng phủ 95 phần trăm là giá trị có $G(\eta) = 0{,}975$, hoặc 0,025. Số đầu ra dưới nó tản cỡ $\sqrt{M \times 0{,}025 \times 0{,}975}$. Một độ dịch $\Delta\eta$ làm số này thay đổi $M g(\eta)\,\Delta\eta$, nên độ dịch ứng với độ tản của số đếm là
$$ \Delta\eta = \frac{\sqrt{0.025 \times 0.975/M}}{g(\eta)} . $$
Với một đầu ra chuẩn, đầu nằm cách giá trị trung bình $1{,}96\,u$, ở đó $g = 0{,}05844/u$. Vậy $\Delta\eta = 0{,}15612/0{,}05844 \times u/\sqrt{M} = 2{,}67\,u/\sqrt{M}$.

(c) $M \ge (2 \times 2{,}67 \times 6{,}03/0{,}05)^2 = 4{,}15 \times 10^5$. Tòa tháp có một đuôi trên dài, nơi $g$ nhỏ hơn so với một đầu ra chuẩn, nên nó cần nhiều lần thử hơn: $5{,}6 \times 10^5$ trong @fig:mcp-settle.

(d) $10^4/0{,}05 = 2 \times 10^5$ và $10^4/0{,}01 = 10^6$.
:::

::: answer exr:mcp-lcg
(a) 1, 6, 31, 156, 13, 66. (b) Các điểm nằm trên 5 đường thẳng song song có hệ số góc 5. (c) Các bộ ba nằm trên 15 mặt phẳng song song.
:::

::: solution exr:mcp-lcg
(a) $5 \times 0 + 1 = 1$, $5 \times 1 + 1 = 6$, $5 \times 6 + 1 = 31$, $5 \times 31 + 1 = 156$, $5 \times 156 + 1 = 781 = 3 \times 256 + 13$, và $5 \times 13 + 1 = 66$.

(b) Giá trị $5x_n + 1$ nằm giữa 1 và 1276. Lấy nó theo môđun 256 là trừ đi $256k$, với $k$ là phần nguyên của $(5x_n + 1)/256$, một số nguyên từ 0 đến 4. Vậy mỗi cặp nằm trên một trong 5 đường thẳng $x_{n+1} = 5x_n + 1 - 256k$, tất cả có hệ số góc 5. Các số lấp đầy cả 256 giá trị, nhưng các cặp để trống phần lớn hình vuông (@fig:mcp-exr-lcg).

(c) $65539^2 = (2^{16} + 3)^2 = 2^{32} + 6 \times 2^{16} + 9$. Theo môđun $2^{31}$, số hạng đầu triệt tiêu, và $6 \times 2^{16} + 9 = 6(2^{16} + 3) - 9 = 6 \times 65539 - 9$. Vậy $x_{n+2} = 65539^2 x_n = (6 \times 65539 - 9)\,x_n = 6x_{n+1} - 9x_n$, tất cả theo môđun $2^{31}$. Chia cho $2^{31}$ để đưa các số về giữa 0 và 1. Khi đó $u_{n+2} - 6u_{n+1} + 9u_n$ là một số nguyên, và vì nó nằm giữa $-6$ và $+10$, nó nhận một trong 15 giá trị. Mọi bộ ba nằm trên một trong 15 mặt phẳng song song trong hình lập phương đơn vị, và một mô phỏng dùng các bộ ba chỉ thấy các mặt phẳng đó.
:::

::: answer exr:mcp-adaptive
(a) Giá trị trung bình là 57,2602 m và $s_\mathrm{b} = \qty{0.0340}{m}$. (b) Không: $2s_\mathrm{b} = \qty{0.068}{m} > \delta$. (c) Khoảng 10 lô; hình cho thấy 13 lô.
:::

::: solution exr:mcp-adaptive
(a) Giá trị trung bình của năm giá trị là 57,2602 m. Các bình phương độ lệch có tổng 0,023131 m², nên theo @eq:mcp-adaptive $s_\mathrm{b} = \sqrt{0{,}023131/(5 \times 4)}\ \mathrm{m} = \qty{0.0340}{m}$.

(b) $2s_\mathrm{b} = \qty{0.068}{m}$, lớn hơn $\delta = \qty{0.05}{m}$, nên giá trị trung bình chưa ổn định.

(c) Phép kiểm tra cần $2s_\mathrm{b}$ giảm theo tỉ số $0{,}05/0{,}068$, nên $n_\mathrm{b}$ phải tăng $(0{,}068/0{,}05)^2 = 1{,}85$ lần, lên khoảng 9,3. Vậy cần khoảng 10 lô. Trong @fig:mcp-settle, đến lô 13 thì giá trị trung bình qua phép kiểm tra, vì chính $s_\mathrm{b}$ cũng tản từ lô này sang lô khác.

(d) Phép kiểm tra giả định rằng các kết quả của các lô là độc lập. Một lô bắt đầu lại từ cùng một hạt giống sẽ lặp lại đúng các lần thử cũ, và các kết quả của nó sẽ khớp chính xác với lô đầu. Khi đó $s_\mathrm{b}$ sẽ bằng không, và phép kiểm tra sẽ qua mà không có thông tin mới nào.
:::

## Dạng phân bố và khoảng phủ

::: answer exr:mcp-sphere
(a) $V = \qty{523.6}{mm^3}$, $u(V) = \qty{157.1}{mm^3}$, từ 215,7 mm³ đến 831,5 mm³. (c) 539,3 mm³. (d) Giá trị trung bình mô phỏng 539 mm³, hoặc trung vị 523 mm³, với khoảng ngắn nhất và tên của nó.
:::

::: solution exr:mcp-sphere
(a) $V = \pi \times 10{,}0^3/6\ \mathrm{mm^3} = \qty{523.60}{mm^3}$. Ở dạng tương đối, $u(V)/V = 3\,u(D)/D = 0{,}30$, nên $u(V) = \qty{157.08}{mm^3}$, và $V \pm 1{,}96\,u$ chạy từ 215,73 mm³ đến 831,47 mm³.

(b) Cả hai khoảng mô phỏng đều nằm cao hơn khoảng của luật lan truyền. Khoảng đối xứng cao hơn 56 mm³ ở đầu dưới và 65 mm³ ở đầu trên. Phép lập phương kéo giãn các đường kính lớn, nên đầu ra có một đuôi dài về bên phải. Độ lệch chuẩn mô phỏng lớn hơn độ lệch chuẩn của luật lan truyền 3 phần trăm.

(c) $\langle V \rangle = (\pi/6)(\mu^3 + 3\mu\sigma^2) = (\pi/6)(1000 + 30)\ \mathrm{mm^3} = \qty{539.31}{mm^3}$, còn mô phỏng cho 539,34 mm³. Độ dịch 15,7 mm³ là số hạng $3\mu\sigma^2$ mà luật lan truyền bỏ đi.

(d) Giá trị trung bình 539 mm³ là kì vọng của $V$, và trung vị 523 mm³ là thể tích ứng với đường kính trung vị. Có thể báo cáo một trong hai, nếu nó được gọi tên. Một đầu ra bị lệch hợp với khoảng ngắn nhất, từ 252 mm³ đến 864 mm³. Với 10 phần trăm trên đường kính, bước tốt hơn là đo $D$ bằng thước cặp.
:::

::: answer exr:mcp-square
(a) $y = 0$ và $u(y) = 0$. (c) Giá trị trung bình 1, độ lệch chuẩn 1,414, khoảng đối xứng từ 0,00098 đến 5,024 và khoảng ngắn nhất từ 0 đến 3,841.
:::

::: solution exr:mcp-square
(a) Ước lượng là $0^2 = 0$, và hệ số độ nhạy $2x$ bằng không tại $x = 0$, nên luật lan truyền cho $u(y) = 0$. Đó là trường hợp độ dốc triệt tiêu của @sec:prp-nonlinear, và tổn hao của máy đo công suất vi ba trong @sec:mcp-validation.

(b) Mật độ của $Y$ lớn nhất ở 0 và giảm dần từ đó. Vậy 95 phần trăm đầu ra dày đặc nhất bắt đầu từ giá trị nhỏ nhất. Do đó khoảng ngắn nhất bắt đầu ở 0, tại $y_{(r)}$ với $r$ gần 1.

(c) $\langle X^2 \rangle = 1$ và $\langle X^4 \rangle = 3$ cho giá trị trung bình 1 và phương sai 2, nên độ lệch chuẩn là $\sqrt{2} = 1{,}414$. $Y \le y$ đúng khi $|X| \le \sqrt{y}$. Khoảng ngắn nhất là $|X| \le 1{,}960$, nên nó chạy từ 0 đến $1{,}960^2 = 3{,}841$. Khoảng đối xứng có $P(|X| \le \sqrt{y}) = 0{,}025$ và 0,975, nên $\sqrt{y} = 0{,}0313$ và 2,2414, và $y = 0{,}00098$ và 5,024. Mô phỏng cho 0,998, 1,411, 5,019 và 3,833, nằm trong độ tản số trị của nó.
:::

::: answer exr:mcp-short-pendulum
(a) $g = \qty{9.870}{m/s^2}$, $u(g) = \qty{0.990}{m/s^2}$, từ 7,929 m/s² đến 11,810 m/s². (b) 0,074 m/s². (c) 0,255 m/s² và 0,334 m/s², nhỏ hơn $\delta$ với một chữ số và lớn hơn nó với hai chữ số. (d) Bấm giờ liền khoảng 50 chu kì.
:::

::: solution exr:mcp-short-pendulum
(a) $g = 4\pi^2 \times 0{,}250/1{,}00^2\ \mathrm{m/s^2} = \qty{9.8696}{m/s^2}$. Ở dạng tương đối, $u(g)/g = \sqrt{(0{,}002/0{,}250)^2 + (2 \times 0{,}05/1{,}00)^2} = 0{,}10032$, nên $u(g) = \qty{0.9901}{m/s^2}$ và $g \pm 1{,}96\,u$ chạy từ 7,929 m/s² đến 11,810 m/s².

(b) $\partial^2 g/\partial T^2 = 24\pi^2 L/T^4 = 6g/T^2 = \qty{59.22}{m/s^4}$, nên độ dịch là $\tfrac{1}{2} \times 59{,}22 \times 0{,}05^2\ \mathrm{m/s^2} = \qty{0.074}{m/s^2}$. Giá trị trung bình mô phỏng nằm trên $g$ một khoảng $9{,}946 - 9{,}870 = \qty{0.076}{m/s^2}$.

(c) Các đầu dưới chênh nhau $8{,}184 - 7{,}929 = \qty{0.255}{m/s^2}$ và các đầu trên chênh nhau $12{,}145 - 11{,}810 = \qty{0.334}{m/s^2}$. Với một chữ số, $u = \qty{1}{m/s^2}$ và $\delta = \qty{0.5}{m/s^2}$, và cả hai hiệu đều nhỏ hơn. Với hai chữ số, $u = \qty{0.99}{m/s^2}$ và $\delta = \qty{0.005}{m/s^2}$, và cả hai hiệu đều lớn hơn nhiều.

(d) Bấm giờ liền 50 chu kì. Sai số do thời gian phản xạ giữ nguyên, nên $u(T)$ giảm xuống 0,001 s, tức 0,1 phần trăm của $T$, và $u(g)$ giảm xuống 0,081 m/s². Khi đó thừa số $1/T^2$ gần với một đường thẳng trên độ trải của $T$. Hai đầu của khoảng mô phỏng nằm trên hai đầu khoảng của luật lan truyền chưa tới 0,0002 m/s², nằm gọn trong $\delta = \qty{0.0005}{m/s^2}$. Với 20 chu kì, chúng vẫn cao hơn khoảng 0,0009 m/s², như thế là quá nhiều.
:::

::: answer exr:mcp-angle
(a) 0,0350 ở 45 độ. (b) Cho đến khoảng 70 độ. (c) Có.
:::

::: solution exr:mcp-angle
(a) $\partial h/\partial d = \tan\theta$ và $\partial h/\partial\theta = d/\cos^2\theta$. Khi chia cho $h = d\tan\theta$, đạo hàm thứ hai cho $1/(\sin\theta\cos\theta)$, và dạng tương đối cộng hai số hạng theo tổng bình phương. Số hạng của góc nhỏ nhất ở nơi $\sin\theta\cos\theta = \tfrac{1}{2}\sin 2\theta$ lớn nhất, tức ở 45 độ. Ở đó $u(h)/h = \sqrt{0{,}002^2 + (0{,}017453/0{,}5)^2} = 0{,}0350$.

(b) Ở 70 độ mô phỏng nằm trên luật lan truyền 0,6 phần trăm, ở 75 độ 1,2 phần trăm và ở 85 độ 18 phần trăm. Vậy chúng khớp nhau trong phạm vi 1 phần trăm cho đến khoảng 70 độ.

(c) Có. Cả hai cho 0,0350 ở 45 độ, nơi mô hình gần tuyến tính nhất trên độ trải của góc. Ở đó mô phỏng khớp với @eq:prp-best-angle.
:::

## Tương quan và phép xác nhận

::: answer exr:mcp-correlated-sum
(a) $x_1 = 1{,}1813$ và $x_2 = 1{,}6106$. (b) 0,632 và 1,897. (c) 1,414 cho cả hai: quá lớn với hiệu và quá nhỏ với tổng.
:::

::: solution exr:mcp-correlated-sum
(a) $x_1 = z_1 = 1{,}1813$ và $x_2 = 0{,}8 \times 1{,}1813 + \sqrt{1 - 0{,}64} \times 1{,}1093 = 0{,}9450 + 0{,}6656 = 1{,}6106$.

(b) $u^2(X_1 \mp X_2) = 1 + 1 \mp 2 \times 0{,}8$, nên $u(X_1 - X_2) = \sqrt{0{,}4} = 0{,}632$ và $u(X_1 + X_2) = \sqrt{3{,}6} = 1{,}897$.

(c) Không có tương quan, cả hai đều cho $\sqrt{2} = 1{,}414$. Độ bất định của hiệu sẽ lớn gấp 2,2 lần giá trị đúng, còn độ bất định của tổng nhỏ hơn giá trị đúng 25 phần trăm.
:::

::: answer exr:mcp-jcgm-wide
(a) $u(y) = 10{,}149$, từ $-19{,}89$ đến $+19{,}89$. (b) 17,32 và 16,45. (d) $k = 1{,}68$.
:::

::: solution exr:mcp-jcgm-wide
(a) $u^2(y) = 1 + 1 + 1 + 100 = 103$, nên $u(y) = 10{,}149$ và $\pm 1{,}96\,u = \pm 19{,}89$.

(b) Một hình chữ nhật độ lệch chuẩn 10 có nửa độ rộng $a = 10\sqrt{3} = 17{,}32$. Phần 95 phần trăm ở giữa của nó là $\pm 0{,}95\,a = \pm 16{,}45$.

(c) Ba đầu vào nhỏ làm mờ các mép sắc của hình chữ nhật rộng. Chúng thêm một ít độ trải, đẩy hai đầu ra xa hơn 16,45, nhưng đầu ra vẫn phẳng ở giữa với hai sườn ngắn, khác xa hình chuông. Vì vậy nửa độ rộng 95 phần trăm của nó, 17,02, nằm hơi cao hơn của hình chữ nhật và thấp hơn nhiều so với 19,89 của luật lan truyền.

(d) $k = 17{,}0165/10{,}149 = 1{,}68$, gần với hệ số 1,65 của một hình chữ nhật thuần túy.
:::

::: answer exr:mcp-intensity-small
(a) Từ 0,9097 đến 1,0903, và từ 0,5487 đến 1,4513. (b) 0,0035 và 0,0037; 0,086 và 0,116. (c) Ở 0,2 dB nó đạt tới một chữ số và không đạt tới hai. Ở 1,0 dB nó không đạt ở cả hai.
:::

::: solution exr:mcp-intensity-small
(a) $u(Y) = 0{,}2303 \times u(\Delta L)$, tức là 0,04605 và 0,2303. Vậy $1 \pm 1{,}96\,u$ chạy từ 0,9097 đến 1,0903, và từ 0,5487 đến 1,4513.

(b) Ở 0,2 dB, $d_\mathrm{low} = 0{,}9132 - 0{,}9097 = 0{,}0035$ và $d_\mathrm{high} = 1{,}0940 - 1{,}0903 = 0{,}0037$. Ở 1,0 dB, $0{,}6351 - 0{,}5487 = 0{,}086$ và $1{,}5669 - 1{,}4513 = 0{,}116$.

(c) Ở 0,2 dB, $u = 0{,}046$ cho $\delta = 0{,}0005$ và luật lan truyền không đạt tới hai chữ số; $u = 0{,}05$ cho $\delta = 0{,}005$ và nó đạt tới một chữ số. Ở 1,0 dB, $u = 0{,}23$ cho $\delta = 0{,}005$ và $u = 0{,}2$ cho $\delta = 0{,}05$, và $d_\mathrm{high}$ vượt cả hai.

(d) $\ln Y$ có phân bố chuẩn với $\sigma = 0{,}2303 \times u(\Delta L)$, nên các đầu là $e^{\pm 1{,}96\sigma}$: 0,9137 và 1,0945 ở 0,2 dB, 0,6368 và 1,5703 ở 1,0 dB. Các đầu mô phỏng nằm cách chúng không quá 0,0005 và 0,004. Với một đầu ra chuẩn, một đầu tản khoảng $2{,}67\,u/\sqrt{M}$, tức là 0,0004 ở 0,2 dB, nhỏ hơn $\delta/5 = 0{,}001$ cho một chữ số. Phép kiểm tra tới hai chữ số cần $\delta/5 = 0{,}0001$, mà $10^5$ lần thử không đạt được, nhưng $d$ của nó, 0,0035, nằm cao hơn $\delta$ rất nhiều.
:::

::: answer exr:mcp-lab-own
Với bảng tổng hợp mô phỏng của @sec:mcp-milestone-lab: $\tilde{y} = \qty{9.8085}{m/s^2}$, $u(\tilde{y}) = \qty{0.0193}{m/s^2}$ và khoảng từ 9,7716 m/s² đến 9,8455 m/s²; luật lan truyền đạt tới một chữ số và không đạt tới hai.
:::

::: solution exr:mcp-lab-own
(a) Các số đọc của một thang chia hoặc một thước dây là các hình chữ nhật có nửa độ rộng bằng nửa vạch chia nhỏ nhất. Cấp chính xác của một dụng cụ là một hình chữ nhật có nửa độ rộng bằng dung sai đã nêu của nó, và một phán đoán như điểm cân bằng là một hình chữ nhật trên khoảng mà bạn tin. Giá trị trung bình của $n$ số đọc là một phân bố $t$ với $n - 1$ bậc tự do, có thang $s/\sqrt{n}$. Một sai số mà hai đầu vào cùng chịu được rút một lần cho mỗi lần thử và dùng cho cả hai.

(b) Với bảng tổng hợp mô phỏng, $10^6$ lần thử cho $\tilde{y} = \qty{9.808528}{m/s^2}$ và $u(\tilde{y}) = \qty{0.019332}{m/s^2}$. Khoảng đối xứng chạy từ 9,771571 m/s² đến 9,845477 m/s², và khoảng ngắn nhất khớp với nó tới $10^{-5}$ m/s².

(c) Luật lan truyền cho từ 9,770663 m/s² đến 9,846321 m/s², nên $d_\mathrm{low} = \qty{0.00091}{m/s^2}$ và $d_\mathrm{high} = \qty{0.00084}{m/s^2}$. Nó đạt với $\delta = \qty{0.005}{m/s^2}$ và không đạt với $\delta = \qty{0.0005}{m/s^2}$.

(d) Chạy lại với chỉ phán đoán đó thay đổi, và so sánh bốn kết quả. Trong bảng tổng hợp mô phỏng, một $r_\mathrm{g}^2$ chuẩn thay cho một hình chữ nhật làm các đầu của khoảng dịch đi nhiều nhất 0,00003 m/s², nên phán đoán đó hầu như không quan trọng. Điểm cân bằng cho phần lớn $u(d)$, và một thay đổi nửa độ rộng của nó làm dịch cả $u(\tilde{y})$ lẫn khoảng.
:::

::: hint exr:mcp-lab-own
Đặt mỗi đầu vào trong một cột riêng gồm $10^6$ hàng, mỗi hàng một giá trị rút, và mô hình ở cột kế tiếp. Rút cấp chính xác của thước dây một lần cho mỗi hàng và cộng nó vào cả hai chiều dài. Sắp xếp cột $g$, và đọc các hàng $25\,000$ và $975\,000$.
:::

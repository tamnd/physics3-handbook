---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/02-series/exercises.md
source_hash: "81090357"
translator: agent
reviewed_by: ""
---

## Tốc độ biến thiên và chuỗi

::: exercise exr:ser-predict-check {level=1 kind=computation}
Quay lại bốn con lắc của @fig:ser-predict. (a) Với @eq:ser-period-series đến hiệu chỉnh thứ hai, tính $T/T_0$ tại $10^\circ$, $30^\circ$, $60^\circ$ và $90^\circ$, và so sánh với các giá trị chính xác của @sec:ser-pendulum. (b) Theo hiệu chỉnh đầu tiên, $T = T_0$ đúng đến 1 phần trăm cho tới biên độ nào? (c) Con lắc ở $90^\circ$ phải thực hiện bao nhiêu chu kì thì mới chậm hơn con lắc ở $10^\circ$ nửa chu kì? So sánh với các dự đoán của bạn.
:::

::: exercise exr:ser-ball-video {level=1 kind=computation}
Một điện thoại quay một quả bóng ném thẳng lên, và nhờ một cây thước trong khung hình, ta đọc được độ cao của bóng sau mỗi \qty{0.1}{s}, làm tròn đến xentimét (@fig:ser-exr-ball):

| $t$ (s) | 0,0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ (m) | 1,20 | 1,55 | 1,80 | 1,96 | 2,02 | 1,97 | 1,83 | 1,60 | 1,26 |

(a) Tìm tốc độ tại $t = 0{,}1$ đến \qty{0.7}{s} bằng các sai phân trung tâm. (b) Khi nào quả bóng ở điểm cao nhất? (c) Tìm gia tốc bằng các sai phân bậc hai, @eq:ser-second-difference. Tại sao các giá trị tản ra khoảng \qty{1}{m/s^2}? (d) Tìm hệ số góc của các tốc độ ở (a) theo thời gian từ tốc độ đầu tiên và tốc độ cuối cùng, và so sánh với $g$.
:::

::: figure fig:ser-exr-ball {fig=f3-02-exr-ball width=0.7}
Các độ cao của một quả bóng ném lên, đọc sau mỗi \qty{0.1}{s} từ một video, theo thời gian từ 0 đến \qty{0.8}{s}. Các điểm nằm gần một parabol có đỉnh gần \qty{0.41}{s}.
:::

::: exercise exr:ser-rounding-step {level=2 kind=derivation}
Một sai phân trung tâm với bước $h$ có sai số $h^2\lvert f''' \rvert/6$ do đường cong, theo @eq:ser-difference-errors, và sai số $\delta/h$ do các số đọc có sai số $\delta$. (a) Chứng tỏ rằng tổng nhỏ nhất tại $h = (3\delta/\lvert f''' \rvert)^{1/3}$. (b) Một máy tính tìm đạo hàm của $\sin t$ tại $t = 1$ với $\delta = 10^{-16}$. Tìm bước tốt nhất và sai số nhỏ nhất, và so sánh với @fig:ser-differences. (c) Quả nặng của một con lắc chuyển động theo $x = A\cos(\pi t)$, với $A = \qty{0.20}{m}$ và $t$ tính bằng giây, và từ video ta đọc được $x$ chính xác đến \qty{2}{mm}. Với bước nào thì tốc độ tìm được tốt nhất, và sai số khi đó là bao nhiêu?
:::

::: exercise exr:ser-cos-series {level=1 kind=computation}
(a) Tìm chuỗi Taylor của $\cos x$ tại 0 từ các đạo hàm của $\cos$, và kiểm tra từng số hạng rằng đó chính là đạo hàm của chuỗi của $\sin x$. (b) Tính $\cos 0{,}3$ với ba và với bốn số hạng, rồi so sánh với giá trị trên máy tính.
:::

::: exercise exr:ser-tan-series {level=1 kind=derivation}
(a) Chia chuỗi của $\sin x$ cho chuỗi của $\cos x$, để tìm $\tan x = x + x^3/3 + \dots$ (b) So sánh $\tan 0{,}2$ với hai số hạng. (c) $\tan\theta \approx \theta$ đúng đến 1 phần trăm cho tới góc nào? So sánh với $14^\circ$ của $\sin\theta \approx \theta$ (@ex:ser-one-percent).
:::

::: exercise exr:ser-euler-series {level=2 kind=derivation}
(a) Đặt $x = i\varphi$ vào chuỗi của $e^x$, @eq:ser-exp. Dùng $i^2 = -1$, và tách các số hạng thành những số hạng có $i$ và những số hạng không có. Chứng tỏ rằng $e^{i\varphi} = \cos\varphi + i\sin\varphi$, công thức Euler của Chương 1. (b) Nhân ba số hạng đầu của $e^{i\varphi}$ với ba số hạng đầu của $e^{-i\varphi}$. Chứng tỏ rằng $\lvert e^{i\varphi} \rvert^2 = 1$ đến số hạng $\varphi^4$, và cho biết số hạng $\varphi^4$ có nghĩa gì.
:::

::: exercise exr:ser-ln-terms {level=2 kind=computation}
(a) Bạn cần bao nhiêu số hạng của chuỗi của $\ln(1 + x)$ để có $\ln 1{,}5$ với sai số dưới $10^{-6}$? Dùng cận cho chuỗi đan dấu của @sec:ser-error. (b) Viết $\ln 2 = -\ln(1 - \tfrac12)$, một chuỗi có các số hạng dương $(\tfrac12)^n/n$. Chặn phần còn lại sau $n$ số hạng bằng một cấp số nhân, và tìm xem cần bao nhiêu số hạng để sai số dưới $10^{-6}$. (c) Chuỗi tại $x = 1$ cũng có tổng là $\ln 2$. Để đạt cùng độ chính xác thì cần khoảng bao nhiêu số hạng?
:::

## Tham số nhỏ

::: exercise exr:ser-mountain-g {level=1 kind=context}
Đỉnh Everest cao \qty{8849}{m} so với mực nước biển. Lấy $R = \const{R_E_mean}$. (a) Ở bậc nhất, $g$ ở đó nhỏ hơn bao nhiêu phần trăm? (b) Một đồng hồ quả lắc chạy đúng ở mực nước biển được mang lên đỉnh. Mỗi ngày nó chạy chậm bao nhiêu giây? (c) Ở đây bậc nhất có đủ tốt không? Tính độ lớn của số hạng tiếp theo.
:::

::: exercise exr:ser-horizon {level=1 kind=derivation}
Mắt bạn ở độ cao $h$ trên một mặt biển lặng, và tia nhìn chạm mặt biển ở đường chân trời (@fig:ser-exr-horizon). (a) Chứng tỏ rằng khoảng cách đến đường chân trời là $d = \sqrt{2Rh + h^2}$, và ở bậc dẫn đầu $d = \sqrt{2Rh}$. Tham số nhỏ là gì? (b) Tìm $d$ với $h = \qty{1.7}{m}$, với một tòa tháp cao \qty{100}{m}, và với ISS ở \qty{400}{km}. Với trường hợp nào thì bậc dẫn đầu không đúng đến 1 phần trăm?
:::

::: figure fig:ser-exr-horizon {fig=f3-02-exr-horizon width=0.7}
Một con mắt ở độ cao $h$ trên mặt biển. Tia nhìn đến đường chân trời chạm Trái Đất, bán kính $R$, vuông góc với bán kính. Khoảng cách $d$ là một cạnh của một tam giác vuông có các cạnh góc vuông $R$ và $d$ và cạnh huyền $R + h$.
:::

::: exercise exr:ser-dipole-side {level=2 kind=derivation}
Một lưỡng cực có các điện tích $+q$ và $-q$ cách nhau một khoảng $d$ (@fig:ser-exr-dipole-side). (a) Chứng tỏ rằng ở khoảng cách $r$ trên đường trung trực của lưỡng cực, điện trường là $E = \dfrac{qd}{4\pi\varepsilon_0}\,(r^2 + d^2/4)^{-3/2}$, song song với lưỡng cực. (b) Khai triển theo $d/r$, và tìm trường xa cùng hiệu chỉnh đầu tiên. (c) Tại $r = 5d$, so sánh điện trường bậc nhất với điện trường chính xác. Hiệu chỉnh lớn hơn hay nhỏ hơn so với trên trục (@ex:ser-dipole-five)?
:::

::: figure fig:ser-exr-dipole-side {fig=f3-02-exr-dipole-side width=0.7}
Một lưỡng cực với $+q$ và $-q$ cách nhau một khoảng $d$, và một điểm trên đường trung trực, ở khoảng cách $r$. Điện trường của hai điện tích cộng lại thành một điện trường song song với lưỡng cực.
:::

::: exercise exr:ser-thermal {level=1 kind=computation}
Một khối lập phương bằng nhôm được nung nóng thêm \qty{50}{K}. Mỗi cạnh dài thêm một phần $\alpha\,\Delta T$, với $\alpha = \qty{2.3e-5}{K^{-1}}$. (a) Chứng tỏ bằng quy tắc nhị thức rằng thể tích tăng thêm một phần $3\alpha\,\Delta T$, và tính phần tăng đó. (b) Tính phần tăng chính xác, và sai số của bậc nhất. (c) Khối lượng riêng giảm một phần bao nhiêu?
:::

::: exercise exr:ser-gps {level=2 kind=context}
Các đồng hồ của vệ tinh GPS chuyển động trên các quỹ đạo bán kính $r = \qty{26560}{km}$. Hai hiệu ứng tương đối tính làm nhịp của các đồng hồ này khác với đồng hồ trên mặt đất [@ashby2003]. Ở bậc nhất, một đồng hồ chuyển động chạy chậm đi một phần $v^2/(2c^2)$, và một đồng hồ ở cao hơn trong trường hấp dẫn của Trái Đất chạy nhanh lên một phần $(GM/c^2)(1/R - 1/r)$. (a) Tìm tốc độ $v = \sqrt{GM/r}$ của một vệ tinh. (b) Tìm hai hiệu ứng tính bằng micrô giây mỗi ngày, với $R = \const{R_E_mean}$, và tổng của chúng. (c) Hai tham số nhỏ là gì, và tại sao bậc nhất là đủ? (d) Ánh sáng đi được khoảng \qty{30}{cm} trong một nanô giây. Nếu cả một ngày không hiệu chỉnh, vị trí sẽ sai lệch bao xa?
:::

## Sai số và con lắc

::: exercise exr:ser-cos-bound {level=1 kind=computation}
(a) Dùng @eq:ser-remainder-bound để chứng tỏ rằng $\lvert \cos\theta - (1 - \theta^2/2) \rvert \le \theta^4/24$. Tại sao lũy thừa là 4 chứ không phải 3? (b) Tính sai số và cận tại $\theta = 0{,}1$, $0{,}5$ và $1$.
:::

::: exercise exr:ser-clock-amplitude {level=2 kind=context}
Một đồng hồ quả lắc được chỉnh để chạy đúng khi con lắc dao động đến $4^\circ$. Vào mùa đông, dầu đặc lại, và biên độ giảm xuống $3{,}5^\circ$. (a) Đồng hồ chạy nhanh hay chậm, và bao nhiêu giây mỗi ngày? (b) Biên độ phải ổn định đến mức nào, quanh $4^\circ$, để đồng hồ chạy đúng đến \qty{1}{s} mỗi ngày? (c) Tại sao thợ đồng hồ thích dùng biên độ nhỏ?
:::

::: exercise exr:ser-go-period {level=2 kind=computation}
Viết một chương trình ngắn, bằng Go hoặc bằng một ngôn ngữ bất kì, tính tỉ số $T/T_0$ của một con lắc. (a) Lập trình @eq:ser-period-agm với AGM của @eq:ser-agm, và chuỗi @eq:ser-period-series đến hiệu chỉnh đầu tiên và hiệu chỉnh thứ hai. In ra cả ba tại $10^\circ$, $30^\circ$, $60^\circ$, $90^\circ$, $120^\circ$, $150^\circ$ và $170^\circ$. (b) Kiểm tra AGM với tích phân @eq:ser-period-integral bằng quy tắc điểm giữa. Cần bao nhiêu điểm để được mười chữ số tại $90^\circ$? (c) Tìm các biên độ mà tại đó hai chuỗi sai 1 phần trăm.
:::

::: exercise exr:ser-charges {level=2 kind=computation}
Hai quả cầu nhỏ, mỗi quả có điện tích $Q = \qty{1.0e-8}{C}$, được giữ cố định ở khoảng cách $d = \qty{5.0}{cm}$ về hai phía của trung điểm một sợi dây thẳng. Một hạt nhỏ khối lượng $m = \qty{1.0}{g}$ có điện tích $q = \qty{1.0e-8}{C}$ trượt không ma sát trên sợi dây giữa chúng (@fig:ser-exr-charges). (a) Viết thế năng của hạt ở khoảng cách $x$ từ trung điểm, và khai triển đến số hạng $x^2$. (b) Tìm độ cứng, tần số góc và chu kì của các dao động nhỏ. (c) Nếu không có sợi dây, trung điểm có là một điểm cân bằng bền của hạt không? Khai triển năng lượng theo một bước nhỏ vuông góc với sợi dây.
:::

::: figure fig:ser-exr-charges {fig=f3-02-exr-charges width=0.7}
Hai điện tích cố định $Q$ tại $x = -d$ và $x = +d$, và một hạt có điện tích $q$ trên một sợi dây giữa chúng, ở khoảng cách $x$ từ trung điểm. Hai lực đẩy đưa hạt trở về trung điểm.
:::

::: exercise exr:ser-swing-estimate {level=1 kind=estimation}
Ước lượng chu kì của một chiếc xích đu ở sân chơi khi đẩy nhẹ và khi đu đến $45^\circ$. Trong mỗi trường hợp, một đứa trẻ đu được bao nhiêu lần trong mười phút? Một phụ huynh đẩy theo một nhịp đều có cảm nhận được sự khác biệt không?
:::

## Bài toán có số liệu và nhiều bước

::: exercise exr:ser-lab-g {level=2 kind=data}
Dùng các số đọc mô phỏng của @lab:ser-big-swing, với $L = \qty{0.900(2)}{m}$. (a) Tìm $g$ từ chu kì tại $10^\circ$ như thể nó là $T_0$. (b) Hiệu chỉnh chu kì tại $10^\circ$ bằng số hạng đầu tiên của @eq:ser-period-series, và tìm lại $g$ cùng với độ bất định. (c) Khớp $T = T_0 + B\theta_0^2$ với ba biên độ nhỏ nhất, và tìm $g$. (d) Tìm $g$ từ chu kì tại $80^\circ$ với tỉ số chính xác $T/T_0 = 1{,}1375$. Độ bất định nào giới hạn giá trị này?
:::

::: exercise exr:ser-wgs84 {level=2 kind=data}
Hệ Trắc địa Thế giới 1984 tính trọng lực chuẩn trên ellipsoid quy chiếu ở vĩ độ $\varphi$ bằng công thức dạng đóng của Somigliana [@nima2000, Chapter 4],
$$ \gamma = \gamma_e\,\frac{1 + k\sin^2\varphi}{\sqrt{1 - e^2\sin^2\varphi}} , $$
với $\gamma_e = \qty{9.7803253359}{m/s^2}$ ở xích đạo, $k = 0{,}00193185265241$ và $e^2 = 0{,}00669437999014$. (a) Tính $\gamma$ tại $0^\circ$, tại Hà Nội ($21{,}03^\circ$), tại $45^\circ$ và tại $90^\circ$. Kiểm tra rằng giá trị ở cực là $\gamma_p = \qty{9.8321849378}{m/s^2}$. (b) Khai triển theo tham số nhỏ $s = \sin^2\varphi$ đến bậc nhất, và chứng tỏ rằng $\gamma \approx \gamma_e\left(1 + (k + e^2/2)\,s\right)$. (c) Tìm sai số của (b) ở mỗi vĩ độ, tính bằng micrômét trên giây bình phương (các nhà trắc địa dùng miligal, bằng \qty{10}{µm/s^2}). (d) Tìm số hạng chứa $s^2$. Một trọng lực kế tốt đọc được đến khoảng \qty{0.1}{µm/s^2}. Với máy đó thì cần khai triển đến bậc nào (@fig:ser-exr-wgs84)?
:::

::: figure fig:ser-exr-wgs84 {fig=f3-02-exr-wgs84 width=0.85}
(a) Trọng lực chuẩn của WGS 84 theo vĩ độ từ $0^\circ$ đến $90^\circ$, từ \qty{9.7803}{m/s^2} ở xích đạo đến \qty{9.8322}{m/s^2} ở cực. (b) Sai số của chuỗi theo $\sin^2\varphi$ đến bậc nhất và đến bậc hai, tính bằng micrômét trên giây bình phương, trên thang logarit: ở cực là \qty{229}{µm/s^2} và \qty{1.2}{µm/s^2}.
:::

::: exercise exr:ser-large-amplitude {level=3 kind=derivation}
(a) Làm các bước từ @eq:ser-period-angle đến @eq:ser-period-integral: đẳng thức của $\cos\theta$, phép thế $\sin(\theta/2) = \kappa\sin\varphi$, và các vi phân. (b) Gần $180^\circ$ chuỗi không dùng được nữa. Đặt $\kappa' = \cos(\theta_0/2)$, đại lượng này nhỏ ở đó, và chứng tỏ rằng
$$ \frac{T}{T_0} \approx \frac{2}{\pi}\ln\frac{4}{\kappa'} \approx \frac{2}{\pi}\ln\frac{8}{\pi - \theta_0} . $$
(c) So sánh với tỉ số chính xác tại $150^\circ$, $170^\circ$ và $179^\circ$ (@fig:ser-exr-large-amplitude). (d) Một con lắc trên một thanh cứng chiều dài \qty{1.00}{m} được thả ở $179^\circ$. Chu kì dài bao nhiêu?
:::

::: figure fig:ser-exr-large-amplitude {fig=f3-02-exr-large-amplitude width=0.85}
Tỉ số $T/T_0$ theo biên độ từ $90^\circ$ đến $179{,}9^\circ$: tỉ số chính xác (nét liền), chuỗi đến $\theta_0^4$ (nét đứt), và hàm lôgarit của @exr:ser-large-amplitude (nét đứt, kiểu nét thứ hai). Gần $180^\circ$ chuỗi không dùng được, còn gần $90^\circ$ thì hàm lôgarit không dùng được.
:::

::: exercise exr:ser-quartic-well {level=3 kind=derivation}
Một vật khối lượng $m$ chuyển động trong thế năng $U = cx^4$, với $c > 0$. Một vật ở giữa một sợi dây đàn hồi chùng, bị kéo vuông góc với sợi dây, chịu một lực loại này. (a) Tại sao ở đây không dùng được gần đúng điều hòa? (b) Dùng định luật bảo toàn năng lượng để chứng tỏ rằng chu kì ở biên độ $A$ là
$$ T = \frac{4}{A}\sqrt{\frac{m}{2c}} \int_0^1 \frac{\mathrm{d}u}{\sqrt{1 - u^4}} , $$
và tìm tích phân đến ba chữ số bằng quy tắc điểm giữa. (c) Chỉ từ đơn vị của $c$, tìm xem $T$ phụ thuộc vào $A$ như thế nào. Dao động rộng hơn thì mất nhiều thời gian hơn hay ít hơn, và tại sao?
:::

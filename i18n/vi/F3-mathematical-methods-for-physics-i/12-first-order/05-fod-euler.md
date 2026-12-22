---
title: Giải bằng máy tính
source: content/F3-mathematical-methods-for-physics-i/12-first-order/05-fod-euler.md
source_hash: "4563bbc1"
translator: agent
reviewed_by: ""
---

Đặt cốc cà phê cạnh cửa sổ mở vào một buổi sáng ấm, và $T_\mathrm{a}$ thay đổi trong khi cà phê nguội. Một chiếc lá đổi hình dạng khi rơi, và lực cản đổi theo. Phần lớn các phương trình cấp một trong đời thật không có nghiệm viết được thành công thức. Nhưng độ dốc tại mỗi điểm thì vẫn biết, nên máy tính có thể đi theo trường hướng từng bước một. Trong phần này bạn gặp phương pháp đơn giản nhất loại đó và một phương pháp tốt hơn. Bạn đo sai số của chúng trên cốc cà phê, vì ở đó bạn biết nghiệm chính xác.

## Phương pháp Euler

Tại một điểm $(t_n, y_n)$, phương trình @eq:fod-general cho độ dốc $f(t_n, y_n)$. Hãy đi theo độ dốc đó trong một khoảng thời gian ngắn $h$, gọi là *bước*, dọc theo tiếp tuyến @eq:ser-tangent-line:
$$ t_{n+1} = t_n + h , \qquad y_{n+1} = y_n + h\,f(t_n, y_n) . $$ {#eq:fod-euler}
Rồi lấy độ dốc tại điểm mới và lặp lại. Đây là *phương pháp Euler*. Chuỗi các bước đi theo trường hướng, nhưng không hoàn toàn. Mỗi bước giữ nguyên độ dốc lúc bắt đầu bước, trong khi đường cong thật uốn đi (@fig:fod-euler-steps).

::: figure fig:fod-euler-steps {fig=f3-12-euler-steps width=0.8 interactive=euler-steps}
Phương pháp Euler cho cà phê của @ex:fod-coffee: năm bước $h = \qty{6}{min}$, mỗi bước theo độ dốc lúc bắt đầu bước, và nghiệm chính xác (màu nhấn). Chuỗi giảm quá nhanh, vì trong mỗi bước đường cong thật thoải dần, và ở phút thứ ba mươi nó ở \qty{34.888}{°C} so với \qty{37.778}{°C}, thấp hơn \qty{2.890}{°C} (vạch).
:::

Với cà phê, với $\tau = \qty{24.663}{min}$, một bước \qty{3}{min} từ \qty{80}{°C} đi theo độ dốc \qty{-2.4328}{°C/min} tới $80 - 7{,}2984 = \qty{72.7016}{°C}$. Định luật cho $20 + 60\,e^{-3/24{,}663} = \qty{73.1280}{°C}$. Bước này nhân phần nhiệt độ vượt với $1 - h/\tau = 0{,}87836$, trong khi theo định luật nó nhân với $e^{-h/\tau} = 0{,}88547$. Chuỗi của hàm mũ cũng bắt đầu bằng hai số hạng $1 - h/\tau$, và sự khác nhau bắt đầu từ số hạng $h^2/(2\tau^2)$.

## Sai số của một bước và của nhiều bước

Công thức Taylor với phần dư, @eq:ser-remainder, cho biết một bước lệch bao nhiêu. Nếu nghiệm thật đi qua $(t_n, y_n)$, thì
$$ y(t_n + h) = y_n + h\,y'(t_n) + \frac{h^2}{2}\,y''(\xi) $$
với một $\xi$ nào đó giữa $t_n$ và $t_n + h$, và $y'(t_n) = f(t_n, y_n)$. Vậy sai số của một bước là
$$ y(t_n + h) - y_{n+1} = \frac{h^2}{2}\,y''(\xi) , \qquad \left|\, y(t_n + h) - y_{n+1} \right| \le \frac{M h^2}{2} , $$ {#eq:fod-euler-local}
trong đó $M$ là một cận của $|y''|$ trong bước đó. Muốn có cận này, nghiệm phải có đạo hàm cấp hai liên tục. Với bước đầu tiên của cà phê, $y'' = 60/\tau^2\,e^{-t/\tau}$ không vượt quá \qty{0.0986}{°C/min^2}, và cận $Mh^2/2 = \qty{0.444}{°C}$ gần với độ lệch \qty{0.426}{°C}.

Để tới một thời điểm cố định $T$, bạn cần $N = T/h$ bước. Mỗi bước thêm một sai số cỡ $h^2$. Các bước sau mang theo sai số của những bước trước, và tùy phương trình mà chúng nhỏ đi hay lớn lên. Vậy sai số tại $T$ có cỡ $N h^2 = Th$: nó giảm tỉ lệ với bước. Một phương pháp có sai số tại một thời điểm cố định giảm theo $h^p$ là phương pháp *cấp* $p$, và phương pháp Euler là phương pháp cấp 1. Với một $f$ có đạo hàm riêng $\partial f/\partial y$ bị chặn, math3:N1, Chương 13, đưa cách đếm này thành một chứng minh có cận rõ ràng.

## Phương pháp Euler cải tiến

Phương pháp Euler sai vì nó dùng độ dốc ở điểm đầu cho cả bước. Trung bình của các độ dốc ở hai đầu bước thì tốt hơn. Bạn chưa biết điểm cuối, nên trước hết hãy làm một bước Euler thử và lấy độ dốc ở đó. Rồi trở về điểm đầu và bước lại với độ dốc trung bình:
$$ k_1 = f(t_n, y_n) , \quad k_2 = f(t_n + h, y_n + h k_1) , \quad y_{n+1} = y_n + \frac{h}{2}\,(k_1 + k_2) . $$ {#eq:fod-heun}
Đây là *phương pháp Euler cải tiến*. Sai số của nó trong một bước có cỡ $h^3$. Tại một thời điểm cố định sai số có cỡ $h^2$, nên đây là phương pháp cấp 2 (@exr:fod-heun-order). Cái giá phải trả là mỗi bước cần hai độ dốc thay vì một.

::: example ex:fod-euler-error (Mười bước và một trăm bước)
Giải định luật làm nguội của cà phê, $\mathrm{d}T/\mathrm{d}t = -(T - \qty{20}{°C})/\tau$ với $\tau = \qty{24.663}{min}$ và $T(0) = \qty{80}{°C}$, tới phút thứ ba mươi. Dùng phương pháp Euler và phương pháp Euler cải tiến, mỗi phương pháp với 10 và với 100 bước. So sánh với giá trị chính xác $T(\qty{30}{min}) = 20 + 60\,(2/3)^3 = \qty{37.7778}{°C}$.

*Ước lượng.* Năm bước Euler lệch \qty{2.89}{°C} (@fig:fod-euler-steps). Nếu sai số tỉ lệ với $h$, mười bước lệch khoảng \qty{1.4}{°C} và một trăm bước khoảng \qty{0.14}{°C}.

*Euler.* Với $h = \qty{3}{min}$ chuỗi kết thúc tại \qty{36.4013}{°C}, thấp hơn \qty{1.3764}{°C}; với $h = \qty{0.3}{min}$ tại \qty{37.6457}{°C}, thấp hơn \qty{0.1321}{°C}. Bước ngắn hơn mười lần thì sai số nhỏ hơn 10,4 lần.

*Euler cải tiến.* Với $h = \qty{3}{min}$ nó kết thúc tại \qty{37.8363}{°C}, cao hơn \qty{0.0585}{°C}; với $h = \qty{0.3}{min}$ tại \qty{37.77832}{°C}, cao hơn \qty{0.00054}{°C}. Bước ngắn hơn mười lần thì sai số nhỏ hơn 109 lần.

*So sánh khối lượng tính.* Phương pháp cải tiến với 100 bước dùng 200 độ dốc. Phương pháp Euler với 200 bước lệch \qty{0.0659}{°C}, gấp khoảng 120 lần.

*Kiểm tra.* Với 1000 bước sai số Euler là \qty{0.01316}{°C}, lại nhỏ hơn mười lần, và sai số của phương pháp cải tiến là \qty{5.3e-6}{°C}, nhỏ hơn một trăm lần: các độ dốc 1 và 2 của @fig:fod-euler-error a đúng trên cả miền. Mỗi bước Euler kết thúc ở dưới đường cong, vì trong bước đó đường cong thoải dần. Phương pháp cải tiến kết thúc cao hơn một chút. Nó lấy độ dốc thứ hai tại điểm thử, mà điểm này nằm quá thấp, nên độ dốc ở đó chưa đủ dốc.
:::

## Một bước quá dài

Với sự phân rã $\mathrm{d}y/\mathrm{d}t = -y/\tau$, mỗi bước Euler nhân $y$ với $1 - h/\tau$. Với $h < \tau$ thừa số nằm giữa 0 và 1, và chuỗi giảm như nó phải giảm. Với $\tau < h < 2\tau$ thừa số âm nhưng có độ lớn nhỏ hơn 1. Khi đó chuỗi đổi dấu qua mỗi bước, điều mà không vật đang nguội nào làm, nhưng nó vẫn giảm. Với $h > 2\tau$ độ lớn của thừa số vượt quá 1, và chuỗi dao động ngày càng mạnh (@fig:fod-euler-error b). Vậy muốn chuỗi ổn định, phải có $h < 2\tau$. Nếu bài toán có nhiều hằng số thời gian, hằng số ngắn nhất quyết định giới hạn này, dù bạn không quan tâm tới quá trình đó.

::: figure fig:fod-euler-error {fig=f3-12-euler-error width=1}
(a) Độ lớn của sai số ở phút thứ ba mươi của phương pháp Euler và của phương pháp Euler cải tiến cho cà phê của @ex:fod-euler-error, theo bước, trên thang logarit. Các điểm nằm trên các đường có độ dốc 1 và 2. (b) Phương pháp Euler cho một sự phân rã với các bước $1{,}5\,\tau$ (thừa số $-0{,}5$ mỗi bước) và $2{,}5\,\tau$ (thừa số $-1{,}5$, các chấm rỗng), so với đường cong chính xác (màu nhấn). Chuỗi thứ nhất dao động và giảm; chuỗi thứ hai dao động và tăng.
:::

Bước ngắn hơn cũng có cái giá của nó. Mỗi bước tốn thời gian tính, và mỗi bước làm tròn kết quả tới số chữ số mà máy tính giữ. Nếu bước quá nhỏ, sai số làm tròn của rất nhiều bước cộng dồn lại. Khi đó một bước quá ngắn có thể tệ như một bước quá dài. Tập F5 sẽ bàn về sự làm tròn.

::: check chk:fod-euler
1. Làm một bước Euler cho $\mathrm{d}y/\mathrm{d}t = -y$ từ $y(0) = 1$ với $h = 0{,}1$, và so sánh với $e^{-0{,}1}$.
2. Khi bước giảm một nửa, sai số tại một thời điểm cố định giảm mấy lần, với phương pháp Euler và với phương pháp cải tiến?
3. Với một cốc có $\tau = \qty{25}{min}$, bước Euler dài nhất để chuỗi không dao động là bao nhiêu, và bước dài nhất để chuỗi không tăng là bao nhiêu?
:::

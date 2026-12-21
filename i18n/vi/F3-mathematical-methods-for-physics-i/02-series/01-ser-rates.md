---
title: Tốc độ biến thiên
source: content/F3-mathematical-methods-for-physics-i/02-series/01-ser-rates.md
source_hash: "839f8ae1"
translator: agent
reviewed_by: ""
---

Một ô tô chạy trên một con đường, và vị trí $x$ của nó thay đổi theo thời gian $t$. Trong một khoảng thời gian ngắn $\Delta t$ nó dịch chuyển một đoạn $\Delta x$, và tốc độ trung bình của nó trong khoảng thời gian đó là $\Delta x / \Delta t$. Hãy làm cho khoảng thời gian ngắn dần, ngắn dần. Tốc độ trung bình tiến tới một con số, tốc độ tại thời điểm $t$:
$$ v(t) = \frac{\mathrm{d}x}{\mathrm{d}t} = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t} . $$ {#eq:ser-velocity}
Giới hạn này là đạo hàm của $x$ theo $t$, đối tượng của math3:N1, Chương 7. Trên đồ thị của $x$ theo $t$, thương $\Delta x / \Delta t$ là hệ số góc của dây cung nối hai điểm của đường cong. Khi $\Delta t$ nhỏ dần, dây cung trở thành tiếp tuyến, và đạo hàm là hệ số góc của tiếp tuyến (@fig:ser-tangent). Gia tốc là tốc độ biến thiên của vận tốc, $a = \mathrm{d}v/\mathrm{d}t$, đạo hàm bậc hai của vị trí, $\mathrm{d}^2x/\mathrm{d}t^2$.

::: figure fig:ser-tangent {fig=f3-02-tangent width=0.8}
Vị trí $x$ của một ô tô theo thời gian $t$. Dây cung giữa $t$ và $t + \Delta t$ có hệ số góc $\Delta x / \Delta t$, tốc độ trung bình. Khi $\Delta t$ nhỏ dần, dây cung trở thành tiếp tuyến tại $t$ (màu nhấn), có hệ số góc là tốc độ $v(t)$.
:::

Mọi tốc độ biến thiên trong vật lí đều là một đạo hàm loại này. Các ví dụ là tốc độ của một ô tô, tốc độ nguội đi của một cốc cà phê, dòng điện chạy vào một tụ điện và tốc độ thay đổi của áp suất theo độ cao. Sách viết đạo hàm của một hàm $f$ của $x$ là $\mathrm{d}f/\mathrm{d}x$ hoặc $f'(x)$. Đạo hàm bậc hai là $\mathrm{d}^2f/\mathrm{d}x^2$ hoặc $f''(x)$. Một dấu chấm là đạo hàm theo thời gian: $\dot{x} = \mathrm{d}x/\mathrm{d}t$. Một đạo hàm có đơn vị của thương: một vị trí tính bằng mét và một thời gian tính bằng giây cho một tốc độ tính bằng mét trên giây.

## Hệ số góc của một đường cong đo được

Trong một phép đo, bạn không có công thức cho $x(t)$. Bạn có một danh sách các số đọc: vị trí tại các thời điểm $t_0$, $t_0 + h$, $t_0 + 2h$, và cứ thế, như một video cho chúng với một số khung hình cố định mỗi giây. Bước $h$ không thể nhỏ đến không. Vì vậy bạn thay đạo hàm bằng một tỉ sai phân với một bước hữu hạn. Sai phân tiến dùng số đọc tại $t$ và số đọc tiếp theo:
$$ f'(t) \approx \frac{f(t + h) - f(t)}{h} . $$ {#eq:ser-forward}
Sai phân trung tâm dùng các số đọc ở hai bên của $t$:
$$ f'(t) \approx \frac{f(t + h) - f(t - h)}{2h} . $$ {#eq:ser-central}
Cả hai đều tiến tới $f'(t)$ khi $h \to 0$, nhưng với một bước hữu hạn chúng không tốt như nhau. @fig:ser-differences a cho thấy tại sao. Dây cung tiến bắt đầu tại $t$ và nghiêng về phía đường cong ở một bên, nên trên một đường cong bị uốn, hệ số góc của nó là hệ số góc tại một điểm gần $t + h/2$, không phải tại $t$. Dây cung trung tâm cân đối quanh $t$. Trên một parabol nó song song với tiếp tuyến tại $t$, và sai phân trung tâm là chính xác.

::: figure fig:ser-differences {fig=f3-02-differences width=1}
(a) Ba số đọc của một đường cong tại $t - h$, $t$ và $t + h$. Dây cung tiến (nét đứt) và dây cung trung tâm (màu nhấn) so với tiếp tuyến tại $t$ (nét liền). (b) Sai số của hai sai phân với $f(t) = \sin t$ tại $t = 1$, theo bước $h$, trên các trục lôgarit. Sai số của sai phân tiến giảm như $h$, và sai số của sai phân trung tâm giảm như $h^2$. Dưới $h \approx 10^{-5}$ sai số làm tròn của máy tính chiếm ưu thế, và các sai số lại tăng lên.
:::

Các sai số suy ra từ chuỗi Taylor của @sec:ser-taylor. Lúc này, hãy nhận lấy kết quả. Với một bước nhỏ,
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ \frac{f(t + h) - f(t)}{h} - f'(t) \approx \frac{h}{2}\,f''(t) , \qquad \frac{f(t + h) - f(t - h)}{2h} - f'(t) \approx \frac{h^2}{6}\,f'''(t) . $$ {#eq:ser-difference-errors}
Sai phân tiến có sai số tỉ lệ với $h$: giảm bước đi một nửa, và sai số giảm một nửa. Sai phân trung tâm có sai số tỉ lệ với $h^2$: giảm bước đi một nửa, và sai số giảm 4 lần. Sai số của sai phân trung tâm phụ thuộc vào đạo hàm bậc ba, bằng không với một parabol, nên nó chính xác ở đó. Sự rơi của một vật từ trạng thái nghỉ, $y = y_0 - \tfrac12 g t^2$, là một parabol, và sai phân trung tâm cho tốc độ của nó mà không có sai số nào do bước.

## Nhiễu và bước tốt nhất

Một số đọc thật có sai số riêng của nó. Một cây thước trong video cho một độ cao chính xác đến khoảng nửa xentimét, và một đồng hồ bấm giờ cho một thời gian chính xác đến chữ số cuối cùng của nó. Gọi sai số của một số đọc là $\delta$. Sai phân trung tâm chia hiệu của hai số đọc cho $2h$, nên một sai số đọc $\delta$ cho một sai số khoảng $\delta/h$ trong hệ số góc. Bước càng nhỏ, sai số này càng lớn: hai số đọc gần nhau khác nhau rất ít, và nhiễu là một phần lớn của chút ít đó.

Hai sai số kéo theo hai hướng ngược nhau. Một bước lớn làm dây cung lệch khỏi tiếp tuyến, với một sai số khoảng $h^2\lvert f''' \rvert/6$. Một bước nhỏ để nhiễu lọt vào, với một sai số khoảng $\delta/h$. Tổng nhỏ nhất khi hai sai số có cùng độ lớn, gần $h \approx (3\delta/\lvert f''' \rvert)^{1/3}$. Máy tính cũng gặp vấn đề này với sai số làm tròn của chính nó, với $\delta$ cỡ $10^{-16}$ của giá trị: @fig:ser-differences b cho thấy sai số lúc đầu giảm rồi lại tăng khi bước nhỏ dần. @exr:ser-rounding-step tìm bước tốt nhất.

::: example ex:ser-phone-speed (Tốc độ của một điện thoại đang rơi)
Bạn thả một điện thoại từ trạng thái nghỉ xuống một tấm đệm và quay phim nó bằng một điện thoại thứ hai với 60 khung hình mỗi giây, cạnh một thước mét. Cứ ba khung hình một lần, cách nhau \qty{0.05}{s}, bạn đọc độ cao của đáy điện thoại so với tấm đệm, chính xác đến milimét. Ba trong các số đọc là $y_1 = \qty{1.015}{m}$ tại $t_1 = \qty{0.40}{s}$, $y_2 = \qty{0.807}{m}$ tại $t_2 = \qty{0.45}{s}$ và $y_3 = \qty{0.574}{m}$ tại $t_3 = \qty{0.50}{s}$. Tìm tốc độ của điện thoại tại $t_2$.

*Ước lượng.* Một vật rơi từ trạng thái nghỉ có tốc độ $g t_2$, khoảng $10 \times 0{,}45 = 4{,}5$ mét trên giây, hướng xuống.

*Sai phân trung tâm.* Theo @eq:ser-central, với $h = \qty{0.05}{s}$,
$$ v = \frac{y_3 - y_1}{2h} = \frac{\qty{0.574}{m} - \qty{1.015}{m}}{\qty{0.10}{s}} = \qty{-4.41}{m/s} . $$
Dấu trừ cho biết độ cao giảm: điện thoại đi xuống với tốc độ \qty{4.41}{m/s}.

*Sai phân tiến.* @eq:ser-forward với các số đọc tại \qty{0.45}{s} và \qty{0.50}{s} cho $(y_3 - y_2)/h = \qty{-4.66}{m/s}$. Sai phân lùi, với các số đọc tại \qty{0.40}{s} và \qty{0.45}{s}, cho $(y_2 - y_1)/h = \qty{-4.16}{m/s}$. Điện thoại nhanh dần, nên dây cung tiến quá dốc và dây cung lùi quá thoải. Trung bình của chúng là sai phân trung tâm (@fig:ser-phone-drop).

*Kiểm tra.* Với sự rơi tự do từ trạng thái nghỉ, $g t_2 = (\const{g})(\qty{0.45}{s}) = \qty{4.41}{m/s}$, bằng sai phân trung tâm. Sai phân tiến sai một lượng $(h/2)g = (\qty{0.025}{s})(\const{g}) = \qty{0.25}{m/s}$, như @eq:ser-difference-errors nói. Sai số đọc nửa milimét cho sai phân trung tâm một sai số khoảng $\qty{0.0005}{m}/\qty{0.05}{s} = \qty{0.01}{m/s}$.
:::

::: figure fig:ser-phone-drop {fig=f3-02-phone-drop width=0.85}
Độ cao của điện thoại đang rơi trong @ex:ser-phone-speed tại ba khung hình, cách nhau \qty{0.05}{s}, trên đường cong chính xác $y = \qty{1.80}{m} - \tfrac12 g t^2$. Dây cung trung tâm (màu nhấn) song song với tiếp tuyến tại \qty{0.45}{s}; dây cung tiến (nét đứt) dốc hơn.
:::

Đạo hàm bậc hai được tính từ ba số đọc theo cùng cách đó:
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ f''(t) \approx \frac{f(t + h) - 2f(t) + f(t - h)}{h^2} . $$ {#eq:ser-second-difference}
Với các số đọc của @ex:ser-phone-speed, $(0{,}574 - 2 \times 0{,}807 + 1{,}015)/0{,}05^2 = \qty{-10.0}{m/s^2}$. Giá trị đúng là $-g = -\const{g}$. Sai số 2 phần trăm đến từ việc làm tròn các độ cao đến milimét: một sai số đọc $\delta$ cho một sai số lên đến $4\delta/h^2$, ở đây là $4 \times 0{,}0005 / 0{,}0025 = \qty{0.8}{m/s^2}$. Một đạo hàm bậc hai tính từ số liệu khuếch đại nhiễu nhiều hơn nhiều so với một đạo hàm bậc nhất. Để đo $g$ từ một video, thay vào đó hãy khớp một parabol với nhiều số đọc (@exr:ser-ball-video).

## Quy tắc đạo hàm hàm hợp cho một tốc độ biến thiên

Thường bạn biết một đại lượng thay đổi theo một biến như thế nào, và biến đó thay đổi theo thời gian. Quy tắc đạo hàm hàm hợp nối hai tốc độ biến thiên đó:
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \frac{\mathrm{d}f}{\mathrm{d}x} \, \frac{\mathrm{d}x}{\mathrm{d}t} . $$ {#eq:ser-chain}
Hãy đọc nó như tích của hai tốc độ biến thiên. Nếu nhiệt độ của không khí giảm \qty{6.5}{K} sau mỗi kilômét độ cao, và một khí cầu bay lên với tốc độ \qty{5}{m/s}, thì khí cầu cảm thấy nhiệt độ giảm với tốc độ $(\qty{6.5}{K/km})(\qty{0.005}{km/s}) = \qty{0.033}{K/s}$, khoảng \qty{2}{K} mỗi phút.

::: example ex:ser-lift-pressure (Khí áp kế của một điện thoại trong thang máy)
<!-- phb:allow U003 p is the pressure here, not a dipole moment -->
Một điện thoại trong thang máy đọc áp suất không khí bằng khí áp kế của nó. Trong không khí lặng, áp suất giảm theo độ cao $z$ với tốc độ $\mathrm{d}p/\mathrm{d}z = -\rho g$, trong đó $\rho = \qty{1.20}{kg/m^3}$ là khối lượng riêng của không khí. Thang máy đi lên với tốc độ không đổi $v = \qty{3.0}{m/s}$. Số đọc giảm với tốc độ bao nhiêu? Nó giảm bao nhiêu trong một chuyến đi \qty{90}{m}?

*Ước lượng.* Áp suất giảm khoảng $(\qty{1.2}{kg/m^3})(\qty{10}{m/s^2}) = \qty{12}{Pa/m}$ độ cao, và thang máy đi lên \qty{3}{m} mỗi giây, nên khoảng \qty{36}{Pa} mỗi giây.

*Quy tắc đạo hàm hàm hợp.* Theo @eq:ser-chain,
<!-- phb:allow U003 p is the pressure here, not a dipole moment -->
$$ \frac{\mathrm{d}p}{\mathrm{d}t} = \frac{\mathrm{d}p}{\mathrm{d}z}\,\frac{\mathrm{d}z}{\mathrm{d}t} = -\rho g v = -(\qty{1.20}{kg/m^3})(\const{g})(\qty{3.0}{m/s}) = \qty{-35.3}{Pa/s} . $$
Chuyến đi \qty{90}{m} mất \qty{30}{s} (@fig:ser-lift-pressure), và áp suất giảm $(\qty{1.20}{kg/m^3})(\const{g})(\qty{90}{m}) = \qty{1059}{Pa}$, khoảng \qty{10.6}{hPa}.

*Kiểm tra.* Đơn vị: $\mathrm{kg\,m^{-3}} \cdot \mathrm{m\,s^{-2}} \cdot \mathrm{m\,s^{-1}} = \mathrm{kg\,m^{-1}\,s^{-3}} = \mathrm{Pa\,s^{-1}}$. Áp suất ở mực nước biển khoảng \qty{1013}{hPa}, nên chuyến đi làm nó thay đổi 1 phần trăm. Ứng dụng phyphox [@staacks2018] hiện áp suất chính xác đến \qty{0.01}{hPa}, nên dễ thấy một chuyến đi qua một tầng. Đọc theo chiều ngược lại, tốc độ biến thiên của áp suất cho tốc độ của thang máy.
:::

::: figure fig:ser-lift-pressure {fig=f3-02-lift-pressure width=0.85}
Mô hình của @ex:ser-lift-pressure: áp suất mà một điện thoại đọc được trong một thang máy đi lên \qty{90}{m} với tốc độ \qty{3.0}{m/s}, theo thời gian. Hệ số góc của phần thẳng là $-\rho g v = \qty{-35.3}{Pa/s}$ (màu nhấn). Lúc đầu và lúc cuối thang máy tăng tốc và giảm tốc, và đường cong bị uốn.
:::

::: check chk:ser-rates
1. Một người đi xe đạp ở $x = \qty{0}{m}$, \qty{12.0}{m} và \qty{26.0}{m} tại $t = \qty{0}{s}$, \qty{2}{s} và \qty{4}{s}. Tìm tốc độ của cô ấy tại \qty{2}{s} bằng sai phân trung tâm, và gia tốc của cô ấy bằng @eq:ser-second-difference.
2. Với $h = 0{,}1$, tìm sai phân tiến và sai phân trung tâm của $e^x$ tại $x = 0$. So sánh sai số của chúng với @eq:ser-difference-errors.
3. Một quả bóng bay bán kính $r$ lớn lên với tốc độ \qty{2}{mm/s}. Thể tích của nó tăng với tốc độ bao nhiêu khi $r = \qty{10}{cm}$?
:::

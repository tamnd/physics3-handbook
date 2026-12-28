---
title: Hàm Green từ các mode
source: content/F4-mathematical-methods-for-physics-ii/11-green/06-grn-modes.md
source_hash: "a862a368"
translator: agent
reviewed_by: ""
---

Sợi dây căng giữa hai cái cột có các mode, tức các hàm sin của Chương 8, và mọi hình dạng bằng không ở hai cột đều là tổng của chúng. Hình lều là một hình dạng như thế. Vậy hình lều phải là một tổng các hàm sin. Viết nó thành tổng ấy cho ta con đường thứ hai tới hàm Green, dùng được mỗi khi đã biết các mode, và nó cho thấy ngay điều gì xảy ra khi tải bị rung đúng tần số của một mode.

## Hình lều là một tổng các hàm sin

Theo @eq:grn-string, sợi dây tuân theo $-G'' = \delta(x - x')$ với $G = 0$ ở cả hai cột. Các mode của nó là $X_n = \sin(n\pi x/L)$, với $-X_n'' = (n\pi/L)^2X_n$, và theo @eq:stl-orthogonality chúng trực giao với chuẩn $L/2$. Viết $G = \sum_n c_n X_n(x)$ rồi thay vào phương trình:
$$ \sum_{n=1}^{\infty} c_n\Bigl(\frac{n\pi}{L}\Bigr)^2 X_n(x) = \delta(x - x') . $$
Nhân với $X_m(x)$ và lấy tích phân dọc sợi dây. Vế trái chỉ còn lại số hạng $n = m$, cho $c_m(m\pi/L)^2L/2$. Ở vế phải, hàm delta nhặt ra $X_m(x')$. Vậy
$$ G(x, x') = \frac{2}{L}\sum_{n=1}^{\infty}\frac{\sin(n\pi x/L)\,\sin(n\pi x'/L)}{(n\pi/L)^2} . $$ {#eq:grn-modes}
Mỗi mode góp mặt với giá trị của nó tại chỗ đặt tải, giá trị tại chỗ ta nhìn, và nghịch đảo trị riêng của nó. Có hai điều đọc ra được ngay. Tổng không đổi khi đổi chỗ $x$ và $x'$, đó là tính thuận nghịch @eq:grn-reciprocity, chẳng tốn chút công nào. Và các mode cao có trị riêng lớn nên góp mặt yếu, vì thế những sóng ngắn, cứng, chỉ thêm rất ít vào độ võng. Các bước ấy dùng được cho mọi bài toán Sturm-Liouville: hàm Green là tổng của $X_n(x)X_n(x')/(N_n\lambda_n)$ trên các mode của bài toán.

Cần bao nhiêu mode để có một hình lều? Một túi \qty{50}{g} ở giữa sợi dây của @fig:grn-opening làm dây võng \qty{24.5}{mm}. Riêng mode đầu tiên đã cho $8/\pi^2 = \qty{81.1}{\%}$ con số ấy. Mode 2 và mode 4 bằng không ở giữa dây nên không thêm gì ở đó, còn các mode 1, 3 và 5 cộng lại cho \qty{93.3}{\%}. Khi túi ở \qty{30}{cm}, hình lều bị lệch, và các hàm sin cần lâu hơn mới dựng được góc của nó. Dưới túi, một mode cho \qty{9.94}{mm} trong số \qty{18.4}{mm}, hai mode cho \qty{14.9}{mm}, mười mode cho \qty{17.5}{mm} và năm mươi mode cho \qty{18.2}{mm} (@fig:grn-modes). Các số hạng giảm như $1/n^2$, nên tổng hội tụ, nhưng ở góc thì hội tụ chậm. Với một tải trơn, như độ võng do trọng lượng riêng trong @eq:grn-sag, các số hạng giảm như $1/n^3$, và ba mode là quá đủ.

::: figure fig:grn-modes {fig=f4-11-modes width=1}
Hình lều của một túi \qty{50}{g} ở \qty{30}{cm} trên sợi dây của @fig:grn-opening, dựng từ các mode theo @eq:grn-modes, với độ võng vẽ hướng xuống, tính bằng milimét. (a) Tổng của một, hai và mười mode theo vị trí trên dây, cùng hình lều (nét đứt). Tổng mười mode có góc tròn và những gợn nhỏ. (b) Độ võng dưới túi theo số mode: \qty{9.94}{mm} với một mode, \qty{14.9}{mm} với hai và \qty{17.5}{mm} với mười, nhích dần tới \qty{18.4}{mm} của hình lều (đường mảnh).
:::

## Cộng hưởng là một cực điểm

Bây giờ hãy rung tải. Một lực $F_0\cos\omega t$ tại điểm $x'$ làm sợi dây dao động theo $U(x)\cos\omega t$, và phương trình sóng trở thành $-F_\mathrm{T}U'' - \mu\omega^2U = F_0\,\delta(x - x')$. Với $k = \omega/c$, hàm Green của nó, dựng từ các mode như trên, là
$$ G_\omega(x, x') = \frac{2}{L}\sum_{n=1}^{\infty}\frac{\sin(n\pi x/L)\,\sin(n\pi x'/L)}{(n\pi/L)^2 - k^2} , \qquad U = \frac{F_0}{F_\mathrm{T}}\,G_\omega(x, x') . $$ {#eq:grn-modes-omega}
Với $k = 0$, đây lại là hình lều. Khi $k$ tăng, mỗi mẫu số nhỏ đi, và tại $k = n\pi/L$ một trong chúng bằng không. Ở đó hàm Green vô hạn: nó có một cực điểm, tại tần số $f_n = nc/(2L)$ của mode $n$. Đó là cộng hưởng, nhìn qua hàm Green. Một mode bằng không tại chỗ đặt tải hay tại chỗ ta nhìn thì có một số không ở tử số, và cực điểm của nó biến mất.

::: example ex:grn-shaker (Rung điểm giữa sợi dây)
Điểm giữa sợi dây của @fig:grn-opening được buộc vào một máy rung nhỏ, đẩy nó lên xuống với biên độ lực $F_0 = \qty{0.10}{N}$. Điểm giữa dao động với biên độ bao nhiêu khi máy rung chạy ở một nửa tần số thứ nhất, ở \qty{90}{\%} và \qty{110}{\%} của tần số ấy, và ở gấp đôi nó?

*Ước lượng.* Theo @eq:grn-tent-depth, một lực không đổi \qty{0.10}{N} ở giữa làm dây võng $F_0L/(4F_\mathrm{T}) = \qty{5.0}{mm}$. Ở tần số thấp hơn hẳn tần số thứ nhất, biên độ phải cỡ chừng ấy. Gần tần số thứ nhất, nó phải lớn hơn nhiều.

*Lời giải.* Tần số thứ nhất là $f_1 = c/(2L) = \qty{31.6}{m/s}/\qty{2.40}{m} = \qty{13.2}{Hz}$. Tổng @eq:grn-modes-omega có một dạng đóng, mà công thức @eq:grn-recipe cho ta với $u_1 = \sin kx$ và $u_2 = \sin k(L - x)$, khi đó $C = k\sin kL$. Ở điểm giữa, nó là
$$ U\bigl(\tfrac{L}{2}\bigr) = \frac{F_0}{2F_\mathrm{T}k}\,\tan\frac{kL}{2} , \qquad \frac{kL}{2} = \frac{\pi}{2}\,\frac{f}{f_1} . $$
Ở một nửa $f_1$, $kL/2 = \pi/4$, và biên độ là $\qty{5.0}{mm}\times(4/\pi)\tan(\pi/4) = \qty{6.37}{mm}$. Ở $0{,}9\,f_1$, nó bằng \qty{22.3}{mm}. Ở $1{,}1\,f_1$, nó bằng \qty{-18.3}{mm}: gần lớn bằng thế, và chuyển động ngược với máy rung, đi xuống khi máy đẩy lên. Ở $2f_1 = \qty{26.4}{Hz}$, $\tan\pi = 0$, và điểm giữa hoàn toàn đứng yên, dù hai nửa sợi dây vẫn dao động ở hai bên nó (@fig:grn-pole).

*Kiểm tra.* Một chương trình cộng @eq:grn-modes-omega tới \num{4001} mode và khớp với dạng đóng tới \qty{0.001}{mm}. Khi $f$ tiến về không, $\tan(kL/2)/k$ tiến về $L/2$, và biên độ tiến về \qty{5.0}{mm} của lực không đổi. Các mode chẵn bằng không ở giữa dây, nên ở đó chúng không có cực điểm: cực điểm tiếp theo là của mode 3, ở \qty{39.5}{Hz}.
:::

::: figure fig:grn-pole {fig=f4-11-pole width=1}
Biên độ của điểm giữa sợi dây dưới máy rung của @ex:grn-shaker, $F_0 = \qty{0.10}{N}$, tính bằng milimét, theo tần số của máy rung, cắt ở \qty{30}{mm}. Nó bắt đầu ở \qty{5.0}{mm} của lực không đổi, bằng \qty{6.37}{mm} ở \qty{6.6}{Hz}, tăng không giới hạn tại tần số thứ nhất \qty{13.2}{Hz} (đường nét đứt), đổi dấu, bằng không ở \qty{26.4}{Hz}, và có cực điểm tiếp theo ở \qty{39.5}{Hz}. Qua khỏi một cực điểm, điểm giữa chuyển động ngược với lực đẩy (phía dưới trục).
:::

Một sợi dây thật có chút giảm chấn. Như ở Chương 5, giảm chấn đẩy mỗi cực điểm lệch khỏi trục tần số thực một chút, nên biên độ vô hạn trở thành một đỉnh cao và hẹp. Độ cao của đỉnh do phần năng lượng mà sợi dây mất đi trong mỗi dao động quyết định, còn vị trí của đỉnh vẫn là tần số của mode.

::: check chk:grn-modes
1. Vì sao các mode 2, 4 và 6 không thêm gì vào độ võng ở giữa sợi dây, dù tải thế nào?
2. Một túi treo ở một phần tư sợi dây. Khi túi bị rung, những mode nào không có cực điểm trong biên độ dao động tại chỗ túi?
3. Máy rung của @ex:grn-shaker chạy ở \qty{12.0}{Hz}. Hãy dùng dạng đóng để tìm biên độ của điểm giữa.
:::

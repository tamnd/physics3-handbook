---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/07-separation/solutions.md
source_hash: "4043c7b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sep-ready
1. $\int_0^{2\pi} \sin^2 x\,\mathrm{d}x = \pi$ và $\int_0^{2\pi} \sin x\,\sin 2x\,\mathrm{d}x = 0$.
2. Sóng vuông có trung bình bình phương bằng $1$, còn hoạ âm thứ nhất có $(4/\pi)^2/2 = 8/\pi^2$, nên nó mang \qty{81.06}{\%} công suất.
3. $f_1 = \qty{420}{m/s}/(2\times\qty{0.65}{m}) = \qty{323.08}{Hz}$, rồi \qty{646.15}{Hz} và \qty{969.23}{Hz}.
4. $\partial T/\partial t = -4e^{-4t}\sin 2x$ và $\partial^2 T/\partial x^2 = -4e^{-4t}\sin 2x$. Hai đại lượng bằng nhau, nên $D = 1$.
5. Không có nhiệt nào đi qua lớp xốp, nên ở đó $\partial T/\partial x = 0$.
:::

::: answer chk:sep-modes
1. $\partial T/\partial t = -\lambda T$ và $\partial^2 T/\partial x^2 = -(2\pi/L)^2 T$, nên $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ khi $\lambda = 4\pi^2 D/L^2$. Nó bằng không tại $x = 0$, $L/2$ và $L$ ở mọi thời điểm.
2. $\tau_4 = \tau_1/16 = \qty{3.75}{s}$.
3. $\tau_1$ tăng theo $L^2$, nên mode chậm nhất chậm đi bốn lần.
:::

::: answer chk:sep-series
1. $L/2$ và $0$.
2. $b_1 = \qty{10}{K}$ và $b_4 = \qty{2}{K}$; mọi trọng số khác bằng không. Trọng số của một tổng các mode đọc thẳng ra được, vì @eq:sep-coefficients tách riêng từng mode.
3. Các mode chẵn lẻ đối với điểm giữa, còn hình lều chẵn, nên độ chồng của chúng bằng không. Trạng thái lúc đầu nào đối xứng qua điểm giữa cũng có trọng số chẵn bằng không.
:::

::: answer chk:sep-ends
1. $T_\mathrm{s} = \qty{10}{°C} + \qty{20}{K}\,x/L$. Phần quá độ bằng không ở hai đầu.
2. Giá trị trung bình lúc đầu, $\tfrac{1}{4}\times\qty{30}{°C} + \tfrac{3}{4}\times\qty{10}{°C} = \qty{15}{°C}$.
3. Thanh có hai đầu giữ cố định, nhanh hơn $4$ lần: mode chậm nhất của nó có $\tau_1 = L^2/(\pi^2 D)$, còn thanh có một đầu cách nhiệt có $4L^2/(\pi^2 D)$.
:::

::: answer chk:sep-string
1. $f_1 = \qty{420}{m/s}/(2\times\qty{0.65}{m}) = \qty{323.08}{Hz}$, và $f_4 = 4f_1 = \qty{1292.3}{Hz}$.
2. Tại một nút của mode thứ ba: $L/3$ hoặc $2L/3$.
3. $E_n$ tỉ lệ với $\omega_n^2 A_n^2$, nên tỉ số là $(1/2)^2\times 2^2 = 1$. Hai năng lượng bằng nhau.
:::

## Bài tập

::: answer exr:sep-predict-check
(a) $\tau_6 = \qty{2.5874}{s}$. Các thừa số là $0{,}89820$ và $0{,}020964$. (b) \qty{17.964}{K} và \qty{0.0839}{K}; hình 2. (c) Sau \qty{11.915}{s}. (d) Mỗi mode giữ nguyên chỗ của nó và chỉ co lại, còn hai đầu vẫn ở \qty{0}{°C}.
:::

::: solution exr:sep-predict-check
(a) Theo @eq:sep-rates, $\tau_6 = \tau_1/36 = \qty{93.145}{s}/36 = \qty{2.5874}{s}$. Sau \qty{10}{s} mode đầu giảm theo thừa số $e^{-10/93{,}145} = 0{,}89820$, còn mode thứ sáu theo $e^{-10/2{,}5874} = 0{,}020964$.

(b) Vòm cao $\qty{20}{K}\times0{,}89820 = \qty{17.964}{K}$, còn gợn sóng cao $\qty{4}{K}\times0{,}020964 = \qty{0.0839}{K}$, quá nhỏ để nhìn thấy. Đó là hình 2. Hình 1 co cả hai theo cùng một thừa số, điều này cần hai tốc độ bằng nhau, còn hình 3 giữ mode nhanh và mất mode chậm.

(c) Gợn sóng giảm còn \qty{1}{\%} khi $e^{-t/\tau_6} = 0{,}01$, tức tại $t = \tau_6\ln 100 = \qty{2.5874}{s}\times4{,}6052 = \qty{11.915}{s}$.

(d) Mỗi số hạng của @eq:sep-general giữ nguyên hình dạng $\sin(n\pi x/L)$ và chỉ đổi độ cao. Tổng các số hạng như thế không thể dịch chuyển dọc thanh. Hình 4 còn có một đầu nóng, trong khi hai đầu được giữ ở \qty{0}{°C}.
:::

::: answer exr:sep-copper-rod
(a) $\tau_1 = \qty{34.938}{s}$ và $\tau_2 = \qty{8.7346}{s}$. (b) \qty{160.90}{s}. (c) Chậm hơn $2{,}666$ lần: chiều dài góp $2{,}25$ và kim loại góp $1{,}185$.
:::

::: solution exr:sep-copper-rod
(a) $\tau_1 = L^2/(\pi^2 D) = (\qty{0.20}{m})^2/(\pi^2\times\qty{1.16e-4}{m^2/s}) = \qty{34.938}{s}$, và $\tau_2 = \tau_1/4 = \qty{8.7346}{s}$.

(b) $t = \tau_1\ln 100 = \qty{34.938}{s}\times4{,}6052 = \qty{160.90}{s}$.

(c) $\qty{93.145}{s}/\qty{34.938}{s} = 2{,}666$. Thời gian tỉ lệ với $L^2/D$. Chiều dài góp $(30/20)^2 = 2{,}25$, còn kim loại góp $\qty{1.16e-4}{m^2/s}/\qty{9.79e-5}{m^2/s} = 1{,}185$. Chiều dài có vai trò lớn hơn.
:::

::: answer exr:sep-mode-check
(a) $A + B = 0$ và $A e^{kL} + B e^{-kL} = 0$ cho $A(e^{kL} - e^{-kL}) = 0$, nên $A = B = 0$. (b) Hai vế của phương trình truyền nhiệt cùng bằng $-\lambda_n T_n$. (c) Tích phân từng phần một lần. (d) Hai vế cùng bằng $-\lambda_n L\,e^{-2\lambda_n t}$.
:::

::: solution exr:sep-mode-check
(a) $X(0) = A + B = 0$, nên $B = -A$. Khi đó $X(L) = A(e^{kL} - e^{-kL}) = 2A\sinh kL$. Với $k > 0$ và $L > 0$, thừa số $\sinh kL$ dương, nên $A = 0$ và $B = 0$.

(b) $\partial T_n/\partial t = -\lambda_n T_n$, và $\partial^2 T_n/\partial x^2 = -(n\pi/L)^2 T_n$. Với $\lambda_n = D(n\pi/L)^2$ hai vế bằng nhau. Hàm sin bằng không tại $x = 0$, và tại $x = L$ vì $\sin n\pi = 0$.

(c) $\dfrac{\mathrm{d}}{\mathrm{d}t}\displaystyle\int_0^L T^2\,\mathrm{d}x = 2\int_0^L T\,\frac{\partial T}{\partial t}\,\mathrm{d}x = 2D\int_0^L T\,\frac{\partial^2 T}{\partial x^2}\,\mathrm{d}x$. Tích phân từng phần: số hạng biên $2D\,[T\,\partial T/\partial x]_0^L$ bằng không vì $T = 0$ ở hai đầu. Phần còn lại là $-2D\int_0^L (\partial T/\partial x)^2\,\mathrm{d}x$, không bao giờ dương. Vậy bình phương của phân bố chỉ có thể co lại, và trạng thái lúc đầu xác định nghiệm.

(d) Với $T = \sin(n\pi x/L)\,e^{-\lambda_n t}$, vế trái là $\dfrac{\mathrm{d}}{\mathrm{d}t}\bigl(\tfrac{L}{2}e^{-2\lambda_n t}\bigr) = -\lambda_n L\,e^{-2\lambda_n t}$. Vế phải là $-2D(n\pi/L)^2\,\tfrac{L}{2}\,e^{-2\lambda_n t} = -\lambda_n L\,e^{-2\lambda_n t}$.
:::

::: answer exr:sep-decay-plot
(a) $\tau_1 = \qty{253.30}{s}$ và $\tau_3 = \qty{28.145}{s}$. (b) Phép khớp cho $\tau_1 = \qty{252.99}{s}$ và $D = \qty{4.005e-6}{m^2/s}$. (c) Đường thẳng bắt đầu ở \qty{32.47}{K}, so với $8u_0/\pi^2 = \qty{32.423}{K}$. (d) Lúc đầu các mode cao cộng thêm vào điểm giữa.
:::

::: solution exr:sep-decay-plot
(a) $\tau_1 = (\qty{0.10}{m})^2/(\pi^2\times\qty{4.0e-6}{m^2/s}) = \qty{253.30}{s}$, và $\tau_3 = \tau_1/9 = \qty{28.145}{s}$.

(b) Mười một số đọc từ \qty{300}{s} tới \qty{900}{s} cho, theo bình phương tối thiểu, độ dốc $-1/\qty{252.99}{s}$ của $\ln T$. Vậy $\tau_1 = \qty{252.99}{s}$, và $D = L^2/(\pi^2\tau_1) = \qty{4.005e-6}{m^2/s}$, sai khác giá trị thật chưa tới \qty{0.12}{\%}. Sai số nhỏ này do các số đọc được làm tròn tới \qty{0.1}{K}.

(c) Tại $t = 0$ đường thẳng cho $e^{\text{tung độ gốc}} = \qty{32.47}{K}$. Mode đầu của @eq:sep-tent bắt đầu với $b_1 = 8u_0/\pi^2 = 8\times\qty{40}{K}/\pi^2 = \qty{32.423}{K}$.

(d) Ở điểm giữa mọi mode lẻ đều cộng vào với dấu $+$, vì $\sin(n\pi/2)$ và dấu của $b_n$ cùng đổi. Nên các số đọc sớm nằm phía trên mode đầu. Sau \qty{5}{min} mode thứ ba chỉ còn $e^{-300/28{,}145} = 2{,}4\times10^{-5}$ so với lúc đầu, và các số đọc chỉ còn theo mode đầu. Chỉ những điểm ấy có độ dốc $-1/\tau_1$.
:::

::: answer exr:sep-orthogonality
(a) $0$. (b) Cùng quy tắc tích ấy cho cả ba trường hợp. (c) $2L/(3\pi) = 0{,}212L$. Trên nửa thanh các hàm cosin không còn chạy hết những chu kì trọn vẹn.
:::

::: solution exr:sep-orthogonality
(a) $\sin a\sin b = \tfrac{1}{2}[\cos(a - b) - \cos(a + b)]$ biến tích phân thành $\tfrac{1}{2}\int_0^L [\cos(\pi x/L) - \cos(3\pi x/L)]\,\mathrm{d}x$. Mỗi hàm cosin chạy hết những nửa chu kì trọn vẹn và kết thúc ở $\sin\pi = \sin 3\pi = 0$, nên tích phân bằng $0$.

(b) $\cos a\cos b = \tfrac{1}{2}[\cos(a - b) + \cos(a + b)]$. Với $m \ne n$, tích phân của cả hai hàm cosin trên thanh đều bằng không. Với $m = n \ge 1$, hàm thứ nhất bằng $1$ và cho $L/2$, còn hàm thứ hai cho $0$. Với $m = n = 0$, hàm dưới dấu tích phân bằng $1$ và tích phân bằng $L$.

(c) $\tfrac{1}{2}\int_0^{L/2}[\cos(\pi x/L) - \cos(3\pi x/L)]\,\mathrm{d}x = \tfrac{1}{2}\bigl[\tfrac{L}{\pi}\sin\tfrac{\pi}{2} - \tfrac{L}{3\pi}\sin\tfrac{3\pi}{2}\bigr] = \tfrac{1}{2}\bigl(\tfrac{L}{\pi} + \tfrac{L}{3\pi}\bigr) = \dfrac{2L}{3\pi} = 0{,}212L$. Tính trực giao cần cả đoạn mà trên đó các mode thoả điều kiện ở hai đầu. Trên nửa thanh, phần diện tích trên và dưới trục không còn triệt tiêu nhau.
:::

::: answer exr:sep-block
(a) $b_1 = \qty{25.465}{K}$, $b_3 = \qty{8.4883}{K}$ và $b_5 = \qty{5.0930}{K}$. (b) \qty{19.972}{°C}, \qty{17.987}{°C} và \qty{13.346}{°C}; riêng mode đầu cho \qty{22.873}{°C}, \qty{18.453}{°C} và \qty{13.372}{°C}. (c) Sau \qty{301.54}{s}. (d) Phần vọt lố của một bước nhảy vẫn vào khoảng \qty{9}{\%} bước nhảy; thừa số $e^{-n^2 t/\tau_1}$ xoá các mode tạo ra nó.
:::

::: solution exr:sep-block
(a) $b_n = \dfrac{2}{L}\displaystyle\int_0^L \qty{20}{K}\,\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{40}{K}}{n\pi}\,(1 - \cos n\pi)$. Giá trị này bằng $\qty{80}{K}/(n\pi)$ với $n$ lẻ và $0$ với $n$ chẵn. Vậy $b_1 = \qty{25.465}{K}$, $b_3 = \qty{8.4883}{K}$ và $b_5 = \qty{5.0930}{K}$.

(b) Ở điểm giữa $\sin(n\pi/2) = \pm1$, nên $T(L/2, t) = \sum_{n\ \text{lẻ}} (\pm1)\,b_n e^{-n^2 t/\tau_1}$. Cộng tới $n = 4000$, tổng cho \qty{19.972}{°C} tại \qty{10}{s}, \qty{17.987}{°C} tại \qty{30}{s} và \qty{13.346}{°C} tại \qty{60}{s}. Riêng mode đầu, $\qty{25.465}{K}\,e^{-t/\tau_1}$, cho \qty{22.873}{°C}, \qty{18.453}{°C} và \qty{13.372}{°C}. Nó sai \qty{2.9}{K} sau \qty{10}{s}, khi cái lạnh chưa tới điểm giữa, và chỉ sai \qty{0.03}{K} sau một phút.

(c) Chỉ còn mode đầu, nên $\qty{25.465}{K}\,e^{-t/\tau_1} = \qty{1}{K}$ cho $t = \tau_1\ln 25{,}465 = \qty{301.54}{s}$. Thanh cách nhiệt của @ex:sep-even cũng mất đúng thời gian ấy, vì trọng số $a_1$ và tốc độ của nó như nhau.

(d) Trạng thái lúc đầu nhảy từ \qty{20}{°C} xuống \qty{0}{°C} ở mỗi đầu, và phần kéo dài lẻ nhảy \qty{40}{K}. Một tổng riêng phần vọt lố khoảng \qty{9}{\%} bước nhảy, tức \qty{3.6}{K}, dù có bao nhiêu số hạng. Thêm số hạng chỉ ép phần vọt lố sát hơn vào đầu thanh, như ở F3, Chương 14. Phần vọt lố do các mode cao tạo nên. Sau một giây mode $n = 49$ chỉ còn thừa số $e^{-49^2/93{,}145} = 6\times10^{-12}$, và phân bố đã trơn.
:::

::: answer exr:sep-half
(a) $b_1$ tới $b_8$ là \qty{25.465}{K}, \qty{25.465}{K}, \qty{8.4883}{K}, $0$, \qty{5.0930}{K}, \qty{8.4883}{K}, \qty{3.6378}{K} và $0$. (b) Các mode $n = 4, 8, 12, \dots$ (c) Sau \qty{142.98}{s}. (d) Mode thứ hai làm vòm nghiêng sang trái và tắt nhanh gấp bốn lần mode đầu. Cuối cùng điểm nóng nhất nằm ở giữa.
:::

::: solution exr:sep-half
(a) $b_n = \dfrac{2}{L}\displaystyle\int_0^{L/2} \qty{40}{K}\,\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{80}{K}}{n\pi}\Bigl(1 - \cos\frac{n\pi}{2}\Bigr)$. Thừa số trong ngoặc bằng $1$, $2$, $1$, $0$ với $n = 1, 2, 3, 4$ rồi lặp lại. Vậy $b_1 = \qty{25.465}{K}$, $b_2 = \qty{25.465}{K}$, $b_3 = \qty{8.4883}{K}$, $b_4 = 0$, $b_5 = \qty{5.0930}{K}$, $b_6 = \qty{8.4883}{K}$, $b_7 = \qty{3.6378}{K}$ và $b_8 = 0$.

(b) Với $n = 4, 8, 12, \dots$, mode có những sóng trọn vẹn trên nửa trái. Độ chồng của nó với nửa nóng bằng không.

(c) Tỉ số giữa mode thứ hai và mode đầu là $e^{-(4 - 1)t/\tau_1}$. Nó bằng $0{,}01$ tại $t = \tau_1\ln 100/3 = \qty{93.145}{s}\times4{,}6052/3 = \qty{142.98}{s}$.

(d) Mode đầu nằm chính giữa, còn mode thứ hai dương trên nửa trái và âm trên nửa phải. Cộng lại, chúng tạo thành một vòm nghiêng sang trái. Mode thứ hai tắt nhanh gấp bốn lần, nên độ nghiêng mất dần. Điểm nóng nhất dịch về phía giữa: \qty{14.85}{cm} sau \qty{150}{s} và \qty{15.0}{cm} sau \qty{300}{s}. Lúc ấy thanh chỉ còn một vòm sin, cao \qty{1.02}{K}, với đỉnh tại $L/2$.
:::

::: answer exr:sep-steady-check
(a) $b_1 = \qty{-38.197}{K}$, $b_2 = \qty{31.831}{K}$ và $b_3 = \qty{-12.732}{K}$. (b) \qty{48.47}{°C}; $\sin\pi = 0$. (c) Nhiệt mới lan được khoảng \qty{4.4}{cm} từ mỗi đầu. (d) \qty{7.90}{W}.
:::

::: solution exr:sep-steady-check
(a) Với $n = 1$: $\qty{80}{K}/\pi - \qty{200}{K}/\pi = \qty{-38.197}{K}$. Với $n = 2$: $0 + \qty{200}{K}/(2\pi) = \qty{31.831}{K}$. Với $n = 3$: $\qty{80}{K}/(3\pi) - \qty{200}{K}/(3\pi) = \qty{-12.732}{K}$.

(b) Ở điểm giữa $\sin(\pi/2) = 1$ và $\sin(3\pi/2) = -1$. Vậy $T = \qty{50}{°C} - \qty{38.197}{K}\,e^{-300/93{,}145} + \qty{12.732}{K}\,e^{-2700/93{,}145} = \qty{50}{°C} - \qty{1.526}{K} = \qty{48.47}{°C}$. Số hạng thứ ba chỉ bằng \qty{3e-12}{K}. Mode thứ hai có nút ở điểm giữa, vì $\sin\pi = 0$.

(c) $\sqrt{2Dt} = \sqrt{2\times\qty{9.79e-5}{m^2/s}\times\qty{10}{s}} = \qty{4.4}{cm}$. Những thay đổi ở hai đầu chưa tới được điểm giữa, cách đó \qty{15}{cm}. Trong chuỗi, điều này hiện ra thành sự triệt tiêu lẫn nhau giữa nhiều mode.

(d) Theo định luật Fourier, thông lượng là $k\,\Delta T/L = \qty{237}{W/(m.K)}\times\qty{100}{K}/\qty{0.30}{m} = \qty{7.90e4}{W/m^2}$. Qua \qty{1.0}{cm^2}, nó bằng \qty{7.90}{W}.
:::

::: answer exr:sep-ends-cosine
(a) $a_1$ tới $a_5$ là \qty{9.0032}{K}, \qty{6.3662}{K}, \qty{3.0011}{K}, $0$ và \qty{-1.8006}{K}. (b) Đầu xa: \qty{10.747}{°C}, \qty{12.554}{°C} và \qty{14.641}{°C}. Đầu gần: \qty{20.221}{°C}, \qty{17.519}{°C} và \qty{15.359}{°C}. (c) Sau \qty{269.26}{s}. (d) Hàm cosin thứ tư chạy hết nửa chu kì trên một phần tư nóng, nơi các phần diện tích của nó triệt tiêu nhau.
:::

::: solution exr:sep-ends-cosine
(a) Giá trị trung bình là $a_0 = \qty{10}{°C} + \tfrac{1}{4}\times\qty{20}{K} = \qty{15}{°C}$. Trạng thái lúc đầu là \qty{10}{°C} cộng \qty{20}{K} trên một phần tư thứ nhất. Hằng số không có trọng số cosin nào, nên $a_n = \dfrac{2}{L}\displaystyle\int_0^{L/4} \qty{20}{K}\,\cos\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{40}{K}}{n\pi}\,\sin\frac{n\pi}{4}$. Từ đó $a_1 = \qty{9.0032}{K}$, $a_2 = \qty{6.3662}{K}$, $a_3 = \qty{3.0011}{K}$, $a_4 = 0$ và $a_5 = \qty{-1.8006}{K}$.

(b) Tại $x = L$ các hàm cosin bằng $(-1)^n$, còn tại $x = 0$ chúng bằng $1$. Với $\tau_n = \tau_1/n^2$ và 400 số hạng, đầu xa chỉ \qty{10.747}{°C} sau \qty{60}{s}, \qty{12.554}{°C} sau \qty{120}{s} và \qty{14.641}{°C} sau \qty{300}{s}. Đầu gần chỉ \qty{20.221}{°C}, \qty{17.519}{°C} và \qty{15.359}{°C}. Hai đầu tiến về \qty{15}{°C} từ hai phía.

(c) Về sau, đầu xa ở $\qty{15}{°C} - \qty{9.0032}{K}\,e^{-t/\tau_1}$. Khoảng cách bằng \qty{0.5}{K} tại $t = \tau_1\ln(9{,}0032/0{,}5) = \qty{93.145}{s}\times2{,}89072 = \qty{269.26}{s}$. Chuỗi đầy đủ cho \qty{14.5003}{°C} tại \qty{269.3}{s}, nên các mode khác đã mất.

(d) $\sin(4\pi/4) = \sin\pi = 0$. Hàm cosin thứ tư chạy hết nửa chu kì trên một phần tư nóng, từ $1$ xuống $-1$, nên độ chồng của nó với phần nóng bằng không.
:::

::: answer exr:sep-sensors
(a) $\tau_1 = \qty{218.36}{s}$ và $\tau_2 = \qty{24.263}{s}$. (b) Sau \qty{907.0}{s}. (c) $\tau_1 = \qty{221.4}{s}$ và $D = \qty{1.144e-4}{m^2/s}$. (d) $\tau_1 = \qty{384.67}{s}$; lúc đầu mọi mode đều góp phần, và chúng triệt tiêu một phần khoảng cách.
:::

::: solution exr:sep-sensors
(a) $\tau_1 = 4L^2/(\pi^2 D) = 4\times(\qty{0.25}{m})^2/(\pi^2\times\qty{1.16e-4}{m^2/s}) = \qty{218.36}{s}$, và $\tau_2 = \tau_1/9 = \qty{24.263}{s}$.

(b) Về sau, khoảng cách ở đỉnh là $(\qty{200}{K}/\pi)\,e^{-t/\tau_1}$. Nó bằng \qty{1}{K} tại $t = \tau_1\ln 63{,}662 = \qty{218.36}{s}\times4{,}1536 = \qty{907.0}{s}$, khoảng \qty{15}{min}.

(c) Các khoảng cách là $\qty{70}{°C} - \qty{57.8}{°C} = \qty{12.2}{K}$ tại \qty{6}{min} và $\qty{70}{°C} - \qty{67.6}{°C} = \qty{2.4}{K}$ tại \qty{12}{min}. Tỉ số của chúng là $e^{\qty{360}{s}/\tau_1}$, nên $\tau_1 = \qty{360}{s}/\ln(12{,}2/2{,}4) = \qty{221.4}{s}$. Khi đó $D = 4L^2/(\pi^2\tau_1) = \qty{1.144e-4}{m^2/s}$, thấp hơn \qty{1.4}{\%}. Nguyên nhân là các số đọc chỉ tới \qty{0.1}{K}: khoảng cách \qty{2.4}{K} có độ bất định \qty{2}{\%}.

(d) Các khoảng cách là \qty{50}{K} và \qty{36.6}{K}, nên $\tau_1 = \qty{120}{s}/\ln(50/36{,}6) = \qty{384.67}{s}$, dài quá nhiều. Lúc đầu, riêng mode đầu sẽ cho khoảng cách $\qty{200}{K}/\pi = \qty{63.662}{K}$ ở đỉnh. Các mode cao, có dấu đổi luân phiên ở đó, triệt tiêu \qty{13.7}{K} trong số ấy, và chúng tắt trong hai phút đầu. Tại \qty{2}{min} mode thứ hai còn $e^{-120/24{,}263} = 0{,}0071$ trọng số, tức \qty{0.15}{K} ở đỉnh, nên từ đó các số đọc theo mode đầu.
:::

::: hint exr:sep-mixed-ends
Đặt $x = 0$ ở đầu trái. Phần quá độ bắt đầu bằng $T(x, 0) - T_\mathrm{s}(x) = -\qty{20}{K}\,x/L$. Tích phân từng phần $x\sin(n\pi x/L)$ một lần. Ở điểm giữa chỉ các mode lẻ góp phần. Với (d), nhiệt làm tăng nhiệt độ trung bình của thanh.
:::

::: answer exr:sep-mixed-ends
(a) $T_\mathrm{s} = \qty{10}{°C} + \qty{20}{K}\,x/L$, và phần quá độ bắt đầu bằng $-\qty{20}{K}\,x/L$. (b) $b_1 = \qty{-12.732}{K}$, $b_2 = \qty{6.3662}{K}$ và $b_3 = \qty{-4.2441}{K}$. (c) \qty{10.682}{°C}, \qty{16.777}{°C} và \qty{19.184}{°C}; cách \qty{20}{°C} chưa tới \qty{0.1}{K} sau \qty{1058.4}{s}. (d) \qty{1724.8}{J}.
:::

::: solution exr:sep-mixed-ends
(a) Đường thẳng dừng chạy từ \qty{10}{°C} tới \qty{30}{°C}, $T_\mathrm{s} = \qty{10}{°C} + \qty{20}{K}\,x/L$. Lúc đầu thanh ở \qty{10}{°C}, nên phần quá độ bắt đầu bằng $w(x, 0) = -\qty{20}{K}\,x/L$. Với $t > 0$ nó bằng không ở hai đầu.

(b) $\displaystyle\int_0^L x\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{L^2}{n\pi}(-1)^{n+1}$. Vậy $b_n = \dfrac{2}{L}\times\Bigl(-\dfrac{\qty{20}{K}}{L}\Bigr)\times\dfrac{L^2}{n\pi}(-1)^{n+1} = \dfrac{\qty{40}{K}\,(-1)^n}{n\pi}$. Từ đó $b_1 = \qty{-12.732}{K}$, $b_2 = \qty{6.3662}{K}$ và $b_3 = \qty{-4.2441}{K}$.

(c) Thanh có $\tau_1 = (\qty{0.50}{m})^2/(\pi^2\times\qty{1.16e-4}{m^2/s}) = \qty{218.36}{s}$. Ở điểm giữa $T_\mathrm{s} = \qty{20}{°C}$, và chuỗi cho \qty{10.682}{°C} sau \qty{60}{s}, \qty{16.777}{°C} sau \qty{300}{s} và \qty{19.184}{°C} sau \qty{600}{s}. Sau một phút nhiệt mới lan được $\sqrt{2Dt} = \qty{12}{cm}$ từ đầu nóng, nên điểm giữa gần như chưa đổi. Về sau chỉ còn $b_1\,e^{-t/\tau_1}$, và nó giảm còn \qty{0.1}{K} tại $t = \tau_1\ln(127{,}32) = \qty{1058.4}{s}$, khoảng \qty{18}{min}.

(d) Nhiệt độ trung bình tăng từ \qty{10}{°C} lên \qty{20}{°C}. Nhiệt lượng là $\rho c_p A L\,\Delta T = \qty{8960}{kg/m^3}\times\qty{385}{J/(kg.K)}\times\qty{1.0e-4}{m^2}\times\qty{0.50}{m}\times\qty{10}{K} = \qty{1724.8}{J}$. Cũng nhiệt lượng ấy suy ra được từ phần quá độ: tích phân của nó trên thanh bắt đầu ở $-\qty{20}{K}\times L/2$ và kết thúc ở không.
:::

::: answer exr:sep-harmonics
(a) \qty{329.63}{Hz}, \qty{659.26}{Hz} và \qty{988.89}{Hz}. (b) $A_2/A_1 = 0{,}40451$. (c) Các mode 4, 8, 12 và cứ thế tiếp. (d) Các mode chẵn; nốt vang lên là \qty{659.26}{Hz}, cao hơn một quãng tám.
:::

::: solution exr:sep-harmonics
(a) $f_n = n f_1$, với $f_1 = \qty{329.63}{Hz}$, nên \qty{329.63}{Hz}, \qty{659.26}{Hz} và \qty{988.89}{Hz}.

(b) Theo @eq:sep-pluck, $A_2/A_1 = \sin(2\pi/5)/(4\sin(\pi/5)) = 0{,}95106/(4\times0{,}58779) = 0{,}40451$.

(c) Một mode vắng mặt khi $\sin(n\pi/4) = 0$, tức với $n = 4, 8, 12, \dots$

(d) Ngón tay đặt ở giữa dây chỉ cho phép các mode có nút ở đó, $\sin(n\pi/2) = 0$, tức các mode chẵn. Mode thấp nhất là mode thứ hai, ở \qty{659.26}{Hz}, cao hơn dây buông một quãng tám. Người chơi guitar gọi đây là bồi âm.
:::

::: answer exr:sep-pluck-energy
(a) \qty{0.89620}{mJ}. (b) $A_1 = \qty{1.6211}{mm}$ và $E_1 = \qty{0.72643}{mJ}$, tức \qty{81.06}{\%} của công. (c) Các $1/n^2$ lẻ cộng lại bằng $\pi^2/8$. (d) Hình lều gần với hình dạng của mode đầu hơn.
:::

::: solution exr:sep-pluck-energy
(a) Với $d = L/2$, $F_\mathrm{T} h^2 L/(2d(L - d)) = 2F_\mathrm{T} h^2/L = 2\times\qty{72.592}{N}\times(\qty{2.0e-3}{m})^2/\qty{0.648}{m} = \qty{0.89620}{mJ}$.

(b) Theo @eq:sep-pluck với $d = L/2$, $A_1 = 8h/\pi^2 = \qty{1.6211}{mm}$. Với $\omega_1 = 2\pi\times\qty{329.63}{Hz}$, @eq:sep-mode-energy cho $E_1 = \tfrac{1}{4}\mu L\,\omega_1^2 A_1^2 = \qty{0.72643}{mJ}$. Đó là $0{,}72643/0{,}89620 = \qty{81.06}{\%}$ của công, đúng giá trị $8/\pi^2$.

(c) Với cú gảy ở giữa, phần của mode $n$ là $(8/\pi^2)/n^2$ khi $n$ lẻ và $0$ khi $n$ chẵn. Tổng các $1/n^2$ với $n$ lẻ bằng $\pi^2/8$, nên các phần cộng lại bằng $1$.

(d) Phần của mode đầu đo xem trạng thái lúc đầu gần một vòm sin đến đâu. Hình lều có đỉnh ở giữa có cùng tính đối xứng với vòm. Đỉnh tại $L/5$ thì lệch, và cần mode thứ hai cùng các mode cao hơn để dựng độ nghiêng ấy.
:::

::: hint exr:sep-struck
Vì lúc đầu dây thẳng, các trọng số $A_n$ suy ra từ $u(x, 0) = 0$. Vận tốc tại $t = 0$ là $\sum \omega_n B_n \sin(n\pi x/L)$, nên @eq:sep-coefficients áp dụng cho vận tốc. Dùng $\cos(a - b) - \cos(a + b) = 2\sin a\sin b$ cho tích phân trên bề rộng búa. Lúc đầu năng lượng cú gõ hoàn toàn là động năng.
:::

::: answer exr:sep-struck
(a) Lúc đầu dây thẳng, nên $A_n = 0$; lấy tích phân vận tốc nhân với từng hàm sin. (b) \qty{1.9888}{\mu J} và $B_1 = \qty{5.7022}{\mu m}$. (c) \qty{0.4519}{\%}, \qty{1.5420}{\%}, \qty{2.6298}{\%} và \qty{3.0768}{\%}. (d) Cú gảy có $E_2/E_1 = 0{,}854$, còn cú gõ có $E_4/E_1 = 6{,}81$.
:::

::: solution exr:sep-struck
(a) Tại $t = 0$ dây thẳng, $\sum A_n\sin(n\pi x/L) = 0$, nên mọi $A_n$ đều triệt tiêu. Vận tốc tại $t = 0$ là $\sum \omega_n B_n\sin(n\pi x/L)$. Theo @eq:sep-coefficients, $\omega_n B_n = \dfrac{2}{L}\displaystyle\int_{d - w/2}^{d + w/2} v_0\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{2v_0}{n\pi}\Bigl[\cos\frac{n\pi(d - w/2)}{L} - \cos\frac{n\pi(d + w/2)}{L}\Bigr] = \frac{4v_0}{n\pi}\sin\frac{n\pi d}{L}\,\sin\frac{n\pi w}{2L}$.

(b) Cú gõ truyền động năng $\tfrac{1}{2}\mu w v_0^2 = \tfrac{1}{2}\times\qty{3.9777e-4}{kg/m}\times\qty{0.010}{m}\times(\qty{1.0}{m/s})^2 = \qty{1.9888}{\mu J}$. Với $n = 1$, $\omega_1 B_1 = (4v_0/\pi)\sin(\pi/8)\sin(\pi w/(2L)) = \qty{0.011810}{m/s}$, và $\omega_1 = \qty{2071.1}{s^{-1}}$, nên $B_1 = \qty{5.7022}{\mu m}$.

(c) $E_n = \tfrac{1}{4}\mu L(\omega_n B_n)^2$, cùng dạng với @eq:sep-mode-energy. Chia cho năng lượng cú gõ, bốn mode đầu nhận \qty{0.4519}{\%}, \qty{1.5420}{\%}, \qty{2.6298}{\%} và \qty{3.0768}{\%}. Các phần chỉ cộng lại bằng $1$ khi lấy tổng qua hàng nghìn mode.

(d) Với cú gõ, $E_n$ tỉ lệ với $\sin^2(n\pi d/L)\sin^2(n\pi w/(2L))/n^2$. Khi $nw \ll L$, hàm sin thứ hai gần bằng $n\pi w/(2L)$, và nó khử thừa số $1/n^2$. Vì thế năng lượng không giảm cho tới khi $n$ gần $L/w = 65$, và $E_4/E_1 = 6{,}81$. Với cú gảy, $E_n$ tỉ lệ với $\sin^2(n\pi d/L)/n^2$, giảm nhanh, với $E_2/E_1 = 0{,}854$ và mode đầu chiếm \qty{27.1}{\%} tổng năng lượng. Cú gảy đặt một hình dạng, mà góc nhọn của nó chỉ cần ít mode. Cú gõ đặt một vận tốc trên một dải hẹp, và dải hẹp cần nhiều mode. Mode 8 có nút tại $L/8$ nên không nhận gì trong cả hai trường hợp. Búa đàn piano mềm và rộng chính vì lẽ này: nó giữ năng lượng khỏi các mode cao nhất.
:::

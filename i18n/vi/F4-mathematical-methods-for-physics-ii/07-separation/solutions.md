---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/07-separation/solutions.md
source_hash: "9d13f2b1"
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

::: answer chk:sep-plate
1. Dọc cạnh nóng, hai đầu cạnh, tức hai góc, đều bằng không, và chỉ hàm sin mới trở về không hai lần. Vào trong tấm, giá trị bắt đầu từ $u_0$ và giảm về không một lần, việc mà một hàm $\sinh$ làm được.
2. \qty{45}{°C}. Mỗi cạnh nóng góp cho tâm \qty{12.5}{K} theo các phép xoay của @ex:sep-square-plate, và hai phần cộng lại.
3. $(4u_0/\pi)\,e^{-\pi y/a} = \qty{1}{K}$ cho $y = (a/\pi)\ln(200/\pi) = (\qty{0.10}{m}/\pi)\times4{,}1536 = \qty{13.2}{cm}$.
:::

::: answer chk:sep-rod-lab
1. $\kappa_1^2 = \qty{27.416}{m^{-2}}$, nên $D = \qty{3.0e-3}{s^{-1}}/(\qty{27.416}{m^{-2}} + \qty{4.0}{m^{-2}}) = \qty{9.549e-5}{m^2/s}$ và $\beta = m^2 D = \qty{3.82e-4}{s^{-1}}$.
2. Tốc độ đến từ cách các khoảng cách $S_i - T_i$ co lại, còn $m$ đến từ tỉ số giữa các phần vượt dừng. Một độ lệch chung dời $T_\mathrm{a}$, các $S_i$ và các $T_i$ cùng nhau, nên không làm đổi đại lượng nào trong hai.
3. $m = 0$: không mất nhiệt thì đường dừng nằm ngang, và $\cosh 0 = 1$.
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

::: answer exr:sep-plate-centre
(a) \qty{24.789}{°C}, ấm quá \qty{0.018}{K}. (b) \qty{4.75}{cm}, sâu quá \qty{5}{mm}. (c) Mode thứ ba bằng \qty{0.4}{\%} mode đầu ở \qty{15}{cm} và \qty{9}{\%} ở \qty{4.25}{cm}.
:::

::: solution exr:sep-plate-centre
(a) Mode đầu trên đường giữa là $(4u_0/\pi)\sinh\bigl(\pi(b - y)/a\bigr)/\sinh\pi$. Ở $y = \qty{15}{cm}$, giá trị ấy là $\qty{63.662}{K}\times\sinh(\pi/4)/\sinh\pi = \qty{4.789}{K}$, nên điểm ấy ở \qty{24.789}{°C}. Như vậy cao hơn cả chuỗi \qty{0.018}{K}.

(b) Cho mode đầu bằng \qty{30}{K}: $\sinh\bigl(\pi(b - y)/a\bigr) = (30\pi/200)\sinh\pi = 5{,}4422$, nên $\pi(b - y)/a = 2{,}3957$ và $y = \qty{20}{cm} - \qty{15.25}{cm} = \qty{4.75}{cm}$. Cả chuỗi đặt điểm ấy gần cạnh nóng hơn \qty{5}{mm}.

(c) Mode $n$ giảm vào trong tấm gần như theo $e^{-n\pi y/a}$, nên các mode cao tắt nhanh. Theo các thừa số sinh của @eq:sep-plate, mode thứ ba bằng $-0{,}0037$ lần mode đầu ở \qty{15}{cm}, và $-0{,}088$ lần ở \qty{4.25}{cm}. Gần cạnh nóng, các mode cao vẫn còn mang các góc của bậc.
:::

::: answer exr:sep-plate-opposite
(a) \qty{45}{°C}. (b) \qty{51.797}{°C}. (c) Ở tâm, \qty{45}{°C}.
:::

::: solution exr:sep-plate-opposite
(a) Tấm mới là tổng của hai tấm, mỗi tấm có một cạnh nóng, vì phương trình Laplace tuyến tính và các giá trị trên cạnh cộng được. Theo @ex:sep-square-plate, mỗi tấm góp cho tâm \qty{12.5}{K}, nên tâm cao hơn \qty{20}{°C} là \qty{25}{K}, tức ở \qty{45}{°C}.

(b) Điểm ấy cách một cạnh nóng \qty{5}{cm} và cạnh kia \qty{15}{cm}. Hai tấm cho $\qty{27.026}{K} + \qty{4.771}{K} = \qty{31.797}{K}$, nên điểm ấy ở \qty{51.797}{°C}.

(c) Trên đường giữa nối hai cạnh nóng, $u(y) = f(y) + f(a - y)$, với $f$ là đường giữa của một cạnh nóng. Tổng này đối xứng qua $y = a/2$, còn $f$ giảm ngày càng chậm, nên tổng nhỏ nhất ở giữa. Tấm nguội nhất ở tâm, \qty{45}{°C}, và ấm dần về phía hai cạnh nóng.
:::

::: answer exr:sep-plate-sine
(a) $u = u_0\sin(\pi x/a)\sinh\bigl(\pi(b - y)/a\bigr)/\sinh(\pi b/a)$. (b) \qty{9.963}{K}. (c) \qty{24.90}{cm}.
:::

::: solution exr:sep-plate-sine
(a) Giá trị trên cạnh đã là mode đầu, nên $c_1 = u_0$ và mọi trọng số khác bằng không. Số hạng $n = 1$ của @eq:sep-plate thoả phương trình Laplace, bằng không trên ba cạnh lạnh, và bằng $u_0\sin(\pi x/a)$ trên cạnh nóng.

(b) Ở tâm, $\sin(\pi/2) = 1$ và $\sinh(\pi/2)/\sinh\pi = 1/\bigl(2\cosh(\pi/2)\bigr)$, nên $u = \qty{50}{K}/(2\times2{,}5092) = \qty{9.963}{K}$. Cạnh dạng bậc của @ex:sep-square-plate cho \qty{12.5}{K}, vì nó ấm tới tận các góc.

(c) Trên dải dài, $u = u_0\,e^{-\pi y/a}$ trên đường giữa, không có mode nào khác. Nó bằng \qty{1}{K} ở $y = (a/\pi)\ln 50 = \qty{6.3662}{cm}\times3{,}9120 = \qty{24.90}{cm}$.
:::

::: hint exr:sep-strip-closed
Với $|z| < 1$, tổng các luỹ thừa lẻ là $\sum_{n\ \text{lẻ}} z^n/n = \operatorname{artanh} z = \tfrac{1}{2}\ln\bigl((1 + z)/(1 - z)\bigr)$. Đặt $z = e^{-\eta + \mathrm{i}\theta}$ rồi lấy phần ảo.
:::

::: answer exr:sep-strip-closed
(b) \qty{2.7494}{K}, so với \qty{2.7511}{K} của mode đầu. (c) $\eta = 1{,}8427$, nên $y = \qty{11.73}{cm}$. (d) Từ khoảng \qty{11}{cm}, nơi hai đường chênh nhau dưới \qty{1}{\%}.
:::

::: solution exr:sep-strip-closed
(a) Với $z = e^{-\eta + \mathrm{i}\theta}$, phần ảo của $z^n$ là $e^{-n\eta}\sin n\theta$, nên chuỗi bằng $(4u_0/\pi)\operatorname{Im}\operatorname{artanh} z$. Phần ảo của $\tfrac{1}{2}\ln w$ bằng nửa góc của $w = (1 + z)/(1 - z)$. Nhân cả tử và mẫu với $1 - \bar z$:
$$ w = \frac{1 - |z|^2 + z - \bar z}{|1 - z|^2} = \frac{1 - e^{-2\eta} + 2\mathrm{i}\,e^{-\eta}\sin\theta}{|1 - z|^2} . $$
Phần thực dương khi $\eta > 0$, nên góc bằng $\arctan\bigl(2e^{-\eta}\sin\theta/(1 - e^{-2\eta})\bigr) = \arctan(\sin\theta/\sinh\eta)$. Nửa góc ấy nhân với $4u_0/\pi$ cho dạng đóng. Nó bằng không trên hai cạnh, nơi $\sin\theta = 0$, và tiến tới $(2u_0/\pi)(\pi/2) = u_0$ ở đầu dải, nơi $\sinh\eta \to 0$.

(b) Ở độ sâu một bề rộng, $\eta = \pi$ và $\theta = \pi/2$, nên $u = (\qty{100}{K}/\pi)\arctan(1/\sinh\pi) = \qty{31.831}{K}\times0{,}086374 = \qty{2.7494}{K}$. Mode đầu cho $(\qty{200}{K}/\pi)\,e^{-\pi} = \qty{2.7511}{K}$, cao hơn \qty{0.06}{\%}.

(c) Điểm \qty{30}{°C} có $u = \qty{10}{K}$, nên $\arctan(1/\sinh\eta) = \pi/10$ và $\sinh\eta = \cot(\pi/10) = 3{,}0777$. Khi đó $\eta = 1{,}8427$ và $y = a\eta/\pi = \qty{11.73}{cm}$, đúng độ sâu mà cả chuỗi đã cho ở @sec:sep-plate.

(d) Trong @fig:sep-exr-strip, đường nét đứt nhập vào đường cong gần \qty{11}{cm}; mode đầu chênh dưới \qty{1}{\%} kể từ \qty{11.14}{cm}. Gần đầu dải nó sai nặng: ở \qty{1}{cm} nó cho \qty{54.41}{K}, cao hơn cả giá trị ở đầu dải, trong khi dạng đóng cho \qty{45.02}{K}.
:::

::: answer exr:sep-lab-predict
(a) \qty{43.93}{°C}. (b) $\lambda = \qty{2.094e-3}{s^{-1}}$, nên \qty{477.6}{s}. (c) \qty{837.5}{s}. (d) \qty{43.5}{cm}.
:::

::: solution exr:sep-lab-predict
(a) Ở đỉnh $x = L$, nên @eq:sep-lab-steady cho $u = U/\cosh mL$. Với $mL = \qty{3.0303}{m^{-1}}\times\qty{0.45}{m} = 1{,}3636$ và $\cosh 1{,}3636 = 2{,}0831$, phần vượt là $\qty{49.984}{K}/2{,}0831 = \qty{23.995}{K}$, và đỉnh dừng ở \qty{43.93}{°C}.

(b) Giờ $\kappa_1 = \pi/(\qty{0.90}{m}) = \qty{3.4907}{m^{-1}}$ và $\kappa_1^2 = \qty{12.185}{m^{-2}}$. Khi đó $\lambda = \qty{9.799e-5}{m^2/s}\times(\qty{12.185}{m^{-2}} + \qty{9.183}{m^{-2}}) = \qty{2.094e-3}{s^{-1}}$, và các khoảng cách giảm đi $e$ lần trong $1/\lambda = \qty{477.6}{s}$.

(c) Không mất nhiệt thì $\lambda = D\kappa_1^2$, nên $1/\lambda = 1/(\qty{9.799e-5}{m^2/s}\times\qty{12.185}{m^{-2}}) = \qty{837.5}{s}$. Trong thanh dài hơn, độ mất nhiệt chiếm phần lớn hơn của tốc độ, $9{,}183/21{,}368 = \qty{43}{\%}$, so với \qty{25}{\%} ở thanh của bài thực hành.

(d) Phần vượt ở đỉnh bằng nửa $U$ khi $\cosh mL = 2$, nên $mL = 1{,}3170$ và $L = 1{,}3170/\qty{3.0303}{m^{-1}} = \qty{43.5}{cm}$. Thanh ở (a) dài hơn một chút, và đỉnh của nó thấp hơn nửa một chút.
:::

::: answer exr:sep-lab-noloss
(a) \qty{1.308e-4}{m^2/s}. (b) \qty{62.52}{°C} và \qty{69.06}{°C}. (c) \qty{57.28}{°C} và \qty{67.46}{°C}. (d) Bốn giá trị dừng giảm theo độ cao và nằm thấp hơn hẳn nhiệt độ nước.
:::

::: solution exr:sep-lab-noloss
(a) Không mất nhiệt thì $\lambda = D\kappa_1^2$, nên $D = \qty{3.5864e-3}{s^{-1}}/\qty{27.416}{m^{-2}} = \qty{1.308e-4}{m^2/s}$, cao hơn giá trị sổ tay \qty{34}{\%}.

(b) Mode đầu của @eq:sep-quarter ở đỉnh là $T = \qty{69.92}{°C} - (4/\pi)\times\qty{49.984}{K}\times e^{-\lambda t}$, với hệ số đứng trước \qty{63.642}{K}. Lúc \qty{600}{s}, $e^{-2{,}1518} = 0{,}11627$ và $T = \qty{62.52}{°C}$. Lúc \qty{1200}{s}, $e^{-4{,}3037} = 0{,}013518$ và $T = \qty{69.06}{°C}$. Như vậy cao hơn các số đọc \qty{13.5}{K} và \qty{15.1}{K} (@fig:sep-exr-noloss, nét đứt).

(c) Giờ tốc độ là $\qty{9.79e-5}{m^2/s}\times\qty{27.416}{m^{-2}} = \qty{2.684e-3}{s^{-1}}$ và hệ số đứng trước là \qty{63.662}{K}. Lúc \qty{600}{s}, $e^{-1{,}6104} = 0{,}19981$ và $T = \qty{57.28}{°C}$. Lúc \qty{1200}{s}, $e^{-3{,}2208} = 0{,}039925$ và $T = \qty{67.46}{°C}$. Nó lên chậm hơn mô hình ở (b), nhưng cuối cùng cũng nằm cao hơn các số đọc chừng ấy (nét chấm).

(d) Với lớp xốp lí tưởng, cả bốn cảm biến sẽ dừng ở nhiệt độ nước. Trong lần đo, chúng chững lại ở \qty{62.96}{°C}, \qty{58.23}{°C}, \qty{55.49}{°C} và \qty{54.59}{°C}, càng cao càng thấp. Không mô hình không mất nhiệt nào có đường dừng đi xuống, dù hệ số khuếch tán bằng bao nhiêu. Chỉ hàm cosh của @eq:sep-lab-steady khớp được chúng (màu nhấn).
:::

::: hint exr:sep-sensor-lag
Thử $s = S - B\,e^{-\lambda t}$ và tìm $B$. Nghiệm tổng quát cộng thêm $C\,e^{-t/\tau_\mathrm{s}}$.
:::

::: answer exr:sep-sensor-lag
(b) Theo thừa số $1{,}0109$, chừng \qty{1.1}{\%}; $\lambda$ và $S$ không đổi. (c) Nó giảm đi $e$ lần sau mỗi \qty{3}{s}, xuống dưới \qty{0.1}{\%} sau \qty{21}{s}. (d) $\tau_\mathrm{s} = \qty{25.3}{s}$.
:::

::: solution exr:sep-sensor-lag
(a) Thay $s = S - B\,e^{-\lambda t}$ vào $\tau_\mathrm{s}\,\mathrm{d}s/\mathrm{d}t = T - s$. Vế trái là $\tau_\mathrm{s}\lambda B\,e^{-\lambda t}$ và vế phải là $(B - A)\,e^{-\lambda t}$. Hai vế bằng nhau khi $B(1 - \lambda\tau_\mathrm{s}) = A$, nên $B = A/(1 - \lambda\tau_\mathrm{s})$. Mọi nghiệm khác chỉ khác nghiệm này một số hạng $C\,e^{-t/\tau_\mathrm{s}}$, tức phần ban đầu tắt dần.

(b) $\lambda\tau_\mathrm{s} = \qty{3.5864e-3}{s^{-1}}\times\qty{3}{s} = 0{,}010759$, nên $B/A = 1/0{,}98924 = 1{,}0109$. Phép khớp thấy biên độ lớn quá \qty{1.1}{\%}. Tốc độ trong số mũ và mức $S$ là của thanh, nên độ trễ để nguyên $D$ và $m$.

(c) Số hạng $C\,e^{-t/\tau_\mathrm{s}}$ giảm đi $e$ lần sau mỗi \qty{3}{s}, và xuống dưới \qty{0.1}{\%} giá trị ban đầu sau $\qty{3}{s}\times\ln 1000 = \qty{21}{s}$. Phép khớp của bài thực hành bắt đầu ở \qty{300}{s}, lâu sau đó.

(d) $1/(1 - \lambda\tau_\mathrm{s}) = 1{,}1$ cho $\lambda\tau_\mathrm{s} = 1/11 = 0{,}0909$ và $\tau_\mathrm{s} = 0{,}0909/\qty{3.5864e-3}{s^{-1}} = \qty{25.3}{s}$. Đó là một cảm biến treo trong không khí, không phải một cảm biến dán keo vào kim loại.
:::

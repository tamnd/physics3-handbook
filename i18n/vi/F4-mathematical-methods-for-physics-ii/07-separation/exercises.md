---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/07-separation/exercises.md
source_hash: "0b3605f1"
translator: agent
reviewed_by: ""
---

## Phần mở đầu

::: exercise exr:sep-predict-check {level=1 kind=computation}
Hãy quay lại @fig:sep-predict và dự đoán của bạn. Thanh là thanh nhôm của @ex:sep-aluminium, lúc đầu có dạng $\qty{20}{K}\,\sin(\pi x/L) + \qty{4}{K}\,\sin(6\pi x/L)$. (a) Tìm $\tau_6$, và thừa số mà mỗi mode trong hai mode giảm đi sau \qty{10}{s}. (b) Sau \qty{10}{s}, vòm và gợn sóng cao bao nhiêu? Hình nào trong bốn hình là đúng? Dự đoán của bạn có đúng không? (c) Khi nào gợn sóng giảm còn \qty{1}{\%} so với lúc đầu? (d) Vì sao thanh không bao giờ có hình 4?
:::

::: exercise exr:sep-copper-rod {level=1 kind=computation}
Một thanh đồng dài \qty{20}{cm}, với $D = \qty{1.16e-4}{m^2/s}$, có hai đầu nhúng nước đá. (a) Tìm $\tau_1$ và $\tau_2$. (b) Mode đầu mất bao lâu để giảm còn \qty{1}{\%} trọng số? (c) Thanh nhôm của @ex:sep-aluminium chậm hơn bao nhiêu lần? Phần nào của thừa số ấy đến từ chiều dài, phần nào từ kim loại?
:::

::: exercise exr:sep-mode-check {level=2 kind=derivation}
(a) Hằng số tách biến dương $k^2$ cho $X = A e^{kx} + B e^{-kx}$. Viết ra hai điều kiện $X(0) = X(L) = 0$, và chứng tỏ rằng chúng buộc $A = B = 0$. (b) Chứng tỏ rằng $T_n$ của @eq:sep-rates là nghiệm của phương trình truyền nhiệt và triệt tiêu ở hai đầu. (c) Với mọi nghiệm có hai đầu bằng không, chứng tỏ rằng $\dfrac{\mathrm{d}}{\mathrm{d}t}\displaystyle\int_0^L T^2\,\mathrm{d}x = -2D\int_0^L \Bigl(\frac{\partial T}{\partial x}\Bigr)^2\,\mathrm{d}x$. (d) Kiểm tra (c) cho một mode đơn, khi đó cả hai vế bằng $-\lambda_n L\,e^{-2\lambda_n t}$.
:::

::: exercise exr:sep-decay-plot {level=2 kind=computation}
Một thanh thép dài \qty{10}{cm}, với $D = \qty{4.0e-6}{m^2/s}$, có hai đầu nhúng nước đá. Lúc đầu nó có dạng hình lều cao \qty{40}{K} ở giữa, như hình lều của @ex:sep-tent. Một cảm biến ở điểm giữa đọc mỗi phút một lần, từ $t = 0$ tới \qty{15}{min}: 40,0; 26,0; 20,2; 15,9; 12,6; 9,9; 7,8; 6,2; 4,9; 3,8; 3,0; 2,4; 1,9; 1,5; 1,2 và \qty{0.9}{°C} (@fig:sep-exr-decay). (a) Tìm $\tau_1$ và $\tau_3$ từ giá trị $D$ đã cho. (b) Khớp một đường thẳng cho $\ln T$ theo $t$ với các số đọc từ \qty{5}{min} trở đi. Tìm $\tau_1$ và $D$ từ độ dốc của nó. (c) So sánh giá trị của đường thẳng tại $t = 0$ với $8u_0/\pi^2$. (d) Vì sao các số đọc đầu tiên nằm phía trên đường thẳng, và vì sao phép khớp bỏ chúng ra?
:::

::: figure fig:sep-exr-decay {fig=f4-07-exr-decay width=0.8}
Điểm giữa của thanh thép trong @exr:sep-decay-plot, đọc mỗi phút một lần, trên thang logarit. Từ \qty{5}{min} trở đi các số đọc nằm trên một đường thẳng (màu nhấn), còn vài số đọc đầu nằm phía trên đường ấy.
:::

## Chuỗi sin

::: exercise exr:sep-orthogonality {level=1 kind=derivation}
(a) Dùng quy tắc tích của @sec:sep-series để tìm $\int_0^L \sin(\pi x/L)\sin(2\pi x/L)\,\mathrm{d}x$. (b) Chứng tỏ rằng $\int_0^L \cos(m\pi x/L)\cos(n\pi x/L)\,\mathrm{d}x$ bằng $L/2$ khi $m = n \ge 1$, bằng $L$ khi $m = n = 0$, và bằng $0$ trong các trường hợp còn lại. (c) Tìm $\int_0^{L/2} \sin(\pi x/L)\sin(2\pi x/L)\,\mathrm{d}x$. Vì sao các mode trực giao trên cả thanh nhưng không trực giao trên nửa thanh?
:::

::: exercise exr:sep-block {level=2 kind=computation}
Thanh nhôm của @ex:sep-aluminium đang ở \qty{20}{°C} thì cả hai đầu được nhúng vào nước đá. (a) Dùng @eq:sep-coefficients chứng tỏ rằng $b_n = 4\times\qty{20}{K}/(n\pi)$ với $n$ lẻ và bằng $0$ với $n$ chẵn. Cho biết $b_1$, $b_3$ và $b_5$. (b) Tìm nhiệt độ điểm giữa sau \qty{10}{s}, \qty{30}{s} và \qty{60}{s}, từ chuỗi đầy đủ và từ riêng mode đầu. (c) Khi nào điểm giữa xuống tới \qty{1}{°C}? (d) Các tổng tại $t = 0$ trong @fig:sep-exr-block vọt lố gần hai đầu, tới \qty{24.008}{°C}, \qty{23.647}{°C} và \qty{23.582}{°C} với các mode tới $n = 3$, $9$ và $49$. Vì sao phần vọt lố không co lại, và vì sao sau một giây nó không còn đáng kể?
:::

::: figure fig:sep-exr-block {fig=f4-07-exr-block width=0.8}
Thanh nhôm ở \qty{20}{°C} có hai đầu nhúng vào nước đá. (a) Trạng thái lúc đầu (nét đứt) và các tổng của các mode lẻ tới $n = 3$, $9$ và $49$ (màu nhấn). (b) Phân bố sau \qty{10}{s}, \qty{30}{s} (màu nhấn) và \qty{60}{s}.
:::

::: exercise exr:sep-half {level=2 kind=computation}
Thanh nhôm của @ex:sep-aluminium có nửa trái ở \qty{40}{°C} và nửa phải ở \qty{0}{°C}, và hai đầu nhúng nước đá (@fig:sep-exr-half). (a) Chứng tỏ rằng $b_n = \qty{80}{K}\,\bigl(1 - \cos(n\pi/2)\bigr)/(n\pi)$, và cho biết $b_1$ tới $b_8$. (b) Những mode nào vắng mặt, và vì sao? (c) Hai mode đầu bắt đầu với trọng số bằng nhau. Khi nào mode thứ hai giảm xuống dưới \qty{1}{\%} mode thứ nhất? (d) Điểm nóng nhất ở \qty{8.40}{cm} sau \qty{10}{s} và ở \qty{12.53}{cm} sau một phút. Giải thích vì sao nó dịch về phía giữa, và cuối cùng nó dừng ở đâu.
:::

::: figure fig:sep-exr-half {fig=f4-07-exr-half width=0.8}
Thanh nhôm có nửa trái ở \qty{40}{°C} và hai đầu ở \qty{0}{°C}. Trạng thái lúc đầu (nét đứt) và phân bố sau \qty{10}{s}, \qty{60}{s} (màu nhấn) và \qty{150}{s}, với một chấm tại điểm nóng nhất của mỗi phân bố.
:::

## Các đầu thanh

::: exercise exr:sep-steady-check {level=1 kind=computation}
Xét thanh của @fig:sep-steady, với một đầu ở \qty{0}{°C} và đầu kia ở \qty{100}{°C}, lúc đầu ở \qty{20}{°C}. (a) Kiểm tra các trọng số $b_1$, $b_2$ và $b_3$ cho trong @sec:sep-ends. (b) Dùng mode thứ nhất và thứ ba để tìm nhiệt độ điểm giữa sau \qty{300}{s}. Vì sao mode thứ hai không góp phần ở đó? (c) Sau \qty{10}{s} điểm giữa vẫn chỉ \qty{20.0}{°C}. Dùng độ dài lan rộng $\sqrt{2Dt}$ của Chương 6 để giải thích vì sao. (d) Ở trạng thái dừng, mỗi giây có bao nhiêu nhiệt chảy dọc thanh, nếu tiết diện của thanh là \qty{1.0}{cm^2}?
:::

::: exercise exr:sep-ends-cosine {level=2 kind=computation}
Thanh nhôm của @ex:sep-aluminium, với hai đầu cách nhiệt, lúc đầu ở \qty{30}{°C} trên một phần tư $0 < x < L/4$ và ở \qty{10}{°C} ở phần còn lại. (a) Chứng tỏ rằng $a_0 = \qty{15}{°C}$ và $a_n = (\qty{40}{K}/(n\pi))\sin(n\pi/4)$, và cho biết $a_1$ tới $a_5$. (b) Tìm nhiệt độ của đầu xa, $x = L$, sau \qty{60}{s}, \qty{120}{s} và \qty{300}{s}. Làm như vậy cho đầu gần, $x = 0$. (c) Khi nào đầu xa cách giá trị cuối cùng chưa tới \qty{0.5}{K}? (d) Vì sao $a_4$ bằng không?
:::

::: exercise exr:sep-sensors {level=2 kind=computation}
Làm thanh của @fig:sep-opening bằng đồng, dài \qty{25}{cm}, với $D = \qty{1.16e-4}{m^2/s}$. Đầu dưới ngâm trong nước ở \qty{70}{°C}, đỉnh cách nhiệt, và lúc đầu thanh ở \qty{20}{°C}. (a) Tìm $\tau_1$ và $\tau_2$ bằng @eq:sep-quarter. (b) Khi nào đỉnh thanh cách nhiệt độ nước chưa tới \qty{1}{K}? (c) Cảm biến ở đỉnh đọc mỗi \qty{2}{min} từ $t = 0$: 20,0; 33,4; 48,8; 57,8; 62,9; 65,9; 67,6; 68,6; 69,2; 69,5 và \qty{69.7}{°C} (@fig:sep-exr-sensors). Dùng các khoảng cách tới \qty{70}{°C} tại \qty{6}{min} và \qty{12}{min} để tìm $\tau_1$ và $D$. (d) Làm như vậy với các số đọc tại $t = 0$ và \qty{2}{min}. Vì sao giá trị này sai xa đến thế?
:::

::: figure fig:sep-exr-sensors {fig=f4-07-exr-sensors width=0.8}
Đỉnh của thanh đồng trong @exr:sep-sensors, đọc mỗi \qty{2}{min}, và đường cong của @eq:sep-quarter (màu nhấn). Đường mảnh đánh dấu nhiệt độ nước, \qty{70}{°C}.
:::

::: exercise exr:sep-mixed-ends {level=3 kind=computation}
Một thanh đồng dài \qty{0.50}{m}, với $D = \qty{1.16e-4}{m^2/s}$, $\rho = \qty{8960}{kg/m^3}$ và $c_p = \qty{385}{J/(kg.K)}$, đang ở \qty{10}{°C}. Đầu trái của nó giữ nguyên ở \qty{10}{°C}, và tại $t = 0$ đầu phải được đưa lên \qty{30}{°C}. (a) Tìm đường thẳng dừng và phần quá độ lúc đầu. (b) Chứng tỏ rằng $b_n = \qty{40}{K}\,(-1)^n/(n\pi)$, và cho biết $b_1$, $b_2$ và $b_3$. (c) Tìm nhiệt độ điểm giữa sau \qty{60}{s}, \qty{300}{s} và \qty{600}{s}. Khi nào nó cách giá trị cuối cùng chưa tới \qty{0.1}{K}? (d) Tổng cộng có bao nhiêu nhiệt đi vào thanh, nếu tiết diện của thanh là \qty{1.0}{cm^2}?
:::

## Dây đàn

::: exercise exr:sep-harmonics {level=1 kind=computation}
Xét dây đàn guitar của @ex:sep-fifth, gảy tại $d = L/5$. (a) Cho biết tần số của ba mode đầu. (b) Tìm $A_2/A_1$ bằng @eq:sep-pluck. (c) Những mode nào vắng mặt khi gảy tại $L/4$? (d) Người chơi chạm nhẹ vào điểm giữa dây, giữ một nút ở đó. Những mode nào còn ngân được, và nốt nào vang lên?
:::

::: exercise exr:sep-pluck-energy {level=2 kind=computation}
Dây đàn guitar của @ex:sep-fifth, với $\mu = \qty{3.9777e-4}{kg/m}$ và $F_\mathrm{T} = \qty{72.592}{N}$, được gảy ở giữa với $h = \qty{2.0}{mm}$. (a) Tìm công của cú gảy. (b) Tìm $A_1$ và năng lượng $E_1$ của mode đầu bằng @eq:sep-mode-energy. Nó chiếm bao nhiêu phần của công? (c) Chứng tỏ rằng phần của mọi mode cộng lại bằng $1$. (d) Vì sao phần của mode đầu khi gảy ở giữa lớn hơn khi gảy tại $L/5$?
:::

::: exercise exr:sep-struck {level=3 kind=derivation}
Một búa rộng \qty{1.0}{cm} gõ vào dây đàn guitar của @ex:sep-fifth tại $d = L/8$, khi dây đang thẳng và đứng yên. Nó truyền cho dây vận tốc $v_0 = \qty{1.0}{m/s}$ trên bề rộng của búa và không truyền gì ở chỗ khác. (a) Chứng tỏ rằng mọi $A_n$ đều triệt tiêu và $\omega_n B_n = (4v_0/(n\pi))\sin(n\pi d/L)\sin(n\pi w/(2L))$, với $w$ là bề rộng. (b) Tìm năng lượng cú gõ truyền cho dây, và $B_1$. (c) Tìm phần của bốn mode đầu. (d) So sánh với cú gảy tại cùng chỗ, dùng @fig:sep-exr-struck. Vì sao dây bị gõ giữ nhiều năng lượng đến thế trong các mode cao?
:::

::: figure fig:sep-exr-struck {fig=f4-07-exr-struck width=0.8}
Năng lượng của mỗi mode so với mode đầu, cho dây đàn guitar được kích thích tại $L/8$. Dây bị gõ (cột màu nhấn) đạt đỉnh ở mode 4 và tăng lại sau mode 8; dây được gảy (chấm) giảm nhanh. Mode 8, có nút tại $L/8$, không nhận gì trong cả hai trường hợp.
:::

---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/07-separation/summary.md
source_hash: "1153a93c"
translator: agent
reviewed_by: ""
---

- Phép tách biến đoán nghiệm dạng $T(x, t) = X(x)\,G(t)$. Khi đó phương trình truyền nhiệt tách thành $G'/(DG) = X''/X$, và hai vế cùng bằng một hằng số tách biến.
- Trên thanh có hai đầu ở \qty{0}{°C}, hằng số phải âm, $-k^2$. Hai đầu chỉ cho phép $k = n\pi/L$, nên các mode là $\sin(n\pi x/L)$, với $n$ nửa sóng trên thanh.
- Mỗi mode giữ nguyên hình dạng và nhạt dần theo $e^{-\lambda_n t}$, với tốc độ tắt dần $\lambda_n = D(n\pi/L)^2$. Các tốc độ tăng theo $n^2$, vì độ cong của hàm sin bằng $-k^2$ nhân độ cao của nó.
- Thanh nhôm dài \qty{30}{cm}, với $D = \qty{9.79e-5}{m^2/s}$, có $\tau_1 = L^2/(\pi^2 D) = \qty{93.145}{s}$, $\tau_2 = \qty{23.286}{s}$ và $\tau_3 = \qty{10.349}{s}$.
- Nghiệm tổng quát là tổng các mode, mỗi mode có trọng số $b_n$ do trạng thái lúc đầu quyết định. Các mode ngắn nhạt đi trước, nên lúc đầu thế nào cũng kết thúc thành mode đầu, trừ khi thiếu mode ấy.
- Các mode trực giao trên thanh: $\int_0^L \sin(m\pi x/L)\sin(n\pi x/L)\,\mathrm{d}x = (L/2)\,\delta_{mn}$. Vì thế mỗi trọng số là độ chồng với một mode, $b_n = (2/L)\int_0^L f(x)\sin(n\pi x/L)\,\mathrm{d}x$, và thêm mode không làm đổi các mode khác.
- Hình lều cao \qty{60}{K} có $b_n = 8u_0\sin(n\pi/2)/(n^2\pi^2)$, với $b_1 = \qty{48.634}{K}$. Trên thanh nhôm, điểm giữa của nó ở \qty{25.554}{°C} sau một phút, và lúc ấy riêng mode đầu đã sai chưa tới \qty{0.02}{K}.
- Chuỗi chỉ cần nhiều số hạng lúc đầu. Bước nhảy có trọng số giảm theo $1/n$, và các tổng riêng phần của nó vọt lố. Nhưng sau \qty{10}{s}, các mode tới $n = 5$ đã sai chưa tới \qty{0.1}{K} trên thanh nhôm.
- Hai đầu giữ ở nhiệt độ cố định cho trạng thái dừng cộng phần quá độ. Đường thẳng dừng khớp với hai đầu, còn phần quá độ là tổng các mode sin triệt tiêu ở đó. Thanh giữa \qty{0}{°C} và \qty{100}{°C}, lúc đầu ở \qty{20}{°C}, chỉ \qty{48.5}{°C} ở điểm giữa sau năm phút.
- Đầu cách nhiệt đòi độ dốc bằng không, $\partial T/\partial x = 0$. Khi hai đầu đều cách nhiệt, các mode là hàm cosin, và mode $n = 0$ là giá trị trung bình, không bao giờ tắt. Thanh có hai nửa ở \qty{60}{°C} và \qty{20}{°C} có cả hai đầu cách \qty{40}{°C} chưa tới \qty{1}{K} sau \qty{301.5}{s}.
- Thanh có một đầu giữ cố định và đầu kia cách nhiệt có các mode $\sin\kappa_n x$, với $\kappa_n = (2n - 1)\pi/(2L)$. Mode đầu của nó là một phần tư sóng, chậm gấp bốn lần so với thanh có hai đầu giữ cố định. Thanh ở đầu chương có $\tau_1 = \qty{372.58}{s}$.
- Sau vài phút, bốn khoảng cách tới nhiệt độ nước co lại cùng một tỉ lệ, và giảm đi $e$ lần sau mỗi \qty{6.2}{min}. Đỉnh thanh cách \qty{70}{°C} chưa tới \qty{1}{K} sau \qty{1547.5}{s}, tức \qty{25.8}{min}.
- Trên dây, cùng các hình dạng ấy ngân lên thay vì nhạt dần, với các tần số $f_n = nc/(2L)$, tăng theo $n$. Dây trên cùng của đàn guitar ngân ở \qty{329.63}{Hz}, \qty{659.26}{Hz} và \qty{988.89}{Hz}.
- Cú gảy tại $d$ với độ cao $h$ có các trọng số $A_n = 2hL^2\sin(n\pi d/L)/(n^2\pi^2 d(L - d))$. Các mode có nút tại chỗ gảy thì vắng mặt. Tại $d = L/5$ trên dây guitar, $A_1 = \qty{1.4889}{mm}$ và $A_3/A_1 = 0{,}17978$.
- Năng lượng của mode $n$ là $E_n = \tfrac{1}{4}\mu L\,\omega_n^2 A_n^2$, và các mode chia nhau công của cú gảy, không có số hạng chéo. Gảy tại $L/5$ cho mode đầu \qty{43.76}{\%} và mode thứ năm không gì. Gảy ở giữa cho mode đầu $8/\pi^2 = \qty{81.06}{\%}$ và các mode chẵn không gì.
- Một tấm ở trạng thái dừng tuân theo phương trình Laplace, và phép tách biến cho các hàm sin dọc theo cạnh nóng, còn hàm sinh đi vào trong tấm. Một tấm vuông cạnh \qty{20}{cm}, có một cạnh ở \qty{70}{°C} và ba cạnh ở \qty{20}{°C}, có tâm ở \qty{32.500}{°C}.
- Mode $n$ của tấm tắt dần qua độ sâu $a/(n\pi)$, độ sâu này chỉ co lại theo $1/n$. Một cạnh nóng rộng \qty{20}{cm} sưởi ấm một dải sâu chừng nửa bề rộng: điểm \qty{30}{°C} của một dải dài nằm sâu \qty{11.73}{cm}.
- Độ mất nhiệt qua lớp xốp cộng tốc độ $\beta$ vào mọi mode và uốn đường dừng thành $U\cosh\bigl(m(L - x)\bigr)/\cosh mL$, với $m^2 = \beta/D$. Tốc độ chung cho $\lambda = D(\kappa_1^2 + m^2)$, còn các giá trị dừng cho $m$.
- Lần đo của bài thực hành cho $\lambda = \qty{3.5864e-3}{s^{-1}}$ và $m = \qty{3.0303}{m^{-1}}$, nên $D = \qty{9.799e-5}{m^2/s}$ và $\beta = \qty{9.00e-4}{s^{-1}}$. Bỏ qua độ mất nhiệt thì hệ số khuếch tán lớn quá \qty{34}{\%}.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | chiều dài của thanh hay của dây | @sec:sep-modes |
| $T$ | nhiệt độ | @sec:sep-modes |
| $D$ | hệ số khuếch tán nhiệt | @sec:sep-modes |
| $X(x)$ | hình dạng của mode, thừa số theo không gian | @sec:sep-modes |
| $G(t)$ | thừa số theo thời gian của nghiệm dạng tích | @sec:sep-modes |
| $k$ | số sóng $n\pi/L$ của mode, cũng là độ dẫn nhiệt | @sec:sep-modes |
| $\lambda$ | tốc độ tắt dần $Dk^2$ của mode, cộng thêm $\beta$ trong bài thực hành | @sec:sep-modes |
| $\lambda_n$ | tốc độ tắt dần $D(n\pi/L)^2$ của mode $n$ | @sec:sep-modes |
| $\tau_n$ | thời gian để mode $n$ giảm đi $e$ lần | @sec:sep-modes |
| $b_n$ | trọng số của mode sin thứ $n$ | @sec:sep-modes |
| $f(x)$ | trạng thái lúc đầu của thanh | @sec:sep-series |
| $\delta_{mn}$ | delta Kronecker, bằng $1$ khi $m = n$ và $0$ trong các trường hợp khác | @sec:sep-series |
| $u_0$ | đỉnh của hình lều, hay độ chênh nhiệt độ của cạnh nóng | @sec:sep-series |
| $T_\mathrm{s}$ | phân bố dừng của thanh | @sec:sep-ends |
| $w$ | phần quá độ $T - T_\mathrm{s}$ | @sec:sep-ends |
| $a_n$ | trọng số của mode cosin thứ $n$ | @sec:sep-ends |
| $\kappa_n$ | số sóng $(2n - 1)\pi/2L$ của mode khi một đầu cách nhiệt | @sec:sep-ends |
| $u$ | độ dịch chuyển của dây, hay nhiệt độ tính từ một mức chuẩn | @sec:sep-string |
| $c$ | tốc độ truyền sóng trên dây | @sec:sep-string |
| $A_n$ | biên độ của mode $n$ của dây | @sec:sep-string |
| $\omega_n$ | tần số góc $n\pi c/L$ của mode $n$ | @sec:sep-string |
| $f_n$ | tần số $nc/2L$ của mode $n$ | @sec:sep-string |
| $h$ | độ cao của cú gảy | @sec:sep-string |
| $d$ | vị trí của cú gảy, khoảng cách tới một đầu dây | @sec:sep-string |
| $E_n$ | năng lượng của mode $n$ của dây | @sec:sep-string |
| $a$ | chiều rộng của tấm, dọc theo cạnh nóng | @sec:sep-plate |
| $b$ | chiều dài của tấm, tính từ cạnh nóng | @sec:sep-plate |
| $c_n$ | trọng số của mode $n$ của tấm | @sec:sep-plate |
| $\beta$ | tốc độ mất nhiệt qua lớp xốp | @sec:sep-rod-lab |
| $m$ | nghịch đảo độ dài $\sqrt{\beta/D}$ của phân bố dừng | @sec:sep-rod-lab |

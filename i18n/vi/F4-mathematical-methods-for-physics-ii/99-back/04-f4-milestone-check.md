---
title: Phép kiểm tra mốc
source: content/F4-mathematical-methods-for-physics-ii/99-back/04-f4-milestone-check.md
source_hash: "811187eb"
translator: agent
reviewed_by: ""
---

Mốc của cuốn sách này là bốn bài toán. Bài nào cũng được giải bằng phép tách biến, một chuỗi các mode và một hàm đặc biệt, và bài nào cũng được kiểm tra bằng một con số lấy từ bên ngoài phép tính. Đó là nhiệt trong một thanh (Chương 7), các mode của một mặt trống (Chương 10), thế gần một quả cầu kim loại và từ trường của Trái Đất (Chương 9). Trang này đặt bốn phép kiểm tra cạnh nhau. Hãy làm từng bước trên giấy trước khi đọc kết quả. Nếu một bước khó, hãy đọc lại mục trong ngoặc.

## Thanh nhôm

Một thanh nhôm dựng trong nước ở \qty{70}{°C}, với bốn cảm biến dọc thanh nằm dưới lớp xốp. Các mode của nó là các sóng một phần tư $\sin\kappa_n x$, với $\kappa_1 = \pi/(2L)$, vì nước giữ cố định một đầu, còn đường nhiệt độ nằm ngang ở đỉnh cách nhiệt. Lớp xốp để lọt một ít nhiệt, và độ mất nhiệt ấy cộng cùng một tốc độ $\beta$ vào mọi mode (@eq:sep-lab-rate). Nó cũng uốn đường dừng thành hàm cosh của @eq:sep-lab-steady.

Lần đo của @sec:sep-rod-lab cho tốc độ chung $\lambda = \qty{3.5864e-3}{s^{-1}}$, nên các khoảng cách giảm đi $e$ lần sau \qty{278.83}{s}, chứ không phải sau \qty{372.58}{s} như với lớp xốp lí tưởng. Bốn giá trị dừng cho $m = \qty{3.0303}{m^{-1}}$. Khi đó $D = \lambda/(\kappa_1^2 + m^2) = \qty{9.799e-5}{m^2/s}$, khớp giá trị sổ tay tới \qty{0.1}{\%}, và $\beta = m^2D = \qty{9.00e-4}{s^{-1}}$. Nếu chỉ dùng tốc độ, ta được $\lambda/\kappa_1^2 = \qty{1.308e-4}{m^2/s}$, lớn hơn giá trị sổ tay \qty{34}{\%}. Một mode là đủ khi các mode khác đã tắt, nhưng mô hình phải chứa mọi thứ quyết định tốc độ của mode ấy.

## Mặt trống

Một mặt trống tròn được giữ chặt ở vành có các mode $J_n(j_{n,k}r/a)\cos n\varphi$, và tần số của chúng tỉ lệ với các không điểm $j_{n,k}$ (@eq:bsl-drum-modes). So với $(0, 1)$, ba mode kế tiếp ở $1{,}593$, $2{,}136$ và $2{,}295$, khác xa $2$, $3$ và $4$, nên một mặt trống lí tưởng không có cao độ rõ ràng. Gõ vào tâm chỉ kích thích các mode có $n = 0$, còn đặt một đầu ngón tay ở tâm thì dập tắt chúng (@eq:bsl-strike). Vì vậy một chiếc điện thoại và một chiếc đũa đủ để chia các đỉnh phổ thành hai họ (@sec:bsl-drum-lab).

Không khí chuyển động theo mặt trống thêm vào mỗi mét vuông của mặt trống khoảng $2\rho_\mathrm{air}a/j_{n,k}$ (@eq:bsl-air-load), nhiều nhất với các sóng dài. Với một chiếc trống khung đường kính \qty{40}{cm}, da nặng \qty{0.50}{kg/m^2}, ước tính này đặt các mode từ $(1, 1)$ đến $(5, 1)$ ở khoảng $1 : 1{,}38 : 1{,}74 : 2{,}09 : 2{,}43$, so với tỉ số lí tưởng $1 : 1{,}340 : 1{,}665 : 1{,}980 : 2{,}289$. Trống định âm, có bầu trống giữ nhiều không khí hơn sát mặt trống, đo được $1 : 1{,}50 : 1{,}98 : 2{,}44 : 2{,}91$ [@scott2022]. Cuốn sách này không có số đo của một chiếc trống khung. Phép kiểm tra là lần đo của chính bạn: tỉ số của các mode có $n \ge 1$ phải cao hơn tỉ số lí tưởng vài phần trăm, và thấp hơn tỉ số của trống định âm.

## Quả cầu

Trên một mặt cầu, mọi phân bố thế đều tách được thành các dải Legendre, và mỗi dải tự đi vào trong theo $r^\ell$, đi ra ngoài theo $r^{-(\ell+1)}$ (@eq:lgd-sphere). Một quả cầu kim loại trong điện trường đều $E_0$ chỉ cần dải $\ell = 1$, nên $V = -E_0(r - a^3/r^2)\cos\theta$ (@eq:lgd-ball). Điện trường trên mặt quả cầu là $3E_0\cos\theta$, gấp ba điện trường bên ngoài ở chỗ điện trường đâm thẳng vào quả cầu (@ex:lgd-ball).

Quả cầu ghép từ hai nửa kim loại ở thế $\pm V_0$ cần mọi dải lẻ, bắt đầu với $c_1 = \tfrac{3}{2}V_0$ và $c_3 = -\tfrac{7}{8}V_0$ (@eq:lgd-step). Ở đây phép kiểm tra là một đáp số chính xác. Trên trục, mọi $P_\ell(\cos\theta)$ đều bằng $1$, và cả chuỗi cộng lại thành một biểu thức đóng. Ở độ cao $z$ phía trên tâm, về phía nửa có thế $+V_0$, nó là
$$ V = V_0\,\frac{a}{z}\left(1 - \frac{a^2 - z^2}{a\sqrt{a^2 + z^2}}\right) \quad (0 < z < a) , \qquad V = V_0\left(1 - \frac{z^2 - a^2}{z\sqrt{z^2 + a^2}}\right) \quad (z > a) . $$
Tại $z = a/2$ giá trị này là $0{,}6584\,V_0$, còn hai dải đầu cho $\tfrac{3}{2}\cdot\tfrac{1}{2} - \tfrac{7}{8}\cdot\tfrac{1}{8} = 0{,}6406$ lần $V_0$, thấp hơn \qty{2.7}{\%}. Tại $z = 2a$ nó là $0{,}3292\,V_0$, còn hai dải cho $0{,}3203\,V_0$, cũng thấp hơn \qty{2.7}{\%}. Vào trong nửa bán kính hay ra ngoài gấp đôi bán kính, hai dải là đủ cho phần lớn mục đích.

## Từ trường của Trái Đất

Phía trên mặt đất không có dòng điện, nên từ trường của Trái Đất là độ dốc của một thế tuân theo phương trình Laplace. IGRF viết thế ấy thành một tổng các hàm điều hòa cầu với hệ số chuẩn hóa Schmidt (@eq:lgd-igrf). Các số hạng bậc 1 là một lưỡng cực. Bộ hệ số năm 2025 cho lưỡng cực này từ trường $B_0 = \qty{29733}{nT}$ trên xích đạo của nó, mômen \qty{7.69e22}{A.m^2}, và một trục nghiêng \qty{9.21}{°} so với trục quay (@sec:lgd-earth).

Ở Hà Nội, cuối năm 2026, toàn bộ mô hình cho $F = \qty{45.70}{\mu T}$ và $I = \qty{31.93}{°}$. Riêng lưỡng cực chỉ cho \qty{31.4}{\mu T} và \qty{22.5}{°}. Các số đọc mẫu của bài thực hành bằng điện thoại cho $F = \qty{45.61}{\mu T}$ và $I = \qty{33.09}{°}$ (@sec:lgd-compass-lab). Các số này được tạo từ mô hình cộng với sai số của một chiếc điện thoại, chứ không phải số đo, nên phép kiểm tra thật là chiếc điện thoại của chính bạn. Điện thoại phân biệt được ngay toàn bộ mô hình với lưỡng cực, vì hai giá trị chênh nhau một phần ba.

## Điểm chung của bốn bài toán

| Bài toán | Phương trình | Các mode | Kiểm tra |
| --- | --- | --- | --- |
| thanh dưới lớp xốp | phương trình nhiệt có mất nhiệt | $\sin\kappa_n x$, tốc độ $D\kappa_n^2 + \beta$ | $D$ khớp tới \qty{0.1}{\%}; lệch \qty{34}{\%} nếu bỏ qua mất nhiệt |
| mặt trống | phương trình sóng trên một đĩa | $J_n(j_{n,k}r/a)\cos n\varphi$ | tỉ số cao hơn lí tưởng vài phần trăm, do không khí |
| quả cầu trong điện trường | phương trình Laplace | $r^\ell P_\ell$ và $r^{-(\ell+1)}P_\ell$ | hai dải lệch không quá \qty{2.7}{\%} trên trục |
| từ trường Trái Đất | phương trình Laplace bên ngoài | các hàm điều hòa cầu | toàn bộ mô hình cách $F$ mẫu không quá \qty{0.1}{\mu T}; lưỡng cực thấp một phần ba |

Trong cả bốn trường hợp, phương pháp cho sẵn hình dạng của nghiệm. Phần vật lí nằm ngoài bài toán lí tưởng, như lớp xốp, không khí hay các bậc cao, quyết định độ lệch lớn hay nhỏ.

## Tự kiểm tra

1. Lấy thanh nhôm với giá trị sổ tay $D = \qty{9.79e-5}{m^2/s}$ và một lớp xốp tốt hơn, $\beta = \qty{3.0e-4}{s^{-1}}$. Tìm $m$, phần vượt của đỉnh thanh so với phòng khi nước nóng hơn phòng \qty{50}{K}, và thời gian để các khoảng cách giảm đi $e$ lần.
2. Chiếc trống khung của trang này có mode $(1, 1)$ ở \qty{210}{Hz}. Các mode $(2, 1)$, $(3, 1)$ và $(0, 1)$ phải nằm ở đâu, khi có không khí và với một mặt trống lí tưởng?
3. Hà Nội cách xích đạo của lưỡng cực khoảng \qty{11.7}{°}. Tìm từ trường của lưỡng cực ở đó từ công thức $B = B_0\sqrt{1 + 3\cos^2\theta}$ của @exr:lgd-earth-ratio, rồi so với \qty{31.4}{\mu T} của bài thực hành.

Đáp án. 1. $m = \sqrt{\beta/D} = \qty{1.7505}{m^{-1}}$. Đỉnh thanh nóng hơn phòng $\qty{50}{K}/\cosh(mL) = \qty{50}{K}/\cosh 0{,}5252 = \qty{43.82}{K}$. Tốc độ là $D\kappa_1^2 + \beta = \qty{2.984e-3}{s^{-1}}$, nên thời gian là \qty{335.12}{s}. 2. Khi có không khí: \qty{288.9}{Hz}, \qty{364.6}{Hz} và \qty{124.6}{Hz}. Với mặt trống lí tưởng: $210\times 1{,}340 = \qty{281.5}{Hz}$, $210\times 1{,}665 = \qty{349.7}{Hz}$ và $210\times 2{,}4048/3{,}8317 = \qty{131.8}{Hz}$. Không khí dịch $(0, 1)$ nhiều nhất, tới \qty{5.5}{\%}. 3. $\theta = \qty{78.3}{°}$ tính từ trục, nên $B = \qty{29733}{nT}\times\sqrt{1 + 3\times 0{,}0411} = \qty{31.5}{\mu T}$. Đó là giá trị \qty{31.5}{\mu T} của @sec:lgd-earth trên một Trái Đất tròn. Bài thực hành tính trên Trái Đất dẹt, ở độ cao của Hà Nội, và giá trị \qty{31.4}{\mu T} của nó chênh \qty{0.3}{\%}.

---
title: Bài tập
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/exercises.md
source_hash: "3738316e"
translator: agent
reviewed_by: ""
---

## Đường thẳng và bình phương tối thiểu

::: exercise exr:lsq-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Với đường thẳng có trọng số của con lắc, $u(y_0)$ nhỏ nhất ở đâu, và ở đó nó bằng bao nhiêu? So sánh nó với $u(y_0)$ tại $L = 0$ và tại $L = \qty{1.5}{m}$. (b) Sáu điểm trải từ 0,3 m đến 1,5 m có $S_{xx} = \qty{1.008}{m^2}$ quanh giá trị trung bình của chúng, theo đơn vị một trọng số chung. Mười hai điểm nữa trải đều từ 0,8 m đến 1,0 m thêm vào $\qty{0.0473}{m^2}$. $u(B)$ giảm bao nhiêu? (c) Phép kiểm tra nào của @sec:lsq-residuals cho bạn biết có nên buộc đường thẳng đi qua gốc tọa độ hay không?
:::

::: exercise exr:lsq-linearize {level=1 kind=derivation}
Viết lại mỗi định luật thành một đường thẳng $y = A + Bx$. Gọi tên $y$ và $x$, và cho $A$ và $B$ theo các hằng số. (a) Tốc độ đếm của một nguồn phóng xạ, $R = R_0 e^{-\lambda t}$. (b) Thấu kính mỏng, $1/d_\mathrm{o} + 1/d_\mathrm{i} = 1/f$, với khoảng cách vật và khoảng cách ảnh đo được. (c) Chu kì của vật nặng treo trên lò xo, $T = 2\pi\sqrt{(m + m_\mathrm{s})/k}$, trong đó $m_\mathrm{s}$ là phần khối lượng chưa biết của lò xo. (d) Với (b), khoảng cách ảnh là 0,300 m với $u = \qty{0.002}{m}$. Tìm $u(1/d_\mathrm{i})$.
:::

::: exercise exr:lsq-normal-derive {level=2 kind=derivation}
(a) Từ hệ phương trình chuẩn @eq:lsq-normal, chứng minh rằng đường thẳng khớp đi qua trọng tâm $(\bar{x}, \bar{y})$. (b) Dùng (a) để khử $A$, và suy ra @eq:lsq-b-centred. (c) Chứng minh rằng các phần dư của một đường bình phương tối thiểu có tổng bằng không, và $\sum_i x_i d_i = 0$.
:::

::: exercise exr:lsq-origin-derive {level=2 kind=derivation}
Đường thẳng đi qua gốc tọa độ có dạng $y = Bx$. (a) Cực tiểu hóa $\chi^2 = \sum_i w_i (y_i - Bx_i)^2$ và suy ra $B$ của @eq:lsq-origin. (b) Viết $B$ thành $\sum_i c_i y_i$ và suy ra $u(B)$. (c) Chứng minh rằng $u(B)$ của đường thẳng bị buộc không bao giờ lớn hơn $u(B)$ của đường thẳng tự do với cùng các điểm. Nói vì sao $u$ nhỏ hơn đó có thể đánh lừa.
:::

## Phép khớp có trọng số

::: exercise exr:lsq-ohm {level=1 kind=computation}
Một điện trở mang năm dòng điện do nguồn đặt, và một vôn kế đọc điện áp trên nó (@fig:lsq-exr-ohm). Mỗi điện áp có $u = \qty{0.010}{V}$, còn các dòng điện được coi là chính xác. Các số đọc là mô phỏng.

| $I$ (mA) | 10 | 20 | 30 | 40 | 50 |
| --- | --- | --- | --- | --- | --- |
| $V$ (V) | 0,456 | 0,960 | 1,408 | 1,892 | 2,350 |

(a) Khớp $V = A + RI$ và tìm $R$ cùng độ bất định chuẩn của nó. (b) $A$ có tương thích với không không? (c) Tìm $\chi^2$, và so sánh nó với số bậc tự do. (d) Hóa ra các dòng điện có $u = \qty{0.05}{mA}$. Điều đó có làm thay đổi phép khớp không?
:::

::: figure fig:lsq-exr-ohm {fig=f2-09-exr-ohm width=0.8}
Mạch điện của @exr:lsq-ohm: nguồn, ampe kế và điện trở mắc thành một vòng, với vôn kế mắc song song với điện trở. Bên cạnh là năm số đọc mô phỏng của điện áp theo dòng điện, từ 10 mA đến 50 mA, với các thanh $\pm \qty{0.010}{V}$, quá ngắn để lộ ra ngoài các chấm.
:::

::: exercise exr:lsq-cooling {level=2 kind=data}
Một cốc nước nguội dần trong căn phòng ở 20,0 °C, và một nhiệt kế có $u = 0{,}2$ °C đọc nhiệt độ của nó cứ 2 phút một lần. Các số đọc là mô phỏng.

| $t$ (phút) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số đọc (°C) | 69,6 | 63,6 | 58,5 | 53,6 | 49,1 | 45,5 | 42,7 | 39,6 | 37,1 | 35,3 | 33,0 |

(a) Lập độ chênh $\theta$ so với nhiệt độ phòng, và khớp $\ln\theta = \ln\theta_0 - t/\tau$ với các trọng số của @eq:lsq-u-ln. Tìm $\tau$ cùng độ bất định chuẩn của nó, và $\theta_0$. (b) Khớp lại với trọng số bằng nhau, và so sánh $\tau$. (c) Phép khớp có trọng số tin những điểm nào nhất, và vì sao?
:::

::: exercise exr:lsq-centring {level=2 kind=computation}
Khớp lại lò xo của @ex:lsq-spring với khối lượng dời gốc $m' = m - \qty{0.300}{kg}$. (a) Chứng minh rằng tung độ gốc mới là $\bar{y} = \qty{0.3972}{m}$ và $u(A', B) = 0$. (b) Với $s = \qty{1.402}{mm}$, tìm $u(A')$. (c) Tìm lại $u(A)$ tại $m = 0$ từ $u(A')$ và $u(B) = \qty{0.004435}{m/kg}$, và so sánh với @sec:lsq-parameter-uncertainty.
:::

::: exercise exr:lsq-design {level=2 kind=computation}
Bạn được đặt sáu chiều dài trong khoảng 0,3 m đến 1,5 m, mỗi chiều dài có cùng $u(T^2)$ (@fig:lsq-exr-design). (a) So sánh $u(B)$ khi sáu chiều dài trải đều với $u(B)$ khi ba chiều dài dồn ở mỗi đầu. (b) Cách bố trí dồn ở hai đầu cho $u(B)$ nhỏ hơn. Vậy vì sao bài thực hành của @sec:lsq-pendulum-lengths-lab vẫn trải đều các chiều dài?
:::

::: figure fig:lsq-exr-design {fig=f2-09-exr-design width=0.8}
Hai cách bố trí chiều dài của @exr:lsq-design, trên cùng một trục chiều dài từ 0,3 m đến 1,5 m. Phía trên: sáu chấm trải đều. Phía dưới: ba chấm chồng lên nhau ở 0,3 m và ba chấm ở 1,5 m.
:::

## Phần dư và mô hình

::: exercise exr:lsq-residual-plots {level=1 kind=context}
@fig:lsq-exr-residuals cho thấy bốn đồ thị phần dư của các phép khớp mô phỏng, theo đơn vị độ bất định chuẩn của các điểm. Với mỗi đồ thị, hãy nói có gì sai, nếu có, và bạn sẽ làm gì tiếp theo.
:::

::: figure fig:lsq-exr-residuals {fig=f2-09-exr-residuals width=1}
Bốn đồ thị phần dư của @exr:lsq-residual-plots, mỗi đồ thị có mười hai điểm mô phỏng theo $x$ và một dải xám từ $-1$ đến $+1$. (a) Các điểm tản trong khoảng $\pm 2$, không theo dạng nào. (b) Các điểm tạo thành hình chữ U, cao ở hai đầu và thấp ở giữa. (c) Các điểm tản trong khoảng $\pm 1$ ở bên trái và trong khoảng $\pm 4$ ở bên phải. (d) Mười một điểm tản trong khoảng $\pm 2$, và một điểm nằm ở $+6$.
:::

::: exercise exr:lsq-eye {level=1 kind=estimation}
@fig:lsq-exr-eye cho thấy tám điểm mô phỏng, mỗi điểm có $u = 0{,}40$, tại $x = 1$ đến 8. Các giá trị của $y$ là 2,87; 2,73; 3,65; 3,80; 5,83; 5,90; 6,76 và 8,08. (a) Đặt thước lên hình, kẻ đường thẳng tốt nhất bằng mắt, và đọc hệ số góc và tung độ gốc của nó. (b) Khớp đường thẳng bằng bình phương tối thiểu và tìm $A$, $B$ cùng các độ bất định chuẩn của chúng. (c) Đường kẻ bằng mắt của bạn cách phép khớp bao xa, theo đơn vị $u(B)$?
:::

::: figure fig:lsq-exr-eye {fig=f2-09-exr-eye width=0.8}
Tám điểm mô phỏng của @exr:lsq-eye, $y$ theo $x$ từ 1 đến 8, mỗi điểm có một thanh $\pm 0{,}40$, trên một lưới mịn. Các điểm tăng từ khoảng 2,9 đến khoảng 8,1.
:::

::: exercise exr:lsq-effective-variance {level=2 kind=derivation}
(a) Một điểm có sai số độc lập ở $x_i$ và $y_i$. Áp dụng định luật truyền độ bất định cho $d_i = y_i - A - Bx_i$, với $A$ và $B$ giữ cố định, để suy ra $u_\mathrm{eff}^2 = u^2(y_i) + B^2 u^2(x_i)$. (b) Với con lắc tại $L = \qty{0.300}{m}$, $u(T^2) = \qty{0.00512}{s^2}$, $u(L) = \qty{0.0005}{m}$ và $B = \qty{4.022}{s^2/m}$. Tìm $u_\mathrm{eff}$ và số phần trăm mà nó vượt $u(T^2)$. (c) Vì sao một thước dây ngắn đi 1 mm ở mọi chiều dài lại không thuộc về $u(x_i)$?
:::

::: exercise exr:lsq-phone-size {level=3 kind=estimation}
Bài thực hành coi điện thoại là một điểm. Giả sử thay vào đó điện thoại, kích thước 0,160 m nhân 0,075 m, dao động như một tấm cứng quanh điểm treo (@fig:lsq-exr-phone). Một vật rắn có bán kính quán tính $r_\mathrm{g}$ đối với khối tâm có $T^2 = (4\pi^2/g)(\ell + r_\mathrm{g}^2/\ell)$, như ở @sec:bdg-measurement-model. Một tấm mỏng có các cạnh $a$ và $b$ có $r_\mathrm{g}^2 = (a^2 + b^2)/12$. (a) Tìm $r_\mathrm{g}$. (b) Tìm phần $T^2$ tăng thêm ở chiều dài ngắn nhất, $\ell = \qty{0.380}{m}$, và ở chiều dài lớn nhất, $\ell = \qty{1.580}{m}$. (c) So sánh chúng với $u_\mathrm{eff} = \qty{0.0055}{s^2}$ ở chiều dài ngắn nhất. Đồ thị phần dư của bài thực hành có cho thấy số hạng này không? (d) Bạn sẽ hiệu chính các số đọc của bài thực hành cho hiệu ứng này như thế nào?
:::

::: figure fig:lsq-exr-phone {fig=f2-09-exr-phone width=0.7}
Điện thoại của @exr:lsq-phone-size vẽ thành một hình chữ nhật 0,160 m nhân 0,075 m, treo bằng hai sợi chỉ từ một điểm treo. Một đường nét đứt chạy từ điểm treo đến tâm hình chữ nhật và được ghi $\ell$.
:::

## Millikan, Norris và bài thực hành

::: exercise exr:lsq-millikan-five {level=2 kind=data}
Bỏ vạch 2535 Å khỏi sáu số đọc hãm của Millikan ở @sec:lsq-millikan. (a) Khớp lại năm vạch còn lại với các trọng số của @eq:lsq-u-ps, và tìm $h/e$ cùng $u$ của nó. (b) Khớp lại chúng với trọng số bằng nhau và $s$. (c) Phép khớp nào thay đổi nhiều hơn khi bỏ vạch đó, và vì sao?
:::

::: exercise exr:lsq-norris {level=2 kind=data}
Lấy bộ dữ liệu Norris của NIST [@nist-strd-norris], tức thư mục `data/F2/nist-strd-norris/` của cuốn sách này. (a) Khớp nó bằng chương trình của riêng bạn hoặc bằng bảng tính, và tìm $A$, $B$, $u(A)$, $u(B)$ và $s$. (b) Với mỗi đại lượng, đếm số chữ số có nghĩa khớp với giá trị được chứng nhận, tức $-\log_{10}$ của sai số tương đối. (c) Làm lại (a) với $x$ thay bằng $x + 10^6$, và giải thích điều xảy ra với hệ số góc.
:::

::: exercise exr:lsq-seconds {level=2 kind=computation}
Một con lắc giây có chu kì 2 s. Hãy dùng kết quả của bài thực hành, $A = \qty{0.327035}{s^2}$, $B = \qty{4.022173}{s^2/m}$, $u(A) = \qty{0.0064064}{s^2}$, $u(B) = \qty{0.0075298}{s^2/m}$ và $u(A, B) = \qty{-4.2515e-5}{s^4/m}$ (@fig:lsq-exr-seconds). (a) Tìm chiều dài $L_\mathrm{s}$ cho $T^2 = \qty{4}{s^2}$. (b) Tìm $u(L_\mathrm{s})$, có và không có hiệp phương sai. (c) Vì sao hiệp phương sai lại quan trọng đến thế ở đây?
:::

::: figure fig:lsq-exr-seconds {fig=f2-09-exr-seconds width=0.8}
Đường thẳng khớp của bài thực hành mô phỏng, $T^2$ theo $L$ từ 0,8 m đến 1,0 m, cùng dải $\pm u(y_0)$ của nó, ở thang này mảnh hơn cả đường thẳng. Một đường nét đứt nằm ngang tại $T^2 = \qty{4}{s^2}$ gặp đường thẳng, và từ đó một đường nét đứt thẳng đứng hạ xuống trục $L$, được ghi $L_\mathrm{s}$.
:::

::: exercise exr:lsq-lab-own {level=2 kind=context}
Làm bài thực hành của @sec:lsq-pendulum-lengths-lab bằng điện thoại của chính bạn. (a) Báo cáo $g$ và $c$ cùng các độ bất định chuẩn và hệ số tương quan của chúng. (b) Vẽ đồ thị phần dư, và nói mô hình có đạt không. (c) Dự đoán chu kì ở một chiều dài bạn chưa dùng, cùng $u$ của nó, và kiểm tra dự đoán bằng phương pháp của @sec:cmb-two-results.
:::

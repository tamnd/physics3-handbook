---
title: Kết cấu và khớp dữ liệu
source: content/F3-mathematical-methods-for-physics-i/10-matrices/05-mtx-structures.md
source_hash: "f707f578"
translator: agent
reviewed_by: ""
---

Bạn đi qua một cây cầu thép dành cho người đi bộ, và nó đứng vững. Mỗi thanh của cầu đẩy hoặc kéo, và tại mỗi khớp các lực đó cùng với sức nặng của bạn cộng lại bằng không. Mỗi điều kiện cân bằng viết được thành một dòng số, thế là bạn lại có một hệ phương trình tuyến tính, với lực thay cho dòng điện. Trong mục này chúng ta giải hệ đó cho một khung nhỏ. Sau đó chúng ta gặp một hệ kiểu khác, có nhiều phép đo hơn số ẩn: tìm đường thẳng hợp nhất với một loạt số liệu.

## Các lực trong một giàn

Một giàn là một khung gồm các thanh thẳng nối với nhau ở hai đầu bằng các chốt. Khi các tải đặt tại các khớp, mỗi thanh chỉ có thể kéo hoặc đẩy dọc theo chính nó. Một thanh chịu lực căng kéo hai khớp ở hai đầu của nó lại gần nhau, và một thanh chịu lực nén đẩy chúng ra xa nhau. Gọi lực của một thanh là $T$, dương khi là lực căng. Các khớp đứng yên, nên tổng các lực tại mỗi khớp bằng không, như trong @eq:vec-equilibrium. @fig:mtx-truss cho thấy một giàn gồm ba thanh.

::: figure fig:mtx-truss {fig=f3-10-truss width=1}
Một giàn ba thanh. (a) Khớp A đặt trên một gối cố định và B trên một gối con lăn, cách nhau \qty{4.0}{m}. Khớp C ở bên phải A \qty{1.0}{m} và cao hơn \qty{1.5}{m}, và nó mang một tải \qty{10}{kN}. Các thanh AC và BC chịu lực nén (màu nhấn), và AB chịu lực căng (màu mực). (b) Các lực tại khớp C: tải và các lực đẩy của hai thanh cộng lại bằng không.
:::

::: example ex:mtx-truss (Một giàn ba thanh)
Tìm các lực trong ba thanh của @fig:mtx-truss và các phản lực của các gối.

*Ước lượng.* Tải ở gần A hơn, nên A mang phần lớn hơn, khoảng ba phần tư. Hai thanh xiên cùng đẩy C lên, và thanh AC dốc hơn nên mang phần lớn tải, vì vậy lực của nó không khác nhiều so với tải.

*Các ẩn.* Có sáu ẩn: các lực $T_\mathrm{AC}$, $T_\mathrm{BC}$ và $T_\mathrm{AB}$ của các thanh, lực đẩy $(A_x, A_y)$ của gối cố định và lực đẩy $B_y$ của gối con lăn, lực này chỉ hướng lên trên. Vectơ đơn vị từ A tới C là $\hat{\mathbf{u}}_\mathrm{AC} = (1{,}0; 1{,}5)/1{,}803 = (0{,}555; 0{,}832)$. Từ B tới C, nó là $\hat{\mathbf{u}}_\mathrm{BC} = (-3{,}0; 1{,}5)/3{,}354 = (-0{,}894; 0{,}447)$.

*Các phương trình.* Tại mỗi khớp, tổng theo $x$ và tổng theo $y$ bằng không. Một thanh chịu lực căng kéo khớp C về phía A, dọc theo $-\hat{\mathbf{u}}_\mathrm{AC}$. Sáu phương trình, với các lực tính bằng kN, là
$$ \begin{aligned} \text{C:}&\quad -0.555\,T_\mathrm{AC} + 0.894\,T_\mathrm{BC} = 0 , && -0.832\,T_\mathrm{AC} - 0.447\,T_\mathrm{BC} = 10 , \\ \text{B:}&\quad -0.894\,T_\mathrm{BC} - T_\mathrm{AB} = 0 , && 0.447\,T_\mathrm{BC} + B_y = 0 , \\ \text{A:}&\quad 0.555\,T_\mathrm{AC} + T_\mathrm{AB} + A_x = 0 , && 0.832\,T_\mathrm{AC} + A_y = 0 . \end{aligned} $$ {#eq:mtx-truss}

*Nghiệm.* Hai phương trình tại C chỉ có hai ẩn. Phương trình thứ nhất cho $T_\mathrm{BC} = 0{,}620\,T_\mathrm{AC}$, rồi phương trình thứ hai cho $T_\mathrm{AC} = -10/1{,}109 = \qty{-9.01}{kN}$ và $T_\mathrm{BC} = \qty{-5.59}{kN}$. Với các giá trị này, khớp B cho $T_\mathrm{AB} = \qty{5.00}{kN}$ và $B_y = \qty{2.50}{kN}$, và khớp A cho $A_x = 0$ và $A_y = \qty{7.50}{kN}$. Các thanh AC và BC chịu lực nén, và thanh AB chịu lực căng.

*Kiểm tra.* Các gối mang $7{,}50 + 2{,}50 = \qty{10.0}{kN}$, bằng tải. Lấy mômen lực đối với A: tải cho $\qty{10}{kN} \times \qty{1.0}{m}$, và gối con lăn cho $\qty{2.50}{kN} \times \qty{4.0}{m}$, cùng một giá trị.
:::

Sáu phương trình tạo thành một hệ $\mathsf{A}\mathbf{x} = \mathbf{b}$ với một ma trận 6 × 6. Ở đây ta giải được từng khớp một, vì khớp C chỉ có hai ẩn. Một giàn lớn hơn thường không có chỗ bắt đầu dễ như vậy, và bạn phải giải cả hệ. Một cây cầu có 50 khớp cho 100 phương trình, và một chương trình giải tất cả cùng một lúc. Nếu định thức của ma trận bằng không, khung có thể chuyển động mà độ dài các thanh không đổi. Bốn thanh nối thành hình vuông bằng chốt ở các đỉnh là một ví dụ: đẩy vào một góc là cả hình đổ nghiêng đi. Một khung như vậy là một cơ cấu, và nói chung nó không mang được tải.

## Một đường thẳng qua dữ liệu

Bạn đo một đại lượng $y$ tại các giá trị $x_1, \ldots, x_n$ và vẽ $n$ điểm. Các điểm nằm gần như trên một đường thẳng, nhưng không đường thẳng nào đi qua tất cả. Đường thẳng $y = a + bx$ nào là tốt nhất? Với mỗi điểm, phần dư $r_i = y_i - a - b x_i$ cho biết đường thẳng lệch bao nhiêu. Phương pháp bình phương tối thiểu chọn đường thẳng có tổng $\sum r_i^2$ nhỏ nhất. Ở đó các đạo hàm theo $a$ và theo $b$ bằng không:
$$ \frac{\partial}{\partial a} \sum r_i^2 = -2 \sum r_i = 0 , \qquad \frac{\partial}{\partial b} \sum r_i^2 = -2 \sum x_i\, r_i = 0 . $$
Thay $r_i$ vào, và bạn được hai phương trình tuyến tính cho $a$ và $b$, hệ phương trình chuẩn:
$$ \begin{pmatrix} n & \sum x_i \\ \sum x_i & \sum x_i^2 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} \sum y_i \\ \sum x_i y_i \end{pmatrix} . $$ {#eq:mtx-normal}
Ở dạng ma trận, đặt các hàng $(1, x_i)$ vào một ma trận $n$ × 2 là $\mathsf{X}$. Khi đó @eq:mtx-normal là $\mathsf{X}^\mathsf{T}\mathsf{X}\,\mathbf{p} = \mathsf{X}^\mathsf{T}\mathbf{y}$, với $\mathbf{p} = (a, b)$. Dạng này đúng cho mọi mô hình tuyến tính theo các tham số, chẳng hạn một parabol $a + bx + cx^2$ với ba tham số.

## Xu hướng của khí cacbon điôxit

Khí cacbon điôxit trong không khí tăng nhanh tới mức nào? Tập dữ liệu `mauna-loa-co2` chứa giá trị trung bình hằng năm tại Mauna Loa, Hawaii, từ 1959 tới 2025 [@noaagml2026]. Mỗi giá trị là một phần mol trong không khí khô, tính bằng µmol/mol, còn gọi là phần triệu, với độ bất định chuẩn \qty{0.12}{µmol/mol}. @fig:mtx-co2-fit cho thấy các năm từ 1990 tới 2020 cùng với đường thẳng bình phương tối thiểu.

::: figure fig:mtx-co2-fit {fig=f3-10-co2-fit width=1}
Xu hướng của khí cacbon điôxit tại Mauna Loa, từ tập dữ liệu `mauna-loa-co2`. (a) Giá trị trung bình hằng năm từ 1990 tới 2020 (các chấm) và đường thẳng bình phương tối thiểu (màu nhấn), với hệ số góc \qty{2.01}{µmol/mol} mỗi năm. (b) Các phần dư: chúng giảm rồi tăng, một đường cong chứ không phải một sự phân tán quanh không.
:::

::: example ex:mtx-co2 (Xu hướng của khí cacbon điôxit)
Tìm đường thẳng bình phương tối thiểu qua 31 giá trị trung bình hằng năm từ 1990 tới 2020, với $x$ là số năm sau 1990.

*Ước lượng.* Giá trị tăng từ \qty{354.45}{µmol/mol} năm 1990 lên \qty{414.21}{µmol/mol} năm 2020, tức khoảng 60 trong 30 năm. Vậy hệ số góc gần 2 mỗi năm, và tung độ gốc gần 354.

*Các tổng.* Với $x_i = 0, 1, \ldots, 30$: $n = 31$, $\sum x_i = 465$ và $\sum x_i^2 = 9455$. Từ tập dữ liệu, $\sum y_i = 11811{,}87$ và $\sum x_i y_i = 182173{,}79$, tính bằng µmol/mol và µmol/mol nhân năm.

*Nghiệm.* Theo @eq:mtx-inverse, định thức của ma trận của @eq:mtx-normal là $31 \times 9455 - 465^2 = 76880$. Khi đó
$$ b = \frac{31 \times 182173.79 - 465 \times 11811.87}{76880} = 2.014 , \qquad a = \frac{11811.87 - 465\,b}{31} = 350.81 . $$
Xu hướng là $y = 350{,}81 + 2{,}014\,x$, một mức tăng \qty{2.01}{µmol/mol} mỗi năm.

*Kiểm tra.* Đường thẳng đi qua điểm trung bình, $(15; 381{,}03)$, như phương trình chuẩn thứ nhất nói: $350{,}81 + 2{,}014 \times 15 = 381{,}02$.
:::

Các phần dư trong @fig:mtx-co2-fit b cho bạn biết nhiều hơn đường thẳng. Chúng bằng \qty{3.6}{µmol/mol} năm 1990, gần \qty{-1.5}{µmol/mol} ở những năm giữa và \qty{3.0}{µmol/mol} năm 2020. Độ phân tán của chúng là \qty{1.5}{µmol/mol}, gấp hơn mười lần độ bất định của mỗi giá trị, và chúng đi theo một đường cong. Vậy đường thẳng không phải là mô hình đúng: khí cacbon điôxit tăng ngày càng nhanh theo năm tháng. Đường thẳng dự đoán \qty{421.3}{µmol/mol} cho năm 2025, còn tập dữ liệu cho \qty{427.35}{µmol/mol}. @exr:mtx-co2-quadratic khớp một parabol, có ba tham số và một hệ 3 × 3.

::: check chk:mtx-structures
1. Dời khớp C của @fig:mtx-truss tới điểm ở phía trên trung điểm của AB, ở cùng độ cao. Bây giờ các gối chia nhau tải \qty{10}{kN} như thế nào?
2. Viết hệ phương trình chuẩn @eq:mtx-normal cho ba điểm $(0, 1)$, $(1, 3)$ và $(2, 4)$, và giải nó.
3. Vì sao các phần dư của một phép khớp tốt phân tán ở cả hai phía của không, không theo quy luật nào?
:::

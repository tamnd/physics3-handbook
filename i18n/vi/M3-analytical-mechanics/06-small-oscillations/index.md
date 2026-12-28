---
title: Dao động nhỏ
source: content/M3-analytical-mechanics/06-small-oscillations/index.md
source_hash: "6ff20bc0"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:sml-opening {fig=m3-06-opening width=1}
(a) Phân tử cacbon điôxit trong ba kiểu dao động, với các mũi tên tại một thời điểm. (b) Nhiệt mà mặt đất phát ra ở \qty{288}{K}, phân bố theo số sóng, với ba dao động của CO$_2$ được đánh dấu trên đó. Hãy để ý dao động uốn nằm ở đâu trên đường cong.
:::

Trong một bài giảng tại Hội Hoàng gia năm 1861, John Tyndall kể lại cách ông lần lượt nạp hết khí này đến khí khác vào một ống thiếc được đánh bóng. Ống dài bốn foot và được bịt bằng các tấm muối mỏ. Ở một đầu, một khối lập phương chứa nước nóng truyền nhiệt dọc theo ống, và ở đầu kia một pin nhiệt điện đo phần nhiệt đi qua [@tyndall1861, pp. 3-4]. Không khí khô, ôxi, nitơ và hiđrô không làm số đo thay đổi chút nào mà ông có thể thấy được. Axit cacbonic, tức cacbon điôxit ngày nay, hấp thụ nhiều gấp khoảng 150 lần ôxi trong ống của ông [@tyndall1861, p. 34]. Ông hiểu điều đó có ý nghĩa gì với khí hậu. Nhiệt của mặt đất bị hơi nước và axit cacbonic, những thành phần nhỏ của không khí, giữ lại, còn ôxi và nitơ trong không khí hầu như không giữ chút nào [@tyndall1861, p. 28].

Phân tử hấp thụ ánh sáng hồng ngoại khi ánh sáng làm nó rung ở một trong các tần số riêng của nó. Vậy câu hỏi là một câu hỏi cơ học. Phân tử CO$_2$ gồm ba nguyên tử thẳng hàng, nối với nhau bằng những lò xo của lực điện. Một vật như vậy dao động thế nào, ở những tần số nào, và vì sao nitơ không dao động theo một cách mà ánh sáng có thể kích thích? @fig:sml-opening (b) cho thấy vì sao câu trả lời quan trọng. Mặt đất ở \qty{288}{K} bức xạ như vật đen phát ra nhiều nhiệt nhất trên mỗi đơn vị số sóng ở gần \qty{565}{cm^-1}, và một dao động của CO$_2$ nằm sát đỉnh đó.

Mọi câu hỏi như vậy đều bắt đầu giống nhau. Một hệ nằm yên ở vị trí cân bằng, và có gì đó làm nó lệch đi một chút. Gần vị trí cân bằng, hàm Lagrange của hệ là một biểu thức bậc hai theo các độ lệch và tốc độ biến thiên của chúng, và chuyển động là tổng của các dao động đơn giản, tức các mode chuẩn. M2 đã tìm các mode của những khối và lò xo từ các định luật Newton, và F3 tìm chúng dưới dạng các vectơ riêng. Chương này thu được chúng từ hàm Lagrange của một hệ bất kì, trong tọa độ bất kì. Ma trận khối lượng đến từ động năng, còn ma trận độ cứng đến từ thế năng. Chính điều đó làm phương pháp dùng được cho một phân tử, một con lắc kép bằng thước hay một hạt cườm trên một vòng tròn đang quay.

Chương dùng các dao động tử liên kết của M2 (@sec:cpl-normal-modes, @sec:cpl-eigenvalues), các giá trị riêng của F3 (@sec:eig-symmetric, @sec:eig-molecules), vị trí cân bằng của M1 (@sec:energy-diagrams), và hàm Lagrange của con lắc kép bằng thước (@ex:lag-rulers, @ex:lag-ruler-modes).

## Mục tiêu

Sau chương này bạn có thể:

- khai triển hàm Lagrange quanh một vị trí cân bằng bền tới bậc hai, và đọc ra ma trận khối lượng và ma trận độ cứng;
- tìm các mode chuẩn từ $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$, cùng dạng mode của chúng, và kiểm tra rằng chúng trực giao với trọng số $\mathsf{M}$;
- viết chuyển động theo các tọa độ chuẩn, trong đó hàm Lagrange là tổng của các dao động tử, và tách một trạng thái ban đầu thành các mode;
- đếm các dao động của một phân tử, tìm các mode của cacbon điôxit, và nói mode nào hấp thụ ánh sáng hồng ngoại;
- tìm các dao động nhỏ quanh một vị trí cân bằng trong hệ quy chiếu quay, và xác định vị trí cân bằng đó có bền hay không;
- chỉnh một con lắc Wilberforce, và quan sát năng lượng chuyển qua lại giữa hai mode của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng chuỗi Taylor, định thức của các ma trận nhỏ, con lắc, và các mode chuẩn của M2. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:energy-diagrams, @sec:cpl-normal-modes, @sec:cpl-eigenvalues hoặc @sec:eig-symmetric.

::: check chk:sml-ready
1. Khai triển $\cos\theta$ quanh $\theta = 0$ tới số hạng chứa $\theta^2$. Khai triển $1/x$ quanh $x = 1$ tới số hạng chứa $(x - 1)^2$.
2. Một con lắc có quả lắc khối lượng $m$ gắn trên một thanh nhẹ dài $l$. Viết động năng và thế năng của nó theo góc $\theta$, và cho biết tần số góc của các dao động nhỏ.
3. Tìm ma trận các đạo hàm bậc hai của $U(x, y) = x^2 + xy + 2y^2$.
4. Tìm hai giá trị của $\lambda$ sao cho $\det\left[\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix} - \lambda\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}\right] = 0$.
5. Hai khối giống nhau khối lượng $m$ nằm giữa hai bức tường, nối với tường và với nhau bằng ba lò xo giống nhau độ cứng $k$. Cho biết hai tần số góc của các mode chuẩn.
:::

## Dự đoán

::: figure fig:sml-predict {fig=m3-06-predict width=0.7}
Một phân tử CO$_2$ có nguyên tử cacbon thường, và một phân tử có nguyên tử cacbon-13, nặng hơn một phần mười hai. Các liên kết ở hai phân tử như nhau. Bên dưới là ba dải hấp thụ của phân tử thường. Những dải nào dịch chuyển khi cacbon nặng hơn?
:::

Trước khi đọc tiếp, hãy nhìn @fig:sml-predict. Cacbon-13 có nhiều hơn cacbon thường một neutron, và có cùng các electron, nên nó tạo ra cùng các liên kết. Đặt nó vào giữa một phân tử CO$_2$, thì các lò xo giữ nguyên còn một khối lượng tăng lên. Khối lượng lớn hơn chắc hẳn sẽ làm dao động chậm lại. Nhưng nó có làm chậm cả ba dao động không? Bao nhiêu trong ba dải dịch về phía số sóng thấp hơn: cả ba, hai, một hay không dải nào? Hãy viết ra dự đoán của bạn kèm một lí do. @sec:sml-molecule trả lời câu hỏi này.

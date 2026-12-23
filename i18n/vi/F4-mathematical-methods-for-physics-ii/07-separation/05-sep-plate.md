---
title: Một tấm có một cạnh nóng
source: content/F4-mathematical-methods-for-physics-ii/07-separation/05-sep-plate.md
source_hash: "97f3c210"
translator: agent
reviewed_by: ""
---

Một bộ tản nhiệt, tấm hấp thụ của bộ thu năng lượng mặt trời và một sàn nhà nằm trên ống nước nóng đều nhận nhiệt từ một cạnh nóng vào một tấm phẳng. Hãy xét trường hợp đơn giản nhất. Một tấm nhôm vuông cạnh \qty{20}{cm} có một cạnh được giữ ở \qty{70}{°C} bằng một ống nước nóng, và ba cạnh kia ở \qty{20}{°C} bằng các rãnh nước máy. Hai mặt tấm được cách nhiệt, nên nhiệt chỉ chảy trong mặt phẳng. Đặt lên tấm một dải phim tinh thể lỏng lấy từ nhiệt kế bể cá, và mỗi con số sẽ sáng lên ở chỗ tấm có nhiệt độ ấy. Khi các con số thôi chạy, những số ấm vẫn nằm gần ống. Tâm tấm ấm đến đâu, và hơi ấm của ống vào sâu trong tấm bao xa?

## Phương trình Laplace trong hình chữ nhật

Tấm ở trạng thái dừng, nên đạo hàm theo thời gian trong phương trình nhiệt bằng không, và nhiệt độ tuân theo phương trình Laplace của Chương 6, @eq:pde-laplace. Đo nhiệt độ từ các cạnh lạnh, $u = T - \qty{20}{°C}$, và đặt cạnh nóng trên đường $y = 0$. Tấm chiếm $0 < x < a$ và $0 < y < b$, với $u = u_0 = \qty{50}{K}$ trên cạnh nóng và $u = 0$ trên ba cạnh kia.

Lại đoán một tích, $u = X(x)\,Y(y)$. Phương trình Laplace thành $X''Y + XY'' = 0$, và chia cho $XY$ thì được
$$ \frac{X''}{X} = -\frac{Y''}{Y} = -k^2 . $$
Vế trái chỉ phụ thuộc $x$ và vế phải chỉ phụ thuộc $y$, nên cả hai bằng cùng một hằng số, như ở @sec:sep-modes. Hai cạnh $x = 0$ và $x = a$ đều bằng không, và chỉ hàm sin mới bằng không ở hai đầu. Vậy hằng số âm, $X = \sin(n\pi x/a)$ với $k = n\pi/a$, và khi đó $Y'' = k^2 Y$. Phương trình này có nghiệm $\cosh ky$ và $\sinh ky$, còn cạnh xa cần $Y(b) = 0$. Tổ hợp $\sinh k(b - y)$ làm được điều đó. Chia cho giá trị trên cạnh nóng, và tấm thành một tổng các mode:
$$ u(x, y) = \sum_n c_n \sin\frac{n\pi x}{a}\,\frac{\sinh\bigl(n\pi(b - y)/a\bigr)}{\sinh(n\pi b/a)} . $$ {#eq:sep-plate}

Trên cạnh nóng mỗi phân số bằng $1$, nên các trọng số $c_n$ là trọng số sin của cạnh. Theo @eq:sep-coefficients, một hằng số $u_0$ có
$$ c_n = \frac{2}{a}\int_0^a u_0\sin\frac{n\pi x}{a}\,\mathrm{d}x = \frac{2u_0}{n\pi}\bigl(1 - \cos n\pi\bigr) , $$
tức là $4u_0/(n\pi)$ với $n$ lẻ và bằng không với $n$ chẵn. Đây là chuỗi của thanh nhúng vào nước đá ở @exr:sep-block. Ở đây nó mô tả một nơi chốn, cạnh của một tấm, chứ không phải một thời điểm. @fig:sep-plate cho tổng này trên một tấm vuông.

::: figure fig:sep-plate {fig=f4-07-plate width=1 interactive=sep-plate}
Nhiệt độ dừng của một tấm vuông cạnh \qty{20}{cm}, với cạnh trái ở \qty{70}{°C} (màu nhấn) và ba cạnh kia ở \qty{20}{°C}, theo @eq:sep-plate. (a) Các dải xám, càng nóng càng đậm, nằm giữa các đường đẳng nhiệt 25, 30, 40, 50 và \qty{60}{°C}. Tâm (chấm) ở \qty{32.5}{°C}. (b) Nhiệt độ dọc đường giữa theo khoảng cách $y$ tới cạnh nóng: cả chuỗi (màu nhấn) và riêng mode đầu (nét đứt), hai đường chỉ khác nhau gần cạnh nóng. Trong hình động, thanh trượt đặt chiều dài của tấm từ \qty{5}{cm} tới \qty{40}{cm}, và các đường đẳng nhiệt cùng đường giữa thay đổi theo.
:::

## Sin và sinh

Cũng hằng số ấy đã tách thanh ở @sec:sep-modes thành một hàm sin theo không gian và một hàm mũ theo thời gian. Ở đây cả hai hướng đều là không gian, và dấu quyết định hướng nào nhận hàm sin. Hàm sin đi theo hướng có giá trị không ở cả hai đầu. Hướng kia nhận $\cosh$ và $\sinh$, những hàm không bao giờ trở về không sau khi đã rời khỏi nó. Nếu cạnh nóng là cạnh $x = 0$ thì các hàm sin sẽ chạy theo $y$.

Mỗi mode giảm dần vào trong tấm. Trong một tấm dài, $\sinh\bigl(n\pi(b - y)/a\bigr)/\sinh(n\pi b/a)$ gần bằng $e^{-n\pi y/a}$, nên mode $n$ giảm đi $e$ lần qua độ sâu $a/(n\pi)$. Trên tấm rộng \qty{20}{cm}, các độ sâu này là \qty{6.37}{cm}, \qty{2.12}{cm} và \qty{1.27}{cm} với $n = 1$, $3$ và $5$. Trên thanh, các tốc độ tăng theo $n^2$, vì thời gian vào phương trình nhiệt một lần còn không gian vào hai lần. Trong tấm cả hai hướng đều vào hai lần, nên độ sâu chỉ co lại theo $1/n$. @fig:sep-plate-factors vẽ hai thừa số.

::: figure fig:sep-plate-factors {fig=f4-07-plate-factors width=1}
Hai thừa số của @eq:sep-plate. (a) Dọc cạnh nóng: bậc \qty{50}{K} (nét đứt) và tổng của một, hai và mười mode sin lẻ đầu tiên, tổng cuối có màu nhấn. Các tổng vọt lố gần các góc. (b) Vào trong tấm vuông, trên thang logarit: các thừa số $\sinh\bigl(n\pi(a - y)/a\bigr)/\sinh(n\pi)$ với $n = 1$ (màu nhấn), $3$ và $5$. Chúng gần như các đường thẳng của $e^{-n\pi y/a}$, và chỉ đường đầu cong xuống để về $0$ ở cạnh xa.
:::

Các góc của cạnh nóng nhảy từ \qty{70}{°C} xuống \qty{20}{°C}, và các trọng số chỉ giảm theo $1/n$. Ngay trên cạnh, các tổng riêng vọt lố, như ở @exr:sep-block (@fig:sep-plate-factors). Vào trong tấm một bước, các thừa số $e^{-n\pi y/a}$ dập tắt các mode cao. Ở độ sâu \qty{1}{cm}, mode $n = 21$ chỉ còn giữ $e^{-3{,}3} = 0{,}037$ trọng số. Vậy chừng một tá mode cho đúng tấm ở cách cạnh nóng một chút, và mode đầu cho đúng tấm ở xa.

## Suy giảm vào trong tấm

::: example ex:sep-square-plate (Tâm của một tấm vuông)
Tấm vuông ở phần mở đầu có $a = b = \qty{20}{cm}$, cạnh nóng ở \qty{70}{°C} và ba cạnh kia ở \qty{20}{°C}. Tìm nhiệt độ ở tâm, và ở điểm trên đường giữa cách cạnh nóng \qty{5}{cm}.

*Ước lượng.* @sec:pde-grids đã tìm tâm bằng cách xoay tấm. Bốn bản xoay cộng lại thành một tấm có mọi cạnh cao hơn mức lạnh \qty{50}{K}, nên nó cao hơn mức ấy \qty{50}{K} ở mọi nơi. Mỗi bản góp cho tâm cùng một phần, nên tâm cao hơn \qty{20}{°C} là $\qty{50}{K}/4 = \qty{12.5}{K}$.

*Lời giải.* Ở tâm $x = y = a/2$, và $\sinh(n\pi/2)/\sinh(n\pi) = 1/\bigl(2\cosh(n\pi/2)\bigr)$. Với $\sin(n\pi/2) = 1$, $-1$, $1$ khi $n = 1$, $3$, $5$, @eq:sep-plate cho
$$ u = \frac{4u_0}{\pi}\Bigl(\frac{1}{2\cosh(\pi/2)} - \frac{1}{6\cosh(3\pi/2)} + \frac{1}{10\cosh(5\pi/2)} - \dots\Bigr) = \qty{12.686}{K} - \qty{0.191}{K} + \qty{0.005}{K} - \dots = \qty{12.500}{K} . $$
Tâm ở \qty{32.500}{°C}, đúng như phép xoay cho thấy, còn riêng mode đầu cho \qty{32.686}{°C}. Ở $y = \qty{5}{cm}$ không có đối xứng nào giúp được. Chuỗi cho $u = \qty{27.026}{K}$, nên điểm ấy ở \qty{47.026}{°C}. Riêng mode đầu cho \qty{48.819}{°C}, ấm quá gần \qty{2}{K}, vì gần cạnh nóng như thế các mode cao chưa tắt hết.
:::

Đường giữa trả lời câu hỏi thứ hai. Trong một dải dài rộng \qty{20}{cm}, mode đầu cho $u \approx (4u_0/\pi)\,e^{-\pi y/a}$ trên đường giữa, kể từ khoảng một phần tư bề rộng vào trong. Ở độ sâu bằng một bề rộng, giá trị ấy là \qty{2.75}{K}, nên tấm chỉ còn cách nhiệt độ các cạnh lạnh không tới \qty{3}{K}. Điểm \qty{30}{°C} của đường giữa nằm sâu \qty{11.78}{cm} theo mode đầu, và \qty{11.73}{cm} theo cả chuỗi. Trong tấm vuông, nó nằm ở \qty{11.30}{cm}, nên ở đó cạnh xa hầu như không đáng kể. Ống chỉ sưởi ấm một dải sâu chừng nửa bề rộng, dù tấm dài đến đâu.

Độ sâu $a/\pi$ chỉ phụ thuộc bề rộng. Nó không phụ thuộc kim loại hay nhiệt độ của cạnh nóng, nên một tấm đồng cũng cho đúng các đường đẳng nhiệt ấy. Cũng độ sâu $a/(n\pi)$ ấy cho biết một hoa văn trên biên lan vào khoảng không bên cạnh bao xa. Một thế biến thiên dọc một mặt với chu kì $\lambda$ sẽ tắt dần trong khoảng $\lambda/(2\pi)$ tính từ mặt ấy.

Phép tách biến dùng được ở đây vì tấm là hình chữ nhật, mỗi cạnh nằm trên một đường $x$ hoặc $y$ không đổi, và chỉ một cạnh nóng. Với hai cạnh nóng, giải cho từng cạnh rồi cộng các đáp số, như các phép xoay của phần ước lượng. Trên một đĩa, cũng các bước ấy chạy trong toạ độ cực, và Chương 10 làm việc đó. Một tấm có hình dạng bất kì thì hoàn toàn không tách được, và khi đó các lưới của @sec:pde-grids thay chỗ.

::: check chk:sep-plate
1. Vì sao hàm sin chạy dọc cạnh nóng mà không chạy vào trong tấm?
2. Một tấm vuông có hai cạnh đối nhau ở \qty{70}{°C} và hai cạnh kia ở \qty{20}{°C}. Nhiệt độ ở tâm là bao nhiêu?
3. Một dải dài rộng \qty{10}{cm} có đầu ở \qty{70}{°C} và hai cạnh ở \qty{20}{°C}. Dùng mode đầu để tìm chỗ đường giữa còn cách \qty{20}{°C} không tới \qty{1}{K}.
:::

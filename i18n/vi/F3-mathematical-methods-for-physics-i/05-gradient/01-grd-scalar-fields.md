---
title: Trường vô hướng
source: content/F3-mathematical-methods-for-physics-i/05-gradient/01-grd-scalar-fields.md
source_hash: "4f783d4f"
translator: agent
reviewed_by: ""
---

Một bản tin thời tiết cho nhiệt độ của cả một nước trên một bản đồ. Mỗi thị trấn có con số riêng của nó, và mỗi điểm giữa các thị trấn cũng vậy, kể cả nơi không có nhiệt kế nào. Nhiệt độ là một hàm của vị trí: cho nó một điểm $\mathbf{r}$, và nó trả lại một con số, $T(\mathbf{r})$. Một **trường vô hướng** là một đại lượng có một con số tại mỗi điểm của một miền không gian, như nhiệt độ $T(\mathbf{r})$ của một căn phòng hay áp suất $p(\mathbf{r})$ của không khí. Chữ vô hướng nói rằng giá trị là một con số có đơn vị và không có hướng. Chữ trường nói rằng con số thuộc về mỗi điểm của miền, không chỉ về các điểm mà ta đo nó hay vẽ nó.

Độ cao của mặt đất là một trường vô hướng trên một bản đồ phẳng. Mỗi điểm $(x, y)$ của bản đồ, với $x$ hướng về phía đông và $y$ hướng về phía bắc, có độ cao $h(x, y)$ của mặt đất so với mực nước biển. Trường có hai biến, và nó dễ vẽ. Nhiệt độ của một căn phòng phụ thuộc vào ba biến, $T(x, y, z)$, vì không khí gần trần ấm hơn không khí gần sàn. Một trường cũng có thể thay đổi theo thời gian, như nhiệt độ của căn phòng sau khi bạn bật lò sưởi. Trong chương này các trường đứng yên, và thời gian không xuất hiện.

## Đường đồng mức

Một bản đồ không thể cho thấy một con số tại mọi điểm, nhưng nó có thể cho thấy nơi trường có một giá trị cho trước. Một **bản đồ trường** của một trường vô hướng trên một mặt phẳng vẽ các đường đồng mức của nó: mỗi đường nối các điểm mà tại đó trường có một giá trị. Trên một bản đồ cho người đi bộ đường núi, các đường đồng mức của độ cao thường cách nhau \qty{20}{m} về độ cao, gọi là khoảng cao đều. Trên một bản đồ thời tiết, các đường cùng áp suất là các đường đẳng áp, và các đường cùng nhiệt độ là các đường đẳng nhiệt. Một bản đồ trường cũng tô bóng miền giữa các đường, đậm hơn cho giá trị lớn hơn, để bạn thấy ngay nơi trường cao và nơi trường thấp. @fig:grd-contour-maps cho thấy hai bản đồ trường: một ngọn đồi tròn, và nhiệt độ của căn phòng của @fig:grd-opening.

::: figure fig:grd-contour-maps {fig=f3-05-contour-maps width=1}
Hai bản đồ trường. (a) Một ngọn đồi tròn, $h = h_0 e^{-(x^2 + y^2)/w^2}$ với $h_0 = \qty{120}{m}$ và $w = \qty{400}{m}$, với các đường đồng mức cách nhau \qty{20}{m}. Điểm P là điểm của @ex:grd-hill-slopes. (b) Nhiệt độ của căn phòng của @fig:grd-opening, với một đường đẳng nhiệt cho mỗi \qty{1}{°C}. Trong cả hai bản đồ, màu xám đậm hơn nghĩa là giá trị lớn hơn.
:::

Hãy đọc một bản đồ đồng mức theo ba bước. Thứ nhất, tìm các chỗ cao và các chỗ thấp: đỉnh đồi là tâm của đường khép kín nhỏ nhất, và trong căn phòng, lò sưởi là một đỉnh và cửa sổ là một thung lũng. Thứ hai, đọc một giá trị tại một điểm giữa hai đường: nó nằm giữa các giá trị của hai đường đó. Thứ ba, đọc độ dốc từ khoảng cách giữa các đường. Ở nơi các đường gần nhau, trường thay đổi nhanh theo vị trí, và mặt đất dốc. Ở nơi chúng cách xa nhau, trường thay đổi chậm. Trên ngọn đồi, các đường gần nhau nhất ở khoảng lưng chừng, nên ngọn đồi dốc nhất ở đó, không phải ở đỉnh.

Hai đường đồng mức của một trường không bao giờ cắt nhau, vì một điểm chỉ có một giá trị. Một đường đồng mức của một trường trơn trên một mặt phẳng là một đường cong khép kín, hoặc nó chạy tới mép của bản đồ. Trong không gian, các điểm có cùng một giá trị của một trường tạo thành một mặt, không phải một đường: không khí ở \qty{20}{°C} trong một căn phòng lấp đầy một mặt uốn quanh lò sưởi. Các mặt này là các mặt mức của trường, và một đường đồng mức là giao tuyến của một mặt mức với một mặt phẳng.

## Mặt của một trường

Một trường vô hướng hai biến cũng có một hình ảnh trong không gian. Phía trên mỗi điểm $(x, y)$ của bản đồ, hãy nâng một điểm lên độ cao $z = f(x, y)$. Các điểm tạo thành một mặt, và với trường $h(x, y)$ của một ngọn đồi, mặt đó có hình dạng của ngọn đồi. @fig:grd-surface cho thấy mặt của ngọn đồi của @fig:grd-contour-maps a, và bản đồ đồng mức của nó trên mặt sàn bên dưới. Mỗi đường đồng mức là giao tuyến của mặt với một mặt phẳng nằm ngang ở độ cao của đường đó, nhìn thẳng từ trên xuống.

::: figure fig:grd-surface {fig=f3-05-surface width=1 interactive=contour-surface}
Mặt $z = h(x, y)$ của ngọn đồi tròn của @fig:grd-contour-maps a, nhìn từ bên cạnh, với độ cao vẽ gấp ba lần và các đường đồng mức vẽ trên nó cách nhau \qty{20}{m}. Cũng các đường đó, nhìn thẳng từ trên xuống, tạo thành bản đồ đồng mức trên mặt sàn. Ở nơi mặt dốc, các đường trên mặt sàn gần nhau.
:::

Với nhiệt độ của một căn phòng, mặt này không liên quan gì đến một hình dạng trong căn phòng. Độ cao của nó là một nhiệt độ, không phải một chiều dài. Tuy vậy, hình ảnh này vẫn có ích: các chỗ nóng là các đỉnh, các chỗ lạnh là các thung lũng, và các phần dốc là các nơi nhiệt độ thay đổi nhanh.

## Đạo hàm riêng

Ngọn đồi dốc đến đâu tại một điểm P? Hãy đi về phía đông từ P, dọc theo trục $x$, và giữ $y$ cố định. Khi đó độ cao chỉ phụ thuộc vào $x$, và tốc độ thay đổi của nó là một đạo hàm thông thường. Đây là đạo hàm riêng của $h$ theo $x$ [@boas2006, Chapter 4]:
$$ \frac{\partial h}{\partial x} = \lim_{\Delta x \to 0} \frac{h(x + \Delta x, y) - h(x, y)}{\Delta x} . $$ {#eq:grd-partial}
Chữ $\partial$ tròn nói rằng các biến khác giữ cố định. Tương tự, $\partial h/\partial y$ là tốc độ thay đổi khi bạn đi về phía bắc, với $x$ cố định. Để tính một đạo hàm riêng, hãy coi các biến khác là hằng số và lấy đạo hàm như trong Chương 2. Math 3.0 cho lí thuyết đầy đủ trong math3:N2, Chương 4.

@fig:grd-partials cho thấy hai con số này có nghĩa gì. Hãy cắt mặt của ngọn đồi bằng một mặt phẳng thẳng đứng qua P dọc theo trục $x$. Mặt cắt là một đường cong, và $\partial h/\partial x$ là hệ số góc của nó tại P. Một mặt cắt dọc theo trục $y$ cho một đường cong thứ hai, với hệ số góc $\partial h/\partial y$. Một đạo hàm riêng có đơn vị bằng đơn vị của trường chia cho đơn vị của vị trí. Với độ cao, nó là mét trên mét, một con số không có đơn vị: độ dốc $-0{,}13$ nghĩa là mặt đất hạ \qty{0.13}{m} cho mỗi mét bạn đi. Với nhiệt độ, $\partial T/\partial x$ tính bằng K/m.

::: figure fig:grd-partials {fig=f3-05-partials width=1}
Hai đạo hàm riêng tại điểm P của ngọn đồi. (a) Mặt cắt thẳng đứng dọc theo trục $x$ qua P, và tiếp tuyến của nó tại P, với hệ số góc $\partial h/\partial x$. (b) Mặt cắt dọc theo trục $y$, với hệ số góc $\partial h/\partial y$. Cả hai hệ số góc đều âm tại P, vì đỉnh đồi nằm ở phía tây nam của P.
:::

::: example ex:grd-hill-slopes (Các độ dốc của một ngọn đồi tròn)
Một ngọn đồi tròn có độ cao $h = h_0 e^{-(x^2 + y^2)/w^2}$, với $h_0 = \qty{120}{m}$ và $w = \qty{400}{m}$, và đỉnh của nó ở gốc. Tìm độ cao và hai đạo hàm riêng tại điểm P có $x = \qty{200}{m}$ và $y = \qty{300}{m}$.

*Ước lượng.* P cách đỉnh $\sqrt{(\qty{200}{m})^2 + (\qty{300}{m})^2} = \qty{361}{m}$, nhỏ hơn $w$ một chút. Ở khoảng cách $w$, độ cao là $h_0/e = \qty{44}{m}$, nên độ cao tại P lớn hơn một chút, khoảng \qty{50}{m}. Đỉnh nằm ở phía tây nam, nên mặt đất hạ xuống khi bạn đi về phía đông hay về phía bắc.

*Độ cao.* Số mũ là $(x^2 + y^2)/w^2 = 130000/160000 = 0{,}8125$, nên
$$ h = h_0 e^{-(x^2 + y^2)/w^2} = \qty{53.25}{m} . $$
*Độ dốc.* Với $y$ cố định, quy tắc đạo hàm hàm hợp (@eq:ser-chain) cho đạo hàm của số mũ, $-2x/w^2$, nhân với hàm mũ:
$$ \frac{\partial h}{\partial x} = -\frac{2x}{w^2}\,h = -0.1331 , \qquad \frac{\partial h}{\partial y} = -\frac{2y}{w^2}\,h = -0.1997 . $$
*Kiểm tra.* Cả hai độ dốc đều âm, như ước lượng đã nói. Đi \qty{10}{m} về phía đông từ P, và bạn xuống khoảng \qty{1.33}{m}; đi \qty{10}{m} về phía bắc, và bạn xuống khoảng \qty{2.00}{m}. Tỉ số của hai độ dốc là $y/x = 1{,}5$, vì ngọn đồi tròn: độ dốc chỉ phụ thuộc vào khoảng cách tới đỉnh và hướng về đỉnh. Về đơn vị: m chia cho $\mathrm{m^2}$, nhân với m, là một con số thuần tuý.
:::

Độ dốc theo trục $y$ lớn hơn độ dốc theo trục $x$, nhưng không độ dốc nào là độ dốc lớn nhất tại P. Nếu bạn đi thẳng về phía đỉnh, bạn leo nhanh hơn so với theo trục nào trong hai trục. @sec:grd-gradient gộp hai đạo hàm riêng thành một vectơ, cho độ dốc lớn nhất và hướng của nó.

## Các độ dốc của một bản đồ

Một đạo hàm riêng cũng có thể đọc từ một bản đồ đồng mức bằng một cái thước. Gần P, hãy đo khoảng cách $\Delta x$ dọc theo trục $x$ từ một đường đồng mức tới đường kế tiếp. Độ cao thay đổi một khoảng cao đều $\Delta h$, nên $\partial h/\partial x \approx \Delta h/\Delta x$, với dấu của độ thay đổi. Trên bản đồ của @fig:grd-contour-maps a, đường \qty{60}{m} cắt đường thẳng $y = \qty{300}{m}$ tại $x = \qty{145}{m}$, và đường \qty{40}{m} tại $x = \qty{293}{m}$. Vậy $\partial h/\partial x \approx -20/148 = -0{,}135$ giữa chúng, gần với giá trị của @ex:grd-hill-slopes. Số đọc này là một giá trị trung bình trên bước, và @sec:grd-maps làm cho nó chính xác trong giới hạn và tính sai số của nó.

::: check chk:grd-scalar-fields
1. Nhiệt độ của một tấm kim loại là $T = 20 + 3x^2 y$, tính bằng °C với $x$ và $y$ tính bằng mét. Tìm $\partial T/\partial x$ và $\partial T/\partial y$ tại $(1, 2)$, kèm đơn vị của chúng.
2. Trên một bản đồ có khoảng cao đều \qty{10}{m}, hai đường đồng mức cách nhau \qty{25}{m} trên mặt đất. Tìm độ dốc giữa chúng.
3. Hai đường đẳng áp của một bản đồ thời tiết có thể cắt nhau không? Giải thích.
:::

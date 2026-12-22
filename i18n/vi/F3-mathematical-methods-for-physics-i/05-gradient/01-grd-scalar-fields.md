---
title: Trường vô hướng
source: content/F3-mathematical-methods-for-physics-i/05-gradient/01-grd-scalar-fields.md
source_hash: "f062f413"
translator: agent
reviewed_by: ""
---

Bản tin thời tiết cho thấy nhiệt độ của cả một nước trên một bản đồ. Mỗi thị trấn có một con số. Mỗi điểm giữa các thị trấn cũng vậy, kể cả nơi không đặt nhiệt kế nào. Cứ chọn một điểm $\mathbf{r}$ là ta có một con số, $T(\mathbf{r})$. **Trường vô hướng** là một đại lượng có một con số tại mỗi điểm của một miền không gian, như nhiệt độ $T(\mathbf{r})$ trong một căn phòng hay áp suất $p(\mathbf{r})$ của không khí. Vô hướng nghĩa là giá trị đó là một con số có đơn vị nhưng không có hướng. Trường nghĩa là điểm nào của miền cũng có giá trị, chứ không chỉ những điểm mà ta đo hay vẽ.

Độ cao của mặt đất là một trường vô hướng trên một bản đồ phẳng. Mỗi điểm $(x, y)$ của bản đồ, với $x$ hướng về phía đông và $y$ hướng về phía bắc, có độ cao $h(x, y)$ của mặt đất so với mực nước biển. Trường này có hai biến nên dễ vẽ. Nhiệt độ của một căn phòng phụ thuộc vào ba biến, $T(x, y, z)$, vì không khí gần trần ấm hơn không khí gần sàn. Một trường cũng có thể thay đổi theo thời gian, như nhiệt độ của căn phòng sau khi bạn bật lò sưởi. Trong chương này, các trường không đổi theo thời gian.

## Đường đồng mức

Nếu ghi một con số tại mọi điểm, bản đồ sẽ đen kịt mực. Thay vào đó, bản đồ có thể cho thấy trường có một giá trị nào đó ở những chỗ nào. **Bản đồ trường** của một trường vô hướng trên mặt phẳng vẽ các đường đồng mức của trường: mỗi đường nối các điểm có cùng một giá trị. Trên bản đồ cho người đi bộ đường núi, hai đường đồng mức liền nhau thường chênh nhau \qty{20}{m} độ cao, gọi là khoảng cao đều. Trên bản đồ thời tiết, các đường nối những điểm cùng áp suất là đường đẳng áp, và các đường nối những điểm cùng nhiệt độ là đường đẳng nhiệt. Bản đồ trường còn tô bóng miền giữa các đường, giá trị càng lớn càng đậm, để bạn thấy ngay chỗ nào trường cao và chỗ nào thấp. @fig:grd-contour-maps cho thấy hai bản đồ trường: một ngọn đồi tròn, và nhiệt độ của căn phòng ở @fig:grd-opening.

::: figure fig:grd-contour-maps {fig=f3-05-contour-maps width=1}
Hai bản đồ trường. (a) Một ngọn đồi tròn, $h = h_0 e^{-(x^2 + y^2)/w^2}$ với $h_0 = \qty{120}{m}$ và $w = \qty{400}{m}$, với các đường đồng mức cách nhau \qty{20}{m}. Điểm P là điểm của @ex:grd-hill-slopes. (b) Nhiệt độ của căn phòng của @fig:grd-opening, với một đường đẳng nhiệt cho mỗi \qty{1}{°C}. Trong cả hai bản đồ, màu xám đậm hơn nghĩa là giá trị lớn hơn.
:::

Hãy đọc bản đồ đồng mức theo ba bước. Một là tìm các chỗ cao và chỗ thấp. Đỉnh đồi nằm bên trong đường khép kín nhỏ nhất, còn trong căn phòng, lò sưởi là một đỉnh và cửa sổ là một thung lũng. Hai là đọc giá trị tại một điểm giữa hai đường: nó nằm giữa hai giá trị của hai đường đó. Ba là đọc độ dốc từ khoảng cách giữa các đường. Chỗ nào các đường sát nhau, trường thay đổi nhanh theo vị trí, và mặt đất dốc. Chỗ nào chúng thưa, trường thay đổi chậm. Trên ngọn đồi, các đường sát nhau nhất ở khoảng lưng chừng, nên đồi dốc nhất ở đó chứ không phải ở đỉnh.

Hai đường đồng mức của một trường không bao giờ cắt nhau, vì một điểm chỉ có một giá trị. Trên một mặt phẳng, đường đồng mức của một trường trơn là một đường cong khép kín, hoặc nó chạy tới mép bản đồ. Trong không gian, các điểm có cùng một giá trị tạo thành một mặt chứ không phải một đường. Chẳng hạn trong một căn phòng, các điểm có nhiệt độ \qty{20}{°C} nằm trên một mặt uốn quanh lò sưởi. Đó là một mặt mức của trường. Cắt nó bằng một mặt phẳng, ta được một đường đồng mức.

## Mặt của một trường

Ta cũng vẽ được trường vô hướng hai biến trong không gian. Phía trên mỗi điểm $(x, y)$ của bản đồ, hãy dựng một điểm ở độ cao $z = f(x, y)$. Các điểm ấy tạo thành một mặt. Với trường $h(x, y)$ của một ngọn đồi, mặt đó chính là ngọn đồi. @fig:grd-surface cho thấy ngọn đồi ở @fig:grd-contour-maps a, cùng bản đồ đồng mức của nó trên mặt sàn bên dưới. Cắt ngọn đồi bằng một mặt phẳng nằm ngang rồi nhìn vết cắt thẳng từ trên xuống, bạn thấy một đường đồng mức.

::: figure fig:grd-surface {fig=f3-05-surface width=1 interactive=contour-surface}
Mặt $z = h(x, y)$ của ngọn đồi tròn của @fig:grd-contour-maps a, nhìn từ bên cạnh, với độ cao vẽ gấp ba lần và các đường đồng mức vẽ trên nó cách nhau \qty{20}{m}. Cũng các đường đó, nhìn thẳng từ trên xuống, tạo thành bản đồ đồng mức trên mặt sàn. Ở nơi mặt dốc, các đường trên mặt sàn gần nhau.
:::

Với nhiệt độ của một căn phòng, mặt này không phải là hình dạng của vật nào trong phòng. Độ cao của nó là nhiệt độ, không phải chiều dài. Tuy vậy, hình ảnh này vẫn có ích. Chỗ nóng là đỉnh, chỗ lạnh là thung lũng, và chỗ nào mặt dốc thì nhiệt độ thay đổi nhanh.

## Đạo hàm riêng

Ngọn đồi dốc đến đâu tại một điểm P? Hãy đi về phía đông từ P, dọc theo trục $x$, và giữ $y$ cố định. Khi đó độ cao chỉ phụ thuộc vào $x$, và tốc độ thay đổi của nó là một đạo hàm thông thường. Đây là đạo hàm riêng của $h$ theo $x$ [@boas2006, Chapter 4]:
$$ \frac{\partial h}{\partial x} = \lim_{\Delta x \to 0} \frac{h(x + \Delta x, y) - h(x, y)}{\Delta x} . $$ {#eq:grd-partial}
Kí hiệu $\partial$ cho biết các biến khác được giữ cố định. Tương tự, $\partial h/\partial y$ là tốc độ thay đổi khi bạn đi về phía bắc, với $x$ cố định. Để tính một đạo hàm riêng, hãy coi các biến khác là hằng số và lấy đạo hàm như trong Chương 2. Lí thuyết đầy đủ có trong Math 3.0, ở math3:N2, Chương 4.

Bạn có thể thấy hai con số này ở @fig:grd-partials. Hãy cắt ngọn đồi bằng một mặt phẳng thẳng đứng qua P dọc theo trục $x$. Vết cắt trên sườn đồi là một đường cong, và $\partial h/\partial x$ là hệ số góc của nó tại P. Cắt dọc theo trục $y$, ta được đường cong thứ hai, có hệ số góc $\partial h/\partial y$. Một đạo hàm riêng có đơn vị bằng đơn vị của trường chia cho đơn vị của vị trí. Với độ cao, nó là mét trên mét, một con số không có đơn vị: độ dốc $-0{,}13$ nghĩa là cứ đi một mét, bạn xuống thấp \qty{0.13}{m}. Với nhiệt độ, $\partial T/\partial x$ tính bằng K/m.

::: figure fig:grd-partials {fig=f3-05-partials width=1}
Hai đạo hàm riêng tại điểm P của ngọn đồi. (a) Mặt cắt thẳng đứng dọc theo trục $x$ qua P, và tiếp tuyến của nó tại P, với hệ số góc $\partial h/\partial x$. (b) Mặt cắt dọc theo trục $y$, với hệ số góc $\partial h/\partial y$. Cả hai hệ số góc đều âm tại P, vì đỉnh đồi nằm ở phía tây nam của P.
:::

::: example ex:grd-hill-slopes (Các độ dốc của một ngọn đồi tròn)
Một ngọn đồi tròn có độ cao $h = h_0 e^{-(x^2 + y^2)/w^2}$, với $h_0 = \qty{120}{m}$ và $w = \qty{400}{m}$, và đỉnh ở gốc tọa độ. Tìm độ cao và hai đạo hàm riêng tại điểm P có $x = \qty{200}{m}$ và $y = \qty{300}{m}$.

*Ước lượng.* P cách đỉnh $\sqrt{(\qty{200}{m})^2 + (\qty{300}{m})^2} = \qty{361}{m}$, nhỏ hơn $w$ một chút. Ở khoảng cách $w$, độ cao là $h_0/e = \qty{44}{m}$, nên độ cao tại P lớn hơn một chút, khoảng \qty{50}{m}. Đỉnh nằm ở phía tây nam, nên mặt đất hạ xuống khi bạn đi về phía đông hay về phía bắc.

*Độ cao.* Số mũ là $(x^2 + y^2)/w^2 = 130000/160000 = 0{,}8125$, nên
$$ h = h_0 e^{-(x^2 + y^2)/w^2} = \qty{53.25}{m} . $$
*Độ dốc.* Với $y$ cố định, quy tắc đạo hàm hàm hợp (@eq:ser-chain) cho kết quả là đạo hàm của số mũ, $-2x/w^2$, nhân với hàm mũ:
$$ \frac{\partial h}{\partial x} = -\frac{2x}{w^2}\,h = -0.1331 , \qquad \frac{\partial h}{\partial y} = -\frac{2y}{w^2}\,h = -0.1997 . $$
*Kiểm tra.* Cả hai độ dốc đều âm, như ước lượng đã nói. Từ P đi \qty{10}{m} về phía đông, bạn xuống khoảng \qty{1.33}{m}; đi \qty{10}{m} về phía bắc, bạn xuống khoảng \qty{2.00}{m}. Tỉ số của hai độ dốc là $y/x = 1{,}5$, vì ngọn đồi tròn: độ dốc chỉ phụ thuộc vào khoảng cách tới đỉnh và hướng về đỉnh. Về đơn vị: m chia cho $\mathrm{m^2}$, nhân với m, là một con số thuần túy.
:::

Theo trục $y$ dốc hơn theo trục $x$, nhưng cả hai đều chưa phải là độ dốc lớn nhất tại P. Nếu đi thẳng về phía đỉnh, bạn lên cao nhanh hơn so với đi theo trục nào trong hai trục. @sec:grd-gradient gộp hai đạo hàm riêng thành một vectơ, cho biết độ dốc lớn nhất và hướng của nó.

## Đọc độ dốc trên bản đồ

Với một tấm bản đồ giấy, bạn không có công thức của độ cao, nhưng vẫn tìm được đạo hàm riêng bằng một cái thước. Gần P, hãy đo khoảng cách $\Delta x$ dọc theo trục $x$ từ một đường đồng mức tới đường kế tiếp. Độ cao thay đổi một khoảng cao đều $\Delta h$, nên $\partial h/\partial x \approx \Delta h/\Delta x$, lấy theo dấu của độ thay đổi. Trên bản đồ của @fig:grd-contour-maps a, đường \qty{60}{m} cắt đường thẳng $y = \qty{300}{m}$ tại $x = \qty{145}{m}$, và đường \qty{40}{m} tại $x = \qty{293}{m}$. Vậy $\partial h/\partial x \approx -20/148 = -0{,}135$ giữa chúng, gần với giá trị của @ex:grd-hill-slopes. Số đọc này là giá trị trung bình trên cả đoạn đo, và @sec:grd-maps tính sai số của nó.

::: check chk:grd-scalar-fields
1. Nhiệt độ của một tấm kim loại là $T = 20 + 3x^2 y$, tính bằng °C với $x$ và $y$ tính bằng mét. Tìm $\partial T/\partial x$ và $\partial T/\partial y$ tại $(1, 2)$, kèm đơn vị của chúng.
2. Trên một bản đồ có khoảng cao đều \qty{10}{m}, hai đường đồng mức cách nhau \qty{25}{m} trên mặt đất. Tìm độ dốc giữa chúng.
3. Hai đường đẳng áp của một bản đồ thời tiết có thể cắt nhau không? Giải thích.
:::

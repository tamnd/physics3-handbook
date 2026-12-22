---
title: Tích phân kép
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/01-mul-double.md
source_hash: "c484d2c7"
translator: agent
reviewed_by: ""
---

Gió thổi dồn tuyết trên một mái bằng về phía bức tường. Tuyết dày ở sát tường và mỏng ở mép ngoài. Muốn biết mái có chịu nổi không, bạn cần khối lượng của toàn bộ lớp tuyết, và không một độ dày riêng lẻ nào cho biết điều đó. Chương 3 đã giải bài toán này cho một thanh: cắt thanh thành các đoạn ngắn rồi cộng lại bằng một tích phân (@sec:itg-elements). Mái nhà, hay một tấm phẳng bất kì, có thêm một chiều nữa. Mục này cắt tấm thành các hình chữ nhật nhỏ và cộng chúng theo hai bước, trước hết dọc theo từng dải, rồi qua tất cả các dải. Nhờ đó ta tìm được khối lượng và khối tâm của các tấm có ba hình dạng.

## Khối lượng của một tấm

Lấy một tấm phẳng mỏng trong mặt phẳng $xy$, có khối lượng trên một đơn vị diện tích là $\sigma$, tính bằng $\mathrm{kg/m^2}$. Nếu $\sigma$ như nhau ở mọi nơi, khối lượng bằng $\sigma$ nhân với diện tích. Nhưng tấm có thể dày hơn ở một bên, hoặc làm bằng hai vật liệu, và khi đó $\sigma$ thay đổi từ chỗ này sang chỗ khác. Trong trường hợp ấy, hãy cắt tấm thành các hình chữ nhật nhỏ có các cạnh $\mathrm{d}x$ và $\mathrm{d}y$ (@fig:mul-plate-element). Trên một hình chữ nhật, $\sigma$ hầu như không đổi, nên khối lượng của hình chữ nhật là
$$ \mathrm{d}m = \sigma(x, y)\,\mathrm{d}A , \qquad \mathrm{d}A = \mathrm{d}x\,\mathrm{d}y . $$ {#eq:mul-area-element}
Diện tích nhỏ $\mathrm{d}A$ là **phần tử diện tích**: diện tích của một mẩu nhỏ của một mặt, viết theo các tọa độ mô tả mặt đó. Với $x$ và $y$, đó là hình chữ nhật $\mathrm{d}x\,\mathrm{d}y$. Trong các hệ tọa độ khác, nó có hình dạng khác, và phần lớn công việc của chương này là tìm diện tích ấy.

::: figure fig:mul-plate-element {fig=f3-04-plate-element width=0.85}
Một tấm trong mặt phẳng $xy$ trên một miền $D$, tô đậm hơn ở chỗ khối lượng trên một đơn vị diện tích $\sigma$ lớn hơn. Một hình chữ nhật nhỏ có các cạnh $\mathrm{d}x$ và $\mathrm{d}y$ tại điểm $(x, y)$ là phần tử diện tích $\mathrm{d}A$ (màu nhấn), với khối lượng $\sigma\,\mathrm{d}A$.
:::

Khối lượng của tấm là tổng khối lượng của tất cả các hình chữ nhật. Khi các hình chữ nhật nhỏ dần và nhiều dần lên, tổng tiến tới một giới hạn, đó là tích phân kép trên miền $D$ của tấm:
$$ M = \iint_D \sigma\,\mathrm{d}A . $$ {#eq:mul-plate-mass}
Hai dấu tích phân cho biết tổng chạy theo hai hướng. Thêm một trọng số vào tổng đó, ta được khối tâm. Mỗi hình chữ nhật kéo khối tâm về phía mình, càng nặng thì kéo càng mạnh, nên
$$ x_\mathrm{cm} = \frac{1}{M}\iint_D x\,\sigma\,\mathrm{d}A , \qquad y_\mathrm{cm} = \frac{1}{M}\iint_D y\,\sigma\,\mathrm{d}A . $$ {#eq:mul-centre-of-mass}
Mômen quán tính cho biết tấm khó quay đến mức nào. Lấy một trục đi qua gốc tọa độ và vuông góc với tấm. Khi đó mỗi hình chữ nhật được nhân với bình phương khoảng cách đến trục, $x^2 + y^2$:
$$ I = \iint_D \left(x^2 + y^2\right)\sigma\,\mathrm{d}A . $$ {#eq:mul-plate-inertia}
Phần vật lí của mục này chỉ có ba tích phân đó. Việc còn lại là tính chúng.

## Hai tích phân nối tiếp

Bạn có thể cộng lớp tuyết trên mái theo từng dải: trước hết dọc theo mỗi dải từ tường ra mép, rồi qua tất cả các dải. Tích phân kép cũng được tính như vậy, bằng hai tích phân một biến, tích phân này nằm trong tích phân kia. Lấy một tấm hình chữ nhật, $0 \le x \le a$ và $0 \le y \le b$. Cố định $x$ và cộng các hình chữ nhật của dải mỏng tại $x$ đó, từ $y = 0$ đến $y = b$. Đây là một tích phân theo $y$, và nó cho khối lượng của dải chia cho bề rộng $\mathrm{d}x$. Rồi cộng các dải, từ $x = 0$ đến $x = a$:
$$ M = \int_0^a \left( \int_0^b \sigma(x, y)\,\mathrm{d}y \right) \mathrm{d}x . $$ {#eq:mul-iterated}
Trong tích phân trong, $x$ là hằng số. Kết quả chỉ phụ thuộc vào $x$, và tích phân ngoài là một tích phân thông thường như ở Chương 3. Bạn cũng có thể cắt tấm thành các dải dọc theo $x$ trước, tại $y$ cố định, rồi cộng các dải đó theo $y$. Cả hai thứ tự đều cộng những hình chữ nhật ấy, nên với một tấm có khối lượng hữu hạn, hai kết quả bằng nhau. Đây là định lí Fubini, được chứng minh trong math3:N2, Chương 10. Các dấu ngoặc trong @eq:mul-iterated thường được bỏ đi: dấu tích phân trong đi với $\mathrm{d}y$ ở trong.

::: example ex:mul-square-plate (Một tấm nặng hơn ở một bên)
Một tấm vuông có cạnh $a = \qty{0.30}{m}$. Tấm dày dần về phía một cạnh, nên khối lượng trên một đơn vị diện tích tăng đều từ $\sigma_0 = \qty{4.0}{kg/m^2}$ ở cạnh $x = 0$ đến gấp đôi giá trị đó ở $x = a$: $\sigma = \sigma_0(1 + x/a)$. Tìm khối lượng và khối tâm của tấm.

*Ước lượng.* Giá trị trung bình của $\sigma$ là $1{,}5\,\sigma_0$, nên khối lượng gần $1{,}5\,\sigma_0 a^2$, khoảng \qty{0.5}{kg}. Khối tâm hơi lệch khỏi điểm giữa, về phía cạnh nặng.

*Khối lượng.* $\sigma$ không phụ thuộc vào $y$, nên tích phân trong trên một dải là $\sigma_0(1 + x/a)\,a$. Khi đó
$$ M = \int_0^a \int_0^a \sigma_0\left(1 + \frac{x}{a}\right) \mathrm{d}y\,\mathrm{d}x = \sigma_0 a \int_0^a \left(1 + \frac{x}{a}\right) \mathrm{d}x = \sigma_0 a \left(a + \frac{a}{2}\right) , $$
nên $M = \tfrac32 \sigma_0 a^2 = \qty{0.540}{kg}$.

*Khối tâm.* Tích phân của $x\,\sigma$ là $\sigma_0 a \int_0^a (x + x^2/a)\,\mathrm{d}x = \sigma_0 a (a^2/2 + a^2/3) = \tfrac56\sigma_0 a^3$. Chia cho $M$: $x_\mathrm{cm} = 5a/9 = \qty{0.167}{m}$. Không có gì thay đổi dọc theo $y$, nên $y_\mathrm{cm} = a/2 = \qty{0.150}{m}$.

*Kiểm tra.* Một tấm đồng chất có khối tâm ở $a/2$, \qty{0.150}{m}. Cạnh nặng kéo khối tâm \qty{0.017}{m} về phía mình. Độ lệch này nhỏ, vì nửa nặng chỉ nặng gấp $\tfrac{7}{5}$ lần nửa nhẹ. Đơn vị của $\sigma_0 a^2$ là $(\mathrm{kg/m^2})(\mathrm{m^2}) = \mathrm{kg}$.
:::

## Các cận phụ thuộc vào $x$

Phần lớn các tấm không phải là hình chữ nhật. Lấy một tam giác vuông có hai cạnh góc vuông nằm trên các trục: một cạnh dài $b$ dọc theo $x$, cạnh kia dài $h$ dọc theo $y$. Cạnh huyền là đường thẳng $y = h(1 - x/b)$. Một dải tại $x$ cố định bây giờ chạy từ $y = 0$ lên đến đường thẳng đó, nên cận trên của tích phân trong phụ thuộc vào $x$:
$$ \iint_D f\,\mathrm{d}A = \int_0^b \int_0^{h(1 - x/b)} f(x, y)\,\mathrm{d}y\,\mathrm{d}x . $$
Bạn có thể đọc các cận ngay trên hình vẽ. Vẽ miền, rồi vẽ một dải theo biến trong. Chỗ dải đi vào và chỗ dải đi ra khỏi miền là các cận trong, và chúng là hàm của biến ngoài. Rồi đọc giá trị nhỏ nhất và lớn nhất của biến ngoài trên cả miền. Đó là các cận ngoài, và chúng là những con số.

Theo thứ tự kia, các dải nằm dọc theo $x$ tại $y$ cố định. Mỗi dải chạy từ $x = 0$ đến cạnh huyền, $x = b(1 - y/h)$, và $y$ đi từ 0 đến $h$:
$$ \iint_D f\,\mathrm{d}A = \int_0^h \int_0^{b(1 - y/h)} f(x, y)\,\mathrm{d}x\,\mathrm{d}y . $$
Cả hai thứ tự phủ cùng một tam giác bằng những hình chữ nhật nhỏ như nhau (@fig:mul-order). Chỉ cách ghi là khác. Một lỗi hay gặp là đổi chỗ các vi phân mà vẫn giữ các cận của thứ tự cũ. Khi đó các cận trong chứa chính biến của tích phân trong, và kết quả sai: chúng chỉ được chứa biến ngoài.

::: figure fig:mul-order {fig=f3-04-order width=1 interactive=integration-order}
Một tam giác vuông có hai cạnh góc vuông $b$ dọc theo $x$ và $h$ dọc theo $y$, được phủ theo hai cách. (a) Các dải tại $x$ cố định (màu nhấn) chạy từ $y = 0$ đến cạnh huyền $y = h(1 - x/b)$, và $x$ đi từ 0 đến $b$. (b) Các dải tại $y$ cố định (màu nhấn) chạy từ $x = 0$ đến $x = b(1 - y/h)$, và $y$ đi từ 0 đến $h$. Trên trang web, người đọc kéo dải qua miền, và hai cận thay đổi theo, cho cả hai thứ tự và cho hai hình dạng khác.
:::

::: example ex:mul-triangle (Khối tâm của một tam giác)
Một tấm đồng chất có dạng tam giác vuông với hai cạnh góc vuông $b = \qty{0.20}{m}$ dọc theo $x$ và $h = \qty{0.10}{m}$ dọc theo $y$ (@fig:mul-triangle). Tìm khối tâm của nó.

*Ước lượng.* Tấm rộng ở gần góc vuông và hẹp ở gần hai góc xa. Vì vậy khối tâm ở gần góc vuông hơn so với điểm giữa của mỗi cạnh. Tọa độ của nó nhỏ hơn \qty{0.10}{m} theo $x$, và nhỏ hơn \qty{0.05}{m} theo $y$.

*Diện tích.* Với các dải tại $x$ cố định, mỗi dải có chiều dài $h(1 - x/b)$, và
$$ A = \int_0^b h\left(1 - \frac{x}{b}\right) \mathrm{d}x = \frac{bh}{2} , $$
nên $A = bh/2 = \qty{0.0100}{m^2}$. Tấm đồng chất, nên $\sigma$ triệt tiêu khỏi @eq:mul-centre-of-mass: khối tâm là trung bình của $x$ và của $y$ trên diện tích.

*Theo $x$.* Giữ các dải tại $x$ cố định: mọi điểm của dải có cùng một $x$. Tích phân của $x$ trên diện tích là $\int_0^b x\,h(1 - x/b)\,\mathrm{d}x = h(b^2/2 - b^2/3) = hb^2/6$. Chia cho $A$: $x_\mathrm{cm} = b/3 = \qty{0.0667}{m}$.

*Theo $y$.* Lần này thứ tự kia dễ hơn. Một dải tại $y$ cố định có chiều dài $b(1 - y/h)$, nên tích phân của $y$ là $\int_0^h y\,b(1 - y/h)\,\mathrm{d}y = bh^2/6$, và $y_\mathrm{cm} = h/3 = \qty{0.0333}{m}$.

*Kiểm tra.* Cả hai tọa độ đều bằng một phần ba cạnh góc vuông, và cả hai đều nhỏ hơn các giới hạn trong phần ước lượng. Điểm $(b/3, h/3)$ là trung bình của ba đỉnh $(0, 0)$, $(b, 0)$ và $(0, h)$. Hình học phổ thông gọi điểm này là trọng tâm: ba đường trung tuyến gặp nhau ở đó. Với mỗi tọa độ, ta đã chọn thứ tự làm cho tích phân trong đơn giản.
:::

::: figure fig:mul-triangle {fig=f3-04-triangle width=0.8}
Tam giác vuông của @ex:mul-triangle, với $b = \qty{0.20}{m}$ và $h = \qty{0.10}{m}$. Khối tâm $(b/3, h/3) = (0{,}0667;\ 0{,}0333)$ m (chấm màu nhấn) là nơi ba đường trung tuyến cắt nhau (nét đứt).
:::

Các cận không nhất thiết là đường thẳng. Một tấm nằm dưới parabol $y = h(1 - x^2/b^2)$, từ $x = -b$ đến $x = b$, có các dải tại $x$ cố định kết thúc trên parabol. Diện tích của nó là
$$ A = \int_{-b}^{b} h\left(1 - \frac{x^2}{b^2}\right) \mathrm{d}x = \frac{4bh}{3} , $$
bằng hai phần ba hình chữ nhật $2b \times h$ bao quanh nó. Theo thứ tự kia, một dải tại $y$ cố định chạy giữa hai nhánh của parabol, từ $x = -b\sqrt{1 - y/h}$ đến $x = +b\sqrt{1 - y/h}$ (@fig:mul-parabola-limits). Cả hai thứ tự đều dùng được, nhưng thứ tự thứ nhất có các cận đơn giản hơn. Khi được chọn, hãy chọn thứ tự mà mọi dải đều đi vào miền qua cùng một đường và đi ra qua cùng một đường khác.

::: figure fig:mul-parabola-limits {fig=f3-04-parabola-limits width=1}
Một tấm nằm dưới parabol $y = h(1 - x^2/b^2)$. (a) Một dải tại $x$ cố định từ $y = 0$ đến parabol. (b) Một dải tại $y$ cố định giữa hai nhánh, $x = \pm b\sqrt{1 - y/h}$ (màu nhấn). Diện tích là $4bh/3$, hai phần ba hình chữ nhật $2b \times h$ (nét chấm).
:::

## Đếm ô vuông

Giả sử bạn có hình vẽ trên giấy mà không có công thức nào. Bạn vẫn tìm được diện tích bằng cách đếm ô vuông. Vẽ một nửa hình tròn bán kính $R = \qty{10}{cm}$ trên giấy kẻ ô và đếm các ô có tâm nằm bên trong (@fig:mul-grid-count). Với các ô \qty{2}{cm}, có 40 ô bên trong, diện tích \qty{160}{cm^2}, lớn hơn 1,9 phần trăm so với giá trị chính xác $\pi R^2/2 = \qty{157.08}{cm^2}$. Với các ô \qty{1}{cm}, 158 ô cho \qty{158}{cm^2}, thừa 0,6 phần trăm, và với các ô \qty{0.25}{cm}, 2512 ô cho \qty{157.0}{cm^2}. Phép đếm cũng cho khối tâm: cộng các độ cao $y$ của tâm các ô đã đếm rồi chia cho số ô. Ba lưới cho \qty{4.30}{cm}, \qty{4.26}{cm} và \qty{4.242}{cm}, còn giá trị chính xác là \qty{4.244}{cm}, như @sec:mul-polar sẽ cho thấy. Tích phân kép chính là phép đếm này, với các ô nhỏ tùy ý. Trong bài thực hành của chương, bạn đếm ô trên một hình bìa cứng rồi kiểm tra kết quả bằng dây dọi.

::: figure fig:mul-grid-count {fig=f3-04-grid-count width=1}
Một nửa hình tròn bán kính \qty{10}{cm} trên giấy kẻ ô. (a) Các ô \qty{2}{cm}: 40 ô có tâm nằm bên trong (màu xám) cho \qty{160}{cm^2}. (b) Các ô \qty{1}{cm}: 158 ô cho \qty{158}{cm^2}. Diện tích chính xác là \qty{157.08}{cm^2}, và khối tâm từ phép đếm (dấu chéo màu nhấn) tiến gần khối tâm chính xác ở $4R/(3\pi) = \qty{4.244}{cm}$ (chấm màu nhấn).
:::

Nửa hình tròn cũng cho thấy tọa độ Descartes gặp khó ở đâu. Các dải tại $x$ cố định chạy từ $y = 0$ đến đường tròn, $y = \sqrt{R^2 - x^2}$. Khi đó mômen của diện tích đối với trục $x$ tính ngắn gọn:
$$ \int_{-R}^{R} \int_0^{\sqrt{R^2 - x^2}} y\,\mathrm{d}y\,\mathrm{d}x = \int_{-R}^{R} \frac{R^2 - x^2}{2}\,\mathrm{d}x = \frac{2R^3}{3} . $$
Nhưng bản thân diện tích, $\int_{-R}^{R} \sqrt{R^2 - x^2}\,\mathrm{d}x$, cần một phép đổi biến với hàm sin, và mômen quán tính cần một phép đổi biến khác. Các hình chữ nhật không khớp với mép tròn. @sec:mul-polar thay chúng bằng những phần tử khớp với mép ấy.

## Khi nào thứ tự có ảnh hưởng

Định lí Fubini có một điều kiện: tích phân của giá trị tuyệt đối $\lvert f \rvert$ trên miền phải hữu hạn. Khối lượng riêng, khối lượng và diện tích không bao giờ âm, và mỗi vật có khối lượng hữu hạn. Vì vậy với khối lượng của một vật, điều kiện này luôn đúng, và bạn được chọn thứ tự dễ hơn. Khi điều kiện không đúng, hai thứ tự có thể cho các kết quả khác nhau. Ví dụ kinh điển là
$$ f(x, y) = \frac{x^2 - y^2}{\left(x^2 + y^2\right)^2} $$
trên hình vuông $0 \le x \le 1$, $0 \le y \le 1$. Trước hết lấy tích phân theo $y$ tại $x$ cố định. Hàm $f$ là đạo hàm của $y/(x^2 + y^2)$ theo $y$, nên tích phân này bằng $1/(1 + x^2)$, và tích phân theo $x$ sau đó bằng $\pi/4$. Theo thứ tự kia, vai trò của $x$ và $y$ đổi chỗ, $f$ đổi dấu, và kết quả là $-\pi/4$. Nguyên nhân nằm ở góc. Hàm này dương ở gần trục $x$, âm ở gần trục $y$, và tăng như $1/r^2$ ở khoảng cách $r$ đến gốc tọa độ. Phần dương và phần âm đều vô hạn, và thứ tự quyết định hai phần vô hạn ấy triệt tiêu nhau như thế nào. Khối lượng riêng của một vật không gây ra rắc rối này. Nhưng một trường tăng không giới hạn tại một điểm, như trường của điện tích điểm, thì cần được xử lí cẩn thận.

::: check chk:mul-double
1. Một tấm hình chữ nhật, $0 \le x \le \qty{0.40}{m}$ và $0 \le y \le \qty{0.20}{m}$, có $\sigma = \sigma_0 (y/b)$ với $b = \qty{0.20}{m}$ và $\sigma_0 = \qty{6.0}{kg/m^2}$. Tìm khối lượng và $y_\mathrm{cm}$ của nó.
2. Viết diện tích của tam giác có các đỉnh $(0, 0)$, $(2, 0)$ và $(2, 1)$, tính bằng mét, dưới dạng một tích phân kép theo cả hai thứ tự, kèm các cận. Tính một trong hai.
3. Tìm $y_\mathrm{cm}$ của tấm đồng chất nằm dưới parabol $y = h(1 - x^2/b^2)$. Nó ở trên hay dưới $h/2$, và tại sao?
:::

---
title: Tích phân bội ba
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/03-mul-triple.md
source_hash: "a0a8041a"
translator: agent
reviewed_by: ""
---

Đổ nước muối đặc vào nửa cốc, rồi rót thật chậm nước ngọt lên trên. Một quả trứng chìm qua lớp nước ngọt rồi dừng lại ở lưng chừng, vì nước muối bên dưới có khối lượng riêng lớn hơn. Không có một khối lượng riêng chung cho cả cốc, nên khối lượng không phải là khối lượng riêng nhân với thể tích. Bạn phải chia nước thành các mẩu nhỏ rồi cộng khối lượng của chúng. Tấm phẳng có hai chiều, còn một khối có ba: phần tử có thêm một cạnh, và tổng có thêm một dấu tích phân. Mục này lập tích phân bội ba cho khối lượng và đọc các cận từ hình vẽ. Sau đó nó tìm khối tâm của một hình nón từ các lát cắt.

## Khối lượng của một khối hộp

Khối lượng riêng $\rho$ của một vật, tính bằng $\mathrm{kg/m^3}$, có thể thay đổi từ điểm này sang điểm khác. Không khí ở sàn nhà đặc hơn ở trần, và đá của Trái Đất càng xuống sâu càng đặc. Cắt khối thành các hộp nhỏ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$ (@fig:mul-block-box). Thể tích của một hộp là **phần tử thể tích**
$$ \mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z , $$ {#eq:mul-volume-element}
thể tích của một mẩu nhỏ của một khối, viết theo các tọa độ mô tả khối đó. Khối lượng của hộp là $\mathrm{d}m = \rho\,\mathrm{d}V$. Khối lượng của khối là tổng trên mọi hộp, tức là tích phân bội ba trên miền $W$ mà khối chiếm:
$$ M = \iiint_W \rho\,\mathrm{d}V . $$ {#eq:mul-solid-mass}
Khối tâm và mômen quán tính được tìm như với một tấm. Độ cao của khối tâm là $z_\mathrm{cm} = (1/M)\iiint_W z\,\rho\,\mathrm{d}V$, và tương tự với $x$ và $y$. Với mômen quán tính đối với trục $z$, mỗi hộp được nhân với bình phương khoảng cách đến trục. Bình phương ấy là $x^2 + y^2$, dù hộp ở độ cao nào:
$$ I = \iiint_W \left(x^2 + y^2\right) \rho\,\mathrm{d}V . $$ {#eq:mul-solid-inertia}

::: figure fig:mul-block-box {fig=f3-04-block-box width=0.85}
Một khối hộp cắt thành các hộp nhỏ. Một hộp tại $(x, y, z)$ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$ là phần tử thể tích $\mathrm{d}V$ (màu nhấn). Khoảng cách đến trục $z$ là $\sqrt{x^2 + y^2}$ (nét đứt), dù hộp ở độ cao nào.
:::

## Ba tích phân nối tiếp

Hãy đếm số viên đường vuông trong một hộp đầy: mỗi cột bao nhiêu viên, mỗi lớp bao nhiêu cột, cả hộp bao nhiêu lớp. Tích phân bội ba cũng làm như vậy, bằng ba tích phân một biến lồng vào nhau. Với khối hộp $0 \le x \le a$, $0 \le y \le b$, $0 \le z \le H$:
$$ M = \int_0^a \int_0^b \int_0^H \rho(x, y, z)\,\mathrm{d}z\,\mathrm{d}y\,\mathrm{d}x . $$
Tích phân trong cùng cộng các hộp của một cột mảnh tại $x$ và $y$ cố định. Tích phân giữa cộng các cột của một lớp tại $x$ cố định. Tích phân ngoài cùng cộng các lớp. Với một vật có khối lượng hữu hạn, cả sáu thứ tự đều cho cùng một kết quả, như trong hai chiều. Hãy chọn thứ tự làm cho phép tính ngắn nhất.

::: example ex:mul-brine-tank (Nước muối trong một bể)
Một bể có đáy $a = \qty{2.0}{m}$ nhân $b = \qty{1.0}{m}$ chứa nước muối đến độ sâu $H = \qty{1.5}{m}$. Muối đã lắng xuống. Khối lượng riêng tăng đều theo độ sâu $z$ dưới mặt nước, từ $\rho_0 = \qty{1000}{kg/m^3}$ ở trên đến $\rho_1 = \qty{1100}{kg/m^3}$ ở đáy: $\rho = \rho_0 + (\rho_1 - \rho_0)\,z/H$. Tìm khối lượng của nước và độ sâu của khối tâm (@fig:mul-brine-tank).

*Ước lượng.* Khối lượng riêng trung bình gần \qty{1050}{kg/m^3} và thể tích là \qty{3}{m^3}, nên khối lượng gần \qty{3000}{kg}. Lớp nước nặng hơn ở đáy làm khối tâm nằm sâu hơn mức giữa, \qty{0.75}{m}, một chút.

*Khối lượng.* Khối lượng riêng chỉ phụ thuộc vào $z$, nên hai tích phân ngoài cho diện tích $ab$ của đáy, và
$$ M = ab \int_0^H \left(\rho_0 + (\rho_1 - \rho_0)\frac{z}{H}\right) \mathrm{d}z = ab H \frac{\rho_0 + \rho_1}{2} , $$
nên $M = ab H (\rho_0 + \rho_1)/2 = \qty{3150}{kg}$.

*Khối tâm.* Tích phân của $z\rho$ trên thể tích là $ab \int_0^H \left(\rho_0 z + (\rho_1 - \rho_0) z^2/H\right) \mathrm{d}z = ab H^2 \left(\rho_0/2 + (\rho_1 - \rho_0)/3\right)$. Chia cho $M$:
$$ z_\mathrm{cm} = H\,\frac{\rho_0/2 + (\rho_1 - \rho_0)/3}{(\rho_0 + \rho_1)/2} = \qty{0.762}{m} . $$

*Kiểm tra.* Với khối lượng riêng đồng đều, công thức cho $H/2$. Muối lắng đưa khối tâm xuống \qty{0.012}{m}, dưới 1 phần trăm độ sâu, vì khối lượng riêng chỉ thay đổi 10 phần trăm. Hai tích phân ngoài chỉ cho diện tích đáy. Khi hàm dưới dấu tích phân chỉ phụ thuộc vào một tọa độ, tích phân bội ba là một tổng trên các lớp, với một biến.
:::

::: figure fig:mul-brine-tank {fig=f3-04-brine-tank width=1}
(a) Bể của @ex:mul-brine-tank, với một lớp mỏng ở độ sâu $z$ và bề dày $\mathrm{d}z$ (màu nhấn), tô đậm hơn ở chỗ nước đặc hơn. (b) Khối lượng riêng theo độ sâu, một đường thẳng từ \qty{1000}{kg/m^3} đến \qty{1100}{kg/m^3}. Khối tâm ở \qty{0.762}{m} (chấm màu nhấn), sâu hơn mức giữa \qty{0.75}{m} (nét đứt).
:::

## Các cận trong ba chiều

Khi miền không phải là hình hộp, hãy đọc các cận từ hình vẽ, mỗi lần cho một tích phân. Lấy cái góc của một hình lập phương bị một mặt phẳng nghiêng cắt rời ra: tứ diện $x \ge 0$, $y \ge 0$, $z \ge 0$, $x + y + z \le a$ (@fig:mul-tetrahedron). Chọn thứ tự $z$, rồi $y$, rồi $x$. Một cột tại $x$ và $y$ cố định bắt đầu trên sàn, $z = 0$, và kết thúc trên mặt nghiêng, $z = a - x - y$. Lớp tại $x$ cố định đứng trên một dải của sàn. Dải này chạy từ $y = 0$ đến đường thẳng nơi mặt nghiêng gặp sàn, $y = a - x$. Các lớp đi từ $x = 0$ đến $x = a$. Vậy
$$ V = \int_0^a \int_0^{a - x} \int_0^{a - x - y} \mathrm{d}z\,\mathrm{d}y\,\mathrm{d}x = \int_0^a \int_0^{a - x} (a - x - y)\,\mathrm{d}y\,\mathrm{d}x = \int_0^a \frac{(a - x)^2}{2}\,\mathrm{d}x = \frac{a^3}{6} . $$ {#eq:mul-tetrahedron}
Đây vẫn là quy tắc của @sec:mul-double, chỉ thêm một tầng. Các cận trong cùng có thể chứa hai biến ngoài, các cận giữa chỉ chứa biến ngoài cùng, và các cận ngoài cùng là những con số. Tứ diện có thể tích bằng một phần sáu hình lập phương cạnh $a$ bao quanh nó.

::: figure fig:mul-tetrahedron {fig=f3-04-tetrahedron width=0.85}
Tứ diện $x + y + z \le a$ trong góc thứ nhất của không gian. Một cột tại $x$ và $y$ cố định (màu nhấn) chạy từ sàn đến mặt nghiêng, $z = a - x - y$. Chân cột nằm trong tam giác trên sàn, dưới đường thẳng $y = a - x$ (nét đứt). Khối tâm ở $(a/4, a/4, a/4)$ (chấm).
:::

Để tìm khối tâm của tứ diện này, chỉ cần một tích phân. Lát cắt ở độ cao $z$ là một tam giác vuông có cả hai cạnh góc vuông bằng $a - z$, nên diện tích của nó là $(a - z)^2/2$, và
$$ \iiint_W z\,\mathrm{d}V = \int_0^a z\,\frac{(a - z)^2}{2}\,\mathrm{d}z = \frac{a^4}{24} . $$
Chia cho thể tích $a^3/6$: $z_\mathrm{cm} = a/4$. Nhìn từ trục nào trong ba trục, tứ diện cũng như nhau, nên khối tâm ở $(a/4, a/4, a/4)$. Hình học phổ thông đã cho diện tích của lát cắt, và chỉ còn lại một tích phân. Đây thường là cách ngắn nhất để tính một tích phân bội ba: tìm diện tích của lát cắt, rồi cộng các lát.

## Các lát của một hình nón

Cầm một chiếc kem ốc quế đầy đến miệng và gạt phẳng, đầu nhọn chúc xuống. Khối tâm của nó ở cao bao nhiêu? Các lát cắt cũng trả lời được. Hình nón có chiều cao $h$ và đáy bán kính $R$. Đặt trục $z$ trùng với trục của hình nón, với đỉnh ở $z = 0$ và đáy ở $z = h$ (@fig:mul-cone-slices). Lát cắt ở độ cao $z$ là một đĩa bán kính $Rz/h$, nên thể tích của lát có bề dày $\mathrm{d}z$ là $\pi (Rz/h)^2\,\mathrm{d}z$. Tích phân kép trên lát cắt là diện tích của một đĩa, đã tìm được trong @sec:mul-polar. Chương 3 đã dùng chính các lát này (@sec:itg-elements), với diện tích lấy từ hình học phổ thông. Ở đây, bản thân mỗi lát là một tích phân kép.

::: example ex:mul-cone (Khối tâm của một hình nón)
Một hình nón đặc đồng chất có chiều cao $h = \qty{0.30}{m}$ và đáy bán kính $R = \qty{0.10}{m}$. Tìm thể tích và độ cao của khối tâm so với đỉnh.

*Ước lượng.* Hình nón hẹp ở đỉnh và rộng ở đáy, nên phần lớn thể tích ở gần đáy. Khối tâm cao hơn mức giữa, $h/2 = \qty{0.15}{m}$.

*Thể tích.* Cộng các lát:
$$ V = \int_0^h \pi \frac{R^2 z^2}{h^2}\,\mathrm{d}z = \frac{\pi R^2 h}{3} , $$
nên $V = \pi R^2 h/3 = \qty{3.14e-3}{m^3}$, bằng một phần ba hình trụ bao quanh hình nón.

*Khối tâm.* Tích phân của $z$ trên thể tích là $\int_0^h z\,\pi R^2 z^2/h^2\,\mathrm{d}z = \pi R^2 h^2/4$. Chia cho thể tích:
$$ z_\mathrm{cm} = \frac{\pi R^2 h^2/4}{\pi R^2 h/3} = \frac{3h}{4} = \qty{0.225}{m} . $$

*Kiểm tra.* Khối tâm cách đỉnh \qty{0.225}{m}, tức là cách đáy \qty{0.075}{m}, một phần tư chiều cao. Nó không phụ thuộc vào $R$: khi hình nón rộng ra, mọi lát giãn theo cùng một tỉ lệ, và sự cân bằng dọc theo trục vẫn như cũ. Diện tích của lát tăng như $z^2$, nên các lát rộng ở gần đáy đóng góp nhiều nhất. Vì thế $3h/4$ cao hơn mức giữa, như ước lượng đã nói.
:::

::: figure fig:mul-cone-slices {fig=f3-04-cone-slices width=0.85}
Một hình nón đặc chiều cao $h$ dựng trên đỉnh, cắt thành các đĩa. Đĩa ở độ cao $z$ có bán kính $Rz/h$ và bề dày $\mathrm{d}z$ (màu nhấn). Khối tâm cách đỉnh $3h/4$ (chấm màu nhấn), cao hơn mức giữa $h/2$ (nét đứt).
:::

Các lát cũng cho mômen quán tính của hình nón đối với trục đối xứng. Một đĩa mỏng khối lượng $\mathrm{d}m$ và bán kính $s$ có mômen quán tính $\tfrac12 s^2\,\mathrm{d}m$, theo @ex:mul-disc-ring. Với $s = Rz/h$ và $\mathrm{d}m = \rho\pi s^2\,\mathrm{d}z$, tổng các lát là $\tfrac12\rho\pi R^4 h/5$, và với khối lượng $M = \rho\pi R^2 h/3$, nó trở thành $I = \tfrac{3}{10} MR^2$. Một hình trụ có cùng khối lượng và bán kính có $\tfrac12 MR^2$. Hình nón dễ quay hơn, vì có nhiều khối lượng ở gần trục hơn.

## Một lưới tốn bao nhiêu phép tính

Hình nón có các lát cắt với diện tích đã biết. Một khúc xương hay một thân máy thì không, và máy tính phải cộng từng hộp một. Một lưới có 100 hộp dọc theo mỗi cạnh có $10^6$ hộp, và một lưới có 1000 hộp có $10^9$. Mỗi lần giảm kích thước hộp đi một nửa, công việc tăng lên tám lần. Vì vậy hãy tận dụng mọi tính đối xứng của vật. Trong hệ tọa độ phù hợp, tích phân bội ba rút lại còn một hoặc hai tích phân, và chỉ cần máy tính để xử lí khối lượng riêng. @sec:mul-cylindrical-spherical sẽ giới thiệu các hệ tọa độ đó.

::: check chk:mul-triple
1. Một hình lập phương cạnh $a$ có khối lượng riêng $\rho = \rho_0 (1 + z/a)$. Tìm khối lượng và $z_\mathrm{cm}$.
2. Viết thể tích của tứ diện của @eq:mul-tetrahedron theo thứ tự $x$, rồi $y$, rồi $z$, kèm các cận của mỗi tích phân.
3. Một hình nón đứng trên đáy, đỉnh hướng lên. Khối tâm cách đáy bao nhiêu? Sau đó cắt một nửa quả cầu đồng chất bán kính $R$ thành các lát song song với mặt phẳng của nó, và chứng tỏ rằng khối tâm cách mặt đó $3R/8$.
:::

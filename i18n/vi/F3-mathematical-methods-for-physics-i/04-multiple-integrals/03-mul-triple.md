---
title: Tích phân bội ba
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/03-mul-triple.md
source_hash: "25cf369b"
translator: agent
reviewed_by: ""
---

Một tấm có hai hướng và một khối có ba. Bước từ tích phân kép sang tích phân bội ba giống như bước từ tích phân đơn sang tích phân kép. Phần tử có thêm một cạnh, và tổng có thêm một dấu tích phân. Mục này thiết lập tích phân bội ba cho khối lượng của một khối, đọc các cận của nó từ một hình vẽ, và tìm khối tâm của một hình nón bằng cách cắt nó thành các lát.

## Khối lượng của một khối hộp

Một khối có khối lượng riêng $\rho$ tính bằng $\mathrm{kg/m^3}$ có thể thay đổi từ điểm này sang điểm khác. Không khí ở sàn nhà đặc hơn ở trần, nước muối ở đáy một cái ao lặng đặc hơn, và đá của Trái Đất đặc hơn khi xuống sâu. Cắt khối thành các hộp nhỏ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$ (@fig:mul-block-box). Thể tích của một hộp là **phần tử thể tích**
$$ \mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z , $$ {#eq:mul-volume-element}
thể tích của một mẩu nhỏ của một khối, viết theo các tọa độ mô tả khối đó. Khối lượng của hộp là $\mathrm{d}m = \rho\,\mathrm{d}V$, và khối lượng của khối là tổng trên mọi hộp, tích phân bội ba trên miền $W$ mà khối chiếm:
$$ M = \iiint_W \rho\,\mathrm{d}V . $$ {#eq:mul-solid-mass}
Khối tâm và mômen quán tính suy ra như trên một tấm. Độ cao của khối tâm là $z_\mathrm{cm} = (1/M)\iiint_W z\,\rho\,\mathrm{d}V$, và tương tự với $x$ và $y$. Mômen quán tính đối với trục $z$ tính mỗi hộp với bình phương khoảng cách của nó đến trục, tức là $x^2 + y^2$, dù nó ở độ cao nào:
$$ I = \iiint_W \left(x^2 + y^2\right) \rho\,\mathrm{d}V . $$ {#eq:mul-solid-inertia}

::: figure fig:mul-block-box {fig=f3-04-block-box width=0.85}
Một khối hộp cắt thành các hộp nhỏ. Một hộp tại $(x, y, z)$ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$ là phần tử thể tích $\mathrm{d}V$ (màu nhấn). Khoảng cách của nó đến trục $z$ là $\sqrt{x^2 + y^2}$ (nét đứt), dù nó ở độ cao nào.
:::

## Ba tích phân nối tiếp

Một tích phân bội ba được tính bằng ba tích phân một biến, tích phân này nằm trong tích phân kia. Với khối hộp $0 \le x \le a$, $0 \le y \le b$, $0 \le z \le H$:
$$ M = \int_0^a \int_0^b \int_0^H \rho(x, y, z)\,\mathrm{d}z\,\mathrm{d}y\,\mathrm{d}x . $$
Tích phân trong cùng cộng các hộp của một cột mảnh tại $x$ và $y$ cố định. Tích phân giữa cộng các cột của một lớp tại $x$ cố định. Tích phân ngoài cùng cộng các lớp. Với một vật có khối lượng hữu hạn, sáu thứ tự có thể có cho cùng một kết quả, như trong hai chiều, và thứ tự được chọn để công việc ngắn gọn.

::: example ex:mul-brine-tank (Nước muối trong một bể)
Một bể có đáy $a = \qty{2.0}{m}$ nhân $b = \qty{1.0}{m}$ chứa nước muối đến độ sâu $H = \qty{1.5}{m}$. Muối đã lắng xuống, và khối lượng riêng tăng đều theo độ sâu $z$ dưới mặt nước, từ $\rho_0 = \qty{1000}{kg/m^3}$ ở trên đến $\rho_1 = \qty{1100}{kg/m^3}$ ở đáy: $\rho = \rho_0 + (\rho_1 - \rho_0)\,z/H$. Tìm khối lượng của nước và độ sâu của khối tâm của nó (@fig:mul-brine-tank).

*Ước lượng.* Khối lượng riêng trung bình gần \qty{1050}{kg/m^3} và thể tích là \qty{3}{m^3}, nên khối lượng gần \qty{3000}{kg}. Nước nặng hơn ở đáy đưa khối tâm xuống dưới độ sâu giữa, \qty{0.75}{m}, một chút.

*Khối lượng.* Khối lượng riêng chỉ phụ thuộc vào $z$, nên hai tích phân ngoài cho diện tích $ab$ của đáy, và
$$ M = ab \int_0^H \left(\rho_0 + (\rho_1 - \rho_0)\frac{z}{H}\right) \mathrm{d}z = ab H \frac{\rho_0 + \rho_1}{2} , $$
nên $M = ab H (\rho_0 + \rho_1)/2 = \qty{3150}{kg}$.

*Khối tâm.* Tích phân của $z\rho$ trên thể tích là $ab \int_0^H \left(\rho_0 z + (\rho_1 - \rho_0) z^2/H\right) \mathrm{d}z = ab H^2 \left(\rho_0/2 + (\rho_1 - \rho_0)/3\right)$. Chia cho $M$:
$$ z_\mathrm{cm} = H\,\frac{\rho_0/2 + (\rho_1 - \rho_0)/3}{(\rho_0 + \rho_1)/2} = \qty{0.762}{m} . $$

*Kiểm tra.* Với khối lượng riêng đồng đều, công thức cho $H/2$. Muối lắng đưa khối tâm xuống \qty{0.012}{m}, dưới 1 phần trăm độ sâu, vì khối lượng riêng chỉ thay đổi 10 phần trăm. Hai tích phân ngoài chỉ cho diện tích đáy: một tích phân bội ba có hàm dưới dấu tích phân phụ thuộc vào một tọa độ là một tích phân một biến trên các lớp.
:::

::: figure fig:mul-brine-tank {fig=f3-04-brine-tank width=1}
(a) Bể của @ex:mul-brine-tank, với một lớp mỏng ở độ sâu $z$ và bề dày $\mathrm{d}z$ (màu nhấn), tô đậm hơn ở chỗ nước đặc hơn. (b) Khối lượng riêng theo độ sâu, một đường thẳng từ \qty{1000}{kg/m^3} đến \qty{1100}{kg/m^3}. Khối tâm ở \qty{0.762}{m} (chấm màu nhấn), dưới độ sâu giữa \qty{0.75}{m} (nét đứt).
:::

## Các cận trong ba chiều

Khi miền không phải là một hình hộp, các cận đến từ hình vẽ, mỗi lần một tích phân. Lấy góc của một hình lập phương bị một mặt phẳng nghiêng cắt ra: tứ diện $x \ge 0$, $y \ge 0$, $z \ge 0$, $x + y + z \le a$ (@fig:mul-tetrahedron). Chọn thứ tự $z$, rồi $y$, rồi $x$. Một cột tại $x$ và $y$ cố định bắt đầu trên sàn, $z = 0$, và kết thúc trên mặt nghiêng, $z = a - x - y$. Các cột của lớp tại $x$ cố định đứng trên sàn, trên dải từ $y = 0$ đến đường thẳng nơi mặt nghiêng gặp sàn, $y = a - x$. Các lớp đi từ $x = 0$ đến $x = a$. Vậy
$$ V = \int_0^a \int_0^{a - x} \int_0^{a - x - y} \mathrm{d}z\,\mathrm{d}y\,\mathrm{d}x = \int_0^a \int_0^{a - x} (a - x - y)\,\mathrm{d}y\,\mathrm{d}x = \int_0^a \frac{(a - x)^2}{2}\,\mathrm{d}x = \frac{a^3}{6} . $$ {#eq:mul-tetrahedron}
Quy tắc là quy tắc của @sec:mul-double, sâu thêm một tầng. Các cận trong cùng có thể chứa hai biến ngoài, các cận giữa chỉ chứa biến ngoài cùng, và các cận ngoài cùng là các con số. Tứ diện có thể tích bằng một phần sáu hình lập phương cạnh $a$ bao quanh nó.

::: figure fig:mul-tetrahedron {fig=f3-04-tetrahedron width=0.85}
Tứ diện $x + y + z \le a$ trong góc thứ nhất của không gian. Một cột tại $x$ và $y$ cố định (màu nhấn) chạy từ sàn đến mặt nghiêng, $z = a - x - y$. Chân của nó nằm trong tam giác của sàn dưới đường thẳng $y = a - x$ (nét đứt). Khối tâm ở $(a/4, a/4, a/4)$ (chấm).
:::

Cùng tứ diện đó cho khối tâm của nó chỉ với một tích phân. Lát cắt ở độ cao $z$ là một tam giác vuông có cả hai cạnh góc vuông bằng $a - z$, nên diện tích của nó là $(a - z)^2/2$, và
$$ \iiint_W z\,\mathrm{d}V = \int_0^a z\,\frac{(a - z)^2}{2}\,\mathrm{d}z = \frac{a^4}{24} . $$
Chia cho thể tích $a^3/6$: $z_\mathrm{cm} = a/4$. Tứ diện trông giống nhau khi nhìn từ mỗi trục trong ba trục, nên khối tâm của nó ở $(a/4, a/4, a/4)$. Ở đây tích phân kép trên một lát cắt được tính bằng hình học phổ thông, và chỉ còn lại một tích phân. Đây thường là đường ngắn nhất qua một tích phân bội ba: tìm diện tích của lát cắt, rồi cộng các lát.

## Các lát của một hình nón

Một hình nón đặc có chiều cao $h$ và đáy bán kính $R$. Dựng nó trên đỉnh, với trục $z$ dọc theo trục của nó, để đỉnh ở $z = 0$ và đáy ở $z = h$ (@fig:mul-cone-slices). Lát cắt ở độ cao $z$ là một đĩa bán kính $Rz/h$, nên thể tích của lát có bề dày $\mathrm{d}z$ là $\pi (Rz/h)^2\,\mathrm{d}z$. Tích phân kép trên lát cắt là diện tích của một đĩa, mà @sec:mul-polar đã tìm. Chương 3 đã dùng cùng các lát đó cho khối tâm của một hình nón (@sec:itg-elements), với diện tích của mỗi lát lấy từ hình học phổ thông; ở đây mỗi lát tự nó là một tích phân kép.

::: example ex:mul-cone (Khối tâm của một hình nón)
Một hình nón đặc đồng chất có chiều cao $h = \qty{0.30}{m}$ và đáy bán kính $R = \qty{0.10}{m}$. Tìm thể tích của nó và độ cao của khối tâm của nó so với đỉnh.

*Ước lượng.* Hình nón hẹp ở đỉnh và rộng ở đáy, nên phần lớn thể tích của nó ở gần đáy. Khối tâm ở trên độ cao giữa, $h/2 = \qty{0.15}{m}$.

*Thể tích.* Cộng các lát:
$$ V = \int_0^h \pi \frac{R^2 z^2}{h^2}\,\mathrm{d}z = \frac{\pi R^2 h}{3} , $$
nên $V = \pi R^2 h/3 = \qty{3.14e-3}{m^3}$, bằng một phần ba hình trụ bao quanh hình nón.

*Khối tâm.* Tích phân của $z$ trên thể tích là $\int_0^h z\,\pi R^2 z^2/h^2\,\mathrm{d}z = \pi R^2 h^2/4$. Chia cho thể tích:
$$ z_\mathrm{cm} = \frac{\pi R^2 h^2/4}{\pi R^2 h/3} = \frac{3h}{4} = \qty{0.225}{m} . $$

*Kiểm tra.* Khối tâm ở trên đỉnh \qty{0.225}{m}, tức là dưới đáy \qty{0.075}{m}, một phần tư chiều cao. Nó không phụ thuộc vào $R$. Một hình nón rộng và một hình nón hẹp có cùng chiều cao có khối tâm ở cùng độ cao, vì làm rộng một hình nón kéo giãn mọi lát theo cùng một thừa số. Diện tích của lát tăng như $z^2$, nên trọng số $z \cdot z^2$ của hàm dưới dấu tích phân nghiêng về phía trên, và $3h/4$ ở trên điểm giữa, như ước lượng đã nói.
:::

::: figure fig:mul-cone-slices {fig=f3-04-cone-slices width=0.85}
Một hình nón đặc chiều cao $h$ dựng trên đỉnh, cắt thành các đĩa. Đĩa ở độ cao $z$ có bán kính $Rz/h$ và bề dày $\mathrm{d}z$ (màu nhấn). Khối tâm ở $3h/4$ trên đỉnh (chấm màu nhấn), trên độ cao giữa $h/2$ (nét đứt).
:::

Các lát cũng cho mômen quán tính của hình nón đối với trục của nó. Một đĩa mỏng khối lượng $\mathrm{d}m$ và bán kính $s$ có mômen quán tính $\tfrac12 s^2\,\mathrm{d}m$, theo @ex:mul-disc-ring. Với $s = Rz/h$ và $\mathrm{d}m = \rho\pi s^2\,\mathrm{d}z$, tổng các lát là $\tfrac12\rho\pi R^4 h/5$, và với khối lượng $M = \rho\pi R^2 h/3$, nó trở thành $I = \tfrac{3}{10} MR^2$. Một hình nón quay dễ hơn một hình trụ có cùng khối lượng và bán kính, $\tfrac12 MR^2$, vì nhiều khối lượng của nó ở gần trục hơn.

## Cái giá của một lưới

Mọi tích phân bội ba của mục này đều được đưa về một tích phân nhờ một tính đối xứng hoặc nhờ một lát cắt có diện tích đã biết. Không có tính đối xứng, tích phân được máy tính tính như một tổng trên các hộp. Một lưới có 100 hộp dọc theo mỗi cạnh có $10^6$ hộp, và một lưới có 1000 hộp có $10^9$; mỗi lần giảm một nửa kích thước hộp nhân công việc lên tám lần. Đó là lí do hình dạng của phần tử quan trọng đến vậy. Trong các tọa độ phù hợp với vật, một tích phân bội ba của một vật đối xứng rút gọn còn một hoặc hai tích phân, và máy tính chỉ cần cho khối lượng riêng. @sec:mul-cylindrical-spherical đưa vào các tọa độ đó.

::: check chk:mul-triple
1. Một hình lập phương cạnh $a$ có khối lượng riêng $\rho = \rho_0 (1 + z/a)$. Tìm khối lượng và $z_\mathrm{cm}$ của nó.
2. Viết thể tích của tứ diện của @eq:mul-tetrahedron theo thứ tự $x$, rồi $y$, rồi $z$, kèm các cận của mỗi tích phân.
3. Một hình nón đứng trên đáy, đỉnh hướng lên. Khối tâm của nó ở cao bao nhiêu so với đáy? Sau đó cắt một nửa quả cầu đồng chất bán kính $R$ thành các lát song song với mặt phẳng của nó, và chứng tỏ rằng khối tâm của nó ở trên mặt đó $3R/8$.
:::

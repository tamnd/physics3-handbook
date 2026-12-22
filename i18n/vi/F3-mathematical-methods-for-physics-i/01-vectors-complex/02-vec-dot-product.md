---
title: Tích vô hướng
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/02-vec-dot-product.md
source_hash: "eb4f72b1"
translator: agent
reviewed_by: ""
---

Hãy kéo một chiếc xe trượt bằng một sợi dây trên tuyết nằm ngang. Chỉ phần lực kéo dọc theo đường đi làm xe trượt tiến lên; phần nâng đầu xe lên không sinh công. Một lực $\mathbf{F}$ hợp với một độ dịch chuyển thẳng $\mathbf{d}$ góc $\theta$ sinh công
$$ W = Fd\cos\theta . $$ {#eq:vec-work}
Thừa số $F\cos\theta$ là thành phần của lực dọc theo đường đi (@fig:vec-work). Công là một con số không có hướng, và nó phụ thuộc vào góc giữa hai vectơ. Quy tắc tính một con số từ hai vectơ như vậy là tích vô hướng.

::: figure fig:vec-work {fig=f3-01-work width=0.9}
Một lực kéo $\mathbf{F}$ lên một xe trượt, hợp với độ dịch chuyển $\mathbf{d}$ góc $\theta$. Mũi tên tô màu là thành phần $F\cos\theta$ dọc theo đường đi, phần duy nhất của lực kéo sinh công. Phần $F\sin\theta$ vuông góc với đường đi không sinh công.
:::

## Định nghĩa

Tích vô hướng của các vectơ $\mathbf{a}$ và $\mathbf{b}$ là con số
$$ \mathbf{a} \cdot \mathbf{b} = ab\cos\theta , $$ {#eq:vec-dot}
trong đó $\theta$ là góc giữa hai mũi tên khi gốc của chúng ở cùng một điểm, từ $0^\circ$ đến $180^\circ$. Có thể hiểu đó là độ dài của $\mathbf{a}$ nhân với thành phần của $\mathbf{b}$ dọc theo $\mathbf{a}$, hoặc ngược lại. Khi đó công của một lực không đổi trên một đường thẳng là $W = \mathbf{F} \cdot \mathbf{d}$.

Dấu của tích vô hướng cho bạn biết loại góc (@fig:vec-dot-angles). Tích dương khi góc nhỏ hơn $90^\circ$, bằng không khi góc vuông và âm khi góc lớn hơn $90^\circ$. Khi một quả bóng buộc dây chạy trên đường tròn, lực căng không sinh công, vì sợi dây kéo vuông góc với chuyển động. Phản lực pháp tuyến lên một ô tô trên đường nằm ngang không sinh công cũng vì lí do đó. Một lực có thành phần ngược chiều chuyển động, như lực ma sát, sinh công âm và lấy bớt năng lượng.

::: figure fig:vec-dot-angles {fig=f3-01-dot-angles width=1 interactive=dot-turn}
Tích vô hướng của hai vectơ có độ dài 2 và 1,5 với các góc $0^\circ$, $60^\circ$, $90^\circ$ và $120^\circ$. Đoạn tô màu là thành phần của $\mathbf{b}$ dọc theo $\mathbf{a}$, thành phần này âm ở $120^\circ$. Bên dưới, giá trị $\mathbf{a} \cdot \mathbf{b} = 3\cos\theta$ theo góc.
:::

Từ @eq:vec-dot suy ra ba điều. Thứ tự không quan trọng: $\mathbf{a} \cdot \mathbf{b} = \mathbf{b} \cdot \mathbf{a}$. Một vectơ nhân vô hướng với chính nó được bình phương độ dài: $\mathbf{a} \cdot \mathbf{a} = a^2$. Hai vectơ khác không vuông góc với nhau khi và chỉ khi $\mathbf{a} \cdot \mathbf{b} = 0$. Tích vô hướng cũng có tính phân phối đối với phép cộng, $\mathbf{a} \cdot (\mathbf{b} + \mathbf{c}) = \mathbf{a} \cdot \mathbf{b} + \mathbf{a} \cdot \mathbf{c}$, vì thành phần của một tổng dọc theo $\mathbf{a}$ là tổng các thành phần. Với các lực, điều này có nghĩa là công của hợp lực bằng tổng công của từng lực.

## Tính tích vô hướng bằng các thành phần

Các vectơ đơn vị của các trục có độ dài 1 và vuông góc với nhau. Vì thế $\hat{\mathbf{x}} \cdot \hat{\mathbf{x}} = 1$ và $\hat{\mathbf{x}} \cdot \hat{\mathbf{y}} = 0$, và các cặp khác cũng tương tự. Hãy khai triển tích của $\mathbf{a} = a_x\hat{\mathbf{x}} + a_y\hat{\mathbf{y}} + a_z\hat{\mathbf{z}}$ và $\mathbf{b}$ thành chín tích. Chỉ ba tích của hai vectơ đơn vị giống nhau còn lại:
$$ \mathbf{a} \cdot \mathbf{b} = a_x b_x + a_y b_y + a_z b_z . $$ {#eq:vec-dot-components}
Dạng này không cần góc, còn @eq:vec-dot không cần trục. Kết hợp hai dạng, ta tìm được góc giữa hai vectơ khi biết các thành phần:
$$ \cos\theta = \frac{\mathbf{a} \cdot \mathbf{b}}{ab} = \frac{a_x b_x + a_y b_y + a_z b_z}{\sqrt{a_x^2 + a_y^2 + a_z^2}\,\sqrt{b_x^2 + b_y^2 + b_z^2}} . $$ {#eq:vec-angle}
Trong mặt phẳng, hãy đặt $a_z = b_z = 0$. Chứng minh đầy đủ rằng hai dạng này cho cùng kết quả, dựa vào định lí côsin, có trong math3:S23, Chương 3. Hãy thử với $\mathbf{a} = (1, 0)$ và $\mathbf{b} = (\cos\theta, \sin\theta)$: @eq:vec-dot-components cho $\cos\theta$, giống như @eq:vec-dot.

::: example ex:vec-work-sledge (Công của một lực kéo xiên góc)
Bạn kéo một xe trượt đi \qty{10}{m} trên tuyết nằm ngang bằng một sợi dây chếch lên $30^\circ$ so với mặt tuyết. Lực căng của sợi dây là \qty{50}{N}. Tìm công mà sợi dây sinh ra.

*Ước lượng.* Sợi dây không lệch xa đường đi, nên công nhỏ hơn một chút so với $(\qty{50}{N})(\qty{10}{m}) = \qty{500}{J}$.

*Dùng góc.* Theo @eq:vec-work, $W = (\qty{50}{N})(\qty{10}{m})\cos 30^\circ = (\qty{500}{J})(0{,}866) = \qty{433}{J}$.

*Dùng các thành phần.* Hãy lấy $x$ dọc theo đường đi và $y$ hướng lên. Khi đó $\mathbf{F} = (43{,}3,\ 25{,}0)\ \mathrm{N}$ và $\mathbf{d} = (10,\ 0)\ \mathrm{m}$, và @eq:vec-dot-components cho $W = (\qty{43.3}{N})(\qty{10}{m}) + (\qty{25.0}{N})(\qty{0}{m}) = \qty{433}{J}$.

*Kiểm tra.* Kết quả nhỏ hơn \qty{500}{J}, đúng như ước lượng. Đơn vị là niutơn mét, \unit{N m}, tức là jun. Phần thẳng đứng của lực kéo, \qty{25.0}{N}, không sinh công. Nhưng phần này đỡ bớt cho mặt tuyết \qty{25.0}{N} trọng lượng của xe, và nhờ đó làm giảm lực ma sát.
:::

## Thành phần theo một đường thẳng bất kì

Thành phần của một vectơ theo một hướng bất kì là tích vô hướng của vectơ đó với vectơ đơn vị $\hat{\mathbf{u}}$ theo hướng ấy:
$$ a_u = \mathbf{a} \cdot \hat{\mathbf{u}} = a\cos\theta . $$ {#eq:vec-projection}
Các thành phần $a_x = \mathbf{a} \cdot \hat{\mathbf{x}}$ và $a_y = \mathbf{a} \cdot \hat{\mathbf{y}}$ là hai trường hợp riêng. Để tạo một vectơ đơn vị từ một vectơ $\mathbf{b}$ bất kì, hãy chia $\mathbf{b}$ cho độ dài: $\hat{\mathbf{u}} = \mathbf{b}/b$. Phần vectơ của $\mathbf{a}$ dọc theo $\hat{\mathbf{u}}$ là $(\mathbf{a} \cdot \hat{\mathbf{u}})\hat{\mathbf{u}}$, và phần còn lại, $\mathbf{a} - (\mathbf{a} \cdot \hat{\mathbf{u}})\hat{\mathbf{u}}$, vuông góc với $\hat{\mathbf{u}}$. Bằng cách này, bạn tách được một lực thành phần dọc theo mặt dốc và phần ép vào mặt dốc, dù mặt dốc nghiêng theo hướng nào.

::: example ex:vec-methane (Góc giữa hai liên kết của metan)
Có thể đặt một phân tử metan, $\mathrm{CH_4}$, vừa vào một hình lập phương (@fig:vec-methane). Nguyên tử cacbon ở tâm, và bốn nguyên tử hiđrô ở bốn đỉnh, không có hai đỉnh nào trên cùng một cạnh. Tìm góc giữa hai liên kết C-H.

*Các vectơ.* Hãy đặt tâm hình lập phương ở gốc tọa độ và các đỉnh ở $(\pm 1, \pm 1, \pm 1)$, theo đơn vị bằng nửa cạnh. Hai trong các liên kết là $\mathbf{b}_1 = (1, 1, 1)$ và $\mathbf{b}_2 = (1, -1, -1)$.

*Góc.* Theo @eq:vec-dot-components, $\mathbf{b}_1 \cdot \mathbf{b}_2 = 1 - 1 - 1 = -1$, và mỗi liên kết có độ dài $\sqrt{3}$. Theo @eq:vec-angle,
$$ \cos\theta = \frac{-1}{\sqrt{3}\sqrt{3}} = -\frac13 , \qquad \theta = 109.47^\circ . $$

*Kiểm tra.* Góc lớn hơn $90^\circ$, như tích vô hướng âm đã cho biết. Mỗi cặp trong bốn liên kết cũng cho $-1$ như vậy, nên cả sáu góc bằng nhau. Bốn liên kết hướng đến các đỉnh của một tứ diện đều. Góc đo được trong metan là $109{,}5^\circ$. Kích thước của hình lập phương không ảnh hưởng gì: hình lập phương lớn hơn vẫn có các góc như thế.
:::

::: figure fig:vec-methane {fig=f3-01-methane width=0.65}
Phân tử metan trong một hình lập phương. Nguyên tử cacbon ở tâm. Các nguyên tử hiđrô ở bốn đỉnh của hình lập phương, và mỗi cặp nguyên tử hiđrô được nối bằng một đường chéo của một mặt. Góc giữa hai liên kết là $109{,}47^\circ$.
:::

## Dùng điện thoại để đo vectơ

Gia tốc kế của điện thoại đo một vectơ. Dụng cụ này cho ba thành phần theo ba trục gắn với điện thoại: $x$ hướng sang phải màn hình, $y$ hướng lên phía trên màn hình và $z$ hướng ra khỏi màn hình (@fig:vec-phone-axes). Khi điện thoại đứng yên, số đọc không bằng không. Đó là vectơ $-\mathbf{g}$ viết theo các trục của điện thoại. Vectơ này là lực đẩy của mặt bàn lên điện thoại, tính trên một đơn vị khối lượng; nó hướng lên và có độ lớn $g$. Phyphox gọi đại lượng này là gia tốc kể cả $g$ ("Acceleration with g"). Đặt điện thoại nằm phẳng trên bàn, màn hình hướng lên, bạn đọc được khoảng $(0,\ 0,\ g)$, với $g = \const{g}$.

::: figure fig:vec-phone-axes {fig=f3-01-phone-axes width=0.9}
Các trục của gia tốc kế trong điện thoại: $x$ hướng sang phải màn hình, $y$ hướng lên phía trên màn hình và $z$ hướng ra khỏi màn hình. (a) Nằm phẳng trên bàn, điện thoại chỉ $(0, 0, g)$. (b) Ngả ra sau một góc $\theta$ so với phương thẳng đứng, nó chỉ $(0,\ g\cos\theta,\ g\sin\theta)$. Tích vô hướng của hai số đọc cho góc giữa hai vị trí.
:::

Hãy nghiêng điện thoại: vectơ đọc được quay đi đối với các trục của điện thoại. Độ dài vẫn là $g$, vì vectơ $\mathbf{g}$ trong căn phòng không đổi. Góc giữa hai vị trí của điện thoại là góc giữa hai số đọc, và @eq:vec-angle cho góc đó từ sáu thành phần. @sec:vec-phone-vector-lab dùng điều này để kiểm tra gia tốc kế. Độ dài của số đọc phải như nhau ở mọi vị trí, và góc tính bằng tích vô hướng phải khớp với góc đo bằng thước.

::: check chk:vec-dot-product
1. Tìm $\mathbf{a} \cdot \mathbf{b}$ và góc giữa $\mathbf{a} = (2,\ 1,\ -2)$ và $\mathbf{b} = (1,\ 2,\ 2)$.
2. Một thùng hàng trượt xuống \qty{4.0}{m} trên một mặt dốc. Thùng hàng nặng \qty{200}{N}, và mặt dốc hợp với sàn góc $20^\circ$. Dùng tích vô hướng, tìm công của trọng lực.
3. Một điện thoại đứng yên chỉ $(0{,}0,\ 6{,}94,\ 6{,}94)\ \mathrm{m/s^2}$. Tìm độ dài của số đọc và góc giữa màn hình và phương thẳng đứng.
:::

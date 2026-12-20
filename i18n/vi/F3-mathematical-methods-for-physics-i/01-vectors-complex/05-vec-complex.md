---
title: Số phức
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/05-vec-complex.md
source_hash: "ada43871"
translator: agent
reviewed_by: ""
---

Các vectơ trong mặt phẳng cộng với nhau dễ dàng, nhưng một phép quay thì khó làm với chúng. Để quay vectơ $(a_x, a_y)$ một góc $\varphi$, bạn cần bốn phép nhân và một quy tắc phải nhớ: $(a_x\cos\varphi - a_y\sin\varphi,\ a_x\sin\varphi + a_y\cos\varphi)$. Hai phép quay liên tiếp cần quy tắc đó hai lần. Số phức biến mỗi phép quay thành một phép nhân. Chúng được phát minh để tìm nghiệm của các phương trình, và ngày nay các nhà vật lí dùng chúng cho mọi dao động, mọi sóng và mọi dòng điện xoay chiều. Mục này cho các quy tắc mà phần còn lại của cuốn sách dùng. Các chứng minh có trong math3:S23, các Chương 6 đến 9.

## Một số có bình phương bằng $-1$

Không có số thực nào có bình phương âm, nên $x^2 = -1$ không có nghiệm thực. Hãy thêm một số mới $i$ với
$$ i^2 = -1 , $$ {#eq:vec-i}
và giữ tất cả các quy tắc của số học. Một số phức là $z = x + iy$, với hai số thực: phần thực $x = \operatorname{Re} z$ và phần ảo $y = \operatorname{Im} z$. Các số phức cộng theo từng phần, và nhân theo các quy tắc thông thường, với $i^2 = -1$ ở bất cứ chỗ nào nó xuất hiện:
$$ (1 + 2i)(3 + i) = 3 + i + 6i + 2i^2 = 1 + 7i . $$
Các kĩ sư viết $j$ thay cho $i$, vì $i$ là kí hiệu của họ cho cường độ dòng điện. Cuốn sách này viết $i$.

Hãy vẽ $z = x + iy$ thành điểm $(x, y)$ của một mặt phẳng, hoặc thành mũi tên từ gốc tọa độ đến điểm đó. Đây là mặt phẳng phức: các số thực nằm trên trục nằm ngang, và các số $iy$ nằm trên trục thẳng đứng (@fig:vec-complex-plane). Khi đó phép cộng các số phức là phép cộng nối đuôi các mũi tên của chúng, giống như với các vectơ trong mặt phẳng. Độ dài của mũi tên là môđun $\lvert z \rvert = \sqrt{x^2 + y^2}$, và góc của nó tính từ nửa trục thực dương là acgumen $\arg z$. Số phức liên hợp $\bar{z} = x - iy$ là ảnh đối xứng của $z$ qua trục thực. Tích $z\bar{z} = x^2 + y^2 = \lvert z \rvert^2$ là số thực, và nó cho quy tắc tính một thương: nhân cả tử và mẫu với số liên hợp của mẫu.

::: figure fig:vec-complex-plane {fig=f3-01-complex-plane width=0.75}
Mặt phẳng phức. Số $z = 3 + 2i$ là điểm $(3, 2)$, hoặc mũi tên đến điểm đó, có môđun $\lvert z \rvert = \sqrt{13}$ và acgumen $\arg z = 33{,}7^\circ$. Số liên hợp của nó $\bar{z} = 3 - 2i$ là ảnh đối xứng của nó qua trục thực.
:::

## Nhân với $i$ là quay một phần tư vòng

Hãy nhân $z = x + iy$ với $i$:
$$ iz = ix + i^2 y = -y + ix . $$
Điểm $(x, y)$ đi đến $(-y, x)$. Đây là điểm $(x, y)$ quay $90^\circ$ ngược chiều kim đồng hồ quanh gốc tọa độ (@fig:vec-times-i). Nhân với $i$ một lần nữa thì bạn quay $180^\circ$, đến $-z$, điều này khớp với $i^2 = -1$. Vậy $i$ không phải là một con số kì lạ. Nó là một phép quay một phần tư vòng, và hai phép quay một phần tư vòng tạo thành một phép quay nửa vòng, phép quay này đảo ngược một mũi tên. Trong hình ảnh này, phương trình $x^2 = -1$ hỏi một phép quay mà, khi làm hai lần, đảo ngược một mũi tên, và $i$ chính là phép quay đó.

::: figure fig:vec-times-i {fig=f3-01-times-i width=0.75}
Nhân với $i$ quay mỗi mũi tên $90^\circ$ ngược chiều kim đồng hồ. Số $z = 2 + i$ đi đến $iz = -1 + 2i$, rồi đến $i^2 z = -2 - i$, rồi đến $i^3 z = 1 - 2i$, và trở về $z$ sau bốn lần quay.
:::

## Dạng lượng giác và công thức Euler

Một mũi tên có độ dài $r$ ở góc $\varphi$ có các phần $x = r\cos\varphi$ và $y = r\sin\varphi$, nên
$$ z = r(\cos\varphi + i\sin\varphi) . $$
Biểu thức trong ngoặc là điểm ở góc $\varphi$ trên đường tròn bán kính 1, đường tròn đơn vị. Năm 1748 Euler tìm ra rằng nó là một hàm mũ [@euler1748]:
$$ e^{i\varphi} = \cos\varphi + i\sin\varphi . $$ {#eq:vec-euler}
Một cách để thấy điều này là so sánh từng số hạng các chuỗi của ba hàm số. Các chuỗi và chứng minh có trong math3:N1, Chương 16, và Chương 2 của cuốn sách này cho các chuỗi đó. Một cách khác dùng đạo hàm. Hàm $f(\varphi) = \cos\varphi + i\sin\varphi$ có $f(0) = 1$, và đạo hàm của nó là $-\sin\varphi + i\cos\varphi = i f(\varphi)$. Hàm $e^{i\varphi}$ có cùng giá trị tại 0 và cùng quy tắc đạo hàm, $\mathrm{d}e^{i\varphi}/\mathrm{d}\varphi = ie^{i\varphi}$. Một hàm số được xác định bởi giá trị của nó tại một điểm và một quy tắc loại này, như Chương 12 giải thích, nên hai hàm số trùng nhau.

Với @eq:vec-euler, mọi số phức có dạng mũ
$$ z = re^{i\varphi} , \qquad r = \lvert z \rvert , \quad \varphi = \arg z . $$ {#eq:vec-polar}
Khi $\varphi$ tăng, $e^{i\varphi}$ chạy quanh đường tròn đơn vị ngược chiều kim đồng hồ (@fig:vec-euler-circle). Một vài giá trị đáng nhớ: $e^{i0} = 1$, $e^{i\pi/2} = i$, $e^{i\pi} = -1$ và $e^{2\pi i} = 1$. Acgumen chỉ được xác định sai khác một số nguyên vòng, vì $e^{i(\varphi + 2\pi)} = e^{i\varphi}$. Số liên hợp của $re^{i\varphi}$ là $re^{-i\varphi}$. Hãy cộng và trừ hai dạng của @eq:vec-euler cho $\varphi$ và $-\varphi$, và bạn lấy lại được côsin và sin:
$$ \cos\varphi = \frac{e^{i\varphi} + e^{-i\varphi}}{2} , \qquad \sin\varphi = \frac{e^{i\varphi} - e^{-i\varphi}}{2i} . $$ {#eq:vec-cos-sin}

::: figure fig:vec-euler-circle {fig=f3-01-euler-circle width=0.75}
Công thức Euler trên đường tròn đơn vị. Điểm $e^{i\varphi}$ ở góc $\varphi$; phần thực của nó là $\cos\varphi$ và phần ảo của nó là $\sin\varphi$. Các điểm $1$, $i$, $-1$ và $-i$ ở $\varphi = 0$, $\pi/2$, $\pi$ và $3\pi/2$.
:::

## Phép nhân là một phép quay và một phép giãn

Hãy nhân hai số ở dạng mũ. Quy tắc của lũy thừa, quy tắc này cũng đúng với số mũ phức, cho
$$ z_1 z_2 = r_1 e^{i\varphi_1}\, r_2 e^{i\varphi_2} = r_1 r_2\, e^{i(\varphi_1 + \varphi_2)} . $$ {#eq:vec-product}
Các môđun nhân với nhau và các acgumen cộng với nhau. Vì vậy tích $z_1 z_2$ là mũi tên $z_1$ được giãn theo hệ số $r_2$ và quay một góc $\varphi_2$ (@fig:vec-product-turn). Nhân với $e^{i\alpha}$, có môđun 1, là một phép quay thuần túy một góc $\alpha$. Nhân với một số thực dương là một phép giãn thuần túy. Hãy kiểm tra @eq:vec-product với $(1 + 2i)(3 + i) = 1 + 7i$: các môđun là $\sqrt{5}$ và $\sqrt{10}$, và tích của chúng $\sqrt{50}$ là môđun của $1 + 7i$. Các acgumen là $63{,}43^\circ$ và $18{,}43^\circ$, và tổng của chúng $81{,}87^\circ$ là acgumen của $1 + 7i$, vì $\arctan 7 = 81{,}87^\circ$.

::: figure fig:vec-product-turn {fig=f3-01-product-turn width=0.8}
Tích của $z_1 = 1 + 2i$ và $z_2 = 3 + i$. Mũi tên $z_1$ quay một góc $\arg z_2 = 18{,}43^\circ$ và giãn theo hệ số $\lvert z_2 \rvert = \sqrt{10}$, thành $z_1 z_2 = 1 + 7i$ ở $81{,}87^\circ$.
:::

Hai phép quay liên tiếp là một phép quay một góc bằng tổng các góc: $e^{i\alpha}e^{i\beta} = e^{i(\alpha + \beta)}$. Hãy viết khai triển cả hai vế bằng @eq:vec-euler, và so sánh các phần thực và các phần ảo. Bạn được hai công thức cộng của lượng giác:
$$ \cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta , \qquad \sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta . $$ {#eq:vec-addition-formulas}
Bạn không cần nhớ chúng: một dòng tính với số phức cho lại chúng.

::: example ex:vec-turn-force (Quay một lực bằng một số phức)
Một lực trong mặt phẳng có các thành phần $(3{,}0,\ 4{,}0)\ \mathrm{N}$. Tìm các thành phần của nó sau khi quay $30^\circ$ ngược chiều kim đồng hồ.

*Ước lượng.* Lực có độ lớn \qty{5.0}{N} ở $53{,}1^\circ$. Sau khi quay nó ở $83{,}1^\circ$, gần như theo $y$, nên thành phần $x$ của nó nhỏ và dương.

*Phép nhân.* Hãy viết lực thành $F = (3{,}0 + 4{,}0i)\ \mathrm{N}$, và nhân với $e^{i\pi/6} = \cos 30^\circ + i\sin 30^\circ = 0{,}8660 + 0{,}5000i$:
$$ (3.0 + 4.0i)(0.8660 + 0.5000i) = (2.598 - 2.000) + (1.500 + 3.464)i = 0.598 + 4.964i . $$
Lực sau khi quay là $(0{,}60,\ 4{,}96)\ \mathrm{N}$.

*Kiểm tra.* Độ lớn là $\sqrt{0{,}598^2 + 4{,}964^2}\ \mathrm{N} = \qty{5.00}{N}$, như trước, vì $\lvert e^{i\pi/6} \rvert = 1$. Góc là $\arctan(4{,}964/0{,}598) = 83{,}1^\circ$, như ước lượng đã nói. Các tích là bốn tích của quy tắc quay ở đầu mục này, ở đúng các vị trí của chúng.
:::

::: check chk:vec-complex
1. Tính $(2 - i)(1 + 3i)$ và $(2 - i)/(1 + 3i)$.
2. Viết $-1 - i$ ở dạng mũ $re^{i\varphi}$.
3. Số phức nào quay mọi mũi tên $120^\circ$ ngược chiều kim đồng hồ? Lập phương của nó bằng bao nhiêu?
:::

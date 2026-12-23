---
title: Số phức
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/05-vec-complex.md
source_hash: "287841da"
translator: agent
reviewed_by: ""
---

Hãy xoay một tấm bản đồ trên bàn: mọi mũi tên trên bản đồ quay theo. Tính bằng các thành phần thì việc này khá vất vả. Để quay vectơ $(a_x, a_y)$ một góc $\varphi$, bạn cần bốn phép nhân và phải nhớ một quy tắc: $(a_x\cos\varphi - a_y\sin\varphi,\ a_x\sin\varphi + a_y\cos\varphi)$. Quay hai lần liên tiếp thì phải dùng quy tắc đó hai lần. Với số phức, mỗi phép quay chỉ là một phép nhân. Người ta đặt ra số phức để tìm nghiệm của các phương trình, và ngày nay các nhà vật lí dùng số phức cho mọi dao động, mọi sóng và mọi dòng điện xoay chiều. Mục này trình bày các quy tắc mà phần còn lại của sách sẽ dùng. Các chứng minh có trong math3:S23, các Chương 6 đến 9.

## Một số có bình phương bằng $-1$

Không có số thực nào có bình phương âm, nên $x^2 = -1$ không có nghiệm thực. Hãy thêm một số mới $i$ với
$$ i^2 = -1 , $$ {#eq:vec-i}
và giữ tất cả các quy tắc của số học. Một số phức là $z = x + iy$, với hai số thực: phần thực $x = \operatorname{Re} z$ và phần ảo $y = \operatorname{Im} z$. Ta cộng số phức theo từng phần, và nhân theo các quy tắc thông thường, và cứ gặp bình phương của $i$ thì dùng $i^2 = -1$:
$$ (1 + 2i)(3 + i) = 3 + i + 6i + 2i^2 = 1 + 7i . $$
Các kĩ sư viết $j$ thay cho $i$, vì họ đã dùng $i$ cho cường độ dòng điện. Cuốn sách này viết $i$.

Hãy vẽ $z = x + iy$ thành điểm $(x, y)$ của một mặt phẳng, hoặc thành mũi tên từ gốc tọa độ đến điểm đó. Đây là mặt phẳng phức: các số thực nằm trên trục nằm ngang, và các số $iy$ nằm trên trục thẳng đứng (@fig:vec-complex-plane). Khi đó cộng số phức là cộng nối đuôi các mũi tên, giống như với vectơ trong mặt phẳng. Độ dài của mũi tên là môđun $\lvert z \rvert = \sqrt{x^2 + y^2}$, và góc của mũi tên tính từ nửa trục thực dương là acgumen $\arg z$. Số phức liên hợp $\bar{z} = x - iy$ là ảnh đối xứng của $z$ qua trục thực. Tích $z\bar{z} = x^2 + y^2 = \lvert z \rvert^2$ là số thực. Nhờ đó ta có quy tắc chia: nhân cả tử và mẫu với số liên hợp của mẫu.

::: figure fig:vec-complex-plane {fig=f3-01-complex-plane width=0.75}
Mặt phẳng phức. Số $z = 3 + 2i$ là điểm $(3, 2)$, hoặc mũi tên đến điểm đó, có môđun $\lvert z \rvert = \sqrt{13}$ và acgumen $\arg z = 33{,}7^\circ$. Số liên hợp $\bar{z} = 3 - 2i$ là ảnh đối xứng của $z$ qua trục thực.
:::

## Nhân với $i$ là quay một phần tư vòng

Hãy nhân $z = x + iy$ với $i$:
$$ iz = ix + i^2 y = -y + ix . $$
Điểm $(x, y)$ đi đến $(-y, x)$. Đây là điểm $(x, y)$ quay $90^\circ$ ngược chiều kim đồng hồ quanh gốc tọa độ (@fig:vec-times-i). Nhân với $i$ một lần nữa thì mũi tên đã quay $180^\circ$, đến $-z$, khớp với $i^2 = -1$. Vậy $i$ không phải là một con số kì lạ. Nhân với $i$ là quay một phần tư vòng; quay như vậy hai lần là quay nửa vòng, và mũi tên bị đảo ngược. Nhìn theo cách này, phương trình $x^2 = -1$ hỏi: phép quay nào làm hai lần thì đảo ngược một mũi tên? Đó là phép quay một phần tư vòng, tức là $i$.

::: figure fig:vec-times-i {fig=f3-01-times-i width=0.75}
Nhân với $i$ quay mỗi mũi tên $90^\circ$ ngược chiều kim đồng hồ. Số $z = 2 + i$ đi đến $iz = -1 + 2i$, rồi đến $i^2 z = -2 - i$, rồi đến $i^3 z = 1 - 2i$, và trở về $z$ sau bốn lần quay.
:::

## Dạng lượng giác và công thức Euler

Một mũi tên có độ dài $r$ ở góc $\varphi$ có các phần $x = r\cos\varphi$ và $y = r\sin\varphi$, nên
$$ z = r(\cos\varphi + i\sin\varphi) . $$
Biểu thức trong ngoặc là điểm ở góc $\varphi$ trên đường tròn bán kính 1, đường tròn đơn vị. Năm 1748 Euler tìm ra rằng biểu thức này là một hàm mũ [@euler1748]:
$$ e^{i\varphi} = \cos\varphi + i\sin\varphi . $$ {#eq:vec-euler}
Một cách để thấy điều này là so sánh từng số hạng trong chuỗi của ba hàm số. Chương 2 của sách này viết ra các chuỗi đó, còn chứng minh có trong math3:N1, Chương 16. Một cách khác là dùng đạo hàm. Hàm $f(\varphi) = \cos\varphi + i\sin\varphi$ có $f(0) = 1$, và có đạo hàm là $-\sin\varphi + i\cos\varphi = i f(\varphi)$. Hàm $e^{i\varphi}$ có cùng giá trị tại 0 và cùng quy tắc đạo hàm, $\mathrm{d}e^{i\varphi}/\mathrm{d}\varphi = ie^{i\varphi}$. Biết giá trị tại một điểm và một quy tắc như vậy là đủ để xác định hàm số, như Chương 12 giải thích, nên hai hàm số trùng nhau.

Với @eq:vec-euler, mọi số phức có dạng mũ
$$ z = re^{i\varphi} , \qquad r = \lvert z \rvert , \quad \varphi = \arg z . $$ {#eq:vec-polar}
Khi $\varphi$ tăng, $e^{i\varphi}$ chạy quanh đường tròn đơn vị ngược chiều kim đồng hồ (@fig:vec-euler-circle). Có vài giá trị nên nhớ: $e^{i0} = 1$, $e^{i\pi/2} = i$, $e^{i\pi} = -1$ và $e^{2\pi i} = 1$. Acgumen chỉ xác định sai khác một số nguyên vòng, vì $e^{i(\varphi + 2\pi)} = e^{i\varphi}$. Số liên hợp của $re^{i\varphi}$ là $re^{-i\varphi}$. Hãy cộng và trừ hai dạng của @eq:vec-euler cho $\varphi$ và $-\varphi$, bạn sẽ có lại côsin và sin:
$$ \cos\varphi = \frac{e^{i\varphi} + e^{-i\varphi}}{2} , \qquad \sin\varphi = \frac{e^{i\varphi} - e^{-i\varphi}}{2i} . $$ {#eq:vec-cos-sin}

::: figure fig:vec-euler-circle {fig=f3-01-euler-circle width=0.75}
Công thức Euler trên đường tròn đơn vị. Điểm $e^{i\varphi}$ ở góc $\varphi$; phần thực là $\cos\varphi$ và phần ảo là $\sin\varphi$. Các điểm $1$, $i$, $-1$ và $-i$ ở $\varphi = 0$, $\pi/2$, $\pi$ và $3\pi/2$.
:::

## Phép nhân là một phép quay và một phép giãn

Hãy nhân hai số ở dạng mũ. Quy tắc nhân lũy thừa cũng đúng với số mũ phức, nên
$$ z_1 z_2 = r_1 e^{i\varphi_1}\, r_2 e^{i\varphi_2} = r_1 r_2\, e^{i(\varphi_1 + \varphi_2)} . $$ {#eq:vec-product}
Nhân hai số phức là nhân hai môđun và cộng hai acgumen. Vì vậy tích $z_1 z_2$ là mũi tên $z_1$ được giãn theo hệ số $r_2$ và quay một góc $\varphi_2$ (@fig:vec-product-turn). Nhân với $e^{i\alpha}$, có môđun 1, là một phép quay thuần túy một góc $\alpha$. Nhân với một số thực dương là một phép giãn thuần túy. Hãy kiểm tra @eq:vec-product với $(1 + 2i)(3 + i) = 1 + 7i$: các môđun là $\sqrt{5}$ và $\sqrt{10}$, và tích $\sqrt{50}$ đúng là môđun của $1 + 7i$. Các acgumen là $63{,}43^\circ$ và $18{,}43^\circ$, và tổng $81{,}87^\circ$ đúng là acgumen của $1 + 7i$, vì $\arctan 7 = 81{,}87^\circ$.

::: figure fig:vec-product-turn {fig=f3-01-product-turn width=0.8}
Tích của $z_1 = 1 + 2i$ và $z_2 = 3 + i$. Mũi tên $z_1$ quay một góc $\arg z_2 = 18{,}43^\circ$ và giãn theo hệ số $\lvert z_2 \rvert = \sqrt{10}$, thành $z_1 z_2 = 1 + 7i$ ở $81{,}87^\circ$.
:::

Hai phép quay liên tiếp là một phép quay một góc bằng tổng các góc: $e^{i\alpha}e^{i\beta} = e^{i(\alpha + \beta)}$. Hãy khai triển cả hai vế bằng @eq:vec-euler, và so sánh các phần thực và các phần ảo. Bạn được hai công thức cộng của lượng giác:
$$ \cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta , \qquad \sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta . $$ {#eq:vec-addition-formulas}
Bạn không cần nhớ hai công thức này: tính một dòng với số phức là có lại ngay.

::: example ex:vec-turn-force (Quay một lực bằng một số phức)
Một lực trong mặt phẳng có các thành phần $(3{,}0,\ 4{,}0)\ \mathrm{N}$. Quay lực này $30^\circ$ ngược chiều kim đồng hồ, rồi tìm các thành phần mới.

*Ước lượng.* Lực có độ lớn \qty{5.0}{N} ở $53{,}1^\circ$. Sau khi quay, lực ở góc $83{,}1^\circ$, gần như dọc theo $y$, nên thành phần $x$ nhỏ và dương.

*Phép nhân.* Hãy viết lực thành $F = (3{,}0 + 4{,}0i)\ \mathrm{N}$, và nhân với $e^{i\pi/6} = \cos 30^\circ + i\sin 30^\circ = 0{,}8660 + 0{,}5000i$:
$$ (3.0 + 4.0i)(0.8660 + 0.5000i) = (2.598 - 2.000) + (1.500 + 3.464)i = 0.598 + 4.964i . $$
Lực sau khi quay là $(0{,}60,\ 4{,}96)\ \mathrm{N}$.

*Kiểm tra.* Độ lớn là $\sqrt{0{,}598^2 + 4{,}964^2}\ \mathrm{N} = \qty{5.00}{N}$, như trước, vì $\lvert e^{i\pi/6} \rvert = 1$. Góc là $\arctan(4{,}964/0{,}598) = 83{,}1^\circ$, đúng như ước lượng. Bốn tích trong phép nhân chính là bốn tích của quy tắc quay ở đầu mục này, mỗi tích ở đúng vị trí.
:::

::: check chk:vec-complex
1. Tính $(2 - i)(1 + 3i)$ và $(2 - i)/(1 + 3i)$.
2. Viết $-1 - i$ ở dạng mũ $re^{i\varphi}$.
3. Số phức nào quay mọi mũi tên $120^\circ$ ngược chiều kim đồng hồ? Lập phương của số đó bằng bao nhiêu?
:::

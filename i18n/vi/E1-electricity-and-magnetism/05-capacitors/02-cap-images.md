---
title: Phương pháp ảnh điện
source: content/E1-electricity-and-magnetism/05-capacitors/02-cap-images.md
source_hash: "479adcca"
translator: agent:e1ch02
reviewed_by: ""
---

Một quả bóng bay tích điện bị hút về phía một cánh cửa kim loại, dù không ai tích điện cho cánh cửa. Để có một mô hình, ta lấy một điện tích $q$ ở độ cao $a$ phía trên một tấm kim loại phẳng, rộng, được nối đất. Nếu $q > 0$, nó kéo các electron vào phần tấm ở bên dưới nó; nếu $q < 0$, nó đẩy chúng ra xa. Các điện tích hưởng ứng này làm thay đổi điện trường phía trên tấm. Điện trường bằng bao nhiêu, và [điện tích hưởng ứng]{.idx} phân bố thế nào? Các điện tích hưởng ứng chuyển động cho đến khi cả tấm có cùng một điện thế, và ta không biết trước chúng đi về đâu. Nhưng [tính duy nhất]{.idx key="định lí duy nhất"} của nghiệm cho ta một cách ngắn gọn để tìm đáp số.

## Điện tích ảnh

Hãy bỏ tấm kim loại đi, và đặt một điện tích thứ hai $-q$ ở độ sâu $a$ phía dưới chỗ của tấm: ảnh qua gương của $q$. Trên mặt phẳng nằm giữa $q$ và $-q$, mỗi điểm cách đều hai điện tích, nên điện thế của chúng triệt tiêu nhau ở đó. Cặp điện tích cho $V = 0$ trên mặt phẳng và $V \to 0$ ở xa, cũng là các điều kiện của tấm nối đất cùng với điện tích $q$. Theo tính duy nhất (@sec:cap-conductors), điện trường của cặp điện tích phía trên mặt phẳng chính là điện trường của $q$ và tấm kim loại. Đây là **phương pháp ảnh điện**: thay một vật dẫn bằng các điện tích tưởng tượng tạo cho bề mặt của vật dẫn đúng điện thế của nó.

::: derivation der:cap-image (Điện thế của một điện tích phía trên một mặt phẳng nối đất)
Đặt mặt phẳng tại $z = 0$ và điện tích $q$ tại $(0, 0, a)$, với ảnh $-q$ tại $(0, 0, -a)$. Với $z \geq 0$,
$$ V(x, y, z) = kq\left(\frac{1}{\sqrt{x^2 + y^2 + (z - a)^2}} - \frac{1}{\sqrt{x^2 + y^2 + (z + a)^2}}\right) . $$ {#eq:cap-image}
Tại $z = 0$ hai căn thức bằng nhau, nên $V = 0$ trên toàn mặt phẳng. Ở xa điện tích, cả hai số hạng đều tiến tới không. Phía dưới mặt phẳng, trong kim loại, điện trường bằng không; ảnh chỉ là một cách để tính điện trường phía trên. @fig:cap-image-lines cho thấy các đường sức của điện tích và ảnh của nó.
:::

::: lean der:cap-image
Lean kiểm tra phép suy ra này với mọi $k$, $q$ và $a$ thực. Với điện thế @eq:cap-image, nó chỉ ra rằng $V = 0$ tại mọi điểm của mặt phẳng $z = 0$. Nó cũng chỉ ra rằng $V$ tiến tới $0$ trên mỗi đường thẳng song song với trục $z$ khi $z$ tiến tới vô cùng. Việc ảnh cho điện trường phía trên mặt phẳng không có trong Lean.
:::

::: figure fig:cap-image-lines {fig=e1-05-image-lines width=0.8 interactive=images-drag}
Các đường sức điện của một điện tích dương ở độ cao $a$ phía trên một mặt phẳng kim loại nối đất. Mọi đường đều kết thúc trên mặt phẳng, vuông góc với nó. Chúng là các đường của điện tích và ảnh của nó, được vẽ nét đứt phía dưới mặt phẳng, nơi điện trường thật bằng không.
:::

## Điện tích hưởng ứng

Điện trường ngay phía trên mặt phẳng hướng thẳng xuống, đi vào mặt phẳng. Điện tích $q$ và ảnh của nó đều cho một thành phần $kqa/(r^2 + a^2)^{3/2}$ hướng xuống tại khoảng cách $r$ tính từ chân của điện tích, nên $E = 2kqa/(r^2 + a^2)^{3/2}$ hướng vào mặt phẳng. Theo @eq:cap-surface-field, với $\hat{\mathbf{n}}$ hướng lên, mật độ điện mặt là $\sigma = -\varepsilon_0 E$:
$$ \sigma(r) = -\frac{qa}{2\pi\,(r^2 + a^2)^{3/2}} . $$ {#eq:cap-induced}
Mật độ lớn nhất ở ngay dưới điện tích và giảm theo $1/r^3$ ở xa (@fig:cap-induced). Lấy tích phân trên các vòng có bán kính $r$ và diện tích $2\pi r\,\mathrm{d}r$:
$$ \int_0^\infty \sigma\, 2\pi r\,\mathrm{d}r = -qa \int_0^\infty \frac{r\,\mathrm{d}r}{(r^2 + a^2)^{3/2}} = -qa\cdot\frac{1}{a} = -q . $$ {#eq:cap-induced-total}
Tổng điện tích hưởng ứng là $-q$, bằng [điện tích ảnh]{.idx}. Một nửa của nó nằm trong bán kính $r = \sqrt{3}\,a$ quanh chân của điện tích.

::: figure fig:cap-induced {fig=e1-05-induced width=0.8}
Mật độ điện mặt hưởng ứng của @eq:cap-induced theo khoảng cách $r$ tính từ chân của điện tích, theo đơn vị là mật độ ngay dưới điện tích, $q/(2\pi a^2)$. Đường cong nét đứt là phần điện tích hưởng ứng nằm trong bán kính $r$. Nó đạt một nửa tại $r = \sqrt{3}\,a$, nơi mật độ đã giảm còn một phần tám.
:::

## Lực tác dụng lên điện tích

Điện tích hưởng ứng kéo $q$. Phía trên mặt phẳng, điện trường là điện trường của cặp điện tích, nên lực là lực của ảnh, ở khoảng cách $2a$:
$$ F = \frac{kq^2}{(2a)^2} , $$ {#eq:cap-image-force}
hướng về phía mặt phẳng, với $q$ có dấu nào cũng vậy. Vì thế cánh cửa hút quả bóng bay, dù điện tích của quả bóng mang dấu nào.

::: example ex:cap-image-electron (Lực ảnh tác dụng lên một electron gần một kim loại)
Một electron ở cách bề mặt phẳng của một kim loại \qty{1.0}{nm}. Tìm lực tác dụng lên nó, và công cần thiết để kéo nó ra rất xa.

Với $a = \qty{1.0e-9}{m}$, @eq:cap-image-force cho $F = ke^2/(4a^2) = \qty{5.8e-11}{N}$, hướng về phía kim loại. Khi electron đi ra xa, ảnh cũng đi ra xa, nên lực tại khoảng cách $x$ là $ke^2/(4x^2)$. Công thắng lực này từ $a$ đến rất xa là
$$ W = \int_a^\infty \frac{ke^2}{4x^2}\,\mathrm{d}x = \frac{ke^2}{4a} = \qty{5.8e-20}{J} = \qty{0.36}{eV} . $$
Năng lượng cần để kéo một electron ra khỏi một kim loại, gọi là [công thoát]{.idx}, bằng \qty{4.55}{eV} đối với vonfram và \qty{4.65}{eV} đối với đồng [@michaelson1977]. Tại \qty{0.1}{nm}, cỡ kích thước của một nguyên tử, số hạng ảnh lớn gấp mười lần, \qty{3.6}{eV}. Vậy [lực ảnh]{.idx} đóng góp một phần lớn vào công thoát, nhưng mô hình một kim loại phẳng và nhẵn không còn đúng ở thang nguyên tử.
:::

::: check chk:cap-images
1. Một điện tích \qty{+5.0}{nC} ở cách \qty{2.0}{cm} phía trên một mặt phẳng kim loại nối đất. Tìm lực tác dụng lên nó.
2. Với điện tích của câu 1, tìm mật độ điện mặt tại chân của điện tích.
3. Với điện tích của câu 1, phần nào của điện tích hưởng ứng nằm trong khoảng \qty{2.0}{cm} quanh chân của điện tích?
4. Tổng điện tích hưởng ứng trên mặt phẳng do một điện tích $-q$ phía trên nó gây ra bằng bao nhiêu?
:::

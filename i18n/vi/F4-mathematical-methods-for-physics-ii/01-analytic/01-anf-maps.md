---
title: Hàm như những ánh xạ
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/01-anf-maps.md
source_hash: "2b160aed"
translator: agent
reviewed_by: ""
---

Một hàm thực $y = f(x)$ có một đồ thị: một trục cho $x$, một trục cho $y$. Một hàm phức $w = f(z)$ đưa một điểm $z = x + iy$ của một mặt phẳng tới một điểm $w = u + iv$ của một mặt phẳng, và đồ thị của nó sẽ cần bốn trục. Vì vậy mục này vẽ nó theo cách khác. Lấy một lưới trong mặt phẳng $z$, áp dụng $f$ cho mọi điểm, và vẽ nơi lưới rơi xuống trong mặt phẳng $w$. Hai hình đặt cạnh nhau là một ánh xạ, và từ chúng bạn có thể đọc ra $f$ làm gì với độ dài, góc và hình dạng.

## Một lưới và ảnh của nó

Bắt đầu với $w = z^2$. Với $z = x + iy$,
$$ w = (x + iy)^2 = x^2 - y^2 + 2ixy , \qquad u = x^2 - y^2 , \quad v = 2xy . $$ {#eq:anf-square-parts}
Một hàm phức là một cặp hàm thực $u(x, y)$ và $v(x, y)$ của hai biến, và ánh xạ cho thấy cả hai cùng một lúc. @fig:anf-square-map vẽ các đường lưới của góc phần tư thứ nhất và ảnh của chúng.

::: figure fig:anf-square-map {fig=f4-01-square-map width=1 interactive=map-grid}
Ánh xạ $w = z^2$. (a) Các đường $x = 0{,}25$ tới $1{,}5$ và $y = 0{,}25$ tới $1{,}5$ theo các bước $0{,}25$, đường $x = 1$ có màu nhấn, một hình vuông nhỏ cạnh $0{,}1$ có tâm tại $z_0 = 1 + 0{,}5i$ (tô bóng) và tia ở góc $30^\circ$ (nét đứt). (b) Ảnh của chúng. Mỗi đường lưới đi tới một parabol, hình vuông đi tới một hình gần vuông nhỏ tại $z_0^2 = 0{,}75 + i$, và tia ở góc $30^\circ$ đi tới tia ở góc $60^\circ$. Trong hình động, các thanh trượt đặt ánh xạ ($z^2$, $1/z$ hoặc $e^z$) và tâm của hình vuông nhỏ.
:::

Một đường thẳng đứng $x = c$ là tập các điểm $c + iy$. Ảnh của nó có $u = c^2 - y^2$ và $v = 2cy$, nên $y = v/(2c)$ và
$$ u = c^2 - \frac{v^2}{4c^2} , $$
một parabol mở sang trái với đỉnh tại $w = c^2$. Tương tự, đường $y = c$ đi tới parabol $u = v^2/(4c^2) - c^2$, mở sang phải. Hai họ parabol cắt nhau, như hai họ đường lưới, và trong hình chúng có vẻ cắt nhau theo góc vuông. Mục sau chỉ ra vì sao.

Các tia qua gốc tọa độ biến đổi theo cách đơn giản hơn. Ở dạng cực $z = re^{i\theta}$ và $z^2 = r^2 e^{2i\theta}$: phép bình phương nhân đôi góc và bình phương khoảng cách. Tia ở góc $30^\circ$ đi tới tia ở góc $60^\circ$, góc phần tư thứ nhất đi tới nửa mặt phẳng trên, và góc $90^\circ$ giữa hai trục tại gốc tọa độ trở thành $180^\circ$. Tại gốc tọa độ, và chỉ ở đó, ánh xạ không giữ nguyên các góc.

::: example ex:anf-square-line (Ảnh của một đường thẳng qua phép bình phương)
Tìm ảnh của đường thẳng $x = 1$ qua $w = z^2$, câu hỏi của @fig:anf-predict. Nó cắt trục ảo của mặt phẳng $w$ ở đâu?

*Ước lượng.* Điểm $1$ nằm yên tại $1$. Ở xa phía trên trên đường thẳng, $z \approx iy$ và $z^2 \approx -y^2$: ảnh chạy xa về bên trái. Vậy nó là một đường cong đi từ bên trái, qua $1$ và trở lại bên trái, chứ không phải một đường thẳng.

*Lời giải.* Trên đường thẳng, $z = 1 + iy$ và $w = 1 - y^2 + 2iy$, nên $u = 1 - y^2$ và $v = 2y$. Đặt $y = v/2$ vào phương trình thứ nhất: $u = 1 - v^2/4$. Đây là parabol với $c = 1$ ở trên, có đỉnh tại $w = 1$. Nó cắt trục ảo khi $u = 0$, tại $v = \pm 2$: các điểm $w = 2i$ và $w = -2i$, ảnh của $z = 1 + i$ và $z = 1 - i$.

*Kiểm tra.* Điểm $z = 1 + 2i$ cho $w = (1 + 2i)^2 = 1 + 4i - 4 = -3 + 4i$, và công thức cho $u = 1 - 16/4 = -3$ tại $v = 4$, như nhau. Độ lớn cũng khớp: $|z|^2 = 5 = |{-3} + 4i|$.
:::

## Phép nghịch đảo: đường thẳng thành đường tròn

Ánh xạ $w = 1/z$ đưa một điểm ở khoảng cách $r$ tới khoảng cách $1/r$, và góc $\theta$ của nó tới $-\theta$. Các điểm gần $0$ đi ra xa, và các điểm ở xa đi lại gần $0$. Với $z = 1/w$,
$$ x = \operatorname{Re} \frac{1}{w} = \frac{u}{u^2 + v^2} . $$
Đường thẳng $x = c$, với $c \ne 0$, đi tới các điểm có $u^2 + v^2 = u/c$. Đưa về bình phương đủ:
$$ \Bigl(u - \frac{1}{2c}\Bigr)^2 + v^2 = \frac{1}{4c^2} , $$ {#eq:anf-inverse-circle}
một đường tròn có tâm tại $1/(2c)$ và bán kính $1/(2c)$, đi qua $0$. Tương tự, đường thẳng $y = c$ đi tới đường tròn có tâm $-i/(2c)$ và cùng bán kính. Cả hai đầu của đường thẳng đều ở xa gốc tọa độ, nên cả hai đi tới điểm $0$, và đường thẳng khép lại thành một đường tròn (@fig:anf-inverse-map).

::: figure fig:anf-inverse-map {fig=f4-01-inverse-map width=1}
Ánh xạ $w = 1/z$. (a) Các đường $x = 0{,}5$, $1$ và $2$ (màu nhấn) và $y = 0{,}5$, $1$ và $2$ (màu mực), và điểm $1 + i$. (b) Ảnh của chúng: các đường tròn qua $0$, với tâm $1/(2c)$ trên trục thực và $-i/(2c)$ trên trục ảo. Điểm $1 + i$ đi tới $\tfrac{1}{2}(1 - i)$, nơi hai đường tròn của $c = 1$ cắt nhau.
:::

Lưới các hình vuông trở thành một lưới các đường tròn, với các đường tròn lớn đến từ các đường thẳng gần các trục. Hai đường tròn trong hình vẫn cắt nhau theo góc vuông, như các đường thẳng: đường tròn của $x = 1$ có tâm tại $\tfrac{1}{2}$, đường tròn của $y = 1$ có tâm tại $-\tfrac{1}{2}i$, và tại giao điểm $\tfrac{1}{2}(1 - i)$ của chúng hai bán kính chỉ theo $-\tfrac{1}{2}i$ và $\tfrac{1}{2}$, vuông góc với nhau.

## Hàm mũ

Với $w = e^z$, công thức Euler của F3 tách ánh xạ thành hai phần:
$$ e^{x + iy} = e^x e^{iy} = e^x (\cos y + i \sin y) . $$
Phần thực $x$ của $z$ quy định độ lớn $|w| = e^x$, và phần ảo $y$ quy định góc của $w$. Một đường thẳng đứng $x = c$ đi tới đường tròn bán kính $e^c$, và một đường nằm ngang $y = c$ đi tới tia ở góc $c$ (@fig:anf-exp-map). Ánh xạ biến một lưới các hình chữ nhật thành một lưới các đường tròn và các tia, lưới cực của F3.

::: figure fig:anf-exp-map {fig=f4-01-exp-map width=1}
Ánh xạ $w = e^z$. (a) Dải $-\pi < y \le \pi$ (các mép nét đứt), với các đường $x = -1$, $-0{,}5$, $0$, $0{,}5$ và $1$ ($x = 0$ có màu nhấn) và $y = k\pi/4$ với $k = -3$ tới $3$. (b) Ảnh của chúng: đường $x = c$ đi tới đường tròn bán kính $e^c$, từ $0{,}368$ tới $2{,}718$, và đường $y = c$ đi tới tia ở góc $c$. Cả hai mép của dải đi tới nửa trục thực âm (nét đứt), và đường $x = 0$ đi tới đường tròn đơn vị.
:::

Vì $e^{iy}$ lặp lại khi $y$ tăng thêm $2\pi$, ánh xạ cũng vậy: $e^{z + 2\pi i} = e^z$. Dải $-\pi < y \le \pi$ trong hình đủ để đạt tới mọi điểm của mặt phẳng $w$ trừ $0$, mỗi điểm một lần. Dải phía trên nó lại phủ mặt phẳng một lần nữa, và mỗi dải cao $2\pi$ cũng vậy. Ánh xạ là nhiều đối một, và đây là nơi rắc rối của phần sau bắt đầu.

## Hàm lôgarit và lát cắt của nó

Hàm lôgarit phải đảo ngược hàm mũ: $\ln z$ là một số $w$ với $e^w = z$. Với $z = re^{i\theta}$, số $w = \ln r + i\theta$ thỏa mãn, và $\ln r + i(\theta + 2\pi k)$ với mọi số nguyên $k$ cũng thỏa mãn, vì hàm mũ không phân biệt được chúng. Vậy
$$ \ln z = \ln |z| + i(\theta + 2\pi k) , \qquad k = 0, \pm 1, \pm 2, \cdots $$ {#eq:anf-log}
có nhiều giá trị. Để có một hàm một giá trị, hãy chọn góc trong khoảng $-\pi < \theta \le \pi$. Đây là *giá trị chính* của hàm lôgarit (math3:N5), và trong cuốn sách này $\ln z$ có nghĩa là giá trị đó trừ khi văn bản nói khác. Nó là hàm ngược của $e^z$ trên dải của @fig:anf-exp-map.

Cái giá là một bước nhảy. Đi quanh đường tròn đơn vị từ $z = 1$ ngược chiều kim đồng hồ. Góc tăng từ $0$, và $\operatorname{Im} \ln z$ tăng theo, tới $\pi$ tại $z = -1$. Thêm một bước nữa, góc gần $-\pi$, và $\operatorname{Im} \ln z$ đã tụt xuống $2\pi$ (@fig:anf-log-cut). Đường nơi bước nhảy xảy ra, ở đây là nửa trục thực âm, là *lát cắt* (math3:N5). Việc chọn lát cắt là tự do: khoảng $0 \le \theta < 2\pi$ sẽ đặt nó dọc nửa trục thực dương. Điều không tự do là điểm $z = 0$, quanh nó mọi vòng đi khép kín cộng thêm $2\pi$ vào góc. Không lát cắt nào tránh được nó, và nó được gọi là một *điểm rẽ nhánh*.

::: figure fig:anf-log-cut {fig=f4-01-log-cut width=1}
Lôgarit chính. (a) Lát cắt dọc nửa trục thực âm (màu nhấn) và vòng đi quanh đường tròn đơn vị từ $z = 1$ (mũi tên). Hai điểm sát phía trên và sát phía dưới lát cắt tại $-1$, vẽ tách ra cho rõ, có $\operatorname{Im} \ln z \approx \pi$ và $\approx -\pi$. (b) $\operatorname{Im} \ln z$ trên vòng đi theo góc $t$ đã đi: nó bằng $t$ cho tới $\pi$ và bằng $t - 2\pi$ sau đó, một bước nhảy $2\pi$ tại lát cắt, trong khi $\operatorname{Re} \ln z = 0$ trên cả vòng đi.
:::

::: example ex:anf-log-jump (Hai phía của lát cắt)
Tính $\ln(-1 + i)$, $\ln(-1 + 0{,}01i)$ và $\ln(-1 - 0{,}01i)$, các giá trị chính. Bước nhảy giữa hai giá trị cuối lớn bao nhiêu?

*Ước lượng.* Điểm $-1 + i$ ở khoảng cách $\sqrt{2}$ và góc $135^\circ$, nên lôgarit của nó gần $0{,}35 + 2{,}36i$. Hai điểm kia gần $-1$, ở các góc gần $\pm 180^\circ$, nên bước nhảy gần $2\pi$.

*Lời giải.* Với $-1 + i$: $\ln|z| = \ln\sqrt{2} = 0{,}346574$ và $\theta = 3\pi/4 = 2{,}356194$, nên $\ln(-1 + i) = 0{,}346574 + 2{,}356194i$. Với $-1 + 0{,}01i$: $|z|^2 = 1{,}0001$, nên $\ln|z| = \tfrac{1}{2}\ln 1{,}0001 = 0{,}0000499975$; góc là $\pi - \arctan 0{,}01 = 3{,}141593 - 0{,}010000 = 3{,}131593$. Vậy $\ln(-1 + 0{,}01i) = 0{,}0000499975 + 3{,}131593i$. Với $-1 - 0{,}01i$ độ lớn như vậy và góc là $-3{,}131593$, vì góc chính nằm trong $(-\pi, \pi]$. Bước nhảy của phần ảo là $6{,}263186$, thiếu so với $2\pi = 6{,}283185$ một lượng bằng hai lần $\arctan 0{,}01$, và nó tiến tới $2\pi$ khi hai điểm tiến sát lát cắt.

*Kiểm tra.* Đảo ngược lôgarit: $e^{0{,}346574}(\cos 2{,}356194 + i \sin 2{,}356194) = 1{,}414214 \times (-0{,}707107 + 0{,}707107i) = -1 + i$.
:::

## Căn bậc hai và điểm rẽ nhánh

Căn bậc hai có cùng rắc rối ở dạng nhẹ hơn. Với $z = re^{i\theta}$, cả $\sqrt{r}\,e^{i\theta/2}$ và số đối của nó bình phương lên đều bằng $z$. *Giá trị chính* lấy $-\pi < \theta \le \pi$, để $\sqrt{z}$ có phần thực dương, hoặc nằm trên nửa trục ảo dương; ví dụ $\sqrt{-4} = 2i$ và $\sqrt{3 + 4i} = 2 + i$. Lát cắt của nó lại là nửa trục thực âm.

Theo dõi căn trên vòng đi quanh đường tròn đơn vị, lần này để nó thay đổi trơn thay vì giữ theo giá trị chính. Sau góc $t$, căn là $e^{it/2}$. Sau một vòng, $t = 2\pi$, căn đã tới $e^{i\pi} = -1$, chứ không trở về $1$. Vòng thứ hai đưa nó trở về (@fig:anf-sqrt-branches). Hai giá trị $\pm\sqrt{z}$ là hai *nhánh* của căn, và một vòng đi quanh điểm rẽ nhánh $0$ đổi chỗ chúng.

::: figure fig:anf-sqrt-branches {fig=f4-01-sqrt-branches width=0.8}
Một vòng đi quanh gốc tọa độ đưa căn bậc hai sang nhánh kia của nó. (a) Vòng đi quanh đường tròn đơn vị từ $z = 1$ (mũi tên) và lát cắt của căn chính (màu nhấn). (b) Căn thay đổi trơn trên vòng đi, $w = e^{it/2}$: vòng thứ nhất (màu nhấn) đưa nó từ $1$ qua $i$ tới $-1$, và vòng thứ hai (nét đứt) đưa nó trở về qua $-i$. Căn chính nằm trong nửa mặt phẳng phải được tô bóng; căn trơn rời nửa mặt phẳng đó tại $i$, nơi vòng đi cắt lát cắt.
:::

Trong vật lí, lát cắt là một lựa chọn về cách ghi chép, còn điểm rẽ nhánh là phần có nội dung. Mép của một tấm tích điện, đầu của một vết nứt và góc của một kênh dẫn đều có các thế với một lũy thừa như $\sqrt{z}$ ở gần chúng, và điểm rẽ nhánh nằm trên mép (@fig:anf-opening). Thế của tấm gần mép của nó bằng $\operatorname{Re}\sqrt{z}$ nhân một hằng số; độ dốc của nó, và cùng với nó là **điện trường ở mép**, tăng theo $1/\sqrt{s}$ ở khoảng cách $s$ tới mép.

::: check chk:anf-maps
1. Tìm ảnh của đường thẳng $y = 1$ qua $w = z^2$, và điểm nó cắt trục thực của mặt phẳng $w$.
2. Qua $w = 1/z$, ảnh của đường tròn $|z| = 2$ là gì, và ảnh của điểm $2i$ là gì?
3. Tính $e^{\ln 2 + i\pi/2}$.
4. Cho giá trị chính của $\ln(-e)$ và của $\sqrt{-9}$.
5. Một vòng đi quay hai lần quanh gốc tọa độ. Hàm $\ln z$ trơn thay đổi bao nhiêu trên đó, và hàm $\sqrt{z}$ trơn kết thúc ở đâu nếu nó bắt đầu tại $1$?
:::

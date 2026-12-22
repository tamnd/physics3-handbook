---
title: Cực điểm và thặng dư
source: content/F4-mathematical-methods-for-physics-ii/02-contour/03-ctr-laurent.md
source_hash: "79deba80"
translator: agent
reviewed_by: ""
---

Gần một điểm mà tại đó một hàm tiến ra vô cùng, một chuỗi Taylor không thể mô tả nó, vì mọi lũy thừa $z^n$ với $n \ge 0$ đều hữu hạn. Một chuỗi có cả các lũy thừa âm thì có thể. Mục này viết các chuỗi như vậy, phân loại các điểm mà tại đó một hàm hỏng thành các cực điểm theo từng cấp, và tìm một hệ số duy nhất mà một tích phân kín giữ lại, thặng dư.

## Chuỗi Laurent

Lấy $f(z) = 1/\bigl(z(z - 2)\bigr)$, hàm hỏng tại $0$ và tại $2$. Với $0 < |z| < 2$, viết $1/(z - 2) = -\tfrac{1}{2}/(1 - z/2)$ và khai triển thừa số cuối thành một chuỗi cấp số nhân theo $z/2$:
$$ f(z) = -\frac{1}{2z}\Bigl(1 + \frac{z}{2} + \frac{z^2}{4} + \cdots\Bigr) = -\frac{1}{2z} - \frac{1}{4} - \frac{z}{8} - \frac{z^2}{16} - \cdots . $$
Với $|z| > 2$ chuỗi cấp số nhân theo $z/2$ phân kì, nhưng chuỗi theo $2/z$ hội tụ: $1/(z - 2) = (1/z)/(1 - 2/z)$, và
$$ f(z) = \frac{1}{z^2}\Bigl(1 + \frac{2}{z} + \frac{4}{z^2} + \cdots\Bigr) = \frac{1}{z^2} + \frac{2}{z^3} + \frac{4}{z^4} + \cdots . $$
Cùng một hàm có hai chuỗi khác nhau trong hai vành khuyên quanh $0$, được phân chia bởi đường tròn $|z| = 2$ đi qua điểm thứ hai mà tại đó $f$ hỏng (@fig:ctr-laurent-rings).

Tổng quát, một hàm giải tích trong một vành khuyên $r_1 < |z - z_0| < r_2$ có ở đó một chuỗi duy nhất theo các lũy thừa của $z - z_0$, dương và âm,
$$ f(z) = \sum_{n = -\infty}^{\infty} a_n (z - z_0)^n , \qquad a_n = \frac{1}{2\pi i}\oint\frac{f(z)}{(z - z_0)^{n + 1}}\,\mathrm{d}z , $$ {#eq:ctr-laurent}
với tích phân lấy một vòng quanh một đường tròn bất kì quanh $z_0$ nằm trong vành khuyên. Đây là *chuỗi Laurent* của $f$ trong vành khuyên (math3:N5). Các hệ số đến từ cùng các tích phân như các đạo hàm trong @eq:ctr-derivatives; khi $f$ giải tích trong toàn bộ đĩa, các lũy thừa âm biến mất và chuỗi là chuỗi Taylor.

::: figure fig:ctr-laurent-rings {fig=f4-02-laurent-rings width=1}
Hai chuỗi Laurent của $1/\bigl(z(z - 2)\bigr)$. (a) Các điểm $0$ và $2$ mà tại đó hàm hỏng (chấm), vành khuyên trong $0 < |z| < 2$ (tô bóng) và vành khuyên ngoài $|z| > 2$, được phân chia bởi đường tròn $|z| = 2$ (nét đứt). (b) Hàm trên trục thực (màu mực) và tổng của 2, 4 và 8 số hạng đầu của chuỗi trong với $0 < x < 2$ và của chuỗi ngoài với $x > 2$ (màu nhấn, nét đứt); các tổng tiến sát tới hàm trong mỗi vành khuyên và hỏng gần $x = 2$.
:::

## Cực điểm và cấp của chúng

Nếu chuỗi Laurent quanh $z_0$, trong một vành khuyên $0 < |z - z_0| < r$, chỉ có hữu hạn lũy thừa âm, thì lũy thừa thấp nhất $(z - z_0)^{-p}$ xác định cấp: $z_0$ là một *cực điểm cấp* $p$, một cực điểm đơn khi $p = 1$ và một cực điểm kép khi $p = 2$. Gần cực điểm, lũy thừa thấp nhất chiếm ưu thế (@fig:ctr-poles), và $|f| \approx |a_{-p}|/s^p$ tại khoảng cách nhỏ $s$ tới nó. Điểm $0$ là một cực điểm đơn của $1/\bigl(z(z - 2)\bigr)$, với $a_{-1} = -\tfrac{1}{2}$, và điểm $2$ cũng vậy. Một chuỗi có vô hạn lũy thừa âm đánh dấu một *điểm bất thường cốt yếu*, như tại $0$ với $e^{1/z} = 1 + 1/z + 1/(2z^2) + \cdots$, gần đó hàm tiến sát tùy ý tới mọi giá trị phức.

::: figure fig:ctr-poles {fig=f4-02-poles width=1}
Cực điểm đơn và cực điểm kép. (a) Các đường mức $|f| = 0{,}5$, $1$, $2$ và $4$ của $f = 1/(z^2 + 1)$, quanh các cực điểm đơn của nó tại $\pm i$ (chấm). Các mức $2$ và $4$ khép kín quanh mỗi cực điểm, mức $1$ là một hình số tám đi qua $0$, và mức $0{,}5$, xa hơn, là một hình bầu dục bao quanh cả hai. (b) $|f|$ theo khoảng cách $s$ tới cực điểm tại $i$, dọc theo trục ảo hướng lên, trên thang logarit, với $1/(z^2 + 1)$ (màu mực) và với $1/(z^2 + 1)^2$ (màu nhấn). Gần cực điểm các đồ thị là các đường thẳng với hệ số góc $-1$ và $-2$, cấp của cực điểm.
:::

## Thặng dư

Lấy tích phân chuỗi Laurent một vòng quanh một đường tròn nhỏ quanh $z_0$, từng số hạng một. Theo @eq:ctr-one-over-z mọi lũy thừa cho không, trừ $(z - z_0)^{-1}$, cho $2\pi i$. Vậy
$$ \oint f(z)\,\mathrm{d}z = 2\pi i\,a_{-1} , \qquad \operatorname{Res}_{z_0} f = a_{-1} . $$ {#eq:ctr-residue}
Hệ số $a_{-1}$ là *thặng dư* của $f$ tại $z_0$, con số duy nhất của chuỗi mà một tích phân kín giữ lại. Nó không phải giá trị của $f$ tại $z_0$, giá trị không tồn tại. Ba quy tắc tìm nó mà không cần cả chuỗi:

- tại một cực điểm đơn, $\operatorname{Res}_{z_0} f = \lim_{z \to z_0}(z - z_0)\,f(z)$;
- nếu $f = g/h$ với $g(z_0) \ne 0$, $h(z_0) = 0$ và $h'(z_0) \ne 0$, cực điểm là đơn và $\operatorname{Res}_{z_0} f = g(z_0)/h'(z_0)$;
- tại một cực điểm cấp $p$,
$$ \operatorname{Res}_{z_0} f = \frac{1}{(p - 1)!}\,\lim_{z \to z_0}\frac{\mathrm{d}^{p - 1}}{\mathrm{d}z^{p - 1}}\Bigl((z - z_0)^p f(z)\Bigr) . $$ {#eq:ctr-residue-order}

Quy tắc thứ nhất suy ra từ chuỗi: $(z - z_0)f = a_{-1} + a_0(z - z_0) + \cdots$. Quy tắc thứ hai suy ra từ quy tắc thứ nhất, vì $h(z)/(z - z_0) \to h'(z_0)$. Quy tắc thứ ba nhân chuỗi với $(z - z_0)^p$, việc này chuyển $a_{-1}$ tới lũy thừa $p - 1$, nơi $p - 1$ lần lấy đạo hàm tách được nó ra. Thặng dư của $1/\bigl(z(z - 2)\bigr)$ tại $0$ là $1/(0 - 2) = -\tfrac{1}{2}$ theo quy tắc thứ nhất, như chuỗi trong đã cho thấy, và tại $2$ nó là $1/2$. Chuỗi ngoài không có lũy thừa $1/z$, nên tích phân quanh đường tròn $|z| = 3$ bằng không: đường tròn bao cả hai cực điểm, và các thặng dư của chúng triệt tiêu nhau.

::: example ex:ctr-residues (Thặng dư của hai hàm)
Tìm thặng dư của $1/(z^2 + 1)$ và của $e^{iz}/(z^2 + a^2)$, với $a > 0$, tại mỗi cực điểm của chúng. Cho các con số với $a = 1$.

*Ước lượng.* Gần $i$, $z^2 + 1 = (z - i)(z + i) \approx 2i(z - i)$, nên $1/(z^2 + 1) \approx (1/2i)/(z - i)$: một cực điểm đơn với thặng dư $1/(2i) = -i/2$. Gần $ia$, $e^{iz} \approx e^{i \cdot ia} = e^{-a}$, nên thặng dư thứ hai sẽ gần $e^{-a}/(2ia)$.

*Lời giải.* Cả hai hàm có dạng $g/h$ với $h = z^2 + a^2$, $h' = 2z$, và các cực điểm đơn tại $\pm ia$. Với $1/(z^2 + 1)$, $g = 1$: thặng dư tại $i$ là $1/(2i) = -0{,}5i$, và tại $-i$ là $1/(-2i) = 0{,}5i$. Với $e^{iz}/(z^2 + a^2)$, $g = e^{iz}$:
$$ \operatorname{Res}_{ia} = \frac{e^{i \cdot ia}}{2ia} = -\frac{i\,e^{-a}}{2a} , \qquad \operatorname{Res}_{-ia} = \frac{e^{i \cdot (-ia)}}{-2ia} = \frac{i\,e^{a}}{2a} . $$
Với $a = 1$ chúng là $-0{,}183940i$ và $1{,}359141i$. Thừa số $e^{iz}$ nhỏ ở nửa mặt phẳng trên và lớn ở nửa mặt phẳng dưới, điều này làm hai thặng dư khác nhau nhiều như vậy.

*Kiểm tra.* Theo @eq:ctr-residue, tích phân của $e^{iz}/(z^2 + 1)$ một vòng quanh đường tròn bán kính $0{,}5$ quanh $i$ là $2\pi i \times (-0{,}183940i) = \pi/e = 1{,}155727$. Cộng số trên 2000 bước bằng nhau của đường tròn, @eq:ctr-path-integral cũng cho $1{,}155727$. Với $1/(z^2 + 1)$ hai thặng dư cộng lại bằng không, và tích phân quanh một đường tròn lớn cũng vậy, nơi $f \approx 1/z^2$.
:::

::: check chk:ctr-laurent
1. Viết ba số hạng đầu của chuỗi Laurent của $e^z/z^2$ quanh $0$, và cho thặng dư.
2. Tìm thặng dư của $z/(z^2 - 4)$ tại $z = 2$.
3. Tìm thặng dư của $1/(z - 1)^2$ tại $z = 1$.
4. Hàm $1/(z\sin z)$ có một cực điểm kép tại $0$. Tìm thặng dư của nó tại đó.
:::

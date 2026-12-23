---
title: Tích phân dọc theo đường đi
source: content/F4-mathematical-methods-for-physics-ii/02-contour/01-ctr-paths.md
source_hash: "9e682a69"
translator: agent
reviewed_by: ""
---

F3, Chương 7 cộng công của một lực dọc theo một đường đi: các bước nhỏ, mỗi bước nhân với lực dọc theo nó. Tích phân của một hàm phức dọc theo một đường đi trong mặt phẳng là cùng một loại tổng, với các bước phức $\mathrm{d}z$ nhân với các giá trị phức $f(z)$. Mục này tính các tích phân như vậy, tìm được rằng quanh một đường tròn có tâm ở gốc tọa độ $1/z$ cho $2\pi i$ và mọi lũy thừa khác cho không, và suy ra định lí Cauchy: quanh một đường đi kín tích phân của một hàm giải tích bằng không.

## Tích phân dọc theo một đường đi

Một đường đi $C$ từ $a$ tới $b$ là một điểm chuyển động $z(t)$, với $t$ từ $t_0$ tới $t_1$. Chia nó thành các bước nhỏ $\Delta z_k = z_{k+1} - z_k$ và cộng các $f(z_k)\,\Delta z_k$. Khi các bước co lại, tổng tiến tới tích phân dọc theo đường đi,
$$ \int_C f(z)\,\mathrm{d}z = \int_{t_0}^{t_1} f\bigl(z(t)\bigr)\,z'(t)\,\mathrm{d}t , $$ {#eq:ctr-path-integral}
một tích phân thông thường theo $t$ của một hàm phức, mà bạn tính bằng phần thực của nó cộng $i$ nhân phần ảo của nó. Với $f = u + iv$ và $\mathrm{d}z = \mathrm{d}x + i\,\mathrm{d}y$, tích tách thành hai tích phân đường thực thuộc loại của F3, Chương 7:
$$ \int_C f\,\mathrm{d}z = \int_C (u\,\mathrm{d}x - v\,\mathrm{d}y) + i\int_C (v\,\mathrm{d}x + u\,\mathrm{d}y) . $$ {#eq:ctr-two-line-integrals}

Lấy hai đường đi từ $0$ tới $1 + i$ (@fig:ctr-paths): đường thẳng $z = (1 + i)t$, và đường gấp khúc dọc trục thực tới $1$ rồi đi lên tới $1 + i$. Với $f = z$ đường thẳng cho $\int_0^1 (1 + i)t\,(1 + i)\,\mathrm{d}t = (1 + i)^2/2 = i$. Đường gấp khúc cho $\int_0^1 x\,\mathrm{d}x = \tfrac{1}{2}$ trên đoạn thứ nhất, nơi $z = x$, và $\int_0^1 (1 + iy)\,i\,\mathrm{d}y = i - \tfrac{1}{2}$ trên đoạn thứ hai, nơi $z = 1 + iy$: tổng lại là $i$. Với số phức liên hợp $f = \bar{z}$ đường thẳng cho $\int_0^1 (1 - i)t\,(1 + i)\,\mathrm{d}t = 1$, và đường gấp khúc cho $\tfrac{1}{2} + \int_0^1 (1 - iy)\,i\,\mathrm{d}y = \tfrac{1}{2} + i + \tfrac{1}{2} = 1 + i$. Hai đường đi cho cùng kết quả với $z$ và khác nhau với $\bar{z}$.

::: figure fig:ctr-paths {fig=f4-02-paths width=0.8}
Hai đường đi và bốn tích phân. (a) Đường thẳng từ $0$ tới $1 + i$ (màu nhấn) và đường gấp khúc qua $1$ (màu mực). (b) Tích phân từ $0$ tới điểm chuyển động, với mỗi đường đi theo màu của nó, trong mặt phẳng các giá trị của nó: nét liền với $f = z$ và nét đứt với $f = \bar{z}$. Với $f = z$ cả hai đường đi kết thúc tại $i$; đường thẳng leo dọc trục ảo, còn đường gấp khúc trước hết chạy ra tới $\tfrac{1}{2}$. Với $f = \bar{z}$ đường thẳng kết thúc tại $1$ và đường gấp khúc tại $1 + i$.
:::

Sự khác nhau này chính là sự khác nhau giữa hai loại trường lực trong F3, Chương 7. Hàm $z$ có một nguyên hàm, $F = z^2/2$ với $F' = z$, và theo quy tắc dây chuyền $\mathrm{d}F\bigl(z(t)\bigr)/\mathrm{d}t = f\bigl(z(t)\bigr)\,z'(t)$. Vậy mỗi khi $F' = f$ trong một miền chứa đường đi,
$$ \int_C f(z)\,\mathrm{d}z = F(b) - F(a) , $$ {#eq:ctr-antiderivative}
dù đường đi là gì. Đây là quy tắc của một trường có thế. Hàm liên hợp không giải tích ở đâu cả (@sec:anf-derivative), nó không có nguyên hàm, và tích phân của nó phụ thuộc vào đường đi.

## Một đường tròn quanh gốc tọa độ

Trên đường tròn $z = re^{it}$ bước là $\mathrm{d}z = ire^{it}\,\mathrm{d}t$, và với một số nguyên $n$
$$ \oint z^n\,\mathrm{d}z = ir^{n + 1}\int_0^{2\pi} e^{i(n + 1)t}\,\mathrm{d}t . $$
Vòng tròn trên dấu tích phân đánh dấu một đường đi kín, được đi một vòng ngược chiều kim đồng hồ. Với $n \ne -1$ hàm dưới dấu tích phân quay quanh đường tròn đơn vị $n + 1$ lần và tích phân bằng không. Với $n = -1$ hàm dưới dấu tích phân bằng $1$, và
$$ \oint_{|z| = r} \frac{\mathrm{d}z}{z} = 2\pi i $$ {#eq:ctr-one-over-z}
với mọi bán kính $r$. Lí do là hàm lôgarit của Chương 1. Hàm $1/z$ là đạo hàm của $\ln z$, nên tích phân dọc theo một đường đi là độ biến thiên của $\ln z = \ln|z| + i\theta$ dọc theo nó. Quanh một đường đi kín $\ln|z|$ trở về giá trị ban đầu, nhưng góc $\theta$ tăng thêm $2\pi$ với mỗi vòng quanh $0$. Hàm lôgarit không có một giá trị duy nhất trên một đường đi quanh $0$ (@sec:anf-maps), nên @eq:ctr-antiderivative không áp dụng được. Với $n \ne -1$ nguyên hàm $z^{n + 1}/(n + 1)$ có một giá trị duy nhất ở mọi nơi, và tích phân kín bằng không theo @eq:ctr-antiderivative.

Tích phân này có một ý nghĩa đối với các dòng chảy của @sec:anf-flows. Với thế phức $\Phi$ của một dòng chảy, $\Phi' = v_x - iv_y$, và
$$ \Phi'\,\mathrm{d}z = (v_x\,\mathrm{d}x + v_y\,\mathrm{d}y) + i\,(v_x\,\mathrm{d}y - v_y\,\mathrm{d}x) . $$
Với một đường đi ngược chiều kim đồng hồ, phần thực cộng vận tốc dọc theo đường đi và phần ảo cộng vận tốc cắt ngang nó, hướng ra ngoài. Vậy $\oint\Phi'\,\mathrm{d}z = \Gamma + iQ$, với lưu số $\Gamma$ và thông lượng $Q$ ra khỏi đường đi. Với xoáy $\Phi = -(i\Gamma/2\pi)\ln z$, @eq:ctr-one-over-z cho $\oint\Phi'\,\mathrm{d}z = -(i\Gamma/2\pi)\,2\pi i = \Gamma$; với nguồn $(m/2\pi)\ln z$ nó cho $im$, thể tích $m$ chảy ra trong một đơn vị thời gian và một đơn vị chiều sâu.

::: example ex:ctr-square (Tích phân của 1/z quanh một hình vuông)
Tính $\oint\mathrm{d}z/z$ một vòng ngược chiều kim đồng hồ quanh hình vuông có các đỉnh $\pm 1 \pm i$, câu hỏi thứ nhất của @fig:ctr-predict.

*Ước lượng.* Tích phân là độ biến thiên của $\ln|z| + i\theta$ quanh đường đi. Khi trở về điểm đầu, $\ln|z|$ vẫn như cũ, còn $\theta$ đã tăng thêm $2\pi$ như trên đường tròn. Độ dài của đường đi không nên có ảnh hưởng: hãy chờ đợi $2\pi i$.

*Lời giải.* Trên cạnh phải $z = 1 + iy$, $y$ từ $-1$ tới $1$, và $\mathrm{d}z = i\,\mathrm{d}y$:
$$ \int_{-1}^{1}\frac{i\,\mathrm{d}y}{1 + iy} = \int_{-1}^{1}\frac{i(1 - iy)}{1 + y^2}\,\mathrm{d}y = \int_{-1}^{1}\frac{y\,\mathrm{d}y}{1 + y^2} + i\int_{-1}^{1}\frac{\mathrm{d}y}{1 + y^2} = 0 + 2i\arctan 1 = \frac{i\pi}{2} . $$
Nhân $z$ với $i$ quay hình vuông đi $90^\circ$ và đưa cạnh phải tới cạnh trên, được đi từ $1 + i$ tới $-1 + i$, và nó giữ nguyên $\mathrm{d}z/z$. Vậy mỗi cạnh trong bốn cạnh cho $i\pi/2 = 1{,}570796i$, và tổng là $2\pi i = 6{,}283185i$, giá trị của đường tròn.

*Kiểm tra.* Phần thực của mỗi cạnh bằng không vì $y/(1 + y^2)$ là hàm lẻ: $|z| = \sqrt{2}$ ở cả hai đầu của cạnh. Phần ảo của một cạnh là góc mà $z$ quay được dọc theo nó, từ $-45^\circ$ tới $45^\circ$, một phần tư vòng. Hình (b) của @fig:ctr-circle-square cho thấy góc tích lũy dọc theo đường tròn và dọc theo hình vuông: cả hai đều đạt $2\pi$.
:::

::: figure fig:ctr-circle-square {fig=f4-02-circle-square width=1 interactive=path-pole}
Quanh điểm $0$ và đi ngang qua nó. (a) Đường tròn đơn vị, hình vuông có các đỉnh $\pm 1 \pm i$ (màu nhấn) và hình vuông có các đỉnh $2 \pm i$, $4 \pm i$ (nét đứt), mỗi đường được đi ngược chiều kim đồng hồ. (b) Phần ảo của $\int\mathrm{d}z/z$ từ điểm đầu tới điểm chuyển động, tức góc đã quay, theo tỉ số $\ell/L$ của độ dài đường đi đã đi được. Đường tròn leo đều tới $2\pi$; hình vuông quanh $0$ thêm $\pi/2$ trên mỗi cạnh, với tốc độ gần như vậy, và cũng kết thúc tại $2\pi$; còn hình vuông đi ngang qua $0$ (nét đứt) lên rồi xuống và kết thúc tại $0$. Trong hình động, các thanh trượt đặt tâm hình vuông: tích phân bằng $2\pi i$ khi $0$ nằm trong hình vuông và bằng không khi $0$ nằm ngoài.
:::

## Định lí Cauchy

Hai kết quả vừa rồi là các trường hợp của một quy tắc. Cho $f = u + iv$ giải tích tại mọi điểm trên và bên trong một đường đi kín $C$, với các đạo hàm riêng liên tục. Định lí Green trong mặt phẳng (F3, Chương 8) biến mỗi tích phân đường của @eq:ctr-two-line-integrals thành một tích phân trên miền $D$ bên trong $C$: $\oint(P\,\mathrm{d}x + Q\,\mathrm{d}y) = \iint_D(\partial Q/\partial x - \partial P/\partial y)\,\mathrm{d}A$. Với phần thực, $P = u$ và $Q = -v$, và hàm dưới dấu tích phân là $-v_x - u_y$. Với phần ảo, $P = v$ và $Q = u$, và hàm dưới dấu tích phân là $u_x - v_y$. Cả hai bằng không theo các phương trình Cauchy-Riemann @eq:anf-cr. Vậy
$$ \oint_C f(z)\,\mathrm{d}z = 0 . $$ {#eq:ctr-cauchy-theorem}
Đây là *định lí Cauchy*. Math 3.0 cho một chứng minh không cần điều kiện nào về các đạo hàm riêng, chỉ cần $f$ giải tích trên và bên trong $C$ (math3:N5). Với một dòng chảy, định lí nói rằng quanh mọi vòng kín trong một miền không có nguồn và không có xoáy, lưu số và thông lượng đều bằng không.

## Biến dạng một đường đi

Hai đường đi từ $a$ tới $b$ tạo thành một đường đi kín khi bạn đi đường thứ nhất theo chiều thuận và đường thứ hai theo chiều ngược. Nếu $f$ giải tích trong miền giữa chúng, định lí Cauchy làm cho tích phân kín bằng không, nên hai đường đi cho cùng một tích phân. Một đường đi có thể bị kéo và uốn theo mọi cách, với hai đầu giữ cố định, và tích phân của nó vẫn như cũ chừng nào nó không vượt qua điểm nào mà $f$ hỏng. Cũng vậy, một đường đi kín quanh một điểm như thế có thể co lại thành một đường tròn nhỏ quanh điểm đó. Đây là lí do hình vuông của @ex:ctr-square cho giá trị của đường tròn: miền giữa chúng không chứa điểm nào mà $1/z$ hỏng (@fig:ctr-deform).

::: figure fig:ctr-deform {fig=f4-02-deform width=0.8}
Biến dạng một đường đi. (a) Một đường đi kín quanh $0$ (màu mực) và một đường tròn nhỏ quanh $0$ (màu nhấn). Hai vết cắt (nét đứt) nối chúng thành một đường đi kín để $0$ ở bên ngoài: đường ngoài ngược chiều kim đồng hồ, đường tròn cùng chiều kim đồng hồ, và mỗi vết cắt được đi một lần theo mỗi chiều. Tích phân của nó bằng không, nên đường ngoài và đường tròn cho cùng một tích phân. (b) Nửa trên (màu nhấn) và nửa dưới (màu mực) của đường tròn đơn vị, cả hai từ $-1$ tới $1$. Với $1/z$ chúng cho $-i\pi$ và $i\pi$, khác nhau $2\pi i$: điểm $0$ nằm giữa chúng.
:::

Hình (b) của @fig:ctr-deform cho thấy điều xảy ra khi một điểm mà $f$ hỏng nằm giữa hai đường đi. Dọc theo nửa trên của đường tròn đơn vị từ $-1$ tới $1$ góc của $z$ giảm từ $\pi$ xuống $0$, và $\int\mathrm{d}z/z = -i\pi$. Dọc theo nửa dưới góc tăng từ $-\pi$ lên $0$, và tích phân bằng $i\pi$. Đường dưới đi theo chiều thuận và đường trên đi theo chiều ngược tạo thành cả đường tròn ngược chiều kim đồng hồ, và $i\pi - (-i\pi) = 2\pi i$, đúng như @eq:ctr-one-over-z đòi hỏi.

::: check chk:ctr-paths
1. Tính $\int z^2\,\mathrm{d}z$ từ $0$ tới $1 + i$. Đáp số có phụ thuộc vào đường đi không?
2. Tính $\oint\mathrm{d}z/(z - 2)$ một vòng quanh đường tròn $|z| = 1$ và một vòng quanh đường tròn $|z| = 3$.
3. Tính $\oint\mathrm{d}z/z^2$ một vòng quanh đường tròn đơn vị.
4. Một dòng chảy có $\Phi = Uz + (m/2\pi)\ln z$. Tìm $\oint\Phi'\,\mathrm{d}z$ một vòng quanh đường tròn đơn vị, và nói phần thực và phần ảo của nó đo cái gì.
:::

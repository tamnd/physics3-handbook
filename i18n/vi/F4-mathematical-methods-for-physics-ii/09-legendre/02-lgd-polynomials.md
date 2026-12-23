---
title: Các đa thức Legendre
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/02-lgd-polynomials.md
source_hash: "753f8b01"
translator: agent
reviewed_by: ""
---

Chương 8 tìm những đa thức Legendre đầu tiên bằng cách cho một toán tử tác dụng lên các lũy thừa của $x$. Cách đó dùng được tới $P_4$, nhưng một mô hình từ trường bậc 13 cần nhiều hơn, và máy tính cần một quy tắc lặp lại được. Phần này lấy tất cả các đa thức từ một điện tích điểm. Cũng điện tích ấy cho quy tắc mà máy tính dùng, cho các chuẩn mà Chương 8 nêu không chứng minh, và cho cách khai triển một hình trên mặt cầu.

## Các đa thức trên mặt cầu

Trên mặt cầu biến số là $x = \cos\theta$, nên mỗi $P_\ell$ là một hình biến đổi theo vĩ độ (@fig:lgd-polys). $P_\ell(\cos\theta)$ có $\ell$ không điểm giữa hai cực. Chúng cắt mặt cầu thành $\ell + 1$ dải quanh trục, và dấu đổi từ dải này sang dải kế tiếp. $P_1 = \cos\theta$ dương ở nửa bắc và âm ở nửa nam. $P_2$ dương gần cả hai cực và âm quanh xích đạo, với các không điểm tại $\theta = \qty{54.7}{°}$ và $\qty{125.3}{°}$. Mọi $P_\ell$ đều bằng $1$ tại cực bắc và bằng $(-1)^\ell$ tại cực nam.

::: figure fig:lgd-polys {fig=f4-09-polys width=1}
Các đa thức Legendre như những hình trên mặt cầu. (a) $P_1$ tới $P_4$ của $\cos\theta$ theo góc $\theta$ tính từ cực bắc, với $P_2$ vẽ bằng màu nhấn và các không điểm là các chấm. (b) Các dải của $P_3$ trên mặt cầu nhìn từ bên cạnh: dương (màu nhấn) và âm (xám), ngăn tại $\theta = \qty{39.2}{°}$, $\qty{90}{°}$ và $\qty{140.8}{°}$.
:::

## Một điện tích trên trục

Đặt một điện tích điểm $q$ trên trục tại $z = d$ và xét thế của nó bên trong mặt cầu $r < d$. Quả cầu ấy không chứa điện tích, và bài toán có trục đối xứng. Vậy @eq:lgd-axial áp dụng được với mọi $B_\ell = 0$:
$$ \frac{q}{4\pi\varepsilon_0\,|\mathbf{r} - d\,\hat{\mathbf{z}}|} = \sum_{\ell=0}^{\infty} A_\ell\,r^\ell\,P_\ell(\cos\theta) . $$
Để tìm các $A_\ell$, chỉ cần nhìn dọc trục phía trên tâm. Ở đó $\theta = 0$, mọi $P_\ell$ bằng $1$, và khoảng cách tới điện tích là $d - r$. Vế trái là một cấp số nhân:
$$ \frac{q}{4\pi\varepsilon_0\,(d - r)} = \frac{q}{4\pi\varepsilon_0\,d}\sum_{\ell=0}^{\infty}\left(\frac{r}{d}\right)^\ell . $$
Vậy $A_\ell = q/(4\pi\varepsilon_0\,d^{\ell+1})$. Các giá trị trên trục đã quyết định thế ở mọi nơi trong quả cầu. Với $t = r/d$ kết quả có dạng
$$ \frac{1}{\sqrt{1 - 2xt + t^2}} = \sum_{\ell=0}^{\infty} P_\ell(x)\,t^\ell , \qquad |t| < 1 . $$ {#eq:lgd-generating}
Vế trái là hàm sinh của các đa thức Legendre: khai triển nó theo lũy thừa của $t$, hệ số của $t^\ell$ là $P_\ell(x)$. Thử tới bậc hai: $(1 - u)^{-1/2} = 1 + \tfrac{1}{2}u + \tfrac{3}{8}u^2$ với $u = 2xt - t^2$ cho $1 + xt + \bigl(\tfrac{3}{2}x^2 - \tfrac{1}{2}\bigr)t^2$. Các hệ số là $P_0$, $P_1$ và $P_2$.

Legendre gặp các đa thức này năm 1785, khi khai triển lực hút giữa hai khối lượng theo lũy thừa của một tỉ số khoảng cách [@legendre1785]. @fig:lgd-generating cho thấy chuỗi tiến lại gần nhanh tới đâu. Tại $t = 0{,}5$, các số hạng tới $\ell = 4$ lệch chỉ vài phần trăm. Tại $t = 0{,}8$ chúng còn lệch xa ở hai cực, vì các số hạng chỉ nhỏ đi như $0{,}8^\ell$.

::: figure fig:lgd-generating {fig=f4-09-generating width=1}
Chuỗi @eq:lgd-generating trên một đường tròn quanh tâm, theo $x = \cos\theta$. Giá trị chính xác (màu nhấn) và các tổng tới $\ell = 1$, $2$ và $4$ (nét đứt, càng nhiều số hạng nét càng mảnh). (a) Tại $t = r/d = 0{,}5$, tổng tới $\ell = 4$ lệch không quá \qty{3.1}{\%} ở mọi nơi. (b) Tại $t = 0{,}8$ tổng ấy vẫn lệch \qty{33}{\%} ở cả hai cực.
:::

Không có gì ở đây đòi điện tích phải nằm trên trục $z$. Với hai điểm $\mathbf{r}$ và $\mathbf{r}'$ hợp với nhau góc $\gamma$, hãy xoay trục cho nó chỉ vào điểm xa hơn. Gọi $r_<$ là khoảng cách nhỏ hơn và $r_>$ là khoảng cách lớn hơn, ta có
$$ \frac{1}{|\mathbf{r} - \mathbf{r}'|} = \sum_{\ell=0}^{\infty}\frac{r_<^\ell}{r_>^{\ell+1}}\,P_\ell(\cos\gamma) . $$ {#eq:lgd-inverse}
@sec:lgd-multipoles dùng hệ thức này để tách thế của mọi đám điện tích thành từng phần.

## Một quy tắc để lặp

Máy tính tìm $P_{13}$ bằng cách nào? Đạo hàm hàm sinh $g$ của @eq:lgd-generating theo $t$. Kết quả là $(1 - 2xt + t^2)\,\partial g/\partial t = (x - t)\,g$. Thay chuỗi vào hai vế và so sánh các hệ số của $t^\ell$:
$$ (\ell + 1)\,P_{\ell+1} = (2\ell + 1)\,x\,P_\ell - \ell\,P_{\ell-1} . $$ {#eq:lgd-recurrence}
Bắt đầu từ $P_0 = 1$ và $P_1 = x$. Bước $\ell = 1$ cho $2P_2 = 3x^2 - 1$, bước $\ell = 2$ cho $3P_3 = 5xP_2 - 2x$, nên $P_3 = \tfrac{1}{2}(5x^3 - 3x)$. Hệ thức truy hồi này chỉ dùng các giá trị tại một $x$, không bao giờ dùng hệ số của các lũy thừa, vốn lớn dần và triệt tiêu lẫn nhau. Các hình của chương này tính mọi $P_\ell$ bằng hệ thức ấy.

Còn có một công thức tường minh, do Rodrigues tìm ra năm 1816 [@rodrigues1816]:
$$ P_\ell(x) = \frac{1}{2^\ell\,\ell!}\,\frac{\mathrm{d}^\ell}{\mathrm{d}x^\ell}\left(x^2 - 1\right)^\ell . $$ {#eq:lgd-rodrigues}
Với $\ell = 2$, đạo hàm bậc hai của $x^4 - 2x^2 + 1$ là $12x^2 - 4$, chia cho $8$ được $P_2$. Vì sao công thức đúng? Vế phải là một đa thức bậc $\ell$. Lấy tích phân của nó nhân với một lũy thừa thấp hơn $x^k$, rồi tích phân từng phần $k + 1$ lần. Các số hạng biên triệt tiêu, vì $(x^2 - 1)^\ell$ có không điểm bậc $\ell$ ở cả hai đầu, và phần còn lại bằng không. Một đa thức bậc $\ell$ trực giao với mọi lũy thừa thấp hơn là bội của $P_\ell$, như Chương 8 đã chỉ ra. Thừa số $2^\ell\,\ell!$ làm giá trị tại $x = 1$ bằng $1$.

## Các chuẩn từ cùng điện tích ấy

Bình phương hàm sinh rồi lấy tích phân trên $-1 < x < 1$. Ở vế phải, tích phân chồng của các $P_\ell$ khác nhau triệt tiêu, chỉ còn lại các bình phương:
$$ \int_{-1}^{1}\frac{\mathrm{d}x}{1 - 2xt + t^2} = \sum_{\ell=0}^{\infty} t^{2\ell}\int_{-1}^{1}P_\ell^2\,\mathrm{d}x . $$
Vế trái là $\tfrac{1}{t}\ln\tfrac{1+t}{1-t} = \sum 2t^{2\ell}/(2\ell + 1)$. Đồng nhất các lũy thừa của $t$,
$$ \int_{-1}^{1}P_\ell(x)\,P_m(x)\,\mathrm{d}x = \frac{2}{2\ell + 1}\,\delta_{\ell m} . $$ {#eq:lgd-norm}
Đó là các chuẩn mà Chương 8 đã nêu.

## Một hình là tổng các dải

Một hình $f(\theta)$ trên mặt cầu có trục đối xứng là một hàm của $x$ trên $-1 < x < 1$. Theo Chương 8, nó là tổng các mode, và @eq:lgd-norm cho từng trọng số:
$$ f(x) = \sum_{\ell=0}^{\infty} c_\ell\,P_\ell(x) , \qquad c_\ell = \frac{2\ell + 1}{2}\int_{-1}^{1} f(x)\,P_\ell(x)\,\mathrm{d}x . $$ {#eq:lgd-coefficients}
Tổng tiến tới $f$ theo nghĩa bình phương trung bình, như chuỗi sin của Chương 7. Bình phương trung bình của $f$ trên mặt cầu tách thành từng phần, mỗi $\ell$ một phần:
$$ \frac{1}{2}\int_{-1}^{1} f^2\,\mathrm{d}x = \sum_{\ell=0}^{\infty}\frac{c_\ell^2}{2\ell + 1} . $$ {#eq:lgd-parseval}

::: example ex:lgd-step (Mặt cầu có hai nửa)
Một hình bằng $+1$ trên nửa bắc của mặt cầu và $-1$ trên nửa nam: $f = 1$ khi $x > 0$ và $f = -1$ khi $x < 0$. Tìm các trọng số đầu tiên, và phần bình phương trung bình mà tổng còn bỏ sót sau mỗi trọng số.

*Ước lượng.* Hình này lẻ theo $x$, nên chỉ có các $\ell$ lẻ. Phần lớn nhất hẳn là $P_1 = \cos\theta$, với trọng số lớn hơn $1$ một chút, vì $\cos\theta$ nhỏ hơn $1$ trên phần lớn mặt cầu.

*Lời giải.* Với $\ell$ lẻ, @eq:lgd-coefficients cho $c_\ell = (2\ell + 1)\int_0^1 P_\ell\,\mathrm{d}x$. Với $\int_0^1 x\,\mathrm{d}x = \tfrac{1}{2}$ và $\int_0^1 \tfrac{1}{2}(5x^3 - 3x)\,\mathrm{d}x = -\tfrac{1}{8}$,
$$ c_1 = \frac{3}{2} , \quad c_3 = -\frac{7}{8} , \quad c_5 = \frac{11}{16} , \quad c_7 = -\frac{75}{128} , \quad c_9 = \frac{133}{256} . $$ {#eq:lgd-step}
Bình phương trung bình của $f$ bằng $1$. Theo @eq:lgd-parseval, số hạng $\ell = 1$ mang $(3/2)^2/3 = 0{,}75$ của nó, nên phần bỏ sót là $0{,}25$. Sau $\ell = 3$, $5$ và $7$, các phần bỏ sót là $0{,}141$, $0{,}098$ và $0{,}075$.

*Kiểm tra.* Tại $x = 0$ mọi $P_\ell$ lẻ đều bằng không, nên mọi tổng riêng cho $0$, điểm giữa của bước nhảy. Chuỗi mode luôn làm như vậy tại một bước nhảy.
:::

Các trọng số của @eq:lgd-step giảm chậm, cỡ $1/\sqrt{\ell}$, và phần bỏ sót giảm cỡ $1/\ell$. Ngay cạnh xích đạo các tổng vọt lố, như tổng của chuỗi sin tại một bước nhảy (@fig:lgd-step). Với nhiều số hạng, độ vọt lố vẫn ở gần \qty{18}{\%} độ cao, tức \qty{9}{\%} bước nhảy. @sec:lgd-spheres đặt hình này lên một quả cầu ghép từ hai nửa kim loại.

::: figure fig:lgd-step {fig=f4-09-step width=1}
Hai nửa của @ex:lgd-step. (a) Hình ban đầu (nét đứt) và các tổng của nó tới $\ell = 1$, $3$ và $9$ theo $x = \cos\theta$, tổng cuối vẽ bằng màu nhấn. Tất cả đều qua $0$ tại xích đạo. Chúng vọt lố ngay cạnh đó, rồi dao động chậm dần về $\pm 1$ tại hai cực. (b) Phần bình phương trung bình mà tổng còn bỏ sót sau mỗi $\ell$ lẻ, bắt đầu từ $0{,}25$ sau $\ell = 1$.
:::

::: check chk:lgd-polynomials
1. Dùng @eq:lgd-recurrence với $\ell = 3$ để tìm $P_4$ từ $P_3$ và $P_2$.
2. Hệ số của $t^3$ trong @eq:lgd-generating tại $x = 1$ bằng bao nhiêu? Vì sao?
3. Tìm $c_0$ và $c_2$ trong @eq:lgd-coefficients cho hình $f = x^2$.
:::

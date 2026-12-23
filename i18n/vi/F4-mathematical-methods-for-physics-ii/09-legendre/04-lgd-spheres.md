---
title: Quả cầu trong điện trường
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/04-lgd-spheres.md
source_hash: "fa712715"
translator: agent
reviewed_by: ""
---

Một mặt cầu trong bài toán cho một điều kiện trên $r = a$, và @eq:lgd-axial cho mỗi $\ell$ một hệ số để thỏa điều kiện ấy. Vì vậy bài toán có mặt cầu tách thành một dãy bài toán nhỏ riêng rẽ, mỗi $\ell$ một bài. Phần này giải ba bài: mặt cầu mang một hình thế cho trước, quả cầu kim loại trong điện trường đều, và quả cầu nối đất gần một điện tích.

## Một hình thế trên mặt cầu

Cho thế trên mặt cầu $r = a$ là hình $f(\theta)$, và ngoài mặt cầu không có điện tích. Viết hình ấy như trong @eq:lgd-coefficients, $f = \sum c_\ell P_\ell(\cos\theta)$. Khi đó mỗi dải tự lan vào trong và ra ngoài theo lũy thừa riêng của $r$:
$$ V = \sum_{\ell=0}^{\infty} c_\ell\left(\frac{r}{a}\right)^\ell P_\ell(\cos\theta) \quad (r < a) , \qquad V = \sum_{\ell=0}^{\infty} c_\ell\left(\frac{a}{r}\right)^{\ell+1} P_\ell(\cos\theta) \quad (r > a) . $$ {#eq:lgd-sphere}
@ex:lgd-cos-sphere là trường hợp chỉ có $c_1$. Các dải mịn, tức các dải có $\ell$ lớn, tắt nhanh ở cả hai phía mặt cầu. Tại nửa bán kính, dải $\ell = 9$ chỉ còn $0{,}5^9 = 0{,}002$ trọng số. Do đó thế bên trong trơn hơn hình trên mặt, còn ở xa bên ngoài chỉ còn vài số hạng đầu.

Lấy một quả cầu gồm hai nửa bằng kim loại, ngăn tại xích đạo bởi một lớp cách điện mỏng. Nửa bắc giữ ở $+V_0$ và nửa nam ở $-V_0$. Hình thế là hình của @ex:lgd-step nhân với $V_0$, nên các trọng số là của @eq:lgd-step. Tại tâm chỉ riêng số hạng $\ell = 1$ có độ dốc, và điện trường ở đó bằng $1{,}5\,V_0/a$, hướng từ nửa bắc sang nửa nam. Giá trị này lớn hơn $V_0/a$ tới \qty{50}{\%}. Ở xa bên ngoài, quả cầu trông như một lưỡng cực với $p = 4\pi\varepsilon_0 a^2 \times 1{,}5\,V_0$.

@fig:lgd-hemispheres cho thấy tổng của năm số hạng đầu trên mặt cầu và dọc trục. Trên mặt, tổng còn gồ ghề. Nó tăng tới $1{,}23\,V_0$ tại $\theta = \qty{49}{°}$ rồi giảm về $0{,}625\,V_0$ ở cực. Dọc trục gần tâm, tổng đã gần với chuỗi đầy đủ, vì ở đó các số hạng cao tắt đi.

::: figure fig:lgd-hemispheres {fig=f4-09-hemispheres width=1 interactive=lgd-series}
Quả cầu hai nửa ở $\pm V_0$, tính từ năm số hạng đầu của @eq:lgd-sphere, với $c_1 = 1{,}5\,V_0$, $c_3 = -0{,}875\,V_0$ và các hệ số chẵn bằng không. (a) Thế trên mặt cầu theo $\theta$ (màu nhấn) và hình thế của hai nửa (nét đứt). (b) Thế dọc trục theo $z/a$, trong và ngoài quả cầu, cùng chuỗi đầy đủ (nét đứt); mặt cầu ở $z = \pm a$ (nét mảnh). Trong hình động, bạn chọn năm trọng số $c_0$ tới $c_4$ và xem tổng trên mặt cầu và trên trục.
:::

## Quả cầu kim loại trong điện trường đều

Giờ trở lại câu hỏi của @fig:lgd-predict. Một quả cầu kim loại cô lập bán kính $a$ nằm trong điện trường $E_0$ dọc theo $z$. Ở xa, thế chỉ là thế của điện trường, $-E_0 z = -E_0 r\cos\theta$. Quả cầu là vật dẫn, nên mặt quả cầu là một mặt đẳng thế, và vì quả cầu không tích điện, ta có thể gọi thế đó là $0$.

Ở xa, thế thuần là $P_1$. Vậy chỉ $\ell = 1$ có thể xuất hiện, và bên ngoài quả cầu
$$ V = -E_0\left(r - \frac{a^3}{r^2}\right)\cos\theta . $$ {#eq:lgd-ball}
Số hạng đầu là điện trường vốn có; số hạng thứ hai là một lưỡng cực với $p = 4\pi\varepsilon_0 a^3 E_0$. Tổng bằng không tại $r = a$ với mọi $\theta$. Ngay bên ngoài mặt cầu, điện trường hướng theo bán kính, như trên mọi vật dẫn:
$$ E_r = -\frac{\partial V}{\partial r}\bigg|_{r=a} = 3E_0\cos\theta , \qquad \sigma = \varepsilon_0 E_r = 3\varepsilon_0 E_0\cos\theta . $$ {#eq:lgd-ball-sigma}
Tại P, nơi điện trường đâm thẳng vào quả cầu, nó lớn gấp ba $E_0$. Tại Q, ở mặt bên, nó bằng không. Điện tích $\sigma \propto \cos\theta$ chính là điện tích trên vỏ cầu của @ex:lgd-cos-sphere, và nó lại tạo ra điện trường đều bên trong, ở đây là $-E_0$, triệt tiêu điện trường vốn có (@fig:lgd-sphere-field).

::: figure fig:lgd-sphere-field {fig=f4-09-sphere-field width=1}
Quả cầu kim loại trong điện trường đều $E_0$ dọc theo $z$. (a) Các đường sức uốn cong để gặp mặt cầu theo góc vuông, dày đặc nơi điện trường đâm thẳng vào quả cầu và vắng ở hai bên; các đường đẳng thế vẽ nét mảnh. (b) Độ lớn điện trường theo khoảng cách $r$ tới tâm. Dọc trục (màu nhấn), nó giảm từ $3E_0$ tại mặt cầu về $E_0$; dọc xích đạo (nét đứt), nó tăng từ $0$ về $E_0$.
:::

::: example ex:lgd-ball (Quả cầu trong điện trường lúc trời quang)
Vào ngày đẹp trời, không khí gần mặt đất có điện trường khoảng \qty{100}{V/m}, hướng xuống. Một quả cầu kim loại cô lập bán kính $a = \qty{5}{cm}$ được giữ trong đó, xa các vật khác. Tìm mật độ điện tích lớn nhất trên quả cầu, điện tích trên nửa dưới và mômen lưỡng cực của quả cầu.

*Ước lượng.* Điện tích phải cỡ $\varepsilon_0E_0 \times \pi a^2 = \qty{7}{pC}$.

*Lời giải.* Chọn trục $z$ hướng xuống theo điện trường, @eq:lgd-ball-sigma cho $\sigma = 3\varepsilon_0E_0\cos\theta$. Giá trị lớn nhất, ở đáy, là
$$ \sigma_\mathrm{max} = 3\varepsilon_0E_0 = \qty{2.66e-9}{C/m^2} . $$
Trên nửa dưới, $\int\sigma\,\mathrm{d}A = 3\varepsilon_0E_0\cdot 2\pi a^2\int_0^1 x\,\mathrm{d}x = 3\pi\varepsilon_0 a^2 E_0 = \qty{20.9}{pC}$. Nửa trên mang \qty{-20.9}{pC}. Mômen lưỡng cực là $p = 4\pi\varepsilon_0 a^3E_0 = \qty{1.39e-12}{C.m}$.

*Kiểm tra.* Điện tích trên nửa dưới gấp ba lần ước lượng, $3\pi\varepsilon_0a^2E_0$ so với $\pi\varepsilon_0a^2E_0$. Thừa số $3$ này giống thừa số trong điện trường tại P.
:::

Câu trả lời cho câu hỏi của @fig:lgd-predict ngược với trường hợp dòng nước. Với nước, dòng chảy không xuyên qua được quả cầu, nên vận tốc tại mặt cầu là tiếp tuyến, lớn nhất tại Q và bằng không tại P. Với điện trường, điều kiện ngược lại: điện trường vuông góc với kim loại, nên lớn nhất tại P và bằng không tại Q. Cả hai cùng tuân theo một phương trình Laplace, và @exr:lgd-predict-check giải bài toán dòng chảy.

## Quả cầu gần một điện tích

Một quả cầu kim loại nối đất bán kính $a$ nằm ở tâm, và một điện tích $q$ nằm trên trục tại $z = d$, với $d > a$. Giữa quả cầu và điện tích, $a < r < d$, thế của điện tích là chuỗi của @sec:lgd-polynomials, còn quả cầu thêm vào các số hạng tắt dần ra phía ngoài:
$$ V = \frac{q}{4\pi\varepsilon_0}\sum_{\ell=0}^{\infty}\left(\frac{r^\ell}{d^{\ell+1}} + \frac{B_\ell}{r^{\ell+1}}\right)P_\ell(\cos\theta) . $$
Trên quả cầu $V = 0$ với mọi $\theta$, nên mỗi ngoặc phải bằng không tại $r = a$. Từ đó $B_\ell = -a^{2\ell+1}/d^{\ell+1}$, và phần do quả cầu thêm vào là
$$ -\frac{q}{4\pi\varepsilon_0}\,\frac{a}{d}\sum_{\ell=0}^{\infty}\frac{(a^2/d)^\ell}{r^{\ell+1}}\,P_\ell(\cos\theta) . $$
Theo @eq:lgd-inverse, đây là thế của một điện tích điểm $-qa/d$ tại $z = a^2/d$, nằm trong quả cầu. Chuỗi đã tìm ra điện tích ảnh mà không cần đoán. Điện tích trên quả cầu suy ra từ bước nhảy của điện trường tại mặt cầu:
$$ \sigma(\theta) = -\frac{q}{4\pi a}\,\frac{d^2 - a^2}{\left(a^2 + d^2 - 2ad\cos\theta\right)^{3/2}} . $$ {#eq:lgd-image-sigma}

::: example ex:lgd-image (Quả cầu nối đất gần một điện tích)
Một quả cầu kim loại nối đất bán kính $a = \qty{5}{cm}$ có điện tích $q = \qty{1}{nC}$ đặt cách tâm $d = \qty{10}{cm}$. Tìm điện tích ảnh, điện tích trên quả cầu, và mật độ điện tích ở phía gần và phía xa.

*Ước lượng.* Quả cầu phải nhận một điện tích âm có độ lớn nhỏ hơn $q$, vì một số đường sức từ $q$ đi nơi khác. Mật độ ở phía gần phải lớn hơn hẳn ở phía xa.

*Lời giải.* Điện tích ảnh là $-qa/d = \qty{-0.5}{nC}$, cách tâm $a^2/d = \qty{2.5}{cm}$. Bên ngoài quả cầu, thế là thế của $q$ và điện tích ảnh, nên theo định luật Gauss quả cầu mang điện tích bằng điện tích ảnh, \qty{-0.5}{nC}. Với @eq:lgd-image-sigma, phía gần, $\theta = 0$, có
$$ \sigma(0) = -\frac{q\,(d + a)}{4\pi a\,(d - a)^2} = \qty{-9.55e-8}{C/m^2} , $$
và phía xa, $\theta = \pi$, có $\sigma(\pi) = -q(d - a)/\bigl(4\pi a(d + a)^2\bigr) = \qty{-3.54e-9}{C/m^2}$. @fig:lgd-image vẽ các đường đẳng thế và điện tích ở mọi góc.

*Kiểm tra.* Tỉ số hai giá trị là $\bigl((d + a)/(d - a)\bigr)^3 = 3^3 = 27$. Một nửa số đường sức từ $q$ kết thúc trên quả cầu, số còn lại đi ra vô cùng.
:::

::: figure fig:lgd-image {fig=f4-09-image width=1}
Quả cầu nối đất bán kính \qty{5}{cm} gần điện tích \qty{1}{nC} đặt ở \qty{10}{cm}, như trong @ex:lgd-image. (a) Các đường đẳng thế của điện tích và điện tích ảnh, \qty{-0.5}{nC} tại \qty{2.5}{cm} (vòng tròn rỗng), trong một mặt phẳng chứa trục, kèm giá trị theo vôn; quả cầu là đường đẳng thế $0$. (b) Mật độ điện tích trên quả cầu theo $\theta$, từ \qty{-9.55e-8}{C/m^2} ở phía gần tới \qty{-3.54e-9}{C/m^2} ở phía xa.
:::

::: check chk:lgd-spheres
1. Thế trên một mặt cầu là $V_0\cos^2\theta$. Những $\ell$ nào xuất hiện trong @eq:lgd-sphere?
2. Một quả cầu kim loại nằm trong điện trường \qty{200}{V/m}. Ngay bên ngoài quả cầu, điện trường tại P mạnh bao nhiêu? Tại Q thì sao?
3. Trong @ex:lgd-image, quả cầu mang điện tích bao nhiêu nếu $d$ bằng \qty{1}{m}?
:::

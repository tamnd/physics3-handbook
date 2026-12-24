---
title: Hàm điều hòa cầu
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/05-lgd-harmonics.md
source_hash: "af0289ce"
translator: agent
reviewed_by: ""
---

Từ trường Trái Đất không có trục đối xứng. Vùng yếu trên Nam Mỹ và vùng mạnh phía nam Australia nằm ở hai kinh độ khác nhau, nên thế phụ thuộc cả vào $\varphi$. Các hình của @sec:lgd-polynomials là những dải quanh trục, và chúng không dựng được một bản đồ như thế. Phần này giữ lại số hạng cuối của @eq:lgd-laplacian và tìm những hình đổi theo cả góc quay quanh trục.

## Góc quay quanh trục

Lại thử một tích, lần này có ba thừa số, $V = R(r)\,\Theta(\theta)\,\Phi(\varphi)$. Phần theo bán kính vẫn như trước. Góc $\varphi$ tách khỏi $\theta$ với một hằng số thứ hai, và phương trình cho $\Phi$ là phương trình của dây đàn:
$$ \frac{\mathrm{d}^2\Phi}{\mathrm{d}\varphi^2} = -m^2\,\Phi , \qquad \Phi = \cos m\varphi \ \text{hoặc} \ \sin m\varphi . $$
Quay trọn một vòng quanh trục thì một điểm trở về chính nó, nên $\Phi$ phải lặp lại sau $2\pi$. Do đó $m$ là số nguyên, giống sóng chạy quanh một vòng dây khép kín. Phương trình theo $x = \cos\theta$ có thêm một số hạng:
$$ \frac{\mathrm{d}}{\mathrm{d}x}\left((1 - x^2)\frac{\mathrm{d}\Theta}{\mathrm{d}x}\right) + \left(\ell(\ell + 1) - \frac{m^2}{1 - x^2}\right)\Theta = 0 . $$ {#eq:lgd-assoc-eq}
Với $m = 0$ đây là phương trình Legendre. Với mỗi $m$ nó vẫn là một bài toán Sturm-Liouville trên $-1 < x < 1$, và hai cực vẫn đòi nghiệm hữu hạn. Số hạng mới tăng vô hạn ở hai cực, nên nghiệm phải bằng không ở đó, như $(1 - x^2)^{m/2}$.

Lấy đạo hàm phương trình Legendre $m$ lần rồi nhân với $(1 - x^2)^{m/2}$. Kết quả là nghiệm của @eq:lgd-assoc-eq. Các nghiệm hữu hạn này gọi là hàm Legendre liên kết:
$$ P_\ell^m(x) = (1 - x^2)^{m/2}\,\frac{\mathrm{d}^m P_\ell}{\mathrm{d}x^m} , \qquad m = 0, 1, \dots, \ell . $$ {#eq:lgd-assoc}
Khi $m > \ell$, đạo hàm của đa thức $P_\ell$ bằng không và không còn gì. Vài hàm đầu, với $\sin\theta = (1 - x^2)^{1/2}$, là
$$ P_1^1 = \sin\theta , \qquad P_2^1 = 3\cos\theta\sin\theta , \qquad P_2^2 = 3\sin^2\theta , \qquad P_3^2 = 15\cos\theta\sin^2\theta . $$
Nhiều sách cơ học lượng tử đặt dấu $(-1)^m$ trước @eq:lgd-assoc. Địa từ học thì không. Dấu ấy không đổi hình nào, chỉ đổi dấu của hệ số đi kèm.

## Các hình trên mặt cầu

Các tích $P_\ell^m(\cos\theta)\cos m\varphi$ và $P_\ell^m(\cos\theta)\sin m\varphi$ gọi là hàm điều hòa cầu thực. Với mỗi $\ell$ có một hàm với $m = 0$ và hai hàm cho mỗi $m$ từ $1$ tới $\ell$, tổng cộng $2\ell + 1$ hàm. Thêm các lũy thừa theo bán kính của @eq:lgd-axial, nghiệm tổng quát bên ngoài một mặt cầu là
$$ V = \sum_{\ell=0}^{\infty}\sum_{m=0}^{\ell}\frac{1}{r^{\ell+1}}\,P_\ell^m(\cos\theta)\left(a_{\ell m}\cos m\varphi + b_{\ell m}\sin m\varphi\right) . $$ {#eq:lgd-general}
Đếm các hệ số từ $\ell = 1$ tới $\ell = 13$: $3 + 5 + \dots + 27 = 195$. Đó là 195 con số ở phần mở đầu. Số hạng $\ell = 0$ là đơn cực, và nam châm không có đơn cực.

Hàm điều hòa bằng không ở đâu? Thừa số $\cos m\varphi$ triệt tiêu trên $2m$ nửa kinh tuyến, ghép thành $m$ vòng tròn lớn qua hai cực. Thừa số $P_\ell^m$ có $\ell - m$ không điểm giữa hai cực, mỗi không điểm là một vòng vĩ tuyến. Vậy hàm điều hòa bậc $\ell$ có tất cả $\ell$ đường nút, chia mặt cầu thành các mảng mang dấu xen kẽ (@fig:lgd-harmonic). Với $m = 0$ mọi đường nút đều là vĩ tuyến, tức các dải đới của @sec:lgd-polynomials. Với $m = \ell$ chúng đều là kinh tuyến, và các mảng giống những múi cam.

::: figure fig:lgd-harmonic {fig=f4-09-harmonic width=1 interactive=lgd-harmonics}
Hàm điều hòa $\ell = 3$, $m = 2$. (a) Mặt cầu nhìn từ \qty{20}{°} phía trên xích đạo, với hình $P_3^2(\cos\theta)\cos 2\varphi$ dương (màu nhấn) và âm (xám). Ba đường nút của nó là hai vòng tròn lớn qua hai cực và xích đạo. (b) Thừa số theo vĩ độ, $P_3^2(\cos\theta)$ theo thang Schmidt của @eq:lgd-schmidt, vẽ theo $\theta$: bằng không ở cả hai cực và một lần ở giữa. Trong hình động, bạn chọn $\ell$ và $m$ rồi đếm các đường nút.
:::

Cũng cách đếm ấy cho các hàm điều hòa một dạng trong tọa độ Descartes. Nhân với $r^\ell$, hàm điều hòa bậc $\ell$ trở thành một đa thức bậc $\ell$ theo $x$, $y$ và $z$. Đa thức đó thỏa phương trình Laplace. @ex:lgd-degree-two liệt kê năm hàm bậc 2. @fig:lgd-harmonics vẽ mọi hình tới $\ell = 3$.

::: figure fig:lgd-harmonics {fig=f4-09-harmonics width=1}
Các hàm điều hòa cầu thực $P_\ell^m(\cos\theta)\cos m\varphi$ với $\ell = 0$ tới $3$, nhìn từ \qty{20}{°} phía trên xích đạo. Mỗi hàng ứng với một $\ell$, với $m = 0$ tới $\ell$ từ trái sang phải. Mảng dương tô màu nhấn, mảng âm tô xám. Cột đầu là các dải đới; các hình cuối mỗi hàng là những múi.
:::

## Trực giao trên mặt cầu

Hai hàm điều hòa khác nhau thì trực giao trên mặt cầu: tích phân tích của chúng theo $\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$ bằng không. Góc quay quanh trục làm một nửa việc, vì $\cos m\varphi$ và $\cos m'\varphi$ trực giao trên một vòng trọn khi $m \ne m'$. Với cùng $m$, hai hàm $P_\ell^m$ và $P_{\ell'}^m$ là nghiệm của cùng một bài toán Sturm-Liouville với hai trị riêng. Chương 8 khi đó cho thấy chúng trực giao với hàm trọng $1$. Chuẩn của chúng tăng nhanh theo $m$:
$$ \int_{-1}^{1}\left(P_\ell^m\right)^2\mathrm{d}x = \frac{2}{2\ell + 1}\,\frac{(\ell + m)!}{(\ell - m)!} . $$ {#eq:lgd-assoc-norm}
Với $\ell = m = 13$, tỉ số các giai thừa là $26!$, cỡ $4 \times 10^{26}$. Các hàm thô lớn cỡ ấy không dùng được trong bảng hệ số, nên mỗi ngành chia lại thang cho chúng.

Địa từ học dùng các hàm bán chuẩn hóa Schmidt,
$$ S_\ell^0 = P_\ell , \qquad S_\ell^m = \sqrt{\frac{2\,(\ell - m)!}{(\ell + m)!}}\;P_\ell^m \quad (m \ge 1) . $$ {#eq:lgd-schmidt}
Với chúng, mọi hình $S_\ell^m\cos m\varphi$ cùng bậc có cùng bình phương trung bình trên mặt cầu, $1/(2\ell + 1)$. Nhờ vậy các hệ số cùng bậc so sánh trực tiếp được, và hệ số lớn nghĩa là phần từ trường mạnh.

Cơ học lượng tử dùng các hình phức, $e^{im\varphi}$ với $m$ từ $-\ell$ tới $\ell$. Mỗi hình được chia thang sao cho tích phân bình phương của nó trên mặt cầu bằng $1$:
$$ Y_\ell^m(\theta, \varphi) = (-1)^m\sqrt{\frac{2\ell + 1}{4\pi}\,\frac{(\ell - m)!}{(\ell + m)!}}\;P_\ell^m(\cos\theta)\,e^{im\varphi} , \qquad \int\lvert Y_\ell^m\rvert^2\,\mathrm{d}\Omega = 1 . $$ {#eq:lgd-ylm}
Hai bên có cùng các hình, nhưng thang khác nhau. Với $\ell = 1$, $m = 0$, hàm Schmidt là $\cos\theta$, còn $Y_1^0 = \sqrt{3/(4\pi)}\cos\theta = 0{,}489\cos\theta$. Chép một hệ số từ bảng này vào công thức của bên kia sẽ sai đúng một thừa số như vậy. Trong Q2, các hình $Y_\ell^m$ là phần góc của các trạng thái nguyên tử hiđrô. Ở đó $\ell$ chỉ mômen động lượng, còn $m$ là thành phần của nó dọc theo $z$.

::: example ex:lgd-degree-two (Năm hình bậc 2)
Viết năm hàm điều hòa Schmidt bậc 2 dưới dạng đa thức theo $x$, $y$ và $z$ trên mặt cầu đơn vị. Kiểm tra rằng hai trong số đó có bình phương trung bình $1/5$.

*Ước lượng.* Đa thức bậc 2 có sáu số hạng, $x^2$, $y^2$, $z^2$, $xy$, $yz$ và $zx$. Phương trình Laplace loại đi một tổ hợp, nên phải còn năm.

*Lời giải.* Trên mặt cầu đơn vị, $z = \cos\theta$, $x = \sin\theta\cos\varphi$ và $y = \sin\theta\sin\varphi$. @eq:lgd-schmidt cho $S_2^1 = \sqrt{1/3}\,P_2^1 = \sqrt{3}\cos\theta\sin\theta$ và $S_2^2 = \sqrt{1/12}\,P_2^2 = \tfrac{\sqrt{3}}{2}\sin^2\theta$. Với $\cos 2\varphi = \cos^2\varphi - \sin^2\varphi$, năm hàm là
$$ \tfrac{1}{2}(3z^2 - 1) , \qquad \sqrt{3}\,zx , \qquad \sqrt{3}\,yz , \qquad \tfrac{\sqrt{3}}{2}(x^2 - y^2) , \qquad \sqrt{3}\,xy . $$
Mỗi hàm thỏa phương trình Laplace, miễn là thay số $1$ trong hàm đầu bằng $r^2$. Trên mặt cầu, các trung bình là $\langle z^2\rangle = 1/3$, $\langle z^4\rangle = 1/5$ và $\langle z^2x^2\rangle = 1/15$. Khi đó $\langle 3z^2x^2\rangle = 3/15 = 1/5$, và $\tfrac{1}{4}\langle 9z^4 - 6z^2 + 1\rangle = \tfrac{1}{4}(9/5 - 2 + 1) = 1/5$.

*Kiểm tra.* Sáu số hạng bớt đi tổ hợp $x^2 + y^2 + z^2$ còn năm, đúng bằng $2\ell + 1$. Với $\ell$ bất kì, cũng cách đếm ấy cho $\tfrac{1}{2}(\ell + 1)(\ell + 2) - \tfrac{1}{2}(\ell - 1)\ell = 2\ell + 1$.
:::

::: check chk:lgd-harmonics
1. Hàm điều hòa $\ell = 5$, $m = 3$ có bao nhiêu đường nút? Bao nhiêu đường trong số đó là vĩ tuyến?
2. Một mô hình từ trường tới bậc 10 có bao nhiêu hệ số?
3. Một bảng cho hệ số Schmidt của $\cos\theta$ là $g$. Hệ số của $Y_1^0$ cho cùng thế ấy là bao nhiêu?
:::

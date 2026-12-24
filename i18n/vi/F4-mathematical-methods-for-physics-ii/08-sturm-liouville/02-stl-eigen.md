---
title: Các mode thực và trực giao
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/02-stl-eigen.md
source_hash: "1ac57b00"
translator: agent
reviewed_by: ""
---

Chuỗi sin của Chương 7 dựa trên một sự kiện: hai hàm sin khác nhau có tích phân chồng bằng không trên thanh. Các mode của sợi xích không phải hàm sin, còn mỗi mode của sợi dây có hai mật độ được ghép từ hai hàm sin khác nhau. Phần này chỉ ra rằng dạng @eq:stl-form cho chúng cùng tính chất ấy, miễn là đặt hàm trọng vào trong tích phân. Nó còn cho thêm hai điều: các giá trị riêng là số thực, và mode $n$ có $n - 1$ không điểm.

## Một toán tử đối xứng

Viết vế trái của @eq:stl-form thành một phép toán tác dụng lên $X$:
$$ \mathcal{L}X = -\bigl(p\,X'\bigr)' + q\,X , \qquad \text{nên} \qquad \mathcal{L}X = \lambda\,w\,X . $$
Lấy hai hàm trơn bất kì $u$ và $v$ trên khoảng. Quy tắc đạo hàm tích cho $\bigl[p(u'v - uv')\bigr]' = (pu')'v - (pv')'u$, vì hai số hạng $pu'v'$ triệt tiêu nhau. Lấy tích phân từ $a$ tới $b$:
$$ \int_a^b \bigl(v\,\mathcal{L}u - u\,\mathcal{L}v\bigr)\,\mathrm{d}x = -\Bigl[p\,\bigl(u'v - uv'\bigr)\Bigr]_a^b . $$ {#eq:stl-green}
Vế phải chỉ chứa giá trị ở hai đầu. Cho $u$ và $v$ cùng thoả các điều kiện biên của bài toán. Ở đầu được giữ thì $u = v = 0$, ở đầu tự do thì $u' = v' = 0$, và ở chân sợi xích thì $p = 0$. Trường hợp nào ngoặc vuông cũng bằng không, nên
$$ \int_a^b v\,\mathcal{L}u\,\mathrm{d}x = \int_a^b u\,\mathcal{L}v\,\mathrm{d}x . $$
Toán tử như vậy được gọi là tự liên hợp, hay đối xứng. Cái tên lấy từ F3, Chương 11. Ở đó một ma trận đối xứng $\mathsf{A}$ có $\mathbf{v}\cdot\mathsf{A}\mathbf{u} = \mathbf{u}\cdot\mathsf{A}\mathbf{v}$, và tích phân đóng vai tích vô hướng. Hai kết quả dưới đây suy ra giống như với ma trận.

## Giá trị riêng thực

Cho $X$ là một mode với giá trị riêng $\lambda$, và cho phép cả hai là số phức. Các hàm $p$, $q$ và $w$ là thực, nên liên hợp phức $\bar X$ là nghiệm của bài toán với $\bar\lambda$. Đặt $u = X$ và $v = \bar X$ vào hệ thức đối xứng:
$$ \int_a^b \bar X\,\lambda w X\,\mathrm{d}x - \int_a^b X\,\bar\lambda w \bar X\,\mathrm{d}x = \bigl(\lambda - \bar\lambda\bigr)\int_a^b w\,|X|^2\,\mathrm{d}x = 0 . $$
Hàm trọng dương, nên tích phân dương, và $\lambda = \bar\lambda$. Mọi giá trị riêng đều thực. Với sợi dây và sợi xích, $\lambda$ bằng $\omega^2$ nhân một số dương, nên $\omega^2$ là số thực. @sec:stl-rayleigh cho thấy nó còn dương, nên mỗi mode dao động với một tần số thực, không lớn dần cũng không tắt dần. Với một thanh, $\lambda$ là một tốc độ tắt, nên mỗi mode tắt dần mà không dao động.

## Tính trực giao có hàm trọng

Giờ lấy hai mode $X_m$ và $X_n$ với giá trị riêng khác nhau $\lambda_m \ne \lambda_n$. Đặt $u = X_m$ và $v = X_n$:
$$ \bigl(\lambda_m - \lambda_n\bigr)\int_a^b w\,X_m X_n\,\mathrm{d}x = 0 , \qquad \text{nên} \qquad \int_a^b w(x)\,X_m(x)\,X_n(x)\,\mathrm{d}x = 0 . $$ {#eq:stl-orthogonality}
Đây là **tính trực giao có trọng số**. Tích phân chồng của hai mode bằng không khi mỗi điểm được tính với trọng số $w$ tại điểm đó. Với một sợi dây, hàm trọng là khối lượng trên đơn vị chiều dài, nên các phần nặng được tính nhiều hơn. Không có hàm trọng thì nói chung tích phân chồng khác không.

Hàm trọng có một ý nghĩa vật lí. Một sợi dây dao động đồng thời ở hai mode có động năng $\tfrac{1}{2}\int \mu\,(\dot u_m + \dot u_n)^2\,\mathrm{d}x$. Số hạng chéo chứa $\int \mu\,X_m X_n\,\mathrm{d}x$, và tích phân này bằng không. Vậy năng lượng của một tổng các mode bằng tổng năng lượng của từng mode, và các mode không trao đổi năng lượng với nhau.

::: example ex:stl-orthogonal-knot (Hai mode của sợi dây có hai mật độ)
Kiểm tra @eq:stl-orthogonality cho hai mode đầu tiên của sợi dây trong @ex:stl-two-densities, và tìm tích phân chồng khi không có hàm trọng.

*Ước lượng.* Mode thứ hai có một nút bên trong sợi dây, còn mode thứ nhất không có. Tích của chúng đổi dấu tại nút đó, nên tích phân chồng có thể triệt tiêu.

*Lời giải.* Mode $n$ là $\sin(\theta_n x/a)$ trên nửa nhẹ và $C_n\sin\bigl(2\theta_n(L - x)/a\bigr)$ trên nửa nặng, với $C_n = \sin\theta_n/\sin 2\theta_n = 1/(2\cos\theta_n)$. Với $\cos\theta_1 = 1/\sqrt{3}$ và $\theta_2 = \pi - \theta_1$, ta được $C_1 = \sqrt{3}/2$ và $C_2 = -\sqrt{3}/2$. Trên nửa nhẹ,
$$ \mu_1\int_0^a \sin\frac{\theta_1 x}{a}\,\sin\frac{\theta_2 x}{a}\,\mathrm{d}x = \mu_1\,\frac{a}{2}\,\frac{\sin 2\theta_1}{\pi - 2\theta_1} = \qty{1.0}{g/m}\times\qty{0.191478}{m} = \qty{0.19148}{g} , $$
với $\sin 2\theta_1 = 2\sqrt{2}/3$. Trên nửa nặng, với $s = L - x$ và $C_1 C_2 = -3/4$,
$$ \mu_2\,C_1 C_2\int_0^a \sin\frac{2\theta_1 s}{a}\,\sin\frac{2\theta_2 s}{a}\,\mathrm{d}s = \qty{4.0}{g/m}\times\bigl(-\tfrac{3}{4}\bigr)\times\qty{0.063826}{m} = \qty{-0.19148}{g} . $$
Hai nửa triệt tiêu nhau, và tích phân chồng có trọng số bằng không (@fig:stl-weight). Không có hàm trọng, cũng các tích phân ấy cho $\qty{0.191478}{m} - \tfrac{3}{4}\times\qty{0.063826}{m} = \qty{0.14361}{m}$, khác không.

*Kiểm tra.* Khối lượng trên đơn vị chiều dài của nửa nặng gấp bốn, và chính thừa số đó làm hai phần bằng nhau và ngược dấu. Một sợi dây đồng chất bằng một trong hai loại dây sẽ cho kết quả không mà chẳng cần hàm trọng, như các hàm sin của Chương 7.
:::

::: figure fig:stl-weight {fig=f4-08-weight width=1}
Tính trực giao trong @ex:stl-orthogonal-knot. (a) Hai mode đầu tiên của sợi dây có hai mật độ, mode 1 màu nhấn và mode 2 nét đứt; nửa nặng được tô nền. (b) Tích $\mu X_1 X_2$ tính bằng gam trên mét (màu nhấn), có diện tích trên hai nửa là \qty{0.19148}{g} và \qty{-0.19148}{g}, và tích $X_1 X_2$ nhân với \qty{1}{g/m} (nét đứt), có tổng là \qty{0.14361}{g}. Chỉ tích có trọng số mới có tổng bằng không.
:::

## Các không điểm của mode

Các mode của sợi xích cắt trục không nhiều lần hơn khi tần số tăng, như các hàm sin của Chương 7. Mode 2 của sợi xích dài \qty{80}{cm} có một điểm đứng yên, cách đầu dưới \qty{15.18}{cm}. Mode 3 có hai, tại \qty{6.18}{cm} và \qty{32.55}{cm}, còn mode 4 có ba (@fig:stl-zeros). Các điểm đứng yên dồn về phía đầu dưới. Ở đó lực căng nhỏ, sóng chạy với tốc độ tại chỗ $\sqrt{gx}$ chậm, nên chúng ngắn.

::: figure fig:stl-zeros {fig=f4-08-zeros width=1}
Bốn mode đầu tiên của một sợi xích treo dài \qty{80}{cm}, với độ cao tính từ đầu dưới vẽ theo chiều đứng. Mode 1 (màu nhấn) không có không điểm nào bên trong sợi xích, còn các mode 2, 3 và 4 có một, hai và ba không điểm, tại các chấm. Các điểm đứng yên dồn về phía đầu dưới, nơi lực căng nhỏ. Giữa hai không điểm của một mode có một không điểm của mode kế tiếp.
:::

Cách đếm này đúng cho mọi bài toán Sturm-Liouville trên một khoảng hữu hạn: mode ứng với giá trị riêng thứ $n$ có đúng $n - 1$ không điểm bên trong. Sợi xích cho thấy vì sao. Bắt đầu ở đầu dưới với $X(0) = 1$ và đi theo nghiệm $S(\lambda x)$ lên dọc sợi xích, với một giá trị $\lambda$ chưa phải là giá trị riêng. Các không điểm của nó nằm tại $x = z_k/\lambda$. Khi $\lambda$ tăng, chúng đều dịch xuống, và mỗi lần $\lambda L$ vượt qua một không điểm $z_k$ của $S$ thì một không điểm mới đi vào từ đầu trên (@fig:stl-sweep). Đúng lúc đó nghiệm bằng không tại móc, nên nó là một mode. Vậy các giá trị riêng xếp theo thứ tự số không điểm, và giá trị riêng lớn hơn luôn có nhiều không điểm hơn. Sturm chứng minh điều này trong trường hợp tổng quát bằng cách so sánh hai phương trình, một phương trình có $\lambda$ lớn hơn. Với $\lambda$ lớn hơn, nghiệm uốn về phía trục mạnh hơn, nên nó tới mỗi không điểm sớm hơn.

::: figure fig:stl-sweep {fig=f4-08-sweep width=1}
Nghiệm $S(\lambda x)$ bắt đầu ở đầu dưới sợi xích với $X(0) = 1$, khi $\lambda$ tăng dần. (a) Nghiệm dọc sợi xích với $\lambda L = 1{,}0$, $1{,}4458$ (màu nhấn), $4{,}0$ và $7{,}6178$ (nét đứt). Tại $1{,}4458$ và $7{,}6178$ nó kết thúc ở không tại đầu trên, nên nó là một mode. (b) Số không điểm bên trong sợi xích theo $\lambda L$ từ $0$ tới $40$, một bậc thang tăng một bậc tại mỗi giá trị riêng.
:::

::: check chk:stl-eigen
1. Hai điểm đứng yên của mode 3 trên một sợi xích dài \qty{80}{cm} cách móc bao xa?
2. Mode 5 của một bài toán Sturm-Liouville có bao nhiêu không điểm bên trong khoảng?
3. Trong @ex:stl-orthogonal-knot, tích phân chồng của mode 1 và mode 2 sẽ bằng bao nhiêu nếu cả hai đoạn dây đều là \qty{1.0}{g/m}?
:::

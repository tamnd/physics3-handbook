---
title: Các cặp điều hòa và thế phức
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/03-anf-potentials.md
source_hash: "b03f1ba5"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương khẳng định rằng một hàm giải tích cho một thế và các đường sức của nó cùng một lúc. Mục này chỉ ra rằng khẳng định đó đúng, từ các phương trình Cauchy-Riemann, và đưa nó vào sử dụng. Hai phần của một hàm giải tích thỏa mãn phương trình Laplace, và các đường mức của chúng cắt nhau theo góc vuông. Với một trường trong mặt phẳng, đó là tất cả những gì một thế và các đường sức của nó cần, và kết quả là thế phức, một hàm duy nhất mà từ đó suy ra thế, các đường sức và điện trường.

## Hai hàm điều hòa

Lấy một hàm giải tích $f = u + iv$. Đạo hàm của nó cũng giải tích (math3:N5), nên $u$ và $v$ có các đạo hàm riêng liên tục mọi cấp. Lấy đạo hàm phương trình thứ nhất của @eq:anf-cr theo $x$ và phương trình thứ hai theo $y$:
$$ \frac{\partial^2 u}{\partial x^2} = \frac{\partial^2 v}{\partial x \partial y} , \qquad \frac{\partial^2 u}{\partial y^2} = -\frac{\partial^2 v}{\partial y \partial x} . $$
Các đạo hàm hỗn hợp bằng nhau, nên tổng bằng không:
$$ \nabla^2 u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0 , \qquad \nabla^2 v = 0 , $$ {#eq:anf-laplace}
đẳng thức thứ hai theo cùng cách. Một hàm thỏa mãn phương trình Laplace trong một miền là một *hàm điều hòa* (math3:N9). Vậy phần thực và phần ảo của mọi hàm giải tích đều điều hòa.

Các đường mức của hai phần cắt nhau theo góc vuông. Theo các phương trình Cauchy-Riemann, các gradient là $\nabla u = (u_x, u_y)$ và $\nabla v = (v_x, v_y) = (-u_y, u_x)$: gradient thứ hai là gradient thứ nhất quay một phần tư vòng ngược chiều kim đồng hồ. Vậy
$$ \nabla u \cdot \nabla v = 0 , \qquad |\nabla u| = |\nabla v| = |f'(z)| . $$ {#eq:anf-orthogonal}
Mỗi gradient vuông góc với đường mức của chính nó, nên đường mức $u = \text{const}$ chạy dọc theo $\nabla v$, vuông góc với đường mức $v = \text{const}$ qua cùng điểm đó. Điều này chỉ sai ở nơi $f' = 0$ và cả hai gradient triệt tiêu (@fig:anf-harmonic-pair).

::: figure fig:anf-harmonic-pair {fig=f4-01-harmonic-pair width=1}
Hai phần của $z^2$. (a) Các đường mức $u = x^2 - y^2 = -3$ tới $3$ (màu mực) và $v = 2xy = -3$ tới $3$ (màu nhấn), và điểm $Q$ nơi $u = 1$ và $v = 1$. Tại gốc tọa độ, nơi đạo hàm $2z$ bằng không, các đường mức $u = 0$ và $v = 0$ cắt nhau ở góc $45^\circ$. (b) Gần $Q$: các gradient của $u$ và $v$, vẽ bằng một phần mười độ lớn của chúng, có cùng độ dài $2|z| = 2{,}3784$ và vuông góc với nhau.
:::

::: example ex:anf-orthogonal (Một cặp điều hòa từ lũy thừa ba)
Hàm $u = x^3 - 3xy^2$ là phần thực của $z^3$. Kiểm tra rằng nó điều hòa, tìm một $v$ sao cho $u + iv$ giải tích, và kiểm tra @eq:anf-orthogonal tại điểm $(1, 2)$.

*Ước lượng.* Bạn đồng hành của $\operatorname{Re} z^3$ phải là $\operatorname{Im} z^3$, và các gradient tại $(1, 2)$ phải có độ dài $|3z^2| = 3 \times 5 = 15$.

*Lời giải.* $u_{xx} = 6x$ và $u_{yy} = -6x$, nên $\nabla^2 u = 0$. Với bạn đồng hành, phương trình Cauchy-Riemann thứ nhất đòi $v_y = u_x = 3x^2 - 3y^2$, nên $v = 3x^2 y - y^3 + g(x)$ với một hàm $g$ nào đó. Phương trình thứ hai đòi $v_x = -u_y$: $6xy + g'(x) = 6xy$, nên $g$ là một hằng số, và với $g = 0$, $v = 3x^2 y - y^3$. Thật vậy $(x + iy)^3 = x^3 - 3xy^2 + i(3x^2 y - y^3)$. Tại $(1, 2)$: $\nabla u = (3x^2 - 3y^2, -6xy) = (-9, -12)$ và $\nabla v = (6xy, 3x^2 - 3y^2) = (12, -9)$. Tích vô hướng là $-108 + 108 = 0$, và cả hai độ dài đều là $\sqrt{81 + 144} = 15$.

*Kiểm tra.* Đạo hàm là $3z^2 = 3(1 + 2i)^2 = 3(-3 + 4i) = -9 + 12i$, và $u_x + iv_x = -9 + 12i$, như nhau; độ lớn của nó là $15$.
:::

## Thế phức

Nhiều trường của vật lí không thay đổi dọc theo một hướng: trường của một dây dài, của một tấm dài tích điện, của dòng chảy dọc một kênh dài hoặc quanh một ống dài. Một trường như vậy là một trường trong mặt phẳng của một tiết diện. Trong một miền không có điện tích, thế $\phi(x, y)$ của nó thỏa mãn phương trình Laplace của F3, nên nó có thể là phần thực của một hàm giải tích. Gọi hàm đó là
$$ \Phi(z) = \phi(x, y) + i\psi(x, y) . $$ {#eq:anf-complex-potential}
Đây là **thế phức**. Phần ảo $\psi$ của nó là bạn đồng hành của $\phi$, tìm được như trong @ex:anf-orthogonal. Theo @eq:anf-orthogonal, điện trường $\mathbf{E} = -\nabla\phi$ chạy dọc theo các đường mức của $\psi$: các đường cong $\psi = \text{const}$ là các đường sức. Trong một dòng chảy, cùng hàm đó được gọi là **hàm dòng**, và các đường mức của nó là các đường dòng.

Điện trường đến từ đạo hàm. Theo các phương trình Cauchy-Riemann $\Phi' = \phi_x + i\psi_x = \phi_x - i\phi_y$, và với $E_x = -\phi_x$ và $E_y = -\phi_y$,
$$ E_x - iE_y = -\Phi'(z) , \qquad E_x + iE_y = -\overline{\Phi'(z)} , \qquad |\mathbf{E}| = |\Phi'(z)| . $$ {#eq:anf-field}
Đạo hàm cho điện trường đã bị lật thành ảnh gương của nó. Để đọc điện trường, hãy lấy liên hợp của $-\Phi'$ (@fig:anf-conjugate-field). Độ lớn không cần liên hợp: điện trường mạnh ở nơi ánh xạ $\Phi$ giãn nhiều nhất.

Hàm $\psi$ cũng đếm các đường sức. Dọc theo một bước ngắn $(\mathrm{d}x, \mathrm{d}y)$ của một đường cong, điện trường đi qua bước đó sang phía phải của nó, tính trên một đơn vị độ dài theo hướng thứ ba, là $E_x\,\mathrm{d}y - E_y\,\mathrm{d}x = -\psi_y\,\mathrm{d}y - \psi_x\,\mathrm{d}x = -\mathrm{d}\psi$. Vậy thông lượng của $\mathbf{E}$ qua một đường cong từ $A$ tới $B$ là $\psi(A) - \psi(B)$, và nó không phụ thuộc vào đường cong giữa chúng.

## Một điện tích dây

Một đường thẳng dài mang điện tích $\lambda$ trên một đơn vị độ dài có, theo định luật Gauss, một điện trường hướng ra xa đường thẳng với độ lớn $\lambda/(2\pi\varepsilon_0 s)$ ở khoảng cách $s$. Thế của nó là $\phi = -(\lambda/2\pi\varepsilon_0)\ln s$, cộng một hằng số. Vì $\ln s = \operatorname{Re} \ln z$, thế phức của một điện tích dây tại gốc tọa độ là
$$ \Phi(z) = -\frac{\lambda}{2\pi\varepsilon_0} \ln z , \qquad \phi = -\frac{\lambda}{2\pi\varepsilon_0} \ln s , \quad \psi = -\frac{\lambda}{2\pi\varepsilon_0}\,\theta . $$ {#eq:anf-line}
Các mặt đẳng thế là các đường tròn $s = \text{const}$, và các đường sức $\psi = \text{const}$ là các tia $\theta = \text{const}$ (@fig:anf-line-charge). Điện trường từ @eq:anf-field là $E_x + iE_y = (\lambda/2\pi\varepsilon_0)\,\overline{1/z} = (\lambda/2\pi\varepsilon_0)\,z/s^2$, có độ lớn $\lambda/(2\pi\varepsilon_0 s)$ và hướng ra xa đường thẳng, như phải thế. Với $\lambda = \qty{1.0}{nC/m}$, hằng số là $\lambda/(2\pi\varepsilon_0) = \qty{17.9751}{V}$ với $\varepsilon_0 = \const{epsilon_0}$, và tại $s = \qty{0.100}{m}$ điện trường bằng \qty{179.751}{V/m}.

::: figure fig:anf-line-charge {fig=f4-01-line-charge width=0.5}
Thế phức $-(\lambda/2\pi\varepsilon_0)\ln z$ của một điện tích dây dương vuông góc với trang giấy. Các mặt đẳng thế là các đường tròn (nét đứt), ở đây $s = 0{,}2$, $0{,}4$, $0{,}8$ và $1{,}6$ theo một đơn vị bất kì, cách nhau những bước thế bằng nhau; các đường sức là các tia. Qua lát cắt (màu nhấn), góc và cùng với nó là $\psi$ nhảy: $\psi$ tiến tới $-\lambda/2\varepsilon_0$ phía trên lát cắt và tới $\lambda/2\varepsilon_0$ phía dưới nó.
:::

Lát cắt của hàm lôgarit giờ có một ý nghĩa. Đi một vòng quanh đường dây, ngược chiều kim đồng hồ từ sát phía dưới lát cắt tới sát phía trên nó. Góc tăng thêm $2\pi$, nên $\psi$ giảm $2\pi \times \lambda/(2\pi\varepsilon_0) = \lambda/\varepsilon_0$, và thông lượng của $\mathbf{E}$ đi ra qua vòng khép kín là $\lambda/\varepsilon_0$. Đó là định luật Gauss cho đường dây, thu lại từ bước nhảy của $\psi$: lát cắt là nơi việc đếm các đường sức bắt đầu lại. Với $\lambda = \qty{1.0}{nC/m}$, thông lượng là $\qty{112.941}{V}$ trên một đơn vị độ dài, bằng $2\pi$ lần \qty{17.9751}{V}.

## Hai điện tích dây

Phương trình Laplace là tuyến tính, nên các thế phức cộng được với nhau. Một điện tích dây $+\lambda$ tại $z = -a$ và một điện tích dây $-\lambda$ tại $z = +a$ có
$$ \Phi(z) = -\frac{\lambda}{2\pi\varepsilon_0} \ln(z + a) + \frac{\lambda}{2\pi\varepsilon_0} \ln(z - a) = \frac{\lambda}{2\pi\varepsilon_0} \ln \frac{z - a}{z + a} . $$ {#eq:anf-pair}
Phần thực là $\phi = (\lambda/2\pi\varepsilon_0)\ln m$ với $m = |z - a|/|z + a|$. Các mặt đẳng thế là các đường cong có $m$ không đổi, đó là các đường tròn quanh mỗi điện tích, các đường tròn Apollonius, và $m = 1$ là đường thẳng $x = 0$ ở chính giữa, nơi $\phi = 0$. Phần ảo là $\psi = (\lambda/2\pi\varepsilon_0)\bigl(\arg(z - a) - \arg(z + a)\bigr)$, góc mà đoạn thẳng giữa hai điện tích chắn tại $z$, có dấu. Một đường cong trên đó góc này không đổi là một cung của một đường tròn đi qua cả hai điện tích, nên các đường sức là những cung như vậy (@fig:anf-charge-pair).

::: figure fig:anf-charge-pair {fig=f4-01-charge-pair width=1 interactive=line-charge-pair}
Điện trường của các điện tích dây $+\lambda$ tại $z = -a$ và $-\lambda$ tại $z = +a$, với $a = \qty{5.0}{cm}$, từ @eq:anf-pair. Các mặt đẳng thế $m = \tfrac{1}{8}$, $\tfrac{1}{4}$, $\tfrac{1}{2}$, $1$, $2$, $4$ và $8$ là các đường tròn (nét đứt), cách nhau những bước thế bằng nhau, và $m = 1$ là đường thẳng ở chính giữa. Các đường sức là các cung của những đường tròn đi qua cả hai điện tích. Tại $P = (3, 4)\,\unit{cm}$, điện trường $\mathbf{E}$ của @ex:anf-line-pair (màu nhấn) tiếp tuyến với đường sức qua $P$. Trong hình động, các thanh trượt đặt dấu của điện tích bên phải và khoảng cách $a$ từ mỗi điện tích tới gốc.
:::

::: example ex:anf-line-pair (Điện trường của một cặp dây)
Hai dây dài song song mang $\lambda = \qty{2.0}{nC/m}$ và $-\lambda$, tại $z = -a$ và $z = +a$ với $a = \qty{5.0}{cm}$. Tìm thế và điện trường tại $P = (3{,}0; 4{,}0)\,\unit{cm}$ từ @eq:anf-pair.

*Ước lượng.* $P$ cách dây âm \qty{4.5}{cm} và cách dây dương \qty{8.9}{cm}, nên dây âm chiếm ưu thế: thế âm và điện trường chỉ xuống dưới và sang phải, về phía dây âm. Hằng số là $\lambda/(2\pi\varepsilon_0) \approx 36$ V, và một dây đơn lẻ cho $36/0{,}045 \approx \qty{800}{V/m}$ ở \qty{4.5}{cm}.

*Lời giải.* Gọi $K = \lambda/(2\pi\varepsilon_0) = \qty{2.0e-9}{C/m}/(2\pi \times \const{epsilon_0}) = \qty{35.9502}{V}$. Tính bằng mét, $|P - a| = |-0{,}02 + 0{,}04i| = \qty{0.044721}{m}$ và $|P + a| = |0{,}08 + 0{,}04i| = \qty{0.089443}{m}$, nên $m = \tfrac{1}{2}$ và $\phi(P) = K \ln \tfrac{1}{2} = \qty{-24.9188}{V}$. Đạo hàm của @eq:anf-pair là
$$ \Phi'(z) = K\Bigl(\frac{1}{z - a} - \frac{1}{z + a}\Bigr) = \frac{2aK}{z^2 - a^2} . $$
Tại $P$, $P^2 = (0{,}03 + 0{,}04i)^2 = -0{,}0007 + 0{,}0024i$ tính bằng \unit{m^2}, và $P^2 - a^2 = -0{,}0032 + 0{,}0024i$. Vậy $\Phi'(P) = 0{,}1K/(-0{,}0032 + 0{,}0024i) = K(-20 - 15i)$ trên mét. Theo @eq:anf-field, $E_x + iE_y = -\overline{\Phi'(P)} = K(20 - 15i)$ trên mét (@fig:anf-conjugate-field): $\mathbf{E} = (719{,}004; -539{,}253)\,\unit{V/m}$, có độ lớn $25K$ trên mét $= \qty{898.755}{V/m}$, ở góc $36{,}87^\circ$ dưới trục $x$.

*Kiểm tra.* Cộng điện trường của hai dây, từng dây một. Dây dương cho $K(P + a)/|P + a|^2 = K(0{,}08 + 0{,}04i)/0{,}008 = K(10 + 5i)$ trên mét, hướng ra xa nó. Dây âm cho $-K(P - a)/|P - a|^2 = -K(-0{,}02 + 0{,}04i)/0{,}002 = K(10 - 20i)$ trên mét, hướng về phía nó. Tổng là $K(20 - 15i)$ trên mét, như đã tìm. Ước lượng một điện trường gần \qty{800}{V/m}, hướng xuống dưới và sang phải, là khớp.
:::

::: figure fig:anf-conjugate-field {fig=f4-01-conjugate-field width=0.5}
Điện trường từ đạo hàm của thế phức, tại điểm $P$ của @ex:anf-line-pair, theo đơn vị $K = \lambda/2\pi\varepsilon_0$ trên mét. Đạo hàm $\Phi'(P) = -20 - 15i$, liên hợp của nó $-20 + 15i$ (ảnh gương qua trục thực, nét đứt), và điện trường $E_x + iE_y = 20 - 15i$ (màu nhấn), là liên hợp quay nửa vòng. Độ dài của $\mathbf{E}$ là $25$, hay \qty{898.76}{V/m}.
:::

Điểm $P$ nằm trên mặt đẳng thế $m = \tfrac{1}{2}$, đường tròn có tâm $\tfrac{5}{3}a$ và bán kính $\tfrac{4}{3}a$ ở phía dây âm. Nó cũng nằm trên đường tròn $|z| = a$, đường sức rời dây dương đi thẳng lên trên, và điện trường tìm được tiếp tuyến với đường tròn đó: $(20, -15)$ vuông góc với bán kính $(3, 4)$.

::: check chk:anf-potentials
1. Hàm $u = x^2 + y^2$ có điều hòa không? Hàm $u = e^{-y}\cos x$ thì sao?
2. Viết thế phức của một điện tích dây $\lambda$ tại điểm $z = 2i$.
3. Một thế phức là $\Phi = -E_0 z$ với một hằng số thực $E_0$. Tìm điện trường, các mặt đẳng thế và các đường sức.
4. Với điện tích dây của @eq:anf-line với $\lambda = \qty{1.0}{nC/m}$, tìm thông lượng của $\mathbf{E}$, trên một đơn vị độ dài, qua phần tư đường tròn từ $\theta = 0$ tới $\theta = \pi/2$.
:::

---
title: Đạo hàm phức
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/02-anf-derivative.md
source_hash: "092e5a24"
translator: agent
reviewed_by: ""
---

Một hàm thực có đạo hàm tại $x_0$ nếu thương $(f(x_0 + h) - f(x_0))/h$ dừng lại ở một số khi $h$ co lại, từ bên trái và từ bên phải. Một bước phức $h$ có thể đến từ mọi hướng của mặt phẳng, nên một đạo hàm phức đòi hỏi nhiều hơn. Mục này tìm điều nó đòi hỏi, hai phương trình giữa các đạo hàm riêng của $u$ và $v$, và điều nó mang lại: một ánh xạ quay và giãn mỗi hình vuông nhỏ mà không uốn cong nó.

## Thương sai phân

Đạo hàm phức của $f$ tại $z_0$ là
$$ f'(z_0) = \lim_{h \to 0} \frac{f(z_0 + h) - f(z_0)}{h} , $$ {#eq:anf-derivative}
trong đó $h$ là số phức và giới hạn phải như nhau với mọi cách $h$ tiến tới $0$. Hãy thử với hai hàm tại $z_0 = 1 + 0{,}5i$ với các bước dài $0{,}2$ theo ba hướng (@fig:anf-difference-quotient).

Với $f = z^2$, thương là $\bigl((z_0 + h)^2 - z_0^2\bigr)/h = 2z_0 + h$. Ba bước cho $2{,}2 + i$, $2{,}141421 + 1{,}141421i$ và $2 + 1{,}2i$, đều cách $2z_0 = 2 + i$ không quá $0{,}2$, và khi $h$ co lại chúng tiến sát tới nó từ mọi phía. Vậy $f'(z_0) = 2z_0$, quy tắc của giải tích thực.

Với số phức liên hợp $f = \bar{z} = x - iy$, thương là $\bar{h}/h$. Với $h = |h|e^{i\alpha}$, nó bằng $e^{-2i\alpha}$, không hề phụ thuộc vào độ dài của $h$. Bước dọc trục thực cho $1$, bước ở góc $45^\circ$ cho $-i$, bước lên trên cho $-1$. Dù $h$ nhỏ đến đâu, thương vẫn nằm trên đường tròn đơn vị và phụ thuộc vào hướng. Hàm liên hợp không có đạo hàm phức ở đâu cả, mặc dù hai phần $x$ và $-y$ của nó trơn như các hàm thực có thể trơn.

::: figure fig:anf-difference-quotient {fig=f4-01-difference-quotient width=0.8}
Thương sai phân từ ba hướng. (a) Các bước $h$ dài $0{,}2$ từ $z_0 = 1 + 0{,}5i$ ở các góc $0$, $45^\circ$ và $90^\circ$. (b) Các thương trong mặt phẳng các giá trị của chúng. Với $\bar{z}$ chúng là $1$, $-i$ và $-1$, trên đường tròn đơn vị, với mọi độ dài của $h$. Với $z^2$ (màu nhấn) chúng nằm trên đường tròn nét đứt bán kính $0{,}2$ quanh $2 + i$, đường tròn này co về điểm đó khi $h \to 0$.
:::

## Các phương trình Cauchy-Riemann

Viết $f = u + iv$ và cho $h$ đi tới dọc hai trục. Một bước thực $h$ cho các đạo hàm riêng theo $x$:
$$ f'(z_0) = \frac{\partial u}{\partial x} + i\,\frac{\partial v}{\partial x} . $$
Một bước ảo $h = ik$, với $k$ thực, chia cho $i$:
$$ f'(z_0) = \frac{1}{i}\Bigl(\frac{\partial u}{\partial y} + i\,\frac{\partial v}{\partial y}\Bigr) = \frac{\partial v}{\partial y} - i\,\frac{\partial u}{\partial y} . $$
Nếu đạo hàm tồn tại, hai kết quả bằng nhau. Phần thực và phần ảo của chúng cho các *phương trình Cauchy-Riemann* (math3:N5):
$$ \frac{\partial u}{\partial x} = \frac{\partial v}{\partial y} , \qquad \frac{\partial v}{\partial x} = -\frac{\partial u}{\partial y} . $$ {#eq:anf-cr}
Các phương trình này là cần cho một đạo hàm. Với một điều kiện, chúng cũng là đủ: nếu $u$ và $v$ có các đạo hàm riêng cấp một liên tục trong một miền quanh $z_0$ và thỏa mãn @eq:anf-cr ở đó, thì giới hạn @eq:anf-derivative tồn tại với mọi hướng tiến tới, và $f'(z) = u_x + iv_x$ tại mỗi điểm của miền. Chứng minh có trong math3:N5.

Một hàm có đạo hàm phức tại mọi điểm của một miền mở là một *hàm giải tích* trong miền đó (math3:N5). Các đa thức là giải tích trong toàn mặt phẳng, $1/z$ ở mọi nơi trừ $0$, và $\ln z$ và $\sqrt{z}$ ở mọi nơi ngoài lát cắt của chúng. Các quy tắc của giải tích thực vẫn đúng, với cùng các chứng minh: tổng, tích, thương và quy tắc dây chuyền, $(z^n)' = nz^{n-1}$, $(e^z)' = e^z$ và $(\ln z)' = 1/z$ ngoài lát cắt.

::: example ex:anf-cr-test (Ba hàm qua phép thử)
Thử $z^2$, $\bar{z}$ và $|z|^2$ bằng các phương trình Cauchy-Riemann. Mỗi hàm giải tích ở đâu, và đạo hàm là gì?

*Ước lượng.* Các thương của @fig:anf-difference-quotient gợi ý rằng $z^2$ qua được với $f' = 2z$ còn $\bar{z}$ không qua. Hàm $|z|^2 = z\bar{z}$ chứa một $\bar{z}$, nên nó cũng không qua, ít nhất là ở xa $0$.

*Lời giải.* Với $z^2$, từ @eq:anf-square-parts, $u = x^2 - y^2$ và $v = 2xy$: $u_x = 2x = v_y$ và $v_x = 2y = -u_y$. Cả hai phương trình đúng ở mọi nơi, các đạo hàm riêng liên tục, và $f' = u_x + iv_x = 2x + 2iy = 2z$. Với $\bar{z}$, $u = x$ và $v = -y$: $u_x = 1$ nhưng $v_y = -1$, nên phương trình thứ nhất sai tại mọi điểm. Với $|z|^2$, $u = x^2 + y^2$ và $v = 0$: phương trình thứ nhất đòi $2x = 0$ và phương trình thứ hai đòi $0 = -2y$. Cả hai đúng tại $z = 0$ và không ở đâu khác. Đạo hàm tồn tại tại $0$, ở đó nó bằng $0$, nhưng không có miền nào quanh $0$ trong đó nó tồn tại, nên $|z|^2$ không giải tích ở đâu cả.

*Kiểm tra.* Tại $0$ thương của $|z|^2$ là $|h|^2/h = \bar{h}$, tiến tới $0$ từ mọi hướng: đạo hàm ở đó bằng $0$, như đã tìm. Tại $z_0 = 1$ thương là $(|1 + h|^2 - 1)/h = (h + \bar{h} + |h|^2)/h$, bằng $2 + h$ với một bước thực và $|h|^2/h = -ik$ với $h = ik$: các giới hạn $2$ và $0$ khác nhau.
:::

## Quay và giãn

Gần một điểm nơi $f$ giải tích,
$$ f(z_0 + h) \approx f(z_0) + f'(z_0)\,h , $$ {#eq:anf-linear}
với sai số co lại nhanh hơn $|h|$. Viết đạo hàm ở dạng cực, $f'(z_0) = |f'(z_0)|\,e^{i\beta}$. Nhân bước $h$ với nó sẽ giãn $h$ theo hệ số $|f'(z_0)|$ và quay nó một góc $\beta$, cùng một phép giãn và cùng một phép quay cho mọi hướng của $h$. Vậy một hình vuông nhỏ tại $z_0$ đi tới một hình vuông, bị giãn và bị quay (@fig:anf-turn-stretch), và một góc giữa hai đường cong qua $z_0$ đi tới cùng góc đó giữa ảnh của chúng. Một ánh xạ có tính chất này, tại mỗi điểm nơi $f' \ne 0$, là một *ánh xạ bảo giác* (math3:N5). Điều này trả lời câu hỏi thứ hai của @fig:anf-predict: qua $z^2$ hình vuông nhỏ vẫn gần một hình vuông.

::: figure fig:anf-turn-stretch {fig=f4-01-turn-stretch width=1 interactive=turn-stretch}
Một hình vuông nhỏ qua $z^2$ và qua $\bar{z}$. (a) Hình vuông cạnh $0{,}2$ có tâm tại $z_0 = 1 + 0{,}5i$, với cạnh dưới $h_1$ và cạnh trái $h_2$. (b) Ảnh của nó qua $z^2$ (tô bóng) và qua ánh xạ tuyến tính @eq:anf-linear với $f'(z_0) = 2 + i$ (nét đứt): một hình vuông, giãn theo hệ số $|2 + i| = 2{,}236$ và quay $26{,}57^\circ$. (c) Ảnh của nó qua $\bar{z}$: một hình vuông cùng kích thước, bị lật gương. Trong hình động, hãy kéo $z_0$ và thay đổi kích thước của hình vuông.
:::

Với $z^2$ tại $z_0 = 1 + 0{,}5i$ đạo hàm là $2z_0 = 2 + i$, với $|2 + i| = \sqrt{5} = 2{,}236068$ và góc $\arctan 0{,}5 = 26{,}565^\circ$ (@fig:anf-turn-stretch). Ảnh của hình vuông cạnh $0{,}2$ là một hình gần vuông có cạnh gần $0{,}447$, quay một góc như vậy; các cạnh của nó cong đi một chút, đó là sai số của @eq:anf-linear, và độ cong co lại nhanh hơn hình vuông. Hàm liên hợp cũng giữ nguyên độ dài và độ lớn của các góc, nhưng nó lật gương hình vuông: $h_2$ cách $h_1$ một phần tư vòng ngược chiều kim đồng hồ, còn ảnh của nó cách ảnh của $h_1$ một phần tư vòng theo chiều kim đồng hồ. Một phép lật gương không phải là phép nhân với một số phức, và đây là đạo hàm mà @fig:anf-difference-quotient không tìm thấy.

Cùng hình đó giải thích các parabol của @fig:anf-square-map. Các đường lưới cắt nhau theo góc vuông, $z^2$ giữ nguyên các góc ở mọi nơi có $2z \ne 0$, nên ảnh của chúng cũng cắt nhau theo góc vuông. Tại $z = 0$ đạo hàm bằng $0$ và các góc tăng gấp đôi.

::: example ex:anf-exp-turn (Phép quay của hàm mũ)
Tìm phép giãn và phép quay của $w = e^z$ tại $z_0 = 1 + i$. Thử câu trả lời bằng thương @eq:anf-derivative với các bước $h = 0{,}01$ và $h = 0{,}01i$.

*Ước lượng.* Đạo hàm của $e^z$ là $e^z$, với độ lớn $e^x$ và góc $y$. Tại $z_0$ phép giãn phải là $e \approx 2{,}7$ và phép quay là $1$ radian, gần $57^\circ$.

*Lời giải.* $f'(z_0) = e^{1 + i} = e(\cos 1 + i \sin 1) = 1{,}468694 + 2{,}287355i$. Độ lớn của nó là $e = 2{,}718282$, và góc của nó là \qty{1}{rad}, hay $57{,}2958^\circ$. Một hình vuông nhỏ tại $1 + i$ ra lớn hơn $2{,}718282$ lần và quay $57{,}2958^\circ$. Với các thương, chia cho $e^{z_0}$: thương chia cho $e^{z_0}$ là $(e^h - 1)/h$. Với $h = 0{,}01$ nó bằng $1{,}005017$, và với $h = 0{,}01i$ nó bằng $(\cos 0{,}01 - 1 + i \sin 0{,}01)/(0{,}01i) = 0{,}999983 + 0{,}005000i$, có độ lớn $0{,}999996$ và góc $0{,}2865^\circ$. Cả hai đều cách $1$ không quá $0{,}006$, như đạo hàm đòi hỏi.

*Kiểm tra.* Theo chuỗi của F3, $(e^h - 1)/h = 1 + h/2 + h^2/6 + \cdots$, nên hai thương khác $1$ một lượng gần $h/2$: $0{,}005$ theo hướng thực và $0{,}005i$ theo hướng ảo. Các giá trị ở trên cho thấy cả hai.
:::

::: check chk:anf-derivative
1. Hàm nào trong các hàm sau giải tích trong toàn mặt phẳng: $z^3$, $\operatorname{Re} z$, $e^{-z}$, $z + \bar{z}$?
2. Tính đạo hàm của $z^3$ tại $z = 1 + i$.
3. Tìm phép giãn và phép quay của $w = 1/z$ tại $z = 2$.
4. Chỉ ra rằng $u = e^x \cos y$ và $v = e^x \sin y$ thỏa mãn các phương trình Cauchy-Riemann, và gọi tên hàm $u + iv$.
:::

---
title: Phương trình Euler-Lagrange
source: content/F4-mathematical-methods-for-physics-ii/13-variations/02-var-euler-lagrange.md
source_hash: "6d6b408b"
translator: agent
reviewed_by: ""
---

Họ máng của @sec:var-functionals tìm được parabol tốt nhất, nhưng không họ nào chứa mọi đường cong. Với một hàm $f(x)$, ta không thử từng giá trị: ta đặt $f' = 0$ rồi giải. Liệu có một phương trình giống $f' = 0$ cho đường đi tốt nhất? Mục này tìm phương trình ấy từ một thay đổi nhỏ của đường đi, và đưa ra hai lối tắt cho các phiếm hàm thường gặp. Sau đó nó dùng thay đổi bậc hai để phân biệt cực tiểu với yên ngựa.

## Một thay đổi nhỏ của đường đi

Xét đường đi $y(x)$ có hai đầu cố định tại $x_1$ và $x_2$, cùng một thay đổi $\eta(x)$ với $\eta(x_1) = \eta(x_2) = 0$ (@fig:var-variation). Dọc theo đường đi đã đổi, hàm dưới dấu tích phân của @eq:var-functional là $F(x, y + \varepsilon\eta, y' + \varepsilon\eta')$. Lấy đạo hàm @eq:var-j-eps theo $\varepsilon$ dưới dấu tích phân, theo quy tắc đạo hàm hàm hợp, rồi đặt $\varepsilon = 0$:

$$ \frac{\mathrm{d}J}{\mathrm{d}\varepsilon}\Big|_0 = \int_{x_1}^{x_2} \Bigl(\frac{\partial F}{\partial y}\,\eta + \frac{\partial F}{\partial y'}\,\eta'\Bigr)\,\mathrm{d}x . $$

Ở đây $\partial F/\partial y'$ là đạo hàm của $F$ theo số thứ ba, tức độ dốc, khi giữ $x$ và $y$ cố định. Số hạng thứ hai chứa $\eta'$ chứ không phải $\eta$. Lấy tích phân từng phần số hạng ấy:

$$ \int_{x_1}^{x_2} \frac{\partial F}{\partial y'}\,\eta'\,\mathrm{d}x = \Bigl[\frac{\partial F}{\partial y'}\,\eta\Bigr]_{x_1}^{x_2} - \int_{x_1}^{x_2} \frac{\mathrm{d}}{\mathrm{d}x}\Bigl(\frac{\partial F}{\partial y'}\Bigr)\,\eta\,\mathrm{d}x . $$

Biểu thức trong ngoặc vuông bằng không, vì $\eta$ bằng không ở cả hai đầu. Vậy

$$ \frac{\mathrm{d}J}{\mathrm{d}\varepsilon}\Big|_0 = \int_{x_1}^{x_2} \Bigl(\frac{\partial F}{\partial y} - \frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'}\Bigr)\,\eta\,\mathrm{d}x . $$ {#eq:var-first-variation}

Độ thay đổi bậc nhất của $J$, bằng $\varepsilon$ nhân biểu thức này, là *biến phân bậc nhất* $\delta J$. Nó là độ dốc của $J$ theo hướng $\eta$, giống như $\nabla f\cdot\hat{\mathbf{u}}$ là độ dốc của một hàm theo hướng $\hat{\mathbf{u}}$. Biểu thức trong ngoặc dưới dấu tích phân đóng vai trò của gradient.

::: figure fig:var-variation {fig=f4-13-variation width=0.8}
Đường đi $y(x)$ (màu mực) và đường đi đã đổi $y + \varepsilon\eta$ (màu nhấn) giữa cùng hai đầu. Bên dưới là thay đổi $\eta(x)$, bằng không tại $x_1$ và tại $x_2$. Một bướu của $\eta$ gần vị trí $x_0$ dò biểu thức trong ngoặc của @eq:var-first-variation tại đó.
:::

## Phương trình

Trên đường đi dừng, @eq:var-first-variation bằng không với mọi $\eta$. Giả sử biểu thức trong ngoặc dương tại vị trí $x_0$ nào đó. Vì liên tục, nó dương trên một đoạn ngắn quanh $x_0$. Khi đó một bướu $\eta$ dương trên đoạn ấy và bằng không bên ngoài sẽ làm tích phân dương. Vậy biểu thức trong ngoặc phải bằng không tại mọi $x$:

$$ \frac{\mathrm{d}}{\mathrm{d}x}\Bigl(\frac{\partial F}{\partial y'}\Bigr) - \frac{\partial F}{\partial y} = 0 . $$ {#eq:var-euler-lagrange}

Đây là *phương trình Euler-Lagrange*. Đạo hàm $\mathrm{d}/\mathrm{d}x$ tác động dọc theo đường đi, lên $x$, lên $y(x)$ và lên $y'(x)$ trong $\partial F/\partial y'$, nên phương trình chứa $y''$. Đó là phương trình vi phân cấp hai cho đường đi dừng, và hai đầu cố định cho hai hằng số của nó. Như vậy phép tính biến phân biến việc tìm kiếm giữa mọi đường cong thành một phương trình vi phân, công cụ của F3, Chương 12 và 13.

## Hai lối tắt

Có hai kiểu $F$ gặp đi gặp lại, và với cả hai, phương trình hạ được xuống cấp một.

Nếu $F$ không chứa $y$ thì $\partial F/\partial y = 0$, và @eq:var-euler-lagrange nói rằng $\partial F/\partial y'$ không đổi dọc theo đường đi:

$$ \frac{\partial F}{\partial y'} = C . $$ {#eq:var-first-integral-y}

Nếu $F$ không chứa $x$, nhân @eq:var-euler-lagrange với $y'$. Dọc theo đường đi, $\mathrm{d}F/\mathrm{d}x = (\partial F/\partial y)\,y' + (\partial F/\partial y')\,y''$, không có số hạng nào theo $x$. Vậy

$$ \frac{\mathrm{d}}{\mathrm{d}x}\Bigl(F - y'\frac{\partial F}{\partial y'}\Bigr) = \frac{\partial F}{\partial y}\,y' + \frac{\partial F}{\partial y'}\,y'' - y''\frac{\partial F}{\partial y'} - y'\frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'} = -y'\Bigl(\frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'} - \frac{\partial F}{\partial y}\Bigr) = 0 , $$

và trên đường đi dừng

$$ F - y'\frac{\partial F}{\partial y'} = C . $$ {#eq:var-first-integral-x}

Mỗi đẳng thức này là một *tích phân đầu*: một phương trình cấp một, với một hằng số đã tìm được. Thời gian đi @eq:var-time và năng lượng của sợi xích @eq:var-chain-energy đều không chứa $x$, nên @eq:var-first-integral-x dùng được cho cả hai, ở @sec:var-brachistochrone và @sec:var-constraints.

## Đường ngắn nhất trong mặt phẳng

Độ dài @eq:var-length có $F = \sqrt{1 + y'^2}$, không chứa cả $x$ lẫn $y$. Theo @eq:var-first-integral-y,

$$ \frac{\partial F}{\partial y'} = \frac{y'}{\sqrt{1 + y'^2}} = C , $$

nên $y'$ như nhau ở mọi nơi và đường đi là một đường thẳng. Qua hai đầu của máng ở đầu chương, đó là $y = x/2$, tức máng thẳng dài \qty{2.24}{m}. Đến đây ta đã chắc nó là một đường đi dừng. Nó có phải là đường ngắn nhất không? Một đường đi dừng có thể là cực tiểu, cực đại hay yên ngựa, và biến phân bậc nhất không phân biệt được chúng.

## Thay đổi bậc hai

Khai triển $J(\varepsilon)$ thêm một bậc. Trên đường đi dừng, đạo hàm bậc nhất bằng không, và

$$ J(\varepsilon) - J(0) = \frac{\varepsilon^2}{2}\int_{x_1}^{x_2} \Bigl(\frac{\partial^2 F}{\partial y^2}\,\eta^2 + 2\frac{\partial^2 F}{\partial y\,\partial y'}\,\eta\eta' + \frac{\partial^2 F}{\partial y'^2}\,\eta'^2\Bigr)\,\mathrm{d}x $$ {#eq:var-second-variation}

nếu bỏ qua các số hạng cỡ $\varepsilon^3$. Đây là chuỗi Taylor của F3, Chương 2, viết cho ba số tại mỗi $x$ rồi cộng dọc theo đường đi. Nếu tích phân dương với mọi thay đổi $\eta$, đường đi là cực tiểu so với các đường đi gần nó. Nếu nó dương với một số thay đổi và âm với những thay đổi khác, đường đi là yên ngựa.

Số hạng cuối thường quyết định. Một thay đổi dao động nhanh, gồm nhiều bướu nhỏ, giữ $\eta$ nhỏ nhưng làm $\eta'$ lớn. Thay đổi như vậy chỉ làm $J$ tăng được nếu $\partial^2F/\partial y'^2 \ge 0$ trên suốt đường đi. Đó là điều kiện Legendre cho cực tiểu. Điều kiện này cần, nhưng chưa đủ. Một thay đổi dài và chậm vẫn có thể làm $J$ giảm qua hai số hạng kia. Chẳng hạn như đi vòng phía xa theo một đường tròn lớn trên quả địa cầu. M3, Chương 3 gặp điều tương tự trong cơ học: đường đi kéo dài hơn nửa chu kì của một dao động tử là yên ngựa.

Với độ dài, $F$ chỉ chứa $y'$, nên chỉ có số hạng cuối, với $\partial^2F/\partial y'^2 = (1 + y'^2)^{-3/2}$. Biểu thức này dương, nên tích phân dương với mọi thay đổi khác không. Đường thẳng ngắn hơn mọi đường đi gần nó, như ai cũng tin, và giờ ta biết vì sao.

::: example ex:var-bend (Uốn cong đường thẳng)
*Bài toán.* Uốn máng thẳng $y = x/2$ từ $(0, 0)$ đến $(\qty{2.0}{m}, \qty{1.0}{m})$ thành $y = x/2 + \varepsilon\sin(\pi x/2)$, với $x$ tính bằng mét. Dùng @eq:var-second-variation để tìm máng dài thêm bao nhiêu, và so với độ dài chính xác khi $\varepsilon = \qty{0.10}{m}$.

*Lời giải.* Ở đây $\eta = \sin(\pi x/2)$ và $\eta' = (\pi/2)\cos(\pi x/2)$, còn $1 + y'^2 = 1{,}25$ ở mọi nơi trên máng thẳng. Chỉ có số hạng cuối của @eq:var-second-variation:

$$ L(\varepsilon) - L(0) = \frac{\varepsilon^2}{2}\int_0^2 \frac{(\pi/2)^2\cos^2(\pi x/2)}{1.25^{3/2}}\,\mathrm{d}x = \frac{\varepsilon^2}{2}\times\frac{\pi^2/4}{1.25^{3/2}} = 0.883\,\varepsilon^2 , $$

với $\varepsilon$ tính bằng mét, vì trên hai mét ấy $\cos^2$ có trung bình $\tfrac12$. Với $\varepsilon = \qty{0.10}{m}$, máng dài thêm \qty{8.83}{mm}. Từ @eq:var-length, máy tính cho độ dài chính xác của máng đã uốn là \qty{2.2449}{m}, hơn $\sqrt 5$ mét đúng \qty{8.83}{mm}.

*Kiểm tra.* Số hạng bậc nhất là $\int (y'/\sqrt{1{,}25})\,\eta'\,\mathrm{d}x$, bằng một hằng số nhân $\eta(2) - \eta(0) = 0$, đúng như phải thế trên đường đi dừng. Uốn \qty{0.20}{m} làm máng dài thêm \qty{35.3}{mm}, gấp bốn lần, và giá trị chính xác cũng là \qty{35.3}{mm}. Uốn xuống, $\varepsilon < 0$, làm máng dài thêm đúng bằng khi uốn lên.
:::

@fig:var-bend cho thấy điều đó với nhiều cách uốn. Độ dài thêm theo $\varepsilon$ là một parabol chạm mức không với độ dốc bằng không. Đáy phẳng ấy chính là ý nghĩa của đường đi dừng.

::: figure fig:var-bend {fig=f4-13-bend width=1 interactive=var-bend}
(a) Máng thẳng của @ex:var-bend (màu mực) và bốn máng đã uốn, $\varepsilon = \pm\qty{0.10}{m}$ và $\pm\qty{0.20}{m}$. (b) Độ dài thêm theo $\varepsilon$: giá trị chính xác từ @eq:var-length (nét liền) và $0{,}883\,\varepsilon^2$ từ biến phân bậc hai (nét đứt). Hai đường khớp nhau trong phạm vi \qty{0.2}{mm} với độ uốn đến \qty{0.30}{m}. Trong hình động, hãy chọn $\varepsilon$ và xem máng cùng độ dài thêm của nó.
:::

::: check chk:var-euler-lagrange
1. Viết phương trình Euler-Lagrange cho $F = y'^2 + y^2$, và tìm các nghiệm của nó.
2. Hãy nêu lối tắt mà $F = y\sqrt{1 + y'^2}$ cho phép dùng, và viết tích phân đầu.
3. Với thời gian đi @eq:var-time, tìm $\partial^2F/\partial y'^2$. Xét xem điều kiện Legendre có đúng trên mọi máng không.
:::

---
title: Phương trình trên lưới
source: content/F4-mathematical-methods-for-physics-ii/06-pde/06-pde-grids.md
source_hash: "960fe4c7"
translator: agent
reviewed_by: ""
---

Bức tường có cửa sổ, tấm phẳng có lỗ thủng và lớp đất có hệ số khuếch tán đổi theo độ sâu không có công thức nào cho nghiệm. Máy tính vẫn giải được chúng. Nó chỉ giữ giá trị tại các điểm của một lưới, và thay mỗi đạo hàm bằng hiệu của các giá trị lân cận. Mục này dựng các sai phân và giải phương trình Laplace bằng các lượt quét lặp lại. Sau đó nó tìm bước thời gian giữ cho phương trình nhiệt trên lưới khỏi bùng nổ.

## Sai phân bậc hai

Gọi các điểm lưới là $x_i = ih$, với khoảng cách $h$, và viết $u_i = u(x_i)$. Chuỗi Taylor quanh $x_i$ cho $u_{i \pm 1} = u_i \pm hu' + \tfrac{1}{2}h^2u'' \pm \tfrac{1}{6}h^3u''' + \tfrac{1}{24}h^4u'''' + \dots$. Cộng hai chuỗi lại, các số hạng bậc lẻ triệt tiêu:

$$ \frac{u_{i+1} - 2u_i + u_{i-1}}{h^2} = u''(x_i) + \frac{h^2}{12}\,u''''(x_i) + \dots $$ {#eq:pde-second-difference}

Sai số giảm theo $h^2$, nên khoảng cách giảm một nửa thì sai số còn một phần tư. Với hàm bậc hai, đạo hàm bậc bốn bằng không, và sai phân là chính xác: $u = x^2$ cho $\bigl((i+1)^2 - 2i^2 + (i-1)^2\bigr)h^2/h^2 = 2$.

Sai phân bậc hai đọc độ cong theo đúng cách của phương trình. Nó so $u_i$ với trung bình của hai điểm bên cạnh, và nó âm tại chỗ lồi, như $u''$.

## Năm điểm trên mặt phẳng

Trên lưới vuông có khoảng cách $h$ theo cả hai chiều, hai sai phân bậc hai cộng lại thành toán tử Laplace năm điểm (@fig:pde-stencil):

$$ \nabla^2 u \approx \frac{u_\mathrm{E} + u_\mathrm{W} + u_\mathrm{N} + u_\mathrm{S} - 4u_\mathrm{P}}{h^2} , $$ {#eq:pde-five-point}

với điểm P và các điểm lân cận ở phía đông, tây, bắc và nam. Phương trình Laplace trên lưới đặt biểu thức này bằng không, nên

$$ u_\mathrm{P} = \tfrac{1}{4}\bigl(u_\mathrm{E} + u_\mathrm{W} + u_\mathrm{N} + u_\mathrm{S}\bigr) . $$

Mỗi giá trị là trung bình của bốn điểm lân cận. Đây là quy tắc giá trị trung bình của @sec:pde-laplace trên đường tròn nhỏ nhất mà lưới có. Nó cũng cho nghiệm trên lưới không có cực đại bên trong, như phương trình thật.

::: figure fig:pde-stencil {fig=f4-06-stencil width=1}
Sai phân trên lưới. (a) Trong một chiều, sai phân bậc hai dùng một điểm và hai điểm bên cạnh, với trọng số $1$, $-2$ và $1$ chia cho $h^2$. Với một parabol (màu nhấn), dây cung qua hai điểm ngoài nằm trên điểm giữa đúng $\tfrac{1}{2}h^2u''$. (b) Toán tử Laplace năm điểm trên lưới vuông có khoảng cách $h$. Điểm P có trọng số $-4$, còn các điểm lân cận E, W, N và S có trọng số $1$.
:::

## Hồi phục

Quy tắc trung bình gợi ra một cách giải. Đoán các giá trị bên trong, rồi thay mỗi giá trị bằng trung bình của bốn điểm lân cận, và quét lại nhiều lần: đó là phương pháp Jacobi. Lewis Fry Richardson đã dùng những lượt quét như vậy, làm bằng tay, để tính ứng suất trong một con đập vào năm 1911 [@richardson1911].

Lấy một tấm vuông có ba cạnh ở \qty{20}{°C} và cạnh thứ tư ở \qty{60}{°C}, và cho mọi giá trị bên trong bắt đầu từ \qty{20}{°C}. Tâm phải dừng ở \qty{30}{°C}. Quay tấm một góc vuông ba lần, và cộng bốn bài toán lại. Mọi cạnh của tổng đều ở $60 + 3\times20 = \qty{120}{°C}$, nên tổng bằng \qty{120}{°C} ở mọi nơi. Mỗi lần quay cho tâm cùng một giá trị, tức một phần tư số đó. Với 8 khoảng trên mỗi cạnh, tâm ở \qty{22.968}{°C} sau 10 lượt quét, \qty{29.698}{°C} sau 50 lượt và \qty{29.994}{°C} sau 100 lượt (@fig:pde-relax).

Cần bao nhiêu lượt quét là đủ? Sau vài lượt đầu, sai số giảm cùng một thừa số ở mỗi lượt. Với $n$ khoảng trên một cạnh, thừa số là $\cos(\pi/n)$, bằng $0{,}92388$ với 8 khoảng và $0{,}98079$ với 16 khoảng. Với 8 khoảng, tâm cách đáp số dưới \qty{0.1}{K} sau 64 lượt quét, và với 16 khoảng là sau 262 lượt. Khi $n$ lớn, thừa số xấp xỉ $1 - \pi^2/(2n^2)$, nên khoảng cách giảm một nửa thì cần số lượt quét gấp bốn, mỗi lượt trên số điểm gấp bốn. Có những phương pháp tốt hơn, nhưng lượt quét đơn giản cho thấy ý tưởng.

::: figure fig:pde-relax {fig=f4-06-relax width=1}
Các lượt quét Jacobi trên một tấm vuông có một cạnh ở \qty{60}{°C} và ba cạnh ở \qty{20}{°C}. (a) Nhiệt độ theo \unit{°C} trên lưới 8 khoảng sau 100 lượt quét, đã làm tròn, với cạnh nóng ở trên. Mỗi giá trị bên trong gần bằng trung bình của bốn điểm lân cận, và tâm (màu nhấn) ở \qty{30}{°C}. (b) Tâm theo số lượt quét, với 8 khoảng (màu nhấn) và 16 khoảng (nét đứt). Cả hai đều tăng tới \qty{30}{°C}, nhưng lưới mịn hơn cần khoảng gấp bốn số lượt quét.
:::

## Một bước thời gian

Phương trình nhiệt còn cần một bước theo thời gian. Gọi $u_i^n$ là giá trị tại $x_i$ và thời điểm $t_n = n\,\Delta t$. Thay $\partial u/\partial t$ bằng sai phân tiến $(u_i^{n+1} - u_i^n)/\Delta t$, và $\partial^2 u/\partial x^2$ bằng @eq:pde-second-difference tại thời điểm $t_n$. Khi đó

$$ u_i^{n+1} = u_i^n + r\,\bigl(u_{i+1}^n - 2u_i^n + u_{i-1}^n\bigr) , \qquad r = \frac{D\,\Delta t}{h^2} . $$ {#eq:pde-explicit}

Mỗi giá trị mới đến từ ba giá trị cũ, không có phương trình nào phải giải, nên cách này được gọi là phương pháp hiện. Số $r$ so bước thời gian với thời gian $h^2/D$ mà nhiệt đi qua một ô lưới.

Bước nào cũng dùng được chăng? Lấy một gai cao \qty{40}{K} tại một điểm trong 41 điểm, với hai đầu giữ ở giá trị $0$, và chạy 50 bước (@fig:pde-stability). Với $r = 0{,}45$ kết quả là một chỗ lồi trơn. Đỉnh của nó là \qty{2.3677}{K}, so với \qty{2.3788}{K} của hàm Gauss thật có độ rộng $\sqrt{2r \cdot 50}\,h = 6{,}7082\,h$. Với $r = 0{,}55$ lần chạy vô dụng: các giá trị đổi dấu từ điểm này sang điểm kia, và giá trị lớn nhất là \qty{21351}{K}.

## Bước ổn định lớn nhất

Dạng tệ nhất trên lưới là hình răng cưa, $u_i = (-1)^i$, sóng ngắn nhất mà lưới chứa được. Sai phân bậc hai của nó bằng $-4$ tại mọi điểm, nên @eq:pde-explicit nhân nó với

$$ g = 1 - 4r $$

ở mỗi bước. Phương trình thật làm nó tắt dần. Trên lưới nó chỉ tắt dần nếu $|g| \le 1$, tức là

$$ r = \frac{D\,\Delta t}{h^2} \le \frac{1}{2} . $$ {#eq:pde-stability}

Sóng trơn có bước sóng $\lambda$ có thừa số $1 - 4r\sin^2(\pi h/\lambda)$, nằm giữa $g$ và $1$. Vì thế hình răng cưa đặt giới hạn cho tất cả. Tại $r = 0{,}55$, $g = -1{,}2$ và $1{,}2^{50} = 9100$, đúng mức tăng của lần chạy ở trên. Cái gai chứa một chút của mọi sóng, và hình răng cưa lớn lên từ đó cho tới khi lấn át phần còn lại.

::: figure fig:pde-stability {fig=f4-06-stability width=1 interactive=pde-stability}
Phương pháp hiện trên một gai cao \qty{40}{K} tại một điểm trong 41 điểm, sau 50 bước. (a) $r = 0{,}45$: các giá trị lưới (chấm) theo sát hàm Gauss của phương trình thật (đường liền). (b) $r = 0{,}55$: hình răng cưa đã lớn lên, và các giá trị đạt $\pm\qty{2e4}{K}$. (c) Thừa số của hình răng cưa $|g| = |1 - 4r|$ theo $r$. Nó vượt $1$ tại $r = 1/2$ (nét chấm), giới hạn của @eq:pde-stability. Trong hình động, thanh trượt đặt $r$ từ $0{,}05$ tới $0{,}6$, và lần chạy bùng nổ khi vượt $0{,}5$.
:::

::: example ex:pde-grid-step (Lưới cho nhiệt trong nước)
Nhiệt lan qua nước đứng yên với $D = \qty{1.43e-7}{m^2/s}$, trên lưới có khoảng cách $h = \qty{1}{mm}$. Bước thời gian ổn định lớn nhất của phương pháp hiện là bao nhiêu? Nhiệt cần bao nhiêu bước để lan tới độ rộng \qty{1}{cm}?

*Ước lượng.* Nhiệt đi qua \qty{1}{mm} nước trong khoảng $h^2/D = \qty{7}{s}$, và bước thời gian phải là một phần của khoảng đó.

*Lời giải.* Theo @eq:pde-stability,

$$ \Delta t_\mathrm{max} = \frac{h^2}{2D} = \frac{(\qty{1e-3}{m})^2}{2\times\qty{1.43e-7}{m^2/s}} = \qty{3.4965}{s} . $$

Theo @eq:pde-width, độ rộng \qty{1}{cm} cần $\sigma^2/(2D) = (\qty{1e-2}{m})^2/(2\times\qty{1.43e-7}{m^2/s}) = \qty{349.65}{s}$, tức $100$ bước.

*Kiểm tra.* Số bước là $(\sigma/h)^2 = 100$, với mọi vật liệu. Với lưới \qty{0.5}{mm}, bước giảm còn \qty{0.87413}{s} và lần chạy cần 400 bước trên số điểm gấp đôi, tức gấp tám lần công sức.
:::

Giới hạn này thuộc về phương pháp hiện, không thuộc về phương trình. Những phương pháp giải mọi giá trị mới cùng một lúc, như phương pháp của Crank và Nicolson, ổn định với mọi bước. Phương trình sóng có giới hạn riêng, $c\,\Delta t \le h$, do Courant, Friedrichs và Lewy tìm ra năm 1928 [@courant1928]. Trên lưới, tín hiệu đi nhiều nhất một ô trong mỗi bước, nên bước thời gian không được để sóng thật chạy vượt trước nó.

::: check chk:pde-grids
1. Dùng @eq:pde-second-difference với $h = 0{,}1$ để tìm sai phân bậc hai của $u = x^3$ tại $x = 1$. So nó với $u''(1) = 6$.
2. Một lưới có giá trị bên trong \qty{20}{°C} và các điểm lân cận \qty{20}{°C}, \qty{20}{°C}, \qty{20}{°C} và \qty{60}{°C}. Sau một lượt quét Jacobi, giá trị là bao nhiêu?
3. Đồng có $D = \qty{1.16e-4}{m^2/s}$. Tìm bước ổn định lớn nhất cho lưới \qty{1}{mm}.
:::

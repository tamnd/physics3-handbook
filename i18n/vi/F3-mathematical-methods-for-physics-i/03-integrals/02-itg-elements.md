---
title: Phần tử của một tích phân
source: content/F3-mathematical-methods-for-physics-i/03-integrals/02-itg-elements.md
source_hash: "b0475b9d"
translator: agent
reviewed_by: ""
---

Một thanh gỗ không giống nhau trên suốt chiều dài của nó. Gỗ gần gốc cành thì đặc và gỗ gần ngọn thì nhẹ, còn một cây gậy bóng chày dày ở một đầu và mảnh ở đầu kia. Một khối lượng loại này trải dọc theo thanh không có khe hở, và không phần riêng lẻ nào của nó có khối lượng của riêng mình: một điểm không có khối lượng. Một **phân bố liên tục** là một đại lượng, như khối lượng hay điện tích, trải trên một đường, một mặt hay một thể tích và được mô tả bằng mật độ của nó tại mỗi điểm. Dọc theo một đường, mật độ là khối lượng trên một đơn vị chiều dài,
$$ \lambda(x) = \frac{\mathrm{d}m}{\mathrm{d}x} , $$
tính bằng kg/m. Một mẩu ngắn của thanh tại vị trí $x$, có chiều dài $\mathrm{d}x$, có khối lượng
$$ \mathrm{d}m = \lambda(x)\,\mathrm{d}x . $$ {#eq:itg-mass-element}
Đây là **phần tử khối lượng**: khối lượng của một mẩu nhỏ đến mức mật độ như nhau trên toàn mẩu. Khối lượng toàn phần là tổng của các phần tử, mà @sec:itg-sums đã biến thành một tích phân:
$$ M = \int \mathrm{d}m = \int_0^L \lambda(x)\,\mathrm{d}x . $$ {#eq:itg-mass}

::: figure fig:itg-rod {fig=f3-03-rod width=1}
(a) Một thanh dài $L$ đặc dần từ trái sang phải, và phần tử của nó: một mẩu dài $\mathrm{d}x$ tại vị trí $x$, có khối lượng $\mathrm{d}m = \lambda(x)\,\mathrm{d}x$. (b) Mật độ $\lambda(x)$ của @ex:itg-rod. Diện tích được tô dưới đường thẳng là khối lượng $M$, và dấu trên trục là khối tâm.
:::

## Phần tử, trước hết bằng lời

Phần lớn công việc trong một tích phân của vật lí là viết nó ra. Phép tính đến sau, và thường là phần dễ. Hãy lập mọi tích phân loại này theo năm bước, bằng lời trước khi bằng kí hiệu.

1. Vẽ vật, chọn một trục và một gốc.
2. Cắt vật thành các mẩu nhỏ đến mức mật độ như nhau trên toàn một mẩu. Đặt tên vị trí của một mẩu là $x$, và kích thước của nó là $\mathrm{d}x$.
3. Viết đại lượng của một mẩu: khối lượng, điện tích, lực kéo hay phần đóng góp của nó vào tổng. Đây là phần tử của tích phân.
4. Nói các mẩu bắt đầu ở đâu và dừng ở đâu. Đó là các cận.
5. Cộng các mẩu bằng một tích phân, và kiểm tra đơn vị cùng một trường hợp đơn giản, như mật độ đều.

Phần tử là phần chứa vật lí, và @fig:itg-rod a cho thấy nó với một thanh. Các cận nói những mẩu nào thuộc về vật. Một sai sót ở một trong hai cho ra một con số sai với đơn vị đúng, nên phép kiểm tra ở bước 5 cần một phép thử thứ hai, như một trường hợp mà bạn biết đáp số.

::: example ex:itg-rod (Một thanh đặc dần)
Một thanh dài $L = \qty{2.00}{m}$ có mật độ $\lambda(x) = 0{,}50 + 0{,}75x$, tính bằng kg/m với $x$ tính bằng mét từ đầu nhẹ. Tìm khối lượng và khối tâm của nó.

*Ước lượng.* Mật độ tăng từ \qty{0.50}{kg/m} đến \qty{2.00}{kg/m}, với giá trị trung bình \qty{1.25}{kg/m}, nên khối lượng vào khoảng $(\qty{1.25}{kg/m})(\qty{2.00}{m}) = \qty{2.5}{kg}$. Nửa bên phải nặng hơn, nên khối tâm nằm bên phải điểm giữa, quá \qty{1.00}{m}.

*Phần tử và các cận.* Mẩu tại $x$ có chiều dài $\mathrm{d}x$ có khối lượng $\mathrm{d}m = (0{,}50 + 0{,}75x)\,\mathrm{d}x$. Các mẩu chạy từ $x = 0$ đến $x = L$.

*Khối lượng.* Theo @eq:itg-mass và @eq:itg-ftc,
$$ M = \int_0^{2.00} (0.50 + 0.75x)\,\mathrm{d}x = \Bigl[ 0.50x + 0.375x^2 \Bigr]_0^{2.00} = 1.00 + 1.50 = \qty{2.50}{kg} . $$
*Khối tâm.* Theo @eq:itg-cm ở dưới, mỗi mẩu được tính với trọng số $x\,\mathrm{d}m$:
$$ \int_0^{2.00} x(0.50 + 0.75x)\,\mathrm{d}x = \Bigl[ 0.25x^2 + 0.25x^3 \Bigr]_0^{2.00} = 1.00 + 2.00 = \qty{3.00}{kg\,m} , $$
và $x_\text{cm} = \qty{3.00}{kg\,m}/\qty{2.50}{kg} = \qty{1.20}{m}$ tính từ đầu nhẹ.

*Kiểm tra.* Khối lượng khớp với ước lượng, vì mật độ là tuyến tính và giá trị trung bình của nó bằng trung bình của hai đầu. Với $0{,}75 \to 0$, thanh trở thành đồng chất và cũng các bước đó cho $x_\text{cm} = L/2$. Đơn vị là kg/m nhân m cho khối lượng, và m nhân kg cho mômen.
:::

## Khối tâm

Với một vài khối lượng tách rời, khối tâm là trung bình của các vị trí, mỗi vị trí có trọng số bằng khối lượng của nó: $x_\text{cm} = \sum m_i x_i / \sum m_i$. Một phân bố liên tục thay các tổng bằng các tích phân của phần tử:
$$ x_\text{cm} = \frac{1}{M} \int x\,\mathrm{d}m = \frac{\int_0^L x\,\lambda(x)\,\mathrm{d}x}{\int_0^L \lambda(x)\,\mathrm{d}x} . $$ {#eq:itg-cm}
Thanh của @ex:itg-rod có khối tâm ở \qty{1.20}{m}, quá điểm giữa một phần năm mét. Treo nó bằng một sợi dây ở đó, nó nằm thăng bằng.

Một vật ba chiều thường có thể cắt thành các lát. Một khối nón đặc có khối lượng riêng đều $\rho$, chiều cao $h$ và bán kính đáy $R$, có đỉnh ở $x = 0$ và trục dọc theo $x$ (@fig:itg-cone). Cắt nó vuông góc với trục thành các đĩa mỏng. Đĩa tại $x$ có bán kính $r = Rx/h$ và bề dày $\mathrm{d}x$, nên khối lượng của nó là
$$ \mathrm{d}m = \rho\,\pi r^2\,\mathrm{d}x = \rho\,\pi \frac{R^2}{h^2}\,x^2\,\mathrm{d}x . $$
Các đĩa chạy từ $x = 0$ đến $x = h$. Khi đó $M = \rho\pi (R^2/h^2)(h^3/3) = \tfrac13 \rho \pi R^2 h$, thể tích của hình nón nhân với khối lượng riêng của nó, và $\int x\,\mathrm{d}m = \rho\pi (R^2/h^2)(h^4/4)$. Thương là
$$ x_\text{cm} = \frac{\rho\pi R^2 h^2/4}{\rho\pi R^2 h/3} = \frac34 h . $$ {#eq:itg-cone-cm}
Khối tâm nằm ở ba phần tư quãng đường từ đỉnh đến đáy, gần đáy hơn vì các đĩa rộng chứa phần lớn khối lượng. Nó không phụ thuộc vào $R$: một hình nón cao mảnh và một hình nón thấp rộng đều có khối tâm ở $\tfrac34 h$. Phần tử là một đĩa, không phải một điểm, và điều này biến một vật ba chiều thành một tích phân một biến. Chương 4 cắt các vật ít đối xứng hơn thành các hộp nhỏ, và khi đó tích phân có ba biến.

::: figure fig:itg-cone {fig=f3-03-cone width=0.8}
Một khối nón đặc có đỉnh ở gốc toạ độ, được cắt vuông góc với trục thành các đĩa mỏng. Đĩa tại $x$ có bán kính $r = Rx/h$ và bề dày $\mathrm{d}x$. Dấu chấm đánh dấu khối tâm, cách đỉnh $\tfrac34 h$.
:::

## Điện tích trên một đường

Điện tích trải trên một vật theo cùng một cách. Một sợi dây tích điện có điện tích trên một đơn vị chiều dài $\lambda(x)$, tính bằng C/m. Chữ $\lambda$ dùng cho cả hai loại mật độ, và đơn vị của nó cho biết đó là loại nào. Phần tử là điện tích $\mathrm{d}q = \lambda(x)\,\mathrm{d}x$ của một mẩu ngắn, và tổng là $Q = \int \mathrm{d}q$. Trường của sợi dây là tổng các trường của các phần tử của nó, mỗi phần tử là một điện tích điểm, và @sec:itg-improper cộng chúng cho một sợi dây dài.

::: example ex:itg-rod-charge (Một điện tích thưa dần)
Một thanh nhựa mảnh nằm dọc trục $x$ từ $a = \qty{0.10}{m}$ đến $b = \qty{0.50}{m}$. Mật độ điện tích của nó giảm theo $1/x$: $\lambda(x) = \lambda_0 a/x$, với $\lambda_0 = \qty{2.0}{nC/m}$ ở đầu gần. Tìm điện tích trên thanh.

*Ước lượng.* Mật độ giảm từ \qty{2.0}{nC/m} ở đầu gần xuống $\lambda_0 a/b = \qty{0.40}{nC/m}$ ở đầu xa. Điện tích nằm giữa $(\qty{0.40}{nC/m})(\qty{0.40}{m}) = \qty{0.16}{nC}$ và $(\qty{2.0}{nC/m})(\qty{0.40}{m}) = \qty{0.80}{nC}$.

*Phần tử và các cận.* Mẩu tại $x$ có $\mathrm{d}q = \lambda_0 a\,\mathrm{d}x/x$, và các mẩu chạy từ $a$ đến $b$.

*Tích phân.* Đạo hàm của $\ln x$ là $1/x$ (Chương 2), nên
$$ Q = \lambda_0 a \int_a^b \frac{\mathrm{d}x}{x} = \lambda_0 a \Bigl[ \ln x \Bigr]_a^b = \lambda_0 a \ln\frac{b}{a} . $$ {#eq:itg-rod-charge}
Với các con số, $\lambda_0 a = \qty{0.20}{nC}$ và $\ln 5 = 1{,}6094$, nên $Q = \qty{0.3219}{nC} = \qty{3.219e-10}{C}$.

*Kiểm tra.* Điện tích nằm giữa hai giới hạn của ước lượng. Hàm lôgarit cần một số không có đơn vị, và $b/a$ không có đơn vị: các mét triệt tiêu nhau. Nếu thanh kéo dài từ $a$ mãi không hết, $\ln(b/a)$ sẽ tăng không giới hạn, một cách chậm chạp. @sec:itg-improper hỏi khi nào một tổng trên một khoảng vô hạn là hữu hạn.
:::

::: figure fig:itg-rod-charge {fig=f3-03-rod-charge width=0.8}
Mật độ điện tích $\lambda(x) = \lambda_0 a/x$ của @ex:itg-rod-charge, từ $a = \qty{0.10}{m}$ đến $b = \qty{0.50}{m}$. Diện tích được tô là điện tích trên thanh. Phần lớn điện tích nằm trên phần đầu của thanh.
:::

## Các mẩu có hình dạng khác

Phần tử không nhất thiết là một mẩu ngắn của một đường. Các mẩu chỉ cần đủ nhỏ để đại lượng như nhau trên toàn một mẩu, và chúng phải phủ vật đúng một lần. Một quả cầu có khối lượng riêng phụ thuộc vào khoảng cách $r$ đến tâm được cắt thành các vỏ mỏng: vỏ giữa $r$ và $r + \mathrm{d}r$ có thể tích $4\pi r^2\,\mathrm{d}r$ và khối lượng $\mathrm{d}m = 4\pi r^2 \rho(r)\,\mathrm{d}r$. Một đĩa bán kính $R$ được cắt thành các vành mỏng, có diện tích $2\pi r\,\mathrm{d}r$; @sec:itg-gaussian dùng các vành này. Thời gian cũng có thể cắt: điện tích đi qua một điểm của dây dẫn trong khoảng thời gian ngắn $\mathrm{d}t$ là $\mathrm{d}q = I(t)\,\mathrm{d}t$. Trong mỗi trường hợp, phần tử là một mật độ nhân với kích thước của một mẩu: một độ dài, một diện tích, một thể tích hay một khoảng thời gian.

Mômen quán tính của một vật đối với một trục là tổng của khối lượng các mẩu của nó nhân với bình phương khoảng cách của chúng đến trục, $I = \int r^2\,\mathrm{d}m$. Với một thanh đồng chất khối lượng $M$ và chiều dài $L$ quay quanh điểm giữa, phần tử là $\mathrm{d}m = (M/L)\,\mathrm{d}x$ ở khoảng cách $\lvert x \rvert$, và
$$ I = \int_{-L/2}^{L/2} x^2 \frac{M}{L}\,\mathrm{d}x = \frac{M}{L}\Bigl[ \frac{x^3}{3} \Bigr]_{-L/2}^{L/2} = \frac{1}{12} ML^2 . $$ {#eq:itg-rod-inertia}
M1 dùng mômen quán tính cho các vật quay, và Chương 4 tìm mômen quán tính của một đĩa và của Trái Đất.

::: check chk:itg-elements
1. Một thanh đồng chất khối lượng $M$ và chiều dài $L$ quay quanh một đầu. Tìm mômen quán tính của nó, và so sánh với @eq:itg-rod-inertia.
2. Một thanh dài \qty{1.0}{m} có mật độ $\lambda = 2{,}0x$, tính bằng kg/m với $x$ tính bằng mét từ một đầu. Tìm khối lượng và khối tâm của nó.
3. Một hình nón đồng chất cao \qty{12}{cm} đứng trên đáy của nó. Khối tâm của nó cao bao nhiêu so với mặt bàn?
:::

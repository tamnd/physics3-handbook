---
title: Phần tử của một tích phân
source: content/F3-mathematical-methods-for-physics-i/03-integrals/02-itg-elements.md
source_hash: "bff2fa5f"
translator: agent
reviewed_by: ""
---

Hãy đặt một cây gậy bóng chày thăng bằng trên một ngón tay. Điểm thăng bằng không ở chính giữa mà lệch về đầu to, vì mỗi xentimét ở đó có khối lượng lớn hơn một xentimét ở tay cầm. Để tìm điểm ấy, hay tìm khối lượng của gậy, bạn phải cộng một khối lượng trải liên tục dọc theo gậy. Một điểm riêng lẻ thì không có khối lượng, nên bạn cộng các mẩu ngắn. Một **phân bố liên tục** là một đại lượng, như khối lượng hay điện tích, trải trên một đường, một mặt hay một thể tích. Nó được mô tả bằng mật độ tại mỗi điểm. Dọc theo một đường, mật độ là khối lượng trên một đơn vị chiều dài,
$$ \lambda(x) = \frac{\mathrm{d}m}{\mathrm{d}x} , $$
tính bằng kg/m. Một mẩu ngắn của thanh tại vị trí $x$, có chiều dài $\mathrm{d}x$, có khối lượng
$$ \mathrm{d}m = \lambda(x)\,\mathrm{d}x . $$ {#eq:itg-mass-element}
Đây là **phần tử khối lượng**: khối lượng của một mẩu nhỏ đến mức mật độ như nhau trên toàn mẩu. Khối lượng toàn phần là tổng của các phần tử, và theo @sec:itg-sums, tổng này là một tích phân:
$$ M = \int \mathrm{d}m = \int_0^L \lambda(x)\,\mathrm{d}x . $$ {#eq:itg-mass}

::: figure fig:itg-rod {fig=f3-03-rod width=1}
(a) Một thanh dài $L$ đặc dần từ trái sang phải, và phần tử khối lượng: một mẩu dài $\mathrm{d}x$ tại vị trí $x$, có khối lượng $\mathrm{d}m = \lambda(x)\,\mathrm{d}x$. (b) Mật độ $\lambda(x)$ của @ex:itg-rod. Diện tích được tô dưới đường thẳng là khối lượng $M$, và dấu trên trục là khối tâm.
:::

## Phần tử, trước hết bằng lời

Với một tích phân trong vật lí, phần khó thường là viết ra được nó. Tính toán là việc sau đó. Hãy lập mọi tích phân loại này theo năm bước, bằng lời trước, bằng kí hiệu sau.

1. Vẽ vật, chọn một trục và một gốc.
2. Cắt vật thành các mẩu nhỏ đến mức mật độ như nhau trên toàn một mẩu. Gọi vị trí của một mẩu là $x$, và kích thước của mẩu là $\mathrm{d}x$.
3. Viết đại lượng của một mẩu: khối lượng, điện tích, lực hút hay phần đóng góp vào tổng. Đây là phần tử của tích phân.
4. Cho biết các mẩu bắt đầu ở đâu và kết thúc ở đâu. Đó là các cận.
5. Cộng các mẩu bằng một tích phân. Kiểm tra đơn vị và một trường hợp đơn giản, chẳng hạn mật độ đều.

Vật lí của bài toán nằm ở phần tử; @fig:itg-rod a vẽ phần tử của một thanh. Các cận cho biết những mẩu nào thuộc về vật. Sai ở một trong hai chỗ này, bạn có thể được một con số sai mà đơn vị vẫn đúng. Vì vậy bước 5 còn đòi hỏi một phép kiểm tra thứ hai, với một trường hợp mà bạn đã biết đáp số.

::: example ex:itg-rod (Một thanh đặc dần)
Một thanh dài $L = \qty{2.00}{m}$ có mật độ $\lambda(x) = 0{,}50 + 0{,}75x$, tính bằng kg/m với $x$ tính bằng mét từ đầu nhẹ. Tìm khối lượng và khối tâm của nó.

*Ước lượng.* Mật độ tăng từ \qty{0.50}{kg/m} đến \qty{2.00}{kg/m}, trung bình là \qty{1.25}{kg/m}, nên khối lượng vào khoảng $(\qty{1.25}{kg/m})(\qty{2.00}{m}) = \qty{2.5}{kg}$. Nửa bên phải nặng hơn, nên khối tâm nằm bên phải điểm giữa, tức là quá \qty{1.00}{m}.

*Phần tử và các cận.* Mẩu tại $x$, dài $\mathrm{d}x$, có khối lượng $\mathrm{d}m = (0{,}50 + 0{,}75x)\,\mathrm{d}x$. Các mẩu chạy từ $x = 0$ đến $x = L$.

*Khối lượng.* Theo @eq:itg-mass và @eq:itg-ftc,
$$ M = \int_0^{2.00} (0.50 + 0.75x)\,\mathrm{d}x = \Bigl[ 0.50x + 0.375x^2 \Bigr]_0^{2.00} = 1.00 + 1.50 = \qty{2.50}{kg} . $$
*Khối tâm.* Theo @eq:itg-cm ở dưới, mỗi mẩu được tính với trọng số $x\,\mathrm{d}m$:
$$ \int_0^{2.00} x(0.50 + 0.75x)\,\mathrm{d}x = \Bigl[ 0.25x^2 + 0.25x^3 \Bigr]_0^{2.00} = 1.00 + 2.00 = \qty{3.00}{kg\,m} , $$
và $x_\text{cm} = \qty{3.00}{kg\,m}/\qty{2.50}{kg} = \qty{1.20}{m}$ tính từ đầu nhẹ.

*Kiểm tra.* Khối lượng khớp với ước lượng, vì mật độ tăng tuyến tính nên giá trị trung bình bằng trung bình của hai đầu. Khi $0{,}75 \to 0$, thanh trở thành đồng chất, và tính theo các bước trên ta được $x_\text{cm} = L/2$. Đơn vị là kg/m nhân m cho khối lượng, và m nhân kg cho mômen.
:::

## Khối tâm

Với một vài khối lượng tách rời, khối tâm là trung bình của các vị trí, mỗi vị trí có trọng số bằng khối lượng đặt tại đó: $x_\text{cm} = \sum m_i x_i / \sum m_i$. Với một phân bố liên tục, các tổng trở thành tích phân của phần tử:
$$ x_\text{cm} = \frac{1}{M} \int x\,\mathrm{d}m = \frac{\int_0^L x\,\lambda(x)\,\mathrm{d}x}{\int_0^L \lambda(x)\,\mathrm{d}x} . $$ {#eq:itg-cm}
Thanh của @ex:itg-rod có khối tâm ở \qty{1.20}{m}, quá điểm giữa một phần năm mét. Buộc dây treo ở đó, thanh sẽ nằm ngang, thăng bằng.

Một vật ba chiều thường có thể cắt thành các lát. Một khối nón đặc có khối lượng riêng đều $\rho$, chiều cao $h$ và bán kính đáy $R$, có đỉnh ở $x = 0$ và trục dọc theo $x$ (@fig:itg-cone). Cắt khối nón vuông góc với trục thành các đĩa mỏng. Đĩa tại $x$ có bán kính $r = Rx/h$ và bề dày $\mathrm{d}x$, nên khối lượng của nó là
$$ \mathrm{d}m = \rho\,\pi r^2\,\mathrm{d}x = \rho\,\pi \frac{R^2}{h^2}\,x^2\,\mathrm{d}x . $$
Các đĩa chạy từ $x = 0$ đến $x = h$. Khi đó $M = \rho\pi (R^2/h^2)(h^3/3) = \tfrac13 \rho \pi R^2 h$, thể tích của khối nón nhân với khối lượng riêng, và $\int x\,\mathrm{d}m = \rho\pi (R^2/h^2)(h^4/4)$. Thương là
$$ x_\text{cm} = \frac{\rho\pi R^2 h^2/4}{\rho\pi R^2 h/3} = \frac34 h . $$ {#eq:itg-cone-cm}
Cả $\int x\,\mathrm{d}m$ tính bằng $\mathrm{kg\,m}$ lẫn $M$ tính bằng kg đều chứa khối lượng riêng, nên đại lượng này triệt tiêu, và thương là một độ dài. Khối tâm nằm ở ba phần tư quãng đường từ đỉnh đến đáy, vì các đĩa rộng gần đáy chứa phần lớn khối lượng. Vị trí này không phụ thuộc vào $R$: một hình nón cao mảnh và một hình nón thấp rộng đều có khối tâm ở $\tfrac34 h$. Phần tử là một đĩa, không phải một điểm, nhờ vậy bài toán về một vật ba chiều chỉ còn là một tích phân một biến. Chương 4 cắt các vật ít đối xứng hơn thành các hộp nhỏ, và khi đó tích phân có ba biến.

::: figure fig:itg-cone {fig=f3-03-cone width=0.8}
Một khối nón đặc có đỉnh ở gốc tọa độ, được cắt vuông góc với trục thành các đĩa mỏng. Đĩa tại $x$ có bán kính $r = Rx/h$ và bề dày $\mathrm{d}x$. Dấu chấm đánh dấu khối tâm, cách đỉnh $\tfrac34 h$.
:::

## Điện tích trên một đường

Điện tích trải trên một vật theo cùng một cách. Một sợi dây tích điện có điện tích trên một đơn vị chiều dài $\lambda(x)$, tính bằng C/m. Chữ $\lambda$ dùng cho cả hai loại mật độ, và đơn vị của nó cho biết đó là loại nào. Phần tử là điện tích $\mathrm{d}q = \lambda(x)\,\mathrm{d}x$ của một mẩu ngắn, và tổng là $Q = \int \mathrm{d}q$. Với $\lambda$ tính bằng C/m và $x$ tính bằng mét, $Q$ tính bằng culông. Điện trường của sợi dây cũng là một tổng: mỗi phần tử tác dụng như một điện tích điểm, và @sec:itg-improper sẽ cộng trường của chúng cho một sợi dây dài.

::: example ex:itg-rod-charge (Một điện tích thưa dần)
Một thanh nhựa mảnh nằm dọc trục $x$ từ $a = \qty{0.10}{m}$ đến $b = \qty{0.50}{m}$. Mật độ điện tích của nó giảm theo $1/x$: $\lambda(x) = \lambda_0 a/x$, với $\lambda_0 = \qty{2.0}{nC/m}$ ở đầu gần. Tìm điện tích trên thanh.

*Ước lượng.* Mật độ giảm từ \qty{2.0}{nC/m} ở đầu gần xuống $\lambda_0 a/b = \qty{0.40}{nC/m}$ ở đầu xa. Điện tích nằm giữa $(\qty{0.40}{nC/m})(\qty{0.40}{m}) = \qty{0.16}{nC}$ và $(\qty{2.0}{nC/m})(\qty{0.40}{m}) = \qty{0.80}{nC}$.

*Phần tử và các cận.* Mẩu tại $x$ có $\mathrm{d}q = \lambda_0 a\,\mathrm{d}x/x$, và các mẩu chạy từ $a$ đến $b$.

*Tích phân.* Đạo hàm của $\ln x$ là $1/x$ (Chương 2), nên
$$ Q = \lambda_0 a \int_a^b \frac{\mathrm{d}x}{x} = \lambda_0 a \Bigl[ \ln x \Bigr]_a^b = \lambda_0 a \ln\frac{b}{a} . $$ {#eq:itg-rod-charge}
Với các con số, $\lambda_0 a = \qty{0.20}{nC}$ và $\ln 5 = 1{,}6094$, nên $Q = \qty{0.3219}{nC} = \qty{3.219e-10}{C}$.

*Kiểm tra.* Điện tích nằm giữa hai giới hạn của ước lượng. Đối số của hàm lôgarit phải là một số không có đơn vị, và $b/a$ đúng là như vậy: mét chia cho mét. Nếu thanh kéo dài mãi về phía xa, $\ln(b/a)$ sẽ tăng không giới hạn, tuy chậm. @sec:itg-improper hỏi khi nào một tổng trên một khoảng vô hạn là hữu hạn.
:::

::: figure fig:itg-rod-charge {fig=f3-03-rod-charge width=0.8}
Mật độ điện tích $\lambda(x) = \lambda_0 a/x$ của @ex:itg-rod-charge, từ $a = \qty{0.10}{m}$ đến $b = \qty{0.50}{m}$. Diện tích được tô là điện tích trên thanh. Phần lớn điện tích nằm trên phần đầu của thanh.
:::

## Các mẩu có hình dạng khác

Phần tử không nhất thiết là một mẩu ngắn của một đường. Các mẩu chỉ cần đủ nhỏ để đại lượng như nhau trên toàn một mẩu, và chúng phải phủ hết vật, không chồng lên nhau. Một quả cầu có khối lượng riêng phụ thuộc vào khoảng cách $r$ đến tâm được cắt thành các vỏ mỏng. Vỏ giữa $r$ và $r + \mathrm{d}r$ có thể tích $4\pi r^2\,\mathrm{d}r$ và khối lượng $\mathrm{d}m = 4\pi r^2 \rho(r)\,\mathrm{d}r$. Một đĩa bán kính $R$ được cắt thành các vành mỏng, có diện tích $2\pi r\,\mathrm{d}r$; @sec:itg-gaussian dùng các vành này. Thời gian cũng cắt được: điện tích đi qua một điểm của dây dẫn trong khoảng thời gian ngắn $\mathrm{d}t$ là $\mathrm{d}q = I(t)\,\mathrm{d}t$. Trong mỗi trường hợp, phần tử là một mật độ nhân với kích thước của một mẩu: một độ dài, một diện tích, một thể tích hay một khoảng thời gian.

Ví dụ cuối cùng cho biết làm một vật quay khó đến mức nào. Để tìm mômen quán tính đối với một trục, hãy nhân khối lượng của mỗi mẩu với bình phương khoảng cách từ mẩu đến trục, rồi cộng lại: $I = \int r^2\,\mathrm{d}m$, tính bằng $\mathrm{kg\,m^2}$. Với một thanh đồng chất khối lượng $M$ và chiều dài $L$ quay quanh điểm giữa, phần tử là $\mathrm{d}m = (M/L)\,\mathrm{d}x$ ở khoảng cách $\lvert x \rvert$, và
$$ I = \int_{-L/2}^{L/2} x^2 \frac{M}{L}\,\mathrm{d}x = \frac{M}{L}\Bigl[ \frac{x^3}{3} \Bigr]_{-L/2}^{L/2} = \frac{1}{12} ML^2 . $$ {#eq:itg-rod-inertia}
M1 dùng mômen quán tính cho các vật quay, và Chương 4 tìm mômen quán tính của một đĩa và của Trái Đất.

::: check chk:itg-elements
1. Một thanh đồng chất khối lượng $M$ và chiều dài $L$ quay quanh một đầu. Tìm mômen quán tính, và so sánh với @eq:itg-rod-inertia.
2. Một thanh dài \qty{1.0}{m} có mật độ $\lambda = 2{,}0x$, tính bằng kg/m với $x$ tính bằng mét từ một đầu. Tìm khối lượng và khối tâm của nó.
3. Một hình nón đồng chất cao \qty{12}{cm} đặt đứng trên bàn, đáy ở dưới. Khối tâm cao bao nhiêu so với mặt bàn?
:::

---
title: Tọa độ cực
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/02-mul-polar.md
source_hash: "ad2770a3"
translator: agent
reviewed_by: ""
---

Một đĩa, một vành, một ống nhìn từ đầu và vết của một chùm tia laser đều tròn, và các hình chữ nhật nhỏ khớp với chúng rất kém. Trên một tấm tròn, các tọa độ tự nhiên là khoảng cách $r$ đến tâm và góc $\varphi$ tính từ trục $x$. Mục này tìm phần tử diện tích theo các tọa độ này từ một hình vẽ. Sau đó nó dùng phần tử này cho đĩa và vành ở đầu chương, cho nửa hình tròn, và cho một tích phân không thể tính được chỉ theo $x$.

## Phần tử trong tọa độ cực

Một điểm của mặt phẳng có các tọa độ cực $r$ và $\varphi$, với
$$ x = r\cos\varphi , \qquad y = r\sin\varphi , $$ {#eq:mul-polar}
$r \ge 0$, và $\varphi$ từ 0 đến $2\pi$. Các đường $r$ không đổi là các đường tròn quanh gốc tọa độ, và các đường $\varphi$ không đổi là các tia xuất phát từ gốc. Cùng nhau, chúng cắt mặt phẳng thành các mẩu nhỏ giới hạn bởi hai cung và hai tia (@fig:mul-polar-element). Lấy mẩu nằm giữa các bán kính $r$ và $r + \mathrm{d}r$ và giữa các góc $\varphi$ và $\varphi + \mathrm{d}\varphi$. Dọc theo tia, cạnh của nó là $\mathrm{d}r$. Dọc theo cung, cạnh của nó là bán kính nhân với góc, $r\,\mathrm{d}\varphi$, vì một góc tính bằng radian là một cung chia cho bán kính của nó. Với $\mathrm{d}r$ và $\mathrm{d}\varphi$ nhỏ, mẩu này là một hình chữ nhật có hai cạnh đó, nên
$$ \mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\varphi . $$ {#eq:mul-polar-element}
Thừa số $r$ là toàn bộ ý chính của mục. Hai mẩu có cùng $\mathrm{d}r$ và $\mathrm{d}\varphi$ không có cùng diện tích: mẩu ở bán kính gấp đôi có cung gấp đôi, nên có diện tích gấp đôi. Gần tâm, các mẩu là những hình nêm mảnh, và ở xa, chúng rộng.

::: figure fig:mul-polar-element {fig=f3-04-polar-element width=0.85 interactive=polar-element}
Phần tử trong tọa độ cực nằm giữa các bán kính $r$ và $r + \mathrm{d}r$ và các góc $\varphi$ và $\varphi + \mathrm{d}\varphi$ (màu nhấn), với các cạnh $\mathrm{d}r$ dọc theo tia và $r\,\mathrm{d}\varphi$ dọc theo cung. Một phần tử thứ hai có cùng $\mathrm{d}r$ và $\mathrm{d}\varphi$ ở bán kính bằng một nửa có diện tích bằng một nửa. Trên trang web, các thanh trượt đặt $r$ và $\varphi$, phần tử di chuyển và lớn lên theo $r$, và một ô hiển thị cho diện tích $r\,\mathrm{d}r\,\mathrm{d}\varphi$ của nó bên cạnh diện tích của mẩu cong chính xác.
:::

Hình vẽ cũng cho thấy công thức đã bỏ qua điều gì. Mẩu chính xác là một phần của một hình vành khăn, và diện tích của nó là $\tfrac12\left((r + \mathrm{d}r)^2 - r^2\right)\mathrm{d}\varphi = \left(r + \tfrac12\mathrm{d}r\right)\mathrm{d}r\,\mathrm{d}\varphi$. Số hạng $\tfrac12\mathrm{d}r$ nhỏ so với $r$, và ở giới hạn nó biến mất khỏi tích phân. Ở tâm, $r = 0$, mẩu là một tam giác chứ không phải một hình chữ nhật, nhưng diện tích của nó tiến tới không, và một điểm không có diện tích nào để cộng. Để kiểm tra, hãy cộng tất cả các phần tử của một đĩa bán kính $R$:
$$ A = \int_0^{2\pi} \int_0^R r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi \cdot \frac{R^2}{2} = \pi R^2 . $$ {#eq:mul-disc-area}
Đây là diện tích của đĩa. Trong @sec:mul-double, cùng diện tích này cần một phép thế bằng hàm sin; ở đây các tích phân theo $r$ và theo $\varphi$ tách rời nhau, vì các cận của mỗi tích phân là hằng số.

Hãy quên thừa số $r$, và các đơn vị lập tức chỉ ra lỗi: $\int_0^{2\pi}\int_0^R \mathrm{d}r\,\mathrm{d}\varphi = 2\pi R$ là một chiều dài, chiều dài của mép đĩa, chứ không phải một diện tích. Một góc không có đơn vị, nên một phần tử diện tích trong tọa độ cực phải có một chiều dài nhân với một chiều dài, và $\mathrm{d}r$ chỉ cho một trong hai.

## Đĩa như các vành

Với một vật trông giống nhau ở mọi góc, tích phân theo $\varphi$ cho ngay $2\pi$, và phần còn lại là một tổng các vành mỏng. Một vành bán kính $r$ và bề rộng $\mathrm{d}r$ có chiều dài $2\pi r$, nên diện tích của nó là
$$ \mathrm{d}A = 2\pi r\,\mathrm{d}r . $$ {#eq:mul-ring-element}
Đây là @eq:mul-polar-element cộng hết một vòng tròn. Nó giải thích hình (b) của @fig:mul-opening: trong một đĩa đồng chất, khối lượng giữa $r$ và $r + \mathrm{d}r$ tăng tỉ lệ với $r$, vì các vành dài dần ra. Một nửa khối lượng của đĩa nằm ngoài bán kính $R/\sqrt2 = 0{,}71\,R$, và chỉ một phần tư nằm trong $R/2$ (@fig:mul-disc-rings).

::: figure fig:mul-disc-rings {fig=f3-04-disc-rings width=0.85}
Một đĩa bán kính $R$ cắt thành tám vành có bề rộng bằng nhau. Vành ở bán kính $r$ (màu nhấn) có chiều dài $2\pi r$ và bề rộng $\mathrm{d}r$. Vành ngoài cùng có diện tích gấp 15 lần vành trong cùng. Đường tròn nét đứt ở $R/\sqrt2$ chia diện tích thành hai nửa bằng nhau.
:::

::: example ex:mul-disc-ring (Một đĩa và một vành)
Một đĩa và một vành mỏng mỗi vật có khối lượng $M = \qty{0.50}{kg}$ và bán kính $R = \qty{0.10}{m}$. Tìm mômen quán tính của mỗi vật đối với trục đi qua tâm và vuông góc với mặt phẳng của nó.

*Ước lượng.* Toàn bộ khối lượng của vành ở khoảng cách $R$, nên mômen quán tính của nó là $MR^2 = \qty{5.0e-3}{kg m^2}$. Khối lượng của đĩa ở mọi khoảng cách đến $R$, nên mômen quán tính của nó nhỏ hơn.

*Vành.* Với khối lượng trên một đơn vị dài $\lambda = M/(2\pi R)$, một đoạn vành dài $R\,\mathrm{d}\varphi$ có khối lượng $\lambda R\,\mathrm{d}\varphi$, và mỗi đoạn ở khoảng cách $R$:
$$ I_\mathrm{ring} = \int_0^{2\pi} R^2 \lambda R\,\mathrm{d}\varphi = 2\pi\lambda R^3 = MR^2 , $$
nên $I_\mathrm{ring} = MR^2 = \qty{5.0e-3}{kg m^2}$.

*Đĩa.* Đĩa đồng chất, với khối lượng trên một đơn vị diện tích $\sigma = M/(\pi R^2)$. Theo @eq:mul-plate-inertia với $x^2 + y^2 = r^2$ và phần tử @eq:mul-polar-element,
$$ I_\mathrm{disc} = \int_0^{2\pi} \int_0^R r^2\,\sigma\,r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi\sigma \frac{R^4}{4} = \frac{\pi\sigma R^4}{2} . $$
Với $\sigma \pi R^2 = M$, đây là $\tfrac12 MR^2$, nên $I_\mathrm{disc} = \tfrac12 MR^2 = \qty{2.50e-3}{kg m^2}$.

*Kiểm tra.* Đĩa có mômen quán tính bằng một nửa của vành có cùng khối lượng và bán kính. Cả hai kết quả có đơn vị $\mathrm{kg\,m^2}$, và cả hai chỉ phụ thuộc vào $M$ và $R$ qua $MR^2$. Hệ số $\tfrac12$ đến từ thừa số $r$ của phần tử: có nó, hàm dưới dấu tích phân tăng như $r^3$, và các vành ngoài đóng góp nhiều nhất. Một đĩa có $I = \tfrac12 MR^2$ quay dễ như một vành có cùng khối lượng với bán kính $R/\sqrt2$.
:::

Điều này trả lời câu hỏi của chương: một vành khó làm quay hơn một đĩa có cùng khối lượng và bán kính, gấp hai lần. Cùng một mômen lực cho vành gia tốc góc bằng một nửa của đĩa. @sec:mul-cylindrical-spherical biến điều này thành kết quả của cuộc đua.

## Khối tâm của một nửa hình tròn

Trong tọa độ cực, nửa hình tròn của @sec:mul-double là miền $0 \le r \le R$, $0 \le \varphi \le \pi$, với các cận là hằng số. Độ cao của một điểm so với đường kính là $y = r\sin\varphi$.

::: example ex:mul-half-disc (Khối tâm của một nửa hình tròn)
Một nửa hình tròn đồng chất có bán kính $R = \qty{0.050}{m}$. Tìm độ cao của khối tâm của nó so với cạnh thẳng.

*Ước lượng.* Nửa hình tròn rộng nhất ở cạnh thẳng, nên khối tâm của nó nằm dưới độ cao giữa $R/2 = \qty{0.025}{m}$.

*Mômen.* Tích phân của $y$ trên diện tích là
$$ \int_0^{\pi} \int_0^R r\sin\varphi \; r\,\mathrm{d}r\,\mathrm{d}\varphi = \frac{R^3}{3} \int_0^\pi \sin\varphi\,\mathrm{d}\varphi = \frac{2R^3}{3} . $$
Diện tích bằng một nửa của @eq:mul-disc-area, $\pi R^2/2$.

*Khối tâm.* Chia mômen cho diện tích:
$$ y_\mathrm{cm} = \frac{2R^3/3}{\pi R^2/2} = \frac{4R}{3\pi} = \qty{0.0212}{m} . $$

*Kiểm tra.* $4/(3\pi) = 0{,}4244$, nên khối tâm ở $0{,}42\,R$, dưới $R/2$ như ước lượng đã nói. Nó phù hợp với phép đếm trên giấy kẻ ô trong @sec:mul-double, \qty{4.244}{cm} với bán kính \qty{10}{cm}. Mômen $2R^3/3$ giống mômen tính trong tọa độ Descartes: tọa độ thay đổi công việc, không thay đổi kết quả.
:::

Một nửa vòng dây mảnh, uốn theo cùng nửa đường tròn đó, có toàn bộ khối lượng ở khoảng cách $R$. Cùng các bước cho khối tâm của nó ở $2R/\pi = 0{,}637\,R$, cao hơn so với nửa hình tròn (@fig:mul-half-disc). Sợi dây không có khối lượng ở gần cạnh thẳng để kéo khối tâm xuống. Trong cả hai trường hợp, khối tâm nằm trên trục đối xứng, như nó phải thế, và trong trường hợp sợi dây, nó nằm trong khoảng trống, ở ngoài vật.

::: figure fig:mul-half-disc {fig=f3-04-half-disc width=0.85}
Một nửa hình tròn đồng chất bán kính $R$ và một nửa vòng dây mảnh có cùng bán kính. Khối tâm của nửa hình tròn ở $4R/(3\pi) = 0{,}424\,R$ trên cạnh thẳng (chấm màu nhấn), và khối tâm của sợi dây ở $2R/\pi = 0{,}637\,R$ (chấm rỗng), trong khoảng trống bên trong cung. Đường nét đứt đánh dấu $R/2$.
:::

## Mẹo bình phương

Một số tích phân một biến dễ tính hơn khi dùng hai biến. Hàm Gauss $e^{-x^2/a^2}$, với bề rộng $a$, mô tả sự phân tán chiều cao của một đám đông, vết của một chùm tia laser và từng thành phần vận tốc của các phân tử khí. Nguyên hàm của nó không có công thức theo các hàm sơ cấp, và Chương 3 đã tìm tích phân trên mọi $x$ bằng cách cắt mặt phẳng thành các vành tròn quanh gốc tọa độ (@sec:itg-gaussian). Lập luận đó dùng hai sự kiện của chương này: tích của hai tích phân là một tích phân kép, và một vành có diện tích $2\pi r\,\mathrm{d}r$. Dưới đây là lập luận ấy một lần nữa, với bề rộng $a$. Gọi tích phân này là $Q$:
$$ Q = \int_{-\infty}^{\infty} e^{-x^2/a^2}\,\mathrm{d}x . $$ {#eq:mul-gauss-integral}
Nhân nó với cùng tích phân theo $y$. Trong tích phân kép của $e^{-x^2/a^2}\,e^{-y^2/a^2}$ trên mặt phẳng, tích phân trong theo $x$ giữ $y$ cố định, nên thừa số $e^{-y^2/a^2}$ ra ngoài được và tích phân trong là số $Q$. Tích phân ngoài khi đó cho $Q \cdot Q$. Vậy tích của hai tích phân theo các biến độc lập là một tích phân kép trên cả mặt phẳng, và vì hàm dưới dấu tích phân dương nên các cận vô hạn không gây hại:
$$ Q^2 = \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} e^{-(x^2 + y^2)/a^2}\,\mathrm{d}x\,\mathrm{d}y . $$
Hàm dưới dấu tích phân chỉ phụ thuộc vào $x^2 + y^2 = r^2$: nó là một ngọn đồi trông giống nhau theo mọi hướng (@fig:mul-gaussian-volume). Trong tọa độ cực, với phần tử @eq:mul-polar-element, mặt phẳng là $0 \le r < \infty$ và $0 \le \varphi \le 2\pi$, và
$$ Q^2 = \int_0^{2\pi} \int_0^\infty e^{-r^2/a^2}\,r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi \cdot \frac{a^2}{2} = \pi a^2 . $$
Thừa số $r$ từ phần tử là thứ làm cho tích phân trong trở nên dễ: $r\,e^{-r^2/a^2}$ là đạo hàm của $-\tfrac12 a^2 e^{-r^2/a^2}$. Vậy
$$ Q = \sqrt{\pi}\,a . $$ {#eq:mul-gauss-value}
Với $a = 1$, tích phân bằng $\sqrt\pi = 1{,}7725$, giá trị của Chương 3.

::: figure fig:mul-gaussian-volume {fig=f3-04-gaussian-volume width=0.9}
Mặt $e^{-(x^2 + y^2)/a^2}$ trên mặt phẳng, một ngọn đồi tròn cao 1. Thể tích của nó là $\pi a^2$. Một vành mỏng của đáy, ở bán kính $r$ với bề rộng $\mathrm{d}r$, mang một lớp vỏ có thể tích $2\pi r\,e^{-r^2/a^2}\,\mathrm{d}r$ (màu nhấn). Lát cắt của ngọn đồi tại $y = 0$ là đường cong $e^{-x^2/a^2}$, có diện tích bên dưới là $\sqrt\pi\,a$.
:::

Mẹo này có một ý nghĩa hình học: thể tích dưới ngọn đồi tròn bằng bình phương diện tích dưới mặt cắt của nó. Nó chỉ dùng được cho cả đường thẳng hoặc nửa đường thẳng. Trên một khoảng hữu hạn, như từ 0 đến $a$, bình phương của tích phân là một tích phân kép trên một hình vuông, không phải trên một đĩa, và các cận trong tọa độ cực không còn là hằng số. Tích phân đó, hàm sai số, phải được tính bằng một chuỗi hoặc bằng số.

## Khi tọa độ cực không phù hợp

Tọa độ cực phù hợp với một miền có các biên là các đường tròn quanh gốc tọa độ và các tia xuất phát từ gốc: một đĩa, một vành, một hình quạt, một nửa hình tròn. Với một hình vuông, chúng tệ hơn $x$ và $y$: cạnh $x = a$ trở thành $r = a/\cos\varphi$, và các cận của $r$ phụ thuộc vào $\varphi$. Chúng còn có một điểm yếu ở gốc tọa độ, nơi $\varphi$ không có giá trị và phần tử có diện tích bằng không. Một hàm dưới dấu tích phân hữu hạn ở đó không gây rắc rối gì. Một hàm dưới dấu tích phân tăng như $1/r$ vẫn ổn, vì thừa số $r$ của phần tử khử nó. Một hàm tăng như $1/r^2$ cho một tích phân vô hạn, như trong ví dụ ở cuối @sec:mul-double.

::: check chk:mul-polar
1. Tìm diện tích của vành giữa các bán kính \qty{4.0}{cm} và \qty{5.0}{cm} bằng @eq:mul-polar-element, và so sánh nó với $2\pi r\,\Delta r$ ở bán kính giữa.
2. Một đĩa bán kính $R$ có khối lượng trên một đơn vị diện tích $\sigma = \sigma_0 r/R$, nặng hơn ở mép. Tìm khối lượng và mômen quán tính của nó đối với trục, theo đơn vị $MR^2$. Hệ số lớn hơn hay nhỏ hơn $\tfrac12$?
3. Tìm khối tâm của một phần tư hình tròn đồng chất bán kính $R$. Tại sao hai tọa độ của nó bằng nhau?
:::

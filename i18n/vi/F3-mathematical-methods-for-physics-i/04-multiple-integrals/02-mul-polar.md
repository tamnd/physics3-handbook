---
title: Tọa độ cực
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/02-mul-polar.md
source_hash: "de9d612c"
translator: agent
reviewed_by: ""
---

Lát một mặt bàn tròn bằng những viên gạch vuông nhỏ, bạn sẽ không bao giờ có mép vừa khít: viên thì nhô ra, chỗ thì hở. Các hình chữ nhật nhỏ cũng khớp kém như thế với một đĩa, một vành hay vết sáng tròn của chùm laser. Trên một tấm tròn, các tọa độ tự nhiên là khoảng cách $r$ đến tâm và góc $\varphi$ tính từ trục $x$. Mục này tìm phần tử diện tích theo hai tọa độ ấy từ một hình vẽ. Sau đó ta dùng nó cho đĩa và vành ở đầu chương và cho nửa hình tròn. Cuối cùng, nó giải một tích phân không thể tính được nếu chỉ dùng $x$.

## Phần tử trong tọa độ cực

Một điểm trong mặt phẳng có các tọa độ cực $r$ và $\varphi$, với
$$ x = r\cos\varphi , \qquad y = r\sin\varphi , $$ {#eq:mul-polar}
$r \ge 0$, và $\varphi$ từ 0 đến $2\pi$. Các đường $r$ không đổi là các đường tròn quanh gốc tọa độ, và các đường $\varphi$ không đổi là các tia xuất phát từ gốc, giống như các sợi của một mạng nhện. Hai họ đường này cắt mặt phẳng thành các mẩu nhỏ, mỗi mẩu nằm giữa hai cung và hai tia (@fig:mul-polar-element). Lấy mẩu nằm giữa các bán kính $r$ và $r + \mathrm{d}r$ và giữa các góc $\varphi$ và $\varphi + \mathrm{d}\varphi$. Cạnh dọc theo tia dài $\mathrm{d}r$. Cạnh dọc theo cung bằng bán kính nhân với góc, $r\,\mathrm{d}\varphi$, vì góc tính bằng radian là độ dài cung chia cho bán kính. Khi $\mathrm{d}r$ và $\mathrm{d}\varphi$ nhỏ, mẩu này là một hình chữ nhật có hai cạnh đó, nên
$$ \mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\varphi . $$ {#eq:mul-polar-element}
Điều quan trọng ở đây là thừa số $r$. Hai mẩu có cùng $\mathrm{d}r$ và $\mathrm{d}\varphi$ không có cùng diện tích. Mẩu ở bán kính gấp đôi có cung dài gấp đôi, nên diện tích gấp đôi. Gần tâm, các mẩu là những hình nêm mảnh, còn ở xa tâm thì chúng rộng.

::: figure fig:mul-polar-element {fig=f3-04-polar-element width=0.85 interactive=polar-element}
Phần tử trong tọa độ cực nằm giữa các bán kính $r$ và $r + \mathrm{d}r$ và các góc $\varphi$ và $\varphi + \mathrm{d}\varphi$ (màu nhấn), với các cạnh $\mathrm{d}r$ dọc theo tia và $r\,\mathrm{d}\varphi$ dọc theo cung. Một phần tử thứ hai có cùng $\mathrm{d}r$ và $\mathrm{d}\varphi$ ở bán kính bằng một nửa có diện tích bằng một nửa. Trên trang web, các thanh trượt đặt $r$ và $\varphi$, phần tử di chuyển và lớn lên theo $r$, và một ô hiển thị diện tích $r\,\mathrm{d}r\,\mathrm{d}\varphi$ bên cạnh diện tích chính xác của mẩu cong.
:::

Hình vẽ cũng cho thấy công thức đã bỏ qua điều gì. Mẩu thật là một phần của hình vành khăn, với diện tích chính xác $\tfrac12\left((r + \mathrm{d}r)^2 - r^2\right)\mathrm{d}\varphi = \left(r + \tfrac12\mathrm{d}r\right)\mathrm{d}r\,\mathrm{d}\varphi$. Số hạng $\tfrac12\mathrm{d}r$ nhỏ so với $r$, và ở giới hạn nó biến mất khỏi tích phân. Ở tâm, $r = 0$, mẩu là một tam giác chứ không phải hình chữ nhật, nhưng diện tích của nó tiến tới không, nên không đóng góp gì. Để kiểm tra, hãy cộng tất cả các phần tử của một đĩa bán kính $R$:
$$ A = \int_0^{2\pi} \int_0^R r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi \cdot \frac{R^2}{2} = \pi R^2 . $$ {#eq:mul-disc-area}
Đây là diện tích của đĩa. Trong @sec:mul-double, diện tích này cần một phép đổi biến với hàm sin. Ở đây các cận là hằng số, và hai tích phân theo $r$ và theo $\varphi$ tách rời nhau.

Nếu bạn quên thừa số $r$, đơn vị sẽ chỉ ra lỗi ngay. Kết quả $\int_0^{2\pi}\int_0^R \mathrm{d}r\,\mathrm{d}\varphi = 2\pi R$ tính bằng mét: đó là chu vi của đĩa chứ không phải diện tích. Phần tử diện tích phải là một độ dài nhân với một độ dài. Góc không có đơn vị, nên $\mathrm{d}r\,\mathrm{d}\varphi$ chỉ có một độ dài, và $r$ đem lại độ dài thứ hai.

## Cắt đĩa thành các vành

Cắt ngang một củ hành, bạn thấy các vòng tròn. Vật nào trông giống nhau ở mọi góc cũng có thể cắt như thế: tích phân theo $\varphi$ cho ngay $2\pi$, và chỉ còn lại tổng của các vành mỏng. Một vành bán kính $r$ và bề rộng $\mathrm{d}r$ có chiều dài $2\pi r$, nên diện tích là
$$ \mathrm{d}A = 2\pi r\,\mathrm{d}r . $$ {#eq:mul-ring-element}
Đây là @eq:mul-polar-element cộng hết một vòng. Nó giải thích phần (b) của @fig:mul-opening: trong một đĩa đồng chất, khối lượng giữa $r$ và $r + \mathrm{d}r$ tăng tỉ lệ với $r$, vì các vành dài dần ra. Một nửa khối lượng của đĩa nằm ngoài bán kính $R/\sqrt2 = 0{,}71\,R$, và chỉ một phần tư nằm trong $R/2$ (@fig:mul-disc-rings).

::: figure fig:mul-disc-rings {fig=f3-04-disc-rings width=0.85}
Một đĩa bán kính $R$ cắt thành tám vành có bề rộng bằng nhau. Vành ở bán kính $r$ (màu nhấn) có chiều dài $2\pi r$ và bề rộng $\mathrm{d}r$. Vành ngoài cùng có diện tích gấp 15 lần vành trong cùng. Đường tròn nét đứt ở $R/\sqrt2$ chia diện tích thành hai nửa bằng nhau.
:::

::: example ex:mul-disc-ring (Một đĩa và một vành)
Một đĩa và một vành mỏng cùng có khối lượng $M = \qty{0.50}{kg}$ và bán kính $R = \qty{0.10}{m}$. Tìm mômen quán tính của mỗi vật đối với trục đi qua tâm và vuông góc với mặt phẳng của vật.

*Ước lượng.* Toàn bộ khối lượng của vành ở khoảng cách $R$, nên mômen quán tính là $MR^2 = \qty{5.0e-3}{kg m^2}$. Khối lượng của đĩa nằm ở mọi khoảng cách từ 0 đến $R$, nên mômen quán tính nhỏ hơn.

*Vành.* Với khối lượng trên một đơn vị dài $\lambda = M/(2\pi R)$, một đoạn vành dài $R\,\mathrm{d}\varphi$ có khối lượng $\lambda R\,\mathrm{d}\varphi$, và mỗi đoạn ở khoảng cách $R$:
$$ I_\text{vành} = \int_0^{2\pi} R^2 \lambda R\,\mathrm{d}\varphi = 2\pi\lambda R^3 = MR^2 , $$
nên $I_\text{vành} = MR^2 = \qty{5.0e-3}{kg m^2}$.

*Đĩa.* Đĩa đồng chất, với khối lượng trên một đơn vị diện tích $\sigma = M/(\pi R^2)$. Theo @eq:mul-plate-inertia với $x^2 + y^2 = r^2$ và phần tử @eq:mul-polar-element,
$$ I_\text{đĩa} = \int_0^{2\pi} \int_0^R r^2\,\sigma\,r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi\sigma \frac{R^4}{4} = \frac{\pi\sigma R^4}{2} . $$
Với $\sigma \pi R^2 = M$, đây là $\tfrac12 MR^2$, nên $I_\text{đĩa} = \tfrac12 MR^2 = \qty{2.50e-3}{kg m^2}$.

*Kiểm tra.* Đĩa có mômen quán tính bằng một nửa của vành cùng khối lượng và cùng bán kính, và cả hai kết quả có đơn vị $\mathrm{kg\,m^2}$. Có hệ số $\tfrac12$ là do thừa số $r$ của phần tử: nhờ nó, hàm dưới dấu tích phân tăng như $r^3$, và các vành ngoài đóng góp nhiều nhất. Một đĩa có $I = \tfrac12 MR^2$ quay dễ như một vành cùng khối lượng có bán kính $R/\sqrt2$.
:::

Đây là lí do đồng xu thắng chiếc vành. Làm quay một vành khó gấp đôi làm quay một đĩa cùng khối lượng và cùng bán kính: với cùng một mômen lực, vành chỉ có gia tốc góc bằng một nửa. @sec:mul-cylindrical-spherical sẽ từ đó tìm ra kết quả của cuộc đua.

## Khối tâm của một nửa hình tròn

Phép đếm ô vuông đã cho gần đúng điểm thăng bằng của nửa hình tròn. Tích phân cho kết quả chính xác, và trong tọa độ cực thì phép tính rất ngắn. Nửa hình tròn của @sec:mul-double là miền $0 \le r \le R$, $0 \le \varphi \le \pi$, với các cận là hằng số. Độ cao của một điểm so với đường kính là $y = r\sin\varphi$.

::: example ex:mul-half-disc (Khối tâm của một nửa hình tròn)
Một nửa hình tròn đồng chất có bán kính $R = \qty{0.050}{m}$. Tìm độ cao của khối tâm so với cạnh thẳng.

*Ước lượng.* Nửa hình tròn rộng nhất ở cạnh thẳng, nên khối tâm nằm thấp hơn mức giữa $R/2 = \qty{0.025}{m}$.

*Mômen.* Tích phân của $y$ trên diện tích là
$$ \int_0^{\pi} \int_0^R r\sin\varphi \; r\,\mathrm{d}r\,\mathrm{d}\varphi = \frac{R^3}{3} \int_0^\pi \sin\varphi\,\mathrm{d}\varphi = \frac{2R^3}{3} . $$
Diện tích bằng một nửa của @eq:mul-disc-area, $\pi R^2/2$.

*Khối tâm.* Chia mômen cho diện tích:
$$ y_\mathrm{cm} = \frac{2R^3/3}{\pi R^2/2} = \frac{4R}{3\pi} = \qty{0.0212}{m} . $$

*Kiểm tra.* $4/(3\pi) = 0{,}4244$, nên khối tâm ở $0{,}42\,R$, dưới $R/2$ như ước lượng đã nói. Kết quả phù hợp với phép đếm trên giấy kẻ ô trong @sec:mul-double, \qty{4.244}{cm} với bán kính \qty{10}{cm}. Mômen $2R^3/3$ đúng bằng mômen tính trong tọa độ Descartes: đổi tọa độ thì cách tính thay đổi, còn kết quả không đổi.
:::

Một nửa vòng dây mảnh, uốn theo cùng nửa đường tròn đó, có toàn bộ khối lượng ở khoảng cách $R$. Làm lại các bước trên, ta được khối tâm của nó ở $2R/\pi = 0{,}637\,R$, cao hơn so với nửa hình tròn (@fig:mul-half-disc). Sợi dây không có khối lượng ở gần đường kính để kéo khối tâm xuống. Cả hai khối tâm đều nằm trên trục đối xứng, đúng như phải thế. Khối tâm của sợi dây nằm trong khoảng trống, ở ngoài vật.

::: figure fig:mul-half-disc {fig=f3-04-half-disc width=0.85}
Một nửa hình tròn đồng chất bán kính $R$ và một nửa vòng dây mảnh có cùng bán kính. Khối tâm của nửa hình tròn ở $4R/(3\pi) = 0{,}424\,R$ trên cạnh thẳng (chấm màu nhấn), và khối tâm của sợi dây ở $2R/\pi = 0{,}637\,R$ (chấm rỗng), trong khoảng trống bên trong cung. Đường nét đứt đánh dấu $R/2$.
:::

## Mẹo bình phương

Độ sáng của một vết laser giảm từ giữa ra mép theo hàm Gauss $e^{-x^2/a^2}$, với bề rộng $a$. Chiều cao của người trong một đám đông và từng thành phần vận tốc của các phân tử khí cũng theo đường cong đó. Muốn dùng nó, bạn cần diện tích dưới đường cong, nhưng nguyên hàm không viết được bằng các hàm sơ cấp. Chương 3 đã tìm diện tích ấy bằng một cách bất ngờ: chuyển từ đường thẳng sang mặt phẳng, rồi cắt mặt phẳng thành các vành (@sec:itg-gaussian). Lập luận đó dùng hai điều của chương này: tích của hai tích phân là một tích phân kép, và một vành có diện tích $2\pi r\,\mathrm{d}r$. Dưới đây là lập luận ấy một lần nữa, với bề rộng $a$. Gọi tích phân này là $Q$:
$$ Q = \int_{-\infty}^{\infty} e^{-x^2/a^2}\,\mathrm{d}x . $$ {#eq:mul-gauss-integral}
Bây giờ xét tích phân kép của $e^{-x^2/a^2}\,e^{-y^2/a^2}$ trên cả mặt phẳng. Tích phân trong, theo $x$, giữ $y$ cố định, nên có thể đưa thừa số $e^{-y^2/a^2}$ ra ngoài, và còn lại số $Q$. Tích phân ngoài, theo $y$, khi đó bằng $Q \cdot Q$. Hàm dưới dấu tích phân luôn dương, nên các cận vô hạn không gây rắc rối:
$$ Q^2 = \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} e^{-(x^2 + y^2)/a^2}\,\mathrm{d}x\,\mathrm{d}y . $$
Hàm dưới dấu tích phân chỉ phụ thuộc vào $x^2 + y^2 = r^2$: nó là một ngọn đồi trông giống nhau theo mọi hướng (@fig:mul-gaussian-volume). Trong tọa độ cực, với phần tử @eq:mul-polar-element, mặt phẳng là $0 \le r < \infty$ và $0 \le \varphi \le 2\pi$, và
$$ Q^2 = \int_0^{2\pi} \int_0^\infty e^{-r^2/a^2}\,r\,\mathrm{d}r\,\mathrm{d}\varphi = 2\pi \cdot \frac{a^2}{2} = \pi a^2 . $$
Thừa số $r$ của phần tử làm cho tích phân trong dễ tính: $r\,e^{-r^2/a^2}$ là đạo hàm của $-\tfrac12 a^2 e^{-r^2/a^2}$. Vậy
$$ Q = \sqrt{\pi}\,a . $$ {#eq:mul-gauss-value}
Với $a = 1$, tích phân bằng $\sqrt\pi = 1{,}7725$, giá trị của Chương 3.

::: figure fig:mul-gaussian-volume {fig=f3-04-gaussian-volume width=0.9}
Mặt $e^{-(x^2 + y^2)/a^2}$ trên mặt phẳng, một ngọn đồi tròn cao 1. Thể tích của nó là $\pi a^2$. Một vành mỏng của đáy, ở bán kính $r$ với bề rộng $\mathrm{d}r$, mang một lớp vỏ có thể tích $2\pi r\,e^{-r^2/a^2}\,\mathrm{d}r$ (màu nhấn). Lát cắt của ngọn đồi tại $y = 0$ là đường cong $e^{-x^2/a^2}$, có diện tích bên dưới là $\sqrt\pi\,a$.
:::

Mẹo này có thể thấy bằng hình: thể tích của ngọn đồi tròn bằng bình phương diện tích dưới đường cắt qua đỉnh. Nó chỉ dùng được cho cả đường thẳng hoặc nửa đường thẳng. Trên một khoảng hữu hạn, như từ 0 đến $a$, tích phân kép phủ một hình vuông chứ không phải một đĩa, và các cận trong tọa độ cực không còn là hằng số. Tích phân đó, hàm sai số, phải tính bằng chuỗi hoặc tính bằng số.

## Khi tọa độ cực không phù hợp

Hãy thử mô tả một sàn nhà vuông bằng khoảng cách và góc tính từ tâm sàn, bạn sẽ thấy giới hạn của công cụ này. Tọa độ cực phù hợp với một miền có các biên là các đường tròn quanh gốc tọa độ và các tia xuất phát từ gốc: một đĩa, một vành, một hình quạt, một nửa hình tròn. Với hình vuông, chúng kém hơn $x$ và $y$. Cạnh $x = a$ trở thành $r = a/\cos\varphi$, và các cận của $r$ phụ thuộc vào $\varphi$. Tọa độ cực còn có một điểm yếu ở gốc tọa độ, nơi $\varphi$ không có giá trị và phần tử có diện tích bằng không. Nếu hàm dưới dấu tích phân hữu hạn ở đó thì không có vấn đề gì. Hàm tăng như $1/r$ vẫn được, vì thừa số $r$ của phần tử khử nó. Hàm tăng như $1/r^2$ thì cho tích phân vô hạn, như trong ví dụ ở cuối @sec:mul-double.

::: check chk:mul-polar
1. Tìm diện tích của vành giữa các bán kính \qty{4.0}{cm} và \qty{5.0}{cm} bằng @eq:mul-polar-element, và so sánh nó với $2\pi r\,\Delta r$ ở bán kính giữa.
2. Một đĩa bán kính $R$ có khối lượng trên một đơn vị diện tích $\sigma = \sigma_0 r/R$, nặng hơn ở mép. Tìm khối lượng, và tìm mômen quán tính đối với trục theo đơn vị $MR^2$. Hệ số lớn hơn hay nhỏ hơn $\tfrac12$?
3. Tìm khối tâm của một phần tư hình tròn đồng chất bán kính $R$. Tại sao hai tọa độ của nó bằng nhau?
:::

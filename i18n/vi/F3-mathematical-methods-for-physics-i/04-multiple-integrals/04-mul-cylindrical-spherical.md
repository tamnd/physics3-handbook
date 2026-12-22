---
title: Tọa độ trụ và tọa độ cầu
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/04-mul-cylindrical-spherical.md
source_hash: "105dfb3b"
translator: agent
reviewed_by: ""
---

Trong những vật biết lăn, biết quay hay chuyển động trên quỹ đạo, ít vật nào có dạng hình hộp. Cái lon và ống nước tròn theo một hướng, còn quả bóng và hành tinh tròn theo mọi hướng. Có hai hệ tọa độ phù hợp với chúng. Tọa độ trụ thêm độ cao vào tọa độ cực, dùng cho cái lon, đường ống hay sợi dây. Tọa độ cầu dùng một khoảng cách và hai góc, cho quả cầu, vỏ cầu hay hành tinh. Mục này tìm phần tử thể tích của mỗi hệ từ ba cạnh của nó, rồi dùng nó tính thể tích và mômen quán tính của một quả cầu. Sau đó cuộc đua ở đầu chương bắt đầu.

## Tọa độ trụ

Giữ độ cao $z$, và thay $x$ và $y$ bằng tọa độ cực trong mỗi mặt phẳng nằm ngang:
$$ x = s\cos\varphi , \qquad y = s\sin\varphi , \qquad z = z . $$ {#eq:mul-cylindrical}
Tọa độ $s$ là khoảng cách đến trục $z$. Cuốn sách này dùng $s$ chứ không dùng $r$, vì trong tọa độ cầu, $r$ sẽ là khoảng cách đến gốc tọa độ. Hai khoảng cách này khác nhau với mọi điểm nằm ngoài mặt phẳng $xy$. Lấy phần tử trong tọa độ cực của @eq:mul-polar-element và thêm chiều cao $\mathrm{d}z$, ta được phần tử mới (@fig:mul-cylindrical-element). Các cạnh của nó là $\mathrm{d}s$, $s\,\mathrm{d}\varphi$ và $\mathrm{d}z$, và
$$ \mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z . $$ {#eq:mul-cylindrical-element}

::: figure fig:mul-cylindrical-element {fig=f3-04-cylindrical-element width=0.85}
Phần tử trong tọa độ trụ ở khoảng cách $s$ đến trục $z$, góc $\varphi$ và độ cao $z$ (màu nhấn), với ba cạnh $\mathrm{d}s$, $s\,\mathrm{d}\varphi$ và $\mathrm{d}z$. Đó là phần tử trong tọa độ cực của @fig:mul-polar-element, dựng lên một chiều cao $\mathrm{d}z$.
:::

Một hình trụ đặc đồng chất bán kính $R$ và chiều cao $h$ có thể tích $\int_0^h \int_0^{2\pi} \int_0^R s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z = \pi R^2 h$. Mômen quán tính đối với trục đối xứng là $\tfrac12 MR^2$, giống như với một đĩa. Hình trụ là một chồng đĩa, và chiều cao không làm thay đổi khoảng cách từ các mẩu đến trục. Một ống dày có bán kính trong $R_1$ và bán kính ngoài $R_2$ chỉ cần các cận mới cho $s$:
$$ I = \int_0^h \int_0^{2\pi} \int_{R_1}^{R_2} s^2 \rho\, s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z = \frac{\pi\rho h}{2}\left(R_2^4 - R_1^4\right) = \frac12 M\left(R_1^2 + R_2^2\right) , $$ {#eq:mul-pipe}
với $M = \pi\rho h (R_2^2 - R_1^2)$. Một ống \qty{2.0}{kg} có các bán kính \qty{45}{mm} và \qty{50}{mm} có $I = \qty{4.53e-3}{kg m^2}$, bằng 90 phần trăm giá trị $MR_2^2$ của một vành mỏng có bán kính ngoài đó. Hãy thử công thức với hai trường hợp đã biết: khi $R_1 = 0$, ta được hình trụ đặc, và khi $R_1 \to R_2$, ta được vành mỏng.

## Tọa độ cầu

Hai góc, vĩ độ và kinh độ, cho một con tàu biết nó đang ở đâu trên Trái Đất. Thêm khoảng cách đến tâm, bạn có thể chỉ ra bất kì điểm nào trong không gian. Vật lí dùng khoảng cách $r$ đến gốc tọa độ, góc $\theta$ tính từ trục $+z$, và góc $\varphi$ của hình chiếu của điểm đó trên mặt phẳng $xy$, đo từ trục $x$:
$$ x = r\sin\theta\cos\varphi , \qquad y = r\sin\theta\sin\varphi , \qquad z = r\cos\theta , $$ {#eq:mul-spherical}
với $r \ge 0$, $0 \le \theta \le \pi$ và $0 \le \varphi < 2\pi$. Trên Trái Đất, với $z$ dọc theo trục hướng về Bắc Cực, $\varphi$ là kinh độ và $\theta$ là góc tính từ Bắc Cực, bằng $90^\circ$ trừ vĩ độ. Khoảng cách từ điểm đó đến trục $z$ là $s = r\sin\theta$.

Phần tử có ba cạnh vuông góc với nhau (@fig:mul-spherical-element). Dọc theo bán kính, cạnh là $\mathrm{d}r$. Khi $\theta$ tăng thêm $\mathrm{d}\theta$, điểm di chuyển dọc theo một kinh tuyến, tức là một đường tròn bán kính $r$ đi qua hai cực, nên cạnh là $r\,\mathrm{d}\theta$. Khi $\varphi$ tăng thêm $\mathrm{d}\varphi$, điểm di chuyển dọc theo một vĩ tuyến. Bán kính của vĩ tuyến không phải là $r$ mà là khoảng cách đến trục, $r\sin\theta$, nên cạnh là $r\sin\theta\,\mathrm{d}\varphi$. Tích của ba cạnh là
$$ \mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi . $$ {#eq:mul-spherical-element}
Nhìn một quả địa cầu, bạn thấy ngay thừa số $\sin\theta$. Các kinh tuyến cách xa nhau ở xích đạo và gặp nhau ở hai cực: một độ kinh độ dài \qty{111}{km} ở xích đạo và bằng không ở cực. Vì vậy các phần tử ở gần hai cực rất mảnh. Thừa số $r^2$ làm cho các phần tử ở xa tâm lớn hơn, như thừa số $r$ trong mặt phẳng. Trên mặt cầu bán kính $R$, phần tử diện tích là một mặt của chiếc hộp nhỏ ấy, $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$, và cộng tất cả lại, ta được $R^2 \cdot 2 \cdot 2\pi = 4\pi R^2$, diện tích của mặt cầu.

::: figure fig:mul-spherical-element {fig=f3-04-spherical-element width=0.9}
Phần tử trong tọa độ cầu tại $(r, \theta, \varphi)$ (màu nhấn), với các cạnh $\mathrm{d}r$ dọc theo bán kính, $r\,\mathrm{d}\theta$ dọc theo kinh tuyến và $r\sin\theta\,\mathrm{d}\varphi$ dọc theo vĩ tuyến. Vĩ tuyến có bán kính $r\sin\theta$ (nét đứt), tức là khoảng cách đến trục $z$. Gần cực, cùng $\mathrm{d}\theta$ và $\mathrm{d}\varphi$ cho một phần tử mảnh hơn.
:::

::: example ex:mul-ball-volume (Thể tích của một quả cầu và khối lượng riêng của Trái Đất)
Tìm thể tích của một quả cầu bán kính $R$ trong tọa độ cầu. Sau đó coi Trái Đất là một quả cầu có bán kính trung bình $R = \const{R_E_mean}$ với khối lượng $M = \qty{5.972e24}{kg}$, và tìm khối lượng riêng trung bình.

*Ước lượng.* Một quả cầu nằm vừa trong một hình lập phương cạnh $2R$, có thể tích $8R^3$, và lấp khoảng một nửa hình lập phương đó. Với Trái Đất, $8R^3/2$ vào khoảng $\qty{1.0e21}{m^3}$.

*Thể tích.* Các cận là hằng số, nên ba tích phân tách rời nhau:
$$ V = \int_0^{2\pi} \int_0^\pi \int_0^R r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi = \frac{R^3}{3} \cdot 2 \cdot 2\pi = \frac{4\pi R^3}{3} . $$
Tích phân của $\sin\theta$ từ 0 đến $\pi$ bằng 2.

*Trái Đất.* $V = 4\pi R^3/3 = \qty{1.083e21}{m^3}$, và khối lượng riêng trung bình là $\bar\rho = M/V = \qty{5513}{kg/m^3}$.

*Kiểm tra.* Thể tích là $4{,}19\,R^3$, gần ước lượng $4R^3$. Nhặt một hòn đá lên, khối lượng riêng của nó chỉ bằng khoảng một nửa giá trị trung bình ấy: granit và bazan, các loại đá trên bề mặt, có \qty{2700}{kg/m^3} đến \qty{3000}{kg/m^3}. Vậy bên trong Trái Đất phải đặc hơn bề mặt nhiều. @sec:mul-earth tìm xem đặc hơn bao nhiêu.
:::

## Chia quả cầu thành các vỏ cầu

Bóc một quả cam vỏ dày, phần còn lại ít hơn bạn tưởng. Phần lớn quả cầu nằm ở các lớp vỏ bên ngoài. Khi khối lượng riêng chỉ phụ thuộc vào $r$, ta có thể cộng từng vỏ cầu trọn vẹn. Các tích phân theo hai góc cho ngay $\int_0^{2\pi}\int_0^\pi \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = 4\pi$, và chỉ còn lại tổng của các vỏ cầu mỏng (@fig:mul-ball-shells). Một vỏ cầu bán kính $r$ và bề dày $\mathrm{d}r$ có diện tích $4\pi r^2$, nên
$$ \mathrm{d}V = 4\pi r^2\,\mathrm{d}r . $$ {#eq:mul-shell-element}
Trong ba chiều, các vỏ cầu này đóng vai trò của các vành trong @eq:mul-ring-element. Trong một quả cầu đồng chất, các vỏ cầu nặng dần theo $r^2$, và một nửa khối lượng nằm ngoài $0{,}79\,R$, bán kính tại đó $r^3 = R^3/2$. Một phần năm phía ngoài của bán kính chứa một nửa quả cầu.

::: figure fig:mul-ball-shells {fig=f3-04-ball-shells width=1}
(a) Một quả cầu cắt mở để thấy các vỏ cầu bên trong; một vỏ cầu bán kính $r$ và bề dày $\mathrm{d}r$ (màu nhấn) có thể tích $4\pi r^2\,\mathrm{d}r$. (b) Khối lượng của một quả cầu đồng chất nằm trong bán kính $r$, so với toàn bộ, vẽ theo $r/R$: đường cong $(r/R)^3$. Một nửa khối lượng nằm ngoài $0{,}79\,R$ (nét đứt).
:::

::: example ex:mul-ball-inertia (Mômen quán tính của một quả cầu)
Một quả bi-a là một quả cầu đồng chất có khối lượng $M = \qty{0.170}{kg}$ và bán kính $R = \qty{0.028575}{m}$. Tìm mômen quán tính của nó đối với một trục đi qua tâm.

*Ước lượng.* Nhìn dọc theo trục, quả cầu giống một cái đĩa có nhiều khối lượng ở giữa hơn, vì quả cầu dày nhất ở đó. Kết quả nhỏ hơn $\tfrac12 MR^2$ của một đĩa, và giá trị $MR^2 = \qty{1.39e-4}{kg m^2}$ là một cận trên.

*Thiết lập.* Lấy trục dọc theo $z$. Một mẩu tại $(r, \theta, \varphi)$ ở khoảng cách $r\sin\theta$ đến trục, nên theo @eq:mul-solid-inertia và @eq:mul-spherical-element
$$ I = \int_0^{2\pi} \int_0^\pi \int_0^R (r\sin\theta)^2 \rho\, r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi = \rho\,\frac{R^5}{5} \int_0^\pi \sin^3\theta\,\mathrm{d}\theta \cdot 2\pi . $$
*Góc.* Viết $\sin^3\theta = \sin\theta\,(1 - \cos^2\theta)$ và đổi biến $u = \cos\theta$: tích phân trở thành $\int_{-1}^{1} (1 - u^2)\,\mathrm{d}u = \tfrac43$. Vậy $I = \tfrac{8\pi}{15}\rho R^5$. Khối lượng của quả cầu là $\tfrac{4\pi}{3}\rho R^3$, nên đây là $\tfrac25 MR^2$.

*Quả bi-a.* $I = \tfrac25 MR^2 = \qty{5.55e-5}{kg m^2}$.

*Kiểm tra.* Có một cách thứ hai để tìm hệ số mà không cần tích phân theo góc. Với mọi mẩu, $x^2 + y^2 + z^2 = r^2$, nên ba mômen quán tính đối với các trục $x$, $y$ và $z$ cộng lại bằng hai lần $\int r^2\,\mathrm{d}m$. Với một quả cầu đồng chất, tích phân đó là $\rho\,4\pi R^5/5 = \tfrac35 MR^2$. Do tính đối xứng, ba mômen bằng nhau, nên mỗi mômen bằng một phần ba của $\tfrac65 MR^2$, tức là $\tfrac25 MR^2$. Với một vỏ cầu mỏng, mọi mẩu có $r = R$, và cũng bằng cách ấy ta được $\tfrac13 \cdot 2MR^2 = \tfrac23 MR^2$.
:::

Cuộc đua cần cả hai kết quả: quả cầu đồng chất có $I = \tfrac25 MR^2$ và vỏ cầu mỏng có $I = \tfrac23 MR^2$. Kết quả thứ hai còn cần cho Trái Đất, trong @sec:mul-earth. Một vỏ cầu mỏng đồng chất bán kính $r$ và khối lượng $\mathrm{d}m$ đóng góp $\tfrac23 r^2\,\mathrm{d}m$ vào mômen quán tính đối với bất kì trục nào đi qua tâm của nó.

## Hệ số mômen quán tính

Với mỗi vật của chương này, mômen quán tính là một số nhân với $MR^2$. Số đó,
$$ \beta = \frac{I}{MR^2} , $$ {#eq:mul-inertia-factor}
chỉ phụ thuộc vào cách khối lượng phân bố, chứ không phụ thuộc vào kích thước hay khối lượng của vật. @fig:mul-inertia-bars so sánh bốn vật của cuộc đua. Vành có toàn bộ khối lượng ở khoảng cách $R$, nên $\beta = 1$, giá trị lớn nhất cho một vật nằm trong bán kính $R$. Toàn bộ khối lượng của vỏ cầu cách tâm một khoảng $R$, nhưng khoảng cách đến trục thì nhỏ hơn, nên $\beta = \tfrac23$. Đĩa có $\tfrac12$ và quả cầu đặc có $\tfrac25$. Khối lượng càng ở gần trục, hệ số càng nhỏ. Một quả cầu có khối lượng dồn về phía tâm có hệ số dưới $\tfrac25$, và Trái Đất là một quả cầu như thế (@sec:mul-earth).

::: figure fig:mul-inertia-bars {fig=f3-04-inertia-bars width=0.85}
Hệ số mômen quán tính $\beta = I/(MR^2)$ của bốn vật đối với một trục đi qua tâm: một vành 1, một vỏ cầu mỏng $\tfrac23$, một đĩa $\tfrac12$ và một quả cầu đồng chất $\tfrac25$ (các cột màu xám). Trên mỗi cột có hình phác họa của vật, với trục vẽ nét đứt.
:::

## Cuộc đua

Một vật khối lượng $M$, bán kính $R$ và mômen quán tính $I = \beta MR^2$ lăn không trượt xuống một con dốc nghiêng góc $\alpha$. Hai lực tác dụng dọc theo dốc: thành phần của trọng lực, $Mg\sin\alpha$, hướng xuống dốc, và lực ma sát tại điểm tiếp xúc, $F$, hướng lên dốc. Lực ma sát làm cho vật quay: không có nó, vật sẽ trượt. Định luật 2 Newton cho khối tâm và định luật cho chuyển động quay quanh khối tâm là
$$ M a_\mathrm{cm} = Mg\sin\alpha - F , \qquad F R = I\dot\omega . $$
Lăn không trượt nghĩa là điểm tiếp xúc đứng yên, nên tâm di chuyển một đoạn bằng $R$ nhân với góc đã quay, và $a_\mathrm{cm} = R\dot\omega$. Khi đó $F = I a_\mathrm{cm}/R^2 = \beta M a_\mathrm{cm}$, và
$$ a_\mathrm{cm} = \frac{g\sin\alpha}{1 + \beta} . $$ {#eq:mul-rolling}
Khối lượng và bán kính triệt tiêu. Chỉ còn lại hệ số $\beta$, nên chỉ cách khối lượng phân bố quyết định cuộc đua. Một vật trượt không ma sát có $a_\mathrm{cm} = g\sin\alpha$. Gia tốc của vật lăn nhỏ hơn $1 + \beta$ lần, vì một phần công của trọng lực dùng để làm vật quay. Phần đó bằng $\beta/(1 + \beta)$ động năng: một nửa với vành, một phần ba với đĩa, $\tfrac27$ với quả cầu đặc.

::: example ex:mul-rolling-race (Cuộc đua của bốn vật)
Một vành, một đĩa, một vỏ cầu mỏng và một quả cầu đồng chất được thả cùng lúc từ trạng thái nghỉ trên một con dốc nghiêng góc $\alpha = \qty{10}{\degree}$ và lăn không trượt một quãng $d = \qty{2.00}{m}$ (@fig:mul-rolling-race). Tìm thời điểm mỗi vật đến đích.

*Ước lượng.* Một vật trượt không ma sát sẽ mất $\sqrt{2d/(g\sin\alpha)}$, khoảng \qty{1.5}{s}. Mỗi vật lăn đều chậm hơn.

*Gia tốc.* Theo @eq:mul-rolling, với $g = \const{g}$ và $g\sin\alpha = \qty{1.703}{m/s^2}$, các gia tốc là $g\sin\alpha/2 = \qty{0.852}{m/s^2}$ với vành, $g\sin\alpha/(3/2) = \qty{1.136}{m/s^2}$ với đĩa, $g\sin\alpha/(5/3) = \qty{1.022}{m/s^2}$ với vỏ cầu và $g\sin\alpha/(7/5) = \qty{1.217}{m/s^2}$ với quả cầu đặc.

*Thời gian.* Từ trạng thái nghỉ, quãng đường lăn được là $\tfrac12 a_\mathrm{cm} t^2$, nên thời gian để lăn hết $d$ là $\sqrt{2d(1 + \beta)/(g\sin\alpha)}$:
$$ t_\text{vành} = \sqrt{\frac{2d \cdot 2}{g\sin\alpha}} = \qty{2.17}{s} , \qquad t_\text{đĩa} = \sqrt{\frac{2d \cdot 3/2}{g\sin\alpha}} = \qty{1.88}{s} , $$
$$ t_\text{vỏ} = \sqrt{\frac{2d \cdot 5/3}{g\sin\alpha}} = \qty{1.98}{s} , \qquad t_\text{cầu} = \sqrt{\frac{2d \cdot 7/5}{g\sin\alpha}} = \qty{1.81}{s} . $$

*Kiểm tra.* Thứ tự về đích là thứ tự của $\beta$: quả cầu đặc đến đầu tiên, rồi đến đĩa, vỏ cầu và vành. Khi đĩa đến đích, vành đã lăn được $\tfrac12 (g\sin\alpha/2)\,t_\text{đĩa}^2 = \qty{1.50}{m}$, ba phần tư quãng đường, như trong @fig:mul-opening. Tỉ số thời gian của vành và của đĩa là $\sqrt{2/(3/2)} = 1{,}155$, như nhau trên mọi con dốc.
:::

::: figure fig:mul-rolling-race {fig=f3-04-rolling-race width=1 interactive=rolling-race}
(a) Vị trí của bốn vật trên con dốc của @ex:mul-rolling-race tại $t = \qty{1.88}{s}$, khi đĩa đến đích. (b) Quãng đường lăn được theo thời gian của quả cầu đặc, đĩa, vỏ cầu và vành, bốn parabol $d = \tfrac12 a_\mathrm{cm} t^2$. Chúng đạt \qty{2.00}{m} tại các thời điểm đến đích \qty{1.81}{s}, \qty{1.88}{s}, \qty{1.98}{s} và \qty{2.17}{s} (các dấu màu nhấn). Trên trang web, người đọc chọn hai vật và một con dốc, và chúng lăn song song nhau.
:::

## Câu trả lời cho phần dự đoán

Bây giờ hãy quay lại @fig:mul-predict. Bốn vật về đích theo thứ tự quả cầu đặc, đĩa, vỏ cầu, vành, tại \qty{1.81}{s}, \qty{1.88}{s}, \qty{1.98}{s} và \qty{2.17}{s} trên con dốc của @ex:mul-rolling-race. Quả cầu đặc thắng đĩa, vì có nhiều khối lượng ở gần trục hơn: những phần của quả cầu ở gần hai đầu trục đều nằm sát trục. Vỏ cầu thắng vành cũng vì lí do đó. Một vành nặng gấp đôi vẫn đến đích đúng lúc như trước: theo @eq:mul-rolling, khối lượng triệt tiêu, như với một hòn đá rơi. Một đĩa có bán kính gấp đôi cũng vậy. Nhiều người đoán rằng vật nặng hơn, hoặc vật nhỏ hơn, sẽ thắng. Cả hai quy tắc ấy đều sai, với vật rơi cũng như với vật lăn. Chỉ có $\beta$ là quan trọng.

Phép tính này ngầm dùng ba giả thiết. Thứ nhất, các vật lăn không trượt. Muốn vậy phải có lực ma sát $F = \beta Mg\sin\alpha/(1 + \beta)$, trong khi mặt dốc chỉ có thể cho lực lớn nhất bằng hệ số ma sát nhân với $Mg\cos\alpha$. Trên một con dốc đứng, vành cần nhiều ma sát nhất nên trượt trước tiên. Thứ hai, các vật là vật rắn. Một lon súp loãng thì không phải. Súp hầu như không quay, nên lon chuyển động gần giống một khối trượt với một vành nhẹ bao quanh, và nó thắng lon rỗng. Thứ ba, không có gì khác lấy đi năng lượng. Trên một con dốc thật, ma sát lăn và lực cản của không khí lấy đi vài phần trăm, và bạn có thể thấy điều đó khi quay cuộc đua bằng điện thoại.

::: check chk:mul-cylindrical-spherical
1. Tìm mômen quán tính của một hình trụ đặc đồng chất bán kính $R$ và chiều cao $h$ đối với trục đối xứng bằng @eq:mul-cylindrical-element. Tại sao $h$ không xuất hiện trong hệ số?
2. Một quả cầu rỗng có bán kính trong $R_1 = R/2$ và bán kính ngoài $R$. Tìm hệ số $\beta$ của nó. Nó nằm ở đâu giữa $\tfrac25$ và $\tfrac23$?
3. Một đĩa và một quả cầu đặc đua xuống một con dốc $5^\circ$ dài \qty{1.0}{m}. Quả cầu thắng bao nhiêu thời gian?
:::

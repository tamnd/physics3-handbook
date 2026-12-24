---
title: Trời xanh và hoàng hôn đỏ
source: content/B1-physics-of-everyday-things/10-colour-and-light/02-col-scattering.md
source_hash: "d99bc65e"
translator: agent
reviewed_by: ""
---

Vào một ngày quang đãng, bầu trời ở xa Mặt Trời có màu lam đậm, và nhạt dần tới gần như trắng ở gần đường chân trời. Buổi chiều, cũng Mặt Trời ấy hạ thấp, ngả vàng, rồi cam, và chạm đường chân trời như một chiếc đĩa đỏ. Ánh sáng đến từ cùng một Mặt Trời suốt cả ngày, và không khí vẫn là không khí ấy. Vì sao không khí nhìn từ bên cạnh có màu lam, còn Mặt Trời nhìn qua một quãng không khí dài lại có màu đỏ?

## Tán xạ bởi phân tử

Ánh sáng là một sóng của điện trường. Khi đi qua một phân tử không khí, trường của nó đẩy các electron của phân tử qua lại với tần số của ánh sáng. Một điện tích dao động phát ra ánh sáng của riêng nó, theo mọi hướng. Vậy mỗi phân tử lấy đi một chút ánh sáng khỏi chùm tia và ném nó sang ngang. Hiện tượng này gọi là [tán xạ]{.idx}. Không có nó, bầu trời ban ngày sẽ đen, như trên Mặt Trăng, với Mặt Trời là một đĩa trắng trên nền đen ấy.

Một phân tử nitơ có bề ngang khoảng $\qty{0.3}{nm}$, nhỏ hơn một sóng ánh sáng hơn một nghìn lần. Với một vật tán xạ nhỏ như vậy, năm 1871 Rayleigh tìm ra rằng công suất tán xạ tăng theo một chia lũy thừa bậc bốn của bước sóng [@rayleigh1871]. Lí do như sau. Với một biên độ dao động cho trước, gia tốc của electron tăng theo bình phương tần số. Trường mà nó phát ra tăng theo gia tốc của nó. Công suất tỉ lệ với bình phương của trường, nên tỉ lệ với $f^4$, tức là $1/\lambda^4$. E4 suy ra định luật này đầy đủ. Với hai bước sóng, định luật cho tỉ số của các công suất tán xạ:
$$ \frac{P_\mathrm{s}(\lambda_1)}{P_\mathrm{s}(\lambda_2)} = \left(\frac{\lambda_2}{\lambda_1}\right)^4 . $$ {#eq:col-rayleigh}
@fig:col-scatter vẽ định luật này trên dải nhìn thấy, cùng với ánh sáng của bầu trời suy ra từ nó.

::: figure fig:col-scatter {fig=b1-10-scatter width=1}
(a) Công suất mà một phân tử nhỏ tán xạ theo bước sóng, tỉ lệ với $1/\lambda^4$, chia tỉ lệ để bằng 1 ở $\qty{550}{nm}$. Nó bằng 2,23 ở $\qty{450}{nm}$ và 0,38 ở $\qty{700}{nm}$. (b) Đường cong ghi ánh sáng Mặt Trời là phổ phía trên khí quyển, lấy từ bộ dữ liệu `solar-g173`. Đường cong ghi tán xạ là cùng phổ ấy nhân với độ tán xạ của hình (a). Cả hai được chia tỉ lệ để bằng 1 ở $\qty{550}{nm}$. Đường cong tán xạ là mô hình của ánh sáng bị không khí sạch tán xạ một lần. Nó dâng lên về phía đầu tím.
:::

::: example ex:col-blue-red (Lam so với đỏ)
Không khí tán xạ ánh sáng lam $\qty{450}{nm}$ mạnh hơn ánh sáng đỏ $\qty{700}{nm}$ bao nhiêu lần?

*Ước lượng.* Tỉ số của hai bước sóng khoảng 1,5. Bình phương của nó khoảng 2,3, và lũy thừa bậc bốn là bình phương của số đó, khoảng 5.

*Lời giải.* Theo @eq:col-rayleigh,
$$ \frac{P_\mathrm{s}(\qty{450}{nm})}{P_\mathrm{s}(\qty{700}{nm})} = \left(\frac{700}{450}\right)^4 = 1.556^4 = 5.86 . $$

*Kiểm tra.* Hệ số lớn hơn 1, nên ánh sáng lam bị tán xạ nhiều hơn, đúng như phải thế với sóng ngắn hơn. Bình phương, 2,42, gần với ước lượng 2,3, và $2{,}42^2 = 5{,}86$.
:::

Vậy ánh sáng của bầu trời ở xa Mặt Trời là ánh sáng Mặt Trời với đầu lam được nâng lên gần sáu lần so với đầu đỏ. Đó là màu lam của bầu trời. Đường cong tán xạ của @fig:col-scatter còn dâng cao hơn nữa về phía tím, vậy sao bầu trời không có màu tím? Ánh sáng Mặt Trời vốn có ít màu tím, và dải màu tím hẹp. Mắt cũng đáp ứng yếu với nó, như @fig:col-cones cho thấy. Hỗn hợp tán xạ kích thích cả ba loại tế bào nón, tế bào nón S mạnh hơn so với ánh sáng Mặt Trời, và não gọi nó là màu lam nhạt.

## Quãng đường qua không khí

Vào buổi trưa, ánh sáng Mặt Trời đi qua không khí gần như thẳng xuống. Lúc hoàng hôn, nó lướt sát mặt đất và đi qua nhiều không khí hơn hẳn trên đường đi. Mỗi lớp không khí tán xạ đi một phần nhỏ của chùm tia, và các phần này cộng dồn thành một hàm mũ. Một chùm tia công suất $P_0$ đi qua không khí tới nơi với
$$ P = P_0\,e^{-\tau m} . $$ {#eq:col-extinction}
Ở đây $\tau$ là [độ sâu quang học]{.idx} của không khí theo phương thẳng đứng, một số không có đơn vị. [Khối khí quyển]{.idx} $m$ là độ dài của quãng đường qua không khí, tính theo bội của quãng đường thẳng đứng. Với không khí sạch và khô, sự tán xạ bởi các phân tử cho độ sâu quang học gần 0,1 ở $\qty{550}{nm}$ [@bodhaine1999]. Nó tăng theo $1/\lambda^4$ như sự tán xạ, nên
$$ \tau(\lambda) = 0.1 \times \left(\frac{\qty{550}{nm}}{\lambda}\right)^4 . $$ {#eq:col-tau}
Công thức này cho 0,22 ở $\qty{450}{nm}$ và 0,038 ở $\qty{700}{nm}$.

Với Mặt Trời ở cao trên trời, cách thiên đỉnh một góc $z$, quãng đường dài hơn quãng đường thẳng đứng theo hệ số $m = 1/\cos z$. Ở $z = \qty{60}{°}$, ánh sáng đi qua hai khối khí quyển. Gần đường chân trời quy tắc này không còn đúng, vì nó sẽ làm quãng đường dài vô tận. Trái Đất tròn, nên quãng đường vẫn hữu hạn. Hãy hình dung không khí như một lớp vỏ có khối lượng riêng đều và độ cao $H = \qty{8}{km}$ trên một Trái Đất bán kính $R = \const{R_E_mean}$. Hình học của hai đường tròn cho
$$ m = \sqrt{\left(\frac{R}{H}\cos z\right)^2 + \frac{2R}{H} + 1} - \frac{R}{H}\cos z . $$ {#eq:col-air-mass}
Với $z = 0$ biểu thức này bằng 1. Với Mặt Trời ở đường chân trời, $z = \qty{90}{°}$, nó bằng $\sqrt{2R/H + 1} = 39{,}9$. Khi đó ánh sáng đi qua $\qty{319}{km}$ của lớp vỏ, so với $\qty{8}{km}$ lúc trưa. @fig:col-paths vẽ hai quãng đường ấy. Không khí thật loãng dần theo độ cao, và các bảng tính cho một khí quyển thật cho 38 ở đường chân trời [@kasten1989], gần với mô hình.

::: figure fig:col-paths {fig=b1-10-paths width=1}
Quãng đường của ánh sáng Mặt Trời qua không khí tới một người quan sát lúc trưa và lúc hoàng hôn. Trái Đất là một đường tròn bán kính $\const{R_E_mean}$, và không khí là một lớp vỏ dày $\qty{8}{km}$. Lớp vỏ được vẽ dày gấp mười lần so với tỉ lệ thật, để có thể nhìn thấy. Tia từ Mặt Trời ở thiên đỉnh đi qua lớp vỏ trong $\qty{8}{km}$. Tia từ Mặt Trời ở đường chân trời lướt sát mặt đất và đi qua $\qty{319}{km}$ của lớp vỏ, xa gấp 39,9 lần.
:::

::: example ex:col-sunset (Mặt Trời ở đường chân trời)
Lấy độ sâu quang học của @eq:col-tau. Xét ánh sáng Mặt Trời ở $\qty{450}{nm}$, $\qty{550}{nm}$ và $\qty{700}{nm}$. Phần nào của mỗi ánh sáng tới được mặt đất lúc trưa khi Mặt Trời ở thiên đỉnh, và lúc hoàng hôn với $m = 40$?

*Ước lượng.* Lúc trưa $\tau m$ nhỏ hơn 1 nhiều với cả ba, nên phần lớn ánh sáng đi qua được. Lúc hoàng hôn $\tau m$ khoảng 4 với màu lục, nên màu lục giảm theo $e^{-4}$, khoảng một phần năm mươi.

*Lời giải.* Theo @eq:col-extinction, phần đi qua là $e^{-\tau m}$. Lúc trưa, $m = 1$:
$$ e^{-0.223} = 0.80 , \qquad e^{-0.100} = 0.90 , \qquad e^{-0.038} = 0.96 . $$
Lúc hoàng hôn, $m = 40$:
$$ e^{-8.93} = 1.3 \times 10^{-4} , \qquad e^{-4.00} = 0.018 , \qquad e^{-1.52} = 0.22 . $$

*Kiểm tra.* Lúc hoàng hôn, ánh sáng lục mờ hơn lúc trưa 49 lần, và ánh sáng đỏ mờ hơn 4,4 lần. Ánh sáng lam mờ hơn 6000 lần. Lúc này ánh sáng đỏ đi qua tốt hơn ánh sáng lam 1600 lần, nên Mặt Trời trông đỏ.
:::

@fig:col-airmass cho thấy toàn bộ phổ của Mặt Trời sau một khối khí quyển và sau bốn mươi khối, theo cùng mô hình đó. Sau bốn mươi khối khí quyển, gần như không còn gì dưới $\qty{500}{nm}$. Khi đó đĩa Mặt Trời chỉ được chiếu sáng bởi đầu cam và đỏ. Hoàng hôn thật còn mờ hơn nữa, vì bụi, khói và giọt nước trong lớp không khí thấp cũng tán xạ, và ôzôn hấp thụ một phần màu cam.

::: figure fig:col-airmass {fig=b1-10-airmass width=1 interactive=col-sunset}
Phổ của Mặt Trời phía trên khí quyển, lấy từ bộ dữ liệu `solar-g173`. Bên dưới là các phổ mô hình sau một và sau bốn mươi khối khí quyển, với độ sâu quang học của @eq:col-tau. Trục đứng theo thang logarit, tính bằng oát trên mỗi mét vuông cho mỗi nanômét. Sau một khối khí quyển, đường cong thấp hơn một chút so với phía trên khí quyển, nhiều nhất ở đầu tím. Sau bốn mươi khối khí quyển, nó thấp hơn nhiều, và rơi dốc về phía màu lam. Trong hình động, một thanh trượt đặt độ cao của Mặt Trời trên đường chân trời, và đường cong phía dưới đi theo khối khí quyển của @eq:col-air-mass.
:::

## Bầu trời phân cực

Hãy quay lưng về phía Mặt Trời, nhìn bầu trời qua kính râm phân cực, và nghiêng đầu từ bên này sang bên kia. Trong một dải của bầu trời, màu lam tối đi rồi sáng lên khi bạn nghiêng đầu. Dải này nằm cách Mặt Trời $\qty{90}{°}$. Khi Mặt Trời ở thấp phía tây, dải chạy từ bắc xuống nam qua thiên đỉnh.

Lí do nằm ở dao động của các electron. Ánh sáng Mặt Trời dao động theo mọi hướng vuông góc với chùm tia, nên nó đẩy các electron của một phân tử theo tất cả các hướng đó. Một điện tích dao động không phát ánh sáng dọc theo phương dao động của nó. Vậy ánh sáng tán xạ vuông góc với chùm tia chỉ giữ lại một phương dao động, và nó [phân cực]{.idx}. E3 trình bày điều này đầy đủ (@sec:pol-nature). Với ánh sáng tán xạ một lần, mô hình của E3 cho độ phân cực $P = 1$ ở $\qty{90}{°}$ cách Mặt Trời (@eq:pol-sky). Bầu trời thật đạt khoảng 0,66 ở $\qty{450}{nm}$ [@pust2008], và @fig:col-polar so sánh mô hình với giá trị đỉnh này. Một phần ánh sáng bị tán xạ hai lần hoặc hơn, bởi không khí, bởi bụi và bởi mặt đất, và mỗi lần tán xạ mới lại trộn các phương dao động.

::: figure fig:col-polar {fig=b1-10-polar width=1}
Độ phân cực của ánh sáng bầu trời theo góc $\gamma$ tính từ Mặt Trời. Đường cong là mô hình của E3 cho ánh sáng tán xạ một lần, $\sin^2\gamma/(1 + \cos^2\gamma)$, với đỉnh bằng 1 ở $\qty{90}{°}$. Điểm là giá trị lớn nhất đo được trên bầu trời quang, 0,66 ở $\qty{450}{nm}$ và $\qty{90}{°}$ cách Mặt Trời.
:::

Kính râm phân cực dùng điều này. Chúng cho qua ánh sáng dao động lên xuống và chặn ánh sáng dao động ngang. Bài thực hành ở @sec:col-rainbow-lab tìm thấy cùng hiệu ứng ấy trong một cốc nước pha sữa.

## Mây trắng

Một đám mây gồm các giọt nước, thường có bề ngang khoảng $\qty{10}{µm}$. Kích thước đó khoảng hai mươi lần bước sóng của ánh sáng lục. Các giọt lớn như vậy không phải là vật tán xạ nhỏ, và quy tắc $1/\lambda^4$ không đúng với chúng. Chúng tán xạ mọi bước sóng nhìn thấy gần như như nhau. Ánh sáng Mặt Trời bị đám mây tán xạ giữ đủ mọi màu, nên đám mây có màu trắng. Một đám mây dày tán xạ phần lớn ánh sáng ngược lên trên, và ít ánh sáng đi qua được. Vì thế đáy của nó trông xám, và một đám mây giông nhìn từ dưới lên có thể trông gần như đen.

@fig:col-drops so sánh hai loại vật tán xạ. Nằm giữa chúng là các hạt khói và hạt mù nhỏ, nhỏ hơn bước sóng một chút. Chúng tán xạ màu lam nhiều hơn màu đỏ, nhưng ít dốc hơn các phân tử. Vì thế khói từ bếp củi trông hơi lam trên nền cây tối, còn Mặt Trời nhìn qua nó trông màu cam.

::: figure fig:col-drops {fig=b1-10-drops width=1}
Các vật tán xạ nhỏ và lớn tán xạ ánh sáng lam, lục và đỏ mạnh đến đâu, chia tỉ lệ để bằng 1 với màu lục. (a) Các phân tử không khí, nhỏ hơn bước sóng rất nhiều. So với màu lục ở $\qty{550}{nm}$, màu lam ở $\qty{450}{nm}$ bị tán xạ mạnh gấp 2,23 lần, và màu đỏ ở $\qty{700}{nm}$ bằng 0,38 lần. (b) Các giọt mây, bề ngang khoảng $\qty{10}{µm}$: ba cột bằng nhau.
:::

Cốc nước pha sữa ở phần mở đầu là một bầu trời nhỏ. Các giọt chất béo trong sữa nhỏ, nhiều giọt nhỏ hơn một micrômét rất nhiều. Nhìn từ bên cạnh, ngang qua chùm sáng của đèn pin, nước tán xạ màu lam nhiều hơn màu đỏ và trông lam nhạt. Ánh sáng đi xuyên qua cốc đã mất một phần màu lam, nên vệt sáng trên tấm bìa có màu vàng hoặc cam. Thêm sữa vào, và nhiều ánh sáng hơn bị tán xạ nhiều lần. Khi đó cốc nước chuyển sang màu trắng, như một đám mây.

::: check chk:col-scattering
1. Không khí tán xạ ánh sáng tím $\qty{400}{nm}$ mạnh hơn ánh sáng đỏ $\qty{700}{nm}$ bao nhiêu lần?
2. Dùng @eq:col-tau và @eq:col-extinction. Phần nào của ánh sáng lục $\qty{550}{nm}$ tới được mặt đất khi Mặt Trời cách thiên đỉnh $\qty{60}{°}$?
3. Nhìn từ một máy bay ở phía trên, một đám mây dày có màu trắng sáng. Nhìn từ mặt đất bên dưới, đáy của nó màu xám. Vì sao?
:::

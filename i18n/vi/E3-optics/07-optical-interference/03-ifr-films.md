---
title: Màng mỏng
source: content/E3-optics/07-optical-interference/03-ifr-films.md
source_hash: "465d4c34"
translator: agent
reviewed_by: ""
---

Màng xà phòng chuyển sang màu đen ngay trước khi vỡ. Thế nhưng mỗi mặt của màng phản xạ khoảng 2 phần trăm ánh sáng, và màng mỏng hơn vẫn có hai mặt. Tại sao màng mỏng nhất lại không phản xạ gì? Câu trả lời nằm ở hai sóng phản xạ và ở dấu của mỗi lần phản xạ. Mục này cộng hai sóng, và nhờ đó giải thích màng xà phòng, vết dầu, vân tròn Newton và lớp phủ trên ống kính camera.

## Hai lần phản xạ

Ánh sáng gặp màng thì tách ra ở mặt trước. Một phần phản xạ, một phần đi tiếp tới mặt sau, ở đó một phần lại phản xạ. Mỗi mặt lấy một phần biên độ của cùng một sóng, nên hai chùm phản xạ đến từ một nguồn. Cách tách sóng như vậy là **chia biên độ**. Hai chùm rời màng song song cạnh nhau và gặp nhau trong mắt, và giao thoa của chúng gọi là **giao thoa trên bản mỏng**.

Hai yếu tố quyết định độ lệch pha của hai chùm (@fig:ifr-film-rays). Yếu tố thứ nhất là đường đi thêm của chùm thứ hai, chùm đi qua màng hai lần. Yếu tố thứ hai là dấu của mỗi lần phản xạ. Khi tới vuông góc, hệ số phản xạ là $r = (n_1 - n_2)/(n_1 + n_2)$ (@eq:frs-normal). Ánh sáng phản xạ trên vật liệu có chiết suất lớn hơn có $r < 0$, nên trường đổi dấu, tức là pha thay đổi nửa vòng. Ánh sáng phản xạ trên vật liệu có chiết suất nhỏ hơn giữ nguyên dấu.

::: figure fig:ifr-film-rays {fig=e3-07-film-rays width=1}
Hai tia phản xạ của màng mỏng, vẽ xiên để tách chúng ra. (a) Màng xà phòng có $n = 1{,}333$ trong không khí, độ dày $d$. Tia 1 đổi dấu ở mặt trước, và tia 2 giữ nguyên dấu ở mặt sau. (b) Dầu có $n = 1{,}47$ trên nước có $n = 1{,}333$ cho cùng kiểu đổi dấu. (c) Lớp MgF₂ có $n = 1{,}38$ trên thủy tinh có $n = 1{,}52$: cả hai tia đều đổi dấu.
:::

Trong màng xà phòng ở không khí, tia 1 phản xạ trên nước và đổi dấu, với $r_1 = -0{,}143$. Tia 2 phản xạ ở mặt sau trên không khí và giữ nguyên dấu, với $r_2 = +0{,}143$ (@fig:ifr-film-rays (a)). Đường đi thêm của tia 2 phụ thuộc vào góc của ánh sáng bên trong màng.

::: derivation der:ifr-film-path (Hiệu đường đi trong màng)
Cho ánh sáng gặp màng có chiết suất $n$ và độ dày $d$ dưới góc $\theta_1$ trong không khí, với góc $\theta_\mathrm{t}$ bên trong màng. Tia 2 đi vào ở A, phản xạ ở mặt sau tại B và đi ra ở C. Tia 1 phản xạ ở C. Khi tia 2 đi vào ở A, tia 1 ở điểm D, với AD vuông góc với các tia. Mỗi đoạn AB và BC có độ dài $d/\cos\theta_\mathrm{t}$, nên quang lộ của tia 2 trong màng là $2nd/\cos\theta_\mathrm{t}$. Trong lúc đó tia 1 đi từ D tới C trong không khí. AC bằng $2d\tan\theta_\mathrm{t}$, nên theo định luật Snell DC $= 2d\tan\theta_\mathrm{t}\sin\theta_1 = 2nd\tan\theta_\mathrm{t}\sin\theta_\mathrm{t}$. Hiệu quang lộ là
$$ \Delta L_\mathrm{opt} = \frac{2nd}{\cos\theta_\mathrm{t}} - \frac{2nd\sin^2\theta_\mathrm{t}}{\cos\theta_\mathrm{t}} = 2nd\cos\theta_\mathrm{t} . $$ {#eq:ifr-film-path}
:::

Với @eq:ifr-phase và nửa vòng của tia 1, hai chùm của màng xà phòng có độ lệch pha
$$ \delta = \frac{4\pi n d\cos\theta_\mathrm{t}}{\lambda} + \pi . $$ {#eq:ifr-film-phase}
Trong ánh sáng phản xạ, màng sáng ở chỗ $\delta$ là một số nguyên vòng, và tối ở chỗ độ lệch pha là một số lẻ nửa vòng. Quy tắc thứ nhất cho các vân phản xạ sáng, quy tắc thứ hai cho các vân tối:
$$ 2nd\cos\theta_\mathrm{t} = \left(m + \tfrac12\right)\lambda , \qquad 2nd\cos\theta_\mathrm{t} = m\lambda , $$ {#eq:ifr-film-rule}
với $m = 0, 1, 2, \ldots$ Các quy tắc này đúng với mọi màng có một lần phản xạ đổi dấu và một lần không.

Giờ ta có thể giải thích màng đen: khi $d$ tiến tới không, $\delta$ tiến tới $\pi$, và hai trường phản xạ chỉ ngược chiều nhau. Tia 2 mất một chút mỗi lần đi qua mặt trước, nên các độ rọi năng lượng phản xạ có tỉ số $(1 - 0{,}0204)^2 = 0{,}960$. Theo @eq:ifr-visibility, các vân của chúng có $\mathcal{V} = 0{,}9998$, nên hai trường triệt tiêu nhau gần như hoàn toàn. Màng dày \qty{10}{nm} phản xạ 0,2 phần trăm ánh sáng lục, bằng một phần mười lượng mà một mặt phản xạ. Màng không phải hết chất để phản xạ, mà là hai lần phản xạ của màng triệt tiêu nhau.

## Màng xà phòng và vết dầu

Màng có độ dày cho trước phản xạ màu nào? Mỗi bước sóng của ánh sáng trắng có độ lệch pha riêng trong @eq:ifr-film-phase, nên có bước sóng phản xạ mạnh, có bước sóng hầu như không phản xạ. Ánh sáng phản xạ thiếu một số màu, và mắt thấy phần còn lại thành một màu. @fig:ifr-film-colours tính màu này cho màng xà phòng, từ phổ và từ cách mắt nhìn màu.

::: figure fig:ifr-film-colours {fig=e3-07-film-colours width=1 interactive=ifr-film}
Màu của ánh sáng trắng phản xạ trên màng xà phòng có $n = 1{,}333$ khi tới vuông góc, tính từ độ phản xạ ở mỗi bước sóng. (a) Màu theo độ dày $d$ từ 0 tới \qty{1500}{nm}. Màng mỏng nhất màu đen, và các màu lặp lại với độ đậm giảm dần cho tới khi nhạt thành màu trắng mờ ở trên khoảng \qty{1}{\micro m}. (b) Độ phản xạ theo bước sóng với $d = \qty{300}{nm}$, cùng màu của ánh sáng phản xạ. Trong hình động, hãy kéo độ dày và xem phổ phản xạ và màu thay đổi khi màng mỏng dần tới màu đen.
:::

::: example ex:ifr-soap-300 (Màng xà phòng dày 300 nm)
Màng xà phòng có $n = 1{,}333$ dày \qty{300}{nm}. Ánh sáng trắng chiếu lên màng dọc theo pháp tuyến. Màng phản xạ mạnh nhất những bước sóng nào và yếu nhất những bước sóng nào? Màng trông có màu gì?

*Ước lượng.* Đường đi thêm là $2nd \approx \qty{800}{nm}$, dài hơn một bước sóng ánh sáng nhìn thấy một chút, nên chỉ có một bậc sáng rơi vào vùng nhìn thấy.

*Lời giải.* Ở đây $2nd = 2 \times 1{,}333 \times \qty{300}{nm} = \qty{799.8}{nm}$. Theo @eq:ifr-film-rule, các bước sóng sáng là $\lambda = 2nd/(m + \tfrac12)$: 1599,6; 533,2 và \qty{319.9}{nm} với $m = 0$, 1 và 2. Các bước sóng tối là $\lambda = 2nd/m$: 799,8; 399,9 và \qty{266.6}{nm}. Trong vùng nhìn thấy, từ 400 tới \qty{700}{nm}, màng phản xạ mạnh nhất ánh sáng lục \qty{533}{nm}, và hầu như không phản xạ ánh sáng tím gần \qty{400}{nm}. Màng trông màu lục.

*Kiểm tra.* @fig:ifr-film-colours (b) cho độ phản xạ lớn nhất, 0,078, ở \qty{533}{nm} và bằng không ở \qty{400}{nm}. Giá trị lớn nhất gần bằng $4 \times 0{,}0204$, vì hai trường bằng nhau cùng nhịp cho độ rọi năng lượng gấp bốn lần một trường.
:::

Giọt dầu trên mặt đường ướt loang thành lớp mỏng cỡ màng xà phòng. Dầu có chiết suất khoảng 1,47, lớn hơn nước. Vậy tia 1 phản xạ trên dầu và đổi dấu, còn tia 2 phản xạ trên nước, có chiết suất nhỏ hơn, và giữ nguyên dấu. Kiểu đổi dấu giống như ở màng xà phòng, và @eq:ifr-film-rule đúng với chiết suất của dầu. Các màu cho thấy chỗ lớp dầu mỏng hơn khoảng một micrômét. Mỗi vòng màu đánh dấu một đường cùng độ dày, giống như các đường đồng mức trên bản đồ.

Hai mặt của lớp dầu phản xạ các trường không bằng nhau, $r_1 = -0{,}190$ và $r_2 = +0{,}049$, nên các vân của vết dầu có độ rõ chỉ khoảng 0,47. Màu của vết dầu nhạt hơn màu của màng xà phòng. Chúng hiện rõ nhất trên mặt đường tối, nơi hấp thụ ánh sáng đi qua lớp dầu.

## Nêm và vân tròn Newton

Đặt tấm thủy tinh phẳng này lên tấm kia, và kê sợi tóc dưới một đầu của tấm trên. Giữa hai tấm tạo thành nêm không khí mỏng có góc nhỏ $\alpha$ (@fig:ifr-wedge). Ở khoảng cách $x$ tính từ đường tiếp xúc, lớp không khí dày $d = \alpha x$. Tia 1 phản xạ ở mặt dưới của tấm trên, trên không khí, và giữ nguyên dấu. Tia 2 phản xạ trên tấm dưới, trên thủy tinh, và đổi dấu. Vậy lại có một nửa vòng, và với $n = 1$, các vân tối nằm ở chỗ $2\alpha x = m\lambda$. Đường tiếp xúc là vân tối, và các vân tối là những đường thẳng song song với nó, cách nhau
$$ \Delta x = \frac{\lambda}{2\alpha} $$ {#eq:ifr-wedge}
Từ vân tối này sang vân tối kế tiếp, lớp không khí dày thêm nửa bước sóng.

::: figure fig:ifr-wedge {fig=e3-07-wedge width=1}
Nêm không khí. (a) Nhìn từ bên cạnh: hai tấm thủy tinh chạm nhau ở một đầu, và sợi tóc giữ chúng cách nhau ở đầu kia. Góc $\alpha$ được vẽ lớn hơn nhiều so với thực tế. (b) Nhìn từ trên xuống trong ánh sáng một màu: các vân tối thẳng song song với đường tiếp xúc tối, cách nhau $\lambda/(2\alpha)$.
:::

Người thợ quang học kiểm tra mặt thủy tinh theo cách tương tự. Cô đặt nó lên tấm mẫu phẳng và nhìn các vân. Các vân thẳng, cách đều nhau nghĩa là bề mặt phẳng. Mỗi vân đánh dấu một bậc nửa bước sóng của khe hở. Vậy trong ánh sáng lục \qty{550}{nm}, chỗ lồi cao \qty{0.14}{\micro m} làm vân cong đi nửa khoảng vân.

Newton đặt thấu kính có mặt cong thoải lên tấm phẳng. Khe không khí giữa chúng tăng dần từ không tại điểm tiếp xúc, và các đường cùng độ dày của khe là những đường tròn. Trong ánh sáng một màu, Newton thấy các vòng tối và sáng quanh một chấm đen [@newton1704]. **Vân tròn Newton** suy ra từ hình dạng của khe hở (@fig:ifr-newton).

::: figure fig:ifr-newton {fig=e3-07-newton width=1}
Vân tròn Newton. (a) Hình học, không theo tỉ lệ. Mặt thấu kính bán kính $R$ tựa trên tấm phẳng, với khe không khí $d = r^2/(2R)$ ở bán kính $r$. (b) Các vân tròn trong ánh sáng phản xạ, tính cho thấu kính của Newton, $R = \qty{2.3114}{m}$, và $\lambda = \qty{570.8}{nm}$. Tâm là vân tối, và vân tròn tối thứ năm có bán kính $r_5 = \qty{2.57}{mm}$.
:::

::: derivation der:ifr-newton (Bán kính của các vân tròn)
Cho mặt thấu kính là một phần của mặt cầu bán kính $R$, chạm tấm phẳng tại tâm. Ở đây $R$ là bán kính, không phải độ phản xạ. Ở khoảng cách $r$ tính từ trục, khe hở là $d$, và tam giác vuông ở @fig:ifr-newton (a) cho $R^2 = r^2 + (R - d)^2$, nên $r^2 = 2Rd - d^2$. Khe hở nhỏ hơn $R$ rất nhiều, nên ta có thể bỏ $d^2$:
$$ d = \frac{r^2}{2R} . $$ {#eq:ifr-newton-gap}
Như ở nêm, tia 2 đổi dấu ở tấm phẳng còn tia 1 thì không. Các vân tròn tối nằm ở chỗ $2d = m\lambda$, tại các bán kính
$$ r_m = \sqrt{m\lambda R} , \qquad m = 0, 1, 2, \ldots $$ {#eq:ifr-newton-rings}
:::

Các bán kính tăng theo căn bậc hai của $m$, nên các vân tròn càng ra xa càng sít nhau. Newton đo chúng rất cẩn thận, và các số của ông vẫn cho được bước sóng ánh sáng.

::: example ex:ifr-newton (Vân tròn thứ năm và thứ mười của Newton)
Trong Quyển II của *Opticks*, Newton đặt thấu kính mài theo mặt cầu có đường kính 182 inch lên tấm kính phẳng [@newton1704]. Sau một hiệu chỉnh nhỏ cho góc nhìn của ông qua tấm kính, ông thấy đường kính của vân tròn tối thứ năm là $16/79$ inch. Tìm bước sóng mà các số này cho, và bán kính của vân tròn tối thứ mười.

*Ước lượng.* Các bán kính tăng theo $\sqrt{m}$, nên vân tròn thứ mười rộng khoảng $\sqrt{2} \approx 1{,}4$ lần vân tròn thứ năm. Vân tròn thứ năm có bán kính khoảng \qty{2.6}{mm}, nên vân tròn thứ mười phải có khoảng \qty{3.6}{mm}.

*Lời giải.* Một inch bằng \qty{25.4}{mm}. Thấu kính có $R = 91$ inch $= \qty{2.3114}{m}$, và vân tròn tối thứ năm có $r_5 = 8/79$ inch $= \qty{2.572}{mm}$. @eq:ifr-newton-rings với $m = 5$ cho
$$ \lambda = \frac{r_5^2}{5R} = \frac{(\qty{2.572e-3}{m})^2}{5 \times \qty{2.3114}{m}} = \qty{572}{nm} . $$
Vân tròn tối thứ mười có $r_{10} = r_5\sqrt{10/5} = \qty{3.64}{mm}$.

*Kiểm tra.* @eq:ifr-newton-gap cho khe hở $d = \qty{1.431}{\micro m}$ ở vân tròn thứ năm, tức là $5\lambda/2$. Newton viết độ dày này là $100/1774784$ inch, cũng là \qty{1.431}{\micro m}.
:::

Newton dùng ánh sáng trắng, nên các vân tròn tối của ông tối nhất với những màu mà mắt thấy rõ nhất, gần \qty{570}{nm}. Một hiệu chỉnh nhỏ cho góc nhìn xiên cho ông giá trị $1/89000$ inch với lớp không khí ở vân tròn tối thứ nhất. Gấp đôi giá trị này là $1/44500$ inch, tức \qty{570.8}{nm}, chính là con số mà Young hiểu là bước sóng (@sec:ifr-young).

## Lớp phủ của thấu kính

Mỗi mặt của thấu kính thủy tinh phản xạ khoảng 4 phần trăm ánh sáng, và ống kính camera có nhiều mặt. Chương 6 đã thấy rằng tám mặt không phủ làm mất 29 phần trăm ánh sáng, còn các mặt có phủ mất ít hơn nhiều (@sec:frs-energy). Lớp phủ là lớp mỏng hơn một bước sóng, và nó có tác dụng vì hai lần phản xạ trên lớp triệt tiêu nhau.

Phủ lên thủy tinh một lớp mỏng magie florua, MgF₂, có chiết suất $n_\mathrm{c} = 1{,}3785$ ở \qty{550}{nm} [@dodge1984]. Tia 1 phản xạ trên MgF₂, có chiết suất lớn hơn không khí, và đổi dấu. Tia 2 phản xạ trên thủy tinh, có chiết suất lớn hơn MgF₂, và cũng đổi dấu (@fig:ifr-film-rays (c)). Hai nửa vòng bù trừ nhau, nên độ lệch pha chỉ đến từ đường đi. Hai tia triệt tiêu nhau khi $2n_\mathrm{c}d = \lambda/2$, nên lớp phủ cần độ dày
$$ d = \frac{\lambda}{4n_\mathrm{c}} , $$ {#eq:ifr-quarter-wave}
bằng một phần tư bước sóng trong lớp. Lớp như vậy là **lớp chống phản xạ**.

Hai trường phản xạ chỉ triệt tiêu hoàn toàn khi chúng bằng nhau, $r_1 = r_2$. Với $r_1 = (1 - n_\mathrm{c})/(1 + n_\mathrm{c})$ và $r_2 = (n_\mathrm{c} - n_\mathrm{g})/(n_\mathrm{c} + n_\mathrm{g})$, điều này đòi hỏi $n_\mathrm{c} = \sqrt{n_\mathrm{g}}$, với $n_\mathrm{g}$ là chiết suất của thủy tinh. Khi tính thêm các lần nảy bên trong lớp, lớp một phần tư bước sóng phản xạ
$$ R = \left(\frac{n_\mathrm{g} - n_\mathrm{c}^2}{n_\mathrm{g} + n_\mathrm{c}^2}\right)^2 , $$ {#eq:ifr-coating-r}
giá trị này bằng không khi $n_\mathrm{c} = \sqrt{n_\mathrm{g}}$ (@exr:ifr-coating-design).

::: example ex:ifr-coating (Lớp phủ MgF₂)
Thấu kính bằng thủy tinh N-BK7, có $n_\mathrm{g} = 1{,}51852$ ở \qty{550}{nm}, được phủ lớp MgF₂ có $n_\mathrm{c} = 1{,}37851$. Tìm độ dày của lớp một phần tư bước sóng cho \qty{550}{nm}, và độ phản xạ của mặt có phủ. So sánh với mặt không phủ.

*Ước lượng.* Bước sóng trong MgF₂ vào khoảng $550/1{,}4 \approx \qty{400}{nm}$, và một phần tư giá trị này vào khoảng \qty{100}{nm}.

*Lời giải.* @eq:ifr-quarter-wave cho
$$ d = \frac{\qty{550}{nm}}{4 \times 1.37851} = \qty{99.75}{nm} . $$
Ở đây $n_\mathrm{c}^2 = 1{,}90029$, nên @eq:ifr-coating-r cho $R = (-0{,}38177/3{,}41881)^2 = 0{,}01247$. Mặt không phủ có $R = (0{,}51852/2{,}51852)^2 = 0{,}04239$, nên lớp phủ giảm sự phản xạ xuống còn chưa tới một phần ba.

*Kiểm tra.* Chiết suất tốt nhất sẽ là $\sqrt{1{,}51852} = 1{,}2323$. MgF₂ có chiết suất lớn hơn, nên hai trường không bằng nhau, và vẫn còn một ít ánh sáng phản xạ. Rất khó tìm chất rắn bền có chiết suất thấp tới 1,23, trong khi MgF₂ cứng và ổn định.
:::

Lớp phủ chỉ dày đúng một phần tư bước sóng với một bước sóng (@fig:ifr-coating). Ở \qty{400}{nm}, mặt có phủ phản xạ 2,26 phần trăm, và ở \qty{700}{nm} phản xạ 1,58 phần trăm. Ánh sáng đỏ và tím phản xạ nhiều hơn ánh sáng lục, nên ảnh phản xạ trong ống kính có phủ trông màu tía. Các ống kính tốt hơn dùng nhiều lớp, có thể giữ sự phản xạ dưới 0,5 phần trăm trên toàn vùng nhìn thấy.

::: figure fig:ifr-coating {fig=e3-07-coating width=1}
Lớp chống phản xạ. (a) Lớp MgF₂ dày \qty{99.75}{nm} trên thủy tinh, từ đó hai sóng phản xạ đi ra lệch nhịp nửa bước sóng. (b) Độ phản xạ theo bước sóng của N-BK7 không phủ và của cùng loại thủy tinh đó có lớp phủ, tính từ chiết suất của N-BK7 và MgF₂. Lớp phủ phản xạ 1,25 phần trăm ở \qty{550}{nm}; 2,26 phần trăm ở \qty{400}{nm} và 1,58 phần trăm ở \qty{700}{nm}.
:::

::: check chk:ifr-films
1. Màng xà phòng có $n = 1{,}333$ trông tối trong ánh sáng phản xạ \qty{600}{nm}, khi tới vuông góc. Tìm hai độ dày nhỏ nhất mà màng có thể có, khác không.
2. Ánh sáng phản xạ trên lớp nước mỏng phủ trên thủy tinh có $n = 1{,}52$. Lần phản xạ nào trong hai lần phản xạ đổi dấu?
3. Dưới kính hiển vi, các vân của nêm không khí trong ánh sáng \qty{550}{nm} cách nhau \qty{0.20}{mm}. Tìm góc của nêm.
4. Tìm bán kính của vân tròn Newton tối thứ ba với $R = \qty{1.0}{m}$ và $\lambda = \qty{589}{nm}$.
5. Tìm độ dày của lớp MgF₂ một phần tư bước sóng cho ánh sáng đỏ \qty{650}{nm}, với $n_\mathrm{c} = 1{,}377$.
:::

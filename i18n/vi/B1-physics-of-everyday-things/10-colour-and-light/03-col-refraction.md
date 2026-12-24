---
title: Ánh sáng bị bẻ cong trong nước
source: content/B1-physics-of-everyday-things/10-colour-and-light/03-col-refraction.md
source_hash: "a8acabc5"
translator: agent
reviewed_by: ""
---

Cắm một ống hút vào cốc nước rồi nhìn từ bên cạnh. Ống hút như gãy ở mặt nước, và phần dưới nước trông như bị dời đi. Nhìn xuống một bể bơi trong, đáy bể có vẻ gần hơn thực tế. Không có gì dịch chuyển, nên ánh sáng hẳn đã đổi đường đi khi rời khỏi nước. Nó bị bẻ cong bao nhiêu, và mọi màu có bị bẻ cong cùng một góc không?

## Sự bẻ cong ở một mặt phân cách

Ánh sáng đi trong nước chậm hơn trong không khí. [Chiết suất]{.idx} $n$ của một chất là tốc độ ánh sáng trong chân không chia cho tốc độ của nó trong chất đó. Với nước, $n = 1{,}333$ đối với ánh sáng vàng, nên ánh sáng trong nước đi với tốc độ $\qty{2.25e8}{m/s}$, bằng ba phần tư tốc độ của nó trong không khí. Không khí có $n = 1{,}0003$, và ở đây ta lấy bằng 1.

Một sóng chậm lại sẽ bị bẻ cong khi gặp mặt phân cách theo phương xiên. Hãy hình dung một hàng người khoác tay nhau đi từ mặt đường xuống bãi cát. Người chạm cát đầu tiên chậm lại trước, và cả hàng quay về phía bên đã chậm lại. E3 biến hình ảnh này thành định luật khúc xạ, @eq:rfr-snell (@sec:rfr-snell):
$$ n_1 \sin\theta_1 = n_2 \sin\theta_2 . $$
Các góc được đo từ pháp tuyến, đường vuông góc với mặt phân cách. Đi từ không khí vào nước, tia sáng bị bẻ về phía pháp tuyến. Đi từ nước ra không khí, nó bị bẻ ra xa pháp tuyến. @fig:col-snell vẽ cả hai trường hợp.

::: figure fig:col-snell {fig=b1-10-snell width=1}
Một tia sáng ở mặt phẳng phân cách giữa không khí (phía trên) và nước (phía dưới). Đường đứt nét là pháp tuyến. (a) Một tia trong không khí hợp với pháp tuyến góc $\qty{50}{°}$ đi vào nước và tiếp tục ở góc $\qty{35.1}{°}$, bị bẻ về phía pháp tuyến. (b) Một tia từ dưới nước ở góc $\qty{35.1}{°}$ đi ra ở góc $\qty{50}{°}$, bị bẻ ra xa pháp tuyến. Một phần ánh sáng bị phản xạ ở mỗi mặt, vẽ bằng một tia mảnh.
:::

::: example ex:col-snell (Một tia sáng chiếu vào ao)
Ánh nắng gặp mặt phẳng của một cái ao ở góc $\qty{50}{°}$ so với pháp tuyến. Nó tiếp tục đi trong nước ở góc bao nhiêu, với $n = 1{,}333$?

*Ước lượng.* Tia sáng bị bẻ về phía pháp tuyến, nên góc nhỏ hơn $50^\circ$. Sin giảm đi một phần tư, từ khoảng 0,77 xuống khoảng 0,57, ứng với góc hơi lớn hơn $30^\circ$.

*Lời giải.* Theo @eq:rfr-snell với $n_1 = 1$ và $n_2 = 1{,}333$,
$$ \sin\theta_2 = \frac{\sin 50^\circ}{1.333} = \frac{0.7660}{1.333} = 0.5747 , \qquad \theta_2 = 35.1^\circ . $$

*Kiểm tra.* Góc trong nước nhỏ hơn góc trong không khí, đúng như phải thế khi tia sáng đi vào chất chậm hơn. Cả hai sin đều là số không có đơn vị.
:::

Bể bơi trông nông hơn cũng suy ra từ cùng định luật này. Các tia từ một hòn sỏi dưới đáy rời khỏi nước bị bẻ ra xa pháp tuyến. Mắt bạn dõi ngược theo chúng bằng các đường thẳng, nên chúng như đến từ một điểm cao hơn. Khi nhìn thẳng từ trên xuống, E3 chỉ ra rằng độ sâu như bị chia cho $n$ (@eq:rfr-apparent-depth). Một bể sâu $\qty{2}{m}$ trông như chỉ sâu $\qty{1.5}{m}$, vì $2/1{,}333 = 1{,}50$. Trẻ em nhảy xuống chỗ trông có vẻ nông có thể thấy nước ngập quá đầu.

## Đồng xu trong cốc

Đồng xu ở phần mở đầu cho thấy cùng hiệu ứng đó. Đặt một đồng xu dưới đáy một cái cốc rỗng, rồi hạ đầu xuống tới khi thành cốc che khuất nó. Ánh sáng từ đồng xu đi theo đường thẳng, và thành cốc chặn đường thẳng tới mắt bạn. @fig:col-coin cho thấy điều xảy ra khi một người bạn rót nước vào từ từ. Một tia từ đồng xu giờ gặp mặt nước và bị bẻ ra xa pháp tuyến, nên nó đi ra theo phương thoải hơn. Tia thoải hơn này vượt qua thành cốc và tới mắt bạn. Đồng xu hiện ra trở lại, dù cả bạn lẫn đồng xu đều không dịch chuyển.

::: figure fig:col-coin {fig=b1-10-coin width=1}
Một đồng xu dưới đáy cốc, được nhìn bởi một con mắt ở hơi thấp hơn đường thẳng qua miệng cốc. (a) Cốc rỗng: đường thẳng từ đồng xu tới mắt bị thành cốc chặn. (b) Cốc đầy nước. Một tia từ đồng xu bị bẻ ra xa pháp tuyến ở mặt nước, đi qua phía trên miệng cốc và tới mắt. Đường đứt nét cho thấy chỗ mắt nhìn thấy đồng xu, cao hơn vị trí thật của nó.
:::

## Mỗi màu bị bẻ cong một khác

Chiết suất của nước hơi khác nhau với mỗi màu. Ánh sáng bước sóng ngắn đi trong nước chậm hơn một chút, nên ánh sáng tím bị bẻ cong nhiều hơn ánh sáng đỏ một chút. Sự thay đổi của chiết suất theo bước sóng này gọi là [tán sắc]{.idx}. @fig:col-index vẽ chiết suất của nước ở $\qty{20}{°C}$ từ bộ dữ liệu `refractive-index`. Hình dùng công thức mà Daimon và Masumura đã khớp với các phép đo của họ [@daimon2007].

::: figure fig:col-index {fig=b1-10-index width=1}
Chiết suất của nước ở $\qty{20}{°C}$ theo bước sóng, trên khắp dải nhìn thấy, từ bộ dữ liệu `refractive-index`. Chiết suất giảm từ 1,3436 ở $\qty{400}{nm}$ xuống 1,3305 ở $\qty{700}{nm}$. Các điểm đánh dấu màu tím ở $\qty{400}{nm}$, màu vàng ở $\qty{589}{nm}$ và màu đỏ ở $\qty{700}{nm}$.
:::

Thay đổi này nhỏ, khoảng một phần trăm trên cả dải, nhưng đủ để tách các màu. Hãy xét lại tia sáng của @ex:col-snell. Với ánh sáng đỏ ở $\qty{700}{nm}$, $n = 1{,}3305$, và tia tiếp tục ở góc $\qty{35.15}{°}$. Với ánh sáng tím ở $\qty{400}{nm}$, $n = 1{,}3436$, và tia tiếp tục ở góc $\qty{34.76}{°}$. Hai màu rời mặt nước cách nhau $\qty{0.39}{°}$. Góc này nhỏ hơn bề rộng của Mặt Trăng tròn, vào khoảng $\qty{0.5}{°}$. Vì vậy một mặt phẳng duy nhất chỉ trải ánh sáng trắng ra một chút, và hiếm khi bạn thấy màu sắc trong một cái ao.

Một lăng kính thủy tinh làm độ trải lớn hơn. Ánh sáng bị bẻ cong hai lần theo cùng một chiều, một lần khi đi vào và một lần khi đi ra. Newton đã dùng một lăng kính vào năm 1666 để tách ánh nắng thành các màu [@newton1704]. E3 cho góc nhỏ nhất mà lăng kính làm lệch một tia, @eq:rfr-min-deviation. Với một loại thủy tinh thông dụng, BK7, trong lăng kính có góc ở đỉnh $60^\circ$, ánh sáng đỏ ở $\qty{700}{nm}$ có $n = 1{,}5131$ và bị lệch $\qty{38.3}{°}$. Ánh sáng tím ở $\qty{405}{nm}$ có $n = 1{,}5302$ và bị lệch $\qty{39.8}{°}$. Giờ các màu xòe ra trên $\qty{1.5}{°}$, gấp ba bề rộng của Mặt Trăng. @fig:col-prism vẽ chùm xòe đó.

::: figure fig:col-prism {fig=b1-10-prism width=1}
Một chùm hẹp ánh sáng trắng qua một lăng kính thủy tinh có góc ở đỉnh $60^\circ$, ở góc lệch nhỏ nhất. Chùm sáng bị tách thành một dải xòe các màu. Ánh sáng đỏ ở $\qty{700}{nm}$ bị lệch $\qty{38.3}{°}$ và ánh sáng tím ở $\qty{405}{nm}$ bị lệch $\qty{39.8}{°}$. Độ trải được vẽ lớn hơn tỉ lệ thật để có thể phân biệt các màu.
:::

## Ánh sáng bị giữ lại trong nước

Hãy bơi dưới nước và nhìn lên. Phía trên bạn là một ô cửa tròn sáng, và bên ngoài nó mặt nước sáng lóa như một tấm gương. Ánh sáng đi ra khỏi nước bị bẻ ra xa pháp tuyến, và góc trong không khí lớn hơn góc trong nước. Ở một góc nào đó trong nước, tia trong không khí nằm sát dọc mặt nước, ở góc $90^\circ$. Quá góc đó, không ánh sáng nào thoát ra được. Toàn bộ bị phản xạ trở lại vào nước. Đây là [phản xạ toàn phần]{.idx}, và góc mà nó bắt đầu là [góc giới hạn]{.idx} $\theta_\mathrm{c}$. Từ @eq:rfr-critical (@sec:rfr-tir), với $n_2 = 1$ cho không khí,
$$ \sin\theta_\mathrm{c} = \frac{1}{n} . $$ {#eq:col-critical}

::: example ex:col-critical (Ô cửa của người bơi)
Hãy tìm góc giới hạn của nước với $n = 1{,}333$. Người bơi nhìn thấy bầu trời trong một góc toàn phần bằng bao nhiêu?

*Ước lượng.* $1/1{,}333$ bằng $0{,}75$, và $\sin 45^\circ$ vào khoảng 0,71, nên góc hơi lớn hơn $45^\circ$.

*Lời giải.* Theo @eq:col-critical,
$$ \sin\theta_\mathrm{c} = \frac{1}{1.333} = 0.7502 , \qquad \theta_\mathrm{c} = 48.6^\circ . $$
Các tia từ cả bầu trời, từ chân trời này tới chân trời kia, đi xuống bên trong một hình nón có nửa góc ở đỉnh $48{,}6^\circ$. Góc toàn phần của hình nón là $2 \times 48{,}6^\circ = 97{,}2^\circ$.

*Kiểm tra.* Bầu trời trải $180^\circ$ từ chân trời này tới chân trời kia. Nó bị ép vào một hình nón $97^\circ$, vì tia đi vào nước bị bẻ về phía pháp tuyến. Góc chỉ phụ thuộc vào $n$, không phụ thuộc vào độ sâu của người bơi.
:::

@fig:col-window vẽ hình nón này. Một người bơi ở sâu hơn thấy cùng góc đó, nên ô cửa tròn trên mặt nước trông lớn hơn. Bên ngoài ô cửa, mặt nước phản chiếu đáy bể. Góc giới hạn cũng thay đổi một chút theo màu, từ $\qty{48.1}{°}$ với ánh sáng tím tới $\qty{48.7}{°}$ với ánh sáng đỏ. Vì vậy mép ô cửa có một viền màu mảnh.

::: figure fig:col-window {fig=b1-10-window width=1}
Một người bơi dưới nước nhìn lên. Các tia từ cả bầu trời tới mắt bên trong một hình nón có nửa góc ở đỉnh $\qty{48.6}{°}$, bằng góc giới hạn. Góc toàn phần của nó là $\qty{97.2}{°}$. Tia ở mép hình nón đến từ chân trời và đi sát mặt nước. Một tia từ đáy gặp mặt nước ở góc lớn hơn góc giới hạn thì bị phản xạ trở xuống.
:::

Phản xạ toàn phần mang Internet đi khắp nơi. Một sợi thủy tinh giữ ánh sáng bên trong nhờ phản xạ ở thành sợi, qua nhiều kilômét. Trong một giọt mưa, ánh sáng cũng có thể phản xạ ở mặt sau của giọt, dù chỉ một phần, như mục sau sẽ cho thấy. Sự bẻ cong, sự tách màu và sự phản xạ bên trong giọt là ba thành phần của cầu vồng.

::: check chk:col-refraction
1. Một tia trong không khí gặp thủy tinh có $n = 1{,}50$ ở góc $\qty{30}{°}$ so với pháp tuyến. Nó tiếp tục đi trong thủy tinh ở góc bao nhiêu?
2. Nhìn thẳng từ trên xuống, đáy một con sông có vẻ ở $\qty{0.9}{m}$ dưới mặt nước. Độ sâu thật là bao nhiêu?
3. Hãy tìm góc giới hạn của thủy tinh có $n = 1{,}50$. Nó lớn hơn hay nhỏ hơn góc giới hạn của nước?
:::

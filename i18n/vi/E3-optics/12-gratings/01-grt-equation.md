---
title: Phương trình cách tử
source: content/E3-optics/12-gratings/01-grt-equation.md
source_hash: "b4717300"
translator: agent
reviewed_by: ""
---

Hai khe gửi ánh sáng thành các vân rộng, phần tối giữa chúng nhiều ngang phần sáng. Một cách tử gồm hàng nghìn khe gửi gần như toàn bộ ánh sáng vào vài chùm hẹp. Các chùm đó đi về đâu khi ánh sáng tới xiên, hoặc khi cách tử là một tấm gương? Mục này cộng trường của nhiều khe bằng phasor, tìm các chùm, và viết một quy tắc chung cho hướng của chúng.

## Nhiều khe

**Cách tử nhiễu xạ** là một tấm có nhiều khe, vạch hay rãnh giống hệt nhau, song song và cách đều nhau một khoảng $d$. Khoảng $d$ là chu kì của cách tử, còn $1/d$ là số vạch trên milimét của nó. Cách tử 600 vạch trên milimét có $d = \qty{1.667}{\micro m}$, cỡ ba bước sóng của ánh sáng vàng.

Cho một sóng phẳng bước sóng $\lambda$ chiếu vuông góc lên $N$ khe có độ rộng $a$, và nhìn ở xa theo hướng $\theta$. M2 đã cộng sóng của $N$ nguồn xếp thành hàng dưới dạng một chuỗi mũi tên (@sec:itf-many-sum). Chương 11 tìm lại cùng tổng đó dưới dạng biến đổi Fourier của một dãy xung hẹp (@eq:fop-n-slits). Ở đây chuỗi phasor cho tổng ấy bằng hình học, ở một dạng cho thấy luôn vị trí của các điểm không.

Mỗi khe gửi tới một trường có cùng độ lớn, và trường của khe kế tiếp lệch đi một pha
$$ \phi = \frac{2\pi d\sin\theta}{\lambda} . $$ {#eq:grt-phase-step}
Lấy trường của một khe làm một phasor có độ dài 1. Đặt $N$ phasor nối đuôi nhau, mỗi phasor quay một góc $\phi$ so với phasor trước nó. Chúng tạo thành một phần của một đa giác đều (@fig:grt-phasors).

::: derivation der:grt-polygon (Tổng của $N$ phasor)
Các đỉnh của một đa giác đều nằm trên một đường tròn. Gọi bán kính của đường tròn là $\rho$. Mỗi phasor là một cạnh của đa giác, tức là một dây cung của đường tròn, nhìn từ tâm dưới góc $\phi$. Dây cung nhìn từ tâm dưới góc $\alpha$ có độ dài $2\rho\sin(\alpha/2)$. Mỗi phasor có độ dài 1, nên $1 = 2\rho\sin(\phi/2)$, và
$$ \rho = \frac{1}{2\sin(\phi/2)} . $$
Tổng đi từ đuôi của phasor đầu tiên tới đầu của phasor cuối cùng. Tổng là dây cung nhìn dưới góc $N\phi$, nên độ dài của nó là $2\rho\,|\sin(N\phi/2)|$:
$$ |S| = \left|\frac{\sin(N\phi/2)}{\sin(\phi/2)}\right| . $$ {#eq:grt-sum}
:::

::: figure fig:grt-phasors {fig=e3-12-phasors width=1}
Các phasor của sáu khe, nối đuôi nhau, mỗi phasor quay $\phi$ so với phasor trước nó, với tổng vẽ bằng nét đậm. (a) $\phi = 0$: các phasor nằm trên một đường thẳng, và tổng có độ dài 6. (b) $\phi = 30^\circ$: chuỗi uốn theo một đường tròn, và tổng giảm còn 3,86. (c) $\phi = 60^\circ$: chuỗi khép thành một lục giác, và tổng bằng không. (d) $\phi = 90^\circ$: chuỗi cuộn được một vòng rưỡi, và tổng có độ dài 1,41.
:::

Tại $\phi = 0$ công thức có dạng $0/0$, nhưng chuỗi thẳng và độ dài của nó là $N$. Mỗi khe không phải là một điểm. Trường của khe mang thừa số $\sin\beta/\beta$ của Chương 10, với $\beta = \pi a\sin\theta/\lambda$ (@eq:dif-slit). Độ rọi năng lượng tỉ lệ với bình phương của trường. Chia cho giá trị ở phía thẳng trước, ta được ảnh nhiễu xạ của cách tử
$$ I = I_0\left(\frac{\sin\beta}{\beta}\right)^2\left(\frac{\sin(N\phi/2)}{N\sin(\phi/2)}\right)^2 . $$ {#eq:grt-pattern}
Thừa số thứ nhất là đường bao của một khe, còn thừa số thứ hai là thừa số mạng. @fig:grt-n-slits vẽ ảnh nhiễu xạ này cho 2, 5 và 20 khe.

Thừa số mạng cho thấy ba điều. Thứ nhất, ở mọi chỗ $\phi$ bằng một số nguyên vòng, $\phi = 2\pi m$, chuỗi lại thẳng, và thừa số bằng 1. Đó là các cực đại chính. Độ rọi năng lượng của chúng gấp $N^2$ lần của một khe, và chúng nằm ở cùng các góc với mọi $N$. Thứ hai, giữa hai cực đại chính chuỗi khép kín $N - 1$ lần, nên có $N - 1$ điểm không. Điểm không đầu tiên nằm ở $\phi = 2\pi m + 2\pi/N$, nơi chuỗi quay trọn một vòng. Thứ ba, giữa các điểm không đó có $N - 2$ cực đại phụ. Với 20 khe, cực đại phụ cao nhất bằng 0,048 cực đại chính, và với $N$ lớn thì bằng 0,047.

::: figure fig:grt-n-slits {fig=e3-12-n-slits width=1 interactive=grt-slits}
Độ rọi năng lượng của @eq:grt-pattern theo $\sin\theta$, tính theo đơn vị $\lambda/d$, với các khe rộng một phần tư chu kì, $a = d/4$. Đường bao của một khe vẽ nét đứt. (a) 2 khe. (b) 5 khe, với 4 điểm không và 3 cực đại phụ giữa hai bậc. (c) 20 khe: các bậc hẹp, và bậc $\pm 4$ bị khuyết vì rơi vào điểm không đầu tiên của đường bao. Trong hình động, hãy thêm khe và đổi bề rộng khe. Các bậc sắc nét dần, còn các bậc bị khuyết dịch chỗ.
:::

## Phương trình cách tử

Ánh sáng hiếm khi gặp cách tử theo phương vuông góc. Vậy cho sóng phẳng tới dưới góc $\theta_\mathrm{i}$ so với pháp tuyến (@fig:grt-oblique). Mọi góc đều đo từ pháp tuyến. Góc mang dấu dương khi ánh sáng đi về phía $x$ tăng, tức là theo hướng ngang qua các vạch.

::: derivation der:grt-equation (Phương trình cách tử)
Mặt sóng tới đến mỗi khe muộn hơn khe trước nó. Đường đi thêm là $d\sin\theta_\mathrm{i}$, nên mỗi khe bắt đầu phát sóng với độ trễ pha $2\pi d\sin\theta_\mathrm{i}/\lambda$. Theo hướng ra $\theta$, đường đi từ mỗi khe ngắn hơn đường đi từ khe trước nó một đoạn $d\sin\theta$. Vì vậy bước pha giữa hai khe kề nhau là
$$ \phi = \frac{2\pi d}{\lambda}\left(\sin\theta - \sin\theta_\mathrm{i}\right) . $$
Với $\theta_\mathrm{i} = 0$, đây chính là @eq:grt-phase-step. Các cực đại chính đòi hỏi $\phi = 2\pi m$, do đó
$$ d\left(\sin\theta_m - \sin\theta_\mathrm{i}\right) = m\lambda , \qquad m = 0, \pm 1, \pm 2, \ldots $$ {#eq:grt-equation}
:::

Đây là **phương trình cách tử**. Số nguyên $m$ đánh số **bậc nhiễu xạ**, và $\theta_m$ là hướng của bậc đó. Bậc 0 đi thẳng, tại $\theta_0 = \theta_\mathrm{i}$, với mọi bước sóng. Mỗi bậc khác gửi mỗi bước sóng theo một hướng riêng, nên ánh sáng trắng ra khỏi bậc đó thành một quang phổ.

::: figure fig:grt-oblique {fig=e3-12-oblique width=1}
Phương trình cách tử, không theo tỉ lệ. (a) Cách tử truyền qua có chu kì $d$. Sóng tới dưới góc $\theta_\mathrm{i}$ và ra ở bậc $m$ dưới góc $\theta_m$. Hai đoạn đường ngắn, $d\sin\theta_\mathrm{i}$ và $d\sin\theta_m$, là cạnh của hai tam giác vuông nhỏ. (b) Cách tử phản xạ. Ánh sáng ra ở cùng phía mà nó tới, và bậc 0 nằm theo hướng phản xạ gương.
:::

Chia @eq:grt-equation cho $\lambda$ rồi nhân với $2\pi$, ta đọc được phương trình theo một cách khác. Thành phần của vectơ sóng dọc theo cách tử, $k\sin\theta$, thay đổi một số nguyên lần bước $2\pi/d$. Quy tắc này chỉ đòi hỏi cách tử lặp lại chính nó sau khoảng $d$. Nên góc của các bậc chỉ phụ thuộc vào chu kì. Hình dạng của khe hay rãnh chỉ quyết định mỗi bậc sáng tới đâu.

Một hướng có thật đòi hỏi $|\sin\theta_m| \le 1$. Nên các bậc tồn tại là những bậc thỏa mãn
$$ -1 - \sin\theta_\mathrm{i} \le \frac{m\lambda}{d} \le 1 - \sin\theta_\mathrm{i} . $$
Các bậc cách đều nhau theo $\sin\theta$, với bước $\lambda/d$, nhưng không cách đều theo góc. Khi ánh sáng tới xiên, cả dãy $\sin\theta_m$ dịch đi $\sin\theta_\mathrm{i}$. Nên các bậc mất đi ở một phía và hiện ra ở phía kia.

::: example ex:grt-orders-600 (Các bậc của cách tử 600 vạch trên milimét)
Ánh sáng đỏ của laser heli-neon, \qty{632.8}{nm}, chiếu lên một cách tử 600 vạch trên milimét. Tìm hướng của mọi bậc khi ánh sáng tới vuông góc, và khi ánh sáng tới dưới góc $\theta_\mathrm{i} = 30^\circ$.

*Ước lượng.* Bước là $\lambda/d$, nhỏ hơn 0,4 một chút. Từ $-1$ tới 1 theo $\sin\theta$ có chỗ cho khoảng năm bậc.

*Lời giải.* Chu kì là $d = \qty{1666.7}{nm}$, nên $\lambda/d = 0{,}37968$. Khi ánh sáng tới vuông góc, @eq:grt-equation cho $\sin\theta_m = 0{,}37968\,m$:
$$ \theta_{\pm 1} = \pm 22.31^\circ , \qquad \theta_{\pm 2} = \pm 49.41^\circ . $$
Với $m = 3$, $\sin\theta = 1{,}139$ lớn hơn 1, nên không có bậc ba. Kể cả bậc 0, có năm chùm. Tại $\theta_\mathrm{i} = 30^\circ$, $\sin\theta_m = 0{,}5 + 0{,}37968\,m$. Bậc 1 ra ở $61{,}60^\circ$ và bậc 0 ở $30^\circ$. Các bậc $-1$, $-2$ và $-3$ ra ở $6{,}91^\circ$, $-15{,}03^\circ$ và $-39{,}72^\circ$. Bậc 2 cần $\sin\theta = 1{,}259$, nên không còn nữa.

*Kiểm tra.* Lại có năm chùm, nhưng giờ ba bậc nằm ở phía âm và một bậc ở phía dương. Các bước theo $\sin\theta$ đều bằng 0,3797. Nhưng góc từ bậc 0 tới bậc 1 là $31{,}60^\circ$, còn tới bậc $-1$ là $23{,}09^\circ$.
:::

@fig:grt-orders vẽ các chùm của ví dụ này. Nghiêng cách tử không chỉ dịch các chùm. Việc nghiêng còn thay đổi chính những bậc nào tồn tại.

::: figure fig:grt-orders {fig=e3-12-orders width=1}
Các bậc của cách tử 600 vạch trên milimét trong ánh sáng đỏ \qty{632.8}{nm}, vẽ đúng góc, cho @ex:grt-orders-600. (a) Ánh sáng tới vuông góc: các bậc từ $-2$ tới 2. (b) Ánh sáng tới dưới góc $30^\circ$: các bậc từ $-3$ tới 1. Mỗi tia gặp một đường tròn bán kính 1, và từ đó một đường chấm chấm hạ xuống một đường thẳng dọc theo cách tử. Các vạch đánh dấu trên đường thẳng đó cách nhau $\lambda/d$, vì các bậc cách nhau những bước bằng nhau theo $\sin\theta$.
:::

## Bậc bị khuyết

Một cực đại chính chỉ sáng khi đường bao của một khe cho ánh sáng đi theo hướng đó. Theo @eq:grt-pattern, với ánh sáng tới vuông góc, bậc $m$ nằm tại $\sin\theta = m\lambda/d$. Ở đó đường bao có $\beta = \pi m a/d$, và độ rọi năng lượng của bậc bằng
$$ \frac{I_m}{I_0} = \left(\frac{\sin(\pi m a/d)}{\pi m a/d}\right)^2 $$ {#eq:grt-order-share}
lần độ rọi năng lượng của bậc 0. Ở chỗ $ma/d$ là một số nguyên, bậc rơi vào một điểm không của đường bao và bị khuyết.

Với $a = d/4$, như trong @fig:grt-n-slits, các bậc 1, 2 và 3 có độ rọi năng lượng bằng 0,81; 0,41 và 0,090 lần bậc 0. Các bậc 4 và 8 bị khuyết. Với vạch chắn và khe hở rộng bằng nhau, $a = d/2$, mọi bậc chẵn đều bị khuyết. Chương 11 đã tìm ra điều này bằng định lí tích chập (@sec:fop-convolution). Vì vậy người chế tạo cách tử có thể tạo hình cho khe để chọn bậc nào sáng. @sec:grt-resolving đi xa hơn, với các rãnh nghiêng gửi phần lớn ánh sáng vào một bậc.

## Cách tử phản xạ

Phần lớn cách tử trong máy quang phổ là cách tử phản xạ. Rãnh của chúng được khắc hoặc ép trên một bề mặt phủ nhôm. Gương làm việc trên một dải bước sóng rộng hơn thủy tinh, từ tử ngoại tới hồng ngoại. Hơn nữa, ánh sáng không phải đi qua vật liệu nào. Các rãnh ghi của đĩa CD, ép vào nhựa và phủ kim loại, cũng tạo thành một cách tử phản xạ (@sec:grt-cd-dvd).

Giờ ánh sáng ra ở cùng phía mà nó tới, như ở hình (b) của @fig:grt-oblique. Lập luận về pha vẫn giữ nguyên nếu mỗi góc được đo từ pháp tuyến ở phía mà ánh sáng đi. Một góc mang dấu dương khi ánh sáng đi về phía $+x$. Nên @eq:grt-equation cũng đúng cho phản xạ. Bậc 0 có $\sin\theta_0 = \sin\theta_\mathrm{i}$: nó giữ thành phần của hướng truyền dọc theo cách tử, và đó chính là định luật phản xạ. Sách về máy quang phổ thường viết quy tắc này dưới dạng $m\lambda = d(\sin\alpha + \sin\beta)$. Góc tới $\alpha$ của các sách đó được tính dương ở phía bên kia pháp tuyến. Nên $\alpha = -\theta_\mathrm{i}$, và hai dạng trùng nhau.

Có một cách bố trí cách tử phản xạ phổ biến tới mức mang tên riêng. Trong cách bố trí Littrow, bậc $m$ quay ngược lại dọc theo chùm tới, $\theta_m = -\theta_\mathrm{i}$. Khi đó @eq:grt-equation cho
$$ 2d\sin\theta_\mathrm{L} = |m|\lambda , $$ {#eq:grt-littrow}
trong đó $\theta_\mathrm{L}$ là góc giữa chùm tới và pháp tuyến. Theo cách này, cách tử ở đầu một laser điốt gửi một bước sóng được chọn quay lại laser. Xoay cách tử vài độ là điều chỉnh được bước sóng của laser.

::: check chk:grt-equation
1. Một cách tử có 1000 vạch trên milimét. Ánh sáng \qty{450}{nm} tới vuông góc. Tìm góc của mọi bậc.
2. Sáu khe cho một cực đại chính có độ rọi năng lượng $36I_1$, trong đó $I_1$ là độ rọi năng lượng của một khe. Giữa hai cực đại chính có bao nhiêu điểm không và bao nhiêu cực đại phụ?
3. Ánh sáng tới cách tử dưới góc $\theta_\mathrm{i} = 20^\circ$. Bậc 0 ra theo hướng nào, với cách tử truyền qua và với cách tử phản xạ?
4. Các khe rộng một phần ba chu kì, $a = d/3$, tạo thành một cách tử. Những bậc nào bị khuyết?
:::

---
title: Dịch chuyển đỏ của các quasar và những tia vật chất trông nhanh hơn ánh sáng
source: content/R1-special-relativity/10-light-and-doppler/05-dop-astronomy.md
source_hash: "2d31040f"
translator: agent
reviewed_by: ""
---

Các nhà thiên văn đo độ dịch của các vạch phổ của sao và thiên hà, và từ đó suy ra tốc độ. Mục này hỏi một dịch chuyển đỏ có thể cho biết gì và không thể cho biết gì. Sau đó mục này quay sang các tia vật chất phóng ra từ quasar, với những phần trông như đi ngang bầu trời nhanh hơn ánh sáng, và chỉ ra rằng hệ số Doppler cùng độ trễ của ánh sáng giải thích được chúng.

## Dịch chuyển đỏ $z$

Các nhà thiên văn cho độ dịch của một vạch bằng số $z$, với

$$
1 + z = \frac{\lambda}{\lambda_0} = \frac{f_0}{f} .
$$ {#eq:dop-z}

Ở đây $\lambda_0$ là bước sóng của vạch khi đứng yên, đo trong phòng thí nghiệm, còn $\lambda$ là bước sóng tới nơi. Giá trị $z$ dương là dịch về phía đỏ. Vậy $1 + z = 1/D$, với $D$ là hệ số Doppler của @eq:dop-factor. Nếu độ dịch đến từ một chuyển động lùi thẳng ra xa chúng ta với tốc độ $\beta c$, thì $(1 + z)^2 = (1 + \beta)/(1 - \beta)$. Giải ra $\beta$:

$$
\beta = \frac{(1 + z)^2 - 1}{(1 + z)^2 + 1} .
$$ {#eq:dop-z-beta}

Khi $z$ nhỏ, công thức cho $\beta \approx z$, quy tắc bậc nhất. Mọi giá trị $z$, dù lớn đến đâu, đều cho một tốc độ nhỏ hơn $c$.

Năm 1963, Maarten Schmidt tìm thấy các vạch của hiđrô trong phổ của nguồn vô tuyến 3C 273, một nguồn trông giống một ngôi sao mờ. Các vạch bị dịch đi $z = 0{,}158$ [@schmidt1963]. Đọc theo @eq:dop-z-beta, giá trị đó là $(1{,}158^2 - 1)/(1{,}158^2 + 1) = 0{,}341/2{,}341 = 0{,}146$, một chuyển động lùi xa với tốc độ $0{,}146c$. Schmidt đọc độ dịch như độ dịch của một thiên hà xa trong vũ trụ đang giãn nở, và 3C 273 trở thành quasar đầu tiên được biết đến.

Cách đọc độ dịch thành tốc độ không đúng với 3C 273. Một dịch chuyển đỏ có nhiều nguyên nhân, và một vạch không cho biết nguyên nhân nào đã tác động:

- chuyển động lùi xa máy thu, theo @eq:dop-factor;
- chuyển động ngang qua đường nhìn, theo hiệu ứng ngang của @sec:dop-any-angle, hiệu ứng này dịch về phía đỏ mà không cần chuyển động lùi xa;
- ánh sáng leo ra khỏi một trường hấp dẫn, điều mà Chương 12 sẽ tìm ra;
- sự giãn nở của vũ trụ, kéo giãn ánh sáng trên đường đi qua những khoảng cách vũ trụ.

Với các quasar, nguyên nhân cuối cùng chiếm ưu thế. Quy luật của nó không phải là @eq:dop-z-beta, và A1 Chương 12 trình bày nó. Hệ số Doppler của chương này đúng cho một nguồn chuyển động trong cùng một hệ quy chiếu quán tính với máy thu. Các ngôi sao trong thiên hà của chúng ta là những nguồn như thế, và các phần của một tia vật chất so với quasar của nó cũng vậy.

## Những tia vật chất trông nhanh hơn ánh sáng

Nhiều quasar phóng ra hai tia vật chất hẹp theo hai hướng ngược nhau. Các kính thiên văn vô tuyến đặt cách xa nhau trên Trái Đất, được nối lại thành một thiết bị duy nhất, phân giải được các khối khí trong tia và theo dõi chúng từ năm này qua năm khác. Năm 1971, các phép đo như thế với quasar 3C 279, ở khoảng cách suy ra từ dịch chuyển đỏ của nó, cho một tốc độ tách ra biểu kiến vào khoảng mười lần tốc độ ánh sáng [@whitney1971]. Năm năm trước đó, Martin Rees đã chỉ ra rằng một nguồn giãn nở với tốc độ gần $c$ có thể trông như lớn lên nhanh hơn ánh sáng [@rees1966].

Cho một khối khí chuyển động với tốc độ $\beta c$ theo một hướng hợp góc $\theta$ với đường thẳng từ nguồn tới chúng ta. Nguồn ở rất xa, nên mọi đường thẳng từ nó tới chúng ta đều song song.

::: derivation der:dop-apparent (Tốc độ biểu kiến của một khối khí)
Cho khối khí phát một chớp sáng ở $t = 0$ từ điểm $A$, và một chớp sáng thứ hai ở thời điểm $t$ từ điểm $B$. Cả hai thời điểm đều thuộc hệ quy chiếu của quasar, hệ mà ta coi là đứng yên đối với chúng ta. Với một quasar có dịch chuyển đỏ $z$, mọi khoảng thời gian khi tới nơi còn bị kéo giãn thêm $1 + z$ lần, và các nhà thiên văn bỏ thừa số này ra. Trong thời gian $t$, khối khí đi được $\beta ct$. Trong quãng đó, $\beta ct\cos\theta$ nằm dọc theo đường thẳng tới chúng ta, và $\beta ct\sin\theta$ nằm ngang qua nó.

Chớp thứ hai xuất phát gần chúng ta hơn một đoạn $\beta ct\cos\theta$, nên nó đi ít hơn đúng chừng ấy. Nó rời đi muộn hơn chớp thứ nhất một khoảng $t$, nhưng trên đường đi nó lấy lại được thời gian $\beta t\cos\theta$. Hai chớp sáng tới nơi cách nhau khoảng thời gian

$$
t_\mathrm{obs} = t\,(1 - \beta\cos\theta)
$$

Trên bầu trời, khối khí đã di chuyển ngang qua đường nhìn một đoạn $\beta ct\sin\theta$. Tốc độ biểu kiến bằng đoạn đó chia cho $t_\mathrm{obs}$, và tính theo đơn vị $c$ thì nó bằng

$$
\beta_\mathrm{app} = \frac{\beta\sin\theta}{1 - \beta\cos\theta} .
$$ {#eq:dop-apparent}
:::

Mẫu số là hệ số trễ của @sec:dop-doppler. Một khối khí tiến về phía chúng ta gần như đuổi kịp ánh sáng của chính nó, nên các chớp sáng của nó tới nơi dồn sát vào nhau, và chuyển động của nó ngang qua bầu trời trông rất nhanh. Không có gì chuyển động nhanh hơn ánh sáng. Khối khí chuyển động với tốc độ $\beta c$, còn tốc độ $\beta_\mathrm{app}c$ là tốc độ biểu kiến, đọc ra từ các thời điểm tới nơi. Một chuyển động biểu kiến ngang qua bầu trời với tốc độ lớn hơn $c$ như thế được gọi là **chuyển động siêu sáng**.

Với một giá trị $\beta$ cho trước, tốc độ biểu kiến lớn nhất ở một góc. Cho đạo hàm của @eq:dop-apparent theo $\theta$ bằng không. Với $s = \sin\theta$ và $k = \cos\theta$, đạo hàm này tỉ lệ với $k(1 - \beta k) - \beta s^2 = k - \beta$, và nó bằng không tại

$$
\cos\theta = \beta , \qquad \beta_\mathrm{app,max} = \frac{\beta\sqrt{1 - \beta^2}}{1 - \beta^2} = \gamma\beta .
$$ {#eq:dop-apparent-max}

Tốc độ biểu kiến lớn nhất vượt quá $c$ khi $\gamma\beta > 1$, tức là khi $\beta > 1/\sqrt{2} = 0{,}707$. Nó không có cận trên: một khối khí có $\gamma = 10$ có thể trông như chuyển động với tốc độ gần $10c$. @fig:dop-jet cho thấy hình học của hiện tượng và tốc độ biểu kiến theo góc.

::: figure fig:dop-jet {fig=r1-10-jet width=1 interactive=dop-jet}
Một tia vật chất trông nhanh hơn ánh sáng. (a) Một khối khí chuyển động với tốc độ $0{,}95c$ từ $A$ tới $B$, hợp góc $18°$ với đường thẳng hướng về người quan sát ở rất xa bên phải. Các mũi tên cho thấy phần chuyển động hướng về người quan sát và phần chuyển động ngang. Ánh sáng từ $B$ xuất phát gần người quan sát hơn và tới nơi chỉ ít lâu sau ánh sáng từ $A$. (b) Tốc độ biểu kiến $\beta_\mathrm{app}$ theo góc $\theta$ tính bằng độ, với $\beta = 0{,}7$; $0{,}95$ và $0{,}99$. Đường chấm đánh dấu $\beta_\mathrm{app} = 1$. Mỗi đường cong đạt đỉnh tại $\cos\theta = \beta$, ở độ cao $\gamma\beta$.
:::

::: example ex:dop-jet (Một tia vật chất ở $0{,}95c$ và $18°$)
*Bài toán.* Một khối khí chuyển động với tốc độ $0{,}95c$ hợp góc $18°$ với đường thẳng hướng về chúng ta. (a) Tìm tốc độ biểu kiến của nó. (b) Tìm hệ số Doppler của ánh sáng nó phát ra. (c) Một khối khí của tia đối diện chuyển động với cùng tốc độ theo hướng ngược lại, ở góc $162°$. Tìm tốc độ biểu kiến và hệ số Doppler của nó.

*Lời giải.* (a) Ở đây $\sin 18° = 0{,}3090$ và $\cos 18° = 0{,}9511$, nên $1 - \beta\cos\theta = 1 - 0{,}95 \times 0{,}9511 = 0{,}0965$. Theo @eq:dop-apparent,

$$
\beta_\mathrm{app} = \frac{0.95 \times 0.3090}{0.0965} = \frac{0.2936}{0.0965} = 3.04 .
$$

Khối khí trông như chuyển động với tốc độ gấp ba lần tốc độ ánh sáng. Ánh sáng phát ra cách nhau một năm, trong hệ quy chiếu của quasar, tới nơi cách nhau \qty{0.0965}{yr}, tức 35 ngày.

(b) Ở $0{,}95c$ thì $\gamma = 1/\sqrt{1 - 0{,}9025} = 3{,}203$. Theo @eq:dop-angle, ánh sáng tới chúng ta có hệ số

$$
D = \frac{1}{\gamma\,(1 - \beta\cos\theta)} = \frac{1}{3.203 \times 0.0965} = 3.24 .
$$

(c) Ở $162°$, côsin bằng $-0{,}9511$, nên $1 - \beta\cos\theta = 1{,}9035$, còn sin vẫn bằng $0{,}3090$:

$$
\beta_\mathrm{app} = \frac{0.2936}{1.9035} = 0.154 , \qquad D = \frac{1}{3.203 \times 1.9035} = 0.164 .
$$

*Kiểm tra.* Theo @eq:dop-apparent-max, tốc độ biểu kiến lớn nhất ở $0{,}95c$ là $\gamma\beta = 3{,}04$, tại $\cos\theta = 0{,}95$, tức $18{,}2°$. Góc $18°$ nằm sát góc đó. Ánh sáng của khối khí tiến về phía chúng ta có tần số gấp $3{,}24/0{,}164 \approx 20$ lần tần số ánh sáng của khối khí lùi xa.
:::

Ví dụ này giải thích vì sao nhiều tia vật chất trông như chỉ có một phía. Ánh sáng của tia tiến về phía chúng ta được dịch lên tần số cao hơn, dồn lại theo thời gian và bị đẩy về phía trước bởi hiệu ứng đèn pha của @sec:dop-aberration. Tia lùi xa chịu cả ba điều đó theo chiều ngược lại, và thường quá mờ để thấy được.

Tia vật chất của thiên hà M87 đã được theo dõi bằng Kính thiên văn không gian Hubble. Từ năm 1994 đến năm 1998, tám cấu trúc của nó di chuyển ngang qua bầu trời với tốc độ từ $4c$ đến $6c$ [@biretta1999]. Theo @eq:dop-apparent-max, một cấu trúc có tốc độ $6c$ cần $\gamma\beta \ge 6$, tức là $\gamma \ge \sqrt{37} = 6{,}1$. Và với $\beta$ gần bằng 1, @eq:dop-apparent trở thành $\sin\theta/(1 - \cos\theta) = \cot(\theta/2)$. Biểu thức này chỉ bằng 6 hoặc lớn hơn khi $\theta \le 18{,}9°$, nên tia vật chất hướng trong phạm vi $19°$ quanh đường nhìn của chúng ta.

::: check chk:dop-astronomy
1. Một vạch của hiđrô ở \qty{656.3}{nm} tới nơi ở \qty{721.9}{nm}. Tìm $z$, và tốc độ lùi xa mà @eq:dop-z-beta cho.
2. Kể tên hai nguyên nhân, ngoài chuyển động lùi xa chúng ta, làm một vạch dịch về phía đỏ.
3. Một khối khí chuyển động với tốc độ $0{,}6c$. Nó có bao giờ trông như đi ngang bầu trời nhanh hơn ánh sáng không?
:::

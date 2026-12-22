---
title: Các định luật Kepler
source: content/M1-mechanics/12-orbits/01-keplers-laws.md
source_hash: "43ab146f"
translator: agent:m1ch12
reviewed_by: ""
---

Hãy theo dõi Sao Hỏa trên nền sao, đêm này qua đêm khác. Suốt nhiều tháng, nó nhích dần về phía đông. Rồi nó dừng lại, đi ngược về phía tây trong vài tuần, lại dừng, và tiếp tục đi về phía đông. Trong hai nghìn năm, các nhà thiên văn giải thích những đường đi như thế bằng các đường tròn, rồi bằng các đường tròn lăn trên đường tròn. Kepler cũng thử các đường tròn. Ông bỏ ra sáu năm cho các vị trí của Sao Hỏa mà [Tycho Brahe]{.idx key="Brahe, Tycho"} đã đo bằng mắt thường, chính xác đến khoảng 2 phút góc. Không đường tròn nào khớp với chúng. Một elip có Mặt Trời ở một tiêu điểm thì khớp [@kepler1609]. Khi một vật chuyển động quanh một vật khác dưới tác dụng của lực hấp dẫn, đường đi của nó gọi là **quỹ đạo**. Từ các số liệu này và số liệu của các hành tinh khác, Kepler rút ra ba quy luật về quỹ đạo, mà ngày nay ta gọi là **các định luật Kepler**. Trong mục này, chúng chỉ là các định luật rút ra từ số liệu. Phần còn lại của chương suy ra chúng từ các định luật Newton.

## Ba định luật {#sec:three-laws}

::: law law:kepler-first (Định luật 1 Kepler) {evidence=xp:tycho-mars lean="none: an empirical law; the derivation der:kepler-first-law carries the Lean tie"}
Mỗi hành tinh chuyển động trên một elip có Mặt Trời ở một tiêu điểm.
:::

::: law law:kepler-second (Định luật 2 Kepler) {evidence=xp:tycho-mars lean="none: an empirical law; the derivation der:kepler-second-law carries the Lean tie"}
Đoạn thẳng nối Mặt Trời với một hành tinh quét được những diện tích bằng nhau trong những khoảng thời gian bằng nhau.
:::

::: law law:kepler-third-circular (Định luật 3 Kepler, quỹ đạo tròn) {evidence=xp:planet-periods lean="none: an empirical law; the derivations der:circular-orbit and der:kepler-third-law carry the Lean ties"}
Một vật trên quỹ đạo tròn bán kính $r$ quanh một vật khối lượng $M$ có chu kì $T$ với
$$ T^2 = \frac{4\pi^2 r^3}{GM}. $$ {#eq:kepler-third-circular}
Với quỹ đạo elip, bán trục lớn $a$ thay cho $r$.
:::

Kepler viết định luật 3 vào năm 1619 dưới dạng một tỉ lệ thức [@kepler1619]. Bình phương chu kì của một hành tinh tỉ lệ với lập phương kích thước quỹ đạo của nó, với cùng một hằng số cho mọi hành tinh. Định luật vạn vật hấp dẫn của Newton cho hằng số đó. Với quỹ đạo tròn, bạn có thể tìm nó như ở Chương 11. Lực hấp dẫn, có độ lớn $GMm/r^2$, đóng vai trò lực hướng tâm $m(2\pi/T)^2 r$, và $m$ triệt tiêu. @fig:kepler-three-laws vẽ một hình cho mỗi định luật.

::: figure fig:kepler-three-laws {fig=m1-12-kepler-three-laws width=1.0 alt="Ba hình. Bên trái: một elip có Mặt Trời ở một tiêu điểm, cách xa tâm; tiêu điểm kia để trống. Ở giữa: cũng elip đó với hai hình quạt tô màu xuất phát từ Mặt Trời, một hình ngắn và rộng, một hình dài và hẹp, được quét trong cùng thời gian và có cùng diện tích. Bên phải: đồ thị bình phương chu kì theo lập phương bán trục lớn cho Sao Thủy, Sao Kim, Trái Đất và Sao Hỏa; bốn điểm nằm trên một đường thẳng qua gốc tọa độ."}
Ba định luật Kepler. (a) Quỹ đạo là một elip có Mặt Trời ở một tiêu điểm $S$; tiêu điểm kia $F'$ để trống, và $C$ là tâm. (b) Hai hình quạt tô màu được quét trong cùng một khoảng thời gian và có cùng diện tích. (c) $T^2$ tính bằng năm bình phương theo $a^3$ tính bằng đơn vị thiên văn lập phương, cho Sao Thủy, Sao Kim, Trái Đất và Sao Hỏa: các điểm nằm trên một đường thẳng qua gốc tọa độ.
:::

Bằng chứng cho các định luật gồm hai loại số liệu: vị trí của một hành tinh qua nhiều năm, và chu kì cùng kích thước quỹ đạo của mọi hành tinh.

::: experiment xp:tycho-mars (Các vị trí của Sao Hỏa)
Từ năm 1580 đến năm 1600, Tycho Brahe đo hướng của Sao Hỏa trong nhiều đêm, bằng các thước đo góc phần tư và phần sáu do ông tự thiết kế, chính xác đến khoảng 2 phút góc. Kepler dùng các cặp đêm cách nhau một năm Sao Hỏa: khi đó Sao Hỏa ở cùng một điểm trên quỹ đạo của nó, còn Trái Đất ở hai điểm khác nhau trên quỹ đạo của mình. Từ các cặp như vậy, trước hết ông tìm quỹ đạo của Trái Đất, rồi tìm khoảng cách từ Sao Hỏa đến Mặt Trời tại nhiều điểm trên quỹ đạo. Một đường tròn có Mặt Trời lệch khỏi tâm sai khác với một số hướng quan sát đến 8 phút góc, gấp bốn lần sai số của số liệu. Một elip có Mặt Trời ở một tiêu điểm thì khớp với chúng, và đoạn thẳng nối Mặt Trời với Sao Hỏa quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau [@kepler1609]. Ngày nay JPL Horizons cho vị trí của Sao Hỏa chính xác đến vài kilômét [@park2021; @horizons2026], và @fig:opening-mars-ellipse vẽ nó.
:::

::: experiment xp:planet-periods (Chu kì và kích thước quỹ đạo của các hành tinh)
Với mỗi hành tinh trong tám hành tinh, $a$ và $T$ là các giá trị trung bình qua nhiều vòng quỹ đạo, đo từ các vị trí mà JPL Horizons cho [@park2021; @horizons2026]. $T$ là thời gian để hành tinh trở lại cùng một hướng nhìn từ Mặt Trời, và $a$ là nửa tổng của khoảng cách nhỏ nhất và lớn nhất của nó trong mỗi vòng. Tính theo đơn vị thiên văn và năm của Trái Đất, tỉ số $T^2/a^3$ bằng 1 với bốn hành tinh vòng trong, sai khác không quá 2 phần $10^5$, và nằm giữa 0,9983 và 0,9994 với bốn hành tinh khổng lồ. @fig:t2-a3-planets vẽ các số liệu này.
:::

## Hình dạng của một elip {#sec:ellipse}

[Elip]{.idx key="elip"} là tập hợp các điểm có tổng khoảng cách đến hai điểm cố định, gọi là hai [tiêu điểm]{.idx}, bằng cùng một độ dài $2a$. Bạn có thể tự vẽ một elip. Ghim hai đinh ghim lên một tấm bảng và buộc hai đầu của một sợi dây chùng vào đó. Rồi đưa bút chì đi sao cho dây luôn căng. Đường kính dài nhất, đi qua hai tiêu điểm, là trục lớn, có độ dài $2a$. Một nửa của nó, $a$, là **bán trục lớn**. Một nửa của đường kính ngắn nhất là [bán trục nhỏ]{.idx} $b$. Mỗi tiêu điểm cách tâm một khoảng $c$, và tỉ số
$$ e = \frac{c}{a} $$ {#eq:eccentricity-def}
là **tâm sai**. Đường tròn có $e = 0$, còn một elip dài và hẹp có $e$ gần bằng 1. @fig:ellipse-geometry ghi tên các phần của elip.

::: figure fig:ellipse-geometry {fig=m1-12-ellipse-geometry width=0.8 alt="Một elip có trục dài nằm ngang. Tiêu điểm F ở bên phải tâm C và tiêu điểm kia F' ở bên trái. Các dấu ngoặc và đường nét đứt đánh dấu bán trục lớn a, bán trục nhỏ b, khoảng cách a e từ C đến F, khoảng cách gần nhất r_p và khoảng cách xa nhất r_a, và nửa bề rộng p thẳng phía trên F. Một đoạn thẳng r từ F đến một điểm của elip hợp với trục một góc theta."}
Các phần của một quỹ đạo elip, ở đây với $e = 0{,}6$. Vật hút ở tiêu điểm $F$, và $F'$ là tiêu điểm để trống. $C$ là tâm, $a$ là bán trục lớn, $b$ là bán trục nhỏ, và $ae$ là khoảng cách từ tâm đến một tiêu điểm. Điểm gần nhất cách $F$ một khoảng $r_p = a(1 - e)$, và điểm xa nhất cách $F$ một khoảng $r_a = a(1 + e)$. Tham số tiêu $p$ là khoảng cách từ $F$ đến quỹ đạo theo phương vuông góc với trục lớn. Một điểm của quỹ đạo ở khoảng cách $r$ và góc $\theta$ tính từ $F$.
:::

Điểm của quỹ đạo gần tiêu điểm nhất là [điểm cận tâm]{.idx}, ở khoảng cách $r_p = a - c = a(1 - e)$. Điểm xa nhất là [điểm viễn tâm]{.idx}, ở $r_a = a(1 + e)$. Với quỹ đạo quanh Mặt Trời, chúng là [điểm cận nhật]{.idx} và [điểm viễn nhật]{.idx}. Tại đầu mút của trục nhỏ, khoảng cách đến hai tiêu điểm bằng nhau, nên mỗi khoảng cách bằng $a$, và định lí Pythagoras cho $b^2 + c^2 = a^2$ (@fig:ellipse-string):
$$ b = a\sqrt{1 - e^2}. $$ {#eq:semi-minor-axis}

::: figure fig:ellipse-string {fig=m1-12-ellipse-string width=1.0 alt="Hai hình có cùng một elip với hai tiêu điểm F và F'. Bên trái: một sợi dây đi từ F' đến một điểm Q của elip rồi đến F; hai phần r' và r có tổng bằng 2a. Bên phải: tại đầu mút trên B của trục nhỏ, hai phần của sợi dây bằng nhau, mỗi phần dài a; cùng với tâm C, chúng tạo thành một tam giác vuông có các cạnh b, c và a, nên b bình phương cộng c bình phương bằng a bình phương."}
Vẽ một elip bằng một sợi dây và hai cái đinh ghim, ở đây với $e = 0{,}6$. (a) Một sợi dây dài $2a$ có hai đầu buộc ở hai đinh ghim $F'$ và $F$, và một cây bút chì ở $Q$ giữ cho dây căng. Hai phần $r'$ và $r$ của sợi dây có tổng bằng $2a$ tại mọi điểm của elip. (b) Tại đầu mút $B$ của trục nhỏ, hai phần bằng nhau, nên mỗi phần bằng $a$. Tâm $C$, tiêu điểm $F$ và $B$ tạo thành một tam giác vuông có các cạnh $c = ae$, $b$ và $a$. Vậy $b^2 + c^2 = a^2$.
:::

Với quỹ đạo, ta đo từ tiêu điểm, không đo từ tâm. Đặt vật hút ở gốc tọa độ, và đo góc $\theta$ từ hướng của điểm cận tâm. Khi đó elip là
$$ r = \frac{p}{1 + e\cos\theta}, \qquad p = a(1 - e^2). $$ {#eq:ellipse-polar}
Tại $\theta = 0$, phương trình cho $r_p = p/(1 + e)$, tại $\theta = \pi$ nó cho $r_a = p/(1 - e)$, và tại $\theta = \pm\pi/2$ nó cho $r = p$. math3:S24, Chương 5 và 7, suy ra @eq:ellipse-polar từ định nghĩa với hai tiêu điểm. Ở Mục 12.4, cũng phương trình này được rút ra từ định luật 2 Newton.

Nhận ra quỹ đạo của Sao Hỏa không phải là đường tròn khó đến mức nào? Với quỹ đạo ngày 1 tháng 1 năm 2025, Horizons cho $r_p = 1{,}381\,37\ \mathrm{au}$ và $r_a = 1{,}666\,10\ \mathrm{au}$. Vậy $a = (r_p + r_a)/2 = 1{,}5237\ \mathrm{au}$ và $e = (r_a - r_p)/(r_a + r_p) = 0{,}0934$. Elip bị dẹt một lượng $1 - b/a = 1 - \sqrt{1 - e^2} = 0{,}0044$, chưa đến nửa phần trăm, mà mắt không thể thấy trong @fig:opening-mars-ellipse. Nhưng Mặt Trời lệch khỏi tâm một khoảng $ae = 0{,}142\ \mathrm{au}$, bằng 9 phần trăm của $a$. Khi $e$ nhỏ, độ lệch của tiêu điểm là bậc nhất theo $e$, còn độ dẹt chỉ là bậc hai. Vì thế một đường tròn có Mặt Trời dời khỏi tâm đã khớp rất gần với số liệu của Tycho, nhưng vẫn sai khác 8 phút góc. @fig:focus-offset vẽ độ lệch và độ dẹt theo $e$.

::: figure fig:focus-offset {fig=m1-12-focus-offset width=1.0 alt="Hai đồ thị theo tâm sai e. Hai đường cong: c chia cho a, độ lệch của tiêu điểm, là một đường thẳng bằng e; và 1 trừ b chia cho a, độ dẹt, luôn nằm thấp hơn hẳn đường thẳng đó và chỉ tăng nhanh khi gần e = 1. Bên trái: thang tuyến tính từ 0 đến 1. Bên phải: thang logarit, trên đó độ lệch là một đường thẳng có hệ số góc 1 và độ dẹt gần với một đường thẳng có hệ số góc 2 khi e nhỏ. Một đường nét đứt đánh dấu Sao Hỏa tại e = 0,0934: độ lệch 0,0934, độ dẹt 0,0044."}
Độ lệch của tiêu điểm và độ dẹt của một elip theo tâm sai $e$ của nó. Tiêu điểm lệch khỏi tâm một khoảng $c/a = e$. Elip bị dẹt một lượng $1 - b/a = 1 - \sqrt{1 - e^2}$, gần bằng $e^2/2$ khi $e$ nhỏ. (a) Trên thang tuyến tính, độ dẹt luôn nhỏ hơn hẳn độ lệch, và chỉ tăng nhanh khi gần $e = 1$. (b) Trên thang lôgarit, độ lệch là một đường thẳng có hệ số góc 1, và khi $e$ nhỏ, độ dẹt gần với một đường thẳng có hệ số góc 2. Đường nét đứt là Sao Hỏa, với $e = 0{,}0934$: độ lệch là 0,0934 và độ dẹt là 0,0044.
:::

## Định luật 3 trong số liệu {#sec:third-law-data}

Giá trị $a$ của các hành tinh trải rộng 78 lần, và giá trị $T$ trải rộng 680 lần. Để thấy một quy luật lũy thừa trên một khoảng rộng như vậy, hãy vẽ $\log T$ theo $\log a$. Nếu $T^2 = K a^3$ thì $\log T = \tfrac32 \log a + \tfrac12 \log K$, một đường thẳng có hệ số góc $3/2$. @fig:t2-a3-planets (a) cho thấy tám hành tinh nằm trên một đường thẳng như vậy.

::: figure fig:t2-a3-planets {fig=m1-12-t2-a3-planets width=1.0 alt="Hai đồ thị theo logarit của bán trục lớn. Bên trái: logarit của chu kì; tám hành tinh nằm trên một đường thẳng có hệ số góc ba phần hai. Bên phải: độ lệch nhỏ của a lập phương chia cho T bình phương so với giá trị của Mặt Trời khi không có khối lượng hành tinh, tính bằng phần nghìn, với các thanh sai số. Bốn hành tinh vòng trong nằm ở không. Bốn hành tinh khổng lồ nằm cao hơn không khoảng từ một nửa đến hai phần nghìn. Sao Thổ, Sao Thiên Vương và Sao Hải Vương nằm gần các dấu rỗng cho khối lượng của hành tinh và của các hành tinh bên trong quỹ đạo của nó, tính theo khối lượng của Mặt Trời. Sao Mộc nằm dưới dấu rỗng của nó."}
Định luật 3 Kepler cho tám hành tinh, từ các vị trí của JPL Horizons [@park2021; @horizons2026]. (a) Chu kì theo bán trục lớn trên các thang logarit; đường nét đứt có hệ số góc 3/2. (b) Phần còn dư: đại lượng $4\pi^2a^3/(T^2 \cdot GM_\odot) - 1$, tính bằng phần nghìn. Các thanh sai số là một sai số chuẩn của giá trị trung bình trên khoảng thời gian của số liệu. Các hành tinh vòng trong nằm trên giá trị không. Các hành tinh khổng lồ nằm trên giá trị không từ 0,6 đến 1,7 phần nghìn. Mỗi điểm rỗng cho khối lượng của hành tinh và của các hành tinh nằm bên trong quỹ đạo của nó, tính theo khối lượng của Mặt Trời. Sao Thổ, Sao Thiên Vương và Sao Hải Vương nằm gần điểm rỗng của chúng, còn Sao Mộc nằm dưới điểm rỗng của nó.
:::

Đường thẳng khớp với các điểm có hệ số góc 1,4998. Hình (b) xem xét kĩ hơn. Với mỗi hành tinh, ta tính $4\pi^2 a^3/T^2$, mà theo @eq:kepler-third-circular chính là $GM$ của Mặt Trời, rồi chia cho giá trị $GM_\odot = \const{GM_sun}$ của IAU [@prsa2016]. Từ Sao Thủy đến Sao Hỏa, tỉ số này bằng 1, sai khác không quá $2 \times 10^{-5}$. Với Sao Mộc, nó bằng $1 + (0{,}60 \pm 0{,}06) \times 10^{-3}$, cách 1 mười lần sai số chuẩn. Vậy định luật 3 đúng cho mọi hành tinh đến hai phần nghìn. Nhưng với các hành tinh khổng lồ, nó sai lệch một chút, và số liệu đủ chính xác để cho thấy điều đó. Mục 12.5 tìm ra nguyên nhân. Sao Mộc có khối lượng khoảng một phần nghìn khối lượng Mặt Trời, và định luật chỉ có $M$ bỏ qua khối lượng này. Khối lượng của Sao Mộc và của bốn hành tinh vòng trong dự đoán 0,96 phần nghìn, còn số liệu cho 0,60. Ở mức chính xác này, lực hút của các hành tinh khác, mà định luật cũng bỏ qua, cũng có ảnh hưởng.

::: example ex:mars-period (Chu kì của Sao Hỏa từ quỹ đạo của nó)
Trái Đất có $a_\oplus = 1{,}000\,00\ \mathrm{au}$ và $T_\oplus = 365{,}256\ \mathrm{d}$. Sao Hỏa có $a = 1{,}523\,69\ \mathrm{au}$. Tìm chu kì của Sao Hỏa từ định luật 3, và so sánh với giá trị đo được 686,98 ngày.

Định luật 3 có cùng một hằng số cho cả hai hành tinh, nên $T^2/a^3$ như nhau và
$$ T = T_\oplus \left( \frac{a}{a_\oplus} \right)^{3/2}. $$
Tỉ số của hai bán trục là 1,523 69, và $1{,}523\,69^{3/2} = 1{,}880\,81$. Vậy $T = 365{,}256\ \mathrm{d} \times 1{,}880\,81 = 686{,}98\ \mathrm{d}$.

Giá trị dự đoán khớp với chu kì đo được đến 0,01 ngày. Bạn không cần cả $GM_\odot$ lẫn $G$: ở dạng tỉ số, định luật chỉ cần quỹ đạo của Trái Đất. Nhờ vậy Kepler dùng được định luật này từ năm 1619, rất lâu trước khi có người biết $G$.
:::

Cũng định luật này áp dụng được cho các vệ tinh của một hành tinh, với khối lượng của hành tinh là $M$. Xét Mặt Trăng trên một đường tròn bán kính $r = 3{,}844 \times 10^8\ \mathrm{m}$ quanh Trái Đất, với $GM_\oplus = \const{GM_E}$ [@prsa2016]. @eq:kepler-third-circular cho
$$ T = 2\pi \sqrt{\frac{r^3}{GM_\oplus}}, $$
tức là $2{,}372 \times 10^6\ \mathrm{s} = 27{,}45\ \mathrm{d}$. Chu kì đo được của Mặt Trăng so với các ngôi sao là 27,32 ngày. Khoảng chênh 0,5 phần trăm không phải là sai số của số liệu. Nó do khối lượng của chính Mặt Trăng gây ra, bằng 1,2 phần trăm khối lượng Trái Đất. @eq:kepler-third-circular coi Trái Đất đứng yên, nhưng cả Trái Đất và Mặt Trăng đều chuyển động quanh khối tâm chung của chúng. Mục 12.5 đưa khối lượng của Mặt Trăng vào và được 27,3 ngày.

::: check chk:keplers-laws
1. Một quỹ đạo có $r_p = 7000\ \mathrm{km}$ và $r_a = 13\,000\ \mathrm{km}$. Tìm $a$, $e$, $b$ và $p$.
2. Sao chổi Halley có $a = 17{,}9\ \mathrm{au}$. Tìm chu kì của nó, tính bằng năm, từ định luật 3.
3. Một hành tinh của một ngôi sao khác có $T^2/a^3$ gấp bốn lần của Trái Đất, tính theo năm và đơn vị thiên văn. Khối lượng của ngôi sao đó bằng bao nhiêu lần khối lượng Mặt Trời?
4. Vì sao một đường tròn có Mặt Trời lệch khỏi tâm có thể khớp với các vị trí của Sao Hỏa do Tycho đo đến 8 phút góc, nhưng không đến 2 phút góc?
:::

---
title: Thủy triều
source: content/M1-mechanics/13-accelerated-frames/03-tides.md
source_hash: "3e46259e"
translator: agent:m1ch13
reviewed_by: ""
---

Ở lại bờ biển trọn một ngày, và ở hầu hết các bờ biển bạn sẽ thấy nước dâng lên bãi hai lần rồi rút xuống hai lần. Bạn có thể đoán rằng Mặt Trăng kéo nước về phía nó, nhưng như vậy mỗi ngày chỉ có một lần nước lớn, không phải hai. Câu trả lời bắt đầu từ cả Trái Đất, vật đang rơi tự do về phía Mặt Trăng. Nói chính xác hơn, Trái Đất và Mặt Trăng cùng chuyển động quanh khối tâm chung của chúng (Chương 7). Tâm Trái Đất có gia tốc $GM/d^2$ hướng về Mặt Trăng, trong đó $M$ là khối lượng của Mặt Trăng và $d$ là khoảng cách đến nó. Trong một hệ quy chiếu rơi cùng tâm Trái Đất, lực hút của Mặt Trăng bị triệt tiêu tại tâm. Nó không bị triệt tiêu tại bề mặt. Nước biển chịu tác dụng của phần còn lại, hai lần mỗi ngày, và phần Trái Đất rắn cũng vậy.

## Gia tốc thủy triều {#sec:tidal-acceleration}

Xét hệ quy chiếu $S'$ có gốc luôn ở tâm Trái Đất và có các trục không quay so với các ngôi sao. Gia tốc của nó là lực hút của Mặt Trăng tại tâm, $\mathbf{A} = \mathbf{g}_M(\mathbf{0})$, trong đó $\mathbf{g}_M(\mathbf{r})$ là trường hấp dẫn của Mặt Trăng tại điểm $\mathbf{r}$ (Chương 11). Một vật khối lượng $m$ tại điểm $\mathbf{r}$ chịu lực hút $m\mathbf{g}_M(\mathbf{r})$ của Mặt Trăng và, theo @eq:linear-inertial-force, lực quán tính $-m\mathbf{g}_M(\mathbf{0})$. Tổng của chúng là **lực thủy triều**
$$ \mathbf{F}_\text{tid} = m\left[ \mathbf{g}_M(\mathbf{r}) - \mathbf{g}_M(\mathbf{0}) \right]. $$ {#eq:tidal-force}
Đó là hiệu của lực hút của Mặt Trăng giữa điểm đó và tâm Trái Đất. @fig:tidal-field (a) vẽ lực hút tại ba điểm. Phía gần N bị hút mạnh hơn tâm C, và phía xa F bị hút yếu hơn. So với tâm, phía gần bị kéo về phía Mặt Trăng còn phía xa bị bỏ lại phía sau. Cả hai đều ra xa tâm.

::: figure fig:tidal-field {fig=m1-13-tidal-field width=0.9 interactive=tidal-field}
(a) Lực hút của Mặt Trăng trên một đơn vị khối lượng tại phía xa F, tâm C và phía gần N của Trái Đất. Mặt Trăng được vẽ ở khoảng cách 6 lần bán kính Trái Đất, không phải 60, để thấy rõ các hiệu. (b) Trường thủy triều: lực hút tại mỗi điểm trừ đi lực hút tại tâm, theo @eq:tidal-acceleration. Trên đường thẳng nối với Mặt Trăng, các mũi tên hướng ra ngoài ở cả hai phía; theo phương vuông góc với đường đó, chúng hướng vào trong và dài bằng một nửa. Trường này kéo giãn Trái Đất dọc theo đường nối với Mặt Trăng và ép nó theo phương ngang. Trên trang web, bạn di chuyển Mặt Trăng quanh Trái Đất, và hình ảnh quay theo.
:::

::: derivation der:tidal-acceleration (Gia tốc thủy triều gần tâm của một vật đang rơi)
Đặt Mặt Trăng trên trục $x$ ở khoảng cách $d$ từ tâm Trái Đất, và xét một điểm $\mathbf{r} = (x, y, z)$ với $r \ll d$. Lực hút của Mặt Trăng trên một đơn vị khối lượng tại điểm đó là
$$ \mathbf{g}_M(\mathbf{r}) = GM\,\frac{\mathbf{d} - \mathbf{r}}{|\mathbf{d} - \mathbf{r}|^3}, \qquad \mathbf{d} = (d, 0, 0). $$
Đến bậc nhất theo $r/d$, khoảng cách đến Mặt Trăng là $|\mathbf{d} - \mathbf{r}| = d - x$, và quy tắc nhị thức (math3:N1, Chương 9) cho $(d - x)^{-3} = d^{-3}(1 + 3x/d)$. Vậy
$$ \mathbf{g}_M(\mathbf{r}) = \frac{GM}{d^3}\left(1 + \frac{3x}{d}\right)(d - x,\ -y,\ -z) = \frac{GM}{d^2}\,(1, 0, 0) + \frac{GM}{d^3}\,(2x,\ -y,\ -z), $$
trong đó ta đã bỏ các số hạng bậc $r^2/d^2$. Số hạng thứ nhất là lực hút tại tâm. Trừ nó đi, như trong @eq:tidal-force:
$$ \mathbf{a}_\text{tid} = \frac{GM}{d^3}\,(2x,\ -y,\ -z) = \frac{GM}{d^3}\left[ 3(\mathbf{r}\cdot\hat{\mathbf{d}})\,\hat{\mathbf{d}} - \mathbf{r} \right]. $$ {#eq:tidal-acceleration}
:::

::: lean der:tidal-acceleration
Lean kiểm tra bước bậc một theo một cách khác. Nó lấy lực hút $GM(\mathbf{d} - \mathbf{r})/|\mathbf{d} - \mathbf{r}|^3$ trong một không gian tích trong thực bất kì, với $\mathbf{d} \ne \mathbf{0}$, và chỉ ra rằng đạo hàm của nó tại tâm $\mathbf{r} = \mathbf{0}$ là ánh xạ tuyến tính của @eq:tidal-acceleration. Vậy lực hút tại $\mathbf{r}$ trừ lực hút tại tâm là @eq:tidal-acceleration đến bậc một theo $r$. Lean không dùng quy tắc nhị thức và không chặn các số hạng bậc $r^2/d^2$.
:::

Trên đường thẳng nối với Mặt Trăng, ở khoảng cách $R$ từ tâm, gia tốc thủy triều bằng $2GMR/d^3$ và hướng ra xa tâm, ở phía gần cũng như ở phía xa. Theo phương vuông góc với đường đó, nó bằng $GMR/d^3$ và hướng về tâm. Nó giảm theo $1/d^3$, không theo $1/d^2$: nó là độ biến thiên của lực hút trên bề ngang Trái Đất, tức đạo hàm của $GM/d^2$ nhân với bán kính.

::: example ex:moon-sun-tides (Gia tốc thủy triều của Mặt Trăng và Mặt Trời)
So sánh gia tốc thủy triều của Mặt Trăng và của Mặt Trời tại bề mặt Trái Đất, trên đường thẳng nối với mỗi thiên thể. Dùng $G = \const[4]{G}$, bán kính Trái Đất $R = \const{R_E}$, khối lượng Mặt Trăng $M_M = \qty{7.346e22}{kg}$ ở khoảng cách $d_M = \qty{3.844e8}{m}$ [@williams2024], và khối lượng Mặt Trời $M_S = \qty{1.989e30}{kg}$ ở khoảng cách $d_S = \const{au}$.

*Ước lượng.* Mặt Trời nặng hơn Mặt Trăng $2{,}7 \times 10^7$ lần và xa hơn khoảng 390 lần. Lực hút của nó tại Trái Đất lớn hơn $2{,}7 \times 10^7/390^2 \approx 180$ lần. Gia tốc thủy triều của nó có thêm một thừa số $1/390$, nên bằng khoảng một nửa gia tốc thủy triều của Mặt Trăng.

*Lời giải.* Theo @eq:tidal-acceleration trên đường thẳng nối với mỗi thiên thể,
$$ a_M = 2GM_M R/d_M^3 = \qty{1.10e-6}{m/s^2}, $$
$$ a_S = 2GM_S R/d_S^3 = \qty{5.06e-7}{m/s^2}. $$
Tỉ số là $a_M/a_S = 2{,}18$. Với $g = \const{g}$, thủy triều của Mặt Trăng bằng $a_M/g = \qty{1.12e-7}{}$ trọng lực của Trái Đất.

*Kiểm tra.* Với thủy triều, Mặt Trăng có tác dụng lớn hơn, dù Mặt Trời hút Trái Đất mạnh hơn 180 lần. @fig:moon-sun-pulls vẽ hai phép so sánh này. Cân nhà bếp không thể phát hiện chênh lệch một phần $10^7$ trong trọng lượng của một vật. Biển có thủy triều vì thành phần nằm ngang của lực thủy triều tác dụng lên cả một đại dương, trên hàng nghìn kilômét.
:::

::: figure fig:moon-sun-pulls {fig=m1-13-moon-sun-pulls width=1.0 alt="Hai biểu đồ cột, mỗi biểu đồ có một cột cho Mặt Trăng và một cột cho Mặt Trời. Bên trái: lực hút tại tâm Trái Đất, theo đơn vị 10 mũ trừ 3 mét trên giây bình phương. Mặt Trời cho 5,93 và Mặt Trăng cho 0,033, một cột quá mảnh để thấy. Bên phải: gia tốc thủy triều tại bề mặt, theo đơn vị 10 mũ trừ 7 mét trên giây bình phương. Mặt Trăng cho 11,0 và Mặt Trời cho 5,06, khoảng một nửa."}
Các số của @ex:moon-sun-tides. (a) Lực hút trên mỗi đơn vị khối lượng của Mặt Trăng và của Mặt Trời tại tâm Trái Đất, $GM/d^2$. Mặt Trời hút mạnh hơn khoảng 180 lần, và cột của Mặt Trăng quá mảnh để thấy. (b) Gia tốc thủy triều của mỗi thiên thể tại bề mặt Trái Đất, $2GMR/d^3$, trên đường thẳng nối với thiên thể đó. Mặt Trăng cho gia tốc lớn hơn 2,18 lần.
:::

## Hai chỗ phồng {#sec:two-bulges}

Gia tốc thủy triều có một thế năng, như trọng lực của Trái Đất. Mặt biển đứng yên là một mặt trên đó tổng của hai thế năng này không đổi. Newton xét một Trái Đất được phủ bởi một đại dương có độ sâu lớn, với nước đi theo lực thủy triều ở mỗi thời điểm [@newton1687]. Ông thấy rằng mặt nước có dạng một quả cầu hơi dài, với trục dài nằm trên đường thẳng nối với Mặt Trăng. Tại điểm mà hướng của nó hợp với đường thẳng nối với Mặt Trăng một góc $\theta$, độ cao của mặt biển so với mực trung bình là
$$ h(\theta) = \frac{H}{2}\left( 3\cos^2\theta - 1 \right), \qquad H = \frac{M R^4}{M_E d^3}, $$ {#eq:equilibrium-tide}
trong đó $M_E$ là khối lượng Trái Đất. @exr:equilibrium-tide suy ra công thức này. Đây là thủy triều cân bằng. Nó có hai điểm cao, dưới Mặt Trăng và ở phía xa, nơi $h = H$, và một vành thấp cách chúng $90^\circ$, nơi $h = -H/2$. @fig:two-bulges vẽ nó. Với Mặt Trăng, $H = \qty{0.358}{m}$, nên độ lớn triều từ nước lớn đến nước ròng là $3H/2 = \qty{0.538}{m}$. Với Mặt Trời, độ lớn triều là $\qty{0.247}{m}$.

::: figure fig:two-bulges {fig=m1-13-two-bulges width=0.9}
Thủy triều cân bằng của Mặt Trăng. (a) Mặt biển quanh Trái Đất, với một chỗ phồng hướng về Mặt Trăng và một chỗ phồng ở phía xa, được phóng to nhiều nghìn lần. (b) Độ cao của mặt biển tại một điểm trên xích đạo, khi Mặt Trăng ở trên xích đạo, trong hai ngày. Trái Đất quay bên dưới các chỗ phồng, nên điểm đó đi qua hai lần nước cao và hai lần nước thấp trong mỗi ngày Mặt Trăng dài \qty{24.84}{h}. Độ cao đi từ $\qty{+0.36}{m}$ đến $\qty{-0.18}{m}$.
:::

Bây giờ hãy cho Trái Đất quay một vòng mỗi ngày bên dưới hai chỗ phồng. Trong khi đó, Mặt Trăng chuyển động trên quỹ đạo của nó theo cùng chiều, nên một điểm của Trái Đất trở lại dưới Mặt Trăng sau \qty{24.84}{h}, một ngày Mặt Trăng. Trong thời gian này, điểm đó đi qua hai lần nước lớn và hai lần nước ròng. Nước lớn đến sau mỗi \qty{12.42}{h}. Ở hầu hết các cảng, phần thủy triều có chu kì \qty{12.42}{h} này là phần lớn nhất, và các bảng thủy triều gọi nó là M2.

## Triều cường và triều kém

Mỗi tháng thủy triều lớn hai lần và nhỏ hai lần, và nguyên nhân là Mặt Trời. Nó tạo ra cặp chỗ phồng riêng, cao khoảng một nửa, đi theo nó ngang qua bầu trời. Vào lúc trăng non và trăng tròn, Mặt Trời, Trái Đất và Mặt Trăng nằm trên một đường thẳng, và hai cặp chỗ phồng cộng vào nhau. Độ lớn triều khi đó là tổng của hai độ lớn triều, \qty{0.785}{m}: một [triều cường]{.idx}. Vào lúc trăng thượng huyền và hạ huyền, Mặt Trăng cách Mặt Trời $90^\circ$, nước lớn của cặp này trùng với nước ròng của cặp kia, và độ lớn triều là hiệu, \qty{0.291}{m}: một [triều kém]{.idx}. @fig:spring-neap vẽ hai trường hợp. Các pha của Mặt Trăng lặp lại sau mỗi \qty{29.53}{d}, và triều cường đến vào lúc trăng non và trăng tròn. Vậy độ lớn triều tăng lên và giảm xuống hai lần trong một tháng, với chu kì \qty{14.77}{d}.

::: figure fig:spring-neap {fig=m1-13-spring-neap width=1.0}
(a) Triều cường: Mặt Trời, Trái Đất và Mặt Trăng trên một đường thẳng, lúc trăng non hoặc trăng tròn. Các chỗ phồng của Mặt Trăng và của Mặt Trời cộng vào nhau. (b) Triều kém: Mặt Trăng cách Mặt Trời $90^\circ$, lúc thượng huyền hoặc hạ huyền. Các chỗ phồng vuông góc với nhau và triệt tiêu nhau một phần. (c) Độ lớn triều của thủy triều cân bằng trong một tháng, từ \qty{0.785}{m} lúc trăng non và trăng tròn đến \qty{0.291}{m} lúc thượng huyền và hạ huyền. Các hình vẽ không theo tỉ lệ.
:::

## Một trạm đo thủy triều thực

Ở cảng Boston, một [trạm đo thủy triều]{.idx} của NOAA đo độ cao mặt biển sau mỗi sáu phút [@noaa2026]. @fig:tide-gauge-record (a) vẽ các độ cao theo từng giờ của nó trong tháng 1 năm 2025. Các đường thẳng đứng đánh dấu các pha của Mặt Trăng theo Đài Thiên văn Hải quân Hoa Kì [@usno2026]: thượng huyền ngày 6 tháng 1, trăng tròn ngày 13 tháng 1, hạ huyền ngày 21 tháng 1 và trăng non ngày 29 tháng 1. @fig:tide-gauge-record (b) vẽ độ lớn triều của mỗi ngày Mặt Trăng: mực nước cao nhất trừ mực nước thấp nhất trong ngày đó.

::: figure fig:tide-gauge-record {fig=m1-13-tide-gauge-record width=1.0}
Thủy triều ở Boston trong tháng 1 năm 2025, theo các độ cao theo giờ đã được kiểm định của trạm NOAA 8443970 so với mực nước biển trung bình [@noaa2026]. Các đường nét đứt là các pha của Mặt Trăng [@usno2026]. (a) Độ cao mặt biển, theo từng giờ. (b) Độ lớn triều của mỗi ngày Mặt Trăng dài \qty{24.84}{h}. Mực nước cao nhất và thấp nhất lấy từ một parabol qua ba số đo theo giờ tại mỗi cực trị. Độ bất định của mỗi độ lớn triều, từ độ tản mát của các số đo sáu phút, là từ \qty{0.004}{m} đến \qty{0.016}{m}, nhỏ hơn các chấm. Số liệu nằm trong bộ số liệu `boston-tide-2025`.
:::

Bản ghi phù hợp với mô hình hai chỗ phồng ở hai điểm. Có hai lần nước lớn và hai lần nước ròng trong mỗi ngày Mặt Trăng. Và độ lớn triều tăng lên và giảm xuống hai lần trong tháng, theo các pha của Mặt Trăng. Nó lớn nhất gần lúc trăng tròn và trăng non: \qty{3.72}{m} ngày 13 tháng 1, lúc trăng tròn, và \qty{3.65}{m} ngày 30 tháng 1, một ngày sau trăng non. Nó nhỏ nhất gần lúc thượng huyền và hạ huyền: \qty{2.79}{m} ngày 6 tháng 1 và \qty{2.16}{m} ngày 24 tháng 1.

Bản ghi cũng không phù hợp với mô hình ở ba điểm. Thứ nhất, độ lớn triều ở Boston bằng khoảng năm lần độ lớn triều của thủy triều cân bằng. Thứ hai, hai lần triều kém khác nhau: \qty{2.79}{m} và \qty{2.16}{m}. Thứ ba, phần của Mặt Trời quá nhỏ. Khớp năm chu kì chính của thủy triều với bản ghi cho biên độ \qty{1.33}{m} với chu kì \qty{12.42}{h} của Mặt Trăng (M2) và \qty{0.19}{m} với chu kì \qty{12.00}{h} của Mặt Trời (S2). Tỉ số của chúng là 0,14. Trong thủy triều cân bằng, tỉ số này là $0{,}247/0{,}538 = 0{,}46$. Vậy đại dương ở Boston đáp ứng với Mặt Trăng mạnh hơn nhiều so với Mặt Trời, với cùng một loại lực. Phép khớp cần thêm ba chu kì nữa. Một chu kì, \qty{12.66}{h} và \qty{0.22}{m} (N2), là do sự thay đổi khoảng cách của Mặt Trăng trên quỹ đạo elip của nó. Mặt Trăng gần Trái Đất nhất vào ngày 8 tháng 1, gần lúc trăng thượng huyền, và xa nhất vào ngày 21 tháng 1, lúc trăng hạ huyền. Vì vậy N2 làm lần triều kém thứ nhất lớn hơn lần thứ hai. Hai chu kì gần một ngày (K1 và O1) là do độ nghiêng của quỹ đạo Mặt Trăng so với xích đạo, và chúng làm hai lần nước lớn trong một ngày không bằng nhau. Phần còn lại sau phép khớp có căn quân phương \qty{0.15}{m}, do thời tiết và do các chu kì nhỏ hơn của thủy triều.

Vì sao mô hình sai ở đây? Nó bỏ qua quán tính của nước và hình dạng của các đại dương. Theo mô hình, chỗ phồng sẽ di chuyển trên xích đạo với tốc độ $2\pi R/(\qty{24.84}{h}) = \qty{448}{m/s}$. Một sóng dài trong một đại dương sâu \qty{4}{km} truyền với tốc độ $\sqrt{gh} = \qty{198}{m/s}$ (Tập M2). Nước không thể theo kịp, và các lục địa chặn đường của nó. Thủy triều thực là một dao động cưỡng bức của mỗi bồn đại dương, như [Laplace]{.idx} lần đầu viết ra năm 1775. Vịnh Maine, cùng với vịnh Fundy, có một chu kì dao động riêng của khối nước dài hơn \qty{12.42}{h} một chút. Chu kì M2 gần với nó hơn chu kì S2, nên vịnh đáp ứng với M2 mạnh hơn, như một dao động tử cưỡng bức đáp ứng gần cộng hưởng (Tập M2). Thủy triều cân bằng cho các lực và các chu kì. Độ cao và thời điểm của thủy triều ở một cảng cần đến động lực học của đại dương ở đó, và một phép khớp với bản ghi của một trạm đo.

::: check chk:tides
1. Vì sao mỗi ngày có hai lần nước lớn chứ không phải một?
2. Sao Hỏa không có mặt trăng lớn. Mặt trăng Phobos của nó có khối lượng $\qty{1.07e16}{kg}$ và quay quanh Sao Hỏa ở khoảng cách $\qty{9.38e6}{m}$ từ tâm, còn bán kính Sao Hỏa là $\qty{3.39e6}{m}$. Tìm gia tốc thủy triều của Phobos tại bề mặt Sao Hỏa, và so sánh nó với gia tốc thủy triều của Mặt Trăng tại Trái Đất.
3. Ở điểm cận địa, Mặt Trăng gần hơn khoảng cách trung bình của nó 6 phần trăm. Ở đó gia tốc thủy triều của nó lớn hơn bao nhiêu phần trăm?
4. Một bảng thủy triều của một cảng cho nước lớn lúc 10:00 một ngày. Bạn chờ nước lớn ngày hôm sau vào lúc nào?
:::

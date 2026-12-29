---
title: Ánh sáng bị uốn, và bước sang không thời gian cong
source: content/R1-special-relativity/12-towards-gravity/05-eqv-r2.md
source_hash: "d6ebad88"
translator: agent
reviewed_by: ""
---

@sec:eqv-principle đã thấy rằng ánh sáng đi qua một phòng thí nghiệm trên mặt đất bị uốn xuống \qty{4.9e-16}{m}. Mục này theo dõi độ uốn đó. Mục này tìm đường đi của một tia sáng trong tên lửa, mang quy tắc tới ánh sáng đi ngang qua Mặt Trời, và so kết quả với lần nhật thực năm 1919. Nguyên lí tương đương cho một nửa độ uốn đo được. Nửa còn lại, cùng với lực thủy triều của @sec:eqv-principle, dẫn tới ý tưởng về một không thời gian cong, chủ đề của R2.

## Ánh sáng đi ngang qua tên lửa

Một tia sáng đi ngang qua tên lửa giữ đường thẳng của nó trong một hệ quy chiếu quán tính, trong khi tên lửa tăng tốc bên dưới nó.

::: derivation der:eqv-light-bend (Đường đi của ánh sáng ngang qua tên lửa)
Cho tên lửa có gia tốc riêng $g$ và bề rộng $L$. Một ngọn đèn trên một vách phát một tia sáng sang vách bên kia, song song với sàn. Xét hệ quy chiếu quán tính $S$ mà tên lửa đứng yên trong đó vào lúc tia sáng rời đèn. Trong $S$, tia sáng chạy thẳng sang ngang với tốc độ $c$, và sau thời gian $t$ nó đi được quãng $x = ct$. Trong thời gian đó, sàn đã nâng lên $\tfrac{1}{2}gt^2$, vì trong $S$ tên lửa vẫn còn chậm. Vậy trong tên lửa, tia sáng thấp hơn đèn một đoạn $\tfrac{1}{2}gt^2$. Với $t = x/c$, độ hạ ở khoảng cách $x$ là

$$
y = \frac{g x^2}{2c^2} .
$$ {#eq:eqv-light-drop}

Đường đi là một parabol, đường đi của một quả bóng ném ngang với tốc độ $c$. Độ dốc của nó tại $x$ là $gx/c^2$. Ở vách bên kia, tia sáng chúc xuống một góc

$$
\alpha = \frac{gL}{c^2} .
$$ {#eq:eqv-light-tilt}
:::

Trong một tên lửa rộng \qty{3}{m} có gia tốc $g$, độ hạ là \qty{4.9e-16}{m}, và góc chúc là $3{,}3 \times 10^{-16}$ radian. Mỗi mét đường đi làm tia sáng quay đi $g/c^2 = 1{,}09 \times 10^{-16}$ radian. Một tia sáng cứ đi theo đường cong như thế sẽ chạy vòng quanh một đường tròn bán kính $c^2/g$, tức 0,97 năm ánh sáng. Đó là khoảng cách tới chân trời của @sec:eqv-acceleration. Theo nguyên lí tương đương, ánh sáng trong một phòng thí nghiệm trên Trái Đất cũng bị uốn như vậy, về phía sàn (@fig:eqv-light).

::: figure fig:eqv-light {fig=r1-12-light width=1}
Ánh sáng bị uốn, không theo tỉ lệ. (a) Trong một tên lửa có gia tốc riêng $g$ và bề rộng $L$, một tia sáng rời đèn theo phương ngang. Nó rơi xuống dưới đường nằm ngang vẽ nét đứt, theo một parabol. Nó gặp vách bên kia ở chỗ thấp hơn một đoạn $gL^2/(2c^2)$, chúc xuống một góc $\alpha = gL/c^2$. (b) Một tia sáng từ một ngôi sao ở rất xa đi ngang qua Mặt Trời, ở khoảng cách $b$ tới tâm của nó, và bị uốn về phía nó. Độ uốn $\theta$ là góc giữa đường chấm chấm, kéo dài hướng ban đầu của tia sáng, và tia sáng tới Trái Đất. Trái Đất thấy ngôi sao theo hướng của tia sáng tới, kéo dài ngược lại bằng đường nét đứt. Ngôi sao ở rất xa, nên ta thấy nó lệch đi đúng một góc $\theta$.
:::

## Ánh sáng đi ngang qua Mặt Trời

Gần một ngôi sao, lực hút thay đổi dọc theo tia sáng, cả về độ lớn lẫn hướng. Hãy chia đường đi thành những đoạn ngắn. Trên mỗi đoạn, một hệ quy chiếu rơi tự do là hệ quán tính, và @eq:eqv-light-tilt cho góc quay do phần lực hút vuông góc với tia sáng.

::: derivation der:eqv-sun-half (Độ uốn của ánh sáng đi ngang qua một ngôi sao, theo nguyên lí tương đương)
Cho tia sáng đi ngang qua một ngôi sao có khối lượng $M$, với khoảng cách gần nhất tới tâm của nó là $b$. Đặt trục $x$ dọc theo đường thẳng, với $x = 0$ tại điểm gần ngôi sao nhất. Tại $x$, ngôi sao ở khoảng cách $r = \sqrt{b^2 + x^2}$, và lực hút của nó lên mỗi kilôgam là $GM/r^2$. Phần lực hút vuông góc với tia sáng là $GMb/r^3$. Theo @eq:eqv-light-tilt, một đoạn $dx$ của đường đi làm tia sáng quay đi $GMb\,dx/(c^2 r^3)$. Độ uốn nhỏ, nên ta cộng các góc quay dọc theo đường thẳng:

$$
\theta = \frac{GMb}{c^2} \int_{-\infty}^{\infty} \frac{dx}{(b^2 + x^2)^{3/2}} .
$$

Tích phân bằng $x/(b^2\sqrt{b^2 + x^2})$ lấy giữa hai cận, tức bằng $2/b^2$. Vậy

$$
\theta = \frac{2GM}{c^2 b} .
$$ {#eq:eqv-sun-half}
:::

::: example ex:eqv-sun-light (Ánh sáng đi sát mép Mặt Trời)
*Bài toán.* Lấy $GM_\odot = \qty{1.327e20}{m^3/s^2}$ cho Mặt Trời và bán kính của nó $R_\odot = \qty{6.957e8}{m}$. (a) Theo @eq:eqv-sun-half, tìm độ uốn của một tia sáng đi sát mép Mặt Trời, theo radian và theo giây cung. (b) Tìm độ uốn của một tia sáng đi qua ở khoảng cách năm lần bán kính tới tâm.

*Lời giải.* (a) Với $b = R_\odot$,

$$
\theta = \frac{2 \times 1.327 \times 10^{20}}{(8.988 \times 10^{16}) \times (6.957 \times 10^8)} = 4.244 \times 10^{-6} .
$$

Độ uốn là $4{,}244 \times 10^{-6}$ radian. Một radian bằng \num{206265} giây cung, nên độ uốn là 0,875 giây cung.

(b) Độ uốn tỉ lệ với $1/b$. Ở khoảng cách năm lần bán kính, nó bằng $0{,}875/5 = 0{,}175$ giây cung.

*Kiểm tra.* Độ uốn là tỉ số $2GM/(c^2 b)$ của hai độ dài. Với Mặt Trời, $GM_\odot/c^2 = \qty{1476}{m}$, và $2 \times 1476/(6{,}957 \times 10^8) = 4{,}24 \times 10^{-6}$.
:::

Einstein tìm ra giá trị một nửa này năm 1911 [@will2014]. Năm 1915, thuyết tương đối rộng cho độ uốn gấp đôi, 1,75 giây cung ở mép Mặt Trời. Chỉ trong một lần nhật thực toàn phần mới thấy được các ngôi sao cạnh Mặt Trời. Ngày 29 tháng 5 năm 1919, hai đoàn thám hiểm của Anh chụp ảnh các ngôi sao quanh Mặt Trời bị che tối, ở Sobral tại Brazil và trên đảo Principe [@dyson1920]. Họ so vị trí của các ngôi sao với những tấm ảnh chụp cùng vùng trời vào ban đêm, vài tháng trước hoặc sau đó. Ống kính 4 inch ở Sobral cho 1,98 giây cung, với sai số xác suất 0,12. Các tấm ảnh ở Principe cho 1,61, với sai số xác suất 0,30. Giá trị của Sobral lớn hơn 0,88 tới chín lần sai số xác suất, và lớn hơn 1,75 hai lần sai số xác suất. Giá trị của Principe lớn hơn 0,88 tới 2,4 lần sai số xác suất, và nhỏ hơn 1,75 nửa lần sai số xác suất. Vậy các tấm ảnh của Sobral loại bỏ giá trị một nửa, còn các tấm ảnh của Principe nghiêng về giá trị đầy đủ nhưng chưa loại bỏ được giá trị một nửa. Will đánh giá độ chính xác của những kết quả đầu tiên này vào khoảng 30 phần trăm [@will2014]. Ngày nay, các kính thiên văn vô tuyến theo dõi những quasar có sóng đi gần Mặt Trời. Chúng tìm thấy độ uốn của thuyết tương đối rộng với độ chính xác khoảng 2 phần $10^4$. Chúng thấy độ uốn ấy cả ở góc $90°$ so với Mặt Trời, nơi nó vào khoảng 4 mili giây cung [@will2014].

## Vì sao chỉ một nửa {#sec:eqv-half}

Nguyên lí tương đương so một vùng nhỏ của mặt đất với một tên lửa. Nó đưa vào nhịp của các đồng hồ, như ở @sec:eqv-clocks, nhưng không nói gì về độ dài trên một vùng lớn. Thuyết tương đối rộng thấy rằng không gian gần Mặt Trời cũng cong, và độ cong ấy uốn ánh sáng thêm một lượng bằng chừng ấy nữa [@will2014]. Với một quả bóng chậm, độ cong của không gian chỉ thêm vào độ uốn một phần cỡ $v^2/c^2$, nên định luật của Newton là đủ. Ánh sáng đi với tốc độ $c$, và hai phần có vai trò ngang nhau. Một hạt đi với tốc độ $c$ và tuân theo cơ học Newton cũng cho giá trị một nửa (@exr:eqv-corpuscle). Vậy cả nguyên lí tương đương lẫn Newton đều không tìm ra độ uốn đo được.

## Lực thủy triều và không thời gian cong

Lực thủy triều của @sec:eqv-principle cho thấy còn thiếu điều gì. Hai quả bóng được thả cạnh nhau phía trên Trái Đất, mỗi quả rơi về phía tâm của nó, nên chúng tiến lại gần nhau khi rơi (@fig:eqv-geodesics). Hai quả bóng cách nhau \qty{1}{m}, rơi \qty{20}{m}, sẽ gần nhau hơn \qty{3.1}{\micro m} ở cuối (@exr:eqv-ball-pair). Trong hệ quy chiếu rơi cùng một quả, quả kia ban đầu đứng yên bên cạnh, và không có gì đẩy nó. Thế nhưng khoảng cách vẫn thu hẹp, và không hệ quy chiếu nào khử được điều này.

::: figure fig:eqv-geodesics {fig=r1-12-geodesics width=1}
Những đường đi xuất phát song song rồi gặp nhau, không theo tỉ lệ. (a) Hai quả bóng được thả từ trạng thái nghỉ, cạnh nhau, phía trên Trái Đất, vẽ nhỏ. Chúng rơi theo các đường nét đứt về tâm của nó. Các chấm đánh dấu những bước thời gian bằng nhau, và hai hàng chấm tiến lại gần nhau khi các quả bóng rơi. (b) Một mặt cầu nhìn từ hơi cao hơn xích đạo của nó. Hai người đi bộ xuất phát trên xích đạo và đi thẳng về hướng bắc. Đường đi của họ xuất phát song song, không ai rẽ, và họ gặp nhau ở cực.
:::

Một mặt cầu cũng làm như vậy với những đường đi xuất phát song song. Hai người đi bộ trên xích đạo đi thẳng về hướng bắc, mỗi người cứ đi thẳng phía trước, và không ai rẽ. Đường đi của họ xuất phát song song, vậy mà họ gặp nhau ở cực. Trên một tờ giấy phẳng, những đường thẳng xuất phát song song thì mãi song song. Trên mặt cầu thì không, và đó chính là ý nghĩa của việc một mặt bị cong. Trong một mảnh nhỏ, mặt cầu trông phẳng, và mỗi đường đi trông như một đường thẳng.

Einstein coi các quả bóng rơi giống như những người đi bộ ấy. Một hệ quy chiếu nhỏ rơi tự do là một mảnh phẳng của không thời gian. Trong đó thuyết tương đối hẹp nghiệm đúng, và các vật tự do chuyển động trên những đường vũ trụ thẳng. Các mảnh ghép lại thành một không thời gian cong duy nhất, và lực thủy triều đo độ cong của nó. Một vật tự do chuyển động trên đường vũ trụ thẳng nhất có thể. Hấp dẫn khi đó trở thành hình dạng của không thời gian chứ không còn là một lực.

Độ cong ở mặt đất rất nhỏ. Trên một mặt cầu bán kính $a$, khoảng cách $w$ giữa hai đường đi như thế thu hẹp theo $w_0\cos(s/a)$. Ở đây $s$ là quãng đường đã đi, còn $w_0$ là khoảng cách lúc xuất phát. Vậy khoảng cách tuân theo $d^2 w/ds^2 = -w/a^2$. Xét hai quả bóng cạnh nhau, cách nhau một khoảng nhỏ $w$, ở khoảng cách $r$ tới tâm. Mỗi quả bị kéo về phía tâm. Các phần lực hút hướng về phía nhau cho $d^2 w/dt^2 = -(GM_E/r^3)\,w$. Hãy tính thời gian bằng quãng đường $s = ct$ mà ánh sáng đi được, như trên một giản đồ không thời gian. Khi đó hai quy tắc khớp nhau với $a = c\sqrt{r^3/(GM_E)}$. Ở mặt đất $\sqrt{r^3/(GM_E)} = \qty{805}{s}$, nên $a = \qty{2.4e11}{m}$, tức 1,6 lần khoảng cách từ Trái Đất tới Mặt Trời.

Các đồng hồ của chương này cũng khớp với bức tranh ấy. Trong không thời gian phẳng, đường vũ trụ thẳng nối hai sự kiện có thời gian riêng dài nhất (@der:twn-longest). Trong không thời gian cong, quy tắc vẫn giữ nguyên: giữa hai sự kiện, đồng hồ rơi tự do đếm được nhiều thời gian hơn mọi đồng hồ đi theo một đường lân cận. Đồng hồ được ném lên trong @exr:eqv-thrown-clock nhanh hơn \qty{3.8e-16}{s} so với một đồng hồ giữ ở độ cao của cú ném. Nhịp của các đồng hồ ở hai độ cao (@sec:eqv-clocks) là bước đầu của hình dạng không thời gian gần Trái Đất. R2 tìm hình dạng ấy từ khối lượng của Trái Đất, và từ đó tìm lại định luật hấp dẫn của Newton ở tốc độ thấp.

::: check chk:eqv-r2
1. Một tia sáng đi ngang qua một tên lửa rộng \qty{30}{m}, có gia tốc riêng $g$. Ở vách bên kia, nó chúc xuống một góc bao nhiêu?
2. Theo @eq:eqv-sun-half, một tia sáng đi qua ở khoảng cách hai lần bán kính Mặt Trời tới tâm bị uốn bao nhiêu? Thuyết tương đối rộng cho bao nhiêu?
3. Một sao lùn trắng có khối lượng bằng Mặt Trời và bán kính bằng bán kính Trái Đất, \qty{6371}{km}. Theo @eq:eqv-sun-half, tìm độ uốn của một tia sáng đi sát nó, theo giây cung.
4. Vì sao không hệ quy chiếu nào khử được việc hai quả bóng rơi cạnh nhau tiến lại gần nhau?
:::

---
title: Chuyển động lăn
source: content/M1-mechanics/08-rotation/06-rolling.md
source_hash: "8bbc8957"
translator: agent:m1ch08
reviewed_by: ""
---

Một bánh xe, một quả cầu và một cái lon trên mặt dốc làm hai việc cùng lúc. Tâm của vật chuyển động dọc theo mặt đất, và vật quay quanh tâm. Trong mục này, hai chuyển động được gắn với nhau bằng một điều kiện: vật không trượt trên mặt đất. Với điều kiện này, ta có thể tìm tốc độ của một vật lăn, năng lượng trong chuyển động quay của nó, và thứ tự về đích trong cuộc đua của @fig:rolling-race-opening.

## Lăn không trượt

Một vật tròn bán kính $R$ lăn trên một mặt phẳng. Nếu điểm của vật chạm mặt phẳng không trượt trên mặt đó, thì sau một vòng quay, tâm tiến lên một đoạn bằng chu vi của vành, $2\pi R$. Trong một góc quay nhỏ $\mathrm{d}\theta$, tâm tiến lên $R\,\mathrm{d}\theta$.

::: definition def:rolling-without-slipping (Lăn không trượt)
**Lăn không trượt** là chuyển động của một vật trên một bề mặt, trong đó điểm của vật tiếp xúc với bề mặt đứng yên so với bề mặt tại mỗi thời điểm. Với một vật tròn bán kính $R$ trên một bề mặt cố định, tốc độ và gia tốc của tâm là
$$ v_\mathrm{cm} = \omega R , \qquad a_\mathrm{cm} = \alpha R . $$ {#eq:rolling-condition}
:::

@eq:rolling-condition trông giống @eq:v-omega-r, nhưng nó nói một điều khác. Trong @eq:v-omega-r, trục cố định và $v$ là tốc độ của một điểm trên vành. Ở đây trục chuyển động, và $v_\mathrm{cm}$ là tốc độ của trục. Một bánh xe quay tít trên mặt băng, hay một ô tô bị trượt khi bánh xe bị khóa, không tuân theo @eq:rolling-condition.

Vận tốc của mỗi điểm của một vật lăn là tổng của hai phần, như @fig:rolling-contact-point cho thấy. Phần thứ nhất là vận tốc $\mathbf{v}_\mathrm{cm}$ của tâm, như nhau cho mọi điểm. Phần thứ hai là vận tốc của chuyển động quay quanh tâm: độ lớn của nó là $\omega r'$ ở khoảng cách $r'$ đến tâm, và nó vuông góc với bán kính. Ở đáy của vật, hai phần ngược chiều nhau và triệt tiêu: $v_\mathrm{cm} - \omega R = 0$. Ở đỉnh, chúng cùng chiều, và tốc độ là $2v_\mathrm{cm}$. Đỉnh của bánh xe đạp chuyển động nhanh gấp đôi chiếc xe, vì thế trong một tấm ảnh, các nan hoa ở trên bị nhòe còn các nan hoa ở dưới thì rõ nét.

::: figure fig:rolling-contact-point {fig=m1-08-rolling-contact-point width=1 interactive=rolling-contact-point}
Vận tốc của bốn điểm trên vành một bánh xe đang lăn. (a) Chuyển động của tâm: mọi điểm chuyển động với $\mathbf{v}_\mathrm{cm}$. (b) Chuyển động quay quanh tâm: mỗi điểm của vành chuyển động với tốc độ $\omega R = v_\mathrm{cm}$ dọc theo vành. (c) Tổng: điểm tiếp xúc P đứng yên, đỉnh chuyển động với tốc độ $2v_\mathrm{cm}$, và mỗi vận tốc vuông góc với đường nối từ P.
:::

Có một cách ngắn hơn để thấy cùng kết quả. Tại mỗi thời điểm, vật quay quanh điểm tiếp xúc P với vận tốc góc $\omega$. Mỗi điểm chuyển động vuông góc với đường nối từ P, với tốc độ bằng $\omega$ nhân với khoảng cách của nó đến P. Điểm P thay đổi từ thời điểm này sang thời điểm khác, nhưng tại mỗi thời điểm nó đứng yên.

Một điểm trên vành vạch ra một đường cong gọi là đường cycloid, như trong @fig:cycloid. Gọi $\phi = \omega t$ là góc mà bánh xe đã quay kể từ lúc điểm đó ở dưới cùng. Khi đó tâm ở $x = R\phi$, và điểm đó ở
$$ x = R(\phi - \sin\phi) , \qquad y = R(1 - \cos\phi) . $$
Ở dưới cùng, điểm đó dừng lại trong một khoảnh khắc, rồi rời mặt đất theo phương thẳng đứng. Nó không lúc nào trượt dọc theo mặt đất.

::: figure fig:cycloid {fig=m1-08-cycloid width=1}
Quỹ đạo của một điểm trên vành một bánh xe đang lăn, một đường cycloid. Bánh xe được vẽ ở năm vị trí trong một vòng quay, với điểm đó được đánh dấu. Điểm đó dừng lại mỗi lần chạm đất và rời mặt đất theo phương thẳng đứng. Điểm cao nhất của quỹ đạo ở độ cao $2R$.
:::

## Động năng của một vật lăn

Tại mỗi thời điểm, vật quay quanh điểm tiếp xúc P, nên động năng của nó là $K = \tfrac12 I_P\omega^2$, với mômen quán tính $I_P$ đối với trục đi qua P. Trục đi qua P song song với trục đi qua khối tâm, ở khoảng cách $R$. Theo định lí trục song song, @thm:parallel-axis, $I_P = I_\mathrm{cm} + MR^2$. Vậy
$$ K = \tfrac12(I_\mathrm{cm} + MR^2)\omega^2 = \tfrac12 Mv_\mathrm{cm}^2 + \tfrac12 I_\mathrm{cm}\omega^2 , $$ {#eq:rolling-energy}
với $\omega R = v_\mathrm{cm}$. Động năng của một vật lăn bằng năng lượng của chuyển động của tâm cộng với năng lượng của chuyển động quay quanh tâm. @sec:translation-and-rotation cho thấy cách tách này đúng với mọi chuyển động của một vật rắn, không chỉ với chuyển động lăn.

Với $\omega = v_\mathrm{cm}/R$, năng lượng là
$$ K = \tfrac12 Mv_\mathrm{cm}^2\left(1 + \frac{I_\mathrm{cm}}{MR^2}\right) . $$
Tỉ số $I_\mathrm{cm}/MR^2$ chỉ phụ thuộc vào hình dạng của vật, không phụ thuộc vào khối lượng hay kích thước của nó. Tỉ số này bằng $\tfrac25$ với một quả cầu đặc, $\tfrac12$ với một hình trụ đặc và 1 với một vành mỏng. Phần năng lượng trong chuyển động quay là $(I_\mathrm{cm}/MR^2)/(1 + I_\mathrm{cm}/MR^2)$: $\tfrac27$ với quả cầu và $\tfrac12$ với vành. @fig:rolling-energy-split cho thấy cách chia năng lượng của bốn vật trong cuộc đua mở đầu.

::: figure fig:rolling-energy-split {fig=m1-08-rolling-energy-split width=1}
Động năng của bốn vật đua ở cuối tấm ván, chia thành năng lượng của chuyển động của tâm (màu đậm) và năng lượng của chuyển động quay (màu nhạt). Cả bốn vật có cùng tổng năng lượng trên một đơn vị khối lượng, $gh$. Chuyển động quay chiếm 9 phần trăm ở lon đầy, 29 phần trăm ở quả cầu, 47 phần trăm ở lon rỗng và 50 phần trăm ở vành.
:::

## Lăn xuống dốc

Một vật lăn không trượt từ trạng thái nghỉ xuống một mặt dốc nghiêng góc $\theta$. Ba lực tác dụng lên nó: trọng lực $M\mathbf{g}$, phản lực pháp tuyến $\mathbf{F}_N$ và lực ma sát $\mathbf{F}_f$ của mặt dốc, như @fig:rolling-slope-fbd cho thấy. Phản lực pháp tuyến và lực ma sát đặt tại điểm tiếp xúc. Điểm này không chuyển động trong lúc lực tác dụng lên nó, nên không lực nào trong hai lực đó sinh công lên vật. Chỉ trọng lực sinh công. Vật là vật rắn, nên cơ năng không đổi.

::: figure fig:rolling-slope-fbd {fig=m1-08-rolling-slope-fbd width=0.8}
Một vật lăn xuống một mặt dốc nghiêng góc $\theta$, với ba lực tác dụng lên nó. Trọng lực $M\mathbf{g}$ đặt tại tâm. Phản lực pháp tuyến $\mathbf{F}_N$ và lực ma sát $\mathbf{F}_f$ hướng lên dốc đặt tại điểm tiếp xúc P. Lực ma sát có mômen đối với tâm, và mômen này làm vật quay nhanh dần.
:::

::: derivation der:rolling-acceleration (Gia tốc của một vật lăn trên mặt dốc)
Vật bắt đầu từ trạng thái nghỉ và lăn được quãng đường $s$ dọc theo mặt dốc, nên tâm của nó hạ xuống một độ cao $h = s\sin\theta$. Trọng lực sinh công $Mgh$, và với @eq:rolling-energy
$$ Mgs\sin\theta = \tfrac12 Mv_\mathrm{cm}^2\left(1 + \frac{I_\mathrm{cm}}{MR^2}\right) . $$
Lấy đạo hàm theo thời gian. Ở vế trái, $\mathrm{d}s/\mathrm{d}t = v_\mathrm{cm}$. Ở vế phải, $\mathrm{d}(v_\mathrm{cm}^2)/\mathrm{d}t = 2v_\mathrm{cm}a_\mathrm{cm}$. Chia cho $Mv_\mathrm{cm}$:
$$ a_\mathrm{cm} = \frac{g\sin\theta}{1 + I_\mathrm{cm}/MR^2} . $$ {#eq:rolling-acceleration}
:::

::: lean der:rolling-acceleration
Lean kiểm tra phép suy luận này từ năng lượng tại mỗi thời điểm. Vật có khối lượng $M > 0$, bán kính $R \neq 0$ và mômen quán tính $I_\mathrm{cm} \ge 0$. Quãng đường $s$, tốc độ $v_\mathrm{cm}$ và gia tốc $a_\mathrm{cm}$ của tâm vật là của cùng một chuyển động dọc theo mặt dốc. Lean giả thiết rằng $Mgs\sin\theta = \tfrac12 Mv_\mathrm{cm}^2 + \tfrac12 I_\mathrm{cm}(v_\mathrm{cm}/R)^2$ tại mỗi thời điểm. Lean chứng minh rằng @eq:rolling-acceleration đúng tại mỗi thời điểm có $v_\mathrm{cm} \neq 0$. Đây là điều kiện của bước chia cho $Mv_\mathrm{cm}$ ở trên.
:::

Gia tốc không đổi, và nó nhỏ hơn gia tốc $g\sin\theta$ của một khối trượt không ma sát. Khối lượng và bán kính không có mặt trong kết quả. Chỉ hình dạng có ảnh hưởng, qua tỉ số $I_\mathrm{cm}/MR^2$. Một vật có khối lượng tập trung gần trục lăn nhanh, và một vật có khối lượng ở vành lăn chậm, như @fig:rolling-a-vs-shape cho thấy. Trong mọi vật tròn, vành mỏng là chậm nhất, với $a = \tfrac12 g\sin\theta$. Một quả cầu đặc bằng chì và một quả cầu đặc bằng gỗ đến chân dốc cùng lúc, và một vành lớn với một vành nhỏ cũng vậy.

::: figure fig:rolling-a-vs-shape {fig=m1-08-rolling-a-vs-shape width=1 interactive=rolling-a-vs-shape}
Gia tốc của một vật lăn xuống dốc, tính theo phần của $g\sin\theta$, theo tỉ số $I_\mathrm{cm}/MR^2$ của hình dạng. Bốn vật đua của phần mở đầu nằm trên đường cong. Một khối trượt không ma sát nằm ở đầu bên trái, tại 1.
:::

Đây là lời giải cho câu hỏi mở đầu. Lon đầy thắng vì súp trong lon không quay cùng lon. Súp là chất lỏng, và thành lon trượt qua nó với ma sát nhỏ. Trong thời gian ngắn của cuộc đua, thành lon không làm súp quay được, nên súp đi xuống dốc mà không quay, giống như một khối trượt không ma sát. Chỉ phần thép của lon quay. Với một lon $\qty{0.45}{kg}$ có $\qty{0.05}{kg}$ thép, $I_\mathrm{cm}/MR^2$ chỉ khoảng 0,10, nhỏ hơn của quả cầu. Lon rỗng toàn là thép, và phần lớn thép nằm ở thành lon, ở bán kính $R$: tỉ số của nó khoảng 0,87, gần với tỉ số của một vành. Một lon súp đông đá quay như một vật duy nhất, gần như một hình trụ đặc với tỉ số 0,5, và nó về đích sau quả cầu.

::: example ex:ball-ring-race (Một quả cầu và một vành trên tấm ván)
Một quả cầu đặc và một vành mỏng lăn từ trạng thái nghỉ xuống một tấm ván dài $L = \qty{1.0}{m}$, nghiêng góc $\theta = \qty{10}{°}$ so với phương ngang, như trong @fig:predict-ball-ring. Tìm thời gian mỗi vật cần và tốc độ của nó ở cuối ván. So sánh với một khối trượt không ma sát.

*Lời giải.* Ở đây $g\sin\theta = \const{g} \times \sin\qty{10}{°} = \qty{1.70}{m/s^2}$. Với @eq:rolling-acceleration, quả cầu có $a = \const{g}\sin\qty{10}{°}/1{,}4 = \qty{1.22}{m/s^2}$, và vành có $a = \const{g}\sin\qty{10}{°}/2 = \qty{0.852}{m/s^2}$. Từ trạng thái nghỉ, $L = \tfrac12 at^2$, nên $t = \sqrt{2L/a}$:
$$ t_\text{ball} = \sqrt{\frac{2 \times \qty{1.0}{m}}{\qty{1.217}{m/s^2}}} = \qty{1.28}{s} , \qquad t_\text{ring} = \sqrt{\frac{2 \times \qty{1.0}{m}}{\qty{0.852}{m/s^2}}} = \qty{1.53}{s} . $$
Tốc độ ở cuối ván là $v = at$: $\qty{1.56}{m/s}$ với quả cầu và $\qty{1.31}{m/s}$ với vành. Khối trượt có toàn bộ gia tốc $\qty{1.70}{m/s^2}$ đã tìm ở trên, nên $t = \qty{1.08}{s}$ và $v = \qty{1.85}{m/s}$.

*Kiểm tra.* Câu trả lời cho câu hỏi dự đoán ở phần mở đầu: quả cầu thắng một phần tư giây, dù hai vật làm bằng vật liệu gì. Bình phương các tốc độ tỉ lệ $2 : 1{,}4 : 1$ với khối trượt, quả cầu và vành, tức là tỉ lệ nghịch với $1 + I_\mathrm{cm}/MR^2$. Vành có năng lượng trong chuyển động quay bằng năng lượng trong chuyển động của tâm, nên tâm của nó chuyển động chậm nhất.
:::

## Lực ma sát mà chuyển động lăn cần

Cái gì làm vật quay nhanh dần khi lăn xuống? Trọng lực đặt tại tâm và không có mômen đối với tâm. Phản lực pháp tuyến hướng vào tâm, nên nó cũng không có mômen đối với tâm. Lực ma sát là lực duy nhất có mômen đối với tâm, nên một vật trên mặt dốc không ma sát không thể bắt đầu quay. Lực ma sát phải hướng lên dốc, để mômen của nó làm vật quay nhanh dần.

Định luật II dọc theo mặt dốc, @eq:cm-motion, cho $Mg\sin\theta - F_f = Ma_\mathrm{cm}$. Với @eq:rolling-acceleration,
$$ F_f = Mg\sin\theta - Ma_\mathrm{cm} = \frac{I_\mathrm{cm}/MR^2}{1 + I_\mathrm{cm}/MR^2}\,Mg\sin\theta . $$ {#eq:rolling-friction}
Với quả cầu, lực ma sát bằng $\tfrac27$ thành phần của trọng lực dọc theo mặt dốc, và với vành nó bằng $\tfrac12$. Mômen của lực ma sát đối với tâm là $F_fR = I_\mathrm{cm}a_\mathrm{cm}/R = I_\mathrm{cm}\alpha$. Đây là định luật quay $\tau = I\alpha$ đối với khối tâm, mà @sec:translation-and-rotation suy ra cho một vật có tâm chuyển động.

Lực ma sát này là lực ma sát nghỉ, vì điểm tiếp xúc không trượt. Lực ma sát nghỉ lớn nhất bằng $\mu_sF_N = \mu_sMg\cos\theta$, theo @eq:static-friction. Vậy vật chỉ lăn không trượt nếu $F_f \le \mu_sMg\cos\theta$, tức là nếu
$$ \tan\theta \le \mu_s\,\frac{1 + I_\mathrm{cm}/MR^2}{I_\mathrm{cm}/MR^2} . $$ {#eq:rolling-limit}
Trên một mặt dốc hơn, vật vừa trượt vừa quay. Trên cùng một mặt dốc, vành cần lực ma sát lớn hơn quả cầu. Trên một tấm ván nghiêng $\qty{10}{°}$, quả cầu cần $\mu_s \ge 0{,}050$ và vành cần $\mu_s \ge 0{,}088$. Gỗ, cao su và thép dễ dàng đáp ứng điều đó. Trên mặt băng, một quả cầu trên dốc đứng sẽ trượt.

Lực ma sát nghỉ không sinh công lên vật lăn, vì điểm đặt của nó không chuyển động. Nó không lấy đi năng lượng nào. Nó chỉ chuyển năng lượng từ chuyển động của tâm sang chuyển động quay: nó làm tâm chậm lại và làm vật quay nhanh lên, với cùng một lượng năng lượng. Vì thế phương pháp năng lượng của @der:rolling-acceleration cho kết quả đúng.

Các vật thật mất một ít năng lượng khi lăn. Vật và bề mặt bị biến dạng một chút ở chỗ tiếp xúc, và sự biến dạng này tiêu tốn một ít năng lượng. Sự mất mát này gọi là lực cản lăn. Với các vật cứng trên một tấm ván cứng, nó nhỏ, và @lab:rolling-race thấy rằng nó làm mỗi thời gian dài thêm 1 đến 3 phần trăm.

::: check chk:rolling
1. Một ô tô chạy với tốc độ $\qty{20}{m/s}$. Đỉnh của lốp xe chuyển động nhanh bao nhiêu so với mặt đường? Còn đáy của lốp?
2. Một bánh xe bán kính $\qty{0.30}{m}$ lăn không trượt với tốc độ $\qty{6.0}{m/s}$. Tìm vận tốc góc của nó.
3. Phần nào của động năng của một hình trụ đặc đang lăn nằm trong chuyển động quay của nó?
4. Một hình trụ đặc và một ống mỏng cùng khối lượng và bán kính lăn từ trạng thái nghỉ xuống cùng một mặt dốc. Vật nào đến trước? Tỉ số các gia tốc của chúng bằng bao nhiêu?
5. Một quả cầu lăn không trượt xuống một mặt dốc. Lực ma sát của mặt dốc có sinh công lên quả cầu không? Lực ma sát hướng theo chiều nào?
:::

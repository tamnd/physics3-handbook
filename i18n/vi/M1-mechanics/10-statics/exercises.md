---
title: Bài tập
source: content/M1-mechanics/10-statics/exercises.md
source_hash: "b40676b8"
translator: agent:m1ch10
reviewed_by: ""
---

Lấy $g = \qty{9.81}{m/s^2}$. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Vẽ giản đồ lực cho mỗi bài trước khi viết phương trình.

## Cân bằng và trọng tâm

::: exercise exr:seesaw {level=1 kind=computation}
Một cái bập bênh là một tấm ván đồng chất dài $\qty{3.0}{m}$, nặng $\qty{10}{kg}$, có trục quay ở giữa, như @fig:exr-seesaw cho thấy. Một em bé $\qty{30}{kg}$ ngồi ở một đầu. (a) Một em bé $\qty{32}{kg}$ phải ngồi ở đâu để bập bênh cân bằng? (b) Trục quay cho một lực bằng bao nhiêu?
:::

::: figure fig:exr-seesaw {fig=m1-10-exr-seesaw width=1}
Một cái bập bênh với một em bé $\qty{30}{kg}$ ở đầu trái và một em bé $\qty{32}{kg}$ ở khoảng cách chưa biết $x$ tính từ trục quay (@exr:seesaw).
:::

::: exercise exr:door-hinges {level=1 kind=computation}
Một cánh cửa $\qty{24}{kg}$ rộng $\qty{0.90}{m}$. Cửa treo trên hai bản lề ở một bên, cách nhau $\qty{1.60}{m}$, như @fig:exr-door-hinges cho thấy. Trọng tâm của cửa ở tâm cửa. (a) Tìm lực nằm ngang của mỗi bản lề tác dụng lên cửa. Bản lề nào kéo và bản lề nào đẩy? (b) Bạn có tìm được lực thẳng đứng của mỗi bản lề không? Bạn cần giả thiết điều gì?
:::

::: figure fig:exr-door-hinges {fig=m1-10-exr-door-hinges width=1}
Một cánh cửa trên hai bản lề, 1 và 2, nhìn từ phía trước, với trọng lượng đặt tại tâm cửa (@exr:door-hinges).
:::

::: exercise exr:l-bracket {level=1 kind=computation}
Một giá đỡ được cắt từ một tấm thép đồng chất theo hình chữ L, như @fig:exr-l-bracket cho thấy. Mỗi cánh dài $\qty{40}{cm}$ đo ở mép ngoài và rộng $\qty{10}{cm}$. (a) Tìm trọng tâm của giá đỡ. (b) Trọng tâm có nằm trên phần thép không? (c) Bạn treo giá đỡ vào một đinh ghim tại góc ngoài của nó. Dây dọi rủ xuống dọc theo đường nào?
:::

::: figure fig:exr-l-bracket {fig=m1-10-exr-l-bracket width=1}
Một giá đỡ hình chữ L bằng thép tấm, có các cánh dài $\qty{40}{cm}$ và rộng $\qty{10}{cm}$, được chia thành hai hình chữ nhật (@exr:l-bracket).
:::

::: exercise exr:stool {level=2 kind=computation}
Một cái ghế đẩu ba chân có các chân đặt tại các điểm $(0;\ 0)$, $(0{,}60;\ 0)$ và $(0{,}30;\ 0{,}52)$, tính bằng mét, trên mặt sàn, như @fig:exr-stool cho thấy. Một người $\qty{70}{kg}$ ngồi trên ghế với trọng tâm ở phía trên điểm $(0{,}30;\ 0{,}20)$. Bỏ qua khối lượng của ghế. Tìm lực của sàn tác dụng lên mỗi chân. Vì sao ở đây bạn tìm được cả ba lực, nhưng với một cái ghế bốn chân thì không?
:::

::: figure fig:exr-stool {fig=m1-10-exr-stool width=1}
Một cái ghế đẩu ba chân nhìn từ trên xuống, với các chân ở ba đỉnh của một tam giác và điểm nằm dưới trọng tâm của người (@exr:stool).
:::

## Đòn bẩy, dầm và khung

::: exercise exr:sign-strut {level=2 kind=computation}
Một thanh chống đồng chất dài $\qty{1.25}{m}$, nặng $\qty{4.0}{kg}$, đứng trên một bản lề ở chân một bức tường. Đầu trên của thanh cách tường $\qty{1.00}{m}$ và cao hơn bản lề $\qty{0.75}{m}$. Một sợi cáp nằm ngang nối đầu trên với tường giữ thanh, và một tấm biển $\qty{15}{kg}$ treo ở đầu trên, như @fig:exr-sign-strut cho thấy. Tìm lực căng của sợi cáp, và độ lớn và hướng của lực do bản lề tác dụng.
:::

::: figure fig:exr-sign-strut {fig=m1-10-exr-sign-strut width=1}
(a) Một tấm biển treo ở đầu trên của một thanh chống gắn bản lề, với một sợi cáp nằm ngang nối với tường. (b) Giản đồ lực của thanh chống (@exr:sign-strut).
:::

::: exercise exr:tower-crane {level=2 kind=context}
Một cần trục tháp có một đối trọng $\qty{15}{t}$ đặt cách tháp $\qty{10}{m}$ ở một bên, và một cánh tay cần $\qty{5.0}{t}$ có trọng tâm cách tháp $\qty{18}{m}$ ở bên kia, như @fig:exr-tower-crane cho thấy. (a) Tìm mômen lực của hai trọng lượng này đối với trục của tháp khi không có tải. Mômen lực đó có xu hướng làm tháp quay theo chiều nào? (b) Nhà thiết kế không cho phép mômen lực khi có tải lớn hơn mômen lực khi không có tải, theo chiều ngược lại. Tải lớn nhất ở cách tháp $\qty{40}{m}$ là bao nhiêu? Ở $\qty{20}{m}$ thì sao? (c) Vì sao trong cabin cần trục có cả một bảng tải trọng, chứ không phải một giá trị tải lớn nhất duy nhất?
:::

::: figure fig:exr-tower-crane {fig=m1-10-exr-tower-crane width=1}
Một cần trục tháp với đối trọng, trọng tâm của cánh tay cần và một tải trên móc ở khoảng cách $d$ (@exr:tower-crane).
:::

::: exercise exr:knee-squat {level=2 kind=estimation}
Bạn đứng trên một chân ở tư thế nửa ngồi xổm. Trọng lượng của bạn, ứng với $\qty{70}{kg}$, tác dụng trên một đường ở phía sau đầu gối khoảng $\qty{11}{cm}$. Gân bánh chè, ở dưới xương bánh chè, có cánh tay đòn khoảng $\qty{5}{cm}$ đối với đầu gối. Bỏ qua trọng lượng của cẳng chân. Ước lượng lực căng trong gân, tính bằng niutơn và theo bội số của trọng lượng của bạn. Vì sao ngồi xổm sâu với một thanh tạ nặng lại có hại cho đầu gối?
:::

::: exercise exr:plank-roof {level=2 kind=context}
Một người thợ sơn muốn đứng ở đầu ngoài của một tấm ván đồng chất dài $\qty{2.0}{m}$, nặng $\qty{10}{kg}$, nhô ra khỏi mép của một mái bằng. Tấm ván để rời: không có đinh hay vật nặng nào giữ nó. Người thợ sơn có khối lượng $\qty{70}{kg}$. (a) Tấm ván có thể nhô ra khỏi mép mái bao xa? (b) Bạn khuyên người thợ sơn điều gì?
:::

## Thang, sự lật và tính bền của cân bằng

::: exercise exr:fridge-tilt {level=1 kind=computation}
Một tủ lạnh đầy đồ có chiều sâu $\qty{0.70}{m}$ và chiều cao $\qty{1.80}{m}$, có trọng tâm ở tâm của nó. Bạn nghiêng nó ra sau lên cạnh sau để đặt một xe đẩy xuống dưới. (a) Ở góc nghiêng nào thì nó lật ra sau? (b) Góc đó có thay đổi không nếu bạn lấy thức ăn ra, để khối lượng giảm nhưng trọng tâm vẫn ở tâm? (c) Động cơ ở đáy làm trọng tâm thấp hơn tâm. Điều này làm góc lật lớn hơn hay nhỏ hơn?
:::

::: exercise exr:ladder-person {level=2 kind=computation}
Một cái thang đồng chất dài $\qty{5.0}{m}$, nặng $\qty{15}{kg}$, dựa vào một bức tường nhẵn và hợp với sàn góc $65^\circ$. Một người $\qty{75}{kg}$ đứng trên thang, cách chân thang $\qty{3.0}{m}$, như @fig:exr-ladder-person cho thấy. (a) Tìm phản lực pháp tuyến của tường, phản lực pháp tuyến của sàn và lực ma sát của sàn. (b) Hệ số ma sát nghỉ nhỏ nhất ở sàn để thang đứng yên là bao nhiêu?
:::

::: figure fig:exr-ladder-person {fig=m1-10-exr-ladder-person width=1}
Một cái thang dài $\qty{5.0}{m}$ hợp với sàn góc $65^\circ$, dựa vào một bức tường nhẵn, với một người cách chân thang $\qty{3.0}{m}$ (@exr:ladder-person).
:::

::: exercise exr:crate-tip-or-slide {level=2 kind=computation}
Một cái thùng rộng $\qty{0.60}{m}$ và cao $\qty{1.20}{m}$, có trọng tâm ở tâm của nó, đứng trên một mặt dốc. Bạn nâng từ từ một đầu của mặt dốc lên, như @fig:exr-crate-slope cho thấy. (a) Chứng tỏ rằng thùng lật quanh cạnh dưới của nó khi góc $\alpha$ của mặt dốc đạt đến góc lật của @eq:tipping-angle. (b) Hệ số ma sát nghỉ là $0{,}40$. Thùng trượt trước hay lật trước, và ở góc nào? (c) Trả lời câu (b) cho một tấm thảm cao su với $\mu_s = 0{,}60$.
:::

::: figure fig:exr-crate-slope {fig=m1-10-exr-crate-slope width=1}
Một cái thùng rộng $\qty{0.60}{m}$ và cao $\qty{1.20}{m}$ trên một mặt dốc nghiêng góc $\alpha$, với trọng lượng của nó, phản lực pháp tuyến và lực ma sát của mặt dốc (@exr:crate-tip-or-slide).
:::

::: exercise exr:slip-formula {level=2 kind=derivation}
Một cái thang nhôm có chân nặng, nên trọng tâm của nó nằm ở phần $c$ của chiều dài tính từ chân thang, chứ không ở điểm giữa. (a) Làm lại @der:ladder-slip và chứng tỏ rằng thang trượt khi góc nhỏ hơn góc có
$$ \tan\theta_\text{min} = \frac{c\,(1 + \mu_w\mu_f)}{\mu_f} - \mu_w . $$
Kiểm tra rằng công thức này cho @eq:ladder-slip khi $c = \tfrac12$. (b) Với $c = 0{,}45$, $\mu_f = 0{,}40$ và một bức tường nhẵn, tìm góc trượt và so sánh với thang đồng chất của @ex:ladder-slip.
:::

::: exercise exr:climber-safe-angle {level=2 kind=computation}
Lấy thang và người thợ sơn của @ex:ladder-climber: $m = \qty{12}{kg}$, $M = \qty{80}{kg}$, $\mu_f = 0{,}30$ và một bức tường nhẵn. (a) Dùng @eq:ladder-climber để tìm vị trí cao nhất $s_\text{max}$ mà người thợ sơn có thể lên tới, theo $\theta$. (b) Lập bảng giá trị $s_\text{max}$ cho $\theta = 60^\circ$, $65^\circ$, $70^\circ$, $75^\circ$ và $80^\circ$. (c) Góc nhỏ nhất để người thợ sơn có thể lên tới đỉnh thang là bao nhiêu? Quy tắc bốn trên một có an toàn trên sàn này không?
:::

::: exercise exr:lab-ladder {level=2 kind=data}
Trong bản ghi mô phỏng của @lab:ladder-slip, thanh gỗ có chân đặt trên giấy và đầu trên tựa vào hộp đã trượt ở góc $50{,}9^\circ \pm 0{,}5^\circ$. Đầu trên có $\mu_w = 0{,}30$. (a) Giải @eq:ladder-slip theo $\mu_f$ và tìm hệ số ở chân mà góc trượt này cho. (b) So sánh nó với giá trị $0{,}35 \pm 0{,}01$ đo bằng cách nghiêng tấm ván. Sự chênh lệch gợi ý điều gì về lực ma sát ở đầu thanh? (c) Một thanh có hệ số ở chân như câu (a) sẽ trượt ở góc nào khi tựa vào một bức tường nhẵn?
:::

::: exercise exr:pisa-lead {level=2 kind=data}
Dùng các giá trị của bộ dữ liệu `pisa-tower` trong @lab:leaning-tower. (a) Năm 1993 các kĩ sư đặt $\qty{600}{t}$ chì lên phía bắc của móng, và bài báo nói rằng việc này làm giảm mômen lật khoảng 10 phần trăm. Khối chì nằm cách tâm của đáy bao xa về phía bắc? (b) Đến năm 2008 độ nghiêng đã giảm $1948$ giây cung. Trọng tâm đã dịch về phía bắc bao xa, và mômen của trọng lượng đối với tâm của đáy đã giảm bao nhiêu phần? (c) Trước khi có các công trình, độ nghiêng tăng khoảng $6$ giây cung mỗi năm. Các công trình đã xóa đi bao nhiêu năm tăng nghiêng như vậy?
:::

::: exercise exr:ladder-both-ends {level=3 kind=derivation}
Một cái thang khối lượng $m$, có trọng tâm ở điểm giữa, mang một người khối lượng $M$ ở phần $s$ của chiều dài tính từ chân thang. Sàn có hệ số $\mu_f$ và tường có hệ số $\mu_w$. (a) Chứng tỏ rằng thang trượt khi góc nhỏ hơn góc có
$$ \tan\theta_\text{min} = \frac{(\tfrac12 m + sM)(1 + \mu_w\mu_f)}{(m + M)\,\mu_f} - \mu_w . $$
(b) Với người thợ sơn của @ex:ladder-climber ở đỉnh thang, $s = 1$, tìm góc an toàn nhỏ nhất khi $\mu_w = 0{,}20$ và khi tường nhẵn. (c) Giải thích vì sao lực ma sát của tường làm thay đổi đáp số rất ít.
:::

::: exercise exr:pisa-pressure {level=3 kind=data}
Trọng lượng của tháp Pisa tác dụng ở phía nam của tâm đáy tháp, nên áp suất dưới móng vành khuyên lớn hơn ở mép phía nam. Mô hình hóa móng như một vành khuyên cứng có đường kính ngoài $D = \qty{19.60}{m}$ và đường kính trong $d = \qty{4.5}{m}$, và giả sử áp suất tăng tuyến tính từ bắc xuống nam, $p(x) = p_0 + kx$, với $x$ đo về phía nam tính từ tâm. (a) Dùng phương trình lực để tìm $p_0$ từ trọng lượng $W = \qty{142}{MN}$. (b) Dùng phương trình mômen lực đối với tâm, với mômen $\qty{327}{MN m}$, để tìm $k$. Với vành khuyên, $\int x^2\,\mathrm{d}A = \tfrac{\pi}{64}(D^4 - d^4)$. (c) Tìm áp suất ở mép phía nam và mép phía bắc và so sánh chúng với các giá trị mà bài báo đưa ra, khoảng $\qty{1000}{kPa}$ và gần bằng không.
:::

::: exercise exr:cube-on-cylinder {level=3 kind=derivation}
Một khối lập phương cạnh $a$ nằm trên đỉnh của một hình trụ nằm ngang cố định bán kính $R$, với tâm của mặt dưới nằm trên đỉnh hình trụ, như @fig:exr-cube-cylinder cho thấy. Ma sát lớn, nên khối lập phương lăn trên hình trụ mà không trượt khi bạn nghiêng nó. (a) Chứng tỏ rằng khi khối lập phương đã quay một góc $\phi$, độ cao của tâm nó so với trục hình trụ là
$$ y(\phi) = \left(R + \frac{a}{2}\right)\cos\phi + R\phi\sin\phi . $$
(b) Dùng @def:stability-of-equilibrium để chứng tỏ rằng cân bằng chỉ bền khi $a < 2R$. (c) Một con xúc xắc cạnh $\qty{2}{cm}$ có thể nằm cân bằng bền trên một cây bút chì tròn đường kính $\qty{8}{mm}$ không? Trên một cái hộp thiếc đường kính $\qty{7}{cm}$ thì sao?
:::

::: figure fig:exr-cube-cylinder {fig=m1-10-exr-cube-cylinder width=1}
Một khối lập phương cạnh $a$ trên một hình trụ cố định bán kính $R$. (a) Ở trạng thái nghỉ, với tâm nằm ngay trên trục. (b) Đã quay một góc $\phi$. Khối lập phương lăn không trượt, nên điểm tiếp xúc mới cách điểm cũ một cung $R\phi$ dọc theo hình trụ. Nó cách tâm của mặt dưới cũng một khoảng như vậy (@exr:cube-on-cylinder).
:::

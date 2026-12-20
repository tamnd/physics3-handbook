---
title: Cái thang và ma sát
source: content/M1-mechanics/10-statics/04-ladder.md
source_hash: "c0f01587"
translator: agent:m1ch10
reviewed_by: ""
---

Cái thước ở @fig:opening-ladder-angles và một cái thang dựa vào tường có cùng một vật lí. Bây giờ ma sát đi vào các phương trình cân bằng, và ma sát không phải là một lực cố định: nó nhận mọi giá trị cho đến giới hạn $\mu_s F_N$ của nó, như trong @mod:dry-friction. Vì vậy câu hỏi thay đổi. Bạn không hỏi lực ma sát bằng bao nhiêu. Bạn hỏi cái thang cần bao nhiêu ma sát để đứng yên, và sàn và tường có cho được chừng đó hay không.

## Góc trượt của một cái thang

Một cái thang đồng chất có chiều dài $\ell$ và khối lượng $m$ dựa nghiêng một góc $\theta$ so với sàn, như @fig:ladder-fbd cho thấy. Năm lực tác dụng lên nó. Trọng lượng $mg$ đặt tại điểm giữa. Ở chân thang, sàn cho phản lực pháp tuyến $F_N$ hướng lên và lực ma sát $F_f$ hướng về phía tường. Ở đầu thang, tường cho phản lực pháp tuyến $F_w$ hướng ra xa tường và lực ma sát $F_{f,w}$ hướng lên dọc theo tường. Khi cái thang bắt đầu trượt, chân thang đi ra xa tường và đầu thang đi xuống. Cái thang là vật rắn, nên nó không thể chỉ trượt ở một đầu. Cả hai lực ma sát chống lại các chuyển động đó, và cả hai cùng đạt giới hạn của chúng tại một thời điểm: $F_f = \mu_f F_N$ và $F_{f,w} = \mu_w F_w$. Ở đây $\mu_f$ và $\mu_w$ là các hệ số ma sát nghỉ ở sàn và ở tường.

::: figure fig:ladder-fbd {fig=m1-10-ladder-fbd width=1}
(a) Một cái thang đồng chất có chiều dài $\ell$, nghiêng một góc $\theta$ so với sàn, dựa vào một bức tường. (b) Giản đồ lực của nó. Trọng lượng $mg$ đặt tại điểm giữa. Sàn cho phản lực pháp tuyến $F_N$ và lực ma sát $F_f$ ở chân thang, và tường cho phản lực pháp tuyến $F_w$ và lực ma sát $F_{f,w}$ ở đầu thang. Điểm để lấy mômen lực là chân thang, kí hiệu $O$: ba trong năm lực đặt tại đó hoặc đi qua đó.
:::

::: derivation der:ladder-slip (Góc trượt của một cái thang đồng chất)
Chọn trục $x$ dọc theo sàn hướng về phía tường và trục $y$ hướng lên. Tại giới hạn trượt, ba phương trình của @eq:three-equations là
$$ F_f - F_w = 0 , \qquad F_N + F_{f,w} - mg = 0 , $$
và, với các mômen lực đối với chân thang, nơi $F_N$ và $F_f$ tác dụng,
$$ F_w \ell\sin\theta + F_{f,w} \ell\cos\theta - mg\,\frac{\ell}{2}\cos\theta = 0 . $$
Thay $F_f = \mu_f F_N$ và $F_{f,w} = \mu_w F_w$ vào. Phương trình thứ nhất cho $F_w = \mu_f F_N$, và phương trình thứ hai cho $F_N = mg/(1 + \mu_w\mu_f)$. Chia phương trình mômen lực cho $\ell\cos\theta$ rồi thay $F_w$ và $F_{f,w}$ vào:
$$ \mu_f F_N\,(\tan\theta + \mu_w) = \tfrac12 mg , \qquad \text{so} \qquad \tan\theta + \mu_w = \frac{1 + \mu_w\mu_f}{2\mu_f} . $$
Cái thang trượt khi góc nhỏ hơn góc $\theta_\text{min}$ với
$$ \tan\theta_\text{min} = \frac{1 - \mu_w\mu_f}{2\mu_f} . $$ {#eq:ladder-slip}
Khi góc lớn hơn $\theta_\text{min}$, cái thang cần ít ma sát hơn mức các giới hạn cho phép, và nó đứng yên. Nếu $\mu_w\mu_f \geq 1$, cái thang không trượt ở bất kì góc nào.
:::

Khi góc lớn hơn [góc trượt]{.idx key="thang!góc trượt"}, một cái thang có ma sát ở cả hai đầu có bốn lực chưa biết và ba phương trình, nên nó là siêu tĩnh (@def:statically-indeterminate). Hai lực ma sát có thể chia nhau tải trọng theo nhiều cách, và mô hình vật rắn không nói được cách nào. Tại thời điểm trượt, cả hai đạt giới hạn của chúng, và hai điều kiện đó xác định các lực. Đó là lí do phép suy luận có thể lấy cả hai lực ở giới hạn của chúng.

Khối lượng $m$ và chiều dài $\ell$ triệt tiêu. Một cái thang nặng và một cái thang nhẹ, một cái thước và một cái thang dài, đều trượt ở cùng một góc khi ma sát như nhau. Phương trình này cũng không cần một cái thang đồng chất: nó chỉ cần trọng tâm ở điểm giữa. @fig:ladder-slip-angle-vs-mu biểu diễn @eq:ladder-slip. Ma sát ở sàn quan trọng nhất. Một bức tường nhẵn, $\mu_w = 0$, cho $\tan\theta_\text{min} = 1/(2\mu_f)$. Ma sát ở tường làm góc trượt giảm vài độ khi $\mu_f$ nhỏ, và giảm nhiều hơn khi $\mu_f$ lớn. Với cái thước, $\mu_f = 0{,}35$, bức tường với $\mu_w = 0{,}30$ làm góc trượt giảm từ $55^\circ$ xuống $52^\circ$.

::: figure fig:ladder-slip-angle-vs-mu {fig=m1-10-ladder-slip-angle-vs-mu width=1}
Góc trượt $\theta_\text{min}$ của một cái thang đồng chất theo hệ số $\mu_f$ của sàn, từ @eq:ladder-slip, với ba giá trị của hệ số $\mu_w$ của tường. Một cái thang ở một góc phía trên đường cong của nó thì đứng yên. Dấu chấm đánh dấu cái thước ở @fig:opening-ladder-angles, $\mu_f = 0{,}35$ và $\mu_w = 0{,}30$, tại $52^\circ$. Đường nét đứt là góc của quy tắc bốn trên một, $76^\circ$.
:::

::: example ex:ladder-slip (Một cái thang trên sàn lát gạch)
Một cái thang đứng trên sàn lát gạch với $\mu_f = 0{,}40$ và dựa vào một bức tường sơn nhẵn. Nó trượt khi góc nhỏ hơn bao nhiêu? Các quy tắc an toàn bảo bạn đặt chân thang cách tường một đơn vị cho mỗi bốn đơn vị chiều cao. Ở góc đó cái thang cần bao nhiêu ma sát?

*Lời giải.* Với $\mu_w = 0$, @eq:ladder-slip cho $\tan\theta_\text{min} = 1/(2 \times 0{,}40) = 1{,}25$, nên $\theta_\text{min} = 51^\circ$ ($51{,}3^\circ$). Quy tắc bốn trên một đặt cái thang ở $\tan\theta = 4$, nên $\theta = 76^\circ$. Ở đó cái thang chỉ cần $\mu_f = 1/(2 \times 4) = 0{,}125$, ít hơn một phần ba mức sàn có thể cho. Quy tắc này để lại một khoảng dự trữ lớn, và phần tiếp theo của mục này cho thấy vì sao cái thang cần đến nó.
:::

## Một người trên cái thang

Bây giờ một người có khối lượng $M$ đứng trên cái thang ở khoảng cách $s\ell$ tính từ chân thang, sao cho $s = 0$ là chân thang và $s = 1$ là đầu thang. Coi tường là nhẵn, $F_{f,w} = 0$. Các lực của sàn vẫn chịu toàn bộ trọng lượng, $F_N = (m + M)g$. Các mômen lực đối với chân thang bây giờ có thêm trọng lượng của người với cánh tay đòn $s\ell\cos\theta$:
$$ F_w \ell\sin\theta = mg\,\frac{\ell}{2}\cos\theta + Mg\,s\ell\cos\theta . $$
Sàn phải cho lực ma sát $F_f = F_w$, và cái thang chỉ đứng yên nếu $F_f \leq \mu_f F_N$. Vậy cái thang cần ít nhất hệ số
$$ \mu_\text{need}(s) = \frac{F_f}{F_N} = \frac{\tfrac12 m + sM}{m + M}\,\cot\theta . $$ {#eq:ladder-climber}
Hệ số này tăng tuyến tính theo $s$. Một người ở bậc thấp nhất thêm trọng lượng lên sàn, điều này có ích, và gần như không thêm mômen lực, nên cái thang cần ít ma sát hơn so với khi không có người. Cũng người đó ở gần đầu thang thêm cùng trọng lượng đó và một mômen lực lớn, mômen này ép đầu thang vào tường và đẩy chân thang ra ngoài. Điều này trả lời câu hỏi Dự đoán của chương: cái thang dễ trượt hơn khi người đứng gần đầu thang. Với một người nặng, $M \gg m$, hệ số cần thiết ở đầu thang gần bằng $\cot\theta$, và khối lượng của người triệt tiêu.

::: example ex:ladder-climber (Người thợ sơn leo được cao đến đâu?)
Một cái thang $\qty{12}{kg}$, dài $\qty{4.0}{m}$, đứng nghiêng $70^\circ$ trên một sàn với $\mu_f = 0{,}30$ và dựa vào một bức tường nhẵn. Một người thợ sơn $\qty{80}{kg}$ leo lên. Người thợ sơn đi lên được bao xa?

*Lời giải.* Theo @eq:ladder-climber với $\cot 70^\circ = 0{,}364$, cái thang cần $\mu_\text{need} = (6 + 80\,s) \times 0{,}364/92$. Hệ số này bằng $0{,}024$ ở chân thang và $0{,}340$ ở đầu thang. Sàn cho nhiều nhất $0{,}30$, nên người thợ sơn leo được đến $6 + 80\,s = 0{,}30 \times 92/0{,}364 = 75{,}8$, tức $s = 0{,}87$, hay $\qty{3.5}{m}$ dọc theo cái thang. Quá điểm đó chân thang trượt ra. Ở $76^\circ$, theo quy tắc bốn trên một, hệ số cần thiết ở đầu thang là $86 \times 0{,}25/92 = 0{,}23$, và người thợ sơn lên được đến đầu thang. @fig:ladder-climber (b) cho thấy hệ số cần thiết dọc theo cái thang ở cả hai góc.
:::

::: figure fig:ladder-climber {fig=m1-10-ladder-climber width=1 interactive=ladder-climber}
Cái thang và người thợ sơn ở @ex:ladder-climber. (a) Người thợ sơn ở ba độ cao trên cái thang nghiêng $70^\circ$. (b) Hệ số ma sát mà cái thang cần, @eq:ladder-climber, theo vị trí $s$ của người thợ sơn dọc theo cái thang, ở $70^\circ$ và ở $76^\circ$. Đường nét đứt là hệ số của sàn, $\mu_f = 0{,}30$. Ở $70^\circ$ hệ số cần thiết vượt qua nó tại $s = 0{,}87$, và cái thang trượt. Trong phiên bản chuyển động, người đọc di chuyển người thợ sơn lên cái thang.
:::

## Một cái thước mét trên hai ngón tay

Giữ một cái [thước mét]{.idx key="thước mét trên hai ngón tay"} nằm ngang trên hai ngón trỏ, mỗi ngón ở gần một đầu, và di chuyển chậm hai ngón tay về phía nhau. Hai ngón tay không gặp nhau ở chỗ bạn muốn. Một ngón trượt trong khi ngón kia đứng yên, rồi chúng đổi vai trò, và chúng luôn gặp nhau ở dưới trọng tâm của cái thước, tại vạch $\qty{50}{cm}$.

Phương trình mômen lực giải thích điều này. Gọi các khoảng cách từ hai ngón tay đến trọng tâm là $d_A$ và $d_B$. Các mômen lực đối với trọng tâm cho $F_A d_A = F_B d_B$, nên ngón tay gần điểm giữa hơn chịu nhiều trọng lượng hơn, $F_A = W d_B/(d_A + d_B)$. Lúc đầu cái thước không chuyển động, nên hai lực ma sát tác dụng lên nó bằng nhau và ngược chiều. Ngón tay có phản lực pháp tuyến nhỏ hơn đạt giới hạn ma sát nghỉ trước. Vì vậy ngón tay ở xa điểm giữa hơn trượt. Lực ma sát trượt $\mu_k F_A$ của nó tăng khi nó đi vào trong, vì $F_A$ tăng. Ngón tay kia giữ cái thước bằng lực ma sát nghỉ, lực này phải cân bằng với $\mu_k F_A$, và nó giữ được cho đến khi $\mu_k F_A = \mu_s F_B$. Điều đó xảy ra khi $d_A = (\mu_k/\mu_s)\,d_B$. Khi đó ngón tay đang trượt dừng lại và ngón kia bắt đầu trượt. Mỗi lần đổi vai trò nhân khoảng cách với $\mu_k/\mu_s < 1$, nên hai ngón tay tiến dần vào điểm giữa từ hai phía. @fig:meter-stick-fingers cho thấy các bước với $\mu_s = 0{,}50$ và $\mu_k = 0{,}40$.

::: figure fig:meter-stick-fingers {fig=m1-10-meter-stick-fingers width=1}
Một cái thước mét trên hai ngón tay di chuyển về phía nhau, với $\mu_s = 0{,}50$ và $\mu_k = 0{,}40$. Hai ngón tay bắt đầu ở vạch $\qty{10}{cm}$ và vạch $\qty{70}{cm}$. Mỗi hàng là một bước: ngón tay ở xa trọng tâm hơn trượt (mũi tên) cho đến khi khoảng cách của nó bằng $\mu_k/\mu_s = 0{,}8$ lần khoảng cách của ngón kia, tại $34$, $62{,}8$, $39{,}8$ và $\qty{58.2}{cm}$. Hai ngón tay tiến dần vào vạch $\qty{50}{cm}$.
:::

::: check chk:ladder
1. Một cái thang đứng trên một sàn với $\mu_f = 0{,}50$ và dựa vào một bức tường nhẵn. Góc trượt của nó là bao nhiêu?
2. Vì sao khối lượng của một cái thang đồng chất không có mặt trong @eq:ladder-slip?
3. Trong @ex:ladder-climber, một em bé $\qty{20}{kg}$ leo lên cái thang nghiêng $70^\circ$ thay cho người thợ sơn. Em bé có lên được đến đầu thang không?
4. Bạn làm thí nghiệm cái thước mét với một cái búa dán vào một đầu. Hai ngón tay của bạn gặp nhau ở đâu?
:::

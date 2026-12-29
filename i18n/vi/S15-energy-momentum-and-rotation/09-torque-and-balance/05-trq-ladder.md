---
title: Cái thang
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/05-trq-ladder.md
source_hash: "f02e7cdd"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trả lời câu hỏi của chương này. Cái thang đứng yên ở trạng thái cân bằng tĩnh, nên cả hai điều kiện của @sec:trq-balance đều đúng với nó. Hai điều kiện đó cho biết sàn phải giữ chân thang chặt đến đâu. Sàn chỉ giữ được chặt tới một giới hạn, và giới hạn đó quyết định khi nào thang bị trượt.

## Các lực tác dụng lên cái thang

Xét cái thang đồng chất dài $L$, trọng lượng $F_g$, chân đặt trên sàn nhám, đầu trên tựa vào tường, @fig:trq-ladder. Trong mục này, $\theta$ là góc giữa thang và sàn, không phải góc ở @sec:trq-angle. Có bốn lực tác dụng lên thang:

- trọng lượng $F_g$, hướng thẳng xuống, đặt tại điểm giữa thang, cũng là trọng tâm của thang đồng chất (@sec:cmo-balance);
- phản lực pháp tuyến $F_N$ của sàn, hướng thẳng lên, đặt tại chân thang;
- lực ma sát nghỉ $F_{f,s}$ của sàn, đặt tại chân thang, dọc theo sàn và hướng về phía tường;
- lực đẩy $F_W$ của tường, đặt tại đầu trên, vuông góc với tường và hướng ra xa tường.

Mô hình của ta có tường nhẵn, không có ma sát ở đầu trên. Hai thanh dọc của thang trượt dễ dàng trên tường sơn, nên mô hình gần với thực tế. Ma sát ở tường sẽ giúp giữ đầu trên, nên thang thật an toàn hơn một chút. Vì sao lực ma sát ở chân thang phải hướng về phía tường? Tường đẩy đầu trên ra xa tường. Nếu không có ma sát, lực đẩy này sẽ làm chân thang trượt ra dọc theo sàn.

::: figure fig:trq-ladder {fig=s15-09-ladder width=0.45 interactive=trq-ladder}
Riêng cái thang với bốn lực tác dụng lên nó, mỗi lực vẽ tại điểm đặt của lực đó, và trục quay ở chân thang. Hãy nhìn hai cánh tay đòn đối với chân thang: cánh tay đòn nằm ngang của trọng lượng và cánh tay đòn thẳng đứng của lực đẩy của tường.
:::

## Lực ma sát nhỏ nhất

Đặt trục quay tại chân thang, nơi có hai lực chưa biết tác dụng, như @sec:trq-balance đã khuyên. Khi đó hai lực này không có mômen, và một phương trình cho ta lực đẩy của tường.

::: derivation der:trq-ladder (Lực ma sát nhỏ nhất cho cái thang)
Cái thang đồng chất dài $L > 0$, trọng lượng $F_g > 0$, đứng trên sàn nằm ngang và hợp với sàn góc $\theta$, với $0 < \theta < 90^\circ$. Đầu trên của thang tựa vào bức tường thẳng đứng nhẵn, và thang đứng yên.

Theo @eq:trq-force-balance, trước hết theo phương thẳng đứng, rồi theo phương dọc theo sàn,
$$ F_N = F_g , \qquad F_{f,s} = F_W . $$
Lấy các mômen lực đối với chân thang, nhìn từ bên cạnh với tường ở bên phải, như ở @fig:trq-ladder. Trọng lượng đặt tại điểm giữa thang, và đường thẳng đứng qua điểm đó cách chân thang một khoảng nằm ngang $(L/2)\cos\theta$. Trọng lượng làm thang quay cùng chiều kim đồng hồ. Lực đẩy của tường nằm ngang, và giá của nó cách chân thang một khoảng bằng độ cao $L\sin\theta$ của đầu trên. Lực này làm thang quay ngược chiều kim đồng hồ. Theo @eq:trq-torque-balance,
$$ F_W L\sin\theta - F_g \frac{L}{2}\cos\theta = 0 . $$
Chia cho $L\sin\theta$, một số khác không, và dùng $\tan\theta = \sin\theta/\cos\theta$ (@sec:fan-sine-cosine):
$$ F_W = \frac{F_g}{2\tan\theta} . $$
Sàn phải cho lực ma sát $F_{f,s} = F_W$. Theo @eq:frc-static, sàn chỉ cho được nhiều nhất là $\mu_s F_N = \mu_s F_g$. Vậy thang đứng yên khi $F_g/(2\tan\theta) \le \mu_s F_g$. Chia cho $F_g$:
$$ \mu_s \ge \frac{1}{2\tan\theta} . $$ {#eq:trq-ladder}
:::

Vế phải của @eq:trq-ladder là hệ số ma sát nghỉ nhỏ nhất giữ được thang ở góc $\theta$. Trong đó không có chiều dài hay trọng lượng của thang. Thang dựng dốc hơn có $\tan\theta$ lớn hơn, nên cần ít ma sát hơn, @fig:trq-ladder-mu. Trong hình động của @fig:trq-ladder, các thanh trượt đặt góc và $\mu_s$. Thang bị trượt khi góc nhỏ hơn góc cho bởi @eq:trq-ladder.

::: figure fig:trq-ladder-mu {fig=s15-09-ladder-mu width=0.75}
Hệ số ma sát nghỉ nhỏ nhất của cái thang đồng chất tựa vào tường nhẵn, theo góc giữa thang và sàn. Hãy nhìn đường cong tăng nhanh thế nào khi thang thoải dần.
:::

::: example ex:trq-ladder (Cái thang ở góc 70 độ)
Cái thang đồng chất dài \qty{3.0}{m}, khối lượng \qty{12}{kg}, dựa vào tường nhẵn và hợp với sàn góc \qty{70}{°}. Tìm lực đẩy của tường và hệ số ma sát nghỉ nhỏ nhất ở chân thang.

Dữ kiện: $L = \qty{3.0}{m}$; $m = \qty{12}{kg}$; $\theta = \qty{70}{°}$; $g = \const{g}$.

Ước lượng: $\tan\qty{70}{°}$ nhỏ hơn 3 một chút, nên $\mu_s$ phải lớn hơn 1/6 một chút, khoảng 0,17.

*Lực đẩy của tường.* Trọng lượng là $F_g = m g = \qty{117.7}{N}$, và $\tan\qty{70}{°} = 2{,}747$, nên
$$ F_W = \frac{F_g}{2\tan\theta} = \frac{\qty{117.7}{N}}{2 \times 2.747} = \qty{21.4}{N} . $$

*Lực ma sát.* Sàn phải đẩy về phía tường với lực $F_{f,s} = F_W = \qty{21.4}{N}$, trong khi $F_N = F_g = \qty{117.7}{N}$. Theo @eq:trq-ladder,
$$ \mu_s \ge \frac{1}{2 \times 2.747} = 0.182 , $$
nên sàn cần hệ số ma sát ít nhất là 0,18.

Đơn vị: $F_W$ tính bằng niutơn, còn $\mu_s$ là tỉ số của hai lực nên không có đơn vị.

Kiểm tra: thang dựng thẳng đứng, ở \qty{90}{°}, không cần ma sát, vì trọng lượng không có cánh tay đòn đối với chân thang. Thang gần \qty{0}{°} sẽ cần hệ số ma sát lớn hơn mọi loại sàn có thể cho.
:::

Bây giờ quay lại phần Dự đoán ở đầu chương. Mỗi người thợ sơn đứng ở khoảng giữa cái thang đồng chất. Vì vậy trọng tâm chung của thang và người thợ vẫn ở điểm giữa. Khi đó @eq:trq-ladder vẫn đúng, với $F_g$ là trọng lượng của cả hai. Ở \qty{75}{°}, thang cần $\mu_s \ge 1/(2\tan\qty{75}{°}) = 0{,}134$, còn ở \qty{55}{°} thang cần $\mu_s \ge 0{,}350$. Thang đặt thoải cần lượng ma sát gấp 2,6 lần, nên nó trượt trước. Thang dựng dốc an toàn hơn, nhưng thang dựng gần thẳng đứng có mối nguy riêng: người trèo ngả ra sau có thể làm thang lật ra xa tường.

## Người trên thang

Cái thang tự đứng an toàn vẫn có thể bị trượt khi có người trèo lên. Đó là vì trọng lượng của người trèo dời dần lên cao trên thang.

::: example ex:trq-ladder-climber (Người trèo thang)
Cái thang đồng chất dài \qty{4.0}{m}, khối lượng \qty{15}{kg}, dựa vào tường nhẵn và hợp với sàn góc \qty{75}{°}. Một người \qty{75}{kg} trèo lên thang. Tìm hệ số ma sát nghỉ nhỏ nhất khi người đó đứng cách chân thang \qty{1.0}{m}, rồi \qty{3.0}{m}, đo dọc theo thang.

Dữ kiện: $L = \qty{4.0}{m}$; thang $m = \qty{15}{kg}$; người $M = \qty{75}{kg}$ ở khoảng cách $d$ dọc theo thang; $\theta = \qty{75}{°}$.

Ước lượng: ở khoảng giữa thang, tại \qty{2.0}{m}, đáp số là 0,134 của phần Dự đoán. Dự kiến kết quả nhỏ hơn khi người ở dưới điểm giữa và lớn hơn khi người ở trên.

*Các mômen lực đối với chân thang.* Trọng lượng của người có cánh tay đòn $d\cos\theta$, nên
$$ F_W L\sin\theta = m g \frac{L}{2}\cos\theta + M g\, d\cos\theta . $$
Sàn đẩy lên với lực $F_N = (m + M) g$. Chia $F_W$ cho $F_N$, và $g$ bị triệt tiêu:
$$ \mu_s \ge \frac{m L/2 + M d}{(m + M) L\tan\theta} . $$
Mẫu số là $\qty{90}{kg} \times \qty{4.0}{m} \times 3{,}732 = \qty{1344}{kg m}$.

*Tại \qty{1.0}{m}.* Tử số là $\qty{30}{kg m} + \qty{75}{kg m} = \qty{105}{kg m}$, nên $\mu_s \ge 0{,}078$.

*Tại \qty{3.0}{m}.* Tử số là $\qty{30}{kg m} + \qty{225}{kg m} = \qty{255}{kg m}$, nên $\mu_s \ge 0{,}190$.

Đơn vị: thương $\mathrm{kg\,m} \div \mathrm{kg\,m}$ không có đơn vị.

Kiểm tra: tại \qty{2.0}{m}, công thức cho 0,134, đúng giá trị của thang đồng chất. Ở đỉnh thang, cách chân thang \qty{4.0}{m}, công thức cho 0,246.
:::

Lượng ma sát cần có tăng dần khi người trèo lên cao. Vì vậy thang bị trượt khi người trèo gần tới đỉnh, chứ không phải lúc mới bắt đầu trèo. Đó là lí do một người phụ đứng trên bậc dưới cùng của cái thang dài. Trọng lượng của người phụ cộng thêm vào $F_N$, nên làm tăng lực ma sát lớn nhất mà sàn có thể cho. Trọng lượng này đặt gần như tại chân thang, nên hầu như không thêm mômen lực nào.

## Quy tắc 75 độ

Các quy định an toàn biến @eq:trq-ladder thành một thói quen. Trên các công trường xây dựng ở Mỹ, chân thang phải cách tường khoảng một phần tư chiều dài thang [@osha1990, paragraph (b)(5)(i)]. Khi đó $\cos\theta = 1/4$ và $\theta = \qty{75.5}{°}$, nên quy tắc này có tên là quy tắc 75 độ. Nhìn theo cách khác, ở \qty{75}{°} thì $\tan\theta$ vào khoảng 3,7, nên thang lên cao 3,7 đơn vị cho mỗi đơn vị chân thang đứng ra xa tường, gần với lên bốn ra một.

Ở \qty{75.5}{°}, thang đồng chất cần $\mu_s \ge 0{,}13$, và khi người trèo của @ex:trq-ladder-climber đứng ở đỉnh thang, thang cần 0,24. Chân cao su trên nền bê tông khô cho khoảng 1,0 (@sec:frc-friction), một khoảng an toàn rộng. Nước, bụi hay băng có thể lấy mất khoảng an toàn đó.

::: check chk:trq-ladder
1. Tìm hệ số ma sát nghỉ nhỏ nhất cho cái thang đồng chất tựa vào tường nhẵn, hợp với sàn góc \qty{60}{°}.
2. Vì sao phản lực pháp tuyến và lực ma sát của sàn vắng mặt trong cân bằng mômen lực đối với chân thang?
3. Sàn cho $\mu_s = 0{,}40$. Tìm góc nhỏ nhất giữa thang và sàn để cái thang đồng chất đứng yên trên sàn đó.
4. Cái thang thứ hai đặt ở cùng góc, dài gấp đôi và nặng gấp đôi. Hệ số ma sát nghỉ nhỏ nhất của nó thay đổi thế nào?
5. Cái thang đứng an toàn khi không có ai trên đó. Giải thích vì sao thang có thể trượt khi có người trèo gần tới đỉnh.
:::

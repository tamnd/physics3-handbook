---
title: Hình học của bộ lái
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/03-bik-steering-geometry.md
source_hash: "608fe1ab"
translator: agent
reviewed_by: ""
---

Bánh trước của một chiếc xe đạp không quay quanh một đường thẳng đứng. Trục lái của nó, đường thẳng của ống cổ lái, nghiêng về phía sau, và phuộc cong về phía trước ở đầu dưới. Hai lựa chọn này đặt điểm mà lốp chạm đất ở phía sau trục lái một chút. Trong mục này chúng ta tìm khoảng cách đó, khoảng vết, và các mômen lực mà nó tạo ra lên bánh trước. Chúng cho phép xe đạp tự lái vào phía nghiêng.

## Góc cổ lái, độ lệch phuộc và khoảng vết

@fig:bik-geometry cho thấy phần trước của một chiếc xe đạp nhìn từ bên cạnh. Trục lái hợp với mặt đất góc cổ lái $\theta$. Trục của bánh trước không nằm trên trục lái: phuộc đặt nó ở phía trước trục lái một khoảng bằng độ lệch phuộc $d$, đo vuông góc với trục lái. Bánh xe, cùng với lốp, có bán kính $r$, và nó chạm đất tại điểm tiếp xúc ngay dưới trục bánh.

::: figure fig:bik-geometry {fig=b1-05-geometry width=0.7 interactive=bik-trail}
Hình học của bộ lái của một chiếc xe đạp, nhìn từ bên cạnh, với đầu xe ở bên phải. Trục lái gặp mặt đất theo góc cổ lái $\theta$. Trục bánh ở phía trước trục lái một khoảng bằng độ lệch phuộc $d$. Điểm tiếp xúc ở phía sau chỗ trục lái gặp mặt đất một khoảng bằng khoảng vết $c$, và khoảng cách từ nó tới trục lái là khoảng vết pháp tuyến $c_\mathrm{n}$. Trong hình động bạn chọn góc cổ lái và độ lệch phuộc, và khoảng vết cùng mômen lái thay đổi theo.
:::

**Khoảng vết** $c$ là khoảng cách dọc theo mặt đất từ chỗ trục lái gặp mặt đất tới điểm tiếp xúc của bánh trước. Nó dương khi điểm tiếp xúc ở phía sau chỗ đó, như trên gần như mọi chiếc xe đạp [@meijaard2007]. Khoảng cách từ điểm tiếp xúc tới trục lái, đo vuông góc với trục lái, là khoảng vết pháp tuyến $c_\mathrm{n}$. Bài tổng quan của Meijaard và các đồng nghiệp gọi nó là khoảng vết cơ học [@meijaard2007].

::: derivation der:bik-trail (Khoảng vết từ phuộc)
Hãy đặt điểm tiếp xúc tại gốc toạ độ, với $x$ hướng về phía trước dọc theo mặt đất và $y$ hướng lên. Trục bánh ở $(0, r)$. Trục lái chạy lên trên và về phía sau theo góc $\theta$ so với mặt đất, nên vectơ đơn vị $\mathbf{n} = (\sin\theta, \cos\theta)$ vuông góc với nó và hướng về phía trước. Khoảng cách của một điểm $\mathbf{p}$ tới trục lái, đo dọc theo $\mathbf{n}$, thay đổi một lượng $\mathbf{n} \cdot \mathbf{p}$. Trục bánh ở phía trước trục lái một khoảng $d$, nên mỗi điểm $\mathbf{p}$ của trục lái có
$$ \mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot (0, r) - d = r\cos\theta - d . $$
Tại mặt đất, $\mathbf{p} = (x, 0)$, và $x\sin\theta = r\cos\theta - d$. Trục lái gặp mặt đất tại giá trị $x$ này, ở phía trước điểm tiếp xúc, nên khoảng vết là
$$ c = \frac{r\cos\theta - d}{\sin\theta} . $$ {#eq:bik-trail}
Điểm tiếp xúc, tại gốc toạ độ, có khoảng cách $r\cos\theta - d$ tới trục lái dọc theo $\mathbf{n}$. Vậy khoảng vết pháp tuyến là
$$ c_\mathrm{n} = c\sin\theta = r\cos\theta - d . $$ {#eq:bik-normal-trail}
:::

@eq:bik-trail đúng với một lốp mỏng chạm đất ngay dưới trục bánh, với xe đạp đứng thẳng và bánh xe hướng thẳng về phía trước. Khoảng vết tăng khi bánh xe lớn hơn, khi góc cổ lái nhỏ hơn, để trục lái nghiêng về phía sau nhiều hơn, và khi độ lệch phuộc nhỏ hơn. Một phuộc có độ lệch lớn có thể đẩy điểm tiếp xúc ra phía trước trục lái: khi $d > r\cos\theta$, khoảng vết âm.

::: example ex:bik-trail (Khoảng vết của một chiếc xe đạp đường trường)
Một chiếc xe đạp đường trường có góc cổ lái $\theta = 73°$ và độ lệch phuộc $d = \qty{45}{mm}$. Bánh trước cùng với lốp của nó có bán kính $r = \qty{0.34}{m}$. Đây là các giá trị mô hình. Hãy tìm khoảng vết và khoảng vết pháp tuyến.

*Ước lượng.* $\cos 73° \approx 0{,}3$, nên $r\cos\theta \approx \qty{100}{mm}$. Trừ đi độ lệch phuộc, $\qty{45}{mm}$, và chia cho $\sin 73°$, một số gần bằng 1. Khoảng vết vào khoảng $\qty{55}{mm}$.

*Lời giải.* $r\cos\theta = \qty{340}{mm} \times 0{,}2924 = \qty{99.4}{mm}$. Theo @eq:bik-normal-trail,
$$ c_\mathrm{n} = \qty{99.4}{mm} - \qty{45}{mm} = \qty{54.4}{mm} , $$
và theo @eq:bik-trail,
$$ c = \frac{\qty{54.4}{mm}}{\sin 73°} = \frac{\qty{54.4}{mm}}{0.9563} = \qty{56.9}{mm} . $$

*Kiểm tra.* Khoảng vết dương và lớn hơn khoảng vết pháp tuyến một chút, đúng như phải thế với một góc cổ lái nhỏ hơn $90°$. Meijaard và các đồng nghiệp đã lập một chiếc xe đạp mô hình, xe đạp chuẩn, để kiểm tra các phương trình của xe đạp. Nó có góc cổ lái $72°$, khoảng vết $\qty{80}{mm}$ và bánh trước bán kính $\qty{0.35}{m}$ [@meijaard2007]. Vậy một khoảng vết vài xentimét là bình thường.
:::

@fig:bik-trail-angle cho thấy khoảng vết của @eq:bik-trail theo góc cổ lái với ba độ lệch phuộc. Thay đổi góc cổ lái một độ làm khoảng vết thay đổi khoảng $\qty{6}{mm}$, bằng mức thay đổi khi độ lệch phuộc thay đổi $\qty{6}{mm}$. Vì vậy những người làm khung xe chọn độ lệch phuộc cùng với góc cổ lái, để có được khoảng vết mà họ muốn.

::: figure fig:bik-trail-angle {fig=b1-05-trail-angle width=0.8}
Khoảng vết theo góc cổ lái với một bánh xe bán kính $\qty{0.34}{m}$ và các độ lệch phuộc $\qty{35}{mm}$, $\qty{45}{mm}$ và $\qty{55}{mm}$, từ @eq:bik-trail. Dấu chấm đánh dấu chiếc xe đạp đường trường của @ex:bik-trail, với $73°$ và $\qty{45}{mm}$. Dưới đường nét đứt ở mức không, khoảng vết âm.
:::

## Các mômen lực lên bánh trước

Bánh trước và phuộc quay quanh trục lái. Một lực lên lốp tại điểm tiếp xúc có mômen lực đối với trục này (@eq:torque). Chỉ thành phần của lực vuông góc với mặt phẳng của bánh xe là có tác dụng, và cánh tay đòn của nó là khoảng vết pháp tuyến $c_\mathrm{n}$, khi bánh xe hướng thẳng về phía trước. Khoảng vết đặt điểm tiếp xúc ở phía sau trục lái. Vì vậy một lực đẩy điểm tiếp xúc sang một bên làm phần trước của bánh xe quay sang bên kia.

Trước hết hãy xét một lực theo phương ngang của mặt đất lên lốp, chẳng hạn từ một cơn gió giật đẩy xe đạp, hoặc lực ma sát trong một lần rẽ. Điểm tiếp xúc bị đẩy sang một bên, và bánh xe quay cho đến khi nó lăn theo hướng mà nó bị đẩy. Bánh của một chiếc xe đẩy siêu thị cũng làm như vậy: trục bánh của nó ở phía sau chốt xoay, và nó tự xếp thẳng theo chuyển động.

Sau đó hãy xét lực thẳng đứng của mặt đất lên bánh trước, $F_\mathrm{N,F}$, khi xe đạp nghiêng một góc $\phi$. Bánh xe cũng nghiêng, nên lực thẳng đứng không còn nằm trong mặt phẳng của bánh xe. Thành phần của nó vuông góc với mặt phẳng là $F_\mathrm{N,F}\sin\phi$, và nó đẩy điểm tiếp xúc ra phía ngoài góc nghiêng. Với điểm tiếp xúc ở phía sau trục lái, điều này làm phần trước của bánh xe quay vào phía nghiêng. Mômen lực đối với trục lái là
$$ \tau = F_\mathrm{N,F}\,c_\mathrm{n}\sin\phi . $$ {#eq:bik-steer-torque}
@eq:bik-steer-torque đúng với một lốp mỏng, với bánh xe hướng thẳng về phía trước. Trọng lượng của phuộc và tay lái, nằm ở phía trước trục lái, thêm một mômen lực cùng chiều, mômen mà chúng ta bỏ qua. @fig:bik-steer-torque cho thấy hai hình chiếu.

::: figure fig:bik-steer-torque {fig=b1-05-steer-torque width=0.85}
Mômen lực của mặt đất lên bánh trước của một chiếc xe đạp đang nghiêng. (a) Bánh trước nhìn từ phía sau, nghiêng sang trái một góc $\phi$. Lực thẳng đứng $F_\mathrm{N,F}$ của mặt đất có thành phần $F_\mathrm{N,F}\sin\phi$ vuông góc với bánh xe, hướng sang phải. (b) Bánh trước nhìn từ trên xuống. Điểm tiếp xúc ở phía sau trục lái một khoảng bằng khoảng vết pháp tuyến $c_\mathrm{n}$, nên lực đẩy sang phải làm phần trước của bánh xe quay sang trái, vào phía nghiêng.
:::

Vậy một chiếc xe đạp đang nghiêng tự lái vào phía nghiêng. Bạn có thể thấy điều này bên cạnh một chiếc xe đạp đứng yên: hãy nghiêng nó sang một bên, và bánh trước quay về phía bên đó [@fajans2000]. Lái vào phía nghiêng chính là cách giữ thăng bằng của @sec:bik-balance-by-steering, do xe đạp thực hiện thay cho người đi xe.

Mômen lực này lớn bao nhiêu? Hãy lấy một người đi xe và một chiếc xe đạp đường trường có $m = \qty{80}{kg}$ với $40$ phần trăm trọng lượng trên bánh trước, các giá trị mô hình, và khoảng vết pháp tuyến của @ex:bik-trail. Khi đó $F_\mathrm{N,F} = 0{,}40 \times \qty{80}{kg} \times \const{g} = \qty{314}{N}$. Ở góc nghiêng $5°$,
$$ \tau = \qty{314}{N} \times \qty{0.0544}{m} \times \sin 5° = \qty{1.49}{N m} . $$
Một bàn tay trên tay lái cách trục lái $\qty{0.25}{m}$ giữ mômen lực này bằng một lực $\qty{1.49}{N m}/\qty{0.25}{m} = \qty{6.0}{N}$, bằng trọng lượng của khoảng $\qty{0.6}{kg}$. Mômen lực nhỏ, nhưng phuộc quay dễ dàng, nên nó đủ để lái bánh xe.

Trong một lần rẽ đều hai mômen lực triệt tiêu nhau. Tổng lực của mặt đất chỉ dọc theo xe đạp tới khối tâm (@sec:bik-turning). Hãy coi lực lên bánh trước cũng chỉ theo cùng hướng đó, điều này đúng khi mỗi bánh nhận một phần lực ma sát tỉ lệ với tải trọng của nó. Khi đó lực nằm trong mặt phẳng của bánh xe. Thành phần của nó vuông góc với mặt phẳng là $F_\mathrm{N,F}\sin\phi - F_\mathrm{f,F}\cos\phi$, trong đó $F_\mathrm{f,F} = F_\mathrm{N,F}\tan\phi$ là lực ma sát lên bánh trước. Thành phần này bằng không, nên lực không có mômen lực đối với trục lái. Trong mô hình này, người đi xe cầm tay lái nhẹ nhàng trong một lần rẽ đều.

## Khoảng vết âm

Một chiếc xe đạp có khoảng vết âm có điểm tiếp xúc ở phía trước trục lái. Khi đó một góc nghiêng làm bánh trước quay ra khỏi phía nghiêng, và một lực đẩy theo phương ngang làm bánh xe quay ra xa hướng chuyển động của nó. Trong các thí nghiệm năm 1970, Jones thấy rằng người đi xe có thể giữ thăng bằng cho gần như mọi chiếc xe đạp bằng cách lái bằng tay. Nhưng ông không thể học cách đi một chiếc xe đạp có khoảng vết âm mà không cầm tay lái, như bài tổng quan của Meijaard và các đồng nghiệp kể lại [@meijaard2007; @jones1970]. Chiếc xe đạp chuẩn của bài tổng quan đó, với khoảng vết $\qty{80}{mm}$, tự chạy vững trong một khoảng tốc độ [@meijaard2007]. Trong cùng mô hình đó, khoảng tốc độ này mất đi khi trục lái được dời về phía sau để khoảng vết trở thành âm, với mọi thứ khác giữ nguyên [@kooijman2011].

Vậy có phải khoảng vết là thứ giữ cho xe đạp đứng? Không phải tự một mình nó. Năm 2011 Kooijman và các đồng nghiệp đã chế tạo một chiếc xe đạp có khoảng vết $\qty{-4}{mm}$. Bên cạnh mỗi bánh trong hai bánh của nó có một bánh phụ quay theo chiều ngược lại, để triệt tiêu chuyển động quay của các bánh. Nó vẫn tự chạy vững khi được đẩy đi, nhờ cách khối lượng của nó được bố trí [@kooijman2011]. Khoảng vết có giúp ích, nhưng nó tác dụng cùng với khối lượng của phần trước xe đạp và các phần khác của thiết kế. Một mục sau trong chương này xem xét chiếc xe đạp này và các tốc độ mà ở đó một chiếc xe đạp tự chạy vững.

::: check chk:bik-steering-geometry
1. Một chiếc xe đạp thành phố có góc cổ lái $70°$, độ lệch phuộc $\qty{50}{mm}$ và bánh xe bán kính $\qty{0.34}{m}$. Hãy tìm khoảng vết của nó.
2. Độ lệch phuộc nào cho khoảng vết bằng không với góc cổ lái $73°$ và bánh xe bán kính $\qty{0.34}{m}$?
3. Vì sao một chiếc xe đạp nghiêng sang trái lại quay bánh trước sang trái khi tay lái được thả tự do?
:::

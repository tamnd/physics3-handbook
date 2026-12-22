---
title: Hình học của bộ lái
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/03-bik-steering-geometry.md
source_hash: "33c2a309"
translator: agent
reviewed_by: ""
---

Dựng xe đạp đứng yên rồi nghiêng nó sang một bên, bánh trước sẽ quay về bên đó. Vì sao? Bánh trước không quay quanh một đường thẳng đứng. Trục lái, tức đường thẳng của ống cổ lái, ngả về phía sau, còn phuộc thì cong ra trước ở đầu dưới. Hai lựa chọn này đặt chỗ lốp chạm đất lùi về sau trục lái một chút. Ta sẽ tìm khoảng cách đó, gọi là khoảng vết, và các mômen lực mà nó tạo ra trên bánh trước. Chính các mômen này giúp xe tự lái vào phía nghiêng.

## Góc cổ lái, độ lệch phuộc và khoảng vết

@fig:bik-geometry vẽ phần đầu xe đạp nhìn từ bên cạnh. Trục lái hợp với mặt đất góc cổ lái $\theta$. Trục bánh trước không nằm trên trục lái. Phuộc đưa nó ra trước trục lái một đoạn bằng độ lệch phuộc $d$, đo vuông góc với trục lái. Bánh xe tính cả lốp có bán kính $r$. Bánh chạm đất tại điểm tiếp xúc, ngay dưới trục bánh.

::: figure fig:bik-geometry {fig=b1-05-geometry width=0.7 interactive=bik-trail}
Hình học bộ lái của xe đạp, nhìn từ bên cạnh, đầu xe ở bên phải. Trục lái gặp mặt đất theo góc cổ lái $\theta$. Trục bánh nằm trước trục lái một đoạn bằng độ lệch phuộc $d$. Điểm tiếp xúc nằm sau chỗ trục lái gặp mặt đất một đoạn bằng khoảng vết $c$. Khoảng cách từ điểm tiếp xúc tới trục lái là khoảng vết pháp tuyến $c_\mathrm{n}$. Trong hình động, bạn chọn góc cổ lái và độ lệch phuộc, rồi khoảng vết và mômen lái thay đổi theo.
:::

Trục lái gặp mặt đất tại một điểm, còn lốp trước chạm đất tại một điểm khác. Khoảng cách giữa hai điểm này, đo dọc mặt đất, là **khoảng vết** $c$. Khoảng vết dương khi điểm tiếp xúc nằm sau điểm của trục lái, như trên hầu hết xe đạp [@meijaard2007]. Khoảng cách từ điểm tiếp xúc tới trục lái, đo vuông góc với trục, là khoảng vết pháp tuyến $c_\mathrm{n}$. Bài tổng quan của Meijaard và các đồng nghiệp gọi nó là khoảng vết cơ học [@meijaard2007].

::: derivation der:bik-trail (Khoảng vết từ phuộc)
Đặt điểm tiếp xúc tại gốc toạ độ, trục $x$ hướng ra trước dọc mặt đất và trục $y$ hướng lên. Trục bánh ở $(0, r)$. Trục lái chạy lên trên và về sau, hợp với mặt đất góc $\theta$. Vậy vectơ đơn vị $\mathbf{n} = (\sin\theta, \cos\theta)$ vuông góc với trục lái và hướng ra trước. Khoảng cách từ điểm $\mathbf{p}$ tới trục lái, đo dọc theo $\mathbf{n}$, thay đổi một lượng $\mathbf{n} \cdot \mathbf{p}$. Trục bánh nằm trước trục lái một đoạn $d$, nên mọi điểm $\mathbf{p}$ trên trục lái đều có
$$ \mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot (0, r) - d = r\cos\theta - d . $$
Tại mặt đất, $\mathbf{p} = (x, 0)$, và $x\sin\theta = r\cos\theta - d$. Trục lái gặp mặt đất tại giá trị $x$ này, trước điểm tiếp xúc, nên khoảng vết là
$$ c = \frac{r\cos\theta - d}{\sin\theta} . $$ {#eq:bik-trail}
Điểm tiếp xúc ở gốc toạ độ cách trục lái một đoạn $r\cos\theta - d$ theo hướng $\mathbf{n}$. Vậy khoảng vết pháp tuyến là
$$ c_\mathrm{n} = c\sin\theta = r\cos\theta - d . $$ {#eq:bik-normal-trail}
:::

@eq:bik-trail cho thấy thiết kế quyết định khoảng vết ra sao. Khoảng vết tăng khi bánh xe lớn hơn và khi độ lệch phuộc nhỏ hơn. Nó cũng tăng khi góc cổ lái nhỏ hơn, vì khi đó trục lái ngả về sau nhiều hơn. Phuộc có độ lệch lớn có thể đẩy điểm tiếp xúc ra trước trục lái. Điều này xảy ra khi $d > r\cos\theta$, và khi đó khoảng vết âm. Phương trình đúng cho lốp mỏng chạm đất ngay dưới trục bánh. Xe phải đứng thẳng, bánh hướng thẳng về phía trước.

::: example ex:bik-trail (Khoảng vết của một chiếc xe đạp đường trường)
Xe đạp đường trường có góc cổ lái $\theta = 73°$ và độ lệch phuộc $d = \qty{45}{mm}$. Bánh trước tính cả lốp có bán kính $r = \qty{0.34}{m}$. Đây là các giá trị mô hình. Hãy tìm khoảng vết và khoảng vết pháp tuyến.

*Ước lượng.* $\cos 73° \approx 0{,}3$, nên $r\cos\theta \approx \qty{100}{mm}$. Trừ đi độ lệch phuộc $\qty{45}{mm}$, rồi chia cho $\sin 73°$, một số gần bằng 1. Khoảng vết chừng $\qty{55}{mm}$.

*Lời giải.* $r\cos\theta = \qty{340}{mm} \times 0{,}2924 = \qty{99.4}{mm}$. Theo @eq:bik-normal-trail,
$$ c_\mathrm{n} = \qty{99.4}{mm} - \qty{45}{mm} = \qty{54.4}{mm} , $$
và theo @eq:bik-trail,
$$ c = \frac{\qty{54.4}{mm}}{\sin 73°} = \frac{\qty{54.4}{mm}}{0.9563} = \qty{56.9}{mm} . $$

*Kiểm tra.* Khoảng vết dương và lớn hơn khoảng vết pháp tuyến một chút, đúng như phải thế khi góc cổ lái dưới $90°$. Meijaard và các đồng nghiệp đã dựng một xe đạp mô hình, gọi là xe đạp chuẩn, để kiểm tra các phương trình của xe đạp. Xe này có góc cổ lái $72°$, khoảng vết $\qty{80}{mm}$ và bánh trước bán kính $\qty{0.35}{m}$ [@meijaard2007]. Vậy khoảng vết vài xentimét là bình thường.
:::

@fig:bik-trail-angle vẽ khoảng vết của @eq:bik-trail theo góc cổ lái, với ba độ lệch phuộc. Góc cổ lái đổi một độ thì khoảng vết đổi chừng $\qty{6}{mm}$. Độ lệch phuộc đổi $\qty{6}{mm}$ cũng cho kết quả như vậy. Vì thế người làm khung xe chọn độ lệch phuộc đi đôi với góc cổ lái, để có khoảng vết mong muốn.

::: figure fig:bik-trail-angle {fig=b1-05-trail-angle width=0.8}
Khoảng vết theo góc cổ lái, với bánh xe bán kính $\qty{0.34}{m}$ và các độ lệch phuộc $\qty{35}{mm}$, $\qty{45}{mm}$ và $\qty{55}{mm}$, từ @eq:bik-trail. Dấu chấm đánh dấu xe đạp đường trường của @ex:bik-trail, với $73°$ và $\qty{45}{mm}$. Bên dưới đường nét đứt ở mức không, khoảng vết âm.
:::

## Các mômen lực lên bánh trước

Khoảng vết quan trọng vì bánh trước và phuộc quay quanh trục lái. Lực tác dụng lên lốp tại điểm tiếp xúc có mômen đối với trục này (@eq:torque). Chỉ thành phần vuông góc với mặt phẳng bánh xe mới có tác dụng. Khi bánh hướng thẳng về phía trước, cánh tay đòn của thành phần đó là khoảng vết pháp tuyến $c_\mathrm{n}$. Khoảng vết đặt điểm tiếp xúc ở sau trục lái. Vì vậy lực đẩy điểm tiếp xúc sang một bên sẽ làm đầu bánh xe quay sang bên kia.

Trước hết, xét lực ngang của mặt đất lên lốp. Giả sử cơn gió từ bên trái đẩy xe sang phải. Lốp không trượt, vì mặt đất giữ nó bằng lực ma sát hướng sang trái, đặt tại điểm tiếp xúc. Lực này đẩy điểm tiếp xúc sang trái, nên đầu bánh xe quay sang phải. Vì vậy bánh xe quay tới khi lăn theo hướng gió đẩy. Ma sát khi rẽ cũng tác dụng lên bánh xe theo cách như thế. Bánh trước của xe đẩy siêu thị cũng vậy. Đẩy xe sang phải, mặt sàn giữ bánh bằng lực hướng sang trái tại điểm tiếp xúc. Trục bánh nằm sau chốt xoay, nên bánh xoay tới khi lăn sang phải, thẳng hàng với chuyển động.

Tiếp theo, xét lực thẳng đứng của mặt đất lên bánh trước, $F_\mathrm{N,F}$, khi xe nghiêng góc $\phi$. Bánh xe cũng nghiêng, nên lực thẳng đứng không còn nằm trong mặt phẳng bánh xe. Thành phần vuông góc với mặt phẳng là $F_\mathrm{N,F}\sin\phi$, và nó đẩy điểm tiếp xúc ra phía ngoài chỗ nghiêng. Điểm tiếp xúc nằm sau trục lái, nên đầu bánh xe quay vào phía nghiêng. Mômen lực đối với trục lái là
$$ \tau = F_\mathrm{N,F}\,c_\mathrm{n}\sin\phi . $$ {#eq:bik-steer-torque}
@fig:bik-steer-torque vẽ hai hình chiếu. @eq:bik-steer-torque đúng cho lốp mỏng, khi bánh hướng thẳng về phía trước. Phuộc và tay lái có trọng lượng nằm trước trục lái. Trọng lượng này thêm một mômen cùng chiều, và ta bỏ qua nó.

::: figure fig:bik-steer-torque {fig=b1-05-steer-torque width=0.85}
Mômen lực của mặt đất lên bánh trước của xe đạp đang nghiêng. (a) Bánh trước nhìn từ phía sau, nghiêng sang trái góc $\phi$. Lực thẳng đứng $F_\mathrm{N,F}$ của mặt đất có thành phần $F_\mathrm{N,F}\sin\phi$ vuông góc với bánh xe, hướng sang phải. (b) Bánh trước nhìn từ trên xuống. Điểm tiếp xúc nằm sau trục lái một đoạn bằng khoảng vết pháp tuyến $c_\mathrm{n}$. Vì thế lực đẩy sang phải làm đầu bánh xe quay sang trái, vào phía nghiêng.
:::

Vậy xe đạp đang nghiêng tự lái vào phía nghiêng. Đó chính là điều ta thấy ở đầu mục, với chiếc xe đứng yên [@fajans2000]. Lái vào phía nghiêng là cách giữ thăng bằng ở @sec:bik-balance-by-steering, nhưng do xe tự làm thay cho người.

Mômen này lớn cỡ nào? Lấy người và xe đạp đường trường có $m = \qty{80}{kg}$, với $40$ phần trăm trọng lượng dồn lên bánh trước. Đây là các giá trị mô hình. Lấy khoảng vết pháp tuyến của @ex:bik-trail. Khi đó $F_\mathrm{N,F} = 0{,}40 \times \qty{80}{kg} \times \const{g} = \qty{314}{N}$. Ở góc nghiêng $5°$,
$$ \tau = \qty{314}{N} \times \qty{0.0544}{m} \times \sin 5° = \qty{1.49}{N m} . $$
Bàn tay đặt trên tay lái, cách trục lái $\qty{0.25}{m}$, giữ được mômen này bằng lực $\qty{1.49}{N m}/\qty{0.25}{m} = \qty{6.0}{N}$, cỡ trọng lượng của $\qty{0.6}{kg}$. Mômen nhỏ, nhưng phuộc quay rất nhẹ, nên vẫn đủ để lái bánh xe.

Khi rẽ đều, người đi xe không cần ghì tay lái chống lại mômen này, vì lúc ấy hai mômen triệt tiêu nhau. Tổng lực của mặt đất chạy dọc theo xe tới khối tâm (@sec:bik-turning). Coi lực lên bánh trước cũng theo đúng hướng đó. Điều này đúng khi mỗi bánh nhận phần ma sát tỉ lệ với tải trọng nó chịu. Khi đó lực nằm trong mặt phẳng bánh xe. Thành phần vuông góc với mặt phẳng là $F_\mathrm{N,F}\sin\phi - F_\mathrm{f,F}\cos\phi$, với $F_\mathrm{f,F} = F_\mathrm{N,F}\tan\phi$ là lực ma sát lên bánh trước. Thành phần này bằng không, nên lực không có mômen đối với trục lái. Trong mô hình này, khi rẽ đều người đi xe chỉ cần cầm hờ tay lái.

## Khoảng vết âm

Khi khoảng vết âm, điểm tiếp xúc nằm trước trục lái. Xe nghiêng thì bánh trước quay ra khỏi phía nghiêng, và cú đẩy ngang làm bánh quay lệch khỏi hướng chuyển động. Trong các thí nghiệm năm 1970, Jones thấy người đi xe có thể giữ thăng bằng hầu hết mọi xe đạp bằng cách lái bằng tay. Nhưng ông không học được cách buông tay lái trên xe có khoảng vết âm [@meijaard2007; @jones1970]. Xe đạp chuẩn, với khoảng vết $\qty{80}{mm}$, tự chạy vững trong một khoảng tốc độ [@meijaard2007]. Dời trục lái của nó về sau cho tới khi khoảng vết âm, giữ nguyên mọi thứ khác, thì mô hình mất khoảng tốc độ này [@kooijman2011].

Vậy có phải khoảng vết giữ cho xe đạp đứng được? Tự nó thì không. Năm 2011, Kooijman và các đồng nghiệp chế tạo một xe đạp có khoảng vết $\qty{-4}{mm}$. Cạnh mỗi bánh xe có thêm một bánh phụ quay ngược chiều, để triệt tiêu chuyển động quay của các bánh. Xe vẫn tự chạy vững khi được đẩy đi, nhờ cách phân bố khối lượng [@kooijman2011]. Vậy khoảng vết có giúp, nhưng nó phối hợp với khối lượng phần đầu xe và các chi tiết thiết kế khác. Một mục sau của chương sẽ bàn về chiếc xe này và các tốc độ mà xe đạp tự chạy vững.

::: check chk:bik-steering-geometry
1. Xe đạp thành phố có góc cổ lái $70°$, độ lệch phuộc $\qty{50}{mm}$ và bánh xe bán kính $\qty{0.34}{m}$. Hãy tìm khoảng vết.
2. Độ lệch phuộc nào cho khoảng vết bằng không, với góc cổ lái $73°$ và bánh xe bán kính $\qty{0.34}{m}$?
3. Vì sao xe đạp nghiêng sang trái lại quay bánh trước sang trái khi tay lái được thả tự do?
:::

---
title: Vật bị lật
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/06-trq-stability.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Tủ sách cao, xe buýt ở khúc cua gấp và người đứng trên xe buýt đang phanh đều có thể bị lật. @sec:cmo-balance đã nêu quy tắc bằng lời: vật bị lật khi đường thẳng đứng qua trọng tâm ra khỏi mặt chân đế. @ex:cmo-box dùng quy tắc đó để tìm góc nghiêng mà tại đó chiếc tủ bị lật. Bây giờ mômen lực cho thấy vì sao quy tắc đó đúng.

## Vì sao vật bị lật

Nghiêng chiếc hộp quanh một cạnh đáy rồi buông tay, @fig:trq-box-tip. Lúc này sàn chỉ chạm vào hộp dọc theo cạnh đó, nên phản lực pháp tuyến và lực ma sát của sàn đặt tại đó. Với trục quay trên cạnh đáy này, hai lực đó không có mômen, và chỉ còn lại trọng lượng. Khi giá của trọng lượng còn nằm trong mặt chân đế, mômen của nó làm hộp quay trở về nằm trên mặt đáy. Khi giá đó vượt qua cạnh đáy, mômen của chính trọng lượng ấy làm hộp lật đổ. Ở giữa hai trường hợp, giá của trọng lượng đi qua cạnh đáy. Khi đó trọng lượng không có cánh tay đòn, và hộp cân bằng trên cạnh đó.

**Góc lật** của một vật là góc nghiêng mà tại đó giá của trọng lượng đi qua mép của mặt chân đế. Trong mục này, $\theta$ là góc đó. Với chiếc hộp đồng chất, có trọng tâm ở chính giữa,
$$ \tan\theta = \frac{\text{nửa bề rộng}}{\text{độ cao của trọng tâm}} . $$
Mặt chân đế rộng và trọng tâm thấp cho góc lật lớn.

::: figure fig:trq-box-tip {fig=s15-09-box-tip width=0.9}
(a) Chiếc hộp nghiêng tới góc lật, với giá của trọng lượng đi qua cạnh đáy. (b) Cũng chiếc hộp đó bị đẩy theo phương ngang ở cạnh trên, đúng lúc nó bắt đầu lật. Hãy nhìn các cánh tay đòn đối với cạnh đáy.
:::

::: example ex:trq-box-tip (Chiếc hộp bị lật)
Chiếc hộp đồng chất rộng \qty{0.40}{m}, cao \qty{1.0}{m}, khối lượng \qty{20}{kg}, đứng trên sàn nằm ngang. (a) Tìm góc lật của hộp. (b) Một lực đẩy nằm ngang ở cạnh trên làm hộp lật. Tìm lực đẩy nhỏ nhất, nếu hộp không trượt. (c) Tìm hệ số ma sát nghỉ nhỏ nhất để hộp không trượt trước khi lật.

Dữ kiện: $w = \qty{0.40}{m}$; $h = \qty{1.0}{m}$; $m = \qty{20}{kg}$; $g = \const{g}$.

Ước lượng: hộp cao gấp hai lần rưỡi bề rộng, nên hộp lật ở khoảng \qty{20}{°}. Trọng lượng, khoảng \qty{200}{N}, có cánh tay đòn bằng một phần năm cánh tay đòn của lực đẩy. Vậy lực đẩy vào khoảng \qty{40}{N}.

*(a) Góc lật.* Trọng tâm cách cạnh bên \qty{0.20}{m} và cao \qty{0.50}{m}, nên
$$ \tan\theta = \frac{\qty{0.20}{m}}{\qty{0.50}{m}} = 0.40 , \qquad \theta = \qty{21.8}{°} , $$
khoảng \qty{22}{°}.

*(b) Lực đẩy.* Đặt trục quay trên cạnh đáy mà hộp bị đẩy về phía đó, vì hộp lật quanh cạnh này. Khi hộp bắt đầu lật, sàn chỉ đẩy tại cạnh đó. Lực đẩy $F$ có cánh tay đòn $h = \qty{1.0}{m}$, còn trọng lượng $F_g = m g = \qty{196.2}{N}$ có cánh tay đòn $w/2 = \qty{0.20}{m}$. Hai mômen lực cân bằng khi
$$ F = \frac{\qty{196.2}{N} \times \qty{0.20}{m}}{\qty{1.0}{m}} = \qty{39}{N} . $$

*(c) Sự trượt.* Cho tới khi hộp lật, lực ma sát cân bằng với lực đẩy \qty{39.2}{N}. Theo @eq:frc-static, điều này cần $\mu_s F_g \ge \qty{39.2}{N}$, nên $\mu_s \ge 0{,}20$.

Đơn vị: $\mathrm{N\,m} \div \mathrm{m} = \mathrm{N}$, còn $\tan\theta$ và $\mu_s$ không có đơn vị.

Kiểm tra: khối lập phương cùng khối lượng và cùng chiều cao lật ở \qty{45}{°} và cần lực đẩy \qty{98}{N}. Trên mặt băng, với $\mu_s$ nhỏ hơn hẳn 0,20, hộp trượt trước khi lật.
:::

## Xe buýt trên bệ nghiêng

Xe buýt bị lật có thể làm nhiều người bị thương, nên ở Anh, luật quy định một phép thử. Xe buýt hai tầng được chất các vật nặng ở chỗ người lái và ở tầng trên, như khi tầng trên chở đầy khách. Xe không được lật khi đặt trên bệ nghiêng \qty{28}{°} về bên nào cũng vậy [@ukpsv1981, regulation 6], @fig:trq-bus-tilt. Người ta chỉ chất tải lên tầng trên, vì như vậy trọng tâm lên cao nhất có thể.

Lấy khoảng cách giữa bánh xe bên trái và bánh xe bên phải là \qty{2.0}{m}. Giá của trọng lượng đi qua các bánh xe phía thấp khi $\tan\qty{28}{°} = \qty{1.0}{m}/H$, trong đó $H$ là độ cao của trọng tâm. Vậy trọng tâm phải nằm thấp hơn
$$ H = \frac{\qty{1.0}{m}}{\tan\qty{28}{°}} = \qty{1.9}{m} . $$
Trong mô hình đơn giản này, xe buýt là vật rắn. Ở xe buýt thật, lò xo và lốp phía thấp bị nén lại, nên thân xe nghiêng thêm một chút. Khi đó trọng tâm còn phải thấp hơn nữa một chút.

::: figure fig:trq-bus-tilt {fig=s15-09-bus-tilt width=0.8}
Xe buýt hai tầng nhìn từ phía sau, đặt trên bệ nghiêng, với trọng tâm và giá của trọng lượng. Hãy nhìn chỗ giá đó gặp mặt bệ: ở phía trong các bánh xe phía thấp.
:::

## Đứng dạng chân

Trên xe buýt đang phanh hay rẽ, mặt chân đế của bạn là phần sàn dưới và giữa hai bàn chân. Hãy đặt hai chân cách xa nhau theo hướng của cú giật. Khi đó giá của trọng lượng phải dời xa hơn mới ra khỏi mặt chân đế. Hãy khuỵu gối, trọng tâm của bạn hạ thấp, và góc lật lại tăng thêm. Võ sĩ judo đứng tấn rộng và thấp cũng vì lí do đó. Để quật ngã đối thủ, võ sĩ judo trước hết kéo giá trọng lượng của đối thủ ra quá mũi chân. Sau đó chính trọng lượng của đối thủ làm cơ thể người đó quay và đổ xuống.

::: check chk:trq-stability
1. Thùng hàng đồng chất rộng \qty{0.60}{m}, cao \qty{1.2}{m}. Tìm góc lật của thùng.
2. Chiếc hộp bị nghiêng lên một cạnh đáy. Vì sao phản lực pháp tuyến và lực ma sát của sàn không có mômen đối với cạnh đó?
3. Chiếc tủ đồng chất \qty{30}{kg} rộng \qty{0.50}{m}, cao \qty{1.5}{m}. Tìm lực đẩy nằm ngang nhỏ nhất ở cạnh trên làm tủ lật, nếu tủ không trượt.
4. Vì sao phép thử nghiêng chất tải lên tầng trên của xe buýt mà không chất lên tầng dưới?
5. Vì sao người đứng trên xe buýt đang chạy giữ hai chân cách xa nhau và hai đầu gối hơi khuỵu?
:::

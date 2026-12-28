---
title: Lực đặt xiên góc
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/02-trq-angle.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Con ốc nằm sau một đường ống thường không chừa chỗ để đẩy vuông góc với cờ lê. Bạn đẩy ở chỗ tay đặt vừa, xiên góc với cán. Lực đẩy xiên có làm con ốc quay kém hơn không, và kém hơn bao nhiêu?

## Hai cách tìm cùng một mômen lực

Cho lực $F$ tác dụng tại một điểm cách trục quay một khoảng $r$, @fig:trq-angle. Gọi $\theta$ là góc giữa lực và đường thẳng nối trục quay với điểm đó. Hãy vẽ giá của lực, rồi vẽ từ trục quay một đường thẳng vuông góc với giá. Ta được một tam giác vuông có cạnh huyền là $r$, và cánh tay đòn là cạnh đối của góc $\theta$. Khi đó sin ở @sec:fan-sine-cosine (xem thêm math3:S19, Chương 1) cho cánh tay đòn,
$$ r_\perp = r\sin\theta . $$ {#eq:trq-lever-arm}
Thay biểu thức này vào @eq:trq-torque, ta được mômen lực
$$ \tau = rF\sin\theta . $$ {#eq:trq-angle}

Tích này còn có cách hiểu thứ hai, @fig:trq-angle (b). Hãy tách lực thành hai thành phần: một dọc theo đường thẳng nối từ trục quay, một vuông góc với đường đó. Thành phần dọc theo đường đó, $F\cos\theta$, hướng vào trục quay hoặc ra xa trục quay. Giá của nó đi qua trục quay, nên mômen của nó bằng không. Thành phần vuông góc là $F\sin\theta$, và cánh tay đòn của nó là $r$. Mômen của thành phần này, $r \times F\sin\theta$, chính là toàn bộ mômen lực. Hãy dùng cách hiểu nào hợp với hình vẽ. Cánh tay đòn dễ dùng hơn với lực có giá dễ vẽ, chẳng hạn trọng lượng hướng thẳng xuống. Thành phần vuông góc dễ dùng hơn với lực cho theo một góc so với thanh hay cán.

Góc quyết định độ lớn. Ở \qty{90}{°}, $\sin\theta = 1$ và mômen lực lớn nhất, bằng $rF$. Ở \qty{0}{°} hay \qty{180}{°}, lực hướng dọc theo đường thẳng qua trục quay, $\sin\theta = 0$, và mômen lực bằng không.

::: example ex:trq-spanner-angle (Lực đẩy xiên góc)
Bạn đẩy cờ lê của @ex:trq-spanner với cùng lực \qty{40}{N} tại cùng điểm, cách trục \qty{0.25}{m}, nhưng hợp với cán góc \qty{60}{°}, @fig:trq-angle. Tìm mômen lực theo cả hai cách, nhìn từ phía trước.

Dữ kiện: $F = \qty{40}{N}$; $r = \qty{0.25}{m}$; $\theta = \qty{60}{°}$.

Ước lượng: lực đẩy không lệch xa góc vuông, nên mômen lực nhỏ hơn một chút so với \qty{10}{N m} của @ex:trq-spanner.

*Dùng cánh tay đòn.* Theo @eq:trq-lever-arm, $r_\perp = r\sin\theta = \qty{0.25}{m} \times \sin\qty{60}{°} = \qty{0.217}{m}$. Khi đó $\tau = F r_\perp = \qty{40}{N} \times \qty{0.217}{m} = \qty{8.7}{N m}$.

*Dùng thành phần vuông góc.* Thành phần của lực vuông góc với cán là $F\sin\theta = \qty{40}{N} \times \sin\qty{60}{°} = \qty{34.6}{N}$, với cánh tay đòn $r$. Khi đó $\tau = \qty{34.6}{N} \times \qty{0.25}{m} = \qty{8.7}{N m}$.

Trước khi làm tròn, cả hai cách đều cho
$$ \tau = rF\sin\theta = \qty{0.25}{m} \times \qty{40}{N} \times \sin\qty{60}{°} = \qty{8.66}{N m} , $$
tức \qty{8.7}{N m} khi làm tròn tới hai chữ số. Lực đẩy làm con ốc quay ngược chiều kim đồng hồ, nên $\tau = +\qty{8.7}{N m}$.

Đơn vị: $\mathrm{m} \times \mathrm{N} = \mathrm{N\,m}$; sin không có đơn vị.

Kiểm tra: ở \qty{90}{°}, $\sin\theta = 1$ và mômen lực bằng \qty{10}{N m}, như ở @ex:trq-spanner. Ở \qty{0}{°}, lực đẩy hướng dọc theo cán vào trục quay và không có mômen. Lực đẩy ở \qty{60}{°} giữ được 87 phần trăm mômen lực lớn nhất.
:::

::: figure fig:trq-angle {fig=s15-09-angle width=0.9}
Lực đẩy hợp với cán cờ lê góc 60°. (a) Cánh tay đòn là khoảng cách từ trục quay tới giá nét đứt của lực đẩy, đo theo phương vuông góc. (b) Lực đẩy được tách thành một thành phần dọc theo cán và một thành phần vuông góc với cán. Chỉ thành phần vuông góc làm con ốc quay.
:::

## Mômen lực theo góc

@fig:trq-sine là đồ thị mômen của lực đẩy này theo góc của lực. Đường cong là đường hình sin, có đỉnh tại $rF = \qty{10}{N m}$. Đường cong đi lên nhanh từ \qty{0}{°}, thoải dần gần \qty{90}{°} rồi đi xuống lại không ở \qty{180}{°}. Gần đỉnh, đường cong phẳng, nên lực đẩy lệch khỏi góc vuông một chút chỉ mất ít mômen lực. Lực đẩy hợp với cán một góc nhỏ thì phí phần lớn lực. Với cánh cửa cũng vậy. Kéo tay nắm theo góc \qty{30}{°} so với cánh cửa, bạn chỉ được một nửa mômen lực so với khi kéo vuông góc.

::: figure fig:trq-sine {fig=s15-09-sine width=0.6}
Mômen của lực đẩy 40 N, cách trục 0,25 m, theo góc giữa lực và cán. Hãy nhìn đỉnh phẳng gần 90° và các chấm ở 60° và 90°.
:::

Mômen lực tổng tác dụng lên vật làm vật quay nhanh hơn, như Chương 10 sẽ trình bày. Vật đứng yên cần các mômen lực triệt tiêu nhau, và @sec:trq-balance biến ý này thành các điều kiện cân bằng. Ở trình độ đại học, mômen lực trở thành một vectơ dọc theo trục quay, như ở Chương 8 và Chương 10 của Tập M1.

::: check chk:trq-angle
1. Lực \qty{50}{N} tác dụng cách trục quay \qty{0.40}{m}, hợp góc \qty{30}{°} với đường thẳng nối từ trục quay. Tìm mômen lực.
2. Tìm cánh tay đòn của lực ở câu 1.
3. Cho biết góc mà tại đó lực đẩy cho mômen lực lớn nhất, và các góc mà tại đó lực không có mômen.
4. Hai lực đẩy cùng độ lớn tác dụng tại cùng một điểm. Một lực hợp góc \qty{30}{°}, lực kia hợp góc \qty{150}{°} với đường thẳng nối từ trục quay. So sánh mômen của hai lực.
5. Bạn kéo tay nắm cửa cách bản lề \qty{0.75}{m} với lực \qty{20}{N}, hợp với cánh cửa góc \qty{60}{°}. Tìm mômen lực đối với bản lề.
:::

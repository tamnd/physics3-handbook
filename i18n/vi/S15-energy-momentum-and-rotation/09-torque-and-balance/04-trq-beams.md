---
title: Dầm và cánh tay
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/04-trq-beams.md
source_hash: "158fd140"
translator: agent
reviewed_by: ""
---

Người thợ xây cần biết mỗi giá đỡ của thanh dầm đẩy mạnh đến đâu. Người thợ mộc cần biết con vít phải giữ chặt đến đâu, còn bác sĩ cần biết cơ bắp kéo mạnh đến đâu. Cả ba câu trả lời đều đến từ hai điều kiện ở @sec:trq-balance, và lần nào cách làm cũng giống nhau:

1. Vẽ vật và mọi lực tác dụng lên vật, mỗi lực vẽ tại điểm đặt của nó.
2. Đặt trục quay tại chỗ có một lực chưa biết tác dụng.
3. Dùng cân bằng mômen lực, @eq:trq-torque-balance, để tìm một ẩn.
4. Dùng cân bằng lực, @eq:trq-force-balance, để tìm các ẩn còn lại.

Ta làm theo các bước này cho ba vật, từ tấm ván tới chính cánh tay của bạn.

## Tấm ván trên hai giá đỡ

Người thợ sơn đứng trên tấm ván đặt trên hai giá đỡ, và mỗi giá đỡ đẩy tấm ván lên. Trọng lượng của tấm ván đặt tại điểm giữa ván. Người thợ sơn đè xuống chỗ người đó đứng, với lực bằng trọng lượng của chính người đó. @fig:trq-plank vẽ tấm ván và giản đồ lực của nó. Vì sao đặt trục quay tại một giá đỡ? Lực đẩy của giá đỡ đó chưa biết, và khi trục quay đặt ở đó, lực này bị loại ra. Khi đó phương trình cân bằng mômen lực chỉ còn một ẩn, là lực đẩy của giá đỡ kia.

::: example ex:trq-plank (Người thợ sơn trên tấm ván)
Tấm ván đồng chất dài \qty{4.0}{m}, khối lượng \qty{20}{kg}, đặt trên hai giá đỡ ở hai đầu. Người thợ sơn \qty{70}{kg} đứng cách đầu trái \qty{1.0}{m}. Tìm lực đẩy lên của mỗi giá đỡ.

Dữ kiện: $L = \qty{4.0}{m}$; tấm ván $M = \qty{20}{kg}$; người thợ sơn $m = \qty{70}{kg}$ ở $x = \qty{1.0}{m}$ tính từ đầu trái; $g = \const{g}$.

Ước lượng: mỗi giá đỡ chịu một nửa tấm ván, khoảng \qty{100}{N}. Người thợ sơn đứng ở một phần tư chiều dài ván. Vậy giá đỡ gần người thợ hơn chịu khoảng ba phần tư trọng lượng của người thợ, khoảng \qty{520}{N}. Dự kiến khoảng \qty{620}{N} ở bên trái và \qty{270}{N} ở bên phải.

*Các trọng lượng.* Trọng lượng của tấm ván là $Mg = \qty{196}{N}$, đặt tại điểm giữa, và của người thợ sơn là $mg = \qty{687}{N}$.

*Trục quay tại giá đỡ bên trái.* Khi đó lực đẩy $F_\text{L}$ của giá đỡ bên trái không có mômen. Nhìn từ phía trước, lực đẩy $F_\text{R}$ của giá đỡ bên phải làm tấm ván quay ngược chiều kim đồng hồ. Cả hai trọng lượng làm ván quay cùng chiều kim đồng hồ:
$$ F_\text{R} L - Mg\, \frac{L}{2} - mg\, x = 0 , $$
$$ F_\text{R} = \frac{Mg\, L/2 + mg\, x}{L} = \frac{\qty{1079}{N m}}{\qty{4.0}{m}} = \qty{270}{N} . $$

*Cân bằng lực.* Tổng các lực đẩy lên bằng tổng các trọng lượng:
$$ F_\text{L} = Mg + mg - F_\text{R} = \qty{613}{N} . $$

Đơn vị: $\mathrm{N\,m} \div \mathrm{m} = \mathrm{N}$.

Kiểm tra: lấy trục quay tại giá đỡ bên phải. Khi đó $F_\text{L} \times \qty{4.0}{m} = \qty{687}{N} \times \qty{3.0}{m} + \qty{196}{N} \times \qty{2.0}{m}$, và lại được $F_\text{L}$ bằng \qty{613}{N}. Giá đỡ gần người thợ sơn hơn đẩy mạnh hơn. Nếu người thợ sơn đứng ở điểm giữa, mỗi giá đỡ chịu một nửa tổng trọng lượng, \qty{441}{N}.
:::

::: figure fig:trq-plank {fig=s15-09-plank width=0.9}
(a) Người thợ sơn trên tấm ván. (b) Giản đồ lực của tấm ván, với trục quay tại giá đỡ bên trái.
:::

Các bước này cũng dùng được cho cây cầu trên hai trụ hay cái bàn trên các chân bàn. Xe tải nặng ở gần một đầu cầu đè nhiều nhất lên trụ gần nó. Người thợ sơn cũng đè nhiều nhất lên giá đỡ gần người đó hơn.

## Giá sách trên giá đỡ chữ L

Giá sách gắn tường được đặt trên các giá đỡ chữ L (ke). Mỗi giá đỡ được bắt vít vào tường ở phía trên, còn đầu dưới của nó tì vào tường, @fig:trq-shelf. Vật trên giá sách có xu hướng làm giá đỡ quay quanh đầu dưới, ra xa tường. Vì vậy con vít trên cùng phải kéo giá đỡ về phía tường, trong khi tường đẩy đầu dưới ra ngoài.

Xét giá đỡ nhẹ chịu vật nặng \qty{40}{N}, cách tường \qty{0.15}{m}. Con vít trên cùng cao hơn đầu dưới \qty{0.10}{m}. Đặt trục quay tại đầu dưới, nơi lực đẩy của tường tác dụng. Con vít cũng đỡ giá đỡ lên, nhưng lực đó tác dụng dọc theo tường, đi qua trục quay, nên không có mômen. Vật nặng gây ra mômen \qty{6.0}{N m}, và lực kéo $F_T$ của con vít phải cân bằng mômen này:
$$ F_T = \frac{\qty{40}{N} \times \qty{0.15}{m}}{\qty{0.10}{m}} = \qty{60}{N} . $$
Con vít kéo mạnh hơn lực đè xuống của vật nặng. Theo @eq:trq-force-balance, tường cũng đẩy đầu dưới ra ngoài với lực \qty{60}{N}. Nếu con vít chỉ cao bằng một nửa, lực kéo tăng gấp đôi, lên \qty{120}{N}. Vậy giá đỡ cao thì nhẹ nhàng hơn cho con vít và cho tường. Cánh cửa trên bản lề cũng có cặp lực như vậy. Trọng lượng của cửa kéo bản lề trên ra khỏi khung cửa và ép bản lề dưới vào khung.

::: figure fig:trq-shelf {fig=s15-09-shelf width=0.6}
Giá đỡ dưới giá sách, nhìn từ bên cạnh, với các lực làm nó quay. Trục quay ở đầu dưới của giá đỡ.
:::

## Cẳng tay và cơ nhị đầu

Hãy cầm một cái túi trong tay, cẳng tay nằm ngang. Khi đó cẳng tay là đòn bẩy loại thứ ba. Khuỷu tay là điểm tựa, vật nặng ở trong bàn tay, và cơ nhị đầu (cơ bắp tay trước) kéo ở giữa hai điểm đó. Cơ nhị đầu bám vào cẳng tay chỉ cách khuỷu tay vài xentimét [@urone2022, Section 9.6]. Cánh tay đòn của cơ ngắn, nên lực kéo của nó phải lớn. Mô hình của ta đơn giản: một cơ duy nhất kéo thẳng lên, và các số liệu là điển hình cho người lớn.

::: example ex:trq-biceps (Cơ nhị đầu)
Cẳng tay nằm ngang và giữ cái túi \qty{5.0}{kg} trong bàn tay, cách khuỷu tay \qty{0.35}{m}, @fig:trq-forearm. Cơ nhị đầu kéo thẳng lên, cách khuỷu tay \qty{0.040}{m}. Cẳng tay và bàn tay có khối lượng \qty{1.5}{kg}, với trọng tâm cách khuỷu tay \qty{0.15}{m}. Tìm lực kéo của cơ nhị đầu và lực tại khuỷu tay.

Dữ kiện: túi $m = \qty{5.0}{kg}$ ở $r = \qty{0.35}{m}$; cẳng tay $m_\text{a} = \qty{1.5}{kg}$ ở $r_\text{a} = \qty{0.15}{m}$; cơ nhị đầu ở $r_\text{B} = \qty{0.040}{m}$; $g = \const{g}$.

Ước lượng: túi ở xa khuỷu tay khoảng gấp 9 lần cơ nhị đầu. Vậy cơ nhị đầu phải kéo với lực khoảng 9 lần trọng lượng của túi, khoảng \qty{450}{N}, cộng thêm một chút cho cẳng tay.

*Trục quay tại khuỷu tay.* Khi đó lực của khuỷu tay tác dụng lên cẳng tay không có mômen. Nhìn như ở @fig:trq-forearm, lực kéo $F_\text{B}$ của cơ nhị đầu làm cẳng tay quay ngược chiều kim đồng hồ. Hai trọng lượng làm cẳng tay quay cùng chiều kim đồng hồ:
$$ F_\text{B}\, r_\text{B} = m g\, r + m_\text{a} g\, r_\text{a} , $$
$$ F_\text{B} = \frac{(m r + m_\text{a} r_\text{a})\, g}{r_\text{B}} = \qty{484}{N} . $$

*Cân bằng lực.* Cơ nhị đầu kéo lên với lực lớn hơn nhiều so với hai trọng lượng, có tổng là \qty{63.8}{N}. Vì vậy khuỷu tay phải đẩy cẳng tay xuống:
$$ F_\text{E} = F_\text{B} - (m + m_\text{a})\, g = \qty{421}{N} . $$

Đơn vị: $\mathrm{kg\,m} \times \mathrm{m/s^2} \div \mathrm{m} = \mathrm{N}$.

Kiểm tra: cơ nhị đầu kéo với lực khoảng 10 lần trọng lượng của túi. Khi bàn tay không cầm gì, cơ chỉ kéo với lực \qty{55}{N}. Nếu cơ nhị đầu bám vào cẳng tay ở xa khuỷu tay hơn, nó sẽ cần lực nhỏ hơn.
:::

::: figure fig:trq-forearm {fig=s15-09-forearm width=0.6}
Cẳng tay giữ nằm ngang, nhìn từ bên cạnh, với khuỷu tay là trục quay. Các mũi tên không vẽ theo tỉ lệ.
:::

Cẳng tay có vẻ là một đòn bẩy kém, nhưng nó đổi lấy tốc độ. Bàn tay ở xa khuỷu tay khoảng gấp 9 lần cơ nhị đầu. Vì vậy khi cơ nhị đầu co ngắn \qty{1}{cm}, bàn tay nâng lên khoảng \qty{9}{cm} trong cùng thời gian. Một cú co ngắn của cơ khoẻ cho bàn tay vung nhanh và rộng. Hàm của bạn và chiếc cần câu cầm bằng hai tay cũng là đòn bẩy cùng loại, và chúng cũng đổi lực lấy tốc độ.

Mọi vật trong mục này đều đứng yên, vì hợp lực và mômen lực tổng tác dụng lên chúng bằng không. Khi mômen lực tổng khác không, vật bắt đầu quay nhanh dần hoặc chậm dần. Chương 10 của tập này nghiên cứu chuyển động quay đó. Ở trình độ đại học, Tập M1 Cơ học trình bày mômen lực ở Chương 8 và tĩnh học ở Chương 10, có dùng vectơ.

::: check chk:trq-beams
1. Tấm ván nhẹ dài \qty{3.0}{m} đặt trên hai giá đỡ ở hai đầu, với vật nặng \qty{600}{N} ở điểm giữa. Tìm lực đẩy của mỗi giá đỡ.
2. Bây giờ vật nặng đó đặt cách đầu trái \qty{1.0}{m}. Tìm lực đẩy của mỗi giá đỡ.
3. Giá đỡ nhẹ chịu vật nặng \qty{40}{N}, cách tường \qty{0.15}{m}. Con vít trên cùng cao hơn đầu dưới \qty{0.20}{m}. Tìm lực kéo của con vít.
4. Vì sao cơ nhị đầu kéo với lực lớn hơn nhiều so với trọng lượng vật cầm trong tay?
5. Cẳng tay nhẹ giữ vật \qty{2.0}{kg} trong bàn tay, cách khuỷu tay \qty{0.30}{m}. Cơ nhị đầu kéo thẳng lên, cách khuỷu tay \qty{0.040}{m}. Tìm lực kéo của cơ.
:::

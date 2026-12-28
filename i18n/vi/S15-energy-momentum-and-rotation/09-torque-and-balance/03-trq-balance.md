---
title: Hai điều kiện cân bằng
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/03-trq-balance.md
source_hash: "51df5b79"
translator: agent
reviewed_by: ""
---

Giá sách, cây cầu và con mèo ngủ trên bờ tường đều nằm yên tại chỗ. Không phần nào của chúng bắt đầu chuyển động, và không phần nào bắt đầu quay. Trong mục này, ta tìm hai quy tắc mà mọi vật đứng yên đều tuân theo. Sau đó ta dùng chúng để làm cân bằng bập bênh và để bẩy một hòn đá nặng bằng xà beng.

## Hợp lực bằng không là chưa đủ

Ở Tập S14, vật ở trạng thái cân bằng khi hợp lực tác dụng lên nó bằng không, @sec:inr-equilibrium. Khi đó khối tâm của vật không nhanh lên, không chậm lại và không đổi hướng. Nhưng hợp lực bằng không không ngăn được vật quay. Hãy đặt một cây thước nằm trên mặt bàn. Đẩy một đầu ra xa bạn và kéo đầu kia về phía bạn với lực bằng như thế, @fig:trq-couple. Hai lực triệt tiêu nhau nên hợp lực bằng không, vậy mà cây thước vẫn quay tròn.

Hai lực tác dụng dọc theo hai giá khác nhau, nên mômen của chúng không triệt tiêu nhau. Xét hai lực \qty{5.0}{N} ở hai đầu một thanh dài \qty{0.40}{m}. Đối với trung điểm, mỗi lực có cánh tay đòn \qty{0.20}{m} và mômen \qty{1.0}{N m}. Cả hai lực đều làm thanh quay ngược chiều kim đồng hồ, nên mômen lực tổng bằng \qty{2.0}{N m}. Đối với một đầu thanh, lực ở đầu đó không có cánh tay đòn. Lực kia có cánh tay đòn \qty{0.40}{m}, và mômen lực tổng lại bằng \qty{2.0}{N m}. Cặp lực như vậy làm vật quay nhưng không làm thay đổi chuyển động của khối tâm.

::: figure fig:trq-couple {fig=s15-09-couple width=0.5}
Hai lực bằng nhau và ngược chiều, nằm trên hai giá khác nhau. Hợp lực bằng không, nhưng cả hai lực đều làm thanh quay theo cùng một chiều.
:::

## Hai điều kiện

Vật ở trạng thái **cân bằng tĩnh** khi nó đứng yên và tiếp tục đứng yên: vật không dịch chuyển và không quay. Với vật rắn có mọi lực nằm trong một mặt phẳng, phải có đủ hai điều kiện:
$$ F_\text{net} = 0 $$ {#eq:trq-force-balance}
$$ \tau_\text{net} = 0 $$ {#eq:trq-torque-balance}
Điều kiện thứ nhất đúng cho từng phương. Các lực hướng lên cân bằng với các lực hướng xuống, và các lực hướng sang trái cân bằng với các lực hướng sang phải. Trong điều kiện thứ hai, ta cộng các mômen lực đối với một trục quay, kèm theo dấu. Như ở @sec:trq-turning-effect, nhìn từ phía trước, mômen ngược chiều kim đồng hồ là dương, mômen cùng chiều kim đồng hồ là âm.

Trọng lượng của vật đặt tại trọng tâm của vật, @sec:cmo-balance. Vậy cánh tay đòn của trọng lượng là khoảng cách từ trục quay đến đường thẳng đứng qua điểm đó. Phải dùng trục quay nào để tính các mômen lực? Trục nào cũng được. Nếu hợp lực bằng không và mômen lực tổng bằng không đối với một trục, thì nó bằng không đối với mọi trục. Ở đây ta không chứng minh điều này, nhưng thanh ở @fig:trq-couple cho thấy một phần của nó. Ở đó mômen lực tổng đối với trung điểm và đối với một đầu thanh là như nhau.

## Chọn trục quay

Được tự do chọn trục quay là một công cụ. Hãy đặt trục quay tại chỗ có một lực chưa biết tác dụng. Khi đó lực này không có cánh tay đòn và không có mômen, nên nó biến mất khỏi @eq:trq-torque-balance. Phương trình cân bằng mômen lực khi đó có ít ẩn hơn, thường chỉ còn một ẩn. Sau đó, @eq:trq-force-balance cho lực tại trục quay. Với một bài toán mới, trước hết hãy đánh dấu các lực chưa biết trên giản đồ lực, @sec:trd-fbd. Sau đó đặt trục quay tại một trong các lực đó.

## Bập bênh

Trong @ex:cmo-seesaw, điểm tựa nằm ngay dưới khối tâm của hai em bé, và mômen lực giải thích vì sao như vậy là đúng. Trọng lượng của mỗi em làm tấm ván quay quanh điểm tựa. Một em làm ván quay ngược chiều kim đồng hồ, em kia làm ván quay cùng chiều kim đồng hồ. Tấm ván cân bằng khi hai mômen lực có độ lớn bằng nhau:
$$ F_{g1} r_1 = F_{g2} r_2 , $$
trong đó $r_1$ và $r_2$ là khoảng cách từ hai em tới điểm tựa. Trọng lượng của tấm ván đồng chất đặt tại điểm giữa ván. Khi điểm tựa ở điểm giữa, trọng lượng đó không có cánh tay đòn, nên không góp gì vào các mômen lực.

Nhiều học sinh nghĩ rằng vật cân bằng tại điểm mà khối lượng ở hai bên bằng nhau. Một nghiên cứu trên hơn một nghìn sinh viên đại học cho thấy nhiều người có quan niệm này [@ortiz2005]. Bập bênh cho thấy cánh tay đòn cũng quan trọng như khối lượng.

::: example ex:trq-seesaw (Làm cân bằng bập bênh)
Tấm ván đồng chất dài \qty{5.0}{m}, khối lượng \qty{20}{kg}, quay quanh điểm tựa ở chính giữa, @fig:trq-seesaw. Một em bé \qty{40}{kg} ngồi cách điểm tựa \qty{1.8}{m} về bên trái. Em bé \qty{30}{kg} phải ngồi ở đâu bên phải để tấm ván cân bằng? Điểm tựa tác dụng lên tấm ván một lực bằng bao nhiêu? Lấy trục quay tại điểm tựa, chiều dương là ngược chiều kim đồng hồ khi nhìn từ phía trước.

Dữ kiện: $m_1 = \qty{40}{kg}$ ở $r_1 = \qty{1.8}{m}$; $m_2 = \qty{30}{kg}$; tấm ván $m_\text{b} = \qty{20}{kg}$; $g = \const{g}$.

Ước lượng: em nhẹ hơn phải ngồi xa hơn, theo tỉ số hai khối lượng. Bốn phần ba của \qty{1.8}{m} là khoảng \qty{2.4}{m}.

*Em thứ nhất.* Trọng lượng của em là $F_{g1} = m_1 g = \qty{392}{N}$. Lực này đặt bên trái điểm tựa và làm tấm ván quay ngược chiều kim đồng hồ:
$$ \tau_1 = F_{g1} r_1 = \qty{392}{N} \times \qty{1.8}{m} = \qty{706}{N m} . $$

*Em thứ hai.* Trọng lượng $F_{g2} = m_2 g = \qty{294}{N}$ làm tấm ván quay cùng chiều kim đồng hồ, với mômen $-F_{g2} r_2$. Theo @eq:trq-torque-balance, tổng hai mômen lực bằng không, nên
$$ r_2 = \frac{\tau_1}{F_{g2}} = \frac{\qty{706}{N m}}{\qty{294}{N}} = \qty{2.4}{m} . $$
Em ngồi cách điểm tựa \qty{2.4}{m} về bên phải, vẫn nằm trong nửa tấm ván dài \qty{2.5}{m}.

*Điểm tựa.* Trọng lượng của tấm ván đặt tại điểm tựa, nên không có mômen đối với điểm tựa. Theo @eq:trq-force-balance, điểm tựa đẩy lên bằng tổng trọng lượng:
$$ F_\text{P} = (m_1 + m_2 + m_\text{b})\, g = \qty{883}{N} . $$

Đơn vị: $\mathrm{N\,m} \div \mathrm{N} = \mathrm{m}$.

Kiểm tra: $\qty{40}{kg} \times \qty{1.8}{m} = \qty{72}{kg m}$ và $\qty{30}{kg} \times \qty{2.4}{m} = \qty{72}{kg m}$, đúng quy tắc của @ex:cmo-seesaw. Hai em nặng bằng nhau sẽ ngồi cách đều điểm tựa. Với tấm ván nhẹ, điểm tựa chỉ đỡ hai em, \qty{687}{N}.
:::

Trong hình động của @fig:trq-seesaw, bạn có thể đặt hai em ở bất kì đâu trên tấm ván. Khi đó bạn thấy các mômen lực và độ nghiêng của ván thay đổi.

::: figure fig:trq-seesaw {fig=s15-09-seesaw width=0.9 interactive=trq-seesaw}
Bập bênh của ví dụ ở trạng thái cân bằng. Trọng lượng của mỗi em hướng thẳng xuống, đi qua giữa người em đó, và trục quay ở điểm tựa.
:::

## Đòn bẩy

Thanh cứng quay quanh một điểm tựa gọi là **đòn bẩy**. Một lực nhỏ, gọi là lực tác dụng, có thể cân bằng lực lớn của vật nặng. Điều này xảy ra khi lực tác dụng có cánh tay đòn dài hơn. Có ba loại đòn bẩy, phân theo thứ tự của điểm tựa, vật nặng và lực tác dụng dọc theo thanh, @fig:trq-levers. Ở loại thứ nhất, điểm tựa nằm giữa vật nặng và lực tác dụng, như ở bập bênh, xà beng hay cái kéo. Ở loại thứ hai, vật nặng nằm ở giữa, như ở xe cút kít hay cái kẹp hạt dẻ. Ở loại thứ ba, lực tác dụng nằm ở giữa, như ở cẳng tay của bạn hay cái nhíp.

Xét xà beng có hòn đá đè lên với lực \qty{800}{N}, cách điểm tựa \qty{0.15}{m}. Đối với điểm tựa, vật nặng gây ra mômen lực \qty{120}{N m}. Khi đó lực tác dụng cách điểm tựa \qty{1.2}{m} chỉ cần bằng \qty{100}{N} là cân bằng được. Tuy vậy, đòn bẩy không cho không thứ gì. Khi thanh quay, đầu có lực tác dụng đi được quãng đường gấp 8 lần đầu có vật nặng. Đòn bẩy loại thứ ba thì ngược lại. Lực tác dụng lớn hơn lực của vật nặng, nhưng vật nặng đi xa hơn và nhanh hơn.

::: figure fig:trq-levers {fig=s15-09-levers width=1}
Ba loại đòn bẩy. Mỗi loại được gọi tên theo bộ phận nằm giữa hai bộ phận kia.
:::

::: check chk:trq-balance
1. Hai lực \qty{3.0}{N} bằng nhau và ngược chiều tác dụng lên cây thước, dọc theo hai giá cách nhau \qty{0.20}{m}. Tìm hợp lực và mômen lực tổng.
2. Em bé \qty{30}{kg} ngồi cách điểm giữa bập bênh \qty{2.0}{m}, và điểm tựa ở điểm giữa. Em bé \qty{40}{kg} phải ngồi ở đâu để cân bằng với em kia?
3. Vì sao ta thường đặt trục quay tại điểm có một lực chưa biết tác dụng?
4. Cho biết loại đòn bẩy của cái kéo, của xe cút kít và của cái nhíp.
5. Xà beng nâng vật nặng \qty{600}{N} đặt cách điểm tựa \qty{0.10}{m}. Tìm lực tác dụng cần đặt cách điểm tựa \qty{1.5}{m}.
:::

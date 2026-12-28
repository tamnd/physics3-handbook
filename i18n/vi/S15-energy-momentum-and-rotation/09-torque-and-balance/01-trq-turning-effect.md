---
title: Tác dụng làm quay của lực
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/01-trq-turning-effect.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy dùng một ngón tay đẩy mở cửa. Đẩy ở tay nắm cửa, cửa quay ra dễ dàng. Đẩy ở khoảng giữa tay nắm và bản lề, bạn phải đẩy mạnh hơn. Đẩy ngay tại bản lề, cửa hoàn toàn không quay. Cùng một lực đặt ở chỗ khác nhau thì có tác dụng khác nhau, và mục này đo tác dụng đó bằng một con số.

## Mômen lực và cánh tay đòn

Hãy nhìn cánh cửa từ trên xuống, @fig:trq-door. Cửa quay quanh một đường thẳng cố định đi qua các bản lề, gọi là trục quay. Trong hình vẽ nhìn dọc theo trục quay, trục được đánh dấu bằng một hình tròn nhỏ có chấm ở giữa. Ta coi cánh cửa là vật rắn: cửa không bị uốn cong, nên mọi điểm của cửa cùng quay với nhau.

Đẩy cửa bằng lực \qty{20}{N} theo phương vuông góc với cánh cửa. Ở tay nắm cửa, cách bản lề \qty{0.75}{m}, cửa quay nhanh. Ở giữa cửa, cách bản lề \qty{0.40}{m}, cũng lực đẩy đó làm cửa quay chậm hơn. Ở bản lề, lực đẩy chỉ ép cánh cửa vào các bản lề. Các bản lề đẩy ngược lại cánh cửa, nhưng các lực này cũng nằm trên những đường thẳng đi qua trục quay.

::: figure fig:trq-door {fig=s15-09-door width=0.85 interactive=trq-door}
Cánh cửa nhìn từ trên xuống, được đẩy bằng cùng một lực ở tay nắm cửa, ở giữa cửa và ở bản lề. Hãy nhìn tác dụng làm quay nhỏ dần khi lực đẩy dời về phía bản lề.
:::

Tác dụng làm quay của lực đối với một trục quay là **mômen lực** $\tau$ của lực đó. Kí hiệu $\tau$ là chữ cái Hi Lạp tau. Hãy vẽ giá của lực: đường thẳng đi qua điểm đặt của lực, theo phương của lực. Khoảng cách từ trục quay tới đường thẳng này, đo theo phương vuông góc với nó, là **cánh tay đòn** $r_\perp$ của lực. Mômen lực bằng lực nhân với cánh tay đòn của lực [@urone2022, Section 9.2]:
$$ \tau = F r_\perp . $$ {#eq:trq-torque}
Ở tay nắm cửa, $\tau = \qty{20}{N} \times \qty{0.75}{m} = \qty{15}{N m}$. Ở giữa cửa, $\tau = \qty{20}{N} \times \qty{0.40}{m} = \qty{8.0}{N m}$.

Ở bản lề, giá của lực đẩy đi qua trục quay. Cánh tay đòn của lực bằng không, nên mômen lực bằng không. Lực có giá đi qua trục quay không thể làm vật quay quanh trục đó, dù lực lớn đến đâu. Trong hình động, bạn có thể trượt lực đẩy dọc theo cánh cửa và xoay hướng của lực, rồi quan sát mômen lực thay đổi.

Nhiều dụng cụ dùng quy tắc này. Cờ lê dài, tay nắm đặt xa bản lề và tay vặn của vòi nước đều giữ bàn tay ở xa trục quay. Với cánh tay đòn dài, một lực nhỏ cho mômen lực lớn. Cờ lê lực là cờ lê có thang đo chỉ mômen lực theo niutơn mét. Nhà sản xuất ô tô quy định mômen lực cho từng con ốc bánh xe. Nhờ đó người thợ siết ốc đủ chặt nhưng không quá chặt.

## Dấu của mômen lực

Lực có thể làm vật quay theo chiều này hoặc chiều kia, nên mômen lực có dấu, như vận tốc trên một đường thẳng. Hãy chọn phía mà từ đó bạn nhìn dọc theo trục quay, và nói rõ phía đó. Nhìn từ phía đó, mômen lực ngược chiều kim đồng hồ là dương, còn mômen lực cùng chiều kim đồng hồ là âm. Các lực đẩy ở @fig:trq-door làm cửa quay ngược chiều kim đồng hồ khi nhìn từ trên xuống, nên mômen của chúng dương. Nhìn từ dưới lên, cũng chuyển động quay đó lại cùng chiều kim đồng hồ. Vậy dấu phụ thuộc vào chiều quay và vào phía bạn nhìn. Khi nhiều lực tác dụng lên một vật, hãy cộng các mômen lực kèm theo dấu. Cách cộng giống như cộng các lực trên một đường thẳng.

::: example ex:trq-spanner (Cờ lê)
Bạn vặn một con ốc bằng cờ lê, @fig:trq-spanner (a). Tay bạn đẩy xuống theo phương vuông góc với cán, cách trục của con ốc \qty{0.25}{m}, với lực \qty{40}{N}. Tìm mômen lực đối với trục quay, nhìn từ phía trước.

Dữ kiện: $F = \qty{40}{N}$, vuông góc với cán, nên cánh tay đòn là $r_\perp = \qty{0.25}{m}$.

Ước lượng: một phần tư của 40 là 10, nên mômen lực vào khoảng \qty{10}{N m}.

*Mômen lực.* Theo @eq:trq-torque,
$$ \tau = F r_\perp = \qty{40}{N} \times \qty{0.25}{m} = \qty{10}{N m} . $$
Nhìn từ phía trước, lực đẩy làm con ốc quay ngược chiều kim đồng hồ, nên mômen lực dương, $\tau = +\qty{10}{N m}$.

Đơn vị: $\mathrm{N} \times \mathrm{m} = \mathrm{N\,m}$.

Kiểm tra: cầm cờ lê ở khoảng giữa cán, cách trục \qty{0.125}{m}. Khi đó cùng lực đẩy chỉ cho một nửa mômen lực, \qty{5.0}{N m}, và bạn cần lực \qty{80}{N} để có cùng \qty{10}{N m}. Lực đẩy lên ở đầu cán làm con ốc quay theo chiều kia, @fig:trq-spanner (b), nên $\tau = -\qty{10}{N m}$.
:::

::: figure fig:trq-spanner {fig=s15-09-spanner width=0.9}
Cờ lê vặn con ốc, nhìn từ phía trước. (a) Lực đẩy xuống ở đầu cán làm con ốc quay ngược chiều kim đồng hồ, và mômen lực dương. (b) Lực đẩy lên ở đầu cán làm con ốc quay cùng chiều kim đồng hồ, và mômen lực âm.
:::

## Giá của lực

Cánh tay đòn không phải lúc nào cũng là khoảng cách tới điểm đặt của lực. Hãy nhìn đùi đĩa của xe đạp, @fig:trq-crank. Bàn chân đạp thẳng xuống bàn đạp. Khi đùi đĩa hướng về phía trước và hơi chếch lên, giá của lực đạp đi bên cạnh trục quay. Cánh tay đòn là khoảng cách theo phương ngang từ trục quay tới giá đó, hơi nhỏ hơn chiều dài đùi đĩa.

Ở điểm thấp nhất của vòng quay, đùi đĩa hướng thẳng xuống. Lúc này giá của lực đạp đi qua trục quay, cánh tay đòn bằng không, và lực đạp không làm đùi đĩa quay được. Người đi xe đạp gọi đây là điểm chết. Lực đạp cho mômen lực lớn nhất khi đùi đĩa gần nằm ngang.

Để tìm cánh tay đòn, hãy kéo dài giá của lực cho tới khi nó đi ngang qua trục quay. Sau đó vẽ đoạn thẳng ngắn nhất từ trục quay tới giá đó, đoạn này vuông góc với giá. Độ dài của đoạn đó là cánh tay đòn, nên lực trượt dọc theo giá của nó vẫn giữ nguyên mômen lực. Trục quay cũng không nhất thiết phải là bản lề. Với vật đứng yên, bạn được chọn bất kì đường thẳng nào làm trục quay, và các mục sau sẽ dùng sự tự do này.

::: figure fig:trq-crank {fig=s15-09-crank width=0.7}
Đùi đĩa được đạp thẳng xuống. (a) Giá của lực đạp đi bên cạnh trục quay, và cánh tay đòn là khoảng cách từ trục quay tới giá này. (b) Giá của lực đạp đi qua trục quay, nên lực đạp không có mômen.
:::

## Mômen lực không phải là công

Vì sao ta không viết niutơn mét của mômen lực thành jun? Ở @sec:wrk-force-and-distance, công cũng là lực nhân với một khoảng cách, và \qty{1}{J} bằng \qty{1}{N m} (@eq:wrk-joule). Với công, khoảng cách đo dọc theo lực, như trong $W = Fd$ (@eq:wrk-along). Với mômen lực, khoảng cách đo vuông góc với lực, từ trục quay tới giá của lực. Hai tích này đo những đại lượng khác nhau, nên ta viết đơn vị của mômen lực là N m, không bao giờ là J. Cờ lê có thể ép lên con ốc bị kẹt với mômen \qty{10}{N m} mà không có gì chuyển động. Khi đó lực đẩy hoàn toàn không sinh công.

::: check chk:trq-turning-effect
1. Lực \qty{30}{N} tác dụng vuông góc với cờ lê, cách trục của con ốc \qty{0.20}{m}. Tìm mômen lực.
2. Bạn đẩy cánh cửa ngay tại bản lề với lực \qty{50}{N}. Tìm mômen lực đối với bản lề, và giải thích vì sao nó có giá trị đó.
3. Muốn vặn được một bu lông cần mômen lực \qty{12}{N m}. Bạn đẩy vuông góc với cờ lê, cách trục \qty{0.30}{m}. Tìm lực đẩy nhỏ nhất làm bu lông quay.
4. Nhìn từ phía trước, lực \qty{8.0}{N} có cánh tay đòn \qty{0.50}{m} làm bánh xe quay cùng chiều kim đồng hồ. Cho biết mômen lực kèm theo dấu.
5. Một bạn viết mômen lực ở câu 1 là \qty{6.0}{J}. Hãy chỉ ra chỗ sai.
:::

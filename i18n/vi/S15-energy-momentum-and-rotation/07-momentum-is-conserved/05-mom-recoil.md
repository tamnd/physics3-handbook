---
title: Sự giật lùi và vụ nổ
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/05-mom-recoil.md
source_hash: "380827c7"
translator: agent
reviewed_by: ""
---

Đứng trên mặt băng và ném quả bóng nặng ra trước, bạn sẽ trượt lùi, dù không có gì bên ngoài đẩy bạn.

## Đẩy ra từ trạng thái đứng yên

Lấy người trượt băng và quả bóng làm hệ. Trong lúc ném ngắn, các trọng lượng cân bằng với lực đẩy của mặt băng, và mặt băng hầu như không có ma sát. Vậy theo phương dọc mặt băng, hệ là hệ kín (@sec:mom-two-carts). Động lượng tổng của hệ vẫn bằng không, như trước khi ném. Với $v_1 = v_2 = 0$, @eq:mom-conservation cho
$$ 0 = m_1 v_1' + m_2 v_2' , \quad \text{nên} \quad v_1' = -\frac{m_2}{m_1}\, v_2' . $$ {#eq:mom-recoil}
Chuyển động lùi lại của vật khi nó đẩy vật khác ra xa là **sự giật lùi**. Dấu trừ cho biết chiều ngược lại. Vật nặng giật lùi chậm, như khẩu súng khi bắn ra viên đạn.

::: example ex:mom-skater (Người trượt băng ném quả bóng)
Người trượt băng \qty{50}{kg} đang đứng yên trên mặt băng ném quả bóng \qty{2.0}{kg} về phía trước với tốc độ \qty{10}{m/s}, @fig:mom-skater. Tìm vận tốc của người đó và động năng của mỗi vật. Chiều dương là chiều ném.

Dữ kiện: $m_1 = \qty{50}{kg}$ (người trượt băng); $m_2 = \qty{2.0}{kg}$ (quả bóng); $v_2' = \qty{10}{m/s}$; lúc đầu cả hai đứng yên.

Ước lượng: người nặng gấp 25 lần quả bóng, nên người lùi lại chậm hơn 25 lần.

*Sự giật lùi.* Quả bóng nhận động lượng $m_2 v_2' = \qty{20}{kg m/s}$. Vậy theo @eq:mom-recoil, người trượt băng chuyển động với vận tốc
$$ v_1' = -\frac{\qty{20}{kg m/s}}{\qty{50}{kg}} = \qty{-0.40}{m/s} . $$

*Động năng.* Theo @eq:kpe-kinetic, quả bóng nhận $\tfrac12 \times \qty{2.0}{kg} \times (\qty{10}{m/s})^2 = \qty{100}{J}$, còn người trượt băng nhận $\tfrac12 \times \qty{50}{kg} \times (\qty{0.40}{m/s})^2 = \qty{4.0}{J}$.

Đơn vị: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$, và $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$.

Kiểm tra: $\qty{50}{kg} \times (\qty{-0.40}{m/s}) + \qty{20}{kg m/s} = 0$, bằng động lượng tổng trước khi ném. Hai động lượng có cùng độ lớn, nhưng quả bóng nhẹ nhận động năng gấp 25 lần.
:::

::: figure fig:mom-skater {fig=s15-07-skater width=1}
Người trượt băng và quả bóng của @ex:mom-skater, chiều dương hướng sang phải: (a) trước khi ném; (b) sau khi ném. Hãy nhìn hai mũi tên động lượng: chúng dài bằng nhau và ngược chiều nhau.
:::

## Vụ nổ

Pháo hoa nổ tung là một vụ nổ: một vật đang đứng yên vỡ ra thành nhiều mảnh. Nếu các mảnh tạo thành hệ kín trong lúc nổ ngắn, động lượng tổng của chúng vẫn bằng không. Vậy nếu vật vỡ thành hai mảnh, hai mảnh nhận động lượng cùng độ lớn và ngược chiều, và mảnh nhẹ hơn chuyển động nhanh hơn, @fig:mom-explosion. Động năng đến từ năng lượng hóa học hoặc từ lò xo (@eq:kpe-spring). Cũng vậy, \qty{104}{J} của cú ném đến từ cơ bắp của người trượt băng. Vậy vụ nổ là va chạm mềm diễn ra theo chiều ngược lại (@sec:mom-sticky), trong đó nội năng trở thành động năng.

::: figure fig:mom-explosion {fig=s15-07-explosion width=0.8}
Lò xo bị nén đẩy hai xe lăn đang đứng yên, khối lượng $2m$ và $m$, ra xa nhau. Hai mũi tên động lượng dài bằng nhau, nên động lượng tổng vẫn bằng không.
:::

Tên lửa luôn dùng sự giật lùi, với khí của động cơ thay cho quả bóng. Động cơ đẩy khí nóng ra phía sau, và khí mang động lượng về phía sau. Vì vậy tên lửa nhận động lượng như thế về phía trước. Tên lửa đẩy vào chính khí của nó, không đẩy vào không khí, nên nó vẫn hoạt động trong khoảng không trống rỗng, @sec:trd-walking.

## DART và Dimorphos

Sự giật lùi cũng có thể làm cú va chạm mạnh hơn. Năm 2022, tàu vũ trụ DART của NASA đâm vào Dimorphos, một mặt trăng nhỏ của tiểu hành tinh Didymos, @fig:mom-dart. DART có khối lượng \qty{579.4}{kg} và đâm vào với tốc độ \qty{6.14}{km/s}, hợp góc \qty{14}{°} với quỹ đạo của Dimorphos [@cheng2023]. Theo @eq:fan-components, động lượng của DART dọc theo quỹ đạo là $\qty{579.4}{kg} \times \qty{6140}{m/s} \times \cos\qty{14}{°} = \qty{3.45e6}{kg m/s}$.

Khối lượng của Dimorphos chưa được đo. Nhưng từ kích thước của nó và khối lượng riêng giả định \qty{2400}{kg/m^3}, ta được khoảng \qty{4.5e9}{kg}. Nếu DART dính vào và không có gì bay ra, thì trong hệ quy chiếu mà Dimorphos đứng yên, @eq:mom-sticky sẽ cho
$$ \Delta v = \frac{\qty{3.45e6}{kg m/s}}{\qty{4.5e9}{kg} + \qty{579.4}{kg}} = \qty{0.77}{mm/s} . $$

::: figure fig:mom-dart {fig=s15-07-dart width=1}
DART và Dimorphos, không theo tỉ lệ. (a) DART đâm gần như trực diện vào Dimorphos. (b) Vật chất bắn ra mang động lượng về phía sau, nên Dimorphos nhận động lượng lớn hơn động lượng DART mang tới.
:::

Chu kì quỹ đạo của Dimorphos giảm từ \qty{11.92}{h} xuống \qty{11.37}{h}, tức ngắn đi 33 phút [@thomas2023]. Từ đó, @cheng2023 tìm được độ biến thiên vận tốc dọc theo quỹ đạo là \qty{2.70}{mm/s}, khoảng 3,5 lần giá trị ước lượng. Phần thêm này đến từ sự giật lùi. Cú va chạm hất đất đá và bụi, tức vật chất bắn ra, ngược lại theo đường đi của DART. Vì vậy Dimorphos nhận thêm động lượng về phía trước. Theo hình dung đơn giản này, vật chất bắn ra mang động lượng khoảng 2,5 lần động lượng của DART. Một phép tính đầy đủ hơn của @cheng2023 cho 3,61 thay cho 3,5. Giá trị này phụ thuộc vào khối lượng riêng giả định của Dimorphos: từ 2,2 đến 4,9 với khối lượng riêng từ 1500 đến \qty{3300}{kg/m^3}.

::: check chk:mom-recoil
1. Khẩu súng trường \qty{4.0}{kg} bắn viên đạn \qty{0.010}{kg} với tốc độ \qty{400}{m/s}. Tìm vận tốc giật lùi của súng.
2. Hai người trượt băng đang đứng yên đẩy nhau ra. Người A \qty{60}{kg} chuyển động ra xa với tốc độ \qty{1.0}{m/s}. Tìm vận tốc của người B \qty{40}{kg}, và động năng của mỗi người.
3. Giải thích vì sao tên lửa có thể tăng tốc ở nơi không có không khí.
4. Quả pháo hoa đang đứng yên nổ thành hai mảnh. Mảnh \qty{0.20}{kg} bay về phía đông với tốc độ \qty{30}{m/s}. Tìm vận tốc của mảnh kia, khối lượng \qty{0.30}{kg}.
5. Lấy khối lượng riêng của Dimorphos là \qty{1500}{kg/m^3}. Tìm độ biến thiên vận tốc khi không có vật chất bắn ra. Tìm hệ số giữa độ biến thiên đo được và giá trị đó.
:::

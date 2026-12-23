---
title: Động cơ chạy ngược
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/01-frg-backward.md
source_hash: "3c559130"
translator: agent
reviewed_by: ""
---

Tủ lạnh và bơm nhiệt là cùng một cỗ máy làm hai việc khác nhau. Cả hai đều lấy nhiệt từ vật lạnh và nhả nhiệt cho vật ấm hơn, và cả hai đều cần công để làm việc đó. Chúng chỉ khác nhau ở chỗ bạn trả tiền cho nhiệt lượng nào. @fig:frg-energy-diagrams vẽ cả hai dưới dạng giản đồ năng lượng, theo kiểu của @fig:eng-energy-diagram nhưng mọi mũi tên đều quay ngược lại.

::: figure fig:frg-energy-diagrams {fig=t1-09-energy-diagrams width=1}
Giản đồ năng lượng cho một chu trình, các mũi tên rộng theo năng lượng của chúng. (a) Tủ lạnh nhận \qty{100}{J} công, lấy \qty{150}{J} nhiệt từ bên trong lạnh và nhả \qty{250}{J} cho căn bếp. (b) Bơm nhiệt nhận \qty{100}{J} công, lấy \qty{290}{J} nhiệt từ không khí ngoài trời và cấp \qty{390}{J} cho ngôi nhà.
:::

Mỗi chu trình, cỗ máy nhận nhiệt lượng $Q_\mathrm{c}$ từ nguồn lạnh và công $W_\mathrm{in}$. Nó nhả nhiệt lượng $Q_\mathrm{h}$ cho nguồn nóng. Cả ba đều là số dương, còn các mũi tên cho biết chiều. Sau trọn một chu trình, cỗ máy trở về trạng thái ban đầu, nên nguyên lí thứ nhất cho
$$ Q_\mathrm{h} = Q_\mathrm{c} + W_\mathrm{in} . $$ {#eq:frg-first-law}
Ở hình (a), $250 = 150 + 100$, còn ở hình (b), $390 = 290 + 100$.

::: definition def:frg-cop (Tủ lạnh, bơm nhiệt và hệ số hiệu năng)
**Tủ lạnh** là một cỗ máy chạy theo chu trình, nhận công để chuyển nhiệt ra khỏi một không gian lạnh. **Bơm nhiệt** là cùng loại máy ấy, dùng để cấp nhiệt cho một không gian ấm. **Hệ số hiệu năng** $K$ là năng lượng mà máy đem lại, chia cho công mà nó nhận vào:
$$ K_\mathrm{fr} = \frac{Q_\mathrm{c}}{W_\mathrm{in}} , \qquad K_\mathrm{hp} = \frac{Q_\mathrm{h}}{W_\mathrm{in}} . $$ {#eq:frg-cop}
:::

Tỉ số $K_\mathrm{fr}$ chính là tỉ số mà @eq:sdl-fridge-limit giới hạn. Hệ số hiệu năng không phải là hiệu suất. Hiệu suất so công ra với nhiệt vào, và nguyên lí thứ nhất giữ nó dưới 1. Hệ số hiệu năng so một nhiệt lượng với công vào, và không gì ngăn nó vượt quá 1. Tủ lạnh ở hình (a) có $K_\mathrm{fr} = 150/100 = 1{,}5$, còn bơm nhiệt ở hình (b) có $K_\mathrm{hp} = 390/100 = 3{,}9$.

::: derivation der:frg-plus-one (Hai hệ số hơn kém nhau một)
Chia @eq:frg-first-law cho $W_\mathrm{in}$:
$$ \frac{Q_\mathrm{h}}{W_\mathrm{in}} = \frac{Q_\mathrm{c}}{W_\mathrm{in}} + 1 , \qquad\text{nên}\qquad K_\mathrm{hp} = K_\mathrm{fr} + 1 . $$ {#eq:frg-plus-one}
Với cùng một máy giữa cùng hai vật, nhiệt ra luôn hơn nhiệt vào đúng bằng công. Nếu dùng tủ lạnh ở hình (a) để sưởi căn bếp, nó sẽ có $K_\mathrm{hp} = 2{,}5$.
:::

Vậy bơm nhiệt luôn cho nhiều nhiệt hơn công nó nhận, kể cả một bơm nhiệt kém. Lò sưởi điện biến mỗi jun điện năng thành một jun nhiệt, nên nó là một bơm nhiệt với $K_\mathrm{hp} = 1$ và $Q_\mathrm{c} = 0$. Bất kì máy nào lấy được chút nhiệt từ không khí lạnh đều làm tốt hơn.

::: example ex:frg-kitchen (Nhiệt của tủ lạnh trong bếp trong một ngày)
Theo công tơ ở phích cắm, một tủ lạnh dùng \qty{0.80}{kW.h} điện năng mỗi ngày. Hệ số của nó là $K_\mathrm{fr} = 1{,}5$. Tìm nhiệt lượng nó lấy từ bên trong trong một ngày, và nhiệt lượng nó nhả cho căn bếp, dưới dạng công suất trung bình.

*Giải.* Gần như toàn bộ điện năng thành công thực hiện lên chất lỏng trong tủ, nên $W_\mathrm{in} = \qty{0.80}{kW.h}$. Theo @eq:frg-cop, $Q_\mathrm{c} = 1{,}5 \times 0{,}80 = \qty{1.20}{kW.h}$. Theo @eq:frg-first-law, $Q_\mathrm{h} = 1{,}20 + 0{,}80 = \qty{2.00}{kW.h}$, tức \qty{7.2}{MJ}. Chia đều cho \qty{86400}{s} của một ngày, ta được $7{,}2 \times 10^6/86400 = \qty{83}{W}$.

*Kiểm tra.* Tủ lạnh sưởi căn bếp như một bóng đèn \qty{83}{W} không bao giờ tắt. Nhiệt lượng nó lấy từ bên trong đã lọt vào qua vách tủ và gioăng cửa, từ chính căn bếp ấy.
:::

## Cửa tủ để mở

@ex:frg-kitchen chứa câu trả lời cho phần Dự đoán. Khi cửa mở, bên trong tủ lạnh trở thành một phần của căn bếp. Tủ lạnh lấy nhiệt từ không khí trong bếp. Dàn ống phía sau tủ trả nhiệt ấy lại cho chính không khí ấy, cộng thêm công. Mỗi jun điện năng tủ lấy từ lưới điện cuối cùng thành một jun nhiệt trong phòng. @fig:frg-fridge-door vẽ các dòng năng lượng.

::: figure fig:frg-fridge-door {fig=t1-09-fridge-door width=0.8 interactive=frg-fridge-door}
Tủ lạnh mở cửa trong một căn bếp đóng kín, dùng \qty{100}{W} với $K_\mathrm{fr} = 1{,}5$. Nó lấy \qty{150}{W} nhiệt từ không khí ở cửa tủ đang mở và nhả \qty{250}{W} vào không khí từ dàn ống phía sau. Căn bếp nhận thêm \qty{100}{W}, đúng bằng công suất điện.
:::

Vậy căn bếp ấm lên, không bao giờ mát đi. Tệ hơn, khi cửa mở, tủ lạnh không bao giờ đạt nhiệt độ đã đặt, nên động cơ của nó chạy liên tục. Máy điều hoà tránh được điều đó bằng cách đặt hai phía của nó ở hai nơi khác nhau. Nó là một tủ lạnh có khoang lạnh là căn phòng, còn dàn ống ấm thì nằm bên ngoài, trong không khí ngoài phố. Nhiệt nó lấy khỏi phòng rời căn phòng hẳn. Nhiều máy điều hoà có một van đổi vai trò của hai phía. Khi ấy, về mùa đông, cũng chiếc máy đó lấy nhiệt từ ngoài phố và cấp cho căn phòng, như một bơm nhiệt.

::: check chk:frg-backward
1. Một bơm nhiệt cấp \qty{3.6}{kJ} nhiệt cho ngôi nhà với \qty{1.0}{kJ} công. Tìm $K_\mathrm{hp}$, nhiệt lượng nó lấy từ bên ngoài, và $K_\mathrm{fr}$ của cùng cỗ máy.
2. Một tủ đông có $K_\mathrm{fr} = 1{,}2$ và lấy \qty{60}{W} nhiệt từ bên trong. Tìm công suất điện của nó và nhiệt lượng nó nhả cho căn phòng.
3. Vì sao hệ số hiệu năng không bị giới hạn ở 1, còn hiệu suất thì có?
4. Máy điều hoà và tủ lạnh mở cửa đều lấy nhiệt từ không khí trong phòng. Vì sao chỉ một trong hai làm mát được căn phòng?
:::

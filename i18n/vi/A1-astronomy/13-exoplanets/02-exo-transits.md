---
title: Các lần đi qua
source: content/A1-astronomy/13-exoplanets/02-exo-transits.md
source_hash: dd6af89d
translator: agent:m1ch08
reviewed_by: ""
---

Sự lắc lư cho khối lượng của một hành tinh, hoặc giới hạn dưới của nó, nhưng không cho biết gì về kích thước. Một hành tinh đi qua trước ngôi sao của nó thì cho kích thước. Ở Chương 3 ta đã xem Sao Kim đi qua mặt Mặt Trời như một đĩa đen nhỏ. Nhìn từ rất xa, Mặt Trời chỉ mờ đi một chút trong vài giờ. Một lần sụt như thế trong ánh sáng của ngôi sao là dấu hiệu nhờ đó phần lớn các hành tinh đã biết được tìm ra.

## Độ sâu

Khi một hành tinh đi ngang qua mặt ngôi sao của nó, nhìn từ chỗ ta, ta gọi đó là một *lần đi qua*. Hành tinh che ánh sáng từ một phần đĩa của ngôi sao. Coi đĩa sáng đều khắp nơi, và hành tinh nằm trọn bên trong nó. Khi đó phần ánh sáng bị che là tỉ số của hai diện tích, $\pi R_\mathrm{p}^2/(\pi R_\star^2)$. Phần này là **độ sâu của lần đi qua**:
$$ \delta = \frac{\Delta F}{F} = \left( \frac{R_\mathrm{p}}{R_\star} \right)^2 . $$ {#eq:exo-depth}
Tìm hành tinh từ những lần sụt như thế là **phương pháp đi qua**. Độ sâu cho tỉ số các bán kính, và bán kính của ngôi sao suy ra từ quang phổ và độ trưng của nó, theo @eq:str-luminosity-radius. Từ đó suy ra bán kính của hành tinh.

::: example ex:exo-depths (Sao Mộc và Trái Đất đi qua Mặt Trời)
Tìm độ sâu của lần đi qua của Sao Mộc và của Trái Đất trước Mặt Trời, nhìn từ rất xa.

Sao Mộc có $R_\mathrm{p} = \qty{7.149e7}{m}$, và Mặt Trời có $R_\star = \qty{6.957e8}{m}$. Vậy $R_\mathrm{p}/R_\star = 0.1028$ và $\delta = 0.0106$, khoảng 1 phần trăm. Trái Đất có $R_\mathrm{p} = \qty{6.371e6}{m}$, nên $R_\mathrm{p}/R_\star = 0.00916$ và $\delta = 8.4 \times 10^{-5}$. Đó là 84 phần triệu: Mặt Trời mờ đi chưa tới một phần mười nghìn.
:::

Các phỏng đoán trong mục Dự đoán là một nửa, một phần mười, một phần trăm và một phần mười nghìn. Sao Mộc cho một phần trăm, còn Trái Đất chưa tới một phần mười nghìn. Từ mặt đất, không khí làm các ngôi sao lấp lánh nhiều hơn thế, nên lần đi qua của một Trái Đất cần một kính thiên văn trong không gian. @fig:exo-depth vẽ độ sâu theo tỉ số các bán kính.

::: figure fig:exo-depth {fig=a1-13-depth width=0.8}
Độ sâu của lần đi qua theo tỉ số các bán kính $R_\mathrm{p}/R_\star$, trên các trục logarit, với Trái Đất, Sao Hải Vương và Sao Mộc trước Mặt Trời. Đường thẳng có hệ số góc 2.
:::

## Hình dạng của lần sụt

Một lần đi qua có bốn thời điểm, gọi là các tiếp xúc, cho trên @fig:exo-transit. Ở tiếp xúc thứ nhất, rìa hành tinh chạm rìa ngôi sao, và ánh sáng bắt đầu giảm. Ở tiếp xúc thứ hai, hành tinh nằm trọn trong đĩa, và lần sụt chạm đáy. Ở tiếp xúc thứ ba, hành tinh chạm rìa bên kia từ bên trong, và ở tiếp xúc thứ tư nó rời đi. Ánh sáng tăng trở lại mức cũ.

::: figure fig:exo-transit {fig=a1-13-transit width=1 interactive=exo-transit}
Trên: một hành tinh đi ngang qua đĩa của ngôi sao, ở bốn tiếp xúc 1 đến 4. Tham số va chạm $b$ là khoảng cách từ đường đi của nó đến tâm, tính theo đơn vị $R_\star$. Dưới: đường cong ánh sáng, với độ sâu $\delta$ và thời gian từ tiếp xúc thứ nhất đến tiếp xúc thứ tư. Trong hình động, người đọc chọn $R_\mathrm{p}/R_\star$, $b$ và sự tối rìa.
:::

Hành tinh chuyển động với tốc độ $2\pi a/P$ dọc theo quỹ đạo. Nếu nó đi qua giữa đĩa, nó đi được $2(R_\star + R_\mathrm{p})$ từ tiếp xúc thứ nhất đến tiếp xúc thứ tư. Một đường đi lệch khỏi tâm một khoảng $b R_\star$ thì ngắn hơn, như một dây cung của đường tròn ngắn hơn đường kính [@winn2010]. Với $R_\mathrm{p}$ và $R_\star$ nhỏ hơn nhiều so với $a$, thời gian của lần đi qua là
$$ T_{14} = \frac{P R_\star}{\pi a} \sqrt{(1 + k)^2 - b^2} , \qquad k = \frac{R_\mathrm{p}}{R_\star} . $$ {#eq:exo-duration}
Với Trái Đất đi qua Mặt Trời, với $b = 0$, công thức cho 13 giờ. Với Sao Mộc, với $k = 0.103$, nó cho 33 giờ, mỗi 12 năm một lần.

Rìa ngôi sao tối hơn phần giữa, theo @eq:str-limb. Vì thế hành tinh che ít ánh sáng hơn ở gần rìa và nhiều hơn ở gần giữa. Một lần sụt thật không có đáy phẳng. Nó tròn, và sâu hơn một chút ở giữa so với @eq:exo-depth (@fig:exo-limb). Một phép khớp đường cong ánh sáng có tính đến sự tối rìa này. Nó tìm $k$, $b$ và $a/R_\star$ cùng một lúc từ độ sâu, độ dài và hình dạng của lần sụt.

::: figure fig:exo-limb {fig=a1-13-limb width=0.8}
Đường cong ánh sáng của một lần đi qua với $R_\mathrm{p}/R_\star = 0.1$ trước một đĩa sáng đều (nét đứt) và trước một đĩa tối dần về phía rìa theo @eq:str-limb (nét liền). Đĩa tối dần cho một lần sụt tròn, sâu hơn ở giữa.
:::

## Xác suất của một lần đi qua

Phần lớn các hành tinh không bao giờ đi qua trước sao, vì quỹ đạo của chúng không thẳng hàng với hướng nhìn của ta. Khả năng một hành tinh đi qua là bao nhiêu? Hành tinh đi qua trước đĩa chỉ khi ta nằm trong góc $R_\star/a$ tính từ mặt phẳng quỹ đạo của nó. Nhìn từ ngôi sao, những nơi thấy được lần đi qua tạo thành một vành quanh bầu trời. Vành ấy trải rộng $R_\star/a$ về mỗi phía của mặt phẳng. Với các quỹ đạo định hướng ngẫu nhiên, xác suất của một lần đi qua là phần của cả mặt cầu mà vành ấy phủ:
$$ p = \frac{R_\star}{a} . $$ {#eq:exo-chance}
Bỏ qua bề rộng nhỏ mà hành tinh thêm vào vành. @fig:exo-chance vẽ $p$ theo kích thước quỹ đạo.

::: example ex:exo-chance (Trái Đất có đi qua không?)
Một người quan sát ở rất xa thấy quỹ đạo của Trái Đất theo một hướng ngẫu nhiên. Tìm xác suất người ấy thấy Trái Đất đi qua Mặt Trời.

$$ p = \frac{\qty{6.957e8}{m}}{\qty{1.496e11}{m}} = 0.0047 , $$
khoảng 1 trên 215. Với một Sao Mộc nóng ở cách một ngôi sao giống Mặt Trời $\qty{0.05}{au}$, xác suất là 1 trên 11.
:::

::: figure fig:exo-chance {fig=a1-13-chance width=0.8}
Xác suất của một lần đi qua, $R_\star/a$, theo bán kính quỹ đạo với một ngôi sao giống Mặt Trời, trên các trục logarit. Các dấu cho một Sao Mộc nóng ở $\qty{0.05}{au}$, Sao Thủy, Trái Đất và Sao Mộc.
:::

## Kepler và TESS

Xác suất thấp, nên một cuộc tìm kiếm phải theo dõi nhiều ngôi sao cùng lúc, và trong thời gian dài. Lần đi qua đầu tiên được tìm thấy năm 1999, ở sao HD 209458. Hành tinh của nó đã được biết từ sự lắc lư, và hai nhóm thấy ánh sáng của sao giảm khoảng 1,5 phần trăm [@charbonneau2000; @henry2000]. Sứ mệnh Kepler của NASA, phóng năm 2009, nhìn chằm chằm vào một trường 115 độ vuông trong chòm Thiên Nga và Thiên Cầm suốt bốn năm [@borucki2010]. Nó đo ánh sáng của khoảng 150 000 ngôi sao sau mỗi 30 phút. Kepler tìm được hơn 2600 hành tinh đã xác nhận, nhiều hành tinh trong số đó nhỏ hơn Trái Đất.

Các ngôi sao của Kepler mờ và xa, nên khó nghiên cứu thêm các hành tinh của chúng. Vệ tinh TESS, phóng năm 2018, thay vào đó nhìn các ngôi sao sáng ở gần [@ricker2015]. Bốn camera của nó theo dõi một dải 24 nhân 96 độ trong 27 ngày, rồi quay sang dải tiếp theo. Trong hai năm, chúng đã phủ phần lớn bầu trời (@fig:exo-fields). Đường cong ánh sáng mở đầu chương này là của TESS.

::: figure fig:exo-fields {fig=a1-13-fields width=1}
Bầu trời theo tọa độ thiên hà, với trường nhìn của Kepler trong Thiên Nga và Thiên Cầm, và 26 dải mà TESS dự định theo dõi trong hai năm đầu [@ricker2015]. Các dải chồng lên nhau gần các cực hoàng đạo, nơi TESS theo dõi cùng những ngôi sao đến một năm.
:::

## Khối lượng riêng

Một lần đi qua cho thêm hai điều. Thứ nhất, hình dạng của lần sụt cho $a/R_\star$, và chu kì cho khối lượng của ngôi sao theo định luật thứ ba Kepler. Đưa $M = 4\pi^2 a^3/(G P^2)$ vào $\rho = M/(\tfrac43 \pi R^3)$, @eq:kep-density:
$$ \rho_\star = \frac{3\pi}{G P^2} \left( \frac{a}{R_\star} \right)^3 . $$ {#eq:exo-star-density}
Chỉ riêng đường cong ánh sáng đã cân được ngôi sao, qua khối lượng riêng của nó. Với HD 209458, có $a/R_\star = 8.76$ và $P = \qty{3.525}{d}$, công thức cho $\qty{1020}{kg/m^3}$ [@torres2008]. Đó là 0,73 khối lượng riêng của Mặt Trời, đúng như quang phổ của ngôi sao dự đoán.

Thứ hai, một hành tinh có lần đi qua thì có $i$ gần $\qty{90}{°}$. Khi đó sự lắc lư của nó cho khối lượng thật, không chỉ khối lượng tối thiểu. Khối lượng và bán kính cùng nhau cho khối lượng riêng của hành tinh, và từ đó là manh mối đầu tiên về thành phần của nó.

::: example ex:exo-radius (Một hành tinh từ một lần sụt)
TESS thấy một lần sụt 1,2 phần trăm ở một ngôi sao có bán kính $0.90$ bán kính Mặt Trời. Sự lắc lư của nó có $K$ ứng với khối lượng 0,80 khối lượng Sao Mộc. Tìm bán kính và khối lượng riêng của hành tinh.

Theo @eq:exo-depth, $R_\mathrm{p}/R_\star = \sqrt{0.012} = 0.1095$, và
$$ R_\mathrm{p} = 0.1095 \times 0.90 \times \qty{6.957e8}{m} = \qty{6.86e7}{m} , $$
tức 0,96 bán kính Sao Mộc. Khối lượng là $0.80 \times \qty{1.898e27}{kg} = \qty{1.52e27}{kg}$. Theo @eq:kep-density,
$$ \rho = \frac{\qty{1.52e27}{kg}}{\tfrac43 \pi\, (\qty{6.86e7}{m})^3} = \qty{1120}{kg/m^3} , $$
nhỏ hơn $\qty{1330}{kg/m^3}$ của Sao Mộc. Hành tinh là một hành tinh khí khổng lồ, chủ yếu gồm hiđrô và heli.
:::

Với HD 209458 b, bán kính bằng 1,36 lần bán kính Sao Mộc và khối lượng bằng 0,69 lần [@torres2008]. Khối lượng riêng của nó chỉ là $\qty{340}{kg/m^3}$, bằng một nửa của Sao Thổ. Nhiệt từ ngôi sao của nó, ở cách $\qty{0.047}{au}$, đã làm nó phồng lên. Một hành tinh cỡ Trái Đất với khối lượng riêng gần $\qty{5500}{kg/m^3}$ được làm từ đá và sắt. Một hành tinh có khối lượng riêng gần $\qty{2000}{kg/m^3}$ hẳn chứa nhiều nước hoặc khí.

::: check chk:exo-transits
1. Một hành tinh bán kính bằng 2 bán kính Trái Đất đi qua trước một ngôi sao bán kính bằng 0,5 bán kính Mặt Trời. Tìm độ sâu.
2. Một hành tinh có chu kì 10 ngày quanh một ngôi sao giống Mặt Trời, ở $\qty{0.09}{au}$. Tìm xác suất nó đi qua trước sao, và thời gian của lần đi qua với $b = 0$.
3. Vì sao một phép khớp cho một lần đi qua thật cần biết về sự tối rìa?
4. Một lần sụt có độ sâu 1 phần trăm, và ngôi sao có khối lượng riêng $\qty{1400}{kg/m^3}$. Bạn còn phải biết gì nữa để tìm khối lượng riêng của hành tinh?
:::

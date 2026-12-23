---
title: Áp suất của không khí
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/01-bol-pressure.md
source_hash: "f01e24bb"
translator: agent
reviewed_by: ""
---

Mua một gói bim bim kín ở Hà Nội, mang lên xe khách đi Đà Lạt, và gói phồng lên như một cái gối. Không có gì lọt vào gói. Không khí bên trong vẫn là chỗ không khí ấy, nhưng không khí bên ngoài ép lên gói yếu hơn. Nhiệt độ sôi của nước tùy vào lực ép này, nên ta cần biết độ lớn của nó ở mọi độ cao. Trọng lượng của lớp không khí phía trên cho ta điều đó.

## Trọng lượng của không khí

Áp suất là lực tác dụng lên một bề mặt chia cho diện tích của nó (T1, @eq:gas-pressure). Ở mực nước biển, không khí ép lên mỗi mét vuông với lực khoảng $\qty{101}{kN}$. Giá trị chuẩn, một atmôtphe, là $\const{atm}$. Lực lớn như vậy từ đâu ra? Hãy nghĩ tới một cột không khí có đáy một mét vuông, từ mặt đất lên tới đỉnh của khí quyển (@fig:bol-column). Không khí trong cột đứng yên, nên mặt đất phải đỡ toàn bộ trọng lượng của nó. Lực ép của không khí lên mặt đất là trọng lượng ấy chia cho diện tích đáy.

::: figure fig:bol-column {fig=b1-07-column width=0.7}
Một cột không khí trên một mét vuông mặt đất. Mặt đất đỡ trọng lượng $mg$ của toàn bộ không khí trong cột bằng lực $p_0 A$. Một lớp mỏng dày $\mathrm{d}z$ ở độ cao $z$ có áp suất $p$ ở dưới và $p + \mathrm{d}p$ ở trên. Hình vẽ không theo tỉ lệ: phần lớn không khí nằm dưới $\qty{10}{km}$.
:::

::: example ex:bol-air-mass (Không khí phía trên một mét vuông)
Hãy tìm khối lượng không khí phía trên một mét vuông mặt đất ở mực nước biển, nơi áp suất là $p_0 = \const{atm}$. Một cột nước có cùng khối lượng cao bao nhiêu?

*Ước lượng.* Lực vào khoảng $\qty{1e5}{N}$, còn $g$ vào khoảng $\qty{10}{m/s^2}$, nên khối lượng vào khoảng $\qty{1e4}{kg}$, tức mười tấn.

*Lời giải.* Trọng lượng của không khí bằng lực tác dụng lên đáy: $mg = p_0 A$. Vậy
$$ m = \frac{p_0 A}{g} = \frac{\qty{101325}{Pa} \times \qty{1}{m^2}}{\qty{9.80665}{m/s^2}} = \qty{10332}{kg} . $$
Nước có khối lượng riêng $\qty{1000}{kg/m^3}$, nên khối lượng nước này trên một mét vuông cao $\qty{10.33}{m}$.

*Kiểm tra.* Thợ lặn thấy áp suất tăng khoảng một atmôtphe sau mỗi $\qty{10}{m}$ độ sâu. Đó chính là cột nước ấy, nhìn từ phía dưới.
:::

Trọng lượng của mười tấn không khí ép lên mỗi mét vuông da của bạn, vậy mà bạn không cảm thấy. Không khí trong cơ thể và nước trong đó đẩy ra với cùng áp suất. Bạn chỉ cảm thấy sự thay đổi, như ở tai khi thang máy đi lên nhanh.

## Không khí loãng hơn ở trên cao

Leo lên một chút, và một phần không khí đã ở dưới bạn, nên áp suất giảm khi bạn lên cao. Nó giảm nhanh hay chậm tùy vào lượng không khí trong một lớp mỏng. Xét lớp mỏng của @fig:bol-column, dày $\mathrm{d}z$ và có khối lượng riêng $\rho$. Trọng lượng của nó trên mỗi mét vuông là $\rho g\,\mathrm{d}z$. Áp suất ở dưới lớp phải đỡ trọng lượng này cùng với áp suất ở trên lớp, nên
$$ \frac{\mathrm{d}p}{\mathrm{d}z} = -\rho g . $$ {#eq:bol-hydrostatic}
Trong nước, $\rho$ hầu như không đổi, và áp suất tăng tỉ lệ với độ sâu. Không khí thì khác, vì nó là chất khí. Nén nó lại thì nó đặc hơn. Gần mặt đất, không khí gần với khí lí tưởng, với $\rho = pM/(RT)$ (T1, @eq:gas-density), trong đó $M = \qty{0.0289644}{kg/mol}$ là khối lượng mol của không khí khô. Khi đó @eq:bol-hydrostatic trở thành
$$ \frac{\mathrm{d}p}{\mathrm{d}z} = -\frac{Mg}{RT}\,p . $$
Áp suất giảm cùng một tỉ lệ sau mỗi mét, miễn là $T$ không đổi. Nếu không khí có cùng một nhiệt độ ở mọi độ cao, nghiệm sẽ là
$$ p = p_0\,e^{-z/H} , $$ {#eq:bol-isothermal}
với *độ cao thang*
$$ H = \frac{RT}{Mg} . $$ {#eq:bol-scale-height}
F3 giải phương trình này bằng cách tách biến (@eq:fod-barometric). Ở $T = \qty{288.15}{K}$, với $R = \const{R}$ và $g = \const{g_n}$, độ cao thang là $\qty{8435}{m}$. Cứ lên cao $\qty{8.4}{km}$, áp suất giảm đi $e = 2{,}72$ lần.

Độ cao thang có một hình ảnh dễ hiểu. Thay $\rho_0 = p_0 M/(RT)$ vào @eq:bol-scale-height, ta được $H = p_0/(\rho_0 g)$. Vậy $H$ là chiều cao của khí quyển nếu không khí giữ nguyên khối lượng riêng ở mặt đất cho tới tận đỉnh. Với $\qty{1.225}{kg/m^3}$, đó là $\qty{10332}{kg}$ chia cho $\qty{1.225}{kg/m^3}$, lại bằng $\qty{8435}{m}$. @eq:bol-isothermal đúng khi $g$ không đổi, không khí có một thành phần và một nhiệt độ. Hai điều kiện đầu đúng tốt ở dưới $\qty{20}{km}$; điều kiện thứ ba thì không.

## Khí quyển chuẩn

Ai từng đi xe lên Đà Lạt đều biết không khí lạnh dần khi leo lên cao. Trung bình nó lạnh đi $\qty{6.5}{K}$ sau mỗi kilômét, cho tới khoảng $\qty{11}{km}$. Không khí lạnh đặc hơn, nên áp suất của nó giảm nhanh hơn so với @eq:bol-isothermal. Khí quyển chuẩn Hoa Kỳ năm 1976 cố định giá trị trung bình này: nhiệt độ là $T = T_0 - Lz$ với $T_0 = \qty{288.15}{K}$ và $L = \qty{0.0065}{K/m}$ [@ussa1976]. Thay $T$ này vào phương trình của $\mathrm{d}p/\mathrm{d}z$ rồi giải. Dưới $\qty{11}{km}$, kết quả là
$$ p = p_0\left(1 - \frac{Lz}{T_0}\right)^{gM/(RL)} , $$ {#eq:bol-standard}
với số mũ $gM/(RL) = 5{,}2558$. Khí quyển chuẩn đo $z$ bằng độ cao địa thế vị, nhỏ hơn độ cao trên bản đồ một lượng $z^2/r_0$, với $r_0 = \qty{6357}{km}$. Trên Phan Xi Păng, hiệu này là $\qty{1.6}{m}$. @fig:bol-pressure-height so sánh hai mô hình.

::: figure fig:bol-pressure-height {fig=b1-07-pressure-height width=0.85}
Áp suất không khí theo độ cao. Đường liền là Khí quyển chuẩn Hoa Kỳ năm 1976 (@eq:bol-standard) [@ussa1976], còn đường nét đứt là mô hình đẳng nhiệt ở $\qty{288.15}{K}$ (@eq:bol-isothermal). Các chấm đánh dấu Hà Nội, Đà Lạt, Phan Xi Păng và Everest trên đường chuẩn. Trên Everest, mô hình đẳng nhiệt cao hơn $\qty{4.0}{kPa}$.
:::

::: example ex:bol-fansipan-pressure (Áp suất trên Phan Xi Păng)
Hãy tìm áp suất trên đỉnh Phan Xi Păng, ở độ cao $\qty{3143}{m}$, từ mô hình đẳng nhiệt ở $\qty{288.15}{K}$ và từ khí quyển chuẩn.

*Ước lượng.* Độ cao vào khoảng $0{,}37\,H$. Áp suất giảm còn khoảng $e^{-0{,}37} \approx 0{,}7$ giá trị ở mực nước biển, gần $\qty{70}{kPa}$.

*Đẳng nhiệt.* Theo @eq:bol-isothermal,
$$ p = \qty{101.325}{kPa} \times e^{-3143/8435} = \qty{101.325}{kPa} \times 0.6889 = \qty{69.80}{kPa} . $$

*Khí quyển chuẩn.* Độ cao địa thế vị là $\qty{3141.4}{m}$. Theo @eq:bol-standard,
$$ p = \qty{101.325}{kPa} \times \left(1 - \frac{0.0065 \times 3141.4}{288.15}\right)^{5.2558} = \qty{101.325}{kPa} \times 0.6796 = \qty{68.86}{kPa} . $$

*Kiểm tra.* Mô hình đẳng nhiệt cao hơn $\qty{0.94}{kPa}$, tức 1,4 phần trăm. Không khí của nó ấm hơn không khí thật ở độ cao Phan Xi Păng, vốn là $\qty{267.7}{K}$ trong khí quyển chuẩn. Dùng độ cao bản đồ $\qty{3143}{m}$ thay cho độ cao địa thế vị thì được $\qty{68.84}{kPa}$, chỉ khác ở chữ số thứ tư.
:::

Khí quyển chuẩn là giá trị trung bình theo năm và theo các vĩ độ trung bình. Thời tiết làm áp suất ở một nơi lên xuống vài kilôpascan. Không khí trên vùng nhiệt đới cũng ấm hơn khí quyển chuẩn. Trên đỉnh Everest, West và nhóm của ông đo được $\qty{33.7}{kPa}$ vào tháng Mười năm 1981 [@west1983]. Khí quyển chuẩn cho $\qty{31.50}{kPa}$ ở $\qty{8849}{m}$, ít hơn 6,5 phần trăm.

## Khí áp kế trong điện thoại

Nhiều điện thoại có một khí áp kế nhỏ, và một ứng dụng như phyphox hiển thị số đọc của nó [@staacks2018]. Gần mặt đất, không khí có khối lượng riêng $\qty{1.225}{kg/m^3}$, nên theo @eq:bol-hydrostatic áp suất giảm $\rho g = \qty{12.0}{Pa}$ khi lên cao mỗi mét. Các chip khí áp kế loại này phân biệt tốt những thay đổi nhỏ. Một chip như vậy, BMP280, đọc được thay đổi áp suất chính xác tới $\qty{12}{Pa}$, bằng áp suất của một mét không khí [@bosch2021bmp280]. Vì vậy điện thoại có thể phân biệt các tầng của một ngôi nhà.

Điện thoại đọc áp suất không khí ở nơi nó đang ở, và thời tiết làm áp suất này thay đổi theo ngày. Vì vậy điện thoại không thể cho độ cao từ một lần đọc. Nó có thể cho sự thay đổi độ cao trong vài phút, và cho chính áp suất, là thứ mà @sec:bol-boiling-point cần để tìm nhiệt độ sôi.

::: check chk:bol-pressure
1. Một bể bơi có nước sâu tới $\qty{2.0}{m}$. Áp suất ở đáy bể cao hơn ở mặt nước bao nhiêu?
2. Theo @eq:bol-scale-height, độ cao thang lớn hơn trong không khí ấm của Hà Nội mùa hè hay trong không khí lạnh trên Siberia mùa đông? Vì sao?
3. Một điện thoại đọc được $\qty{100.80}{kPa}$ ở tầng trệt và $\qty{100.68}{kPa}$ ở tầng trên cùng của một ngôi nhà. Tầng trên cùng cao bao nhiêu?
:::

---
title: "Ẩn nhiệt"
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/04-cal-latent-heat.md
source_hash: "023827f2"
translator: agent
reviewed_by: ""
---

Đặt nồi nước có nhiệt kế lên bếp. Số đọc tăng trong vài phút rồi dừng ở \qty{100}{°C}. Lửa vẫn cháy, nước vẫn nhận nhiệt. Vậy nhiệt lượng ấy đi đâu? Mục này theo dấu phần nhiệt lượng làm chất rắn nóng chảy hay chất lỏng sôi mà không làm chúng nóng lên.

## Đường đun nóng

Lấy \qty{1.0}{kg} nước đá ở \qty{-20}{°C} từ tủ đông, đặt lên bếp điện \qty{2.0}{kW}. Giả sử toàn bộ nhiệt lượng đi vào nước đá, rồi vào nước và hơi nước, ở áp suất khí quyển. @fig:cal-heating-curve vẽ nhiệt độ theo thời gian. Đồ thị như vậy gọi là **đường đun nóng**.

::: figure fig:cal-heating-curve {fig=t1-04-heating-curve width=0.9 interactive=cal-heating-curve}
Đường đun nóng của \qty{1.0}{kg} nước đá từ \qty{-20}{°C} trên bếp \qty{2.0}{kW}, không hao hụt nhiệt. Nhiệt độ tăng khi nước đá ấm lên và khi nước ấm lên. Nhiệt độ đứng yên khi nước đá nóng chảy ở \qty{0}{°C} và khi nước sôi ở \qty{100}{°C}. Hai đoạn nằm ngang nhận các nhiệt lượng $mL_\mathrm{f}$ và $mL_\mathrm{v}$.
:::

Đường gồm bốn đoạn. Mỗi đoạn suy ra từ nhiệt lượng nó cần và \qty{2.0}{kJ} bếp cấp mỗi giây.

1. Nước đá ấm lên từ \qty{-20}{°C} tới \qty{0}{°C}. Theo @eq:cal-specific, việc này cần $1{,}0 \times 2100 \times 20 = \qty{42}{kJ}$, nên kéo dài \qty{21}{s}.
2. Nước đá nóng chảy. Nhiệt độ đứng ở \qty{0}{°C} cho tới khi tinh thể cuối cùng biến mất. Việc này cần \qty{334}{kJ}, nên sự nóng chảy kết thúc ở giây thứ 188.
3. Nước ấm lên từ \qty{0}{°C} tới \qty{100}{°C}. Việc này cần $1{,}0 \times 4186 \times 100 = \qty{419}{kJ}$, và nước bắt đầu sôi ở giây thứ 397.
4. Nước sôi. Nhiệt độ đứng ở \qty{100}{°C} trong \qty{1128}{s}, gần 19 phút. Giọt cuối cùng hoá hơi ở giây thứ 1525.

Trong mỗi đoạn nằm ngang, bếp vẫn cấp \qty{2.0}{kW} và vật vẫn nhận lấy. Thế nhưng nhiệt độ không đổi. Nhiệt lượng làm vật đổi trạng thái, từ rắn sang lỏng hay từ lỏng sang khí. Nhiệt lượng ấy được gọi là ẩn nhiệt, tức nhiệt ẩn giấu, vì nhiệt kế không thấy nó.

## Ẩn nhiệt

Làm nóng chảy \qty{2}{kg} nước đá cần gấp đôi nhiệt lượng so với \qty{1}{kg}. Vậy nhiệt lượng cho mỗi kilôgam là tính chất của chất và của sự chuyển pha.

::: definition def:cal-latent-heat (Ẩn nhiệt)
**Ẩn nhiệt** $L$ của một sự chuyển pha là nhiệt lượng làm \qty{1}{kg} chất chuyển từ pha này sang pha kia. Sự chuyển pha diễn ra ở nhiệt độ và áp suất không đổi. Khối lượng $m$ chuyển pha thì nhận nhiệt lượng
$$ Q = mL . $$ {#eq:cal-latent}
**Nhiệt nóng chảy riêng** $L_\mathrm{f}$ ứng với sự nóng chảy, **nhiệt hoá hơi riêng** $L_\mathrm{v}$ ứng với sự sôi. Cả hai đo bằng \qty{}{J/kg}. Quá trình ngược lại, đông đặc hay ngưng tụ, toả ra đúng nhiệt lượng ấy.
:::

Với nước ở áp suất khí quyển, $L_\mathrm{f} = \qty{334}{kJ/kg}$ ở \qty{0}{°C}. Bảng NIST cho $L_\mathrm{v} = 2675{,}6 - 419{,}2 = \qty{2256}{kJ/kg}$ ở \qty{100}{°C}, là hiệu entanpi của hơi nước và của nước [@lemmon2026]. Ẩn nhiệt phụ thuộc nhiệt độ chuyển pha. Nước bay hơi ở \qty{34}{°C} cần khoảng \qty{2420}{kJ/kg} [@lemmon2026].

Hãy so với nhiệt lượng làm ấm. Làm nóng chảy một kilôgam nước đá tốn nhiệt lượng bằng làm nước ấm thêm $334/4{,}186 = \qty{80}{K}$. Làm nó sôi cạn tốn bằng làm nước ấm thêm \qty{539}{K}. Vì thế đoạn cuối của @fig:cal-heating-curve dài như vậy.

Nhiệt lượng ở áp suất không đổi là độ biến thiên entanpi $H = U + pV$ (@sec:cal-cp-cv). Vậy $L$ là entanpi chuyển pha tính cho mỗi kilôgam. Một phần đi vào nội năng, phần còn lại thành công $W'$ mà vật thực hiện khi nở ra đẩy không khí.

## Nước đá 0 °C không phải nước 0 °C

Cốc nước đá \qty{0}{°C} và cốc nước \qty{0}{°C} cho cùng số đọc trên nhiệt kế. Dù vậy, mỗi kilôgam nước có nội năng lớn hơn nước đá \qty{334}{kJ}. Nhiệt kế không thấy chênh lệch này, nhưng chính nó quyết định mỗi thứ làm lạnh đồ uống bao nhiêu.

Thả \qty{50}{g} nước đá \qty{0}{°C} vào \qty{0.25}{kg} đồ uống ở \qty{25}{°C}, lấy $c$ của đồ uống bằng $c$ của nước. Đồ uống toả nhiệt cho tới khi mọi thứ cùng nhiệt độ $\theta$. Nước đá nóng chảy trước, rồi nước từ nó ấm lên từ \qty{0}{°C} tới $\theta$:
$$ 0.25 \times 4186 \times (25 - \theta) = 0.050 \times 334\,000 + 0.050 \times 4186 \times \theta . $$
Từ đó $\theta = \qty{7.5}{°C}$. Thay bằng \qty{50}{g} nước \qty{0}{°C} thì số hạng nóng chảy biến mất và $\theta = \qty{20.8}{°C}$. Cùng khối lượng, cùng nhiệt độ, nhưng nước đá làm đồ uống lạnh đi gấp bốn lần, vì nó phải nóng chảy trước.

## Vì sao sự sôi cần nhiều nhiệt hơn

Làm nước sôi cạn tốn nhiệt gấp 6,75 lần làm nước đá nóng chảy. Điều gì làm hai sự chuyển pha khác nhau đến thế? Khi nóng chảy, các phân tử vẫn chạm các phân tử bên cạnh. Chúng mất trật tự tinh thể và bắt đầu trượt qua nhau. Thể tích hầu như không đổi: nước đá \qty{917}{kg/m^3} thành nước \qty{1000}{kg/m^3}.

Khi sôi, mỗi phân tử phải rời xa mọi phân tử bên cạnh, và việc đó tốn năng lượng hơn nhiều. Thể tích cũng tăng. Ở \qty{100}{°C}, một kilôgam hơi nước chiếm \qty{1.67}{m^3} [@lemmon2026], gấp 1600 lần thể tích nước. Hơi nước đẩy lùi không khí phía trên và thực hiện công
$$ W' = p\,\Delta V = \qty{101.3}{kPa} \times \qty{1.67}{m^3} = \qty{169}{kJ} $$
cho mỗi kilôgam, khoảng \qty{170}{kJ}. Phần này bằng \qty{7.5}{\%} của $L_\mathrm{v}$. \qty{2087}{kJ} còn lại dùng để kéo các phân tử ra xa nhau. Khi nóng chảy, công này rất nhỏ, $p\,\Delta V = \qty{-9}{J}$ cho mỗi kilôgam, vì nước chiếm ít chỗ hơn nước đá.

Tính cho một mol, phần nội năng của sự sôi là $2087 \times 0{,}018 = \qty{37.6}{kJ}$. Con số này gấp mười hai lần $RT = \qty{3.1}{kJ/mol}$ ở \qty{100}{°C}. Mỗi phân tử cần gấp nhiều lần phần năng lượng nhiệt thông thường của nó mới thoát ra được.

::: example ex:cal-pond (Ao đóng băng)
Trong đợt rét, ao rộng \qty{1000}{m^2} đóng một lớp băng dày \qty{10}{cm}, như ở @fig:cal-opening. Nước toả ra bao nhiêu nhiệt khi đông đặc? Ấm đun nước điện \qty{2}{kW} cần bao lâu để toả ra cùng nhiệt lượng ấy?

*Giải.* Lớp băng có thể tích $\qty{1000}{m^2} \times \qty{0.10}{m} = \qty{100}{m^3}$ và khối lượng $m = 917 \times 100 = \qty{91700}{kg}$. Theo @eq:cal-latent,
$$ Q = mL_\mathrm{f} = \qty{91700}{kg} \times \qty{334}{kJ/kg} = \qty{3.06e10}{J} = \qty{30.6}{GJ} . $$
Ấm cấp \qty{2000}{J} mỗi giây, nên cần $\qty{3.06e10}{J}/\qty{2000}{W} = \qty{1.53e7}{s}$. Tức 177 ngày, gần nửa năm.

*Kiểm tra.* Một xentimét băng trên một mét vuông cho $917 \times 0{,}01 \times 334 = \qty{3.06}{MJ}$, như ở phần mở đầu chương. Ao có $1000 \times 10 = 10\,000$ phần như thế, và $10\,000 \times \qty{3.06}{MJ} = \qty{30.6}{GJ}$.
:::

Toàn bộ nhiệt lượng ấy phải thoát lên trên, qua lớp băng đã đóng. Băng dẫn nhiệt kém, nên mỗi xentimét mới hình thành chậm hơn xentimét trước. Chương 5 tính tốc độ này.

## Làm mát bằng mồ hôi

Khi không khí ấm ngang da, cơ thể không thể truyền nhiệt cho nó qua tiếp xúc. Cơ thể vẫn mất nhiệt nhờ bay hơi, vì mỗi kilôgam mồ hôi bay hơi mang theo ẩn nhiệt. Giả sử người làm việc dưới nắng phải thải \qty{800}{W}. Ở \qty{34}{°C}, nhiệt độ của da, mồ hôi cần \qty{2420}{kJ/kg} để bay hơi [@lemmon2026]. Khi đó cơ thể cần
$$ \frac{\qty{800}{W}}{\qty{2.42e6}{J/kg}} = \qty{3.3e-4}{kg/s} = \qty{1.2}{kg/h} $$
mồ hôi. Vì thế công việc như vậy cần uống hơn một lít nước mỗi giờ. Chỉ mồ hôi bay hơi mới làm mát cơ thể. Trong không khí ẩm, phần lớn mồ hôi nhỏ giọt đi mà không có ích, và cơ thể quá nóng sớm hơn.

::: check chk:cal-latent-heat
1. Cần bao nhiêu nhiệt lượng để làm nóng chảy \qty{0.50}{kg} nước đá ở \qty{0}{°C}?
2. Ấm \qty{2.0}{kW} không tự ngắt và sôi thêm \qty{3.0}{min}. Bao nhiêu nước sôi cạn?
3. Người nấu vặn to lửa dưới nồi nước đang sôi. Nhiệt độ của nước thay đổi thế nào, và điều gì thay đổi?
4. Tìm nhiệt độ cuối khi \qty{20}{g} nước đá \qty{0}{°C} tan trong \qty{0.30}{kg} trà ở \qty{80}{°C}. Lấy $c$ của trà bằng $c$ của nước.
5. Vì sao $L_\mathrm{v}$ của nước lớn hơn $L_\mathrm{f}$ nhiều đến thế? Nêu hai lí do.
:::

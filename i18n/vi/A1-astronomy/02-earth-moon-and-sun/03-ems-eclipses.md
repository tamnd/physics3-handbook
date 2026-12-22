---
title: Nhật thực và nguyệt thực
source: content/A1-astronomy/02-earth-moon-and-sun/03-ems-eclipses.md
source_hash: "d9a37045"
translator: agent:m1ch12
reviewed_by: ""
---

Phần lớn các đêm trăng tròn, Mặt Trăng sáng suốt đêm, nhưng thỉnh thoảng có đêm nó tối lại và ngả màu đỏ. Nguyên nhân là một cái bóng: thực xảy ra khi một thiên thể đi vào bóng của thiên thể khác. Trong **nhật thực**, bóng của Mặt Trăng rơi xuống Trái Đất. Trong **nguyệt thực**, Mặt Trăng đi qua bóng của Trái Đất. Ta tìm kích thước của hai cái bóng bằng tam giác đồng dạng, rồi xem vì sao không phải tháng nào cũng có thực. Lần nguyệt thực của @fig:ems-opening và hai lần nhật thực sắp tới sẽ kiểm tra hình học này.

## Bóng tối và bóng nửa tối

Ngọn đèn nhỏ như một điểm cho một cái bóng sắc nét. Nhưng Mặt Trời không phải là một điểm, nên quả cầu được Mặt Trời chiếu sáng có hai cái bóng, @fig:ems-umbra. Trong **bóng tối**, không thấy được phần nào của Mặt Trời: quả cầu che khuất toàn bộ. Bóng tối là hình nón hẹp dần phía sau quả cầu và kết thúc ở một đỉnh. Bao quanh nó là **bóng nửa tối**, nơi quả cầu chỉ che một phần Mặt Trời. Hình nón này loe rộng dần phía sau quả cầu.

::: figure fig:ems-umbra {fig=a1-02-umbra width=1}
Bóng tối và bóng nửa tối của một quả cầu bán kính $R$ ở khoảng cách $d$ tới Mặt Trời, có bán kính $R_\odot$. Các đường ngoài tiếp xúc với cả hai quả cầu ở cùng một phía giới hạn bóng tối, một hình nón có chiều dài $L$. Các đường cắt chéo nhau ở giữa hai quả cầu giới hạn bóng nửa tối. Ở khoảng cách $x$ phía sau quả cầu, bóng tối có bán kính $r_u$ và bóng nửa tối có bán kính $r_p$. Kích thước không theo tỉ lệ.
:::

::: derivation der:ems-shadows (Kích thước của bóng tối và bóng nửa tối)
Lấy đường thẳng đi từ tâm Mặt Trời qua tâm quả cầu làm trục. Vẽ một đường thẳng tiếp xúc với Mặt Trời ở độ cao $R_\odot$ phía trên trục và với quả cầu ở độ cao $R$ cùng phía. Nó cắt trục tại đỉnh của bóng tối, ở khoảng cách $L$ phía sau quả cầu. Các góc ở đỉnh nhỏ, nên các tiếp điểm cách đỉnh những khoảng $d + L$ và $L$, và theo tam giác đồng dạng
$$ \frac{R_\odot}{d + L} = \frac{R}{L} , \qquad L = \frac{R}{R_\odot - R}\,d . $$ {#eq:ems-umbra-length}
Ở khoảng cách $x$ phía sau quả cầu, bán kính của bóng tối giảm theo tỉ lệ, $r_u = R(1 - x/L)$. Bóng nửa tối được giới hạn bởi đường thẳng tiếp xúc với Mặt Trời phía trên trục và với quả cầu phía dưới trục. Đường này cắt trục ở giữa hai thiên thể, ở khoảng cách $dR/(R_\odot + R)$ phía trước quả cầu, và cùng các tam giác đồng dạng đó cho
$$ r_u = R - x\,\frac{R_\odot - R}{d} , \qquad r_p = R + x\,\frac{R_\odot + R}{d} . $$ {#eq:ems-shadow-radii}
Với $x = 0$, cả hai đều bằng $R$, kích thước của quả cầu. Bóng tối hẹp lại và bóng nửa tối rộng ra theo những tỉ lệ do kích thước góc của Mặt Trời nhìn từ quả cầu quyết định, $(R_\odot \mp R)/d$.
:::

Với Trái Đất, các bóng này lớn đến đâu? Lấy $R = \const{R_E_mean}$, bán kính Mặt Trời $R_\odot = \const{R_sun}$ và $d = \const[4]{au}$. Khi đó @eq:ems-umbra-length cho bóng tối dài $\qty{1.383e6}{km}$, gấp 3,6 lần khoảng cách tới Mặt Trăng. Ở khoảng cách trung bình của Mặt Trăng, $x = \qty{384400}{km}$, @eq:ems-shadow-radii cho
$$ r_u = \qty{6371}{km} - \qty{384400}{km} \times \frac{\qty{689329}{km}}{\qty{1.496e8}{km}} = \qty{6371}{km} - \qty{1771}{km} = \qty{4600}{km} , $$
và $r_p = \qty{8175}{km}$. Bán kính Mặt Trăng là $\qty{1737.4}{km}$ [@williams2024], nên bóng tối của Trái Đất ở chỗ Mặt Trăng rộng gấp 2,65 lần Mặt Trăng. Vì vậy khi Mặt Trăng đi qua chính giữa bóng tối, nó ở trong đó hơn một giờ rưỡi.

Giờ hãy xét bóng của Mặt Trăng. Lúc trăng non, Mặt Trời cách Mặt Trăng $\qty{1.4921e8}{km}$, bằng khoảng cách trung bình từ Mặt Trời tới Trái Đất trừ đi khoảng cách của Mặt Trăng. Khi đó @eq:ems-umbra-length cho bóng tối chỉ dài $\qty{373600}{km}$. Mặt Trăng cách tâm Trái Đất trung bình $\qty{384400}{km}$ và cách điểm gần nhất trên bề mặt Trái Đất $\qty{378000}{km}$. Vậy ở khoảng cách trung bình, bóng tối của Mặt Trăng kết thúc trước khi chạm tới mặt đất. Chỉ khi Mặt Trăng ở gần hơn mức trung bình, bóng tối của nó mới chạm tới Trái Đất, và khi đó nó phủ một vùng rộng vài trăm kilômét.

## Ba loại nhật thực

Bạn thấy gì tùy vào phần nào của bóng đi qua chỗ bạn. Ở nơi bóng tối của Mặt Trăng chạm tới Trái Đất, toàn bộ Mặt Trời bị che: đó là *nhật thực toàn phần*. Ở nơi bóng nửa tối rơi xuống, một phần Mặt Trời bị che: đó là nhật thực một phần. Khi Mặt Trăng ở xa, bóng tối của nó kết thúc trong không gian. Khi đó những người ở trên đường đi của bóng thấy một vành Mặt Trời quanh Mặt Trăng. Đó là *nhật thực hình khuyên*; tên tiếng Anh annular đến từ một chữ Latinh nghĩa là cái vòng. @fig:ems-eclipse-kinds cho thấy ba trường hợp.

::: figure fig:ems-eclipse-kinds {fig=a1-02-eclipse-kinds width=1}
Các loại thực. (a) Nhật thực toàn phần: bóng tối của Mặt Trăng chạm tới Trái Đất, và xung quanh nó bóng nửa tối gây ra nhật thực một phần. (b) Nhật thực hình khuyên: bóng tối kết thúc trước Trái Đất, và hình nón phía sau đỉnh của nó cho một vành Mặt Trời quanh Mặt Trăng. (c) Nguyệt thực: Mặt Trăng đi qua bóng nửa tối và bóng tối của Trái Đất, và đó là nguyệt thực nửa tối, nguyệt thực một phần hoặc nguyệt thực toàn phần. Không theo tỉ lệ.
:::

Trong một lần thực cụ thể, trường hợp nào xảy ra? Phép thử là **kích thước góc** của hai thiên thể, tức góc mà mỗi thiên thể chiếm trên bầu trời. Với quả cầu bán kính $R$ ở khoảng cách $d$, đường kính góc là $2\arcsin(R/d) \approx 2R/d$. @fig:ems-angular-sizes vẽ cả hai đại lượng trong năm 2026 và 2027, theo Horizons. Đường kính góc của Mặt Trăng thay đổi từ $\qty{29.4}{′}$ đến $\qty{33.5}{′}$, vì khoảng cách tới nó thay đổi từ $\qty{356700}{km}$ đến $\qty{406600}{km}$. Của Mặt Trời thay đổi từ $\qty{31.4}{′}$ đến $\qty{32.5}{′}$. Hai khoảng này chồng lên nhau, nên có lúc Mặt Trăng trông lớn hơn Mặt Trời và có lúc nhỏ hơn. Nhật thực toàn phần cần Mặt Trăng lớn hơn Mặt Trời, còn nhật thực hình khuyên cần Mặt Trăng nhỏ hơn.

::: figure fig:ems-angular-sizes {fig=a1-02-angular-sizes width=0.9}
Đường kính góc của Mặt Trăng và Mặt Trời nhìn từ tâm Trái Đất trong năm 2026 và 2027, theo JPL Horizons. Mặt Trăng dao động theo khoảng cách của nó, một lần trong mỗi tháng cận điểm dài 27,55 ngày; Mặt Trời thay đổi chậm trong năm, lớn nhất vào đầu tháng 1. Các dấu là bốn lần nhật thực của hai năm này. Trong các lần nhật thực hình khuyên ngày 17 tháng 2 năm 2026 và ngày 6 tháng 2 năm 2027, Mặt Trăng nhỏ hơn Mặt Trời; trong các lần nhật thực toàn phần ngày 12 tháng 8 năm 2026 và ngày 2 tháng 8 năm 2027, Mặt Trăng lớn hơn.
:::

Nhưng kích thước góc nhìn từ tâm Trái Đất chỉ là chỉ dẫn, chưa phải câu trả lời đầy đủ. Người quan sát thấy Mặt Trăng ở trên đỉnh đầu thì ở gần nó hơn một bán kính Trái Đất, và thấy nó lớn hơn khoảng 1,7 phần trăm. Vì thế có những lần nhật thực là hình khuyên ở hai đầu dải thực và toàn phần ở giữa.

## Vì sao không phải tháng nào cũng có thực?

Nếu Mặt Trăng chuyển động trong mặt phẳng quỹ đạo của Trái Đất, thì mỗi lần trăng non sẽ có nhật thực. Mỗi lần trăng tròn sẽ có nguyệt thực. Nhưng quỹ đạo của Mặt Trăng nghiêng $\qty{5.145}{°}$ so với hoàng đạo [@williams2024]. Hai điểm mà nó cắt hoàng đạo là các *nút*. Vì vậy ở phần lớn các lần trăng non, Mặt Trăng đi qua phía trên hoặc phía dưới Mặt Trời. Ở phần lớn các lần trăng tròn, nó đi qua phía trên hoặc phía dưới bóng của Trái Đất, @fig:ems-nodes. Trong dữ liệu Horizons của năm 2026 và 2027, vĩ độ của Mặt Trăng, tức góc tính từ hoàng đạo, đạt tới $\qty{5.29}{°}$. Giá trị này lớn hơn độ nghiêng, vì Mặt Trời kéo quỹ đạo và làm độ nghiêng thay đổi chút ít trong năm.

::: figure fig:ems-nodes {fig=a1-02-nodes width=1 interactive=ems-node}
Quỹ đạo nghiêng của Mặt Trăng và các mùa thực, nhìn xiên. Quỹ đạo của Mặt Trăng nghiêng $\qty{5.1}{°}$ so với mặt phẳng quỹ đạo của Trái Đất và cắt mặt phẳng đó tại hai nút. Đường nút giữ nguyên phương trong không gian suốt một năm, chỉ quay chậm. Gần hai vị trí của Trái Đất mà tại đó đường nút chỉ về phía Mặt Trời, gọi là một mùa thực, trăng non và trăng tròn rơi vào gần các nút và thực xảy ra. Ở hai vị trí cách đó một phần tư năm, trăng non đi qua phía trên hoặc phía dưới Mặt Trời. Độ nghiêng được phóng đại và kích thước không theo tỉ lệ.
:::

Mặt Trăng phải ở gần nút đến mức nào? Nhìn từ tâm Trái Đất, Mặt Trăng ở vị trí giao hội (vị trí thẳng hàng, tức trăng non hoặc trăng tròn) có vĩ độ $\beta$. Lúc trăng tròn, Mặt Trăng chạm tới bóng tối của Trái Đất khi $\beta$ đủ nhỏ. Giới hạn là tổng bán kính góc của bóng tối và bán kính góc của Mặt Trăng. Với các khoảng cách trung bình, hai bán kính này là $\qty{0.696}{°}$ và $\qty{0.259}{°}$, nên nguyệt thực trong bóng tối cần $|\beta| < \qty{0.955}{°}$. Bóng tối ta dùng lớn hơn giá trị mà @eq:ems-shadow-radii cho từ 1 đến 2 phần trăm, vì khí quyển Trái Đất làm tối một vành quanh bóng. Các bảng thực của NASA tính đến điều đó, và phóng to bóng theo một quy tắc của André Danjon [@espenak2026]. Lúc trăng non, một nơi nào đó trên Trái Đất thấy Mặt Trăng chạm vào Mặt Trời khi $|\beta| < \qty{1.47}{°}$. Giới hạn này rộng hơn vì người quan sát trên Trái Đất nhìn Mặt Trăng từ những nơi cách tâm tới một bán kính Trái Đất. Thị sai của Mặt Trăng, $\qty{0.95}{°}$, cộng thêm vào tổng bán kính của Mặt Trăng và Mặt Trời.

Vĩ độ của Mặt Trăng ở vị trí giao hội phụ thuộc vào góc $u$ tính từ nút: $\tan\beta = \tan i \sin u$, với $i = \qty{5.145}{°}$. Vì thế Mặt Trăng chỉ có thể chạm tới bóng tối của Trái Đất khi $u$ nằm trong phạm vi $\qty{10.7}{°}$ quanh một nút, và chỉ có nhật thực trong phạm vi $\qty{16.6}{°}$. Mặt Trời đi qua các nút với tốc độ $\qty{1.04}{°}$ mỗi ngày, nên các khoảng thời gian này kéo dài 20,5 ngày đối với Mặt Trăng và 32 ngày đối với Mặt Trời. Một tháng giao hội dài 29,5 ngày, ngắn hơn khoảng của Mặt Trời nhưng dài hơn khoảng của Mặt Trăng. Vì thế mỗi mùa thực có ít nhất một lần nhật thực, đôi khi hai lần. Nhưng có thể không có lần nguyệt thực nào trong bóng tối. @fig:ems-eclipse-limits kiểm tra điều này trên 50 lần giao hội của năm 2026 và 2027.

::: figure fig:ems-eclipse-limits {fig=a1-02-eclipse-limits width=0.9}
Vĩ độ của Mặt Trăng ở mỗi lần trăng non (chấm đặc) và trăng tròn (chấm rỗng) của năm 2026 và 2027, theo Horizons. Các dải là giới hạn cho nhật thực, $|\beta| < \qty{1.47}{°}$, cho nguyệt thực trong bóng tối, $|\beta| < \qty{0.955}{°}$, và cho nguyệt thực trong bóng nửa tối, $|\beta| < \qty{1.49}{°}$. Các điểm nằm trong các dải xuất hiện thành hai mùa mỗi năm, vào tháng 2 và tháng 3 và vào tháng 7 và tháng 8, và chúng là chín lần thực của hai năm này.
:::

Chín lần giao hội nằm trong các dải chính là chín lần thực của năm 2026 và 2027 trong các bảng của NASA [@espenak2026]. Về phía Mặt Trời, đó là các lần nhật thực hình khuyên ngày 17 tháng 2 năm 2026 ($\beta = -\qty{0.93}{°}$) và ngày 6 tháng 2 năm 2027 ($-\qty{0.27}{°}$). Rồi đến các lần nhật thực toàn phần ngày 12 tháng 8 năm 2026 ($\qty{0.90}{°}$) và ngày 2 tháng 8 năm 2027 ($\qty{0.15}{°}$). Về phía Mặt Trăng, đó là lần nguyệt thực toàn phần ngày 3 tháng 3 năm 2026 ($-\qty{0.36}{°}$) và lần nguyệt thực một phần ngày 28 tháng 8 năm 2026 ($\qty{0.47}{°}$). Còn lại là các lần nguyệt thực nửa tối ngày 20 tháng 2, 18 tháng 7 và 17 tháng 8 năm 2027 ($-\qty{1.06}{°}$, $-\qty{1.43}{°}$ và $\qty{1.16}{°}$). Những lần trượt gần nhất không cho thực: trăng non ngày 19 tháng 3 năm 2026 ($\qty{1.75}{°}$) và trăng tròn ngày 22 tháng 1 năm 2027 ($\qty{1.66}{°}$). Đường nút quay về phía tây một vòng trong 18,6 năm, nên các mùa thực đến sớm hơn khoảng 19 ngày mỗi năm.

## Lần nguyệt thực ngày 7 tháng 9 năm 2025

Hình học này đúng đến đâu? Lần nguyệt thực của @fig:ems-opening kiểm tra chi tiết điều đó. Ta lấy vị trí của Mặt Trời và Mặt Trăng cứ 2 phút một lần từ JPL Horizons [@horizons2026]. Với bóng, ta dùng @eq:ems-shadow-radii, phóng to theo quy tắc của các bảng NASA. Từ đó ta tìm các thời điểm mép Mặt Trăng gặp mép bóng tối, @fig:ems-lunar-eclipse-2025. Các thời điểm này khớp với các bảng của NASA [@espenak2026] trong phạm vi 7 giây.

::: figure fig:ems-lunar-eclipse-2025 {fig=a1-02-lunar-eclipse-2025 width=1}
Lần nguyệt thực ngày 7 tháng 9 năm 2025, tính từ JPL Horizons cứ 2 phút một lần. (a) Khoảng cách từ tâm Mặt Trăng đến tâm bóng trong suốt đêm. Bốn lần tiếp xúc với bóng tối, từ U1 đến U4, xảy ra khi khoảng cách này bằng bán kính bóng tối cộng hoặc trừ bán kính Mặt Trăng. (b) Các thời điểm tiếp xúc tính ở đây, theo UT, và các thời điểm của NASA [@espenak2026]. U1 16:27:07 so với 16:27:02, U2 17:30:45 so với 17:30:41, U3 18:52:54 so với 18:52:47, và U4 19:56:33 so với 19:56:26. Pha một phần kéo dài 209 phút và pha toàn phần kéo dài 82 phút.
:::

::: example ex:ems-lunar-2025 (Mặt Trăng ở trong bóng bao lâu)
Vào giữa lần nguyệt thực ngày 7 tháng 9 năm 2025, bán kính của bóng tối là $\qty{0.736}{°}$ và bán kính của Mặt Trăng là $\qty{0.269}{°}$. Khi đó tâm Mặt Trăng đi qua cách tâm bóng tối $\qty{0.272}{°}$. Mặt Trăng đi qua bóng với tốc độ $\qty{0.555}{°}$ mỗi giờ. Tìm thời gian kéo dài của pha toàn phần và của pha một phần.

Coi đường đi của Mặt Trăng là một đường thẳng cắt ngang một đường tròn. Gọi $s_u$ và $s_M$ là bán kính góc của bóng tối và của Mặt Trăng. Pha toàn phần kéo dài trong khi tâm Mặt Trăng còn cách tâm bóng tối không quá $s_u - s_M = \qty{0.467}{°}$. Trên một đường thẳng cách tâm một khoảng $b = \qty{0.272}{°}$, đó là một dây cung có nửa chiều dài
$$ \sqrt{(\qty{0.467}{°})^2 - (\qty{0.272}{°})^2} = \qty{0.380}{°} . $$
Mặt Trăng mất $2 \times \qty{0.380}{°}/(\qty{0.555}{°/h}) = \qty{1.37}{h} = \qty{82}{min}$ để đi hết dây cung đó. Pha một phần kéo dài trong khi tâm còn cách không quá $s_u + s_M = \qty{1.005}{°}$; dây cung có nửa chiều dài $\qty{0.967}{°}$, và Mặt Trăng mất $\qty{3.48}{h} = \qty{209}{min}$. NASA cho 1 giờ 22 phút và 3 giờ 29 phút [@espenak2026]. Độ sâu của Mặt Trăng trong bóng tối vào giữa lần thực, tính theo phần của đường kính Mặt Trăng, là độ lớn bóng tối (umbral magnitude), $(s_u + s_M - b)/(2s_M) = 1{,}36$; NASA cho 1,3619.
:::

## Bóng của Mặt Trăng trên Trái Đất

Cũng các công thức ấy cho kích thước bóng của Mặt Trăng trên mặt đất. Lần nhật thực ngày 2 tháng 8 năm 2027 là toàn phần dọc theo một dải chạy qua miền nam Tây Ban Nha, Bắc Phi và bán đảo Ả Rập. Vào lúc cực đại, khoảng 10:07 UT, Mặt Trăng cách tâm Trái Đất $\qty{357384}{km}$ và Mặt Trời cách $\qty{151828583}{km}$. Trục của bóng đi qua cách tâm Trái Đất $0{,}142$ bán kính Trái Đất. Nó gặp mặt đất gần Luxor ở Ai Cập, @fig:ems-umbra-on-earth.

::: example ex:ems-umbra-width (Bề rộng của bóng Mặt Trăng)
Vào ngày 2 tháng 8 năm 2027, lúc 10:07 UT, điểm trên mặt đất nằm trên trục của bóng cách tâm Mặt Trăng $x = \qty{351073}{km}$. Mặt Trăng cách Mặt Trời $\qty{151471200}{km}$. Tìm đường kính của bóng tối trên mặt đất, coi bóng rơi thẳng đứng xuống.

Theo @eq:ems-shadow-radii với $R = \qty{1737.4}{km}$ và $R_\odot = \const{R_sun}$,
$$ r_u = \qty{1737.4}{km} - \qty{351073}{km} \times \frac{\qty{693963}{km}}{\qty{151471200}{km}} = \qty{1737.4}{km} - \qty{1608.4}{km} = \qty{129.0}{km} . $$
Đường kính của bóng tối là $\qty{258}{km}$. NASA cho bề rộng của dải thực vào lúc cực đại là $\qty{258}{km}$ [@espenak2026]. Bóng di chuyển trên mặt đất với tốc độ khoảng $\qty{0.67}{km/s}$, nên nó mất khoảng 385 s để đi qua một điểm trên đường trung tâm. NASA cho 6 phút 23 giây, tức 383 s. Ở đây Mặt Trời lên cao, nên bóng rơi gần như thẳng đứng. Gần hai đầu của dải, bóng rơi xiên, tạo thành hình bầu dục dài hơn và di chuyển nhanh hơn.
:::

::: figure fig:ems-umbra-on-earth {fig=a1-02-umbra-on-earth width=0.9}
Bóng của Mặt Trăng trên Trái Đất ngày 2 tháng 8 năm 2027 lúc 10:07 UT, lúc thực cực đại, tính từ Horizons. Trái Đất nhìn từ Mặt Trời, với bóng tối (màu đen, rộng 258 km, phóng to trong khung) gần Luxor. Bóng nửa tối (màu xám) phủ miền đông nam và miền trung châu Âu, miền đông bắc và miền đông châu Phi, và miền tây châu Á. Trong bóng nửa tối, Mặt Trời bị che một phần. Phần trong khung không theo tỉ lệ.
:::

Khi Trái Đất quay và Mặt Trăng chuyển động, bóng tối quét một dải dài và hẹp. @fig:ems-eclipse-paths cho thấy các đường trung tâm của hai lần nhật thực toàn phần năm 2026 và 2027. Ta tính chúng từ Horizons, bằng cách tìm giao điểm của trục bóng với elipxoit Trái Đất mỗi phút. Thực cực đại ngày 12 tháng 8 năm 2026 rơi vào ngoài khơi bờ biển phía tây Iceland lúc khoảng 17:46 UT. Pha toàn phần khi đó dài khoảng 2 phút 19 giây. Thực cực đại ngày 2 tháng 8 năm 2027 rơi vào gần Luxor lúc khoảng 10:07 UT, với pha toàn phần dài khoảng 6 phút 26 giây. NASA cho 2 phút 18 giây và 6 phút 23 giây [@espenak2026]. Không dải nào đi qua Việt Nam.

::: figure fig:ems-eclipse-paths {fig=a1-02-eclipse-paths width=1}
Các đường trung tâm của các lần nhật thực toàn phần ngày 12 tháng 8 năm 2026 (nét liền) và ngày 2 tháng 8 năm 2027 (nét đứt) trên bản đồ một phần thế giới. Chúng được tính từ JPL Horizons sau mỗi phút, với một chấm sau mỗi 15 phút. Dải năm 2026 chạy từ Siberia qua vùng Bắc Cực đến Greenland, Iceland và Tây Ban Nha. Dải năm 2027 chạy từ Đại Tây Dương qua miền nam Tây Ban Nha, Bắc Phi, Ai Cập và bán đảo Ả Rập đến Ấn Độ Dương. Các vòng tròn rỗng đánh dấu thực cực đại của mỗi lần, ở 65,2° B, 25,2° T và ở 25,4° B, 33,3° Đ.
:::

## Chu kì saros

Khi nào một lần thực tương tự sẽ trở lại? Người Babylon phát hiện rằng các lần thực lặp lại sau 223 tháng giao hội [@espenak2026]. Chu kì này ngày nay được gọi là **chu kì saros**. Nó đúng được vì ba loại tháng gần như khớp với nhau. Mặt Trăng trở lại cùng một pha sau một tháng giao hội, và trở lại cùng một nút sau một tháng giao điểm dài 27,212221 ngày. Nó trở lại cùng một khoảng cách sau một tháng cận điểm dài 27,554550 ngày. Khi đó
$$ 223 \times \qty{29.530589}{d} = \qty{6585.321}{d} , \quad 242 \times \qty{27.212221}{d} = \qty{6585.357}{d} , \quad 239 \times \qty{27.554550}{d} = \qty{6585.537}{d} . $$
Sau 6585,32 ngày, tức 18 năm 11 ngày, trăng non rơi vào gần như cùng một chỗ so với nút. Nó cũng ở gần như cùng một khoảng cách, @fig:ems-saros. Vì thế lần thực trở lại với hình dạng và độ dài gần như cũ. Nhưng phần dôi 0,32 ngày có nghĩa là Trái Đất đã quay thêm một phần ba vòng. Vì vậy dải thực dời đi một phần ba vòng quanh thế giới về phía tây. Lần nhật thực toàn phần ngày 2 tháng 8 năm 2027 đến sau lần nhật thực ngày 22 tháng 7 năm 2009 đúng một chu kì saros. Lần năm 2009 đi qua Ấn Độ và Trung Quốc, và là nhật thực toàn phần dài nhất thế kỉ này. Cả hai thuộc loạt mà NASA đánh số 136 [@espenak2026]. Lần nguyệt thực ngày 7 tháng 9 năm 2025 thuộc loạt 128, sau lần nguyệt thực toàn phần ngày 28 tháng 8 năm 2007 một chu kì saros.

::: figure fig:ems-saros {fig=a1-02-saros width=0.9}
Vì sao chu kì saros đúng. Số tháng giao hội, tháng giao điểm và tháng cận điểm nằm gọn trong một khoảng thời gian, quanh 6585 ngày: 223 tháng giao hội, 242 tháng giao điểm và 239 tháng cận điểm kết thúc cách nhau không quá 0,22 ngày (ba dấu). Tháng giao điểm là thời gian trở lại nút, tháng cận điểm là thời gian trở lại điểm cận địa.
:::

::: check chk:ems-eclipses
1. Vì sao không phải lần trăng tròn nào cũng có nguyệt thực?
2. Vào một ngày, Mặt Trăng ở cách $\qty{405000}{km}$ và đường kính góc của nó nhỏ hơn của Mặt Trời. Nếu hôm đó có nhật thực, thì trên đường trung tâm đó là loại nhật thực nào?
3. Một lần nhật thực được thấy ở một nơi nào đó. Lần nhật thực tương tự tiếp theo sẽ xảy ra vào khoảng khi nào, và ở đâu?
:::

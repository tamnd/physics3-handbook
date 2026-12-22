---
title: Bề mặt và chu kì
source: content/A1-astronomy/07-the-sun-as-a-star/06-str-surface.md
source_hash: 199c4178
translator: agent:m1ch08
reviewed_by: ""
---

Mặt Trời là một quả cầu khí, vậy mà nó có mép rõ nét. Nhìn qua lỗ kim hay trên ảnh chụp từ vũ trụ, @fig:str-opening, đĩa Mặt Trời dừng lại gọn gàng trên nền trời đen. Mục này hỏi mép ấy là gì, và ánh sáng rời khỏi mép cho ta biết điều gì. Sau đó, các vết đen trên đĩa dẫn ta đến từ trường của Mặt Trời và một chu kì mười một năm. Phía trên bề mặt là một lớp khí mỏng và nóng, mà mắt chỉ thấy được khi có nhật thực.

## Quang quyển

Vì sao một quả cầu khí lại có bề mặt? Ánh sáng ta thấy rời Mặt Trời từ một lớp mỏng, gọi là **quang quyển**. Bên dưới lớp này, khí đặc đến mức ánh sáng không đi qua được. Bên trên, khí loãng đến mức ánh sáng thoát ra tự do. Khí chuyển từ chắn sáng sang trong suốt trên một bề dày hơn 400 km một chút [@fraknoi2022, Mục 15.1]. Nhìn từ Trái Đất, 400 km trên Mặt Trời trải ra một góc $\qty{400}{km}/\qty{1.496e8}{km} = \qty{2.7e-6}{rad}$, tức $\qty{0.55}{″}$. Góc này nhỏ hơn cả trăm lần so với góc nhỏ nhất mà mắt phân biệt được, nên mép trông rõ nét. Nhiệt độ của quang quyển khoảng $\qty{5800}{K}$, gần với nhiệt độ hiệu dụng $\qty{5772}{K}$ của @eq:str-teff.

## Tối dần về phía mép

Hãy nhìn kĩ một ảnh Mặt Trời giữ đúng độ sáng thật. Đĩa không sáng đều mà mờ dần về phía mép, @fig:str-limb. **Hiện tượng tối dần về phía mép** này cho thấy nhiệt độ trong quang quyển giảm theo độ cao. Ở tâm đĩa, ta nhìn thẳng xuống, và ánh sáng đến với ta xuất phát từ lớp khí sâu và nóng. Gần mép, còn gọi là rìa đĩa, ta nhìn xiên vào. Khi đó đường ngắm đi qua cùng một bề dày khí nhưng ở cao hơn, nơi khí nguội hơn và phát ít ánh sáng hơn.

::: figure fig:str-limb {fig=a1-07-limb width=1}
(a) Mặt Trời ngày 8 tháng 5 năm 2024 qua thiết bị HMI của SDO, giữ nguyên sự tối dần về phía mép, vẽ bằng tám sắc xám [@jsoc2026]. Các sắc xám chỉ cho biết thứ tự độ sáng, vì giá trị xám của ảnh này không phải là cường độ đã hiệu chuẩn. (b) Độ sáng dọc theo đĩa theo gần đúng Eddington, @eq:str-limb, tính theo tỉ số với độ sáng ở tâm. Ảnh do NASA/SDO và các nhóm khoa học AIA, EVE và HMI cung cấp.
:::

Một mô hình đơn giản, gần đúng Eddington, cho độ sáng $I$ tại một điểm của đĩa theo tỉ số với độ sáng ở tâm $I_\mathrm{c}$ [@carroll2007]:
$$ \frac{I}{I_\mathrm{c}} = \frac{2 + 3\cos\theta}{5} . $$ {#eq:str-limb}
Ở đây $\theta$ là góc giữa đường ngắm và phương thẳng đứng tại điểm đó của bề mặt. Một điểm cách tâm đĩa khoảng $r$ có $\cos\theta = \sqrt{1 - r^2/R_\odot^2}$. Ở nửa bán kính, đĩa còn giữ 0,92 độ sáng ở tâm. Ở $0.8\,R_\odot$ nó còn 0,76, và ở mép chỉ còn 0,4. Phần lớn sự mờ đi diễn ra trong một phần năm bán kính ngoài cùng.

## Cấu trúc hạt

Ở độ phân giải cao, quang quyển không phẳng lặng. Nó phủ đầy những ô sáng, gọi là các hạt, xen giữa là những rãnh tối, @fig:str-granulation. Đó là phần trên cùng của dòng đối lưu ở @sec:str-interior. Khí nóng đi lên ở giữa mỗi ô với tốc độ 2 đến 3 km/s, tỏa ra, nguội đi rồi chìm xuống ở các rãnh. Một hạt rộng 700 đến 1000 km và tồn tại 5 đến 10 phút. Phần giữa hạt nóng hơn các rãnh 50 đến 100 K [@fraknoi2022, Mục 15.1]. Các ô lớn hơn, gọi là siêu hạt, rộng khoảng 35 000 km và tồn tại khoảng một ngày.

::: figure fig:str-granulation {fig=a1-07-granulation width=1}
Cấu trúc hạt, là hình vẽ chứ không phải ảnh chụp. (a) Một mảng quang quyển $\qty{8000}{km}$ nhân $\qty{4000}{km}$ nhìn từ trên xuống: các hạt sáng rộng khoảng $\qty{1000}{km}$, xen giữa là các rãnh tối. (b) Mặt cắt qua những ô như vậy: khí nóng đi lên ở giữa mỗi ô, tỏa ra ở bề mặt, nguội đi và chìm xuống ở các rãnh. Chiều sâu không theo tỉ lệ. Kích thước theo @fraknoi2022, Mục 15.1.
:::

Nhìn từ Trái Đất, một hạt rộng 1000 km trải ra khoảng $\qty{1.4}{″}$, gần bằng độ nhòe do không khí gây ra. Kính thiên văn tốt trên mặt đất và ngoài không gian phân giải được nó, còn các ảnh của @fig:str-opening thì không.

## Vết đen Mặt Trời

Các đốm tối trên đĩa là **vết đen Mặt Trời**. @fig:str-sunspot cho thấy nhóm lớn 13664 vào tháng 5 năm 2024. Mỗi vết có lõi tối, gọi là vùng tối, nằm trong một viền xám nhạt hơn, gọi là vùng nửa tối. Một vết lớn rộng hơn Trái Đất, và nhóm này trải dài hơn 200 000 km. Các vết tồn tại từ vài giờ đến vài tháng [@fraknoi2022, Mục 15.2].

::: figure fig:str-sunspot {fig=a1-07-sunspot width=1}
Nhóm vết đen 13664 ngày 8 tháng 5 năm 2024 qua thiết bị HMI của SDO [@jsoc2026], trong khung 325 nhân 195 giây cung, phía bắc ở trên và phía tây ở bên phải. (a) Trong ánh sáng nhìn thấy, vẽ theo các mức: vùng tối đậm nhất, vùng nửa tối bằng hai sắc xám. Đĩa Trái Đất và thanh dài $\qty{50000}{km}$ cho biết tỉ lệ. (b) Từ trường dọc theo đường ngắm trên cùng khung ấy: màu đỏ ở nơi nó hướng về phía ta, xám đậm ở nơi nó hướng ra xa, trắng ở nơi nó yếu hơn $\qty{0.01}{T}$. Ảnh do NASA/SDO và các nhóm khoa học AIA, EVE và HMI cung cấp.
:::

Vết đen chỉ tối khi đứng cạnh phần quang quyển sáng hơn xung quanh. Vùng tối có nhiệt độ khoảng $\qty{3800}{K}$, so với $\qty{5800}{K}$ của quang quyển [@fraknoi2022, Mục 15.2]. Theo định luật Stefan-Boltzmann, mỗi mét vuông vùng tối phát ra một tỉ lệ
$$ \left( \frac{\qty{3800}{K}}{\qty{5800}{K}} \right)^4 = 0.18 $$
so với công suất của quang quyển. Nếu cắt riêng ra và nhìn một mình, vùng tối vẫn sáng chói.

Các vết nguội hơn là do từ trường. Năm 1896, Pieter Zeeman phát hiện rằng từ trường tách một vạch phổ thành nhiều vạch [@fraknoi2022, Mục 15.2]. Độ tách cho biết cường độ của từ trường, còn sự phân cực của ánh sáng cho biết hướng của nó. Đo theo cách này, vết nào cũng chứa từ trường mạnh. Từ trường làm chậm dòng khí đi lên bên dưới vết, nên ít nhiệt đến được bề mặt vết hơn. Phần (b) của @fig:str-sunspot cho thấy từ trường này. Trên các vùng tối của nhóm 13664, từ trường dọc theo đường ngắm lên tới $\qty{0.19}{T}$. Trên phần lớn quang quyển yên tĩnh, nó ở dưới $\qty{0.01}{T}$. Ở một số vết, từ trường hướng ra khỏi Mặt Trời, ở các vết khác lại hướng vào trong, nên một nhóm chứa những mảng mang cả hai dấu.

## Chu kì mười một năm

Số vết đen không cố định. Heinrich Schwabe đếm chúng từ năm 1826 đến năm 1850 và thấy số vết tăng rồi giảm trong khoảng mười năm [@fraknoi2022, Mục 15.2]. Ngày nay Trung tâm Dữ liệu Thế giới SILSO ở Brussels lưu giữ bản ghi này. Số vết đen của trung tâm tính mười cho mỗi nhóm và một cho mỗi vết, từ kết quả của nhiều người quan sát [@clette2016]. @fig:str-sunspot-number cho thấy bản ghi từ năm 1749 [@silso2026].

::: figure fig:str-sunspot-number {fig=a1-07-sunspot-number width=1}
Số vết đen từ năm 1749: trung bình theo tháng (xám) và trung bình trên 13 tháng (đỏ), kèm số thứ tự của mỗi chu kì tại cực đại của nó. Số liệu: WDC-SILSO, Đài quan sát Hoàng gia Bỉ, Brussels [@silso2026; @clette2016].
:::

Sự tăng giảm này là **chu kì Mặt Trời**. Từ năm 1755, bản ghi có 24 chu kì trọn vẹn. Chúng kéo dài từ 9 đến 13,7 năm, trung bình 11,0 năm. Độ cao của chúng khác nhau nhiều: cực đại đã làm trơn của chu kì 19, năm 1958, đạt 285, còn chu kì 24, năm 2014, chỉ đạt 116. Chu kì 25 lên đỉnh vào tháng 10 năm 2024, ở mức 161.

Các vết cũng dịch chuyển. Đầu mỗi chu kì, chúng xuất hiện ở vĩ độ khoảng 25 đến 30 độ, cả bắc lẫn nam. Chu kì càng tiến triển, chúng xuất hiện càng gần xích đạo, và những vết cuối cùng của chu kì nằm ở khoảng 5 đến 10 độ. Vẽ vĩ độ theo thời gian, các vết của mỗi chu kì tạo thành một cặp cánh, @fig:str-butterfly, và đồ thị này được gọi là biểu đồ cánh bướm [@hathaway2015]. Trong chu kì 23, vĩ độ trung bình của các vết là 22 độ trong hai năm đầu và 8 độ trong hai năm cuối.

::: figure fig:str-butterfly {fig=a1-07-butterfly width=1}
Biểu đồ cánh bướm: vĩ độ $\phi$ của các vết đen theo thời gian từ năm 1874. Mỗi ô ứng với bốn vòng quay của Mặt Trời, khoảng 0,3 năm, và một dải vĩ độ rộng 2 độ. Ô được tô màu nếu có vết phủ lên, càng đậm khi diện tích càng lớn. Số liệu: Đài quan sát Hoàng gia Greenwich và USAF/NOAA, do NASA/MSFC tổng hợp [@hathaway2015; @msfc2026], và bản tóm tắt các vùng hoạt động Mặt Trời của NOAA từ năm 2016 [@swpc2026srs].
:::

Từ trường có chu kì riêng. Xét vết dẫn đầu của một cặp, tức vết đi trước khi Mặt Trời quay. Từ trường của nó mang một dấu ở bán cầu bắc và dấu kia ở bán cầu nam. Sang mỗi chu kì mới, hai dấu đổi chỗ cho nhau [@hathaway2015]. Vì vậy từ trường chỉ trở về trạng thái ban đầu sau hai chu kì, khoảng 22 năm [@fraknoi2022, Mục 15.2].

## Vành nhật hoa và gió Mặt Trời

Phía trên quang quyển, nhiệt độ thoạt tiên giảm một chút rồi tăng lên, @fig:str-atmosphere. Trong sắc quyển, một lớp dày 2000 đến 3000 km, khí đạt khoảng $\qty{10000}{K}$. Sau đó, qua một vùng chuyển tiếp mỏng, nhiệt độ vọt lên một triệu kelvin và hơn nữa. Lớp khí quyển ngoài cùng này là **vành nhật hoa** [@fraknoi2022, Mục 15.1].

::: figure fig:str-atmosphere {fig=a1-07-atmosphere width=0.8}
Nhiệt độ của khí quyển Mặt Trời theo độ cao phía trên bề mặt nhìn thấy, vẽ dạng sơ đồ theo @fraknoi2022, Mục 15.1. Trục nhiệt độ theo thang logarit. Quang quyển và vùng chuyển tiếp mỏng được tô màu.
:::

Vành nhật hoa nóng nhưng loãng. Ở chân, nó chứa khoảng $10^9$ nguyên tử trong mỗi xentimét khối, so với $10^{16}$ ở phần trên của quang quyển [@fraknoi2022, Mục 15.1]. Ít khí như vậy nên nó phát ít ánh sáng, chỉ khoảng một nửa ánh sáng của trăng tròn [@fraknoi2022, Mục 15.1]. Bầu trời xanh ban ngày che lấp nó. Khi Mặt Trăng che khuất quang quyển trong một lần nhật thực toàn phần, vành nhật hoa hiện ra thành một quầng sáng nhạt quanh đĩa đen. Một lần nhật thực như vậy đã đi qua Greenland, Iceland và Tây Ban Nha ngày 12 tháng 8 năm 2026. Điều gì giữ cho vành nhật hoa nóng như vậy, phía trên một bề mặt chỉ 5800 K, đến nay vẫn chưa được hiểu đầy đủ. Phần lớn các câu trả lời đều hướng đến từ trường, thứ mang năng lượng từ vùng đối lưu bên dưới lên.

Vành nhật hoa quá nóng nên Mặt Trời không giữ được nó. Khí của nó tràn ra không gian thành **gió Mặt Trời**, với tốc độ khoảng 400 km/s ở gần Trái Đất. Gió mang đi một đến hai triệu tấn mỗi giây [@fraknoi2022, Mục 15.1]. Với tốc độ này, gió vượt qua $\qty{1.496e8}{km}$ đến Trái Đất trong khoảng bốn ngày. Gió lấy đi khối lượng của Mặt Trời ít hơn ánh sáng: theo @ex:str-mass-loss, ánh sáng mang đi 4,26 triệu tấn mỗi giây.

::: check chk:str-surface
1. Vì sao mép Mặt Trời trông rõ nét, dù Mặt Trời là một quả cầu khí?
2. Theo @eq:str-limb, ở khoảng cách $0.9\,R_\odot$ tính từ tâm, đĩa còn giữ bao nhiêu phần độ sáng ở tâm?
3. Một vùng tối có nhiệt độ $\qty{4300}{K}$. Mỗi mét vuông của nó phát ra bao nhiêu phần công suất của một mét vuông quang quyển ở $\qty{5800}{K}$?
4. Đầu chu kì, các vết xuất hiện ở những vĩ độ nào, và cuối chu kì thì ở những vĩ độ nào?
5. Vì sao mắt chỉ thấy được vành nhật hoa trong lần nhật thực toàn phần?
:::

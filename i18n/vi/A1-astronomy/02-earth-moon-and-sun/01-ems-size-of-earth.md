---
title: Kích thước của Trái Đất
source: content/A1-astronomy/02-earth-moon-and-sun/01-ems-size-of-earth.md
source_hash: "1406f63e"
translator: agent:m1ch12
reviewed_by: ""
---

Làm sao đo được cả Trái Đất mà không cần rời khỏi nhà? Người Hy Lạp ở thế kỉ thứ tư trước Công nguyên đã biết Trái Đất là quả cầu. Đến thế kỉ thứ ba trước Công nguyên, Eratosthenes đo được quả cầu ấy lớn đến đâu. Trước hết ta xem các bằng chứng cho hình cầu, rồi đến hình học trong phép đo của ông và giá trị thật của các con số ông có. Sau đó bạn tự làm lại phép đo này với hai thành phố của Việt Nam, hoặc với một thành phố và xích vĩ của Mặt Trời từ Chương 1.

## Bằng chứng cho một Trái Đất tròn

Vì sao người Hy Lạp tin rằng Trái Đất tròn? Aristotle đưa ra hai bằng chứng trong cuốn *On the Heavens* (Bàn về bầu trời), và cả hai đến nay vẫn đúng. Bằng chứng thứ nhất là bóng Trái Đất trên Mặt Trăng khi nguyệt thực, như trên @fig:ems-opening. Mép bóng luôn là cung tròn. Đĩa phẳng chỉ cho bóng tròn khi Mặt Trời ở ngay phía sau nó. Những lúc khác, bóng của đĩa là elip dẹt hoặc đoạn thẳng. Chỉ quả cầu mới cho bóng tròn từ mọi hướng. Bằng chứng thứ hai là chính bầu trời. Người đi về phía bắc thấy thiên cực lên cao dần, còn người đi về phía nam thấy những ngôi sao mới hiện ra ở phía nam. Chương 1 đã chỉ ra rằng độ cao của thiên cực bằng vĩ độ, @eq:sky-pole-altitude: nó bằng $\qty{9.2}{°}$ ở Cà Mau và $\qty{22.8}{°}$ ở Hà Giang. Nhưng nếu Trái Đất phẳng thì ở đâu thiên cực cũng cao như nhau.

Bằng chứng thứ ba đến từ biển. Con tàu đi ra xa không thu nhỏ dần thành một chấm. Thân tàu khuất trước, rồi đến boong, rồi đến đỉnh cột buồm, như thể tàu đang đi xuống dốc. Độ cong của mặt nước che phần dưới, @fig:ems-round-evidence. Vậy qua chỗ cong ấy ta nhìn được bao xa? Với mắt ở độ cao $h$ trên mặt biển, đường chân trời nằm ở chỗ đường ngắm tiếp xúc với mặt cầu, cách mắt một khoảng $d$. Tại đó đường ngắm vuông góc với bán kính, nên theo định lí Pythagoras

$$ (R + h)^2 = R^2 + d^2 , \qquad d = \sqrt{2Rh + h^2} \approx \sqrt{2Rh} , $$ {#eq:ems-horizon}

trong đó $R$ là bán kính Trái Đất, và phép gần đúng dùng được khi $h \ll R$. Cũng quy tắc ấy, nhìn từ phía bên kia, cho biết vật ở xa bị che mất bao nhiêu. Với vật cách mắt một khoảng $D$, phần dưới cùng của nó bị che đến độ cao $(D - d)^2/(2R)$.

::: figure fig:ems-round-evidence {fig=a1-02-round-evidence width=1}
Ba bằng chứng cho một Trái Đất tròn. (a) Bóng của Trái Đất trên Mặt Trăng trong một lần nguyệt thực có mép tròn ở mọi góc. (b) Một con thuyền cách $\qty{15}{km}$ so với một con mắt ở độ cao $\qty{2.0}{m}$ trên mặt biển: đường chân trời ở cách $\qty{5.05}{km}$, và độ cong của mặt biển che $\qty{7.8}{m}$ dưới cùng của con thuyền. Độ cao của chỗ lồi được phóng to 300 lần, không theo tỉ lệ. (c) Độ cao của thiên cực bằng vĩ độ, nên nó tăng từ $\qty{9.2}{°}$ ở Cà Mau lên $\qty{22.8}{°}$ ở Hà Giang.
:::

::: example ex:ems-boat (Một con thuyền sau đường chân trời)
Trên bãi biển Đà Nẵng, mắt bạn ở độ cao $\qty{2.0}{m}$ trên mặt biển. Đường chân trời ở cách bạn bao xa, và một con thuyền cách $\qty{15}{km}$ bị che mất bao nhiêu? Dùng bán kính trung bình $R = \const{R_E_mean}$.

Đường chân trời ở cách
$$ d = \sqrt{2Rh} = \sqrt{2 \times \const{R_E_mean} \times \qty{2.0}{m}} = \qty{5.05e3}{m} = \qty{5.05}{km} . $$
Con thuyền ở xa hơn đường chân trời $\qty{15}{km} - \qty{5.05}{km} = \qty{9.95}{km}$, nên phần dưới cùng của nó bị che đến độ cao
$$ \frac{(D - d)^2}{2R} = \frac{(\qty{9.95e3}{m})^2}{2 \times \const{R_E_mean}} = \qty{7.8}{m} . $$
Một chiếc thuyền đánh cá ở Đà Nẵng cao vài mét, nên ở khoảng cách $\qty{15}{km}$ chỉ đỉnh cột buồm của nó lộ ra, nếu có. Sự khúc xạ trong không khí bẻ cong ánh sáng một chút theo chỗ cong, nên trên thực tế phần bị che ít hơn một chút. Trên một mặt biển phẳng, con thuyền sẽ nhỏ dần nhưng vẫn hiện ra nguyên vẹn.
:::

## Eratosthenes ở Syene và Alexandria

Eratosthenes, người Cyrene, là người quản lí thư viện lớn của Alexandria, ở Ai Cập, vào khoảng năm 240 TCN. Cuốn sách của chính ông về phép đo này đã thất lạc, nên câu chuyện ta có đến từ nhà văn Hy Lạp Cleomedes, sống vài thế kỉ sau đó [@bowen2004]. Câu chuyện như sau.

Syene, tức Aswan ngày nay, nằm ở phía nam Alexandria trên sông Nile. Ở đó, giữa trưa ngày hạ chí, Mặt Trời đứng ngay trên đỉnh đầu. Kim của đồng hồ mặt trời ở đó không có bóng. Nhưng cùng lúc ấy ở Alexandria, kim lại có bóng. Eratosthenes đo góc của bóng trong một đồng hồ mặt trời hình cái bát: một phần năm mươi vòng tròn, $\qty{7.2}{°}$. Ông coi hai thành phố nằm trên cùng một kinh tuyến, và khoảng cách giữa chúng là 5000 stadia. Stadion là đơn vị độ dài của đường chạy trong sân thi đấu.

Vì sao chỉ một góc lại cho được kích thước của cả Trái Đất? Hình học ở đây dựa trên hai giả thiết. Trái Đất là quả cầu, và Mặt Trời ở xa đến mức các tia sáng đến hai thành phố song song với nhau. Khi đó góc của bóng ở Alexandria chính là góc tại tâm Trái Đất giữa hai thành phố, @fig:ems-eratosthenes.

::: figure fig:ems-eratosthenes {fig=a1-02-eratosthenes width=0.9 interactive=ems-eratosthenes}
Phép đo của Eratosthenes. Các tia song song của Mặt Trời đến Syene và Alexandria. Ở Syene, tia sáng chạy dọc theo phương thẳng đứng và cái kim không tạo bóng. Ở Alexandria, tia sáng hợp với cái kim góc $\Delta\theta = \qty{7.2}{°}$. Các phương thẳng đứng của hai thành phố gặp nhau tại tâm Trái Đất dưới cùng góc $\Delta\theta$, và cung giữa hai thành phố là $s = 5000$ stadia. Không theo tỉ lệ.
:::

::: derivation der:ems-circumference (Chu vi từ góc của một bóng)
Phương thẳng đứng tại mỗi thành phố hướng ra xa tâm Trái Đất. Tia sáng sượt qua đỉnh kim ở Alexandria song song với tia chạy dọc phương thẳng đứng ở Syene. Phương thẳng đứng của Alexandria cắt cả hai đường này. Góc giữa tia sáng và kim ở Alexandria, $\Delta\theta$, và góc giữa hai phương thẳng đứng tại tâm là hai góc so le trong của hai đường thẳng song song. Vậy chúng bằng nhau. Cung $s$ giữa hai thành phố chiếm một phần của cả chu vi $C$ đúng bằng phần mà $\Delta\theta$ chiếm trong một vòng tròn:
$$ \frac{s}{C} = \frac{\Delta\theta}{\qty{360}{°}} , \qquad C = \frac{\qty{360}{°}}{\Delta\theta}\, s . $$ {#eq:ems-circumference}
Hai thành phố phải nằm trên cùng một kinh tuyến, để cung chạy từ bắc xuống nam. Nếu không, $s$ là khoảng cách giữa hai vĩ tuyến của hai thành phố, đo dọc theo một kinh tuyến. Các bóng phải được đọc vào giữa trưa địa phương của mỗi thành phố, khi Mặt Trời ở trên kinh tuyến trời của thành phố đó.
:::

Với $\Delta\theta = \qty{360}{°}/50$ và $s = 5000$ stadia, @eq:ems-circumference cho $C = 50 \times 5000 = 250\,000$ stadia. Các tác giả về sau ghi 252 000 stadia.

## Các con số của ông đáng tin đến đâu?

Mọi số liệu đầu vào của Eratosthenes đều lệch một chút. Aswan ở $\qty{24.09}{°}$ B. Năm 240 TCN, độ nghiêng của hoàng đạo là $\qty{23.72}{°}$, và nó giảm khoảng $\qty{0.013}{°}$ mỗi thế kỉ. Vì vậy Mặt Trời giữa trưa ngày hạ chí cách thiên đỉnh Aswan $\qty{0.37}{°}$, chứ không ở ngay trên đỉnh đầu. Kim ở đó có bóng dài bằng 0,0065 chiều cao kim, khó thấy bên cạnh vùng nhòe ở mép bóng. Alexandria ở $\qty{31.20}{°}$ B, nên hiệu vĩ độ thật là $\qty{7.11}{°}$, chứ không phải $\qty{7.20}{°}$. Aswan lệch về phía đông Alexandria $\qty{3.0}{°}$, nên hai thành phố không nằm trên cùng một kinh tuyến. Dọc theo kinh tuyến, hai vĩ tuyến cách nhau 788 km, còn theo đường thẳng trên mặt đất, hai thành phố cách nhau 843 km.

Mối nghi ngờ lớn nhất là stadion. Các thành phố Hy Lạp dùng những stadion dài ngắn khác nhau, từ khoảng 157,5 m đến khoảng 185 m, và ta không biết Eratosthenes dùng loại nào. @fig:ems-eratosthenes-numbers cho thấy 250 000 stadia của ông thành bao nhiêu với mỗi loại. Với 157,5 m, ta được 39 400 km, thấp hơn 1,6 phần trăm so với chu vi qua hai cực, 40 008 km. Với 185 m, ta được 46 300 km, cao hơn 16 phần trăm. Vậy sai số thật của Eratosthenes nằm đâu đó trong khoảng từ 2 đến 16 phần trăm, và một số sai số của ông bù trừ nhau. Phương pháp thì đúng, và đó mới là điều quan trọng: hai góc và một khoảng cách cho ta kích thước của cả một hành tinh.

::: figure fig:ems-eratosthenes-numbers {fig=a1-02-eratosthenes-numbers width=0.9}
Chu vi của Eratosthenes, 250 000 stadia, đổi ra kilômét với ba độ dài của stadion mà các nhà sử học bàn đến: 157,5 m, 166,7 m và 185 m. Đường đứt nét là chu vi qua hai cực, 40 008 km, theo elipxoit GRS80. Cùng phương pháp đó, với vĩ độ thật của Alexandria và Aswan và khoảng cách 788 km giữa hai vĩ tuyến của chúng, cho 39 900 km.
:::

Ngay cả một phép đo hoàn hảo ở Việt Nam cũng cho kết quả nhỏ hơn 40 008 km, vì Trái Đất hơi dẹt. Con số 40 008 km là chu vi qua hai cực, theo elipxoit GRS80 của Trái Đất. Trên elipxoit này, một độ vĩ dài 110,57 km ở xích đạo và 111,69 km ở hai cực. Phép đo trên một cung ngắn gần Việt Nam cho độ dài một độ ở đó, khoảng 110,66 km. Từ đó ra chu vi 39 840 km. Hiệu so với 40 008 km, 0,4 phần trăm, là hiệu ứng thật của hình dạng Trái Đất, không phải sai số.

## Giữa trưa và bóng ngắn nhất

@eq:ems-circumference cần góc của Mặt Trời vào giữa trưa địa phương, khi Mặt Trời đi qua kinh tuyến trời. Lúc đó Mặt Trời cao nhất trên bầu trời, và que thẳng đứng có bóng ngắn nhất, chỉ đúng hướng bắc ở Việt Nam. @fig:ems-shadow-day theo dõi đầu bóng của một cái que cao $\qty{1.00}{m}$ ở Hà Nội suốt một ngày. Nhưng giữa trưa địa phương không phải là 12:00 trên đồng hồ. Ngày 20 tháng 3 năm 2027, giữa trưa địa phương ở Hà Nội đến lúc 12:04:11, theo `skychart`. Đồng hồ Việt Nam chạy theo giờ của kinh tuyến $\qty{105}{°}$ Đ. Hà Nội nằm phía đông kinh tuyến đó $\qty{0.85}{°}$, nên giữa trưa đến sớm hơn 3,4 phút. Phương trình thời gian của ngày hôm đó làm nó trễ đi 7,6 phút (@sec:sky-time).

::: figure fig:ems-shadow-day {fig=a1-02-shadow-day width=0.9}
Đầu bóng của một cái que thẳng đứng cao $\qty{1.00}{m}$ ở Hà Nội, từ 08:00 đến 16:00, nhìn từ trên xuống, với hướng bắc ở trên. Ngày 20 tháng 3 năm 2027, chưa đầy một ngày trước điểm phân, đầu bóng di chuyển trên một đường gần như thẳng từ tây sang đông. Bóng ngắn nhất, $\qty{0.390}{m}$ về phía bắc, đến vào giữa trưa địa phương, 12:04, theo `skychart`. Ngày 15 tháng 10 năm 2027, đầu bóng vẽ một đường cong, và bóng ngắn nhất, $\qty{0.565}{m}$, đến lúc 11:42.
:::

Gần giữa trưa, độ dài của bóng thay đổi chậm, nên dễ đọc độ dài ngắn nhất nhưng khó đọc đúng thời điểm. Cách tốt hơn để tìm giữa trưa là dựa vào tính đối xứng. Đánh dấu đầu bóng trên mặt đất vào những thời điểm cách đều trước và sau giữa trưa. Hai điểm có cùng độ dài nằm ở hai bên kinh tuyến. Vậy đường thẳng từ chân que đến trung điểm của hai điểm đó là đường bắc nam. @sec:ems-shadow-lab dùng cả hai cách.

Vì sao vào tháng 3 đầu bóng chạy thẳng, còn vào tháng 10 lại vẽ đường cong? Vào ngày điểm phân, Mặt Trời đi dọc theo xích đạo trời, và các tia sáng quét một mặt phẳng song song với xích đạo Trái Đất. Khi đó đầu bóng chạy trên một đường thẳng, là giao tuyến của mặt phẳng ấy với mặt đất. Vào những ngày khác, các tia sáng quét một mặt nón, và đầu bóng vẽ một đường cong, ở Việt Nam là hypebol.

## Hai thành phố ở Việt Nam

Bạn có thể lặp lại phép đo của Eratosthenes cùng một người bạn ở thành phố khác, và không ai cần Mặt Trời ở ngay trên đỉnh đầu. Mỗi người đọc góc của Mặt Trời tính từ thiên đỉnh vào giữa trưa địa phương. Khi đó hiệu của hai góc là góc tại tâm Trái Đất, @fig:ems-hanoi-hcmc. Xích vĩ của Mặt Trời bị triệt tiêu, vì trong cùng một ngày nó như nhau với cả hai người.

::: figure fig:ems-hanoi-hcmc {fig=a1-02-hanoi-hcmc width=0.9}
Hà Nội và Thành phố Hồ Chí Minh ngày 20 tháng 3 năm 2027, vào giữa trưa địa phương của mỗi nơi, 12:04 và 12:01. Mặt Trời cách thiên đỉnh của Hà Nội $\qty{21.31}{°}$ và cách thiên đỉnh của Thành phố Hồ Chí Minh $\qty{11.09}{°}$, nên các phương thẳng đứng của hai thành phố gặp nhau tại tâm Trái Đất dưới góc $\qty{10.22}{°}$. Dọc theo một kinh tuyến, hai vĩ tuyến của hai thành phố cách nhau 1129 km. Không theo tỉ lệ.
:::

::: example ex:ems-two-cities (Đo Trái Đất từ Hà Nội và Thành phố Hồ Chí Minh)
Ngày 20 tháng 3 năm 2027, một bạn đọc ở Hà Nội và một bạn đọc ở Thành phố Hồ Chí Minh, mỗi người dựng thẳng đứng một cái que cao $\qty{1.000}{m}$. Mỗi người đo bóng ngắn nhất của que mình. Bóng ở Hà Nội dài $\qty{0.390}{m}$, còn ở Thành phố Hồ Chí Minh dài $\qty{0.196}{m}$, cả hai đều hướng về phía bắc. Dọc theo một kinh tuyến, hai vĩ tuyến của hai thành phố cách nhau 1129 km. Tìm chu vi của Trái Đất.

Góc của Mặt Trời tính từ thiên đỉnh là $z = \arctan(s/L)$ với bóng $s$ của một cái que dài $L$:
$$ z_\mathrm{HN} = \arctan 0.390 = \qty{21.31}{°} , \qquad z_\mathrm{HCM} = \arctan 0.196 = \qty{11.09}{°} . $$
Cả hai bóng đều chỉ về phía bắc, nên Mặt Trời ở phía nam của cả hai thiên đỉnh, và góc tại tâm là hiệu của hai góc, $\Delta\theta = \qty{21.31}{°} - \qty{11.09}{°} = \qty{10.22}{°}$. Theo @eq:ems-circumference,
$$ C = \frac{\qty{360}{°}}{\qty{10.22}{°}} \times \qty{1129}{km} = \qty{39770}{km} . $$
Kết quả này thấp hơn 40 008 km 0,6 phần trăm. Trong đó, 0,4 phần trăm là do độ dẹt của Trái Đất, và phần còn lại do việc đọc các bóng. Sai số 1 mm ở một bóng làm $z$ thay đổi $\qty{0.05}{°}$ và $C$ thay đổi 0,5 phần trăm.
:::

Hai thành phố không nằm trên cùng một kinh tuyến, vậy điều đó có quan trọng không? Thành phố Hồ Chí Minh ở phía đông Hà Nội $\qty{0.78}{°}$, nên giữa trưa ở đó đến sớm hơn 3,1 phút. Nhưng trong 3 phút, xích vĩ của Mặt Trời thay đổi chưa đến $\qty{0.001}{°}$. Vì vậy mỗi bạn đọc có thể đo vào giữa trưa địa phương của thành phố mình. Trong @eq:ems-circumference, chỉ khoảng cách theo hướng bắc nam là đáng kể.

## Một thành phố và xích vĩ của Mặt Trời

Eratosthenes cần Syene, nơi Mặt Trời đứng ngay trên đỉnh đầu. Ngày nay, vào bất kì ngày nào, bạn cũng biết Mặt Trời ở trên đỉnh đầu nơi nào: ở vĩ độ bằng xích vĩ của nó, mà Chương 1 đã cho, @eq:sky-sun-declination. Vì vậy chỉ một bạn đọc ở một thành phố cũng làm được toàn bộ phép đo. Hãy đo góc của Mặt Trời tính từ thiên đỉnh của bạn vào giữa trưa địa phương, $z$. Đó là góc tại tâm giữa bạn và nơi Mặt Trời ở trên đỉnh đầu. Nếu Mặt Trời ở phía nam thiên đỉnh của bạn,
$$ z = \phi - \delta_\odot , $$ {#eq:ems-noon-zenith}
trong đó $\phi$ là vĩ độ của bạn. Cung $s$ là khoảng cách từ vĩ tuyến của bạn đến vĩ tuyến có vĩ độ $\delta_\odot$, mà bạn đo trên bản đồ bằng thước tỉ lệ của nó.

::: example ex:ems-one-city (Đo Trái Đất từ một thành phố)
Ngày 20 tháng 3 năm 2027, bóng ngắn nhất của một cái que cao $\qty{1.000}{m}$ ở Hà Nội dài $\qty{0.390}{m}$, hướng về phía bắc. `skychart` cho xích vĩ của Mặt Trời vào giữa trưa ở Hà Nội ngày hôm đó là $\delta_\odot = -\qty{0.25}{°}$. Trên bản đồ, vĩ tuyến của Hà Nội ở cách vĩ tuyến $\qty{0.25}{°}$ N 2354 km về phía bắc. Tìm chu vi.

Góc tính từ thiên đỉnh là $z = \arctan 0{,}390 = \qty{21.31}{°}$. Đây là góc tại tâm giữa Hà Nội và điểm mà Mặt Trời ở trên đỉnh đầu, ở $\qty{0.25}{°}$ N. Vậy
$$ C = \frac{\qty{360}{°}}{\qty{21.31}{°}} \times \qty{2354}{km} = \qty{39770}{km} . $$
Vĩ độ của Hà Nội cũng suy ra được từ @eq:ems-noon-zenith: $\phi = z + \delta_\odot = \qty{21.31}{°} - \qty{0.25}{°} = \qty{21.06}{°}$, so với $\qty{21.03}{°}$ trên bản đồ.
:::

Nhưng phải chăng bản đồ đã giấu sẵn kích thước Trái Đất trong thước tỉ lệ? Không, nên lập luận không rơi vào vòng luẩn quẩn. Thước tỉ lệ của bản đồ đến từ các phép đo đạc trên mặt đất, bằng những tam giác đo bằng thước dây và góc. Các nhà đo đạc ở thế kỉ thứ mười tám đã đo cung một độ theo cách này, ở Lapland và ở Peru. Họ thấy Trái Đất dẹt ở hai cực.

::: check chk:ems-size-of-earth
1. Vào một ngày nào đó, Mặt Trời giữa trưa cách thiên đỉnh $\qty{5.0}{°}$ ở thành phố A và $\qty{12.0}{°}$ ở thành phố B, cách A $\qty{780}{km}$ về phía bắc. Ở cả hai thành phố, Mặt Trời ở phía nam thiên đỉnh. Tìm chu vi của Trái Đất.
2. Vào hạ chí, Mặt Trời giữa trưa ở phía bắc thiên đỉnh của Hà Nội $\qty{2.41}{°}$. Bóng của một cái que cao $\qty{1.00}{m}$ dài bao nhiêu, và nó chỉ về hướng nào?
3. Vì sao các tia sáng của Mặt Trời phải song song thì @eq:ems-circumference mới đúng? Điều gì sẽ thay đổi nếu Mặt Trời chỉ ở cách xa vài nghìn kilômét?
:::

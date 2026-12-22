---
title: Kích thước của Trái Đất
source: content/A1-astronomy/02-earth-moon-and-sun/01-ems-size-of-earth.md
source_hash: "ff4beb79"
translator: agent:m1ch12
reviewed_by: ""
---

Người Hy Lạp ở thế kỉ thứ tư trước Công nguyên đã biết rằng Trái Đất là một quả cầu. Eratosthenes, ở thế kỉ thứ ba trước Công nguyên, đã đo xem nó lớn đến đâu. Mục này đưa ra các bằng chứng cho quả cầu, hình học của phép đo của ông, và giá trị thật của các con số ông có. Sau đó bạn làm lại chính phép đo này với hai thành phố của Việt Nam, hoặc với một thành phố và xích vĩ của Mặt Trời từ Chương 1.

## Bằng chứng cho một Trái Đất tròn

Aristotle đưa ra hai bằng chứng trong cuốn sách *On the Heavens* (Bàn về bầu trời) của ông, và cả hai đến nay vẫn đúng. Bằng chứng thứ nhất là bóng của Trái Đất trên Mặt Trăng trong một lần nguyệt thực, như trên @fig:ems-opening. Mép của nó luôn là một cung tròn. Một cái đĩa phẳng chỉ tạo bóng tròn khi Mặt Trời ở ngay phía sau nó, còn những lúc khác thì tạo một elip dẹt hoặc một đoạn thẳng. Chỉ một quả cầu mới tạo bóng tròn từ mọi hướng. Bằng chứng thứ hai là chính bầu trời. Một người đi về phía bắc thấy thiên cực lên cao dần, và khi đi về phía nam thì thấy những ngôi sao mới hiện ra ở phía nam. Ở Chương 1, độ cao của thiên cực bằng vĩ độ, @eq:sky-pole-altitude: nó bằng $\qty{9.2}{°}$ ở Cà Mau và $\qty{22.8}{°}$ ở Hà Giang. Trên một Trái Đất phẳng, thiên cực sẽ đứng ở cùng một độ cao ở mọi nơi.

Bằng chứng thứ ba đến từ biển. Một con tàu đi ra xa không thu nhỏ lại thành một điểm. Thân tàu khuất trước, rồi đến boong, rồi đến đỉnh cột buồm, như thể con tàu đi xuống một ngọn đồi. Độ cong của mặt nước che phần dưới, @fig:ems-round-evidence. Đường chân trời của một con mắt ở độ cao $h$ trên mặt biển nằm ở khoảng cách $d$, nơi đường ngắm tiếp xúc với mặt cầu. Đường ngắm vuông góc với bán kính tại điểm đó, nên theo định lí Pythagoras

$$ (R + h)^2 = R^2 + d^2 , \qquad d = \sqrt{2Rh + h^2} \approx \sqrt{2Rh} , $$ {#eq:ems-horizon}

với $h \ll R$, trong đó $R$ là bán kính của Trái Đất. Một vật ở khoảng cách $D$ tính từ mắt bị che phần dưới cùng đến độ cao $(D - d)^2/(2R)$, theo cùng quy tắc đó nhìn từ phía bên kia đường chân trời.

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

Eratosthenes, người Cyrene, là người quản lí thư viện lớn của Alexandria, ở Ai Cập, vào khoảng năm 240 TCN. Cuốn sách của chính ông về phép đo này đã bị thất lạc. Câu chuyện mà chúng ta có đến từ nhà văn Hy Lạp Cleomedes, vài thế kỉ sau đó [@bowen2004]. Câu chuyện như sau.

Ở Syene, tức Aswan ngày nay, nằm ở phía nam Alexandria trên sông Nile, Mặt Trời lúc giữa trưa vào ngày hạ chí đứng ngay trên đỉnh đầu. Cái kim của đồng hồ mặt trời ở đó không tạo bóng. Cùng lúc đó ở Alexandria, cái kim lại tạo bóng. Eratosthenes đo góc của nó trong một đồng hồ mặt trời hình cái bát: một phần năm mươi của một vòng tròn, $\qty{7.2}{°}$. Ông coi hai thành phố nằm trên cùng một kinh tuyến, và khoảng cách giữa chúng là 5000 stadia. Stadion là đơn vị độ dài của một đường chạy.

Hình học này dựa trên hai giả thiết. Trái Đất là một quả cầu, và Mặt Trời ở xa đến mức các tia sáng của nó đến hai thành phố song song với nhau. Khi đó góc của bóng ở Alexandria là góc tại tâm Trái Đất giữa hai thành phố, @fig:ems-eratosthenes.

::: figure fig:ems-eratosthenes {fig=a1-02-eratosthenes width=0.9 interactive=ems-eratosthenes}
Phép đo của Eratosthenes. Các tia song song của Mặt Trời đến Syene và Alexandria. Ở Syene, tia sáng chạy dọc theo phương thẳng đứng và cái kim không tạo bóng. Ở Alexandria, tia sáng hợp với cái kim góc $\Delta\theta = \qty{7.2}{°}$. Các phương thẳng đứng của hai thành phố gặp nhau tại tâm Trái Đất dưới cùng góc $\Delta\theta$, và cung giữa hai thành phố là $s = 5000$ stadia. Không theo tỉ lệ.
:::

::: derivation der:ems-circumference (Chu vi từ góc của một bóng)
Phương thẳng đứng tại mỗi thành phố hướng ra xa tâm Trái Đất. Tia Mặt Trời sượt qua đỉnh cái kim ở Alexandria song song với tia chạy dọc theo phương thẳng đứng ở Syene. Phương thẳng đứng của Alexandria cắt cả hai đường này. Góc giữa tia sáng và cái kim ở Alexandria, $\Delta\theta$, và góc giữa hai phương thẳng đứng tại tâm là hai góc so le trong của hai đường thẳng song song, nên chúng bằng nhau. Cung $s$ giữa hai thành phố chiếm một phần của cả chu vi $C$ đúng bằng phần mà $\Delta\theta$ chiếm trong một vòng tròn:
$$ \frac{s}{C} = \frac{\Delta\theta}{\qty{360}{°}} , \qquad C = \frac{\qty{360}{°}}{\Delta\theta}\, s . $$ {#eq:ems-circumference}
Hai thành phố phải nằm trên cùng một kinh tuyến, để cung chạy từ bắc xuống nam. Nếu không, $s$ là khoảng cách giữa hai vĩ tuyến của hai thành phố, đo dọc theo một kinh tuyến. Các bóng phải được đọc vào giữa trưa địa phương của mỗi thành phố, khi Mặt Trời ở trên kinh tuyến trời của thành phố đó.
:::

Với $\Delta\theta = \qty{360}{°}/50$ và $s = 5000$ stadia, @eq:ems-circumference cho $C = 50 \times 5000 = 250\,000$ stadia. Các tác giả về sau ghi 252 000 stadia.

## Các con số của ông đáng tin đến đâu?

Mọi số liệu đầu vào của Eratosthenes đều lệch một chút. Aswan ở $\qty{24.09}{°}$ B. Năm 240 TCN, độ nghiêng của hoàng đạo là $\qty{23.72}{°}$ (nó giảm khoảng $\qty{0.013}{°}$ mỗi thế kỉ), nên Mặt Trời giữa trưa ngày hạ chí cách thiên đỉnh của Aswan $\qty{0.37}{°}$, chứ không ở ngay trên đỉnh đầu. Một cái kim ở đó tạo bóng dài bằng 0,0065 chiều cao của nó, khó thấy bên cạnh vùng nhòe ở mép bóng. Alexandria ở $\qty{31.20}{°}$ B, nên hiệu vĩ độ thật là $\qty{7.11}{°}$, chứ không phải $\qty{7.20}{°}$. Aswan ở phía đông Alexandria $\qty{3.0}{°}$, nên hai thành phố không nằm trên cùng một kinh tuyến. Dọc theo một kinh tuyến, hai vĩ tuyến cách nhau 788 km. Theo đường thẳng trên mặt đất, hai thành phố cách nhau 843 km.

Mối nghi ngờ lớn nhất là stadion. Các thành phố Hy Lạp dùng những stadion có độ dài khác nhau, từ khoảng 157,5 m đến khoảng 185 m, và chúng ta không biết Eratosthenes muốn nói loại nào. @fig:ems-eratosthenes-numbers cho thấy 250 000 stadia của ông trở thành bao nhiêu với mỗi loại. Với 157,5 m, chúng cho 39 400 km, thấp hơn 1,6 phần trăm so với chu vi qua hai cực, 40 008 km. Với 185 m, chúng cho 46 300 km, cao hơn 16 phần trăm. Vậy sai số thật của Eratosthenes nằm đâu đó trong khoảng từ 2 đến 16 phần trăm, và một số sai số của ông bù trừ cho nhau. Phương pháp thì đúng, và đó là điều quan trọng: hai góc và một khoảng cách cho ta kích thước của một hành tinh.

::: figure fig:ems-eratosthenes-numbers {fig=a1-02-eratosthenes-numbers width=0.9}
Chu vi của Eratosthenes, 250 000 stadia, đổi ra kilômét với ba độ dài của stadion mà các nhà sử học bàn đến: 157,5 m, 166,7 m và 185 m. Đường đứt nét là chu vi qua hai cực, 40 008 km, theo elipxoit GRS80. Cùng phương pháp đó, với vĩ độ thật của Alexandria và Aswan và khoảng cách 788 km giữa hai vĩ tuyến của chúng, cho 39 900 km.
:::

Chu vi hiện đại qua hai cực, 40 008 km, đến từ elipxoit GRS80 của Trái Đất. Trái Đất hơi dẹt: một độ vĩ dài 110,57 km ở xích đạo và 111,69 km ở hai cực. Một phép đo trên một cung ngắn gần Việt Nam cho độ dài của một độ ở đó, khoảng 110,66 km, và do đó cho chu vi 39 840 km. Hiệu so với 40 008 km, 0,4 phần trăm, là một hiệu ứng thật của hình dạng Trái Đất, không phải một sai số.

## Giữa trưa và bóng ngắn nhất

@eq:ems-circumference cần góc của Mặt Trời vào giữa trưa địa phương, khi Mặt Trời đi qua kinh tuyến trời. Lúc đó nó cao nhất trên bầu trời, và một cái que thẳng đứng tạo bóng ngắn nhất, chỉ đúng hướng bắc ở Việt Nam. @fig:ems-shadow-day theo dõi đầu bóng của một cái que cao $\qty{1.00}{m}$ ở Hà Nội suốt một ngày. Ngày 20 tháng 3 năm 2027, giữa trưa địa phương của Hà Nội đến lúc 12:04:11, theo `skychart`, chứ không phải lúc 12:00. Đồng hồ của Việt Nam chạy theo giờ của kinh tuyến $\qty{105}{°}$ Đ, và Hà Nội ở phía đông kinh tuyến đó $\qty{0.85}{°}$, nên giữa trưa đến sớm hơn 3,4 phút. Phương trình thời gian của ngày hôm đó làm nó trễ đi 7,6 phút (@sec:sky-time).

::: figure fig:ems-shadow-day {fig=a1-02-shadow-day width=0.9}
Đầu bóng của một cái que thẳng đứng cao $\qty{1.00}{m}$ ở Hà Nội, từ 08:00 đến 16:00, nhìn từ trên xuống, với hướng bắc ở trên. Ngày 20 tháng 3 năm 2027, chưa đầy một ngày trước điểm phân, đầu bóng di chuyển trên một đường gần như thẳng từ tây sang đông. Bóng ngắn nhất, $\qty{0.390}{m}$ về phía bắc, đến vào giữa trưa địa phương, 12:04, theo `skychart`. Ngày 15 tháng 10 năm 2027, đầu bóng vẽ một đường cong, và bóng ngắn nhất, $\qty{0.565}{m}$, đến lúc 11:42.
:::

Gần giữa trưa, độ dài của bóng thay đổi chậm, nên độ dài ngắn nhất của nó dễ đọc nhưng thời điểm của nó thì không. Một cách tốt hơn để tìm giữa trưa là dựa vào tính đối xứng. Đánh dấu đầu bóng trên mặt đất vào những thời điểm cách đều trước và sau giữa trưa. Hai điểm có cùng độ dài nằm ở hai bên kinh tuyến, và đường thẳng từ chân que đến trung điểm của hai điểm đó là đường bắc nam. @sec:ems-shadow-lab dùng cả hai cách.

Vào ngày điểm phân, Mặt Trời di chuyển dọc theo xích đạo trời, và các tia sáng của nó quét một mặt phẳng song song với xích đạo của Trái Đất. Khi đó đầu bóng chạy trên một đường thẳng, là giao tuyến của mặt phẳng đó với mặt đất. Vào những ngày khác, các tia sáng quét một mặt nón, và đầu bóng vẽ một đường cong, ở Việt Nam là một hypebol.

## Hai thành phố ở Việt Nam

Bạn có thể lặp lại phép đo của Eratosthenes cùng một người bạn ở thành phố khác. Không ai trong hai bạn cần Mặt Trời ở ngay trên đỉnh đầu. Mỗi người đọc góc của Mặt Trời tính từ thiên đỉnh vào giữa trưa địa phương, và hiệu của hai góc là góc tại tâm Trái Đất, @fig:ems-hanoi-hcmc. Xích vĩ của Mặt Trời bị triệt tiêu, vì nó như nhau đối với cả hai người trong cùng một ngày.

::: figure fig:ems-hanoi-hcmc {fig=a1-02-hanoi-hcmc width=0.9}
Hà Nội và Thành phố Hồ Chí Minh ngày 20 tháng 3 năm 2027, vào giữa trưa địa phương của mỗi nơi, 12:04 và 12:01. Mặt Trời cách thiên đỉnh của Hà Nội $\qty{21.31}{°}$ và cách thiên đỉnh của Thành phố Hồ Chí Minh $\qty{11.09}{°}$, nên các phương thẳng đứng của hai thành phố gặp nhau tại tâm Trái Đất dưới góc $\qty{10.22}{°}$. Dọc theo một kinh tuyến, hai vĩ tuyến của hai thành phố cách nhau 1129 km. Không theo tỉ lệ.
:::

::: example ex:ems-two-cities (Đo Trái Đất từ Hà Nội và Thành phố Hồ Chí Minh)
Ngày 20 tháng 3 năm 2027, một bạn đọc ở Hà Nội và một bạn đọc ở Thành phố Hồ Chí Minh, mỗi người dựng thẳng đứng một cái que cao $\qty{1.000}{m}$ và đo bóng ngắn nhất của nó. Bóng ở Hà Nội dài $\qty{0.390}{m}$, còn ở Thành phố Hồ Chí Minh dài $\qty{0.196}{m}$, cả hai đều hướng về phía bắc. Dọc theo một kinh tuyến, hai vĩ tuyến của hai thành phố cách nhau 1129 km. Tìm chu vi của Trái Đất.

Góc của Mặt Trời tính từ thiên đỉnh là $z = \arctan(s/L)$ với bóng $s$ của một cái que dài $L$:
$$ z_\mathrm{HN} = \arctan 0.390 = \qty{21.31}{°} , \qquad z_\mathrm{HCM} = \arctan 0.196 = \qty{11.09}{°} . $$
Cả hai bóng đều chỉ về phía bắc, nên Mặt Trời ở phía nam của cả hai thiên đỉnh, và góc tại tâm là hiệu của hai góc, $\Delta\theta = \qty{21.31}{°} - \qty{11.09}{°} = \qty{10.22}{°}$. Theo @eq:ems-circumference,
$$ C = \frac{\qty{360}{°}}{\qty{10.22}{°}} \times \qty{1129}{km} = \qty{39770}{km} . $$
Kết quả này thấp hơn 40 008 km 0,6 phần trăm. Trong đó, 0,4 phần trăm là do độ dẹt của Trái Đất, và phần còn lại do việc đọc các bóng. Sai số 1 mm ở một bóng làm $z$ thay đổi $\qty{0.05}{°}$ và $C$ thay đổi 0,5 phần trăm.
:::

Hai thành phố không nằm trên cùng một kinh tuyến: Thành phố Hồ Chí Minh ở phía đông Hà Nội $\qty{0.78}{°}$, nên giữa trưa ở đó đến sớm hơn 3,1 phút. Trong 3 phút, xích vĩ của Mặt Trời thay đổi chưa đến $\qty{0.001}{°}$, nên mỗi bạn đọc có thể đo vào giữa trưa địa phương của thành phố mình. Điều quan trọng trong @eq:ems-circumference là khoảng cách theo hướng bắc nam.

## Một thành phố và xích vĩ của Mặt Trời

Eratosthenes cần Syene, nơi Mặt Trời đứng ngay trên đỉnh đầu. Ngày nay bạn biết Mặt Trời ở trên đỉnh đầu nơi nào vào bất kì ngày nào: ở vĩ độ bằng xích vĩ của nó, mà Chương 1 đã cho, @eq:sky-sun-declination. Vì vậy một bạn đọc ở một thành phố có thể tự làm toàn bộ phép đo. Góc của Mặt Trời tính từ thiên đỉnh của bạn vào giữa trưa địa phương, $z$, là góc tại tâm giữa bạn và nơi Mặt Trời ở trên đỉnh đầu. Nếu Mặt Trời ở phía nam thiên đỉnh của bạn,
$$ z = \phi - \delta_\odot , $$ {#eq:ems-noon-zenith}
trong đó $\phi$ là vĩ độ của bạn. Cung $s$ là khoảng cách từ vĩ tuyến của bạn đến vĩ tuyến có vĩ độ $\delta_\odot$, mà bạn đo trên bản đồ bằng thước tỉ lệ của nó.

::: example ex:ems-one-city (Đo Trái Đất từ một thành phố)
Ngày 20 tháng 3 năm 2027, bóng ngắn nhất của một cái que cao $\qty{1.000}{m}$ ở Hà Nội dài $\qty{0.390}{m}$, hướng về phía bắc. `skychart` cho xích vĩ của Mặt Trời vào giữa trưa ở Hà Nội ngày hôm đó là $\delta_\odot = -\qty{0.25}{°}$. Trên bản đồ, vĩ tuyến của Hà Nội ở cách vĩ tuyến $\qty{0.25}{°}$ N 2354 km về phía bắc. Tìm chu vi.

Góc tính từ thiên đỉnh là $z = \arctan 0{,}390 = \qty{21.31}{°}$. Đây là góc tại tâm giữa Hà Nội và điểm mà Mặt Trời ở trên đỉnh đầu, ở $\qty{0.25}{°}$ N. Vậy
$$ C = \frac{\qty{360}{°}}{\qty{21.31}{°}} \times \qty{2354}{km} = \qty{39770}{km} . $$
Vĩ độ của Hà Nội cũng suy ra được từ @eq:ems-noon-zenith: $\phi = z + \delta_\odot = \qty{21.31}{°} - \qty{0.25}{°} = \qty{21.06}{°}$, so với $\qty{21.03}{°}$ trên bản đồ.
:::

Việc dùng khoảng cách trên bản đồ không làm lập luận rơi vào vòng luẩn quẩn. Thước tỉ lệ của bản đồ đến từ các phép đo đạc trên mặt đất, bằng những tam giác được đo bằng thước dây và bằng góc, chứ không phải từ kích thước của Trái Đất. Các nhà đo đạc ở thế kỉ thứ mười tám đã đo cung một độ theo cách này ở Lapland và ở Peru, và thấy Trái Đất dẹt ở hai cực.

::: check chk:ems-size-of-earth
1. Vào một ngày nào đó, Mặt Trời giữa trưa cách thiên đỉnh $\qty{5.0}{°}$ ở thành phố A và $\qty{12.0}{°}$ ở thành phố B, cách A $\qty{780}{km}$ về phía bắc. Ở cả hai thành phố, Mặt Trời ở phía nam thiên đỉnh. Tìm chu vi của Trái Đất.
2. Vào hạ chí, Mặt Trời giữa trưa ở phía bắc thiên đỉnh của Hà Nội $\qty{2.41}{°}$. Bóng của một cái que cao $\qty{1.00}{m}$ dài bao nhiêu, và nó chỉ về hướng nào?
3. Vì sao các tia sáng của Mặt Trời phải song song thì @eq:ems-circumference mới đúng? Điều gì sẽ thay đổi nếu Mặt Trời chỉ ở cách xa vài nghìn kilômét?
:::

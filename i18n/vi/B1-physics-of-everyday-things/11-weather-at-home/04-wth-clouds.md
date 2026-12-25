---
title: Mây và sương mù
source: content/B1-physics-of-everyday-things/11-weather-at-home/04-wth-clouds.md
source_hash: "752521ee"
translator: agent
reviewed_by: ""
---

Lấy lon nước lạnh từ tủ lạnh ra vào một ngày hè, chỉ vài giây sau thành lon đã mờ xám vì nước. @sec:wth-humidity đã giải thích vì sao: không khí sát lon bị làm lạnh xuống dưới điểm sương. Mây cũng là thứ nước ấy, hình thành theo cùng cách ấy, chỉ là ở trên cao. @sec:wth-lapse-rate đã cho thấy mây bắt đầu ở đâu: ở độ cao mà không khí bốc lên đạt tới điểm sương. Mục này nhìn vào bên trong đám mây. Giọt nước hình thành trên cái gì, vì sao chúng lơ lửng, và làm sao mây có thể nằm sát mặt đất thành sương mù hay vươn tới đỉnh lớp có thời tiết thành mây dông?

## Giọt nước cần mầm

Giọt nước có mặt cong, và sức căng mặt ngoài ép nó lại. @sec:srf-pressure-in-drops đã tìm áp suất dư bên trong giọt, @eq:srf-laplace. Áp suất đó đẩy phân tử nước ra khỏi giọt nhanh hơn so với ra khỏi mặt nước phẳng. Vậy giọt nhỏ bay hơi trong không khí đã bão hoà so với mặt nước phẳng. Nó chỉ lớn lên được trong không khí quá bão hoà, tức là có $p_\mathrm{v}$ lớn hơn $p_\mathrm{s}$.

Lớn hơn bao nhiêu? Với nước gần $\qty{20}{°C}$, phần vượt thêm vào khoảng $\qty{1.1}{nm}$ chia cho bán kính giọt [@wallace2006]. Giọt bán kính $\qty{0.01}{µm}$, chừng một trăm nghìn phân tử, cần không khí có độ ẩm tương đối $111\,\%$. Giọt bán kính $\qty{0.1}{µm}$ cần $101\,\%$, và giọt $\qty{1}{µm}$ cần $100{,}1\,\%$. Không khí bốc lên hiếm khi vượt mức bão hoà quá khoảng một phần trăm, nên giọt nước không thể bắt đầu từ chỗ không có gì.

Chúng bắt đầu trên những hạt nhỏ mà không khí luôn mang theo: hạt muối biển, khói, bụi và các sunfat sinh ra khi đốt nhiên liệu. Hạt muối hút nước và tan ra, nên giọt của nó ngay từ đầu đã lớn và lớn thêm ngay. Những [nhân ngưng kết]{.idx} này cỡ khoảng $\qty{0.1}{µm}$. Mỗi xentimét khối không khí chứa vài trăm hạt trên biển, và vài nghìn hạt trên thành phố [@wallace2006]. @fig:wth-drops so sánh các kích thước.

::: figure fig:wth-drops {fig=b1-11-drops width=0.9}
Các kích thước trong đám mây, cho theo bán kính, không vẽ theo cùng tỉ lệ. Nhân ngưng kết $\qty{0.1}{µm}$, giọt mây $\qty{10}{µm}$, giọt mưa phùn $\qty{0.1}{mm}$ và hạt mưa $\qty{1}{mm}$. Mỗi bậc tăng bán kính lên 10 lần trở lên. Dưới mỗi hạt ghi tốc độ rơi của nó trong không khí lặng, theo định luật Stokes với hai hạt nhỏ và theo các phép đo của @gunn1949 với hai hạt lớn.
:::

## Vì sao mây lơ lửng

Giọt mây có bán kính khoảng $\qty{10}{µm}$. @ex:srf-fog-drop đã tìm tốc độ rơi của nó trong không khí lặng theo định luật Stokes: $\qty{1.2}{cm/s}$. Với tốc độ đó, nó mất một ngày để rơi một kilômét. Không khí trong đám mây tích đang lớn bốc lên một mét mỗi giây hoặc nhanh hơn, nên nó mang các giọt đi lên theo. Đó là lí do mây lơ lửng.

Trong mây có bao nhiêu nước? Các phép đo trong những đám mây tích nhỏ cho khoảng nửa gam nước lỏng trong mỗi mét khối [@wallace2006].

::: example ex:wth-cloud-water (Nước trong một đám mây nhỏ)
Một đám mây tích nhỏ chiếm khối lập phương cạnh $\qty{1}{km}$ và chứa $\qty{0.5}{g}$ nước lỏng trong mỗi mét khối. Các giọt có bán kính $\qty{10}{µm}$. Đám mây chứa bao nhiêu nước, và mỗi xentimét khối có bao nhiêu giọt?

*Ước lượng.* Một tỉ mét khối, mỗi mét khối nửa gam, là nửa tỉ gam, cỡ vài trăm tấn.

*Lời giải.* Khối lượng nước là
$$ m = \qty{0.5e-3}{kg/m^3} \times (\qty{1000}{m})^3 = \qty{5e5}{kg} , $$
tức $\qty{500}{t}$. Một giọt có khối lượng $(4/3)\pi r^3 \rho_\mathrm{w} = (4/3)\pi \times (\qty{1.0e-5}{m})^3 \times \qty{997}{kg/m^3} = \qty{4.2e-12}{kg}$. Vậy mỗi mét khối chứa $0{,}5 \times 10^{-3}/(4{,}2 \times 10^{-12}) = 1{,}2 \times 10^{8}$ giọt, tức 120 giọt trong mỗi xentimét khối.

*Kiểm tra.* Không khí bão hoà ở $\qty{20}{°C}$ chứa $\qty{17}{g}$ hơi nước trong mỗi mét khối, theo @eq:gas-density với $p_\mathrm{s} = \qty{23.3}{hPa}$ và khối lượng mol của nước. Lượng nước ở dạng hơi trong mây nhiều gấp khoảng 35 lần lượng nước ở dạng giọt. Các giọt là phần nhỏ mà ta nhìn thấy.
:::

Muốn có mưa, giọt phải rơi nhanh hơn không khí bốc lên. Hạt mưa bán kính $\qty{1}{mm}$ rơi với tốc độ $\qty{6.5}{m/s}$ [@gunn1949], và nó chứa lượng nước bằng $(1000/10)^3 = 10^6$ giọt mây. Giọt lớn tới cỡ đó nhờ va vào nhau và nhập lại khi rơi với tốc độ khác nhau, và việc này mất hàng chục phút.

## Mây trong chai

Bạn có thể tạo ra mây ngay trong bếp. Cho ít nước ấm vào chai nhựa trong, lắc cho không khí bên trong bão hoà, rồi thêm một làn khói từ que diêm vừa thổi tắt. Vặn nắp lại. Bóp mạnh chai và giữ vài giây, rồi buông tay thật nhanh. Một lớp mù xám tràn đầy chai, và nó tan đi khi bạn bóp lại. @fig:wth-bottle cho thấy ba bước.

::: figure fig:wth-bottle {fig=b1-11-bottle width=1 interactive=wth-bottle-cloud}
Mây trong chai qua ba bước. (a)~Nước ấm, ít khói và không khí bão hoà ở áp suất phòng. (b)~Bóp và giữ: áp suất cao hơn, và không khí đã trở về nhiệt độ phòng. (c)~Buông ra: không khí giãn nở nhanh, nguội xuống dưới điểm sương, và mù hình thành trên các hạt khói.
:::

Cú bóp làm áp suất tăng, và không khí ấm lên một chút. Giữ vài giây, nó truyền phần nhiệt đó cho thành chai và trở về nhiệt độ phòng. Buông tay ra, không khí giãn nở nhanh tới mức không kịp nhận nhiệt từ đâu cả. Nó nguội theo đường đoạn nhiệt của @sec:wth-lapse-rate, $T \propto p^{2/7}$, cùng định luật với khối khí bốc lên.

::: example ex:wth-bottle (Mây trong chai)
Không khí trong chai đang bị bóp ở $\qty{106.3}{kPa}$ và $\qty{25.0}{°C}$, bão hoà so với mặt nước. Khi buông tay, nó giãn nở nhanh tới $\qty{101.3}{kPa}$. Nó lạnh đi tới đâu, và có mây hình thành không?

*Ước lượng.* Áp suất giảm khoảng $5\,\%$, nên nhiệt độ tuyệt đối giảm khoảng $(2/7) \times 5\,\% = 1{,}4\,\%$, gần $\qty{4}{K}$.

*Lời giải.* Với $T \propto p^{2/7}$,
$$ T_2 = \qty{298.15}{K} \times \left(\frac{101.3}{106.3}\right)^{2/7} = \qty{294.07}{K} = \qty{20.9}{°C} . $$
Trước khi buông, áp suất hơi nước là $p_\mathrm{s}(\qty{25.0}{°C}) = \qty{31.62}{hPa}$ theo @eq:wth-magnus. Hơi nước giãn nở cùng phần không khí còn lại, nên áp suất riêng phần của nó giảm theo cùng tỉ lệ, còn $\qty{31.62}{hPa} \times 101{,}3/106{,}3 = \qty{30.13}{hPa}$. Theo @eq:wth-dew-point, điểm sương của nó là $\qty{24.2}{°C}$. Không khí ở $\qty{20.9}{°C}$, thấp hơn điểm sương hơn $\qty{3}{K}$, nên hơi nước ngưng tụ trên các hạt khói.

*Kiểm tra.* Khối khí bốc lên $\qty{440}{m}$ thì mất khoảng $\qty{5}{kPa}$ áp suất theo @eq:bol-hydrostatic. Theo gradien khô, nó nguội đi $\qty{9.76}{K/km} \times \qty{0.44}{km} = \qty{4.3}{K}$, gần với $\qty{4.1}{K}$ của chai.
:::

Không có khói thì mù rất mờ hoặc không có, vì không khí sạch trong chai sạch có ít nhân ngưng kết. Cái chai cho thấy trong vài giây điều mà khối khí bốc lên làm trong vài phút. Ở cả hai, sự giãn nở làm không khí nguội đi, và hơi nước ngưng tụ trên những hạt nhỏ mà không khí mang theo.

## Sương mù ban đêm

Sương mù là mây có chân nằm trên mặt đất. Theo @eq:wth-cloud-base, chân mây ở độ cao bằng không khi $T = T_\mathrm{d}$ ở mặt đất. Vào một đêm quang và lặng gió, mặt đất mất nhiệt do bức xạ lên bầu trời. Không khí sát mặt đất nguội đi, và không khí lạnh nhất nằm dưới cùng vì nó đặc nhất. Nếu nó nguội tới điểm sương, sương mù hình thành trong vài chục mét thấp nhất. Đó là [sương mù bức xạ]{.idx}. Gió sẽ trộn không khí lạnh với không khí ấm hơn ở trên và ngăn sương mù hình thành.

Ở vùng đồi núi, ban đêm không khí lạnh chảy xuống dốc như nước và đọng lại trong thung lũng. Ở đó nó nguội thêm, và thung lũng đầy sương mù trong khi đỉnh đồi vẫn quang, như ở @fig:wth-fog. Sau khi mặt trời mọc, mặt đất ấm lên, $T$ tăng lên trên $T_\mathrm{d}$, và sương mù bốc lên thành mây thấp rồi tan đi.

::: figure fig:wth-fog {fig=b1-11-fog width=1}
Hình vẽ phác sương mù thung lũng ban đêm. Mặt đất bức xạ nhiệt lên bầu trời quang. Không khí lạnh trượt xuống sườn đồi và đọng lại trong thung lũng, ở đó nó nguội tới điểm sương và sương mù hình thành. Các đỉnh đồi nhô lên khỏi sương mù, trong không khí trong. Hình vẽ không theo tỉ lệ.
:::

Sân bay báo sương mù bằng mã FG khi tầm nhìn dưới $\qty{1}{km}$, và báo mù, mã BR, khi tầm nhìn từ $\qty{1}{km}$ tới $\qty{5}{km}$. Cả hai đều là giọt nước lơ lửng trong không khí gần mặt đất. Mù có ít giọt hơn.

## Sương mù từ biển

Vì sao sương mù ở Hà Nội tới vào cuối đông và mùa xuân? Từ tháng 2 tới tháng 4, gió thường thổi từ hướng đông nam, từ Vịnh Bắc Bộ vào. Gió mang không khí có điểm sương gần $\qty{20}{°C}$ tới trên mặt đất và mặt nước vẫn còn lạnh từ mùa đông. Không khí bị làm lạnh từ bên dưới, và nhiệt độ của nó giảm tới điểm sương. Sương mù kiểu này, do không khí di chuyển tạo ra, là [sương mù bình lưu]{.idx}. Trên biển nó là sương mù biển, và ở ven biển nó có thể kéo dài cả ngày.

Năm 2024, Nội Bài báo sương mù 43 lần, vào bảy ngày từ 31 tháng 1 tới 7 tháng 4 [@smith2011]. Mọi bản tin có sương mù đều rơi vào khoảng từ 1:30 tới 11:00, khi đêm đã làm mặt đất nguội đi. Trong tất cả các bản tin đó, gió không quá $\qty{2.6}{m/s}$, và $T - T_\mathrm{d}$ là 0 hoặc 1 độ. Trong 25 trên 43 bản tin, mưa phùn rơi từ sương mù, dấu hiệu của không khí ẩm từ biển chứ không phải của một đêm quang. Mù thì phổ biến hơn nhiều: nó có trong $41\,\%$ số bản tin của tháng 3 và trong $2\,\%$ số bản tin của tháng 7.

Cũng chính không khí ẩm đó mang tới mây thấp, mù và mưa phùn của nồm. Từ 16 tới 18 tháng 3 năm 2024, khoảng cách $T - T_\mathrm{d}$ ở Nội Bài không quá 2 độ trong 138 trên 143 bản tin. Ba phần tư số bản tin có mù, và chân mây trung vị là $\qty{213}{m}$. Đợt nồm kết thúc ngày 19 tháng 3 với frông của @sec:wth-storms.

## Những đám mây cao nhất

Mây tích nhỏ dừng lại ở độ cao một hai kilômét trên chân của nó. Mây dông, tức mây vũ tích, vươn tới tận đỉnh lớp có thời tiết. Chỗ khác nhau nằm ở nhiệt ngưng tụ. Dưới chân mây, khối khí nguội theo gradien khô. Phía trên chân mây, hơi nước ngưng tụ và nhả ra ẩn nhiệt (@sec:cal-latent-heat). Nhiệt đó làm không khí ấm và bão hoà nguội chậm lại, chỉ còn khoảng $\qty{4}{K/km}$ tới $\qty{5}{K/km}$ [@wallace2006].

Không khí quanh đám mây nguội đi theo độ cao trung bình khoảng $\qty{6}{K/km}$ (@fig:wth-sounding). Vậy khi không khí trong mây đã lên cao hơn chân mây một chút, nó ấm hơn không khí xung quanh. Ở cùng áp suất, không khí ấm hơn thì nhẹ hơn, nên nó tiếp tục bốc lên. Nó bốc lên cho tới khi gặp đỉnh tầng đối lưu, nơi không khí xung quanh thôi nguội đi theo độ cao. Trên Hà Nội ngày 15 tháng 7 năm 2024, độ cao đó là $\qty{17.8}{km}$ (@sec:wth-lapse-rate). Ở đó đám mây toả ra thành cái đe phẳng.

Năm 2024, Nội Bài ghi có sấm trong 269 bản tin vào 74 ngày, tất cả từ tháng 4 tới tháng 10. Tháng 6 nhiều nhất, với 18 ngày. @fig:wth-thunder cho thấy dông tới vào lúc nào. Mặt trời đốt nóng mặt đất suốt ngày, mây tích lớn dần qua buổi chiều, và $45\,\%$ số bản tin có sấm rơi vào khoảng từ 17:00 tới 23:00.

::: figure fig:wth-thunder {fig=b1-11-thunder width=1}
Sấm ở Nội Bài năm 2024, từ các bản tin có mã TS [@smith2011]. (a)~Số ngày có sấm trong mỗi tháng. (b)~Số bản tin có sấm trong mỗi giờ của ngày, giờ địa phương. Dông tới từ tháng 4 tới tháng 10, thường nhất vào buổi tối.
:::

::: check chk:wth-clouds
1. Vì sao giọt nhỏ nước tinh khiết lại bay hơi trong không khí có độ ẩm tương đối $100\,\%$?
2. Không khí trong mây bốc lên với tốc độ $\qty{0.5}{m/s}$. Các giọt bán kính $\qty{10}{µm}$ của nó đi lên hay đi xuống? Còn giọt mưa phùn bán kính $\qty{0.1}{mm}$, rơi với tốc độ $\qty{0.72}{m/s}$, thì sao?
3. Vì sao gió mạnh ngăn sương mù bức xạ hình thành?
:::

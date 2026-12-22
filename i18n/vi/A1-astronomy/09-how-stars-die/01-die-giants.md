---
title: Rời dãy chính
source: content/A1-astronomy/09-how-stars-die/01-die-giants.md
source_hash: e1e20f2e
translator: agent:m1ch08
reviewed_by: ""
---

Vào một buổi tối từ tháng Tư đến tháng Bảy, sau khi trời tối hãy nhìn lên cao ở phía đông, hoặc muộn hơn thì nhìn thẳng trên đầu. Ngôi sao sáng nhất ở đó là Arcturus, màu cam dịu. Arcturus nặng gấp $1.08 \pm 0.06$ lần Mặt Trời, nên lúc mới sinh ra nó gần giống Mặt Trời. Nhưng bán kính của nó gấp 25,4 lần Mặt Trời, và bề mặt lạnh hơn, $\qty{4286}{K}$ so với $\qty{5772}{K}$ [@ramirez2011]. Tuổi của nó khoảng 7 tỉ năm [@ramirez2011], già hơn Mặt Trời. Vậy Arcturus cho ta thấy một ngôi sao như Mặt Trời ở một giai đoạn muộn hơn. Làm sao một ngôi sao như Mặt Trời lớn lên thành một ngôi sao như thế này?

::: example ex:die-arcturus (Độ trưng của Arcturus)
Tìm độ trưng của Arcturus từ bán kính và nhiệt độ của nó, theo đơn vị của Mặt Trời.

Theo @eq:str-luminosity-radius, $L \propto R^2 T_\mathrm{eff}^4$. Theo đơn vị của Mặt Trời,
$$ \frac{L}{L_\odot} = \left( \frac{R}{R_\odot} \right)^2 \left( \frac{T_\mathrm{eff}}{T_\odot} \right)^4 = 25.4^2 \times \left( \frac{\qty{4286}{K}}{\qty{5772}{K}} \right)^4 = 645 \times 0.304 = 196 . $$
Arcturus phát ra ánh sáng gấp khoảng 200 lần Mặt Trời. Bề mặt lạnh hơn khiến mỗi mét vuông chỉ phát ra một phần ba so với Mặt Trời, nhưng diện tích của nó lớn gấp 645 lần.
:::

Một ngôi sao có khối lượng bằng Mặt Trời, to gấp 25 lần và sáng gấp 200 lần, là một **sao khổng lồ đỏ**. Tên gọi đến từ màu sắc và kích thước của nó; Arcturus có màu cam nhiều hơn đỏ, còn những sao khổng lồ đỏ nhất thì lạnh hơn nữa. Bạn có thể thấy vài sao như thế bằng mắt thường.

::: lab lab:die-red-giants (Nhìn sao khổng lồ đỏ bằng mắt thường) {kind=home kit=phone}
*Bạn cần gì.* Một đêm trời quang, đôi mắt của bạn, và một bản đồ sao, trên giấy hoặc trong ứng dụng điện thoại.

*Làm gì.* Tìm bốn sao khổng lồ đỏ và siêu khổng lồ đỏ trong bảng, rồi so màu của mỗi sao với một ngôi sao trắng hoặc xanh ở gần. Nhìn cả hai bằng mắt, không qua camera, vì camera làm đổi màu.

| Sao | Các tháng, buổi tối | Chòm sao | So với |
| --- | --- | --- | --- |
| Arcturus | tháng Tư đến tháng Bảy | Mục Phu | Spica, trong chòm Xử Nữ |
| Aldebaran | tháng Mười Hai đến tháng Ba | Kim Ngưu | cụm Tua Rua |
| Betelgeuse | tháng Mười Hai đến tháng Ba | Lạp Hộ | Rigel, trong chòm Lạp Hộ |
| Antares | tháng Sáu đến tháng Tám | Thiên Yết | các sao ở đuôi chòm |

Từ Hà Nội, Thành phố Hồ Chí Minh và Sydney, cả bốn sao đều lên đủ cao, trong cùng những tháng đó. Từ Sydney, Arcturus, Aldebaran và Betelgeuse đứng ở phía bắc, còn Antares đi qua gần đỉnh đầu.

*Bạn thấy gì.* Các sao khổng lồ trông màu cam hoặc đỏ; các sao bên cạnh trông trắng hoặc trắng xanh. Arcturus và Aldebaran có khối lượng gần bằng Mặt Trời. Betelgeuse và Antares nặng hơn nhiều, và @sec:die-massive-stars sẽ quay lại với chúng.

::: safety
Hãy ra ngoài cùng một người khác, đến một chỗ trống an toàn mà bạn đã biết từ ban ngày. Không trèo lên mái nhà, tường hay bồn nước. Tránh xa đường xe chạy và mép nước trong bóng tối. Dùng đèn pin ánh đỏ và nhìn kĩ chỗ bước. Không bao giờ nhìn Mặt Trời, dù có hay không có dụng cụ.
:::
:::

## Lõi hết hiđrô

Mặt Trời đốt hiđrô thành heli trong lõi, như @sec:str-fusion đã chỉ ra, và @ex:str-lifetime cho nó khoảng mười tỉ năm. Chuyện gì xảy ra khi hiđrô trong lõi đã hết? Ở đây ta theo mô hình một ngôi sao một khối lượng Mặt Trời, lấy từ bộ quỹ đạo tiến hóa MIST [@choi2016; @dotter2016]. Mô hình giải cùng những phương trình như mô hình Mặt Trời ở @sec:str-interior, và cho chúng tiến dần theo thời gian.

@fig:die-core-history cho thấy lượng hiđrô ở tâm mô hình và độ trưng của nó theo tuổi. Hiđrô ở tâm giảm chậm và đều, còn độ trưng tăng chậm. Đến 7,9 tỉ năm, hiđrô chỉ còn dưới 1 phần trăm ở tâm, nên lõi gần như là heli tinh khiết. Hiđrô vẫn cháy trong một lớp dày quanh lõi này, và trong hai tỉ năm nữa ngôi sao thay đổi rất ít.

::: figure fig:die-core-history {fig=a1-09-core-history width=1}
Mô hình một ngôi sao một khối lượng Mặt Trời [@choi2016]. (a) Phần khối lượng ở tâm là hiđrô, theo tuổi. (b) Độ trưng, trên thang log, theo tuổi. Đường đứt nét đánh dấu 7,9 tỉ năm, khi hiđrô ở tâm còn dưới 1 phần trăm. Sau khoảng 10,5 tỉ năm độ trưng tăng vọt. Tuổi được tính từ lúc mô hình bắt đầu, 42 triệu năm trước dãy chính.
:::

Lõi heli không tạo ra năng lượng, vì heli cần nhiệt độ cao hơn nhiều mới nhiệt hạch được. Nhưng lõi vẫn mất nhiệt cho các lớp xung quanh. Không có gì bù lại phần nhiệt đó, nên lõi co lại dưới sức nặng của chính nó, và sự nén làm nó nóng lên, như ở @sec:str-energy-source. Lúc này hiđrô quanh lõi đủ nóng để cháy. Vậy là phản ứng nhiệt hạch rời khỏi tâm, chuyển ra một lớp vỏ mỏng quanh lõi. Lớp vỏ đổ thêm heli vào lõi, lõi nặng thêm và co lại thêm.

## Ngôi sao phồng lên

Trong khi lõi co lại, các lớp ngoài làm điều ngược lại. Lõi bên dưới càng nặng và nóng thì lớp vỏ cháy càng nhanh, và độ trưng tăng lên. Lớp bao phía trên phồng ra gấp hàng trăm lần, và bề mặt của nó lạnh đi. Trong mô hình, ở đỉnh của đoạn leo này ngôi sao có $R = 173\,R_\odot$, $L = 2400\,L_\odot$ và $T_\mathrm{eff} = \qty{3070}{K}$.

Vì sao lớp bao phồng ra trong khi lõi co lại? Mô hình sao nào cũng cho kết quả đó, từ cùng những phương trình, nhưng chưa có một lập luận ngắn nào được mọi nhà thiên văn chấp nhận. Năng lượng từ lớp vỏ phải thoát ra ngoài, và các lớp phía trên tự sắp xếp thành một lớp bao lớn và lạnh để mang nó đi. Các cách giải thích khác nhau ở chỗ bước nào là nguyên nhân.

@fig:die-track-sun vẽ cuộc đời ngôi sao trên biểu đồ HR của Chương 8. Quỹ đạo tiến hóa rời dãy chính sang phải khi ngôi sao phồng lên và lạnh đi, rồi leo lên khi nó sáng hơn. Đoạn leo này là nhánh khổng lồ đỏ.

::: figure fig:die-track-sun {fig=a1-09-track-sun width=1 interactive=die-life}
Quỹ đạo tiến hóa của một ngôi sao một khối lượng Mặt Trời trên biểu đồ HR, theo mô hình MIST [@choi2016]: độ trưng trên thang log theo nhiệt độ bề mặt, phía nóng ở bên trái. Các giai đoạn được ghi tên: dãy chính, nhánh khổng lồ đỏ, chớp heli, giai đoạn đốt heli trong lõi, nhánh khổng lồ tiệm cận, và sao lùn trắng. Mặt Trời ngày nay và Arcturus được đánh dấu; Arcturus nằm bên trái quỹ đạo vì nó chứa ít nguyên tố nặng hơn mô hình [@ramirez2011]. Trong bản động, bạn chọn khối lượng và cho quỹ đạo chạy.
:::

## Heli cháy

Lõi heli tiếp tục co lại và nóng lên. Ở đỉnh nhánh khổng lồ đỏ, lõi chứa 0,47 khối lượng Mặt Trời, và tâm của nó đạt khoảng $\qty{1e8}{K}$. Khi đó heli bắt đầu nhiệt hạch. Ba hạt nhân heli 4 kết hợp thành một hạt nhân cacbon 12, qua một hạt nhân berili 8 không bền, hạt nhân này lại vỡ ra sau khoảng $\qty{1e-16}{s}$ [@kondev2021], xem @fig:die-triple-alpha.

::: figure fig:die-triple-alpha {fig=a1-09-triple-alpha width=0.9}
Quá trình ba alpha. Hai hạt nhân heli 4 kết hợp thành berili 8, hạt nhân này vỡ ra gần như ngay lập tức. Trong lõi nóng và đặc, đôi khi một hạt nhân heli thứ ba va vào nó trước, và cacbon 12 hình thành. Một phần cacbon nhận thêm hạt nhân heli thứ tư và thành ôxi 16.
:::

Khối lượng của cacbon 12 là $\qty{12.0000}{u}$, so với $3 \times \qty{4.0026}{u} = \qty{12.0078}{u}$ của ba nguyên tử heli. Vậy mỗi hạt nhân cacbon mới cho $\qty{0.0078}{u}$, tức $\qty{7.27}{MeV}$, theo $E = mc^2$. Đó là 0,065 phần trăm khối lượng, ít hơn mười lần so với 0,7 phần trăm của hiđrô. @sec:die-massive-stars dùng điều này để giải thích vì sao các nhiên liệu sau cháy hết nhanh như vậy.

Trong một ngôi sao như Mặt Trời, heli bùng cháy một cách đột ngột. Lõi đặc đến mức chính các electron, chứ không phải nhiệt, giữ cho nó đứng vững; @sec:die-white-dwarfs cho thấy vì sao. Khi đó nhiệt độ tăng không làm lõi giãn ra và nguội đi như trong một chất khí thông thường. Sự cháy làm lõi nóng lên, nhiệt lại làm sự cháy nhanh hơn, và heli cháy theo kiểu mất kiểm soát, gọi là chớp heli. Trong vài giây lõi có thể tỏa ra khoảng $10^{11}\,L_\odot$ [@carroll2007], nhưng năng lượng này đi vào lõi và không bao giờ tới được bề mặt. Sau đó lõi giãn ra, và ngôi sao ổn định lại: heli cháy êm trong lõi, hiđrô cháy trong một lớp vỏ. Trong mô hình, giai đoạn này kéo dài 110 triệu năm, với độ trưng gấp 50 đến 100 lần Mặt Trời.

## Lần leo thứ hai

Khi heli trong lõi hết, câu chuyện lặp lại với thêm một lớp. Lõi giờ là cacbon và ôxi. Nó co lại, heli cháy trong một lớp vỏ quanh nó, và hiđrô cháy trong một lớp vỏ xa hơn. Ngôi sao phồng lên và sáng hơn lần thứ hai, dọc theo nhánh khổng lồ tiệm cận của @fig:die-track-sun. Trong mô hình nó đạt $R = 350\,R_\odot$ và $L = 5700\,L_\odot$.

Một ngôi sao lớn như thế giữ các lớp ngoài rất yếu. Chúng thoát đi trong một luồng gió chậm, và ngôi sao mất khối lượng ngày càng nhanh. Trong mô hình, ngôi sao một khối lượng Mặt Trời cuối cùng còn 0,54 khối lượng Mặt Trời; phần còn lại bị thổi vào không gian. @fig:die-sizes so sánh các kích thước.

::: figure fig:die-sizes {fig=a1-09-sizes width=1}
Kích thước đúng tỉ lệ: Mặt Trời ngày nay, Arcturus [@ramirez2011], và Mặt Trời mô hình ở đỉnh nhánh khổng lồ đỏ và ở đỉnh nhánh khổng lồ tiệm cận [@choi2016]. Quỹ đạo hiện nay của Sao Thủy, Sao Kim và Trái Đất được vẽ thành các đường tròn. Trên nhánh khổng lồ tiệm cận ngôi sao co giãn theo nhịp, và kích thước lớn nhất chỉ kéo dài trong thời gian ngắn.
:::

Trái Đất sẽ ra sao? Lúc lớn nhất, Mặt Trời vươn quá quỹ đạo hiện nay của Trái Đất. Nhưng Mặt Trời mất khối lượng trước, và lực hút yếu đi để quỹ đạo các hành tinh nở rộng ra.

::: example ex:die-earth-orbit (Quỹ đạo Trái Đất khi Mặt Trời mất khối lượng)
Khi Mặt Trời mất khối lượng chậm, qua nhiều vòng quỹ đạo, mômen động lượng của Trái Đất giữ nguyên. Trên đường tròn bán kính $a$ quanh khối lượng $M$, mômen động lượng của Trái Đất là $m \sqrt{G M a}$. Trong mô hình, Mặt Trời còn giữ 0,954 khối lượng ở đỉnh nhánh khổng lồ đỏ và 0,738 khi lớn nhất trên nhánh khổng lồ tiệm cận. Tìm bán kính quỹ đạo Trái Đất ở mỗi thời điểm, và so với bán kính Mặt Trời lúc đó.

Mômen động lượng giữ nguyên, nên $M a$ giữ nguyên, và
$$ a = \frac{M_\odot}{M} \times \qty{1}{au} . $$
Ở đỉnh nhánh khổng lồ đỏ, $a = \qty{1}{au} / 0.954 = \qty{1.05}{au}$. Khi đó Mặt Trời có bán kính $173\,R_\odot$, tức $\qty{0.80}{au}$, vì $\qty{1}{au} = 215\,R_\odot$. Trái Đất vẫn ở bên ngoài, cách một phần tư đơn vị thiên văn. Trên nhánh khổng lồ tiệm cận, $a = \qty{1}{au} / 0.738 = \qty{1.36}{au}$, nhưng Mặt Trời vươn tới $352\,R_\odot = \qty{1.64}{au}$. Theo quy tắc này, lúc đó Trái Đất bị nuốt.
:::

Quy tắc này bỏ qua thủy triều. Mặt Trời phồng to tạo ra một ngấn triều ở phía hướng về Trái Đất, và ngấn triều kéo Trái Đất lùi lại, làm nó chậm đi. Schröder và Smith đã theo cả hai hiệu ứng trong mô hình Mặt Trời của riêng họ, và thấy rằng nhiều khả năng Trái Đất bị nuốt ngay gần đỉnh nhánh khổng lồ đỏ [@schroder2008]. Kết quả tùy vào tốc độ Mặt Trời mất khối lượng, điều chưa được biết rõ, nên số phận Trái Đất vẫn còn bỏ ngỏ. Sao Kim và Sao Thủy thì đằng nào cũng bị nuốt. Mục sau theo phần còn lại của Mặt Trời.

::: check chk:die-giants
1. Vì sao lõi của một ngôi sao co lại khi hết hiđrô, dù nó không còn tạo ra năng lượng?
2. Trong sao khổng lồ đỏ, hiđrô cháy ở đâu?
3. Một sao khổng lồ đỏ có bán kính gấp 40 lần Mặt Trời và bề mặt ở $\qty{4000}{K}$. Ước lượng độ trưng của nó theo đơn vị của Mặt Trời.
4. Vì sao nhiệt độ tăng làm sự cháy mất kiểm soát trong lõi sao khổng lồ đỏ, nhưng không như thế trong lõi Mặt Trời ngày nay?
5. Theo @ex:die-earth-orbit, quỹ đạo Sao Hỏa, hiện nay là 1,52 au, sẽ rộng bao nhiêu khi Mặt Trời còn một nửa khối lượng?
:::

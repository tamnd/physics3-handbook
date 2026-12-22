---
title: Đơn vị thiên văn
source: content/A1-astronomy/03-planets-and-keplers-laws/04-kep-au.md
source_hash: "47363cd7"
translator: agent:m1ch08
reviewed_by: ""
---

Hệ Mặt Trời lớn bao nhiêu, tính bằng mét? Copernicus và Kepler cho toàn bộ sơ đồ của hệ theo một đơn vị, bán kính quỹ đạo Trái Đất. Sao Hỏa cách Mặt Trời 1,524 đơn vị đó và Sao Mộc 5,203. Định luật thứ ba của Kepler gắn mỗi chu kì với một khoảng cách theo cùng đơn vị. Vậy sơ đồ đúng về hình dạng nhưng chưa biết kích thước, và chỉ cần một khoảng cách tính bằng mét, bất kì khoảng cách nào, là xác định được mọi khoảng cách khác. Mục này theo dõi cuộc tìm kiếm khoảng cách đó, từ các lần đi qua của Sao Kim đến radar và đến quyết định năm 2012 đã khép lại cuộc tìm kiếm.

## Bài toán thang đo

**Đơn vị thiên văn**, viết là au, là đơn vị độ dài của Hệ Mặt Trời, gần bằng khoảng cách trung bình từ Trái Đất đến Mặt Trời. Trước năm 1960 người ta tìm nó từ một thị sai (Chương 2). Hai người quan sát ở cách xa nhau trên Trái Đất nhìn một vật ở gần theo hai hướng hơi khác nhau so với nền ở xa. Góc đó, cùng với khoảng cách giữa hai người quan sát, cho khoảng cách đến vật. Các nhà thiên văn phát biểu kết quả dưới dạng thị sai Mặt Trời $\pi_\odot$, góc mà bán kính xích đạo Trái Đất, $R_\oplus = \qty{6378}{km}$, chắn khi nhìn từ khoảng cách $\qty{1}{au}$:
$$ \pi_\odot = \frac{R_\oplus}{\qty{1}{au}} , $$ {#eq:kep-solar-parallax}
tính bằng radian. Giá trị ngày nay là $\qty{8.794}{″}$. Đó là góc chắn bởi một đồng xu 2 cm nhìn từ khoảng cách 470 mét, quá nhỏ cho mọi dụng cụ trước khi có kính thiên văn. Không thể đo Mặt Trời trực tiếp: mép của nó nhòe, và không thể thấy ngôi sao nào bên cạnh nó. Vì vậy các nhà thiên văn đo một vật gần hơn và dùng các tỉ số của Kepler. Năm 1672 Giovanni Domenico Cassini ở Paris và Jean Richer ở Cayenne, cách nhau 7000 km, đo hướng của Sao Hỏa vào lần xung đối của nó. Thị sai của họ cho $\pi_\odot = \qty{9.5}{″}$, và một đơn vị thiên văn bằng 138 triệu km, chỉ thiếu 7 phần trăm [@vanhelden1985].

## Các lần đi qua của Sao Kim

Sao Kim đi qua giữa Trái Đất và Mặt Trời ở mỗi lần giao hội dưới, vậy sao nó không đi ngang Mặt Trời mỗi lần? Quỹ đạo Sao Kim nghiêng $\qty{3.4}{°}$ so với hoàng đạo, nên thường thì nó đi qua phía trên hoặc phía dưới Mặt Trời. Sao Kim chỉ đi ngang đĩa Mặt Trời như một chấm tròn nhỏ màu đen khi lần giao hội rơi vào gần đường giao nhau của hai quỹ đạo. Đó là một **sự đi qua của Sao Kim**. Các lần đi qua đến theo từng cặp cách nhau tám năm, với các khoảng cách 105,5 năm và 121,5 năm giữa các cặp. Các cặp từ khi có kính thiên văn là 1631 và 1639, 1761 và 1769, 1874 và 1882, 2004 và 2012. Cặp tiếp theo vào năm 2117 và 2125.

Năm 1716 Edmond Halley chỉ ra cách một lần đi qua có thể cho thị sai Mặt Trời [@halley1716]. Hai người quan sát ở cách xa nhau trên Trái Đất thấy Sao Kim đi ngang Mặt Trời theo hai đường khác nhau, @fig:kep-transit-chords, vì Sao Kim ở gần hơn Mặt Trời nhiều.

::: figure fig:kep-transit-chords {fig=a1-03-transit-chords width=1}
Phương pháp của Halley, không theo tỉ lệ. (a) Hai người quan sát $N$ và $S$ cách nhau một khoảng $B$ theo phương vuông góc với đường ngắm. Họ thấy Sao Kim trên nền hai điểm khác nhau của đĩa Mặt Trời. (b) Mỗi người thấy Sao Kim đi ngang Mặt Trời theo một dây cung; hai dây cung cách nhau một góc nhỏ $\delta$. Dây cung gần tâm Mặt Trời hơn thì dài hơn và cần nhiều thời gian hơn để đi hết.
:::

::: derivation der:kep-transit-shift (Độ dịch của Sao Kim trên đĩa Mặt Trời)
Cho hai người quan sát cách nhau một khoảng $B$, vuông góc với đường ngắm. Cho Sao Kim ở khoảng cách $d_\mathrm{V}$ và Mặt Trời ở $d_\odot$. Hai đường ngắm tới Sao Kim tạo với nhau góc nhỏ $B/d_\mathrm{V}$ (tính bằng radian). Hai đường ngắm tới tâm Mặt Trời tạo góc $B/d_\odot$. Sao Kim được nhìn trên nền Mặt Trời, nên điều mà hai người quan sát có thể so sánh là hiệu, độ dịch của Sao Kim trên đĩa Mặt Trời:
$$ \delta = \frac{B}{d_\mathrm{V}} - \frac{B}{d_\odot} . $$
Ở lần giao hội dưới, với các quỹ đạo tròn, $d_\odot = a_\oplus$ và $d_\mathrm{V} = a_\oplus - a$, trong đó $a = 0{,}723\,a_\oplus$ là bán kính quỹ đạo của Sao Kim. Khi đó
$$ \delta = \frac{B}{a_\oplus}\left(\frac{a_\oplus}{a_\oplus - a} - 1\right) = \frac{B}{a_\oplus}\,\frac{a}{a_\oplus - a} = 2.61\,\frac{B}{a_\oplus} . $$ {#eq:kep-transit-shift}
Với hai người quan sát cách nhau một bán kính Trái Đất, $B/a_\oplus$ là thị sai Mặt Trời, và $\delta = 2{,}61\,\pi_\odot = \qty{23}{″}$. Tỉ số $a/a_\oplus$ đã biết từ các định luật Kepler, nên một giá trị đo được của $\delta$ cho $\pi_\odot$, và $\pi_\odot$ cho đơn vị thiên văn.
:::

Độ dịch là 23 giây cung trên một Mặt Trời rộng 1890 giây cung, quá nhỏ để đo bằng các dụng cụ của năm 1716. Ý tưởng của Halley là đo thời gian của lần đi qua thay vì đo góc. Sao Kim đi ngang đĩa Mặt Trời khoảng $\qty{4}{′}$ mỗi giờ, nên một lần đi qua kéo dài vài giờ. Một dây cung gần tâm Mặt Trời hơn thì dài hơn, và một độ dịch nhỏ của dây cung làm thời gian thay đổi vài phút. Một chiếc đồng hồ có thể đo thời gian đó chính xác đến giây.

::: example ex:kep-transit-durations (Hai khoảng thời gian của cùng một lần đi qua)
Lấy bán kính đĩa Mặt Trời là $\qty{945}{″}$ và tốc độ của Sao Kim khi đi ngang đĩa là $\qty{240}{″}$ mỗi giờ. Một người quan sát thấy Sao Kim đi ngang theo một dây cung cách tâm Mặt Trời $\qty{600}{″}$; người quan sát thứ hai thấy dây cung dịch ra xa thêm $\qty{23}{″}$. Thời gian đi qua của họ khác nhau bao nhiêu?

Một dây cung ở khoảng cách $y$ từ tâm của một đường tròn bán kính $R$ có độ dài $2\sqrt{R^2 - y^2}$. Với $y = \qty{600}{″}$ dây cung dài $2\sqrt{945^2 - 600^2} = 1460$ giây cung, đi hết trong $1460/240 = 6{,}08$ giờ. Với $y = \qty{623}{″}$ nó dài $2\sqrt{945^2 - 623^2} = 1421$ giây cung, đi hết trong 5,92 giờ. Thời gian đi qua khác nhau 0,16 giờ, tức 9,8 phút. Đo thời gian chính xác đến 10 giây, hiệu này cho độ dịch 23 giây cung, và do đó cho thị sai Mặt Trời, chính xác đến 2 phần trăm.
:::

Halley mất năm 1742, trước các lần đi qua năm 1761 và 1769. Cho các lần đó, các chính phủ châu Âu gửi người quan sát tới Siberia, Ấn Độ, Mũi Hảo Vọng, Vịnh Hudson và Na Uy. James Cook đi thuyền tới Tahiti cho lần đi qua ngày 3 tháng 6 năm 1769. Các phép đo thời gian kém hơn Halley mong đợi. Khi Sao Kim chạm mép Mặt Trời, nó dường như vẫn dính với mép bởi một dải tối, hiệu ứng giọt đen. Những người quan sát đứng cạnh nhau bất đồng đến một phút về thời điểm tiếp xúc. Năm 1771 Thomas Hornsby dùng các lần đi qua năm 1761 và 1769 để tìm khoảng cách đến Mặt Trời: 93 726 900 dặm, 150,8 triệu km [@teets2003]. Giá trị đó chỉ dài hơn chưa tới 1 phần trăm, nhưng kết quả của các nhà thiên văn khác nhau từ cùng các phép đo thời gian tản mát trong vài phần trăm. Các lần đi qua năm 1874 và 1882 còn được chụp ảnh, và cho $\pi_\odot$ chính xác hơn 1 phần trăm.

## Radar

Vì sao phải đo góc, khi một chiếc đồng hồ có thể làm tốt hơn? Năm 1961 radar thay các góc bằng một khoảng thời gian. Một máy phát gửi một xung sóng vô tuyến tới Sao Kim, và xung quay về dưới dạng một tiếng vọng yếu. Thời gian $\tau$ giữa xung và tiếng vọng là thời gian ánh sáng đi tới Sao Kim và quay về. Khi đó khoảng cách đến Sao Kim là $d = c\tau/2$, tính bằng mét. Các định luật Kepler cho cùng khoảng cách đó vào cùng ngày tính bằng đơn vị thiên văn, $d/\qty{1}{au}$, từ quỹ đạo của Trái Đất và Sao Kim. Tỉ số của hai giá trị là đơn vị thiên văn tính bằng mét.

::: example ex:kep-radar-echo (Một tiếng vọng radar từ Sao Kim)
Ở lần giao hội dưới ngày 23 tháng 3 năm 2025, Sao Kim cách Trái Đất $\qty{0.2806}{au}$ [@horizons2026]. Một tiếng vọng radar cần bao lâu? Lấy $\qty{1}{au} = \qty{1.496e11}{m}$ và $c = \qty{2.998e8}{m/s}$.

Khoảng cách là $d = 0{,}2806 \times \qty{1.496e11}{m} = \qty{4.198e10}{m}$, và $\tau = 2d/c = 2 \times \qty{4.198e10}{m} / \qty{2.998e8}{m/s} = \qty{280}{s}$, tức 4,67 phút. Tiếng vọng năm 1961 phải được tìm ra trong nhiễu sau một độ trễ cỡ đó. Đo nó chính xác đến một micrô giây cho khoảng cách chính xác đến 150 m.
:::

@fig:kep-radar-echo cho thấy thời gian của tiếng vọng trong ba năm. Sao Kim đến gần nhất ở mỗi lần giao hội dưới, và tiếng vọng mạnh nhất ở đó, vì công suất của tiếng vọng giảm theo $1/d^4$. Đài radar của JPL ở Goldstone, California, tìm ra tiếng vọng của Sao Kim vào mùa xuân năm 1961. Nó cho đơn vị thiên văn bằng $\qty{149598845}{km}$, với sai số 250 km [@muhleman1962]. Giá trị đó lệch không quá 1000 km so với giá trị ngày nay, tốt hơn hàng trăm lần so với mọi lần đi qua cộng lại. Các phép đo radar sau đó với Sao Kim, Sao Thủy và Sao Hỏa, cùng việc theo dõi các tàu vũ trụ, đã giảm sai số xuống còn vài mét. Giá trị khi đó là $\qty{149597870700}{m}$, với sai số 3 m [@pitjeva2009].

::: figure fig:kep-radar-echo {fig=a1-03-radar-echo width=1}
Thời gian một tiếng vọng radar từ Sao Kim cần có, từ tháng 7 năm 2024 đến tháng 12 năm 2027, theo các khoảng cách của JPL Horizons [@horizons2026]. Các độ trễ ngắn nhất, dưới 5 phút, rơi vào các lần giao hội dưới. Các độ trễ dài nhất, gần 29 phút, rơi vào các lần giao hội trên, khi Sao Kim ở sau Mặt Trời và không thể với tới.
:::

## Giá trị chính xác của năm 2012

Bảng dưới đây cho các bước chính.

| Năm | Ai | Phương pháp | Đơn vị thiên văn (km) | Tỉ số với ngày nay |
| --- | --- | --- | --- | --- |
| 1672 | Cassini và Richer | thị sai của Sao Hỏa | 138 000 000 | 0,926 |
| 1771 | Hornsby | các lần đi qua năm 1761 và 1769 | 150 840 000 | 1,008 |
| 1962 | Muhleman, Holdridge và Block | radar Sao Kim, 1961 | 149 598 845 $\pm$ 250 | 1,000 006 5 |
| 2009 | Pitjeva và Standish | radar và tàu vũ trụ | 149 597 870,700 $\pm$ 0,003 | 1 |
| 2012 | Hiệp hội Thiên văn Quốc tế | định nghĩa | đúng bằng 149 597 870,700 | 1 |

Trước năm 2012 đơn vị thiên văn được định nghĩa thông qua Mặt Trời. Nó là độ dài mà với nó khối lượng Mặt Trời cho một chu kì định sẵn đối với một vật trên quỹ đạo tròn. Vì vậy giá trị của nó tính bằng mét phải được đo. Về nguyên tắc nó còn thay đổi khi Mặt Trời mất khối lượng và khi lí thuyết về các quỹ đạo được cải thiện. Năm 2012 Hiệp hội Thiên văn Quốc tế biến nó thành một độ dài cố định [@iau2012]:
$$ \qty{1}{au} = \qty{149597870700}{m} \quad \text{chính xác} . $$
Ánh sáng đi hết độ dài đó trong 499,005 giây. Đơn vị thiên văn bây giờ là một đơn vị, như mét, chứ không phải một khoảng cách đo được. Điều được đo là khoảng cách đến từng hành tinh, tính bằng mét, bằng radar và tàu vũ trụ. Khoảng cách trung bình từ Trái Đất đến Mặt Trời gần bằng $\qty{1}{au}$ nhưng không đúng bằng nó. Không có gì trong Hệ Mặt Trời phải thay đổi để đơn vị giữ nguyên.

::: check chk:kep-au
1. Vì sao các lần đi qua của Sao Kim có thể cho đơn vị thiên văn khi không ai đo được trực tiếp thị sai của Mặt Trời?
2. Hai người quan sát cách nhau $\qty{8000}{km}$ theo phương vuông góc với đường ngắm theo dõi một lần đi qua của Sao Kim. Tìm độ dịch $\delta$ của Sao Kim trên đĩa Mặt Trời, tính bằng giây cung.
3. Một tiếng vọng radar từ Sao Kim quay về sau 10,0 phút. Sao Kim cách bao xa, tính bằng au?
4. Từ năm 2012 đến nay đơn vị thiên văn có được đo chính xác hơn không?
:::

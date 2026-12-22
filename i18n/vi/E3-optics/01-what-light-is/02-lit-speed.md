---
title: Ánh sáng đi nhanh đến mức nào
source: content/E3-optics/01-what-light-is/02-lit-speed.md
source_hash: "56730426"
translator: agent
reviewed_by: ""
---

Khi bạn bật một ngọn đèn, căn phòng dường như tràn ngập ánh sáng ngay lập tức. Trong nhiều thế kỉ, phần lớn các nhà tư tưởng tin rằng ánh sáng không cần chút thời gian nào để đi tới nơi. Mục này đi theo các phép đo đã cho thấy điều ngược lại. Mỗi phép đo là một khoảng cách chia cho một thời gian, và mỗi phép đo phải tìm ra một khoảng cách dài hoặc một thời gian ngắn mà người ta có thể đo được.

## Những chiếc đèn lồng của Galileo

Galileo mô tả một phép thử vào năm 1638 [@galileo1638]. Hai người đứng cách xa nhau, mỗi người có một chiếc đèn lồng và một tấm che. Người thứ nhất mở tấm che đèn của mình. Khi người thứ hai thấy ánh sáng, người này mở tấm che đèn của mình, và người thứ nhất đo thời gian cho tới khi ánh sáng quay về. Galileo thử ở khoảng cách chưa tới một dặm và không thấy độ trễ nào mà ông có thể chắc chắn.

Ngày nay ta biết vì sao. Ở khoảng cách \qty{1.6}{km}, ánh sáng đi \qty{3.2}{km} cả đi lẫn về, mất $3{,}2 \times 10^3/3{,}0 \times 10^8 = \qty{11}{\micro s}$. Thời gian phản ứng của một người là khoảng \qty{0.2}{s}, lâu hơn hai mươi nghìn lần. Phép thử đo tốc độ của hai người chứ không đo tốc độ ánh sáng. Để đo $c$, bạn cần một khoảng cách dài hơn một dặm rất nhiều hoặc một đồng hồ nhanh hơn con người rất nhiều.

## Rømer và các vệ tinh của Sao Mộc

Khoảng cách dài đến từ bầu trời. Sao Mộc có bốn vệ tinh lớn, và vệ tinh trong cùng, Io, quay quanh nó mỗi \qty{1.769}{d} một vòng. Ở mỗi vòng quỹ đạo, Io đi vào bóng của Sao Mộc và biến mất: một lần thực mà kính thiên văn trên Trái Đất có thể bấm giờ chính xác tới một phút. Quỹ đạo của Io đều đặn tới mức các lần thực là một chiếc đồng hồ, và vào thế kỉ 17 các nhà thiên văn lập bảng các lần thực này để xác định kinh độ trên biển.

Ole Rømer, ở Đài thiên văn Paris, nhận thấy chiếc đồng hồ này không đều. Các lần thực đến sớm hơn bảng trong khi Trái Đất chuyển động về phía Sao Mộc, và muộn hơn trong khi nó chuyển động ra xa. Năm 1676, ông giải thích sự chênh lệch này bằng một tốc độ ánh sáng hữu hạn [@romer1676]. Khi Trái Đất ở xa Sao Mộc, tin tức về mỗi lần thực phải đi một quãng đường dài hơn (@fig:lit-romer).

::: figure fig:lit-romer {fig=e3-01-romer width=1}
Hình học của Rømer, với các quỹ đạo tròn vẽ đúng tỉ lệ. Tại E1, Trái Đất nằm giữa Mặt Trời và Sao Mộc, cách Sao Mộc \qty{4.2}{au}. Nửa năm sau, tại E2, nó ở phía bên kia Mặt Trời, cách Sao Mộc \qty{6.2}{au}. Io bị thực khi đi vào bóng của Sao Mộc. Ánh sáng từ lần thực cần thời gian dài hơn để tới E2, dài hơn đúng bằng thời gian ánh sáng đi qua quỹ đạo của Trái Đất. Kích thước của Sao Mộc và của quỹ đạo Io không theo tỉ lệ.
:::

Thời gian ánh sáng cần để đi hết một khoảng cách $d$ là **thời gian truyền sáng**,
$$ \Delta t = \frac{d}{c} . $$ {#eq:lit-light-time}
Quãng đường thêm từ E1 tới E2 là đường kính quỹ đạo Trái Đất, \qty{2}{au}. Một đơn vị thiên văn bằng \qty{1.495978707e11}{m}, và ánh sáng đi hết quãng đó trong \qty{499.0}{s}. Vậy các lần thực nhìn từ E2 muộn $2 \times 499{,}0 = \qty{998}{s} = \qty{16.6}{min}$ so với các lần thực nhìn từ E1 (@fig:lit-io-delay). Giá trị của chính Rømer cho độ trễ này là khoảng 22 phút. Christiaan Huygens kết hợp nó với kích thước quỹ đạo được biết vào thời đó và tìm ra một tốc độ khoảng \qty{2.2e8}{m/s} [@huygens1690]. Giá trị này thấp đi một phần tư, nhưng đó là con số đầu tiên cho tốc độ ánh sáng, và nó cho thấy tốc độ này là hữu hạn.

::: figure fig:lit-io-delay {fig=e3-01-io-delay width=0.8}
Độ trễ $\Delta t$ của các lần thực của Io, tính bằng phút, theo thời gian $t$ kể từ lúc Sao Mộc xung đối với Mặt Trời, với các quỹ đạo tròn. Độ trễ tăng từ không tới \qty{16.6}{min} lúc giao hội, sau \qty{199}{d}, rồi giảm về không sau chu kì giao hội \qty{399}{d}. Quanh lúc giao hội (tô bóng), Sao Mộc ở quá gần Mặt Trời trên bầu trời nên không thể thấy các lần thực.
:::

::: example ex:lit-io (Mỗi lần thực đến muộn hơn bao nhiêu)
Khoảng ba tháng sau khi Sao Mộc xung đối với Mặt Trời, khoảng cách giữa Trái Đất và Sao Mộc tăng với tốc độ \qty{27.3}{km/s}. Đây là tốc độ quỹ đạo \qty{29.8}{km/s} của Trái Đất, trừ đi một phần chuyển động của chính Sao Mộc. Mỗi lần thực của Io muộn hơn lần trước bao nhiêu?

*Ước lượng.* Trong một vòng quỹ đạo của Io, khoảng \qty{1.5e5}{s}, khoảng cách tăng thêm khoảng $3 \times 10^4 \times 1{,}5 \times 10^5 \approx \qty{5e9}{m}$. Ánh sáng cần khoảng \qty{15}{s} cho quãng này.

*Lời giải.* Chu kì là $1{,}769 \times 86\,400 = \qty{152842}{s}$. Trong thời gian này khoảng cách tăng thêm $27{,}3 \times 10^3 \times 152\,842 = \qty{4.17e9}{m}$, và theo @eq:lit-light-time thời gian truyền sáng tăng thêm $4{,}17 \times 10^9/2{,}998 \times 10^8 = \qty{13.9}{s}$. Một độ trễ \qty{14}{s} là quá nhỏ để thấy được trong một lần thực, vốn chỉ bấm giờ được chính xác tới khoảng một phút. Qua 40 vòng quỹ đạo, khoảng mười tuần, các độ trễ cộng lại thành khoảng \qty{9}{min}, điều mà Rømer có thể đo được.

*Kiểm tra.* Đơn vị: (m/s) nhân s, chia cho m/s, cho s. Tỉ số $27{,}3\ \mathrm{km/s}\,/\,c = 9{,}1 \times 10^{-5}$, và $9{,}1 \times 10^{-5}$ của \qty{152842}{s} là \qty{13.9}{s}.
:::

Năm 1729, James Bradley tìm ra con đường thiên văn thứ hai dẫn tới $c$: hiện tượng quang sai của ánh sáng sao. Khi Trái Đất chuyển động dọc quỹ đạo, các ngôi sao dường như dịch về phía hướng chuyển động của nó theo tỉ số $v/c$, khoảng 20,5 giây cung. A1 giải thích hiệu ứng này trong @sec:dst-parallax. Góc của Bradley cho một tốc độ sai khác giá trị hiện đại không quá vài phần trăm.

## Bánh xe răng cưa của Fizeau

Phép đo đầu tiên trên mặt đất do Hippolyte Fizeau thực hiện năm 1849 [@fizeau1849]. Ông thay người trong phép thử của Galileo bằng một bánh xe có 720 răng trên vành. Ánh sáng từ một ngọn đèn đi qua một khe giữa hai răng, đi \qty{8633}{m} tới một gương trên một ngọn đồi, rồi quay về theo cùng đường thẳng đó (@fig:lit-fizeau). Nếu bánh xe quay chậm, ánh sáng quay về đi qua cùng khe đó và bạn thấy nó. Nếu bánh xe quay nhanh hơn, răng kế tiếp đi vào đường truyền trước khi ánh sáng quay về, và ánh sáng bị chặn lại.

::: figure fig:lit-fizeau {fig=e3-01-fizeau width=1}
Bánh xe răng cưa của Fizeau. Một tấm kính làm ánh sáng của một ngọn đèn rẽ theo trục. Ánh sáng đi qua một khe ở vành bánh xe, vẽ nhìn từ cạnh, đi \qty{8633}{m} tới một gương rồi quay về theo cùng đường thẳng. Nó chỉ tới được mắt qua tấm kính nếu lúc nó quay về có một khe, chứ không phải một răng, nằm trên đường truyền. Đường truyền dài được vẽ ngắt quãng, và hình vẽ không theo tỉ lệ.
:::

Bánh xe có $N$ răng và $N$ khe có cùng độ rộng, và nó quay $f$ vòng mỗi giây. Một khe dịch tới chỗ của răng kế tiếp trong thời gian $1/(2Nf)$. Ánh sáng cần thời gian $2L/c$ để đi tới gương và quay về. Lần tối thứ nhất xảy ra khi hai thời gian này bằng nhau:
$$ \frac{2L}{c} = \frac{1}{2Nf} , \qquad f_1 = \frac{c}{4NL} . $$ {#eq:lit-fizeau}
Ở tốc độ quay gấp đôi, khe kế tiếp nằm trên đường truyền, và ánh sáng trở lại. Ở tốc độ quay gấp ba, một răng lại chặn nó (@fig:lit-fizeau-curve).

::: figure fig:lit-fizeau-curve {fig=e3-01-fizeau-curve width=0.8 interactive=lit-fizeau-wheel}
Phần $T$ của ánh sáng quay về qua bánh xe của Fizeau theo tốc độ quay $f$ của bánh xe, với một chùm sáng hẹp, 720 răng, \qty{8633}{m} và giá trị $c$ ngày nay. Ánh sáng mất đi ở 12,06 vòng mỗi giây, trở lại ở 24,1 và lại mất đi ở 36,2. Chấm là lần tối thứ nhất của Fizeau, ở 12,6 vòng mỗi giây. Trong hình động, hãy quay bánh xe nhanh dần và xem ánh sáng quay về mờ đi, biến mất rồi trở lại.
:::

::: example ex:lit-fizeau (Bánh xe của Fizeau)
Bánh xe của Fizeau có $N = 720$ răng, và gương của ông ở cách $L = \qty{8633}{m}$. Với giá trị $c$ ngày nay, lần tối thứ nhất xảy ra ở tốc độ quay nào? Fizeau thấy nó ở 12,6 vòng mỗi giây. Kết quả này cho tốc độ ánh sáng bằng bao nhiêu?

*Ước lượng.* Thời gian truyền sáng đi và về là khoảng $17 \times 10^3/3 \times 10^8 \approx \qty{6e-5}{s}$. Trong thời gian này bánh xe phải quay được nửa răng, tức $1/1440$ vòng. Vậy một vòng mất khoảng $1440 \times 6 \times 10^{-5} \approx \qty{0.08}{s}$, khoảng 12 vòng mỗi giây.

*Lời giải.* Theo @eq:lit-fizeau, $f_1 = 2{,}998 \times 10^8/(4 \times 720 \times 8633) = \qty{12.06}{s^{-1}}$, tức 12,06 vòng mỗi giây. Đảo lại, cùng phương trình đó cho $c = 4NLf_1$, và tốc độ quay của Fizeau cho $c = 4 \times 720 \times 8633 \times 12{,}6 = \qty{3.13e8}{m/s}$. Giá trị này cao hơn 4,5 phần trăm. Chính Fizeau công bố \qty{315300}{km/s}. Chỗ tối không rõ nét, vì chùm sáng có bề rộng và tấm kính phản xạ ngược lại một ít ánh sáng, nên khó xác định tốc độ quay của lần tối thứ nhất chính xác hơn vài phần trăm.

*Kiểm tra.* Đơn vị: $1/\mathrm{s}$ nhân m cho m/s. Tốc độ quay gần với ước lượng.
:::

## Gương quay của Foucault

Bánh xe cần một đường truyền dài, vì mỗi răng đều rộng. Léon Foucault thay nó bằng một gương quay nhanh. Ánh sáng từ một khe hẹp chiếu tới gương quay, đi tới một gương lõm cố định ở khoảng cách $L$, rồi quay về gương quay (@fig:lit-foucault). Trong thời gian $2L/c$, gương quay được góc $\theta = 2L\omega/c$, trong đó $\omega$ là tốc độ góc của nó. Một gương quay góc $\theta$ làm tia phản xạ quay góc $2\theta$, nên ánh sáng quay về lệch khỏi khe một góc
$$ \Delta\phi = 2\theta = \frac{4\omega L}{c} . $$ {#eq:lit-foucault}

::: figure fig:lit-foucault {fig=e3-01-foucault width=0.85}
Gương quay của Foucault. Ánh sáng từ khe S đi tới gương quay R rồi tới gương cố định M, có tâm tại R, nên M gửi nó thẳng trở lại. Trong lúc đó R đã quay (nét đứt), và ánh sáng quay về S', lệch đi $2\theta$. Góc được vẽ lớn hơn thực tế rất nhiều.
:::

Góc này nhỏ nhưng dễ thấy. Với $L = \qty{20}{m}$ và một gương quay 800 vòng mỗi giây, $\omega = 2\pi \times 800 = \qty{5027}{rad/s}$ và $\Delta\phi = 4 \times 5027 \times 20/2{,}998 \times 10^8 = \qty{1.34e-3}{rad}$. Trên một thước chia độ cách gương quay \qty{0.5}{m}, ảnh của khe dịch đi khoảng \qty{0.7}{mm}, một độ dịch mà kính hiển vi đọc được dễ dàng. Foucault dùng một đường truyền dài cỡ này, gấp khúc giữa nhiều gương, và năm 1862 tìm được \qty{298000}{km/s} [@foucault1862]. Vì đường truyền vừa trong một căn phòng, ông còn có thể đặt một ống nước vào đó, một thí nghiệm của @sec:lit-waves.

Albert Michelson mở rộng phương pháp này vào năm 1879. Gương cố định của ông ở cách khoảng \qty{600}{m}, và ảnh dịch đi hơn \qty{100}{mm}. Ông tìm được \qty{299944}{km/s} với độ bất định \qty{51}{km/s} [@michelson1880]. Trong @exr:lit-michelson-data, bạn làm việc với hai mươi số đọc của ông.

## Thời gian bay và tốc độ được định nghĩa

Các phép đo tiếp tục trong một thế kỉ, với gương quay, hốc cộng hưởng, sóng vô tuyến và laser. E1 kể câu chuyện này trong @fig:mxw-c-history, và @sec:mxw-weber-kohlrausch kể tỉ số giữa đơn vị điện và đơn vị từ đã cho $c$ mà không cần tới ánh sáng như thế nào. Đến năm 1983, tốc độ này được biết chính xác hơn cả bản thân mét. Vì thế Hội nghị Cân đo Quốc tế đã đảo ngược phép đo [@cgpm1983]. Tốc độ ánh sáng trong chân không giờ đây được cố định:
$$ c = 299\,792\,458\ \mathrm{m/s} \quad \text{exactly} , $$ {#eq:lit-c-defined}
và mét là quãng đường ánh sáng đi được trong chân không trong $1/299\,792\,458$ giây. Không ai đo $c$ nữa. Một phép đo trông giống như vậy là một phép thử thang độ dài hoặc thử các đồng hồ.

Khi tốc độ đã cố định, thời gian truyền sáng đo được các khoảng cách. Một cảm biến gửi đi một xung ngắn và bấm giờ tín hiệu dội về, và một nửa thời gian đi và về, nhân với $c$, cho khoảng cách:
$$ d = \frac{c\,\Delta t}{2} . $$ {#eq:lit-tof}
Đây là **đo khoảng cách bằng thời gian bay**. Các đài thiên văn gửi các xung laser tới các gương phản xạ mà các nhà du hành vũ trụ để lại trên Mặt Trăng. Xung quay về sau \qty{2.56}{s}. Một xung chứa khoảng $10^{17}$ photon, và chỉ vài photon trong số đó quay về. Dù vậy, khoảng cách vẫn được xác định chính xác tới vài milimét [@murphy2013]. Một chiếc điện thoại dùng cùng ý tưởng ở thang nhỏ hơn, để đo khoảng cách tới một khuôn mặt hoặc tới các vật trong phòng.

::: example ex:lit-tof (Đồng hồ của một cảm biến thời gian bay)
Cảm biến thời gian bay của một điện thoại đo một khoảng cách \qty{1.0}{m}. Thời gian đi và về là bao nhiêu, và cảm biến phải bấm giờ tín hiệu dội về chính xác tới mức nào để xác định khoảng cách tới \qty{1}{cm}?

*Ước lượng.* Ánh sáng đi \qty{30}{cm} trong một nanô giây, nên \qty{2}{m} cả đi lẫn về mất khoảng \qty{7}{ns}, và \qty{2}{cm} mất khoảng một phần năm mươi nanô giây.

*Lời giải.* Theo @eq:lit-tof, $\Delta t = 2d/c = 2 \times 1{,}0/2{,}998 \times 10^8 = \qty{6.67e-9}{s} = \qty{6.67}{ns}$. Một thay đổi \qty{1}{cm} của khoảng cách làm thời gian đi và về thay đổi $2 \times 0{,}01/2{,}998 \times 10^8 = \qty{6.7e-11}{s}$, tức \qty{67}{ps}. Các cảm biến thực không bấm giờ một xung đơn lẻ chính xác tới \qty{67}{ps}. Chúng gửi nhiều xung, hoặc điều biến ánh sáng và đo pha của tín hiệu dội về, rồi lấy trung bình.

*Kiểm tra.* Đơn vị: m chia cho m/s cho s. Và $\qty{67}{ps}$ bằng $1/100$ của \qty{6.67}{ns}, như \qty{1}{cm} bằng $1/100$ của \qty{1}{m}.
:::

@fig:lit-light-times đặt các thời gian truyền sáng của mục này cạnh nhau. Chúng trải qua mười hai bậc lũy thừa của mười, từ các nanô giây của một chiếc điện thoại tới gần một giờ từ Sao Mộc.

::: figure fig:lit-light-times {fig=e3-01-light-times width=1}
Các khoảng cách, trên thang lũy thừa của mười, và thời gian ánh sáng cần để đi hết chúng. Ánh sáng đi \qty{1}{m} trong \qty{3.3}{ns}, đường truyền của Fizeau trong \qty{28.8}{\micro s} và một vòng quanh Trái Đất trong \qty{0.134}{s}. Nó tới Mặt Trăng trong \qty{1.28}{s}, tới Mặt Trời trong \qty{8.3}{min}, và tới Sao Mộc, ở cách \qty{4.2}{au} tới \qty{6.2}{au}, trong 35 tới 52 phút.
:::

::: check chk:lit-speed
1. Ánh sáng mất bao lâu để đi qua một căn phòng rộng \qty{5.0}{m}?
2. Tín hiệu vô tuyến từ một tàu vũ trụ ở Sao Mộc mất bao lâu để tới Trái Đất, ít nhất và nhiều nhất?
3. Với 720 răng và \qty{8633}{m}, bánh xe của Fizeau cho lần tối thứ hai ở tốc độ quay nào?
4. Một gương quay 500 vòng mỗi giây, và gương cố định ở cách \qty{30}{m}. Ánh sáng quay về bị quay đi một góc bao nhiêu?
5. Vì sao ngày nay không ai có thể đo tốc độ ánh sáng trong chân không?
:::

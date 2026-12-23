---
title: Vệ tinh của Trái Đất
source: content/M1-mechanics/12-orbits/07-satellites.md
source_hash: "6c4c5636"
translator: agent:m1ch12
reviewed_by: ""
---

Vào một buổi tối trời quang, không lâu sau khi Mặt Trời lặn, đôi khi bạn thấy một chấm sáng đi ngang bầu trời trong vài phút. Nó không nhấp nháy, và bạn không nghe thấy gì. Đó là trạm vũ trụ, ở đủ cao để vẫn còn được Mặt Trời chiếu sáng. Nó là một trong hàng nghìn vệ tinh bay quanh Trái Đất. Mỗi vệ tinh tuân theo các định luật của chương này, với Trái Đất ở tiêu điểm và $GM_\oplus = \const{GM_E}$ [@prsa2016]. Mục này xét ba loại quỹ đạo: quỹ đạo thấp của [Trạm Vũ trụ Quốc tế]{.idx}, quỹ đạo địa tĩnh của các vệ tinh thời tiết và truyền hình, và quỹ đạo của các vệ tinh dẫn đường. Mục kết thúc với sáu con số xác định một quỹ đạo, và với một trường hợp đầu tiên mà cơ học Newton không đủ.

## Trạm Vũ trụ Quốc tế {#sec:iss}

Muốn tìm trạm trên bầu trời, bạn cần biết quỹ đạo của nó, và ai cũng có thể tra được. Quỹ đạo của các vệ tinh được công bố dưới dạng các bộ yếu tố, mà một phần sau của mục này giải thích. Bộ dữ liệu `celestrak-iss` chứa các yếu tố của trạm cho ngày 16 tháng 12 năm 2026, lấy từ CelesTrak [@celestrak2026]. Chúng cho số vòng trong một ngày, không cho kích thước quỹ đạo. Nhưng định luật 3 đổi đại lượng này thành đại lượng kia.

::: example ex:iss-orbit (Quỹ đạo của ISS từ các yếu tố của nó)
Các yếu tố của trạm cho chuyển động trung bình $15{,}498\,983$ vòng một ngày và tâm sai $e = 0{,}000\,692$. Tìm chu kì, bán trục lớn, độ cao so với xích đạo, tốc độ, và hiệu giữa điểm cao nhất và điểm thấp nhất. Lấy bán kính xích đạo của Trái Đất là $R_\oplus = \const[4]{R_E}$.

Chu kì là một ngày chia cho số vòng: $T = 86\,400\ \mathrm{s}/15{,}498\,983 = 5574{,}6\ \mathrm{s} = 92{,}91\ \mathrm{min}$. Khối lượng của trạm không đáng kể so với khối lượng Trái Đất, nên @eq:kepler-third-law cho
$$ a = \left( \frac{GM_\oplus T^2}{4\pi^2} \right)^{1/3}, $$
bằng $6795\ \mathrm{km}$. Trạm ở cao $417\ \mathrm{km}$ so với xích đạo. Tốc độ của nó là $\sqrt{GM_\oplus/a} = 7{,}66\ \mathrm{km/s}$. Điểm cao nhất và điểm thấp nhất cách nhau $r_a - r_p = 2ae = 9{,}4\ \mathrm{km}$, nên quỹ đạo là một đường tròn với sai lệch dưới 0,07 phần trăm.
:::

Ở thang đo của Trái Đất, quỹ đạo là một vòng mảnh ngay trên mặt đất, như @fig:iss cho thấy. Bạn có thể nghĩ rằng phi hành đoàn lơ lửng vì trọng trường trên đó yếu. Không phải vậy: ở độ cao này nó vẫn là $GM_\oplus/a^2 = 8{,}63\ \mathrm{m/s^2}$, bằng 88 phần trăm giá trị trên mặt đất. Phi hành đoàn lơ lửng vì trạm và mọi thứ trong đó cùng rơi, trên cùng một quỹ đạo, với cùng một gia tốc. Không có gì trong trạm tác dụng lực lên phi hành đoàn, nên họ không cảm thấy trọng lượng.

::: figure fig:iss {fig=m1-12-iss width=1.0 alt="Hai hình. Bên trái: một đường tròn lớn cho Trái Đất với một vòng mảnh tô màu ngay bên ngoài, quỹ đạo của trạm. Bên phải: một phần nhỏ của cùng hình vẽ đó, phóng to, với mặt đất, quỹ đạo ở độ cao 417 km phía trên, và một thanh dài 100 km."}
Quỹ đạo của Trạm Vũ trụ Quốc tế. (a) Vẽ theo đúng tỉ lệ với Trái Đất, quỹ đạo (tô màu) là một vòng mảnh ngay trên mặt đất. (b) Một dải gần mặt đất, dài $600\ \mathrm{km}$: quỹ đạo ở cao $417\ \mathrm{km}$.
:::

Ở độ cao $417\ \mathrm{km}$ vẫn còn một chút không khí, nó cản trạm và lấy đi năng lượng. Theo @eq:orbit-energy-axis, năng lượng $-GMm/(2a)$ chỉ giảm khi $a$ giảm, nên quỹ đạo co lại. Trên một đường tròn nhỏ hơn, tốc độ $\sqrt{GM/a}$ lớn hơn. Vậy lực cản làm trạm đi nhanh hơn, không chậm hơn. @exr:drag-speeds-up cho thấy vì sao: trọng lực sinh công lên trạm đang rơi nhiều hơn phần năng lượng mà lực cản lấy đi. Thỉnh thoảng một động cơ trên trạm hoặc trên một tàu đến thăm đốt về phía trước và nâng quỹ đạo lên lại. Theo @eq:vis-viva, mỗi $0{,}56\ \mathrm{m/s}$ của một lần đốt như vậy nâng $a$ thêm $1\ \mathrm{km}$.

## Quỹ đạo địa tĩnh {#sec:geostationary}

Chảo ăng-ten truyền hình trên tường không bao giờ xoay, vậy mà nó luôn hướng đúng vào vệ tinh. Vậy vệ tinh này phải ở yên trên một điểm của mặt đất và quay cùng Trái Đất. Quỹ đạo của nó là **quỹ đạo địa tĩnh**. Quỹ đạo này phải thỏa mãn ba điều kiện. Nó là một đường tròn, để vệ tinh quay với tốc độ không đổi. Chu kì của nó là thời gian Trái Đất quay một vòng so với các ngôi sao, ngày sao $86\,164{,}1\ \mathrm{s}$. Và nó nằm trong mặt phẳng xích đạo, theo chiều quay của Trái Đất.

Bạn không thể đặt một vệ tinh như thế trên bầu trời London, vì mặt phẳng của mọi quỹ đạo đều đi qua tâm Trái Đất. Một quỹ đạo không nằm trong mặt phẳng xích đạo thì đi lên phía bắc và xuống phía nam xích đạo trong mỗi vòng. Trên quỹ đạo ấy, vệ tinh không thể ở yên trên một điểm. Với $T = 86\,164{,}1\ \mathrm{s}$, @eq:kepler-third-law cho $a = 42\,164\ \mathrm{km}$. Đó là độ cao $35\,786\ \mathrm{km}$ so với xích đạo, bằng 5,6 bán kính Trái Đất, và tốc độ là $3{,}07\ \mathrm{km/s}$. Một tín hiệu vô tuyến đi lên và xuống lại trong $0{,}24\ \mathrm{s}$, một độ trễ mà bạn có thể nghe thấy trong một cuộc gọi qua vệ tinh như vậy.

## Các yếu tố quỹ đạo {#sec:orbital-elements}

Cần bao nhiêu con số để xác định một quỹ đạo? Chuyển động suy ra từ vị trí và vận tốc tại một thời điểm, tức là sáu con số. Vậy một quỹ đạo cần sáu con số, và một thời điểm mà chúng đúng, gọi là kỉ nguyên. Sáu con số mà các nhà thiên văn dùng là **các yếu tố quỹ đạo**. Mỗi yếu tố nói lên một điều mà bạn có thể thấy. @fig:orbital-elements cho thấy các góc của chúng trong không gian.

::: figure fig:orbital-elements {fig=m1-12-orbital-elements width=0.7 alt="Một mặt phẳng tham chiếu tròn màu xám nhìn xiên từ trên xuống, với một trục x nằm trong nó và một trục z dựng lên từ tâm O. Một elip tô màu, quỹ đạo, nằm trong một mặt phẳng nghiêng so với nó, một nửa ở trên và một nửa ở dưới. Hai mặt phẳng cắt nhau theo một đường nét đứt qua O, đường nút, gặp quỹ đạo tại điểm nút lên N. Các cung đánh dấu góc Omega từ x đến N trong mặt phẳng xám, góc omega từ N đến điểm cận tâm P trong mặt phẳng quỹ đạo, và góc i giữa z và mũi tên L, vuông góc với quỹ đạo."}
Các góc của các yếu tố quỹ đạo. Mặt phẳng xám là mặt phẳng tham chiếu, với một hướng cố định $x$ nằm trong nó và trục $z$ vuông góc với nó. Quỹ đạo (tô màu) nằm trong một mặt phẳng nghiêng một góc bằng độ nghiêng $i$, cũng là góc giữa $z$ và $\mathbf{L}$. Hai mặt phẳng cắt nhau theo đường nút (nét đứt). Tại điểm nút lên $N$, vật cắt mặt phẳng tham chiếu khi đi lên phía bắc. Góc $\Omega$ từ $x$ đến $N$ nằm trong mặt phẳng tham chiếu, và góc $\omega$ từ $N$ đến điểm cận tâm $P$ nằm trong mặt phẳng quỹ đạo. Chấm $m$ là vật tại kỉ nguyên. Hình vẽ dùng $i = 40^\circ$, $\Omega = 100^\circ$, $\omega = 60^\circ$ và $e = 0{,}4$.
:::

- Bán trục lớn $a$ và tâm sai $e$ cho kích thước và hình dạng. Theo @eq:orbit-energy-axis và @eq:eccentricity-energy, chúng suy ra từ năng lượng và độ lớn của động lượng góc.
- [Độ nghiêng]{.idx key="độ nghiêng"} $i$ và [kinh độ của điểm nút lên]{.idx} $\Omega$ cho mặt phẳng. Độ nghiêng là góc giữa mặt phẳng quỹ đạo và một mặt phẳng tham chiếu: xích đạo với một vệ tinh, mặt phẳng quỹ đạo của Trái Đất với một hành tinh. Điểm nút lên là nơi quỹ đạo cắt mặt phẳng đó khi đi lên phía bắc. Cả hai suy ra từ hướng của $\mathbf{L}$.
- [Acgumen của điểm cận tâm]{.idx key="acgumen của điểm cận tâm"} $\omega$ cho hướng của điểm cận tâm trong mặt phẳng quỹ đạo, đo từ điểm nút lên. Nó suy ra từ hướng của vectơ tâm sai của @eq:eccentricity-vector.
- [Dị thường trung bình]{.idx key="dị thường trung bình"} tại kỉ nguyên cho biết vật ở đâu trên quỹ đạo tại thời điểm đó, dưới dạng một phần của chu kì sau điểm cận tâm.

Các yếu tố của ISS trong @ex:iss-orbit thuộc loại này, với chuyển động trung bình thay cho $a$. Lực lượng Vũ trụ Hoa Kì khớp các yếu tố như vậy với dữ liệu theo dõi của hàng nghìn vật thể và công bố chúng. Phép khớp dùng một mô hình có độ dẹt của Trái Đất và lực cản của không khí. Vì vậy các yếu tố là giá trị trung bình theo mô hình đó, không phải các yếu tố chính xác của một quỹ đạo Kepler. Giá trị $a$ suy ra từ chuyển động trung bình chính xác đến khoảng 10 km, cỡ dao động mà độ dẹt của Trái Đất gây ra cho $a$ trong mỗi vòng.

@fig:iss-ground-track cho thấy ý nghĩa của các yếu tố trên mặt đất. Trạm di chuyển giữa vĩ độ $51{,}6^\circ$ bắc và nam, bằng độ nghiêng của quỹ đạo. Trong một vòng 92,9 phút, Trái Đất quay $23{,}3^\circ$ bên dưới quỹ đạo. Chỗ phình của Trái Đất cũng làm mặt phẳng quỹ đạo quay chậm về phía tây, khoảng $5^\circ$ một ngày với trạm, tức là $0{,}3^\circ$ trong mỗi vòng. Vậy mỗi lượt bay cắt xích đạo xa hơn về phía tây khoảng $23{,}6^\circ$ so với lượt trước.

::: figure fig:iss-ground-track {fig=m1-12-iss-ground-track width=1.0 interactive=iss-ground-track alt="Một bản đồ vĩ độ theo kinh độ, từ trừ 180 đến 180 độ và từ trừ 90 đến 90 độ. Một đường lượn sóng tô màu, vết của trạm, đi ba lần giữa các đường nét đứt ở 51,6 độ bắc và nam. Mỗi sóng bắt đầu trên xích đạo hơi lệch về phía tây so với sóng trước; các số 1, 2 và 3 đánh dấu ba lần cắt xích đạo khi đi lên phía bắc, và một mũi tên ngắn cho độ dịch 23,3 độ."}
Vết trên mặt đất của Trạm Vũ trụ Quốc tế qua ba vòng, trên một bản đồ kinh độ và vĩ độ. Hình dùng chu kì và độ nghiêng từ các yếu tố của ngày 16 tháng 12 năm 2026, và lượt bay đầu tiên bắt đầu tại một điểm nút lên ở kinh độ 0. Hình bỏ qua sự quay chậm của mặt phẳng quỹ đạo. Vết nằm giữa các vĩ độ $\pm 51{,}6^\circ$ (nét đứt). Mỗi lượt bay cắt xích đạo xa hơn về phía tây $23{,}3^\circ$ so với lượt trước. Trên trang web, trạm di chuyển dọc theo vết, và bạn có thể đặt độ nghiêng và độ cao để xem vết thay đổi thế nào.
:::

## Vệ tinh dẫn đường và bước sang thuyết tương đối {#sec:gps}

Khi điện thoại tìm ra bạn đang ở đâu, nó thu tín hiệu của các vệ tinh thuộc [Hệ thống Định vị Toàn cầu]{.idx}. Chúng bay quanh Trái Đất hai vòng trong mỗi ngày sao. Với $T = 43\,082\ \mathrm{s}$, @eq:kepler-third-law cho $a = 26\,562\ \mathrm{km}$, độ cao $20\,184\ \mathrm{km}$, và tốc độ $3{,}87\ \mathrm{km/s}$. Mỗi vệ tinh mang một đồng hồ nguyên tử và phát đi thời gian. Một máy thu tìm khoảng cách đến mỗi vệ tinh từ thời gian tín hiệu đi đến. Ánh sáng đi $30\ \mathrm{cm}$ trong một nanô giây, nên sai số một micrô giây của một đồng hồ là sai số 300 m của vị trí.

Ở đây cơ học Newton không đủ. Hai hiệu ứng của thuyết tương đối làm thay đổi nhịp của các đồng hồ trên vệ tinh. Đồng hồ chuyển động chạy chậm, theo tỉ lệ $v^2/(2c^2)$, tức là $7{,}21\ \mathrm{\mu s}$ một ngày ở tốc độ $3{,}874\ \mathrm{km/s}$. Đồng hồ ở cao hơn trong trường hấp dẫn của Trái Đất chạy nhanh, theo tỉ lệ $GM_\oplus(1/R_\oplus - 1/a)/c^2$, tức là $45{,}65\ \mathrm{\mu s}$ một ngày. Cộng cả hai hiệu ứng, một đồng hồ trên vệ tinh chạy nhanh hơn một đồng hồ trên mặt đất khoảng $38\ \mathrm{\mu s}$ mỗi ngày. @fig:gps-clock-gain cho thấy hai hiệu ứng và tổng của chúng cho các quỹ đạo tròn ở mọi kích thước. Nếu không hiệu chỉnh, sai số vị trí sẽ tăng hơn 11 km mỗi ngày. Các đồng hồ được chỉnh để chạy chậm đúng lượng này trước khi phóng [@ashby2003]. Tập R1 suy ra hiệu ứng thứ nhất, và Tập R2 suy ra hiệu ứng thứ hai. Bản thân quỹ đạo, với chu kì và độ cao của nó, hoàn toàn là cơ học Newton.

::: figure fig:gps-clock-gain {fig=m1-12-gps-clocks width=0.8 alt="Đồ thị độ nhanh của một đồng hồ trên quỹ đạo tròn, tính bằng micro giây một ngày, theo bán kính quỹ đạo từ 6378 đến 45 000 km. Một đường cong nét đứt đi lên cho độ cao, dương; một đường cong chấm chấm cho tốc độ, âm, tăng dần về không; và tổng của chúng tô màu, đi qua không tại 1,5 bán kính Trái Đất. Tại trạm vũ trụ, tổng khoảng trừ 25. Tại quỹ đạo GPS, 26 562 km, các chấm ở 45,65; trừ 7,21 và 38,4."}
Độ nhanh của một đồng hồ trên một quỹ đạo tròn bán kính $a$ so với một đồng hồ trên mặt đất, tính bằng micrô giây một ngày. Tốc độ làm đồng hồ chậm đi $v^2/(2c^2)$ (chấm chấm). Độ cao làm nó nhanh lên $GM_\oplus(1/R_\oplus - 1/a)/c^2$ (nét đứt). Tổng (tô màu) bằng không tại $a = 1{,}5\,R_\oplus$. Trên quỹ đạo GPS, tổng là $+38{,}4\ \mathrm{\mu s}$ một ngày. Trên quỹ đạo thấp của ISS, tốc độ có ảnh hưởng lớn hơn, và tổng là khoảng $-25\ \mathrm{\mu s}$ một ngày.
:::

::: check chk:satellites
1. Một vệ tinh bay đúng 16 vòng một ngày trên một quỹ đạo tròn. Tìm độ cao của nó so với xích đạo.
2. Vì sao một vệ tinh địa tĩnh không thể ở yên trên bầu trời London?
3. Những yếu tố nào thay đổi khi trạm của @sec:iss đốt động cơ về phía trước để nâng quỹ đạo? Những yếu tố nào giữ nguyên?
4. Một vệ tinh trên một quỹ đạo với $i = 98^\circ$ chuyển động một phần ngược chiều quay của Trái Đất. Nó bay qua những vĩ độ nào?
:::

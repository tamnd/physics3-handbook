---
title: Bài tập
source: content/S14-motion-and-newtons-laws/11-drag-and-terminal-speed/exercises.md
source_hash: "a9830daa"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$. Không khí lặng trừ khi bài nói khác. Với mỗi vật, dùng lực cản $F_D = b v^2$ của @eq:drg-quadratic, trừ khi bài nói khác. Tính mỗi chuyển động rơi theo từng bước thời gian, với gia tốc không đổi trong mỗi bước, như ở @sec:drg-terminal. Vẽ mỗi lực thành mũi tên bắt đầu từ vật chịu lực, và gọi tên lực theo vật tác dụng nó.

## Lực cản và tốc độ

::: exercise exr:drg-wind (Gió ngược và gió xuôi) {level=1 kind=computation}
Người đi xe đạp cúi thấp, chạy với \qty{9.0}{m/s} dọc theo con đường bằng, @fig:drg-exr-wind. Thừa số cản của cô là $b = \qty{0.20}{kg/m}$. (a) Tìm lực cản của không khí lên cô vào một ngày lặng gió. (b) Gió ngược \qty{3.0}{m/s} thổi vào cô, và cô giữ nguyên tốc độ dọc theo con đường. Tìm tốc độ của cô so với không khí và lực cản lên cô. Lực cản đã tăng lên gấp bao nhiêu lần? (c) Bây giờ gió xuôi \qty{3.0}{m/s} thổi từ phía sau, và cô vẫn chạy với cùng tốc độ dọc theo con đường. Tìm lực cản. (d) Cơn bão mang tới gió xuôi \qty{12}{m/s}, và cô vẫn chạy với \qty{9.0}{m/s}. Tìm độ lớn và hướng của lực cản.
:::

::: figure fig:drg-exr-wind {fig=s14-11-exr-wind width=1}
Người đi xe đạp chạy sang phải với \qty{9.0}{m/s} dọc theo con đường bằng (@exr:drg-wind). (a) Không khí lặng. (b) Gió ngược \qty{3.0}{m/s}. (c) Gió xuôi \qty{3.0}{m/s}. Mũi tên rỗng là vận tốc của cô dọc theo con đường, và mũi tên nét đứt là vận tốc của gió. Hãy tự vẽ lực cản của không khí lên cô.
:::

::: exercise exr:drg-tunnel (Quả bóng chuyền trong ống khí động) {level=1 kind=data}
Quả bóng chuyền khối lượng \qty{0.27}{kg} được gắn vào đầu thanh mảnh nằm ngang trong ống khí động, @fig:drg-exr-tunnel. Cảm biến lực trên thanh đo lực nằm ngang của không khí lên quả bóng. Không khí chảy qua quả bóng với \qty{15.0}{m/s}, và cảm biến chỉ \qty{1.40}{N} (tình huống giả định). (a) Tìm thừa số cản $b$ của quả bóng. (b) Vận động viên phát bóng bay qua không khí lặng với \qty{25}{m/s}. Tìm lực cản lên quả bóng. (c) Tìm tốc độ mà ở đó lực cản lên quả bóng lớn bằng trọng lượng của nó. Tốc độ này cho bạn biết gì về quả bóng rơi từ độ cao rất lớn? (d) Quả bóng trong ống khí động không chuyển động. Giải thích vì sao không khí vẫn đẩy nó, và vì sao phép thử trong ống thay được cho quả bóng bay qua không khí lặng.
:::

::: figure fig:drg-exr-tunnel {fig=s14-11-exr-tunnel width=0.9}
Quả bóng chuyền trên thanh trong ống khí động (tình huống giả định, @exr:drg-tunnel). Không khí chảy sang phải qua quả bóng với \qty{15.0}{m/s}, và cảm biến lực trên thanh chỉ \qty{1.40}{N}. Hãy tự vẽ lực cản của không khí lên quả bóng.
:::

## Tốc độ giới hạn

::: exercise exr:drg-table-tennis (Quả bóng bàn) {level=1 kind=computation}
Quả bóng bàn có khối lượng \qty{2.7}{g} và thừa số cản $b = \qty{3.8e-4}{kg/m}$. (a) Quả bóng rơi từ ban công cao. Tìm trọng lượng và tốc độ giới hạn của nó. (b) Tìm lực cản, hợp lực và gia tốc của quả bóng khi nó rơi với nửa tốc độ giới hạn. (c) Em bé ném quả bóng thẳng xuống với \qty{12}{m/s}. Tìm lực cản, hợp lực và gia tốc của quả bóng lúc nó rời tay. (d) Vẽ giản đồ lực của quả bóng ở tốc độ giới hạn, ở nửa tốc độ giới hạn, và lúc rời tay ở (c). Vẽ các mũi tên theo tỉ lệ. Sau cú ném ở (c), tốc độ của quả bóng thay đổi ra sao?
:::

::: exercise exr:drg-steps-ball (Quả bóng bàn tính từng bước) {level=2 kind=computation}
Quả bóng ở @exr:drg-table-tennis rơi từ trạng thái đứng yên. (a) Tính chuyển động rơi của nó theo bốn bước $\Delta t = \qty{0.2}{s}$, như ở @ex:drg-three-steps. Với mỗi bước, cho tốc độ ở đầu bước, lực cản, hợp lực, gia tốc và tốc độ ở cuối bước. Làm tròn mỗi lực tới \qty{0.01}{mN}, mỗi tốc độ và gia tốc tới hai chữ số thập phân. (b) Vẽ các tốc độ của bạn theo thời gian lên @fig:drg-exr-steps. Đường cong trong hình lấy từ các bước \qty{0.001}{s}, cho \qty{6.14}{m/s} tại $t = \qty{0.8}{s}$. Các bước \qty{0.1}{s} cho \qty{6.32}{m/s} tại thời điểm đó. So sánh tốc độ của bạn tại \qty{0.8}{s} với hai giá trị này, và giải thích chỗ khác nhau. (c) Tìm tốc độ của quả bóng tại \qty{0.8}{s} khi không có không khí. (d) Theo đường cong trong hình, tại \qty{0.8}{s} quả bóng đã đạt bao nhiêu phần tốc độ giới hạn?
:::

::: figure fig:drg-exr-steps {fig=s14-11-exr-steps width=0.9}
Tốc độ của quả bóng bàn đang rơi ở @exr:drg-steps-ball theo thời gian, từ các bước \qty{0.001}{s}. Đường nét đứt là tốc độ giới hạn, và đường thẳng xám là chuyển động rơi khi không có không khí. Hãy vẽ tốc độ của bốn bước của bạn lên lưới ô.
:::

::: exercise exr:drg-formation (Hai người nhảy dù cạnh nhau) {level=2 kind=context}
Hai người nhảy dù muốn nắm tay nhau khi rơi tự do. A có khối lượng \qty{55}{kg} kể cả trang bị, còn B có khối lượng \qty{85}{kg}. Khi nằm sấp, dang rộng tay và chân, mỗi người có $b = \qty{0.25}{kg/m}$. (a) Tìm tốc độ giới hạn của mỗi người. Họ có thể rơi cạnh nhau ở tư thế này không? (b) B mặc bộ đồ rộng, đón được nhiều không khí hơn. Tìm thừa số cản mà B cần để rơi với tốc độ giới hạn của A. (c) Thay vào đó, A đổi tư thế. Tìm thừa số cản mà cô cần để rơi với tốc độ giới hạn của B. Nêu một cách khác để A rơi nhanh hơn. (d) Với bộ đồ ở (b), hai người rơi cùng nhau với tốc độ không đổi. Vẽ giản đồ lực của B, ghi độ lớn của mỗi lực. (e) Sau đó B kéo bộ đồ bó sát, và thừa số cản của cô giảm về \qty{0.25}{kg/m}. Tìm hợp lực tác dụng lên cô và gia tốc của cô ngay lúc đó. Điều gì xảy ra với hai người?
:::

::: exercise exr:drg-descent (Thả xe trôi xuống dốc) {level=3 kind=derivation}
Người đi xe đạp ngừng đạp ở đỉnh con dốc dài, thẳng và thả xe trôi xuống, @fig:drg-exr-descent. Cứ đi \qty{20}{m} dọc theo con đường thì đường xuống thấp \qty{1.0}{m}, nên $h/L = 0{,}050$. Cô và xe đạp có khối lượng \qty{80}{kg}, và thừa số cản của cô là \qty{0.20}{kg/m} khi cô cúi thấp. Bỏ qua lực ma sát trong các bánh xe và giữa lốp xe với mặt đường. (a) Chứng tỏ rằng tốc độ của cô tăng tới tốc độ lớn nhất $v = \sqrt{m g h / (b L)}$, và giải thích vì sao nó thôi tăng. Dùng thành phần của trọng lượng dọc theo mặt dốc ở @eq:frc-parts. (b) Tìm tốc độ lớn nhất của cô, tính bằng m/s và bằng km/h. (c) Cô ngồi thẳng, với $b = \qty{0.30}{kg/m}$. Tìm tốc độ lớn nhất mới của cô. (d) Một người đi xe đạp khác có khối lượng \qty{100}{kg} kể cả xe, và có thừa số cản bằng của cô khi cúi thấp. Tìm tốc độ lớn nhất của anh. Giải thích vì sao người nặng thả xe xuống dốc nhanh hơn người nhẹ, và so sánh với @mis:drg-same-speed.
:::

::: figure fig:drg-exr-descent {fig=s14-11-exr-descent width=1}
Người đi xe đạp thả xe trôi xuống con dốc thẳng, cứ \qty{20}{m} dọc theo con đường thì xuống thấp \qty{1.0}{m} (@exr:drg-descent). Hình vẽ con dốc dốc hơn thực tế. Mũi tên rỗng là vận tốc của cô. Hãy tự vẽ các lực tác dụng lên người đi xe đạp và xe đạp.
:::

## Giọt mưa và dù

::: exercise exr:drg-rain-data (Giọt mưa lớn) {level=2 kind=data}
Bảng cho tốc độ giới hạn của giọt mưa trong không khí lặng do Gunn và Kinzer đo [@gunn1949], với năm đường kính $d$.

| $d$ (mm) | 1,0 | 2,0 | 3,0 | 4,0 | 5,0 |
| --- | --- | --- | --- | --- | --- |
| $v_t$ (m/s) | 4,03 | 6,49 | 8,06 | 8,83 | 9,09 |

Mô hình quả cầu cho \qty{6.60}{m/s} với giọt \qty{2.0}{mm} (@ex:drg-raindrop). Với các quả cầu nước, khối lượng tăng theo $d^3$ và thừa số cản tăng theo $d^2$. Vậy mô hình cho tốc độ giới hạn tỉ lệ thuận với $\sqrt{d}$. (a) Tìm tốc độ giới hạn theo mô hình ở mỗi đường kính. (b) Tìm xem mô hình cao hơn bao nhiêu phần trăm ở mỗi đường kính. Mô hình khớp tốt nhất ở đâu? (c) Từ \qty{4.0}{mm} tới \qty{5.0}{mm}, khối lượng của giọt tăng lên gấp bao nhiêu lần? Tốc độ đo được của giọt tăng lên gấp bao nhiêu lần? Giải thích chỗ khác nhau bằng hình dạng của giọt lớn. (d) Tìm thời gian giọt \qty{1.0}{mm} và giọt \qty{5.0}{mm} rơi \qty{1.0}{km} cuối cùng với tốc độ giới hạn của chúng.
:::

::: exercise exr:drg-drizzle (Mưa phùn và bụi) {level=2 kind=context}
Gunn và Kinzer [@gunn1949] cũng đo các giọt nhỏ. Giọt \qty{0.1}{mm} rơi với \qty{0.27}{m/s}, giọt \qty{0.2}{mm} với \qty{0.72}{m/s}, và giọt \qty{0.5}{mm} với \qty{2.06}{m/s}. (a) Dùng mô hình ở @exr:drg-rain-data để tìm tốc độ giới hạn của quả cầu ở mỗi đường kính này. Viết mỗi tốc độ đo được thành một phần của tốc độ theo mô hình. (b) Đường kính tăng gấp đôi từ \qty{0.1}{mm} lên \qty{0.2}{mm}. Tốc độ đo được tăng lên gấp bao nhiêu lần, và tốc độ theo mô hình tăng gấp bao nhiêu lần? (c) Ở tốc độ giới hạn, lực cản lên giọt lớn bằng trọng lượng của giọt. Dùng điều này để nói lực cản thực lên giọt \qty{0.2}{mm} ở \qty{0.72}{m/s} lớn hơn hay nhỏ hơn mô hình cho. Chênh nhau bao nhiêu lần? (d) Giọt mưa phùn \qty{0.2}{mm} rơi từ chân mây cao \qty{500}{m}, trong gió nằm ngang \qty{5.0}{m/s}. Tìm thời gian nó rơi tới mặt đất và quãng đường gió mang nó đi. Làm như vậy với giọt \qty{2.0}{mm} (@exr:drg-rain-data). (e) Giải thích vì sao bụi có thể lơ lửng trong không khí của căn phòng hàng giờ.
:::

::: exercise exr:drg-cargo (Thả hàng bằng dù) {level=2 kind=context}
Máy bay thả thùng hàng tiếp tế khối lượng \qty{150}{kg}. Trước khi tán dù mở, thùng hàng có $b = \qty{0.60}{kg/m}$, và dưới tán dù đã mở thì $b = \qty{40}{kg/m}$, @fig:drg-exr-cargo. Bỏ qua khối lượng của tán dù. (a) Tìm tốc độ giới hạn của thùng hàng trước và sau khi tán dù mở. (b) Không có không khí, thùng hàng phải rơi từ độ cao nào để chạm đất với tốc độ của nó dưới tán dù? (c) Tán dù mở khi thùng hàng đang rơi với tốc độ giới hạn thứ nhất. Giả sử tán dù phồng lên ngay lập tức. Tìm lực cản lúc đó, tính bằng niutơn và theo bội của trọng lượng. Vì sao tán dù thật được làm để phồng lên trong vài giây? (d) Cùng tán dù đó mang tải \qty{300}{kg}. Tìm tốc độ giới hạn của tải. Tốc độ này lớn hơn ở (a) bao nhiêu lần?
:::

::: figure fig:drg-exr-cargo {fig=s14-11-exr-cargo width=0.9}
Thùng hàng tiếp tế rơi với tốc độ giới hạn (@exr:drg-cargo). (a) Trước khi tán dù mở. (b) Dưới tán dù đã mở. Ở mỗi hình, hãy tự vẽ các lực tác dụng lên thùng hàng và tán dù, với độ dài theo tỉ lệ.
:::

::: exercise exr:drg-scale (Vật lớn và vật nhỏ cùng hình dạng) {level=3 kind=estimation}
(a) Hai vật có cùng hình dạng và làm bằng cùng chất. Vật này dài gấp $k$ lần vật kia theo mọi chiều. Giải thích vì sao khối lượng của nó lớn gấp $k^3$ lần, và thừa số cản của nó lớn gấp khoảng $k^2$ lần. Chứng tỏ rằng tốc độ giới hạn của nó lớn gấp $\sqrt{k}$ lần. (b) Hạt mưa đá là quả cầu băng, mỗi mét khối có khối lượng \qty{900}{kg}. Quả cầu đường kính $d$ có thể tích $\pi d^3/6$ và tiết diện $\pi d^2/4$. Lấy $b$ bằng \qty{0.30}{kg/m^3} nhân với diện tích tiết diện, như ở @ex:drg-raindrop. Tìm tốc độ giới hạn của hạt mưa đá đường kính \qty{2.0}{cm} và của hạt đường kính \qty{4.0}{cm}. Kiểm tra kết quả thứ nhất bằng (a) và @ex:drg-raindrop. (c) Người nhảy dù đồ chơi là mô hình của người nhảy dù ở @ex:drg-skydiver, nhỏ bằng một phần mười, với cùng khối lượng riêng. Tìm tốc độ giới hạn của nó. (d) Người nhảy dù cao \qty{1.8}{m}. Ước lượng chiều cao của vật cùng hình dạng và khối lượng riêng chạm đất với \qty{5.0}{m/s}, như người nhảy dù khi có dù. Vì sao con kiến có thể rơi từ trên cây xuống mà không bị thương?
:::

## Bài thực hành

::: exercise exr:drg-filters (Giấy lọc cà phê) {level=2 kind=data}
Học sinh làm bài thực hành ở @sec:drg-cases-lab với giấy lọc cà phê, @fig:drg-exr-filters. Gói 100 tờ giấy lọc chỉ \qty{132}{g} trên cân nhà bếp của cô, cân đọc tới \qty{1}{g}. Cô thả các chồng từ một tới bốn tờ giấy lọc từ độ cao \qty{1.50}{m}, mỗi chồng năm lần, và tìm tốc độ dưới mốc \qty{0.70}{m}. Bảng cho tốc độ giới hạn trung bình của cô và nửa khoảng biến thiên của chúng (số liệu giả định).

| số tờ giấy lọc | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $v_t$ trung bình (m/s) | 1,15 | 1,60 | 1,98 | 2,27 |
| nửa khoảng biến thiên (m/s) | 0,03 | 0,04 | 0,05 | 0,05 |

(a) Tìm khối lượng của một tờ giấy lọc kèm độ bất định, và khối lượng của mỗi chồng. (b) Tìm $v_t^2$ của mỗi chồng, kèm độ bất định $2 v_t \Delta v$. (c) Vẽ $v_t^2$ theo $m$ trên lưới ô của hình. Kẻ đường thẳng tốt nhất đi qua gốc tọa độ, cùng đường dốc nhất và đường ít dốc nhất đi qua gốc tọa độ và mọi thanh sai số. Tìm $b$ kèm độ bất định, như ở @ex:drg-lab-slope. (d) Tìm $b$ từ một tờ giấy lọc, như ở @ex:drg-lab-one-case. Hai giá trị có phù hợp với nhau không? (e) Sau đó cô thả chồng tám tờ giấy lọc, và đo được \qty{2.98}{m/s} (tình huống giả định). Đường thẳng của bạn dự đoán bao nhiêu? Từ trạng thái đứng yên, chồng giấy lọc đạt 99 phần trăm tốc độ giới hạn sau khi rơi khoảng $2m/b$. Dùng điều này để giải thích chỗ khác nhau.
:::

::: figure fig:drg-exr-filters {fig=s14-11-exr-filters width=0.9}
Bình phương tốc độ giới hạn của các chồng một tới bốn tờ giấy lọc cà phê theo khối lượng của chồng (tình huống giả định, @exr:drg-filters). Mỗi thanh sai số là $2 v_t \Delta v$. Hãy tự kẻ đường thẳng tốt nhất đi qua gốc tọa độ, cùng đường dốc nhất và đường ít dốc nhất.
:::

::: exercise exr:drg-frame-rate (Video quay chậm) {level=2 kind=data}
Một người bạn làm bài thực hành ở @sec:drg-cases-lab với cốc giấy, nhưng quay chậm với 240 khung hình mỗi giây. Điện thoại của cô lưu mỗi video để phát với 30 khung hình mỗi giây. Tracker đọc tốc độ khung hình từ tệp, nên nó tính 30 khung hình cho mỗi giây. Tốc độ giới hạn thật là các giá trị trong bảng ở @sec:drg-cases-lab, chẳng hạn \qty{0.996}{m/s} với một cốc và \qty{1.970}{m/s} với bốn cốc. (a) Mỗi thời gian trong bảng $t$ và $y$ của cô dài gấp bao nhiêu lần giá trị đúng? Các khoảng cách của cô có đúng không? (b) Tìm tốc độ giới hạn của một cốc và của bốn cốc mà cô đọc được. (c) Tìm thừa số cản mà cô thu được từ một cốc \qty{0.50}{g}. So sánh nó với kết quả ở @ex:drg-lab-one-case. (d) Bốn điểm $v_t^2$ theo $m$ của cô vẫn nằm trên một đường thẳng đi qua gốc tọa độ. Giải thích vì sao, và gọi tên loại sai số này. (e) Đề xuất một phép kiểm tra cho thấy lỗi này, và một cách sửa nó.
:::

## Các quan niệm sai

::: exercise exr:drg-claims (Bốn lời khẳng định sai) {level=1 kind=context}
Mỗi lời khẳng định dưới đây đều sai. Với mỗi lời khẳng định, hãy nói chỗ sai và nêu ý đúng. Hãy chỉ ra khung ở @sec:drg-misconceptions hay mục giải quyết nó. (a) "Giọt mưa rơi với tốc độ không đổi không chịu lực nào, nên không khí không tác dụng gì lên nó." (b) "Thả quả cầu thép và quả cầu nhựa cùng cỡ từ tháp cao. Chúng đạt cùng tốc độ giới hạn, vì mọi vật rơi như nhau." (c) "Ô tô ở \qty{100}{km/h} chịu lực cản gấp đôi so với ở \qty{50}{km/h}." (d) "Máy quay trên người nhảy dù quay cảnh cô bạn mở dù và vọt lên khỏi khung hình. Vậy dù kéo cô bạn đi lên."
:::

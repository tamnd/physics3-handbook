---
title: Số liệu từ cảm biến
source: content/M1-mechanics/01-describing-motion/06-sensor-data.md
source_hash: "6551a14c"
translator: agent:m1ch01
reviewed_by: ""
---

Điện thoại không cho bạn hàm $a(t)$. Cảm biến của nó cho một danh sách các số, mỗi số ứng với một nhịp đồng hồ của nó, và mỗi số có một sai số. Ứng dụng phyphox đọc các danh sách này và hiển thị chúng thành đồ thị [@staacks2018]. Mục này biến đạo hàm và tích phân ở @sec:velocity và @sec:motion-from-acceleration thành các bước tính dùng được với những danh sách như vậy, và cho thấy các sai số tác động thế nào trong mỗi bước.

## Lấy mẫu {#sec:sampling}

Một cảm biến đo sau những bước thời gian bằng nhau. Bước $\Delta t$ là [khoảng lấy mẫu]{.idx}, và $f = 1/\Delta t$ là [tần số lấy mẫu]{.idx}. Nhiều điện thoại đọc gia tốc kế với tần số khoảng 400 Hz, nên $\Delta t = 2{,}5\ \mathrm{ms}$. Một video 30 khung hình mỗi giây có $\Delta t = 33\ \mathrm{ms}$, và một video quay chậm 240 khung hình mỗi giây có $\Delta t = 4{,}2\ \mathrm{ms}$. Bản ghi của cảm biến là danh sách các cặp $(t_k, a_k)$ với $t_k = k\,\Delta t$.

Tần số lấy mẫu giới hạn những gì bản ghi có thể cho thấy. Khi một chiếc điện thoại rơi xuống một tấm đệm, cú chạm kéo dài khoảng 20 ms. Ở 400 Hz, cảm biến đọc 8 mẫu trong cú chạm và vẽ được hình dạng của đỉnh. Ở 50 Hz, nó đọc một mẫu trong cú chạm, thường ở xa đỉnh, và bản ghi cho thấy một gợn nhỏ thay cho một đỉnh cao. @fig:sampling-grid cho thấy hai trường hợp. Theo quy tắc, khoảng lấy mẫu phải ngắn hơn vài lần so với thay đổi nhanh nhất mà bạn muốn thấy.

::: figure fig:sampling-grid {fig=m1-01-sampling-grid width=0.85}
Gia tốc của một chiếc điện thoại trong một cú chạm kéo dài 20 ms (đường cong xám), đọc ở 400 Hz (các điểm tô đặc) và ở 50 Hz (các điểm rỗng). Các mẫu nhanh bám theo đỉnh. Các mẫu chậm bỏ lỡ đỉnh, và chúng cho thấy một gợn nhỏ ở sai thời điểm.
:::

## Đạo hàm của số liệu có nhiễu {#sec:derivatives-of-noisy-data}

Từ một danh sách vị trí $x_k$, bạn có được vận tốc bằng một hiệu. [Sai phân tiến]{.idx} $(x_{k+1} - x_k)/\Delta t$ là độ dốc của một cát tuyến. Nó cho vận tốc ở giữa bước, không phải tại $t_k$, và với gia tốc không đổi, nó sai tại $t_k$ một lượng $\tfrac12 a\,\Delta t$. Sai phân trung tâm của @eq:central-difference dùng hai mẫu kề bên, $v_k \approx (x_{k+1} - x_{k-1})/(2\,\Delta t)$. Với gia tốc không đổi, nó cho đúng vận tốc tại $t_k$, như @exr:central-difference-exact chỉ ra. Một sai phân cấp hai cho gia tốc, $a_k \approx (x_{k+1} - 2x_k + x_{k-1})/\Delta t^2$.

Mỗi vị trí đo được có một sai số. Giả sử các sai số là ngẫu nhiên, có độ lệch chuẩn $\sigma_x$, và độc lập giữa các mẫu. Hiệu của hai vị trí có sai số $\sqrt2\,\sigma_x$, và phép chia cho $\Delta t$ làm nó lớn hơn khi bước ngắn. Với sai phân tiến,
$$ \sigma_v = \frac{\sqrt2\,\sigma_x}{\Delta t}. $$ {#eq:derivative-noise}
Lấy một video 240 khung hình mỗi giây, trong đó bạn xác định vị trí quả bóng chính xác đến 1 mm. Các khung hình kề nhau cho vận tốc có sai số $\sqrt2 \times 1\ \mathrm{mm} \times 240\ \mathrm{s^{-1}} = 0{,}34\ \mathrm{m/s}$, là lớn với một quả bóng chuyển động 3 m/s. Các bước 10 khung hình giảm sai số xuống còn 0,034 m/s. Sai phân cấp hai còn tệ hơn: sai số của nó là $\sqrt6\,\sigma_x/\Delta t^2$, tức $141\ \mathrm{m/s^2}$ với các khung hình kề nhau và $1{,}4\ \mathrm{m/s^2}$ với các bước 10 khung hình.

Vậy một bước dài làm giảm nhiễu, và một bước ngắn làm giảm sai số của cát tuyến. Bước tốt nhất nằm giữa hai cực đó. @fig:numeric-derivative-noise cho thấy hai cực đối với một lần rơi mô phỏng. Đạo hàm của số liệu đo luôn làm nhiễu lớn hơn. Một phân tích tốt chọn bước, và nói rõ đã dùng bước nào.

::: figure fig:numeric-derivative-noise {fig=m1-01-numeric-derivative-noise width=0.85}
Vận tốc của một quả bóng rơi lấy từ một video mô phỏng 240 khung hình mỗi giây, với sai số ngẫu nhiên 1 mm ở mỗi vị trí. Mỗi hiệu được đặt ở giữa bước của nó. Các hiệu giữa các khung hình kề nhau (các điểm xám) tản mát khoảng $0{,}3\ \mathrm{m/s}$. Các hiệu qua 10 khung hình (các điểm đậm) bám theo đường thật $v = -g t$ với sai lệch vài xentimét mỗi giây.
:::

## Quy tắc hình thang {#sec:trapezoid-rule}

Tích phân đi theo chiều ngược lại. Giữa hai mẫu, thay đồ thị của $a$ bằng một đoạn thẳng. Diện tích dưới đoạn thẳng là một hình thang, nên độ biến thiên của vận tốc trong một bước là
$$ v_{k+1} = v_k + \tfrac12 \left( a_k + a_{k+1} \right) \Delta t. $$ {#eq:trapezoid}
Đây là [quy tắc hình thang]{.idx} (math3:N1, Chương 10). Bắt đầu từ một $v_0$ đã biết và lặp lại bước này để có vận tốc tại mỗi mẫu. Lặp lại cùng bước đó với $v$ thay cho $a$ để có vị trí. @fig:trapezoid-rule cho thấy các hình thang. Quy tắc này đúng chính xác khi $a$ là một hàm bậc nhất của $t$, và sai số của nó nhỏ khi $a$ thay đổi ít trong một bước. Lấy các mẫu $0$; $2{,}0$ và $3{,}0\ \mathrm{m/s^2}$ sau các bước 0,25 s. Hai hình thang cho $\tfrac12 (0 + 2{,}0) \times 0{,}25 + \tfrac12 (2{,}0 + 3{,}0) \times 0{,}25 = 0{,}875\ \mathrm{m/s}$.

::: figure fig:trapezoid-rule {fig=m1-01-trapezoid-rule width=0.8}
Quy tắc hình thang. Các mẫu của $a$ (các điểm) được nối bằng các đoạn thẳng, và diện tích dưới mỗi đoạn là một hình thang. Tổng các diện tích đến $t_k$ là độ biến thiên của vận tốc đến $t_k$. Đường cong là gia tốc thật; các khe nhỏ giữa đường cong và các đoạn thẳng là sai số của quy tắc.
:::

Tích phân tác động lên nhiễu theo cách ngược với đạo hàm. Các sai số ngẫu nhiên của các mẫu có cả hai dấu, và trong một tổng chúng triệt tiêu một phần. Tích phân của một bản ghi có nhiễu trơn hơn nhiều so với bản ghi. Có một loại sai số không triệt tiêu, và mục nhỏ tiếp theo nói về nó.

## Độ lệch không và sự trôi {#sec:offset-and-drift}

Giả sử cảm biến đọc $a + \delta a$ thay cho $a$, với cùng một [độ lệch không]{.idx} nhỏ $\delta a$ ở mỗi mẫu. Một chiếc điện thoại nằm yên trên một mặt bàn nghiêng 0,3 độ cho một độ lệch như vậy: trục nằm ngang của nó đọc $g \sin 0{,}3^\circ = 0{,}05\ \mathrm{m/s^2}$, trong khi nó không chuyển động. Độ lệch là hằng số, nên các tích phân ở @sec:constant-acceleration áp dụng được cho nó. Sau thời gian $t$, vận tốc sai một lượng $\delta a\,t$ và vị trí sai một lượng
$$ \delta x = \tfrac12\,\delta a\,t^2. $$ {#eq:drift}
Sai số tăng theo bình phương thời gian. Hiệu ứng này gọi là [sự trôi]{.idx}. @ex:drift-ten-seconds tính các con số cho một điện thoại nằm nghiêng. Sai số 2,6 m sau 10 s tăng lên 92 m sau một phút. @fig:offset-drift cho thấy sai số với ba độ lệch.

::: example ex:drift-ten-seconds (Sự trôi của một điện thoại nằm nghiêng)
Một điện thoại nằm trên một mặt bàn nghiêng 0,3 độ. Bạn tích phân hai lần bản ghi của trục nằm ngang của nó trong 10 s, và điện thoại không chuyển động. Tích phân cho vận tốc và vị trí bằng bao nhiêu? Độ nghiêng phải nhỏ đến mức nào để sai số của vị trí dưới 1 cm sau 10 s?

Trục này đọc độ lệch không $\delta a = g \sin 0{,}3^\circ = 9{,}81\ \mathrm{m/s^2} \times 0{,}00524 = 0{,}051\ \mathrm{m/s^2}$. Sau 10 s, vận tốc sai $\delta a\,t = 0{,}51\ \mathrm{m/s}$, và @eq:drift cho $\delta x = \tfrac12 \times 0{,}051\ \mathrm{m/s^2} \times (10\ \mathrm{s})^2 = 2{,}6\ \mathrm{m}$. Để $\delta x < 0{,}01\ \mathrm{m}$, @eq:drift đòi hỏi $\delta a < 2\,\delta x / t^2 = 2 \times 10^{-4}\ \mathrm{m/s^2}$. Đó là độ nghiêng $\delta a / g = 2 \times 10^{-5}$ rad, khoảng 0,001 độ. Không mặt bàn nào phẳng đến vậy, nên bạn phải đo độ lệch không và trừ nó đi.
:::

::: figure fig:offset-drift {fig=m1-01-offset-drift interactive=offset-drift width=0.8}
Sai số của vị trí từ một bản ghi được tích phân hai lần, với độ lệch không đổi 0,01; 0,05 và $0{,}10\ \mathrm{m/s^2}$ và không có sai số nào khác. Mỗi đường cong là một parabol $\tfrac12\,\delta a\,t^2$. Trong phiên bản động, bạn đặt độ lệch và nhiễu, rồi quan sát quỹ đạo tích phân rời xa quỹ đạo thật.
:::

Sự trôi là lí do một chiếc điện thoại không thể tự định vị lâu dài bằng gia tốc kế của nó. Có ba cách khắc phục thường dùng. Thứ nhất, đo độ lệch khi điện thoại nằm yên trước chuyển động, và trừ nó khỏi mỗi mẫu. Thứ hai, dùng những thời điểm bạn biết vật đứng yên, chẳng hạn khi thang máy dừng ở một tầng. Tại đó bạn đặt vận tốc bằng không, và sự trôi bắt đầu lại từ không. Thứ ba, so sánh với một cảm biến thứ hai không bị trôi, như khí áp kế hay máy thu vệ tinh.

## Cảm biến thứ hai: khí áp kế {#sec:barometer}

Áp suất không khí giảm khi bạn lên cao. Gần mặt đất, nó giảm $\rho g$ cho mỗi mét độ cao, trong đó $\rho = 1{,}2\ \mathrm{kg/m^3}$ là khối lượng riêng của không khí. Đó là khoảng 12 Pa cho mỗi mét, trên tổng khoảng $101\,000\ \mathrm{Pa}$. Nhiều điện thoại có khí áp kế với nhiễu khoảng 1 Pa, nên nó cho độ biến thiên độ cao chính xác đến khoảng 10 cm. Sai số của nó có nhiễu, nhưng nó không tăng theo thời gian như sự trôi ở @eq:drift. Thời tiết cũng làm thay đổi áp suất, nhưng chỉ vài pascal trong mười phút.

Hai cảm biến mạnh ở những việc khác nhau. Gia tốc kế chính xác trong vài giây, và nó cho thấy từng lần khởi động và dừng. Khí áp kế thô ở mỗi thời điểm, nhưng nó vẫn đúng sau nhiều phút. @fig:lift-height-two-ways so sánh chúng cho một chuyến đi thang máy mô phỏng. Ở @lab:lift-height, bạn ghi một chuyến đi thật.

::: figure fig:lift-height-two-ways {fig=m1-01-lift-height-two-ways width=0.85}
Một chuyến đi mô phỏng trong một thang máy đi lên 30 m trong 17 s. Hình trên: gia tốc mà điện thoại ghi được, với độ lệch $0{,}02\ \mathrm{m/s^2}$. Hình dưới: độ cao thật (đường liền), độ cao từ bản ghi được tích phân hai lần (đường nét đứt), trôi dần ra xa, và độ cao từ khí áp kế với nhiễu 10 cm (các điểm), không bị trôi.
:::

::: check chk:sensor-data
1. Một chiếc điện thoại ghi ở 400 Hz. Có bao nhiêu mẫu rơi vào một cú chạm kéo dài 20 ms?
2. Một video 60 khung hình mỗi giây cho vị trí chính xác đến 1 mm. Sai số của vận tốc tính từ các khung hình kề nhau là bao nhiêu?
3. Một cảm biến có độ lệch $0{,}02\ \mathrm{m/s^2}$. Sau 30 s, vận tốc và vị trí tích phân sai bao nhiêu?
4. Các mẫu gia tốc sau các bước 0,50 s là $0$; $1{,}0$ và $2{,}0\ \mathrm{m/s^2}$. Dùng quy tắc hình thang để tìm độ biến thiên của vận tốc trong 1,0 s đó.
:::

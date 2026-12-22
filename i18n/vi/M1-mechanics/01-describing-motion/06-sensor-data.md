---
title: Số liệu từ cảm biến
source: content/M1-mechanics/01-describing-motion/06-sensor-data.md
source_hash: "35f9801a"
translator: agent:m1ch01
reviewed_by: ""
---

Điện thoại của bạn ghi được gia tốc của chính nó, nhưng nó không cho bạn một hàm $a(t)$ để lấy tích phân. Nó cho một danh sách các số, mỗi số ứng với một nhịp đồng hồ của cảm biến, và số nào cũng có sai số. Ứng dụng [phyphox]{.idx} đọc các danh sách này và vẽ chúng thành đồ thị [@staacks2018]. Vậy khi trong tay chỉ có một danh sách, bạn lấy đạo hàm ở @sec:velocity hay tích phân ở @sec:motion-from-acceleration bằng cách nào? Và ở mỗi bước, các sai số gây ra điều gì?

## Lấy mẫu {#sec:sampling}

Cảm biến đo sau những bước thời gian bằng nhau. Bước $\Delta t$ là [khoảng lấy mẫu]{.idx}, và $f = 1/\Delta t$ là **tần số lấy mẫu**. Nhiều điện thoại đọc [gia tốc kế]{.idx} với tần số khoảng \qty{400}{Hz}, nên $\Delta t = \qty{2.5}{ms}$. Video thì chậm hơn: 30 khung hình mỗi giây ứng với $\Delta t = \qty{33}{ms}$, còn quay chậm 240 khung hình mỗi giây thì $\Delta t = \qty{4.2}{ms}$. Vậy bản ghi của cảm biến là danh sách các cặp $(t_k, a_k)$ với $t_k = k\,\Delta t$.

Có cần nhiều mẫu đến thế không? Hãy thả điện thoại xuống một tấm đệm: cú chạm kéo dài khoảng \qty{20}{ms}. Ở \qty{400}{Hz}, cảm biến đọc được 8 mẫu trong thời gian đó và vẽ được hình dạng của đỉnh. Ở \qty{50}{Hz}, nó chỉ đọc được một mẫu, thường ở xa đỉnh. Khi đó bản ghi cho thấy một gợn nhỏ thay cho một đỉnh cao. @fig:sampling-grid vẽ hai trường hợp này. Theo quy tắc, khoảng lấy mẫu phải ngắn hơn vài lần so với thay đổi nhanh nhất mà bạn muốn thấy.

::: figure fig:sampling-grid {fig=m1-01-sampling-grid width=0.85}
Gia tốc của một chiếc điện thoại trong một cú chạm kéo dài \qty{20}{ms} (đường cong xám), đọc ở \qty{400}{Hz} (các điểm tô đặc) và ở \qty{50}{Hz} (các điểm rỗng). Các mẫu nhanh bám theo đỉnh. Các mẫu chậm bỏ lỡ đỉnh, và chúng cho thấy một gợn nhỏ ở sai thời điểm.
:::

## Đạo hàm của số liệu có nhiễu {#sec:derivatives-of-noisy-data}

Từ một danh sách vị trí $x_k$, bạn tính được vận tốc bằng một hiệu. [Sai phân tiến]{.idx} $(x_{k+1} - x_k)/\Delta t$ là hệ số góc của một cát tuyến. Nó cho vận tốc ở giữa bước chứ không phải tại $t_k$, nên khi gia tốc không đổi, nó sai tại $t_k$ một lượng $\tfrac12 a\,\Delta t$. Sai phân trung tâm của @eq:central-difference dùng hai mẫu nằm hai bên, $v_k \approx (x_{k+1} - x_{k-1})/(2\,\Delta t)$. Khi đó mẫu đang xét nằm ở chính giữa, và với gia tốc không đổi, vận tốc tại $t_k$ là chính xác, như @exr:central-difference-exact chỉ ra. Còn gia tốc thì lấy từ sai phân cấp hai, $a_k \approx (x_{k+1} - 2x_k + x_{k-1})/\Delta t^2$.

Sai số của vị trí ảnh hưởng thế nào đến vận tốc? Giả sử các sai số là ngẫu nhiên, có độ lệch chuẩn $\sigma_x$, và độc lập giữa các mẫu. Hiệu của hai vị trí có sai số $\sqrt2\,\sigma_x$, rồi ta chia nó cho $\Delta t$, nên bước càng ngắn thì sai số càng lớn. Với sai phân tiến,
$$ \sigma_v = \frac{\sqrt2\,\sigma_x}{\Delta t}. $$ {#eq:derivative-noise}
Lấy một video 240 khung hình mỗi giây, trong đó bạn xác định vị trí quả bóng chính xác đến \qty{1}{mm}. Các khung hình kề nhau cho vận tốc có sai số $\sqrt2 \times \qty{1}{mm} \times \qty{240}{s^-1} = \qty{0.34}{m/s}$, tức là lớn so với tốc độ của quả bóng, \qty{3}{m/s}. Nếu lấy các bước 10 khung hình, sai số giảm còn \qty{0.034}{m/s}. Sai phân cấp hai còn tệ hơn, vì nó chia cho $\Delta t$ hai lần. Sai số của nó là $\sqrt6\,\sigma_x/\Delta t^2$, tức $\qty{141}{m/s^2}$ với các khung hình kề nhau và $\qty{1.4}{m/s^2}$ với các bước 10 khung hình.

Vậy sao không luôn lấy bước dài? Vì bước dài làm giảm nhiễu, nhưng lại làm tăng sai số của cát tuyến. Bước tốt nhất nằm ở giữa, và một phân tích tốt luôn nói rõ đã dùng bước nào. @fig:numeric-derivative-noise vẽ kết quả của một bước ngắn và một bước dài cho một lần rơi mô phỏng. Dù chọn bước nào, lấy đạo hàm của số liệu đo cũng làm nhiễu lớn lên.

::: figure fig:numeric-derivative-noise {fig=m1-01-numeric-derivative-noise width=0.85}
Vận tốc của một quả bóng rơi lấy từ một video mô phỏng 240 khung hình mỗi giây, với sai số ngẫu nhiên \qty{1}{mm} ở mỗi vị trí. Mỗi hiệu được đặt ở giữa bước của nó. Các hiệu giữa các khung hình kề nhau (các điểm xám) tản mát khoảng $\qty{0.3}{m/s}$. Các hiệu qua 10 khung hình (các điểm đậm) bám theo đường thật $v = -g t$ với sai lệch vài xentimét mỗi giây.
:::

## Quy tắc hình thang {#sec:trapezoid-rule}

Muốn đi ngược từ gia tốc về vận tốc, ta cần tích phân, tức diện tích dưới đồ thị của $a$. Nhưng danh sách chỉ có các điểm, còn đồ thị giữa các điểm thì ta không biết. Phỏng đoán đơn giản nhất là nối mỗi mẫu với mẫu tiếp theo bằng một đoạn thẳng. Phần diện tích dưới đoạn thẳng là một hình thang, nên độ biến thiên của vận tốc trong một bước là
$$ v_{k+1} = v_k + \tfrac12 \left( a_k + a_{k+1} \right) \Delta t. $$ {#eq:trapezoid}
Đây là [quy tắc hình thang]{.idx} (math3:N1, Chương 10). Bắt đầu từ một $v_0$ đã biết và lặp lại bước này, bạn có vận tốc tại mỗi mẫu. Sau đó làm y như vậy với $v$ thay cho $a$ thì có vị trí. @fig:trapezoid-rule vẽ các hình thang. Quy tắc này đúng chính xác khi $a$ là một hàm bậc nhất của $t$, và có sai số nhỏ khi $a$ thay đổi ít trong một bước. Hãy thử với các mẫu $0$; $2{,}0$ và $\qty{3.0}{m/s^2}$ sau các bước \qty{0.25}{s}. Hai hình thang cho $\tfrac12 (0 + 2{,}0) \times 0{,}25 + \tfrac12 (2{,}0 + 3{,}0) \times 0{,}25 = \qty{0.875}{m/s}$.

::: figure fig:trapezoid-rule {fig=m1-01-trapezoid-rule width=0.8}
Quy tắc hình thang. Các mẫu của $a$ (các điểm) được nối bằng các đoạn thẳng, và diện tích dưới mỗi đoạn là một hình thang. Tổng các diện tích đến $t_k$ là độ biến thiên của vận tốc đến $t_k$. Đường cong là gia tốc thật; các khe nhỏ giữa đường cong và các đoạn thẳng là sai số của quy tắc.
:::

Đạo hàm làm nhiễu lớn lên. Tích phân có như vậy không? Không, vì các sai số ngẫu nhiên mang cả hai dấu, nên khi cộng lại chúng triệt tiêu nhau một phần. Nhờ vậy tích phân của một bản ghi có nhiễu trơn hơn nhiều so với chính bản ghi. Nhưng có một loại sai số không triệt tiêu, và mục nhỏ tiếp theo nói về nó.

## Độ lệch không và sự trôi {#sec:offset-and-drift}

Đặt điện thoại lên một mặt bàn nghiêng 0,3 độ. Nó nằm yên, nhưng trục nằm ngang của nó đọc $g \sin 0{,}3^\circ = \qty{0.05}{m/s^2}$. Vậy cảm biến đọc $a + \delta a$ thay cho $a$, với cùng một [độ lệch không]{.idx} nhỏ $\delta a$ ở mọi mẫu. Lấy tích phân thì độ lệch này thành ra bao nhiêu? Nó là hằng số, nên các tích phân ở @sec:constant-acceleration dùng được cho nó. Sau thời gian $t$, vận tốc sai một lượng $\delta a\,t$ còn vị trí sai một lượng
$$ \delta x = \tfrac12\,\delta a\,t^2. $$ {#eq:drift}
Sai số tăng theo bình phương thời gian, và hiện tượng này gọi là **sự trôi**. @ex:drift-ten-seconds tính bằng số cho chiếc điện thoại nằm nghiêng. Sai số \qty{2.6}{m} sau \qty{10}{s} tăng lên \qty{92}{m} sau một phút. @fig:offset-drift vẽ sai số ứng với ba độ lệch.

::: example ex:drift-ten-seconds (Sự trôi của một điện thoại nằm nghiêng)
Một điện thoại nằm trên một mặt bàn nghiêng 0,3 độ. Bạn tích phân hai lần bản ghi của trục nằm ngang của nó trong \qty{10}{s}, và điện thoại không chuyển động. Tích phân cho vận tốc và vị trí bằng bao nhiêu? Độ nghiêng phải nhỏ đến mức nào để sai số của vị trí dưới \qty{1}{cm} sau \qty{10}{s}?

Trục này đọc độ lệch không $\delta a = g \sin 0{,}3^\circ = \const{g} \times 0{,}00524 = \qty{0.051}{m/s^2}$. Sau \qty{10}{s}, vận tốc sai $\delta a\,t = \qty{0.51}{m/s}$, và @eq:drift cho $\delta x = \tfrac12 \times \qty{0.051}{m/s^2} \times (\qty{10}{s})^2 = \qty{2.6}{m}$. Muốn $\delta x < \qty{0.01}{m}$ thì theo @eq:drift phải có $\delta a < 2\,\delta x / t^2 = \qty{2e-4}{m/s^2}$. Đó là độ nghiêng $\delta a / g = 2 \times 10^{-5}$ rad, khoảng 0,001 độ. Không mặt bàn nào phẳng đến vậy, nên bạn phải đo độ lệch không rồi trừ nó đi.
:::

::: figure fig:offset-drift {fig=m1-01-offset-drift interactive=offset-drift width=0.8}
Sai số của vị trí từ một bản ghi được tích phân hai lần, với độ lệch không đổi 0,01; 0,05 và $\qty{0.10}{m/s^2}$ và không có sai số nào khác. Mỗi đường cong là một parabol $\tfrac12\,\delta a\,t^2$. Trong phiên bản động, bạn đặt độ lệch và nhiễu, rồi quan sát quỹ đạo tích phân rời xa quỹ đạo thật.
:::

Vậy điện thoại không thể chỉ dựa vào gia tốc kế mà tự định vị được lâu. Làm thế nào để chống lại sự trôi? Có ba cách thường dùng. Thứ nhất, đo độ lệch khi điện thoại nằm yên trước chuyển động, rồi trừ nó khỏi mỗi mẫu. Thứ hai, dùng những thời điểm bạn biết vật đứng yên, chẳng hạn khi thang máy dừng ở một tầng. Tại đó bạn đặt vận tốc bằng không, và sự trôi lại bắt đầu từ không. Thứ ba, so sánh với một cảm biến thứ hai không bị trôi, như [khí áp kế]{.idx} hay máy thu vệ tinh.

## Cảm biến thứ hai: khí áp kế {#sec:barometer}

Khi đi thang máy lên cao, tai bạn cảm thấy áp suất không khí giảm. Nhiều điện thoại có khí áp kế để đo áp suất này. Gần mặt đất, cứ lên cao thêm một mét thì áp suất giảm $\rho g$, trong đó $\rho = \qty{1.2}{kg/m^3}$ là khối lượng riêng của không khí. Như vậy là khoảng \qty{12}{Pa} cho mỗi mét, trên tổng khoảng $\qty{101000}{Pa}$. Khí áp kế có nhiễu khoảng \qty{1}{Pa}, nên nó cho độ biến thiên độ cao chính xác đến khoảng \qty{10}{cm}. Sai số này không tăng theo thời gian như sự trôi ở @eq:drift. Thời tiết cũng làm áp suất thay đổi, nhưng chỉ vài pascal trong mười phút.

Vậy mỗi cảm biến giỏi một việc. Gia tốc kế chính xác trong vài giây, và cho thấy từng lần khởi động, từng lần dừng. Khí áp kế thì thô ở mỗi thời điểm, nhưng sau nhiều phút vẫn đúng. @fig:lift-height-two-ways so sánh chúng cho một chuyến đi thang máy mô phỏng, còn ở @lab:lift-height, bạn sẽ ghi một chuyến đi thật.

::: figure fig:lift-height-two-ways {fig=m1-01-lift-height-two-ways width=0.85}
Một chuyến đi mô phỏng trong một thang máy đi lên \qty{30}{m} trong \qty{17}{s}. Hình trên: gia tốc mà điện thoại ghi được, với độ lệch $\qty{0.02}{m/s^2}$. Hình dưới: độ cao thật (đường liền), độ cao từ bản ghi được tích phân hai lần (đường nét đứt), trôi dần ra xa, và độ cao từ khí áp kế với nhiễu \qty{10}{cm} (các điểm), không bị trôi.
:::

::: simulation sim:integrate-accel (Một bản ghi được tích phân hai lần) {sim=integrate-accel}
Chương trình `sims/M1/integrate-accel` áp dụng @eq:trapezoid hai lần cho một bản ghi được lấy mẫu. Một độ lệch không đổi cho @eq:drift mà không có sai số của quy tắc: các độ lệch 0,01; 0,05 và $\qty{0.10}{m/s^2}$ cho 0,5; 2,5 và \qty{5.0}{m} sau \qty{10}{s}, như trong @fig:offset-drift. Với thang máy của @fig:lift-height-two-ways, lấy mẫu ở \qty{100}{Hz}, bản ghi không có sai số cho \qty{30.00}{m}, và độ lệch $\qty{0.02}{m/s^2}$ cho \qty{36.25}{m}. Với nhiễu $\qty{0.05}{m/s^2}$ trên mỗi mẫu, hai cách khắc phục đầu tiên ở trên cho lại độ cao. Giá trị trung bình của \qty{2}{s} nằm yên trước chuyến đi cho \qty{28.6}{m}, vì 200 mẫu chỉ xác định độ lệch đến khoảng $0{,}05/\sqrt{200} \approx 0{,}004$, tính bằng $\mathrm{m/s^2}$. Điều kiện thang máy đứng yên ở cuối chuyến đi cho \qty{29.98}{m}. Khi không có độ lệch, nhiễu ở \qty{400}{Hz} chỉ làm vị trí lệch \qty{0.045}{m} sau \qty{10}{s}, so với \qty{2.5}{m} cho một độ lệch cùng độ lớn. Thay đổi tần số lấy mẫu bằng cờ `-rate`, độ lệch bằng `-offset` và nhiễu bằng `-noise`.
:::

::: check chk:sensor-data
1. Một chiếc điện thoại ghi ở \qty{400}{Hz}. Có bao nhiêu mẫu rơi vào một cú chạm kéo dài \qty{20}{ms}?
2. Một video 60 khung hình mỗi giây cho vị trí chính xác đến \qty{1}{mm}. Sai số của vận tốc tính từ các khung hình kề nhau là bao nhiêu?
3. Một cảm biến có độ lệch $\qty{0.02}{m/s^2}$. Sau \qty{30}{s}, vận tốc và vị trí tích phân sai bao nhiêu?
4. Các mẫu gia tốc sau các bước \qty{0.50}{s} là $0$; $1{,}0$ và $\qty{2.0}{m/s^2}$. Dùng quy tắc hình thang để tìm độ biến thiên của vận tốc trong \qty{1.0}{s} đó.
:::

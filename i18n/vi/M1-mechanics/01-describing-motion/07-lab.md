---
title: "Thí nghiệm: thang máy và viên bi rơi"
source: content/M1-mechanics/01-describing-motion/07-lab.md
source_hash: "e145f7cd"
translator: agent:m1ch01
reviewed_by: ""
---

Bây giờ đến lượt bạn đo. Mục này có hai thí nghiệm làm ở nhà. Trong thí nghiệm thứ nhất, bạn mang điện thoại đi thang máy và tìm độ cao của chuyến đi theo hai cách, từ gia tốc kế và từ khí áp kế, bằng các công cụ ở @sec:sensor-data. Trong thí nghiệm thứ hai, bạn dùng âm thanh để đo thời gian rơi từ năm độ cao, rồi tìm $g$ cùng độ bất định của nó, như ở @sec:measuring-g. Mỗi thí nghiệm mất khoảng một giờ, kể cả phần xử lí số liệu. Hãy viết báo cáo của mỗi thí nghiệm theo mẫu ở @sec:measuring-g. Nêu giá trị, độ bất định, một bước kiểm tra quy luật của số liệu, và một phép so sánh với một giá trị độc lập.

::: lab lab:lift-height (Độ cao của một chuyến thang máy) {kind=home kit=phone}
Mục tiêu là tìm độ cao của một chuyến thang máy từ gia tốc và từ áp suất không khí, rồi so sánh hai kết quả với độ cao mà bạn đếm được từ số tầng.

Bạn cần một điện thoại có phyphox, một thang máy đi lên được ít nhất năm tầng, và một thước dây. Phần lớn điện thoại có khí áp kế. Nếu điện thoại của bạn không có, hãy chỉ ghi gia tốc và so sánh với số tầng.

::: safety
Chỉ dùng thang máy đang hoạt động bình thường, trong tòa nhà mà bạn được phép đi. Không giữ cửa thang máy và không chạm vào nút báo động hay nút dừng. Đặt điện thoại trên sàn, xa cửa, và giữ tay tránh xa khe hở ở cửa. Hãy nhường người khác dùng thang máy trước.
:::

Trước hết, hãy tìm hiểu cảm biến đọc cái gì, vì điều đó không giống như tên gọi của nó. Đặt điện thoại nằm phẳng trên bàn, màn hình hướng lên, và mở thí nghiệm "Acceleration with g" của phyphox. Trục $z$ hướng ra khỏi màn hình. Số đọc vào khoảng $\qty{9.8}{m/s^2}$, vậy mà điện thoại không hề chuyển động. Bây giờ hãy cầm hờ điện thoại phía trên một chiếc gối và thả cho nó rơi \qty{20}{cm}. Trong lúc rơi, số đọc gần bằng không, vậy mà điện thoại lại đang có gia tốc. Như vậy gia tốc kế không đo gia tốc. Nó đo lực đẩy của mặt bàn hay của tay bạn lên điện thoại, chia cho khối lượng của điện thoại, và Chương 4 sẽ giải thích vì sao. Với điện thoại nằm phẳng trên một sàn chuyển động lên xuống, số đọc là $R = g + a$, trong đó $a$ là gia tốc hướng lên của sàn. Vậy $a = R - R_0$, với $R_0$ là số đọc khi đứng yên. Phép trừ này cũng loại bỏ độ lệch của cảm biến.

Hãy làm theo các bước sau:

1. Mở thí nghiệm "Elevator" của phyphox. Nó ghi gia tốc theo trục $z$ và áp suất không khí. Một số phiên bản hiển thị gia tốc không có $g$, khi đó $R_0$ gần bằng không thay vì $\qty{9.8}{m/s^2}$. Cách xử lí vẫn như vậy, vì bạn trừ đi $R_0$.
2. Trong thang máy, đặt điện thoại nằm phẳng trên sàn, màn hình hướng lên, xa cửa. Bắt đầu ghi và đứng yên.
3. Chờ \qty{5}{s} khi cửa đã đóng. Sau đó bấm nút của một tầng cao hơn ít nhất năm tầng. Chờ \qty{5}{s} sau khi thang dừng rồi dừng ghi.
4. Làm lại với chuyến đi xuống, và làm mỗi chuyến hai lần.
5. Đếm số tầng của chuyến đi. Ở cầu thang bộ, đo chiều cao của một bậc và đếm số bậc của một tầng.
6. Xuất số liệu của mỗi chuyến thành một tệp CSV sang máy tính.

@fig:lab-lift-reading vẽ một bản ghi mô phỏng của chuyến đi lên \qty{24}{m}, tính từ một mô hình của thang máy chứ không phải đo được. Số đọc lớn hơn $R_0$ khi thang tăng tốc và nhỏ hơn $R_0$ khi thang giảm tốc. Lấy $R_0$ là giá trị trung bình của \qty{3}{s} đầu. Sau đó tìm $v(t)$ từ $a = R - R_0$ bằng quy tắc hình thang của @eq:trapezoid, bắt đầu từ $v = 0$. Trong bảng tính, đây là một cột mới: viết @eq:trapezoid một lần ở hàng thứ hai của cột rồi kéo xuống hết các hàng. Cuối chuyến đi thang máy đứng yên, nên $v$ phải trở lại bằng không. Nhưng giá trị $v_\text{end}$ của bạn lại khác không, vì $R_0$ không chính xác tuyệt đối. Hãy coi sai số này là do một độ lệch không đổi $\delta a = v_\text{end}/T$, với $T$ là thời gian của bản ghi, và trừ $\delta a\,t$ khỏi mỗi giá trị $v$. Sau đó lấy tích phân $v$ để có độ cao. Với khí áp kế, dùng quy tắc ở @sec:barometer: áp suất giảm \qty{1}{hPa} ứng với độ cao tăng $1/(\rho g) \times \qty{100}{Pa} = \qty{8.5}{m}$.

::: figure fig:lab-lift-reading {fig=m1-01-lab-lift-reading width=0.85}
Bản ghi mô phỏng của một chuyến đi lên \qty{24}{m}. Trên: số đọc của gia tốc kế theo trục $z$. Khi đứng yên nó là $R_0 = \qty{9.83}{m/s^2}$ (đứt nét). Nó lớn hơn $R_0$ một lượng $\qty{1.0}{m/s^2}$ trong \qty{1.5}{s} khi thang tăng tốc, và nhỏ hơn $R_0$ một lượng $\qty{1.0}{m/s^2}$ khi thang giảm tốc. Dưới: áp suất, giảm \qty{2.83}{hPa} trong chuyến đi.
:::

Hãy ghi mỗi độ cao cùng độ bất định của nó, và trả lời các câu hỏi sau. Gia tốc kế và khí áp kế có khớp nhau trong phạm vi độ bất định không? Giá trị $v_\text{end}$ của bạn trước khi hiệu chỉnh là bao nhiêu, và nó cho độ lệch $\delta a$ bằng bao nhiêu? Nếu không hiệu chỉnh, độ cao sẽ sai bao nhiêu sau chuyến đi, theo @eq:drift? Tốc độ lớn nhất của thang máy là bao nhiêu? Ở chuyến đi xuống, phần nào của bản ghi lớn hơn $R_0$, và vì sao?
:::

::: lab lab:free-fall-g (Đo g từ âm thanh của một lần rơi) {kind=home kit=phone}
Mục tiêu là đo $g$ với sai số khoảng 1 phần trăm, cùng độ bất định của nó, và so sánh với giá trị tại nơi bạn ở.

Bạn cần một điện thoại có phyphox, một viên bi thép hoặc bi thủy tinh, một cây thước, một thước dây, một tấm ván gỗ để bi rơi xuống, và vài cuốn sách.

::: safety
Chỉ thả bi xuống tấm ván trên sàn, và dọn trống sàn xung quanh. Không trèo lên ghế hay lên bàn để thả từ chỗ cao: hãy dùng một cái kệ hay một mặt bếp mà bạn với tới được khi đứng trên sàn. Nhặt bi lên sau mỗi lần thả để không ai giẫm phải, và để bi xa tầm tay trẻ nhỏ.
:::

Thí nghiệm "Acoustic stopwatch" (đồng hồ bấm giờ bằng âm thanh) của phyphox bắt đầu đếm giờ ở âm thanh lớn đầu tiên và dừng ở âm thanh lớn tiếp theo. Đặt ngưỡng cao hơn tiếng ồn trong phòng và thấp hơn tiếng của một cú đánh. Đặt thời gian trễ tối thiểu là \qty{0.1}{s}, để tiếng vọng của âm thanh đầu không làm đồng hồ dừng. Thử bằng hai tiếng vỗ tay.

Hãy làm theo các bước sau:

1. Chọn năm độ cao trong khoảng từ \qty{0.4}{m} đến \qty{1.5}{m}, ví dụ một cái bàn, một mặt bếp, một cái kệ, và một cái hộp đặt dưới đường rơi cho các lần rơi ngắn.
2. Làm cơ cấu thả như @fig:lab-fall-setup. Đặt thước nằm phẳng, thò ra ngoài mép \qty{5}{cm}, và dùng một ngón tay giữ thước trên bàn, gần mép bàn. Ngón tay là điểm tựa, nên một cú đánh ngang làm đầu tự do xoay ra khỏi chỗ dưới viên bi. Đặt viên bi ở đầu tự do; một vòng băng dính nhỏ giữ cho bi không lăn.
3. Đặt tấm ván dưới viên bi. Đo $H$ từ đáy viên bi đến tấm ván, chính xác đến \qty{2}{mm}.
4. Đặt điện thoại trên một chồng sách cạnh đường rơi, ở khoảng nửa $H$ và cách đường rơi dưới \qty{0.5}{m}.
5. Dùng tay kia đánh nhanh và mạnh vào đầu tự do của thước theo phương ngang. Tiếng cách của cú đánh làm đồng hồ chạy, và tiếng bi chạm ván làm đồng hồ dừng. Ghi lại $t$.
6. Thả năm lần ở mỗi độ cao. Thả lại nếu bi chạm vào thước hoặc tấm ván bị trượt.

::: figure fig:lab-fall-setup {fig=m1-01-lab-fall-setup width=0.7}
Cách bố trí thí nghiệm rơi tự do. Một cây thước nằm trên bàn và thò ra ngoài mép bàn, viên bi đặt ở đầu thước. Một cú đánh nhanh đẩy thước ra khỏi chỗ dưới viên bi, và viên bi rơi một độ cao $H$ xuống một tấm ván. Điện thoại đặt cạnh đường rơi, ở khoảng nửa độ cao, để hai âm thanh đi cùng một quãng đường đến nó.
:::

Vì sao lại đặt ở nửa độ cao? Âm thanh truyền với tốc độ khoảng $\qty{343}{m/s}$, nên nó cần thời gian để đến điện thoại. Nếu điện thoại nằm trên sàn, tiếng cách đến chậm hơn tiếng chạm ván một khoảng $H/(\qty{343}{m/s})$. Do đó mỗi $t$ ngắn đi \qty{2.9}{ms} cho mỗi mét của $H$. Với $H = \qty{1}{m}$, điều này làm $g$ lớn hơn khoảng 1,3 phần trăm. Còn ở nửa độ cao, hai âm thanh đi gần cùng một quãng đường, nên hai độ trễ triệt tiêu nhau. @fig:lab-sound-record vẽ âm thanh của một lần thả từ độ cao \qty{1.00}{m}, tính ra chứ không phải ghi được. @exr:phone-on-the-floor cho thấy sai số này ảnh hưởng thế nào đến một bộ số liệu.

::: figure fig:lab-sound-record {fig=m1-01-lab-sound-record width=0.8}
Âm thanh mà micrô nghe được trong một lần thả từ \qty{1.00}{m}, mô phỏng. Cú đánh vào thước và lúc bi chạm ván tạo ra hai đợt âm ngắn và to. Đồng hồ bắt đầu chạy khi âm thanh lần đầu vượt ngưỡng (đứt nét) và dừng ở đợt âm tiếp theo, \qty{0.452}{s} sau đó.
:::

Vẫn còn một sai số, và nó như nhau ở mọi lần thả. Thước cần vài mili giây để rời khỏi viên bi, trong khi đồng hồ đã chạy ngay từ tiếng cách. Gọi sai số này của thời gian là $\tau$. Khi đó $H = \tfrac12 g (t - \tau)^2$, nên
$$ t = \sqrt{\frac{2}{g}}\,\sqrt{H} + \tau. $$
Vậy thời gian trung bình $t$ là một đường thẳng theo $\sqrt{H}$, có hệ số góc $\beta = \sqrt{2/g}$ và tung độ gốc $\tau$. Sai số $\tau$ làm đường thẳng dịch đi nhưng không làm đổi hệ số góc, mà muốn tìm $g$ thì bạn chỉ cần hệ số góc. Hãy vẽ $t$ trung bình của mỗi độ cao theo $\sqrt{H}$, và lấy độ bất định chuẩn của mỗi giá trị trung bình làm thanh sai số. Đó là độ lệch chuẩn của năm thời gian chia cho $\sqrt 5$. Khớp một đường thẳng bằng bất kì công cụ bình phương tối thiểu nào cho được hệ số góc và độ bất định của nó, ví dụ LINEST trong bảng tính, rồi tìm $g = 2/\beta^2$. Hệ số góc được bình phương, nên $\delta g / g = 2\,\delta\beta / \beta$. Sau đó khớp $H$ theo $t^2$ như ở @sec:measuring-g, và so sánh hai giá trị của $g$.

Để có giá trị tại nơi bạn ở, hãy dùng công thức của @moritz2000. Tại vĩ độ $\varphi$ và độ cao $h$ tính bằng mét, công thức cho $g = 9{,}780327\,(1 + 0{,}0053024 \sin^2\varphi - 0{,}0000058 \sin^2 2\varphi) - 3{,}086 \times 10^{-6}\,h$ tính bằng $\mathrm{m/s^2}$. Ở Hà Nội, tại vĩ độ 21,0 độ và độ cao \qty{15}{m}, công thức cho $\qty{9.787}{m/s^2}$. Ở đó một lần rơi từ \qty{1.00}{m} kéo dài \qty{0.452}{s}.

Hãy ghi giá trị $g$ của bạn cùng độ bất định, và trả lời các câu hỏi sau. Giá trị đó có khớp với giá trị tại chỗ không? $\tau$ của bạn có dương và cỡ vài mili giây không? Phần dư của phép khớp trông có ngẫu nhiên không, hay tăng dần theo $H$? Độ cao nào cho năm thời gian phân tán nhiều nhất, và vì sao?
:::

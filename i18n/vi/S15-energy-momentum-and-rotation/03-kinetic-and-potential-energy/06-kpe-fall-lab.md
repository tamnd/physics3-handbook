---
title: "Thực hành: quả bóng rơi trong video"
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/06-kpe-fall-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

@sec:kpe-bar-charts đã vẽ các cột của quả bóng rơi và giữ tổng của chúng không đổi, khi không có lực cản. Quả bóng thật, có không khí xung quanh, có như vậy không? Trong bài thực hành này, bạn quay video quả bóng quần vợt rơi \qty{2}{m}. Rồi bạn đánh dấu độ cao của quả bóng trong mỗi khung hình bằng Tracker, như ở Tập S14 (@sec:vel-tracker-lab). Sau đó bảng tính cho $K$, $U_g$ và tổng của chúng ở mỗi thời điểm.

## Bài thực hành

::: lab lab:kpe-fall (Quả bóng rơi trong video) {kind=home kit=phone}
*Mục tiêu.* Quay video quả bóng quần vợt rơi từ trạng thái đứng yên qua khoảng \qty{2}{m}. Tìm động năng và thế năng trọng trường của quả bóng ở các thời điểm cách nhau \qty{0.05}{s}. Kiểm tra xem tổng của chúng có giữ nguyên trong phạm vi độ bất định không.

*Dụng cụ.* Quả bóng quần vợt và cân nhà bếp. Điện thoại quay được 60 hoặc 240 khung hình mỗi giây, đặt trên chồng sách hoặc giá ba chân nhỏ. Thước mét, thước dây, băng dính giấy và tấm đệm dày. Máy tính có Tracker và bảng tính. Người phụ giúp với tay tới được \qty{2.0}{m} khi đứng trên sàn.

*Lắp đặt.* @fig:kpe-lab-setup vẽ cách lắp đặt. Dựng thước mét thẳng đứng trên sàn, sát tường, và dán cố định. Dùng thước dây để dán một vạch băng dính trên tường, cao \qty{2.00}{m} so với sàn. Đặt tấm đệm trên sàn ngay dưới vạch. Đặt điện thoại cách tường khoảng \qty{3}{m}, cao khoảng \qty{1}{m} so với sàn, nhìn vuông góc với tường. Kiểm tra trên màn hình rằng cả sàn và vạch đều nằm trong khung hình.

::: figure fig:kpe-lab-setup {fig=s15-03-lab-setup width=0.9}
Cách lắp đặt bài thực hành, nhìn từ bên cạnh (không theo tỉ lệ). Thước mét dựng trên sàn sát tường, bên dưới vạch băng dính cao \qty{2.00}{m}. Bàn tay giữ quả bóng ngang vạch, và quả bóng rơi xuống tấm đệm. Điện thoại trên chồng sách quay lần thả từ chỗ cách khoảng \qty{3}{m}.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi dự đoán của bạn. Tổng $K + U_g$ sẽ giữ nguyên trong khi rơi, tăng lên hay giảm xuống?
2. Cân quả bóng bằng cân nhà bếp, và ghi khối lượng $m$ tính bằng kilôgam.
3. Bắt đầu quay khi người phụ giúp giữ quả bóng trước thước vài xentimét, tâm quả bóng ngang vạch băng dính. Người phụ giúp thả tay mà không đẩy, và bạn quay ba lần thả.
4. Mở video tốt nhất trong Tracker. Kiểm tra rằng Tracker dùng đúng tốc độ khung hình thật, vì điện thoại có thể lưu video quay chậm ở tốc độ thấp hơn. Đặt bước nhảy để Tracker hiện một khung hình sau mỗi \qty{0.05}{s}. Ở 60 khung hình mỗi giây, đó là cứ ba khung hình một lần; ở 240, cứ mười hai khung hình một lần.
5. Đặt tỉ lệ bằng thước hiệu chuẩn của Tracker dọc theo thước mét, với độ dài \qty{1.000}{m}. Đặt gốc tọa độ ở sàn, với trục $y$ hướng lên dọc theo thước.
6. Tạo vệt chất điểm (point mass), và lấy khung hình đầu tiên mà quả bóng chuyển động làm thời điểm không. Trong mỗi khung hình được hiện, giữ phím Shift và bấm chuột vào tâm quả bóng. Dừng ở khung hình cuối cùng trước khi quả bóng chạm đệm. Cho mỗi độ cao độ bất định \qty{5}{mm}.
7. Chép các thời điểm và độ cao $h$ vào bảng tính. Với mỗi hàng, trừ hàng đầu và hàng cuối, tìm tốc độ $v$ từ hàng ngay trên và hàng ngay dưới, $v = (h_\text{above} - h_\text{below}) / \qty{0.10}{s}$.
8. Với mỗi hàng như vậy, tìm $K = \tfrac12 m v^2$, $U_g = m\,\const{g}\,h$ với mức không ở sàn, và tổng của chúng. Vẽ cả ba đại lượng theo thời gian.

::: safety
Chỉ thả quả bóng ở độ cao khi đứng trên sàn: không ai đứng lên ghế, bàn hay ghế đẩu để với tới vạch. Nếu người phụ giúp không với tới \qty{2.0}{m} khi đứng trên sàn, hãy dùng vạch thấp hơn. Giữ đầu và chân của mọi người ra khỏi chỗ ngay dưới đường rơi. Thả quả bóng xuống tấm đệm để quả bóng không nảy đi xa. Giữ dây cáp của điện thoại và máy tính khỏi sàn gần chỗ thả.
:::
:::

Bước 7 tìm tốc độ từ hai điểm đánh dấu cách nhau \qty{0.10}{s}, cho vận tốc trung bình trong khoảng thời gian đó. Với gia tốc không đổi, vận tốc thay đổi đều. Vậy vận tốc trung bình trong một khoảng thời gian bằng trung bình của vận tốc ở hai đầu khoảng (@eq:acc-x-mean). Giá trị trung bình đó là vận tốc ở thời điểm giữa. Vậy tốc độ của mỗi hàng là tốc độ ở thời điểm của hàng đó.

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính đã tạo ra chúng để cho thấy bài thực hành loại này cho kết quả gì. Máy lấy quả bóng quần vợt \qty{57.6}{g}, bán kính \qty{3.35}{cm}, thả từ trạng thái đứng yên với tâm cao \qty{2.000}{m} so với sàn. Máy dùng $g = \const{g}$ và lực cản của không khí như ở Tập S14 (@sec:drg-raindrops). Máy cộng độ phân tán khoảng \qty{3}{mm} vào mỗi độ cao, rồi làm tròn các độ cao tới \qty{1}{mm}. Số đọc của chính bạn sẽ khác.

Ở 60 khung hình mỗi giây, đánh dấu cứ ba khung hình một lần cho 13 độ cao từ $t = 0$ tới \qty{0.60}{s}. Điểm đánh dấu đầu tiên chỉ \qty{1.997}{m}, nên $U_g = \qty{1.128}{J}$ lúc thả. Điểm cuối cùng, ở \qty{0.60}{s}, chỉ \qty{0.246}{m}, ngay trước khi quả bóng chạm đệm. Bảng cho mười một hàng có tốc độ, và mỗi tổng trong bảng cộng hai giá trị đã làm tròn bên cạnh nó.

| $t$ (s) | $h$ (m) | $v$ (m/s) | $K$ (J) | $U_g$ (J) | $K + U_g$ (J) |
| --- | --- | --- | --- | --- | --- |
| 0,05 | 1,989 | 0,42 | 0,005 | 1,124 | 1,129 |
| 0,10 | 1,955 | 0,99 | 0,028 | 1,105 | 1,133 |
| 0,15 | 1,890 | 1,49 | 0,064 | 1,068 | 1,132 |
| 0,20 | 1,806 | 1,95 | 0,110 | 1,020 | 1,130 |
| 0,25 | 1,695 | 2,46 | 0,174 | 0,958 | 1,132 |
| 0,30 | 1,560 | 2,89 | 0,241 | 0,881 | 1,122 |
| 0,35 | 1,406 | 3,41 | 0,335 | 0,794 | 1,129 |
| 0,40 | 1,219 | 3,93 | 0,445 | 0,689 | 1,134 |
| 0,45 | 1,013 | 4,34 | 0,542 | 0,572 | 1,114 |
| 0,50 | 0,785 | 4,82 | 0,669 | 0,444 | 1,113 |
| 0,55 | 0,531 | 5,39 | 0,837 | 0,300 | 1,137 |

@fig:kpe-lab-plot vẽ ba năng lượng theo thời gian. Khi quả bóng nhanh dần, động năng tăng ngày càng nhanh, và $U_g$ giảm ngày càng nhanh. Tổng của chúng nằm giữa \qty{1.113}{J} và \qty{1.137}{J}, gần với \qty{1.128}{J} lúc thả.

::: figure fig:kpe-lab-plot {fig=s15-03-lab-plot width=1}
Năng lượng của quả bóng quần vợt rơi theo thời gian (số đọc mô phỏng). Chấm tròn: $K$, tăng dần, và $U_g$, giảm dần. Ô vuông: tổng của chúng, kèm thanh sai số. Đường nét đứt đánh dấu $U_g$ lúc thả, \qty{1.128}{J}. Mọi thanh sai số đều chạm tới đường nét đứt.
:::

::: example ex:kpe-lab (Một hàng của bảng tính)
Kiểm tra hàng ở $t = \qty{0.40}{s}$, và tìm độ bất định của tổng ở hàng đó.

Dữ kiện: $m = \qty{0.0576}{kg}$; $h = \qty{1.406}{m}$ ở \qty{0.35}{s}, \qty{1.219}{m} ở \qty{0.40}{s} và \qty{1.013}{m} ở \qty{0.45}{s}; mỗi độ cao $\pm\qty{5}{mm}$.

Ước lượng: quả bóng đã rơi khoảng \qty{0.8}{m} trong \qty{2}{m}, nên $K$ phải vào khoảng 0,4 của \qty{1.13}{J}, gần \qty{0.45}{J}.

*Tốc độ.* $v = (\qty{1.406}{m} - \qty{1.013}{m}) / \qty{0.10}{s} = \qty{3.93}{m/s}$.

*Các năng lượng.* $K = \tfrac12 \times \qty{0.0576}{kg} \times (\qty{3.93}{m/s})^2 = \qty{0.445}{J}$, và $U_g = \qty{0.0576}{kg} \times \const{g} \times \qty{1.219}{m} = \qty{0.689}{J}$. Tổng là \qty{1.134}{J}.

*Độ bất định.* Mỗi độ cao có thể lệch \qty{5}{mm}, nên hiệu hai độ cao có thể lệch tới khoảng $\sqrt2 \times \qty{5}{mm} = \qty{7.1}{mm}$. Trên \qty{0.10}{s}, điều đó cho $\pm\qty{0.071}{m/s}$ ở $v$. Thay đổi nhỏ $\delta v$ làm $K$ thay đổi khoảng $m v\,\delta v = \qty{0.016}{J}$. Sai lệch \qty{5}{mm} ở $h$ làm $U_g$ thay đổi $m g \times \qty{0.005}{m} = \qty{0.003}{J}$. Vậy tổng là $\qty{1.134}{J} \pm \qty{0.019}{J}$.

Đơn vị: kilôgam nhân mét bình phương trên giây bình phương cho jun.

Kiểm tra: tổng chênh lệch \qty{0.006}{J} so với \qty{1.128}{J} lúc thả, nằm gọn trong độ bất định. Phần lớn độ bất định đến từ tốc độ. Tốc độ tìm từ hai độ cao gấp đôi sai số của chúng, rồi chia cho một khoảng thời gian ngắn.
:::

## Bài thực hành cho thấy điều gì

Trong phạm vi độ bất định, tổng $K + U_g$ giữ nguyên trong khi rơi, đúng như các biểu đồ cột năng lượng ở @sec:kpe-bar-charts đã nói. Động năng mà quả bóng nhận được khớp với thế năng trọng trường mà nó mất đi, ở từng điểm đánh dấu. Độ bất định của tổng tăng khi quả bóng nhanh dần, từ khoảng \qty{0.005}{J} tới khoảng \qty{0.025}{J}.

Lực cản của không khí tác dụng lên quả bóng suốt đường rơi, và lấy bớt năng lượng khỏi tổng. Ảnh hưởng của nó lớn tới mức nào? Lực cản lên quả bóng vào khoảng $b v^2$, với $b \approx \qty{0.30}{kg/m^3}$ nhân tiết diện của quả bóng (@sec:drg-raindrops). Với quả bóng quần vợt, $b = \qty{0.00106}{kg/m}$. Ở \qty{6}{m/s}, lực cản khoảng \qty{0.04}{N}, bằng khoảng 7 phần trăm trọng lượng \qty{0.565}{N}. Tới tốc độ cuối cùng, ở \qty{0.55}{s}, lực cản đã lấy khoảng \qty{0.02}{J} khỏi tổng. Lượng đó cỡ độ bất định ở đó, nên bài thực hành này không thấy được ảnh hưởng của lực cản. Chương 4 theo dõi phần năng lượng mà lực cản lấy đi.

Tốc độ khung hình quan trọng theo hai cách. Ở 60 khung hình mỗi giây, gần cuối đường rơi quả bóng đi gần \qty{10}{cm} giữa hai khung hình. Vì vậy ảnh bị nhòe và khó bấm chuột. Ở 240 khung hình mỗi giây, quả bóng đi khoảng \qty{2.4}{cm}, và hình rõ nét hơn. Dù vậy, hãy giữ khoảng thời gian giữa các điểm đánh dấu là \qty{0.05}{s}. Các điểm đánh dấu gần nhau hơn về thời gian cho sai số tốc độ lớn hơn. Lí do là cùng sai số độ cao khi đó bị chia cho khoảng thời gian ngắn hơn.

Ba hiệu ứng có thể làm mọi số đọc thay đổi theo cùng một kiểu. Chúng là sai số hệ thống.

- Quả bóng rơi gần điện thoại hơn thước thì trông lớn hơn, và các độ cao của nó ra quá lớn. Sai số tỉ lệ làm $K$ thay đổi nhiều hơn $U_g$, vì $K$ tỉ lệ với bình phương độ dài. Khi đó tổng trôi dần lên hay xuống theo thời gian.
- Tốc độ khung hình sai làm mọi tốc độ sai theo cùng một thừa số, và tổng trôi dần theo cùng kiểu đó.
- Khối lượng sai làm $K$ và $U_g$ thay đổi theo cùng một thừa số. Vậy nó dời tổng lên hay xuống, nhưng không thể làm tổng trôi dần.

::: check chk:kpe-fall-lab
1. Vì sao tốc độ tìm từ các điểm đánh dấu ở \qty{0.35}{s} và \qty{0.45}{s} là tốc độ ở \qty{0.40}{s}?
2. Dùng bảng để kiểm tra hàng ở $t = \qty{0.20}{s}$: tìm $v$ từ các độ cao ở 0,15 và \qty{0.25}{s}, rồi tìm $K$ và $U_g$.
3. Cân nhà bếp chỉ cao hơn giá trị thật \qty{2}{g}. Tổng có còn giữ nguyên trong khi rơi không? Nêu lí do.
4. Vì sao độ bất định của tổng tăng khi quả bóng rơi?
5. Vì sao bài thực hành này không cho thấy được ảnh hưởng của lực cản lên quả bóng quần vợt?
:::

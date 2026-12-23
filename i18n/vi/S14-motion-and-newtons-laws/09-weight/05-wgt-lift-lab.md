---
title: "Thực hành: điện thoại trong thang máy"
source: content/S14-motion-and-newtons-laws/09-weight/05-wgt-lift-lab.md
source_hash: "a0568b28"
translator: agent
reviewed_by: ""
---

Ở @sec:wgt-lifts, @eq:wgt-lift cho số chỉ của cân trong thang máy ở từng giai đoạn của chuyến đi. Bài thực hành này đo gia tốc của thang máy thật bằng điện thoại đặt trên sàn. Từ gia tốc, bài tìm số chỉ của cân dưới chân bạn ở từng giai đoạn. Điện thoại còn có khí áp kế, dụng cụ đo áp suất không khí. Áp suất không khí giảm khi điện thoại đi lên, nên điện thoại cũng tìm được thang máy đã lên cao bao nhiêu. Bạn kiểm tra độ cao này với độ cao các tầng của tòa nhà.

Vì sao áp suất giảm? Mỗi mét vuông sàn chịu trọng lượng của không khí bên trên nó. Áp suất là lực này trên mỗi mét vuông, tính bằng pascal ($\qty{1}{Pa} = \qty{1}{N/m^2}$). Đi lên một mét, và lớp không khí dày một mét giờ nằm bên dưới bạn, không còn ở bên trên. Trong phòng khoảng 20 °C, không khí có khối lượng riêng khoảng $\rho = \qty{1.20}{kg/m^3}$. Vậy trên mỗi mét vuông, lớp này có khối lượng \qty{1.20}{kg} và trọng lượng $\rho g \times \qty{1}{m} = \qty{11.77}{N}$. Cứ lên cao mỗi mét, áp suất giảm \qty{11.77}{Pa}.

## Bài thực hành

::: lab lab:wgt-phone-lift (Điện thoại trên sàn thang máy) {kind=home kit=phone}
*Mục tiêu.* Ghi gia tốc của thang máy và áp suất không khí trong khi thang máy đi lên vài tầng. Tìm trọng lượng biểu kiến của người \qty{60}{kg} ở từng giai đoạn của chuyến đi. Sau đó tìm độ cao của chuyến đi từ áp suất, và kiểm tra với độ cao các tầng.

*Dụng cụ.* Điện thoại có ứng dụng miễn phí phyphox [@staacks2018] và có khí áp kế bên trong. Nhiều điện thoại có khí áp kế: danh sách cảm biến của phyphox cho biết máy của bạn có hay không. Thang máy trong tòa nhà có ít nhất bốn tầng phía trên tầng trệt. Một người bạn đi cùng. Thước dây. Sổ và bút.

*Lắp đặt.* @fig:wgt-lab-setup vẽ cách lắp đặt. Trong phyphox, mở thí nghiệm "Elevator" [@phyphox-elevator]. Thí nghiệm này ghi gia tốc dọc theo trục $z$ của điện thoại, 25 lần mỗi giây, đã trừ đi lực hút của Trái Đất. Trục $z$ hướng ra khỏi màn hình. Thí nghiệm cũng ghi áp suất không khí, lấy trung bình trên mỗi giây. Đặt điện thoại nằm phẳng trên sàn thang máy, màn hình hướng lên, để trục $z$ hướng lên. Khi đó số đọc dương là gia tốc hướng lên.

::: figure fig:wgt-lab-setup {fig=s14-09-lab-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). (a) Thang máy đi lên năm tầng; đường viền nét đứt đánh dấu chỗ nó dừng. Điện thoại nằm trên sàn thang máy. (b) Điện thoại nằm phẳng, màn hình hướng lên, nên trục $z$ của nó hướng lên.
:::

*Các bước.*

1. Trước khi đi, hãy ghi dự đoán của bạn. Trong chuyến đi lên, ở giai đoạn nào điện thoại đọc được gia tốc hướng lên, và ở giai đoạn nào hướng xuống? Ở mỗi giai đoạn, cân dưới chân bạn chỉ nhiều hơn hay ít hơn trọng lượng?
2. Đo chiều cao một tầng. Đếm số bậc cầu thang từ tầng này lên tầng kế tiếp, và đo chiều cao một bậc. Nhân hai số với nhau.
3. Cùng người bạn bước vào thang máy ở tầng trệt. Đặt điện thoại nằm phẳng trên sàn, màn hình hướng lên, ở góc xa chân bạn. Bắt đầu ghi, và đứng yên khoảng \qty{3}{s}.
4. Bấm nút lên tầng cao hơn ít nhất bốn tầng. Đứng yên trong suốt chuyến đi, và không chạm vào điện thoại.
5. Khi thang máy dừng ở tầng trên, đứng yên thêm khoảng \qty{5}{s}, rồi dừng ghi. Đi xuống theo cùng cách đó, rồi đi lên thêm một lần nữa.
6. Xuất số liệu ra bảng tính. Trên đồ thị gia tốc, tìm các giai đoạn: đứng yên, nhanh dần, đều, chậm dần và lại đứng yên. Tìm trung bình các số đọc ở phần phẳng của từng giai đoạn.
7. Trung bình khi đứng yên trước lúc xuất phát là độ lệch không của cảm biến. Trừ nó khỏi mỗi trung bình. Rồi dùng @eq:wgt-lift để tìm số chỉ của cân dưới chân người \qty{60}{kg} ở từng giai đoạn.
8. Tìm tốc độ đều của thang máy. Nó là diện tích dưới cái bướu của giai đoạn nhanh dần (@sec:snd-changing-force). Diện tích này xấp xỉ chiều cao của bướu nhân với bề rộng của nó ở nửa chiều cao.
9. Tìm trung bình của ba số đọc áp suất đầu tiên và của ba số đọc cuối cùng. Chia hiệu của chúng cho $\rho g = \qty{11.77}{Pa/m}$ để được độ cao của chuyến đi. So sánh với số tầng nhân với chiều cao một tầng.

::: safety
Đi thang máy theo cách bình thường, và luôn đi cùng người khác. Không nhảy, không chặn cửa và không bấm nút khẩn cấp. Nếu thang máy dừng giữa hai tầng, hãy bình tĩnh, bấm nút báo động và chờ người tới giúp. Chọn lúc vắng người, và nhường cho người khác ra vào.
:::
:::

Hãy viết dự đoán trước, trước mọi chuyến đi. Có những lớp mà học sinh viết dự đoán trước khi xem các thí nghiệm ngắn về lực và chuyển động. Ở đó các em học được nhiều hơn so với giờ giảng thông thường [@sokoloff1997].

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính tạo ra chúng để cho thấy một bài thực hành loại này cho kết quả ra sao. Máy lấy một chuyến đi giả định, lên năm tầng, mỗi tầng \qty{3.2}{m}, tổng cộng \qty{16.0}{m}. Thang máy nhanh dần trơn tru tới tốc độ đều, chuyển động đều, rồi chậm dần trơn tru tới khi dừng. Máy cộng vào mỗi số đọc gia tốc độ lệch không \qty{0.03}{m/s^2} và độ phân tán khoảng \qty{0.05}{m/s^2}. Máy cộng vào mỗi số đọc áp suất độ phân tán khoảng \qty{1}{Pa}. Số đọc của chính bạn sẽ khác.

@fig:wgt-lab-accel vẽ 500 số đọc gia tốc trong \qty{20}{s}. Thang máy đứng yên \qty{3}{s}, sau đó các số đọc tăng trơn tru lên một đỉnh phẳng rồi giảm về gần không. Trong khoảng \qty{7}{s}, chúng ở gần không trong khi thang máy chuyển động đều. Rồi chúng giảm xuống một đáy phẳng, và trở về gần không khi thang máy dừng. Các bậc của chuyến đi giả định ở @fig:wgt-lift-ride ở đây có cạnh bo tròn.

::: figure fig:wgt-lab-accel {fig=s14-09-lab-accel width=1}
Gia tốc của thang máy đo bằng điện thoại, trong chuyến đi lên năm tầng (số đọc mô phỏng). Đường mảnh nối các số đọc. Mỗi đoạn thẳng đậm đánh dấu trung bình các số đọc trong một giai đoạn. Hãy so sánh các trung bình khi đứng yên với số không.
:::

Bảng cho trung bình của từng giai đoạn. Đỉnh phẳng và đáy phẳng mỗi phần có 30 số đọc, còn phần đều có 166 số đọc. Trung bình khi đứng yên, \qty{0.02}{m/s^2}, là độ lệch không của cảm biến, nên nó được trừ khỏi mỗi trung bình.

| giai đoạn | đứng yên | nhanh dần | đều | chậm dần |
| --- | --- | --- | --- | --- |
| số đọc trung bình (m/s²) | 0,02 | 0,93 | 0,03 | $-0{,}86$ |
| gia tốc $a$ (m/s²) | 0 | 0,91 | 0,01 | $-0{,}88$ |
| $F_N = m(g + a)$ (N) | 588,6 | 643,2 | 589,2 | 535,8 |
| cân chia độ theo kilôgam (kg) | 60,0 | 65,6 | 60,1 | 54,6 |

::: example ex:wgt-lab-trace (Đọc bản ghi của thang máy)
Dùng đỉnh phẳng ở @fig:wgt-lab-accel để tìm số chỉ của cân dưới chân người \qty{60}{kg} khi thang máy nhanh dần. Sau đó tìm tốc độ đều của thang máy.

*Ước lượng.* Đỉnh phẳng ở gần \qty{0.9}{m/s^2}, khoảng một phần mười của $g$. Vậy cân chỉ nhiều hơn trọng lượng khoảng một phần mười, gần \qty{650}{N}.

*Số chỉ.* Trung bình của đỉnh phẳng là \qty{0.93}{m/s^2}, và độ lệch không là \qty{0.02}{m/s^2}, nên $a = \qty{0.91}{m/s^2}$. Theo @eq:wgt-lift,
$$ F_N = m(g + a) = \qty{60}{kg} \times (\qty{9.81}{m/s^2} + \qty{0.91}{m/s^2}) = \qty{643.2}{N}. $$
Cân chia độ theo kilôgam hiện $\qty{643.2}{N} / \const{g} = \qty{65.6}{kg}$.

*Tốc độ.* Bướu bắt đầu ở \qty{3.0}{s}, đạt nửa chiều cao vào khoảng \qty{3.3}{s}, và giảm về nửa chiều cao vào khoảng \qty{5.1}{s}. Vậy bề rộng của bướu ở nửa chiều cao khoảng \qty{1.8}{s}. Diện tích dưới bướu khoảng $\qty{0.91}{m/s^2} \times \qty{1.8}{s} = \qty{1.6}{m/s}$. Thang máy xuất phát từ trạng thái đứng yên, nên tốc độ đều của nó khoảng \qty{1.6}{m/s}.

Kiểm tra: số chỉ lớn hơn trọng lượng \qty{54.6}{N}, và $ma = \qty{60}{kg} \times \qty{0.91}{m/s^2} = \qty{54.6}{N}$. Diện tích của đáy phẳng cho cùng tốc độ đó, giảm về không.
:::

Áp suất cho độ cao. Bảng thứ hai cho 20 số đọc áp suất, mỗi số là trung bình trên một giây, ghi tại giữa giây đó. Bên dưới mỗi số đọc là độ cao so với lúc xuất phát, $h = (p_\text{start} - p) / (\rho g)$. Ở đây $p_\text{start} = \qty{100840}{Pa}$ là trung bình của ba số đọc đầu tiên.

| thời gian (s) | 0,5 | 1,5 | 2,5 | 3,5 | 4,5 | 5,5 | 6,5 | 7,5 | 8,5 | 9,5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $p$ (Pa) | 100840 | 100839 | 100841 | 100840 | 100832 | 100815 | 100796 | 100776 | 100758 | 100739 |
| $h$ (m) | 0,0 | 0,1 | $-0{,}1$ | 0,0 | 0,7 | 2,1 | 3,7 | 5,4 | 7,0 | 8,6 |

| thời gian (s) | 10,5 | 11,5 | 12,5 | 13,5 | 14,5 | 15,5 | 16,5 | 17,5 | 18,5 | 19,5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $p$ (Pa) | 100719 | 100704 | 100684 | 100665 | 100654 | 100651 | 100650 | 100652 | 100651 | 100652 |
| $h$ (m) | 10,3 | 11,6 | 13,3 | 14,9 | 15,8 | 16,1 | 16,1 | 16,0 | 16,1 | 16,0 |

Trung bình của ba số đọc cuối cùng là \qty{100651.67}{Pa}. Vậy áp suất giảm $\Delta p = \qty{188.33}{Pa}$, và thang máy lên cao
$$ \Delta h = \frac{\Delta p}{\rho g} = \frac{\qty{188.33}{Pa}}{\qty{11.77}{Pa/m}} = \qty{16.0}{m}. $$
Năm tầng, mỗi tầng \qty{3.2}{m}, cho $5 \times \qty{3.2}{m} = \qty{16.0}{m}$, cùng độ cao đó. Chẳng hạn, trên cầu thang, 20 bậc \qty{16}{cm} tạo thành một tầng \qty{3.2}{m}. @fig:wgt-lab-height vẽ các độ cao theo thời gian, với một đường nét đứt ở mỗi tầng.

::: figure fig:wgt-lab-height {fig=s14-09-lab-height width=0.9}
Độ cao của điện thoại so với lúc xuất phát, tìm từ áp suất không khí (số đọc mô phỏng). Các đường nét đứt đánh dấu các tầng. Hãy nhìn phần các chấm nằm trên một đường thẳng: độ dốc của nó là tốc độ đều.
:::

Ở phần đều, các độ cao nằm trên một đường thẳng, và độ dốc của đường đó là tốc độ. Các số đọc ở \qty{6.5}{s} và \qty{12.5}{s} đều thuộc phần đều. Chúng cho $(\qty{13.3}{m} - \qty{3.7}{m}) / \qty{6.0}{s} = \qty{1.6}{m/s}$, cùng tốc độ tìm từ diện tích dưới bướu.

## Bài thực hành cho thấy điều gì

Số chỉ của cân thay đổi theo gia tốc, đúng như @eq:wgt-lift. Khi thang máy nhanh dần hướng lên, cân dưới chân người \qty{60}{kg} chỉ \qty{643.2}{N}, nhiều hơn trọng lượng. Ở phần đều, cân chỉ \qty{589.2}{N}, bằng trọng lượng trong phạm vi độ phân tán: tốc độ \qty{1.6}{m/s} không làm số chỉ thay đổi. Khi thang máy chậm dần, cân chỉ \qty{535.8}{N}, ít hơn trọng lượng. Hai cách tìm tốc độ khớp nhau, và áp suất cho độ cao các tầng chính xác tới khoảng \qty{0.1}{m}.

Độ phân tán của từng số đọc riêng lẻ khá lớn. Một số đọc gia tốc có thể lệch khỏi trung bình của giai đoạn tới \qty{0.1}{m/s^2}. Một số đọc áp suất có thể sai \qty{1}{Pa}, tức \qty{0.08}{m} độ cao. Trung bình của nhiều số đọc ổn định hơn nhiều, nên bài thực hành dùng các trung bình.

Có bốn hiệu ứng có thể làm mọi số đọc lệch theo cùng một kiểu. Chúng là sai số hệ thống, và đọc thêm nhiều số đọc cũng không loại bỏ được.

- Gia tốc kế có độ lệch không: nó chỉ \qty{0.02}{m/s^2} khi đứng yên. Độ lệch không cộng cùng một lượng vào mọi số đọc, nên hãy trừ trung bình khi đứng yên. Sau chuyến đi, trung bình khi đứng yên là \qty{0.03}{m/s^2}, nên độ lệch không được biết với sai số khoảng \qty{0.01}{m/s^2}.
- Điện thoại không nằm phẳng chỉ đo được một phần của gia tốc. Ở góc nghiêng \qty{10}{\degree}, các số đọc nhỏ hơn khoảng 1,5 %. Hãy đặt điện thoại trên chỗ sàn phẳng.
- Khối lượng riêng của không khí phụ thuộc vào nhiệt độ và lượng hơi nước trong không khí. Giá trị \qty{1.20}{kg/m^3} đúng cho không khí khô ở khoảng 20 °C. Ở 30 °C, không khí loãng hơn khoảng 3 %, và độ cao thật lớn hơn khoảng 3 % so với khi tính bằng \qty{1.20}{kg/m^3}.
- phyphox đổi áp suất ra độ cao bằng công thức cho không khí của một ngày chuẩn, ở khoảng 15 °C. Không khí này đặc hơn không khí ở 20 °C khoảng 1,6 %. Vì vậy các độ cao mà ứng dụng hiện ở đây kết thúc ở \qty{15.75}{m}, ít hơn \qty{16.0}{m} khoảng 1,6 %.

::: check chk:wgt-lift-lab
1. Khi đứng yên, trước chuyến đi, điện thoại đọc được trung bình \qty{0.02}{m/s^2}. Vì sao số này không bằng không, và bài thực hành làm gì với nó?
2. Ở phần đều, số đọc trung bình là \qty{0.03}{m/s^2}. Cân dưới chân người \qty{60}{kg} có chỉ nhiều hơn trọng lượng không? Hãy dùng độ lệch không và độ phân tán của các số đọc.
3. Bạn đi xuống với điện thoại trên sàn, màn hình hướng lên. Cho biết dấu của số đọc ở từng giai đoạn. Ở giai đoạn nào cân dưới chân bạn chỉ nhiều nhất?
4. Ở một chuyến đi khác, áp suất giảm \qty{47}{Pa} từ tầng này lên tầng kế tiếp. Tìm chiều cao một tầng.
5. Ứng dụng cho thấy thang máy lên cao \qty{15.75}{m}, nhưng cầu thang cho năm tầng, mỗi tầng \qty{3.2}{m}. Một bạn cùng lớp nói rằng khí áp kế bị sai. Hãy nêu một lí do tốt hơn cho sự chênh lệch.
:::

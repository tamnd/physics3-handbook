---
title: "Thực hành: đo $g$ bằng điện thoại trên tấm ván nghiêng"
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/06-fan-tilt-lab.md
source_hash: "ca53fe06"
translator: agent
reviewed_by: ""
---

Ở @sec:fan-slopes, trọng lượng của vật trên mặt dốc được tách thành thành phần dọc theo mặt dốc và thành phần vuông góc với mặt dốc. Bài thực hành này đo cả hai thành phần bằng gia tốc kế của điện thoại, rồi tìm $g$ từ chúng. Bạn chỉ cần tấm ván, vài quyển sách và thước dây.

Trước hết, gia tốc kế đo gì? Bên trong điện thoại có một khối lượng rất nhỏ treo trên các lò xo. Cảm biến đo lực đẩy của các lò xo lên khối lượng đó, tính trên mỗi kilôgam [@staacks2018]. Điện thoại nằm yên trên mặt bàn thì không có gia tốc. Vì vậy mặt bàn đẩy nó lên với lực bằng trọng lượng của nó, và cảm biến chỉ $g$, hướng lên. Tương tự, điện thoại nằm yên trên tấm ván nghiêng chỉ lực đẩy của tấm ván tính trên mỗi kilôgam. Lực đẩy này cân bằng với trọng lượng, nên nó cũng là $g$ hướng lên. Thành phần của nó dọc theo tấm ván là $g\sin\theta$, và thành phần vuông góc với tấm ván là $g\cos\theta$, như ở @fig:fan-slope-weight.

## Bài thực hành

::: lab lab:fan-tilt (Điện thoại trên tấm ván nghiêng) {kind=home kit=phone}
*Mục tiêu.* Đo hai thành phần số đọc của điện thoại nằm yên trên tấm ván, ở năm độ nghiêng. Chứng tỏ rằng số đọc dọc theo tấm ván tăng tỉ lệ thuận với $h/L$, và tìm $g$ từ độ dốc của đồ thị. Rồi kiểm tra rằng hai thành phần ghép lại theo định lí Pythagoras thành $g$.

*Dụng cụ.* Điện thoại có ứng dụng miễn phí phyphox [@staacks2018]. Tấm ván cứng, phẳng, dài khoảng \qty{1.2}{m}, chẳng hạn một tấm kệ. Một chồng sách. Thước dây. Băng dính giấy. Sổ và bút.

*Lắp đặt.* @fig:fan-lab-setup vẽ cách lắp đặt. Kẻ một vạch ngang tấm ván, cách đầu dưới $L = \qty{1.000}{m}$. Trong phyphox, mở thí nghiệm "Acceleration with g". Thí nghiệm này hiện số đọc theo từng trục trong ba trục của điện thoại, có tính cả lực hút của Trái Đất. Đặt điện thoại nằm phẳng trên tấm ván, màn hình hướng lên, cạnh dài dọc theo tấm ván và đầu máy hướng về đầu trên. Khi đó trục $y$ hướng lên dọc theo tấm ván, còn trục $z$ hướng ra khỏi màn hình, vuông góc với tấm ván. Dán một dải băng dính giấy ngang tấm ván ở mép dưới của điện thoại, để điện thoại không trượt được.

::: figure fig:fan-lab-setup {fig=s15-01-lab-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). Đầu dưới của tấm ván tựa trên sàn, còn chỗ vạch $L$ tựa trên chồng sách ở độ cao $h$. Điện thoại nằm trên tấm ván, màn hình hướng lên, được băng dính giữ ở mép dưới. Trục $y$ của nó hướng lên dọc tấm ván, và trục $z$ hướng ra khỏi màn hình.
:::

*Các bước.*

1. Trước khi đo, hãy ghi dự đoán của bạn. Khi tấm ván nằm ngang, số đọc theo $y$ và theo $z$ cho thấy gì? Khi tấm ván dốc thì chúng cho thấy gì?
2. Đặt tấm ván nằm ngang trên sàn. Ghi số liệu trong khoảng \qty{10}{s}, và ghi lại trung bình của mỗi số đọc. Trung bình theo $y$ khi tấm ván nằm ngang là độ lệch không của cảm biến.
3. Kê vài quyển sách dưới vạch, để vạch cao khoảng \qty{8}{cm} so với sàn. Đo độ cao $h$ từ sàn tới mặt dưới của tấm ván ở chỗ vạch.
4. Ghi số liệu trong khoảng \qty{10}{s}, không chạm vào điện thoại, và ghi lại trung bình của mỗi số đọc.
5. Thêm sách, rồi lặp lại bước 3 và bước 4 với các độ cao gần 16, 24, 31 và \qty{39}{cm}.
6. Với mỗi độ cao, tìm $h/L$. Theo @eq:fan-slope-ratios, đây là $\sin\theta$.
7. Vẽ đồ thị số đọc trung bình theo $y$ theo $h/L$. Vẽ đường thẳng khớp nhất qua các điểm. Độ dốc của nó là $g$.
8. Vẽ đường dốc nhất và đường ít dốc nhất vẫn đi qua mọi thanh sai số. Một nửa hiệu độ dốc của chúng là độ bất định của $g$.
9. Với mỗi độ cao, tìm $\sqrt{(\text{số đọc theo } y)^2 + (\text{số đọc theo } z)^2}$, và so sánh với $g$.

::: safety
Kê tấm ván trên sàn hoặc trên bàn thấp, và xếp sách phẳng để chồng sách không đổ. Dán băng dính giữ điện thoại để nó không trượt khỏi tấm ván. Không đứng, ngồi hay đặt vật nặng lên tấm ván.
:::
:::

Hãy viết dự đoán trước, trước khi đo. Có những lớp học mà học sinh viết dự đoán trước khi xem các thí nghiệm ngắn về lực và chuyển động. Ở đó các em học được nhiều hơn so với giờ giảng thông thường [@sokoloff1997].

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính tạo ra chúng để cho thấy bài thực hành loại này cho kết quả ra sao. Máy lấy tấm ván có vạch ở $L = \qty{1.000}{m}$ và $g = \qty{9.81}{m/s^2}$. Máy cộng độ lệch không \qty{0.03}{m/s^2} vào mỗi số đọc dọc theo tấm ván. Máy cộng độ phân tán khoảng \qty{0.04}{m/s^2} vào mỗi số đọc trung bình, và độ phân tán khoảng \qty{1}{mm} vào mỗi độ cao. Số đọc của chính bạn sẽ khác.

Bảng dưới đây cho các số đọc trung bình ở sáu độ cao. Góc tìm từ $\sin\theta = h/L$ bằng phím sin ngược trên máy tính.

| $h$ (m) | 0,000 | 0,079 | 0,157 | 0,236 | 0,314 | 0,392 |
| --- | --- | --- | --- | --- | --- | --- |
| $h/L$ | 0,000 | 0,079 | 0,157 | 0,236 | 0,314 | 0,392 |
| $\theta$ | \qty{0.0}{°} | \qty{4.5}{°} | \qty{9.0}{°} | \qty{13.7}{°} | \qty{18.3}{°} | \qty{23.1}{°} |
| theo $y$ (m/s²) | 0,03 | 0,81 | 1,60 | 2,36 | 3,10 | 3,90 |
| theo $z$ (m/s²) | 9,79 | 9,79 | 9,64 | 9,47 | 9,31 | 8,96 |
| Pythagoras (m/s²) | 9,79 | 9,82 | 9,77 | 9,76 | 9,81 | 9,77 |

@fig:fan-lab-plot (a) vẽ các số đọc dọc theo tấm ván theo $h/L$, mỗi số đọc có thanh sai số \qty{0.05}{m/s^2}. Các điểm nằm trên một đường thẳng, đúng như $g\sin\theta = g\,h/L$ cho biết. Đường thẳng cắt trục ở độ lệch không, gần \qty{0.03}{m/s^2}, chứ không ở số không.

::: figure fig:fan-lab-plot {fig=s15-01-lab-plot width=1}
Các số đọc của bài thực hành (số đọc mô phỏng). (a) Số đọc dọc theo tấm ván theo $h/L$, với đường khớp nhất. Các thanh sai số, \qty{0.05}{m/s^2}, nhỏ hơn các chấm. (b) Hai số đọc ở mỗi độ cao ghép lại theo định lí Pythagoras. Hãy nhìn thang đo của (b): cả sáu giá trị nằm giữa 9,76 và \qty{9.82}{m/s^2}.
:::

::: example ex:fan-lab-g (Tìm g từ đồ thị)
Dùng đường khớp nhất ở @fig:fan-lab-plot (a) để tìm $g$, kèm độ bất định.

*Ước lượng.* Ở $h/L = 0{,}39$, số đọc khoảng \qty{3.9}{m/s^2}. Vậy độ dốc khoảng $3{,}9 / 0{,}39$, gần \qty{10}{m/s^2}.

*Độ dốc.* Đọc hai điểm cách xa nhau trên đường khớp nhất. Ở $h/L = 0$, đường thẳng cho \qty{0.04}{m/s^2}, và ở $h/L = 0{,}30$, nó cho \qty{2.99}{m/s^2}. Độ dốc của nó là
$$ \frac{\qty{2.99}{m/s^2} - \qty{0.04}{m/s^2}}{0.30} = \qty{9.83}{m/s^2} . $$
Số đọc dọc theo tấm ván là $g\,h/L$, nên độ dốc là $g$.

*Độ bất định.* Đường ít dốc nhất qua mọi thanh sai số có độ dốc \qty{9.62}{m/s^2}, và đường dốc nhất có độ dốc \qty{10.10}{m/s^2}. Một nửa hiệu của chúng là \qty{0.24}{m/s^2}. Vậy $g = \qty{9.8}{m/s^2} \pm \qty{0.2}{m/s^2}$.

Đơn vị: $h/L$ không có đơn vị, nên độ dốc có đơn vị của số đọc, m/s².

Kiểm tra: giá trị thường dùng, $g = \qty{9.81}{m/s^2}$, nằm trong khoảng này. Hai số đọc ở mỗi độ cao cho phép kiểm tra thứ hai. Ghép chúng bằng định lí Pythagoras, ở hàng cuối của bảng, cả sáu giá trị nằm giữa 9,76 và \qty{9.82}{m/s^2}.
:::

## Bài thực hành cho thấy điều gì

Điện thoại nằm yên trên tấm ván chỉ lực đẩy của tấm ván tính trên mỗi kilôgam. Dọc theo tấm ván, giá trị này là $g\sin\theta$, và vuông góc với tấm ván, nó là $g\cos\theta$. Số đọc dọc theo tấm ván tăng theo $h/L$ trên một đường thẳng có độ dốc $g = \qty{9.8}{m/s^2} \pm \qty{0.2}{m/s^2}$. Hai số đọc ghép theo định lí Pythagoras cho trung bình \qty{9.79}{m/s^2}, đúng như @eq:fan-size nói về mọi lực và các thành phần của nó.

Độ dốc đo $g$ tốt hơn một số đọc chia cho $h/L$ của nó. Ở độ nghiêng thấp nhất, $\qty{0.81}{m/s^2} / 0{,}079$ cho \qty{10.25}{m/s^2}, cao hơn giá trị đúng khá nhiều. Độ lệch không \qty{0.03}{m/s^2} là một phần lớn của một số đọc nhỏ. Độ lệch không dời cả đường thẳng lên, nhưng không làm thay đổi độ dốc.

Bốn hiệu ứng có thể làm mọi số đọc lệch theo cùng một kiểu. Chúng là sai số hệ thống, và đo thêm nhiều lần cũng không loại bỏ được.

- Gia tốc kế có độ lệch không. Nó hiện ra trong số đọc khi tấm ván nằm ngang và ở chỗ đường thẳng cắt trục, không hiện ra trong độ dốc.
- Tấm ván bị cong dưới trọng lượng của chính nó thì không thẳng, nên độ nghiêng dưới điện thoại khác với $h/L$. Hãy dùng tấm ván cứng.
- Điện thoại nằm xoay lệch trên tấm ván đo được ít hơn toàn bộ thành phần dọc theo tấm ván. Lệch \qty{5}{°} làm các số đọc theo $y$ nhỏ đi khoảng 0,4 %.
- Băng dính nâng một mép điện thoại lên một chút, làm điện thoại nghiêng thêm. Một dải băng dính mỏng, dán phẳng trên tấm ván, giữ cho hiệu ứng này nhỏ.

::: check chk:fan-tilt-lab
1. Điện thoại nằm yên trên mặt bàn nằm ngang, màn hình hướng lên. Nó chỉ bao nhiêu theo trục $z$, và vì sao số đọc này không bằng không?
2. Tấm ván được nghiêng sao cho $h/L = 0{,}50$. Dự đoán số đọc dọc theo tấm ván và số đọc vuông góc với tấm ván, với $g = \qty{9.81}{m/s^2}$.
3. Vì sao đường thẳng ở @fig:fan-lab-plot (a) cắt trục gần \qty{0.03}{m/s^2} chứ không ở số không? Điều này có làm thay đổi giá trị của $g$ không?
4. Ở độ nghiêng thấp nhất, số đọc dọc theo tấm ván chia cho $h/L$ cho \qty{10.25}{m/s^2}. Vì sao cách này kém hơn độ dốc của đường thẳng?
5. Một bạn cùng lớp đặt điện thoại xoay ngang trên tấm ván, cạnh dài vuông góc với tấm ván. Lúc này trục nào của điện thoại chỉ $g\sin\theta$?
:::

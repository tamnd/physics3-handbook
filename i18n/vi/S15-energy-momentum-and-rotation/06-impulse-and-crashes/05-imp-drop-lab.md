---
title: "Thực hành: thả rơi điện thoại có lót"
source: content/S15-energy-momentum-and-rotation/06-impulse-and-crashes/05-imp-drop-lab.md
source_hash: "59433b0a"
translator: agent
reviewed_by: ""
---

Điện thoại có sẵn gia tốc kế, nên nó tự ghi được xung gia tốc va chạm của chính nó. Trong bài thực hành này, bạn thả điện thoại đặt trong một hộp nhỏ xuống tấm đệm. Một lần không lót gì, và một lần có xốp bọc quanh điện thoại. Điện thoại có cùng độ thay đổi vận tốc trong cả hai lần rơi, nên diện tích dưới xung phải giữ nguyên. Lớp lót sẽ làm xung thấp hơn và rộng hơn, như vùng biến dạng làm cho ô tô (@sec:imp-crashes).

## Điện thoại đo gì

Ứng dụng miễn phí phyphox đọc các cảm biến của điện thoại [@staacks2018]. Thí nghiệm "Acceleration with g" của ứng dụng cho các số đọc thô của gia tốc kế [@phyphox-acceleration-g]. Bên trong cảm biến, một khối lượng rất nhỏ treo trên một lò xo. Cảm biến đo xem vỏ của nó phải đẩy khối lượng này mạnh đến đâu. Điện thoại nằm yên trên bàn chỉ khoảng \const{g} theo phương thẳng đứng hướng lên từ mặt bàn. Khi rơi tự do, vỏ và khối lượng rơi cùng nhau, nên vỏ không đẩy, và số đọc gần bằng không.

Vậy số đọc là lực đẩy của các vật đỡ lên điện thoại, tính cho mỗi kilôgam. Đặt điện thoại nằm phẳng, màn hình hướng lên. Khi đó trục $z$ của điện thoại hướng ra khỏi màn hình, thẳng lên trên [@phyphox-sensors]. Lấy chiều hướng lên làm chiều dương. Hợp lực lên điện thoại là lực đẩy của các vật đỡ trừ đi trọng lượng. Vậy gia tốc của điện thoại là
$$ a = \text{số đọc} - g . $$ {#eq:imp-reading}
Độ thay đổi vận tốc trong lần dừng là diện tích dưới đồ thị của $a$, như ở @sec:imp-crashes. Mỗi dải cho $(\text{số đọc} - g)$ nhân với thời gian của dải. Hộp rơi \qty{0.50}{m}, nên chạm đệm với tốc độ $\sqrt{2 g h} = \qty{3.13}{m/s}$ (@eq:cen-conservation). Diện tích phải bằng tốc độ này, cộng với tốc độ nảy lại nếu có.

Hai giới hạn của điện thoại rất quan trọng. Điện thoại lấy mẫu cảm biến khoảng từ 100 đến 500 lần mỗi giây, đó là tần số lấy mẫu điển hình. Với 200 mẫu mỗi giây, lần dừng \qty{50}{ms} chứa 10 mẫu. Nhiều điện thoại cũng chỉ đọc được tới khoảng $8g$ hoặc $16g$, đó là thang đo điển hình. Đỉnh vượt thang đo bị cắt phẳng, nên diện tích của nó ra quá nhỏ. Trong bài này, tấm đệm giữ các đỉnh ở dưới $16g$. Nhưng khi không lót, đỉnh có thể vượt $8g$.

## Bài thực hành

::: lab lab:imp-drop (Thả rơi điện thoại có lót) {kind=home kit=phone}
*Mục tiêu.* Ghi xung của điện thoại rơi trong hộp xuống tấm đệm, khi có lót và khi không lót. Tìm độ thay đổi vận tốc từ diện tích, và so sánh các đỉnh.

*Dụng cụ.* Điện thoại có phyphox, để trong ốp. Một hộp nhỏ chắc chắn, chẳng hạn hộp giày, và băng dính. Xốp hoặc khăn gấp lại để lót điện thoại. Tấm đệm dày và thước dây.

*Lắp đặt.* @fig:imp-drop-setup vẽ cách lắp đặt. Đặt tấm đệm trên sàn, xa cầu thang và đồ đạc. Đánh dấu độ cao \qty{0.50}{m} so với mặt trên của tấm đệm.

::: figure fig:imp-drop-setup {fig=s15-06-drop-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). Hộp kín được giữ nằm ngang, đáy hộp cao $h$ so với tấm đệm dày. Điện thoại nằm phẳng, màn hình hướng lên, nên trục $z$ của nó hướng lên. (a) Không lót: điện thoại được dán vào đáy hộp. (b) Có lót: điện thoại nằm giữa hai lớp xốp.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi dự đoán của bạn. Lần rơi nào cho đỉnh cao hơn, và lần nào cho diện tích lớn hơn?
2. Dán điện thoại nằm phẳng vào đáy hộp, màn hình hướng lên. Trong phyphox, mở "Acceleration with g".
3. Bắt đầu ghi và đóng hộp lại.
4. Giữ hộp nằm ngang, đáy hộp ngang vạch. Giữ yên hộp trong hai giây, rồi thả tay.
5. Hai giây sau khi hộp nằm yên, dừng ghi. Lặp lại cho đến khi có năm lần rơi.
6. Đặt một lớp xốp dưới điện thoại và một lớp lên trên, để điện thoại không trượt được. Thả thêm năm lần nữa.
7. Xuất dữ liệu dưới dạng bảng, và mở bảng đó bằng bảng tính.
8. Với mỗi lần rơi, tìm số đọc $z$ lớn nhất. Rồi tìm các hàng của lần dừng: từ số đọc cuối cùng gần bằng không tới số đọc đầu tiên giữ ở gần $g$.
9. Với mỗi hàng của lần dừng, ghi $(\text{số đọc} - g)$ nhân với bước thời gian vào một cột mới. Tổng của cột này là $\Delta v$.
10. Với mỗi kiểu thả, tìm giá trị trung bình và khoảng biến thiên của $\Delta v$. Rồi tìm độ bất định, như ở Tập S14 (@sec:msr-how-sure).

::: safety
Thả hộp từ độ cao nhiều nhất \qty{1}{m}, xuống tấm đệm dày. Để điện thoại trong ốp, và dán hoặc lót điện thoại bên trong hộp kín. Chỉ thả trên sàn, không có ai ở bên dưới, và không bao giờ đứng lên ghế hay bàn.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính đã tạo ra chúng để cho thấy bài thực hành này cho kết quả gì. Hộp mô phỏng rơi từ \qty{0.50}{m}, với độ phân tán điển hình \qty{1}{cm} ở độ cao. Khi không lót, lần dừng kéo dài khoảng \qty{50}{ms}, còn khi có lót thì khoảng \qty{100}{ms}. Hộp mô phỏng không nảy lại. Điện thoại mô phỏng lấy mẫu 200 lần mỗi giây và đọc được tới $16g$, với nhiễu nhỏ. Số đọc của chính bạn sẽ khác.

@tbl:imp-drop cho độ thay đổi vận tốc của mỗi lần rơi, tính từ các dải, và đỉnh của lần rơi đó.

| Lần rơi | Không lót: $\Delta v$ (m/s) | Không lót: đỉnh (m/s²) | Có lót: $\Delta v$ (m/s) | Có lót: đỉnh (m/s²) |
| --- | --- | --- | --- | --- |
| 1 | 3,12 | 110 | 3,10 | 60 |
| 2 | 3,15 | 106 | 3,20 | 66 |
| 3 | 3,13 | 118 | 3,10 | 64 |
| 4 | 3,16 | 118 | 3,19 | 65 |
| 5 | 3,07 | 109 | 3,15 | 62 |

: Mười lần rơi mô phỏng từ \qty{0.50}{m}. Mỗi $\Delta v$ là tổng các dải $(\text{số đọc} - g)$ trong lần dừng, với dải rộng \qty{5}{ms}. {#tbl:imp-drop}

::: figure fig:imp-drop-plot {fig=s15-06-drop-plot width=1}
Số đọc $z$ của lần rơi 1 ở mỗi kiểu thả trong @tbl:imp-drop theo thời gian (số đọc mô phỏng). Số đọc bằng $g$ khi tay giữ hộp, bằng không khi rơi tự do, và lại bằng $g$ khi hộp nằm yên. Các đường nét đứt đánh dấu $g$ và $8g$.
:::

::: example ex:imp-drop-result (Độ thay đổi vận tốc từ năm lần rơi)
Tìm $\Delta v$ kèm độ bất định cho mỗi kiểu thả trong @tbl:imp-drop, và so sánh với tốc độ va chạm. Rồi so sánh các đỉnh.

Dữ kiện: mười giá trị của $\Delta v$ và của đỉnh trong @tbl:imp-drop; $h = \qty{0.50}{m}$; $g = \const{g}$.

Ước lượng: hộp phải mất hết tốc độ va chạm, khoảng $\sqrt{2 \times 10 \times 0{,}5} \approx \qty{3}{m/s}$.

*Không lót.* Giá trị trung bình là $(3{,}12 + 3{,}15 + 3{,}13 + 3{,}16 + 3{,}07) / 5 = \qty{3.126}{m/s}$. Khoảng biến thiên là $\qty{3.16}{m/s} - \qty{3.07}{m/s} = \qty{0.09}{m/s}$, và nửa khoảng biến thiên là \qty{0.045}{m/s}, khoảng \qty{0.05}{m/s}. Vậy $\Delta v = \qty{3.13}{m/s} \pm \qty{0.05}{m/s}$.

*Có lót.* Giá trị trung bình là $\qty{15.74}{m/s} / 5 = \qty{3.148}{m/s}$, và nửa khoảng biến thiên là \qty{0.05}{m/s}. Vậy $\Delta v = \qty{3.15}{m/s} \pm \qty{0.05}{m/s}$.

*Tốc độ va chạm.* $\sqrt{2 \times \const{g} \times \qty{0.50}{m}} = \qty{3.1321}{m/s} \approx \qty{3.13}{m/s}$.

*Các đỉnh.* Các đỉnh trung bình là \qty{112.2}{m/s^2} và \qty{63.4}{m/s^2}. Chia cho \const{g}, ta được $11{,}4g$ và $6{,}5g$.

Đơn vị: gia tốc tính bằng $\mathrm{m/s^2}$ nhân với thời gian tính bằng giây cho vận tốc tính bằng m/s.

Kiểm tra: cả hai kết quả đều khớp với tốc độ va chạm trong phạm vi độ bất định. Với hộp không nảy lại, kết quả phải như vậy. Đỉnh khi có lót thấp hơn $112{,}2 / 63{,}4 = 1{,}77$ lần.
:::

## Bài thực hành cho thấy điều gì

Lớp lót giữ diện tích gần như không đổi và làm đỉnh thấp hơn. Khi không lót, lần dừng kéo dài khoảng \qty{50}{ms}, khi có lót thì khoảng \qty{100}{ms}. Thời gian gấp đôi không làm đỉnh giảm đúng một nửa, vì số đọc lúc nào cũng gồm cả $g$. Đây chính là vùng biến dạng ở @sec:imp-crashes, thu nhỏ lại.

Ba điều làm thay đổi diện tích. Nếu bạn quên trừ $g$, lần rơi 1 không lót cho \qty{3.61}{m/s}. Giá trị này lớn quá một lượng bằng $g$ nhân thời gian dừng, tức \qty{0.49}{m/s}. Trên điện thoại chỉ đọc được tới $8g$, đỉnh của cùng lần rơi đó bị cắt phẳng. Khi đó các dải chỉ cộng lại được \qty{2.58}{m/s}, nhỏ hơn tốc độ va chạm. Hộp nảy lại cho diện tích lớn hơn tốc độ va chạm, phần lớn hơn bằng tốc độ nảy lại.

::: check chk:imp-drop-lab
1. Thí nghiệm "Acceleration with g" chỉ bao nhiêu khi điện thoại nằm yên trên bàn, và khi điện thoại rơi tự do?
2. Hộp rơi \qty{0.80}{m} xuống tấm đệm. Tìm tốc độ của hộp khi chạm đệm.
3. Điện thoại lấy mẫu 400 lần mỗi giây. Có bao nhiêu mẫu nằm trong một đỉnh rộng \qty{30}{ms}?
4. Các dải $(\text{số đọc} - g)$ của một lần rơi từ \qty{0.50}{m} cộng lại được \qty{3.4}{m/s}. Nêu một lí do khiến giá trị này lớn hơn \qty{3.13}{m/s}.
5. Ngọn của một đỉnh bị phẳng ở $8g$. Diện tích của đỉnh đó sai thế nào, và bạn có thể sửa bài thực hành ra sao?
:::

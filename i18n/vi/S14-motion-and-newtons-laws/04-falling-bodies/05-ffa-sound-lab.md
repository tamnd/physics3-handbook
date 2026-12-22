---
title: "Thực hành: $g$ từ âm thanh của một lần rơi"
source: content/S14-motion-and-newtons-laws/04-falling-bodies/05-ffa-sound-lab.md
source_hash: "df1d3b88"
translator: agent
reviewed_by: ""
---

Một quả bóng rơi \qty{1}{m} chạm đất trong chưa tới nửa giây. Một đồng hồ bấm tay thêm vào độ trễ của bàn tay lúc bắt đầu và lúc kết thúc. Chương 1 đã cho thấy độ trễ này thay đổi vài phần trăm giây từ lần thử này sang lần thử khác. Như thế là quá lớn đối với một thời gian chỉ vài phần mười giây. Đồng hồ bấm giờ âm thanh của phyphox bắt đầu chạy ở một tiếng động lớn và dừng ở tiếng tiếp theo, không có bàn tay nào trong vòng đo [@phyphox-acoustic-stopwatch]. Trong bài thực hành này, một cú gõ làm đồng hồ bắt đầu chạy khi quả bóng rời một cái gờ, và tiếng chạm đất làm nó dừng.

Hãy chọn trục $y$ hướng lên, với gốc ở điểm xuất phát của quả bóng, nên $a_y = -g$. Quả bóng xuất phát từ trạng thái đứng yên, và sau thời gian $t$ nó đã rơi được độ cao $h$. Với $v_0 = 0$, @eq:acc-x cho $\Delta y = -\frac{1}{2} g t^2$, và $\Delta y = -h$, nên
$$ 2h = g t^2. $$
Hệ thức này đúng cho một lần rơi từ trạng thái đứng yên với gia tốc không đổi, khi bỏ qua không khí (@sec:ffa-air). Vậy đồ thị của $2h$ theo $t^2$ là một đường thẳng đi qua gốc, và độ dốc của nó là $g$ (math3:S14, Chương 9).

## Bài thực hành

::: lab lab:ffa-acoustic-g (Gia tốc rơi tự do từ âm thanh của một lần rơi) {kind=home kit=phone}
*Mục tiêu.* Bấm giờ một quả bóng rơi từ trạng thái đứng yên từ năm độ cao bằng đồng hồ bấm giờ âm thanh, vẽ $2h$ theo $t^2$, và tìm $g$ cùng một độ bất định từ độ dốc.

*Dụng cụ.* Một điện thoại có phyphox và thí nghiệm "Acoustic stopwatch" (đồng hồ bấm giờ âm thanh) của nó. Một quả bóng nhỏ, cứng và nặng so với kích thước của nó, như một quả bóng cao su hoặc một viên bi. Một thước dây. Một cái đệm có một tấm bảng cứng hoặc một cuốn sách đặt lên trên, để tiếng chạm đất thật to. Một cây thước kẻ để gõ quả bóng ra khỏi mép, như trong bài thực hành của Chương 1.

*Lắp đặt.* @fig:ffa-lab-setup cho thấy cách lắp đặt. Hãy tìm năm cái gờ phẳng ở các độ cao từ khoảng \qty{0.3}{m} tới \qty{1.5}{m}, như một cái hộp, một cái ghế đẩu, một cái bàn thấp, một cái bàn và một cái kệ ngang vai bạn. Hãy đặt cái đệm trên sàn bên dưới mép của gờ, với cuốn sách ở trên, và đặt điện thoại trên sàn cạnh cái đệm. Hãy chỉnh ngưỡng của đồng hồ để một cú gõ của cây thước làm nó chạy còn tiếng nói chuyện thì không, và đặt độ trễ tối thiểu là \qty{0.1}{s}. Với mỗi gờ, hãy đo độ cao $h$ từ mặt trên của cuốn sách tới đáy của quả bóng đặt trên gờ.

::: figure fig:ffa-lab-setup {fig=s14-04-lab-setup width=1}
Cách lắp đặt của bài thực hành (không theo tỉ lệ). Một cú gõ mạnh và gọn của cây thước đẩy quả bóng ra khỏi mép một cái gờ, và cú gõ làm đồng hồ bấm giờ âm thanh của điện thoại trên sàn bắt đầu chạy. Quả bóng rơi độ cao $h$ và chạm vào một cuốn sách đặt trên một cái đệm, và tiếng chạm làm đồng hồ dừng.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn: nếu quả bóng mất \qty{0.25}{s} để rơi từ gờ thấp nhất, khoảng \qty{0.3}{m}, nó mất bao lâu để rơi từ \qty{1.2}{m}?
2. Hãy đặt quả bóng ở mép của gờ thấp nhất. Hãy gõ nó ra bằng cây thước, với một cú gõ ngắn và gọn từ bên cạnh. Cú gõ cho quả bóng một tốc độ nhỏ theo phương ngang, nhưng chuyển động theo phương thẳng đứng của nó bắt đầu từ trạng thái đứng yên, và Chương 5 cho thấy chuyển động theo phương ngang không làm thay đổi thời gian rơi.
3. Hãy đọc thời gian trên màn hình và ghi lại tới \qty{0.001}{s}. Hãy thả ba lần từ mỗi gờ trong năm gờ.
4. Hãy tìm thời gian trung bình và một nửa khoảng biến thiên cho mỗi độ cao. Hãy dùng nửa khoảng biến thiên lớn nhất của năm bộ số làm độ bất định $\delta t$ của mọi giá trị trung bình, như trong bài thực hành của Chương 3.
5. Âm thanh của cú gõ cần thời gian $h/c$ để tới điện thoại trên sàn, trong đó $c = \qty{343}{m/s}$ là tốc độ âm thanh trong không khí ở \qty{20}{°C}. Chỗ chạm đất ở ngay cạnh điện thoại. Vậy đồng hồ bắt đầu chạy muộn một khoảng $h/c$: hãy cộng $h/c$ vào mỗi thời gian trung bình.
6. Hãy tính $2h$ và $t^2$ cho mỗi độ cao, và độ bất định $2t\,\delta t$ của $t^2$. Hãy vẽ $2h$ theo $t^2$ với các thanh sai số.
7. Hãy kẻ đường thẳng tốt nhất đi qua gốc, và tìm độ dốc của nó. Sau đó hãy kẻ đường dốc nhất và đường ít dốc nhất đi qua gốc mà vẫn còn đi qua tất cả các thanh sai số. Độ dốc là $g$, và một nửa hiệu của hai độ dốc giới hạn là độ bất định của nó.

::: safety
Chỉ thả quả bóng từ một cái gờ mà bạn với tới khi đứng trên sàn, không bao giờ từ một cái ghế, một cái ghế đẩu hay một bậc cầu thang mà bạn đứng lên. Hãy để quả bóng rơi xuống cuốn sách trên cái đệm, không rơi xuống một mặt bàn kính hay một sàn lát gạch. Hãy giữ chân bạn và chân người khác tránh xa chỗ quả bóng rơi xuống, và để điện thoại cạnh cái đệm, không để bên dưới quả bóng.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: một máy tính đã tạo ra chúng để cho thấy một bài thực hành loại này cho kết quả gì. Nó dùng một giá trị $g$ thật bằng \const{g}, một độ trễ của âm thanh lúc bắt đầu bằng $h/c$, và một độ phân tán khoảng \qty{0.003}{s} ở mỗi thời gian. Các số đọc của chính bạn sẽ khác. Bảng cho các độ cao, ba thời gian, giá trị trung bình của chúng và một nửa khoảng biến thiên của chúng, độ trễ của âm thanh, giá trị trung bình khi đã cộng độ trễ, và bình phương của nó.

| $h$ (m) | 0,315 | 0,452 | 0,628 | 0,786 | 1,497 |
| --- | --- | --- | --- | --- | --- |
| thời gian lần một (s) | 0,253 | 0,305 | 0,352 | 0,394 | 0,549 |
| thời gian lần hai (s) | 0,257 | 0,300 | 0,356 | 0,401 | 0,546 |
| thời gian lần ba (s) | 0,249 | 0,298 | 0,353 | 0,398 | 0,549 |
| trung bình (s) | 0,2530 | 0,3010 | 0,3537 | 0,3977 | 0,5480 |
| nửa khoảng biến thiên (s) | 0,0040 | 0,0035 | 0,0020 | 0,0035 | 0,0015 |
| độ trễ $h/c$ (ms) | 0,9 | 1,3 | 1,8 | 2,3 | 4,4 |
| $t$ khi đã cộng độ trễ (s) | 0,2539 | 0,3023 | 0,3555 | 0,4000 | 0,5524 |
| $t^2$ (s²) | 0,0645 | 0,0914 | 0,1264 | 0,1600 | 0,3051 |
| độ bất định của $t^2$ (s²) | 0,0020 | 0,0024 | 0,0028 | 0,0032 | 0,0044 |
| $2h$ (m) | 0,630 | 0,904 | 1,256 | 1,572 | 2,994 |

Nửa khoảng biến thiên lớn nhất là \qty{0.004}{s}, nên mỗi thời gian trung bình có độ bất định $\delta t = \qty{0.004}{s}$. Thước dây cho mỗi độ cao chính xác tới khoảng \qty{3}{mm}, nên $2h$ có độ bất định \qty{6}{mm}. @fig:ffa-lab-graph vẽ $2h$ theo $t^2$.

::: figure fig:ffa-lab-graph {fig=s14-04-lab-graph width=1}
Hai lần độ cao rơi theo bình phương của thời gian, cho một quả bóng thả từ trạng thái đứng yên (số đọc mô phỏng, từ một giá trị $g$ thật bằng \const{g}, với các thời gian phân tán khoảng \qty{0.003}{s}). Các thời gian đã gồm độ trễ của âm thanh lúc bắt đầu. Các thanh sai số nằm ngang là độ bất định của $t^2$. Đường liền đi qua gốc có độ dốc \qty{9.83}{m/s^2}. Các đường nét đứt là đường dốc nhất và đường ít dốc nhất đi qua gốc và tất cả các thanh sai số.
:::

Các điểm nằm sát một đường thẳng đi qua gốc. Vậy độ cao của một lần rơi từ trạng thái đứng yên tăng theo bình phương của thời gian, và gia tốc không đổi. Đường tốt nhất đi qua gốc có độ dốc \qty{9.832}{m/s^2}.

Đường dốc nhất đi qua gốc chạm đầu trái của thanh của điểm cao nhất, tại $t^2 = \qty{0.30069}{s^2}$ và $2h = \qty{3.000}{m}$. Độ dốc của nó là $\qty{3.000}{m} / \qty{0.30069}{s^2} = \qty{9.977}{m/s^2}$. Đường ít dốc nhất chạm đầu phải của thanh của điểm thứ ba, tại $t^2 = \qty{0.12922}{s^2}$ và $2h = \qty{1.250}{m}$. Độ dốc của nó là $\qty{1.250}{m} / \qty{0.12922}{s^2} = \qty{9.673}{m/s^2}$. Một nửa hiệu của hai độ dốc là \qty{0.152}{m/s^2}, nên kết quả là
$$ g = \qty{9.83}{m/s^2} \pm \qty{0.15}{m/s^2}. $$

## Bài thực hành cho thấy điều gì

Khoảng của kết quả, từ \qty{9.68}{m/s^2} tới \qty{9.98}{m/s^2}, chứa $g = \const{g}$. Độ bất định khoảng 1,5 phần trăm. Một đồng hồ bấm tay, với độ phân tán vài phần trăm giây trong một thời gian vài phần mười giây, cho một độ bất định lớn hơn nhiều. Đồng hồ bấm giờ âm thanh loại bỏ thời gian phản xạ, vì cùng hai âm thanh đó làm đồng hồ chạy và dừng ở mỗi lần thả.

Độ trễ của âm thanh nhỏ, nhưng nó không ngẫu nhiên: nó làm mọi thời gian đều ngắn đi, và ngắn đi nhiều nhất ở gờ cao nhất. Nếu không có nó, đường tốt nhất đi qua gốc có độ dốc \qty{9.97}{m/s^2}, lớn hơn khoảng 1,4 phần trăm so với khi có hiệu chỉnh. Một sai số như vậy, đẩy mọi số đọc về cùng một phía, là một sai số hệ thống. Thả thêm nhiều lần không loại bỏ được nó; chỉ một phương pháp tốt hơn, hoặc một hiệu chỉnh như ở bước 5, mới làm được. Một điện thoại đặt ở độ cao của gờ sẽ nghe thấy cú gõ ngay lập tức, nhưng khi đó tiếng chạm đất sẽ tới nó muộn.

Không khí gần như không có ảnh hưởng ở đây. Với một quả bóng nhỏ và đặc rơi qua \qty{1.5}{m}, @sec:ffa-air đã thấy rằng không khí làm lần rơi dài thêm khoảng 0,3 phần trăm, nhỏ hơn độ bất định. Đừng dùng quả bóng bàn: nó nhẹ so với kích thước của nó, và không khí làm giá trị $g$ của nó thấp đi vài phần trăm.

::: check chk:ffa-sound-lab
1. Vì sao bài thực hành vẽ $2h$ theo $t^2$, mà không vẽ $h$ theo $t$?
2. Một quả bóng rơi từ trạng thái đứng yên trong \qty{0.452}{s}. Hãy tìm độ cao của lần rơi, với $g = \const{g}$.
3. Điện thoại ở trên sàn và cú gõ ở cao hơn nó \qty{1.0}{m}. Đồng hồ bấm giờ bắt đầu chạy muộn bao lâu?
:::

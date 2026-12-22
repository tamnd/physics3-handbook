---
title: "Thực hành: phổ của một sóng vuông"
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/07-fsr-square-wave-lab.md
source_hash: "7e6306e3"
translator: agent
reviewed_by: ""
---

Cho bộ tạo âm phát một sóng vuông, điện thoại kêu rè rè. Một điện thoại thứ hai đặt bên cạnh có thể cho bạn thấy tiếng rè ấy gồm những gì. Theo @eq:fsr-square-series, bạn chờ đợi chỉ có các hoạ âm lẻ, với các biên độ $A_n/A_1 = 1/n$. Phổ đầu tiên bạn ghi được sẽ không theo $1/n$. Trong bài thực hành này, bạn tìm ra lí do, rồi loại bỏ nguyên nhân bằng một loạt số đọc thứ hai. @fig:fsr-lab-setup cho thấy cách bố trí.

::: figure fig:fsr-lab-setup {fig=f3-14-lab-setup width=0.8}
Cách bố trí nhìn từ trên xuống. Hai điện thoại nằm phẳng trên một chiếc khăn gấp, với hai cạnh dưới cách nhau \qty{10}{cm}. Điện thoại A phát một sóng vuông \qty{200}{Hz} từ loa ở cạnh dưới của nó. Điện thoại B hiện phổ của âm thanh mà micro của nó ghi được.
:::

::: lab lab:fsr-square-wave (Các hoạ âm của một sóng vuông) {kind=home kit=phone}
*Mục tiêu.* Đo biên độ của các hoạ âm 1, 3, 5 và 7 của một sóng vuông từ một điện thoại, và so sánh các tỉ số của chúng với $1/n$.

*Dụng cụ.* Hai điện thoại có phyphox [@staacks2018], phiên bản 1.2.1 hoặc mới hơn, với bộ tạo âm phát được sóng sin, sóng vuông hoặc sóng răng cưa. Nếu bạn chỉ có một điện thoại, hãy dùng một máy tính xách tay phát các âm thay cho điện thoại A, bằng bộ tạo âm của chương trình miễn phí Audacity, còn điện thoại ghi phổ. Một chiếc khăn gấp, một thước kẻ, một bút chì và một căn phòng yên tĩnh. Có máy tính để phân tích thì tốt, nhưng không bắt buộc.

*Các bước.*

1. Trải khăn lên bàn. Đặt hai điện thoại lên khăn, thẳng hàng, hai cạnh dưới quay vào nhau và cách nhau \qty{10}{cm}. Đánh dấu chỗ của điện thoại B bằng các vạch bút chì trên một tờ giấy đặt dưới nó.
2. Trên điện thoại A, mở bộ tạo âm. Chọn sóng vuông \qty{200}{Hz}, và để âm lượng của điện thoại ở khoảng một nửa.
3. Trên điện thoại B, mở phổ âm thanh. Nếu nó cho bạn chọn số mẫu, hãy chọn 4096; với 48000 mẫu mỗi giây, các điểm của phổ khi đó cách nhau \qty{11.7}{Hz}. Bật âm, bắt đầu phép đo, dừng nó sau \qty{2}{s}, và lưu dữ liệu.
4. Nhấc điện thoại B lên và đặt lại vào các vạch đánh dấu. Ghi thêm bốn phổ theo cùng cách, tổng cộng năm phổ.
5. Đọc độ cao $P_n$ của vạch ở 200, 600, 1000 và \qty{1400}{Hz} trong mỗi phổ, từ dữ liệu xuất ra hoặc từ đồ thị.
6. Bây giờ chuyển điện thoại A sang sóng sin, giữ nguyên âm lượng, và phát \qty{200}{Hz}. Ghi năm phổ, mỗi lần nhấc điện thoại B lên rồi đặt lại, và đọc độ cao $H_1$ của vạch. Làm như vậy ở 600, 1000 và \qty{1400}{Hz} để có $H_3$, $H_5$ và $H_7$.

Giữ nguyên âm lượng và chỗ của các điện thoại trong suốt các bước. Không dùng ốp che loa hoặc micro.

::: safety
Một sóng vuông nghe chói tai và mang nhiều công suất hơn một sóng sin có cùng đỉnh. Giữ âm lượng ở một nửa hoặc thấp hơn, để các điện thoại xa tai, và dừng lại nếu âm thanh khó chịu. Báo cho những người ở gần trước khi bạn bắt đầu.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng tôi tạo ra chúng bằng một mô hình của loa điện thoại, vốn phát kém các tần số thấp, và của micro điện thoại. Mỗi lần đặt lại điện thoại B thêm vào một độ tản mạn 4 phần trăm. Chương trình của @fig:fsr-lab-ratios cho cùng các số ấy mỗi lần chạy. Hãy dùng số đo của chính bạn.

*Phổ.* @fig:fsr-lab-spectrum cho thấy một phổ của sóng vuông. Các vạch nằm ở các bội lẻ của \qty{200}{Hz}, đúng như dự đoán của chuỗi. Nhưng vạch cao nhất là hoạ âm 3, và hoạ âm cơ bản nằm dưới nó 10,1 dB. Trong khi đó, theo @eq:fsr-decibels, hoạ âm 3 của một sóng vuông phải nằm dưới hoạ âm cơ bản 9,5 dB. Các vạch nhỏ ở các hoạ âm chẵn, thấp hơn hoạ âm 3 từ 36 đến 41 dB, là do loa gây ra: sóng vuông không có chúng.

::: figure fig:fsr-lab-spectrum {fig=f3-14-lab-spectrum width=0.8}
Số đọc mô phỏng của @lab:fsr-square-wave: một phổ của sóng vuông \qty{200}{Hz} trên màn hình điện thoại B, tính bằng đêxiben dưới vạch cao nhất. Các con số cho biết hoạ âm của mỗi vạch. Các hoạ âm lẻ (màu nhấn) là của sóng; hoạ âm cơ bản nằm dưới hoạ âm 3 10,1 dB. Các hoạ âm chẵn (màu xám), gần $-40$ dB, là do loa.
:::

Năm phổ của sóng vuông cho các độ cao sau, theo đơn vị của màn hình:

| Phổ | $P_1$ | $P_3$ | $P_5$ | $P_7$ |
| --- | --- | --- | --- | --- |
| 1 | 11,7 | 37,4 | 27,3 | 17,4 |
| 2 | 12,0 | 38,4 | 28,0 | 17,9 |
| 3 | 11,4 | 36,7 | 26,7 | 17,1 |
| 4 | 11,9 | 38,1 | 27,7 | 17,7 |
| 5 | 12,4 | 39,9 | 29,1 | 18,6 |

Các độ cao thay đổi vài phần trăm từ lần đặt này sang lần đặt khác, nhưng các tỉ số trong mỗi phổ gần như không đổi. Lấy $P_n/P_1$ trong mỗi phổ, rồi lấy trung bình của năm giá trị: $P_3/P_1 = 3{,}207(5)$, $P_5/P_1 = 2{,}337(3)$ và $P_7/P_1 = 1{,}493(3)$. Số trong ngoặc là độ lệch chuẩn của năm giá trị chia cho $\sqrt{5}$. Sóng vuông có $1/3$, $1/5$ và $1/7$, nên các số đọc cao gấp khoảng mười lần.

*Chuỗi đo.* Giữa con số trong điện thoại A và con số trên màn hình của điện thoại B là loa, không khí, micro và chương trình. Chuỗi này cho một số tần số đi qua tốt hơn các tần số khác. Ta dùng các sóng sin để đo nó: các sóng sin đều có cùng cài đặt, nên độ cao $H_n$ cho biết chuỗi cho tần số $nf$ đi qua tốt tới đâu. Với các sóng sin ta có:

| Phổ | $H_1$ | $H_3$ | $H_5$ | $H_7$ |
| --- | --- | --- | --- | --- |
| 1 | 9,52 | 85,6 | 103 | 96,8 |
| 2 | 8,94 | 93,0 | 106 | 98,7 |
| 3 | 9,14 | 90,0 | 107 | 95,9 |
| 4 | 8,78 | 90,4 | 107 | 99,4 |
| 5 | 9,41 | 89,7 | 107 | 93,9 |
| trung bình | 9,16(14) | 89,7(12) | 106,0(8) | 96,9(10) |

Chuỗi cho \qty{200}{Hz} đi qua thấp hơn \qty{1000}{Hz} 21,3 dB, tức là yếu hơn gần mười hai lần về biên độ (@fig:fsr-lab-ratios a). Một loa nhỏ không đẩy được đủ không khí ở các tần số thấp. Micro, căn phòng và vị trí của mỗi vạch giữa hai điểm của phổ cũng ảnh hưởng tới $H_n$. Chúng ảnh hưởng tới $P_n$ y như vậy, nên một phép chia loại bỏ tất cả cùng một lúc.

*Các biên độ.* Chia mỗi tỉ số cho tỉ số của chuỗi đo:
$$ \frac{A_n}{A_1} = \frac{P_n/P_1}{H_n/H_1} . $$ {#eq:fsr-lab-ratio}
Ta được $A_3/A_1 = 0{,}327(7)$, $A_5/A_1 = 0{,}202(3)$ và $A_7/A_1 = 0{,}141(3)$. Các sai số này do sai số của $P_n/P_1$, $H_1$ và $H_n$ gây ra, cộng theo bình phương. Các tỉ số của sóng, 0,333; 0,200 và 0,143, nằm cách kết quả 0,9; 0,6 và 0,7 độ bất định (@fig:fsr-lab-ratios b).

::: figure fig:fsr-lab-ratios {fig=f3-14-lab-ratios width=1}
Số đọc mô phỏng của @lab:fsr-square-wave. (a) Chuỗi gồm loa và micro: độ cao trung bình của một sóng sin ở mỗi tần số, tính bằng đêxiben dưới độ cao ở \qty{1000}{Hz}, với sai số của các giá trị trung bình. (b) Các tỉ số $A_n/A_1$ trên trục log-log: đọc thẳng từ phổ (các vòng tròn rỗng), và sau khi chia cho chuỗi đo theo @eq:fsr-lab-ratio (các chấm có thanh sai số), so với đường $1/n$ của sóng vuông.
:::

*Kiểm tra.* Nếu bộ tạo âm cho sóng vuông và sóng sin cùng một đỉnh, như mọi bộ tạo âm số, thì hoạ âm cơ bản của sóng vuông bằng $4/\pi = 1{,}273$ lần sóng sin, theo @eq:fsr-square-series. Các số đọc cho $P_1/H_1 = 11{,}88/9{,}16 = 1{,}30(3)$, cách $4/\pi$ 0,9 độ bất định.

*Kết quả.* Sau khi chia cho chuỗi đo, các hoạ âm 3, 5 và 7 của sóng vuông bằng 0,327(7), 0,202(3) và 0,141(3) lần hoạ âm cơ bản, phù hợp với $1/n$. Các hoạ âm chẵn thấp hơn hoạ âm 3 trên 36 dB.

*Bài thực hành cho thấy gì.* Phổ đo được là nguồn nhân với đáp ứng của chuỗi đo. Ở đây chuỗi đo làm các tỉ số thay đổi mười lần, và nếu không có các sóng sin, bạn sẽ tưởng chuỗi Fourier sai. Tai bạn thì không bị đánh lừa: suốt thời gian đó bạn nghe một âm \qty{200}{Hz}, dù vạch ở \qty{200}{Hz} yếu nhất trong bốn vạch. Các bài @exr:fsr-lab-predict, @exr:fsr-lab-sawtooth và @exr:fsr-lab-bins đi tiếp từ bài thực hành này.

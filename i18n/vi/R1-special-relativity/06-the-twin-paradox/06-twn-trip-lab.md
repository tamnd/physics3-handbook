---
title: "Thực hành: thời gian riêng của một chuyến đi bộ"
source: content/R1-special-relativity/06-the-twin-paradox/06-twn-trip-lab.md
source_hash: "cc737328"
translator: agent
reviewed_by: ""
---

Mọi chuyến đi bắt đầu và kết thúc ở nhà đều là một nghịch lí cặp song sinh nhỏ. Bạn rời người ở nhà, một đồng hồ để yên ở cửa, rồi quay về với nó. Trong bài thực hành này, một điện thoại ghi lại một chuyến đi bộ theo một vòng, và bạn tính xem đồng hồ của chính bạn chậm hơn hay nhanh hơn đồng hồ ở nhà bao nhiêu. Không đồng hồ nào bạn có thể thấy được chênh lệch ấy. Bài thực hành đo chuyến đi bộ, còn độ lệch được tính ra từ đó.

::: lab lab:twn-trip (Thời gian riêng của một chuyến đi bộ) {kind=home kit=phone}
*Dụng cụ.* Một điện thoại có ứng dụng miễn phí phyphox với thí nghiệm "Location (GPS)". Một vòng đường dài 2 tới \qty{3}{km} bắt đầu và kết thúc ở cửa nhà bạn, có một con dốc hoặc vài tầng cầu thang trên đường nếu tìm được. Một máy tính có Python hoặc một bảng tính. Một điện thoại thứ hai có cảm biến áp suất sẽ có ích, nhưng không bắt buộc.

*Các bước.*

1. Đứng ở cửa, nơi nhìn thoáng lên bầu trời. Mở "Location (GPS)" trong phyphox, và chờ cho tới khi độ chính xác mà nó hiển thị còn khoảng \qty{5}{m} hoặc không tốt lên nữa.
2. Nếu có điện thoại thứ hai, hãy bắt đầu thí nghiệm "Pressure" của nó ngay lúc này. Ở gần mặt đất, áp suất giảm khoảng \qty{1}{hPa} cho mỗi \qty{8.5}{m} độ cao.
3. Bắt đầu ghi, đi hết vòng với nhịp bước quen thuộc của bạn, nghỉ hai phút ở điểm cao nhất, rồi dừng ghi ở cửa.
4. Xuất dữ liệu thành một tệp CSV. Mỗi hàng chứa thời gian $t$ tính bằng giây, vĩ độ và kinh độ, độ cao $h$, tốc độ $v$ và độ chính xác.
5. Với mỗi hàng $i$, lấy $\Delta t_i = t_{i+1} - t_i$. Cộng phần của tốc độ, $\sum v_i^2\,\Delta t_i/2c^2$, và phần của độ cao, $\sum g\,(h_i - h_0)\,\Delta t_i/c^2$, với $h_0$ là độ cao ở cửa. Đồng hồ của bạn chậm hơn đồng hồ ở nhà một lượng bằng phần thứ nhất và nhanh hơn một lượng bằng phần thứ hai.
6. Tìm xem sai số của độ cao trung bình phải lớn cỡ nào thì mới làm phần của độ cao thay đổi một lượng bằng chính nó. So sai số ấy với độ chính xác của các độ cao trong bản ghi của bạn, và với các độ cao suy ra từ áp suất nếu bạn có.

::: safety
Đi trên lối đi bộ và vỉa hè, và chỉ qua đường ở những chỗ bạn vẫn qua khi không cầm điện thoại. Nhìn đường bạn đi, đừng nhìn điện thoại; nó vẫn ghi khi nằm trong túi.
:::
:::

## Cái gì được đo và cái gì được tính

Điện thoại đo thời gian, vị trí, độ cao và tốc độ. Mọi thứ còn lại đều được tính, qua hai bước. Nhịp của đồng hồ của bạn suy ra từ @eq:twn-flight. Khi thay hệ quy chiếu của tâm Trái Đất bằng hệ quy chiếu của mặt đất, nhịp ấy chậm đi $v^2/2c^2$ và nhanh thêm $gh/c^2$. Sự tự quay của Trái Đất tác động như nhau lên bạn và lên đồng hồ ở nhà, và trên một vòng ngắn nó thêm vào chưa tới một femtô giây. Độ lệch khi ấy là tổng của nhịp dọc theo bản ghi.

@fig:twn-lab cho thấy một bản ghi mô phỏng của một vòng dài \qty{2.3}{km} trong 30 phút, với một con dốc cao \qty{24}{m}.

::: figure fig:twn-lab {fig=r1-06-lab width=1}
Số liệu mô phỏng, không phải số đo. Bản ghi của một chuyến đi bộ theo một vòng, cứ mười giây một chấm. (a) Tốc độ tính bằng mét trên giây theo thời gian tính bằng phút. Người đi bộ đi \qty{8}{min} trên đường bằng với tốc độ \qty{1.45}{m/s}, leo dốc \qty{6}{min} với tốc độ \qty{1.10}{m/s}, nghỉ \qty{2}{min} trên đỉnh, xuống dốc \qty{5}{min} với tốc độ \qty{1.30}{m/s} và đi về nhà trên đường bằng với tốc độ \qty{1.50}{m/s}. (b) Độ cao so với cửa nhà tính bằng mét, tản ra vài mét quanh đường của con dốc.
:::

::: example ex:twn-lab (Độ lệch của chuyến đi bộ)
*Bài toán.* Đọc bản ghi của @fig:twn-lab thành năm đoạn, với tốc độ trung bình của mỗi đoạn và độ cao trung bình của nó so với cửa nhà.

| Đoạn | Thời gian, s | Tốc độ, m/s | Độ cao trung bình, m |
| --- | --- | --- | --- |
| Đi ra trên đường bằng | 0 tới 480 | 1,45 | 0 |
| Leo dốc | 480 tới 840 | 1,10 | 12 |
| Trên đỉnh | 840 tới 960 | 0 | 24 |
| Xuống dốc | 960 tới 1260 | 1,30 | 12 |
| Về nhà trên đường bằng | 1260 tới 1800 | 1,50 | 0 |

Tìm độ chậm đi do tốc độ, độ nhanh thêm do độ cao, và số chỉ của đồng hồ người đi bộ so với đồng hồ ở nhà lúc kết thúc.

*Lời giải.* Với tốc độ, $\sum v^2\,\Delta t = 1{,}45^2 \times 480 + 1{,}10^2 \times 360 + 1{,}30^2 \times 300 + 1{,}50^2 \times 540$. Tổng ấy bằng $1009{,}2 + 435{,}6 + 507{,}0 + 1215{,}0 = \qty{3166.8}{m^2/s}$. Chia cho $2c^2$,

$$
\frac{3166.8}{1.79751 \times 10^{17}} = \qty{1.762e-14}{s} ,
$$

tức là chậm đi \qty{17.6}{fs}. Với độ cao, $\sum h\,\Delta t = 12 \times 360 + 24 \times 120 + 12 \times 300 = \qty{10800}{m.s}$. Với $g = \qty{9.81}{m/s^2}$,

$$
\frac{9.81 \times 10\,800}{8.98755 \times 10^{16}} = \qty{1.1788e-12}{s} ,
$$

tức là nhanh thêm \qty{1178.8}{fs}. Về tới cửa, đồng hồ của người đi bộ nhanh hơn $1178{,}8 - 17{,}6 = \qty{1161.2}{fs}$, khoảng \qty{1.16}{ps}.

*Kiểm tra.* Độ cao trung bình trong 30 phút là $10\,800/1800 = \qty{6}{m}$. Một đồng hồ ở yên tại độ cao \qty{6}{m} trong \qty{1800}{s} nhanh thêm $9{,}81 \times 6 \times 1800/(8{,}98755 \times 10^{16}) = \qty{1.179e-12}{s}$, đúng như trên.
:::

Con dốc thắng với tỉ lệ 67 lần. Ở tốc độ đi bộ, $v^2/2c^2$ vào khoảng $10^{-17}$, trong khi mỗi mét độ cao cho $1{,}1 \times 10^{-16}$. Các độ cao lấy từ vệ tinh tản ra vài mét, và một sai số \qty{6}{m} ở độ cao trung bình có thể làm kết quả tăng gấp đôi hoặc triệt tiêu nó. Vì vậy phần của độ cao chỉ tốt bằng các độ cao, và áp suất cho các độ cao tốt hơn.

Không đồng hồ nào bạn có thể kiểm tra được kết quả này. Điện thoại ghi thời điểm của các số đo tới mili giây, thô hơn \qty{1}{ps} tới $10^9$ lần. Ngay cả một đồng hồ xesi, giữ giờ chính xác tới vài nanô giây mỗi ngày, cũng trôi đi một phần mười nanô giây hoặc hơn trong nửa giờ. Đồng hồ quang học thì làm được. Năm 2010, một cặp đồng hồ như thế trong một phòng thí nghiệm đã cho thấy một đồng hồ chạy chậm đi khi được di chuyển với tốc độ dưới \qty{10}{m/s}, và chạy nhanh lên khi được nâng cao chưa tới \qty{1}{m} [@chou2010]. Vậy bài thực hành đo chuyến đi bộ, rồi tính thời gian riêng từ đó. Phép tính ấy chính là phép tính mà các đồng hồ năm 1971 đã kiểm chứng.

::: check chk:twn-trip-lab
1. Trong @ex:twn-lab, đoạn nào của chuyến đi bộ góp nhiều nhất vào độ chậm đi do tốc độ?
2. Vì sao lúc nghỉ trên đỉnh không góp gì vào độ chậm đi do tốc độ, nhưng mỗi giây lại nhanh thêm do độ cao nhiều hơn mọi đoạn khác?
3. Một người sống trên đỉnh một ngọn đồi và đi bộ một vòng xuống thung lũng rồi trở lên. Đồng hồ của người ấy về tới nhà nhanh hơn hay chậm hơn đồng hồ ở nhà?
:::

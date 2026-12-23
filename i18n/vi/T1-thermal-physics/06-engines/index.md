---
title: Động cơ nhiệt
source: content/T1-thermal-physics/06-engines/index.md
source_hash: "46e6e446"
translator: agent
reviewed_by: ""
---

::: figure fig:eng-opening {fig=t1-06-opening width=1}
Năng lượng của nhiên liệu đi về đâu trong bốn loại động cơ. Phần tô màu của mỗi thanh là công mà động cơ sinh ra, phần màu xám là nhiệt lượng nó thải vào không khí hay xuống sông. Năm 1767, Smeaton đo mười lăm máy kiểu Newcomen, và máy của Watt tốt hơn khoảng năm lần [@thurston1878]. Hai nhà máy điện là giá trị trung bình của các nhà máy điện than và các nhà máy điện khí chu trình hỗn hợp ở Hoa Kì năm 2025 [@eia2025].
:::

Năm 1767, kĩ sư John Smeaton đi xem mười lăm máy hơi nước bơm nước ra khỏi các mỏ than gần Newcastle. Cứ đốt một giạ than, các máy ấy nâng trung bình 5,6 triệu pao nước lên cao một bộ [@thurston1878]. Như vậy là chưa tới một phần trăm năng lượng của than. Một thế hệ sau, máy của James Watt tốt hơn khoảng năm lần. Nhà máy điện khí ngày nay biến gần một nửa năng lượng của nhiên liệu thành điện năng (@fig:eng-opening).

Ô tô còn kém hơn nhà máy ấy. Xe đốt xăng, nhưng chưa tới một phần ba năng lượng của xăng được dùng để đẩy xe đi. Phần còn lại thoát ra dưới dạng nhiệt, qua két nước làm mát và ống xả. Hai trăm năm mươi năm kĩ thuật đã nâng tỉ lệ ấy từ một phần trăm lên khoảng một nửa, và không hơn được nữa. Vì sao không động cơ nào dùng được hết năng lượng của nhiên liệu?

Chương này trả lời bằng vật lí của chính động cơ. Động cơ lấy nhiệt từ một vật nóng, biến một phần thành công và nhả phần còn lại cho một vật lạnh. Nó làm như vậy lặp đi lặp lại, theo một chu trình. Mục đầu tiên dựng nên bức tranh này và định nghĩa hiệu suất. Sau đó ta theo một khối khí đi qua chu trình của ba loại động cơ thật: động cơ xăng, động cơ diesel và động cơ Stirling, loại chạy được trên một cốc nước nóng. Chu trình Carnot đặt ra giới hạn cho mọi động cơ chạy giữa hai nhiệt độ. Tiếp theo là các nhà máy điện thật, được so với giới hạn ấy. Chương kết thúc bằng bài thực hành với một động cơ Stirling đồ chơi.

Chương này dùng nguyên lí thứ nhất, công $W = -\int p\,\mathrm{d}V$ và đường đẳng nhiệt của Chương 3. Nó cũng dùng nhiệt dung đẳng tích $C_V$, tỉ số $\gamma$ và đường đoạn nhiệt của Chương 4.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả động cơ nhiệt như một chu trình chạy giữa hai nguồn nhiệt, và dùng hiệu suất $\eta = W_\mathrm{out}/Q_\mathrm{h}$ của nó;
- tính công và hiệu suất của chu trình Otto, chu trình Diesel và chu trình Stirling với khí lí tưởng;
- suy ra hiệu suất của chu trình Carnot, $1 - T_\mathrm{c}/T_\mathrm{h}$, và dùng nó làm giới hạn cho mọi động cơ chạy giữa hai nhiệt độ;
- so các nhà máy điện thật với giới hạn Carnot và với hiệu suất ở công suất lớn nhất, dựa trên số liệu của EIA;
- đo tốc độ quay của một động cơ Stirling đồ chơi theo độ chênh nhiệt độ làm nó chạy.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu sau trước. Nếu trả lời sai, hãy đọc lại @sec:hwk-first-law và @sec:hwk-pv-work, hoặc @sec:cal-cp-cv.

::: check chk:eng-ready
1. Một khối khí nhận \qty{300}{J} nhiệt lượng và sinh công \qty{120}{J} lên pit-tông. Tìm độ biến thiên nội năng của khí.
2. \qty{0.10}{mol} khí lí tưởng nở ra ở nhiệt độ không đổi \qty{400}{K}, từ \qty{1.0}{L} đến \qty{3.0}{L}. Tìm nhiệt lượng khí nhận vào.
3. Không khí ở \qty{300}{K} bị nén nhanh, không có nhiệt thoát ra, còn một phần năm thể tích. Tìm nhiệt độ của nó, với $\gamma = 1{,}40$.
4. Tìm nhiệt dung đẳng tích của \qty{0.20}{mol} không khí.
5. Một khối khí đi hết một đường kín trên giản đồ $p$-$V$ theo chiều kim đồng hồ. Khí sinh công thực lên môi trường xung quanh, hay môi trường sinh công thực lên khí?
:::

## Dự đoán

Trước khi đọc tiếp, hãy xem @fig:eng-predict. Một động cơ đồ chơi đặt trên cốc nước nóng và quay. Bây giờ đặt nó lên một bát nước đá. Nó sẽ đứng yên, quay theo chiều cũ, hay quay theo chiều ngược lại? Hãy ghi lại dự đoán của bạn. @lab:eng-stirling sẽ cho câu trả lời.

::: figure fig:eng-predict {fig=t1-06-predict width=0.8}
Động cơ Stirling đồ chơi trong phòng ở \qty{21}{°C}. (a) Đặt trên cốc nước \qty{80}{°C}, bánh đà của nó quay. (b) Cũng động cơ ấy đặt trên bát nước đá ở \qty{0}{°C}.
:::

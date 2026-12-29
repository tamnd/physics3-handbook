---
title: Lí thuyết nhiễu loạn không phụ thuộc thời gian
source: content/Q2-quantum-mechanics/11-perturbation-theory/index.md
source_hash: "a1aa5c7b"
translator: agent
reviewed_by: ""
---

::: figure fig:ptb-opening {fig=q2-11-opening width=1}
Vạch đỏ của hiđrô, tính cho một ngọn đèn ở nhiệt độ phòng. (a) Nhìn qua một máy quang phổ đơn giản. (b) Nhìn qua một dụng cụ sắc nét gấp trăm lần. Đường đứt nét cho thấy lí thuyết của Chương 8 đặt vạch ở đâu.
:::

Nhìn một ngọn đèn hiđrô qua cách tử, bạn thấy một vạch đỏ. Nhìn lại bằng một dụng cụ tốt, và đó là hai vạch nằm sát nhau, @fig:ptb-opening. Chúng chỉ cách nhau $\qty{0.014}{nm}$, tức là một phần 46 000 của bước sóng. Năm 1887, Albert Michelson và Edward Morley nhận ra rằng ánh sáng đỏ của hiđrô không thể là một sóng duy nhất [@michelson1887b].

Chương 8 đã giải nguyên tử hiđrô một cách chính xác. Lời giải cho một vạch ở đây, chứ không phải hai. Nó còn đặt vạch này sai chỗ, lệch khoảng một phần 100 000. Trong bài thực hành của Chương 8, bạn đã gặp chính sai lệch ấy ở các mức (@lab:hyd-levels). Ở Q1, nó là phần còn dư lại ở cuối cột mốc (@tbl:bhr-milestone). Một phép tính không có lỗi nào lại cho đáp số sai. Vậy phương trình mà ta đã giải hẳn đã bỏ sót điều gì đó.

Phần bị sót thì nhỏ. Đó là một số hạng của năng lượng mà ta đã không viết ra, chỉ bằng khoảng một phần một trăm nghìn của các số hạng khác. Thêm nó vào, phương trình không còn lời giải gọn gàng nào nữa. Bạn có phải làm lại từ đầu, với một phương trình mới và khó hơn không?

Không cần. Một số hạng nhỏ làm đáp số thay đổi một lượng nhỏ, và bạn tính được lượng ấy từ đáp số cũ. Phương pháp này gọi là lí thuyết nhiễu loạn. Gần như mọi điều các nhà vật lí tính về nguyên tử, phân tử và tinh thể thật đều dùng nó dưới một dạng nào đó. Chỉ một số ít bài toán có lời giải chính xác viết ra được. Mọi bài toán khác là hàng xóm của số ít ấy.

Mục 1 lấy một bài toán mà bạn có được cả hai, lời giải chính xác và lời đoán nhanh, rồi so chúng với nhau (@sec:ptb-small). Mục 2 biến lời đoán thành một quy tắc. Thay đổi đầu tiên của một mức là giá trị trung bình của số hạng nhỏ (@sec:ptb-first). Mục 3 đi thêm một bước. Các mức đẩy nhau ra, và một nguyên tử trong điện trường trở thành một lưỡng cực nhỏ (@sec:ptb-second). Mục 4 hỏi bạn có thể tin phương pháp đến đâu, và gặp một điều bất ngờ. Càng thêm số hạng, đáp số lại có thể càng tệ đi (@sec:ptb-test).

Quy tắc ấy hỏng ở nơi nhiều trạng thái chung một mức. Khi đó, trước hết bạn phải tìm ra các trạng thái đúng, và một hạt cát trên mặt trống cho thấy cách tìm (@sec:ptb-degenerate). Hiđrô có những mức như thế, nên điện trường tách chúng ra theo một kiểu riêng (@sec:ptb-stark). Cuối cùng, bạn đưa được vào những gì còn thiếu: tốc độ lớn của electron và từ tính của spin (@sec:ptb-fine). Từ trường tách các mức thêm một lần nữa (@sec:ptb-zeeman). Trong bài thực hành, bạn so các vạch Balmer với các vạch đo được, từng bước một (@lab:ptb-balmer). Đó là cột mốc của tập này.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm thay đổi bậc một của một mức, là giá trị trung bình của số hạng nhỏ;
- tìm thay đổi của một trạng thái, và nói được nó nhận thêm những trạng thái nào khác;
- tìm độ dịch bậc hai của một mức, và nói được vì sao ở bậc này mức thấp nhất luôn đi xuống;
- so phương pháp với một kết quả chính xác, và biết khi nào nó hỏng;
- chọn các trạng thái đúng khi nhiều trạng thái chung một mức;
- tính xem điện trường tách mức $n = 2$ của hiđrô ra thế nào;
- tính cấu trúc tinh tế của hiđrô ở bậc một;
- so các vạch Balmer đã hiệu chỉnh với các vạch đo được.

## Kiến thức cần có

Bạn cần cái hộp và các trạng thái của nó (@eq:sst-box), và cách viết một trạng thái thành tổng của chúng. Trong tổng ấy, mỗi biên độ là một độ chồng phủ, tính bằng một tích phân (@eq:sst-overlap). Từ Chương 4, bạn cần cái thang của dao động tử (@eq:qho-neighbours) và trung bình của $x^4$ (@eq:qho-x4). Chương 5 đã cho bạn các dấu ngoặc, các bảng số và giá trị riêng của chúng (@eq:brk-elements, @eq:brk-det). Từ Chương 7, bạn cần các giá trị của mômen động lượng (@eq:agm-values). Từ Chương 8, bạn cần các mức của hiđrô và các giá trị trung bình của $1/r$ và $1/r^2$ (@eq:hyd-levels, @eq:hyd-one-over-square). Với các mục cuối, bạn cần spin (@eq:spn-larmor, @eq:spn-scalar). Chuỗi luỹ thừa có trong math3:N1, và giá trị riêng của ma trận khối có trong math3:A1.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Một electron ở trong một cái hộp. Bạn đặt một cái gờ nhỏ lên sàn, ngay chính giữa. Cái gờ nâng mức nào lên nhiều nhất: mức thứ nhất, thứ hai hay thứ ba? Mức nào gần như không nhận ra nó?
2. Một bậc nhỏ nâng sàn ở nửa bên phải của hộp lên. Sau đó, nếu electron ở trạng thái thấp nhất, người ta gặp nó ở phía nào thường xuyên hơn?
3. Hai mức nằm sát nhau, và một số hạng nhỏ mới nối các trạng thái của chúng. Hai mức tiến lại gần nhau hay rời xa nhau?
4. Bạn tính một hiệu chỉnh nhỏ, rồi hiệu chỉnh của hiệu chỉnh, và cứ thế tiếp tục. Mỗi bước có làm đáp số tốt hơn không?
5. Một nguyên tử hiđrô ở trạng thái cơ bản nằm trong điện trường. Năng lượng của nó tăng, giảm hay giữ nguyên?
6. Một mặt trống vuông có hai kiểu rung khác nhau với cùng một độ cao âm. Một hạt cát dính vào mặt trống. Điều gì xảy ra với hai âm?
7. Electron trong hiđrô chuyển động với khoảng một phần trăm tốc độ ánh sáng. Điều này nâng các mức của nó lên hay hạ chúng xuống?
8. Ở Chương 8, hai trạng thái 2s và 2p của hiđrô có cùng năng lượng. Khi bạn nhìn kĩ, chúng có còn như vậy không?

---
title: Đạo hàm và nội suy
source: content/F5-computational-physics/04-derivatives-and-interpolation/index.md
source_hash: "c2647468"
translator: agent
reviewed_by: ""
---

::: figure fig:drv-opening {fig=f5-04-opening width=1}
Usain Bolt trong trận chung kết 100 m của Giải vô địch thế giới ở Berlin, ngày 16 tháng 8 năm 2009 [@graubner2011]. (a) Các thời điểm, tính từ tiếng súng, mà anh đi qua các mốc 10 m. Điểm ở 0 m là thời gian phản xạ 0,146 s của anh, lúc anh rời bàn đạp. (b) Tốc độ trung bình trên mỗi đoạn 10 m, vẽ ở giữa đoạn đó. Các vạch cho độ bất định chuẩn suy ra từ 0,02 s của mỗi thời điểm. Điểm rỗng là tốc độ cao nhất của anh, 12,34 m/s ở 67,9 m, lấy từ số liệu laser của cùng cuộc đua.
:::

Ngày 16 tháng 8 năm 2009, Usain Bolt chạy 100 m trong 9,58 s, một kỉ lục thế giới đến nay vẫn chưa bị phá. Một nhóm các nhà cơ sinh học theo dõi cuộc đua bằng các thiết bị laser. Họ công bố thời điểm mỗi vận động viên trong trận chung kết đi qua từng mốc 10 m [@graubner2011]. @fig:drv-opening (a) cho các thời điểm của Bolt. Đó là các vị trí và thời điểm, không có tốc độ nào trong số đó. Thế nhưng huấn luyện viên lại hỏi về tốc độ. Ở mốc 50 m Bolt chạy nhanh đến đâu? Anh đạt tốc độ cao nhất ở đâu, và anh có chậm lại trước vạch đích không?

Tốc độ là một đạo hàm, $v = \mathrm{d}x/\mathrm{d}t$. Số liệu không cho công thức nào của $x(t)$, chỉ cho mười một cặp số. Thứ nó cho ngay là một tốc độ trung bình. Bolt qua mốc 40 m lúc 4,64 s và mốc 50 m lúc 5,47 s. Anh chạy 10 m đó trong 0,83 s, với tốc độ trung bình 12,05 m/s. Từ 50 m tới 60 m anh mất 0,82 s, trung bình 12,20 m/s. @fig:drv-opening (b) cho cả mười tốc độ trung bình. Chúng tăng nhanh trong 30 m đầu, đi ngang gần 12,2 m/s, rồi giảm một chút trong 20 m cuối.

Số nào là tốc độ ở mốc 50 m? Số thứ nhất là trung bình trên 10 m trước mốc, số thứ hai là trung bình trên 10 m sau mốc. Cả hai đều là *thương sai phân*, tức độ biến thiên của $x$ chia cho độ biến thiên của $t$, và không số nào là đạo hàm. Một đoạn ngắn hơn sẽ đưa thương sai phân lại gần đạo hàm hơn. Nhưng mỗi thời điểm có độ bất định 0,02 s. Trên 10 m, điều đó làm tốc độ trung bình có độ bất định 0,4 m/s. Trên 1 m, độ bất định sẽ vào khoảng 4 m/s, bằng một phần ba chính tốc độ đó.

Mâu thuẫn ấy vẫn xuất hiện cả khi không có phép đo nào. Lấy một hàm mà máy tính tính được tới 16 chữ số, rồi thu nhỏ bước của một thương sai phân. Lúc đầu thương sai phân tốt dần lên, rồi nó lại tệ đi, vì các giá trị tính được đã bị làm tròn. Vì thế chương này đặt ra hai câu hỏi. Làm sao tìm vận tốc từ các vị trí được lấy mẫu 100 lần mỗi giây? Và vì sao kết quả lại tệ đi khi bước nhỏ hơn?

Chương này xây dựng các công cụ theo thứ tự. @sec:drv-differences lập các sai phân tiến, lùi và trung tâm, rồi tìm sai số của chúng từ định lí Taylor. @sec:drv-best-step thêm sai số làm tròn và tìm bước làm tổng sai số nhỏ nhất. @sec:drv-richardson kết hợp nhiều bước để khử số hạng sai số chính, và ước lượng bậc của một phương pháp từ các kết quả của nó. @sec:drv-interpolation cho các đa thức và spline đi qua những điểm cho trong bảng, và đặt câu hỏi Bolt chạy nhanh nhất ở đâu. @sec:drv-noisy-data lấy đạo hàm của số liệu có nhiễu và chọn bước theo nhiễu. Bài thực hành ở @sec:drv-phone-lab tìm một vận tốc từ gia tốc kế của điện thoại.

## Mục tiêu

Học xong chương này, bạn có thể:

- ước lượng đạo hàm cấp một bằng sai phân tiến, lùi và trung tâm, và đạo hàm cấp hai bằng sai phân trung tâm cấp hai;
- cho biết sai số của mỗi sai phân từ định lí Taylor, kèm bậc của nó theo bước và các điều kiện để nó đúng;
- chặn sai số làm tròn của một sai phân, và chọn bước cân bằng nó với sai số cắt cụt;
- cải thiện một sai phân bằng phép ngoại suy Richardson, và ước lượng bậc của một phương pháp từ kết quả của nó ở ba bước;
- tìm tốc độ của vận động viên từ các thời điểm qua mốc, kèm độ bất định có tính hiệp phương sai của thời điểm dùng chung;
- dựng một đa thức hay một spline qua các điểm cho trong bảng, và cho biết khi nào một đa thức qua nhiều điểm cho kết quả sai;
- lấy đạo hàm của số liệu có nhiễu, và chọn bước cho nó dựa vào nhiễu;
- đo một vận tốc bằng các cảm biến của điện thoại, và cho biết độ bất định của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng chuỗi Taylor và epsilon máy $\epsilon_\mathrm{m} = 2^{-52}$ (@sec:flt-floats). Nó cũng dùng sự mất chữ số trong phép trừ (@sec:flt-cancellation) và sự lan truyền độ bất định qua một công thức. Hãy thử trả lời các câu hỏi sau.

::: check chk:drv-ready
1. Viết chuỗi Taylor của $f(x + h)$ quanh $x$ tới số hạng chứa $h^3$.
2. Một giá trị `float64` làm tròn đúng của $\sin 1 = 0{,}8415$ có sai số tương đối không quá $\epsilon_\mathrm{m}/2$. Sai số tuyệt đối của nó có thể lớn đến đâu?
3. Hai số gần 0,84, mỗi số có sai số tuyệt đối tới $10^{-16}$, chênh nhau $10^{-8}$. Sai số tương đối của hiệu của chúng có thể lớn đến đâu?
4. Hai thời điểm có độ bất định chuẩn độc lập, mỗi cái 0,02 s. Độ bất định chuẩn của hiệu của chúng là bao nhiêu?
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Sai phân tiến $(\sin(1 + h) - \sin 1)/h$ ước lượng $\cos 1$. Với $h = 0{,}1$, sai số của nó vào khoảng $-0{,}04$. Với $h = 0{,}01$, sai số của nó vào khoảng bao nhiêu: $-0{,}04$, $-0{,}004$ hay $-0{,}0004$? (2) Có bước $h$ nào để thương sai phân tính được bằng $\cos 1$ tới cả 16 chữ số không? (3) Hai tốc độ trung bình dùng chung thời điểm ở mốc 50 m. Nếu lấy trung bình của chúng, độ bất định của trung bình đó lớn hơn hay nhỏ hơn so với khi hai tốc độ độc lập? @sec:drv-differences và @sec:drv-best-step cho câu trả lời, và @exr:drv-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.

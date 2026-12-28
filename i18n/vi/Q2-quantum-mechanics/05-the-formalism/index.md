---
title: Bộ khung của cơ học lượng tử
source: content/Q2-quantum-mechanics/05-the-formalism/index.md
source_hash: "64f99f17"
translator: agent
reviewed_by: ""
---

::: figure fig:brk-opening {fig=q2-05-opening width=1}
Những dải phim phân cực trên một cửa sổ sáng. Vạch ngắn trên mỗi dải cho biết trục của nó. (a) Hai tấm phim có trục vuông góc với nhau. Ở chỗ chúng chồng lên nhau, không có ánh sáng đi qua. (b) Một tấm phim thứ ba nằm giữa hai tấm kia, xoay $45°$. Nơi nào nó che ô vuông tối, ánh sáng trở lại. Các độ xám được tính cho phim lí tưởng.
:::

Hãy cầm hai mảnh phim phân cực đặt trước một cửa sổ sáng, mảnh nọ sau mảnh kia. Bây giờ xoay chậm một mảnh. Ô vuông nơi chúng chồng lên nhau tối dần, và khi hai trục vuông góc thì nó đen hẳn. Ta nói hai tấm phim bắt chéo nhau. Rồi hãy luồn một tấm thứ ba vào giữa, xoay $45°$. Nơi nào nó che ô vuông đen, ánh sáng trở lại, @fig:brk-opening.

Thật kì lạ. Trong tấm phim không có ngọn đèn nào. Nó chỉ có thể lấy bớt ánh sáng. Làm sao thêm một tấm phim mà ánh sáng qua được lại nhiều hơn?

Với sóng, câu trả lời rất ngắn, và E1 đã để nó cho bạn làm bài tập (@exr:emw-three-polarizers). Nhưng ánh sáng đến từng photon một, mà photon thì không cắt đôi được. Nó đi qua tấm phim, hoặc không. Vậy tấm phim ở giữa phải làm gì đó với từng photon, để chúng đi qua được chỗ mà trước đó chúng bị chặn lại.

Con đường tới câu trả lời còn đáng giá hơn chính câu trả lời. Nó không cần bước sóng, cũng không cần tích phân. Hai con số là đủ. Vậy mà mọi quy tắc của cơ học lượng tử đều hiện ra trong đó. Ở các chương đầu, mỗi hệ có một hàm sóng, và mỗi câu hỏi có một phép tính riêng. Bây giờ ta tìm xem các phép tính ấy có gì chung. Một trạng thái là một mũi tên. Xác suất của một kết quả là bình phương của một hình chiếu. Một đại lượng đo được là một ma trận, và các kết quả có thể có là các giá trị riêng của ma trận ấy.

Mục 1 đi theo một photon qua ba tấm phim (@sec:brk-three-films). Mục 2 đặt cho trạng thái của nó một cái tên không phụ thuộc vào góc của các tấm phim. Ở đó ta còn thấy rằng một hàm sóng cũng là một mũi tên (@sec:brk-kets). Mục 3 hỏi trong một trạng thái có bao nhiêu phần của một trạng thái khác (@sec:brk-inner-product). Mục 4 gắn các con số vào kết quả, và gói cả một phép đo vào một bảng số nhỏ (@sec:brk-observables).

Mục 5 hỏi một phép đo để lại gì, và gom mọi quy tắc lên một trang (@sec:brk-measurement). Mục 6 đổi cơ sở, và giải phân tử amoniac bằng bốn con số (@sec:brk-basis). Mục 7 đi từ photon trở về với hạt: vị trí và động lượng cũng là những cơ sở (@sec:brk-continuous). Mục 8 cho trạng thái chuyển động (@sec:brk-time). Sau đó bạn tự tay làm lại phần mở đầu (@sec:brk-films-lab), và mục cuối cùng xem xét bảy ý nghĩ sai (@sec:brk-misconceptions).

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả sự phân cực của một photon bằng hai biên độ, và tính ánh sáng phía sau một dãy phim bất kì;
- viết một trạng thái dưới dạng ket, và tìm các thành phần của nó trong hai cơ sở khác nhau;
- tính tích trong của hai trạng thái có thành phần phức, và đổi nó thành xác suất;
- nói được đại lượng quan sát được là gì, và tìm từ một ma trận các giá trị có thể có cùng xác suất của chúng;
- chứng minh vì sao các giá trị riêng của ma trận Hermite là số thực, và vì sao các vectơ riêng của nó vuông góc với nhau;
- theo dõi một trạng thái qua một hay nhiều phép đo;
- đổi từ cơ sở này sang cơ sở khác, kể cả từ vị trí sang động lượng;
- tìm xem một trạng thái có hai thành phần biến đổi ra sao theo thời gian;
- phát biểu các quy tắc của cơ học lượng tử, và nêu một thí nghiệm làm chỗ dựa cho mỗi quy tắc.

## Kiến thức cần có

Từ E1, bạn cần sự phân cực của ánh sáng và định luật Malus (@eq:emw-malus), còn từ Q1 là photon và quy tắc Born (@law:dbw-born-rule). Từ Chương 1, bạn cần giá trị kì vọng (@eq:wfn-mean), từ Chương 2 là tổng của các trạng thái (@eq:sst-sum) và tích phân chồng phủ (@eq:sst-overlap). Bạn cần biết cộng và nhân số phức. Nếu đã quen với vectơ trong mặt phẳng, bạn đã biết một nửa chương này. Ma trận được giải thích ngay ở chỗ nó xuất hiện. Phần toán đầy đủ nằm trong math3:A1 và math3:A2.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Hai tấm phim bắt chéo nhau, và một tấm thứ ba đứng giữa chúng ở góc $45°$. Bao nhiêu phần ánh sáng ở phía sau tấm thứ nhất đi qua được hết cả dãy?
2. Bạn xoay tấm ở giữa về góc $20°$. Ánh sáng đi qua nhiều hơn hay ít hơn so với góc $45°$? Bạn thấy gì khi nó đứng ở $0°$?
3. Một photon đơn lẻ gặp một tấm phim có trục hợp với hướng của nó góc $45°$. Cái gì đi ra: một photon có nửa năng lượng, một photon nguyên vẹn, hay không có gì?
4. Bạn đặt mười tấm phim vào giữa hai tấm bắt chéo, tấm sau xoay thêm một chút so với tấm trước. Ánh sáng qua được nhiều hơn hay ít hơn so với khi chỉ có một tấm?
5. Bạn mô tả một photon bằng hai con số. Một người bạn dùng những tấm phim khác và viết ra hai con số khác. Có phải một trong hai người đã sai?
6. Một dụng cụ đo chỉ có thể chỉ $+1$ hoặc $-1$. Giá trị trung bình của nó có thể là 0,6 không?
7. Một photon đã đi qua một tấm phim ở $0°$, rồi một tấm ở $45°$. Bây giờ nó có chắc chắn đi qua một tấm thứ hai ở $0°$ không?
8. Một hạt ở trong một trong ba ô. Máy dò đặt ở ô thứ nhất im lặng. Trạng thái của hạt có thay đổi không?
9. Có thể có một cỗ máy làm ra hai photon giống nhau từ một photon, dù hướng của photon ấy là gì không?

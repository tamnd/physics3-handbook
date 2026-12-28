---
title: Giao hoán tử và nguyên lí bất định
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/index.md
source_hash: "450d5718"
translator: agent
reviewed_by: ""
---

::: figure fig:cmt-opening {fig=q2-06-opening width=1}
Một chùm phân tử lớn phía sau một khe. Mỗi chấm là bề rộng đo được của chùm tại máy dò, ứng với một bề rộng của khe [@nairz2002]. Cả hai thang đo đều tăng theo những thừa số bằng nhau. Đường chấm chấm là cái bóng mà những viên bi nhỏ sẽ tạo ra. Đường liền được tính cho sóng. Giá trị nhỏ nhất của nó ứng với một khe rộng chừng $\qty{1.7}{\micro m}$.
:::

Làm thế nào để có một chùm thật mảnh? Hãy lấy một chùm rộng rồi đặt một cái khe chắn đường nó. Khe càng hẹp thì chùm càng mảnh. Cách ấy dùng được với ánh sáng của ngọn đèn trong căn phòng nhiều bụi, và với những hạt đậu lăn qua một kẽ hở.

Năm 2001, một nhóm ở Viên thử cách này với C70, một chiếc lồng rỗng gồm 70 nguyên tử cacbon. Một lò nung ở $\qty{900}{K}$ phóng các phân tử ra, một số có tốc độ $\qty{200}{m/s}$. Chúng đi qua một khe cố định rồi qua khe thứ hai, và bề rộng của khe thứ hai thay đổi được, @fig:cmt-setup. Bề rộng của chùm được đo ở phía sau, cách đó $\qty{1.33}{m}$.

Lúc đầu mọi thứ đúng như mong đợi. Khe $\qty{18.6}{\micro m}$ cho chùm $\qty{40}{\micro m}$. Khe $\qty{7.6}{\micro m}$ cho chùm $\qty{20}{\micro m}$. Rồi chùm không mảnh thêm nữa. Hãy khép khe tiếp, đến một phần mười lăm micrômét, thì chùm lại rộng tới $\qty{42}{\micro m}$, @fig:cmt-opening. Khe hẹp nhất cho chùm rộng nhất.

::: figure fig:cmt-setup {fig=q2-06-setup width=1}
Đường đi của các phân tử, nhìn từ trên xuống và không theo tỉ lệ. Khe thứ nhất rộng $\qty{10}{\micro m}$. Bề rộng $a$ của khe thứ hai thay đổi được. Một chùm laser quét ngang đường đi của các phân tử và đếm chúng. (a) Khe thứ hai rộng. (b) Khe thứ hai hẹp.
:::

Q1 có một câu trả lời ngắn cho chuyện này. Cái khe ấn định vị trí của phân tử, mà vị trí càng xác định thì động lượng càng tản rộng (@thm:wpk-heisenberg). Bạn đã biết hệ thức ấy, $\Delta x\,\Delta p \ge \hbar/2$. Ở đó nó đến từ sóng và biến đổi Fourier của sóng. Chương này tìm ra một gốc rễ sâu hơn, và thật bất ngờ, gốc rễ ấy rất nhỏ. Đó là câu hỏi hai mệnh lệnh có đổi chỗ cho nhau được không. Xoay một quyển sách rồi lật nó. Hoặc lật trước rồi mới xoay. Quyển sách nằm ở hai tư thế khác nhau. Cũng như vậy, "nhân với $x$" và "lấy động lượng" cho hai kết quả khác nhau theo hai thứ tự. Toàn bộ hệ thức bất định nằm trong chỗ khác nhau này.

Con đường mới cho nhiều hơn con đường cũ. Nó dùng được cho hai đại lượng bất kì, không riêng gì vị trí và động lượng. Nó cho biết những đại lượng nào có thể cùng xác định, và cho bạn tên gọi của các trạng thái. Và nó đi kèm một chứng minh gồm năm bước ngắn.

Mục 1 xem các mệnh lệnh theo hai thứ tự, và đặt tên cho chỗ khác nhau giữa chúng (@sec:cmt-order). Mục 2 tìm chỗ khác nhau ấy cho vị trí và động lượng, dòng quan trọng nhất của chương (@sec:cmt-xp). Mục 3 xét trường hợp dễ chịu, khi thứ tự không quan trọng và hai đại lượng cùng xác định một lúc (@sec:cmt-compatible). Mục 4 xét trường hợp còn lại, và chứng minh giới hạn cho hai đại lượng bất kì (@sec:cmt-robertson). Mục 5 hỏi những trạng thái nào xác định đến hết mức mà giới hạn cho phép, và chùm phân tử có thể mảnh đến đâu (@sec:cmt-least). Mục 6 để cho thời gian trôi, và tìm xem cái gì không đổi (@sec:cmt-conserved). Mục 7 giải thích hệ thức của năng lượng và thời gian có nghĩa gì, và không có nghĩa gì (@sec:cmt-energy-time). Ở Mục 8, bạn tìm ra hằng số Planck trong các bề rộng đo được của chùm (@sec:cmt-molecules-lab), còn Mục 9 sửa lại bảy câu sai (@sec:cmt-misconceptions).

## Mục tiêu

Học xong chương này, bạn có thể:

- tính một giao hoán tử, bằng cách cho nó tác dụng lên một hàm hoặc bằng các quy tắc của nó;
- nhìn giao hoán tử mà nói được hai đại lượng nào có thể cùng xác định, và tìm những trạng thái mà ở đó chúng cùng xác định;
- dùng giá trị của nhiều đại lượng làm tên của một trạng thái;
- chứng minh từng bước hệ thức bất định cho hai đại lượng quan sát được bất kì;
- nói được khi nào giới hạn là một con số cố định, và khi nào nó tuỳ thuộc trạng thái;
- tìm những trạng thái chạm tới giới hạn, và giải thích trạng thái nén là gì;
- so sánh hệ thức với chùm phân tử đo được phía sau một khe;
- nhìn một giao hoán tử mà biết những đại lượng nào không đổi theo thời gian;
- nói được hệ thức của năng lượng và thời gian có nghĩa gì, và không có nghĩa gì.

## Kiến thức cần có

Từ Chương 5, bạn cần ket, tích trong (@eq:brk-inner), giá trị trung bình (@eq:brk-mean) và các giá trị riêng của một ma trận (@eq:brk-eigen). Từ Chương 1, bạn cần toán tử động lượng (@eq:wfn-p-operator) và độ tản (@eq:wfn-spread). Quy tắc đạo hàm của một tích được dùng ở mọi mục. Phần toán đứng sau Mục 4 nằm trong math3:A1, Chương 10, và trong math3:A2, Chương 8.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Khe thứ hai rộng $\qty{1.4}{\micro m}$, và bạn mở nó rộng gấp đôi. Chùm tại máy dò hẹp lại hay rộng ra? Nếu bạn mở gấp đôi một khe $\qty{0.07}{\micro m}$ thì sao?
2. Một quyển sách nằm trên bàn. Bạn xoay nó một phần tư vòng trên mặt bàn, rồi nâng mép phía xa về phía mình cho đến khi nó đứng. Nếu làm theo thứ tự ngược lại, nó có ở cùng một tư thế không? Hãy thử.
3. Một photon có hướng $0°$ gặp một tấm phim ở $0°$ và một tấm ở $45°$. Thứ tự nào cho nhiều photon đi qua hơn?
4. Hãy lấy một hàm sóng bất kì. Nhân nó với $x$ rồi lấy đạo hàm. Bây giờ làm theo thứ tự kia, và lấy kết quả thứ nhất trừ kết quả thứ hai. Còn lại gì?
5. Năng lượng và động lượng của một electron có thể cùng xác định không? Hãy nghĩ đến một electron trong không gian trống, và một electron trong hộp.
6. Hai ma trận cho hai tích khác nhau theo hai thứ tự. Liệu vẫn có thể có một trạng thái mà trong đó cả hai đại lượng đều có giá trị chắc chắn không?
7. Giới hạn dưới của tích hai độ tản có phải lúc nào cũng là cùng một con số không?
8. Trạng thái thấp nhất của một chiếc hộp không phải là hàm Gauss. Tích $\Delta x\,\Delta p$ của nó lớn hơn $\hbar/2$ nhiều, hay chỉ một chút?
9. Giả sử bạn được thay cái khe ở đầu chương bằng một thấu kính tuỳ ý. Khi ấy chùm có thể vừa mảnh ở thấu kính, vừa mảnh ở máy dò không?
10. Một bó sóng dao động qua lại trên lò xo. Đại lượng nào sau đây không đổi: vị trí trung bình, năng lượng, phần chồng lên ảnh gương của chính nó?
11. "Trong một thời gian ngắn, một hạt có thể vay một ít năng lượng." Câu này có đúng không?

---
title: Phép biến đổi Lorentz
source: content/R1-special-relativity/04-the-lorentz-transformation/index.md
source_hash: "b176c8d6"
translator: agent
reviewed_by: ""
---

::: figure fig:lrt-opening {fig=r1-04-opening width=1}
Một tên lửa bay qua Trái Đất với tốc độ $0{,}6c$ và phóng về phía trước một tàu thăm dò với tốc độ $0{,}6c$ so với chính nó. Quy tắc Galilei của Chương 1 cộng hai tốc độ lại và cho $1{,}2c$ đối với Trái Đất. Cũng quy tắc ấy đã cho sai tốc độ của ánh sáng ở Chương 2, nên ở đây không thể tin vào nó. Chương này tìm ra quy tắc đúng.
:::

Một tên lửa bay qua Trái Đất với tốc độ $0{,}6c$. Nó phóng về phía trước một tàu thăm dò với tốc độ $0{,}6c$, theo phép đo của chính phi hành đoàn (@fig:lrt-opening). Quy tắc của @eq:gal-velocity cộng hai tốc độ lại và cho $1{,}2c$ đối với Trái Đất. Thế nhưng ở Chương 2, cũng quy tắc ấy đã thất bại với ánh sáng, vốn có tốc độ $c$ trong mọi hệ quy chiếu. Vậy đối với Trái Đất, tàu thăm dò bay nhanh đến đâu? Muốn trả lời, ta cần một quy tắc cho biết vị trí và thời điểm của một sự kiện thay đổi ra sao khi chuyển từ hệ quy chiếu này sang hệ quy chiếu khác.

Chương 2 và Chương 3 đã tìm ra ba quy tắc. Một đồng hồ chuyển động thì chạy chậm, một thanh chuyển động thì ngắn đi, và các đồng hồ trên một đoàn tàu chuyển động thì lệch nhịp nhau. Mỗi quy tắc đến từ một thí nghiệm tưởng tượng riêng, với một đồng hồ ánh sáng, một đồng hồ đi ngang qua hay một đoàn tàu. Chương này gộp cả ba vào một phép biến đổi duy nhất cho tọa độ của một sự kiện, gọi là phép biến đổi Lorentz. Phép biến đổi ấy suy ra từ ba đòi hỏi: ánh xạ là tuyến tính, nguyên lí tương đối được thỏa mãn, và ánh sáng có tốc độ $c$ trong cả hai hệ quy chiếu. Ba quy tắc kia khi đó đều suy ra được từ nó, và quy tắc cộng vận tốc cũng vậy. Năm 1851, Fizeau đã đo quy tắc ấy với ánh sáng truyền trong nước chảy, nửa thế kỉ trước khi thuyết tương đối giải thích được các con số của ông.

Chương dùng phép biến đổi Galilei của Chương 1 (@eq:gal-transformation), hệ số Lorentz (@eq:pst-gamma), sự giãn thời gian (@eq:tdl-dilation) và sự co độ dài (@eq:tdl-contraction). Chương viết phép biến đổi dưới dạng ma trận và dùng tích các ma trận, ma trận nghịch đảo và định thức, lấy từ math3:A1.

## Mục tiêu

Học xong chương này, bạn có thể:

- suy ra phép biến đổi Lorentz từ tính tuyến tính, nguyên lí tương đối và tính không đổi của tốc độ ánh sáng;
- tìm tọa độ của một sự kiện trong một hệ quy chiếu thứ hai, rồi kiểm tra chúng bằng đại lượng $c^2t^2 - x^2$, đại lượng mà hai hệ quy chiếu cùng công nhận;
- suy lại sự giãn thời gian, sự co độ dài và độ trễ của các đồng hồ chuyển động từ phép biến đổi;
- viết một phép chuyển hệ dưới dạng ma trận, tìm ma trận nghịch đảo của nó, và gộp hai phép chuyển hệ thành một;
- cộng các vận tốc dọc theo một đường thẳng, và chứng tỏ rằng hai tốc độ nhỏ hơn $c$ cộng lại cho một tốc độ nhỏ hơn $c$;
- gộp các phép chuyển hệ nhờ độ nhanh, và theo dõi một tên lửa có gia tốc không đổi trong hệ quy chiếu của chính nó;
- tìm sự kéo theo ánh sáng của nước chảy từ quy tắc cộng vận tốc, rồi so với các con số của Fizeau.

## Bạn đã sẵn sàng chưa?

Chương này dùng phép biến đổi Galilei, hệ số Lorentz, hai hiệu ứng của Chương 3 và một chút về ma trận. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:gal-transformation, @sec:pst-light-clock và @sec:tdl-length-contraction, hoặc phần ma trận trong math3:A1.

::: check chk:lrt-ready
1. Viết phép biến đổi Galilei từ $S$ sang một hệ quy chiếu $S'$ chuyển động với vận tốc $v$ dọc theo trục $x$. Phép biến đổi ngược của nó là gì?
2. Tìm $\gamma$ khi $\beta = 0{,}6$ và khi $\beta = 0{,}8$.
3. Một đồng hồ chuyển động với tốc độ $0{,}8c$ trong \qty{10}{\micro s} theo các đồng hồ của phòng thí nghiệm. Đồng hồ ấy chỉ bao nhiêu?
4. Một thanh dài \qty{1.00}{m} khi đứng yên chuyển động với tốc độ $0{,}8c$ dọc theo chiều dài của nó. Trong phòng thí nghiệm, thanh dài bao nhiêu?
5. Nhân ma trận có các hàng $(2, 1)$ và $(1, 1)$ với cột $(1, 3)$. Định thức của ma trận ấy bằng bao nhiêu?
:::

## Dự đoán

Trước khi đọc tiếp, hãy thử đoán về tàu thăm dò của @fig:lrt-opening. Đối với Trái Đất, tốc độ của nó phải lớn hơn $0{,}6c$, vì nó bay về phía trước so với tên lửa. Việc quy tắc Galilei thất bại với ánh sáng gợi ý rằng tốc độ ấy không phải là $1{,}2c$. Nó gần $0{,}6c$ hơn hay gần $c$ hơn? Hãy viết ra một con số kèm lí do. @sec:lrt-matrix tìm câu trả lời đầu tiên từ hai phép chuyển hệ, và mục thứ tư của chương tìm quy tắc cho hai tốc độ bất kì.

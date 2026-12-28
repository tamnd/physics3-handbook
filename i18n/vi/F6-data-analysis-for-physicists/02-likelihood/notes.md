---
title: Ghi chú
source: content/F6-data-analysis-for-physicists/02-likelihood/notes.md
source_hash: "e8de50cd"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Bình phương tối thiểu ra đời trước hàm hợp lí. Adrien-Marie Legendre công bố nó năm 1805 như một quy tắc tiện lợi để tính quỹ đạo sao chổi [@stigler1986]. Carl Friedrich Gauss đưa ra lí do cho nó năm 1809. Ông hỏi định luật sai số nào làm cho trung bình của nhiều số đọc là giá trị có xác suất lớn nhất, và tìm ra phân bố Gauss. Khi đó giá trị có xác suất lớn nhất của mọi tham số chính là giá trị của bình phương tối thiểu. Đó là lập luận của @eq:lik-chi2, đọc theo chiều ngược lại.
:::

::: note {for=history}
Ronald Fisher đề xuất phương pháp của chương này khi còn là sinh viên, trong một bài báo năm 1912 về việc khớp đường cong với các tần số [@aldrich1997]. Khi ấy ông nói về các giá trị có xác suất lớn nhất của tham số. Trong mười năm sau đó, ông dần thấy cách nói ấy sai, vì lí do nêu ở @sec:lik-function. Năm 1921 ông đặt cho đại lượng ấy một tên riêng, likelihood, tức hàm hợp lí, vì nó không phải là xác suất. Bài báo năm 1922 của ông xây dựng trên nó một phương pháp tổng quát [@fisher1922foundations]. Bài báo ấy cũng nêu các tính chất làm cho một ước lượng tốt, mà Chương 3 sẽ gặp.
:::

::: note {for=history}
Karl Pearson đưa ra khi bình phương của ông năm 1900, để kiểm định các số đếm phù hợp với một lí thuyết đến đâu [@pearson1900]. Hai quy tắc cho phương sai của một khoảng, lấy từ số đếm hoặc từ mô hình, đã được dùng song song trong thời gian dài. Năm 1984 Steve Baker và Robert Cousins chỉ cho các nhà vật lí thấy cả hai đều sai thế nào với các khoảng có ít số đếm [@baker1984]. Họ đề xuất hàm hợp lí Poisson của @sec:lik-least-squares ở một dạng cũng dùng được để đánh giá phép khớp. Phần lớn các phép khớp biểu đồ tần số trong vật lí hạt ngày nay làm theo họ.
:::

## Đi tiếp về đâu

Phần còn lại của chương này khớp một đỉnh trên nền phông trực tiếp từ các sự kiện, và đọc một khoảng từ hình dạng của $\ln L$. Chương 3 khớp các mô hình không tuyến tính theo tham số và hỏi một ước lượng có thể tốt đến mức nào. Chương 4 thêm một phân bố tiên nghiệm vào hàm hợp lí và cho một xác suất của tham số, điều mà hàm hợp lí không cho được (@sec:lik-function). Chương 7 biến tỉ số của hai hàm hợp lí thành một phép kiểm định. Chương 8 xử lí những tham số mà câu hỏi không quan tâm, chẳng hạn mức phông, thông qua hàm hợp lí profile.

Hợp lí cực đại, hàm điểm và các tính chất của ước lượng được trình bày như toán học trong math3:P2. Sự hội tụ của phương pháp Newton được trình bày trong math3:C1.

## Các sách khác

Cowan [@cowan1998] dành cho hợp lí cực đại và bình phương tối thiểu mỗi phần một chương, với các ví dụ từ vật lí hạt. Cách ông trình bày phép khớp theo khoảng gần với chương này. Sivia và Skilling [@sivia2006] đi tới cùng các ước lượng từ phía Bayes và giải thích vì sao hai phía thường cho kết quả giống nhau đến vậy. Behnke và các đồng tác giả [@behnke2013] trình bày các phép khớp mà các thí nghiệm ở LHC chạy hằng ngày. Bài tổng quan thống kê của Particle Data Group [@navas2024] liệt kê các kết quả chính trong vài trang.

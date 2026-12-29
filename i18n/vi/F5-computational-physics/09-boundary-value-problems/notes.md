---
title: Ghi chú
source: content/F5-computational-physics/09-boundary-value-problems/notes.md
source_hash: "12c69a89"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Douglas Hartree tính các mức năng lượng của nguyên tử vào năm 1928, hai năm sau khi Schrödinger công bố phương trình của mình [@hartree1928]. Ông lấy tích phân phương trình Schrödinger theo bán kính từng bước một, đi ra từ hạt nhân và đi vào từ rất xa, rồi thay đổi năng lượng cho đến khi hai mảnh nối liền nhau một cách trơn tru. Đó là phương pháp bắn theo năng lượng, làm bằng một máy tính để bàn. Nghiệm tăng nhanh mà @sec:bvp-shooting gặp trong giếng điều hoà chính là lí do ông bắn từ cả hai đầu.
:::

::: note {for=history}
Charles Sturm nghiên cứu các phương trình có dạng $(p y')' + (\lambda w - q)y = 0$ trong một công trình năm 1836 [@sturm1836]. Ông chỉ ra rằng các không điểm của một nghiệm dịch về phía điểm đầu khi $\lambda$ tăng, nên mode $k$, đếm từ 0, có $k$ không điểm ở bên trong. Việc đếm số lần đổi dấu của các vectơ riêng ở @sec:bvp-eigen chính là sự kiện ấy trên một lưới. Vài năm trước đó, ông đã đếm số nghiệm thực của một đa thức bằng một dãy đa thức, và các dãy Sturm vẫn mang tên ông trong phương pháp chia đôi cho ma trận ba đường chéo.
:::

::: note {for=history}
Năm 1852, James Joseph Sylvester chứng minh rằng một dạng toàn phương, dù được viết thành tổng các bình phương theo cách nào, luôn có cùng số bình phương dương và cùng số bình phương âm [@sylvester1852]. Ông gọi điều này là quán tính của nó. Năm 1954, Wallace Givens biến nó thành một thuật toán [@givens1954]. Ông đưa một ma trận đối xứng về dạng ba đường chéo bằng các phép quay, rồi tìm bất kì giá trị riêng nào bằng phương pháp chia đôi dựa trên phép đếm. Năm 1967, Barth, Martin và Wilkinson công bố phương pháp này cùng với phân tích sai số của nó [@barth1967], và LAPACK vẫn còn cung cấp nó.
:::

::: note {for=history}
Phép khử cho hệ ba đường chéo thường được gọi là thuật toán Thomas, theo tên một báo cáo năm 1949 của Llewellyn Thomas về các phương trình sai phân trên một mạng [@thomas1949]. Ý tưởng này đủ đơn giản để được tìm ra nhiều lần, và người ta thường lần ngược nó về những công trình sớm hơn.
:::

::: note {for=teachers}
Ba bài toán của chương này có thể kiểm tra được bằng công thức: đường dây xích, sự nguội của thanh, và các mức của hộp và của giếng điều hoà. Trước hết, cả lớp có thể thấy mỗi chương trình khớp đến nhiều chữ số. Sau đó hãy đổi bài toán đi một chút, với một đầu mút có toả nhiệt ở @exr:bvp-fin-tip, hoặc với một điện trường ngang qua giếng. Khi ấy công thức không còn nữa, nhưng chương trình vẫn chạy.
:::

::: note {for=teachers}
Sai số của thanh tăng lên khi $n$ vượt quá 5000. Điều này làm ngạc nhiên những học sinh đã học rằng lưới càng mịn thì càng tốt. @exr:bvp-fin-march cho thấy việc mất chữ số đến từ cách viết các hàng, chứ không đến từ bài toán, và bài này đáng được làm kĩ trên lớp. Lienhard và Lienhard trình bày chi tiết về cánh tản nhiệt, với lượng nhiệt chúng truyền đi và cách chọn hình dạng của chúng [@lienhard2024].
:::

## Đi tiếp về đâu

Chương 11 về phương trình đạo hàm riêng đưa sai phân bậc hai của @sec:bvp-differences lên hai chiều, ở đó ma trận ba đường chéo trở thành một ma trận thưa. Tập F4 trình bày các bài toán Sturm-Liouville và việc đếm không điểm của các mode của chúng, còn Tập Q2 trình bày các mức của giếng thế trong cơ học lượng tử.

## Các sách khác

Newman [@newman2013] trình bày phương pháp bắn và phương pháp hồi phục trong Chương 8 của ông, với các mức của một giếng lượng tử là một trong các ví dụ. Press và các cộng sự [@press2007] cho các chương trình bắn từ cả hai đầu và theo phương pháp hồi phục trong chương của họ về bài toán giá trị biên hai điểm. Golub và Van Loan [@golub2013] mô tả phương pháp chia đôi bằng dãy Sturm, cùng những phương pháp khác cho bài toán giá trị riêng ba đường chéo, trong Chương 8 của họ.

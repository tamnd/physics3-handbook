---
title: Phương trình Schrödinger, bước đầu
source: content/Q1-modern-physics/13-schrodinger-equation/index.md
source_hash: "0abfe4d7"
translator: agent
reviewed_by: ""
---

::: figure fig:sch-opening {fig=q1-13-opening width=1}
Năm lọ đựng hạt cađimi selenua, vẽ bằng màu mà chúng phát ra dưới đèn tử ngoại. Hạt trong năm lọ chỉ khác nhau về kích thước. Dưới mỗi lọ ghi đường kính của hạt và bước sóng của đỉnh hấp thụ đầu tiên. Đường khớp của Yu và các cộng sự với các hạt đã đo nối hai số ấy với nhau [@yu2003]. Mỗi loại hạt phát sáng ở bước sóng dài hơn đỉnh hấp thụ của nó một chút.
:::

Năm lọ nhỏ đứng thành hàng dưới một ngọn đèn tử ngoại. Chúng phát sáng màu lam, lục, vàng, cam và đỏ, @fig:sch-opening. Cả năm lọ chứa cùng một chất, các hạt bán dẫn cađimi selenua. Chỉ kích thước của hạt là khác, từ khoảng 2 đến 6 nm. Một tinh thể cađimi selenua lớn gần như đen, và một mẩu rộng một milimét trông giống hệt một mẩu rộng một mét. Trong các lọ, màu sắc đến từ chính kích thước.

Củ cà rốt có màu cam vì một lí do gần giống thế. Một phân tử β-carotene có một chuỗi 22 nguyên tử cacbon nối với nhau bằng các liên kết lần lượt đơn và đôi. Một số electron của nó chạy dọc theo cả chuỗi. Phân tử hấp thụ ánh sáng lam gần 450 nm, và phần ánh sáng còn lại trông có màu cam. Liệu một sóng trong hộp dài bằng chuỗi có cho biết màu của nó không?

Chương 11 gán cho mỗi hạt một sóng, và Chương 12 dựng các bó sóng từ sóng phẳng. Cả hai chương đều chưa nói sóng thay đổi thế nào khi có lực tác dụng lên hạt. Chương này viết ra phương trình làm việc đó, phương trình Schrödinger năm 1926. Nghiệm của nó trong một hộp có các mức năng lượng rời rạc, phụ thuộc vào kích thước của hộp. Đó là bước đi từ kích thước đến màu sắc.

Mục 1 đọc phương trình từ một sóng phẳng rồi thêm thế năng vào (@sec:sch-equation). Mục 2 cho nghiệm một ý nghĩa qua quy tắc Born và cố định độ lớn của nó (@sec:sch-born). Mục 3 tách thời gian khỏi vị trí và tìm các trạng thái có mật độ đứng yên (@sec:sch-stationary). Mục 4 giải phương trình cho một hạt giữa hai bức tường (@sec:sch-box). Mục 5 hạ thấp các bức tường và để hạt chui qua chúng. Mục 6 áp dụng mô hình hộp cho chất màu và cho các hạt bán dẫn, còn Mục 7 nhìn trước dao động tử điều hoà và nguyên tử hiđrô. Trong thí nghiệm của Mục 8, một chiếc điện thoại đo màu của dầu cà rốt, và Mục 9 nêu sáu quan niệm sai.

## Mục tiêu

- Đọc ra phương trình Schrödinger tự do từ sóng phẳng $e^{i(kx - \omega t)}$ với $E = \hbar\omega$ và $p = \hbar k$, rồi thêm thế năng $U(x)$.
- Giải thích vì sao phương trình là tuyến tính, và vì sao các nghiệm thay đổi theo thời gian phải là số phức.
- Dùng quy tắc Born để tính một xác suất và một vị trí trung bình từ hàm sóng, và chuẩn hoá một hàm sóng.
- Tách thời gian khỏi vị trí, viết phương trình dừng dưới dạng một bài toán giá trị riêng, và nêu các điều kiện cho $\psi$ tại một bậc thế và tại một bức tường.
- Tìm các năng lượng $n^2h^2/(8mL^2)$ và các hàm sóng của hạt trong hộp thế, và giải thích các nút, năng lượng điểm không và chuyển động của tổng hai trạng thái.
- Mô tả sóng tắt dần bên ngoài một giếng thế hữu hạn, và ước lượng xác suất chui qua một hàng rào thế.
- Áp dụng mô hình hộp cho chất màu xyanin, cho β-carotene và cho các hạt cađimi selenua, và so sánh với số liệu đo được.
- Nêu các mức năng lượng của dao động tử điều hoà và của hiđrô, và cho biết Q2 bổ sung điều gì.
- Đo sự hấp thụ của dầu cà rốt bằng một máy quang phổ làm từ điện thoại, và so sánh đỉnh hấp thụ với mô hình hộp.
- Nhận ra sáu quan niệm sai thường gặp về hàm sóng và bằng chứng chống lại mỗi quan niệm.

## Kiến thức cần có

Từ Chương 11, bạn cần các hệ thức de Broglie (@eq:dbw-de-broglie) và quy tắc Born (@law:dbw-born-rule). Từ Chương 12, bạn cần $\hbar$, sóng phẳng và bó sóng dựng từ các sóng phẳng (@eq:wpk-hbar; @eq:wpk-packet-t), cùng năng lượng điểm không (@sec:wpk-estimates). Từ Chương 8, bạn cần các trạng thái dừng và các mức năng lượng của Bohr (@sec:bhr-bohr-model). Từ M2, bạn cần phương trình sóng (@eq:weq-wave) và các mode của một sợi dây có hai đầu cố định (@sec:stw-string-modes). Về toán, bạn cần hàm mũ phức (math3:N1, Chương 16) và phương trình vi phân tuyến tính cấp hai (math3:N1, Chương 17). Bạn cũng cần đạo hàm riêng (math3:N4, Chương 7 và 8), tích phân của $\sin^2$ (math3:N1, Chương 11) và giá trị riêng (math3:A1, Chương 8).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Một electron bị giữ trong một hộp dài $\qty{1}{nm}$. Năng lượng của nó có thể bằng không không?
2. Hộp được làm ngắn đi một nửa. Năng lượng thấp nhất thay đổi bao nhiêu lần?
3. Ở trạng thái thấp nhất của hộp, electron hay được tìm thấy ở đâu nhất: gần các bức tường, ở giữa, hay đều như nhau ở mọi nơi?
4. Sóng của một hạt tới một bức tường thấp hơn vô hạn nhưng cao hơn năng lượng của hạt. Sóng có dừng lại ngay tại mặt tường không?
5. Các hạt nào trong @fig:sch-opening có khoảng cách giữa các mức lớn hơn, các hạt nhỏ hay các hạt lớn?

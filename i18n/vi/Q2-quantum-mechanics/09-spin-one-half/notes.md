---
title: Ghi chú
source: content/Q2-quantum-mechanics/09-spin-one-half/notes.md
source_hash: "28f0d397"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Wolfgang Pauli vốn không ưa spin. Khi những nhà vật lí trẻ đề xuất một electron tự quay, ông đã phản bác. Năm 1927, chính ông cho spin cái dạng mà ngày nay ta vẫn dùng [@pauli1927]. Ông không vẽ một quả bóng quay. Ông cho electron hai hàm sóng thay cho một, và tìm ra ba bảng số tác dụng lên chúng. Ông gọi lí thuyết của mình là tạm thời, vì nó không khớp với thuyết tương đối. Một năm sau, Paul Dirac tìm được một phương trình khớp với thuyết ấy. Phương trình đó dùng những danh sách bốn số, và ba bảng của Pauli nằm bên trong nó.
:::

Ba bảng số ấy già hơn spin, trong một bộ quần áo khác. Năm 1843, William Rowan Hamilton đi tìm những con số có thể làm quay các mũi tên trong không gian. Ông tìm ra các quaternion, với ba đơn vị có bình phương bằng $-1$. Tích của hai đơn vị là đơn vị thứ ba, và theo thứ tự ngược lại thì dấu đổi. Các bảng $-i\hat{\sigma}_x$, $-i\hat{\sigma}_y$ và $-i\hat{\sigma}_z$ tuân theo đúng các quy tắc đó. Ngày nay, các chương trình trò chơi và chương trình điều khiển tàu vũ trụ dùng quaternion để xoay các vật, và trong đó cũng có một nửa của góc.

Dấu trừ sau một vòng quay đã được biết ngay từ đầu, và trong một thời gian dài, dường như không ai có thể nhìn thấy nó. Năm 1967, hai bài báo chỉ ra rằng so sánh hai phần của cùng một sóng sẽ làm nó hiện ra [@bernstein1967; @aharonov1967]. Một bài của Herbert Bernstein, bài kia của Yakir Aharonov và Leonard Susskind. Dụng cụ làm được việc này ra đời năm 1974. Đó là một tinh thể silic tách một chùm neutron rồi nhập nó lại [@rauch1974]. Một năm sau, hai thí nghiệm ở đầu chương được thực hiện.

Chiếc thắt lưng cũng có lịch sử của nó. Paul Dirac thích cho sinh viên thấy rằng hai vòng quay không giống một vòng. Ông dùng một cái kéo có những sợi dây buộc vào ghế. Nhà thơ và nhà toán học Đan Mạch Piet Hein biến chuyện này thành một trò chơi cho hai người. Một người xoắn các sợi dây, còn người kia phải gỡ chúng ra mà không xoay đầu dây.

Vạch vô tuyến của hiđrô được tiên đoán trước khi được tìm thấy. Hendrik van de Hulst tính ra nó năm 1944, khi còn là sinh viên ở Hà Lan. Năm 1951, Harold Ewen chìa một ăng-ten hình loa ra ngoài cửa sổ ở Harvard và thu được vạch ấy, cùng với Edward Purcell [@ewen1951].

## Ứng dụng ngày nay

Khi dùng để lưu thông tin, một hệ hai trạng thái gọi là qubit. Trạng thái của một qubit là một điểm trên quả cầu ở Mục 3. Mỗi bước của máy tính lượng tử tác dụng lên một qubit là một phép quay quả cầu ấy. Ba ma trận Pauli là tên của những bước thường gặp nhất: X, Y và Z.

Phân cực của ánh sáng cũng có một quả cầu như thế. Hai cực là hai phân cực tròn, còn các hướng của tấm phim nằm trên xích đạo. Trên quả cầu này, hai điểm đối diện ứng với hai phân cực vuông góc, ở $90°$. Vậy mỗi góc trên quả cầu gấp đôi góc của tấm phim.

Các neutron có spin đã biết là một công cụ để nhìn vào bên trong nam châm. Neutron bay qua vật liệu, và spin của nó quay trong các từ trường ở bên trong. Phía sau mẫu, một bộ lọc đo hướng của spin. Bằng cách này, bạn thấy được hoa văn từ trong một miếng kim loại mà không phải cắt nó ra.

Chuyển động tuế sai Larmor của các proton tạo nên hình ảnh của máy chụp cộng hưởng từ trong bệnh viện. Cơ thể bạn chứa đầy hiđrô, và các proton của nó quay với tần số $\qty{42.6}{MHz}$ cho mỗi tesla. Máy làm cho từ trường ở mỗi chỗ khác nhau một chút. Vì thế tần số cho biết tín hiệu đến từ đâu. Ở Mục 8, từ trường không đều làm các spin toả ra mọi hướng. Ở đây, chính điều đó trở nên có ích.

Cũng chuyển động quay ấy dùng để đo từ trường. Một chai nước đặt trong một cuộn dây đã đủ để đo từ trường Trái Đất, chính xác đến cỡ một phần mấy nghìn. Bạn đếm số vòng quay của các proton trong một hoặc hai giây. Những dụng cụ như thế tìm sắt trong lòng đất và tìm những bức tường nằm dưới cánh đồng.

## Sách khác

Feynman mở đầu cả giáo trình cơ học lượng tử của ông bằng những nam châm nối tiếp nhau. Ông tìm các danh sách cho mọi hướng mà không cần bảng nào [@feynman1965]. Griffiths và Schroeter viết gần với chương này, với nhiều bài tập về các bảng số [@griffiths2018]. Shankar bàn sâu hơn về các phép quay của spin [@shankar1994].

## Thảo luận

- Một mũi tên trở lại như cũ sau $360°$, còn spin một nửa thì sau $720°$. Ở nhà bạn có vật nào cũng cần hai vòng quay không?
- "Spin hướng lên hoặc hướng xuống." Câu này quên nhắc đến câu hỏi nào?
- Spin lúc nào cũng chỉ về một hướng nào đó. Vì sao bạn vẫn không tìm ra được hướng ấy, nếu bạn chỉ có một nguyên tử?
- Vì sao spin nhỏ nhất lại cho lí thuyết đơn giản nhất, chứ không phải là không có lí thuyết nào?
- Một máy đếm đứng cạnh một chùm, và không ai đọc nó. Thế mà nó vẫn làm thay đổi điều nam châm cuối cho thấy. Nó đã làm gì với nguyên tử?
- Hai con đường, hai mức, hai chiều của một dòng điện: tất cả đều được mô tả bằng một mũi tên. Mũi tên ấy chỉ hướng trong không gian nào?
- Bạn được làm từ những hạt có spin một nửa. Khi tự xoay đúng một vòng, bạn có nhận ra điều gì không?
- Hai spin của một singlet không có hướng riêng. Bạn có biết những cặp nào khác mà bạn nói được về cả cặp nhiều hơn về từng thành viên không?
- Chính xác khi nào thì một nam châm đã đo xong spin? Muốn làm ngược lại, bạn sẽ phải làm gì?
- Số $i$ là một con số do người ta nghĩ ra, hay hướng thứ ba của không gian chứng tỏ rằng nó tồn tại?

## Đi tiếp đến đâu

Ở Chương 10, dấu trừ sau một vòng quay quyết định một mức chứa được bao nhiêu electron. Chương 11 đặt spin của electron vào từ trường mà nó cảm thấy bên trong nguyên tử. Tập Q3 dùng các phép quay của spin để nhìn vào bên trong phân tử. Tập Q5 lấy những cặp như singlet và kiểm tra xem hai spin có mang sẵn câu trả lời theo mình không.

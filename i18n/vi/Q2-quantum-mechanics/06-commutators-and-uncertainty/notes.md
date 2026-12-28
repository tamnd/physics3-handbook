---
title: Ghi chú
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/notes.md
source_hash: "a030607d"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Tháng 6 năm 1925, Werner Heisenberg lần đầu nhân các bảng số với nhau, và ông thấy rằng thứ tự là quan trọng. Điều đó làm ông lo lắng, và trong bài báo ông chỉ nhắc qua [@heisenberg1925]. Max Born nhận ra rằng đây mới là phần cốt lõi. Cùng với Pascual Jordan, ông viết bài báo đầu tiên có giao hoán tử của động lượng và vị trí [@born1925]. Born đã đoán rằng mọi số nằm ngoài đường chéo đều bằng không, và Jordan chứng minh điều đó. Công thức ấy được khắc vào đá trên mộ Born ở Göttingen.
:::

Năm 1927, Heisenberg hỏi công thức ấy có nghĩa gì đối với các phép đo. Bài báo của ông có hệ thức cho vị trí và động lượng, nhưng chỉ là một ước lượng, với một chiếc kính hiển vi hích vào electron [@heisenberg1927]. Earle Kennard, một người khách đến từ Mĩ, đưa ra dạng chính xác ngay trong năm ấy. Ông định nghĩa độ tản như ta đã làm, và tìm ra giới hạn $\hbar/2$ cùng hàm Gauss đạt tới nó [@kennard1927].

Hai năm sau, Howard Robertson chứng minh hệ thức cho hai đại lượng bất kì, trên chưa đầy hai trang giấy [@robertson1929]. Chứng minh ở Mục 4 là của ông. Năm 1930, Erwin Schrödinger giữ lại phần mà Robertson đã vứt đi, và được một hệ thức mạnh hơn [@schrodinger1930]. Bạn gặp nó trong @exr:cmt-stronger.

Năng lượng và thời gian thì gây rắc rối ngay từ đầu. Năm 1927, Heisenberg viết hệ thức của chúng bên cạnh hệ thức kia. Năm 1930, Einstein tấn công nó bằng một chiếc hộp đầy ánh sáng treo trên một cái cân, và Bohr mất cả một đêm để bảo vệ nó. $\Delta t$ có nghĩa gì thì vẫn chưa ai rõ, cho đến khi Leonid Mandelstam và Igor Tamm đưa ra dạng ở Mục 7 vào năm 1945 [@mandelstam1945]. Jan Hilgevoord có một bài viết rất rõ về những chỗ đúng và chỗ sai trong sách giáo khoa [@hilgevoord1996].

Câu hỏi về chùm hạt hẹp nhất thì trẻ hơn. Năm 1999, một nhóm ở Viên cho thấy các phân tử C60 tạo ra vân sau một cách tử, như sóng vẫn làm [@arndt1999]. Hai năm sau, cũng nhóm ấy khép dần một khe trên đường đi của một chùm C70 và nhìn chùm hạt nở rộng ra [@nairz2002]. Với khối lượng gấp 840 lần nguyên tử hiđrô, đó là những vật nặng nhất mà hệ thức đã được kiểm tra theo cách này.

## Ứng dụng ngày nay

Thứ tự của các phép quay là công việc hằng ngày của những người chế tạo robot hay điều khiển vệ tinh. Máy ảnh trên vệ tinh được hướng tới đích bằng các phép quay quanh hai hoặc ba trục. Chương trình phải biết thứ tự, nếu không nó sẽ nhìn vào một ngôi sao khác. Vệ tinh thậm chí còn dùng được chỗ khác nhau ấy. Vài phép quay qua lại quanh hai trục cộng lại thành một phép quay quanh trục thứ ba.

Tên của các trạng thái có ở khắp nơi trong hoá học và thiên văn học. Một bảng các vạch quang phổ có vài con số ở mỗi hàng, và đó là giá trị của các đại lượng tương thích. Hai người ở hai lục địa cùng nói về một trạng thái khi họ viết ra cùng những con số.

Nếu hai đại lượng không tương thích thì không ai đọc được cả hai từ một photon. Các khoá bí mật ở Chương 5 dựa trên điều này. Người gửi chọn ngẫu nhiên giữa hai cơ sở ở $0°$ và ở $45°$. Kẻ nghe lén không thể biết cả hai câu trả lời, vì hai tinh thể không giao hoán.

Những máy tính tính toán các phân tử phải cắt các bảng vô tận của chúng ở một chỗ nào đó. Người dùng chúng thuộc bài học của @fig:cmt-cut-ladder. Họ tính lại với một bảng lớn hơn, và chỉ tin những con số không thay đổi.

Ánh sáng nén giúp ta nghe được các lỗ đen. Các máy dò của LIGO dùng ánh sáng laser để so độ dài của hai cánh tay, mỗi cánh dài bốn kilômét. Ánh sáng có độ tản riêng của nó, ngay cả ở nơi không có tia laser nào. Từ năm 2019, một tinh thể nén phần trống ấy, để độ tản nhỏ ở đúng đại lượng được đọc. Độ tản kia lớn lên, nhưng không ai đọc nó. Nhờ vậy, hai máy dò chờ đợi số sự kiện tăng thêm 40 % và 50 % so với trước [@tse2019].

Người chế tạo thấu kính cho electron hay cho nguyên tử biết @eq:cmt-two-places như một quy tắc trong xưởng. Muốn có vệt nhỏ thì phải có thấu kính rộng. Kính thiên văn và kính hiển vi dùng ánh sáng cũng theo đúng quy tắc ấy.

## Sách khác

Griffiths và Schroeter chứng minh hệ thức ở chương ba cuốn sách của họ, theo cách của Mục 4, và thêm những bài tập rõ ràng [@griffiths2018]. Shankar dành cả một chương cho nó, với chứng minh và nhiều ước lượng [@shankar1994]. Landau và Lifshitz mở đầu cuốn sách bằng câu hỏi những đại lượng nào có thể cùng xác định, và xây dựng lí thuyết trên đó [@landau1977]. Feynman dùng các thí nghiệm, không cần một công thức nào về giao hoán tử, để giải thích vì sao không ai vượt qua được giới hạn [@feynman1965].

## Thảo luận

- Tìm ba cặp mệnh lệnh hằng ngày giao hoán với nhau, và ba cặp không giao hoán. Điều gì quyết định chuyện đó?
- Hai thứ tự của $\hat{x}$ và $\hat{p}$ chênh nhau $i\hbar$, kể cả với một hòn đá. Vì sao trước năm 1925 không ai nhận ra?
- Một chứng minh mạnh hơn có thể cho một giới hạn lớn hơn $\hbar/2$ cho vị trí và động lượng không?
- Ở một trạng thái nọ, hai đại lượng cùng xác định. Điều này có nghĩa là chúng tương thích không?
- Một người bạn nói rằng electron có vị trí xác định và động lượng xác định, chỉ là ta không thể biết cả hai. Bạn sẽ chỉ cho bạn mình xem bước nào của chương này, và bước ấy chứng minh điều gì?
- Mỗi cái tên chỉ nên thuộc về một người. Bạn làm gì khi hai người trùng tên, và nhà vật lí làm gì với hai trạng thái?
- Bạn có gọi giao hoán tử là một đại lượng đo được không?
- Một trạng thái nén có một độ tản nhỏ hơn ở trạng thái thấp nhất. Vì sao đó không phải là cách lách qua hệ thức?
- Điện thoại của bạn nhận tin nhắn dưới dạng một xung ngắn. Độ dài của xung có liên quan gì đến bề rộng của kênh, và hằng số Planck nằm ở đâu trong chuyện này?

## Đi tiếp đến đâu

Chương 7 tìm ra mọi điều về mômen động lượng từ ba giao hoán tử. Các thành phần không giao hoán với nhau, nhưng mỗi thành phần giao hoán với bình phương của toàn phần. Vì thế tên của mỗi trạng thái có hai con số, và những phép quay nhỏ của quyển sách trở lại. Chương 8 đặt tên cho các trạng thái của nguyên tử hiđrô theo cùng cách ấy. Ở Chương 9, các ma trận của hai tinh thể mô tả spin của electron. Tập Q3 phân loại các trạng thái của nguyên tử bằng những đại lượng giao hoán với năng lượng. Trong Tập Q5, phép đo những đại lượng không tương thích là một đề tài riêng.

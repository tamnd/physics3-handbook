---
title: Ghi chú
source: content/E1-electricity-and-magnetism/10-faraday-law/notes.md
source_hash: "a40d8f66"
translator: agent:m1ch07
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Faraday đã tìm kiếm hiện tượng cảm ứng trong nhiều năm trước khi tìm ra nó năm 1831. Ông chờ đợi một dòng điện không đổi tạo ra một dòng điện không đổi trong một dây dẫn ở gần, nhưng điều đó không xảy ra. Cái ông tìm thấy là một xung ngắn khi dòng điện bắt đầu hoặc ngừng [@faraday1832]. Ông đọc bài báo của mình trước Hội Hoàng gia vào tháng 11 năm 1831. Joseph Henry, một giáo viên ở Albany, New York, đã thấy cùng hiệu ứng đó với các nam châm điện lớn của ông, nhưng ông chỉ công bố năm 1832, sau khi tin về công trình của Faraday đã tới tai ông. Henry tiếp tục tìm ra hiện tượng tự cảm, chủ đề của Chương 11, và đơn vị của độ tự cảm được đặt theo tên ông.
:::

Faraday không viết định luật của ông thành một phương trình. Ông mô tả nó bằng các đường sức của ông: một suất điện động tác dụng trong một dây dẫn trong khi dây cắt các đường sức, hoặc trong khi các đường sức di chuyển ngang qua nó. Lenz đưa ra quy tắc về chiều năm 1834, ở Saint Petersburg [@lenz1834]. Franz Neumann, ở Königsberg, cho định luật một dạng toán học năm 1845, và James Clerk Maxwell viết nó thành một định luật cho điện trường vào những năm 1860, ở dạng của @eq:far-curl. Dạng của Maxwell là dạng đúng trong chân không, không cần dây dẫn.

Rolf Wideröe tìm ra quy tắc 2:1 của betatron trong luận án năm 1927 của ông, nhưng ống của ông không giữ được các electron. Donald Kerst chế tạo betatron đầu tiên hoạt động được ở Đại học Illinois năm 1940 [@kerst1941]. Các electron cũng phải được giữ theo phương thẳng đứng, nếu không chúng trôi dạt vào thành ống. Một từ trường yếu dần chậm theo bán kính làm được việc này, và Kerst cùng Robert Serber đã xây dựng lí thuyết của những chuyển động nhỏ này năm 1941.

Năm 1824, François Arago phát hiện rằng một đĩa đồng quay bên dưới một kim la bàn kéo kim quay theo, và rằng một kim dao động phía trên một tấm đồng dừng lại sớm hơn. Không ai giải thích được "từ tính của chuyển động quay" này cho tới khi có định luật Faraday: đĩa mang các dòng điện Foucault. Năm 1855, Léon Foucault chỉ ra rằng một đĩa đồng quay giữa hai cực của một nam châm điện bị nóng lên, và rằng công cần để quay nó tăng lên khi bật nam châm. Trong tiếng Pháp, và trong sách giáo khoa Việt Nam, các dòng điện này đến nay vẫn mang tên dòng điện Foucault.

## Ứng dụng ngày nay

Gần như toàn bộ điện năng trên thế giới đến từ các máy phát điện: những cuộn dây và nam châm lớn được một tua bin quay với 50 hay 60 vòng mỗi giây, nhờ hơi nước, nước hay gió. Pin mặt trời là ngoại lệ chính. Cùng định luật đó hoạt động theo chiều ngược lại trong các cảm biến nhỏ. Bộ thu âm của một cây đàn ghita điện là một cuộn dây quấn quanh một nam châm, và một dây đàn bằng thép dao động gần nó làm từ thông biến thiên và tạo ra một suất điện động có tần số của nốt nhạc. Một micrô điện động là một cuộn dây gắn trên một màng rung trong từ trường của một nam châm. Một máy dò kim loại tạo ra một từ trường biến thiên trong lòng đất và cảm nhận từ trường của các dòng điện mà nó cảm ứng trong các mẩu kim loại. Một thẻ ngân hàng mà bạn giữ trên đầu đọc và một chiếc điện thoại trên đế sạc nhận năng lượng từ một từ trường biến thiên qua một cuộn dây phẳng. Các mục sau của chương này bổ sung dòng điện Foucault (dòng xoáy) của bếp từ và phanh từ, và các máy biến áp của lưới điện. Phanh dòng điện Foucault làm chậm tàu hoả, xe tải và các toa tàu lượn siêu tốc mà không bị mòn, vì không có gì chạm vào nhau. Chúng không thể giữ một phương tiện đứng yên, vì lực giảm về không cùng với tốc độ, nên một phanh ma sát làm nốt phần cuối. Các nhà máy tách lon nhôm ra khỏi rác bằng một nam châm quay nhanh đặt dưới một băng chuyền, nam châm này hất các mảnh vật dẫn tốt ra khỏi băng chuyền.

## Các sách khác

Purcell và Morin trình bày hiện tượng cảm ứng ở Chương 7 của họ, với một thảo luận cẩn thận về quy tắc từ thông cho các vòng chuyển động [@purcell2013, Chapter 7]. Griffiths trình bày suất điện động, định luật Faraday và điện trường cảm ứng ở Chương 7 của ông, dùng nhiều hơn tới thế vectơ [@griffiths2017, Chapter 7]. Feynman trình bày các dòng điện cảm ứng ở Chương 16 của Tập II. Trong Chương 17, ông chỉ ra hai trường hợp mà quy tắc từ thông thất bại và phải dùng lực $q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$, và ông giải thích betatron [@feynman1964, Chapters 16 and 17].

## Thảo luận

- Định luật Faraday có một phương trình cho hai nguyên nhân khác nhau: một vòng chuyển động qua một từ trường, và một từ trường biến thiên qua một vòng đứng yên. Trong trường hợp thứ nhất, lực từ thực hiện công; trong trường hợp thứ hai, một điện trường thực hiện công. Đây có phải là một sự trùng hợp không? Một người chuyển động cùng nam châm sẽ nói gì?
- Một máy biến áp, một máy phát điện và một bộ thu âm của đàn ghita đều cần một từ thông biến thiên. Có thiết bị nào lấy được năng lượng từ một từ trường không đổi, mà không có gì chuyển động không?
- Điện trường cảm ứng không có điện thế. Vậy một vôn kế chỉ gì khi hai đầu đo của nó chạm vào hai điểm của một mạch ở gần một từ trường biến thiên? Vị trí đặt các dây đo có quan trọng không?

## Đi tiếp về đâu

Các mục sau của chương này áp dụng định luật cho các khối kim loại đặc, nơi nó tạo ra dòng điện Foucault, và cho hai cuộn dây trên cùng một lõi sắt, tức là máy biến áp. Sau đó một bài thực hành đo thời gian một nam châm rơi qua các ống đồng và ống nhôm. Chương 11 áp dụng định luật Faraday cho một cuộn dây và từ trường của chính dòng điện của nó. Đó là hiện tượng tự cảm, và nó cho năng lượng tích trữ trong từ trường và các mạch điện xoay chiều mà máy phát điện của @sec:far-motional cung cấp điện. Chương 12 bổ sung một định luật thứ hai có cùng dạng, một điện trường biến thiên tạo ra một từ trường, và cùng với @eq:far-curl viết ra các phương trình Maxwell. Chương 13 cho thấy hai định luật cùng nhau cho phép một sự biến thiên của các trường truyền đi trong chân không như một sóng, và ánh sáng là một sóng như vậy.

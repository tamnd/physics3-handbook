---
title: Ghi chú
source: content/M1-mechanics/13-accelerated-frames/notes.md
source_hash: "fb179be1"
translator: agent:m1ch13
reviewed_by: ""
---

## Lịch sử

Newton biết rằng một hệ quy chiếu rơi tự do hoạt động như một hệ quy chiếu quán tính. Hệ quả 6 của các định luật chuyển động nói rằng các vật bị đẩy bởi những gia tốc bằng nhau dọc theo những đường song song thì chuyển động với nhau như thể không có các lực đó [@newton1687]. Trong Quyển 3, ông lập luận rằng Mặt Trời kéo Sao Mộc và các vệ tinh của nó với cùng một gia tốc, vì nếu không thì quỹ đạo của chúng sẽ bị đẩy lệch tâm. Cũng trong Quyển 3 của *Principia*, ông giải thích thủy triều bằng sự chênh lệch lực kéo của Mặt Trăng trên khắp Trái Đất, tìm ra hai chỗ phồng, và chỉ ra vì sao Mặt Trời thêm vào triều cường và triều kém. Ông cũng kiểm tra bằng các con lắc rằng những vật làm từ nhiều chất khác nhau rơi với cùng một gia tốc, đến khoảng một phần nghìn.

Pierre-Simon Laplace biến thủy triều thành một bài toán động lực học của đại dương vào năm 1775, và các phương trình của ông đã có lực mà ngày nay ta gọi là lực Coriolis. Gaspard-Gustave Coriolis đưa ra các phương trình chuyển động tổng quát trong hệ quy chiếu quay vào năm 1835, cho những máy có bộ phận quay, như bánh xe nước. Vai trò của lực này đối với gió và dòng hải lưu được hiểu sau đó, trong thế kỉ XIX, với William Ferrel.

Loránd Eötvös kiểm tra sự bằng nhau của hai loại khối lượng bằng cân xoắn từ năm 1889 đến năm 1908. Kết quả của ông, cùng với kết quả của Dezső Pekár và Jenő Fekete, được công bố đầy đủ năm 1922, và chúng giới hạn $|\eta|$ ở vài phần $10^9$ [@eotvos1922]. Năm 1907, Albert Einstein có điều mà sau này ông gọi là ý nghĩ hạnh phúc nhất đời mình: một người rơi tự do từ mái nhà không cảm thấy trọng lượng. Ông biến nó thành nguyên lí tương đương và dùng nó suốt tám năm trên con đường đến thuyết tương đối rộng. Từ đó các phép thử đã chính xác hơn sáu bậc độ lớn, từ các cân xoắn ở Princeton, Moskva và Seattle đến vệ tinh MICROSCOPE (@fig:equivalence-tests) [@will2014].

Sự quay của Trái Đất đã được bàn cãi từ rất lâu trước khi có ai đo được nó. Năm 1672, Jean Richer nhận thấy đồng hồ quả lắc của ông chạy chậm ở Cayenne, gần xích đạo, và phải rút ngắn con lắc. Huygens năm 1690 và Newton trong *Principia* giải thích đồng hồ chạy chậm bằng lực quán tính li tâm. Cả hai đều dự đoán rằng Trái Đất dẹt ở hai cực: Huygens 1 phần 578 và Newton 1 phần 230 [@newton1687]. Các đoàn thám hiểm của Pháp tới Lapland và Peru trong những năm 1730 đo độ dài của một độ vĩ độ dọc theo kinh tuyến và xác nhận hình dẹt. Các lần thả của Reich trong giếng mỏ ở Freiberg năm 1831 cho thấy độ lệch về phía đông của @sec:falling-body. Con lắc của Foucault năm 1851 cho thấy sự quay của Trái Đất ngay trong một căn phòng, và đám đông kéo đến điện Panthéon để xem. Năm 1859, Le Verrier tìm thấy phần quay thêm của điểm cận nhật Sao Thủy. Ông tìm một hành tinh chưa ai thấy, Vulcan, bên trong quỹ đạo Sao Thủy để giải thích nó. Không có hành tinh nào như vậy, và Einstein giải thích 43 giây cung mỗi thế kỉ vào năm 1915 bằng thuyết tương đối rộng.

## Ứng dụng ngày nay

- Mỗi điện thoại có một gia tốc kế kiểu như @fig:accelerometer-model, một khối nhỏ trên các lò xo khắc trong silic, rộng chưa tới một milimét. Nó đo $\mathbf{a} - \mathbf{g}$. Khi đứng yên, nó cho biết hướng lên trên, và điện thoại dùng điều đó để xoay màn hình. Khi số chỉ đột ngột giảm về không, máy tính xách tay biết rằng nó đang rơi.
- Một hệ dẫn đường quán tính trên máy bay, tàu thủy hay tên lửa có ba gia tốc kế và ba con quay hồi chuyển. Các con quay theo dõi sự quay của hệ quy chiếu, và các gia tốc kế đo gia tốc riêng. Vì gia tốc kế không đo được trọng lực, máy tính phải cộng thêm một mô hình của $\mathbf{g}$ tại mỗi điểm. Sau đó hệ lấy tích phân hai lần để có vị trí, không cần tín hiệu nào từ bên ngoài.
- Vệ tinh GOCE của Cơ quan Vũ trụ châu Âu (2009 đến 2013) mang sáu gia tốc kế xếp thành từng cặp, cách nhau 50 cm. Hiệu các số chỉ của chúng là gia tốc thủy triều của chính trường hấp dẫn Trái Đất, tức @eq:tidal-acceleration cho Trái Đất. Từ đó vệ tinh vẽ được bản đồ chi tiết của trường hấp dẫn Trái Đất.
- Bảng thủy triều được lập bằng phép khớp của @fig:tide-gauge-record, với nhiều chu kì hơn. NOAA dự báo thủy triều ở Boston từ 37 chu kì, mỗi chu kì có một biên độ và một pha được khớp với nhiều năm số liệu của trạm đo [@noaa2026].
- Các mô hình thời tiết và mô hình đại dương giải các phương trình chuyển động của không khí và nước trong hệ quy chiếu của Trái Đất, với lực Coriolis và lực quán tính li tâm. Lực quán tính li tâm được gộp vào $g$, như trong @eq:effective-gravity, và lực Coriolis làm gió rẽ dọc theo các đường đẳng áp.
- Mỗi vệ tinh GPS có các đồng hồ được chỉnh trước khi phóng để chạy chậm đi 4,465 phần $10^{10}$, để trên quỹ đạo chúng giữ đúng giờ của mặt đất [@ashby2003]. Các máy thu cộng thêm một hiệu chỉnh nhỏ của thuyết tương đối cho elip của mỗi quỹ đạo.
- Các kính thiên văn có gương bằng thủy ngân lỏng đang quay, như International Liquid Mirror Telescope ở Ấn Độ, dùng mặt paraboloid của @eq:paraboloid. Chúng rẻ so với kích thước của chúng, nhưng chỉ có thể nhìn thẳng lên trên.

## Đi tiếp đến đâu

Chương 13 khép lại tập này. Các lực quán tính cho phép bạn làm việc trong hệ quy chiếu tự nhiên cho một bài toán: chiếc xe buýt, thang máy, trạm vũ trụ đang rơi, Trái Đất đang quay. Tập M3 (Cơ học giải tích) viết các lực quán tính từ một hàm Lagrange trong các tọa độ chuyển động, và xét vật rắn trong hệ quy chiếu gắn với các trục của chính nó, nơi các phương trình Euler đúng. Tập M5 (Cơ học chất lưu) dùng lực Coriolis cho các dòng chảy của khí quyển và đại dương, nơi tỉ số của @eq:rossby-number nhỏ và gió thổi dọc theo các đường đẳng áp. Tập M9 (Cơ học thiên thể và Động lực học du hành vũ trụ) làm việc trong hệ quy chiếu quay cùng hai vật, tìm ra các điểm Lagrange ở đó. Nó cũng xét thủy triều làm chậm sự tự quay của Trái Đất và đẩy Mặt Trăng ra xa. Các giới hạn của @sec:limits mở ra ba tập. Tập R1 (Thuyết tương đối hẹp) cho động lượng $\gamma m\mathbf{v}$ và các đồng hồ chạy chậm của những vật chuyển động. Tập R2 (Thuyết tương đối rộng) bắt đầu từ nguyên lí tương đương: một hệ quy chiếu rơi tự do là hệ quy chiếu quán tính, hấp dẫn không phải là một lực, và gia tốc thủy triều của @eq:tidal-acceleration trở thành độ cong của không thời gian. Ở đó điểm cận nhật của Sao Thủy và các đồng hồ của GPS cho kết quả đúng. Tập Q1 (Vật lí hiện đại) bắt đầu ở nơi bước sóng $h/(mv)$ lớn bằng chuyển động, và giải thích vì sao nguyên tử bền.

## Sách tham khảo khác

- Kleppner và Kolenkow suy ra các lực quán tính của hệ quy chiếu quay và bàn về nguyên lí tương đương và thủy triều [@kleppner2014, Chapter 9].
- Morin có một chương dài về các hệ quy chiếu có gia tốc, với nhiều bài tập về lực quán tính li tâm và lực Coriolis [@morin2008, Chapter 10].
- Feynman giải thích vì sao một lực sinh ra từ hệ quy chiếu tỉ lệ với khối lượng, như trọng lực [@feynman1963, Chapter 12].
- French trình bày cẩn thận các lực quán tính và các hệ quy chiếu phi quán tính, với thủy triều và Trái Đất quay [@french1971].
- Will tổng quan các phép thử nguyên lí tương đương và thuyết tương đối rộng, cho bạn đọc muốn biết các con số [@will2014].
- Ashby giải thích từng hiệu chỉnh của thuyết tương đối trong GPS, với các con số của hệ thống [@ashby2003].

## Thảo luận

1. Một người bạn nói rằng lực quán tính li tâm không có thật, vì không vật nào tác dụng nó. Một người bạn khác nói rằng nó có thật, vì nó vắt nước ra khỏi quần áo trong máy giặt. Ai đúng, và trong hệ quy chiếu nào?
2. Einstein gọi nguyên lí tương đương là ý nghĩ hạnh phúc nhất của mình. Việc tỉ số giữa khối lượng hấp dẫn và khối lượng quán tính như nhau với mọi vật, đến vài phần $10^{15}$, cho bạn biết điều gì? Điều gì sẽ thay đổi nếu không phải như vậy?
3. Thủy triều cân bằng cho đúng các chu kì của thủy triều nhưng sai độ cao năm lần ở Boston. Nó có phải là một mô hình tốt không? Bạn sẽ dùng nó vào việc gì, và không dùng vào việc gì?
4. Một người bạn nói rằng thuyết tương đối đã chứng minh Newton sai, nên cơ học của tập này là phí thời gian. Dùng các con số của @sec:newton-domain để trả lời. Khi nào bạn sẽ đồng ý với người bạn đó?

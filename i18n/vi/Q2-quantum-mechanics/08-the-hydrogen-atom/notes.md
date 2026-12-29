---
title: Ghi chú
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/notes.md
source_hash: "ceb690ef"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Trong vòng mười ngày, hai lí thuyết cùng tìm ra các mức của hiđrô. Ngày 17 tháng 1 năm 1926, một tạp chí nhận được bài báo của Wolfgang Pauli. Ông không có sóng. Ông dùng các ma trận của Heisenberg và vectơ chỉ dọc theo elip của hành tinh, rồi đếm được $n^2$ trạng thái [@pauli1926]. Ngày 27 tháng 1, một tạp chí khác nhận được bài báo đầu tiên của Erwin Schrödinger về sóng [@schrodinger1926]. Trong đó có dây xích hệ số của Mục 3, khoác áo những hàm số đã biết từ trước. Trong một chú thích cuối trang, Schrödinger cảm ơn nhà toán học Hermann Weyl, người đã chỉ cho ông cách xử lí phương trình. Ít người theo được chứng minh của Pauli. Còn phương trình của Schrödinger thuộc loại mà nhà vật lí nào cũng đã học cách giải.
:::

Trước đó, trong nguyên tử đã từng có những đường elip. Năm 1916, Arnold Sommerfeld cho nguyên tử Bohr các đường elip bên cạnh các đường tròn, với một số nguyên thứ hai cho hình dạng của chúng [@sommerfeld1916]. Mọi elip có cùng trục dài thì có cùng năng lượng. Rồi ông để electron tuân theo thuyết tương đối. Các đường elip bắt đầu quay, và các mức tách ra những lượng tí hon, đúng như các máy đo đã cho thấy. Công thức đúng, dù chẳng có đường elip nào. Chương 11 trở lại câu đố thứ hai này.

Thí nghiệm ở phần mở đầu đến sau đó ít lâu. Năm 1927, Thomas Phipps và John Taylor cho một chùm nguyên tử hiđrô ở trạng thái cơ bản đi qua một từ trường không đều [@phipps1927]. Chùm tách làm hai. Nếu $l = 1$ và không có spin thì phải có ba phần, còn nếu $l = 0$ và không có spin thì chỉ có một. Vậy ở trạng thái cơ bản, chuyển động không góp mômen động lượng nào, và electron có một thứ khác.

Chữ "obitan" trẻ hơn thứ mà nó gọi tên. Robert Mulliken đề nghị chữ này vào năm 1932, để nói gọn cụm từ tiếng Anh "one-electron orbital wave function" [@mulliken1932].

Boris Podolsky và Linus Pauling tính động lượng của electron trong hiđrô vào năm 1929 [@podolsky1929]. Đến năm 1981 thì người ta đo được nó [@lohmann1981]. Những người đo gọi phương pháp của mình là một thí nghiệm tưởng tượng có thật, vì nó làm đúng điều mà sách giáo khoa chỉ hình dung: lấy một loạt nguyên tử giống nhau rồi hỏi từng nguyên tử về động lượng của nó [@mccarthy1983].

## Ứng dụng ngày nay

Ánh sáng đỏ của nhiều tinh vân trên bầu trời là bước nhảy từ $n = 3$ xuống $n = 2$. Bước sóng của nó cho biết khí chạy lại gần ta hay ra xa ta nhanh đến đâu. Các nguyên tử ở gần một ngôi sao nóng mất electron rồi lại bắt được chúng. Trên đường đi xuống, mỗi electron phát ra vài vạch trong số các vạch ấy.

Một nguyên tử photpho trong tinh thể silic có thừa một electron. Electron này nhìn thấy một điện tích dương, và tinh thể làm lực hút yếu đi khoảng mười hai lần. Kết quả là một nguyên tử hiđrô cỡ vài nanômét. Năng lượng liên kết của nó chỉ vài phần trăm electronvôn, nên hơi ấm của căn phòng đủ giải phóng electron. Phần lớn chip máy tính làm việc với những electron như thế.

Các chương trình tính toán phân tử dựng hàm sóng từ những mảnh đặt trên từng hạt nhân. Nhiều chương trình dùng hình chuông, như trong @exr:hyd-bell, vì tích phân với hình chuông thì dễ. Hình chuông không có chỗ gãy, nên chương trình phải dùng vài hình chuông để bắt chước một đỉnh nhọn. Bản thân chỗ gãy lại có ích để kiểm tra kết quả, vì độ dốc của nó phải khớp với điện tích của hạt nhân.

Người ta dùng laser để tạo ra các nguyên tử có $n$ từ 50 đến 100 cho máy tính lượng tử. Một nguyên tử như thế rộng hàng trăm nanômét. Nó cảm nhận được nguyên tử bên cạnh cách nó vài micrômét, còn ở trạng thái cơ bản thì không.

Phương pháp ở Mục 9 đã được dùng cho các phân tử và các lớp mỏng. Nó cho biết electron ở obitan nào trước khi bị đánh bật ra. Mỗi obitan có bức hình động lượng của riêng mình.

## Sách khác

Griffiths và Schroeter đi cùng một con đường với hai đầu và chuỗi, và họ in nhiều bức hình của mật độ [@griffiths2018]. Shankar coi vectơ của đường elip là một toán tử và dùng nó để tìm ra $n^2$ trạng thái [@shankar1994]. Landau và Lifshitz giải phương trình cả ở phía trên mức không, và cho các công thức của những giá trị trung bình [@landau1977].

## Thảo luận

- Các đường tròn của Bohr không tồn tại, còn các năng lượng của ông thì đúng. Lí thuyết của ông có sai không?
- Có người nói: "Electron là một viên bi chạy quá nhanh nên không nhìn thấy được, và đám mây là bức ảnh nhoè của nó." Phép đo nào nói ngược lại?
- Nguyên tử không có mép. Khi nói hai nguyên tử chạm nhau, bạn muốn nói gì?
- Trong một thế giới có bốn chiều không gian, lực hút của một điện tích sẽ tỉ lệ với $1/r^3$. Ở đó có thể có nguyên tử không?
- Năng lượng phụ thuộc vào $n$, mà $n$ là tổng của hai số đếm. Vì sao một tổng các số đếm không phải là thứ tự nhiên nhất cho một định luật của tự nhiên?
- Một hành tinh có $n$ khổng lồ. Vì sao không ai nhìn thấy đám mây của nó?
- Các mức chen chúc nhau ngay dưới mức không, và chúng nhiều vô hạn. Vì sao chiếc hộp vách cứng không có cảnh chen chúc như thế?
- "Electron s không có mômen động lượng, nên nó đung đưa xuyên thẳng qua hạt nhân." Trong câu này, điều gì đúng và điều gì sai?
- Điều nào làm bạn ngạc nhiên hơn: một nguyên tử hiđrô to hơn các nguyên tử khác, hay một nguyên tử hơi nặng hơn?
- Một tấm tranh vẽ năm obitan d, và một cái trông khác bốn cái còn lại. Thiên nhiên có ưa trục nào hơn không?
- Một công thức cho các mức khớp đến một phần mười nghìn. Khi nào thì bạn dừng lại, và khi nào thì bạn đi tìm phần còn thiếu?

## Đi tiếp đến đâu

Chương 9 mô tả spin, thứ cho mỗi trạng thái của chương này hai khả năng. Trong Chương 10, một electron thứ hai đi vào nguyên tử, và số đếm $2n^2$ trở thành bảng tuần hoàn các nguyên tố. Chương 11 xem xét những khoảng tách nhỏ còn sót lại, và kích thước của proton. Chương 12 tìm kích thước $b$ tốt nhất của một đám mây trong những trường hợp không có lời giải chính xác. Trong Tập Q3, hai proton dùng chung một electron, và chính điều đó giữ phân tử lại với nhau. Tập Q4 cần nguyên tử hiđrô cho những electron làm cho chất bán dẫn hoạt động.

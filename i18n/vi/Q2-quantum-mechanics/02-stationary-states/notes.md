---
title: Ghi chú
source: content/Q2-quantum-mechanics/02-stationary-states/notes.md
source_hash: "7607ace7"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Erwin Schrödinger tìm ra phương trình của mình vào khoảng cuối năm 1925, lúc đầu ở vùng núi Arosa, rồi ở nhà tại Zürich. Bài báo đầu tiên ra đời đầu năm 1926 [@schrodinger1926]. Trong đó có phương trình không chứa thời gian, cùng với lời giải cho nguyên tử hiđrô. Trước đó Bohr phải tự tay đặt các số nguyên vào nguyên tử. Schrödinger chỉ ra rằng trong lí thuyết của ông chúng tự xuất hiện, giống như số nút của một sợi dây đang rung. Phương trình có thời gian đến sau cùng, trong bài thứ tư của loạt bài ấy, vào mùa hè. Trong bộ sách này, bạn gặp hai phương trình theo thứ tự ngược lại.
:::

Quy tắc về số nút có trước cơ học lượng tử rất lâu. Vào những năm 1830, Charles Sturm ở Paris nghiên cứu nhiệt truyền thế nào trong một thanh không đồng đều. Các hình dạng ông tìm được tuân theo một phương trình cùng loại với @eq:sst-tise, và ông đếm được số không điểm của chúng mà không cần giải. Cách đếm của ông đúng cho mọi giếng trong chương này.

Suốt năm mươi năm, hạt trong hộp và giếng hữu hạn chỉ là bài tập cho sinh viên. Không ai làm được một cái giếng như thế cho electron. Rồi người ta nuôi được tinh thể theo từng lớp nguyên tử một, và năm 1974 bài tập ấy trở thành thí nghiệm [@dingle1974].

Giếng đôi bước vào vật lí cùng với amoniac. Năm 1927, trong các bài báo về phổ của phân tử, Friedrich Hund mô tả một hạt rò từ giếng này sang giếng bên cạnh như thế nào. Phổ của amoniac có những cặp vạch nằm sát nhau, và năm 1932 David Dennison và George Uhlenbeck tính độ cao của cái rào từ những cặp ấy. Sau đó Cleeton và Williams đo trực tiếp độ tách, bằng sóng dài một xentimét [@cleeton1934].

## Ứng dụng ngày nay

Một hạt tinh thể chỉ rộng vài nanômét là một chiếc hộp của electron theo cả ba chiều. Hạt càng nhỏ thì các mức càng cao, và ánh sáng nó phát ra càng ngả về phía xanh lam. Cùng một chất, hạt to phát ánh sáng đỏ, hạt nhỏ phát ánh sáng xanh lam. Những hạt như thế, gọi là chấm lượng tử, tạo ra màu sắc trên nhiều màn hình ti vi. Moungi Bawendi, Louis Brus và Aleksey Yekimov nhận giải Nobel hoá học năm 2023 nhờ chúng.

Laser dùng giếng lượng tử gửi ánh sáng qua sợi quang nối các thành phố, và đọc mã vạch ở quầy tính tiền. Một lớp mỏng chỉ cần ít electron để phát sáng, nên laser như thế chạy được với dòng điện nhỏ.

Năm 1954, vạch của amoniac cho ra maser đầu tiên, một nguồn sóng có tần số ổn định [@gordon1954]. Trước đó vài năm, cũng vạch ấy đã điều khiển chiếc đồng hồ đầu tiên lấy nhịp từ các phân tử. Các nhà thiên văn vô tuyến dùng nó làm nhiệt kế. Trong những đám mây lạnh giữa các ngôi sao, amoniac phát ra vài vạch ở gần $\qty{24}{GHz}$, và tỉ số độ mạnh của chúng cho biết nhiệt độ của đám mây.

Ai giải phương trình Schrödinger bằng máy tính cũng kiểm tra kết quả bằng các quy tắc của @sec:sst-shape. Số nút sai cho biết ngay là đã sót một mức, ngay cả khi năng lượng trông có vẻ hợp lí.

## Sách khác

Griffiths và Schroeter trình bày hộp, tổng của các trạng thái và giếng hữu hạn trong chương hai, cùng với lò xo và hạt tự do [@griffiths2018]. Shankar giải các bài toán một chiều trong Chương 5 của ông và chứng minh các quy tắc chung cho chúng [@shankar1994]. Ở cuối Chương 16, Feynman chỉ dùng vài hình vẽ để cho thấy vì sao một năng lượng sai làm đường cong chạy ra vô hạn [@feynman1965]. Nếu bạn thích @fig:sst-shooting, hãy đọc tiếp phần đó. Chương 8 và Chương 9 của ông trình bày phân tử amoniac và maser chỉ với hai biên độ, không cần hàm sóng.

## Thảo luận

- Trong một trạng thái dừng, không có gì đo được thay đổi. Vậy có thể nói là trong nó đang xảy ra điều gì không?
- Đồng hồ của một trạng thái dừng vẫn quay, mà không ai thấy nó quay. Hiệu của hai đồng hồ thì thấy được. Trong vật lí còn chỗ nào mà chỉ hiệu số mới có ý nghĩa?
- Electron trong tổng của hai trạng thái không có năng lượng xác định, vậy mà năng lượng trung bình của nó không đổi. Bạn giải thích thế nào cho một người bạn rằng ở đây năng lượng được bảo toàn?
- Chiếc hộp rộng ra gấp đôi trong chớp mắt mà electron không cần thêm năng lượng. Thay đổi có thật nào gần giống một cú nhảy như thế? Nó phải nhanh đến mức nào?
- Một hạt bụi trong một chiếc hộp hoàn hảo sẽ trở về sau 140 ngày. Muốn thấy điều ấy, bạn phải làm những gì?
- Có cái giếng giữ được electron, vậy mà ba phần tư số lần ta tìm thấy electron ở bên ngoài. Vậy electron có "ở trong" giếng không?
- Một phân tử amoniac ở trạng thái thấp nhất. Nguyên tử nitơ nằm ở phía nào của các nguyên tử hiđrô?
- Một phân tử đường và ảnh gương của nó là hai chất khác nhau. Vì sao không ai thấy nó chuyển từ dạng này sang dạng kia?
- Bạn chỉ thấy hình vẽ của một hàm sóng, không có trục. Bạn vẫn nói được gì về thế năng?

## Đi tiếp đến đâu

Chương này cho mỗi năng lượng một trạng thái và một đồng hồ riêng, rồi dựng mọi chuyển động từ hiệu của các đồng hồ. Chương 3 xét những trạng thái không bị giữ trong giếng. Chúng gặp các bậc và các rào, và cái đuôi từng nối hai giếng khi ấy dẫn ra khoảng không gian tự do. Chương 4 giải thế năng của lò xo. Các mức của nó cách đều nhau, nên bó sóng nào cũng trở về sau mỗi lần dao động. Chương 5 biến tích phân chồng phủ thành ngôn ngữ chung của các trạng thái và toán tử.

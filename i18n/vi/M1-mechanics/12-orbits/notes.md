---
title: Ghi chú
source: content/M1-mechanics/12-orbits/notes.md
source_hash: "2d45374b"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

Tycho Brahe đo vị trí các hành tinh trong hai mươi năm bằng những dụng cụ lớn và mắt thường, chính xác đến khoảng 2 phút góc. Johannes Kepler đến làm việc với ông ở Praha năm 1600 và nhận nghiên cứu quỹ đạo của Sao Hỏa. Mô hình đường tròn tốt nhất của Kepler lệch khỏi một số vị trí đến 8 phút góc. Người khác có lẽ đã đổ lỗi cho số liệu. Kepler tin số liệu hơn tin các đường tròn và tiếp tục làm việc. Trong cuốn *Astronomia nova* năm 1609, ông đưa ra elip và định luật diện tích [@kepler1609]. Ông tìm ra định luật 3 ngày 15 tháng 5 năm 1618 và công bố nó trong cuốn *Harmonices mundi* năm 1619 [@kepler1619]. Kepler không có nguyên nhân đúng cho định luật nào trong ba định luật.

Trong các lá thư từ tháng 11 năm 1679 đến tháng 1 năm 1680, Robert Hooke hỏi Isaac Newton về chuyển động của một hành tinh, xem nó như một chuyển động thẳng bị lực hút về Mặt Trời bẻ cong. Trong một lá thư ngày 6 tháng 1 năm 1680, ông đề xuất một lực hút giảm theo nghịch đảo bình phương khoảng cách, và trong một lá thư sau đó ông hỏi quỹ đạo là gì. Newton không trả lời các lá thư tháng 1, nhưng về sau ông nói rằng ông đã làm phép tính ngay khi ấy. Tháng 8 năm 1684, Edmond Halley đến Cambridge gặp Newton với cùng câu hỏi, và Newton nói rằng quỹ đạo là một elip. Tháng 11 năm 1684, ông gửi cho Halley một bản viết ngắn, *De motu*, và từ đó hình thành cuốn *Principia*, ra đời tháng 7 năm 1687 bằng tiền của Halley [@newton1687].

Mệnh đề đầu tiên của Quyển 1 là định luật diện tích, và @fig:newton-prop1 vẽ lại hình của Newton. Mệnh đề 11 chứng tỏ rằng một elip quanh một tiêu điểm cần một lực giảm theo $1/r^2$, như trong @exr:conic-force-law. Mệnh đề đảo, rằng mọi quỹ đạo dưới lực này là một đường conic, Newton chỉ phác qua. Jakob Hermann và Johann Bernoulli đưa ra chứng minh đầy đủ năm 1710, và chứng minh của Hermann dùng chính vectơ mà @der:eccentricity-vector dùng [@goldstein1976]. Laplace viết ra vectơ này năm 1799. Ngày nay nó mang tên Carl Runge, người đưa nó vào một cuốn sách về vectơ năm 1919, và Wilhelm Lenz, người dùng nó cho nguyên tử hiđrô năm 1924 [@goldstein1975].

::: figure fig:newton-prop1 {fig=m1-12-newton-prop1 width=0.9 alt="Một điểm S ở gần phía dưới. Một đường gấp khúc gồm ba bước thẳng, từ A đến B, từ B đến C và từ C đến D, gấp về phía S tại B và tại C. Các đường nét đứt kéo dài thẳng mỗi bước đến các điểm c và d, và các đường chấm chấm từ c đến C và từ d đến D song song với các đường từ B và từ C đến S. Ba tam giác SAB, SBC và SCD được tô màu và có diện tích bằng nhau."}
Chứng minh định luật diện tích của Newton, Mệnh đề 1 của Quyển 1 của *Principia* [@newton1687]. Nếu không có lực, vật đi tiếp từ $B$ đến $c$, với $Bc = AB$, và hai tam giác $SAB$ và $SBc$ có diện tích bằng nhau (@exr:free-body-areas). Một cú hích ngắn về phía $S$ tại $B$ đưa vật đến $C$ thay vì $c$, với $Cc$ song song với $SB$. Vậy $SBC$ và $SBc$ có cùng đáy $SB$ và cùng chiều cao, nên có cùng diện tích. Khi số cú hích nhỏ tăng lên vô hạn, các cú hích trở thành một lực xuyên tâm.
:::

## Ứng dụng ngày nay

- Mỗi vệ tinh GPS đi hai vòng quanh Trái Đất trong một ngày sao, trên quỹ đạo bán kính $26\,562\ \mathrm{km}$ mà @sec:gps tìm được từ định luật 3. Máy thu tính vị trí của từng vệ tinh từ các yếu tố quỹ đạo mà vệ tinh phát xuống, gồm $a$, $e$ và các góc của chương này, cùng với những hiệu chỉnh nhỏ.
- Năm 1995, Michel Mayor và Didier Queloz thấy ngôi sao 51 Pegasi lúc tiến lại gần ta, lúc lùi ra xa, với chu kì 4,2293 ngày và tốc độ khoảng 59 m/s [@mayor1995]. Định luật 3, cùng với khối lượng của ngôi sao, đặt hành tinh của nó ở khoảng 0,05 au, chưa đến một phần bảy khoảng cách từ Sao Thủy đến Mặt Trời. Từ đó, hàng nghìn hành tinh của các ngôi sao khác đã được tìm thấy bằng cùng phương pháp này, và bằng sự mờ đi của ngôi sao khi một hành tinh đi ngang qua nó.
- Gần như mọi khối lượng trong hệ Mặt Trời đều tìm được từ một quỹ đạo và định luật 3: khối lượng Mặt Trời từ các hành tinh, khối lượng Sao Mộc từ các vệ tinh của nó (@exr:ganymede-jupiter), và khối lượng một tiểu hành tinh từ một tàu vũ trụ bay ngang qua hay bay quanh nó.

## Đi tiếp đến đâu

Các mục 12.5 đến 12.7 cho vật trung tâm chuyển động, điều này đưa cả hai khối lượng vào định luật 3. Các mục này cũng dùng năng lượng của quỹ đạo cho sự thoát, cho việc chuyển từ quỹ đạo này sang quỹ đạo khác và cho các vệ tinh của Trái Đất. Chương 13 xét các hệ quy chiếu quay. Một người quan sát quay cùng vật thấy một lực li tâm $m\dot\theta^2 r = L^2/(mr^3)$, chính là lực ứng với số hạng $L^2/(2mr^2)$ trong thế năng hiệu dụng. Tập M3 (Cơ học giải tích) suy ra $\mathbf{L}$ không đổi và vectơ tâm sai không đổi từ các đối xứng của bài toán Kepler, bằng định lí Noether và phương pháp Hamilton và Jacobi. Tập M9 (Cơ học thiên thể và Động lực học du hành vũ trụ) thêm lực hút của các hành tinh khác và khớp quỹ đạo với số liệu theo dõi. Trong Tập Q2 (Cơ học lượng tử), cùng thế năng hiệu dụng đó, với $L^2$ thay bằng $\ell(\ell+1)\hbar^2$, cho các mức năng lượng của nguyên tử hiđrô. Ở đó vectơ tâm sai giải thích vì sao các mức có $\ell$ khác nhau và cùng $n$ có cùng năng lượng. Trong Tập R2 (Thuyết tương đối rộng), thế năng hiệu dụng có thêm một số hạng theo $1/r^3$, và elip quay chậm; với Sao Thủy góc quay là 43″ mỗi thế kỉ.

## Sách tham khảo khác

- Kleppner và Kolenkow trình bày cẩn thận lực xuyên tâm, thế năng hiệu dụng và các quỹ đạo conic, ở mức cao hơn chương này một chút [@kleppner2014, Chapter 10].
- Morin có nhiều bài tập về lực xuyên tâm và quỹ đạo, từ dễ đến khó [@morin2008, Chapter 7].
- Feynman kể câu chuyện từ Tycho và Kepler đến Newton, và cho thấy lực hấp dẫn giải thích thủy triều và chuyển động của Mặt Trăng như thế nào [@feynman1963, Chapter 7].
- Curtis trình bày các yếu tố quỹ đạo, việc chuyển giữa các quỹ đạo và các con số của những sứ mệnh thật, ở mức một khóa học kĩ thuật [@curtis2020].
- French trình bày dài về chuyển động dưới lực xuyên tâm, cùng với lịch sử từ Kepler đến Newton [@french1971].

## Thảo luận

1. Kepler có số liệu của Tycho mà không có lí thuyết về lực. Newton có lí thuyết về lực và ít số liệu hơn ta bây giờ rất nhiều. Ai trong hai người đóng góp nhiều hơn vào việc chứng tỏ rằng các hành tinh tuân theo cùng một vật lí như một hòn đá trên Trái Đất?
2. Định luật diện tích đúng với mọi lực xuyên tâm, còn elip có tâm lực ở một tiêu điểm chỉ đúng với định luật nghịch đảo bình phương. Mỗi định luật Kepler cho bạn biết gì về lực tác dụng lên một hành tinh?
3. Một hành tinh của một ngôi sao khác được tìm thấy chỉ nhờ sự lắc lư của ngôi sao. Những tính chất nào của hành tinh bạn có thể tìm được từ chu kì và tốc độ của sự lắc lư đó, và những tính chất nào vẫn chưa biết?

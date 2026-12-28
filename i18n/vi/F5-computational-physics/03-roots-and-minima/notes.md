---
title: Ghi chú
source: content/F5-computational-physics/03-roots-and-minima/notes.md
source_hash: "8bef104d"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Kepler tìm ra phương trình của mình khi khớp quỹ đạo của Sao Hỏa với các quan sát của Tycho Brahe, và ông công bố nó năm 1609 [@kepler1609]. Sao Hỏa có $e = 0{,}093$, nên vài vòng đoán rồi sửa đã cho $E$ với độ chính xác của số liệu. Kepler viết rằng ông không biết cách nào giải trực tiếp phương trình này, và ông đề nghị các nhà hình học tìm ra một cách. Trong ba thế kỉ sau đó, Newton, Lagrange, Bessel và nhiều người khác đã đưa ra các chuỗi, các bảng số và các phương pháp đồ thị cho nó. Không cách nào trong số đó cho $E$ bằng một số hữu hạn các hàm thông thường.
:::

::: note {for=history}
Newton mô tả phương pháp của mình trong *De analysi*, một chuyên luận có lẽ viết vào năm 1669 [@ypma1995]. Nó được lưu truyền qua các bản chép tay. Bản in đầu tiên trình bày phương pháp này nằm trong một cuốn sách của John Wallis năm 1685, còn bản thân chuyên luận được in năm 1711. Ví dụ của Newton là phương trình bậc ba $x^3 - 2x - 5 = 0$, có nghiệm là 2,0945515. Ông không dùng giải tích. Ông viết $x = 2 + p$, chỉ giữ các số hạng của phương trình bậc ba là tuyến tính theo $p$, và tìm được $p = 0{,}1$. Sau đó ông viết $p = 0{,}1 + q$ trong phương trình bậc ba mới theo $p$ và lặp lại bước đó. Trong lần xuất bản thứ hai và thứ ba của *Principia*, năm 1713 và 1726, ông dùng bước này lặp đi lặp lại cho phương trình Kepler. Đó là lần đầu tiên nó được dùng theo lối lặp cho một phương trình không phải là đa thức.
:::

::: note {for=history}
Joseph Raphson công bố một dạng đơn giản hơn năm 1690. Ông lấy mỗi số hiệu chỉnh từ chính phương trình bậc ba ban đầu tại ước lượng mới nhất, như @eq:rts-newton làm. Năm 1740, Thomas Simpson đưa ra bước này bằng các fluxion, tức các đạo hàm ngày nay. Quy tắc của ông dùng được cho các phương trình không phải đa thức và cho các hệ hai phương trình. Ypma [@ypma1995] cho rằng cái tên "Newton-Raphson-Simpson" sẽ sát với sự thật hơn.
:::

::: note {for=history}
Nhiều chương trình của thập niên 1960 kết hợp phương pháp chia đôi với các bước dọc theo dây cung. Brent [@brent1971] kể ra các phiên bản của van Wijngaarden, Zonneveld và Dijkstra (1963), Wilkinson (1967), Peters và Wilkinson (1969) và Dekker (1969). Với một số hàm, phiên bản của Dekker chỉ thu hẹp khoảng chứa nghiệm từng bước rất nhỏ. Brent dựng một hàm như vậy cho một khoảng dài 1 và dung sai $2\delta$ với $\delta = 10^{-12}$. Ở đó phiên bản của Dekker cần khoảng $10^{12}$ lần tính. Quy tắc năm 1971 của Brent buộc phải chia đôi ít nhất một lần trong mỗi $2\log_2(w/\delta)$ bước, với một khoảng dài $w$. Nhờ đó phương pháp cần nhiều nhất khoảng $(\log_2(w/\delta))^2$ lần tính, tức 1600 lần trong ví dụ trên. Ông cũng thêm phép nội suy bậc hai ngược, trung bình tiết kiệm khoảng nửa lần tính cho mỗi nghiệm. Bài báo trình bày các chương trình bằng ALGOL 60. Cuốn sách năm 1973 của ông [@brent1973] bàn kĩ các phương pháp này, cùng với một phương pháp cùng loại để tìm cực tiểu.
:::

::: note {for=history}
Năm 1893, Wien chứng minh bằng nhiệt động lực học rằng đỉnh phổ của một vật đen dịch chuyển theo $1/T$ [@wien1893]. Nhiệt động lực học không xác định được hằng số. Lummer và Wien đề xuất dùng một hốc kín có một lỗ nhỏ làm vật đen cho các phép đo [@lummer1895]. Định luật Planck năm 1900 [@planck1900b] xác định dạng của phổ, và cùng với nó là đỉnh tại $x = 4{,}965114$. Năm 1901, Planck dùng các hằng số đo được của phổ để tính ra những giá trị đầu tiên của $h$ và $k$ [@planck1901]. Từ năm 2019, chiều đi đã đảo ngược: $h$ và $k$ được cố định [@bipm2019], còn $b$ suy ra từ chúng và từ nghiệm của @eq:rts-wien.
:::

## Đi tiếp về đâu

Chương 4 tính đạo hàm từ các giá trị của $f$ mà không cần công thức của $f'$, đúng như hệ số góc dây cung làm với hai điểm. Chương 5 đặt các nút của quy tắc Gauss tại nghiệm của các đa thức Legendre. Chương 6 đi các bước ẩn; với một phương trình phi tuyến, mỗi bước như vậy là một nghiệm cần tìm. Chương 9 dùng phương pháp bắn theo năng lượng của một giếng thế. Khi đó mỗi mức năng lượng là nghiệm của một hàm được tính bằng một bộ tích phân số. Chương đó cũng gặp lại các nghiệm 1,8751 và 4,6941 của thanh bị kẹp trong @exr:rts-beam. Chương 8 khớp dữ liệu bằng bình phương tối thiểu, tức là tìm cực tiểu của một tổng bình phương. Chương 14 bắt đầu các lần chạy với argon từ cặp Lennard-Jones của @sec:rts-minima. Sự hội tụ của phương pháp Newton được trình bày như một vấn đề toán học trong math3:C1.

## Các sách khác

Press và các đồng tác giả [@press2007] bàn về tìm nghiệm trong Chương 9 của họ. Chương này gồm phương pháp chia đôi, phương pháp dây cung, phương pháp Brent và phương pháp Newton, cùng một hướng dẫn ngắn để lựa chọn. Chương 10 của họ bàn về cực tiểu, từ lát cắt vàng và phương pháp Brent cho một biến tới các phương pháp cho nhiều biến. Newman [@newman2013] bàn về phương trình phi tuyến trong Chương 6 của ông, với các ví dụ vật lí và các chương trình Python ngắn. Bài báo [@brent1971] và cuốn sách [@brent1973] của Brent là nguồn của các phương pháp an toàn trong @sec:rts-secant. Ypma [@ypma1995] kể lại lịch sử của phương pháp Newton từ các văn bản gốc.

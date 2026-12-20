---
title: Cách dùng cuốn sách này
source: content/F3-mathematical-methods-for-physics-i/00-front/01-f3-how-to-use.md
source_hash: "4ef343a0"
translator: agent
reviewed_by: ""
---

Ba sợi dây kéo một cái vòng, và cái vòng không chuyển động. Một con lắc dao động chậm hơn một chút khi nó dao động xa. Một cốc cà phê nguội nhanh lúc đầu rồi chậm dần, chậm dần. Một tòa tháp bằng thước kẻ bị lắc ở chân thì đung đưa hỗn độn, nhưng sự hỗn độn đó là tổng của ba chuyển động gọn gàng. Mỗi điều trên là một thí nghiệm nhỏ mà bạn có thể làm ở nhà, và mỗi điều cần một phần toán học để giải thích: một tổng vectơ, một chuỗi, một phương trình vi phân, một vectơ riêng. Cuốn sách này dạy phần toán học đó theo cách một nhà vật lí dùng nó. Mỗi phương pháp bắt đầu từ một bài toán vật lí, đi kèm một hình vẽ, và kết thúc bằng một con số mà bạn kiểm tra được bằng một phép đo. @fig:f3-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:f3-chapter-graph {fig=f3-front-chapter-graph width=1 alt="Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I Vectors, series and integrals, with Chapters 1 to 3, is on the left. On the right, one above the other, are Part II Vector calculus, with Chapters 4 to 9, Part III Linear algebra, with Chapters 10 and 11, and Part IV Differential equations and Fourier series, with Chapters 12 to 14. An arrow goes from Part I to each of the other three parts."}
Mười bốn chương của cuốn sách này trong bốn phần. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Các Phần II, III và IV đều dùng Phần I, và bạn có thể đọc chúng theo bất kì thứ tự nào sau Phần I.
:::

## Vì sao nên đọc

Các định luật vật lí được viết bằng toán học. Một lực có hướng, nên nó là một vectơ. Một trường lấp đầy không gian, nên các định luật của nó dùng gradient, divergence và rôta. Một dao động nhỏ là tổng của các mode, và các mode là các vectơ riêng của một ma trận. Một tín hiệu lặp lại là tổng của các hàm sin. Khi bạn biết các phương pháp, một định luật mới đọc lên như một câu văn; khi bạn không biết, nó đọc lên như một mật mã. Phần lớn sinh viên gặp các phương pháp này trong một khóa toán chứng minh chúng, và trong một khóa vật lí dùng chúng mà không giải thích một lời. Cuốn sách này đứng giữa hai khóa đó. Nó cho thấy mỗi phương pháp có nghĩa gì với một hệ vật lí, cách thiết lập nó, cách kiểm tra kết quả, và khi nào nó không còn đúng.

Khi học xong cuốn sách, bạn có thể:

- cộng các lực và các mômen lực như các vectơ trong ba chiều, và viết một dao động thành phần thực của một số phức quay;
- khai triển một công thức vật lí theo một tham số nhỏ, giữ đúng số số hạng cần thiết, và chặn sai số;
- thiết lập và tính các tích phân của vật lí trong một, hai và ba chiều, trong hệ tọa độ hợp với tính đối xứng của bài toán;
- tính gradient, divergence và rôta của một trường từ một công thức hoặc từ dữ liệu đo, và nói mỗi đại lượng có nghĩa gì về vật lí;
- tính tích phân đường và tích phân mặt, và dùng các định lí Gauss và Stokes để chuyển một định luật giữa dạng tích phân và dạng vi phân của nó;
- giải hệ tuyến tính của một mạch điện, và tìm các mode chuẩn của một hệ liên kết như các vectơ riêng của một ma trận;
- giải các phương trình tuyến tính cấp một và cấp hai của vật lí, và đọc một đường cong cộng hưởng;
- khai triển một tín hiệu tuần hoàn thành chuỗi Fourier và so sánh các hệ số với một phổ đo được.

## Cuốn sách dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học học vật lí hoặc kĩ thuật. Nó cũng dành cho người lớn tự học muốn có phần toán học mà phần còn lại của vật lí dùng. Bạn cần vật lí phổ thông: lực, công, năng lượng và chuyển động quay, như trong S15 Năng lượng, động lượng và chuyển động quay. Bạn cần toán phổ thông: đại số, lượng giác, vectơ trong mặt phẳng, đạo hàm của một đa thức và của hàm sin, và tích phân như diện tích dưới một đồ thị. Cuốn sách không cần M1 Cơ học hay Math 3.0 trước. Phần lớn người đọc học cuốn sách này trong cùng năm với M1 Cơ học, M2 Dao động và sóng và E1 Điện học và từ học, và mỗi cuốn đó dùng các phương pháp của cuốn này. F4 Phương pháp toán cho vật lí II và F5 Vật lí tính toán bắt đầu từ nó.

Hãy làm bài kiểm tra @sec:f3-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu nơi dạy kĩ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Cuốn sách này và Math 3.0

Math 3.0 là bộ sách toán đi cùng bộ sách này. Các cuốn của nó chứng minh các định lí mà cuốn sách này dùng: N1 Giải tích, N2 Giải tích nhiều biến, N4 Phương trình vi phân thường, N8 Giải tích Fourier, A1 Đại số tuyến tính, và S23 Vectơ và số phức. Hai bộ sách chia công việc như sau.

- Cuốn sách này phát biểu mỗi kết quả, cho thấy vì sao nó đúng bằng một hình vẽ hoặc một lập luận ngắn, và dùng nó cho vật lí. Chứng minh đầy đủ ở lại trong Math 3.0, và văn bản nêu tên cuốn sách và chương, như "chứng minh ở math3:N2, Chương 15".
- Mỗi phương pháp được kiểm tra bằng số. Một ví dụ có lời giải hoặc một hình kiểm tra phương pháp trên một trường hợp đã biết đáp án, để bạn thấy phương pháp hoạt động ngay cả khi bạn bỏ qua chứng minh.
- Một từ của toán học, như vectơ, đạo hàm, gradient hay trị riêng, có định nghĩa trong Math 3.0. Cuốn sách này nêu tên cuốn sách đó ở lần dùng đầu tiên. Các từ in đậm trong cuốn sách này là các ý tưởng vật lí đi cùng các phương pháp, như tham số nhỏ, phần tử khối lượng, thông lượng của một trường và dạng mode.

Bạn có thể đọc cuốn sách này mà không cần Math 3.0. Khi một chứng minh làm bạn quan tâm, hoặc khi một bước chưa rõ, hãy theo đường dẫn.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình lớn và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. "Bạn đã sẵn sàng chưa?": vài câu hỏi ngắn về các chương trước mà chương dùng.
4. "Dự đoán": một câu hỏi để trả lời trước khi đọc. Hãy viết câu trả lời ra. Chương sẽ quay lại câu hỏi đó.
5. Các mục. Một mục bắt đầu từ một bài toán vật lí, thiết lập phương pháp với một hình, làm từng bước, và kiểm tra kết quả bằng đơn vị và bằng một trường hợp mà bạn biết đáp án. Các ví dụ có lời giải đưa ra một ước lượng trước, rồi các con số với đơn vị của chúng. Mỗi mục kết thúc bằng các câu hỏi "Tự kiểm tra", có đáp án ở cuối chương.
6. Một bài thực hành. Phần lớn là thực hành tại nhà với bộ dụng cụ dưới đây; một số là thực hành với dữ liệu, dùng một bộ dữ liệu đã công bố. Mỗi bài thực hành tại nhà có một hộp quy tắc an toàn.
7. Quan niệm sai: những ý tưởng sai mà nhiều sinh viên có, và bằng chứng cho thấy vì sao chúng sai.
8. Một bản tóm tắt, với một bảng các kí hiệu mới.
9. Bài tập trên một thang ba bậc. Một sao (★) là dùng trực tiếp một mục. Hai sao (★★) cần chọn một phương pháp hoặc dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và phần lớn có gợi ý. Bài tập có năm loại: ước lượng, suy dẫn, tính toán, bài tập với dữ liệu và bài tập từ đời sống và công nghệ. Lời giải các bài một sao và hai sao và gợi ý cho các bài ba sao nằm ở cuối chương.
10. Ghi chú: lịch sử của các phương pháp với các bài báo gốc, các ứng dụng ngày nay, các sách khác, và các câu hỏi để thảo luận với một người bạn hoặc một lớp học.

Một số hình có dạng chuyển động trên trang web của cuốn sách. Ở đó bạn có thể kéo các vectơ của một tổng, di chuyển một điểm trên bản đồ đường đồng mức và xem gradient đi theo, đẩy một mặt qua một trường và xem thông lượng thay đổi, cho một tòa tháp dao động theo một mode của nó, và cộng từng hàm sin một để dựng một sóng vuông. Sách in cho thấy một trạng thái của mỗi hình chuyển động.

Các hộp có tên "Trong Lean" nối một bước toán học với một chứng minh mà máy tính đã kiểm tra trong chương trình Lean. Bạn có thể bỏ qua các hộp này. Một định luật vật lí không phải là một định lí: thí nghiệm ủng hộ nó, và Lean chỉ kiểm tra phần toán học suy ra từ nó.

## Các bài thực hành và bộ dụng cụ

Bạn làm phần lớn các bài thực hành ở nhà, với một điện thoại và một bộ dụng cụ nhỏ. @fig:f3-kit-map cho thấy chương nào dùng món nào. Điện thoại chạy ứng dụng miễn phí phyphox, đọc gia tốc kế, từ kế, khí áp kế, vị trí và micro, phát âm thanh, và hiển thị phổ. Cả bộ dụng cụ, không kể điện thoại, giá khoảng 65 đô la Mỹ năm 2026, và nhiều gia đình đã có phần lớn các món. Bài thực hành của Chương 14 làm tốt hơn với một điện thoại thứ hai, mà bạn có thể mượn của một người bạn; bài thực hành đó cũng nói cách làm với một điện thoại và một máy tính xách tay.

::: figure fig:f3-kit-map {fig=f3-front-kit-map width=1 alt="A grid with the thirteen items of the kit in rows and the fourteen chapters in columns. A dot marks each chapter that uses an item. The phone with phyphox is used in Chapters 1, 2, 5, 7, 8, 9, 11 and 14. The multimeter is used in Chapters 10 and 13, and the Arduino board in Chapter 13. Every chapter uses at least one item."}
Bộ dụng cụ của cuốn sách và các chương dùng mỗi món. Điện thoại là dụng cụ đo chính: nó đo gia tốc, từ trường, áp suất, vị trí và âm thanh.
:::

Các bài thực hành của cuốn sách này không dùng điện lưới và không dùng điện áp trên 9 V. Các quy tắc sau áp dụng cho mọi bài thực hành:

- Chỉ dùng pin và cổng USB của một máy tính xách tay. Không làm đoản mạch pin, và đặt một điện trở ít nhất 100 Ω trong mỗi nhánh của một mạch.
- Một tụ hóa có cực tính và một điện áp định mức. Hãy nối nó đúng chiều, dùng nó dưới điện áp định mức, và cho nó phóng điện qua một điện trở trước khi chạm vào dây của nó.
- Nam châm mạnh kẹp da và vỡ khi chúng hút dính vào nhau. Hãy giữ chúng xa máy tạo nhịp tim, thẻ ngân hàng và trẻ nhỏ, vì trẻ có thể nuốt chúng.
- Đồ uống nóng gây bỏng. Hãy dùng một cái cốc trên một mặt bàn vững, bắt đầu dưới 80 °C, và giữ dây của nhiệt kế xa mép bàn.
- Một con lắc và một tòa tháp bằng thước kẻ thì đung đưa. Hãy làm các bài thực hành này ở một chỗ trống, xa mặt người và đồ thủy tinh.
- Trong các bài thực hành bạn làm khi đang đi bộ, trên cầu thang hay trên một ngọn đồi, hãy cầm điện thoại và để nó ghi. Đừng đọc nó khi bạn đang di chuyển.

## Số liệu, đơn vị và hằng số

Cuốn sách dùng đơn vị SI trong mọi chương. Các hằng số lấy từ bộ giá trị CODATA 2022 của các hằng số cơ bản [@mohr2025]. Mỗi con số từ một phép đo có một độ bất định. Các ví dụ có lời giải giữ hai hoặc ba chữ số có nghĩa, và các bài thực hành cho mỗi kết quả kèm độ bất định của nó và so sánh nó với dự đoán. Các bài thực hành dùng phép khớp đường thẳng và các quy tắc về độ bất định của F2 Đo lường và độ bất định, và cuốn sách nhắc lại mỗi quy tắc trong một câu khi dùng nó.

## Kí hiệu

Cuốn sách dùng các quy ước sau từ Chương 1 đến hết.

- Một vectơ được in đậm đứng, như $\mathbf{F}$, và độ dài của nó là $\lvert\mathbf{F}\rvert$ hoặc $F$. Một vectơ đơn vị có dấu mũ. Các vectơ đơn vị của các trục là $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$, để chữ $i$ dành cho $\sqrt{-1}$.
- Một ma trận là một chữ hoa không chân, như $\mathsf{K}$, và một vectơ cột là một chữ thường in đậm, như $\mathbf{x}$.
- Tích có hướng theo quy tắc bàn tay phải. Pháp tuyến của một mặt kín hướng ra ngoài. Pháp tuyến của một mặt hở và chiều đi quanh biên của nó đi cùng nhau theo quy tắc bàn tay phải.
- Tọa độ cầu của một điểm là $(r, \theta, \varphi)$: khoảng cách từ gốc, góc tính từ trục $+z$, và góc quanh trục $z$. Tọa độ trụ là $(s, \varphi, z)$, trong đó $s$ là khoảng cách từ trục $z$. Chữ $\rho$ dành cho khối lượng riêng.
- Một đại lượng dao động là phần thực của một đại lượng phức quay: $x(t) = \operatorname{Re}\left(\tilde{x}\,e^{i\omega t}\right)$. Các kĩ sư viết $j$ cho $\sqrt{-1}$; cuốn sách này viết $i$.
- Chữ d của một đạo hàm hay một tích phân được in đứng, như trong $\mathrm{d}x$, và một dấu chấm trên một chữ là đạo hàm theo thời gian.

Bảng kí hiệu ở cuối mỗi chương liệt kê các kí hiệu mà chương đưa vào, và bảng kí hiệu ở cuối sách liệt kê tất cả.

## Bốn phần

Phần I, các Chương 1 đến 3, là bộ công cụ của mọi chương sau: vectơ và số phức, đạo hàm và chuỗi, và tích phân. Phần II, các Chương 4 đến 9, là giải tích vectơ. Nó bắt đầu với tích phân trên diện tích và thể tích, đi tiếp đến các trường và gradient, divergence và rôta của chúng, rồi đến tích phân dọc theo đường và trên mặt, và đến các định lí Gauss và Stokes nối chúng với nhau. Nó kết thúc với các toán tử đó trong tọa độ trụ và tọa độ cầu. Phần III, các Chương 10 và 11, là đại số tuyến tính: hệ tuyến tính, ma trận, định thức, và các trị riêng cho các mode của một hệ dao động. Phần IV, các Chương 12 đến 14, là phương trình vi phân và chuỗi Fourier: các phương trình cấp một của sự nguội đi và của sự nạp điện, các phương trình cấp hai của sự tắt dần và cộng hưởng, và tổng các hàm sin tạo nên mọi tín hiệu tuần hoàn.

Mốc của cuốn sách có hai phần. Trong bài thực hành của Chương 8, bạn đo từ trường của một nam châm trên sáu mặt của một cái hộp bằng điện thoại và chứng tỏ rằng thông lượng tổng đi ra khỏi hộp bằng không trong phạm vi độ bất định của nó. Trong bài thực hành của Chương 11, bạn quay phim một tòa tháp bằng thước kẻ, đo tần số của ba mode của nó, và so sánh chúng với các trị riêng của ma trận của nó.

## Những ý tưởng chung với các cuốn sách khác

Mỗi ý tưởng của bộ sách có một nơi chính, và các cuốn sách khác dùng nó bằng cách dẫn chiếu. Phần vật lí trong các ví dụ của cuốn sách này có nơi chính ở các cuốn sách khác: lực, năng lượng và chuyển động quay trong S15 và M1 Cơ học, dao động tử và các mode chuẩn trong M2 Dao động và sóng, và các trường, định luật Gauss và các mạch điện trong E1 Điện học và từ học. Cuốn sách này nêu trong một hoặc hai câu những gì mỗi ví dụ cần, nên bạn không cần các cuốn đó trước; nó nêu tên chúng như sách đọc thêm. Các chứng minh của các phương pháp có nơi chính trong Math 3.0. Cuốn sách này là nơi chính của các ý tưởng vật lí đi cùng các phương pháp: tham số nhỏ của một khai triển, phần tử khối lượng, bản đồ trường, mật độ nguồn và mật độ lưu số, thông lượng và lưu số của một trường, dạng tích phân và dạng vi phân của một định luật, dạng mode, sự hồi phục hàm mũ, đường cong cộng hưởng và các biên độ điều hòa của một tín hiệu.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các Phần II, III và IV đều chỉ cần Phần I, nên bạn cũng có thể đọc chúng theo thứ tự mà các khóa học khác của bạn cần. Ba lộ trình ngắn hơn:

- Cùng với M1 Cơ học: các Chương 1 đến 4 và 12. Chúng bao gồm vectơ, mômen lực, chuỗi gần vị trí cân bằng, công và mômen quán tính, và các phương trình của lực cản và của sự nguội đi.
- Cùng với E1 Điện học và từ học: các Chương 1, 4 đến 9, 12 và 13. Chúng bao gồm các trường, thông lượng, các định lí Gauss và Stokes, các toán tử trong tọa độ cầu, và các mạch điện.
- Cùng với M2 Dao động và sóng: các Chương 1, 2, 10, 11, 13 và 14. Chúng bao gồm số phức, gần đúng điều hòa, ma trận và trị riêng, cộng hưởng, và chuỗi Fourier.

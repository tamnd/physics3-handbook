---
title: Cách dùng cuốn sách này
source: content/F3-mathematical-methods-for-physics-i/00-front/01-f3-how-to-use.md
source_hash: "92631a03"
translator: agent
reviewed_by: ""
---

Ba sợi dây kéo một cái vòng mà vòng vẫn đứng yên. Một con lắc kéo lệch nhiều thì dao động chậm hơn một chút. Một cốc cà phê lúc đầu nguội nhanh, về sau nguội mỗi lúc một chậm. Một tòa tháp ghép bằng thước kẻ, khi bị lắc ở chân, thì đung đưa lộn xộn, nhưng chuyển động lộn xộn ấy là tổng của ba chuyển động đều đặn. Bạn có thể làm từng thí nghiệm nhỏ này ở nhà, và mỗi thí nghiệm cần một phần toán học để giải thích: một tổng vectơ, một chuỗi, một phương trình vi phân, một vectơ riêng. Cuốn sách này dạy phần toán học đó theo cách một nhà vật lí dùng nó. Mỗi phương pháp bắt đầu từ một bài toán vật lí, đi kèm một hình vẽ và kết thúc bằng một con số mà bạn kiểm tra được bằng phép đo. @fig:f3-chapter-graph cho thấy bốn phần của sách và phần nào cần đến phần nào.

::: figure fig:f3-chapter-graph {fig=f3-front-chapter-graph width=1 alt="Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I Vectors, series and integrals, with Chapters 1 to 3, is on the left. On the right, one above the other, are Part II Vector calculus, with Chapters 4 to 9, Part III Linear algebra, with Chapters 10 and 11, and Part IV Differential equations and Fourier series, with Chapters 12 to 14. An arrow goes from Part I to each of the other three parts."}
Mười bốn chương của sách, chia thành bốn phần. Mũi tên từ phần này sang phần kia nghĩa là phần sau dùng các chương của phần trước. Các Phần II, III và IV đều dùng Phần I; sau Phần I, bạn có thể đọc chúng theo thứ tự nào cũng được.
:::

## Vì sao nên đọc

Các định luật vật lí được viết bằng toán học. Lực có hướng, nên lực là một vectơ. Trường lấp đầy không gian, nên các định luật về trường dùng gradient, divergence và rôta. Một dao động nhỏ là tổng của các mode, và các mode là vectơ riêng của một ma trận. Một tín hiệu lặp lại đều đặn là tổng của các hàm sin. Khi đã biết các phương pháp, bạn đọc một định luật mới như đọc một câu văn; khi chưa biết, nó giống như mật mã. Phần lớn sinh viên gặp các phương pháp này hai lần: trong môn toán, nơi chúng được chứng minh, và trong môn vật lí, nơi chúng được dùng mà không có lời giải thích nào. Cuốn sách này nằm giữa hai môn đó. Sách cho thấy mỗi phương pháp có ý nghĩa gì với một hệ vật lí, cách bắt tay vào dùng, cách kiểm tra kết quả, và khi nào phương pháp không còn đúng.

Khi học xong cuốn sách, bạn có thể:

- cộng các lực và các mômen lực như cộng vectơ trong không gian ba chiều, và viết một dao động thành phần thực của một số phức quay;
- khai triển một công thức vật lí theo một tham số nhỏ, giữ đủ số hạng cần thiết, và ước lượng được giới hạn của sai số;
- thiết lập và tính các tích phân của vật lí trong một, hai và ba chiều, trong hệ tọa độ hợp với tính đối xứng của bài toán;
- tính gradient, divergence và rôta của một trường từ một công thức hoặc từ dữ liệu đo, và nói được ý nghĩa vật lí của mỗi đại lượng;
- tính tích phân đường và tích phân mặt, và dùng các định lí Gauss và Stokes để chuyển một định luật qua lại giữa dạng tích phân và dạng vi phân;
- giải hệ tuyến tính của một mạch điện, và tìm các mode chuẩn của một hệ liên kết dưới dạng vectơ riêng của một ma trận;
- giải các phương trình tuyến tính cấp một và cấp hai của vật lí, và đọc một đường cong cộng hưởng;
- khai triển một tín hiệu tuần hoàn thành chuỗi Fourier và so sánh các hệ số với một phổ đo được.

## Cuốn sách dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học ngành vật lí hoặc kĩ thuật. Sách cũng dành cho người lớn tự học, muốn nắm phần toán học mà phần còn lại của vật lí cần đến. Bạn cần vật lí phổ thông: lực, công, năng lượng và chuyển động quay, như trong S15 Năng lượng, động lượng và chuyển động quay. Bạn cần toán phổ thông: đại số, lượng giác, vectơ trong mặt phẳng, đạo hàm của đa thức và của hàm sin, và tích phân hiểu là diện tích dưới đồ thị. Bạn không cần học trước M1 Cơ học hay Math 3.0. Phần lớn người đọc học cuốn sách này trong cùng năm với M1 Cơ học, M2 Dao động và sóng và E1 Điện học và từ học, và cả ba cuốn đó đều dùng các phương pháp ở đây. F4 Phương pháp toán cho vật lí II và F5 Vật lí tính toán học tiếp từ cuốn này.

Hãy làm bài kiểm tra @sec:f3-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án ghi rõ kĩ năng đó được dạy ở đâu, nên khi trả lời sai, bạn biết cần đọc gì trước khi bắt đầu.

## Cuốn sách này và Math 3.0

Math 3.0 là bộ sách toán đi cùng bộ sách này. Các cuốn trong bộ chứng minh những định lí mà cuốn sách này dùng: N1 Giải tích, N2 Giải tích nhiều biến, N4 Phương trình vi phân thường, N8 Giải tích Fourier, A1 Đại số tuyến tính, và S23 Vectơ và số phức. Hai bộ sách chia việc như sau.

- Cuốn sách này phát biểu từng kết quả, dùng một hình vẽ hoặc một lập luận ngắn để cho thấy vì sao kết quả đó đúng, rồi áp dụng vào vật lí. Chứng minh đầy đủ nằm trong Math 3.0, và sách ghi tên cuốn và chương, như "chứng minh ở math3:N2, Chương 15".
- Mỗi phương pháp được kiểm tra bằng số. Một ví dụ có lời giải hoặc một hình kiểm tra phương pháp trên một trường hợp đã biết đáp án, để bạn thấy phương pháp hoạt động ngay cả khi bạn bỏ qua chứng minh.
- Các thuật ngữ toán học, như vectơ, đạo hàm, gradient hay trị riêng, có định nghĩa trong Math 3.0. Khi dùng một thuật ngữ lần đầu, sách ghi tên cuốn có định nghĩa đó. Các từ in đậm trong sách này là những ý tưởng vật lí đi cùng các phương pháp, như tham số nhỏ, phần tử khối lượng, thông lượng của một trường và dạng mode.

Bạn có thể đọc cuốn sách này mà không cần Math 3.0. Khi muốn xem một chứng minh, hoặc khi thấy một bước chưa rõ, hãy mở theo đường dẫn.

## Mỗi chương gồm những gì

Chương nào cũng có các phần sau.

1. Một hình lớn và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được khi học xong chương.
3. "Bạn đã sẵn sàng chưa?": vài câu hỏi ngắn về những chương trước mà chương này cần đến.
4. "Dự đoán": một câu hỏi để trả lời trước khi đọc. Hãy viết câu trả lời ra. Chương sẽ quay lại câu hỏi đó.
5. Các mục. Mỗi mục bắt đầu từ một bài toán vật lí, trình bày phương pháp cùng một hình vẽ, làm từng bước, rồi kiểm tra kết quả bằng đơn vị và bằng một trường hợp đã biết đáp án. Các ví dụ có lời giải ước lượng trước, rồi mới tính với số và đơn vị. Mỗi mục kết thúc bằng các câu hỏi "Tự kiểm tra", có đáp án ở cuối chương.
6. Một bài thực hành. Phần lớn là thực hành tại nhà với bộ dụng cụ dưới đây; một số là thực hành với dữ liệu, dùng một bộ dữ liệu đã công bố. Mỗi bài thực hành tại nhà có một hộp quy tắc an toàn.
7. Quan niệm sai: những ý nghĩ sai mà nhiều sinh viên mắc phải, và bằng chứng cho thấy chúng sai ở đâu.
8. Một bản tóm tắt, kèm bảng các kí hiệu mới.
9. Bài tập, chia thành ba bậc. Bài một sao (★) áp dụng trực tiếp một mục. Bài hai sao (★★) đòi hỏi bạn chọn phương pháp hoặc kết hợp hai mục. Bài ba sao (★★★) cần một ý tưởng, và phần lớn có gợi ý. Bài tập có năm loại: ước lượng, suy dẫn, tính toán, bài tập với dữ liệu và bài tập từ đời sống và công nghệ. Lời giải các bài một sao và hai sao và gợi ý cho các bài ba sao nằm ở cuối chương.
10. Ghi chú: lịch sử của các phương pháp kèm những bài báo gốc, các ứng dụng ngày nay, các sách khác, và những câu hỏi để bàn với bạn bè hoặc với cả lớp.

Một số hình có bản chuyển động trên trang web của sách. Ở đó bạn có thể kéo các vectơ của một tổng, di chuyển một điểm trên bản đồ đường đồng mức để xem gradient thay đổi theo, và đẩy một mặt qua một trường để xem thông lượng thay đổi. Bạn cũng có thể cho một tòa tháp dao động theo một mode, và cộng dần từng hàm sin để dựng một sóng vuông. Sách in chỉ cho thấy một trạng thái của mỗi hình đó.

Các hộp có tên "Trong Lean" nối một bước toán học với một chứng minh đã được máy tính kiểm tra bằng chương trình Lean. Bạn có thể bỏ qua các hộp này. Một định luật vật lí không phải là một định lí: chỗ dựa của định luật là thí nghiệm, còn Lean chỉ kiểm tra phần toán học suy ra từ định luật.

## Các bài thực hành và bộ dụng cụ

Bạn làm phần lớn các bài thực hành ở nhà, với một điện thoại và một bộ dụng cụ nhỏ. @fig:f3-kit-map cho thấy chương nào dùng món nào. Điện thoại chạy phyphox, một ứng dụng miễn phí đọc được gia tốc kế, từ kế, khí áp kế, vị trí và micro, phát được âm thanh và hiển thị được phổ. Cả bộ dụng cụ, không kể điện thoại, giá khoảng 65 đô la Mỹ năm 2026, và nhiều gia đình đã có phần lớn các món. Bài thực hành của Chương 14 cho kết quả tốt hơn nếu có điện thoại thứ hai, bạn có thể mượn của bạn bè; bài đó cũng chỉ cách làm với một điện thoại và một máy tính xách tay.

::: figure fig:f3-kit-map {fig=f3-front-kit-map width=1 alt="A grid with the thirteen items of the kit in rows and the fourteen chapters in columns. A dot marks each chapter that uses an item. The phone with phyphox is used in Chapters 1, 2, 5, 7, 8, 9, 11 and 14. The multimeter is used in Chapters 10 and 13, and the Arduino board in Chapter 13. Every chapter uses at least one item."}
Bộ dụng cụ của cuốn sách và các chương dùng mỗi món. Điện thoại là dụng cụ đo chính: máy đo gia tốc, từ trường, áp suất, vị trí và âm thanh.
:::

Các bài thực hành của cuốn sách này không dùng điện lưới và không dùng điện áp trên 9 V. Mọi bài thực hành đều theo các quy tắc sau:

- Chỉ dùng pin và cổng USB của máy tính xách tay. Không làm đoản mạch pin, và mắc một điện trở ít nhất 100 Ω vào mỗi nhánh của mạch.
- Tụ hóa có cực tính và có điện áp định mức. Hãy nối tụ đúng chiều, dùng tụ dưới điện áp định mức, và cho tụ phóng điện qua một điện trở trước khi chạm vào chân tụ.
- Nam châm mạnh có thể kẹp vào da, và có thể vỡ khi hút sập vào nhau. Hãy để chúng xa máy tạo nhịp tim, thẻ ngân hàng và trẻ nhỏ, vì trẻ có thể nuốt phải.
- Đồ uống nóng gây bỏng. Hãy dùng một cái cốc trên một mặt bàn vững, bắt đầu dưới 80 °C, và giữ dây của nhiệt kế xa mép bàn.
- Con lắc và tòa tháp bằng thước kẻ đung đưa mạnh. Hãy làm các bài này ở chỗ trống, xa mặt người và đồ thủy tinh.
- Trong các bài bạn làm khi đang đi bộ, trên cầu thang hay trên đồi, hãy cầm điện thoại và để máy tự ghi. Đừng nhìn màn hình khi đang di chuyển.

## Số liệu, đơn vị và hằng số

Cuốn sách dùng đơn vị SI trong mọi chương. Các hằng số lấy từ bộ giá trị CODATA 2022 của các hằng số cơ bản [@mohr2025]. Mỗi số liệu đo đều có độ bất định. Các ví dụ có lời giải giữ hai hoặc ba chữ số có nghĩa. Các bài thực hành ghi mỗi kết quả kèm độ bất định, rồi so sánh với dự đoán. Các bài này dùng phép khớp đường thẳng và các quy tắc về độ bất định của F2 Đo lường và độ bất định; khi dùng quy tắc nào, sách nhắc lại quy tắc đó trong một câu.

## Kí hiệu

Cuốn sách dùng các quy ước sau từ Chương 1 đến hết.

- Một vectơ được in đậm đứng, như $\mathbf{F}$, và độ dài của nó là $\lvert\mathbf{F}\rvert$ hoặc $F$. Một vectơ đơn vị có dấu mũ. Các vectơ đơn vị của các trục là $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$, để chữ $i$ dành cho $\sqrt{-1}$.
- Một ma trận là một chữ hoa không chân, như $\mathsf{K}$, và một vectơ cột là một chữ thường in đậm, như $\mathbf{x}$.
- Tích có hướng theo quy tắc bàn tay phải. Pháp tuyến của một mặt kín hướng ra ngoài. Với một mặt hở, pháp tuyến và chiều đi quanh biên liên hệ với nhau theo quy tắc bàn tay phải.
- Tọa độ cầu của một điểm là $(r, \theta, \varphi)$: khoảng cách từ gốc, góc tính từ trục $+z$, và góc quanh trục $z$. Tọa độ trụ là $(s, \varphi, z)$, trong đó $s$ là khoảng cách từ trục $z$. Chữ $\rho$ dành cho khối lượng riêng.
- Một đại lượng dao động là phần thực của một đại lượng phức quay: $x(t) = \operatorname{Re}\left(\tilde{x}\,e^{i\omega t}\right)$. Các kĩ sư viết $j$ thay cho $\sqrt{-1}$; cuốn sách này viết $i$.
- Chữ d của một đạo hàm hay một tích phân được in đứng, như trong $\mathrm{d}x$, và một dấu chấm trên một chữ là đạo hàm theo thời gian.

Bảng kí hiệu ở cuối mỗi chương liệt kê các kí hiệu mới của chương đó, còn bảng ở cuối sách liệt kê tất cả.

## Bốn phần

Phần I, các Chương 1 đến 3, là bộ công cụ cho mọi chương sau: vectơ và số phức, đạo hàm và chuỗi, và tích phân. Phần II, các Chương 4 đến 9, là giải tích vectơ. Phần này bắt đầu với tích phân trên diện tích và thể tích, rồi đến các trường cùng gradient, divergence và rôta. Tiếp theo là tích phân dọc theo đường và trên mặt, và các định lí Gauss và Stokes nối tất cả lại với nhau. Phần II kết thúc với chính các toán tử đó trong tọa độ trụ và tọa độ cầu. Phần III, các Chương 10 và 11, là đại số tuyến tính: hệ tuyến tính, ma trận, định thức, và các trị riêng cho biết các mode của một hệ dao động. Phần IV, các Chương 12 đến 14, là phương trình vi phân và chuỗi Fourier. Ở đó có các phương trình cấp một của sự nguội đi và sự nạp điện, các phương trình cấp hai của sự tắt dần và cộng hưởng, và tổng các hàm sin tạo nên mọi tín hiệu tuần hoàn.

Dấu mốc của cuốn sách gồm hai bài thực hành. Ở Chương 8, bạn dùng điện thoại đo từ trường của một nam châm trên sáu mặt của một cái hộp, và cho thấy thông lượng tổng cộng đi ra khỏi hộp bằng không trong phạm vi độ bất định. Ở Chương 11, bạn quay phim một tòa tháp bằng thước kẻ, đo tần số của ba mode, và so sánh chúng với các trị riêng của ma trận mô tả tòa tháp.

## Những ý tưởng chung với các cuốn sách khác

Mỗi ý tưởng của bộ sách được trình bày đầy đủ ở một nơi, và các cuốn khác dẫn chiếu đến nơi đó. Phần vật lí trong các ví dụ của cuốn này được dạy ở các cuốn khác. Lực, năng lượng và chuyển động quay có trong S15 và M1 Cơ học; dao động tử và các mode chuẩn có trong M2 Dao động và sóng; các trường, định luật Gauss và mạch điện có trong E1 Điện học và từ học. Mỗi ví dụ đều nêu trong một hoặc hai câu những gì nó cần, nên bạn không phải đọc trước các cuốn đó; sách ghi tên chúng để bạn đọc thêm. Chứng minh của các phương pháp nằm trong Math 3.0. Còn những ý tưởng vật lí đi cùng các phương pháp thì được dạy chính ở đây: tham số nhỏ của một khai triển, phần tử khối lượng, bản đồ trường, mật độ nguồn và mật độ lưu số, thông lượng và lưu số của một trường, dạng tích phân và dạng vi phân của một định luật, dạng mode, sự hồi phục hàm mũ, đường cong cộng hưởng và các biên độ điều hòa của một tín hiệu.

## Các lộ trình đọc

Bạn có thể đọc sách theo thứ tự từ đầu đến cuối. Các Phần II, III và IV đều chỉ cần Phần I, nên bạn cũng có thể đọc chúng theo thứ tự mà các môn khác của bạn cần. Có ba lộ trình ngắn hơn:

- Cùng với M1 Cơ học: các Chương 1 đến 4 và 12. Bạn học vectơ, mômen lực, chuỗi gần vị trí cân bằng, công và mômen quán tính, và các phương trình của lực cản và của sự nguội đi.
- Cùng với E1 Điện học và từ học: các Chương 1, 4 đến 9, 12 và 13. Bạn học các trường, thông lượng, các định lí Gauss và Stokes, các toán tử trong tọa độ cầu, và các mạch điện.
- Cùng với M2 Dao động và sóng: các Chương 1, 2, 10, 11, 13 và 14. Bạn học số phức, gần đúng điều hòa, ma trận và trị riêng, cộng hưởng, và chuỗi Fourier.

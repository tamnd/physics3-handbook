---
title: Cách dùng cuốn sách này
source: content/F1-estimation-scaling-and-dimensional-analysis/00-front/01-f1-how-to-use.md
source_hash: "8d7ae3a5"
translator: agent
reviewed_by: ""
---

Một thành phố dùng bao nhiêu nước trong một ngày? Một ngọn núi trên Sao Hỏa có thể cao đến đâu? Vụ nổ nguyên tử đầu tiên lớn đến mức nào, khi năng lượng của nó còn là bí mật? Bạn có thể trả lời mỗi câu hỏi này với sai lệch trong vòng vài lần, chỉ với một cây bút chì, một vài giá trị đã biết, và đơn vị của các đại lượng. Một nhà vật lí làm việc này trước mỗi phép tính dài, để biết đáp số nên ra cỡ nào, và sau phép tính, để bắt được một lỗi. Cuốn sách này dạy các phương pháp đó: ước lượng, phân tích thứ nguyên và quy luật tỉ lệ. Mỗi phương pháp bắt đầu từ một câu hỏi, đi kèm một hình vẽ, và kết thúc bằng một con số mà bạn so sánh với một phép đo hoặc với dữ liệu đã công bố. @fig:f1-chapter-graph cho thấy mười hai chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:f1-chapter-graph {fig=f1-front-chapter-graph width=1 alt="Twelve rounded boxes in three rows, one for each chapter, with its number and title. The fill of each box gives its part, as the legend under the boxes shows: Part I Estimation, Part II Dimensions, Part III Scaling and Part IV Estimates at work. The top row holds Chapters 1, 2, 3 and 4, with an arrow from each one to the next. Arrows go from Chapter 4 down to Chapters 12, 5 and 7 in the middle row. In the middle row, arrows from Chapters 5 and 7 point to Chapter 11, which is between them. Arrows go from Chapter 5 down to Chapters 6 and 10, and from Chapter 7 down to Chapters 8 and 9, in the bottom row."}
Mười hai chương của cuốn sách này. Màu nền của một ô cho biết phần chứa chương đó. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Hãy đọc các Chương 1 đến 4 theo thứ tự; sau Chương 4 cuốn sách rẽ nhánh, và bạn có thể theo một nhánh trước nhánh kia.
:::

## Vì sao nên đọc

Phần lớn các bài toán vật lí không đến cùng đủ dữ liệu của chúng. Một người thiết kế phải biết lực tác dụng lên một cây cầu trong một cơn bão trước khi ai đó xây cây cầu. Một bác sĩ cho một đứa trẻ một liều thuốc theo khối lượng của đứa trẻ, chứ không theo liều của người lớn. Một nhà thiên văn ước lượng khối lượng của một hành tinh từ chu kì của một vệ tinh của nó. Trong mỗi trường hợp, đáp số đầu tiên đến từ một mô hình thô, từ đơn vị của các đại lượng, hoặc từ một quy luật tỉ lệ. Một phép tính bằng máy tính đến sau, và đáp số thô cho bạn biết kết quả của máy tính có đúng hay không.

Các phương pháp này đã cũ. Enrico Fermi hỏi các sinh viên của ông có bao nhiêu thợ lên dây đàn piano ở Chicago. Lord Rayleigh tìm ra vì sao bầu trời có màu xanh từ thứ nguyên của các đại lượng. G. I. Taylor tìm ra năng lượng của vụ nổ nguyên tử đầu tiên từ các bức ảnh quả cầu lửa của nó, với một trang phân tích thứ nguyên. Các phương pháp này cũng là điểm khởi đầu của cơ học chất lưu, của việc thiết kế tàu thủy và máy bay bằng mô hình, và của việc nghiên cứu kích thước của động vật. Cuốn sách này đặt chúng vào một chỗ, cùng các điều kiện của chúng, để bạn biết khi nào một phương pháp cho đáp số đúng và khi nào không.

Khi học xong cuốn sách, bạn có thể:

- ước lượng một đại lượng mà bạn không tra cứu được, bằng cách tách nó thành các thừa số, cho kết quả kèm hệ số bất định, và kiểm tra nó với dữ liệu;
- đặt một độ dài, một khoảng thời gian, một khối lượng hay một năng lượng lên thang của tự nhiên, và đọc một đồ thị log-log;
- tìm thứ nguyên của một đại lượng cơ học, kiểm tra tính đồng nhất thứ nguyên của một công thức, và tìm một lỗi trong một công thức nhờ thứ nguyên của nó;
- tìm dạng của một định luật, như chu kì của một con lắc hay tốc độ của một sóng, bằng phương pháp Rayleigh, và nói phương pháp đó không cho được điều gì;
- viết ma trận thứ nguyên của một bài toán, tìm các nhóm không thứ nguyên của nó, và dùng định lí pi Buckingham cùng các điều kiện của nó;
- thiết kế một phép thử mô hình với số Reynolds và số Froude, và nói khi nào hai số đó không thể cùng khớp;
- dùng định luật vuông-lập phương và các quy luật tỉ lệ khác cho động vật, máy móc và hành tinh, và tìm một số mũ tỉ lệ từ dữ liệu đã công bố kèm độ bất định của nó;
- khớp một luật lũy thừa với dữ liệu bằng bình phương tối thiểu trên thang logarit và bằng hợp lí cực đại, và nói khi nào phép khớp log-log thất bại;
- dùng một nghiệm tự đồng dạng, như sự loang của mực hay mặt đầu của một sóng nổ, và tìm số mũ của nó từ dữ liệu;
- kiểm tra một đáp số bằng đơn vị, các trường hợp giới hạn, tính đối xứng và bậc độ lớn của nó.

## Cuốn sách dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học học vật lí, kĩ thuật, hóa học hoặc sinh học. Nó cũng dành cho người lớn tự học muốn lập luận về các con số theo cách một nhà vật lí làm. Bạn cần vật lí phổ thông: lực, năng lượng, động lượng và chuyển động quay, như trong S15 Năng lượng, động lượng và chuyển động quay. Bạn cần toán phổ thông: đại số, lũy thừa và căn, logarit, đồ thị đường thẳng và hệ số góc của nó, và cách giải hai phương trình tuyến tính. Cuốn sách không cần giải tích, trừ một vài mục của các Chương 9 và 10, và các mục đó nói chúng dùng gì.

Phần lớn người đọc học cuốn sách này trong cùng năm với M1 Cơ học, M2 Dao động và sóng, E1 Điện học và từ học, F2 Đo lường và độ bất định và F3 Phương pháp toán cho vật lí I. Cuốn sách này không cần cuốn nào trong số đó trước. Các cuốn sau dùng các phương pháp của nó trên mọi kệ sách, nhất là M5 Cơ học chất lưu, B1 Vật lí của những vật hằng ngày và A1 Thiên văn học.

Hãy làm bài kiểm tra @sec:f1-are-you-ready trước. Bài mất khoảng 40 phút. Mỗi đáp án nêu nơi dạy kĩ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Cuốn sách này và Math 3.0

Math 3.0 là bộ sách toán đi cùng bộ sách này. Cuốn sách này dùng ít toán học, và nó nói nó dùng gì. Logarit và hàm lũy thừa ở math3:N1 Giải tích, Chương 16. Hạng của một ma trận, không gian không của nó và số biến tự do, cho định lí pi Buckingham số nhóm của nó, ở math3:A1 Đại số tuyến tính, các Chương 4 đến 6. Phép khớp đường thẳng bằng bình phương tối thiểu ở math3:A1, Chương 11, và ước lượng hợp lí cực đại ở math3:P2 Thống kê.

- Cuốn sách này phát biểu mỗi kết quả toán học, cho thấy nó trên một bài toán vật lí, và nêu tên cuốn sách có chứng minh.
- Mỗi phương pháp được kiểm tra bằng số. Một ví dụ có lời giải kiểm tra nó trên một trường hợp đã biết đáp án. Các ví dụ là định lí pi trên con lắc và phép khớp một luật lũy thừa trên dữ liệu có số mũ đã biết. Định luật của sóng nổ được kiểm tra trên dữ liệu của vụ thử nguyên tử đầu tiên.
- Một từ của toán học, như logarit, hạng hay bình phương tối thiểu, có định nghĩa trong Math 3.0. Các từ in đậm trong cuốn sách này là các ý tưởng vật lí, như bài toán Fermi, thứ nguyên của một đại lượng, nhóm không thứ nguyên và số mũ tỉ lệ.

Bạn có thể đọc cuốn sách này mà không cần Math 3.0. Khi một chứng minh làm bạn quan tâm, hoặc khi một bước chưa rõ, hãy theo đường dẫn.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình lớn và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. "Bạn đã sẵn sàng chưa?": vài câu hỏi ngắn về các chương trước mà chương dùng.
4. "Dự đoán": một câu hỏi để trả lời trước khi đọc. Hãy viết câu trả lời ra. Chương sẽ quay lại câu hỏi đó.
5. Các mục. Một mục bắt đầu từ một câu hỏi, thiết lập phương pháp với một hình, làm từng bước, và kiểm tra kết quả bằng đơn vị và bằng một trường hợp mà bạn biết đáp án. Một ví dụ có lời giải đưa ra một ước lượng trước, rồi các con số với đơn vị của chúng. Mỗi mục kết thúc bằng các câu hỏi "Tự kiểm tra", có đáp án ở cuối chương.
6. Một bài thực hành. Phần lớn là thực hành tại nhà với bộ dụng cụ dưới đây; ba bài là thực hành với dữ liệu, dùng một bộ dữ liệu đã công bố. Mỗi bài thực hành tại nhà có một hộp quy tắc an toàn.
7. Quan niệm sai: những ý tưởng sai mà nhiều sinh viên có, và bằng chứng cho thấy vì sao chúng sai.
8. Một bản tóm tắt, với một bảng các kí hiệu mới.
9. Bài tập trên một thang ba bậc. Một sao (★) là dùng trực tiếp một mục. Hai sao (★★) cần chọn một phương pháp hoặc dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và phần lớn có gợi ý. Bài tập có năm loại: ước lượng, suy dẫn, tính toán, bài tập với dữ liệu và bài tập từ đời sống và công nghệ. Lời giải các bài một sao và hai sao và gợi ý cho các bài ba sao nằm ở cuối chương.
10. Ghi chú: lịch sử của các phương pháp với các bài báo gốc, các ứng dụng ngày nay, các sách khác, và các câu hỏi để thảo luận với một người bạn hoặc một lớp học.

Một số hình có dạng chuyển động trên trang web của cuốn sách. Ở đó bạn có thể đặt các cận của các thừa số trong một ước lượng và xem hệ số bất định của nó thay đổi. Bạn có thể phóng to qua các lũy thừa của mười từ một proton đến vũ trụ quan sát được. Bạn có thể đổi tỉ lệ của một mô hình tàu thủy và xem tốc độ và công suất của nó đi theo, và cho thời gian của một vụ nổ chạy và xem mặt đầu của nó lớn lên. Sách in cho thấy một trạng thái của mỗi hình chuyển động.

## Các bài thực hành và bộ dụng cụ

Bạn làm phần lớn các bài thực hành ở nhà, với một điện thoại, một cây thước và các đồ vật trong bếp. @fig:f1-kit-map cho thấy chương nào dùng món nào. Điện thoại chạy ứng dụng miễn phí phyphox, hoạt động như một đồng hồ bấm giờ khởi động bằng âm thanh, quay video, và hiển thị phổ của một âm thanh. Cả bộ dụng cụ, không kể điện thoại, giá dưới 30 đô la Mỹ năm 2026, và phần lớn gia đình đã có phần lớn các món. Các bài thực hành của các Chương 3, 8 và 12 là thực hành với dữ liệu: bạn chỉ cần một máy tính bỏ túi hoặc một bảng tính và bộ dữ liệu mà bài thực hành nêu tên.

::: figure fig:f1-kit-map {fig=f1-front-kit-map width=1 alt="A grid with the thirteen items of the kit in rows and the twelve chapters in columns. A dot marks each chapter that uses an item. The calculator or spreadsheet is used in every chapter. The ruler, tape measure and squared paper are used in Chapters 2, 4, 5, 6, 7, 9, 10 and 11. The phone with phyphox is used in Chapters 4, 5, 6, 7 and 10, and the kitchen scale in Chapters 1, 9 and 11. Each of the other nine items is used in one chapter."}
Bộ dụng cụ của cuốn sách và các chương dùng mỗi món. Điện thoại, cây thước và máy tính bỏ túi là các dụng cụ chính; các món khác giá vài đô la hoặc ít hơn.
:::

Các bài thực hành của cuốn sách này không dùng điện lưới, không dùng nhiệt, và không dùng dụng cụ sắc nào ngoài kéo, một cái ghim và cái khoan tay của Chương 5, do một người lớn dùng. Các quy tắc sau áp dụng cho mọi bài thực hành:

- Không bao giờ nhìn vào Mặt Trời, không nhìn bằng mắt, và không nhìn qua một lỗ kim, một thấu kính, một ống nhòm hay camera của điện thoại. Trong bài thực hành lỗ kim của Chương 2, hãy đứng quay lưng về phía Mặt Trời và chỉ nhìn ảnh trên một tấm bìa.
- Ở Chương 5, một người lớn khoan các lỗ trên nắp chai, với cái nắp kẹp trong một cái kẹp hoặc đặt trên một khối gỗ, không bao giờ cầm trên tay, và cắt bỏ đáy chai. Không dùng đinh nung nóng. Hãy dán băng dính lên mép cắt, và lau nước trên sàn ngay, để không ai bị trượt ngã.
- Một đai ốc đung đưa (Chương 4) đung đưa trong một chỗ trống, xa mặt người và đồ thủy tinh.
- Một cây thước rung ở mép bàn (Chương 7) được giữ bằng một quyển sách nặng. Hãy giữ mặt bạn ngoài đường đi của đầu tự do của nó.
- Phẩm màu thực phẩm (Chương 10) làm bẩn vải và gỗ. Hãy dùng một cái đĩa cũ.
- Nước rửa bát (Chương 11) không phải để ăn. Hãy rửa ống nhỏ giọt hoặc xilanh sau bài thực hành, và không bao giờ lắp kim vào xilanh.

## Số liệu, đơn vị và hằng số

Cuốn sách dùng đơn vị SI trong mọi chương. Các hằng số lấy từ bộ giá trị CODATA 2022 của các hằng số cơ bản [@mohr2025]. Một ước lượng cho một hoặc hai chữ số có nghĩa và hệ số bất định của nó. Một ví dụ có lời giải cho ba chữ số có nghĩa khi dữ liệu vào cho phép, và tính mỗi kết quả in ra từ các giá trị chưa làm tròn của các bước trước nó. Một bài thực hành cho mỗi kết quả kèm độ bất định của nó và so sánh nó với dự đoán. Một số bài thực hành đưa ra các số đọc cho người đọc không làm được phép đo. Các số đọc này là số mô phỏng, và văn bản và chú thích của mỗi bảng hay hình như vậy nói rõ điều đó.

## Kí hiệu

Cuốn sách dùng các quy ước sau từ Chương 1 đến hết.

- Dấu $\approx$ nghĩa là bằng trong phạm vi vài phần trăm. Dấu $\sim$ nghĩa là bằng trong phạm vi một hệ số khoảng 3, hay "cùng bậc với". Dấu $\propto$ nghĩa là tỉ lệ với. Ở lần dùng đầu tiên trong mỗi chương, văn bản nói nó dùng dấu nào.
- Một ước lượng được viết kèm hệ số bất định của nó, như $N \approx 50 \times\!/\!\div 3$: giá trị thật nhiều khả năng nằm giữa $50/3$ và $50 \times 3$.
- Một logarit luôn có cơ số: $\log_{10}$ hoặc $\ln$, không bao giờ là $\log$ không cơ số. Một đồ thị log-log có các trục ghi đại lượng và đơn vị của nó, và các vạch chia tại các lũy thừa của mười.
- Thứ nguyên của một đại lượng $x$ được viết là $\dim x$, với thứ nguyên của các đại lượng cơ bản là các chữ hoa không chân: $\dim v = \mathsf{L}\,\mathsf{T}^{-1}$. Một đơn vị được in đứng, như $\unit{m/s}$. Dấu ngoặc vuông $[x]$ nghĩa là đơn vị của $x$, không bao giờ là thứ nguyên của nó, như trong tiêu chuẩn quốc tế ISO 80000-1.
- Một luật lũy thừa được viết là $y = C x^\alpha$, kèm khoảng của $x$ mà nó đúng. Một số mũ khớp được đi kèm độ bất định của nó và phương pháp khớp.

Bảng kí hiệu ở cuối mỗi chương liệt kê các kí hiệu mà chương đưa vào, và bảng kí hiệu ở cuối sách liệt kê tất cả. Phần cuối sách còn có thứ nguyên của các đại lượng thường gặp, các số không thứ nguyên của cuốn sách, thang của tự nhiên trong một bảng và phép kiểm tra mốc.

## Bốn phần

Phần I, các Chương 1 và 2, là ước lượng. Chương 1 tách một câu hỏi thành các thừa số và cho đáp số kèm hệ số bất định của nó. Chương 2 đặt các kích thước của tự nhiên lên một thang lũy thừa của mười, từ một proton đến vũ trụ quan sát được, và dựng các đơn vị Planck từ các hằng số của vật lí. Phần II, các Chương 3 đến 6, là thứ nguyên. Nó bắt đầu từ đơn vị và thứ nguyên và tìm dạng của một định luật bằng phương pháp Rayleigh. Sau đó nó đếm các nhóm không thứ nguyên của một bài toán bằng định lí pi Buckingham, và dùng chúng để thử một con tàu hay một máy bay bằng mô hình. Phần III, các Chương 7 đến 10, là quy luật tỉ lệ: định luật vuông-lập phương của Galileo, quy luật tỉ lệ của động vật từ chuột đến voi, các luật lũy thừa trong dữ liệu, và các nghiệm giữ nguyên hình dạng khi chúng lớn lên. Phần IV, các Chương 11 và 12, đưa các phương pháp vào thực tế. Nó ước lượng ngọn núi cao nhất trên một hành tinh và giọt nước lớn nhất, và nó kiểm tra các đáp số trước khi chúng làm mất một con tàu vũ trụ hay một tuyên bố khoa học.

Mốc của cuốn sách bắt đầu ở Chương 5 và kết thúc ở Chương 10. G. I. Taylor đọc bán kính quả cầu lửa của vụ thử nguyên tử đầu tiên theo thời gian từ các bức ảnh đã công bố của nó. Từ dữ liệu của ông, bạn chứng tỏ rằng bán kính tăng theo thời gian mũ 2/5, và bạn ước lượng năng lượng của vụ nổ bằng định lí pi (Chương 5). Trong Chương 10, bạn tìm hằng số không thứ nguyên của định luật sóng nổ, hiệu chỉnh ước lượng, và so sánh giá trị của bạn với năng lượng nổ đã công bố.

## Những ý tưởng chung với các cuốn sách khác

Mỗi ý tưởng của bộ sách có một nơi chính, và các cuốn sách khác dùng nó bằng cách dẫn chiếu. Phần vật lí trong các ví dụ của cuốn sách này có nơi chính ở các cuốn sách khác. Lực, lực cản và quỹ đạo ở trong S15 và M1 Cơ học, và sóng ở trong M2 Dao động và sóng. Độ nhớt và sức căng mặt ngoài ở trong M5 Cơ học chất lưu, và sự khuếch tán ở trong T1 Vật lí nhiệt. Cuốn sách này nêu trong một hoặc hai câu những gì mỗi ví dụ cần, nên bạn không cần các cuốn đó trước. Cuốn sách này là nơi chính của các ý tưởng mà các cuốn sách khác dùng để lập luận về các con số. Đó là bài toán Fermi và hệ số bất định, bậc độ lớn, thứ nguyên và tính đồng nhất thứ nguyên, và phân tích thứ nguyên và nhóm không thứ nguyên. Đó cũng là đồng dạng vật lí, các số Reynolds và Froude, số mũ tỉ lệ và luật lũy thừa, nghiệm tự đồng dạng, và các phép kiểm tra một đáp số.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Sau Chương 4, bạn có thể chọn một nhánh, như @fig:f1-chapter-graph cho thấy. Hai lộ trình ngắn hơn:

- Một lộ trình ngắn: các Chương 1 đến 5 và 12. Chúng bao gồm ước lượng, đơn vị và thứ nguyên, phương pháp Rayleigh, định lí pi, và các phép kiểm tra một đáp số.
- Một lộ trình cho sinh học và y học: các Chương 1 đến 4, 7, 8 và 9. Chúng bao gồm ước lượng, thứ nguyên, định luật vuông-lập phương, quy luật tỉ lệ của động vật và phép khớp luật lũy thừa với dữ liệu.

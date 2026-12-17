---
title: Lời nói đầu
source: content/M1-mechanics/00-front/01-m1-preface.md
source_hash: "d2ff943c"
translator: agent
reviewed_by: ""
---

Newton vẽ một khẩu pháo trên đỉnh núi để chỉ ra rằng Mặt Trăng rơi giống như một hòn đá (@fig:m1-newtons-cannon).

::: figure fig:m1-newtons-cannon {fig=m1-00-newtons-cannon width=1.0}
Khẩu pháo của Newton. Một hòn đá ném ngang từ một ngọn núi cao rơi trở lại mặt đất. Ném nhanh hơn, nó rơi xa hơn quanh Trái Đất. Ở một tốc độ nhất định, nó không bao giờ chạm đất: nó rơi quanh Trái Đất trên một đường tròn. Nhanh hơn nữa, nó đi ra xa trên một đường elip rồi quay về ngọn núi. Ngọn núi được vẽ cao hơn thực tế rất nhiều, như Newton đã vẽ. Một chương trình tính từng đường đi từ định luật vạn vật hấp dẫn và định luật 2 Newton, theo những bước thời gian nhỏ.
:::

Ném ngang một hòn đá, nó đi theo một đường cong xuống đất. Newton đặt câu hỏi: điều gì xảy ra khi ta ném nó ngày càng nhanh từ đỉnh một ngọn núi? Ông vẽ câu trả lời trong cuốn *A Treatise of the System of the World* (Luận về hệ thống thế giới), in năm 1728, một năm sau khi ông mất. Mỗi lần ném, hòn đá rơi xa hơn. Gần mặt đất, với tốc độ khoảng 7,9 km/s, nó không bao giờ chạm đất. Nó luôn rơi về phía Trái Đất, nhưng mặt đất cong đi xa khỏi nó với cùng một tốc độ. Đó là một quỹ đạo. Một định luật về lực và một định luật về chuyển động mô tả cả hòn đá lẫn Mặt Trăng.

Cuốn sách này đi theo ý tưởng đó từ bước đầu đến bước cuối. Ở trường phổ thông, bạn đã dùng các định luật Newton cho những lực không đổi trên đường thẳng, bằng đại số. Ở đây bạn viết cùng các định luật đó bằng vectơ, đạo hàm và tích phân. Khi đó một lực có thể thay đổi từ điểm này sang điểm khác và từ lúc này sang lúc khác, và một đường đi có thể cong trong không gian ba chiều. Định luật 2 Newton trở thành một phương trình vi phân. Bạn giải nó bằng tay khi có thể, và bằng một chương trình Go ngắn khi không thể.

Các định luật đó đúng trong một phạm vi rộng. @fig:m1-accelerations cho thấy các gia tốc mà cuốn sách gặp, từ Mặt Trăng rơi về phía Trái Đất đến một chiếc ô tô đâm vào tường. Chúng trải gần năm bậc của mười. Cuốn sách cũng nói các định luật dừng ở đâu: ở tốc độ gần $c$, trong nguyên tử, và trong trường hấp dẫn mạnh gần sao neutron và lỗ đen. Các cuốn sau sẽ tiếp tục từ đó.

::: figure fig:m1-accelerations {fig=m1-00-accelerations width=1.0}
Các gia tốc mà cuốn sách gặp, trên một thang lôgarit. Mỗi vạch lấy từ một chương. Mặt Trăng và ISS lấy từ Chương 11 và Chương 12, còn đường xích đạo lấy từ Chương 13. Thang máy và hòn đá rơi lấy từ Chương 1. Rổ quay rau lấy từ bài thí nghiệm của Chương 2, còn vụ va chạm lấy từ bài dữ liệu của Chương 6. Chương trình vẽ hình tính từng giá trị từ các số liệu đầu vào của nó.
:::

## Bạn làm được gì khi học xong

- Mô tả mọi chuyển động bằng vectơ, đạo hàm và tích phân, và biến bản ghi của một cảm biến điện thoại thành một đường đi với độ bất định được nêu rõ.
- Vẽ giản đồ lực cho mọi vật, viết định luật 2 Newton thành một phương trình vi phân, và giải nó bằng tay hoặc bằng chương trình.
- Dùng định luật bảo toàn động lượng, bảo toàn năng lượng và bảo toàn mômen động lượng, và nói khi nào mỗi định luật đúng.
- Xử lí chuyển động quay quanh một trục cố định, chuyển động lăn và sự cân bằng của vật rắn.
- Suy ra ba định luật Kepler từ định luật vạn vật hấp dẫn, và kiểm tra chúng trên các quỹ đạo đo được của Sao Hỏa và của ISS.
- Làm việc trong các hệ quy chiếu có gia tốc và quay, và nói cơ học Newton sai ở đâu.

## Cột mốc

Ở cuối Chương 12, bạn suy ra ba định luật Kepler từ định luật 2 Newton và định luật vạn vật hấp dẫn. Sau đó bạn kiểm tra chúng trên dữ liệu thật. Bạn dùng vị trí của Sao Hỏa từ hệ thống Horizons của Phòng thí nghiệm Sức đẩy Phản lực (JPL), và quỹ đạo của Trạm Vũ trụ Quốc tế từ các tham số mà CelesTrak công bố. Kepler tìm ra các định luật của ông trong các số liệu quan sát của Tycho Brahe, mà không có lí thuyết nào về lực. Bạn nhận được chúng như kết quả của một định luật lực duy nhất, và bạn kiểm tra chúng bằng máy tính của chính mình.

## Bạn cần gì

- Vật lí phổ thông đến S15 và S17: các định luật Newton cho lực không đổi, năng lượng, động lượng, chuyển động tròn và dạng phổ thông của định luật vạn vật hấp dẫn. Bài kiểm tra @sec:m1-are-you-ready cho bạn biết bạn đã sẵn sàng chưa, và nếu chưa thì cần đọc lại phần nào.
- Giải tích từ math3:N1, học trước cuốn sách này hoặc cùng lúc: đạo hàm, tích phân, chuỗi Taylor và các phương trình vi phân đầu tiên. Vectơ, tích vô hướng và tích có hướng lấy từ math3:S23 và math3:A1. Mỗi mục dùng chúng đều có một liên kết.
- Một điện thoại có ứng dụng miễn phí phyphox, và đồ dùng trong nhà. @sec:m1-kit liệt kê chúng, kèm giá.
- Một máy tính có Go, nếu bạn muốn chạy các chương trình. Bạn có thể đọc cuốn sách mà không cần nó: văn bản in sẵn mỗi kết quả.

## Cuốn sách được viết và kiểm tra thế nào

Kế hoạch của cuốn sách cố định mục tiêu, các mục, các bài thí nghiệm và dữ liệu của từng chương trước khi bắt đầu viết. Một chương trình vẽ từng hình, và chương trình đó kiểm tra các con số trong hình. Mỗi chương trình Go có một bài kiểm thử so sánh nó với một lời giải đã biết. Mỗi ví dụ mẫu nêu các số liệu đầu vào của nó, để một chương trình có thể tính lại kết quả. Nhiều mệnh đề còn được chứng minh trong Lean, một chương trình kiểm tra từng bước của một chứng minh. Một khung trong văn bản nêu tên mệnh đề Lean, và bạn có thể bỏ qua các khung này.

Một người đọc thứ hai làm từng bài thí nghiệm ở nhà với bộ dụng cụ của cuốn sách trước khi chương đó được phát hành. Dữ liệu của lần làm đó được lưu vào kho mã nguồn, để một người đọc không có bộ dụng cụ vẫn làm được phần phân tích.

Cuốn sách sẽ có lỗi. Xin hãy báo mỗi lỗi bằng một issue tại github.com/tamnd/physics3-handbook. Danh sách thay đổi của cuốn sách nêu từng lần sửa.

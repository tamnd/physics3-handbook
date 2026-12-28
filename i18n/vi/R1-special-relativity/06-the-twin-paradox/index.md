---
title: Nghịch lí cặp song sinh
source: content/R1-special-relativity/06-the-twin-paradox/index.md
source_hash: "e91c341b"
translator: agent
reviewed_by: ""
---

::: figure fig:twn-opening {fig=r1-06-opening width=1}
Hai hình vẽ của cùng một chuyến đi, tính bằng năm và năm ánh sáng. (a) Giản đồ của Trái Đất. Một người trong cặp song sinh ở nhà, người kia bay tới một ngôi sao cách 4 năm ánh sáng với tốc độ $0{,}8c$ rồi quay về. Đường vũ trụ của người ở nhà là đường thẳng, còn đường vũ trụ của người du hành gãy khúc tại điểm quay đầu. Lúc gặp lại, đồng hồ ở nhà chỉ 10 năm, còn đồng hồ của người du hành chỉ 6 năm. (b) Hình mà người du hành sẽ vẽ nếu người du hành đứng yên suốt chuyến đi. Đó là hình (a) với vai trò của hai người đổi cho nhau, và theo hình này người ở nhà mới là người trẻ hơn. Hai hình không thể cùng đúng.
:::

Một cặp song sinh 20 tuổi. Một người ở lại Trái Đất. Người kia bay tới một ngôi sao cách 4 năm ánh sáng với tốc độ $0{,}8c$, quay đầu tại ngôi sao rồi bay về với tốc độ $0{,}8c$. Theo các đồng hồ của Trái Đất, mỗi chiều mất $4/0{,}8 = 5$ năm, cả chuyến đi là 10 năm. Đồng hồ của người du hành chuyển động với tốc độ $0{,}8c$, nên theo Chương 3 nó chạy chậm đi $\gamma = 5/3$ lần. Lúc gặp lại, nó chỉ $10 \times 0{,}6 = 6$ năm. Người ở nhà 30 tuổi, còn người du hành 26 tuổi (@fig:twn-opening).

Thế nhưng Chương 3 cũng nói rằng mỗi hệ quy chiếu đều thấy đồng hồ của hệ kia chạy chậm. Trên đường đi, người du hành có thể nói rằng Trái Đất lùi xa với tốc độ $0{,}8c$, còn trên đường về thì Trái Đất tiến lại với tốc độ $0{,}8c$. Vậy đồng hồ ở nhà phải chạy chậm, và người ở nhà phải trẻ hơn. Hai người không thể cùng trẻ hơn nhau khi đứng cạnh nhau và so đồng hồ. Paul Langevin đã kể câu chuyện về một người du hành như thế vào năm 1911, và câu đố ấy ngày nay được gọi là nghịch lí cặp song sinh.

Chương này giải quyết nghịch lí. Chương gán cho mỗi đường vũ trụ một thời gian riêng của nó, là thời gian trên một đồng hồ đi theo đường ấy, và chứng tỏ rằng giữa hai sự kiện, đường vũ trụ thẳng có thời gian ấy dài nhất. Sau đó chương theo dõi chuyến đi bằng các đường cùng thời điểm của từng chặng, và tìm xem những năm của Trái Đất đã đi đâu. Hai người cũng có thể gửi cho nhau một tín hiệu mỗi năm, và số tín hiệu đếm được khớp với các đồng hồ. Đồng hồ nguyên tử bay vòng quanh Trái Đất, muon trong một vòng lưu trữ và đồng hồ của các vệ tinh GPS cho thấy hiệu ứng này trên những đồng hồ thật.

Chương dùng sự giãn thời gian (@eq:tdl-dilation) và giả thuyết đồng hồ của @sec:tdl-storage-ring. Chương cũng dùng khoảng không thời gian (@eq:std-interval), thời gian giữa hai sự kiện của một cặp thuộc kiểu thời gian (@eq:std-interval-time), và các đường cùng thời điểm của một hệ quy chiếu chuyển động (@eq:std-axes).

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa thời gian riêng dọc theo một đường vũ trụ, và tìm nó cho các đường vũ trụ thẳng, các đường gãy khúc và cho một đồng hồ đang tăng tốc;
- chứng tỏ rằng đường vũ trụ thẳng giữa hai sự kiện có thời gian riêng dài nhất;
- tìm tuổi của hai người sau một chuyến đi, trong hệ quy chiếu của Trái Đất và trong hệ quy chiếu của từng chặng;
- giải thích trên một giản đồ vì sao hai người không ở vào vị thế như nhau, bằng các đường cùng thời điểm của người du hành;
- đếm các tín hiệu mà hai người gửi cho nhau mỗi năm một lần, và chứng tỏ rằng số đếm khớp với các đồng hồ;
- dùng các chuyến bay của đồng hồ nguyên tử, muon của một vòng lưu trữ và các đồng hồ của GPS để kiểm chứng kết quả.

## Bạn đã sẵn sàng chưa?

Chương này dùng sự giãn thời gian của Chương 3 và các giản đồ của Chương 5. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:tdl-time-dilation, @sec:std-moving-axes và @sec:std-interval.

::: check chk:twn-ready
1. Một đồng hồ chuyển động với tốc độ $0{,}6c$ trong 10 năm theo các đồng hồ của Trái Đất. Nó chỉ bao nhiêu?
2. Tìm khoảng không thời gian giữa hai sự kiện $(x, ct) = (0, 0)$ và $(3, 5)$, tính bằng năm ánh sáng và năm. Một đồng hồ đi từ sự kiện này tới sự kiện kia với tốc độ không đổi chỉ bao nhiêu?
3. Một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}8c$. Đường thời điểm không của nó đi qua gốc. Đường này tới $x = 4$ năm ánh sáng tại thời điểm $ct$ nào?
4. Giả thuyết đồng hồ nói gì?
:::

## Dự đoán

Trước khi đọc tiếp, hãy nhìn chuyến đi từ phía người du hành. Trên mỗi chặng, người du hành thấy đồng hồ ở nhà chạy chậm theo tỉ lệ 0,6. Đồng hồ của chính người du hành chỉ tổng cộng 6 năm, nên đồng hồ ở nhà chỉ nên tăng thêm $0{,}6 \times 6 = 3{,}6$ năm. Thế nhưng lúc gặp lại nó chỉ 10 năm. 6,4 năm còn lại từ đâu ra? Hãy viết ra một dự đoán kèm lí do. @sec:twn-not-symmetric sẽ tìm ra chúng.

---
title: Giản đồ không thời gian
source: content/R1-special-relativity/05-spacetime-diagrams/index.md
source_hash: "424a59cd"
translator: agent
reviewed_by: ""
---

::: figure fig:std-opening {fig=r1-05-opening width=1}
Một con tàu rời Trái Đất với tốc độ $0{,}8c$, vào lúc đồng hồ trên tàu và trên Trái Đất cùng chỉ số không. Một ngôi sao cách đó 5 năm ánh sáng nổ tung 3 năm sau theo các đồng hồ của Trái Đất, vốn được chỉnh theo quy tắc của Einstein. Ánh sáng của vụ nổ tới Trái Đất sau 8 năm. Đường đứt nét qua sự kiện khởi hành chứa các sự kiện xảy ra đúng lúc ấy đối với tàu. Vụ nổ nằm bên dưới đường này, nên đối với tàu, ngôi sao đã nổ trước khi tàu khởi hành.
:::

Một con tàu rời Trái Đất với tốc độ $0{,}8c$, và lúc nó khởi hành, đồng hồ trên tàu và các đồng hồ của Trái Đất đều chỉ số không. Một ngôi sao cách đó 5 năm ánh sáng nổ tung (@fig:std-opening). Các đồng hồ của Trái Đất, chỉnh theo quy tắc của Einstein, gán cho vụ nổ thời điểm 3 năm. Ánh sáng của nó tới Trái Đất 8 năm sau lúc tàu khởi hành, và các nhà thiên văn trừ đi 5 năm mà ánh sáng mất trên đường đi. Vậy đối với phi hành đoàn, sự kiện nào xảy ra trước, chuyến khởi hành của họ hay vụ nổ? Đối với Trái Đất, chuyến khởi hành xảy ra trước, sớm hơn 3 năm. Chương 2 đã báo trước rằng hai hệ quy chiếu có thể bất đồng về những gì xảy ra cùng lúc. Chương này chỉ ra rằng chúng còn có thể bất đồng cả về thứ tự, và xét xem điều đó ảnh hưởng thế nào tới quan hệ nhân quả.

Công cụ ở đây là một hình vẽ. Hãy đặt vị trí của một sự kiện theo chiều ngang của tờ giấy và thời điểm của nó theo chiều đứng. Khi đó mỗi sự kiện là một điểm, và lịch sử của mỗi vật là một đường. Ánh sáng đi theo góc $45^\circ$ khi thời gian được đo bằng quãng đường ánh sáng đi được. Phép biến đổi Lorentz của Chương 4 trở thành một cặp trục nghiêng, mỗi hệ quy chiếu một cặp. Từ một hình vẽ duy nhất, ta đọc được sự giãn thời gian, sự co độ dài và độ trễ của các đồng hồ chuyển động. Ta cũng đọc được thứ tự của các sự kiện, và lí do vì sao không hệ quy chiếu nào đảo ngược được một nguyên nhân và kết quả của nó.

Chương dùng phép biến đổi Lorentz (@eq:lrt-boost) và phép biến đổi ngược của nó (@eq:lrt-inverse), với thời gian tính bằng mét như trong @eq:lrt-matrix. Chương cũng dùng đại lượng $c^2t^2 - x^2$ mà mọi hệ quy chiếu cùng công nhận (@eq:lrt-invariant), và các hiệu ứng của Chương 3.

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ đường vũ trụ của các vật đứng yên, các vật chuyển động và các vật tăng tốc, cùng các tia sáng;
- đọc tốc độ từ độ dốc của một đường vũ trụ, và hiểu vì sao không đường vũ trụ nào thoải hơn một tia sáng;
- vẽ trục thời gian và trục không gian của một hệ quy chiếu chuyển động, và chia độ chúng bằng các hypebol;
- đọc tọa độ của một sự kiện trong hai hệ quy chiếu trên cùng một giản đồ;
- đọc sự giãn thời gian, sự co độ dài và tính tương đối của sự đồng thời trên một giản đồ, và hiểu vì sao mỗi hệ quy chiếu đều thấy đồng hồ của hệ kia chạy chậm;
- dùng khoảng không thời gian để xếp các cặp sự kiện vào ba loại: kiểu thời gian, kiểu ánh sáng và kiểu không gian;
- chứng tỏ rằng hai sự kiện giữ nguyên thứ tự trong mọi hệ quy chiếu khi sự kiện này có thể là nguyên nhân của sự kiện kia.

## Bạn đã sẵn sàng chưa?

Chương này vẽ ra những gì Chương 4 đã tính. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:pst-simultaneity, @sec:lrt-derivation và @sec:lrt-matrix.

::: check chk:std-ready
1. Một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}8c$ dọc theo trục $x$, và hai gốc gặp nhau tại thời điểm không. Tìm $\gamma$ và $\beta\gamma$.
2. Tìm $ct'$ và $x'$ của sự kiện $ct = \qty{3.0}{m}$, $x = \qty{5.0}{m}$, với hệ quy chiếu của câu 1.
3. Kiểm tra rằng $c^2t^2 - x^2$ có cùng một giá trị cho sự kiện của câu 2 trong cả hai hệ quy chiếu.
4. Hai ngọn đèn cùng lóe sáng một lúc trên sân ga, mỗi ngọn ở một đầu của một đoàn tàu đang chạy qua. Đối với đoàn tàu, lần lóe sáng nào xảy ra trước?
:::

## Dự đoán

Trước khi đọc tiếp, hãy thử đoán về con tàu của @fig:std-opening. Hãy nghĩ tới những hệ quy chiếu chuyển động với các tốc độ khác dọc theo đường nối Trái Đất với ngôi sao. Trong một số hệ, chuyến khởi hành xảy ra trước, còn trong hệ quy chiếu của tàu thì vụ nổ xảy ra trước. Vậy có thể có một hệ quy chiếu trong đó hai sự kiện xảy ra cùng một lúc. Hệ ấy chuyển động nhanh tới đâu, và theo chiều nào? Hãy viết ra một dự đoán kèm lí do. @sec:std-reading tìm ra hệ quy chiếu ấy. Mục thứ năm của chương xét xem một tín hiệu phát đi từ lúc khởi hành có thể nào tới ngôi sao kịp lúc không.

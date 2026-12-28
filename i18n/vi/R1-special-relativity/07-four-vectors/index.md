---
title: Vectơ bốn chiều
source: content/R1-special-relativity/07-four-vectors/index.md
source_hash: "85dc8021"
translator: agent
reviewed_by: ""
---

::: figure fig:fvc-opening {fig=r1-07-opening width=1 interactive=fvc-components}
Ba cặp sự kiện, mỗi cặp vẽ thành một mũi tên đi ra từ lúc con tàu khởi hành tại gốc, tính bằng năm và năm ánh sáng. $A$ kết thúc ở nơi con tàu tới một hành tinh cách 4 năm ánh sáng sau 5 năm. $L$ kết thúc ở nơi một chớp sáng phát ra lúc khởi hành tới hành tinh. $B$ kết thúc ở một đèn hiệu trên hành tinh lóe sáng 2 năm sau lúc khởi hành. (a) Giản đồ của Trái Đất, với các tia sáng vẽ nét đứt. (b) Giản đồ của một hệ quy chiếu chuyển động với tốc độ $0{,}6c$. Mũi tên nào cũng có các thành phần mới, nhưng $c^2\Delta t^2 - \Delta x^2$ vẫn bằng 9, 0 và $-12$ năm bình phương trên cả hai giản đồ.
:::

Một con tàu rời Trái Đất với tốc độ $0{,}8c$ và tới một hành tinh cách 4 năm ánh sáng. Theo các đồng hồ của Trái Đất và của hành tinh, vốn đứng yên trong cùng một hệ quy chiếu, chuyến đi mất 5 năm. Lúc khởi hành, Trái Đất cũng phát một chớp sáng, chớp sáng này tới hành tinh sau 4 năm. Một đèn hiệu trên hành tinh lóe sáng 2 năm sau lúc khởi hành. Mỗi sự kiện ấy lập với sự kiện khởi hành thành một cặp, và mỗi cặp là một mũi tên trên giản đồ không thời gian của Trái Đất (@fig:fvc-opening).

Một hệ quy chiếu chuyển động với tốc độ $0{,}6c$ cho mỗi mũi tên các thành phần mới. Con tàu tới nơi sau 3,25 năm, ở cách 1,25 năm ánh sáng. Ánh sáng tới nơi sau 2 năm. Đèn hiệu lóe sáng nửa năm trước lúc khởi hành. Thời điểm, vị trí và cả thứ tự của các sự kiện đều đổi từ hệ quy chiếu này sang hệ quy chiếu khác. Thế nhưng với mỗi cặp, số $c^2\Delta t^2 - \Delta x^2$ vẫn như nhau trong cả hai hệ: 9, 0 và $-12$ năm bình phương.

Một tấm bản đồ gợi ý cho ta điều đang diễn ra. Xoay tấm bản đồ thì thành phần hướng đông và thành phần hướng bắc của con đường nối hai thị trấn thay đổi. Con đường không đổi, và chiều dài của nó cũng không đổi. Một định luật viết cho con đường vẫn đúng dù tấm bản đồ xoay thế nào. Chương này làm điều tương tự cho không thời gian. Chương coi mũi tên nối hai sự kiện là một đối tượng duy nhất, một vectơ bốn chiều, mà các thành phần đổi từ hệ quy chiếu này sang hệ quy chiếu khác theo ma trận Lorentz. Chương tìm tích của hai vectơ bốn chiều mà mọi hệ quy chiếu đều đồng ý, và dựng vận tốc bốn chiều của một vật. Sau đó chương dựng động lượng bốn chiều của một hạt, dùng sự bảo toàn của nó trong các phân rã và va chạm, và đo động lượng từ vết của các hạt trong từ trường.

Chương dùng phép biến đổi Lorentz (@eq:lrt-boost) và ma trận của nó (@eq:lrt-matrix), phép cộng vận tốc (@eq:lrt-add-across), khoảng không thời gian (@eq:std-interval) và thời gian riêng dọc theo một đường vũ trụ (@eq:twn-proper-time).

## Mục tiêu

Học xong chương này, bạn có thể:

- viết tọa độ của một sự kiện và độ dịch chuyển giữa hai sự kiện dưới dạng vectơ bốn chiều, và tìm các thành phần của chúng trong một hệ quy chiếu khác bằng ma trận Lorentz;
- tính tích vô hướng của hai vectơ bốn chiều bằng mêtric Minkowski, và phân loại các vectơ bốn chiều theo dấu của chuẩn;
- phân biệt một đại lượng như nhau trong mọi hệ quy chiếu với một đại lượng được bảo toàn;
- tìm vận tốc bốn chiều của một vật, chứng tỏ rằng chuẩn của nó bằng $c^2$ trong mọi hệ quy chiếu, và dùng nó để cộng vận tốc;
- dựng động lượng bốn chiều của một hạt, và dùng sự bảo toàn của nó trong các phân rã và va chạm;
- dùng các bất biến của một cặp hạt để so sánh các hệ quy chiếu;
- tìm động lượng của một hạt mang điện từ bán kính vết của nó trong từ trường.

## Bạn đã sẵn sàng chưa?

Chương này dùng ma trận của phép chuyển hệ ở Chương 4, khoảng không thời gian của Chương 5 và thời gian riêng của Chương 6. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:lrt-matrix, @sec:lrt-velocities, @sec:std-interval và @sec:twn-proper-time.

::: check chk:fvc-ready
1. Viết ma trận $\Lambda(\beta)$ của phép chuyển hệ với tốc độ $0{,}6c$, tác dụng lên cột $(ct, x)$, bằng các con số cụ thể.
2. Tìm khoảng không thời gian giữa hai sự kiện $(x, ct) = (0, 0)$ và $(5, 3)$, tính bằng năm ánh sáng và năm. Cặp sự kiện này thuộc kiểu thời gian, kiểu ánh sáng hay kiểu không gian?
3. Một đồng hồ chuyển động với tốc độ $0{,}6c$ trong 5 năm theo các đồng hồ của $S$. Nó chỉ bao nhiêu?
4. Một vật chuyển động với tốc độ $0{,}5c$ trong một hệ quy chiếu $S'$, hệ này chuyển động với tốc độ $0{,}5c$ dọc theo $S$, theo cùng chiều. Vật chuyển động nhanh bao nhiêu trong $S$?
:::

## Dự đoán

Một vật chuyển động với tốc độ $0{,}8c$ dọc theo $x$. Đặt $c$ trước vận tốc của nó để được bốn số, $(c, 0{,}8c, 0, 0)$. Hãy áp dụng cho chúng ma trận của phép chuyển hệ với tốc độ $0{,}6c$, như thể chúng là tọa độ của một sự kiện. Trong hệ quy chiếu chuyển động, vật có một vận tốc $u'$ nào đó. Trước khi đọc tiếp, hãy đoán: bốn số mới có dạng $(c, u', 0, 0)$ không? Hãy viết ra một dự đoán kèm lí do. @sec:fvc-four-vectors sẽ trả lời câu hỏi này, còn @sec:fvc-four-velocity sẽ tìm ra bốn số thật sự dùng được.

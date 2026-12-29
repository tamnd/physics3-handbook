---
title: Hướng tới hấp dẫn
source: content/R1-special-relativity/12-towards-gravity/index.md
source_hash: "9e5899ae"
translator: agent
reviewed_by: ""
---

::: figure fig:eqv-opening {fig=r1-12-opening width=1}
Hai căn phòng kín có cùng độ cao $h$, mỗi phòng có một đồng hồ trên sàn và một đồng hồ dưới trần. (a) Một căn phòng đứng trên Trái Đất, nơi trọng lực kéo xuống với $\mathbf{g}$. (b) Một tên lửa ở xa mọi ngôi sao và hành tinh, động cơ của nó cho nó gia tốc riêng $g$ hướng lên. Trong mỗi phòng, một quả bóng được thả ra rơi xuống sàn, vẽ sau những khoảng thời gian bằng nhau, và đồng hồ trên sàn gửi một chớp sáng lên đồng hồ dưới trần. Các chấm của quả bóng rơi theo cùng một kiểu ở cả hai phòng.
:::

Hãy tự nhốt mình trong một căn phòng không có cửa sổ, rồi thả một quả bóng. Nó rơi xuống sàn với gia tốc $g$. M1 đã hỏi điều này cho bạn biết gì (@sec:einstein-box). Căn phòng có thể đứng trên Trái Đất. Nó cũng có thể là một tên lửa ở rất xa ngoài không gian, động cơ đẩy nó lên với gia tốc $g$. Quả bóng, chiếc điện thoại và cái cân hoạt động giống nhau trong cả hai phòng (@fig:eqv-opening). M1 gọi điều này là nguyên lí tương đương, và thấy rằng các phép thử tốt nhất ngày nay xác nhận nó tới một phần $10^{15}$.

Năm 1907, hai năm sau bài báo về thuyết tương đối, Einstein đặt lại câu hỏi ấy. Ông không dừng ở những quả bóng rơi. Ông hỏi cả về ánh sáng và đồng hồ, và trả lời bằng các công cụ của tập sách này. Trong tên lửa, đồng hồ trên sàn và đồng hồ dưới trần đều chuyển động, và tín hiệu của chúng đi qua một căn phòng đang tăng tốc trong lúc tín hiệu bay. Thuyết tương đối hẹp cho biết các đồng hồ thấy gì. Sau đó nguyên lí tương đương mang câu trả lời về căn phòng trên Trái Đất.

Câu trả lời là một đồng hồ ở trên cao chạy nhanh hơn. Trên một tháp cao \qty{22.5}{m}, độ chênh lệch vào khoảng 2,5 phần $10^{15}$. Năm 1960, Pound và Rebka đo được nó bằng tia gamma. Với các đồng hồ của GPS, ở độ cao \qty{20000}{km}, nó bằng \qty{46}{\micro s} mỗi ngày. Tốc độ của chúng lấy lại \qty{7}{\micro s} mỗi ngày, và hệ thống hiệu chỉnh phần còn lại; nếu không, mỗi vị trí sẽ lệch tới vài kilômét chỉ sau một ngày.

Một vật chuyển động thế nào nếu gia tốc kế của nó luôn chỉ cùng một giá trị? Hấp dẫn có làm thay đổi nhịp của một đồng hồ không, và thay đổi bao nhiêu? Ảnh hưởng của tốc độ và của độ cao cộng lại thế nào với một đồng hồ trên quỹ đạo? Chương này trả lời các câu hỏi đó. Chương theo dõi một tên lửa có gia tốc riêng không đổi, và phát biểu nguyên lí tương đương cho ánh sáng và đồng hồ. Chương tìm độ dịch tần số của ánh sáng khi leo lên một tháp, và nhịp của một đồng hồ trên một quỹ đạo bất kì. Sau đó chương uốn cong ánh sáng, bước sang không thời gian cong, và thả một chiếc điện thoại rơi.

Chương này dùng tên lửa của @sec:lrt-rapidity, phép cộng vận tốc (@eq:lrt-add-across), hệ số Doppler ở tốc độ thấp (@eq:dop-series) và nhịp của một đồng hồ chuyển động chậm (@eq:pst-gamma-small). Từ M1, chương dùng gia tốc riêng (@sec:accelerometer), nguyên lí tương đương (@sec:einstein-box) và hấp dẫn của Trái Đất.

## Mục tiêu

Sau chương này bạn có thể:

- liên hệ gia tốc riêng của một vật với gia tốc của nó trong một hệ quy chiếu quán tính, theo phương chuyển động và theo phương vuông góc với chuyển động;
- mô tả một vật có gia tốc riêng không đổi, đường hypebol và chân trời của nó, và tìm các thời gian và khoảng cách của nó;
- phát biểu nguyên lí tương đương cho ánh sáng và đồng hồ, và cho biết nó đúng ở đâu;
- tính độ dịch tần số của ánh sáng giữa hai độ cao, và nhịp của các đồng hồ ở hai độ cao;
- cộng ảnh hưởng của tốc độ và của độ cao lên một đồng hồ trên quỹ đạo, và tìm ra \qty{38}{\micro s} mỗi ngày của GPS;
- tìm độ uốn của ánh sáng trong một tên lửa và khi đi qua một ngôi sao, và cho biết vì sao nguyên lí tương đương chỉ cho một nửa độ uốn đo được;
- giải thích vì sao lực thủy triều dẫn tới một không thời gian cong;
- đo $g$ từ các lần rơi của một chiếc điện thoại, và đọc gia tốc kế của nó khi rơi tự do.

## Bạn đã sẵn sàng chưa?

Chương này dùng tên lửa của Chương 4, hiệu ứng Doppler của Chương 10, nhịp của một đồng hồ chuyển động của Chương 2 và gia tốc kế của M1. Hãy thử các câu hỏi sau. Nếu bạn trả lời sai, hãy đọc lại @sec:lrt-rapidity, @sec:dop-doppler, @sec:pst-light-clock hoặc M1, @sec:accelerometer.

::: check chk:eqv-ready
1. Một tên lửa giữ gia tốc riêng $g$ kể từ lúc đứng yên, trong nửa năm theo đồng hồ của nó. Hãy dùng $c/g = 0{,}9684$ năm và @der:lrt-rocket để tìm tốc độ của nó.
2. Một máy thu chuyển động ra xa một nguồn sáng với tốc độ \qty{30}{m/s}. Tần số mà nó nhận được thấp hơn tần số phát đi một phần bằng bao nhiêu?
3. Một đồng hồ chuyển động với tốc độ \qty{3.9}{km/s}. Nó chạy chậm đi một phần bằng bao nhiêu?
4. Một chiếc điện thoại nằm trên bàn. Gia tốc kế của nó chỉ bao nhiêu? Nó chỉ bao nhiêu khi điện thoại rơi tự do?
:::

## Dự đoán

Một tên lửa ở xa mọi ngôi sao giữ gia tốc riêng $g$. Một đồng hồ trên sàn tên lửa gửi một chớp sáng lên một đồng hồ ở đỉnh, mỗi giây một lần theo thời gian của chính nó. Trước khi đọc tiếp, hãy đoán: đồng hồ ở đỉnh nhận các chớp sáng mỗi giây một lần, thường hơn, hay thưa hơn? Câu trả lời có đổi không nếu các chớp sáng đi xuống từ đỉnh tới sàn? Hãy ghi lại một dự đoán và một lí do. @sec:eqv-clocks trả lời câu hỏi này.

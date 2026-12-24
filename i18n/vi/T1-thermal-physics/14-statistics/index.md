---
title: Bước đầu với thống kê
source: content/T1-thermal-physics/14-statistics/index.md
source_hash: "4598d0a3"
translator: agent
reviewed_by: ""
---

::: figure fig:stt-opening {fig=t1-14-opening width=1}
(a) Bia mộ của Ludwig Boltzmann ở Viên, vẽ phác. Phương trình phía trên bức tượng bán thân nói rằng entropy $S$ bằng một hằng số nhân với lôgarit của một con số $W$. (b) Con số ấy là gì. Bốn đồng xu có sáu cách cho hai mặt ngửa, và với người chỉ đếm số mặt ngửa thì cả sáu cách trông như nhau.
:::

Trong Nghĩa trang Trung tâm ở Viên có một tấm bia mộ khắc một phương trình. Dưới phương trình là tượng bán thân của Ludwig Boltzmann, một người đàn ông râu rậm, mất năm 1906. Phương trình ngắn tới mức bạn đi ngang qua cũng đọc kịp: $S = k \log W$ (@fig:stt-opening).

Bên trái là entropy. Bạn đã gặp nó ở Chương 8: một tổng các nhiệt lượng, mỗi phần chia cho nhiệt độ của nó. Bạn đã đo nó bằng nước đá, một cái cân và một nhiệt kế. Bên phải là chữ đầu của từ tiếng Đức *Wahrscheinlichkeit*, nghĩa là xác suất. Đó là một con số không có đơn vị, kết quả của một phép đếm. Trong một cốc nước thì có gì để đếm? Và làm sao đáp số lại dính dáng tới nhiệt?

Boltzmann trả lời rằng nhiệt che giấu một điều. Khi biết áp suất, thể tích và nhiệt độ của một chất khí, bạn gần như chưa biết gì về các phân tử của nó. Chúng có thể ở chỗ này hay chỗ kia, nhanh hay chậm, theo nhiều cách tới mức không ai viết ra hết được. Entropy cho biết có bao nhiêu cách. Năm 1877, ông tính ra điều đó cho một chất khí [@boltzmann1877], vào lúc nhiều nhà vật lí giỏi còn ngờ rằng phân tử chẳng hề tồn tại.

Chương này đếm một cách nghiêm túc. Nó bắt đầu với đồng xu, vì đồng xu thì đếm bằng tay được. Rồi nó đếm số cách chia năng lượng trong một chất rắn, và nhiệt độ hiện ra từ phép đếm. Mục thứ ba quay về với không khí trong phòng bạn và hỏi có bao nhiêu phân tử chạy nhanh. Câu hỏi ấy có đáp số chính xác. Năm 1955, hai nhà vật lí ở New York đã kiểm tra nó bằng một cái trống quay và một chùm nguyên tử.

Chương dùng thuyết động học chất khí của Chương 2 và entropy của Chương 8. Đây mới là bước đầu, và tập T2 sẽ đi tiếp từ đây.

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt trạng thái vi mô với trạng thái vĩ mô, và đếm số trạng thái vi mô của một nhóm đồng xu và của một chất rắn đơn giản;
- giải thích bằng phép đếm vì sao nhiệt truyền từ nóng sang lạnh và vì sao chất khí tản ra;
- tìm entropy từ một phép đếm bằng công thức Boltzmann, và tìm nhiệt độ từ độ dốc của entropy;
- tìm tốc độ dễ gặp nhất, tốc độ trung bình và tốc độ căn quân phương của các phân tử khí;
- tìm tỉ lệ các phân tử nhanh hơn một tốc độ cho trước, và nhờ đó cho biết một hành tinh giữ được những khí nào;
- giải thích một cái trống quay phân loại nguyên tử theo tốc độ như thế nào, và vì sao nó không thấy đúng đường cong của chất khí;
- đo phân bố tốc độ của các hạt cườm bị lắc bằng một chiếc điện thoại.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu hỏi này trước. Nếu trả lời sai câu nào, hãy đọc lại @sec:gas-kinetic-temperature, @sec:ent-changes hoặc @sec:ent-increase.

::: check chk:stt-ready
1. Viết $\ln(ab)$ và $\ln(a^N)$ theo $\ln a$ và $\ln b$.
2. Nhiệt kế cho bạn biết gì về các phân tử của khí lí tưởng?
3. Một mol khí lí tưởng tăng thể tích gấp đôi ở nhiệt độ không đổi. Entropy của nó tăng bao nhiêu?
4. Một chất khí ùa vào một bình rỗng và tản ra. Năng lượng của nó không đổi. Vì sao nó không quay về?
5. Với $x > 0$, hàm $x^2 e^{-x^2}$ đạt đỉnh ở giá trị $x$ nào?
:::

## Dự đoán

Hai khay, mỗi khay có 100 đồng xu cân đối (@fig:stt-predict). Khay (a) có mặt ngửa và mặt sấp lẫn lộn, không theo trật tự nào mà bạn nhận ra, và tình cờ có đúng 50 mặt ngửa. Khay (b) có 100 mặt ngửa. Bạn lắc một khay thứ ba rồi xem lần lượt từng chỗ của nó. Điều nào dễ xảy ra hơn: từng đồng xu của nó giống hệt khay (a), hay từng đồng xu của nó giống hệt khay (b)? Dễ hơn bao nhiêu lần? Hãy viết ra lời đoán của bạn. Lời đáp nằm ở @sec:stt-microstates.

::: figure fig:stt-predict {fig=t1-14-predict width=0.85}
Hai khay có 100 đồng xu mỗi khay. Hình tròn đặc là mặt ngửa, hình tròn rỗng là mặt sấp. (a) Có 50 mặt ngửa, không theo trật tự nào mà mắt nhận ra được. (b) Cả 100 đồng xu đều ngửa.
:::

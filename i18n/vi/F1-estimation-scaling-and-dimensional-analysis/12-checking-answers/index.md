---
title: Kiểm tra đáp số
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/index.md
source_hash: "9bef9e24"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:san-opening {fig=f1-12-opening width=1 interactive=san-mco-path}
Độ cao của điểm thấp nhất trên quỹ đạo của tàu Mars Climate Orbiter so với Sao Hỏa, như các nhà dẫn đường dự đoán và như hội đồng điều tra tìm ra sau đó. Vạch của dự đoán một tuần trước cho khoảng của nó. Dưới đường nét đứt ở 80 km tàu không thể tồn tại. Theo báo cáo của hội đồng [@mcomib1999].
:::

Ngày 23 tháng 9 năm 1999, tàu Mars Climate Orbiter khởi động động cơ để đi vào quỹ đạo quanh Sao Hỏa. Nó đi ra phía sau hành tinh và không bao giờ liên lạc lại nữa. Hai tuần trước đó, các nhà dẫn đường đã lập quỹ đạo để điểm thấp nhất của nó cách bề mặt 226 km. Tàu có thể tồn tại xuống tới 80 km. Trong tuần cuối, các dự đoán giảm dần, xuống khoảng 150 đến 170 km, rồi một giờ trước lần đốt động cơ thì xuống 110 km, như @fig:san-opening cho thấy. Sau khi mất tàu, hội đồng điều tra tìm ra rằng tàu chỉ đi qua cách Sao Hỏa 57 km. Nguyên nhân là một tệp của phần mềm mặt đất. Nó cho xung lượng của các lần đốt nhỏ của động cơ đẩy bằng pound-lực giây, và chương trình đọc nó lại coi các số đó là niutơn giây [@mcomib1999]. Mỗi xung lượng nhỏ đi một hệ số 4,45.

Phần mềm đã chạy hàng tháng, và các con số của nó trông hợp lí. Không bước nào của phép tính tự nó sai. Lỗi nằm giữa hai bước, nơi một con số mất đơn vị của nó. Một câu chuyện thứ hai, năm 2011, đi theo hướng khác. Một thí nghiệm tìm thấy neutrino tới nhanh hơn ánh sáng, và lỗi nằm ở phần cứng, không phải ở đơn vị. Trong cả hai câu chuyện, kết quả đã có thể bị phát hiện bằng một phép kiểm tra. Làm sao bắt được một kết quả sai trước khi nó làm mất một con tàu vũ trụ hay một tuyên bố?

Chương này gom lại các phép kiểm tra mà tập sách đã dùng và biến chúng thành một thói quen. Phép kiểm tra đơn vị đến từ Chương 3, bậc độ lớn từ Chương 2, và các ước lượng từ Chương 1 và 11. Các giới hạn của một công thức đến từ Math 3.0, trong math3:N1.

## Mục tiêu

Sau chương này bạn có thể:

- mang đơn vị qua mọi bước, đổi đơn vị ngay từ đầu, và kiểm tra đơn vị của mọi kết quả;
- kiểm tra một công thức bằng các trường hợp giới hạn và trường hợp đặc biệt, tính đối xứng và dấu của nó;
- kiểm tra độ lớn của một kết quả bằng một ước lượng, và nói nên ngạc nhiên đến mức nào khi chúng khác nhau;
- dùng các neutrino của SN 1987A để đặt cận cho tốc độ của neutrino, và so sánh cận đó với tuyên bố năm 2011.

## Bạn đã sẵn sàng chưa?

Chương này dùng đơn vị và phép đổi đơn vị, thứ nguyên của một công thức và bậc độ lớn của một số. Hãy thử các câu hỏi. Nếu một đáp số sai, hãy đọc lại @sec:dim-si và @sec:oom-powers-of-ten.

::: check chk:san-ready
1. Một pound là 0,4536 kg. Tìm khối lượng tính bằng kilôgam của 150 lb.
2. Tìm thứ nguyên của $v^{2}/g$, trong đó $v$ là một tốc độ và $g$ là một gia tốc.
3. Ánh sáng đi 730 km. Tìm thời gian nó cần, lấy hai chữ số.
:::

## Dự đoán

Một vật bị ném rời mặt đất với tốc độ $v$ và góc $\theta$ so với phương ngang. Một học sinh tìm được tầm xa $R = v^{2}\sin\theta/g$. Không cần làm phép biến đổi nào, bạn có thể biết công thức này sai không? @sec:san-limits cho câu trả lời.

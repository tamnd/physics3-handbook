---
title: Quan niệm sai
source: content/F5-computational-physics/06-ordinary-differential-equations/07-ode-misconceptions.md
source_hash: "e3758b0b"
translator: agent
reviewed_by: ""
---

Bốn ý nghĩ sai về việc giải phương trình vi phân trên máy tính, mỗi ý kèm theo bằng chứng bác bỏ nó.

::: misconception mis:ode-stiff-fast (Phương trình cứng là phương trình có nghiệm biến đổi nhanh)
Một nghiệm biến đổi nhanh cần các bước ngắn để đạt độ chính xác, và phương pháp nào cũng phải đi các bước ấy. Tính cứng là chuyện khác. Sự phân rã của bismut-214 biến đổi trên thang thời gian 1723 s, vậy mà phương pháp Euler cần các bước dưới 0,47 ms (@sec:ode-stiff). Giới hạn ấy đến từ poloni, chất phân rã gần hết chỉ trong vài mili giây. Sao chổi Encke quay hướng nhanh ở điểm cận nhật, và cần các bước 0,374 ngày ở đó. RK4 vẫn ổn định với các bước tới khoảng 24 ngày, nên bài toán sao chổi không cứng. Một phương trình là cứng khi chính độ ổn định, chứ không phải độ chính xác, quyết định bước của một phương pháp hiện.
:::

::: misconception mis:ode-small-forces (Một lực yếu hơn lực hấp dẫn cả triệu lần thì có thể bỏ qua)
Lực đẩy của khí phụt trên sao chổi Encke không quá $3{,}55 \times 10^{-7}$ lực hút của Mặt Trời, còn số hạng tương đối tính là $6{,}86 \times 10^{-8}$. Thế nhưng khí phụt giảm sai số sau mười năm từ 25 741 km xuống 1132 km, và tương đối tính giảm tiếp xuống 114 km (@sec:ode-comet). Một lực nhỏ làm thay đổi chu kì sẽ dịch chuyển mọi lần trở lại về sau, và độ dịch ấy lớn dần theo thời gian. Ngay cả Sao Thiên Vương, với lực hút trong @tbl:ode-pulls không bao giờ vượt quá $2 \times 10^{-10}\ \mathrm{m/s^2}$, cũng để lại 2954 km sai số khi bị bỏ đi. Một lực có đáng kể hay không là tuỳ vào độ chính xác cần đạt và độ dài của lượt chạy, chứ không chỉ tuỳ vào độ lớn của nó.
:::

::: misconception mis:ode-adaptive-cheaper (Bước thích nghi luôn rẻ hơn bước cố định)
Trên quỹ đạo của sao chổi Encke quanh Mặt Trời, bước thích nghi rẻ hơn bước cố định 16 lần với cùng một sai số (@exr:ode-tol-steps). Khi có Mặt Trời và tám hành tinh, nó lại là cách đắt hơn. Các bước cố định 0,125 ngày kết thúc ở mức lệch 4 km với 116 800 lần tính độ dốc. Bước thích nghi với $\mathrm{Tol} = 10^{-13}$ kết thúc ở mức lệch 13 km với 121 968 lần tính độ dốc (@sec:ode-encke-lab). Sai số của Sao Thuỷ giữ bước trong khoảng từ 0,38 đến 0,80 ngày suốt lượt chạy, nên việc thích nghi chẳng được lợi gì. Mỗi bước thích nghi tốn 12 lần tính độ dốc so với 4. Bước thích nghi chỉ có lợi khi thang thời gian thay đổi trong lượt chạy.
:::

::: misconception mis:ode-agree-sky (Một chương trình khớp với lịch thiên văn tới vài km thì biết sao chổi tới vài km)
Với các bước ngắn, mô hình của chương này khớp với Horizons trong phạm vi 6 km suốt mười năm (@sec:ode-encke-lab). Nhưng chính Horizons chỉ biết vị trí của sao chổi tới mức 96 đến 476 km, từ việc khớp quỹ đạo với các quan sát. Sự khớp nhau ở đây kiểm tra chương trình và mô hình của nó so với mô hình của JPL, vốn dùng cùng dữ liệu và gần như cùng các lực. Nó không nói gì về những sai số mà cả hai cùng mắc, như các giá trị khớp được của $A_1$ và $A_2$. Chỉ những quan sát mới về sao chổi mới kiểm tra được chúng.
:::

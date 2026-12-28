---
title: Những quan niệm sai
source: content/F5-computational-physics/03-roots-and-minima/07-rts-misconceptions.md
source_hash: "e7595855"
translator: agent
reviewed_by: ""
---

Bốn ý nghĩ sai về nghiệm và cực tiểu, mỗi ý kèm bằng chứng chống lại nó.

::: misconception mis:rts-sign-change (Đổi dấu nghĩa là có nghiệm)
Một lần đổi dấu chỉ chặn được một nghiệm khi $f$ liên tục trên khoảng chứa. Phương pháp chia đôi áp dụng cho $1/x$ trên $[-1, 2]$ hội tụ về 0, nơi $1/x$ có một cực điểm chứ không có nghiệm (@sec:rts-bisection). Trong giếng thế hữu hạn, $\xi\tan\xi - \eta$ đổi dấu tại mọi cực điểm của $\tan$, và cách chữa là nhân với $\cos\xi$ trước khi lập khoảng chứa (@sec:rts-physics). Chiều ngược lại cũng sai. Một nghiệm kép như nghiệm của $(x - 1)^2$ chạm trục mà không đổi dấu, nên không khoảng chứa nào tìm ra nó. Hãy nhìn hàm số, hoặc công thức của nó, trước khi tin vào một khoảng chứa.
:::

::: misconception mis:rts-newton-fast (Phương pháp Newton luôn hội tụ nhanh)
Phương pháp Newton chỉ nhân đôi số chữ số đúng sau mỗi bước khi ở gần một nghiệm đơn và có điểm xuất phát tốt (@sec:rts-newton). Xuất phát từ 0 với $x^3 - 2x + 2$, các giá trị đoán nhảy qua lại giữa 0 và 1 mãi mãi. Tại một nghiệm kép, mỗi bước chỉ chia đôi sai số. Trên hệ số góc của thế Lennard-Jones, điểm xuất phát $1{,}3$ nằm bên kia điểm uốn. Khi đó các giá trị đoán đi ra xa thêm một phần bảy sau mỗi bước (@sec:rts-minima). Phương pháp không báo hiệu gì cho tới khi các bước thôi co lại. Hãy chọn điểm xuất phát từ vật lí, hoặc giữ phương pháp trong một khoảng chứa như `Safe` làm.
:::

::: misconception mis:rts-minimum-digits (Cực tiểu tìm được chính xác như nghiệm)
Gần một cực tiểu, $f$ thay đổi theo bình phương khoảng cách. Vì vậy một phép tìm kiếm so sánh các giá trị không thấy được một bước tương đối nhỏ hơn khoảng $\sqrt{\epsilon_\mathrm{m}}$. Trên thế Lennard-Jones, lát cắt vàng dừng ở sai số $1{,}39 \times 10^{-9}$, dù dung sai nhỏ đến đâu (@sec:rts-minima). Phương pháp Newton trên hệ số góc $V'$ đạt tới $2{,}2 \times 10^{-16}$, vì $V'$ cắt trục không với hệ số góc khác không. Bản thân giá trị cực tiểu thì biết được với đủ độ chính xác. Muốn biết cực tiểu nằm ở đâu với hơn tám chữ số, hãy tìm nghiệm của đạo hàm.
:::

::: misconception mis:rts-no-formula (Đáp số không có công thức chỉ là ước lượng)
Một nghiệm do máy tính tìm ra chính xác ngang với các số đưa vào. Phương trình Wien $x = 5(1 - e^{-x})$ không có công thức cho nghiệm, vậy mà nghiệm ấy cho hằng số Wien tới mọi chữ số mà CODATA in ra (@sec:rts-physics). Chính các công thức lại thường là ước lượng. Công thức của Hill đặt L1 xa quá $0{,}34$ phần trăm. Quy tắc $\tan\theta = M/m$ lệch khỏi góc của vật treo tới 18° (@sec:rts-pendulum-lab). Một công thức đáng có vì những gì nó cho thấy, chẳng hạn L1 thay đổi theo $\mu^{1/3}$, còn thuật toán tìm nghiệm cho ra con số.
:::

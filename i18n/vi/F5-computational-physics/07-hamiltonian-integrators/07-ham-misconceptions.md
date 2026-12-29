---
title: Những quan niệm sai
source: content/F5-computational-physics/07-hamiltonian-integrators/07-ham-misconceptions.md
source_hash: "68682aa8"
translator: agent
reviewed_by: ""
---

Bốn quan niệm sai về những lần chạy dài, mỗi quan niệm kèm theo bằng chứng bác bỏ nó.

::: misconception mis:ham-higher-order (Phương pháp bậc cao hơn luôn tốt hơn cho những lần chạy dài)
RK4 có bậc 4, còn phương pháp nhảy cóc có bậc 2. Trong một chu kì của dao động tử với 64 bước, RK4 chính xác hơn. Nó mất $8 \times 10^{-7}$ năng lượng, trong khi năng lượng của phương pháp nhảy cóc hụt xuống tới 0,24 phần trăm trong chu kì đó. Qua một triệu chu kì, RK4 chỉ giữ lại 45 phần trăm năng lượng, còn phương pháp nhảy cóc vẫn nằm trong 0,241 phần trăm (@sec:ham-energy). Với cùng chi phí tính toán, RK4 chỉ giữ lại $10^{-347}$ năng lượng. Với 32 bước mỗi năm, RK4 ném Trái Đất ra khỏi Hệ Mặt Trời vào năm 2169. Phương pháp nhảy cóc giữ nó lại trong 100 000 năm. Bậc cho biết sai số của một lần chạy ngắn giảm theo bước như thế nào. Nó không nói gì về việc sai số có tăng theo độ dài lần chạy hay không.
:::

::: misconception mis:ham-energy-test (Chương trình bảo toàn năng lượng là chương trình đúng)
Phương pháp nhảy cóc với 32 bước mỗi năm giữ năng lượng của Trái Đất sai lệch không quá 0,1 phần trăm. Thế nhưng nó làm điểm cận nhật quay lùi 3,35 độ mỗi năm (@sec:ham-orbits). Với 64 bước mỗi chu kì, nó giữ năng lượng của dao động tử trong dải của nó, nhưng sau một triệu chu kì lại chạy nhanh hơn 402 chu kì. Một lỗi trong lực cũng không lộ ra. Nếu chương trình dùng $GM$ lớn hơn mười phần trăm, phương pháp nhảy cóc vẫn giữ tốt năng lượng của Hệ Mặt Trời sai ấy. Năng lượng chỉ là một phép kiểm tra trong nhiều phép. Phép đảo ngược thời gian, bậc của sai số và việc so với các nghiệm đã biết kiểm tra những điều khác.
:::

::: misconception mis:ham-exact (Phương pháp nhảy cóc bảo toàn năng lượng một cách chính xác)
Nó bảo toàn hàm Hamilton bóng, chứ không phải $H$ (@sec:ham-energy). Trên dao động tử với 64 bước mỗi chu kì, $H$ dao động giữa 0,997590 và 1 lần giá trị ban đầu. Với bước dài $h = 1$, dải ấy xuống tới $1 - h^2/4 = 0{,}75$. Điều phương pháp nhảy cóc không làm là trôi: dải giữ nguyên độ rộng dù đi bao nhiêu bước. Ngay cả hàm Hamilton bóng cũng chỉ được giữ tới mức sai số làm tròn, $5{,}5 \times 10^{-13}$ sau 64 triệu bước.
:::

::: misconception mis:ham-adaptive (Cho bước thay đổi thì chỉ có lợi)
Xét một quỹ đạo có $e = 0{,}9$. Một bước chọn theo khoảng cách ở đầu bước làm sai số sau một vòng quỹ đạo giảm hơn 12 000 lần (@sec:ham-orbits). Nhưng nó làm phương pháp nhảy cóc không còn khả nghịch, cũng không còn symplectic. Năng lượng của nó trôi, và sau khoảng 14 000 vòng thì một bước cố định có cùng chi phí lại tốt hơn. Muốn chặn sự trôi, bước thay đổi phải được chọn một cách đối xứng, để phương pháp khả nghịch. Hoặc phải đổi chính thời gian. Một bước cố định theo thời gian mới vừa chặn được sự trôi, vừa giữ được hàm Hamilton bóng.
:::

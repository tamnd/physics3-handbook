---
title: Những quan niệm sai
source: content/F5-computational-physics/02-numbers-in-a-computer/07-flt-misconceptions.md
source_hash: "3923a508"
translator: agent
reviewed_by: ""
---

Bốn ý nghĩ sai về các con số trong máy tính, mỗi ý kèm bằng chứng phản bác.

::: misconception mis:flt-sixteen-digits (Độ chính xác kép cho 16 chữ số đúng ở mọi kết quả)
Một số `float64` lưu khoảng 16 chữ số có nghĩa, và một phép tính giữ chúng sai không quá nửa khoảng cách (@sec:flt-roundoff). Kết quả của nhiều phép tính có thể giữ ít hơn rất nhiều. Nghiệm nhỏ của $x^2 - 10^8 x + 1$ theo công thức phổ thông sai 25 phần trăm. Biểu thức $1 - \cos x$ viết trực tiếp không còn chữ số đúng nào tại $x = 10^{-8}$ (@sec:flt-cancellation). Tổng xuôi của $1/k^2$ trong `float32` chỉ giữ bốn trong bảy chữ số (@sec:flt-roundoff). Độ chính xác của định dạng chặn từng bước, chứ không chặn kết quả.
:::

::: misconception mis:flt-averages-away (Sai số làm tròn là ngẫu nhiên nên trung bình sẽ tự mất)
Sai số làm tròn cộng dồn như một bước ngẫu nhiên chỉ khi các lần làm tròn độc lập và không nghiêng về phía nào (@sec:flt-roundoff). Tổng của cùng một bước vi phạm cả hai điều kiện. Tổng `float32` của 0,1 cộng thừa 1,5625 phần trăm ở mỗi nhịp suốt 27 giờ, sau đó cộng thiếu 6,25 phần trăm. Sau 100 giờ, nó chậm 12975 s (@sec:flt-patriot-lab). Đồng hồ của Patriot nhân số đếm với cùng một phần mười đã cắt. Vì vậy sai số của một phần mười được tính $3{,}6 \times 10^6$ lần với cùng một dấu. Khi đó cận, chứ không phải bước ngẫu nhiên, mới là ước lượng trung thực.
:::

::: misconception mis:flt-good-difference (Hiệu của hai số tốt là một số tốt)
Hiệu của hai số gần nhau giữ nguyên sai số tuyệt đối của chúng nhưng nhỏ hơn mỗi số rất nhiều. Vì thế sai số tương đối của nó bị nhân với $\kappa = (\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ (@sec:flt-cancellation). Hai thế năng $6{,}26 \times 10^7$ J/kg, mỗi số đúng tới 16 chữ số, chỉ cho phần năng lượng nhận thêm khi nâng lên 1 µm tới bốn chữ số. Với hai số dấu phẩy động hơn kém nhau không quá 2 lần, bản thân phép trừ là chính xác. Nó phơi ra các sai số mà hai số mang theo, trừ khi một phần chung của các sai số đó triệt tiêu nhau. Cách chữa là một dạng không có phép trừ như vậy, chẳng hạn $2\sin^2(x/2)$ thay cho $1 - \cos x$.
:::

::: misconception mis:flt-integers-safe (Số nguyên không bao giờ sai)
Số nguyên trong máy tính là chính xác, nhưng chỉ trong miền giá trị của chúng. Một số `int16` chứa được từ $-32768$ đến 32767. Trong Go, một bộ đếm có dấu vượt quá giá trị lớn nhất sẽ quay vòng về giá trị nhỏ nhất mà không báo lỗi (@sec:flt-integers). Một bộ đếm có dấu 32 bit đếm số giây từ năm 1970 sẽ quay vòng vào ngày 19 tháng 1 năm 2038. Việc đổi một số dấu phẩy động nằm ngoài miền của một kiểu số nguyên đã gây ra lỗi toán hạng dẫn tới vụ mất Ariane 501. Đơn vị rút gọn giữ các số gần 1 (@sec:flt-units), nhưng một bộ đếm số bước vẫn cần một kiểu đủ lớn cho cả lần chạy.
:::

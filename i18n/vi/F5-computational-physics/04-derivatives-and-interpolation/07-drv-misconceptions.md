---
title: Những quan niệm sai
source: content/F5-computational-physics/04-derivatives-and-interpolation/07-drv-misconceptions.md
source_hash: "f5d68df0"
translator: agent
reviewed_by: ""
---

Ba quan niệm sai về đạo hàm và nội suy, mỗi quan niệm kèm theo bằng chứng phản bác.

::: misconception mis:drv-smaller-step (Bước càng nhỏ thì càng chính xác)
Bước nhỏ hơn làm giảm sai số cắt cụt, nhưng nó làm tăng mọi sai số bị chia cho bước. Với hàm sin tại 1, sai phân trung tâm tốt nhất ở gần $h = 8 \times 10^{-6}$. Ở $h = 10^{-12}$, cận của sai số làm tròn chỉ còn để lại chưa tới bốn chữ số đúng (@sec:drv-best-step). Với số liệu đo, điểm đổi chiều đến sớm hơn nhiều. Vận tốc của lò xo mô phỏng tốt nhất ở gần $h = 0{,}04$ s, còn ở 0,01 s sai số của nó lớn hơn ba lần (@sec:drv-noisy-data). Tại một bước nhảy, như lúc điện thoại dừng, bước nhỏ hơn làm độ giật lớn lên không có giới hạn (@sec:drv-phone-lab). Hãy chọn bước theo độ lớn của các sai số và của các đạo hàm, như @eq:drv-central-best và @eq:drv-noisy-step đã làm.
:::

::: misconception mis:drv-more-points (Đa thức qua càng nhiều điểm thì càng khớp)
Qua các điểm cách đều của hàm Runge, đa thức tệ hơn sau mỗi dòng của bảng trong @sec:drv-interpolation. Với 21 điểm, sai số của nó vào khoảng 60, trong khi hàm số chỉ nằm giữa 0 và 1. Công thức sai số @eq:drv-interp-error cho thấy lí do. Tích nút tăng gần hai đầu, và các đạo hàm cấp cao của hàm số tăng nhanh hơn giai thừa. Thêm điểm chỉ có ích khi đó là các nút Chebyshev, hoặc khi chúng được nối bằng một spline thay vì một đa thức duy nhất. Với các giá trị đo, một đường cong đi qua mọi điểm cũng đi theo mọi sai số. Một phép khớp với ít tham số hơn, như đường thẳng qua một cửa sổ số đọc, cho kết quả tốt hơn (@sec:drv-noisy-data).
:::

::: misconception mis:drv-data-derivative (Đạo hàm của số liệu cũng tốt như chính số liệu)
Mỗi sai phân đều chia các sai số của số liệu cho một bước nhỏ. Lấy các vị trí có sai số 1 mm, đọc sau mỗi 0,01 s. Chúng cho vận tốc với nhiễu 0,071 m/s, và gia tốc với nhiễu 24,5 m/s² (@sec:drv-noisy-data). Nhiễu thứ hai gấp sáu lần biên độ của gia tốc thật. Các mốc thời gian của Bolt có độ bất định 0,02 s, bằng 1 phần trăm thời gian tại 10 m và 0,2 phần trăm tại 100 m. Thế nhưng tốc độ tính bằng sai phân trung tâm tại 50 m có độ bất định 1,7 phần trăm (@sec:drv-differences). Đạo hàm của số liệu cần có độ bất định riêng, tính từ các trọng số mà phương pháp gán cho các số đọc.
:::

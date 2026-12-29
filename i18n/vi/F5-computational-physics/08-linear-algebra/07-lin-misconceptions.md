---
title: Những quan niệm sai
source: content/F5-computational-physics/08-linear-algebra/07-lin-misconceptions.md
source_hash: "3546d531"
translator: agent
reviewed_by: ""
---

Năm quan niệm sai về hệ phương trình tuyến tính, phép khớp và giá trị riêng, mỗi quan niệm kèm theo bằng chứng bác bỏ nó.

::: misconception mis:lin-inverse (Muốn giải một hệ phương trình, hãy tính ma trận nghịch đảo)
Ma trận nghịch đảo cho mọi nghiệm dưới dạng $\mathsf{A}^{-1}\mathbf{b}$. Nhưng nó tốn gấp khoảng ba lần các thừa số LU, và đáp số không tốt hơn (@sec:lin-lu). Với các thừa số, mỗi vế phải mới tốn $2N^2$ phép tính, đúng bằng khi dùng ma trận nghịch đảo. Quy tắc "đừng bao giờ nghịch đảo ma trận" cũng không phải là một định luật. Đôi khi chính các phần tử của ma trận nghịch đảo là đáp số ta cần. Lấy ma trận $\mathsf{A}$ của một phép khớp, với mỗi hàng đã chia cho $\sigma$ của điểm tương ứng. Ma trận hiệp phương sai của các hệ số là $(\mathsf{A}^\mathsf{T}\mathsf{A})^{-1}$ (@sec:lsq-parameter-uncertainty). Hãy tính nó từ thừa số $\mathsf{R}$ của phép phân tích QR, dưới dạng $\mathsf{R}^{-1}\mathsf{R}^{-\mathsf{T}}$, chứ không lập $\mathsf{A}^\mathsf{T}\mathsf{A}$.
:::

::: misconception mis:lin-residual (Phần dư nhỏ nghĩa là sai số nhỏ)
Với các ma trận Hilbert ở @sec:lin-condition, phần dư tương đối luôn ở gần $10^{-16}$ ở mọi cỡ. Thế nhưng ở $N = 12$ đáp số đã mất 15,6 trong 16 chữ số, và ở $N = 13$ sai số của nó lớn hơn chính đáp số. Việc chọn phần tử trội chỉ bảo đảm rằng đáp số tính được là nghiệm của một hệ ở gần. Đáp số ấy cách nghiệm đúng bao xa thì phụ thuộc vào $\kappa(\mathsf{A})$. Riêng phần dư không thể cho biết điều đó.
:::

::: misconception mis:lin-singular (Ma trận suy biến nghĩa là mô hình hỏng)
Ma trận của lưới điện 14 nút suy biến, vì tổng mỗi hàng của nó bằng không (@fig:lin-opening). Đó là vật lí, không phải lỗi. Chỉ hiệu các góc mới đẩy công suất đi, cũng như chỉ hiệu điện thế mới đẩy dòng điện đi. Cố định một góc, như khi ta chọn một điểm nối đất, thì 13 phương trình còn lại có một nghiệm duy nhất. Mạng điện trở của bài thực hành cũng được giải theo cách ấy, với g ở 0 V (@sec:lin-network-lab).
:::

::: misconception mis:lin-normal (Hệ phương trình chuẩn tốt ngang QR)
Hệ phương trình chuẩn bình phương số điều kiện (@sec:lin-least-squares). Với cơ sở là các lũy thừa của $\nu$, phép khớp bậc 12 cho phổ FIRAS có $\kappa(\mathsf{R}) = 2{,}6 \times 10^{18}$. QR tìm ra đúng $\chi^2 = 39{,}87$, còn hệ phương trình chuẩn cho 44,05. Khoảng cách này lớn hơn mức 3,84 dùng để quyết định một số hạng có nên giữ lại hay không (@sec:gof-model-choice). Ngay cả khi hai cách cho cùng một $\chi^2$, các hệ số vẫn khác nhau. Ở bậc 6, hệ phương trình chuẩn mất 7,8 chữ số của các hệ số, còn QR mất 1,9. Một cơ sở tốt hơn, $x$ từ -1 đến 1, giúp cả hai, nhưng hệ phương trình chuẩn vẫn mất số chữ số nhiều gấp khoảng hai lần.
:::

::: misconception mis:lin-stop (Thay đổi nhỏ giữa hai bước liên tiếp nghĩa là đáp số đã hội tụ)
Trên chuỗi tinh khiết, phương pháp lũy thừa chạy 13 839 bước (@sec:lin-eigen). Nó dừng khi độ thay đổi của ước lượng xuống dưới $10^{-14}$ lần chính ước lượng. Lúc đó sai số lớn gấp khoảng 700 lần, tức $3{,}0 \times 10^{-11}$. Sau mỗi bước sai số chỉ được nhân với 0,9986, nên mỗi bước làm ước lượng thay đổi chỉ bằng 0,14 phần trăm sai số. Một phương pháp chậm đi những bước nhỏ, dù đã gần đáp số hay chưa. Một phép kiểm tra dựa trên phần dư $\lVert\mathsf{A}\mathbf{x} - \rho\mathbf{x}\rVert$ không phụ thuộc vào tốc độ.
:::

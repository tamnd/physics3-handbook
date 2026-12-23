---
title: Đường thẳng hay đường cong
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/05-gof-model-choice.md
source_hash: "af725a09"
translator: agent
reviewed_by: ""
---

Sợi dây cao su không qua được phép kiểm tra với đường thẳng, nên cách sửa đầu tiên cần thử là một đường cong. Đường cong đơn giản nhất là đường bậc hai, $y = A + Bx + Cx^2$, và với thêm một tham số, nó chỉ có thể khớp tốt hơn. Đó chính là mối nguy: khớp tốt hơn chưa phải là mô hình tốt hơn.

## Độ thay đổi của khi bình phương

Một phép khớp có thêm một tham số có thể đặt tham số ấy bằng không để lặp lại phép khớp cũ, nên cực tiểu $\chi^2$ của nó không bao giờ cao hơn. Với $n$ tham số cho $n$ điểm, đường cong đi qua mọi điểm và $\chi^2 = 0$. Vì vậy, tự một khi bình phương giảm xuống không cho thấy điều gì. Nó có giảm nhiều hơn mức mà sự ngẫu nhiên gây ra không?

Giả sử mô hình đơn giản hơn là đúng. Khi đó độ giảm $\Delta\chi^2$ mà một tham số thêm vào mang lại tuân theo phân bố khi bình phương với một bậc tự do. Giá trị trung bình của nó là 1, và nó chỉ vượt 3,84 trong 5 phần trăm số trường hợp. Với một tham số thêm vào, khi $u(C)$ tính từ các $u(y_i)$ đã nêu, $\Delta\chi^2$ bằng $(C/u(C))^2$, bình phương của tham số mới theo đơn vị độ bất định của chính nó. Vậy phép kiểm tra hỏi xem $C$ có tương thích với không hay không. Với $\Delta\nu$ tham số thêm vào, hãy so $\Delta\chi^2$ với phân bố khi bình phương có $\Delta\nu$ bậc tự do.

::: figure fig:gof-line-quad {fig=f2-10-line-quad width=1 interactive=gof-wrong-model}
Sợi dây cao su mô phỏng của @fig:gof-opening, khớp bằng một đường thẳng và bằng một đường bậc hai. (a) Các chiều dài trừ đi đường thẳng $\qty{200.0}{mm} + (\qty{401.7}{mm/kg})\,m$, tính bằng mm, theo tải $m$, với các thanh $\pm 1$ mm. Đường bậc hai được vẽ thành một đường cong đi qua chúng; đường thẳng là mức không. (b) Các phần dư chuẩn hóa của đường thẳng: một hình vòm, với $\chi^2 = 50{,}2$ cho $\nu = 8$. (c) Các phần dư chuẩn hóa của đường bậc hai: tản trong khoảng $\pm 2$, với $\chi^2 = 11{,}3$ cho $\nu = 7$. Trong hình động, một thanh trượt thêm một độ cong vào định luật thật, từ không đến gấp đôi độ cong của sợi dây cao su, và các phần dư cùng khi bình phương của đường thẳng thay đổi theo.
:::

Với sợi dây cao su, đường thẳng cho $\chi^2 = 50{,}2$ với $\nu = 8$, còn đường bậc hai cho 11,3 với $\nu = 7$ (@fig:gof-line-quad). Vậy $\Delta\chi^2 = 38{,}8$ cho một tham số. Số hạng bậc hai là $C = \qty{-108}{mm/kg^2}$ với $u(C) = \qty{17}{mm/kg^2}$, cách không 6,2 lần $u$ của nó. Sự ngẫu nhiên không làm được như vậy.

Lò xo kể câu chuyện ngược lại. Đường bậc hai của nó hạ $\chi^2$ từ 11,59 xuống 11,35, nên $\Delta\chi^2 = 0{,}24$. Hệ số $C = \qty{-8}{mm/kg^2}$ của nó, với $u(C) = \qty{17}{mm/kg^2}$, tương thích với không. Tham số thêm vào chỉ khớp theo nhiễu, và định luật Hooke vẫn đứng vững.

## Vật lí trước

Những số hạng nào đáng đem ra kiểm tra? Độ thay đổi của khi bình phương là bằng chứng, nhưng vật lí mới chọn ra các ứng viên. Một lò xo thép trong giới hạn đàn hồi được kì vọng tuân theo định luật Hooke, và dữ liệu đồng ý. Một sợi dây cao su thì không được kì vọng như vậy, nên một phép kiểm tra tìm ra độ cong không có gì bất ngờ. Khi dữ liệu đòi một số hạng mà vật lí không giải thích được, hãy tìm lỗi trong thí nghiệm trước khi công bố một định luật mới.

Từ đó có ba thói quen. Thêm từng số hạng một, và chỉ thêm số hạng mà vật lí gợi ý. Dừng lại khi $\Delta\chi^2$ là bình thường đối với các tham số đã thêm. Rồi báo cáo mô hình cùng $\chi^2$, $\nu$ và các tham số theo đơn vị của chúng.

Mô hình không nhất thiết là một đa thức. Sự tắt dần của chiếc ly trong @sec:gof-sound-decay-lab có thể được khớp dưới dạng $a_0 e^{-t/\tau}$ ngay trên biên độ. Khi đó $\tau$ nằm bên trong hàm mũ, hệ phương trình chuẩn không có nghiệm dạng đóng, và một chương trình tìm cực tiểu của $\chi^2$ từng bước một. Cách đọc kết quả vẫn như cũ: $\chi^2$ so với $\nu$, đồ thị phần dư, và $\Delta\chi^2$ cho mỗi tham số thêm vào.

::: check chk:gof-model-choice
1. Một tham số thứ ba hạ $\chi^2$ từ 12,0 xuống 10,5. Số hạng mới có cần không?
2. Vì sao một đa thức bậc $n - 1$ đi qua $n$ điểm không bao giờ kiểm tra được bằng chính khi bình phương của nó?
3. Giá trị khớp $C$ bằng 2,5 lần $u(C)$ của nó. $\Delta\chi^2$ bằng bao nhiêu, và bạn kết luận gì?
:::

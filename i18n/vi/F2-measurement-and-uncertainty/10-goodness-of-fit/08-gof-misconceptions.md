---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/08-gof-misconceptions.md
source_hash: "a6b0d6f4"
translator: agent
reviewed_by: ""
---

Chương trình in ra $\chi^2$ bên cạnh mỗi phép khớp, nên các sai lầm đến từ cách đọc con số đó. Sáu ý tưởng sai thường gặp trong các báo cáo thực hành. Mỗi ý tưởng được nêu ở đây cùng bằng chứng bác bỏ nó, và gộp lại, chúng trả lời phần Dự đoán.

::: misconception mis:gof-reduced-one (Khi bình phương rút gọn gần 1 cho thấy mô hình đúng)
Khi bình phương kiểm tra đồng thời mô hình và các $u$ đã nêu, nên một mô hình sai có thể qua được nếu các $u$ quá lớn. Gán cho mỗi số đọc của sợi dây cao su $u = \qty{2.5}{mm}$ thay vì 1,0 mm, thì đường thẳng của nó có $\chi^2 = 8{,}03$ với $\nu = 8$, khi bình phương rút gọn bằng 1,00. Thế nhưng sợi dây vẫn cong, và các phần dư của nó vẫn chỉ có 3 loạt (@sec:gof-residual-patterns). Một bước nhảy trong dữ liệu cũng có thể qua: bước nhảy của @fig:gof-patterns cho $\chi^2 = 25{,}8$ với $\nu = 18$, xác suất có giá trị lớn hơn là 0,10. Khi bình phương rút gọn gần 1 chỉ nói rằng mô hình và các $u$ không mâu thuẫn với nhau.
:::

::: misconception mis:gof-small-good (Khi bình phương nhỏ luôn là tin tốt)
Một khi bình phương thấp hơn $\nu$ nhiều cũng hiếm như một khi bình phương cao hơn $\nu$ nhiều, và nó có những nguyên nhân riêng. Đây là lời giải cho câu hỏi thứ hai của phần Dự đoán. Khi bình phương rút gọn bằng 0,2 với $\nu = 8$, tức $\chi^2 = 1{,}6$, chỉ có xác suất 0,009 để nhỏ như vậy (@ex:gof-small ở @sec:gof-reading). Nguyên nhân thường gặp là các $u$ lớn gấp khoảng $1/\sqrt{0{,}2} = 2{,}2$ lần giá trị đúng, khiến độ bất định của mọi kết quả quá lớn và mọi phép kiểm tra tính tương thích quá dễ dãi. Những nguyên nhân khác là các số đọc không độc lập, hoặc các số đọc đã bị chỉnh về phía đường thẳng. Hãy tìm ra nguyên nhân trước khi báo cáo phép khớp.
:::

::: misconception mis:gof-plot-optional (Một phép khớp qua được phép kiểm tra khi bình phương thì không cần đồ thị phần dư)
Khi bình phương cộng các bình phương nên quên mất thứ tự của chúng, và một dạng có hệ thống có thể ẩn trong một phép khớp qua được phép kiểm tra. Bước nhảy của @fig:gof-patterns ở @sec:gof-residual-patterns qua với xác suất 0,10, và các phần dư của nó có 8 loạt trong khi kì vọng khoảng 11. Một độ trôi theo thời gian còn ẩn kĩ hơn: các phần dư của @exr:gof-patterns (d) trông ngẫu nhiên theo $x$, với 10 loạt trong khi kì vọng là 11. Vẽ theo thứ tự đọc, cũng các phần dư ấy chỉ tạo thành 2 loạt. Khi bình phương hỏi chỗ lệch có lớn không, còn đồ thị hỏi chỗ lệch có hình dạng gì. Hãy dùng cả hai.
:::

::: misconception mis:gof-more-terms (Mô hình có nhiều tham số hơn là mô hình tốt hơn)
Mỗi tham số thêm vào đều làm giảm $\chi^2$, vì phép khớp có thêm một cách để bám theo nhiễu. Đây là lời giải cho câu hỏi thứ ba của phần Dự đoán. Với lò xo, đường bậc hai hạ $\chi^2$ từ 11,59 xuống 11,35, tức $\Delta\chi^2 = 0{,}24$, và số hạng $C = -8 \pm 17$ mm/kg² của nó bằng không trong phạm vi độ bất định (@sec:gof-model-choice). Một đa thức bậc $n - 1$ đi qua cả $n$ điểm với $\chi^2 = 0$ và $\nu = 0$, nên không bao giờ kiểm tra được. Chỉ giữ một số hạng khi $\Delta\chi^2$ lớn hơn khoảng 4, và khi vật lí cho một lí do để có nó.
:::

::: misconception mis:gof-high-r (Hệ số tương quan gần 1 cho thấy phép khớp tốt)
Hệ số $r$ so độ tản của các điểm quanh đường thẳng tốt nhất với độ trải của các $y_i$. Nó không hề dùng đến các độ bất định, nên không thể kiểm tra một phép khớp. Cảm biến lực của @sec:gof-pontius có $r = 0{,}999994$, gần 1 hơn bất kì đường thẳng nào trong phòng thực hành, thế nhưng đường thẳng của nó có $\chi^2 = 3885$ với $\nu = 38$. Các phần dư tạo thành một hình vòm cao tới 20 lần $s_\mathrm{pe}$, và cần đến đường bậc hai. Chương 9 đã gặp cùng cái bẫy này ở con lắc, với $r = 0{,}9948$ (@mis:lsq-high-r). Hãy đánh giá một phép khớp bằng $\chi^2$ và đồ thị phần dư của nó.
:::

::: misconception mis:gof-drop-point (Một điểm nằm xa đường thẳng thì nên bỏ đi)
Một điểm nằm xa đường thẳng có thể là số đọc chứa nhiều thông tin nhất của cả bộ, hoặc là một nhầm lẫn; tự phép khớp không phân biệt được. Điểm lạc của @fig:gof-patterns nằm trên đường thẳng 5,2 lần $u$ của nó. Bỏ điểm này đi sẽ hạ $\chi^2$ từ 45,3 với $\nu = 18$ xuống 15,9 với $\nu = 17$, và dời hệ số góc từ 0,803 sang 0,744, tức 0,76 lần $u$ của nó (@sec:gof-residual-patterns). Chỉ bỏ một điểm khi có lí do không đến từ phép khớp, chẳng hạn một ghi chú trong sổ thực hành. Khi đó hãy báo cáo cả hai phép khớp và lí do. Nếu không có lí do như vậy, hãy đo lại điểm đó.
:::

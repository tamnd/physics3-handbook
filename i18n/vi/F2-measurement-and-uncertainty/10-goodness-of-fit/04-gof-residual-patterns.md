---
title: Các dạng của phần dư
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/04-gof-residual-patterns.md
source_hash: "2e2b3d27"
translator: agent
reviewed_by: ""
---

Khi bình phương cho biết các điểm lệch khỏi phép khớp bao nhiêu, nhưng không cho biết lệch ở đâu hay lệch thế nào. Để biết điều đó, bạn vẽ các phần dư chuẩn hóa $z_i$ theo $x$, như trong @sec:lsq-residuals. **Đồ thị phần dư** này là nửa thứ hai của mọi phép kiểm tra một phép khớp. Một phép khớp đúng để lại một dải nhiễu quanh số không, với khoảng hai điểm trên ba nằm trong $\pm 1$ và ít điểm vượt quá $\pm 2$. Mỗi kiểu sai để lại dấu vết riêng của nó trên dải đó.

## Bốn dạng

@fig:gof-patterns cho thấy bốn bộ mô phỏng gồm hai mươi điểm, mỗi bộ được khớp với một đường thẳng với $u = 1$ đã nêu, và mỗi bộ ẩn một lỗi.

::: figure fig:gof-patterns {fig=f2-10-patterns width=1}
Bốn đồ thị phần dư của các phép khớp đường thẳng mô phỏng, mỗi đồ thị có hai mươi điểm và $u = 1$ đã nêu, vẽ thành các phần dư chuẩn hóa $z_i$ theo $x$ từ 0,5 đến 10. Một dải xám chạy từ $-1$ đến $+1$. (a) Đường cong: định luật thật bị uốn, và các phần dư tạo thành một hình vòm, thấp ở hai đầu và cao ở giữa; $\chi^2 = 61{,}6$ với $\nu = 18$. (b) Hình phễu: độ tản thật tăng theo $x$, và các phần dư loe ra từ trong khoảng $\pm 0{,}6$ với $x$ đến 3,5 tới vượt quá $\pm 2$ ở bên phải; $\chi^2 = 42{,}0$. (c) Bậc nhảy: các điểm sau $x = 6$ nằm cao hơn 4 đơn vị, và các phần dư nhảy tại $x = 6$; $\chi^2 = 25{,}8$. (d) Điểm lẻ loi: một số đọc tại $x = 7{,}0$ nằm trên đường thẳng 5,2 đơn vị, và các điểm khác tản bình thường; $\chi^2 = 45{,}3$.
:::

*Đường cong* (hình a) nghĩa là mô hình sai. Các điểm tuân theo một định luật bị uốn, và đường thẳng cắt ngang chỗ uốn. Dấu của các phần dư đến thành những loạt dài: âm, rồi dương, rồi âm. Hãy thử một đường cong mà vật lí gợi ý, như @sec:gof-model-choice làm, hoặc một cách chọn trục mới, như trong @sec:lsq-linear-laws.

*Hình phễu* (hình b) nghĩa là các độ bất định sai theo một cách phụ thuộc vào $x$. Độ tản tăng trong khi $u$ đã nêu giữ nguyên, nên các trọng số cũng sai: chúng cho các điểm nhiều nhiễu quá nhiều tiếng nói. Hãy tìm xem $u(y_i)$ thay đổi theo $x$ ra sao, thường là từ các số đọc lặp lại tại một vài giá trị, rồi khớp lại với các trọng số mới.

*Bậc nhảy* (hình c) nghĩa là có điều gì đó đã thay đổi trong lúc đo. Một đồng hồ đo đã chuyển thang đo, một cái kẹp bị trượt, hoặc một học sinh khác vào thay. Khi bình phương có phát hiện ra không? Ở đây $\chi^2 = 25{,}8$ với $\nu = 18$ có xác suất 0,10, nên riêng khi bình phương sẽ cho phép khớp qua. Đồ thị cho thấy bước nhảy ngay lập tức. Hãy vẽ cả các phần dư theo thứ tự của các số đọc, vì một thay đổi theo thời gian có thể không trùng với $x$.

*Điểm lẻ loi* (hình d) nghĩa là có một số đọc không thuộc về các số đọc khác, hoặc một sai số lớn hiếm gặp. Một chữ số đọc nhầm hoặc một đơn vị sai có thể gây ra điều đó. Bỏ điểm này đi, $\chi^2$ giảm từ 45,3 xuống 15,9 với $\nu = 17$, nhưng mức giảm đó không cho bạn quyền bỏ nó. Như trong @sec:cmb-consistency, chỉ bỏ một điểm vì một nguyên nhân bạn có thể nêu tên mà không cần đến giá trị của nó, chẳng hạn một ghi chú trong sổ thí nghiệm. Nếu không, hãy báo cáo phép khớp cả khi có và khi không có điểm đó.

## Một loạt dấu

Một đường cong hiện ra thành những loạt dài, tức là những đoạn phần dư cùng một dấu. Nếu phép khớp đúng, các dấu giống như những lần tung đồng xu, và các loạt ngắn. Bạn nên chờ đợi bao nhiêu loạt? Với $n_+$ phần dư dương và $n_-$ phần dư âm theo thứ tự ngẫu nhiên, số loạt kì vọng là
$$ \langle R \rangle = 1 + \frac{2 n_+ n_-}{n_+ + n_-} . $$ {#eq:gof-runs}
Số loạt ít hơn hẳn con số này gợi ý một đường cong hay một sự trôi, còn số loạt nhiều hơn hẳn gợi ý một dạng xen kẽ, chẳng hạn một sai số tuần hoàn.

::: figure fig:gof-runs {fig=f2-10-runs width=1}
Dấu của các phần dư của hai bộ mô phỏng của @fig:gof-opening, vẽ thành một hàng mười dấu cộng và dấu trừ theo tải. (a) Lò xo: $- + + + - - + + + -$, 5 loạt, với 6 dấu cộng và 4 dấu trừ; phần dư thứ chín là $+0{,}003$, gần số không đến mức dấu của nó được vẽ nhỏ. (b) Dây cao su: $- + + + + + + + - -$, 3 loạt, với 7 dấu cộng và 3 dấu trừ. Mỗi loạt được bao bởi một khung.
:::

Dây cao su có 3 loạt dấu (@fig:gof-runs), với 7 dấu cộng và 3 dấu trừ. Số kì vọng là $1 + 2 \times 7 \times 3/10 = 5{,}2$. Xác suất có 3 loạt hoặc ít hơn, tính trên mọi thứ tự của mười dấu, là 0,083. Vậy riêng phép kiểm tra loạt sẽ không bác bỏ dây cao su, nhưng khi bình phương 50,2 của nó thì có. Phép kiểm tra loạt yếu với mười điểm, nhưng trở nên mạnh với nhiều điểm: @sec:gof-pontius gặp 5 loạt ở chỗ lẽ ra có 20. Nó cũng chỉ dùng các dấu, nên vẫn dùng được cả khi các $u(y_i)$ chưa biết.

::: check chk:gof-residual-patterns
1. Các phần dư của một phép khớp loe rộng ra khi $x$ tăng. Điều gì sai, và bạn sẽ làm gì?
2. Mười phần dư có các dấu $+ + - - + + - - + +$. Đếm số loạt, và so sánh với @eq:gof-runs.
3. Một phép khớp có khi bình phương bình thường, nhưng các phần dư nhảy ở giữa chừng. Bạn có nên tin phép khớp không?
:::

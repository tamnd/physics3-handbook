---
title: Phần dư
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/05-lsq-residuals.md
source_hash: "85432656"
translator: agent
reviewed_by: ""
---

Bình phương tối thiểu vẫn trả về một đường thẳng ngay cả khi các điểm nằm trên một đường cong. Vậy làm sao biết đường thẳng là mô hình đúng? Hãy vẽ các phần dư, chúng sẽ cho bạn biết.

## Đồ thị phần dư

Vẽ mỗi phần dư theo $x$, tính theo đơn vị độ bất định chuẩn của nó, tức $d_i/u(y_i)$. Khi cả mô hình lẫn các $u(y_i)$ đều đúng, các số này tản quanh không mà không theo dạng nào. Khi đó khoảng hai phần ba số nằm giữa $-1$ và $+1$, và rất ít số vượt quá $\pm 2$. @fig:lsq-residual-plots cho thấy một đồ thị như vậy và hai đồ thị không đạt.

::: figure fig:lsq-residual-plots {fig=f2-09-residual-plots width=1}
Ba đồ thị phần dư của sáu điểm mô phỏng của con lắc, mỗi đồ thị tính theo đơn vị độ bất định chuẩn của các điểm. Một dải xám chạy từ $-1$ đến $+1$. (a) $T^2$ theo $L$ với đường thẳng tự do: các phần dư tản trong dải. (b) $T$ theo $L$ với một đường thẳng. Các phần dư tạo thành một hình vòm, $-36$ và $-27$ ở hai đầu và lên tới $+27$ ở giữa. (c) $T^2$ theo $L$ với đường thẳng buộc đi qua gốc tọa độ: các phần dư giảm đều từ $+40$ xuống $-20$.
:::

Mỗi kiểu thất bại có hình dạng riêng:

- Một hình vòm hay một hình sóng cho biết định luật không phải là đường thẳng theo các biến này. Hình (b) khớp đường thẳng cho $T$ theo $L$, nhưng $T$ tăng như $\sqrt{L + c}$.
- Một xu hướng đều cho biết thiếu một tham số, hoặc một tham số bị cố định ở giá trị sai, như ở hình (c).
- Một hình phễu, với các phần dư lớn dần theo $x$, cho biết các $u(y_i)$ sai theo tỉ lệ.
- Một điểm nằm xa hẳn bên ngoài cho biết điểm đó chứa một nhầm lẫn, hoặc mô hình hỏng ở đó. Hãy tìm nguyên nhân trước khi làm bất cứ điều gì khác.

Hình (b) còn chứa bài học thứ hai. Hệ số tương quan của $T$ và $L$ là 0,9948, gần bằng 1, vậy mà các phần dư lên tới 36 lần độ bất định của chúng. Hệ số tương quan cao chỉ nói $y$ tăng theo $x$, không nói $y$ tăng dọc một đường thẳng. Chương 10 biến độ lớn của các phần dư thành một phép kiểm tra, phép kiểm tra khi bình phương.

## Khi $x$ cũng có độ bất định

Phép khớp đặt toàn bộ sai số lên $y$, đó là điều kiện thứ nhất của @sec:lsq-weighted. Thế nhưng thước dây đọc mỗi chiều dài của con lắc với $u(L) = \qty{0.5}{mm}$. Một sai số $\delta x$ dời điểm dọc theo đường thẳng, nên nó tác động như một sai số $B\,\delta x$ ở $y$ (@fig:lsq-both-errors). Khi hai sai số độc lập, chúng cộng theo bình phương, và phương sai hiệu dụng là
$$ u_\mathrm{eff}^2(y_i) = u^2(y_i) + B^2 u^2(x_i) . $$ {#eq:lsq-effective-variance}
Hãy khớp với các trọng số $1/u_\mathrm{eff}^2$. Hệ số góc có mặt trong các trọng số, nên bắt đầu từ phép khớp bỏ qua $u(x)$, tính các trọng số, khớp lại, và lặp cho đến khi hệ số góc ổn định. Hai hoặc ba vòng là đủ khi $B\,u(x)$ nhỏ. Orear mô tả phương pháp này năm 1982 [@orear1982].

::: figure fig:lsq-both-errors {fig=f2-09-both-errors width=0.7}
Một điểm có thanh sai số theo cả hai hướng, gần một đường thẳng có hệ số góc $B$; các thanh được vẽ lớn hơn nhiều so với thanh của con lắc. Thanh ngang $u(x)$, mang dọc theo đường thẳng, phủ một chiều cao thẳng đứng $B\,u(x)$, được ghi bên cạnh. Thanh đứng $u(y)$ và chiều cao $B\,u(x)$ là hai cạnh góc vuông của một tam giác vuông, và cạnh huyền của nó là độ bất định hiệu dụng $u_\mathrm{eff}$.
:::

Với con lắc, $B\,u(L) = 4{,}022 \times 0{,}0005 = \qty{0.00201}{s^2}$. Lượng này làm sáu độ bất định tăng từ 1,9 đến 7,4 phần trăm, nhiều nhất ở chiều dài ngắn nhất, nơi $u(T^2)$ nhỏ nhất. Hệ số góc dời từ 4,02241 sang 4,02217 s²/m, và $g$ từ 9,8146 sang 9,8152 m/s², bằng một phần ba mươi độ bất định của nó. Điều kiện của @sec:lsq-weighted được thỏa mãn khá tốt, nhưng chỉ phép kiểm tra mới cho biết được điều đó. Từ đây trở đi, con lắc dùng các trọng số $1/u_\mathrm{eff}^2$.

## Đường thẳng đi qua gốc tọa độ

Có những định luật không có tung độ gốc: độ giãn của lò xo khi không treo vật, hay điện áp trên điện trở khi không có dòng điện. Với chúng, mô hình là $y = Bx$. Cực tiểu hóa $\sum w_i (y_i - B x_i)^2$ cho
$$ B = \frac{\sum_i w_i x_i y_i}{\sum_i w_i x_i^2} , \qquad u(B) = \left( \sum_i w_i x_i^2 \right)^{-1/2} . $$ {#eq:lsq-origin}
Chỉ buộc đường thẳng đi qua gốc tọa độ khi vật lí làm tung độ gốc bằng không và dụng cụ không có độ lệch điểm không. Ngay cả khi đó, hãy khớp đường thẳng tự do trước và kiểm tra xem $A$ có tương thích với không hay không.

::: example ex:lsq-origin (Con lắc bị buộc đi qua gốc tọa độ)
Khớp $T^2 = BL$ cho sáu điểm của con lắc, với các trọng số $1/u_\mathrm{eff}^2$. So sánh $g$ với phép khớp tự do.

*Ước lượng.* Đường thẳng tự do cắt $L = 0$ tại $A = 0{,}33$ s². Một đường thẳng đi qua gốc phải dốc hơn để với tới các điểm, cỡ $A/\bar{L} \approx 0{,}33/0{,}8 \approx 0{,}4$ s²/m.

*Giải.* Theo @eq:lsq-origin, $B_0 = \qty{4.36095}{s^2/m}$ với $u(B_0) = \qty{0.00356}{s^2/m}$. Khi đó $g_0 = 4\pi^2/B_0 = \qty{9.0527}{m/s^2}$ với $u = \qty{0.0074}{m/s^2}$. Phép khớp tự do cho $g = \qty{9.8152}{m/s^2}$ với $u = \qty{0.0184}{m/s^2}$.

*Kiểm tra.* Các phần dư của đường thẳng bị buộc, theo đơn vị $u_\mathrm{eff}$, là $+40{,}4$, $+19{,}8$, $+9{,}6$, $-2{,}5$, $-9{,}3$ và $-20{,}1$. Tổng bình phương có trọng số của chúng là 2608 với 5 bậc tự do, so với 1,58 với 4 bậc tự do của đường thẳng tự do.

*Ý nghĩa.* Phép khớp bị buộc nằm cách phép khớp tự do hơn 41 độ bất định chuẩn, vậy mà lại cho một $u$ nhỏ hơn. Mô hình sai. Khối tâm của điện thoại nằm dưới đỉnh túi 8 cm, nên tung độ gốc khác không. Một $u$ nhỏ hơn đến từ một mô hình sai là độ chính xác giả.
:::

::: check chk:lsq-residuals
1. Các phần dư của một phép khớp, theo đơn vị $u$ của chúng, là $+0{,}5$, $-1{,}2$, $-0{,}3$, $+0{,}4$, $+0{,}9$ và $-0{,}6$. Chúng có cho thấy vấn đề gì không?
2. Một đường thẳng có hệ số góc $B = \qty{3}{V/A}$, và các điểm có $u(x) = \qty{0.01}{A}$ và $u(y) = \qty{0.04}{V}$. Tìm $u_\mathrm{eff}$. Điều kiện thứ nhất của @sec:lsq-weighted có được thỏa mãn không?
3. Vì sao phép khớp bị buộc của @ex:lsq-origin có $u(g)$ nhỏ hơn phép khớp tự do?
:::

---
title: Trung bình có trọng số
source: content/F2-measurement-and-uncertainty/08-combining-measurements/02-cmb-weighted-mean.md
source_hash: "922d852a"
translator: agent
reviewed_by: ""
---

Trên bàn có ba giá trị của $g$. Con lắc điện thoại cho $\qty{9.8085}{m/s^2}$ với $u = \qty{0.0193}{m/s^2}$. Một bạn cùng lớp đo thời gian dao động của một quả cầu thép treo trên sợi dây dài 2 m và được $\qty{9.8160}{m/s^2}$ với $u = \qty{0.0108}{m/s^2}$. Một chiếc điện thoại thứ hai nằm phẳng trên bàn, đọc cảm biến gia tốc của nó và cho $\qty{9.7790}{m/s^2}$ với $u = \qty{0.0350}{m/s^2}$. Hai giá trị sau là mô phỏng. Ba kết quả không dùng chung dụng cụ nào, nên sai số của chúng độc lập. Trung bình cộng của chúng là 9,8012 m/s². Nhưng điện thoại nằm yên là kết quả kém nhất trong ba, vậy mà trong trung bình cộng nó có tiếng nói ngang với kết quả tốt nhất. Có những kết quả đáng được nói nhiều hơn. Nhiều hơn bao nhiêu?

## Trọng số tốt nhất cho hai kết quả

Bắt đầu với hai kết quả $x_1$ và $x_2$ của cùng một đại lượng đo, và kết hợp chúng thành
$$ \bar{x} = a\,x_1 + (1 - a)\,x_2 , $$
với $a$ là một số cố định. Hai trọng số cộng lại bằng 1, nên nếu cả hai kết quả đều có tâm ở giá trị thực thì $\bar{x}$ cũng vậy. Giá trị $a$ nào cho độ bất định nhỏ nhất? Với các kết quả độc lập, định luật lan truyền cho
$$ u^2(\bar{x}) = a^2 u^2(x_1) + (1 - a)^2 u^2(x_2) . $$
Đây là một parabol theo $a$ (@fig:cmb-variance-weight). Hệ số góc $2a\,u^2(x_1) - 2(1 - a)\,u^2(x_2)$ của nó bằng không tại
$$ a = \frac{u^2(x_2)}{u^2(x_1) + u^2(x_2)} = \frac{1/u^2(x_1)}{1/u^2(x_1) + 1/u^2(x_2)} . $$
Vậy mỗi kết quả có phần tỉ lệ với $1/u^2$. Kết quả có độ bất định bằng một nửa nhận trọng số gấp bốn lần. Với con lắc điện thoại và con lắc của bạn cùng lớp, $a = 0{,}238$: con lắc tốt hơn nắm 76 phần trăm tiếng nói. Khi đó kết quả kết hợp có $u = \qty{0.00942}{m/s^2}$, nhỏ hơn độ bất định của từng đầu vào.

::: figure fig:cmb-variance-weight {fig=f2-08-variance-weight width=0.9}
Độ bất định chuẩn của $a\,x_1 + (1 - a)\,x_2$ theo trọng số $a$ của con lắc điện thoại, với con lắc điện thoại, $u = \qty{0.0193}{m/s^2}$, và con lắc của bạn cùng lớp (mô phỏng), $u = \qty{0.0108}{m/s^2}$. Tại $a = 0$ đường cong cho giá trị của bạn cùng lớp, và tại $a = 1$ cho giá trị của điện thoại. Cực tiểu của nó, 0,00942 m/s², nằm tại $a = 0{,}238$ và được đánh dấu bằng một chấm. Trung bình cộng, $a = 0{,}5$, cho 0,0111 m/s², kém hơn riêng kết quả của bạn cùng lớp.
:::

## Nhiều kết quả

Lập luận ấy cũng đúng với $n$ kết quả độc lập. Cho mỗi kết quả trọng số
$$ w_i = \frac{1}{u^2(x_i)} . $$ {#eq:cmb-weights}
Khi đó **trung bình có trọng số** là
$$ \bar{x}_\mathrm{w} = \frac{\sum_{i=1}^{n} w_i x_i}{\sum_{i=1}^{n} w_i} , $$ {#eq:cmb-wmean}
và độ bất định chuẩn của nó là
$$ u(\bar{x}_\mathrm{w}) = \Bigl( \sum_{i=1}^{n} w_i \Bigr)^{-1/2} . $$ {#eq:cmb-u-wmean}
Vì sao lại là các công thức này? Viết một tổ hợp bất kì dưới dạng $\sum_i a_i x_i$ với $\sum_i a_i = 1$. Phương sai của nó là $\sum_i a_i^2 u^2(x_i)$. Giữ tổng các $a_i$ bằng 1, phương sai này nhỏ nhất khi mọi $a_i u^2(x_i)$ bằng cùng một số. Vậy $a_i$ tỉ lệ với $w_i$ (@exr:cmb-weights-derive). Khi đó phương sai là $\sum_i (w_i/W)^2/w_i = 1/W$, với $W = \sum_i w_i$, chính là @eq:cmb-u-wmean.

Còn một cách nhìn thứ hai. Trung bình cộng làm cực tiểu tổng bình phương các độ lệch (@eq:rep-squares). Trung bình có trọng số làm cực tiểu tổng có trọng số $\sum_i w_i (x_i - c)^2$, trong đó độ lệch của kết quả tốt hơn được tính nặng hơn. Khi các độ bất định bằng nhau, cả hai đều trở thành trung bình cộng. Chương 9 khớp một đường thẳng theo cùng quy tắc này.

@fig:cmb-balance cho một hình ảnh. Đặt một khối lượng $w_i$ tại vị trí $x_i$ trên một thanh nhẹ. Thanh cân bằng tại $\bar{x}_\mathrm{w}$, khối tâm của các khối lượng.

::: figure fig:cmb-balance {fig=f2-08-balance width=0.9}
Trung bình có trọng số như một chiếc cân đòn. Một thanh nhẹ được chia vạch theo m/s² từ 9,76 đến 9,83. Ba khối đặt trên thanh tại ba giá trị của $g$, mỗi khối có diện tích tỉ lệ với trọng số của nó. Điện thoại nằm yên, tại 9,7790 (mô phỏng), chiếm 6,8 phần trăm tổng trọng số. Con lắc điện thoại, tại 9,8085, chiếm 22,2 phần trăm, và con lắc của bạn cùng lớp, tại 9,8160 (mô phỏng), chiếm 71,0 phần trăm. Điểm tựa dưới thanh nằm tại trung bình có trọng số, 9,8118. Một tam giác rỗng đánh dấu trung bình cộng, 9,8012.
:::

::: example ex:cmb-three (Trung bình có trọng số của ba giá trị của g)
Tìm trung bình có trọng số của ba giá trị của $g$ và độ bất định chuẩn của nó. Dùng độ bất định chưa làm tròn của con lắc điện thoại, $\qty{0.019300867}{m/s^2}$, và giá trị $\qty{9.808494}{m/s^2}$ của nó.

*Ước lượng.* Con lắc của bạn cùng lớp có độ bất định nhỏ nhất, nên trung bình có trọng số sẽ nằm gần 9,816 m/s², thấp hơn một chút. Độ bất định của nó sẽ nhỏ hơn 0,0108 m/s² một chút.

*Giải.* Các trọng số tính theo $\mathrm{s^4/m^2}$ là $1/0{,}019300867^2 = 2684{,}3946$, $1/0{,}0108^2 = 8573{,}3882$ và $1/0{,}0350^2 = 816{,}3265$. Tổng của chúng là $W = 12074{,}1093$. Tổng có trọng số là $2684{,}3946 \times 9{,}808494 + 8573{,}3882 \times 9{,}8160 + 816{,}3265 \times 9{,}7790 = 118469{,}104$, tính theo $\mathrm{s^2/m}$. Vậy
$$ \bar{g}_\mathrm{w} = \frac{118469.104}{12074.1093}\ \mathrm{m/s^2} = \qty{9.81183}{m/s^2} , \qquad u(\bar{g}_\mathrm{w}) = \frac{1}{\sqrt{12074.1093}}\ \mathrm{m/s^2} = \qty{0.009101}{m/s^2} . $$
Ba kết quả mang 22,2, 71,0 và 6,8 phần trăm trọng số.

*Kiểm tra.* Trung bình nằm giữa các giá trị và gần giá trị tốt nhất, còn $u$ nhỏ hơn độ bất định nhỏ nhất của các đầu vào. Các trọng số chỉ cần ít chữ số: làm tròn thành 2700, 8600 và 820, chúng cho 9,81182 m/s². Các giá trị thì cần đủ chữ số, vì chính hiệu giữa chúng quyết định kết quả.

*Ý nghĩa.* Kết quả là $g = \qty{9.8118}{m/s^2}$ với độ bất định chuẩn $\qty{0.0091}{m/s^2}$. Trung bình cộng, 9,8012 m/s², thấp hơn hơn một $u$. @fig:cmb-three-means vẽ cả hai.
:::

::: figure fig:cmb-three-means {fig=f2-08-three-means width=1 interactive=weighted-mean}
Ba giá trị của $g$ với các thanh dài bằng một độ bất định chuẩn, tính bằng m/s²: con lắc điện thoại, 9,8085; con lắc của bạn cùng lớp, 9,8160 (mô phỏng); và điện thoại nằm yên, 9,7790 (mô phỏng). Dải tô màu là trung bình có trọng số, 9,8118, với $\pm u = \pm 0{,}0091$. Đường nét đứt là trung bình cộng, 9,8012. Trong hình trực tuyến, bạn kéo từng giá trị và độ bất định của nó; trung bình có trọng số, $u$ của nó và khi bình phương của @sec:cmb-consistency thay đổi theo.
:::

## Các điều kiện

Trung bình có trọng số là cách kết hợp tốt nhất chỉ khi ba điều kiện được thỏa mãn.

- *Các kết quả độc lập.* Nếu hai kết quả có chung một sai số, các trọng số thay đổi và $u(\bar{x}_\mathrm{w})$ cũng vậy. @sec:cmb-correlated cho quy tắc.
- *Chúng đo cùng một đại lượng đo và tương thích với nhau.* Nếu một kết quả có sai số mà bảng tổng hợp của nó bỏ sót, trung bình thừa hưởng sai số đó, nhân với $w_i/W$. @sec:cmb-consistency kiểm tra điều này.
- *Các độ bất định đúng.* Các trọng số lấy từ chúng. Một kết quả nhận $u$ quá nhỏ sẽ chiếm quá nhiều tiếng nói, và khi đó @eq:cmb-u-wmean hứa hẹn quá nhiều.

Điểm cuối cùng đáng xem lại. @eq:cmb-u-wmean chỉ dùng các độ bất định đã công bố. Nó không xét các giá trị cách nhau bao xa. Ba kết quả khớp nhau tới 0,001 m/s² và ba kết quả tản ra trên 0,2 m/s² cho cùng một $u(\bar{x}_\mathrm{w})$, nếu các $u$ đã công bố giống nhau. Vậy công thức không thể cho bạn biết có nên tin nó hay không. Độ tản thì có thể, và mục sau đọc độ tản đó.

::: check chk:cmb-weighted-mean
1. Hai kết quả độc lập là 10,0 với $u = 1$ và 12,0 với $u = 2$. Tìm trung bình có trọng số của chúng và $u$ của nó.
2. Một kết quả có độ bất định chuẩn gấp ba lần một kết quả khác. Nó nhận trọng số bằng bao nhiêu so với kết quả kia?
3. Bốn kết quả độc lập có cùng $u$. Chứng minh rằng trung bình có trọng số là trung bình cộng, và tìm $u$ của nó.
:::

---
title: Độ bất định mở rộng và độ phủ
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/01-rpt-expanded.md
source_hash: "bf8bed31"
translator: agent
reviewed_by: ""
---

Một bảng ngân sách kết thúc với một độ bất định chuẩn tổng hợp $u_\mathrm{c}$ (@sec:bdg-combining). Định luật lan truyền cho một độ lệch chuẩn, không phải một khoảng cùng với một xác suất (@sec:prp-law). Thế nhưng người dùng một kết quả thường hỏi về một khoảng. Một kĩ sư kiểm tra một chi tiết so với một dung sai, và một người phản biện hỏi hai phòng thí nghiệm có khớp nhau không. Mỗi người muốn một khoảng chứa giá trị với một xác suất đã nêu.

## Độ bất định mở rộng

GUM lập khoảng đó bằng cách kéo giãn $u_\mathrm{c}$ theo một hệ số:
$$ U = k\, u_\mathrm{c}(y) , \qquad y - U \le Y \le y + U . $$ {#eq:rpt-expanded}
Ở đây $y$ là ước lượng và $Y$ là đại lượng đo. VIM gọi $U$ là độ bất định mở rộng, tích của một độ bất định chuẩn tổng hợp với một hệ số lớn hơn một [@jcgm2012vim]. TCVN 6165:2009 gọi nó là *độ không đảm bảo đo mở rộng*. Hệ số $k$ đó là **hệ số phủ**. Khoảng từ $y - U$ đến $y + U$ là một khoảng phủ (@sec:mcp-coverage), và xác suất để nó chứa giá trị là xác suất phủ $p$ của nó. Một báo cáo cho $U$, $k$ và $p$ cùng nhau, vì $U$ không có nghĩa gì nếu thiếu hai đại lượng kia [@jcgm2008gum].

Mối liên hệ giữa $k$ và $p$ đến từ phân bố của đầu ra. Với một đầu ra chuẩn, $p = \operatorname{erf}(k/\sqrt{2})$, quy tắc đứng sau @eq:dis-gaussian-fractions. Vậy $k = 1$, 2 và 3 cho 68,27; 95,45 và 99,73 phần trăm. Một xác suất phủ đúng 95 phần trăm cần $k = 1{,}960$, và 99 phần trăm cần $k = 2{,}576$. Phần lớn các phòng thí nghiệm và giấy chứng nhận dùng $k = 2$ và nói "khoảng 95 phần trăm".

## Khi nào k = 2 nghĩa là 95 phần trăm

Thói quen đó dựa trên hai điều kiện. Thứ nhất, đầu ra phải gần với phân bố chuẩn. Định lí giới hạn trung tâm làm cho điều đó đúng khi nhiều đầu vào cỡ tương đương kết hợp với nhau, dù hình dạng riêng của chúng ra sao (@sec:dis-clt). Điều đó không còn đúng khi một đầu vào có hình dạng khác chiếm ưu thế trong bảng ngân sách. Thứ hai, $u_\mathrm{c}$ phải được biết rõ, nghĩa là có nhiều bậc tự do. @sec:rpt-dof bàn về điều kiện thứ hai, và phần còn lại của mục này bàn về điều kiện thứ nhất.

Giả sử một đầu vào chữ nhật chiếm ưu thế, nên đầu ra gần như có dạng chữ nhật. Nửa độ rộng của nó là $\sqrt{3}\,u$ (@sec:ins-rectangular), nên $\pm k u$ chứa phần $k/\sqrt{3}$ khi $k \le \sqrt{3}$. Khi đó $\pm 2u$ chứa toàn bộ phân bố, và 95 phần trăm chỉ cần $k = 0{,}95\sqrt{3} = 1{,}645$. Hai phân bố chữ nhật bằng nhau cộng lại thành một phân bố tam giác. Với nó, 95 phần trăm cần $k = 1{,}902$, và $\pm 2u$ chứa 96,6 phần trăm. Một phân bố $t$ Student với bốn bậc tự do có đuôi nặng hơn. Nó cần $k = 2{,}776$, và $\pm 2u$ chỉ chứa 88,4 phần trăm. @fig:rpt-shapes vẽ $p$ theo $k$ cho bốn hình dạng. Một đầu ra phẳng cần $k$ nhỏ hơn phân bố chuẩn, còn một đầu ra đuôi nặng cần $k$ lớn hơn.

::: figure fig:rpt-shapes {fig=f2-13-shapes width=1}
Xác suất phủ $p$ của khoảng $\pm k u$ theo hệ số phủ $k$, cho bốn phân bố có cùng độ lệch chuẩn $u$. Phân bố chữ nhật tăng theo một đường thẳng và đạt 1 tại $k = 1{,}73$. Phân bố tam giác đạt 1 tại $k = 2{,}45$. Đường cong chuẩn đi qua 0,9545 tại $k = 2$, còn phân bố $t$ Student với bốn bậc tự do nằm thấp nhất, ở 0,884 khi $k = 2$. Một đường ngang nét đứt đánh dấu $p = 0{,}95$ và một đường đứng nét đứt đánh dấu $k = 2$.
:::

Vậy một giá trị $p$ được nêu là một khẳng định về hình dạng của đầu ra. Khi hình dạng còn đáng ngờ, phương pháp Monte Carlo của Chương 11 tìm khoảng mà không cần $k$ nào. Hãy báo cáo khoảng đó cùng tên và xác suất của nó, như khoảng phủ 95 phần trăm đối xứng theo xác suất, hoặc khoảng ngắn nhất (@sec:mcp-coverage).

::: example ex:rpt-pendulum (Cột mốc với một độ bất định mở rộng)
Chương 7 cho con lắc của Chương 5 ước lượng $g = \qty{9.808494}{m/s^2}$, với $u_\mathrm{c} = \qty{0.019301}{m/s^2}$ khi tính cả hiệp phương sai của hai chiều dài (@sec:cov-matrix). Hãy lập độ bất định mở rộng với $k = 2$, và đánh giá xem khoảng có chứa khoảng 95 phần trăm không.

*Mở rộng.* $U = 2 \times 0{,}019301\ \mathrm{m/s^2} = \qty{0.038602}{m/s^2}$. Khoảng chạy từ $9{,}769892$ đến $\qty{9.847096}{m/s^2}$.

*Kiểm tra hình dạng.* Đầu vào lớn nhất, chiều dài $d$, chiếm 67 phần trăm phương sai trong Chương 5 (@sec:bdg-pendulum-lab). Phần lớn của nó đến từ phân bố chữ nhật $\pm 2$ mm của điểm cân bằng. Vậy đầu ra là một dạng chuẩn trộn với một dạng phẳng, và phẳng hơn phân bố chuẩn. Mô phỏng của @sec:mcp-milestone-lab đã thấy điều này. Khoảng 95 phần trăm của nó chạy từ 9,7716 đến $\qty{9.8455}{m/s^2}$, còn khoảng $\pm 1{,}960\,u_\mathrm{c}$ của định luật chạy từ 9,7707 đến $\qty{9.8463}{m/s^2}$.

*Ý nghĩa.* Khoảng mô phỏng rộng khoảng $\pm 1{,}91\,u_\mathrm{c}$, nên $\pm 2u_\mathrm{c}$ chứa hơn 95 phần trăm một chút. Sự khác biệt chỉ hiện ở chữ số thứ ba của $U$. Vậy kết quả có thể viết là $g = (9{,}808 \pm 0{,}039)\ \mathrm{m/s^2}$ với $k = 2$ và xác suất phủ khoảng 95 phần trăm.
:::

## Phát biểu của một kết quả

GUM đòi hỏi một phát biểu không để người đọc phải đoán điều gì [@jcgm2008gum]. Với cột mốc, phát biểu đó như sau. "$g = (9{,}808 \pm 0{,}039)\ \mathrm{m/s^2}$, trong đó số sau $\pm$ là độ bất định mở rộng $U = k u_\mathrm{c}$. Nó dựa trên $u_\mathrm{c} = \qty{0.019}{m/s^2}$ và $k = 2$. Khoảng được ước tính có xác suất phủ khoảng 95 phần trăm." Một dạng ngắn hơn giữ nguyên các dữ kiện: $g = (9{,}808 \pm 0{,}039)\ \mathrm{m/s^2}$, $k = 2$, $p \approx 95$ phần trăm.

Dấu $\pm$ thuộc về độ bất định mở rộng. GUM khuyên không dùng nó cho một độ bất định chuẩn, vì người đọc hiểu $\pm$ là một khoảng có xác suất cao. Chương 1 đã hứa chỉ ra rắc rối của câu "sai số là $\pm 3$ g" (@sec:msr-error-uncertainty). 3 g đó có thể là một độ bất định chuẩn, một độ bất định mở rộng với $k = 2$, hay một giới hạn sai số. Nó cũng có thể là một sai số xác suất, như trong các bài báo cũ của Chương 12. Các cách hiểu đó chứa giá trị với khoảng 68, 95, 100 và 50 phần trăm. Một câu cho phép bốn nghĩa, và chỉ người viết biết mình muốn nói nghĩa nào.

::: check chk:rpt-expanded
1. Một giấy chứng nhận hiệu chuẩn cho $U = \qty{0.06}{mm}$ với $k = 2$. Bạn đưa độ bất định chuẩn nào vào bảng ngân sách của mình?
2. Một đầu vào chữ nhật chiếm ưu thế trong một bảng ngân sách với $u_\mathrm{c} = \qty{0.30}{g}$. Khoảng $\pm 2u_\mathrm{c}$ chứa phần nào, và $U$ nào cho 95 phần trăm?
3. Với một đầu ra chuẩn, $k = 1{,}645$ và $k = 2{,}576$ cho xác suất phủ bao nhiêu?
:::

---
title: Khai triển theo các mode
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/03-stl-expansion.md
source_hash: "77788aba"
translator: agent
reviewed_by: ""
---

Một sợi xích buông ra từ một dạng nào đó sẽ lắc theo một hỗn hợp các mode, và mỗi mode giữ tần số riêng. Trong hỗn hợp ấy có bao nhiêu phần của mỗi mode? Với sợi dây đồng chất, câu trả lời là chuỗi sin. Phần này tìm cùng công thức ấy cho mọi bài toán Sturm-Liouville, với hàm trọng nằm trong mọi tích phân.

## Các hệ số

Giả sử một dạng $f(x)$ thoả các điều kiện ở hai đầu có thể viết thành tổng các mode:
$$ f(x) = \sum_{n=1}^{\infty} c_n\,X_n(x) . $$
Nhân hai vế với $w\,X_m$ rồi lấy tích phân trên khoảng. Theo @eq:stl-orthogonality mọi số hạng có $n \ne m$ đều bằng không, nên chỉ còn lại $c_m$:
$$ c_n = \frac{\int_a^b w\,f\,X_n\,\mathrm{d}x}{N_n} , \qquad N_n = \int_a^b w\,X_n^2\,\mathrm{d}x . $$ {#eq:stl-coefficients}
Số $N_n$ là chuẩn của mode $n$. Với các hàm sin của Chương 7, khi $w = 1$, chuẩn bằng $L/2$, và @eq:stl-coefficients trở thành hệ số sin quen thuộc. Mỗi hệ số chỉ cần mode tương ứng và dạng $f$, nên có thể tìm $c_5$ mà không cần $c_1$ tới $c_4$.

Sau đó mỗi mode lắc với tần số riêng. Một sợi dây buông ra từ trạng thái nghỉ với dạng $f$ chuyển động theo
$$ u(x,t) = \sum_{n=1}^{\infty} c_n\,X_n(x)\cos\omega_n t . $$
Các tần số không còn là bội nguyên của $\omega_1$, nên dạng của sợi dây không bao giờ trở lại đúng như cũ. Với sợi xích $f_2/f_1 = 2{,}295$, và hỗn hợp trôi qua những dạng mới sau mỗi lần lắc.

## Sợi xích nghiêng

Đặt một que thẳng dọc theo sợi xích dài \qty{80}{cm}, xoay que quanh cái móc cho tới khi đầu dưới lệch sang vài xentimét, rồi rút que ra. Với $u = x/L$ và lấy độ lệch ở đầu dưới làm đơn vị, sợi xích bắt đầu với dạng $f = 1 - u$. Hàm trọng là $w = 1$, nên các hệ số chỉ cần các chuẩn của @fig:stl-zeros và mỗi hệ số một tích phân. @eq:stl-coefficients cho
$$ c_1 = 1.10802 , \qquad c_2 = -0.13978 , \qquad c_3 = 0.04548 , \qquad c_4 = -0.02099 , $$
với các chuẩn $N_n/L = 0{,}26951$, $0{,}11578$, $0{,}07369$ và $0{,}05404$. Các hệ số giảm nhanh và đổi dấu, vì các mode cao lần lượt sửa mode thứ nhất. Ở đầu dưới mọi mode đều có giá trị $1$, nên tổng ở đó là $c_1 + c_2 + \dots$, tức $1{,}108$, $0{,}968$, $1{,}014$ và $0{,}993$ sau một tới bốn số hạng (@fig:stl-expansion).

::: figure fig:stl-expansion {fig=f4-08-expansion width=1}
Sợi xích thẳng lúc nghiêng, $f = 1 - u$, viết thành tổng các mode của sợi xích, với độ cao $u = x/L$ hướng lên trên trang. (a) Dạng ban đầu (màu nhấn) và tổng của một và hai mode (nét đứt và nét chấm). (b) Sai số của tổng một, hai và ba mode. Sai số lớn nhất nằm ở đầu dưới, bằng $0{,}108$, $0{,}032$ và $0{,}014$ độ lệch ban đầu.
:::

Vậy sợi xích lắc gần như hoàn toàn theo mode thứ nhất. Ở đầu dưới, mode 2 bắt đầu với $0{,}126$ độ lệch của mode 1, và nó hiện ra như một gợn nhỏ chạy trên chuyển động lắc ở \qty{1.54}{Hz}.

## Sai số bình phương trung bình

Dừng tổng sau $N$ số hạng. Tổng ấy tốt tới đâu, và liệu những số khác thay cho các $c_n$ có làm tốt hơn không? Đo độ sai lệch có kèm hàm trọng, rồi khai triển bình phương. Mọi số hạng chéo giữa các mode khác nhau đều mất, còn các số hạng chéo với $f$ cho $c_n N_n$ theo @eq:stl-coefficients. Vậy với mọi số $b_n$,
$$ E_N = \int_a^b w\,\Bigl(f - \sum_{n=1}^{N} b_n X_n\Bigr)^2\,\mathrm{d}x = \int_a^b w\,f^2\,\mathrm{d}x - \sum_{n=1}^{N} c_n^2 N_n + \sum_{n=1}^{N} \bigl(b_n - c_n\bigr)^2 N_n . $$ {#eq:stl-error}
Tổng cuối không bao giờ âm, và nó chỉ bằng không khi mọi $b_n = c_n$. Vậy các hệ số của @eq:stl-coefficients cho sai số bình phương trung bình nhỏ nhất mà $N$ mode có thể cho. Thêm một mode không bao giờ làm hỏng các hệ số trước, và chỉ có thể làm sai số giảm. Vì $E_N \ge 0$, tổng các bình phương $c_n^2 N_n$ không vượt quá $\int w f^2\,\mathrm{d}x$, đó là bất đẳng thức Bessel.

Với sợi xích nghiêng, $\int f^2\,\mathrm{d}u = 1/3$. Mode thứ nhất mang $c_1^2 N_1 = 0{,}33088$ trong số đó, nên một mode để lại sai số \qty{0.7342}{\percent} của bình phương trung bình. Hai mode để lại \qty{0.0556}{\percent}, còn ba mode để lại \qty{0.0098}{\percent}.

Năng lượng cho cùng kết luận, nhưng đặt trọng số lớn hơn lên các mode cao. Một mode giữ năng lượng $\tfrac{1}{2}\omega_n^2 c_n^2 N_n$ nhân với khối lượng trên đơn vị chiều dài, và theo @sec:stl-eigen năng lượng của các mode cộng được với nhau. Vì $\omega_n^2 \propto z_n$, mode thứ nhất giữ \qty{95.68}{\percent} năng lượng của sợi xích nghiêng, mode thứ hai \qty{3.45}{\percent} và mode thứ ba \qty{0.57}{\percent} (@fig:stl-energy). Một chỗ gãy khúc hay một góc nhọn trong $f$ đẩy thêm năng lượng vào các mode cao, vì thừa số $\omega_n^2$ tăng nhanh hơn tốc độ giảm của các hệ số.

::: figure fig:stl-energy {fig=f4-08-energy width=1}
Cách sợi xích nghiêng của @fig:stl-expansion chia cho các mode của sợi xích. (a) Phần năng lượng trong các mode 1 tới 5, \qty{95.68}{\percent}, \qty{3.45}{\percent}, \qty{0.57}{\percent}, \qty{0.17}{\percent} và \qty{0.06}{\percent}, theo thang logarit. (b) Sai số bình phương trung bình còn lại sau $N$ mode, tính theo phần của bình phương trung bình của $f$ (màu nhấn), từ \qty{0.73}{\percent} khi $N = 1$ xuống \qty{0.001}{\percent} khi $N = 5$.
:::

## Tính đầy đủ

Sai số có tiến tới không khi $N$ tăng không? Với mọi bài toán Sturm-Liouville trên một khoảng hữu hạn có $p > 0$ và $w > 0$, câu trả lời là có. Khi đó ta nói các mode là đầy đủ: $E_N \to 0$ với mọi $f$ có $\int w f^2\,\mathrm{d}x$ hữu hạn, và bất đẳng thức Bessel trở thành đẳng thức. Chứng minh có trong math3:N12, và ở đây ta dùng kết quả mà không chứng minh. Tổng hội tụ theo bình phương trung bình, nên nó có thể trượt khỏi $f$ tại từng điểm riêng lẻ. Tại một bước nhảy của $f$ tổng rơi vào điểm giữa, và gần bước nhảy nó vọt lố, như chuỗi sin của Chương 7.

::: check chk:stl-expansion
1. Vì sao có thể tìm $c_3$ của sợi xích nghiêng mà không phải tìm $c_1$ và $c_2$ trước?
2. Một dạng chỉ gồm mode 2, $f = X_2$. Các hệ số $c_n$ của nó là gì, và $E_1$ bằng bao nhiêu?
3. Sau một mode, sai số bình phương trung bình của sợi xích nghiêng là \qty{0.73}{\percent}, nhưng phần năng lượng bị bỏ sót là \qty{4.3}{\percent}. Vì sao hai con số khác nhau?
:::

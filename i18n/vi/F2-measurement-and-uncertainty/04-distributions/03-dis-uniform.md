---
title: Trở lại phân bố chữ nhật
source: content/F2-measurement-and-uncertainty/04-distributions/03-dis-uniform.md
source_hash: "fc3ed4c2"
translator: agent
reviewed_by: ""
---

Chương 2 gán cho một số đọc được làm tròn một phân bố chữ nhật. Mọi giá trị trong phạm vi nửa độ rộng $a$ quanh số đọc $r$ đều có khả năng như nhau, và không giá trị nào nằm ngoài (@sec:ins-rectangular). Dưới dạng một mật độ, điều này là
$$ f(x) = \frac{1}{2a} \quad \text{với } r - a < x < r + a , \qquad f(x) = 0 \text{ ở những chỗ khác} . $$ {#eq:dis-rectangular}
Chiều cao $1/(2a)$ làm diện tích bằng 1. Theo @eq:dis-mean-variance, giá trị trung bình là $r$, và phương sai là
$$ \sigma^2 = \int_{-a}^{a} \frac{y^2}{2a} \, \mathrm{d}y = \frac{a^2}{3} , $$ {#eq:dis-rectangular-variance}
với $y = x - r$. Căn bậc hai của nó là $u = a/\sqrt{3}$ của @eq:ins-rectangular, giờ được suy ra thay vì chỉ được nêu. Khoảng $\pm\sigma$ chứa 57,7 phần trăm, không phải 68,3, và $\pm 2\sigma$ chứa toàn bộ.

## Tổng các sai số chữ nhật

Cộng hai sai số làm tròn độc lập có cùng nửa độ rộng $a$, và tổng không còn phẳng nữa. Cả hai sai số cùng gần $+a$ là điều khó xảy ra, trong khi nhiều cặp cho tổng gần không. Mật độ của tổng là hình tam giác của @eq:ins-triangular, với nửa độ rộng $2a$. Thêm một sai số thứ ba, và hình tam giác tròn dần thành ba mẩu parabol, đã gần với một hình chuông (@fig:dis-uniform-sums).

Với mọi hình dạng, phương sai của các sai số độc lập cộng lại (@sec:rep-standard-error). Mỗi sai số làm tròn có phương sai $a^2/3$, nên tổng của $n$ sai số có $\sigma^2 = na^2/3$. Điều này đúng chính xác. Điều thay đổi theo $n$ là hình dạng: @sec:dis-clt cho thấy vì sao nó tiến tới một hình chuông.

::: figure fig:dis-uniform-sums {fig=f2-04-uniform-sums width=1}
Tổng các sai số chữ nhật, tính từ các mật độ chính xác của chúng. (a) Mật độ chữ nhật có nửa độ rộng $a$, với dải $\pm\sigma = \pm a/\sqrt{3}$ được tô màu: nó chứa 57,7 phần trăm. (b) Mật độ của tổng của một, hai và ba sai số chữ nhật độc lập có nửa độ rộng $a$, mỗi mật độ vẽ theo sai số tính bằng đơn vị $a$. Phân bố Gauss có cùng độ lệch chuẩn được vẽ nét đứt bên cạnh tổng của ba sai số.
:::

::: example ex:dis-three-rounded (Ba chiều dài được làm tròn)
Một cái giá được làm từ ba tấm ván, mỗi tấm đo bằng một cái thước đọc đến 1 mm và làm tròn. Các sai số làm tròn độc lập với nhau. Tìm độ bất định chuẩn của tổng chiều dài, sai số lớn nhất có thể, và xác suất để sai số nằm trong phạm vi $\pm\sigma$.

*Ước lượng.* Mỗi sai số làm tròn có $\sigma$ gần 0,3 mm, và ba sai số cộng theo căn bậc hai của tổng bình phương được khoảng 0,5 mm.

*Giải.* Mỗi sai số theo phân bố chữ nhật với $a = 0{,}5$ mm, nên theo @eq:dis-rectangular-variance phương sai của nó là $(0{,}5~\text{mm})^2/3 = 0{,}0833$ mm². Tổng có $\sigma^2 = 3 \times 0{,}0833 = 0{,}25$ mm², nên $u = 0{,}50$ mm. Sai số lớn nhất có thể là $3 \times 0{,}5 = 1{,}5$ mm, tức $3\sigma$. Mật độ của tổng cho $P(|e| < \sigma) = 2/3 = 0{,}667$ và $P(|e| < 2\sigma) = 0{,}958$.

*Kiểm tra.* Một phân bố Gauss có cùng $\sigma$ cho 0,683 và 0,954, gần với tổng của ba sai số. Nhưng phân bố Gauss đặt 0,27 phần trăm ra ngoài $3\sigma$, còn tổng của ba sai số không đặt gì ở đó. Hình chuông là một mô hình tốt cho phần giữa, và là một mô hình kém cho các đuôi xa.
:::

---
title: Khi bình phương
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/01-gof-chi-square.md
source_hash: "6d68eef9"
translator: agent
reviewed_by: ""
---

Con lắc của Chương 9 cho một đường thẳng qua sáu điểm, và các phần dư của nó trông nhỏ. Nhỏ so với cái gì? Thước đo công bằng duy nhất là độ bất định của từng điểm. Vậy ta đo mỗi phần dư theo đơn vị $u$ của chính nó rồi cộng các bình phương, như Chương 8 đã làm cho một trung bình có trọng số.

## Tổng bình phương các phần dư chuẩn hóa

Một phép khớp $y = f(x)$ với $n$ điểm để lại các phần dư $d_i = y_i - f(x_i)$. Chia cho $u(y_i)$, mỗi phần dư trở thành một phần dư chuẩn hóa $z_i = d_i/u(y_i)$, một số thuần túy. Tổng bình phương của chúng là khi bình phương của phép khớp:
$$ \chi^2 = \sum_{i=1}^{n} z_i^2 = \sum_{i=1}^{n} \frac{(y_i - f(x_i))^2}{u^2(y_i)} . $$ {#eq:gof-chi2}
Đây chính là tổng có trọng số mà phép khớp đã làm cho nhỏ nhất (@eq:lsq-chi2), nay được đọc tại cực tiểu của nó. Nó là thước đo thông dụng của **độ phù hợp của phép khớp**: một mô hình cùng các độ bất định đã nêu giải thích các điểm tốt đến đâu. Với đường thẳng, $f(x_i) = A + Bx_i$. Khi $x$ cũng có độ bất định, $u_\mathrm{eff}$ của @eq:lsq-effective-variance thay cho $u(y_i)$.

Mỗi số hạng cho biết một điểm nằm cách phép khớp bao xa, theo đơn vị của chính nó. Một số hạng gần 1 là bình thường, còn một số hạng gần 9 ứng với một điểm cách ba độ bất định chuẩn, điều lẽ ra hiếm gặp. Tổng gom mọi số hạng vào một con số, và @fig:gof-squares cho thấy mỗi điểm góp phần của mình ra sao.

::: figure fig:gof-squares {fig=f2-10-squares width=0.9}
Bình phương các phần dư chuẩn hóa $z_i^2$ của sáu điểm con lắc mô phỏng của Chương 9, vẽ thành các cột theo chiều dài $L$ từ 0,300 m đến 1,500 m. Các cột cao 0,41, 0,92, 0,06, 0,03, 0,03 và 0,13. Một đường nét đứt tại 1 đánh dấu độ lớn kì vọng của một số hạng. Các cột cộng lại thành $\chi^2 = 1{,}58$.
:::

::: example ex:gof-pendulum (Khi bình phương của phép khớp con lắc)
Đường thẳng có trọng số của @sec:lsq-pendulum-lengths-lab khớp sáu giá trị $T^2$ với các độ bất định hiệu dụng $u_\mathrm{eff}$ từ 0,0055 đến 0,0105 s². Các phần dư chuẩn hóa của nó là $-0{,}64$, $+0{,}96$, $+0{,}24$, $-0{,}17$, $+0{,}17$ và $-0{,}36$ (số đọc mô phỏng). Tìm $\chi^2$.

*Ước lượng.* Mọi $z_i$ đều có độ lớn dưới 1, nên mọi số hạng đều dưới 1. Sáu số hạng, phần lớn là nhỏ, sẽ cho tổng gần 2.

*Giải.* Các bình phương là 0,409, 0,924, 0,057, 0,030, 0,030 và 0,132, tính từ các phần dư chưa làm tròn. Tổng của chúng là $\chi^2 = 1{,}58$.

*Kiểm tra.* Không số hạng nào vượt quá 1, và số hạng lớn nhất, tại 0,540 m, chiếm hơn một nửa tổng.

*Ý nghĩa.* Các điểm nằm gần đường thẳng cỡ như độ bất định của chúng dự đoán, hoặc gần hơn. Để biết 1,58 là nhỏ, bình thường hay đáng ngờ, ta cần một thước đo riêng: phân bố của $\chi^2$, phần tiếp theo.
:::

## Phân bố của khi bình phương

Giả sử mô hình đúng, mỗi $u(y_i)$ đúng, và các sai số độc lập và theo phân bố Gauss. Khi đó ta nên chờ đợi giá trị $\chi^2$ nào? Mỗi $z_i$ trước phép khớp sẽ là một biến Gauss chuẩn tắc, và bình phương của nó có giá trị trung bình 1 và phương sai 2. Vậy tổng của $\nu$ bình phương như thế có giá trị trung bình $\nu$ và phương sai $2\nu$. Phân bố của nó là phân bố khi bình phương với $\nu$ bậc tự do:
$$ \langle \chi^2 \rangle = \nu , \qquad \sigma(\chi^2) = \sqrt{2\nu} . $$ {#eq:gof-mean-spread}
Một phép khớp dùng một phần thông tin trong các điểm, nên $\nu$ nhỏ hơn $n$. Với một đường thẳng, $\nu = n - 2$, và @sec:gof-degrees-of-freedom giải thích vì sao.

Một mô phỏng cho thấy phân bố mà không cần công thức nào. Rút các điểm từ một đường thẳng thật với độ tản Gauss bằng $u$ đã nêu, khớp một đường thẳng, rồi ghi lại $\chi^2$. Làm như vậy 4000 lần, cho ba số điểm khác nhau (@fig:gof-histograms). Với $\nu = 3$, 10 và 30, trung bình của các giá trị mô phỏng là 2,96, 10,00 và 29,96. Độ lệch chuẩn của chúng là 2,38, 4,44 và 7,72, so với $\sqrt{2\nu} = 2{,}45$, 4,47 và 7,75.

::: figure fig:gof-histograms {fig=f2-10-histograms width=1 interactive=gof-chisq-hist}
Các biểu đồ tần suất của $\chi^2$, mỗi biểu đồ tần suất từ 4000 phép khớp đường thẳng mô phỏng, vẽ dưới dạng mật độ, với mật độ khi bình phương của $\nu$ bậc tự do là một đường cong. (a) Năm điểm, $\nu = 3$: biểu đồ tần suất đạt đỉnh gần 1 và có một đuôi dài về bên phải. (b) Mười hai điểm, $\nu = 10$: đỉnh dời tới 8. (c) Ba mươi hai điểm, $\nu = 30$: hình dạng gần với một hình chuông có tâm gần 30. Một đường nét đứt đánh dấu giá trị trung bình $\nu$ trong mỗi hình. Trong hình động, các thanh trượt đặt số điểm và tỉ số giữa độ tản thật và $u$ đã nêu.
:::

Hình dạng thay đổi theo $\nu$. Với $\nu$ nhỏ, phân bố bị lệch, và các giá trị thấp hơn hẳn $\nu$ là thường gặp. Với $\nu$ lớn, nó tiến tới một phân bố Gauss có giá trị trung bình $\nu$ và độ lệch chuẩn $\sqrt{2\nu}$. Định lí giới hạn trung tâm của @sec:dis-clt dự đoán điều này cho tổng của nhiều số hạng. Trong hình động của @fig:gof-histograms, hãy cho độ tản thật lớn hơn $u$ đã nêu, và biểu đồ tần suất trượt sang bên phải đường cong.

Quy tắc $\langle \chi^2 \rangle = \nu$ có các điều kiện, và điều kiện nào cũng quan trọng. Mô hình phải đúng, nếu không các phần dư chứa cả một phần của mô hình lẫn độ tản. Các $u(y_i)$ phải là độ lệch chuẩn thật, vì $\chi^2$ tỉ lệ với $1/u^2$. Các sai số phải độc lập. Hình dạng Gauss chỉ quan trọng cho xác suất ở đuôi của @sec:gof-reading, không quan trọng cho giá trị trung bình.

::: check chk:gof-chi-square
1. Bốn điểm có các phần dư chuẩn hóa $+1{,}5$, $-0{,}5$, $-1{,}0$ và $0$. Tìm $\chi^2$.
2. Mọi $u(y_i)$ đã nêu của một phép khớp đều giảm một nửa. $\chi^2$ thay đổi theo hệ số nào?
3. Với $\nu = 50$, $\chi^2$ nằm giữa hai giá trị nào trong khoảng hai trường hợp trên ba?
:::

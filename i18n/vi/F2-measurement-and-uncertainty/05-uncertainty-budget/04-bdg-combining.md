---
title: Tổng hợp
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/04-bdg-combining.md
source_hash: "8bc5c1fb"
translator: agent
reviewed_by: ""
---

Bảng tổng hợp liệt kê sáu độ bất định chuẩn với năm đơn vị khác nhau. Kết quả cần một độ bất định chuẩn, theo đơn vị của $g$. Mục này tổng hợp chúng, trước hết cho mô hình đơn giản nhất, một tổng, rồi cho mọi mô hình trơn.

## Tổng của các đầu vào độc lập

Giả sử đầu ra là một tổng, $Y = X_1 + X_2 + \dots + X_N$. Phương sai của một tổng bằng tổng của mọi phương sai và hiệp phương sai của các số hạng của nó (math3:P1, Chương 4), như trong @eq:rep-var-mean-general. Nếu các đầu vào độc lập, mọi hiệp phương sai bằng không, và chỉ còn lại các phương sai. Theo ngôn ngữ của một bảng tổng hợp,
$$ u_\mathrm{c}^2(y) = u^2(x_1) + u^2(x_2) + \dots + u^2(x_N) . $$ {#eq:bdg-rss-sum}
**Độ bất định chuẩn tổng hợp** $u_\mathrm{c}(y)$ là độ bất định chuẩn của đầu ra, thu được từ các độ bất định chuẩn của các đầu vào của một mô hình đo [@jcgm2012vim]. TCVN 6165:2009 gọi nó là *độ không đảm bảo đo chuẩn tổng hợp*. @eq:bdg-rss-sum cho nó dưới dạng căn bậc hai của tổng các bình phương. Công thức đúng với hai điều kiện:

- *Các đầu vào độc lập.* Không có sai số nào chung cho hai đầu vào. Hai chiều dài đọc bằng một thước dây có chung sai số của cấp của thước, và Chương 7 thêm hiệp phương sai mà điều đó gây ra.
- *Mô hình là một tổng.* Khi đó quy tắc là chính xác. Nó đúng với mọi hình dạng của các phân bố, vì phương sai cộng lại dù hình dạng là gì (@sec:dis-uniform).

Quy tắc mở rộng ngay cho một tổng có trọng số $Y = c_1 X_1 + \dots + c_N X_N$ với các số cố định $c_i$. Vì một phương sai biến đổi theo bình phương của một thừa số, $u_\mathrm{c}^2(y) = \sum_i c_i^2 u^2(x_i)$, với cùng hai điều kiện. @fig:bdg-variance-sum kiểm tra quy tắc trên các đầu vào mô phỏng có hai hình dạng khác nhau.

::: figure fig:bdg-variance-sum {fig=f2-05-variance-sum width=1}
Các phương sai cộng lại, kiểm tra trên 10 000 cặp số đọc mô phỏng. (a) Một đầu vào chữ nhật có độ lệch chuẩn 0,3 mm. (b) Một đầu vào chuẩn có độ lệch chuẩn 0,4 mm. (c) Tổng của chúng, với độ lệch chuẩn 0,500 mm trong mô phỏng, so với $\sqrt{0{,}3^2 + 0{,}4^2} = 0{,}5$ mm từ @eq:bdg-rss-sum. Tổng thông thường của hai số, 0,7 mm, được vẽ thành hai đường nét đứt ở $\pm 0{,}7$ mm để so sánh.
:::

::: example ex:bdg-length (Chiều dài của con lắc)
Trong @eq:bdg-pendulum-model, $L = \ell + d$. Tìm $L$ và $u(L)$ từ các đầu vào của @sec:bdg-evaluating.

*Ước lượng.* Hai số hạng là 0,5 mm và 5,8 mm. Các bình phương cộng lại, nên số lớn hơn thắng: $u(L)$ gần với 5,8 mm (@fig:bdg-length).

*Giải.* $L = \qty{704.0}{mm} + \qty{100}{mm} = \qty{804}{mm}$. Sợi chỉ được đọc trên một thước dây, còn khối tâm được đoán, nên hai sai số độc lập. Theo @eq:bdg-rss-sum,
$$ u(L) = \sqrt{(\qty{0.500}{mm})^2 + (\qty{5.774}{mm})^2} = \qty{5.795}{mm} . $$

*Kiểm tra.* Sợi chỉ chỉ thêm 0,4 phần trăm vào 5,774 mm của lời đoán. Một tổng thông thường sẽ cho 6,27 mm, lớn quá 8 phần trăm.
:::

::: figure fig:bdg-length {fig=f2-05-length width=1}
Chiều dài của con lắc (@ex:bdg-length). (a) Hai đầu vào, không theo tỉ lệ: sợi chỉ $\ell = \qty{704}{mm}$, đọc trên một thước dây. Khoảng cách $d = \qty{100}{mm}$ đến khối tâm được đoán, có thể nằm ở bất cứ đâu trong dải tô màu $\pm 10$ mm. (b) Hai thành phần vẽ theo tỉ lệ thành hai cạnh góc vuông của một tam giác vuông, 5,774 mm và 0,500 mm. Cạnh huyền, $u(L) = \qty{5.795}{mm}$, chỉ dài hơn cạnh dài một chút. Bên dưới là $u(L)$ và tổng thông thường 6,274 mm, với một thanh 1 mm làm thước tỉ lệ.
:::

::: example ex:bdg-relay (Ba người bấm giờ)
Một cuộc chạy tiếp sức ba chặng được ba người bấm giờ, mỗi người một đồng hồ bấm giờ riêng. Thời gian của họ là 12,84 s, 13,07 s và 12,91 s. Lúc bấm bắt đầu và lúc bấm dừng của mỗi người có các sai số độc lập, nên mỗi chặng có $u = \qty{0.05}{s}$. Tìm tổng thời gian và độ bất định chuẩn tổng hợp của nó.

*Ước lượng.* Ba số hạng bằng nhau cho $\sqrt{3} \approx 1{,}7$ lần một số hạng, gần 0,09 s.

*Giải.* Tổng là $\qty{38.82}{s}$. Theo @eq:bdg-rss-sum,
$$ u_\mathrm{c} = \sqrt{3 \times (\qty{0.05}{s})^2} = \qty{0.0866}{s} . $$

*Kiểm tra.* Tổng thông thường, 0,15 s, phóng đại độ bất định $\sqrt{3}$ lần (@fig:bdg-relay). Nếu cả ba đồng hồ đều chạy nhanh 50 ppm, sai số đó là chung, và nó cộng vào trọn vẹn: $\qty{38.82}{s} \times 50 \times 10^{-6} = \qty{0.0019}{s}$. So với 0,087 s, ở đây nó không đáng kể, nhưng một sai số chung không bao giờ giảm đi khi lấy trung bình (Chương 7).
:::

::: figure fig:bdg-relay {fig=f2-05-relay width=1}
Ba người bấm giờ (@ex:bdg-relay). (a) Ba chặng, 12,84 s, 13,07 s và 12,91 s, mỗi chặng được bấm giờ bằng đồng hồ bấm giờ riêng, và tổng 38,82 s. (b) Các độ bất định tính bằng s: 0,050 cho mỗi chặng và giá trị tổng hợp $u_\mathrm{c} = \qty{0.0866}{s}$. Tổng thông thường, 0,150 s, được vẽ thành một đường viền. Thanh cuối là sai số 0,0019 s mà ba đồng hồ chạy nhanh 50 ppm sẽ có chung.
:::

Căn bậc hai của tổng các bình phương có một hình ảnh. Hai thành phần độc lập là hai cạnh góc vuông của một tam giác vuông, và độ bất định tổng hợp là cạnh huyền của nó (@fig:bdg-rss-triangle). Ba thành phần là các cạnh của một hình hộp, và $u_\mathrm{c}$ là đường chéo của nó. Tổng thông thường là đường đi dọc theo các cạnh, luôn dài hơn.

::: figure fig:bdg-rss-triangle {fig=f2-05-rss-triangle width=1 interactive=squares-add}
Căn bậc hai của tổng các bình phương dưới dạng một độ dài. (a) Hai thành phần, 0,3 và 0,4, là hai cạnh góc vuông của một tam giác vuông. Giá trị tổng hợp 0,5 là cạnh huyền, và tổng thông thường 0,7 là đường đi dọc theo hai cạnh. (b) Ba thành phần, 0,3, 0,4 và 1,2, là các cạnh của một hình hộp vẽ phối cảnh; giá trị tổng hợp 1,3 là đường chéo của nó. Trong hình động, hai thanh trượt đặt các cạnh, và tỉ phần của mỗi cạnh được hiển thị.
:::

## Từng đầu vào một

Mô hình của con lắc không phải là một tổng. Nó có một tích, một thương và một bình phương. Tuy vậy, gần các ước lượng, một mô hình trơn thay đổi gần như tỉ lệ với một thay đổi nhỏ của bất kì đầu vào nào. Với các bước cỡ các độ bất định, nó gần với một tổng có trọng số,
$$ Y \approx y + c_1 (X_1 - x_1) + \dots + c_N (X_N - x_N) , $$
trong đó $c_i$ là thay đổi của $y$ trên một đơn vị thay đổi của $x_i$. Chương 6 gọi $c_i$ là hệ số độ nhạy và tìm nó từ một đạo hàm. Ở đây bạn có thể tìm điều mình cần mà không cần đạo hàm. Thay đổi một đầu vào một lượng bằng độ bất định chuẩn của nó, giữ các đầu vào khác ở ước lượng của chúng, và tính lại đầu ra. Thay đổi đó là **thành phần độ bất định** của đầu vào ấy, tức phần độ bất định của đầu ra đến từ nó [@jcgm2008gum]:
$$ u_i(y) = \bigl| f(x_1, \dots, x_i + u(x_i), \dots, x_N) - f(x_1, \dots, x_N) \bigr| . $$ {#eq:bdg-step}
TCVN 6165:2009 nói về các *thành phần của độ không đảm bảo đo* theo cùng nghĩa. Với tổng có trọng số, đại lượng này đúng bằng $|c_i| u(x_i)$, nên @eq:bdg-rss-sum trở thành
$$ u_\mathrm{c}^2(y) = \sum_{i=1}^{N} u_i^2(y) . $$ {#eq:bdg-rss}
@eq:bdg-step và @eq:bdg-rss đúng với ba điều kiện. Các đầu vào độc lập, như trước. Mô hình gần tuyến tính trên một bước $\pm u(x_i)$ ở mỗi đầu vào. Hãy kiểm tra điều này bằng cách bước cả xuống dưới, và so sánh hai thay đổi. Nếu chúng khác nhau quá khoảng 10 phần trăm, hãy dùng các số hạng bậc cao của Chương 6 hoặc phép mô phỏng của Chương 11. Và mỗi bước được lấy từ các ước lượng của mọi đầu vào khác, không phải từ bước trước.

::: example ex:bdg-g-steps (Bảng tổng hợp của g, từng đầu vào một)
Tìm $g$ và $u_\mathrm{c}(g)$ cho con lắc của @fig:bdg-opening từ bảng tổng hợp của @sec:bdg-evaluating, một bảng các số đọc mô phỏng.

*Ước lượng.* $4\pi^2 \times \qty{0.804}{m}/(\qty{1.8}{s})^2$ gần 9,80 m/s², và các thừa số thêm 0,65 phần trăm. Chiều dài có độ bất định 5,8 mm trên 804 mm, tức 0,7 phần trăm, và $g$ tỉ lệ với $L$, nên $u_\mathrm{c}$ gần 0,07 m/s².

*Giải.* Với cả sáu ước lượng, @eq:bdg-pendulum-model cho $g = \qty{9.857140}{m/s^2}$. Mỗi bước tăng một đầu vào thêm $+u(x_i)$ cho một giá trị mới và một thay đổi:

| Đầu vào | Bước $u(x_i)$ | $g$ sau bước (m/s²) | Thay đổi $u_i(g)$ (m/s²) | Tỉ phần |
| --- | --- | --- | --- | --- |
| $\ell$ | 0,500 mm | 9,863221 | +0,006081 | 0,7 % |
| $d$ | 5,774 mm | 9,927359 | +0,070218 | 97,8 % |
| $T$ | 0,1225 ms | 9,855799 | −0,001341 | 0,04 % |
| $\theta_0$ | 0,0058 rad | 9,858887 | +0,001747 | 0,06 % |
| $r_\mathrm{g}^2$ | 0,00052 m² | 9,865044 | +0,007904 | 1,2 % |
| $C_\mathrm{b}$ | 0,000303 | 9,860125 | +0,002985 | 0,2 % |

Theo @eq:bdg-rss, $u_\mathrm{c}(g) = \qty{0.0710}{m/s^2}$, một độ bất định chuẩn tương đối $7{,}2 \times 10^{-3}$. Tỉ phần của mỗi đầu vào là $u_i^2(g)/u_\mathrm{c}^2(g)$.

*Kiểm tra.* Các bước xuống dưới cho cùng các thay đổi với dấu ngược lại. Chúng sai khác trong phạm vi 5 phần trăm với $\theta_0$ và 0,01 phần trăm với các đầu vào còn lại, nên mô hình gần tuyến tính. Ước lượng 0,07 m/s² phù hợp. Tổng thông thường của sáu thay đổi, 0,090 m/s², sẽ phóng đại $u_\mathrm{c}$ thêm 27 phần trăm.
:::

@fig:bdg-one-at-a-time vẽ sáu bước. Dấu của mỗi thay đổi cho biết $g$ dịch theo hướng nào: lên với một con lắc dài hơn và xuống với một chu kì dài hơn. Với các đầu vào độc lập, có bình phương cộng lại, các dấu không quan trọng. Nhưng Chương 7 cần chúng khi hai đầu vào có chung một sai số.

::: figure fig:bdg-one-at-a-time {fig=f2-05-one-at-a-time width=1 interactive=one-at-a-time}
Từng đầu vào một, cho con lắc mô phỏng của @fig:bdg-opening. Mỗi hàng cho thấy thay đổi của $g$ khi một đầu vào được tăng thêm một lượng bằng độ bất định chuẩn của nó, dưới dạng một cột tính từ không, đơn vị m/s². Cột của $d$ đạt tới +0,070; cột của $T$ chỉ theo hướng ngược lại, tới −0,0013; các cột còn lại nằm dưới 0,008. Trong hình động, người đọc bước từng đầu vào một, và mỗi thay đổi được ghi vào bảng.
:::

::: check chk:bdg-combining
1. Bốn đầu vào độc lập của một tổng có $u$ = 0,2, 0,2, 0,4 và 0,4 mm. Tìm $u_\mathrm{c}$.
2. Một mô hình cho $y = 5{,}000$; một bước $+u(x_1)$ cho 5,030 và một bước $-u(x_1)$ cho 4,968. Mô hình có gần tuyến tính theo $x_1$ không? Bạn lấy thành phần nào?
3. Vì sao mỗi bước của @eq:bdg-step phải bắt đầu từ các ước lượng của mọi đầu vào khác?
:::

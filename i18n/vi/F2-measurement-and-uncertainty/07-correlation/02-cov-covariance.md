---
title: Hiệp phương sai và hệ số tương quan
source: content/F2-measurement-and-uncertainty/07-correlation/02-cov-covariance.md
source_hash: "9e326194"
translator: agent
reviewed_by: ""
---

Bảng tổng hợp ở @sec:cov-shared-error đã đánh mất một điều: hai chiều dài chung phần lớn sai số. Bây giờ ta ghi lại điều đó. Độ bất định chuẩn chỉ mô tả từng ước lượng. Nó là độ lệch chuẩn của sai số mà bạn có thể đã mắc. Một cặp ước lượng cần thêm một con số, cho biết hai sai số biến thiên cùng nhau ra sao. Con số đó là hiệp phương sai.

## Hiệp phương sai của hai sai số

Làm sao một con số cho biết hai sai số có lệch cùng nhau hay không? Hãy nhân chúng với nhau. Với hai sai số $\delta_1$ và $\delta_2$ có trung bình bằng không, hiệp phương sai là trung bình của tích hai sai số, theo phân bố mà bạn gán cho chúng:
$$ \operatorname{Cov}(\delta_1, \delta_2) = \operatorname{E}(\delta_1 \delta_2) . $$ {#eq:cov-cov}
Nếu hai sai số thường cùng dấu, tích phần lớn dương, và hiệp phương sai cũng dương. Nếu chúng thường trái dấu, hiệp phương sai âm. Còn nếu dấu của sai số này không nói gì về sai số kia, các tích triệt tiêu nhau khi lấy trung bình, và hiệp phương sai bằng không. Hiệp phương sai của một sai số với chính nó là phương sai.

Bây giờ áp dụng điều này cho hai ước lượng $x_1$ và $x_2$. Hiệp phương sai của các sai số của chúng là **hiệp phương sai ước lượng**, viết là $u(x_1, x_2)$ [@jcgm2008gum]. Nó đối xứng, $u(x_1, x_2) = u(x_2, x_1)$, và $u(x, x) = u^2(x)$. Đơn vị của nó là tích đơn vị của hai ước lượng. Bạn tìm nó như tìm độ bất định chuẩn. Loại A lấy nó từ các số đọc theo cặp, còn loại B lấy từ mô hình của nguyên nhân chung.

## Hệ số tương quan

Hiệp phương sai khó đọc. Nó lớn hay nhỏ? Điều đó tùy vào đơn vị và vào hai độ bất định. Vì vậy hãy chia nó cho hai độ bất định chuẩn:
$$ r(x_1, x_2) = \frac{u(x_1, x_2)}{u(x_1)\, u(x_2)} . $$ {#eq:cov-r}
Đây là hệ số tương quan của hai ước lượng. Nó là số thuần túy và luôn nằm giữa $-1$ và $+1$. Cận này đến từ bất đẳng thức Cauchy và Schwarz. Trung bình của một tích không thể vượt quá tích của các căn trung bình bình phương (math3:P1, Chương 7). Tại $r = +1$, sai số này là bội số dương cố định của sai số kia, còn tại $r = -1$ là bội số âm cố định. Tại $r = 0$ các sai số không tương quan. Các sai số độc lập thì không tương quan, nhưng @sec:cov-misconceptions cho thấy điều ngược lại không đúng.

Mỗi giá trị của $r$ trông ra sao? @fig:cov-clouds vẽ các cặp sai số mô phỏng với bốn giá trị. Các đám điểm có cùng độ tản dọc theo mỗi trục, nên chỉ hiệp phương sai thay đổi.

::: figure fig:cov-clouds {fig=f2-07-clouds width=1 interactive=correlation-cloud}
Các cặp sai số mô phỏng $(\delta_1, \delta_2)$, 400 cặp trong mỗi hình, mỗi sai số có độ lệch chuẩn 1. (a) $r = -0{,}8$: đám điểm đi xuống về bên phải. (b) $r = 0$: một đám tròn. (c) $r = 0{,}5$: một hình bầu dục nghiêng lên. (d) $r = 0{,}93$, giá trị của hai chiều dài trên một thước dây: một hình bầu dục hẹp nằm sát một đường thẳng. Elip nét đứt trong mỗi hình bao khoảng 39 phần trăm số điểm.
:::

## Từ một đầu vào chung

Hiệp phương sai từ đâu mà có? Với thước dây, nó đến từ cùng một hệ số tỉ lệ có mặt trong cả hai chiều dài. Tổng quát hơn, cho hai sai số chung một nguyên nhân như trong @eq:cov-tape-errors: $\delta_1 = a\,\delta_s + \varepsilon_1$ và $\delta_2 = b\,\delta_s + \varepsilon_2$. Ở đây $a$ và $b$ là các hằng số, và $\delta_s$ là sai số chung, với độ bất định chuẩn $u_s$. Để tìm hiệp phương sai, hãy khai triển tích và lấy trung bình từng số hạng. Nếu $\delta_s$, $\varepsilon_1$ và $\varepsilon_2$ độc lập, mọi số hạng trừ một đều có trung bình bằng không, và
$$ u(x_1, x_2) = a\, b\, u_s^2 . $$ {#eq:cov-shared}
Quy tắc đúng khi chỉ có một nguyên nhân chung, khi nguyên nhân đó đi vào mỗi ước lượng một cách tuyến tính, và khi nó độc lập với các sai số khác. Nếu có nhiều nguyên nhân chung, mỗi nguyên nhân góp thêm số hạng $a b u_s^2$ riêng.

Với thước dây, $a = L_1$, $b = L_2$ và $u_s = u(k)$, nên
$$ u(L_1, L_2) = 1.200 \times 0.800 \times \Bigl( \frac{0.002}{\sqrt{3}} \Bigr)^2\ \mathrm{m^2} = \qty{1.28e-6}{m^2} = \qty{1.28}{mm^2} , $$
và với các độ bất định của @sec:cov-shared-error,
$$ r(L_1, L_2) = \frac{1.28}{1.41774 \times 0.97125} = 0.930 . $$
Đám điểm mô phỏng của 400 thước dây trong @fig:cov-opening có $r = 0{,}934$, gần với giá trị đó. Thước cặp của @ex:cov-caliper thì chung một độ lệch, nên $a = b = 1$ và $u(D, H) = u_0^2 = (0{,}02/\sqrt{3})^2\ \mathrm{mm^2} = \qty{1.3333e-4}{mm^2}$. Hai độ bất định bằng nhau, nên $r(D, H) = 0{,}011547^2/0{,}011902^2 = 0{,}941$, đúng bằng tỉ lệ phần chung trong mỗi phương sai.

## Từ các số đọc theo cặp

Nhiều khi ta không có mô hình của nguyên nhân chung, nhưng các số đọc lại để lộ ra nó. Khi hai đại lượng được đọc cùng nhau $n$ lần theo từng cặp, các số đọc cho một hiệp phương sai loại A. Hiệp phương sai thực nghiệm của các số đọc là
$$ s(q, w) = \frac{1}{n - 1} \sum_{k=1}^{n} (q_k - \bar{q})(w_k - \bar{w}) , $$ {#eq:cov-s-qw}
bạn đồng hành của phương sai thực nghiệm (@eq:rep-s). Hiệp phương sai của hai giá trị trung bình bằng hiệp phương sai của các số đọc chia cho $n$, như với một phương sai (@eq:rep-standard-error):
$$ s(\bar{q}, \bar{w}) = \frac{s(q, w)}{n} . $$ {#eq:cov-s-means}
Quy tắc này cần các số đọc lấy theo cặp tại cùng thời điểm, và các cặp phải độc lập với nhau [@jcgm2008gum]. Các số đọc của hai đại lượng lấy ở những thời điểm khác nhau không tạo thành cặp, và @eq:cov-s-qw không áp dụng cho chúng.

::: example ex:cov-thermometers (Hai nhiệt kế trong một bể)
Hai nhiệt kế, A và B, treo cạnh nhau trong một bể nước. Bạn đọc cả hai tại cùng các thời điểm, sáu lần, trong khi nhiệt độ của bể trôi chậm lên. Các số đọc mô phỏng, tính bằng °C, là 40,14; 40,12; 40,23; 40,34; 40,33; 40,36 với A và 39,94; 39,95; 40,06; 40,15; 40,15; 40,20 với B. Tìm độ bất định chuẩn của mỗi giá trị trung bình, hiệp phương sai của chúng và hệ số tương quan của chúng.

*Ước lượng.* Từ số đọc đầu đến số đọc cuối, cột A tăng 0,22 °C và cột B tăng 0,26 °C. Đó là sự trôi của bể, và cả hai nhiệt kế đều thấy. Vậy hiệp phương sai dương và $r$ gần 1.

*Giải.* Các giá trị trung bình là $\bar{A} = 40{,}25333$ °C và $\bar{B} = 40{,}07500$ °C. @eq:rep-s cho $s(A) = 0{,}105767$ °C và $s(B) = 0{,}110408$ °C, nên $u(\bar{A}) = 0{,}105767/\sqrt{6} = 0{,}043179$ °C và $u(\bar{B}) = 0{,}110408/\sqrt{6} = 0{,}045074$ °C. Tổng các tích của các độ lệch là $\qty{0.0579}{K^2}$, nên $s(A, B) = 0{,}0579/5\ \mathrm{K^2} = \qty{0.01158}{K^2}$ và, theo @eq:cov-s-means, $u(\bar{A}, \bar{B}) = \qty{0.00193}{K^2}$. Khi đó
$$ r(\bar{A}, \bar{B}) = \frac{0.00193}{0.043179 \times 0.045074} = 0.9916 . $$

*Kiểm tra.* Hệ số tương quan của các giá trị trung bình bằng hệ số tương quan của các số đọc, $0{,}01158/(0{,}105767 \times 0{,}110408)$, vì thừa số $1/n$ triệt tiêu. @fig:cov-thermometers cho thấy hai cột cùng dịch chuyển. @sec:cov-law dùng hiệp phương sai này cho hiệu $\bar{A} - \bar{B}$.
:::

::: figure fig:cov-thermometers {fig=f2-07-thermometers width=1}
Các số đọc mô phỏng của hai nhiệt kế đọc cùng nhau sáu lần trong một bể có nhiệt độ trôi. (a) Các số đọc của A, ở trên, và của B, ở dưới, theo số thứ tự của số đọc, tính bằng °C. A tăng 0,22 °C và B tăng 0,26 °C. (b) Độ lệch của mỗi số đọc của B khỏi giá trị trung bình của nó theo độ lệch của A, tính bằng °C, mỗi cặp một điểm. Sáu điểm nằm sát một đường thẳng có độ dốc 1, với $r = 0{,}99$.
:::

::: check chk:cov-covariance
1. Hai ước lượng có $u(x_1) = 0{,}2$, $u(x_2) = 0{,}5$ và $u(x_1, x_2) = 0{,}06$. Tìm $r(x_1, x_2)$.
2. Một thước dây có $u(k) = 0{,}001$. Tìm hiệp phương sai của hai chiều dài 2,000 m và 3,000 m đọc bằng thước đó.
3. Hai ước lượng có thể có $u(x_1) = 1$, $u(x_2) = 2$ và $u(x_1, x_2) = 3$ không? Vì sao không?
:::

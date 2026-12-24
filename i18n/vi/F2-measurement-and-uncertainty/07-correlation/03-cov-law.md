---
title: Định luật với hiệp phương sai
source: content/F2-measurement-and-uncertainty/07-correlation/03-cov-law.md
source_hash: "3522cf71"
translator: agent
reviewed_by: ""
---

Hai chiều dài đo bằng cùng một thước dây có chung một sai số, và @sec:cov-covariance đã đo sự dùng chung ấy bằng một con số. Giờ ta xem con số ấy tác động lên kết quả ra sao. Chương 6 đã tìm phương sai của tổng tuyến tính các sai số (@eq:prp-var-linear). Rồi chương đó bỏ tổng thứ hai, vì giả thiết các đầu vào độc lập. Ở đây ta giữ lại tổng ấy.

## Các số hạng chéo

Gần các ước lượng, sai số của đầu ra là $\sum_i c_i \delta_i$, với các hệ số độ nhạy $c_i$ của @eq:prp-sensitivity. Giờ hãy đưa các độ bất định chuẩn và các hiệp phương sai ước lượng của các đầu vào vào @eq:prp-var-linear:
$$ u_\mathrm{c}^2(y) = \sum_{i=1}^{N} c_i^2\, u^2(x_i) + 2 \sum_{i=1}^{N-1} \sum_{j=i+1}^{N} c_i c_j\, u(x_i, x_j) . $$ {#eq:cov-law}
Đây là định luật lan truyền độ bất định cho các đại lượng đầu vào tương quan [@jcgm2008gum]. Tổng thứ nhất chính là định luật của Chương 6. Tổng thứ hai có một số hạng chéo cho mỗi cặp đầu vào. Với @eq:cov-r, mỗi số hạng chéo là $2 c_i c_j\, r(x_i, x_j)\, u(x_i)\, u(x_j)$. Mô hình có $N$ đầu vào thì có $N(N-1)/2$ cặp, nên ba đầu vào có ba số hạng chéo và sáu đầu vào có mười lăm.

Khác với bình phương, số hạng chéo có dấu. Khi $c_i c_j$ và $u(x_i, x_j)$ cùng dấu, nó dương và làm độ bất định lớn thêm. Khi chúng trái dấu, nó làm độ bất định nhỏ đi. Vậy sai số chung có thể làm kết quả xấu đi hoặc tốt lên. Điều nào xảy ra là tùy cách mô hình dùng hai đầu vào.

Định luật đúng với các điều kiện của @sec:prp-law, trừ một điều kiện. Mô hình phải sát mặt phẳng tiếp tuyến trong phạm vi các độ bất định, và ta lấy đạo hàm tại các ước lượng. Các đầu vào không cần độc lập, nhưng cặp nào cũng phải có hiệp phương sai. Bỏ sót một hiệp phương sai tức là đặt nó bằng không.

## Một tổng và một hiệu

Mô hình đơn giản nhất có hai đầu vào cho thấy cả hai dấu. Với $y = x_1 + x_2$, cả hai hệ số đều là $+1$. Với $y = x_1 - x_2$, chúng là $+1$ và $-1$. Vậy
$$ u^2(x_1 \pm x_2) = u^2(x_1) + u^2(x_2) \pm 2\, u(x_1, x_2) . $$ {#eq:cov-sum-difference}
Với dấu trừ, đây là @eq:msr-u-difference-shared của Chương 1, nay đã được suy ra. Xét hiệp phương sai dương. Khi đó tổng nhận sai số chung hai lần, còn hiệu thì mất hẳn nó. Tại $r = 1$ và $u(x_1) = u(x_2)$, hiệu không còn chút độ bất định nào. Nói chung, độ bất định của tổng hay hiệu nằm giữa $\lvert u(x_1) - u(x_2) \rvert$ và $u(x_1) + u(x_2)$. Hai đầu mút ấy đạt được tại $r = \mp 1$ và $r = \pm 1$. @fig:cov-sum-difference vẽ cả hai theo $r$.

::: figure fig:cov-sum-difference {fig=f2-07-sum-difference width=1 interactive=sum-difference}
Độ bất định chuẩn của tổng và của hiệu của hai chiều dài trên một thước dây, $u(L_1) = \qty{1.418}{mm}$ và $u(L_2) = \qty{0.971}{mm}$, theo hệ số tương quan $r$ của chúng từ $-1$ đến $1$. Tổng tăng từ 0,446 mm đến 2,389 mm và hiệu giảm theo cách tương tự. Hai đường cắt nhau tại $r = 0$, ở 1,719 mm. Các chấm tại $r = 0{,}930$ đánh dấu thước dây: 2,348 mm với tổng và 0,627 mm với hiệu.
:::

::: example ex:cov-tape (Tổng và hiệu của hai chiều dài trên một thước dây)
Với thước dây của @sec:cov-shared-error, cái kệ đọc được $L_1 = \qty{1.200}{m}$ và cái hộp $L_2 = \qty{0.800}{m}$, với $u(L_1) = \qty{1.41774}{mm}$, $u(L_2) = \qty{0.97125}{mm}$ và $u(L_1, L_2) = \qty{1.28}{mm^2}$. Tìm độ bất định chuẩn của tổng, tức chiều dài của hai vật đặt cạnh nhau, và của hiệu, tức phần kệ nhô ra khỏi hộp.

*Ước lượng.* Phần lớn mỗi độ bất định là hệ số tỉ lệ chung. Tổng là 2 m, đọc trên một thước dây biết đến 0,12 phần trăm, tức gần 2,3 mm. Hiệu là 0,4 m, với khoảng 0,5 mm từ thước dây và 0,4 mm từ hai số đọc, gộp lại gần 0,6 mm.

*Giải.* Theo @eq:cov-sum-difference,
$$ u(L_1 + L_2) = \sqrt{1.41774^2 + 0.97125^2 + 2 \times 1.28}\ \mathrm{mm} = \qty{2.348}{mm} , $$
$$ u(L_1 - L_2) = \sqrt{1.41774^2 + 0.97125^2 - 2 \times 1.28}\ \mathrm{mm} = \qty{0.627}{mm} . $$
Nếu không có hiệp phương sai, cả hai đều sẽ là $\qty{1.719}{mm}$. Tổng sẽ nhỏ đi 27 phần trăm và hiệu lớn gấp 2,7 lần.

*Kiểm tra.* Viết các sai số của tổng và của hiệu từ @eq:cov-tape-errors. Tổng có $2{,}000\ \mathrm{m} \times \delta_k + \varepsilon_1 + \varepsilon_2$, nên độ bất định của nó là căn của $(2000 \times 0{,}0011547)^2 + 2 \times 0{,}3^2$ tính bằng mm², tức 2,348 mm. Hiệu có $0{,}400\ \mathrm{m} \times \delta_k + \varepsilon_1 - \varepsilon_2$, và các bước như trên cho 0,627 mm. Thực chất, hiệu được đọc như một chiều dài 0,4 m trên thước dây. @fig:cov-histograms cho thấy 10 000 thước dây mô phỏng.
:::

::: figure fig:cov-histograms {fig=f2-07-histograms width=1}
Biểu đồ tần suất của các sai số của tổng và của hiệu của hai chiều dài với 10 000 thước dây mô phỏng cùng một loại, tính bằng mm. (a) Tổng: một biểu đồ rộng với độ lệch chuẩn 2,353 mm. (b) Hiệu, trên cùng trục: một đỉnh hẹp với độ lệch chuẩn 0,628 mm. Đường nét đứt trong mỗi hình là đường cong chuẩn với độ lệch chuẩn từ @eq:cov-sum-difference, 2,348 mm và 0,627 mm.
:::

## Hiệu của các số đọc trên một dụng cụ

Dấu trừ giải thích một thói quen của các phòng thí nghiệm tốt. Muốn so sánh hai vật, họ đọc cả hai trên cùng một dụng cụ, trong khoảng thời gian gần nhau. Vì sao? Khi đó các sai số chung của hai số đọc triệt tiêu trong hiệu.

Các nhiệt kế của @ex:cov-thermometers cho thấy cách này lợi đến đâu. Hiệu của chúng, độ lệch của B so với A, là $\bar{A} - \bar{B} = \qty{0.17833}{K}$. Với hiệp phương sai,
$$ u(\bar{A} - \bar{B}) = \sqrt{0.043179^2 + 0.045074^2 - 2 \times 0.00193}\ \mathrm{K} = \qty{0.0060}{K} . $$
Nếu coi là độc lập, các giá trị trung bình sẽ cho $\qty{0.0624}{K}$, lớn gấp mười lần. Sự trôi của bể có trong cả hai cột của @fig:cov-thermometers, và hiệu loại bỏ nó. Bạn có thể kiểm tra kết quả theo cách khác. Lấy sáu hiệu của các cặp, 0,20; 0,17; 0,17; 0,19; 0,18 và 0,16 °C, và tìm sai số chuẩn của giá trị trung bình của chúng (@eq:rep-standard-error). Nó cũng là $\qty{0.0060}{K}$. Hai cách cho kết quả trùng nhau hoàn toàn với các số đọc theo cặp, vì hiệp phương sai chính là cái mà cột các hiệu giữ lại.

Nhưng hiệu chỉ triệt tiêu phần mà hai số đọc có chung. Giả sử A đã được hiệu chuẩn theo nhiệt kế chuẩn của bể. Khi đó sai số của nhiệt kế chuẩn nằm trong A mà không có trong B, nên nó vẫn còn. Hiệp phương sai cho bạn biết phần nào mất đi.

::: check chk:cov-law
1. Hai ước lượng có $u(x_1) = u(x_2) = 1$ và $r = 0{,}8$. Tìm độ bất định chuẩn của tổng và của hiệu của chúng.
2. Với $y = 2x_1 - 3x_2$, hãy viết số hạng chéo của @eq:cov-law.
3. Với thước dây, tổng phải được đọc một lần trên chiều dài bao nhiêu để có cùng độ bất định từ hệ số tỉ lệ như $L_1 + L_2$?
:::

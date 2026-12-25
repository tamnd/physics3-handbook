---
title: Vì sao các sai số bù trừ nhau một phần
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/04-fer-errors-cancel.md
source_hash: "7e039e7f"
translator: agent:f1
reviewed_by: ""
---

Ước lượng số thợ lên dây đã nhân bốn giá trị đoán. Nếu mỗi giá trị đoán có thể sai theo một hệ số riêng, có vẻ như đáp số có thể sai bằng tích của bốn hệ số đó. Trường hợp xấu nhất đúng là lớn như vậy. Nhưng trường hợp xấu nhất cần mọi giá trị đoán đều sai về cùng một phía, và điều đó hiếm. Phần lớn thời gian, có giá trị đoán quá lớn và có giá trị đoán quá nhỏ, và sai số của chúng bù trừ nhau một phần. Mục này cho một con số cụ thể về mức bù trừ đó.

## Độ trải của một giá trị đoán

Cho mỗi giá trị đoán giá trị $x$ của nó, trung bình nhân của hai cận $a$ và $b$, và đo độ bất định của nó trên thang logarit. Độ trải của giá trị đoán là
$$ s = \tfrac12 \ln\frac{b}{a} , $$ {#eq:fer-spread}
một nửa khoảng cách từ $\ln a$ đến $\ln b$. **Hệ số bất định** của giá trị đoán là $f = \mathrm{e}^{s} = \sqrt{b/a}$. Giá trị thật nằm giữa $x/f$ và $x f$, và trong chương này khoảng đó là khoảng mà bạn dám cược hai ăn một.

Phép cược hai ăn một là cầu nối với thống kê. Hãy coi sai số của giá trị đoán, $\ln(\text{giá trị thật}) - \ln x$, là một biến ngẫu nhiên có trung bình bằng không và độ lệch chuẩn $s$. Nếu nó có phân bố chuẩn, nó nằm trong phạm vi một độ lệch chuẩn quanh không với xác suất 0,68, khoảng hai ăn một. Vậy $s$ là độ lệch chuẩn của giá trị đoán trên thang logarit. Các quy tắc cho độ lệch chuẩn ở math3:P1, và mục này dùng hai trong số đó.

## Độ trải của một tích

Lấy logarit của một tích $n$ thừa số, $N = x_1 x_2 \cdots x_n$:
$$ \ln N = \ln x_1 + \ln x_2 + \cdots + \ln x_n . $$ {#eq:fer-log-sum}
Logarit biến tích thành tổng (math3:N1, Chương 16). Một thừa số ở mẫu số đi vào với dấu trừ, và một thừa số với lũy thừa $p$ đi vào dưới dạng $p \ln x$. Sai số của các giá trị đoán cộng lại theo cùng cách đó.

Phương sai của một tổng các biến ngẫu nhiên độc lập bằng tổng các phương sai của chúng (math3:P1). Vậy, nếu sai số của các giá trị đoán độc lập với nhau,
$$ s_N = \sqrt{s_1^2 + s_2^2 + \cdots + s_n^2} , \qquad f_N = \mathrm{e}^{s_N} . $$ {#eq:fer-spread-sum}
Quy tắc có ba điều kiện. Sai số của các giá trị đoán phải độc lập: không có hai giá trị đoán nào được có chung một nguyên nhân sai số. Mỗi $s_i$ phải là độ lệch chuẩn của giá trị đoán của nó trên thang logarit, và một khoảng hai ăn một trung thực cho đúng điều đó. Và hệ số bất định $f_N$ lại là một khoảng hai ăn một chỉ khi $\ln N$ có phân bố gần với phân bố chuẩn. Với một tổng của ba sai số trở lên có độ lớn tương tự nhau, điều này gần đúng.

@fig:fer-log-sum cho thấy bốn thừa số của số thợ lên dây trên thang logarit. Mỗi giá trị đoán là một thanh từ $\ln a$ đến $\ln b$. Các thanh cộng lại thành thanh của đáp số, nhưng độ trải của đáp số là căn bậc hai của tổng các bình phương, không phải tổng.

::: figure fig:fer-log-sum {fig=f1-01-log-sum width=1}
Bốn thừa số của @ex:fer-tuners trên thang logarit. Mỗi thanh chạy từ logarit của cận dưới đến logarit của cận trên, với một chấm ở trung bình nhân. Các thanh dưới cùng cho đáp số: thanh ngoài là trường hợp xấu nhất, tổng các nửa độ dài, và thanh trong là căn bậc hai của tổng các bình phương của chúng.
:::

::: example ex:fer-tuner-spread (Độ bất định của số thợ lên dây)
Tìm hệ số bất định của ước lượng $N = 157$ của @ex:fer-tuners.

*Các độ trải.* Hai cận của các thừa số là $1/3$ và $1/2$ với $h$, $1/30$ và $1/10$ với $q$, $0.25$ và $1$ với $t$, và $500$ và $1000$ với $k$. Theo @eq:fer-spread,
$$ s_h = \tfrac12 \ln 1.5 = 0.203, \quad s_q = \tfrac12 \ln 3 = 0.549, \quad s_t = \tfrac12 \ln 4 = 0.693, \quad s_k = \tfrac12 \ln 2 = 0.347 . $$
Dân số đã biết, nên nó không thêm độ trải. Thừa số $k$ ở mẫu số, nhưng độ trải của nó cộng vào theo cùng cách.

*Tổng.* Theo @eq:fer-spread-sum,
$$ s_N = \sqrt{s_h^2 + s_q^2 + s_t^2 + s_k^2} = 0.971 , $$
và hệ số bất định là
$$ f_N = \mathrm{e}^{s_N} = 2.64 . $$
*Khoảng.* Số thợ lên dây nằm giữa $157/2.64 = 59$ và $157 \times 2.64 = 414$, với tỉ lệ cược hai ăn một. Trường hợp xấu nhất, với mỗi giá trị đoán ở cận xấu nhất của nó, là hệ số $\mathrm{e}^{s_h + s_q + s_t + s_k} = 6.0$.
:::

Quy tắc cho biết nên cải thiện thừa số nào. Riêng độ trải của số lần lên dây của một đàn, $s_t = 0.693$, đã cho một nửa phương sai của đáp số: $0.693^2 = 0.480$ trên tổng $0.971^2 = 0.943$. Một giá trị đoán tốt hơn của $h$, thừa số có độ trải nhỏ nhất, hầu như không làm đáp số thay đổi. Hãy xử lí lá có độ trải lớn nhất trước.

## Nhiều thừa số

Sự bù trừ tăng theo số thừa số. Lấy $n$ thừa số, mỗi thừa số có hệ số bất định 3, nên $s = \ln 3$ cho mỗi thừa số. Trường hợp xấu nhất là $3^{n}$. Quy tắc của @eq:fer-spread-sum cho $s_N = \sqrt{n} \ln 3$, nên
$$ f_N = 3^{\sqrt{n}} . $$ {#eq:fer-n-factors}
Với năm thừa số, trường hợp xấu nhất là $3^{5} = 243$, nhưng hệ số bất định là $3^{\sqrt 5} = 11.7$, khoảng 12. @fig:fer-spread-vs-n so sánh hai giá trị này khi $n$ tăng. Độ trải của đáp số tăng theo $n$, nhưng chậm hơn nhiều so với trường hợp xấu nhất.

::: figure fig:fer-spread-vs-n {fig=f1-01-spread-vs-n width=0.8 interactive=fer-cancel}
Hệ số bất định của một tích $n$ thừa số, mỗi thừa số bất định một hệ số 3, trên một trục logarit. Đường cong trên là trường hợp xấu nhất, $3^{n}$. Đường cong dưới là hệ số cho các sai số độc lập, $3^{\sqrt n}$. Ở năm thừa số, chúng bằng 243 và 12.
:::

Bạn có thể thấy quy tắc hoạt động trong một mô phỏng. Rút ngẫu nhiên mỗi giá trị trong bốn giá trị đoán của số thợ lên dây, với logarit của mỗi giá trị có phân bố chuẩn quanh giá trị đoán và có độ trải riêng của nó, rồi tính $N$. Làm như vậy mười nghìn lần. @fig:fer-monte-carlo cho thấy các kết quả. Khoảng hai phần ba trong số đó nằm giữa 59 và 414, như quy tắc nói. Chỉ khoảng một lần chạy trong 15 nằm ngoài trường hợp xấu nhất. Điều đó có thể xảy ra vì mỗi khoảng là một khoảng cược hai ăn một: một lần rút riêng lẻ rơi ra ngoài hai cận của chính nó khoảng một lần trong ba. Đây là một mô phỏng trên máy tính, không phải một lần đếm thợ lên dây.

::: figure fig:fer-monte-carlo {fig=f1-01-monte-carlo width=0.8}
Một mô phỏng của ước lượng số thợ lên dây: 10 000 lần chạy, mỗi lần với bốn giá trị đoán được rút ngẫu nhiên. Biểu đồ cột là của số thợ lên dây, trên một trục logarit. Dải tô màu là khoảng 59 đến 414 theo @eq:fer-spread-sum, và các đường nét đứt là trường hợp xấu nhất. Các số liệu là mô phỏng.
:::

Đây là lí do phương pháp có hiệu quả. Một thừa số đơn lẻ đoán từ con số không thì khó. Một tích của năm thừa số, mỗi thừa số đúng trong phạm vi một hệ số 3, thì đúng trong phạm vi một hệ số khoảng 12, không phải 243. Và khi một thừa số trong chuỗi sai một lượng lớn, các thừa số khác không che giấu nó: sai số đi vào đáp số với cùng hệ số đó, như @sec:fer-first-estimate đã nói.

## Một sai số chung

Quy tắc của @eq:fer-spread-sum cần các sai số độc lập. Hai giá trị đoán có chung một nguyên nhân sai số thì không bù trừ nhau. Lấy một căn phòng hình vuông mà bạn đoán cạnh $L$ của nó một lần. Diện tích sàn là $L \times L$. Hai thừa số của nó là cùng một giá trị đoán, nên khi một thừa số quá lớn thì thừa số kia cũng vậy. Độ trải của $L^2$ là $2 s_L$, không phải $\sqrt{2}\, s_L$.

Với các sai số không độc lập, phương sai của một tổng có thêm một số hạng cho mỗi cặp, hiệp phương sai (math3:P1):
$$ s_N^2 = \sum_i s_i^2 + 2 \sum_{i < j} \rho_{ij}\, s_i s_j . $$ {#eq:fer-spread-cov}
Ở đây $\rho_{ij}$ là hệ số tương quan của sai số của các giá trị đoán $i$ và $j$, từ $-1$ đến $1$. Với các giá trị đoán độc lập, $\rho_{ij} = 0$, và quy tắc trở thành @eq:fer-spread-sum. Với một giá trị đoán dùng hai lần, $\rho = 1$, và hai số hạng cộng lại thành $(s_i + s_j)^2$.

Lấy hai thừa số, mỗi thừa số bất định một hệ số 3. Nếu chúng độc lập, tích bất định một hệ số $3^{\sqrt 2} = 4.7$. Nếu chúng có chung sai số, với $\rho = 1$, tích bất định một hệ số $3^{2} = 9$. @fig:fer-shared-error cho thấy hai trường hợp đó. Một sai số chung cũng có thể bị triệt tiêu. Nếu cùng một giá trị đoán ở cả tử số và mẫu số, với $\rho = 1$ nhưng với dấu ngược nhau trong @eq:fer-log-sum, sai số của nó bị loại khỏi đáp số.

::: figure fig:fer-shared-error {fig=f1-01-shared-error width=1 interactive=fer-shared-error}
Sai số của hai giá trị đoán, mỗi giá trị bất định một hệ số 3, trên thang logarit, trong 400 cặp mô phỏng. (a) Các sai số độc lập: các điểm phủ một đám tròn, và sai số của tích, dọc theo đường chéo, có độ trải $\sqrt 2\, s$. (b) Một sai số chung, $\rho = 1$: các điểm nằm trên một đường thẳng, và độ trải của tích là $2 s$. Các số liệu là mô phỏng.
:::

Cây B của @ex:fer-city-water là một trường hợp sai số chung. Tiết diện của một ống là $\pi d^2/4$, nên giá trị đoán của $d$ đi vào hai lần, với $\rho = 1$. Độ trải của ba giá trị đoán là $s_n = \tfrac12 \ln 4 = 0.693$, $s_d = \tfrac12 \ln 2 = 0.347$ và $s_v = \tfrac12 \ln 3 = 0.549$. Với $d$ được tính hai lần,
$$ s_B = \sqrt{s_n^2 + (2 s_d)^2 + s_v^2} = 1.12 , $$
và cây B bất định một hệ số $\mathrm{e}^{s_B} = 3.1$. Cây A có các độ trải $\tfrac12 \ln 3$ và $\tfrac12 \ln 2$, và bất định một hệ số 1,9. Vậy cây A là ước lượng tốt hơn, và việc hai cây khớp nhau trong phạm vi một hệ số 1,3 nằm sâu trong độ bất định của mỗi cây.

::: estimate est:fer-sand (Số hạt cát trên một bãi biển)
Có bao nhiêu hạt cát trên một bãi biển dài $L = \qty{1}{km}$? Bãi biển rộng 20 đến 100 m và lớp cát dày 1 đến 5 m, nên
$$ W = \sqrt{\qty{20}{m} \times \qty{100}{m}} = \qty{44.7}{m}, \qquad H = \sqrt{\qty{1}{m} \times \qty{5}{m}} = \qty{2.24}{m} . $$
Một hạt cát có đường kính 0,2 đến 1 mm, với trung bình nhân $d = \sqrt{\qty{0.2}{mm} \times \qty{1}{mm}} = \qty{0.447}{mm}$. Hãy coi mỗi hạt là một khối lập phương nhỏ cạnh $d$. Các khe giữa các hạt và hình dạng tròn của một hạt làm đáp số thay đổi ít hơn một hệ số 2. Bãi biển chứa
$$ N = \frac{L W H}{d^3} = 1.1 \times 10^{15} $$
hạt cát. Mỗi giá trị trong ba giá trị đoán có độ trải $s = \tfrac12 \ln 5 = 0.805$, và giá trị đoán của $d$ đi vào ba lần, với $\rho = 1$. Theo @eq:fer-spread-cov,
$$ s_N = \sqrt{2 s^2 + (3 s)^2} = 2.67 , $$
và hệ số bất định là $\mathrm{e}^{s_N} = 14$. Kích thước của một hạt cho 9 trong 11 phần của phương sai. Để cải thiện ước lượng, hãy đo một hạt cát, không phải bãi biển.
:::

Khi bạn vẽ một cây, hãy tìm các lá có chung một nguyên nhân. Hai độ dài của một căn phòng mà bạn đoán từ cùng một trí nhớ là một cặp như vậy. Số hộ và số người trong một hộ cũng vậy, nếu bạn đoán cả hai từ cùng một hình dung về một thị trấn. Những cặp như vậy có $\rho$ dương. Hoặc gộp chúng thành một lá với hai cận riêng của nó, hoặc dùng @eq:fer-spread-cov.

::: check chk:fer-errors-cancel
1. Một thừa số nằm giữa 20 và 80. Tìm giá trị của nó, độ trải $s$ và hệ số bất định của nó.
2. Một ước lượng nhân ba thừa số độc lập, bất định các hệ số 2, 2 và 4. Tìm hệ số bất định của tích, và trường hợp xấu nhất.
3. Thể tích của một khối lập phương là $L^3$, với $L$ bất định một hệ số 1,5. Thể tích bất định một hệ số bao nhiêu? Vì sao nó không phải là $1.5^{\sqrt 3}$?
:::

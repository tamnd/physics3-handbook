---
title: "Thí nghiệm: cân các giọt"
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/05-phe-drops-lab.md
source_hash: "8e7c6c24"
translator: agent:f1
reviewed_by: ""
---

Định luật Tate ở @sec:phe-capillary cho khối lượng của một giọt từ bán kính của đầu ống và sức căng mặt ngoài. Một giọt quá nhẹ đối với một cái cân nhà bếp, nhưng 100 giọt thì không. Trong thí nghiệm này bạn cân các giọt nước và các giọt nước xà phòng từ cùng một ống nhỏ giọt. Bạn kiểm tra định luật, tỉ số của hai sức căng mặt ngoài và kích thước của một giọt so với $\ell_\mathrm{c}$.

::: lab lab:phe-drop-mass (Cân các giọt) {kind=home kit=kitchen}
*Mục tiêu.* Tìm khối lượng của một giọt nước và của một giọt nước xà phòng từ cùng một đầu ống. So sánh mỗi giá trị với định luật Tate, và so sánh tỉ số của hai khối lượng với tỉ số của các sức căng mặt ngoài.

*Dụng cụ.* Một ống nhỏ giọt, tốt nhất bằng thủy tinh, hoặc một bơm tiêm 5 mL hay 10 mL không có kim. Một cái cân nhà bếp; một cái cân đọc được 0,01 g tốt hơn một cái cân đọc 1 g. Một cái cốc nhỏ, một cốc nước, nước rửa bát, một cây thước hoặc một thước kẹp.

*Các bước.*

1. Đo đường kính ngoài của đầu ống bằng thước hoặc thước kẹp, rồi chia đôi để được $r$. Nước làm ướt thủy tinh tới mép ngoài của đầu ống. Trên một đầu ống bằng nhựa, giọt có thể treo từ một vòng nhỏ hơn, nên hãy ghi lại loại đầu ống.
2. Đặt cốc lên cân và chỉnh cân về không, như trong @fig:phe-lab-setup.
3. Đổ đầy nước vào ống nhỏ giọt. Giữ ống thẳng đứng trên cốc, và bóp chậm để các giọt hình thành từng giọt một, khoảng một giọt mỗi giây.
4. Đếm 100 giọt vào cốc. Đọc số trên cân.
5. Đổ cốc và lau khô, rồi làm lại các bước 2 đến 4 thêm hai lần.
6. Trộn một giọt nước rửa bát vào một cốc nước. Tráng ống nhỏ giọt bằng nước xà phòng này, rồi làm các bước 2 đến 5 với nó.
7. Chia mỗi số đọc cho 100. Tìm giá trị trung bình và độ phân tán của ba giá trị cho mỗi chất lỏng.

::: safety
Nước rửa bát không dùng để ăn hay uống. Rửa sạch ống nhỏ giọt sau thí nghiệm, và không dùng nó cho thuốc hay thức ăn.
:::
:::

::: figure fig:phe-lab-setup {fig=f1-11-lab-setup width=0.8}
Cách bố trí của @lab:phe-drop-mass. Một ống nhỏ giọt được giữ thẳng đứng trên một cái cốc đặt trên cân nhà bếp, và các giọt rơi vào cốc từng giọt một. Hình nhỏ cho thấy đầu ống, với bán kính ngoài $r$ của nó. Không theo tỉ lệ.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong mục này là mô phỏng, không phải đo thật, nên hãy dùng số đọc của chính bạn. Chúng được lấy từ một đầu ống thủy tinh có đường kính ngoài 2,6 mm. Các giọt có 0,62 khối lượng của định luật Tate với nước, và 0,64 với nước xà phòng, với một độ phân tán nhỏ được viết bằng tay. Cân đọc tới 0,01 g.

| Chất lỏng | Lần 1 (g) | Lần 2 (g) | Lần 3 (g) | Một giọt (mg) |
| --- | --- | --- | --- | --- |
| nước | 3,71 | 3,82 | 3,75 | $37.6 \pm 0.3$ |
| nước xà phòng | 1,58 | 1,63 | 1,60 | $16.0 \pm 0.15$ |

Giá trị sau mỗi dấu $\pm$ là sai số chuẩn của giá trị trung bình của ba lần đo, chia cho 100. Độ phân tán của các lần đo, lên tới khoảng 0,05 g, lên tới năm lần bước của cân. Vậy việc đếm giọt và tốc độ bóp ống quan trọng hơn cái cân.

Định luật Tate với $r = \qty{1.3}{mm}$ cho $2\pi r\gamma/g = \qty{60.6}{mg}$ với nước và 25,0 mg với nước xà phòng có $\gamma = \qty{0.030}{N/m}$. @fig:phe-lab-data so sánh chúng với các số đọc. Cả hai giọt thật đều nhẹ hơn, theo các hệ số 0,62 và 0,64. Đây là phần của giọt còn lại trên đầu ống khi cổ giọt đứt, như @sec:phe-capillary đã nói. Hệ số này gần như giống nhau với hai chất lỏng, nên nó triệt tiêu trong tỉ số của chúng.

::: figure fig:phe-lab-data {fig=f1-11-lab-data width=0.8}
Khối lượng của một giọt nước và của một giọt nước xà phòng từ các số đọc mô phỏng của mục này, theo sức căng mặt ngoài của chất lỏng. Mỗi điểm là giá trị trung bình của ba lần đo 100 giọt, với một thanh một sai số chuẩn. Đường nét đứt là định luật Tate cho đầu ống bán kính 1,3 mm, còn đường liền là 0,62 lần định luật Tate.
:::

Tỉ số của các khối lượng là
$$ \frac{\qty{16.0}{mg}}{\qty{37.6}{mg}} = 0.426 \pm 0.005 . $$
Theo định luật Tate, nó là tỉ số của các sức căng mặt ngoài, $0.030/0.0728 = 0.41$. Với $\gamma = \qty{0.0728}{N/m}$ cho nước, các số đọc cho $\gamma = \qty{0.031}{N/m}$ cho nước xà phòng. Đây là **phương pháp trọng lượng giọt** để đo sức căng mặt ngoài. Bạn so sánh một chất lỏng với nước từ cùng một đầu ống, và hệ số chưa biết triệt tiêu.

Cuối cùng là kích thước. Một giọt nước 37,6 mg có thể tích $\qty{37.7}{mm^3}$. Nếu là một quả cầu, nó có bán kính 2,08 mm, nhỏ hơn một chút so với $\ell_\mathrm{c} = \qty{2.7}{mm}$. Một giọt treo từ một đầu ống được giữ bởi mặt ngoài của nó, nên nó không thể lớn vượt xa độ dài mao dẫn.

## Các giọt của chính bạn có thể cho gì

Một ống nhỏ giọt bằng nhựa thường cho các giọt nhẹ hơn mức mà bán kính ngoài của nó cho biết, vì nước không làm ướt nhựa tới mép ngoài. Khi đó bán kính trong định luật Tate nhỏ hơn, và bạn có thể tìm nó từ các giọt nước của bạn. Nước xà phòng có thể cho các giọt nặng hơn mức mà sức căng mặt ngoài lúc đứng yên của nó cho biết. Xà phòng cần một ít thời gian để tới một mặt ngoài mới. Một giọt hình thành trong một giây có thể có sức căng mặt ngoài trên 0,03 N/m. Hãy để các giọt hình thành chậm hơn và xem khối lượng có giảm không. Một đầu ống lớn hơn cho các giọt lớn hơn, gần như tỉ lệ với $r$, như @exr:phe-tate-fit cho thấy.

::: check chk:phe-drops-lab
1. 100 giọt của một chất lỏng nặng 2,45 g. Hãy tìm khối lượng của một giọt.
2. Từ cùng một đầu ống, các giọt nước có 37,6 mg và các giọt của một chất lỏng thứ hai có 23,0 mg. Hãy tìm sức căng mặt ngoài của chất lỏng thứ hai, nếu khối lượng riêng của nó gần bằng của nước.
3. Vì sao tỉ số của hai khối lượng là một phép kiểm tra định luật Tate tốt hơn từng khối lượng riêng lẻ?
:::

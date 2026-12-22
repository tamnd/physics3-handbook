---
title: Định luật bình phương-lập phương
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/01-scl-square-cube.md
source_hash: "c9b03c55"
translator: agent:f1
reviewed_by: ""
---

Năm 1638 Galileo xuất bản cuốn *Hai khoa học mới* (*Two New Sciences*). Khoa học thứ nhất trong hai khoa học đó là sức bền của vật liệu. Trong Ngày thứ hai của cuốn sách, ông lập luận về cây cối và động vật. Tự nhiên không thể làm chúng có kích thước bất kì từ cùng một vật liệu và với cùng một hình dạng. Một động vật lớn cần những chiếc xương dày hơn theo tỉ lệ so với xương của một động vật nhỏ [@galilei1914]. Mục này cho quy tắc hình học nằm sau lập luận của ông.

## Diện tích và thể tích

Lấy một vật và làm cho mọi độ dài của nó lớn hơn cùng một hệ số $\lambda$, với các góc giữ nguyên. Sự thay đổi kích thước này là **tỉ lệ đẳng cự**: vật giữ nguyên hình dạng của nó. Một hình lập phương cạnh $s$ có diện tích $6s^{2}$ và thể tích $s^{3}$. Các hình lập phương cạnh 1, 2 và 3 có diện tích 6, 24 và 54, và thể tích 1, 8 và 27 (@fig:scl-cubes).

::: figure fig:scl-cubes {fig=f1-07-cubes width=1 interactive=scl-square-cube}
Các hình lập phương cạnh 1, 2 và 3, mỗi hình làm từ các hình lập phương cạnh 1. Dưới mỗi hình lập phương: diện tích, thể tích và diện tích chia cho thể tích của nó.
:::

Điều này đúng cho mọi hình dạng, không chỉ cho các hình lập phương. Cắt vật thành các hình lập phương nhỏ. Với tỉ lệ đẳng cự, mỗi hình lập phương nhỏ trở thành một hình lập phương lớn hơn $\lambda$ lần. Vậy mỗi phần của bề mặt tăng $\lambda^{2}$ lần và mỗi phần của thể tích tăng $\lambda^{3}$ lần. Với một vật có kích thước $L$ và một hình dạng cố định, diện tích $A$ và thể tích $V$ của nó tuân theo **định luật bình phương-lập phương**:
$$ A \propto L^{2} , \qquad V \propto L^{3} , \qquad \frac{A}{V} \propto \frac{1}{L} . $$ {#eq:scl-square-cube}
Kích thước $L$ có thể là bất kì độ dài nào của vật, như chiều cao hay chiều rộng của nó. Lí do là với tỉ lệ đẳng cự mọi độ dài thay đổi cùng một hệ số. Định luật có hai điều kiện. Hình dạng giữ nguyên, và diện tích và thể tích là của một vật, không phải của một vật lớn lên bằng các phần mới. Với một vật làm từ một vật liệu, khối lượng $M$ và trọng lượng $Mg$ tăng theo $V$, nên $L \propto M^{1/3}$ và $A \propto M^{2/3}$.

## Bề mặt chia cho thể tích

Phần cuối của @eq:scl-square-cube là phần có nhiều hệ quả nhất. Một vật nhỏ có nhiều bề mặt so với thể tích của nó, và một vật lớn có ít. Nhiều quá trình đi qua một bề mặt nhưng tác dụng lên một thể tích. Nhiệt rời một vật qua da của nó, thức ăn và ôxi vào một tế bào qua màng của nó, và không khí đẩy lên bề mặt của một vật đang rơi. Với mỗi quá trình, tỉ số $A/V$ quyết định quá trình nhanh đến đâu cho mỗi đơn vị thể tích.

@fig:scl-sv cho $A/V$ của một hình lập phương theo cạnh của nó, từ kích thước của một vi khuẩn đến kích thước của một con cá voi. Đường thẳng có độ dốc $-1$ trên các trục logarit. Giữa vi khuẩn và cá voi, $A/V$ thay đổi hơn $10^{7}$ lần.

::: figure fig:scl-sv {fig=f1-07-sv width=1}
Diện tích chia cho thể tích của một hình lập phương theo cạnh của nó, trên các trục logarit. Các dấu nằm ở kích thước của bốn vật trên thang Reynolds của Chương 6.
:::

::: example ex:scl-ice (Một viên đá lớn hay nhiều viên đá nhỏ)
Một cốc nước cần 1 lít đá. Bạn có thể dùng một viên đá lập phương cạnh 10 cm, hoặc 1000 viên cạnh 1 cm. Tìm diện tích của đá trong hai trường hợp. Trường hợp nào làm lạnh cốc nước nhanh hơn?

*Một viên.* $A = 6 \times (\qty{0.10}{m})^{2} = \qty{0.060}{m^2}$.

*Nhiều viên.* $A = 1000 \times 6 \times (\qty{0.010}{m})^{2} = \qty{0.60}{m^2}$.

*Ý nghĩa.* Thể tích như nhau, nhưng các viên nhỏ có diện tích gấp 10 lần, đúng bằng số lần cạnh nhỏ hơn. Nhiệt đi vào đá qua bề mặt của nó, nên lúc đầu các viên nhỏ lấy nhiệt từ cốc nước nhanh hơn khoảng 10 lần. Chúng cũng tan sớm hơn. Điều kiện là các viên nhỏ không chạm vào nhau và nước chảy quanh tất cả các viên.
:::

## Một số mũ tỉ lệ

Khi một đại lượng $Y$ của một vật thay đổi theo kích thước của nó như một lũy thừa,
$$ Y \propto L^{\alpha} , $$ {#eq:scl-exponent}
lũy thừa $\alpha$ là **số mũ tỉ lệ** của $Y$ theo $L$. Với tỉ lệ đẳng cự, diện tích có $\alpha = 2$, thể tích và khối lượng có $\alpha = 3$, và $A/V$ có $\alpha = -1$. Từ hai vật có kích thước $L_1$ và $L_2$, số mũ là
$$ \alpha = \frac{\log(Y_2/Y_1)}{\log(L_2/L_1)} . $$ {#eq:scl-exponent-two}
Từ nhiều vật, $\alpha$ là độ dốc của đường thẳng của $\log Y$ theo $\log L$, tìm bằng bình phương tối thiểu như ở Chương 4. Một số mũ theo khối lượng bằng một phần ba số mũ theo độ dài, vì $L \propto M^{1/3}$. Vậy diện tích có số mũ $\frac{2}{3}$ theo khối lượng.

Các vật thật ít khi giữ hình dạng của chúng trên một khoảng kích thước lớn. Khi đó số mũ đo được khác số mũ của tỉ lệ đẳng cự, và hiệu của chúng cho thấy hình dạng thay đổi như thế nào. Chương 8 xét trường hợp này cho các động vật.

::: check chk:scl-square-cube
1. Một mô hình của một bức tượng nhỏ hơn bức tượng 5 lần theo mỗi độ dài. Mô hình cần 0,20 lít sơn. Bức tượng cần bao nhiêu sơn?
2. Một người lớn và một đứa trẻ có cùng hình dạng, với chiều cao 1,80 m và 1,20 m. Tìm tỉ số khối lượng của họ.
3. Một tế bào cạnh 20 µm lớn lên đến cạnh 40 µm với cùng hình dạng. Diện tích chia cho thể tích của nó thay đổi bao nhiêu lần?
:::

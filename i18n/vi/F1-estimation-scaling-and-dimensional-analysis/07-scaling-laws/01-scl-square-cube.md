---
title: Định luật bình phương-lập phương
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/01-scl-square-cube.md
source_hash: "103efd38"
translator: agent:f1
reviewed_by: ""
---

Vì sao không thể làm một cái cây hay một con ngựa lớn gấp đôi theo mọi chiều? Galileo đặt câu hỏi này năm 1638 trong cuốn *Hai khoa học mới* (*Two New Sciences*), mà khoa học thứ nhất là sức bền vật liệu. Ở Ngày thứ hai, ông lập luận rằng tự nhiên không thể làm cây cối hay động vật to bao nhiêu cũng được từ cùng vật liệu và cùng hình dạng. Con vật lớn cần xương dày hơn theo tỉ lệ so với con vật nhỏ [@galilei1914]. Đằng sau lập luận ấy là một quy tắc hình học, và mục này trình bày quy tắc đó.

## Diện tích và thể tích

Hãy làm mọi độ dài của một vật lớn lên cùng hệ số $\lambda$ mà giữ nguyên các góc. Vật vẫn giữ hình dạng, và cách đổi kích thước này gọi là **tỉ lệ đẳng cự**. Ta bắt đầu với hình lập phương vì tính toán dễ. Hình lập phương cạnh $s$ có diện tích $6s^{2}$ và thể tích $s^{3}$. Thế nên các hình lập phương cạnh 1, 2 và 3 có diện tích 6, 24 và 54, còn thể tích là 1, 8 và 27 (@fig:scl-cubes).

::: figure fig:scl-cubes {fig=f1-07-cubes width=1 interactive=scl-square-cube}
Các hình lập phương cạnh 1, 2 và 3, mỗi hình làm từ các hình lập phương cạnh 1. Dưới mỗi hình lập phương: diện tích, thể tích và diện tích chia cho thể tích của nó.
:::

Điều này chỉ đúng với hình lập phương thôi sao? Không. Hãy cắt một vật bất kì thành những hình lập phương nhỏ rồi phóng to vật. Mỗi hình lập phương nhỏ thành hình lập phương lớn hơn $\lambda$ lần. Vậy mỗi mẩu bề mặt tăng $\lambda^{2}$ lần, còn mỗi mẩu thể tích tăng $\lambda^{3}$ lần. Với vật kích thước $L$ có hình dạng cố định, ta được **định luật bình phương-lập phương** cho diện tích $A$ và thể tích $V$:
$$ A \propto L^{2} , \qquad V \propto L^{3} , \qquad \frac{A}{V} \propto \frac{1}{L} . $$ {#eq:scl-square-cube}
Có thể lấy $L$ là bất kì độ dài nào của vật, chiều cao hay chiều rộng đều được, vì mọi độ dài đổi cùng một hệ số. Định luật đúng khi hình dạng giữ nguyên. Nó áp dụng cho diện tích và thể tích của một vật, chứ không cho vật lớn lên nhờ thêm phần mới. Nếu vật làm từ một vật liệu thì khối lượng $M$ và trọng lượng $Mg$ tăng theo $V$. Khi đó $L \propto M^{1/3}$ và $A \propto M^{2/3}$.

## Bề mặt chia cho thể tích

Trong ba phần của @eq:scl-square-cube, phần cuối có nhiều hệ quả nhất. Vật nhỏ có nhiều bề mặt so với thể tích, còn vật lớn thì có ít. Điều đó quan trọng vì nhiều quá trình đi qua bề mặt nhưng tác dụng lên thể tích. Nhiệt thoát ra qua da, thức ăn và ôxi vào tế bào qua màng, còn không khí đẩy lên bề mặt vật đang rơi. Trong mỗi trường hợp, tỉ số $A/V$ quyết định quá trình nhanh đến đâu trên mỗi đơn vị thể tích.

Hiệu ứng này lớn cỡ nào? @fig:scl-sv vẽ $A/V$ của hình lập phương theo cạnh, từ cỡ vi khuẩn đến cỡ cá voi. Trên các trục logarit, đường thẳng có độ dốc $-1$, và giữa hai đầu $A/V$ thay đổi hơn $10^{7}$ lần.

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

Diện tích và thể tích là hai trường hợp của một quy luật chung. Khi đại lượng $Y$ của vật thay đổi theo kích thước dưới dạng lũy thừa,
$$ Y \propto L^{\alpha} , $$ {#eq:scl-exponent}
thì lũy thừa $\alpha$ là **số mũ tỉ lệ** của $Y$ theo $L$. Với tỉ lệ đẳng cự, diện tích có $\alpha = 2$, thể tích và khối lượng có $\alpha = 3$, còn $A/V$ có $\alpha = -1$. Chỉ cần hai vật có kích thước $L_1$ và $L_2$ là tìm được nó:
$$ \alpha = \frac{\log(Y_2/Y_1)}{\log(L_2/L_1)} . $$ {#eq:scl-exponent-two}
Khi có nhiều vật, $\alpha$ là độ dốc của đường thẳng $\log Y$ theo $\log L$, tìm bằng bình phương tối thiểu như ở Chương 4. Vì $L \propto M^{1/3}$ nên số mũ theo khối lượng bằng một phần ba số mũ theo độ dài. Vậy diện tích có số mũ $\frac{2}{3}$ theo khối lượng.

Vật thật ít khi giữ được hình dạng trên một khoảng kích thước lớn. Khi đó số mũ đo được khác với số mũ của tỉ lệ đẳng cự, và độ chênh cho biết hình dạng thay đổi ra sao. Chương 8 lần theo manh mối này ở động vật.

::: check chk:scl-square-cube
1. Một mô hình của một bức tượng nhỏ hơn bức tượng 5 lần theo mỗi độ dài. Mô hình cần 0,20 lít sơn. Bức tượng cần bao nhiêu sơn?
2. Một người lớn và một đứa trẻ có cùng hình dạng, với chiều cao 1,80 m và 1,20 m. Tìm tỉ số khối lượng của họ.
3. Một tế bào cạnh 20 µm lớn lên đến cạnh 40 µm với cùng hình dạng. Diện tích chia cho thể tích của nó thay đổi bao nhiêu lần?
:::

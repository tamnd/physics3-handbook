---
title: Phương pháp Rayleigh
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/02-dan-rayleigh.md
source_hash: "df2d39fa"
translator: agent:f1
reviewed_by: ""
---

Lập luận của @sec:dan-pendulum dùng được cho nhiều bài toán. **Phân tích thứ nguyên** tìm ra dạng của một định luật từ thứ nguyên của các đại lượng trong đó. Lord Rayleigh dùng phương pháp này thường xuyên và kêu gọi các nhà vật lí khác dùng nó [@rayleigh1915], nên dạng đầu tiên của nó mang tên ông. **Phương pháp Rayleigh** có bốn bước.

1. Liệt kê đại lượng bạn cần tìm, và các đại lượng mà nó phụ thuộc vào. Viết thứ nguyên của mỗi đại lượng.
2. Viết đại lượng cần tìm thành một số thuần túy $C$ nhân với một tích các lũy thừa của các đại lượng kia, với các số mũ chưa biết.
3. Cho thứ nguyên của hai vế bằng nhau. Mỗi thứ nguyên cơ bản cho một phương trình tuyến tính của các số mũ.
4. Giải các phương trình, và viết định luật với hằng số $C$.

Phương pháp có các điều kiện. Danh sách phải chứa mọi đại lượng có ảnh hưởng và không chứa gì thêm. Các phương trình phải có một nghiệm duy nhất: số phương trình độc lập bằng số số mũ. Khi danh sách có nhiều đại lượng hơn thế, nghiệm có các số mũ tự do, và Chương 5 xét trường hợp đó.

## Các phương trình dưới dạng một bảng

Bước 3 là một hệ phương trình tuyến tính nhỏ. Viết các số mũ của các thứ nguyên cơ bản của mỗi đại lượng thành một cột, như ở Chương 3. Các cột của các đại lượng trong danh sách tạo thành một bảng, và cột của đại lượng cần tìm là vế phải. Với con lắc, bảng có các cột của $L$, $m$ và $g$ và vế phải $T$ (@fig:dan-exponents). Mỗi hàng là một phương trình của @ex:dan-pendulum-exponents.

::: figure fig:dan-exponents {fig=f1-04-exponents width=1 interactive=dan-exponents}
Các số mũ của con lắc dưới dạng một hệ phương trình tuyến tính. Mỗi cột chứa các số mũ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$ của một đại lượng, và cột của $T$ là vế phải. Hàng của mỗi thứ nguyên cơ bản là một phương trình, và nghiệm nằm dưới bảng.
:::

Hệ có một nghiệm duy nhất khi bảng vuông và định thức của nó khác không, như math3:A1, Chương 3, cho thấy. Khi đó các số mũ được cố định, và định luật cũng vậy, sai khác $C$.

## Tốc độ âm

Âm là một sóng áp suất trong một chất khí. Tốc độ $c_\text{s}$ của nó có thể phụ thuộc vào áp suất $p$ của chất khí và vào khối lượng riêng $\rho$ của nó. Một chất khí có áp suất cao hơn đẩy lại mạnh hơn, và một chất khí đặc hơn thì chậm chuyển động hơn. Thử $c_\text{s} = C p^{x} \rho^{y}$. Các thứ nguyên là $\dim p = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ và $\dim \rho = \mathsf{M}\mathsf{L}^{-3}$. Ba phương trình là
$$ \mathsf{M}:\ x + y = 0, \qquad \mathsf{L}:\ -x - 3y = 1, \qquad \mathsf{T}:\ -2x = -1 . $$
Vậy $x = \frac{1}{2}$ và $y = -\frac{1}{2}$, và
$$ c_\text{s} = C\sqrt{\frac{p}{\rho}} . $$ {#eq:dan-sound}
Ba phương trình cho hai số mũ là thừa một phương trình, nhưng phương trình thứ ba phù hợp với hai phương trình đầu. Đó là một phép kiểm tra danh sách.

::: example ex:dan-sound (Tốc độ âm của Newton)
Isaac Newton tìm ra @eq:dan-sound với $C = 1$. Hãy tìm tốc độ âm của ông trong không khí khô ở 20 °C và ở $p = \const{atm}$, với $\rho = \qty{1.204}{kg/m^3}$. So sánh nó với tốc độ đo được, 343,4 m/s [@cramer1993].

*Giá trị của Newton.* $\sqrt{p/\rho} = \sqrt{101\,325/1.204} = 290.1$ m/s.

*So sánh.* Tốc độ đo được cao hơn 18 %. Hằng số là $C = 343.4/290.1 = 1.184$.

*Lí do.* Pierre-Simon Laplace thấy rằng một sóng âm nén chất khí quá nhanh nên nhiệt không kịp truyền ra ngoài. Chất khí cứng hơn Newton đã giả định, theo tỉ số $\gamma$ của hai nhiệt dung của chất khí. Khi đó $C = \sqrt{\gamma}$, và với không khí, $\gamma = 1.40$ cho $C = 1.183$.
:::

Phân tích thứ nguyên cho Newton dạng đúng, và hằng số là phần khó. Nó mất một thế kỉ, và cần vật lí mà các thứ nguyên không thấy được: $\gamma$ là một số thuần túy, nên nó có thể ẩn trong $C$. Với một khí lí tưởng, $p/\rho$ tăng tỉ lệ với nhiệt độ tuyệt đối. Vậy tốc độ âm tăng theo căn bậc hai của nhiệt độ tuyệt đối (@fig:dan-sound).

::: figure fig:dan-sound {fig=f1-04-sound width=0.8}
Tốc độ âm trong không khí khô từ 0 °C đến 30 °C, tính bằng công thức của Cramer, so với hai đường thẳng từ @eq:dan-sound. Đường dưới có hằng số 1 của Newton, và đường trên có hằng số $\sqrt{1.40}$ của Laplace. Các điểm nằm trên đường trên.
:::

## Lực cản ở tốc độ cao

Một quả bóng chuyển động nhanh trong không khí. Lực cản $F$ lên nó có thể phụ thuộc vào khối lượng riêng $\rho$ của không khí, tốc độ $v$ của quả bóng và diện tích $A$ của nó vuông góc với dòng khí. Thử $F = C\rho^{x} v^{y} A^{z}$. Các phương trình là $x = 1$ cho $\mathsf{M}$, $-y = -2$ cho $\mathsf{T}$ và $-3x + y + 2z = 1$ cho $\mathsf{L}$. Vậy $y = 2$, $z = 1$, và
$$ F = C \rho v^{2} A . $$
Một quả bóng ở tốc độ gấp đôi chịu lực cản gấp 4 lần. Danh sách bỏ ra ngoài độ nhớt của không khí. Điều đó đúng với một quả bóng nhanh và sai với một quả bóng nhỏ chuyển động chậm, và Chương 5 cho thấy độ nhớt đi vào như thế nào.

::: check chk:dan-rayleigh
1. Một hòn đá rơi không vận tốc đầu qua độ cao $h$. Thời gian rơi $t$ có thể phụ thuộc vào $h$, $g$ và khối lượng $m$ của hòn đá. Tìm dạng của $t$.
2. Vì sao tốc độ âm không thể chỉ phụ thuộc vào áp suất $p$?
3. Trong định luật lực cản, lực cản tăng bao nhiêu lần khi đường kính của quả bóng tăng gấp đôi ở cùng một tốc độ?
:::

---
title: Con lắc không cần phương trình
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/01-dan-pendulum.md
source_hash: "62af2b09"
translator: agent:f1
reviewed_by: ""
---

Một con lắc đơn là một quả nặng nhỏ trên một sợi chỉ nhẹ, dao động trong một mặt phẳng thẳng đứng. Chu kì của nó có thể phụ thuộc vào những đại lượng nào? Hãy lập danh sách trước, và nói vì sao mỗi đại lượng có trong đó.

- Độ dài $L$ của sợi chỉ, từ điểm treo đến tâm của quả nặng, thứ nguyên $\mathsf{L}$.
- Khối lượng $m$ của quả nặng, thứ nguyên $\mathsf{M}$.
- Gia tốc rơi tự do $g$, thứ nguyên $\mathsf{L}\mathsf{T}^{-2}$. Trọng lực kéo quả nặng trở lại, nên nó phải có trong danh sách.
- Biên độ $\theta_0$, góc lớn nhất giữa sợi chỉ và phương thẳng đứng. Nó không có thứ nguyên.

Danh sách bỏ ra ngoài không khí, độ giãn của sợi chỉ và kích thước của quả nặng. Đó là việc chọn một mô hình: một quả nặng nhỏ trên một sợi chỉ không giãn, trong không khí không làm nó chậm đi nhiều. @fig:dan-variables cho thấy danh sách cùng cột số mũ của mỗi đại lượng.

::: figure fig:dan-variables {fig=f1-04-variables width=1}
Chu kì của một con lắc và bốn đại lượng trong danh sách của nó, mỗi đại lượng có cột số mũ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. Cột của biên độ toàn là số 0. Chỉ có $g$ có một thanh ở hàng của $\mathsf{T}$.
:::

## Các số mũ

Thử một tích các lũy thừa, $T = C\, L^{x} m^{y} g^{z}$, trong đó $C$ là một số thuần túy. Biên độ không có thứ nguyên, nên nó không thể thay đổi thứ nguyên của tích. Tạm thời bỏ nó ra ngoài.

::: example ex:dan-pendulum-exponents (Các số mũ của con lắc)
Tìm $x$, $y$ và $z$ để $L^{x} m^{y} g^{z}$ có thứ nguyên của một thời gian.

*Các thứ nguyên.* $\dim(L^{x} m^{y} g^{z}) = \mathsf{L}^{x}\, \mathsf{M}^{y}\, (\mathsf{L}\mathsf{T}^{-2})^{z} = \mathsf{L}^{x+z}\, \mathsf{M}^{y}\, \mathsf{T}^{-2z}$.

*Các phương trình.* Biểu thức này phải bằng $\mathsf{L}^{0}\mathsf{M}^{0}\mathsf{T}^{1}$. Mỗi thứ nguyên cơ bản cho một phương trình:
$$ \mathsf{L}:\ x + z = 0, \qquad \mathsf{M}:\ y = 0, \qquad \mathsf{T}:\ -2z = 1 . $$
*Nghiệm.* $z = -\frac{1}{2}$, nên $x = \frac{1}{2}$, và $y = 0$. Tích là $L^{1/2} g^{-1/2} = \sqrt{L/g}$.

*Kiểm tra.* $\dim\sqrt{L/g} = (\mathsf{L}/\mathsf{L}\mathsf{T}^{-2})^{1/2} = \mathsf{T}$.
:::

Chỉ có khối lượng mang $\mathsf{M}$, nên không đại lượng nào khác có thể khử nó, và số mũ của nó phải bằng không. Khối lượng biến mất. Một quả nặng khối lượng lớn và một quả nặng nhẹ trên hai sợi chỉ cùng độ dài giữ cùng nhịp, và đó là câu trả lời cho dự đoán. Hai con lắc ngắn của @fig:dan-opening có cùng một chu kì vì lí do này.

Biên độ vẫn có thể quay lại, vì mọi hàm của một số thuần túy đều là một số thuần túy. Vậy điều nhiều nhất mà các thứ nguyên nói được là
$$ T = \sqrt{\frac{L}{g}}\; f(\theta_0) , $$ {#eq:dan-pendulum}
trong đó $f$ là một hàm mà các thứ nguyên không cho. Với các dao động nhỏ, chu kì của một con lắc hầu như không thay đổi theo biên độ, nên $f(\theta_0)$ gần bằng một hằng số $C$. Khi đó $T = C\sqrt{L/g}$, và phương pháp đã tìm ra rằng chu kì tăng theo căn bậc hai của độ dài. Một con lắc dài gấp 4 lần có chu kì gấp đôi.

## Hằng số từ một phép đo

Hằng số $C$ là một **hằng số không thứ nguyên**: một số thuần túy mà các thứ nguyên không cho được. Nó có cùng một giá trị cho mọi con lắc đơn dao động nhỏ, nên một phép đo trên một con lắc cho giá trị đó cho tất cả.

::: example ex:dan-pendulum-constant (Hằng số của con lắc)
Một con lắc với $L = \qty{1.000}{m}$ thực hiện 10 dao động nhỏ trong 20,08 s, ở nơi $g = \const{g_n}$. Tìm $C$. Sau đó tìm chu kì của một con lắc dài 0,25 m.

*Hằng số.* Một chu kì là 2,008 s, và $\sqrt{L/g} = 0.31933$ s. Vậy $C = 2.008/0.31933 = 6.288$.

*So sánh.* Phương trình chuyển động của con lắc, trong tập Dao động và sóng (M2), cho $C = 2\pi = 6.283$ với các dao động nhỏ. Giá trị $C$ đo được lớn hơn giá trị đó 0,08 %.

*Con lắc thứ hai.* Với $C = 2\pi$, chu kì cho $L = \qty{0.25}{m}$ là $2\pi\sqrt{0.25/9.80665} = 1.003$ s. Với tỉ số của các độ dài và không cần hằng số nào, $T = 2.008\ \mathrm{s} \times \sqrt{0.25/1.000} = 1.004$ s.
:::

Dòng cuối cho thấy một cách dùng thứ hai của phương pháp. Một tỉ số của hai chu kì không cần hằng số: $T_2/T_1 = \sqrt{L_2/L_1}$. Một định luật có dạng $T = C\sqrt{L/g}$ cho tỉ số giữa mọi chu kì với nhau, và một phép đo cố định thang đo.

::: check chk:dan-pendulum
1. Một con lắc dài 0,50 m có chu kì 1,42 s. Tìm chu kì của một con lắc dài 2,00 m ở cùng nơi đó.
2. Trên Mặt Trăng, $g$ bằng 1,62 m/s². Chu kì của một con lắc ở đó dài hơn trên Trái Đất bao nhiêu lần, nơi $g$ bằng 9,81 m/s²?
3. Chu kì của một con lắc có thể phụ thuộc vào $m/L$ không? Hãy nói vì sao có hoặc vì sao không.
:::

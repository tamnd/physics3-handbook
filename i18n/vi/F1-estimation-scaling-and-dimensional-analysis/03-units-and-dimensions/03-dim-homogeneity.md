---
title: Tính đồng nhất thứ nguyên
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/03-dim-homogeneity.md
source_hash: "6dfb93ef"
translator: agent:f1
reviewed_by: ""
---

Mỗi phương trình của vật lí có **tính đồng nhất thứ nguyên**: mỗi số hạng ở mỗi vế có cùng một thứ nguyên. Lí do nằm ở các đơn vị. Một phương trình đúng phải vẫn đúng khi ta đo độ dài bằng foot thay cho mét. Một phép đổi đơn vị nhân mỗi số hạng với một lũy thừa của thừa số đổi, và số mũ đó là số mũ của $\mathsf{L}$ trong số hạng. Nếu hai số hạng có thứ nguyên khác nhau, phép đổi sẽ nhân chúng với các thừa số khác nhau, và một phương trình đúng khi đo bằng mét sẽ sai khi đo bằng foot. Vậy 3 m + 2 m là 5 m, còn 3 m + 2 s hoàn toàn không phải là một đại lượng.

Quy tắc này cho một phép kiểm tra không cần đến vật lí. Hãy viết thứ nguyên của mỗi số hạng, và nếu một số hạng khác các số hạng còn lại thì phương trình sai. @fig:dim-homogeneity cho thấy phép kiểm tra này trên phương trình của hai ví dụ tiếp theo.

::: example ex:dim-suvat (Kiểm tra một phương trình chuyển động)
Một vật chuyển động trên một đường thẳng với gia tốc không đổi $a$. Tốc độ của nó đi từ $u$ đến $v$ trong khi nó đi được quãng đường $s$, và $v^{2} = u^{2} + 2as$. Hãy kiểm tra rằng phương trình đồng nhất.

*Từng số hạng.* $\dim v^{2} = \dim u^{2} = (\mathsf{L}\mathsf{T}^{-1})^{2} = \mathsf{L}^{2}\mathsf{T}^{-2}$. Thừa số 2 là một số thuần túy, nên $\dim(2as) = \mathsf{L}\mathsf{T}^{-2} \times \mathsf{L} = \mathsf{L}^{2}\mathsf{T}^{-2}$.

*Kết quả.* Ba số hạng có cùng một thứ nguyên, nên phương trình qua được phép kiểm tra.
:::

::: example ex:dim-pendulum-error (Một lỗi tìm ra nhờ thứ nguyên)
Một học sinh viết chu kì của một con lắc có chiều dài $L$ là $T = 2\pi\sqrt{g/L}$. Hãy tìm lỗi.

*Thứ nguyên.* $\dim(g/L) = \mathsf{L}\mathsf{T}^{-2}/\mathsf{L} = \mathsf{T}^{-2}$, nên $\dim\sqrt{g/L} = \mathsf{T}^{-1}$. Vế trái là một thời gian, $\mathsf{T}$. Hai vế khác nhau, nên công thức sai.

*Sửa lỗi.* Phân số bị lộn ngược: $\sqrt{L/g}$ có thứ nguyên $\mathsf{T}$. Công thức đúng cho các dao động nhỏ là $T = 2\pi\sqrt{L/g}$, và với $L = \qty{1.00}{m}$ nó cho 2,01 s. Công thức sai cho 19,7 với cùng con lắc đó, và vì sai thứ nguyên nên con số này không phải là một thời gian tính bằng giây.
:::

::: figure fig:dim-homogeneity {fig=f1-03-homogeneity width=1}
Hai phương trình, với thứ nguyên của mỗi số hạng viết bên dưới nó. Trong $v^{2} = u^{2} + 2as$ cả ba số hạng có $\mathsf{L}^{2}\mathsf{T}^{-2}$. Trong công thức sai của con lắc hai vế khác nhau, và số hạng không khớp có màu nhấn.
:::

## Hàm số cần một số thuần túy

Một số hàm số chỉ nhận một số thuần túy. Hàm mũ là chuỗi $\exp x = 1 + x + x^{2}/2 + \dots$, chuỗi này cộng $x$ với $x^{2}$. Nếu $x$ là 2 s, chuỗi sẽ cộng giây với giây bình phương. Vậy đối số của $\exp$ phải không thứ nguyên, và các đối số của $\ln$, $\sin$ và $\cos$ cũng vậy, vì cùng lí do. Trong $x = A \sin(\omega t)$ tích $\omega t$ là một số thuần túy, nên $\omega$ có thứ nguyên $\mathsf{T}^{-1}$. Trong $N = N_0 \exp(-t/\tau)$ thời gian $t$ được chia cho một thời gian $\tau$. Trong $\ln(p/p_0)$ lôgarit lấy tỉ số của hai áp suất. Lôgarit của 5 m không có nghĩa, nhưng lôgarit của $(5\ \mathrm{m})/(1\ \mathrm{m})$ thì có.

## Điều phép kiểm tra không tìm ra được

Một phương trình đồng nhất vẫn có thể sai. Phương trình $s = ut + at^{2}$ qua được phép kiểm tra, nhưng phương trình đúng cho một gia tốc không đổi từ tốc độ $u$ có $\frac{1}{2}at^{2}$. Một số thuần túy như $\frac{1}{2}$ hay $2\pi$ không có thứ nguyên, nên phép kiểm tra không thấy nó. Phép kiểm tra tìm ra một lũy thừa sai hay một đại lượng bị thiếu. Nó không tìm ra được một số thuần túy sai. Chương 4 biến phép kiểm tra thành một phương pháp tìm một công thức sai khác một số như vậy, phương pháp [[dimensional-analysis>|phân tích thứ nguyên]].

::: check chk:dim-homogeneity
1. Phương trình $x = vt + at^{2}$ có đồng nhất không, với $x$ là một độ dài, $v$ một tốc độ, $a$ một gia tốc và $t$ một thời gian?
2. Hãy kiểm tra thứ nguyên của $E = mc^{2}$.
3. Trong $t/\tau$, $t$ và $v/c$, cái nào có thể là đối số của $\exp$, với $t$ và $\tau$ là thời gian, $v$ và $c$ là tốc độ?
:::

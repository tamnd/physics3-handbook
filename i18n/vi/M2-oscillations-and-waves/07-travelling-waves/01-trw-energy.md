---
title: Năng lượng của một sóng
source: content/M2-oscillations-and-waves/07-travelling-waves/01-trw-energy.md
source_hash: "602fb9c7"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy vẩy một đầu của một sợi dây thừng dài đặt trên sàn: một cái nút bần chạm vào đầu kia nảy lên. Tay bạn ở cách đó mấy mét, và không đoạn dây nào đi từ tay bạn tới cái nút. Mỗi đoạn chỉ lệch sang bên rồi trở về. Âm thanh cũng làm như vậy khi nó làm màng nhĩ của bạn rung. Vậy một sóng có thể thực hiện công ở xa nguồn của nó: nó [mang năng lượng]{.idx key="sóng!năng lượng mang bởi"}. Trong mục này, ta tìm xem một sóng có bao nhiêu năng lượng trên mỗi mét dây.

## Động năng và thế năng

Ta dùng [sợi dây lí tưởng]{.idx key="dây!lí tưởng"} của @sec:weq-string, với mật độ khối lượng dài $\mu$, lực căng $F_\mathrm{T}$ và các độ dốc nhỏ. Hãy lấy đoạn từ $x$ tới $x + \mathrm{d}x$. Khối lượng của nó là $\mu\,\mathrm{d}x$ và vận tốc của nó là $\partial y/\partial t$, nên [động năng]{.idx key="dây!động năng của"} của nó là $\tfrac12\mu\,\mathrm{d}x\,(\partial y/\partial t)^2$. Động năng trên một đơn vị dài là
$$ u_K = \frac12\,\mu\,\left(\frac{\partial y}{\partial t}\right)^2 . $$ {#eq:trw-uk}

[Thế năng]{.idx key="dây!thế năng của"} thì khó thấy hơn. Một sợi dây đứng yên thì thẳng. Một sóng làm nghiêng mỗi đoạn, và một đoạn bị nghiêng dài hơn khoảng $\mathrm{d}x$ mà nó chiếm. Lực căng thực hiện công khi nó kéo giãn đoạn đó, và công này được tích trữ, như trong một lò xo bị kéo giãn.

::: derivation der:trw-energy (Thế năng của một đoạn bị nghiêng)
Khi đứng yên, đoạn dây chiếm khoảng $\mathrm{d}x$. Trong sóng, hai đầu của nó chênh nhau về độ cao một lượng $\mathrm{d}y = (\partial y/\partial x)\,\mathrm{d}x$, nên chiều dài của nó là (@fig:trw-stretch-piece)
$$ \mathrm{d}s = \sqrt{\mathrm{d}x^2 + \mathrm{d}y^2} = \mathrm{d}x\,\sqrt{1 + \left(\frac{\partial y}{\partial x}\right)^2} \approx \mathrm{d}x\left(1 + \frac12\left(\frac{\partial y}{\partial x}\right)^2\right) . $$
Bước cuối dùng $\sqrt{1 + \varepsilon} \approx 1 + \varepsilon/2$ với $\varepsilon$ nhỏ. Vậy đoạn dây dài thêm $\mathrm{d}s - \mathrm{d}x = \tfrac12(\partial y/\partial x)^2\,\mathrm{d}x$. Sợi dây lí tưởng giữ nguyên lực căng $F_\mathrm{T}$ khi nó giãn ra, nên công cần để kéo giãn đoạn dây là $F_\mathrm{T}$ nhân với phần dài thêm này. Công này là thế năng của đoạn dây.
:::

::: lean der:trw-energy
Lean kiểm tra phép suy ra này với $\varepsilon \ge 0$. Nó chỉ ra rằng $\sqrt{1 + \varepsilon} \le 1 + \varepsilon/2$, và sai số $1 + \varepsilon/2 - \sqrt{1 + \varepsilon}$ không vượt quá $\varepsilon^2/8$. Với mọi $F_\mathrm{T}$, $\partial y/\partial x$ và $\mathrm{d}x$, nó chỉ ra rằng $F_\mathrm{T}$ nhân với phần dài thêm bằng $\tfrac12 F_\mathrm{T}(\partial y/\partial x)^2\,\mathrm{d}x$. Với một sóng $y = f(x - vt)$ có $f$ khả vi, nó cũng chỉ ra rằng $\tfrac12\mu(\partial y/\partial t)^2 = \tfrac12\mu v^2(\partial y/\partial x)^2$, nên @eq:trw-uk và @eq:trw-uu bằng nhau khi $F_\mathrm{T} = \mu v^2$.
:::

::: figure fig:trw-stretch-piece {fig=m2-07-stretch-piece width=0.45}
Một đoạn dây bị một sóng làm nghiêng, và chính đoạn đó khi đứng yên. Lực căng kéo mỗi đầu dọc theo sợi dây. Đoạn bị nghiêng là cạnh huyền của một tam giác vuông, nên nó dài hơn đoạn đứng yên.
:::

Thế năng trên một đơn vị dài là
$$ u_U = \frac12\,F_\mathrm{T}\,\left(\frac{\partial y}{\partial x}\right)^2 . $$ {#eq:trw-uu}
Nó phụ thuộc vào độ dốc, không phụ thuộc vào độ cao. Một sợi dây được nâng lên nhưng vẫn thẳng không có thêm thế năng trong mô hình này, vì trọng lực được bỏ qua. Năng lượng nằm ở chỗ sợi dây bị nghiêng.

## Hai phần bằng nhau

Bây giờ hãy lấy một sóng chuyển động sang phải, $y = f(x - vt)$. Khi đó $\partial y/\partial x = f'$ và $\partial y/\partial t = -v f'$, trong đó $f'$ là đạo hàm của $f$ tại $x - vt$. Thay chúng vào @eq:trw-uk và @eq:trw-uu:
$$ u_K = \frac12\,\mu v^2 f'^2 , \qquad u_U = \frac12\,F_\mathrm{T} f'^2 . $$
Với $v^2 = F_\mathrm{T}/\mu$ (@eq:weq-speed), $\mu v^2 = F_\mathrm{T}$, nên hai phần bằng nhau tại mỗi điểm và tại mỗi thời điểm. **Mật độ năng lượng dài của sóng** $u$ là tổng $u_K + u_U$. Với một sóng chuyển động theo một chiều, nó bằng
$$ u = u_K + u_U = \mu\,\left(\frac{\partial y}{\partial t}\right)^2 = F_\mathrm{T}\,\left(\frac{\partial y}{\partial x}\right)^2 . $$ {#eq:trw-energy-equal}
Với một sóng chuyển động sang trái, $y = g(x + vt)$, các bước tương tự cho cùng kết quả. Với tổng của hai sóng chuyển động ngược chiều nhau, hai phần không bằng nhau. Chương 8 cho thấy rằng trong một sóng dừng chúng thay phiên nhau.

@fig:trw-energy-pulse cho thấy [năng lượng của một xung]{.idx key="xung!năng lượng của"}. Năng lượng nằm ở hai sườn của chỗ nhô, nơi sợi dây dốc. Ở đỉnh của chỗ nhô, độ dốc bằng không, nên đoạn dây ở đó không có thế năng. Nó cũng dừng lại trong một khoảnh khắc khi chuyển từ đi lên sang đi xuống, nên nó không có động năng. Năng lượng chuyển động cùng xung và giữ nguyên hình dạng, vì $u$ cũng là một hàm của $x - vt$.

::: figure fig:trw-energy-pulse {fig=m2-07-energy-pulse width=1}
Một xung trên một sợi dây tại bốn thời điểm, và dưới mỗi xung là mật độ năng lượng dài $u$ trên đường gốc riêng của nó. Các đường chấm đánh dấu đỉnh của xung. Ở đỉnh của xung năng lượng bằng bao nhiêu, và ở đâu năng lượng lớn nhất?
:::

## Một sóng điều hòa

Với sóng điều hòa $y = A\cos(\omega t - kx)$ của @eq:weq-harmonic, $\partial y/\partial t = -\omega A\sin(\omega t - kx)$, và @eq:trw-energy-equal cho
$$ u = \mu\omega^2 A^2 \sin^2(\omega t - kx) . $$
Giá trị trung bình của $\sin^2$ trong một chu kì là $\tfrac12$, nên mật độ năng lượng dài trung bình là
$$ \langle u \rangle = \frac12\,\mu\omega^2 A^2 . $$ {#eq:trw-energy-harmonic}

Giá trị trung bình này có một ý nghĩa đơn giản. Mỗi đoạn của sợi dây dao động điều hòa với biên độ $A$ và tần số góc $\omega$. Một vật dao động có khối lượng $\mu\,\mathrm{d}x$ có năng lượng $\tfrac12(\mu\,\mathrm{d}x)\omega^2A^2$ (@eq:sho-energy với $k = m\omega^2$), nên mật độ năng lượng dài trung bình là năng lượng của các đoạn dây xem như các vật dao động.

Nhưng cách năng lượng thay đổi không giống như ở một vật dao động. Trong một vật dao động, động năng và thế năng thay phiên nhau, và tổng giữ không đổi (@eq:sho-mean-energy). Trong một [sóng chạy]{.idx key="sóng chạy!năng lượng của"}, chúng cùng tăng và cùng giảm (@fig:trw-energy-harmonic). Một đoạn dây ở đỉnh sóng hoàn toàn không có năng lượng, và một đoạn dây đi qua đường cân bằng có $\mu\omega^2A^2$ trên một đơn vị dài, gấp đôi giá trị trung bình. Vậy năng lượng của một đoạn dây không phải là hằng số. Một phần tư chu kì sau, đỉnh sóng đã đi tiếp và chính đoạn dây đó có năng lượng lớn nhất. Năng lượng đã chảy vào nó từ phần dây ở bên trái. Mục tiếp theo tìm xem dòng năng lượng này lớn bao nhiêu.

::: figure fig:trw-energy-harmonic {fig=m2-07-energy-harmonic width=1 interactive=trw-energy-flow}
Một sóng điều hòa tại một thời điểm (trên), và mật độ năng lượng dài của nó (dưới), là tổng của hai phần bằng nhau. Năng lượng lớn nhất ở chỗ sợi dây cắt đường cân bằng của nó, và bằng không ở các đỉnh sóng và các hõm sóng. Đường nét đứt là giá trị trung bình.
:::

::: check chk:trw-energy
1. Một sợi dây thừng \qty{0.10}{kg/m} mang một sóng điều hòa có biên độ \qty{2.0}{cm} ở \qty{3.0}{Hz}. Tìm năng lượng trung bình trên mỗi mét dây thừng.
2. Biên độ của một sóng tăng gấp đôi. Mật độ năng lượng dài trung bình thay đổi theo thừa số nào? Còn nếu thay vào đó tần số tăng gấp đôi thì sao?
3. Trong @fig:trw-energy-pulse, hai đoạn nào của sợi dây có năng lượng lớn nhất, và vì sao năng lượng bằng không ở đỉnh?
4. Một xung chuyển động sang phải và một xung bằng nó nhưng lộn ngược chuyển động sang trái. Tại khoảnh khắc chúng chồng lên nhau, sợi dây thẳng. Tại khoảnh khắc đó năng lượng ở đâu?
:::

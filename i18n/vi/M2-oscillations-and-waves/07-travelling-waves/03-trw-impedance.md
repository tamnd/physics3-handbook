---
title: Trở kháng
source: content/M2-oscillations-and-waves/07-travelling-waves/03-trw-impedance.md
source_hash: "8499ceb8"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy rung đầu của một sợi dây mảnh, rồi rung đầu của một sợi dây thừng nặng theo cùng một nhịp. Cả hai đều đẩy lại tay bạn, và sợi dây thừng nặng đẩy lại mạnh hơn. Trong mục này, ta tìm xem mạnh bao nhiêu. Câu trả lời là một con số cho mỗi sợi dây, gọi là trở kháng của nó. Trở kháng xác định công suất mà một nguồn đưa vào một sợi dây, và @sec:trw-reflection cho thấy rằng nó cũng quyết định điều xảy ra ở nơi hai sợi dây gặp nhau.

## Làm chuyển động đầu của một sợi dây

Hãy đặt đầu của một sợi dây dài tại $x = 0$, trên một [vòng nhẹ]{.idx key="vòng trên cột nhẵn"} trượt trên một cột nhẵn (@fig:trw-drive-end). Một bàn tay làm vòng chuyển động lên xuống với vận tốc $w(t)$. Sợi dây dài tới mức không có sóng nào quay lại từ đầu xa của nó, nên sợi dây mang một sóng, $y = f(x - vt)$, chuyển động ra xa bàn tay.

::: figure fig:trw-drive-end {fig=m2-07-drive-end width=1}
(a) Đầu của một sợi dây dài là một vòng nhẹ trên một cột nhẵn. Một bàn tay làm vòng chuyển động với vận tốc $w$, và một sóng chuyển động ra xa vòng với tốc độ $v$. (b) Lực của bàn tay theo vận tốc của vòng.
:::

::: derivation der:trw-impedance (Lực tác dụng lên đầu của một sợi dây)
Sợi dây kéo vòng dọc theo sợi dây, với lực căng $F_\mathrm{T}$. Thành phần của lực kéo theo $y$ là $F_\mathrm{T}\,\partial y/\partial x$, lấy tại $x = 0$. Vòng không có khối lượng, nên hợp lực tác dụng lên nó bằng không, và bàn tay phải tác dụng lực
$$ F = -F_\mathrm{T}\,\frac{\partial y}{\partial x}\bigg|_{x = 0} . $$
Vòng chuyển động cùng sợi dây, nên $w = \partial y/\partial t$ tại $x = 0$. Với một sóng chuyển động sang phải, $\partial y/\partial x = -(1/v)\,\partial y/\partial t$. Vậy $F = (F_\mathrm{T}/v)\,w$.
:::

::: lean der:trw-impedance
Lean kiểm tra phép suy ra này với $\mu > 0$, $v > 0$ và $F_\mathrm{T} = \mu v^2$. Với một sóng $y = f(x - vt)$ có $f$ khả vi, nó chỉ ra rằng $-F_\mathrm{T}\,\partial y/\partial x = (F_\mathrm{T}/v)\,\partial y/\partial t$ tại mọi điểm và mọi thời điểm. Nó cũng chỉ ra @eq:trw-z.
:::

Lực của bàn tay tỉ lệ với vận tốc của vòng, tại mỗi thời điểm và với mọi hình dạng của sóng:
$$ F = Z w . $$ {#eq:trw-impedance}

::: definition def:trw-impedance (Trở kháng cơ học)
**Trở kháng cơ học** $Z$ của một sợi dây là lực cần để làm đầu của nó chuyển động chia cho vận tốc của đầu đó, với một sóng chuyển động ra xa đầu dây. Với một sợi dây có lực căng $F_\mathrm{T}$ và mật độ khối lượng dài $\mu$,
$$ Z = \frac{F_\mathrm{T}}{v} = \sqrt{F_\mathrm{T}\mu} = \mu v . $$ {#eq:trw-z}
:::

Ba dạng này bằng nhau vì $v = \sqrt{F_\mathrm{T}/\mu}$. Đơn vị của $Z$ là $\mathrm{N/(m/s)} = \mathrm{kg/s}$. Một sợi dây có lực căng lớn hơn hoặc mật độ khối lượng dài lớn hơn có trở kháng lớn hơn: làm nó chuyển động thì khó hơn.

@fig:trw-drive-end (b) cho thấy rằng sợi dây tác dụng lên bàn tay như một [bộ giảm chấn]{.idx}. Một bộ giảm chấn với hằng số $b$ cần lực $bw$ để làm nó chuyển động với vận tốc $w$ (@eq:dmp-linear-drag), và sợi dây cần $Zw$. Bàn tay thực hiện công với tốc độ
$$ P = Fw = Z w^2 . $$
Với một bộ giảm chấn, công suất này trở thành nhiệt. Với một sợi dây, nó đi ra xa dọc theo sợi dây dưới dạng năng lượng của sóng. Hai kết quả phù hợp với nhau: với $w = \partial y/\partial t$, $Zw^2 = \mu v\,(\partial y/\partial t)^2 = v\,u$ theo @eq:trw-energy-equal, và đó lại là @eq:trw-power-u. Với một chuyển động điều hòa của đầu dây, vận tốc có biên độ $\omega A$, và công suất trung bình là $\tfrac12 Z\omega^2A^2$, như trong @eq:trw-power-harmonic.

Cái gì làm đầu dây chuyển động thì không quan trọng. Lực cần thiết vẫn là $Zw$, dù lực đó do một bàn tay, một động cơ hay một sợi dây khác tác dụng. Điều ngược lại cũng đúng. Nếu một bộ giảm chấn với $b = Z$ giữ đầu của một sợi dây, nó đẩy lên đầu dây đúng như phần dây nối dài sẽ đẩy. Khi đó một sóng tới bộ giảm chấn đi vào nó như thể sợi dây còn tiếp tục, và không có gì quay lại. @sec:trw-reflection kiểm tra điều này.

::: example ex:trw-guitar-z (Trở kháng của một dây đàn guitar)
[Dây thép trơn]{.idx key="dây đàn guitar"} của @ex:weq-guitar có $\mu = \qty{5.55e-4}{kg/m}$ và $F_\mathrm{T} = \qty{70}{N}$. Tìm trở kháng của nó. Một bộ rung làm một đầu của dây chuyển động lên xuống với vận tốc có biên độ \qty{0.20}{m/s}. Coi như không có sóng nào quay lại từ đầu xa. Tìm biên độ của lực tác dụng lên sợi dây, và công suất trung bình đi vào nó.

*Lời giải.* Theo @eq:trw-z,
$$ Z = \sqrt{F_\mathrm{T}\mu} = \sqrt{(\qty{70}{N})\,(\qty{5.55e-4}{kg/m})} = \qty{0.197}{kg/s} . $$
Lực có biên độ $Zw_0 = (\qty{0.197}{kg/s})\,(\qty{0.20}{m/s}) = \qty{0.039}{N}$, khoảng bằng trọng lượng của \qty{4}{g}. Giá trị trung bình của $w^2$ là $\tfrac12 w_0^2$, nên công suất trung bình là
$$ \langle P \rangle = \frac12 Z w_0^2 = \frac12\,(\qty{0.197}{kg/s})\,(\qty{0.20}{m/s})^2 = \qty{3.9e-3}{W} . $$
Một sợi dây có trở kháng nhỏ, nên nó nhận ít công suất từ bàn tay. Cũng vì lí do đó, nó truyền ít công suất cho không khí, và một cây đàn guitar cần một [thân đàn]{.idx key="đàn guitar!thân đàn"} để tạo ra một âm thanh to. Chương 8 trở lại với điều này.
:::

::: check chk:trw-impedance
1. Tìm trở kháng của sợi dây thừng của @ex:trw-rope-power theo hai cách, từ $\sqrt{F_\mathrm{T}\mu}$ và từ $\mu v$.
2. Hai sợi dây có cùng lực căng. Một sợi có mật độ khối lượng dài gấp bốn lần sợi kia. So sánh tốc độ truyền sóng và trở kháng của chúng.
3. Chứng tỏ rằng đơn vị của $\sqrt{F_\mathrm{T}\mu}$ là $\mathrm{kg/s}$.
4. Một sợi dây dài với $Z = \qty{0.50}{kg/s}$ được làm chuyển động ở đầu của nó. Tại một thời điểm, đầu dây chuyển động với tốc độ \qty{0.30}{m/s}. Tìm lực tác dụng lên đầu dây và công suất đi vào sợi dây tại thời điểm đó.
:::

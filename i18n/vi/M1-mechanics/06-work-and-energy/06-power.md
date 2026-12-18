---
title: Công suất
source: content/M1-mechanics/06-work-and-energy/06-power.md
source_hash: "f3ed0bb8"
translator: agent:m1ch06
reviewed_by: ""
---

Hai người có cùng khối lượng leo cùng một cầu thang, một người mất 4 s và người kia mất 12 s. Trọng lực thực hiện cùng một công lên mỗi người, nên cùng một lượng năng lượng được dùng để đưa họ lên độ cao đó. Thế nhưng người leo nhanh thở hổn hển, còn người leo chậm thì không. Điều khác nhau là năng lượng chuyển hoá nhanh hay chậm. Một động cơ, một người đi xe đạp hay một thang máy cũng được đánh giá theo mức nhanh chậm đó.

## Công thực hiện trong một đơn vị thời gian

::: definition def:power (Công suất)
**Công suất** của một lực là tốc độ thực hiện công của lực đó:
$$ P = \frac{\mathrm{d}W}{\mathrm{d}t} . $$ {#eq:power}
Công suất trung bình trong khoảng thời gian $\Delta t$ là $W/\Delta t$. Đơn vị SI của công suất là oát: $1\,\mathrm{W} = 1\,\mathrm{J/s}$.
:::

Kilôoát giờ, đơn vị ghi trên hoá đơn tiền điện, là năng lượng ứng với công suất 1000 W trong một giờ: $1\,\mathrm{kWh} = 3{,}6 \times 10^{6}\,\mathrm{J}$. Đó là một đơn vị năng lượng, không phải đơn vị công suất.

::: derivation der:power-force-velocity (Công suất tính từ lực và vận tốc)
Trong một khoảng thời gian ngắn $\mathrm{d}t$, vật đi được độ dịch chuyển $\mathrm{d}\mathbf{r} = \mathbf{v}\,\mathrm{d}t$, và một lực $\mathbf{F}$ tác dụng lên vật thực hiện công $\mathrm{d}W = \mathbf{F}\cdot\mathrm{d}\mathbf{r}$ (@eq:work-line-integral). Chia cho $\mathrm{d}t$:
$$ P = \mathbf{F}\cdot\mathbf{v} . $$ {#eq:power-force-velocity}
:::

Một lực hướng dọc theo chiều chuyển động có công suất $Fv$. Một lực ngược chiều chuyển động, như lực ma sát hay lực cản, có công suất âm: nó lấy đi năng lượng với tốc độ $Fv$. Một lực vuông góc với chuyển động có công suất bằng không. Với hợp lực, định lí động năng cho $P_\text{net} = \mathrm{d}K/\mathrm{d}t$.

## Leo cầu thang

@fig:stairs-power cho thấy một người chạy lên một đoạn cầu thang. Mỗi bậc thang dưới bàn chân đẩy người lên, còn trọng lượng kéo người xuống. Trong cả quá trình leo, tốc độ hầu như không đổi, nên động năng ở trên cùng bằng động năng ở dưới cùng. Năng lượng chuyển thành thế năng $mgh$. Cơ bắp cung cấp năng lượng này, và @sec:energy-of-systems cho thấy vì sao lực của các bậc thang không cung cấp chút nào.

::: figure fig:stairs-power {fig=m1-06-stairs-power width=1}
(a) Một người chạy lên 15 bậc thang, mỗi bậc cao 0,17 m, tổng độ cao $h = 2{,}55\,\mathrm{m}$. (b) Giản đồ lực của người, coi như một điểm đặt tại khối tâm: trọng lượng $\mathbf{F}_g$ và lực $\mathbf{F}_N$ của bậc thang tác dụng lên bàn chân. Tính trung bình trên cả một bước, $F_N$ bằng $mg$.
:::

::: example ex:stairs-power (Công suất khi leo cầu thang)
Một người 70 kg chạy lên cầu thang trên @fig:stairs-power, cao 2,55 m, trong 3,5 s. Cơ bắp đưa năng lượng vào độ cao với công suất trung bình bao nhiêu?

*Ước lượng.* Trọng lượng vào khoảng 700 N, độ cao khoảng 2,5 m, nên công vào khoảng 1800 J. Trong 3,5 s, công suất vào khoảng 500 W.

*Lời giải.* Thế năng tăng thêm $mgh = 70 \times 9{,}81 \times 2{,}55\,\mathrm{J} = 1{,}75\,\mathrm{kJ}$. Công suất trung bình là
$$ P = \frac{mgh}{\Delta t} = \frac{1751\,\mathrm{J}}{3.5\,\mathrm{s}} = 500\,\mathrm{W} . $$

*Kiểm tra.* Đây chỉ là công suất dùng để đưa người lên cao. Hai chân còn chuyển động lên xuống, và cơ bắp nóng lên. Công suất của thức ăn mà cơ thể đốt cháy lớn hơn vài lần.
:::

## Công suất của người đi xe đạp

Một người đi xe đạp trên đường bằng với tốc độ không đổi không nhận thêm động năng hay thế năng. Thế nhưng hai chân vẫn phải sinh công, vì có hai lực liên tục lấy đi năng lượng. Lực cản của không khí ở Chương 4 là $F_D = \tfrac12 C_\mathrm{D}\rho A v^2$. Lực cản lăn của lốp xe là $F_r = C_\text{rr}\,mg$, trong đó hệ số $C_\text{rr}$ phụ thuộc vào lốp và mặt đường. Hệ số này vào khoảng 0,005 với lốp xe đua trên mặt nhựa đường nhẵn [@wilson2020]. @fig:cyclist-power-vs-v cho thấy các lực này. Mỗi lực lấy đi năng lượng với tốc độ bằng lực nhân với tốc độ chuyển động, nên khi tốc độ không đổi, hai chân phải cung cấp
$$ P = \left(\tfrac12 C_\mathrm{D}\rho A v^2 + C_\text{rr}\,mg\right) v . $$ {#eq:cyclist-power}
Số hạng của lực cản tăng theo $v^3$. Tốc độ tăng gấp đôi thì công suất chống lại không khí tăng gấp tám. Các phép đo bằng máy đo công suất trên đường khớp với @eq:cyclist-power trong phạm vi vài phần trăm, khi thêm một số hạng cho động năng và một số hạng cho độ dốc [@martin1998].

::: figure fig:cyclist-power-vs-v {fig=m1-06-cyclist-power-vs-v width=1}
(a) Giản đồ lực của một người đi xe đạp với vận tốc không đổi trên đường bằng. Các lực là trọng lượng $\mathbf{F}_g$, các phản lực pháp tuyến của mặt đường $\mathbf{F}_N$, lực đẩy về phía trước $\mathbf{f}$ của mặt đường lên lốp sau, lực cản $\mathbf{F}_D$ và lực cản lăn $\mathbf{F}_r$. (b) Công suất theo @eq:cyclist-power phụ thuộc vào tốc độ, với $m = 80\,\mathrm{kg}$, $C_\mathrm{D}A = 0{,}40\,\mathrm{m^2}$, $\rho = 1{,}2\,\mathrm{kg/m^3}$ và $C_\text{rr} = 0{,}005$. Phần do lực cản (nét đứt) tăng theo $v^3$ và sớm lấn át phần do lực cản lăn (nét chấm).
:::

::: example ex:cyclist-power (Công suất của người đi xe đạp ở tốc độ 10 m/s)
Người và xe đạp có tổng khối lượng 80 kg chạy trên đường bằng với tốc độ 10 m/s, tức 36 km/h, khi không có gió. Người lái ngồi thẳng lưng, nên $C_\mathrm{D}A = 0{,}40\,\mathrm{m^2}$. Không khí có $\rho = 1{,}2\,\mathrm{kg/m^3}$, và $C_\text{rr} = 0{,}005$. Người lái phải cung cấp công suất bao nhiêu?

*Lời giải.* Lực cản là $F_D = \tfrac12 \times 0{,}40 \times 1{,}2 \times 10^2\,\mathrm{N} = 24\,\mathrm{N}$. Lực cản lăn là $F_r = 0{,}005 \times 80 \times 9{,}81\,\mathrm{N} = 3{,}9\,\mathrm{N}$. @eq:cyclist-power cho
$$ P = (24 + 3.9)\,\mathrm{N} \times 10\,\mathrm{m/s} = 2.8 \times 10^{2}\,\mathrm{W} . $$
Không khí lấy đi 86 phần trăm công suất này.

*Kiểm tra.* Một người chơi nghiệp dư có thể lực tốt duy trì được khoảng 200 W trong một giờ [@wilson2020]. Với 200 W, @eq:cyclist-power cho 8,8 m/s, hơi hơn 30 km/h. Đó đúng là tốc độ của những người như vậy trên đường bằng. Người lái cúi thấp người sẽ giảm được $C_\mathrm{D}A$ và đi nhanh hơn với cùng công suất.
:::

## Hiệu suất

Một cỗ máy nhận công suất ở một dạng và cho ra công suất ở một dạng khác. Động cơ điện nhận công suất điện và cho ra công suất cơ học. Cơ bắp nhận công suất hoá học từ thức ăn và cho ra công suất cơ học. Cỗ máy không bao giờ cho ra nhiều hơn phần nó nhận vào. Phần còn lại trở thành nội năng, và cỗ máy nóng lên. Hiệu suất của cỗ máy là tỉ số giữa công suất nó cho ra và công suất nó nhận vào, $P_\text{out}/P_\text{in}$. Một động cơ điện lớn đạt hiệu suất hơn 90 phần trăm. Cơ bắp đạt khoảng 25 phần trăm [@wilson2020]. Vì thế người lái trong @ex:cyclist-power đốt thức ăn với công suất khoảng $280\,\mathrm{W}/0{,}25 = 1{,}1\,\mathrm{kW}$. Một giờ đạp xe như vậy tiêu tốn khoảng 4,0 MJ, gần 1000 calo thực phẩm.

::: check chk:power
1. Một cần cẩu nâng một vật nặng 500 kg với tốc độ không đổi 0,40 m/s. Dây cáp cung cấp cho vật công suất bao nhiêu?
2. Một người đi xe đạp tăng gấp đôi tốc độ trên đường bằng khi không có gió. Công suất chống lại không khí tăng lên bao nhiêu lần? Còn công suất chống lại lực cản lăn thì sao?
3. Phản lực pháp tuyến tác dụng lên một ô tô trên đường bằng không thực hiện công. Công suất của nó bằng bao nhiêu?
4. Một động cơ có hiệu suất 80 phần trăm cho ra 400 W. Động cơ nhận vào công suất bao nhiêu, và phần chênh lệch đi đâu?
:::

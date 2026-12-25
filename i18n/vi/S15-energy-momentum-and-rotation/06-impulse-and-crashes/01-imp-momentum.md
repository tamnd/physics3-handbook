---
title: Động lượng
source: content/S15-energy-momentum-and-rotation/06-impulse-and-crashes/01-imp-momentum.md
source_hash: "f56ba5c6"
translator: agent
reviewed_by: ""
---

Chiếc xe đẩy siêu thị lăn chầm chậm về phía bạn, và bạn chặn nó lại bằng một tay. Xe tải chở đầy hàng lăn chậm như thế sẽ đẩy bạn đi theo nó. Quả bóng quần vợt ném nhẹ thì dễ bắt, nhưng chính quả bóng đó từ cú giao bóng mạnh làm rát tay. Muốn làm một vật dừng lại, bạn phải tính tới cả khối lượng lẫn vận tốc của vật. Vật lí gộp hai thứ đó vào một đại lượng.

## Khối lượng nhân vận tốc

**Động lượng** của vật là khối lượng của vật nhân với vận tốc của vật:
$$ \mathbf{p} = m \mathbf{v} . $$ {#eq:imp-momentum}
Khối lượng là một số dương, nên động lượng là vectơ cùng hướng với vận tốc, và độ lớn của động lượng là $p = m v$. Đơn vị của động lượng là kilôgam mét trên giây, kg m/s, và đơn vị này không có tên riêng. Các hình của chương này vẽ động lượng bằng mũi tên đầu rỗng, với một màu riêng. Vận tốc vẫn là mũi tên rỗng, như ở các chương trước.

::: example ex:imp-car (Động lượng của ô tô)
Ô tô \qty{1500}{kg} chạy sang phải trên con đường thẳng với tốc độ \qty{20}{m/s}, như ô tô bên trái ở @fig:imp-line. Tìm động lượng của ô tô.

Dữ kiện: $m = \qty{1500}{kg}$; $v = \qty{20}{m/s}$, hướng sang phải.

Ước lượng: 1000 kg ở tốc độ 20 m/s cho 20 000 kg m/s, nên đáp án lớn hơn thế một chút.

*Độ lớn.* Theo @eq:imp-momentum,
$$ p = m v = \qty{1500}{kg} \times \qty{20}{m/s} = \qty{30000}{kg m/s} . $$
Động lượng hướng sang phải, cùng hướng với vận tốc.

Đơn vị: $\mathrm{kg} \times \mathrm{m/s} = \mathrm{kg\,m/s}$.

Kiểm tra: ô tô đứng yên có $v = 0$, nên động lượng bằng không. Tốc độ gấp đôi hay khối lượng gấp đôi thì động lượng cũng gấp đôi.
:::

## Dấu trên một đường thẳng

Khi vật chuyển động dọc theo một đường thẳng, hãy chọn một chiều làm chiều dương và nói rõ đó là chiều nào. Khi đó vận tốc có dấu, như ở @sec:vel-average, và động lượng cũng vậy. Tích $p = m v$ dương với vật chuyển động theo chiều dương, và âm với vật chuyển động theo chiều ngược lại. Dấu cho biết chiều, còn độ lớn của $p$ cho biết độ dài của mũi tên. Trong chương này, động lượng trên một đường thẳng luôn được ghi kèm dấu.

::: example ex:imp-signs (Hai ô tô trên cùng một con đường)
Ở @fig:imp-line, chiều dương hướng sang phải. Ô tô của @ex:imp-car chạy sang phải với tốc độ \qty{20}{m/s}. Một ô tô khác, \qty{1200}{kg}, chạy sang trái với tốc độ \qty{15}{m/s}. Tìm động lượng của mỗi ô tô, kèm theo dấu.

Dữ kiện: khối lượng và vận tốc của hai ô tô, với chiều dương hướng sang phải.

Ước lượng: ô tô thứ hai nhẹ hơn và chậm hơn một chút. Vậy độ lớn động lượng của ô tô này chỉ nhỉnh hơn một nửa của ô tô thứ nhất. Động lượng này hướng theo chiều ngược lại.

*Ô tô chạy sang phải.* Với $m = \qty{1500}{kg}$ và $v = \qty{20}{m/s}$,
$$ p = m v = \qty{30000}{kg m/s} . $$

*Ô tô chạy sang trái.* Với $m = \qty{1200}{kg}$ và $v = \qty{-15}{m/s}$,
$$ p = m v = \qty{1200}{kg} \times (\qty{-15}{m/s}) = \qty{-18000}{kg m/s} . $$

Đơn vị: kg m/s cho cả hai.

Kiểm tra: hai động lượng trái dấu, vì hai ô tô chạy ngược chiều nhau. Tỉ số độ lớn của chúng là $18000 / 30000 = 0{,}6$, nhỉnh hơn một nửa, đúng như ước lượng.
:::

::: figure fig:imp-line {fig=s15-06-line width=0.9}
Hai ô tô trên con đường thẳng, với chiều dương hướng sang phải. Mỗi vận tốc là một mũi tên rỗng, và mỗi động lượng là một mũi tên đầu rỗng. Động lượng của ô tô chạy sang trái là âm.
:::

## Xe tải, ô tô và viên đạn

Xe tải chạy chậm và viên đạn bay nhanh, vật nào có động lượng lớn hơn? Cả khối lượng lẫn tốc độ đều có phần. Chỉ riêng khối lượng lớn chưa đủ để thắng, chỉ riêng tốc độ lớn cũng vậy.

::: example ex:imp-truck-bullet (Xe tải, ô tô và viên đạn)
Xe tải chở đầy hàng, khối lượng \qty{12000}{kg}, lăn với tốc độ \qty{1.5}{m/s}, gần bằng tốc độ đi bộ. Viên đạn \qty{10}{g} bay với tốc độ \qty{400}{m/s}. Đây là các giá trị điển hình, không phải số đo. So sánh động lượng của chúng với động lượng của ô tô ở @ex:imp-car, @fig:imp-arrows.

Dữ kiện: xe tải có $m = \qty{12000}{kg}$ và $v = \qty{1.5}{m/s}$; viên đạn có $m = \qty{0.010}{kg}$ và $v = \qty{400}{m/s}$.

Ước lượng: xe tải có khoảng 10 000 kg nhân 2 m/s, cỡ 20 000 kg m/s. Viên đạn có khoảng 0,01 kg nhân 400 m/s, chỉ vài kg m/s.

*Xe tải.* Với $m = \qty{12000}{kg}$ và $v = \qty{1.5}{m/s}$,
$$ p = m v = \qty{12000}{kg} \times \qty{1.5}{m/s} = \qty{18000}{kg m/s} . $$

*Viên đạn.* Với $m = \qty{0.010}{kg}$ và $v = \qty{400}{m/s}$,
$$ p = m v = \qty{0.010}{kg} \times \qty{400}{m/s} = \qty{4.0}{kg m/s} . $$

Động lượng của xe tải gấp $18000 / 4{,}0 = 4500$ lần động lượng của viên đạn. Ô tô ở @ex:imp-car, với \qty{30000}{kg m/s}, có động lượng lớn hơn cả hai.

Đơn vị: khối lượng của viên đạn phải tính bằng kilôgam, \qty{10}{g} = \qty{0.010}{kg}.

Kiểm tra: viên đạn nhanh gấp khoảng 270 lần xe tải. Còn khối lượng của xe tải lớn hơn một triệu lần khối lượng viên đạn, nên xe tải phải thắng.
:::

::: figure fig:imp-arrows {fig=s15-06-arrows width=0.9}
Xe tải, ô tô và viên đạn, với động lượng vẽ theo cùng một tỉ lệ. Xe tải chạy chậm có động lượng nhỏ hơn ô tô, còn động lượng của viên đạn nhỏ tới mức không vẽ được. Các mũi tên vận tốc không theo tỉ lệ.
:::

Động lượng tăng tỉ lệ thuận với tốc độ, còn động năng tăng theo bình phương tốc độ, @eq:kpe-kinetic. Vậy động lượng và động năng là hai đại lượng khác nhau, với đơn vị khác nhau. Một vật có thể có động lượng lớn hơn vật khác mà động năng vẫn nhỏ hơn.

## Định luật 2 Newton theo cách viết của Newton

Newton không viết định luật thứ hai của mình dưới dạng $F_\text{net} = m a$. Ông phát biểu định luật bằng động lượng [@urone2022, Section 8.1]. Theo cách viết của ông, hợp lực lên vật bằng độ biến thiên động lượng chia cho thời gian của sự biến thiên đó:
$$ F_\text{net} = \frac{\Delta p}{\Delta t} . $$ {#eq:imp-newton}
Ở đây $\Delta p = p_\text{final} - p_\text{initial}$ là độ biến thiên động lượng trong thời gian $\Delta t$. Định luật cho biết tốc độ biến thiên của động lượng (math3:S9, Chương 4). Nếu lực thay đổi trong khoảng $\Delta t$, @eq:imp-newton cho hợp lực trung bình, cũng như $\Delta v / \Delta t$ cho gia tốc trung bình. Dưới dạng vectơ, $\mathbf{F}_\text{net} = \Delta\mathbf{p} / \Delta t$, nên độ biến thiên động lượng cùng hướng với hợp lực.

::: derivation der:imp-newton (Hai cách viết cùng một định luật)
Coi khối lượng $m$ của vật không đổi. Khi đó $\Delta p = m v_\text{final} - m v_\text{initial} = m \Delta v$. Chia cả hai vế cho $\Delta t$; theo @eq:acc-definition, $\Delta v / \Delta t = a$, nên $\Delta p / \Delta t = m a$, và @eq:imp-newton trở thành @eq:snd-second-law.
:::

Vậy hai cách viết nói cùng một điều khi khối lượng không đổi, như với mọi vật trong chương này. Cách viết theo động lượng dẫn tới xung lượng ở @sec:imp-impulse.

::: example ex:imp-newton (Ô tô tăng tốc)
Ô tô \qty{1200}{kg} tăng tốc từ \qty{10}{m/s} lên \qty{25}{m/s} trong \qty{6.0}{s} trên con đường thẳng, @fig:imp-newton. Chiều dương hướng về phía trước. Tìm hợp lực trung bình tác dụng lên ô tô.

Dữ kiện: $m = \qty{1200}{kg}$; $v_\text{initial} = \qty{10}{m/s}$; $v_\text{final} = \qty{25}{m/s}$; $\Delta t = \qty{6.0}{s}$.

Ước lượng: trong 6 s, động lượng tăng khoảng 1000 kg nhân 15 m/s, nên lực vào khoảng 15 000 / 6 = 2500 N.

*Độ biến thiên động lượng.*
$$ \Delta p = m (v_\text{final} - v_\text{initial}) = \qty{1200}{kg} \times \qty{15}{m/s} = \qty{18000}{kg m/s} . $$

*Hợp lực.* Theo @eq:imp-newton,
$$ F_\text{net} = \frac{\Delta p}{\Delta t} = \frac{\qty{18000}{kg m/s}}{\qty{6.0}{s}} = \qty{3000}{N} . $$
Hợp lực dương, nên hướng về phía trước.

Đơn vị: $(\mathrm{kg\,m/s}) / \mathrm{s} = \mathrm{kg\,m/s^2} = \mathrm{N}$.

Kiểm tra: gia tốc là $a = (v_\text{final} - v_\text{initial}) / \Delta t = \qty{2.5}{m/s^2}$, và @eq:snd-second-law cũng cho $F_\text{net} = m a = \qty{3000}{N}$. Nếu tốc độ không đổi thì $\Delta p$ bằng không, và hợp lực cũng bằng không.
:::

::: figure fig:imp-newton {fig=s15-06-newton width=0.8}
Ô tô của @ex:imp-newton lúc đầu và lúc cuối sáu giây đó, cùng các mũi tên động lượng. Độ biến thiên động lượng, vẽ nối tiếp từ đầu mũi tên thứ nhất, hướng về phía trước, cùng hướng với hợp lực.
:::

Chương 7 quay lại với động lượng, khi hai vật đẩy nhau trong một va chạm và tổng động lượng của chúng giữ nguyên.

::: check chk:imp-momentum
1. Tìm động lượng của vận động viên \qty{60}{kg} chạy với tốc độ \qty{5.0}{m/s}.
2. Chiều dương hướng về phía đông. Quả bóng \qty{0.40}{kg} chuyển động về phía tây với tốc độ \qty{10}{m/s}. Hãy cho biết động lượng của quả bóng, kèm theo dấu.
3. Một nữ sinh cùng chiếc xe đạp của mình có tổng khối lượng \qty{80}{kg} và chuyển động với tốc độ \qty{6.0}{m/s}. Ô tô \qty{1200}{kg} phải chạy với tốc độ bao nhiêu để có cùng động lượng?
4. Hai quả bóng có cùng động lượng, và quả này có khối lượng gấp đôi quả kia. So sánh tốc độ của chúng. Quả nào có động năng lớn hơn?
5. Hợp lực tác dụng lên xe đẩy làm động lượng của xe thay đổi \qty{12}{kg m/s} trong \qty{3.0}{s}. Tìm hợp lực trung bình.
:::

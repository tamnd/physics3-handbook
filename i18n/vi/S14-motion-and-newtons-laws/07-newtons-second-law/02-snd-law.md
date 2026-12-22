---
title: Định luật 2 Newton
source: content/S14-motion-and-newtons-laws/07-newtons-second-law/02-snd-law.md
source_hash: "0052565e"
translator: agent
reviewed_by: ""
---

Thí nghiệm trên lớp của @sec:snd-pull-and-response đã tìm ra một quy tắc: gia tốc của xe đẩy tỉ lệ thuận với lực kéo chia cho khối lượng. Mục này phát biểu quy tắc đó thành một định luật, nói khi nào nó đúng, và dùng nó để định nghĩa đơn vị của lực.

## Định luật

Trong thí nghiệm trên lớp, lực kéo của sợi dây không phải là lực duy nhất tác dụng lên xe đẩy. Lực kéo của Trái Đất và lực đẩy của đường ray cũng tác dụng lên nó, nhưng chúng hướng lên và xuống, và chúng cân bằng nhau. Ta đã bỏ qua lực ma sát nhỏ. Vì vậy lực kéo của sợi dây là hợp lực tác dụng lên xe đẩy (@sec:inr-force). Nói chung một vật có nhiều lực tác dụng lên nó, và gia tốc của nó đi theo tổng của các lực đó. Các phép đo trên xe đẩy, ô tô, quả bóng và hành tinh đều phù hợp với một định luật.

::: law law:snd-second-law (Định luật 2 Newton) {evidence=lab:snd-band-cart lean="none: an empirical law; the evidence is the class cart of section 1, the band and cart of the lab, and every body whose forces and acceleration are measured"}
Trong một hệ quy chiếu quán tính, gia tốc của một vật có hướng của hợp lực tác dụng lên nó. Độ lớn của gia tốc bằng độ lớn của hợp lực chia cho khối lượng của vật.
:::

Với một chuyển động trên một đường thẳng, khi hợp lực và gia tốc đều được tính là dương theo cùng một chiều, định luật là
$$ F_\text{net} = m a. $$ {#eq:snd-second-law}
Phát biểu này là **định luật 2 Newton**. Trong đó $F_\text{net}$ là hợp lực tác dụng lên vật tính bằng niutơn, $m$ là khối lượng của vật tính bằng kilôgam, và $a$ là gia tốc của vật tính bằng $\mathrm{m/s^2}$. Newton đã nêu một định luật loại này bằng lời trong cuốn *Principia* năm 1687 của ông [@newton1999]. Dạng $F_\text{net} = m a$ có về sau, nhưng nó nói cùng một điều đối với một vật có khối lượng không đổi.

Hãy đọc kĩ các điều kiện của định luật.

- Lực là hợp lực. Nó là tổng của tất cả các lực tác dụng lên vật, mỗi lực với dấu của nó (@eq:inr-net-line), không phải lực lớn nhất hay lực mà ta nhìn thấy. Một lực đẩy \qty{10}{N} lên một cái hộp ngược với một lực ma sát \qty{4}{N} cho cái hộp gia tốc của một hợp lực \qty{6}{N}.
- Các lực tác dụng lên một vật, và $m$ là khối lượng của vật đó. Một lực mà vật tác dụng lên một thứ khác thì không được tính. Chương 8 cho thấy cách chọn ra các lực tác dụng lên một vật.
- Gia tốc được đo trong một hệ quy chiếu quán tính (@sec:inr-frames). Trong một xe buýt đang phanh, một xe đẩy trên sàn tăng tốc về phía đầu xe mà không có hợp lực nào tác dụng lên nó. Định luật không đúng trong hệ quy chiếu gắn với xe buýt.
- Khối lượng giữ nguyên. Một xe đẩy, một ô tô hay một quả bóng giữ nguyên khối lượng của nó khi chuyển động. Một tên lửa đốt nhiên liệu của nó thì mất khối lượng khi bay, và nó cần được xét cẩn thận hơn.

## Hướng của gia tốc

Một lực có hướng, và một gia tốc cũng vậy. Ở dạng vectơ, định luật là
$$ \mathbf{F}_\text{net} = m\mathbf{a}. $$
Khối lượng là một số dương. Vì vậy $\mathbf{a}$ hướng cùng chiều với $\mathbf{F}_\text{net}$, và nó dài bằng $1/m$ lần. Gia tốc có hướng của hợp lực, không phải hướng của vận tốc.

@fig:snd-law-picture cho thấy ba trường hợp. Ở (a) một cái đĩa trượt ngang qua trang giấy, và một hợp lực đẩy nó sang phải. Gia tốc của nó hướng sang phải, không dọc theo chuyển động của nó, nên đường đi của nó cong sang phải. Ở (b) một xe đẩy lăn sang phải, và hợp lực tác dụng lên nó hướng sang trái. Gia tốc của nó cũng hướng sang trái, nên xe đẩy chậm lại, như ở @sec:acc-changing-velocity. Ở (c) các lực tác dụng lên xe đẩy cân bằng nhau. Hợp lực bằng không, và gia tốc cũng vậy.

::: figure fig:snd-law-picture {fig=s14-07-law-picture width=1}
Định luật 2 Newton dưới dạng một hình vẽ. Mũi tên rỗng là vận tốc, các mũi tên đặc là các lực, và mũi tên mảnh là gia tốc. (a) Một hợp lực vuông góc với chuyển động. (b) Một hợp lực ngược chiều chuyển động. (c) Các lực cân bằng.
:::

## Định luật 1 Newton là một trường hợp riêng

Hãy đặt $F_\text{net} = 0$ vào định luật 2 Newton. Khi đó $m a = 0$, và vì khối lượng khác không, $a = 0$. Một vật không có hợp lực tác dụng lên nó thì giữ nguyên vận tốc. Đây là định luật 1 Newton (@law:inr-first-law), và trường hợp (c) của @fig:snd-law-picture cho thấy nó. Vậy định luật 2 Newton chứa định luật 1 Newton. Định luật 1 Newton vẫn có việc riêng của nó: nó chọn ra các hệ quy chiếu trong đó định luật 2 Newton đúng, các hệ quy chiếu quán tính của @sec:inr-frames.

## Niutơn

Cảm biến lực của thí nghiệm trên lớp đọc các lực theo niutơn. Đơn vị này từ đâu ra? @sec:inr-force đã dùng một lực kế để đo một lực, và nói rằng chương này sẽ định nghĩa niutơn. Định luật 2 Newton cho định nghĩa đó. Ta chọn đơn vị của lực sao cho định luật không có thêm một con số nào trong đó. Một **niutơn** (\qty{1}{N}) là hợp lực làm cho một khối lượng \qty{1}{kg} có gia tốc \qty{1}{m/s^2}.

Vậy $\qty{1}{N} = \qty{1}{kg\,m/s^2}$, như @sec:msr-units đã nói. @fig:snd-newton cho thấy định nghĩa này hoạt động. Một hợp lực \qty{1}{N} tác dụng lên một vật \qty{1}{kg} xuất phát từ trạng thái đứng yên. Sau mỗi giây, vận tốc của nó lớn hơn \qty{1}{m/s}. Một lực kế hay một cảm biến lực đọc theo niutơn vì thang chia của nó đã được chỉnh theo các lực đã biết theo đơn vị này.

::: figure fig:snd-newton {fig=s14-07-newton width=1}
Định nghĩa của niutơn. Một hợp lực 1 N tác dụng lên một vật 1 kg trên mặt băng không có ma sát. Các hình được vẽ sau những khoảng thời gian bằng nhau, và các mũi tên rỗng chỉ vận tốc.
:::

Niutơn là một lực nhỏ. Ở @sec:inr-force một bàn tay giữ yên một quả táo nhỏ \qty{100}{g} bằng một lực đẩy khoảng \qty{1}{N}.

## Kiểm tra đơn vị

Mỗi vế của @eq:snd-second-law có cùng một đơn vị: ở vế phải là kilôgam nhân mét trên giây bình phương, tức là niutơn. Vậy niutơn chia cho kilôgam là mét trên giây bình phương:
$$ \frac{\qty{1}{N}}{\qty{1}{kg}} = \frac{\qty{1}{kg\,m/s^2}}{\qty{1}{kg}} = \qty{1}{m/s^2}. $$
Khi bạn tìm một gia tốc từ $a = F_\text{net} / m$, đơn vị của câu trả lời phải là $\mathrm{m/s^2}$. Nếu không, có một lỗi trong cách làm.

Các đơn vị cũng giải thích các độ dốc của @sec:snd-pull-and-response. Độ dốc của đồ thị $a$ theo $F$ là \qty{1.98}{m/s^2} cho mỗi niutơn, tức là $1{,}98$ cho mỗi kilôgam. Theo định luật 2 Newton nó phải là $1/m = 1/(\qty{0.500}{kg}) = 2{,}00$ cho mỗi kilôgam, và hai giá trị phù hợp với nhau trong phạm vi sai số.

::: example ex:snd-car-acceleration (Gia tốc của một ô tô)
Một ô tô có khối lượng $m = \qty{1200}{kg}$ xuất phát từ trạng thái đứng yên trên một con đường nằm ngang. Lực đẩy về phía trước của mặt đường lên các lốp xe là $F_1 = \qty{3400}{N}$. Lực cản của không khí và các lực khác hướng về phía sau cộng lại thành $F_2 = \qty{400}{N}$ (các số liệu giả định). Tìm gia tốc của ô tô, và thời gian nó cần để đạt \qty{100}{km/h} nếu các lực giữ nguyên.

Chọn chiều chuyển động là chiều dương, như ở @fig:snd-car-forces. Trọng lượng của ô tô và lực đẩy lên của mặt đường cân bằng nhau, nên chỉ các lực dọc theo mặt đường được tính. Hợp lực là
$$ F_\text{net} = F_1 - F_2 = \qty{3000}{N}, $$
hướng về phía trước. Theo định luật 2 Newton, @eq:snd-second-law,
$$ a = F_\text{net} / m = \qty{2.5}{m/s^2}, $$
hướng về phía trước, theo hướng của hợp lực. Tốc độ cuối là $v = \qty{100}{km/h} = \qty{27.8}{m/s}$. Từ @eq:acc-v với $v_0 = 0$, thời gian là
$$ t = v / a = \qty{11.1}{s}. $$

Kiểm tra: đơn vị của $F_\text{net}/m$ là N/kg, tức là $\mathrm{m/s^2}$. Một ô tô thật cần lâu hơn một chút, vì lực cản của không khí tăng lên khi ô tô tăng tốc (Chương 11).
:::

::: figure fig:snd-car-forces {fig=s14-07-law-car width=1}
Các lực tác dụng lên ô tô của @ex:snd-car-acceleration, mỗi lực được gọi tên bằng vật tác dụng lực đó. Hai lực dọc theo mặt đường được vẽ theo tỉ lệ; hai lực hướng lên và xuống bằng nhau và không theo tỉ lệ. Hợp lực và gia tốc hướng về phía trước.
:::

::: check chk:snd-law
1. Hãy phát biểu định luật 2 Newton bằng lời, cùng với các điều kiện của nó.
2. Một hợp lực \qty{6.0}{N} tác dụng lên một cái hộp \qty{3.0}{kg}. Tìm gia tốc của cái hộp.
3. Một xe đẩy lăn sang phải và chậm lại. Hợp lực tác dụng lên nó hướng theo chiều nào? Hãy giải thích bằng định luật 2 Newton.
4. Hãy chứng tỏ rằng \qty{1}{N/kg} là cùng một đơn vị với \qty{1}{m/s^2}.
5. Một quả bóng ném thẳng đứng lên đứng yên trong một khoảnh khắc ở điểm cao nhất của đường đi. Hợp lực tác dụng lên nó có bằng không ở khoảnh khắc đó không? Hãy giải thích.
:::

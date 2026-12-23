---
title: Vận tốc thay đổi
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/01-acc-changing-velocity.md
source_hash: "4b0c61d4"
translator: agent
reviewed_by: ""
---

Chương 2 đã đo vị trí của một vật thay đổi nhanh đến đâu. Còn vận tốc của vật thay đổi nhanh đến đâu? Mục này đo điều đó theo cùng cách, có dấu.

## Tốc độ thay đổi của vận tốc

Ở @fig:acc-opening số chỉ của đồng hồ tốc độ tăng thêm \qty{18}{km/h}, tức là \qty{5}{m/s}, trong mỗi hai giây. Vậy vận tốc của chiếc xe tăng thêm \qty{2.5}{m/s} trong mỗi giây. @fig:acc-velocity-steps cho thấy vận tốc tại mỗi giây tròn: mỗi cột cao hơn cột trước nó \qty{2.5}{m/s}.

::: figure fig:acc-velocity-steps {fig=s14-03-velocity-steps width=0.9}
Vận tốc của chiếc xe ở @fig:acc-opening tại mỗi giây tròn. Các bậc giữa các cột đều bằng nhau.
:::

**Gia tốc** của một vật chuyển động trên một đường thẳng là tốc độ thay đổi của vận tốc của nó. Gọi vận tốc là $v_\text{initial}$ ở đầu một khoảng thời gian $\Delta t$ và $v_\text{final}$ ở cuối khoảng đó. Sự thay đổi của vận tốc là $\Delta v = v_\text{final} - v_\text{initial}$, và gia tốc là
$$ a = \frac{\Delta v}{\Delta t}. $$ {#eq:acc-definition}
Đơn vị của nó là đơn vị của vận tốc chia cho đơn vị của thời gian, (m/s)/s, được viết là m/s² và đọc là "mét trên giây bình phương". Một gia tốc \qty{2.5}{m/s^2} có nghĩa là vận tốc thay đổi \qty{2.5}{m/s} trong mỗi giây.

Vận tốc của chiếc xe ở @fig:acc-velocity-steps thay đổi những lượng bằng nhau trong những thời gian bằng nhau. Khi đó gia tốc của nó là *không đổi*, và @eq:acc-definition cho cùng một giá trị với mọi khoảng thời gian. Nếu vận tốc thay đổi những lượng không bằng nhau trong những thời gian bằng nhau, thì $\Delta v / \Delta t$ chỉ là gia tốc trung bình trong khoảng thời gian đó, giống như $\bar v$ ở @sec:vel-average. @sec:acc-velocity-graphs tìm gia tốc tại một thời điểm.

Trong lời nói hằng ngày, "tăng tốc" có nghĩa là "đi nhanh hơn". Trong vật lí, một gia tốc là bất kì sự thay đổi nào của vận tốc. Chậm lại cũng là một gia tốc, và một sự đổi hướng cũng vậy; Chương 5 nói về điều đó cho chuyển động trong một mặt phẳng.

::: example ex:acc-car (Một ô tô rời đèn đỏ)
Một ô tô xuất phát từ trạng thái đứng yên ở một đèn đỏ và đạt \qty{20}{m/s} trong \qty{8}{s} trên một con đường thẳng. Vận tốc của nó tăng đều. Lấy chiều chuyển động làm chiều dương. Tìm gia tốc của ô tô và quãng đường mà nó đi được trong \qty{8}{s} đó.

Sự thay đổi của vận tốc là $\Delta v = \qty{20}{m/s} - \qty{0}{m/s} = \qty{20}{m/s}$ trong $\Delta t = \qty{8}{s}$, nên
$$ a = \frac{\Delta v}{\Delta t} = \qty{2.5}{m/s^2}. $$
Để tìm quãng đường, hãy dùng vận tốc trung bình. Vận tốc tăng đều từ 0 tới \qty{20}{m/s}, nên giá trị trung bình của nó trong \qty{8}{s} là giá trị nằm giữa hai đầu, $\bar v = \qty{10}{m/s}$. @sec:acc-area cho thấy vì sao điều này đúng với mọi gia tốc không đổi. Ô tô chỉ chuyển động theo một chiều, nên quãng đường là độ lớn của độ dịch chuyển:
$$ \Delta x = \bar v\,\Delta t = \qty{80}{m}. $$

Kiểm tra: ở giữa khoảng thời gian, lúc \qty{4}{s}, ô tô có $\qty{2.5}{m/s^2} \times \qty{4}{s} = \qty{10}{m/s}$, bằng vận tốc trung bình. Với vận tốc đều \qty{20}{m/s}, ô tô sẽ đi được \qty{160}{m} trong \qty{8}{s}. Nó xuất phát từ trạng thái đứng yên và chậm hơn mức đó tại mỗi thời điểm trước lúc kết thúc, nên nó phải đi được ít hơn, và \qty{80}{m} là ít hơn.
:::

## Dấu của gia tốc

Trên một đường thẳng, gia tốc có dấu, như vận tốc có dấu. Dấu của nó là dấu của $\Delta v$, vì $\Delta t$ luôn dương. Một gia tốc dương có nghĩa là vận tốc thay đổi về phía chiều dương: một vận tốc dương tăng lên, hoặc một vận tốc âm bớt âm đi. Một gia tốc âm có nghĩa là vận tốc thay đổi về phía chiều âm.

Một vật nhanh lên hay chậm lại phụ thuộc vào dấu của cả $v$ và $a$, @fig:acc-signs. Nhanh lên có nghĩa là tốc độ, tức độ lớn của $v$, tăng lên.

- $v > 0$ và $a > 0$: vận tốc dương tăng lên, nên vật nhanh lên theo chiều dương.
- $v > 0$ và $a < 0$: vận tốc dương giảm về không, nên vật chậm lại.
- $v < 0$ và $a < 0$: vận tốc âm hơn và độ lớn của nó tăng lên, nên vật nhanh lên theo chiều âm.
- $v < 0$ và $a > 0$: vận tốc âm tăng lên về không, nên vật chậm lại.

::: figure fig:acc-signs {fig=s14-03-signs width=1 interactive=acc-signs}
Bốn trường hợp về dấu của vận tốc $v$ (mũi tên rỗng) và gia tốc $a$ (mũi tên mảnh) của một chiếc ô tô trên đường, với trục $x$ hướng sang phải. Hãy so sánh hai mũi tên trong mỗi ô với chữ phía trên chúng.
:::

Quy tắc là: một vật nhanh lên khi $v$ và $a$ cùng dấu, và nó chậm lại khi chúng trái dấu. Quy tắc này đúng tại mỗi thời điểm mà $v$ khác không. Tại một thời điểm có $v = 0$, vật đứng yên trong thời điểm đó. Khi đó dấu của $a$ cho biết vật bắt đầu chuyển động theo chiều nào.

Gia tốc âm có phải lúc nào cũng có nghĩa là chậm lại không? Không, và điều này trả lời ô Dự đoán ở đầu chương. Xe A chạy về phía đông, theo chiều dương, và chậm lại: vận tốc của nó giảm về không, và gia tốc của nó là âm. Xe B chạy về phía tây: vận tốc của nó là âm, và khi xe chậm lại thì vận tốc tăng lên về không, nên gia tốc của nó là dương. Dấu của gia tốc phụ thuộc vào chiều dương mà bạn chọn, nhưng các chữ "nhanh lên" và "chậm lại" thì không.

::: example ex:acc-cyclist (Một người đi xe đạp phanh)
Một người đi xe đạp chạy trên một con đường thẳng với \qty{8}{m/s} và phanh tới khi dừng hẳn trong \qty{2}{s}, @fig:acc-cyclist. Lấy chiều đi của xe làm chiều dương, và giả sử gia tốc không đổi. Tìm gia tốc và quãng đường mà người đi xe đạp đi được trong lúc phanh.

Vận tốc đi từ $v_\text{initial} = \qty{8}{m/s}$ tới $v_\text{final} = \qty{0}{m/s}$, nên $\Delta v = \qty{0}{m/s} - \qty{8}{m/s} = \qty{-8}{m/s}$ trong $\Delta t = \qty{2}{s}$, và
$$ a = \frac{\Delta v}{\Delta t} = \qty{-4}{m/s^2}. $$
Vận tốc giảm đều từ \qty{8}{m/s} về 0, nên giá trị trung bình của nó trong \qty{2}{s} là $\bar v = \qty{4}{m/s}$, và quãng đường là
$$ \Delta x = \bar v\,\Delta t = \qty{8}{m}. $$

Kiểm tra: $v$ dương và $a$ âm, nên người đi xe đạp chậm lại, như quy tắc nói. Vận tốc giảm \qty{4}{m/s} trong mỗi giây: từ 8 xuống \qty{4}{m/s} trong giây thứ nhất và từ 4 xuống \qty{0}{m/s} trong giây thứ hai. Vận tốc trung bình của hai giây là 6 và \qty{2}{m/s}, nên người đi xe đạp đi được \qty{6}{m} rồi \qty{2}{m}, tổng cộng \qty{8}{m}.
:::

::: figure fig:acc-cyclist {fig=s14-03-cyclist width=0.9}
Người đi xe đạp của @ex:acc-cyclist lúc 0, 1 và 2 s, tại các vị trí theo tỉ lệ dọc con đường. Mũi tên vận tốc ngắn đi cùng một lượng trong mỗi giây, còn mũi tên gia tốc giữ nguyên độ dài và hướng của nó.
:::

::: check chk:acc-changing-velocity
1. Một đoàn tàu nhanh lên trên một đường ray thẳng từ \qty{10}{m/s} tới \qty{16}{m/s} trong \qty{12}{s}. Tìm gia tốc của nó.
2. Một vật có $v = \qty{-5}{m/s}$ và $a = \qty{2}{m/s^2}$. Nó nhanh lên hay chậm lại?
3. Hãy nói bằng lời một gia tốc \qty{-3}{m/s^2} có nghĩa gì với một vật có vận tốc dương.
:::

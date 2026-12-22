---
title: Đồ thị vận tốc - thời gian
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/02-acc-velocity-graphs.md
source_hash: "afbe1f23"
translator: agent
reviewed_by: ""
---

Một danh sách các số chỉ của đồng hồ tốc độ cùng với thời điểm của chúng trở thành một đồ thị khi bạn vẽ mỗi số chỉ theo thời điểm của nó. Mục này đọc gia tốc từ một đồ thị như vậy, và cho thấy đồ thị cho bạn biết điều gì mà một số chỉ không cho biết.

## Độ dốc là gia tốc

**Đồ thị vận tốc - thời gian** của một chuyển động trên một đường thẳng có thời gian $t$ trên trục ngang và vận tốc $v$, có dấu, trên trục đứng. Ô (a) của @fig:acc-constant-changing là đồ thị của chiếc ô tô ở @ex:acc-car. Giữa \qty{2}{s} và \qty{6}{s} vận tốc tăng từ \qty{5}{m/s} lên \qty{15}{m/s}. Độ tăng của đường thẳng là $\Delta v = \qty{10}{m/s}$ và khoảng ngang của nó là $\Delta t = \qty{4}{s}$. Vậy độ dốc của đường thẳng là $\Delta v / \Delta t = \qty{2.5}{m/s^2}$, chính là gia tốc của @eq:acc-definition.

::: figure fig:acc-constant-changing {fig=s14-03-constant-changing width=1}
(a) Một gia tốc không đổi: một đồ thị vận tốc - thời gian thẳng, với một tam giác độ dốc. (b) Một gia tốc thay đổi: một đồ thị cong, với tiếp tuyến tại điểm P. Trong mỗi ô, đồ thị càng dốc thì gia tốc càng lớn.
:::

Độ dốc của một đồ thị vận tốc - thời gian là gia tốc. Đây là ý của @sec:vel-instantaneous, tiến thêm một bước: độ dốc của một đồ thị vị trí - thời gian là vận tốc, và độ dốc của một đồ thị vận tốc - thời gian là gia tốc. Một phần dốc lên có $a > 0$, một phần dốc xuống có $a < 0$, và một phần nằm ngang có $a = 0$.

## Gia tốc không đổi và gia tốc thay đổi

Một chuyển động có **gia tốc không đổi** khi vận tốc của nó thay đổi những lượng bằng nhau trong những thời gian bằng nhau. Khi đó đồ thị vận tốc - thời gian của nó là một đường thẳng, với cùng một độ dốc tại mỗi điểm, như ở ô (a). Điều ngược lại cũng đúng: một đồ thị vận tốc - thời gian thẳng có nghĩa là một gia tốc không đổi. Một đường nằm ngang là trường hợp riêng của một vận tốc không đổi, với $a = 0$.

Khi gia tốc thay đổi, đồ thị là đường cong. Chiếc ô tô ở ô (b) lúc đầu nhanh lên mạnh, rồi nhanh lên ngày càng ít, như một chiếc ô tô có người lái giữ nguyên chân ga. Gia tốc của nó tại một thời điểm là độ dốc của tiếp tuyến với đồ thị tại thời điểm đó, như vận tốc là độ dốc của một tiếp tuyến ở @sec:vel-instantaneous. Tiếp tuyến nét đứt tại P, lúc \qty{6}{s}, đi qua gần \qty{9}{m/s} lúc \qty{2}{s} và \qty{24}{m/s} lúc \qty{12}{s}. Độ dốc của nó là $(\qty{24}{m/s} - \qty{9}{m/s}) / \qty{10}{s} = \qty{1.5}{m/s^2}$. Gần $t = 0$ đường cong dốc hơn, nên gia tốc ở đó lớn hơn.

## Một chuyến đi có ba phần

Một chiếc ô tô chạy trên một con đường thẳng. Nó nhanh lên từ trạng thái đứng yên, giữ một tốc độ đều trong một lúc, rồi phanh tới khi dừng ở một ngã ba. @fig:acc-trip-slopes là đồ thị vận tốc - thời gian của nó, với chiều chuyển động là chiều dương. Mỗi phần của đồ thị là một đường thẳng, nên mỗi phần có một gia tốc không đổi, là độ dốc của phần đó.

::: figure fig:acc-trip-slopes {fig=s14-03-trip-slopes width=0.9}
Đồ thị vận tốc - thời gian của một chuyến đi có ba phần: nhanh lên, tốc độ đều, và phanh. Gia tốc của mỗi phần là độ dốc của nó, được ghi bên cạnh.
:::

Trong phần thứ nhất, vận tốc tăng từ 0 lên \qty{12}{m/s} trong \qty{6}{s}, nên $a = \qty{12}{m/s} / \qty{6}{s} = \qty{2}{m/s^2}$. Trong phần giữa, đường thẳng nằm ngang, nên vận tốc giữ ở \qty{12}{m/s} và $a = 0$. Phần cuối được tính trong ví dụ. Đồ thị không cho thấy ô tô ở đâu: độ cao của nó là vận tốc, không phải vị trí. @sec:acc-area tìm vị trí từ đồ thị.

::: example ex:acc-trip-braking (Phần phanh của chuyến đi)
Tìm gia tốc của ô tô trong phần cuối của chuyến đi, từ \qty{16}{s} tới \qty{20}{s} ở @fig:acc-trip-slopes.

Phần này thẳng, nên độ dốc của nó là gia tốc tại mỗi thời điểm trong phần đó. Hãy đọc hai đầu: \qty{12}{m/s} lúc \qty{16}{s} và \qty{0}{m/s} lúc \qty{20}{s}. Sự thay đổi của vận tốc là $\Delta v = \qty{0}{m/s} - \qty{12}{m/s} = \qty{-12}{m/s}$ và khoảng thời gian là $\Delta t = \qty{20}{s} - \qty{16}{s} = \qty{4}{s}$, nên
$$ a = \frac{\Delta v}{\Delta t} = \qty{-3}{m/s^2}. $$

Kiểm tra: đường thẳng dốc xuống, nên độ dốc là âm. Vận tốc dương, nên $v$ và $a$ trái dấu và ô tô chậm lại, như quy tắc của @sec:acc-changing-velocity nói. Ô tô mất \qty{3}{m/s} trong mỗi giây, và trong \qty{4}{s} nó mất cả \qty{12}{m/s}.
:::

Các góc của @fig:acc-trip-slopes là góc nhọn, nên gia tốc nhảy bậc lúc \qty{6}{s} và lúc \qty{16}{s}. Một ô tô thật cần một thời gian ngắn để thay đổi gia tốc, và đồ thị của nó tròn đi ở mỗi góc. Các phần thẳng là một mô hình. Mô hình đó tốt khi những thời gian ngắn này nhỏ so với các phần.

## Đồ thị và đồng hồ tốc độ

@fig:acc-speedometer-graph đặt một đồng hồ tốc độ phía trên ba điểm của cùng chuyến đi đó. Tại P, lúc \qty{3}{s}, và tại R, lúc \qty{18}{s}, vận tốc là \qty{6}{m/s}, nên cả hai mặt đồng hồ chỉ \qty{21.6}{km/h}, vì \qty{1}{m/s} là \qty{3.6}{km/h}. Hai mặt đồng hồ giống nhau, nhưng hai chuyển động thì không. Tại P ô tô nhanh lên, và vận tốc của nó tăng \qty{2}{m/s} trong mỗi giây. Tại R nó chậm lại, và vận tốc của nó giảm \qty{3}{m/s} trong mỗi giây. Tại Q kim của mặt đồng hồ đứng yên.

::: figure fig:acc-speedometer-graph {fig=s14-03-speedometer-graph width=1}
Chuyến đi của @fig:acc-trip-slopes với đồng hồ tốc độ tại ba thời điểm P, Q và R. Hãy so sánh các mặt đồng hồ của P và R, rồi so sánh độ dốc của đồ thị tại P và tại R.
:::

Một số chỉ của mặt đồng hồ không thể phân biệt P với R. Đồ thị cho thấy ngay sự khác nhau, ở độ dốc của nó. Điều này trả lời câu hỏi của chương. Một đồ thị vận tốc - thời gian cho thấy gia tốc tại mỗi thời điểm như một độ dốc, và chiều chuyển động như dấu của $v$, điều mà một đồng hồ tốc độ không bao giờ cho thấy. @sec:acc-area cho thấy đồ thị đó còn chứa cả độ dịch chuyển.

::: check chk:acc-velocity-graphs
1. Một đồ thị vận tốc - thời gian là một đường nằm ngang ở \qty{-4}{m/s}. Gia tốc bằng bao nhiêu, và vật chuyển động thế nào?
2. Một đồ thị vận tốc - thời gian thẳng đi từ \qty{-6}{m/s} lúc \qty{0}{s} tới \qty{2}{m/s} lúc \qty{4}{s}. Tìm gia tốc, và thời điểm mà vật đứng yên.
3. Làm sao bạn thấy trên một đồ thị vận tốc - thời gian rằng một vật đứng yên trong một lúc?
:::

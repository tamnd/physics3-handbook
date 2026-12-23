---
title: Khi lực thay đổi
source: content/S14-motion-and-newtons-laws/07-newtons-second-law/05-snd-changing-force.md
source_hash: "6826e0e9"
translator: agent
reviewed_by: ""
---

Trong các ví dụ của @sec:snd-method các lực giữ nguyên, nên gia tốc giữ nguyên. Các lực đẩy thật thì thay đổi. Một cú đá tăng lên rồi tắt đi trong khoảng một phần trăm giây, và một người bạn đẩy bạn trên ván trượt thì bắt đầu đẩy nhẹ nhàng rồi buông tay. Định luật 2 Newton đúng ở mỗi thời điểm: tại mỗi thời điểm, gia tốc của một vật có khối lượng không đổi là $a = F_\text{net}/m$, với hợp lực tại thời điểm đó. Mục này đọc đồ thị của một lực thay đổi, và tìm chuyển động từ đồ thị đó.

## Đồ thị lực - thời gian và đồ thị gia tốc - thời gian của nó

Một cảm biến lực ghi lại một lực nhiều lần trong mỗi giây. Đồ thị của lực theo thời gian mà nó vẽ là một đồ thị lực - thời gian. Hãy chia mỗi giá trị của hợp lực cho khối lượng, và bạn được đồ thị gia tốc - thời gian của vật. Hai đồ thị có cùng hình dạng; chỉ các con số trên trục thẳng đứng thay đổi.

@fig:snd-force-graph cho thấy một lực đẩy giả định lên một xe đẩy có khối lượng $m = \qty{2.0}{kg}$ trên một sàn nhà nằm ngang không có ma sát. Lực đẩy là lực duy nhất dọc theo sàn nhà, nên nó là hợp lực. Nó tăng đều từ 0 tới \qty{4.0}{N} trong \qty{2.0}{s} đầu tiên. Nó giữ ở \qty{4.0}{N} cho tới \qty{4.0}{s}, rồi nó dừng. Chia cho \qty{2.0}{kg}, các giá trị này cho một gia tốc tăng từ 0 tới \qty{2.0}{m/s^2}, giữ ở \qty{2.0}{m/s^2}, và giảm về 0 tại \qty{4.0}{s}.

::: figure fig:snd-force-graph {fig=s14-07-force-graph width=1 interactive=snd-force-graph}
Một lực đẩy lên một xe đẩy \qty{2.0}{kg} trên một sàn nhà nằm ngang không có ma sát (các số liệu giả định), và chuyển động mà nó gây ra. Trên: đồ thị lực - thời gian. Giữa: đồ thị gia tốc - thời gian, cùng hình dạng đó chia cho khối lượng. Dưới: đồ thị vận tốc - thời gian. Hãy nhìn các thời điểm lực thay đổi: đồ thị vận tốc cong lên trong khi lực đẩy tăng, đi lên theo một đường thẳng trong khi lực đẩy đều, và nằm ngang khi lực đẩy dừng. Trên trang web, bạn dùng thanh trượt để đặt lực đẩy lớn nhất, thời gian tăng, giữ và giảm của nó, cùng khối lượng, và hai đồ thị bên dưới đi theo.
:::

## Một lực đẩy tăng lên

Trong khi lực đẩy tăng, gia tốc tăng. Vận tốc đi lên, và nó đi lên ngày càng nhanh: đồ thị vận tốc - thời gian cong lên, vì độ dốc của nó là gia tốc (@sec:acc-velocity-graphs). Trong khi lực đẩy đều, gia tốc không đổi và đồ thị vận tốc là một đường thẳng, như ở Chương 3.

## Một lực đẩy dừng lại

Khi lực đẩy dừng, hợp lực tác dụng lên xe đẩy bằng không, nên gia tốc của nó bằng không. Xe đẩy không chậm lại: nó giữ vận tốc mà nó có tại thời điểm đó, như định luật 1 Newton nói (@law:inr-first-law). Vận tốc của nó lớn nhất khi lực đẩy kết thúc, không phải khi lực đẩy lớn nhất.

Trên một sàn nhà thật, lực ma sát tác dụng lên một xe đẩy đang chuyển động. Ở @fig:snd-push-stops một bàn tay đẩy cùng xe đẩy đó với \qty{3.0}{N} trong \qty{2.0}{s}, ngược với một lực ma sát \qty{1.0}{N}. Trong khi bàn tay đẩy, $F_\text{net} = \qty{3.0}{N} - \qty{1.0}{N} = \qty{2.0}{N}$ và $a = \qty{2.0}{N} / \qty{2.0}{kg} = \qty{1.0}{m/s^2}$, nên xe đẩy đạt tới $\qty{1.0}{m/s^2} \times \qty{2.0}{s} = \qty{2.0}{m/s}$. Khi bàn tay buông ra, chỉ còn lại lực ma sát: $F_\text{net} = \qty{-1.0}{N}$ và $a = \qty{-0.50}{m/s^2}$. Xe đẩy chậm lại và dừng $\qty{2.0}{m/s} / \qty{0.50}{m/s^2} = \qty{4.0}{s}$ sau đó. Khi xe đẩy đã đứng yên, lực ma sát cũng mất, và xe đẩy tiếp tục đứng yên.

::: figure fig:snd-push-stops {fig=s14-07-push-stops width=1}
Một lực đẩy \qty{3.0}{N} trong \qty{2.0}{s} lên một xe đẩy \qty{2.0}{kg}, ngược với một lực ma sát \qty{1.0}{N} (các số liệu giả định). (a) Hợp lực theo thời gian. (b) Gia tốc, cùng hình dạng đó chia cho khối lượng. (c) Vận tốc: nó tăng lên trong khi bàn tay đẩy, và giảm theo một đường thẳng về không sau khi bàn tay buông ra.
:::

## Vận tốc từ diện tích

Ở @sec:acc-area diện tích dưới một đồ thị vận tốc - thời gian cho độ dịch chuyển. Cùng ý đó áp dụng được cho đồ thị gia tốc - thời gian. Trong một khoảng thời gian ngắn $\Delta t$ gia tốc gần như không đổi, nên vận tốc thay đổi một lượng $a\,\Delta t$: diện tích của một dải mảnh dưới đồ thị gia tốc - thời gian. Hãy cộng các dải lại để được quy tắc. *Độ thay đổi vận tốc giữa hai thời điểm là diện tích dưới đồ thị gia tốc - thời gian giữa hai thời điểm đó.* Như ở @sec:acc-area, một diện tích nằm dưới trục thời gian được tính là âm.

Ở @fig:snd-force-graph diện tích dưới đồ thị gia tốc từ 0 tới \qty{2.0}{s} là một tam giác, $\frac{1}{2} \times \qty{2.0}{s} \times \qty{2.0}{m/s^2} = \qty{2.0}{m/s}$. Từ \qty{2.0}{s} tới \qty{4.0}{s} nó là một hình chữ nhật, $\qty{2.0}{s} \times \qty{2.0}{m/s^2} = \qty{4.0}{m/s}$. Xe đẩy xuất phát từ trạng thái đứng yên, nên cuối cùng nó có $\qty{2.0}{m/s} + \qty{4.0}{m/s} = \qty{6.0}{m/s}$, độ cao của phần nằm ngang của đồ thị vận tốc.

::: example ex:snd-push-area (Tốc độ sau một lực đẩy)
Một người trượt ván đứng yên trên một tấm ván trên mặt đất nằm ngang. Người trượt ván và tấm ván có khối lượng $m = \qty{50}{kg}$. Một người bạn đẩy họ về phía trước. Lực đẩy tăng đều từ 0 tới \qty{150}{N} trong \qty{0.40}{s}, giữ ở \qty{150}{N} trong \qty{0.60}{s}, và giảm đều về 0 trong \qty{0.40}{s} (các số liệu giả định). Bỏ qua lực cản lăn; nó nhỏ. Tìm tốc độ sau lực đẩy.

*Một vật:* người trượt ván và tấm ván cùng nhau. Dọc theo mặt đất, lực duy nhất là lực đẩy của người bạn, nên nó là hợp lực. *Một trục:* chiều dương hướng về phía trước.

Gia tốc lớn nhất là $a = F_\text{net}/m = \qty{150}{N} / \qty{50}{kg} = \qty{3.0}{m/s^2}$. Đồ thị gia tốc - thời gian có cùng hình dạng với lực đẩy: một hình thang, @fig:snd-push-area. Diện tích của nó có ba phần:
$$ \frac{1}{2} \times \qty{0.40}{s} \times \qty{3.0}{m/s^2} = \qty{0.60}{m/s}, \quad \qty{0.60}{s} \times \qty{3.0}{m/s^2} = \qty{1.8}{m/s}, \quad \frac{1}{2} \times \qty{0.40}{s} \times \qty{3.0}{m/s^2} = \qty{0.60}{m/s}. $$
Vậy $\Delta v = \qty{0.60}{m/s} + \qty{1.8}{m/s} + \qty{0.60}{m/s} = \qty{3.0}{m/s}$. Người trượt ván xuất phát từ trạng thái đứng yên, nên tốc độ sau lực đẩy là \qty{3.0}{m/s}.

Kiểm tra: hai phần dốc gộp lại có diện tích bằng một hình chữ nhật rộng \qty{0.40}{s}. Vậy lực đẩy cho cùng tốc độ như một lực đẩy đều \qty{150}{N} trong $\qty{0.60}{s} + \qty{0.40}{s} = \qty{1.00}{s}$: $\qty{3.0}{m/s^2} \times \qty{1.00}{s} = \qty{3.0}{m/s}$.
:::

::: figure fig:snd-push-area {fig=s14-07-push-area width=1}
Lực đẩy của @ex:snd-push-area. (a) Đồ thị lực - thời gian của lực đẩy, một hình thang. (b) Đồ thị gia tốc - thời gian, cùng hình dạng đó chia cho khối lượng. Diện tích của nó, gồm ba phần tô màu, là tốc độ mà lực đẩy tạo ra.
:::

::: check chk:snd-changing-force
1. Một lực đẩy đều \qty{6.0}{N} tác dụng trong \qty{0.50}{s} lên một xe đẩy \qty{4.0}{kg} không có ma sát, rồi dừng. Hãy phác họa đồ thị lực - thời gian và đồ thị gia tốc - thời gian, và tìm tốc độ mà xe đẩy thu thêm được.
2. Ở @fig:snd-force-graph, lực đẩy lớn nhất tại thời điểm nào? Vận tốc lớn nhất tại thời điểm nào?
3. Một cú đá vào một quả bóng đá \qty{0.43}{kg} đang đứng yên kéo dài \qty{0.010}{s}. Đồ thị lực - thời gian của nó là một tam giác có đỉnh \qty{900}{N}. Tìm tốc độ của quả bóng sau cú đá.
4. Một xe đẩy lăn trên một tấm thảm sau một cú đẩy. Hãy phác họa đồ thị gia tốc - thời gian của nó từ lúc bàn tay buông ra cho tới một lúc sau khi xe đẩy dừng lại.
:::

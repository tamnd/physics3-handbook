---
title: Quán tính và định luật 1 Newton
source: content/S14-motion-and-newtons-laws/06-newtons-first-law/02-inr-inertia.md
source_hash: "edfa427c"
translator: agent
reviewed_by: ""
---

Đẩy một cái hộp dọc theo sàn nhà rồi buông tay. Cái hộp dừng lại sau một quãng ngắn. Aristotle dạy rằng một vật chỉ chuyển động khi có một thứ gì đó đẩy hoặc kéo nó, và cái hộp có vẻ đồng ý với điều đó. Galileo thấy rằng cái hộp dừng lại vì một lí do khác. Mục này đi theo lập luận của ông tới định luật 1 Newton.

## Hai máng nghiêng của Galileo

Galileo mô tả lập luận của ông trong Ngày thứ Ba của cuốn *Hai khoa học mới* năm 1638. Một quả bóng lăn xuống một máng nghiêng rồi lăn lên một máng nghiêng thứ hai. Nó lên tới độ cao mà từ đó nó đã xuất phát, dù độ dốc của máng thứ hai là bao nhiêu [@galilei1914, p. 217]. Ông coi điều này là một tiên đề và củng cố nó bằng một con lắc. Sợi dây của con lắc vướng vào một cái đinh, và quả nặng vẫn lên tới độ cao ban đầu của nó [@galilei1914, pp. 170-172].

Bây giờ hãy làm cho máng thứ hai bớt dốc, @fig:inr-galileo-ramps. Quả bóng phải lăn xa hơn dọc theo máng để lên tới cùng độ cao. Hãy làm cho máng thứ hai ngày càng thoải hơn, và quả bóng lăn ngày càng xa hơn. Hãy làm cho nó nằm ngang. Khi đó quả bóng không bao giờ lên tới độ cao ban đầu, và không có gì làm nó chậm lại. Nó tiếp tục lăn với tốc độ đều chừng nào máng nằm ngang còn kéo dài.

::: figure fig:inr-galileo-ramps {fig=s14-06-galileo-ramps width=1 interactive=inr-galileo-ramps}
Hai máng nghiêng của Galileo. Một quả bóng xuất phát từ trạng thái đứng yên trên máng bên trái và lăn lên một máng thứ hai tới độ cao của điểm xuất phát, đường nét đứt. Máng thứ hai càng thoải, quả bóng lăn càng xa. Trên một máng thứ hai nằm ngang, nó không bao giờ lên tới độ cao đó. Trong hình động, bạn tự làm cho máng thứ hai thoải dần.
:::

Galileo viết rằng "bất kì vận tốc nào, một khi đã được truyền cho một vật chuyển động, sẽ được giữ nguyên một cách chặt chẽ chừng nào các nguyên nhân bên ngoài gây ra sự tăng tốc hoặc sự chậm lại được loại bỏ" [@galilei1914, p. 215]. Ông nói thêm rằng điều kiện này "chỉ có được trên các mặt phẳng nằm ngang". Trên một dốc xuống, lực kéo của Trái Đất làm quả bóng nhanh lên. Trên một dốc lên, nó làm quả bóng chậm lại. Trên một mặt phẳng nằm ngang, không điều nào xảy ra, nên một chuyển động dọc theo mặt đó là mãi mãi. Galileo dùng cùng ý này trong Ngày thứ Tư, cho một quả bóng lăn khỏi mép một cái bàn nằm ngang [@galilei1914, pp. 244-245].

Một quả bóng thật dừng lại thấp hơn độ cao ban đầu một chút, và một quả bóng thật trên một sàn nhà nằm ngang chậm dần rồi dừng lại. Galileo đổ lỗi cho lực ma sát và không khí, chứ không phải cho việc thiếu một lực đẩy. Một thí nghiệm tưởng tượng cho thấy vì sao điều này quan trọng.

## Lực ma sát ngày càng nhỏ

Một cây gậy khúc côn cầu truyền cho một cái đĩa một vận tốc \qty{2.0}{m/s}, rồi cây gậy rời khỏi đĩa. Cái đĩa trượt trên cát, trên thảm hoặc trên băng. Lực ma sát làm nó chậm lại, với một mức khác nhau trên mỗi mặt.

::: example ex:inr-puck (Cái đĩa trượt được bao xa?)
Trên băng, cái đĩa chậm đi \qty{0.50}{m/s} trong mỗi giây (số liệu giả định). Nó trượt được bao xa trước khi dừng lại?

Chọn chiều dương theo chiều chuyển động. Cái đĩa bắt đầu với $v_0 = \qty{2.0}{m/s}$, kết thúc với $v = \qty{0}{m/s}$, và có một gia tốc không đổi $a = \qty{-0.50}{m/s^2}$. @eq:acc-v2, $v^2 = v_0^2 + 2a\,\Delta x$, cho
$$ \Delta x = \frac{v^2 - v_0^2}{2a} = \qty{4.0}{m}. $$
Cái đĩa trượt được \qty{4.0}{m} trên băng.

Kiểm tra: tốc độ giảm từ \qty{2.0}{m/s} xuống không trong \qty{4.0}{s}, với tốc độ trung bình \qty{1.0}{m/s}. Lại được \qty{4.0}{m}.
:::

Trên thảm, cái đĩa chậm đi \qty{3.0}{m/s} trong mỗi giây, và cùng phép tính đó cho \qty{0.67}{m}. Trên cát, nó chậm đi \qty{6.0}{m/s} trong mỗi giây và chỉ trượt được \qty{0.33}{m}, @fig:inr-puck-surfaces. Mặt càng nhẵn, cái đĩa trượt càng xa. Mỗi lần lực ma sát nhỏ hơn, cái đĩa giữ vận tốc của nó lâu hơn. Không có lực ma sát và không có không khí, sẽ không có gì làm cái đĩa chậm lại. Nó sẽ giữ nguyên vận tốc của nó. Trong bài thực hành ở @sec:inr-coasting-lab, bạn đo cùng xu hướng này với một chiếc xe đẩy.

::: figure fig:inr-puck-surfaces {fig=s14-06-puck-surfaces width=1}
Một cái đĩa bắt đầu với cùng một vận tốc trên cát, trên thảm và trên băng. Dấu đánh dấu cho thấy nơi nó dừng lại. Mặt càng nhẵn, cái đĩa trượt càng xa.
:::

## Quán tính

Hai máng nghiêng của Galileo và cái đĩa cho thấy cùng một điều. Một vật giữ nguyên vận tốc của nó trừ khi có một thứ gì đó tác dụng lên nó. Không cần gì để giữ cho một vật tiếp tục chuyển động. Cần một lực để thay đổi cách nó chuyển động. Tính chất giữ nguyên vận tốc của một vật là **quán tính** của nó. Một vật đang đứng yên thì tiếp tục đứng yên, và một vật đang chuyển động thì tiếp tục chuyển động, cho tới khi một lực thay đổi điều này.

Một số vật có quán tính lớn hơn những vật khác. Một xe đẩy siêu thị chất đầy chai khó bắt đầu chuyển động hơn một xe trống, và khó dừng lại hơn. Chương 7 chỉ ra rằng khối lượng của một vật là số đo quán tính của nó.

Bạn có thể thấy quán tính với một đồng xu, một lá bài và một cái cốc, @fig:inr-coin-card. Đặt lá bài lên cái cốc và đồng xu lên lá bài, ở phía trên miệng cốc. Búng lá bài thật mạnh và nhanh dọc theo mặt bàn. Lá bài bay ra, và đồng xu rơi vào trong cốc. Lực ma sát của lá bài kéo đồng xu, nhưng chỉ trong một thời gian ngắn, nên vận tốc của đồng xu hầu như không thay đổi. Đồng xu vẫn ở phía trên cái cốc, và sau đó không còn gì đỡ nó. Hãy kéo lá bài thật chậm, và lực ma sát có đủ thời gian để kéo đồng xu đi cùng với lá bài.

::: figure fig:inr-coin-card {fig=s14-06-coin-card width=1}
Quán tính với một đồng xu. (a) Một đồng xu nằm trên một lá bài đặt trên một cái cốc, và một ngón tay sắp búng lá bài. (b) Lá bài bay ra. Đồng xu giữ nguyên vận tốc bằng không của nó dọc theo mặt bàn và rơi vào trong cốc.
:::

## Định luật 1 Newton

Newton đặt ý của Galileo lên đầu ba định luật chuyển động của ông, trong cuốn *Principia* năm 1687. Đây là định luật đó theo một bản dịch hiện đại [@newton1999, p. 416]. "Mọi vật vẫn giữ trạng thái đứng yên hoặc chuyển động đều theo một đường thẳng của nó, trừ khi nó bị buộc phải thay đổi trạng thái đó bởi các lực tác dụng vào nó." Theo lời của cuốn sách này:

::: law law:inr-first-law (Định luật 1 Newton) {evidence=lab:inr-coasting-cart lean="none: an empirical law; the evidence is Galileo's ramps, the coasting cart of the lab and every body that coasts with little friction"}
Trong một hệ quy chiếu quán tính, một vật có hợp lực tác dụng lên nó bằng không thì giữ nguyên vận tốc của nó. Nếu nó đang đứng yên, nó tiếp tục đứng yên. Nếu nó đang chuyển động, nó chuyển động trên một đường thẳng với tốc độ đều.
:::

Phát biểu này là **định luật 1 Newton**, còn được gọi là định luật quán tính. Hãy đọc kĩ hai điều kiện của nó.

- Hợp lực bằng không. Định luật không đòi hỏi không có lực nào. Một cái đĩa trên băng có lực kéo của Trái Đất và lực đẩy của mặt băng tác dụng lên nó, nhưng hai lực này cân bằng nhau, như ở @sec:inr-force. @sec:inr-equilibrium xét những vật như thế này.
- Hệ quy chiếu là một hệ quy chiếu quán tính. Định luật đúng với các vận tốc đo trong một số hệ quy chiếu, nhưng không đúng trong những hệ quy chiếu khác. @sec:inr-frames cho biết đó là những hệ quy chiếu nào.

Định luật cũng dùng được theo chiều ngược lại. Nếu vận tốc của một vật thay đổi, thì hợp lực tác dụng lên nó khác không. Sự thay đổi có thể là ở tốc độ hoặc ở hướng. Một ô tô đi qua một khúc cua với tốc độ đều thì thay đổi hướng của vận tốc, như ở @sec:tdm-vectors. Vì vậy hợp lực tác dụng lên ô tô khác không, mặc dù tốc độ của nó vẫn như cũ.

Định luật 1 Newton cho biết khi nào một vận tốc thay đổi. Nó không cho biết thay đổi bao nhiêu. Định luật 2 Newton, ở Chương 7, cho quy tắc đó.

::: check chk:inr-inertia
1. Một cái đĩa trượt trên băng và chậm đi \qty{0.50}{m/s} trong mỗi giây. Nó bắt đầu với \qty{1.0}{m/s}. Nó trượt được bao xa?
2. Trong hai máng nghiêng của Galileo, vì sao một quả bóng trên một máng thứ hai nằm ngang không bao giờ dừng lại, nếu không có lực ma sát?
3. Một ô tô chạy với tốc độ đều \qty{15}{m/s} qua một khúc cua. Hợp lực tác dụng lên nó có bằng không không? Nêu lí do của bạn.
4. Vì sao bạn phải búng lá bài thật nhanh trong trò ảo thuật ở @fig:inr-coin-card?
5. Một quả bóng treo đứng yên ở đầu một sợi dây. Hãy gọi tên các lực tác dụng lên nó. Hợp lực tác dụng lên nó bằng bao nhiêu?
:::

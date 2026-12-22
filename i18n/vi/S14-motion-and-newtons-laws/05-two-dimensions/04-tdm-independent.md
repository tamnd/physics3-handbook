---
title: Hai chuyển động cùng lúc
source: content/S14-motion-and-newtons-laws/05-two-dimensions/04-tdm-independent.md
source_hash: "f7523e94"
translator: agent
reviewed_by: ""
---

Ô Dự đoán đã hỏi quả bóng nào trong hai quả bóng tới sàn trước: quả rơi từ mép một cái bàn, hay quả bị đẩy ra theo phương ngang vào cùng thời điểm đó. Mục này cho câu trả lời.

## Một tiếng cạch hay hai

Đặt một cây thước nằm phẳng trên một cái bàn, với một đầu chìa ra ngoài mép bàn, và đặt một đồng xu lên đầu đó. Đặt một đồng xu thứ hai trên bàn, bên cạnh chính đầu đó. Dùng một ngón tay giữ cây thước ở chính giữa, và đánh vào đầu kia của nó theo phương ngang. Đầu ngoài quay ra khỏi chỗ bên dưới đồng xu thứ nhất, đồng xu này rơi từ trạng thái đứng yên, và đầu ngoài đẩy đồng xu thứ hai bay ra theo phương ngang. Bạn nghe thấy một tiếng cạch, không phải hai: hai đồng xu chạm sàn cùng lúc. Đánh vào cây thước mạnh hơn, đồng xu thứ hai chạm sàn xa hơn, nhưng bạn vẫn chỉ nghe thấy một tiếng cạch.

## Một ảnh hoạt nghiệm

@fig:tdm-two-balls cho thấy thí nghiệm này với hai quả bóng và một đèn chớp sáng mỗi \qty{0.05}{s}. Cả hai quả bóng rời mép một cái bàn cao \qty{0.80}{m} vào cùng một thời điểm. Quả bóng A rơi từ trạng thái đứng yên, và quả bóng B rời mép bàn theo phương ngang với tốc độ \qty{1.5}{m/s}. Hình được tính khi không có không khí; nó không phải một bức ảnh.

::: figure fig:tdm-two-balls {fig=s14-05-two-balls width=0.9 interactive=tdm-two-balls}
Hai quả bóng rời mép một cái bàn cao \qty{0.80}{m} vào cùng một thời điểm, được vẽ mỗi \qty{0.05}{s} (được tính, không phải một bức ảnh). Quả bóng A rơi từ trạng thái đứng yên, và quả bóng B rời mép bàn theo phương ngang với tốc độ \qty{1.5}{m/s}. Các đường nét đứt nối hai quả bóng ở mỗi lần chớp.
:::

Theo phương ngang: quả bóng B đi sang phải \qty{7.5}{cm} từ lần chớp này tới lần chớp sau, mỗi lần cùng một khoảng như nhau, nên vận tốc theo phương ngang của nó giữ nguyên \qty{1.5}{m/s}. Theo phương thẳng đứng: ở mỗi lần chớp hai quả bóng ở cùng một độ cao, nên các đường nét đứt nằm ngang. Sau \qty{0.1}{s} cả hai quả bóng đã rơi \qty{4.9}{cm}, sau \qty{0.2}{s} cả hai đã rơi \qty{19.6}{cm}, và sau \qty{0.4}{s} cả hai đã rơi \qty{78.5}{cm}. Đây là các quãng đường của một lần rơi từ trạng thái đứng yên ở Chương 4. Chuyển động theo phương ngang không làm thay đổi chuyển động theo phương thẳng đứng, nên hai quả bóng chạm sàn cùng lúc.

## Hai chuyển động trên hai trục

Cho trục $x$ hướng theo phương ngang, theo hướng ném, và trục $y$ hướng lên. Đặt gốc tọa độ tại điểm quả bóng B rời mặt bàn, và bắt đầu tính giờ ở đó. Khi đó quả bóng B có hai chuyển động trên một đường thẳng, mỗi chuyển động trên một trục.

Theo phương ngang: trong không khí không có gì đẩy quả bóng sang bên, nếu bỏ qua không khí. Vì vậy vận tốc theo phương ngang $v_x$ của nó giữ nguyên, và gia tốc theo phương ngang của nó bằng không. Chương 6 cho thấy một vật không cần lực để tiếp tục chuyển động. Đây là chuyển động với vận tốc không đổi của Chương 2:
$$ x = v_x t . $$ {#eq:tdm-x}

Theo phương thẳng đứng: quả bóng rơi tự do, với $a_y = -g$, như ở Chương 4. Nó rời mặt bàn theo phương ngang, nên vận tốc theo phương thẳng đứng của nó bắt đầu từ không, như với một quả bóng được thả từ trạng thái đứng yên. @eq:ffa-drop-v và @eq:ffa-drop-y cho
$$ v_y = -g t , \qquad y = -\frac{1}{2} g t^2 . $$

Hai chuyển động chỉ có chung thời gian $t$. Trong @fig:tdm-xy-time đồ thị của $x$ là một đường thẳng có độ dốc $v_x$, và đồ thị của $y$ là parabol của một lần rơi từ trạng thái đứng yên, giống như của quả bóng A.

::: figure fig:tdm-xy-time {fig=s14-05-xy-time width=1}
Các vị trí của quả bóng B của @fig:tdm-two-balls theo thời gian, với gốc tọa độ ở mép bàn. (a) Vị trí theo phương ngang $x$, một đường thẳng có độ dốc \qty{1.5}{m/s}. (b) Vị trí theo phương thẳng đứng $y$, parabol của một lần rơi từ trạng thái đứng yên; quả bóng A có cùng đồ thị này. Các chấm là các lần chớp của @fig:tdm-two-balls.
:::

Vận tốc $\mathbf{v}$ của quả bóng B có các thành phần $v_x$, giữ nguyên, và $v_y$, tăng theo hướng xuống \qty{9.81}{m/s} trong mỗi giây. @sec:tdm-horizontal-launch cộng chúng bằng @eq:tdm-pythagoras và tìm chỗ quả bóng chạm sàn.

Một vật chuyển động trong không khí sau khi được ném, với trọng lực là lực đáng kể duy nhất tác dụng lên nó, là một **vật bị ném**. Các quy tắc này đúng cho mọi vật bị ném ở gần mặt đất, nếu không khí không đáng kể. Chúng không đúng khi một cái bàn hay một bàn tay vẫn còn đẩy vật.

::: check chk:tdm-independent
1. Quả bóng B của @fig:tdm-two-balls rời mép bàn với tốc độ \qty{3.0}{m/s}. Các hình của nó cách nhau bao xa theo phương ngang? Nó chạm sàn trước quả bóng A, cùng lúc với nó, hay sau nó?
2. Gia tốc theo phương ngang của quả bóng B trong không khí là bao nhiêu? Gia tốc theo phương thẳng đứng của nó là bao nhiêu?
3. Cây thước đẩy đồng xu thứ hai một chút lên trên, cũng như sang bên. Bây giờ đồng xu nào chạm sàn trước?
:::

---
title: Vận tốc tại một thời điểm
source: content/S14-motion-and-newtons-laws/02-position-and-velocity/04-vel-instantaneous.md
source_hash: "fa1f6df2"
translator: agent
reviewed_by: ""
---

Làm sao đồng hồ tốc độ cho một con số ở mỗi thời điểm, khi vận tốc trung bình cần hai thời điểm và khoảng thời gian giữa chúng? Mục này tìm vận tốc tại một thời điểm từ đồ thị vị trí theo thời gian, bằng cách làm cho khoảng thời gian ngắn dần.

## Các khoảng thời gian ngắn dần

Một chiếc xe đẩy lăn từ trạng thái nghỉ xuống một con dốc dài và thoải. Vị trí của nó, đo dọc theo con dốc từ điểm xuất phát, là $x = 0{,}5\,t^2$, với $x$ tính bằng mét và $t$ tính bằng giây. Đồ thị ở @fig:vel-chords-tangent là một đường cong: trong mỗi giây, chiếc xe đi xa hơn so với giây trước đó.

Lấy điểm P tại \qty{2}{s}, khi chiếc xe ở \qty{2}{m}. Vận tốc trung bình từ \qty{2}{s} đến \qty{4}{s} là độ dốc của dây cung từ P đến điểm tại \qty{4}{s}, như ở @sec:vel-average. Chiếc xe ở \qty{8}{m} tại \qty{4}{s}, nên độ dốc là $\qty{6}{m} / \qty{2}{s} = \qty{3.0}{m/s}$. Bảng cho độ dốc của các dây cung có đầu cuối ngày càng gần P.

| Khoảng thời gian | $\Delta x$ | $\Delta t$ | Độ dốc của dây cung |
| --- | --- | --- | --- |
| 2 s đến 4 s | \qty{6}{m} | \qty{2}{s} | \qty{3.0}{m/s} |
| 2 s đến 3 s | \qty{2.5}{m} | \qty{1}{s} | \qty{2.5}{m/s} |
| 2 s đến 2,5 s | \qty{1.125}{m} | \qty{0.5}{s} | \qty{2.25}{m/s} |
| 2 s đến 2,1 s | \qty{0.205}{m} | \qty{0.1}{s} | \qty{2.05}{m/s} |

::: figure fig:vel-chords-tangent {fig=s14-02-chords-tangent width=0.9 interactive=vel-chord-tangent}
Vị trí của một chiếc xe đẩy lăn từ trạng thái nghỉ xuống một con dốc, $x = 0{,}5\,t^2$. Ba dây cung bắt đầu tại điểm P ở \qty{2}{s} và kết thúc tại \qty{4}{s}, \qty{3}{s} và \qty{2.5}{s}. Khi khoảng thời gian co lại, dây cung xoay dần về phía tiếp tuyến tại P, đường nét đứt, có độ dốc \qty{2.0}{m/s}.
:::

Các độ dốc ngày càng gần \qty{2.0}{m/s} khi khoảng thời gian co lại. Một dây cung có hai đầu gần nhau thì chạy dọc theo đường cong gần P. Cuối cùng nó trở thành *tiếp tuyến* tại P: đường thẳng chạm vào đường cong tại P và có cùng hướng với đường cong ở đó.

**Vận tốc** của một vật tại một thời điểm là độ dốc của tiếp tuyến với đồ thị vị trí theo thời gian của nó tại thời điểm đó. Nó còn được gọi là **vận tốc tức thời**, để phân biệt với vận tốc trung bình. Kí hiệu của nó là $v$, và giống như $\bar v$, nó có đơn vị m/s và có dấu. Chiếc xe đẩy ở @fig:vel-chords-tangent có $v = \qty{2.0}{m/s}$ tại \qty{2}{s}. Trong một khoảng thời gian ngắn, vận tốc trung bình gần với vận tốc tại mỗi thời điểm bên trong khoảng đó. Khoảng thời gian càng ngắn thì chúng càng gần nhau.

**Tốc độ** của một vật tại một thời điểm là độ lớn của vận tốc của nó, không có dấu. Một vận tốc \qty{-3}{m/s} và một vận tốc \qty{3}{m/s} có cùng tốc độ, \qty{3}{m/s}, theo hai hướng ngược nhau. Đồng hồ tốc độ cho biết tốc độ nhưng không cho biết hướng: nó chỉ cùng một số dù ô tô đi về phía bắc hay phía nam.

## Vẽ một tiếp tuyến

Để tìm vận tốc tại một thời điểm từ một đồ thị cong, hãy vẽ tiếp tuyến bằng thước kẻ. Đặt thước lên đường cong tại điểm đó. Xoay thước cho đến khi đường cong chạm vào thước ở đó và nằm về một phía của thước ở gần điểm đó. Hãy kẻ đường thẳng dài, qua gần hết đồ thị. Sau đó lấy hai điểm trên tiếp tuyến cách xa nhau và tìm độ dốc của nó, như ở @ex:msr-slope.

Một tiếp tuyến vẽ bằng mắt là không chắc chắn: thước có thể xoay một chút về mỗi phía mà vẫn trông đúng. Hai người thường tìm được các độ dốc khác nhau khoảng một phần mười. Vận tốc tìm từ một tiếp tuyến vẽ tay có nhiều nhất hai chữ số có nghĩa.

## Dốc, nằm ngang và dốc xuống

Trên một phần thẳng của đồ thị vị trí theo thời gian, tiếp tuyến tại mỗi điểm chính là đường thẳng đó. Vì vậy vận tốc là như nhau tại mỗi thời điểm của phần đó, và bằng vận tốc trung bình trong bất kì khoảng thời gian nào bên trong phần đó. Điều này chỉ đúng khi đồ thị còn thẳng, còn ở chỗ đồ thị cong, vận tốc thay đổi.

Một đồ thị dốc cho thấy một tốc độ lớn, và một đồ thị thoải cho thấy một tốc độ nhỏ. Một phần nằm ngang cho thấy một vật đứng yên: vị trí của nó không thay đổi, và vận tốc của nó bằng không. Một phần dốc xuống cho thấy một vận tốc âm: vật chuyển động theo chiều âm. Độ cao của đồ thị cho bạn biết gì? Nó cho vị trí, không phải vận tốc. Một điểm ở cao trên đồ thị thì ở xa gốc, và nó có thể thuộc về một vật đứng yên.

## Đồ thị từ các câu chuyện

Một câu chuyện về một chuyển động cho ta một đồ thị, và một đồ thị kể một câu chuyện. Mai đi bộ dọc theo một lối đi thẳng từ một cái cổng, là gốc, với chiều dương hướng ra xa cổng. Bạn ấy đi ra xa với nhịp đều trong \qty{20}{s} và đến \qty{30}{m}. Bạn ấy dừng lại \qty{10}{s} để nói chuyện với một người bạn, rồi đi bộ trở về cổng trong \qty{15}{s}. @fig:vel-story-graph cho thấy vị trí của bạn ấy theo thời gian.

::: figure fig:vel-story-graph {fig=s14-02-story-graph width=0.9 interactive=vel-walk-graph}
Vị trí của Mai trên một lối đi thẳng từ một cái cổng. Bạn ấy đi ra xa trong \qty{20}{s}, dừng lại \qty{10}{s} và đi bộ trở về cổng trong \qty{15}{s}. Vận tốc của mỗi phần thẳng là độ dốc của nó, được ghi bên cạnh.
:::

Mỗi phần của cuộc đi bộ là một đường thẳng, nên mỗi phần có một vận tốc. Từ 0 đến \qty{20}{s} độ dốc là $\qty{30}{m} / \qty{20}{s} = \qty{1.5}{m/s}$. Từ \qty{20}{s} đến \qty{30}{s} đường thẳng nằm ngang và vận tốc bằng không. Phần cuối được tính trong ví dụ. Cuộc đi bộ có dạng của hình (c) ở @fig:vel-predict-graphs, câu trả lời cho ô Dự đoán ở đầu chương. Hình (a) không bao giờ quay lại bức tường, và hình (b) không có lúc dừng. Hình (d) quay về trong thời gian bằng không, điều mà không người đi bộ nào làm được.

::: example ex:vel-straight-slope (Vận tốc từ một phần thẳng)
Hãy tìm vận tốc của Mai trên đường về, từ \qty{30}{s} đến \qty{45}{s} ở @fig:vel-story-graph.

Phần này thẳng, nên độ dốc của nó là vận tốc tại mỗi thời điểm của phần đó. Hãy đọc hai điểm ở hai đầu của nó: \qty{30}{m} tại \qty{30}{s}, và \qty{0}{m} tại \qty{45}{s}. Độ thay đổi vị trí là $\Delta x = \qty{0}{m} - \qty{30}{m} = \qty{-30}{m}$, và khoảng thời gian là $\Delta t = \qty{45}{s} - \qty{30}{s} = \qty{15}{s}$. Vậy vận tốc là
$$ v = \frac{\Delta x}{\Delta t} = \qty{-2.0}{m/s}. $$
Mai đi bộ trở về với tốc độ \qty{2.0}{m/s}, nhanh hơn lúc đi ra.

Kiểm tra: dấu là âm vì bạn ấy chuyển động về phía cổng, theo chiều âm, và đường thẳng dốc xuống. Với \qty{2.0}{m/s} bạn ấy đi hết \qty{30}{m} trong \qty{15}{s}, như đồ thị cho thấy.
:::

Các góc của @fig:vel-story-graph là góc nhọn, nên vận tốc nhảy bậc tại \qty{20}{s} và tại \qty{30}{s}. Một người đi bộ thật cần một khoảnh khắc để dừng lại và để bắt đầu đi, và đồ thị thật được làm tròn ở mỗi góc. Các phần thẳng là một mô hình tốt khi các khoảnh khắc này ngắn so với các phần.

::: check chk:vel-instantaneous
1. Một phần của đồ thị vị trí theo thời gian nằm ngang. Nó cho bạn biết gì về chuyển động?
2. Một phần thẳng của đồ thị đi từ \qty{4}{m} tại \qty{1}{s} đến \qty{10}{m} tại \qty{4}{s}. Hãy tìm vận tốc.
3. Một vật có vận tốc \qty{-15}{m/s}. Tốc độ của nó là bao nhiêu?
:::

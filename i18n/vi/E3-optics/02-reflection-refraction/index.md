---
title: Phản xạ và khúc xạ
source: content/E3-optics/02-reflection-refraction/index.md
source_hash: "decafbd7"
translator: agent
reviewed_by: ""
---

Hãy cắm ống hút vào cốc nước rồi nhìn từ bên cạnh. Ống hút như bị gãy ở mặt nước, và phần dưới nước trông ngắn hơn, gần mặt nước hơn thực tế. Giờ hãy chiếu bút laser qua thành một chai nhựa, vào tia nước phun ra từ một lỗ trên chai. Ánh sáng không đi tiếp theo đường thẳng. Nó bám theo đường cong của tia nước xuống dưới, và một chấm đỏ sáng lên ở chỗ tia nước vỡ ra trong bồn rửa (@fig:rfr-opening).

::: figure fig:rfr-opening {fig=e3-02-opening width=1}
(a) Ống hút trong cốc nước, nhìn từ bên cạnh. Các tia sáng từ phần dưới nước bị bẻ cong ở mặt nước, nên phần đó như nằm cao hơn và ống hút như bị gãy. (b) Chùm tia của bút laser đi qua thành chai vào tia nước phun ra từ một lỗ trên chai. Ánh sáng gặp mặt ngoài tia nước dưới góc lớn, và lần nào cũng bị phản xạ trở lại vào nước. Vì vậy nó đi theo tia nước xuống tận bồn rửa.
:::

Hai cảnh này chứa các câu hỏi của chương. Vì sao ánh sáng bị bẻ cong ở chỗ nó đi từ nước ra không khí, và bẻ cong bao nhiêu? Và vì sao ánh sáng trong tia nước cứ ở lại trong nước? Nước trong suốt, và trên đó chẳng có gương nào.

Cả hai câu trả lời đều bắt đầu từ một con số của Chương 1, chiết suất $n$. Trước hết ta xét gương, nơi tia sáng rời đi dưới đúng góc mà nó tới (@sec:rfr-reflection). Sau đó ta đi vào nước hoặc thủy tinh. Ở đó tia sáng bị bẻ cong theo định luật Snell, vì sóng chậm hơn, với tốc độ $c/n$ (@sec:rfr-snell). Vì sao ánh sáng phải tuân theo hai quy tắc này? Cả hai đều suy ra từ một nguyên lí: ánh sáng đi từ điểm này tới điểm kia theo đường mất ít thời gian nhất (@sec:rfr-least-time). Nhờ chúng, bạn tìm được hồ bơi trông sâu bao nhiêu khi nhìn từ trên xuống, và cửa kính hay lăng kính làm tia sáng dịch đi thế nào (@sec:rfr-plates-prisms). Nửa sau của chương tìm góc mà ở đó ánh sáng bị giam lại trong nước. Cái bẫy ấy cũng hoạt động trong lăng kính, trong kim cương và trong các sợi quang truyền tải internet.

Bạn cần sin và tang của một góc, tam giác đồng dạng, và ở một chỗ, đạo hàm của hàm một biến.

## Mục tiêu

Sau chương này bạn có thể:

- dùng định luật phản xạ để tìm ảnh trong gương phẳng và đường đi của tia sáng giữa hai gương;
- phát biểu định luật Snell, áp dụng nó tại mặt phân cách, và suy ra nó từ các mặt sóng của Huygens và từ nguyên lí thời gian ngắn nhất;
- tìm độ sâu biểu kiến của hồ bơi và độ dịch của tia sáng qua bản thủy tinh;
- tìm góc lệch của lăng kính và giá trị cực tiểu của nó, và dùng cực tiểu này để đo chiết suất;
- tìm góc giới hạn, giải thích hiện tượng phản xạ toàn phần, và dùng nó trong lăng kính và sợi quang;
- tính khẩu độ số của sợi quang và độ giãn của xung trong sợi quang chiết suất bậc;
- đo định luật Snell trong bể nước bằng laser và so sánh với chiết suất của nước.

## Bạn đã sẵn sàng chưa?

Chương này dùng chiết suất và quang lộ của Chương 1, và sự phản xạ của sóng trong M2. Hãy thử các câu hỏi. Nếu trả lời sai câu nào, hãy đọc phần mà câu hỏi đó nêu tên.

::: check chk:rfr-ready
1. Ánh sáng đi từ không khí vào nước, với $n = 1{,}333$. Tìm tốc độ của nó trong nước. Tần số và bước sóng của nó thay đổi thế nào? (Chương 1, @sec:lit-matter)
2. Ánh sáng đi qua \qty{3.0}{mm} thủy tinh có $n = 1{,}52$ rồi qua \qty{10.0}{mm} không khí. Tìm quang lộ và thời gian. (Chương 1, @sec:lit-matter)
3. Sóng trên sợi dây gặp một đầu cố định. Xung phản xạ đi theo hướng nào, và nó giữ nguyên chiều hay bị lộn ngược? (M2, Chương 7, Phản xạ và truyền qua)
4. Tìm $\sin 30^\circ$, $\sin 45^\circ$ và góc có sin bằng $0{,}75$. Với góc nhỏ tính bằng radian, $\sin\theta$ và $\tan\theta$ so với $\theta$ thế nào?
5. Tìm giá trị $x$ tại đó $f(x) = (x - 2)^2 + 3$ nhỏ nhất, bằng cách cho đạo hàm bằng không.
:::

## Dự đoán

::: figure fig:rfr-predict {fig=e3-02-predict width=0.7}
Đồng xu đường kính \qty{1.8}{cm} nằm dưới đáy một chiếc cốc rỗng, lòng cốc sâu \qty{8.0}{cm} và rộng \qty{8.0}{cm}. Tâm đồng xu cách thành gần \qty{6.0}{cm}. Mắt nhìn xuống sát qua miệng cốc phía gần, dưới góc $45^\circ$, và chỉ thấy đáy ở góc phía xa, nên đồng xu bị khuất.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:rfr-predict. Bạn giữ nguyên vị trí mắt và rót nước vào cốc tới miệng. Đồng xu vẫn bị khuất, lộ ra một phần, hay lộ ra hoàn toàn? @ex:rfr-coin cho câu trả lời.

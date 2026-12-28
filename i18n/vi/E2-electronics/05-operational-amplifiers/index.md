---
title: Bộ khuếch đại thuật toán
source: content/E2-electronics/05-operational-amplifiers/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:opa-opening {fig=e2-05-opening width=1}
Một vi mạch, hai bộ khuếch đại. (a) MCP6002 trong vỏ tám chân, nhìn từ trên, khía ở phía trên. Nó chứa hai bộ khuếch đại thuật toán, A và B, dùng chung hai chân nguồn 8 và 4 [@microchip2020mcp6002]. (b) Một nửa của nó làm máy đo ánh sáng. Điốt quang BPW34 trong ánh sáng yếu cho $\qty{1.5}{\mu A}$, và dòng điện này chạy tiếp qua một điện trở $\qty{1}{MΩ}$. Đầu ra của bộ khuếch đại lên tới $\qty{1.5}{V}$, và bo mạch đọc nó ở chân A0.
:::

Một bo Arduino có thể ghi lại ánh sáng trong phòng suốt đêm. Chương 3 đã làm một cảm biến ánh sáng từ điốt quang BPW34 và một điện trở $\qty{4.7}{kΩ}$. Điốt cho $\qty{75}{\mu A}$ dưới $\qty{1}{klx}$ ánh đèn [@vishay2011bpw34]. Một căn phòng chỉ có một ngọn đèn nhỏ có thể sáng $\qty{20}{lx}$, và khi đó điốt cho $\qty{1.5}{\mu A}$. Trên $\qty{4.7}{kΩ}$, dòng điện ấy tạo ra $\qty{7}{mV}$. Một bước của bộ chuyển đổi trên bo là $\qty{4.9}{mV}$, nên cả tín hiệu chỉ dài một bước rưỡi. Điện trở lớn hơn sẽ cho tín hiệu lớn hơn, nhưng hiệu điện thế trên nó lại đẩy ngược lên điốt, như Chương 3 đã thấy.

@fig:opa-opening cho thấy cách gỡ quen thuộc. Một vi mạch tám chân, MCP6002, chứa hai bộ khuếch đại thuật toán. Một trong hai bộ, với một điện trở $\qty{1}{MΩ}$, biến mỗi micrôampe của điốt thành một vôn. Nó còn giữ điốt ở không vôn, để điốt đưa toàn bộ dòng điện của mình sang điện trở. Cùng vi mạch ấy có thể khuếch đại tín hiệu của micrô với hệ số khuếch đại do hai điện trở đặt ra. Nó có thể cộng các tín hiệu, trừ chúng, lặp lại một hiệu điện thế mà không làm tải nó, và lấy tích phân hay lọc một tín hiệu. Vậy câu hỏi của chương này là: vì sao một vi mạch lại làm được gần như mọi việc tương tự?

Bên trong, bộ khuếch đại thuật toán là vài chục tranzito của Chương 4. Nhìn từ bên ngoài, nó làm một việc đơn giản: nhân hiệu của hai hiệu điện thế ở hai đầu vào với một số rất lớn. Chỉ riêng như thế thì nó gần như vô dụng, vì đầu ra chạy về một trong hai nguồn khi hai đầu vào chênh nhau chút xíu. Nhưng nếu đưa một phần đầu ra trở về một đầu vào, đầu ra sẽ dừng ở chỗ hai đầu vào bằng nhau. Khi đó hệ số khuếch đại không còn phụ thuộc vào vi mạch nữa. Nó phụ thuộc vào các điện trở quanh vi mạch.

Trước hết, chương tìm hệ số khuếch đại vòng hở và khoảng hẹp trong đó đầu ra không bị kẹt ở một nguồn. Rồi chương khép vòng hồi tiếp và tìm ra hai quy tắc vàng giúp việc thiết kế trở nên dễ dàng. Với hai quy tắc ấy, chương dựng bộ khuếch đại đảo và không đảo, bộ lặp điện áp, bộ khuếch đại cộng và bộ khuếch đại hiệu. Tất cả đều chạy trên một nguồn $\qty{5}{V}$ lấy từ cổng USB. Sau đó chương biến dòng điện của điốt quang thành hiệu điện thế. Nửa sau của chương đặt một tụ điện vào vòng hồi tiếp, để làm mạch tích phân và bộ lọc tích cực. Rồi chương gặp các giới hạn của một bộ khuếch đại thuật toán thật, lấy từ bảng thông số: hệ số khuếch đại giảm theo tần số, đầu ra có tốc độ tối đa, và hai đầu vào không bằng nhau hoàn toàn. Chương kết thúc bằng một bài thực hành lắp mạch tích phân trên nguồn USB và đo độ dốc của nó.

Chương dùng cầu chia áp, điện trở Thévenin của một nguồn và sự làm tải của đồng hồ đo, từ Chương 1. Từ Chương 3, chương lấy điốt quang như một nguồn dòng. Từ Chương 4, chương lấy ý tưởng về hệ số khuếch đại do hai điện trở đặt ra. Chương cũng dùng tần số gãy của bộ lọc RC từ Chương 2.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu hai quy tắc vàng của bộ khuếch đại thuật toán có hồi tiếp âm, và cho biết khi nào chúng đúng, khi nào chúng sai;
- tìm hệ số khuếch đại vòng kín của một bộ khuếch đại có hệ số khuếch đại vòng hở hữu hạn, và cho biết nó phụ thuộc rất ít vào hệ số ấy ra sao;
- thiết kế bộ khuếch đại đảo và không đảo, bộ lặp điện áp, bộ khuếch đại cộng và bộ khuếch đại hiệu, rồi kiểm tra đầu ra của chúng theo nguồn;
- cho một mạch dùng bộ khuếch đại thuật toán chạy trên một nguồn $\qty{5}{V}$, với một mức chuẩn ở nửa nguồn;
- biến dòng điện của điốt quang thành hiệu điện thế, và chọn điện trở theo ánh sáng;
- lắp mạch tích phân và mạch vi phân, cùng các bộ lọc tích cực bậc một và bậc hai;
- dùng các con số trong bảng thông số của MCP6002 để tìm chỗ một thiết kế thôi hoạt động, và thử một mạch tích phân trên bàn thí nghiệm.

## Bạn đã sẵn sàng chưa?

Chương này dùng cầu chia áp, mô hình Thévenin của một nguồn, điốt quang và bộ lọc RC. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại @sec:ckt-node-voltages, @sec:ckt-thevenin, @sec:dio-zener-led và @eq:sig-corner.

::: check chk:opa-ready
1. Một cầu chia áp có $\qty{100}{kΩ}$ ở trên và $\qty{10}{kΩ}$ ở dưới, đặt dưới $\qty{2.2}{V}$. Hiệu điện thế trên điện trở $\qty{10}{kΩ}$ là bao nhiêu?
2. Hai điện trở $\qty{100}{kΩ}$ mắc nối tiếp chia $\qty{5.0}{V}$. Tìm hiệu điện thế và điện trở Thévenin ở điểm giữa của chúng. Điểm giữa còn giữ hiệu điện thế bao nhiêu khi có một tải $\qty{10}{kΩ}$ nối xuống đất?
3. BPW34 cho $\qty{75}{\mu A}$ dưới $\qty{1}{klx}$, tỉ lệ với ánh sáng. Nó cho dòng điện bao nhiêu dưới $\qty{20}{lx}$, và dưới $\qty{500}{lx}$?
4. Tìm tần số gãy của bộ lọc thông thấp gồm $\qty{1.0}{MΩ}$ và $\qty{10}{pF}$.
:::

## Dự đoán

::: figure fig:opa-predict {fig=e2-05-predict width=0.8}
Một MCP6002 trên nguồn $\qty{5.0}{V}$, mắc thành bộ khuếch đại không đảo. Đầu vào được giữ ở $\qty{0.20}{V}$. Một cầu chia áp $\qty{100}{kΩ}$ và $\qty{10}{kΩ}$ đưa một phần đầu ra về đầu vào đảo, và đầu ra có số đọc $\qty{2.20}{V}$. Một vi mạch thứ hai cùng cuộn có thể có hệ số khuếch đại nhỏ hơn 16 lần. Đầu ra của nó có số đọc bao nhiêu?
:::

Trước khi đọc tiếp, hãy nhìn @fig:opa-predict. Bảng thông số cho hệ số khuếch đại vòng hở của MCP6002 điển hình là 112 dB, khoảng $400\,000$, và hứa ít nhất là 88 dB, khoảng $25\,000$ [@microchip2020mcp6002]. Vì thế hai vi mạch có thể chênh nhau 16 lần. Với vi mạch điển hình, đầu ra có số đọc $\qty{2.20}{V}$. Hãy thay vào vi mạch có hệ số khuếch đại nhỏ nhất. Đầu ra có giảm 16 lần, xuống $\qty{0.14}{V}$, không? Nó giảm vài phần trăm, hay còn ít hơn? Hãy ghi ra một con số và một lí do. @ex:opa-sixteen cho câu trả lời.

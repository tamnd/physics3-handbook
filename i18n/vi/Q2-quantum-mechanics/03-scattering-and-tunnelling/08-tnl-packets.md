---
title: Bó sóng gặp rào
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/08-tnl-packets.md
source_hash: "8af7a66e"
translator: agent
reviewed_by: ""
---

Cho đến đây, gặp rào là một chùm hạt đều, không có đầu và không có cuối. Một sóng như thế không cho thấy sự kiện nào. Bạn không thấy cái gì đến, cũng không thấy cái gì đi. Bây giờ ta gửi đi một electron duy nhất, dưới dạng một bó sóng chỉ dài vài nanômét.

## Hai bó sóng đi ra

@fig:tnl-packet cho thấy mật độ ở bốn thời điểm. Electron có năng lượng trung bình $\qty{1.0}{eV}$, và bó sóng có bề rộng $\sigma_x = \qty{1.5}{nm}$. Rào cao $\qty{2.0}{eV}$ và rộng $\qty{0.30}{nm}$. Trong lúc bó sóng gặp rào, phần đầu của nó đã quay về và chồng lên phần còn lại. Vì thế có các vân, như trong chùm hạt ở @fig:tnl-step-density. Về sau có hai bó sóng chạy xa nhau. Bó ở sau rào có diện tích 0,17, và bó ở trước rào có diện tích 0,83.

::: figure fig:tnl-packet {fig=q2-03-packet width=1 interactive=tnl-packet}
Một electron gặp rào. Mật độ ở bốn thời điểm, tính bằng femtô giây; rào là vạch xám ở $x = 0$. Trong hình động, hãy cho thời gian chạy và thay đổi rào. Với độ cao âm, nó là một cái giếng.
:::

Electron có bị tách làm đôi không? Không. Nó có một điện tích, và chưa ai từng tìm thấy một mảnh nào của điện tích ấy. Hãy đặt một máy dò ở sau rào và gửi 1000 electron, hạt này sau hạt kia. Máy kêu khoảng 170 lần, và lần nào nó cũng bắt được cả một electron. Trong 830 lần còn lại, nó không thấy gì, và electron ở phía trước. Hai bó sóng là một trạng thái của một electron, và diện tích của chúng là xác suất của hai câu trả lời.

Bó sóng là tổng của những sóng có năng lượng khác nhau. Mỗi sóng ấy gặp rào giống như một chùm hạt, với $T(E)$ của @eq:tnl-barrier. Gọi $w(E)\,\mathrm{d}E$ là xác suất để electron có năng lượng trong khoảng nhỏ $\mathrm{d}E$. Khi đó xác suất tìm thấy nó ở sau rào là giá trị trung bình
$$ T = \int w(E)\,T(E)\,\mathrm{d}E . $$ {#eq:tnl-packet}
Với bó sóng của ta, nó bằng 0,171. Chùm hạt có một năng lượng duy nhất cho 0,169. Khi các năng lượng trong bó sóng nằm gần nhau, bạn cứ yên tâm dùng kết quả của chùm hạt đều.

## Rào như một bộ lọc

Các sóng nhanh trong bó đi qua dễ hơn các sóng chậm. Vì thế bó sóng ở sau rào không phải là bản thu nhỏ của bó ban đầu. Nó chứa nhiều sóng nhanh hơn, @fig:tnl-filter.

::: figure fig:tnl-filter {fig=q2-03-filter width=0.8}
Các năng lượng trong một bó sóng $\sigma_x = \qty{1.0}{nm}$, trước và sau một rào $\qty{2.0}{eV}$ rộng $\qty{1.0}{nm}$. Nét đứt: bó sóng tới, $w(E)$. Nét liền: bó sóng ở sau rào. Cả hai đường đều có diện tích 1.
:::

| Bề rộng của bó sóng | Rào | $T$ | Năng lượng trung bình trước rào | Năng lượng trung bình sau rào |
| --- | --- | --- | --- | --- |
| $\qty{1.5}{nm}$ | $\qty{0.30}{nm}$ | 0,171 | $\qty{1.004}{eV}$ | $\qty{1.028}{eV}$ |
| $\qty{1.5}{nm}$ | $\qty{0.50}{nm}$ | 0,0250 | $\qty{1.004}{eV}$ | $\qty{1.048}{eV}$ |
| $\qty{1.5}{nm}$ | $\qty{1.0}{nm}$ | $1{,}9 \times 10^{-4}$ | $\qty{1.004}{eV}$ | $\qty{1.100}{eV}$ |
| $\qty{1.0}{nm}$ | $\qty{1.0}{nm}$ | $2{,}8 \times 10^{-4}$ | $\qty{1.010}{eV}$ | $\qty{1.265}{eV}$ |

: Các bó sóng gặp một rào $\qty{2.0}{eV}$. Rào càng dày và bó sóng càng ngắn thì bộ lọc càng mạnh. {#tbl:tnl-filter}

Có phải rào đã cho các electron ở sau nó thêm năng lượng? Không. Một cái kệ cao $\qty{2}{m}$, và chỉ người cao mới với tới. Chiều cao trung bình của những người với tới lớn hơn chiều cao trung bình của tất cả, mà chẳng ai cao thêm. Bó sóng ở phía trước đã mất một phần sóng nhanh, nên năng lượng trung bình của nó thấp hơn một chút. Tính chung cả hai bó, giá trị trung bình vẫn như cũ.

## Mất bao lâu?

Đó là một câu hỏi tự nhiên, và nó đã mở đầu một cuộc tranh luận dài. Với quả bóng, câu hỏi này rõ ràng. Bạn ghi lại lúc nó vào và lúc nó ra. Electron trong một bó sóng không có những thời điểm ấy, trừ khi bạn đo. Mà một phép đo ở mép trước lại làm thay đổi chính cái sóng bạn muốn theo dõi.

Thay vào đó, bạn có thể đi theo đỉnh của bó sóng. Lấy một bó sóng dài $\qty{1.0}{eV}$ và một rào $\qty{2.0}{eV}$. Ta tính được thời gian từ lúc đỉnh ở mép trước đến lúc đỉnh ở mép sau (@exr:tnl-peak-time). Với rào $\qty{0.30}{nm}$, nó là $\qty{0.60}{fs}$. Với $\qty{0.50}{nm}$, nó là $\qty{0.65}{fs}$, và từ $\qty{1}{nm}$ trở đi, nó dừng ở $\qty{0.66}{fs}$, dù rào dày đến đâu. Một electron tự do cần $\qty{1.7}{fs}$ để đi $\qty{1}{nm}$. Vậy sau một rào dày, đỉnh đến sớm, và nếu rào đủ dày thì nó còn vượt cả ánh sáng.

Ở đây có cái gì đi nhanh hơn ánh sáng không? Không. Đỉnh ở sau rào không phải là đỉnh đã đi vào. Rào chỉ cho một phần nhỏ xíu của bó sóng đi qua, và phần ấy được tạo ra từ đoạn đầu của bó. Đoạn đầu thì đã đến từ lâu. Nếu bạn cắt bỏ đoạn đầu của bó sóng, sau rào sẽ không có gì hiện ra trước lúc một tín hiệu với tốc độ ánh sáng kịp đến đó. Phương trình Schrödinger không biết giới hạn này, vì nó bỏ qua thuyết tương đối. Các phương trình sóng tương đối tính thì có giới hạn ấy.

Các thí nghiệm đặt câu hỏi theo cách khác. Họ gắn cho hạt một chiếc đồng hồ chỉ chạy ở bên trong rào. Năm 2020, Aephraim Steinberg và nhóm của ông ở Toronto cho các nguyên tử rubidi chậm bay vào một bức tường ánh sáng dày $\qty{1.3}{\micro m}$ [@ramos2020]. Trong ánh sáng, và chỉ ở đó, spin của nguyên tử quay. Với những nguyên tử chậm nhất mà số hạt qua được vẫn còn đủ để đo, góc quay ứng với $\qty{0.61(7)}{ms}$. Vậy hạt chui hầm có ở trong rào một thời gian. Trong một thí nghiệm khác, một trường laser mạnh bẻ cong thế năng của nguyên tử hiđrô cho đến khi electron của nó chui hầm ra ngoài [@sainadh2019]. Hướng của trường quay như kim đồng hồ. Người ta không thấy độ trễ nào, và nếu có thì nhiều nhất là $\qty{1.8}{as}$. Chiếc đồng hồ này hỏi electron ra ngoài lúc nào, chứ không hỏi nó ở bên trong bao lâu.

Hai câu trả lời không chống nhau. Chúng thuộc về hai câu hỏi. Trong cơ học lượng tử, "thời gian chui hầm" chỉ có nghĩa khi bạn nói rõ mình đo nó bằng chiếc đồng hồ nào.

::: check chk:tnl-packets
1. Trong @fig:tnl-packet, một máy dò đặt trước rào bắt được electron. Xác suất để một máy dò thứ hai, đặt sau rào, kêu trong cùng lần ấy là bao nhiêu?
2. Dùng dòng đầu của @tbl:tnl-filter. Tìm năng lượng trung bình của bó sóng quay về.
3. Một bó sóng có $\sigma_x = \qty{100}{nm}$ gặp rào $\qty{0.30}{nm}$. Bạn chờ đợi $T$ và năng lượng trung bình ở sau rào bằng bao nhiêu?
:::

---
title: Lực giữa các dòng điện
source: content/E1-electricity-and-magnetism/08-sources-of-field/02-bsv-parallel-wires.md
source_hash: "701019be"
translator: agent:e1ch08
reviewed_by: ""
---

Oersted đã chỉ ra rằng một dòng điện đẩy một nam châm. Một tuần sau khi Ampère nghe tin đó, vào tháng Chín năm 1820, ông cho Viện Hàn lâm ở Paris thấy một điều mới: hai dây có dòng điện đẩy hoặc kéo nhau, mà không có nam châm nào ở gần [@ampere1826]. Với định luật Biot-Savart và lực tác dụng lên dòng điện của Chương 7, giờ đây chúng ta có thể tính lực đó. Nó trả lời câu hỏi thứ nhất của @fig:bsv-predict, và nó là định nghĩa của [ampe]{.idx key="ampe!định nghĩa của"} trong 71 năm.

## Hai dây song song

::: derivation der:bsv-parallel-force (Lực giữa hai dây song song)
Hai dây thẳng dài song song cách nhau một khoảng $d$ và mang các dòng điện $I_1$ và $I_2$. Theo @eq:bsv-wire, dây 1 tạo ra tại dây 2 từ trường
$$ B_1 = \frac{\mu_0 I_1}{2\pi d} , $$
vuông góc với dây 2. Một đoạn dây 2 dài $L$ chịu lực $\mathbf{F} = I_2 \mathbf{L} \times \mathbf{B}_1$ (Chương 7), có độ lớn $I_2 L B_1$, vì $\mathbf{L}$ và $\mathbf{B}_1$ vuông góc với nhau. Vậy lực tác dụng lên mỗi mét của dây 2 là
$$ \frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d} . $$ {#eq:bsv-parallel-force}
Các bước tương tự với từ trường của dây 2 tại dây 1 cho cùng độ lớn và chiều ngược lại, đúng như định luật thứ ba của Newton đòi hỏi.
:::

Chiều của lực đến từ hai quy tắc bàn tay phải. @fig:bsv-parallel-forces (a) cho thấy hai dòng điện đi ra khỏi trang giấy. Từ trường của dây bên trái hướng xuống dưới tại dây bên phải, và $\mathbf{L} \times \mathbf{B}$ với một dòng điện đi ra khỏi trang giấy và $\mathbf{B}$ hướng xuống thì hướng sang trái, về phía dây bên trái. Vậy hai dây hút nhau. Khi đảo chiều một dòng điện, (b), lực đổi chiều, và hai dây đẩy nhau.

::: figure fig:bsv-parallel-forces {fig=e1-08-parallel-forces width=1}
Hai dây dài song song nhìn từ đầu dây, với các đường sức của từ trường tổng. (a) Các dòng điện cùng chiều, cả hai đi ra khỏi trang giấy: các đường sức đi vòng quanh cả hai dây, và hai dây hút nhau. (b) Các dòng điện ngược chiều: các đường sức dồn lại giữa hai dây, và hai dây đẩy nhau. Trong mỗi phần có vẽ từ trường $\mathbf{B}_1$ của dây 1 tại dây 2 và lực $\mathbf{F}_{12}$ tác dụng lên dây 2.
:::

Các dòng điện cùng chiều hút nhau, và các dòng điện ngược chiều đẩy nhau. Điều này ngược với quy tắc cho các điện tích, ở đó các điện tích cùng dấu đẩy nhau. Nếu bạn dự đoán rằng hai dây trong @fig:bsv-predict (a) đẩy nhau, thì bạn đã dùng quy tắc cho các điện tích. Một hình vẽ các đường sức giúp nhớ câu trả lời đúng. Giữa hai dòng điện cùng chiều, từ trường của hai dây ngược chiều nhau và triệt tiêu nhau một phần, nên từ trường tổng yếu ở giữa hai dây và mạnh ở bên ngoài. Hai dây di chuyển về phía từ trường yếu. Giữa hai dòng điện ngược chiều, các từ trường cộng lại, và hai dây di chuyển ra xa nhau, rời khỏi từ trường mạnh.

::: example ex:bsv-power-line (Các dây của một đường dây điện)
Hai thanh dẫn dài song song trong một [trạm biến áp]{.idx} cách nhau \qty{0.50}{m} và mỗi thanh mang \qty{500}{A}, theo hai chiều ngược nhau, đến một tải và quay về. Hãy tìm lực tác dụng lên mỗi mét thanh dẫn. Khi [đoản mạch]{.idx sub="lực khi"}, dòng điện tăng lên \qty{20}{kA} trong một phần nhỏ của một giây. Khi đó lực bằng bao nhiêu?

*Lời giải.* Theo @eq:bsv-parallel-force,
$$ \frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d} = \frac{\const{mu_0} \times \qty{500}{A} \times \qty{500}{A}}{2\pi \times \qty{0.50}{m}} = \qty{0.10}{N/m} . $$
Các dòng điện ngược chiều, nên hai thanh đẩy nhau. Khi đoản mạch, cả hai dòng điện tăng 40 lần, và lực tăng $40^2 = 1600$ lần:
$$ \frac{F}{L} = 1600 \times \qty{0.10}{N/m} = \qty{160}{N/m} . $$

*Kiểm tra.* $\qty{0.10}{N}$ là trọng lượng của $\qty{10}{g}$, một thanh dẫn chịu được mà không cần cố gắng gì. Nhưng $\qty{160}{N}$ trên mỗi mét là trọng lượng của một đứa trẻ trên mỗi mét thanh dẫn, và nó đến như một cú đánh đột ngột. Các giá đỡ của thanh dẫn trong trạm biến áp được thiết kế cho lực của dòng đoản mạch lớn nhất, lực này tăng theo bình phương của dòng điện.
:::

## Ampe và hằng số từ

@eq:bsv-parallel-force liên hệ một lực, một dòng điện và một khoảng cách. Từ năm 1948 đến năm 2019, hệ SI dùng nó để định nghĩa đơn vị của dòng điện.

::: definition def:bsv-old-ampere (Ampe, từ năm 1948 đến năm 2019)
Ampe là dòng điện không đổi mà, khi chạy trong hai dây dẫn thẳng song song dài vô hạn và có tiết diện không đáng kể, đặt cách nhau \qty{1}{m} trong chân không, tạo ra giữa hai dây một lực $2 \times 10^{-7}$ niutơn trên mỗi mét chiều dài.
:::

Đặt $I_1 = I_2 = \qty{1}{A}$ và $d = \qty{1}{m}$ vào @eq:bsv-parallel-force: $F/L = \mu_0/(2\pi) \times 1\ \mathrm{A^2/m}$. Để giá trị này bằng $2 \times 10^{-7}\ \mathrm{N/m}$, $\mu_0$ phải đúng bằng $4\pi \times 10^{-7}\ \mathrm{N/A^2}$. Vậy trong hệ SI cũ, giá trị của $\mu_0$ không được đo. Nó được cố định bởi định nghĩa, và phép đo được dồn vào ampe. Không phòng thí nghiệm nào có thể làm được các dây dài vô hạn, nên định nghĩa được thực hiện bằng các cuộn dây, mà lực giữa chúng có thể tính được từ định luật Biot-Savart.

::: experiment xp:bsv-current-balance (Cân dòng điện)
Một [cân dòng điện]{.idx}, @fig:bsv-current-balance, treo một cuộn dây vào một cánh tay đòn của một chiếc cân, giữa hai cuộn dây cố định trên cùng một trục. Cùng một dòng điện chạy qua cả ba cuộn dây, mắc nối tiếp. Các cuộn dây cố định được quấn sao cho một cuộn kéo cuộn dây treo xuống dưới và cuộn kia đẩy nó xuống dưới, và một quả cân trên cánh tay đòn kia cân bằng lực đó. Lực bằng $I^2$ nhân với một thừa số chỉ phụ thuộc vào hình dạng của các cuộn dây, mà định luật Biot-Savart cho từ các bán kính và vị trí đo được của chúng. Vậy chiếc cân đo $I$ theo ampe từ một khối lượng, một độ dài và $\mu_0$. Các cân dòng điện tốt nhất của thế kỉ hai mươi đạt độ chính xác vài phần triệu [@driscoll1958]. Lực giữa các cuộn dây phù hợp với phép tính Biot-Savart cho mọi hình dạng cuộn dây đã được thử, đó là một phép kiểm tra @eq:bsv-law cho các mạch kín.
:::

::: figure fig:bsv-current-balance {fig=e1-08-current-balance width=0.9}
Một cân dòng điện nhìn từ bên cạnh. Một cuộn dây treo trên cánh tay đòn của một chiếc cân, giữa hai cuộn dây cố định, và cùng một dòng điện $I$ chạy qua cả ba cuộn. Lực từ $F \propto I^2$ tác dụng lên cuộn dây treo được cân bằng bởi trọng lượng $mg$ của một quả cân trên cánh tay đòn kia.
:::

Từ ngày 20 tháng Năm năm 2019, hệ SI định nghĩa ampe qua điện tích nguyên tố: $e = \qty{1.602176634e-19}{C}$ chính xác, và một ampe là dòng chảy của $1/e$ điện tích nguyên tố mỗi giây [@bipm2019]. Giờ đây $\mu_0$ là một con số được đo. Giá trị tốt nhất của nó đến từ [hằng số cấu trúc tinh tế]{.idx} $\alpha$, qua $\mu_0 = 2\alpha h/(e^2 c)$, và bằng [@mohr2025]
$$ \frac{\mu_0}{4\pi \times 10^{-7}\ \mathrm{N/A^2}} = 1.00000000055 \pm 0.00000000015 . $$
Giá trị cũ chỉ sai khoảng năm phần $10^{10}$, nhỏ hơn rất nhiều so với độ bất định của mọi phép đo từ trường trong cuốn sách này. Bài thực hành ở @sec:bsv-coil-lab đo $\mu_0$ bằng hai cuộn dây và một chiếc [cân nhà bếp]{.idx}, với độ chính xác vài phần trăm.

Hằng số $\varepsilon_0$ của định luật Coulomb và hằng số $\mu_0$ của chương này dường như thuộc về hai lĩnh vực riêng biệt. Tích của chúng cho
$$ \frac{1}{\sqrt{\mu_0 \varepsilon_0}} = \frac{1}{\sqrt{\const{mu_0} \times \const{epsilon_0}}} = \qty{2.998e8}{m/s} , $$
là tốc độ ánh sáng. Chương 12 chỉ ra rằng đây không phải là một sự trùng hợp.

::: check chk:bsv-parallel-wires
1. Hai dây song song mỗi dây mang \qty{10}{A} cùng chiều, cách nhau \qty{1.0}{cm}. Hãy tìm lực tác dụng lên mỗi mét, và nói hai dây hút hay đẩy nhau.
2. Một trong hai dòng điện của câu 1 tăng gấp đôi. Lực tác dụng lên dây kia có thay đổi không? Lên dây thứ nhất thì sao?
3. Một dây dài mang dòng điện $I$ và một vòng dây vuông cạnh $a$ nằm cạnh nó, với cạnh gần nhất cách dây một khoảng $a$ và song song với dây. Vòng dây mang dòng điện $I$, cùng chiều với dây ở cạnh gần. Vòng dây di chuyển lại gần dây hay ra xa dây?
4. Ngày nay $\mu_0$ có đúng bằng $4\pi \times 10^{-7}\ \mathrm{N/A^2}$ không? Hằng số điện nào có giá trị chính xác trong hệ SI từ năm 2019?
:::

---
title: Năng lượng và thời gian
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/07-cmt-energy-time.md
source_hash: "0b478c91"
translator: agent
reviewed_by: ""
---

Q1 còn có một hệ thức thứ hai bên cạnh hệ thức của vị trí và động lượng. Trong đó có năng lượng và một thời gian, và nó trông y như thế: $\Delta E\,\Delta t \ge \hbar/2$ (@eq:wpk-energy-time). Nhưng nó có chỗ kì lạ. $\Delta E$ là độ tản của một đại lượng quan sát được. Còn độ tản của thời gian là gì?

## Thời gian không phải là đại lượng quan sát được

Hỏi hạt về vị trí, nó cho bạn một câu trả lời mỗi lần một khác. Hỏi về năng lượng, chuyện cũng như vậy. Nhưng bạn không hỏi hạt mấy giờ. Bạn đọc giờ trên chiếc đồng hồ treo tường, và chiếc đồng hồ ấy không liên quan gì đến trạng thái của hạt. Trong phương trình Schrödinger, $t$ là một con số bình thường, không phải một toán tử.

Hay là vẫn có một toán tử cho thời gian? Giả sử $\hat{T}$ có giao hoán tử với năng lượng bằng $i\hbar$, sai khác một dấu. Khi ấy câu chuyện của Mục 2 lặp lại. Động lượng có giao hoán tử này với vị trí, và nó dời được một sóng đến bất kì chỗ nào khác (@eq:cmt-small-move). Cũng như vậy, $\hat{T}$ dời được một trạng thái đến bất kì năng lượng nào khác, xuống thấp bao nhiêu tuỳ ý. Nhưng nguyên tử nào cũng có một năng lượng thấp nhất. Vậy không có toán tử nào như thế, như Wolfgang Pauli đã nhận xét năm 1933. Điều này có nghĩa là hệ thức cho năng lượng và thời gian cần một lí do khác và một ý nghĩa khác.

## Một thời gian thuộc về trạng thái

Một trạng thái chỉ có một năng lượng thì không thay đổi chút nào. Cái kim của nó quay, nhưng mọi xác suất đều đứng yên. Muốn có gì đó xảy ra, bạn cần ít nhất hai năng lượng, tức là cần một độ tản $\Delta E$. Nó càng lớn thì mọi việc càng có thể xảy ra nhanh. Năm 1945, Leonid Mandelstam và Igor Tamm biến điều này thành một kết quả chính xác [@mandelstam1945].

::: derivation der:cmt-energy-time (Một trạng thái có thể thay đổi nhanh đến đâu?)
Lấy một đại lượng quan sát được $A$ bất kì làm đồng hồ, chẳng hạn vị trí của một cái kim. Đặt $\hat{H}$ và $\hat{A}$ vào định lí của Mục 4:
$$ \Delta E\,\Delta A \ge \frac12\,\bigl|\langle[\hat{H}, \hat{A}]\rangle\bigr| . $$
Theo @eq:cmt-rate, giá trị trung bình ở vế phải là nhịp biến đổi của $\langle A\rangle$ nhân với $\hbar$, sai khác một thừa số có độ lớn 1. Vậy
$$ \Delta E\,\Delta A \ge \frac{\hbar}{2}\,\Bigl|\frac{\mathrm{d}\langle A\rangle}{\mathrm{d}t}\Bigr| . $$
Hãy chia cho nhịp biến đổi.
:::

Độ tản chia cho nhịp biến đổi là một thời gian. Nó cho biết giá trị trung bình mất bao lâu để dời đi một độ tản. Trước khi hết thời gian ấy, bạn khó mà nói được đã có gì xảy ra. Gọi nó là $t_A$. Khi ấy
$$ \Delta E\;t_A \ge \frac{\hbar}{2} , \qquad t_A = \frac{\Delta A}{\lvert\mathrm{d}\langle A\rangle/\mathrm{d}t\rvert} . $$ {#eq:cmt-energy-time}
Đây là hệ thức của năng lượng và thời gian, với ý nghĩa rõ ràng ở cả hai phía. $\Delta E$ là độ tản của năng lượng, và nó không bao giờ thay đổi, vì năng lượng được bảo toàn. Thời gian $t_A$ thuộc về đại lượng mà bạn theo dõi. Mỗi đại lượng có thời gian riêng của nó, và tất cả đều tuân theo cùng một giới hạn.

::: example ex:cmt-ammonia (Nguyên tử nitơ làm đồng hồ)
Trong phân tử amoniac, nguyên tử nitơ lúc đầu ở phía trên ba nguyên tử hiđrô. Sau $\qty{20.9}{ps}$, nó ở phía dưới (@eq:brk-above). $\Delta E$ bằng bao nhiêu, và vị trí trung bình mất bao lâu để dời đi một độ tản?

*Năng lượng.* Trạng thái đầu là tổng đều nhau của hai mức cách nhau $\Delta$. Mỗi giá trị cách trung bình $\Delta/2$. Vậy $\Delta E = \Delta/2$.

*Đồng hồ.* Cho $A$ bằng $+1$ ở phía trên và $-1$ ở phía dưới. Trung bình của nó là $P_\mathrm{a} - (1 - P_\mathrm{a}) = \cos(\Delta t/\hbar)$. Bình phương của $A$ luôn bằng 1, nên $\Delta A = \sqrt{1 - \cos^2(\Delta t/\hbar)} = \lvert\sin(\Delta t/\hbar)\rvert$.

*Nhịp biến đổi.* Đạo hàm của trung bình có độ lớn $(\Delta/\hbar)\,\lvert\sin(\Delta t/\hbar)\rvert$. Chia ra, sin mất đi: $t_A = \hbar/\Delta$. Vì $\qty{20.9}{ps}$ là $\pi\hbar/\Delta$, thời gian này bằng $\qty{6.65}{ps}$.

*Tích.* $\Delta E \cdot t_A = \frac12\Delta \cdot \hbar/\Delta = \hbar/2$. Ở mọi thời điểm, phân tử thay đổi nhanh hết mức mà độ tản năng lượng của nó cho phép, @fig:cmt-needs-time (a).
:::

::: figure fig:cmt-needs-time {fig=q2-06-needs-time width=1}
Muốn thay đổi thì phải có độ tản của năng lượng. (a) Vị trí trung bình của nguyên tử nitơ, với một dải rộng một độ tản về phía trên và về phía dưới. Dải rộng nhất ở đâu thì đường dốc nhất ở đó. (b) Xác suất để một trạng thái vẫn như lúc đầu, cho ba trạng thái có cùng $\Delta E$: hai mức có phần bằng nhau (nét mảnh), hai mức có phần không bằng nhau (nét đậm) và nhiều mức (chấm chấm). Không đường nào xuống dưới đường đứt nét.
:::

## Thời gian sống và độ rộng

Một nguyên tử bị kích thích thì phân rã. Xác suất để nó còn ở trạng thái kích thích giảm như $e^{-t/\tau}$, trong đó $\tau$ là thời gian sống. Ánh sáng của nó trông ra sao? Biên độ giảm như $e^{-t/2\tau}$, đồng thời cũng quay. Hãy tách nó thành các sóng có năng lượng xác định, như trong Q1. Xác suất của các năng lượng có dạng
$$ P(E) \propto \frac{1}{(E - E_0)^2 + (\Gamma/2)^2} , \qquad \Gamma = \frac{\hbar}{\tau} . $$ {#eq:cmt-line}
$\Gamma$ là bề rộng toàn phần ở nửa chiều cao, @fig:cmt-line. Q1 đã tìm ra nó trong @eq:wpk-linewidth.

::: example ex:cmt-lifetime (Vạch phổ đầu tiên của hiđrô)
Mức thứ hai của hiđrô với một đơn vị mômen động lượng sống được $\tau = \qty{1.6}{ns}$ [@kramida2026]. Rồi nguyên tử phát ra ánh sáng tử ngoại $\qty{10.2}{eV}$. Vạch phổ này mảnh đến đâu?

*Độ rộng.* $\Gamma = \hbar/\tau = \qty{6.58e-16}{eV.s}/\qty{1.6e-9}{s} = \qty{4.1e-7}{eV}$.

*Tần số.* Tính theo tần số, nó là $\Gamma/h = 1/(2\pi\tau) = \qty{99}{MHz}$.

*So sánh.* Độ rộng của vạch bằng $4{,}1 \times 10^{-7}/10{,}2 = 4 \times 10^{-8}$ năng lượng của nó. Trong chất khí ở nhiệt độ phòng, các nguyên tử bay tứ phía, và điều đó làm vạch rộng ra 300 lần. Bạn có thể làm lạnh chất khí. Nhưng không cách làm lạnh nào, không dụng cụ nào đưa được vạch xuống dưới độ rộng của chính nó, vì độ rộng này thuộc về nguyên tử.
:::

::: figure fig:cmt-line {fig=q2-06-line width=1}
Một thời gian sống và độ rộng của nó. (a) Tỉ lệ nguyên tử còn ở trạng thái kích thích, với một thời gian sống dài và một thời gian sống ngắn. (b) Các vạch phổ tương ứng, vẽ cao bằng nhau. Thời gian sống ngắn đi một nửa thì độ rộng tăng gấp đôi.
:::

Hãy nhìn $\Gamma\tau = \hbar$. Ở đây là dấu bằng, và là $\hbar$ chứ không phải $\hbar/2$. Vậy nó không phải là @eq:cmt-energy-time. Hai công thức dùng hai loại bề rộng khác nhau. Hai sườn của vạch trong @fig:cmt-line (b) chỉ giảm như $1/(E - E_0)^2$. Nhân với bình phương rồi cộng lại, tổng không có điểm dừng: độ lệch chuẩn là vô hạn. Bạn đã gặp cái bẫy này ở cái khe. Ở đó cũng vậy, bề rộng ở nửa chiều cao thì hữu hạn và dùng được, còn $\Delta p$ thì không.

## Hệ thức không nói gì?

Người ta thường đọc ra từ nó ba câu, mà không câu nào suy ra được.

- *"Trong một thời gian ngắn, năng lượng không được bảo toàn."* Nó được bảo toàn ở mọi lúc. Một trạng thái có thể có độ tản về năng lượng, nhưng độ tản ấy vẫn như cũ từ giây phút đầu tiên trở đi.
- *"Muốn đo năng lượng thì phải mất nhiều thời gian."* Thường thì đúng thế, vì nhiều cách đo để cho hệ làm đồng hồ của chính nó. Nhưng $t_A$ không phải là thời gian kéo dài của một phép đo.
- *"Năng lượng và thời gian không giao hoán."* Chẳng có gì để giao hoán, vì thời gian không có toán tử.

Vậy trước khi dùng hệ thức này, hãy hỏi hai câu. $\Delta E$ là độ tản của cái gì? Và đại lượng nào là đồng hồ?

::: check chk:cmt-energy-time
1. Một trạng thái chỉ có một năng lượng. Với một đại lượng bất kì mà bạn theo dõi, $t_A$ bằng bao nhiêu?
2. Các năng lượng của một trạng thái có độ tản $\qty{1.0}{eV}$. Một giá trị trung bình dời đi được một độ tản trong thời gian ngắn nhất là bao nhiêu?
3. Một hạt nhân sống lâu gấp đôi một hạt nhân khác. Hãy so độ rộng các vạch phổ của chúng.
:::

---
title: Một thay đổi nhỏ
source: content/Q2-quantum-mechanics/11-perturbation-theory/01-ptb-small.md
source_hash: "0aafd3f6"
translator: agent
reviewed_by: ""
---

Bạn giải được bao nhiêu bài toán của cơ học lượng tử trên giấy? Bạn đã gặp cái hộp, cái lò xo, phân tử quay và nguyên tử hiđrô. Danh sách ấy dài thêm vài dòng nữa rồi hết. Nhưng một cái giếng thật không bao giờ có sàn phẳng hoàn toàn, và một lò xo thật không bao giờ là một parabol hoàn hảo. Vậy ta hãy lấy một bài toán gần như là một trong các bài dễ, và xem một lời đoán đưa ta đi được bao xa.

## Một cái bậc trên sàn

Một electron ở trong một cái hộp dài $L$. Ở nửa bên trái, sàn phẳng và thế năng bằng không. Ở nửa bên phải, sàn cao hơn một bậc nhỏ $V$, @fig:ptb-step. Bây giờ các mức nằm ở đâu?

Trước hết hãy thử đoán. Trong hộp không có bậc, mật độ của mọi trạng thái trông như nhau khi nhìn từ hai đầu. Vậy trong 100 phép đo thì có 50 lần electron ở nửa bên phải. Ở đó nó có thêm năng lượng $V$. Tính trung bình, ta được $\frac12V$. Vậy lời đoán là
$$ E_n \approx n^2E_1 + \tfrac12V , \qquad E_1 = \frac{h^2}{8m_\mathrm{e}L^2} . $$ {#eq:ptb-guess}
Mọi mức đều lên cao thêm cùng một lượng.

::: figure fig:ptb-step {fig=q2-11-step width=1}
Một cái hộp có bậc $V = \qty{1.0}{eV}$ ở nửa bên phải. (a) Các mức chính xác (đen) và các mức của hộp không có bậc (xám). (b) Mật độ của trạng thái thấp nhất khi có bậc (đỏ) và khi không có bậc (xám). Electron dời sang phía thấp hơn.
:::

Bài toán này cũng giải được chính xác, nên ta kiểm tra được lời đoán. Ở bên trái, trạng thái là một sóng $\sin kx$ bắt đầu từ thành bên trái. Ở bên phải, nó là một sóng $\sin q(L - x)$ bắt đầu từ thành bên phải. Các số sóng suy ra từ động năng ở mỗi phía:
$$ \frac{\hbar^2k^2}{2m_\mathrm{e}} = E , \qquad \frac{\hbar^2q^2}{2m_\mathrm{e}} = E - V . $$
Tại cái bậc, hai đoạn sóng phải gặp nhau với cùng độ cao và cùng độ dốc. Chia độ dốc cho độ cao ở cả hai phía, và các thừa số chưa biết biến mất:
$$ k\cot\tfrac12kL = -q\cot\tfrac12qL . $$ {#eq:ptb-exact-step}
Máy tính tìm ra ngay các năng lượng thoả mãn phương trình này.

::: example ex:ptb-step (Lời đoán và kết quả chính xác)
Một cái hộp dài $\qty{1.00}{nm}$, nên $E_1 = \qty{0.3760}{eV}$. Cái bậc cao $V = \qty{0.20}{eV}$. Hãy so lời đoán với các mức chính xác.

*Lời đoán.* Cộng $\qty{0.10}{eV}$ vào mỗi mức của hộp. Ta được 0,4760, 1,6041 và $\qty{3.4843}{eV}$ với $n = 1$, 2 và 3.

*Chính xác.* Các nghiệm của @eq:ptb-exact-step là 0,4694, 1,6091 và $\qty{3.4835}{eV}$.

*So sánh.* Các sai số là $+6{,}6$, $-5{,}0$ và $+\qty{0.7}{meV}$. Lời đoán tìm được độ dịch của mức thấp nhất với sai số 7 phần trăm, và độ dịch của mức thứ ba với sai số 1 phần trăm. Việc ấy chỉ tốn một dòng tính.

*Đọc kết quả.* Lời đoán không hoàn hảo, và các sai số của nó có dấu khác nhau. Mức thấp nhất nằm dưới lời đoán, mức thứ hai nằm trên.
:::

## Sai số từ đâu ra

Lời đoán có một điểm yếu. Nó dùng mật độ của cái hộp *cũ*. Nhưng khi có bậc, electron tiết kiệm được năng lượng nếu nó ở bên trái thường xuyên hơn một chút. Trạng thái tự điều chỉnh, và mức thấp nhất hoá ra thấp hơn lời đoán. Trong @fig:ptb-step (b), cái bậc cao hơn, và bạn thấy được thay đổi ấy bằng mắt. Ở trường hợp này, trong 100 phép đo thì có 77 lần electron ở bên trái.

::: figure fig:ptb-step-error {fig=q2-11-step-error width=1}
Mức thấp nhất của hộp có bậc theo độ cao $V$ của bậc. Cả hai được đo bằng đơn vị $E_1$. Đen: chính xác. Đứt nét: lời đoán của @eq:ptb-guess. Đỏ: lời đoán cùng với hiệu chỉnh mà bạn sẽ tìm ra ở @sec:ptb-second.
:::

@fig:ptb-step-error cho thấy sai số lớn lên thế nào. Lúc đầu, đường chính xác bám sát đường thẳng đến mức bạn không phân biệt được hai đường. Rồi nó cong đi, ban đầu một chút, sau đó càng lúc càng nhiều. Tăng một $V$ nhỏ lên gấp đôi thì độ dịch tăng gấp đôi, còn sai số tăng gấp bốn. Đây là điều thường gặp. Độ dịch đi theo $V$, và sai số đầu tiên đi theo $V^2$. Vậy lời đoán có một sai số biến mất *nhanh hơn* chính độ dịch.

Với một bậc cao thì lời đoán hỏng hoàn toàn. Cho $V$ tăng không giới hạn. Lời đoán tăng theo nó. Nhưng electron có thể ở yên trong nửa bên trái. Ở đó nó có một cái hộp riêng dài bằng một nửa, và mức thấp nhất là $4E_1$. Vậy mức chính xác không bao giờ vượt lên trên $4E_1$.

## Nhỏ so với cái gì?

Khi nào một số hạng là nhỏ? Có thể bạn nghĩ đến tỉ số giữa số hạng ấy và năng lượng của mức. Đó không phải là phép so sánh đúng. Nâng cả cái sàn lên $\qty{1000}{eV}$, và không có gì xảy ra với các trạng thái. Mọi mức lên cao thêm đúng $\qty{1000}{eV}$, và lời đoán là hoàn hảo. Số hạng ấy khổng lồ, mà phương pháp chẳng hề gì.

Điều đáng kể là *trạng thái* thay đổi bao nhiêu. Muốn đổi dạng, electron phải nhận vào một phần của các trạng thái khác. Trạng thái kế tiếp nằm cao hơn $3E_1$, và dùng đến nó thì tốn năng lượng. Nếu cái bậc thấp hơn $3E_1$ nhiều, thay đổi ấy không bõ, và trạng thái cũ gần như còn nguyên. Vậy số hạng phải nhỏ so với *khoảng cách đến các mức khác*. Trong @ex:ptb-step, khoảng cách ấy là $\qty{1.13}{eV}$, còn cái bậc là $\qty{0.20}{eV}$.

Từ đó ta có kế hoạch cho cả chương. Tách toán tử năng lượng thành hai phần:
$$ \hat{H} = \hat{H}_0 + \hat{H}' . $$ {#eq:ptb-split}
Phần thứ nhất $\hat{H}_0$ thuộc về một bài toán mà bạn đã giải xong. Bạn biết mọi mức $E_n^{(0)}$ và mọi trạng thái của nó. Phần thứ hai $\hat{H}'$ là phần đã bị bỏ sót, và nó nhỏ. Ta gọi nó là số hạng nhỏ. Ở đây nó là một cái bậc trên sàn. Về sau nó sẽ là một lò xo không hoàn hảo, một điện trường, hay tốc độ của một electron.

::: check chk:ptb-small
1. Trong hộp có bậc, lời đoán cho cùng một độ dịch với mọi mức. Với loại số hạng nhỏ nào thì các độ dịch sẽ khác nhau?
2. Một cái hộp dài $\qty{10}{nm}$. Một cái bậc $\qty{0.05}{eV}$ trên sàn của nó có phải là số hạng nhỏ đối với mức thấp nhất không?
3. Cái bậc giữ nguyên, còn hộp ngắn lại. Lời đoán tốt lên hay tệ đi?
:::

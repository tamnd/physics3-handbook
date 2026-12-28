---
title: Vì sao nhiều thứ là lò xo đến thế
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/01-qho-everywhere.md
source_hash: "bacdce62"
translator: agent
reviewed_by: ""
---

Giữa hai nguyên tử trong một phân tử chẳng có chiếc lò xo nào. Ở đó có hai hạt nhân, và có các electron giữ chúng lại với nhau. Thế mà hai nguyên tử vẫn dao động như thể có một lò xo. Một nguyên tử trong tinh thể, một cây cầu trong gió hay một hòn bi trong bát cũng vậy. Mục này cho thấy vì sao một mô hình vừa với tất cả, và nó thôi đúng ở đâu.

## Nhìn gần một cực tiểu

Cho hai nguyên tử cách nhau một khoảng $r$, với thế năng $U(r)$. Ở xa nhau, chúng không cảm thấy nhau. Lại gần hơn, chúng hút nhau, và quá gần thì chúng đẩy nhau ra. Ở khoảng giữa, $U$ có một cực tiểu, tại độ dài liên kết $r_\mathrm{e}$.

Hãy ở lại gần cực tiểu, và viết $x = r - r_\mathrm{e}$ cho khoảng cách nhỏ tính từ đó. Chuỗi Taylor của $U$ là
$$ U(r_\mathrm{e} + x) = U(r_\mathrm{e}) + U'(r_\mathrm{e})\,x + \tfrac12U''(r_\mathrm{e})\,x^2 + \tfrac16U'''(r_\mathrm{e})\,x^3 + \dots $$
Số hạng thứ nhất là một hằng số, và ta được tự do tính năng lượng từ mức ấy. Số hạng thứ hai bằng không, vì tại cực tiểu độ dốc bằng không. Vậy số hạng đầu tiên có ý nghĩa là số hạng thứ ba:
$$ U \approx \tfrac12kx^2 , \qquad k = U''(r_\mathrm{e}) . $$ {#eq:qho-stiffness}
Đây là thế năng của một lò xo có độ cứng $k$. M1 đã tìm ra nó cho một quả bóng trong thung lũng (@eq:small-oscillation), và trong lập luận ấy không chỗ nào hỏi thung lũng làm bằng gì.

Nhỏ là nhỏ đến đâu? @fig:qho-well vẽ thế năng của cacbon monoxit cùng với parabol của nó. Nhìn toàn cảnh, hai đường chẳng giống nhau mấy. Giếng thật dốc đứng ở bên trái. Ở bên phải nó thoải dần rồi nằm ngang, vì hai nguyên tử ở xa nhau thì tự do. Nhưng hãy nhìn vào đáy. Tại $x = \qty{4.3}{pm}$, số hạng $x^3$ bằng 10 % số hạng $x^2$. Năng lượng ở đó là $\qty{0.11}{eV}$, khoảng 1 % độ sâu của giếng.

::: figure fig:qho-well {fig=q2-04-well width=1}
Thế năng của một nguyên tử cacbon và một nguyên tử oxi (đường liền) và parabol khít với cực tiểu của nó (đường đứt nét). Đường liền là một mô hình có độ cứng và độ sâu lấy từ phép đo [@huber1979]. (a) Cả cái giếng. (b) Đáy giếng, đến $\qty{0.8}{eV}$. Ở đây $x$ được tính từ độ dài liên kết $r_\mathrm{e} = \qty{112.8}{pm}$.
:::

Vậy câu "mọi thứ đều là lò xo" là một câu nói về dao động nhỏ. Nó sai theo hai cách. Lên cao trong giếng thì các số hạng khác cũng đáng kể, và phân tử thậm chí có thể vỡ. Và có những thung lũng mà ở đáy không có parabol nào. Với $U \propto x^4$, đạo hàm bậc hai tại cực tiểu bằng không. Thung lũng có đáy nhọn, $U \propto |x|$, thì không có cả đạo hàm ấy.

## Hai nguyên tử, một lò xo

Trong phân tử, cả hai đầu lò xo đều chuyển động. Hãy kéo dãn liên kết thêm $x$, @fig:qho-two-atoms. Lò xo kéo nguyên tử cacbon về một phía và nguyên tử oxi về phía kia, bằng hai lực có độ lớn như nhau. M1 đã chứng minh rằng khi đó khoảng cách giữa chúng tuân theo phương trình của một vật duy nhất (@eq:two-body). Khối lượng của vật ấy là khối lượng rút gọn
$$ \mu = \frac{m_1m_2}{m_1 + m_2} . $$
Nó nhỏ hơn từng khối lượng trong hai khối lượng. Với hai nguyên tử giống nhau, nó bằng một nửa khối lượng của một nguyên tử.

::: figure fig:qho-two-atoms {fig=q2-04-two-atoms width=1}
(a) Liên kết của cacbon monoxit, dài hơn lúc nghỉ (các vòng tròn đứt nét) một đoạn $x$. Nguyên tử cacbon nhẹ hơn nên dịch $\frac47$ của $x$, nguyên tử oxi dịch $\frac37$. Dấu chéo đánh dấu khối tâm, nó đứng yên. (b) Một vật có khối lượng rút gọn $\mu$ gắn vào cùng chiếc lò xo ấy, đầu kia gắn vào tường. Tại mọi thời điểm, $x$ của nó đều bằng $x$ ở hình (a).
:::

Năng lượng cũng tách ra như thế (@eq:k-cm-mu). Một phần thuộc về chuyển động bay của cả phân tử. Phần kia là năng lượng của một vật có khối lượng $\mu$ trên lò xo. Chương 8 chứng minh rằng hàm sóng của hai hạt cũng tách ra như vậy, còn ở đây ta dùng trước điều đó. Phân tử còn quay được nữa. Chuyện ấy để cho Chương 7, và từ đây đến đó phân tử của ta chỉ dao động.

Ánh sáng làm cho nó dao động bằng cách nào? Trong cacbon monoxit, các electron không được chia đều. Một đầu hơi âm, đầu kia hơi dương. Điện trường của ánh sáng kéo hai đầu về hai phía ngược nhau, và kéo qua kéo lại theo tần số của chính nó. Trong nitơ và oxi, hai nguyên tử giống nhau, không đầu nào mang điện. Vì thế ánh sáng không tìm được chỗ nào để kéo. Đó là lí do không khí, gần như toàn nitơ và oxi, cho ánh sáng hồng ngoại đi qua.

## Lò xo của cacbon monoxit

Nếu ta coi từ "lò xo" là nói thật, và hỏi độ cứng của nó, thì được gì?

::: example ex:qho-co (Lò xo giữa hai nguyên tử)
Từ nhiều dải phổ của cacbon monoxit, người ta tìm được tần số của dao động nhỏ. Viết dưới dạng số sóng, nó là $1/\lambda = \qty{2169.8}{cm^{-1}}$ [@huber1979]. Hai nguyên tử có khối lượng 12,000 và $\qty{15.995}{u}$. Liên kết này cứng đến đâu?

Khối lượng rút gọn là $\mu = 12{,}000 \times 15{,}995/27{,}995 = \qty{6.856}{u} = \qty{1.1385e-26}{kg}$. Tần số góc là
$$ \omega = \frac{2\pi c}{\lambda} = 2\pi \times \qty{2.998e8}{m/s} \times \qty{2.1698e5}{m^{-1}} = \qty{4.087e14}{s^{-1}} . $$
Vì $\omega = \sqrt{k/\mu}$, độ cứng là
$$ k = \mu\omega^2 = \qty{1902}{N/m} . $$
Một dao động kéo dài $2\pi/\omega = \qty{15.4}{fs}$.
:::

Một lò xo thép có độ cứng này nằm gọn trong bàn tay bạn. Treo vào đó một túi $\qty{2}{kg}$ thì nó dài thêm một xentimét. Lò xo trong phân tử không cứng hơn. Nó dao động nhanh đến thế là vì khối lượng ở đầu nó quá nhỏ.

Có thể bạn đã nhận ra rằng dải trong @fig:qho-opening nằm ở 2143 chứ không phải ở $\qty{2170}{cm^{-1}}$. Con số thứ nhất là một bậc năng lượng đo được. Con số thứ hai thuộc về parabol ở đáy. Chúng khác nhau 1,2 %, và lỗi là ở parabol: giếng thật mở rộng hơn một chút. Tạm thời ta giữ lại parabol. Các mức của nó có một công thức vừa chính xác vừa ngắn, và về sau trong chương ta sẽ sửa lại cho đúng.

## Nguyên tử nặng hơn, vẫn lò xo ấy

Cứ khoảng 90 nguyên tử cacbon thì có một nguyên tử cacbon 13. Nó có thêm một neutron. Liên kết là do các electron tạo ra, và chúng không để ý đến neutron. Vì vậy giếng $U(r)$ vẫn thế, với cùng $k$. Chỉ có khối lượng thay đổi.

Với $\qty{13.003}{u}$ thay cho 12, khối lượng rút gọn là $\qty{7.172}{u}$. Tần số tỉ lệ với $1/\sqrt\mu$:
$$ \frac{\omega_{13}}{\omega_{12}} = \sqrt{\frac{6.856}{7.172}} = 0.978 . $$
Phân tử nặng hơn dao động chậm hơn 2,2 %. Nếu bậc năng lượng đi theo tần số, dải của nó phải nằm thấp hơn 2,2 %, ở gần $\qty{2095}{cm^{-1}}$. Nó nằm đúng ở đó. Vậy ánh sáng hồng ngoại đi qua một chất khí cho bạn biết trong khí có những đồng vị nào, mà không phải chạm vào nguyên tử nào. Còn vì sao các bậc đi theo tần số thì là việc của hai mục sau.

::: check chk:qho-everywhere
1. Một thế năng có dạng $U = \qty{3}{eV} \times (1 - \cos qx)$, với $q = \qty{20}{nm^{-1}}$. Tìm độ cứng tại cực tiểu $x = 0$, theo $\unit{eV/nm^2}$.
2. Hai phân tử có cùng độ cứng. Ở phân tử thứ nhất, cả hai nguyên tử đều có khối lượng $m$. Ở phân tử thứ hai, một nguyên tử khối lượng $m$ gắn với một nguyên tử nặng hơn nó rất nhiều. Phân tử nào dao động nhanh hơn, và nhanh hơn bao nhiêu lần?
3. Một người bạn nói: "Liên kết hoá học là một lò xo. Cứ kéo dãn nó ra xa tuỳ ý, nó sẽ luôn kéo lại mạnh hơn." Dựa vào @fig:qho-well, bạn trả lời thế nào?
:::

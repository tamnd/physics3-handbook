---
title: Trung bình của nhiều lần đo
source: content/Q2-quantum-mechanics/01-the-wave-function/05-wfn-expectation.md
source_hash: "508fb7fc"
translator: agent
reviewed_by: ""
---

Mật độ xác suất là cả một đường cong. Thường thì bạn muốn nói gọn hơn: trung bình thì hạt được tìm thấy ở đâu, và các kết quả tản ra bao xa. Hai con số làm được việc này. Mục này lấy cả hai từ hàm sóng, rồi nói thật cẩn thận xem chúng có nghĩa gì.

## Hai con số từ một mật độ

Hãy bắt đầu với những kết quả đã có trong tay. Bạn đã đo vị trí của hạt $N$ lần, mỗi lần trên một hạt mới ở cùng một trạng thái. Vị trí $x_1$ xuất hiện $n_1$ lần, $x_2$ xuất hiện $n_2$ lần, cứ thế. Trung bình là tổng của mọi kết quả chia cho $N$. Trong tổng này, mỗi vị trí có mặt đúng bằng số lần nó xuất hiện, nên nó được tính với trọng số $n_1/N$, $n_2/N$, v.v.

Trước khi đo, bạn chưa có các số đếm, nhưng bạn biết phải trông đợi điều gì. Một phần $|\Psi|^2\,\mathrm{d}x$ của số hạt sẽ được tìm thấy trong khoảng ngắn tại $x$. Lấy phần này làm trọng số của $x$, rồi cộng trên mọi vị trí:
$$ \langle x \rangle = \int_{-\infty}^{\infty} x\,|\Psi(x,t)|^2\,\mathrm{d}x . $$ {#eq:wfn-mean}
Đây là **giá trị kì vọng** của vị trí, tức là trung bình mà bạn trông đợi khi đo nhiều lần. Hàm sóng phải được chuẩn hoá, nếu không thì các trọng số không cộng lại thành 1.

Có một hình ảnh giúp bạn thấy con số này. Cắt mật độ ra từ một tấm bìa cứng, @fig:wfn-balance. Tấm bìa nằm thăng bằng trên đầu ngón tay ở $x = \langle x \rangle$, và chỉ ở đó. Vì thế một bướu nhỏ ở xa có thể kéo trung bình mạnh ngang một bướu lớn ở gần.

::: figure fig:wfn-balance {fig=q2-01-balance width=0.8}
Một mật độ cắt từ bìa cứng nằm thăng bằng tại trung bình $\langle x \rangle$ của nó. Vị trí có xác suất lớn nhất, dưới đỉnh của đường cong, nằm bên trái chỗ này. Cái đuôi dài bên phải kéo trung bình về phía nó.
:::

Cũng các trọng số ấy cho trung bình của mọi đại lượng phụ thuộc vào vị trí. Với bình phương của $x$, và với một thế năng $U(x)$,
$$ \langle x^2 \rangle = \int_{-\infty}^{\infty} x^2\,|\Psi|^2\,\mathrm{d}x , \qquad \langle U \rangle = \int_{-\infty}^{\infty} U(x)\,|\Psi|^2\,\mathrm{d}x . $$ {#eq:wfn-mean-square}

Con số thứ hai là độ tản mạn. Lấy khoảng cách từ mỗi kết quả đến trung bình, bình phương lên, lấy trung bình, rồi khai căn. Đó là độ lệch chuẩn (math3:P1). Trung bình của các bình phương là
$$ \langle (x - \langle x \rangle)^2 \rangle = \langle x^2 \rangle - 2\langle x \rangle\langle x \rangle + \langle x \rangle^2 = \langle x^2 \rangle - \langle x \rangle^2 , $$
và do đó
$$ \Delta x = \sqrt{\langle x^2 \rangle - \langle x \rangle^2} . $$ {#eq:wfn-spread}
Nhiều sách gọi $\Delta x$ là độ bất định của vị trí. Đừng hiểu nó là lỗi của cây thước. Thước có thể hoàn hảo, mà các kết quả vẫn tản ra như thế.

::: example ex:wfn-box-mean (Trạng thái thấp nhất của một hộp)
Trong Chương 13, Q1 đã tìm trạng thái thấp nhất của một hạt giữa hai vách tại $x = 0$ và $x = a$: $\Psi = \sqrt{2/a}\,\sin(\pi x/a)$, nhân với một thừa số pha. Tìm $\langle x \rangle$ và $\Delta x$ khi $a = \qty{1.0}{nm}$.

Mật độ là $(2/a)\sin^2(\pi x/a)$. Nó giống nhau ở hai bên điểm chính giữa, nên thăng bằng ở đó, và $\langle x \rangle = a/2$ mà không cần tính tích phân nào.

Để tìm $\langle x^2 \rangle$, viết $\sin^2$ thành $\frac12(1 - \cos(2\pi x/a))$. Khi đó
$$ \langle x^2 \rangle = \frac{1}{a}\int_0^a x^2\,\mathrm{d}x - \frac{1}{a}\int_0^a x^2\cos\frac{2\pi x}{a}\,\mathrm{d}x = \frac{a^2}{3} - \frac{a^2}{2\pi^2} . $$
Tích phân thứ hai cần hai lần tích phân từng phần và cho $a^3/(2\pi^2)$. Trừ đi $\langle x \rangle^2 = a^2/4$ rồi khai căn:
$$ \Delta x = a\sqrt{\frac{1}{12} - \frac{1}{2\pi^2}} = \qty{0.181}{nm} . $$
Với một mật độ đều trên cả hộp, số hạng thứ hai không có, và $\Delta x = a/\sqrt{12} = \qty{0.289}{nm}$. Trạng thái thấp nhất hẹp hơn, vì sóng nhỏ ở gần các vách.
:::

## Nhiều hệ, chứ không phải một hệ trong thời gian dài

Hãy nhìn lại xem trung bình ấy được tạo ra thế nào. Ta lấy nhiều hạt, tất cả ở cùng một trạng thái, và đo mỗi hạt một lần. @fig:wfn-measurements cho thấy một mô phỏng của 200 lần đo như thế với trạng thái của @ex:wfn-box-mean. Trung bình của chúng là $\qty{0.496}{nm}$ và độ lệch chuẩn là $\qty{0.179}{nm}$, gần với 0,500 và 0,181 của lí thuyết.

::: figure fig:wfn-measurements {fig=q2-01-measurements width=1}
Các vị trí tìm thấy trong 200 lần đo mô phỏng, mỗi lần trên một hạt mới ở trạng thái thấp nhất của một hộp rộng $\qty{1}{nm}$. Đường cong là số đếm kì vọng của mỗi cột. Đường đứt nét đánh dấu trung bình của 200 kết quả, và mũi tên bên dưới cho thấy $\langle x \rangle \pm \Delta x$.
:::

Trung bình của $N$ kết quả phải gần đến mức nào? Quy tắc về độ tản mạn của các phép đo cũng đúng ở đây (math3:P1): bản thân trung bình có độ lệch chuẩn
$$ \frac{\Delta x}{\sqrt{N}} . $$ {#eq:wfn-mean-scatter}
Với 200 kết quả, nó bằng $\qty{0.013}{nm}$. Trung bình mô phỏng lệch $\qty{0.004}{nm}$, nằm gọn bên trong.

Bây giờ hãy thử với một hạt duy nhất, đo đi đo lại nhiều lần. Lần đo đầu tìm thấy nó ở một chỗ nào đó, chẳng hạn ở $\qty{0.29}{nm}$. Đo thêm một lần, ngay sau đó. Bạn lại tìm thấy $\qty{0.29}{nm}$. Đây là một sự thật rút ra từ thực nghiệm: vết của hạt trong một máy dò là một dãy những lần tìm thấy như thế, lần nào cũng sát lần trước. Vậy sau lần đo đầu, hạt không còn ở trạng thái cũ nữa. Nó ở một trạng thái hẹp tại chỗ bạn vừa tìm thấy nó, và các kết quả sau đó nói về trạng thái mới này.

Vậy $\langle x \rangle$ không phải là trung bình theo thời gian của một hạt. Nó là trung bình trên nhiều hạt được chuẩn bị như nhau. Khi đọc "vị trí trung bình của electron", bạn hãy thầm thêm vào: "của nhiều electron ở trạng thái này".

## Trung bình rơi vào chỗ trống

Trở lại với electron ngay phía sau hai khe. @fig:wfn-two-humps cho thấy mật độ của nó: hai hộp rộng $a = \qty{62}{nm}$, có tâm cách nhau $\qty{272}{nm}$. Lấy $x = 0$ ở chính giữa chúng. Hai hộp thăng bằng tại điểm này, nên $\langle x \rangle = 0$. Nhưng tại $x = 0$ là vách. Đo mười nghìn electron, và không electron nào được tìm thấy ở đó. Đó là câu trả lời cho dự đoán cuối cùng.

::: figure fig:wfn-two-humps {fig=q2-01-two-humps width=0.8}
Mật độ ngay phía sau hai khe, với trung bình của nó (đường đứt nét) và khoảng $\langle x \rangle \pm \Delta x$ (mũi tên hai đầu, dài $2\Delta x$). Trung bình nằm trong phần vách giữa hai khe, nơi không bao giờ tìm thấy electron nào.
:::

Đây không phải là nghịch lí. Trung bình của một con xúc xắc là 3,5, mà không lần gieo nào ra 3,5. Cái tên "giá trị kì vọng" có từ lâu và dễ gây hiểu lầm: nó không nhất thiết là giá trị mà bạn kì vọng gặp trong một lần đo nào.

Độ tản mạn của hai khe tìm được chỉ bằng một dòng. Electron được tìm thấy trong một khe có tâm cách điểm giữa $d/2$, và bên trong khe thì nó tản ra như trong một hộp đều. Hai phần này cộng theo bình phương:
$$ \Delta x = \sqrt{\frac{d^2}{4} + \frac{a^2}{12}} . $$ {#eq:wfn-slits-spread}
Với các số liệu của thí nghiệm, nó bằng $\qty{137}{nm}$. Gần như toàn bộ đến từ số hạng thứ nhất, tức là từ khoảng cách giữa hai khe.

Trung bình và độ tản mạn là một bản tóm tắt ngắn của mật độ. Chúng không cho bạn biết rằng có hai bướu. Khi hình dạng là quan trọng, hãy vẽ cả đường cong.

::: check chk:wfn-expectation
1. Năm lần đo cho 1, 2, 2, 3 và $\qty{7}{nm}$. Tìm trung bình và độ lệch chuẩn của năm kết quả này. Trung bình có phải là vị trí xuất hiện nhiều nhất không?
2. Một hạt ở trong một hộp đều từ $x = 0$ đến $x = \qty{4}{nm}$. Tìm $\langle x \rangle$ và $\Delta x$.
3. Một bạn nói: "Mình đo electron trong hộp một trăm lần liên tiếp, thật nhanh. Trung bình của các kết quả là $\langle x \rangle$." Bạn ấy sẽ tìm thấy gì, và đáng ra phải làm thế nào?
:::

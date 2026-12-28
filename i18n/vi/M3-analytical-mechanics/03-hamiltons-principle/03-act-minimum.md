---
title: Dừng, không phải lúc nào cũng nhỏ nhất
source: content/M3-analytical-mechanics/03-hamiltons-principle/03-act-minimum.md
source_hash: "f22214a0"
translator: agent:m1ch12
reviewed_by: ""
---

Nhiều sách gọi nguyên lí Hamilton là nguyên lí tác dụng tối thiểu. Với cú ném của @sec:act-action cái tên này hợp: mọi độ uốn đều làm tăng tác dụng. Có phải đường đi thật luôn là đường có tác dụng nhỏ nhất, hay chỉ là một đường đi tại đó tác dụng không có độ dốc? Mục này tìm biến thiên bậc hai của tác dụng, và gặp một chuyển động có đường đi thật là một điểm yên ngựa.

## Khi nào tác dụng là cực tiểu

Xét một tọa độ và hàm Lagrange $\mathcal{L} = \tfrac12 m\dot q^2 - U(q)$. Uốn đường đi thật bởi $\eta$, với hai đầu cố định. Biến thiên bậc nhất bằng không theo @sec:act-principle. Khai triển $U$ đến bậc hai theo $\eta$, và độ biến thiên của tác dụng là

$$ S[q + \eta] - S[q] = \tfrac12\int_{t_1}^{t_2} \bigl(m\dot\eta^2 - U''(q)\,\eta^2\bigr)\,\mathrm{d}t , $$ {#eq:act-second-variation}

sai khác các số hạng bậc ba. Số hạng động năng không bao giờ âm. Số hạng thế năng âm ở nơi $U'' > 0$, ở đáy một giếng thế.

Một hạt tự do có $U = 0$, và một quả bóng trong trọng trường đều có $U = mgz$ với $U'' = 0$. Với cả hai, chỉ còn số hạng động năng, và @eq:act-second-variation là chính xác. Mọi độ uốn đều làm tăng tác dụng, dù đường đi kéo dài bao lâu. Đường thẳng của một hạt tự do và parabol của một quả bóng là những cực tiểu thật sự của tác dụng.

## Dao động tử quá nửa chu kì

Một dao động tử có $U = \tfrac12 m\omega_0^2 x^2$, với $U'' = m\omega_0^2$ như nhau ở mọi nơi. Hàm Lagrange của nó là bậc hai, nên @eq:act-second-variation lại chính xác, và nó không phụ thuộc vào đường đi thật nào bị uốn. Xét các độ uốn $\eta = \varepsilon\sin(n\pi t/T)$, với $n = 1, 2, 3, \ldots$, trên một đường đi kéo dài thời gian $T$. Các tích phân của $\sin^2$ và $\cos^2$ đều bằng $T/2$, nên

$$ \Delta S_n = \frac{m\varepsilon^2 T}{4}\Bigl(\frac{n^2\pi^2}{T^2} - \omega_0^2\Bigr) . $$ {#eq:act-osc-bend}

Độ uốn $n$ làm tăng tác dụng nếu $T < n\pi/\omega_0$ và làm giảm nó nếu $T > n\pi/\omega_0$. Độ uốn $n = 1$ đổi dấu trước tiên, tại $T = \pi/\omega_0$, tức nửa chu kì.

::: example ex:act-oscillator (Một dao động tử tại một cực tiểu và tại một điểm yên ngựa)
*Bài toán.* Một vật \qty{1.0}{kg} gắn với một lò xo có chu kì \qty{2.0}{s}. Tìm $\Delta S_1$ và $\Delta S_2$ với các độ uốn $\varepsilon = \qty{0.10}{m}$, trên các đường đi thật kéo dài \qty{0.8}{s} và \qty{1.2}{s}.

*Lời giải.* Tần số góc là $\omega_0 = 2\pi/\qty{2.0}{s} = \pi$ tính theo $\mathrm{rad/s}$, và nửa chu kì là \qty{1.0}{s}. Với $T = \qty{0.8}{s}$, @eq:act-osc-bend cho $\Delta S_1 = \qty{0.0111}{J.s}$ và $\Delta S_2 = \qty{0.104}{J.s}$. Cả hai độ uốn đều làm tăng tác dụng, và mọi độ uốn bậc cao hơn cũng vậy. Với $T = \qty{1.2}{s}$ nó cho $\Delta S_1 = \qty{-0.0090}{J.s}$ và $\Delta S_2 = \qty{0.053}{J.s}$.

*Kiểm tra.* Tại \qty{0.8}{s} đường đi ngắn hơn nửa chu kì, và tác dụng là cực tiểu. Tại \qty{1.2}{s} độ uốn thứ nhất làm giảm nó và độ uốn thứ hai làm tăng nó: đường đi thật là một điểm yên ngựa. Nó vẫn dừng, vì không độ uốn nào làm $S$ đổi ở bậc nhất. Đơn vị của $m\varepsilon^2/T$ là jun giây, đúng như phải thế.
:::

::: figure fig:act-second-variation {fig=m3-03-second-variation interactive=act-oscillator-focus width=0.8}
Độ biến thiên của tác dụng của dao động tử trong @ex:act-oscillator với các độ uốn $n = 1$, $2$ và $3$, chia cho $\varepsilon^2$. Nó được vẽ theo thời gian $T$ của đường đi, từ @eq:act-osc-bend. Độ uốn $n$ đổi dấu tại $T = n\pi/\omega_0$, tại 1, 2 và \qty{3}{s}. Các chấm đánh dấu hai đường đi của ví dụ.
:::

Mọi độ uốn có hai đầu cố định là một tổng của các hàm sin $\sin(n\pi t/T)$, như trong chuỗi Fourier của M2, Chương 8 (@sec:stw-fourier-series). Các số hạng chéo giữa hai hàm sin triệt tiêu trong @eq:act-second-variation, nên độ biến thiên của tác dụng là tổng của các $\Delta S_n$. Một độ uốn trộn $n = 1$ và $n = 2$ tại $T = \qty{1.2}{s}$ có thể làm tăng $S$, làm giảm nó, hoặc giữ nguyên nó, như trong @fig:act-saddle. Dù vậy một điểm yên ngựa vẫn dừng, nên đường đi thật vẫn tuân theo phương trình Lagrange.

::: figure fig:act-saddle {fig=m3-03-saddle width=1}
Độ biến thiên của tác dụng của dao động tử với độ uốn $\varepsilon_1\sin(\pi t/T) + \varepsilon_2\sin(2\pi t/T)$, vẽ thành các đường cùng độ biến thiên trong mặt phẳng $\varepsilon_1$, $\varepsilon_2$. (a) Với $T = \qty{0.8}{s}$ chúng là các elip quanh một điểm thấp nhất. (b) Với $T = \qty{1.2}{s}$ chúng là các hyperbol quanh một điểm yên ngựa; tác dụng giảm theo $\varepsilon_1$ và tăng theo $\varepsilon_2$.
:::

## Tiêu điểm động học

Vì sao cực tiểu mất đi tại nửa chu kì? Cho dao động tử bắt đầu tại $x = 0$ lúc $t = 0$ với một tốc độ $v_0$ bất kì. Đường đi thật của nó là $x = (v_0/\omega_0)\sin\omega_0 t$, và mọi đường đi này đều trở lại $x = 0$ tại $t = \pi/\omega_0$, bất kể $v_0$ (@fig:act-focus). Vậy hai đầu $x = 0$ tại $t = 0$ và $x = 0$ tại $t = \pi/\omega_0$ có cả một họ đường đi thật nối chúng. Dọc theo họ này tác dụng hoàn toàn không đổi, và ở đó $\Delta S_1 = 0$, như @eq:act-osc-bend nói.

::: figure fig:act-focus {fig=m3-03-focus width=0.8}
Các đường đi thật của dao động tử trong @ex:act-oscillator, tất cả rời $x = 0$ tại $t = 0$ với các tốc độ khác nhau. Chúng gặp lại nhau tại $x = 0$ sau nửa chu kì, tại $t = \qty{1.0}{s}$: điểm này là tiêu điểm động học của điểm xuất phát. Một đường đi thật kết thúc trước nó là một cực tiểu của tác dụng; một đường kết thúc sau nó là một điểm yên ngựa.
:::

Một điểm tại đó các đường đi thật từ cùng một điểm xuất phát gặp lại nhau là một **tiêu điểm động học** của điểm xuất phát [@gray2007]. Quy tắc là thế này. Một đường đi thật là cực tiểu của tác dụng nếu nó kết thúc trước tiêu điểm động học đầu tiên, và là một điểm yên ngựa nếu nó kết thúc sau đó. Trong trọng trường đều, hai cú ném từ một bàn tay với các tốc độ khác nhau không bao giờ gặp lại nhau cùng lúc. Vậy quả bóng không có tiêu điểm động học và các đường đi của nó luôn là cực tiểu. Một con lắc dao động nhỏ có tiêu điểm đầu tiên sau nửa chu kì, như dao động tử.

Một quả địa cầu cho thấy điều tương tự với độ dài. Đường ngắn nhất giữa hai thành phố chạy dọc một đường tròn lớn. Mọi đường tròn lớn từ London gặp lại nhau tại điểm đối diện London, trên đại dương phía đông nam New Zealand. Một đường tròn lớn chạy qua khỏi điểm đó vẫn là một đường thẳng trên mặt cầu, nhưng có một đường ngắn hơn đi vòng phía bên kia. Điểm đối diện là tiêu điểm của các đường tròn lớn.

Vậy nguyên lí là nguyên lí tác dụng dừng. Cái tên tác dụng tối thiểu đúng với các đường đi ngắn, và với các đường đi không có tiêu điểm. Nó sai với một dao động tử chạy lâu hơn nửa chu kì, và với nhiều chuyển động khác. Các phương trình chuyển động không quan tâm đến điều đó: chúng chỉ cần biến phân bậc nhất bằng không.

::: check chk:act-minimum
1. Dùng @eq:act-second-variation để chứng tỏ rằng một quả bóng ném thẳng lên có đường đi thật với tác dụng tối thiểu, với mọi thời gian bay.
2. Một con lắc dài \qty{1.0}{m} dao động nhỏ. Sau bao lâu thì tiêu điểm động học đầu tiên của nó đến?
3. Với dao động tử của @ex:act-oscillator và $T = \qty{1.5}{s}$, những độ uốn $\sin(n\pi t/T)$ nào làm giảm tác dụng? Những độ uốn nào làm vậy với $T = \qty{2.5}{s}$?
4. Hai đường đi thật của dao động tử cùng rời $x = 0$ tại $t = 0$, một với \qty{0.2}{m/s} và một với \qty{0.5}{m/s}. Khi nào và ở đâu chúng gặp lại nhau?
:::

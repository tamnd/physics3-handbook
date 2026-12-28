---
title: Trạng thái biến đổi ra sao
source: content/Q2-quantum-mechanics/05-the-formalism/08-brk-time.md
source_hash: "894bfb4e"
translator: agent
reviewed_by: ""
---

Giữa hai phép đo, không ai hỏi gì, và ngẫu nhiên không có việc để làm. Khi đó điều gì xảy ra với mũi tên? Nó xoay. Mục này cho thấy nó xoay ra sao, và tìm ra một cỗ máy mà tự nhiên không cho phép.

## Phương trình không cần cơ sở

Chương 1 đã đưa ra phương trình Schrödinger cho hàm sóng. Trong ngôn ngữ của các trạng thái, nó không còn chữ $x$ nào:
$$ i\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\,\lvert\psi\rangle = \hat{H}\,\lvert\psi\rangle . $$ {#eq:brk-time}
Toán tử $\hat{H}$ của năng lượng gọi là **toán tử Hamilton**. Nó có hai nhiệm vụ. Các giá trị riêng của nó là những năng lượng mà phép đo có thể cho, và nó bảo mỗi trạng thái phải biến đổi ra sao. Trong cơ sở của các vị trí, bạn gặp lại phương trình cũ. Với một photon hay với amoniac, bạn được hai phương trình cho hai con số.

Bạn đã biết nghiệm trong cơ sở của các năng lượng. Ở đó, mỗi thành phần xoay theo nhịp riêng của nó, $c_n(t) = c_n\,e^{-iE_nt/\hbar}$. Ở @sec:brk-basis, ta đã học cách viết một quy tắc như thế thành một toán tử. Nó là một hàm của $\hat{H}$:
$$ \lvert\psi(t)\rangle = \hat{U}(t)\,\lvert\psi(0)\rangle , \qquad \hat{U}(t) = \sum_n e^{-iE_nt/\hbar}\,\lvert E_n\rangle\langle E_n\rvert = e^{-i\hat{H}t/\hbar} . $$ {#eq:brk-evolution}
Vậy đây là cách làm chung cho mọi hệ không thay đổi theo thời gian. Tìm các vectơ riêng của $\hat{H}$, viết trạng thái đầu thành tổng của chúng, rồi để các kim xoay.

::: example ex:brk-ammonia-time (Lại chuyện amoniac)
Lúc đầu, nguyên tử nitơ ở trên mặt phẳng, trong trạng thái $\lvert\mathrm{a}\rangle$. Xác suất tìm thấy nó ở trên vào lúc $t$ là bao nhiêu?

*Tách ra.* $\lvert\mathrm{a}\rangle = (\lvert\mathrm{e}\rangle + \lvert\mathrm{o}\rangle)/\sqrt2$, với hai năng lượng hơn kém nhau $\Delta$.

*Để các kim xoay.* Pha chung không đáng kể. Vậy ta có thể để $\lvert\mathrm{e}\rangle$ đứng yên, còn $\lvert\mathrm{o}\rangle$ xoay một góc $\Delta t/\hbar$.

*Hỏi.* Biên độ ứng với $\lvert\mathrm{a}\rangle$ là $\frac12\bigl(1 + e^{-i\Delta t/\hbar}\bigr)$, và bình phương độ lớn của nó là
$$ P_\mathrm{a} = \cos^2\frac{\Delta t}{2\hbar} = \cos^2\frac{\pi t}{2\,t_\mathrm{over}} , \qquad t_\mathrm{over} = \frac{h}{2\Delta} = \qty{20.9}{ps} . $$ {#eq:brk-above}
Sau $\qty{20.9}{ps}$, nguyên tử ở phía dưới. Đây là @eq:sst-over, lần này suy ra từ một bảng bốn số. @fig:brk-hands vẽ hai chiếc kim.
:::

::: figure fig:brk-hands {fig=q2-05-hands width=1}
Amoniac chuyển động. (a) Hai kim của cơ sở năng lượng tại bốn thời điểm. Một kim được giữ yên, vì pha chung không đáng kể. (b) Xác suất tìm thấy nguyên tử nitơ ở trên mặt phẳng, @eq:brk-above. Nó bằng 1 khi hai kim trùng hướng, và bằng 0 khi chúng ngược hướng.
:::

Bạn còn có thể đọc số nằm ngoài đường chéo theo một cách mới. Hãy viết @eq:brk-time trong cơ sở của vị trí. Một phân tử bắt đầu ở trên thì sau một thời gian ngắn có biên độ $i\,\Delta t/(2\hbar)$ cho phía dưới. Vậy một phần tử $H_{\mathrm{ba}}$ nằm ngoài đường chéo là một cây cầu. Nó cho biết biên độ chuyển từ $\lvert\mathrm{a}\rangle$ sang $\lvert\mathrm{b}\rangle$ nhanh đến đâu. Nếu nó bằng không, trạng thái ở mãi phía của mình.

## Độ dài và góc giữ nguyên

Toán tử $\hat{U}(t)$ là unita. Trong @eq:brk-evolution, mỗi thừa số $e^{-iE_nt/\hbar}$ có độ lớn 1, nên không thành phần nào lớn lên hay nhỏ đi. Bạn cũng thấy được điều này từ chính phương trình, với mọi cặp trạng thái.

::: derivation der:brk-keep (Tích trong của hai trạng thái đang biến đổi)
Cho cả $\lvert\psi\rangle$ và $\lvert\phi\rangle$ tuân theo @eq:brk-time. Theo quy tắc đạo hàm của tích, tốc độ biến đổi của tích trong có hai số hạng:
$$ i\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\,\langle\phi\vert\psi\rangle = \langle\phi\rvert\,\hat{H}\,\lvert\psi\rangle - \langle\psi\rvert\,\hat{H}\,\lvert\phi\rangle^* . $$
Số hạng thứ hai đến từ phương trình của $\lvert\phi\rangle$ có thêm dấu sao. Dấu sao đổi dấu của $i$, và từ đó có dấu trừ. Theo @eq:brk-hermitian-bracket, hai số hạng bằng nhau, vì $\hat{H}$ là Hermite. Vậy
$$ \langle\phi(t)\vert\psi(t)\rangle = \langle\phi(0)\vert\psi(0)\rangle . $$ {#eq:brk-keep}
:::

Với $\phi = \psi$, điều này nói rằng các xác suất luôn cộng lại bằng 1. Với hai trạng thái khác nhau, nó nói nhiều hơn. Mọi trạng thái cùng xoay với nhau, như những chấm sơn trên một quả bóng. Hai trạng thái đầu khó phân biệt thì mãi khó phân biệt, còn hai trạng thái trực giao thì mãi trực giao.

Vậy một trạng thái có hai cách thay đổi, và @fig:brk-two-changes so sánh chúng. Giữa hai phép đo, quy tắc 6 xoay mọi mũi tên cùng một lượt. Không có gì mất đi, và với $\hat{U}^\dagger$ bạn có thể xoay tất cả trở lại. Ở phép đo, quy tắc 5 ném mỗi mũi tên lên một trong các trục. Sau đó, không gì cho bạn biết nó đã từ đâu tới. Những trạng thái đầu khác nhau có thể kết thúc ở cùng một trạng thái.

::: figure fig:brk-two-changes {fig=q2-05-two-changes width=1}
Hai cách mà trạng thái thay đổi. (a) Giữa hai phép đo, ba mũi tên cùng xoay, và các góc giữa chúng giữ nguyên. (b) Ở một phép đo có kết quả $+1$, cả ba kết thúc ở cùng một trạng thái.
:::

## Một cỗ máy không thể có

Ta không thể đo cho tốt một photon đơn lẻ có hướng chưa biết. Một tinh thể cho bạn một kết quả, và photon đã bị thay đổi. Giá mà có những bản sao. Với một triệu photon ở cùng một trạng thái, bạn có thể thử mọi góc. Vậy ta hãy dựng một cái máy sao chép. Một photon ở trạng thái $\lvert\psi\rangle$ bất kì đi vào cùng với một photon trắng, và hai photon ở trạng thái $\lvert\psi\rangle$ đi ra.

::: derivation der:brk-clone (Không có bản sao của một trạng thái chưa biết)
Cái máy là một hệ vật lí, nên nó tuân theo quy tắc 6 và giữ nguyên mọi tích trong. Với hai photon đi cùng nhau, các tích trong nhân với nhau, như xác suất của các biến cố độc lập. Đưa vào máy một lần $\lvert\psi\rangle$, một lần $\lvert\phi\rangle$, rồi đặt $z = \langle\phi\vert\psi\rangle$.

Trước máy, photon trắng cả hai lần đều như nhau, nên tích trong của nó bằng 1. Tích trong của hai cặp là $z \times 1$. Phía sau máy, cả hai photon mang trạng thái đã sao, và tích trong là $z \times z$. Theo @eq:brk-keep, hai số này bằng nhau:
$$ z = z^2 . $$
Phương trình chỉ có các nghiệm $z = 1$ và $z = 0$. Vậy máy chỉ có thể sao chép hai trạng thái nếu chúng bằng nhau hoặc trực giao. Với $\lvert\mathrm{H}\rangle$ và $\lvert45°\rangle$, có $z = 0{,}71$, nó nhất định thất bại.
:::

William Wootters và Wojciech Zurek công bố điều này năm 1982, trong một bài báo dài hai trang [@wootters1982]. Dennis Dieks cũng tìm ra nó trong năm ấy. Sau này không kĩ sư nào lách qua được, vì lập luận không cần gì ngoài các quy tắc. Đó là tin xấu cho ai muốn biết trạng thái của một photon. Và là tin tốt cho những bức thư mật: kẻ nghe lén không thể giữ một bản sao của photon rồi gửi bản gốc đi tiếp. Nhân tiện, một trang của cuốn sách này thì sao chép được. Các chữ cái trên đó là những trạng thái trực giao với nhau.

::: check chk:brk-time
1. Amoniac bắt đầu ở trên mặt phẳng. Vào lúc nào thì xác suất tìm thấy nó ở trên lần đầu tiên bằng 0,75?
2. Trạng thái $\lvert\mathrm{e}\rangle$ của amoniac được để yên trong một ngày. Có gì đã thay đổi? Bạn sẽ đo được gì?
3. Một cái máy sao chép không sai sót mọi photon ở trạng thái $\lvert\mathrm{H}\rangle$ hoặc $\lvert\mathrm{V}\rangle$. Nó làm gì từ $\lvert45°\rangle$: hai photon ở trạng thái ấy chăng?
:::

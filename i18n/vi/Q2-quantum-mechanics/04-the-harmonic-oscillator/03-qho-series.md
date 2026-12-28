---
title: Một chuỗi bắt buộc phải kết thúc
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/03-qho-series.md
source_hash: "fe841374"
translator: agent
reviewed_by: ""
---

Một trạng thái đã rơi vào tay ta. Các trạng thái khác ở đâu? Ta không thể đoán hết, nên cần một phương pháp tìm ra mọi nghiệm cho mọi năng lượng. Đó là chuỗi luỹ thừa. Lúc đầu nó có vẻ cho phép mọi năng lượng. Rồi ta theo nó ra thật xa, và hầu như tất cả đều tự hỏng.

## Tách cái đuôi ra

Ta biết mọi trạng thái phải kết thúc thế nào: bằng cái đuôi $e^{-\xi^2/2}$. Vậy hãy viết hàm sóng thành cái đuôi này nhân với một thứ đơn giản hơn,
$$ \psi(\xi) = g(\xi)\,e^{-\xi^2/2} , $$ {#eq:qho-factor}
rồi đi tìm $g$. Với trạng thái thấp nhất, $g$ bằng 1.

::: derivation der:qho-factor (Phương trình của g)
Theo quy tắc đạo hàm của một tích, đạo hàm bậc nhất là $\psi' = (g' - \xi g)\,e^{-\xi^2/2}$. Thêm một lần nữa:
$$ \psi'' = \bigl(g'' - 2\xi g' + (\xi^2 - 1)\,g\bigr)\,e^{-\xi^2/2} . $$
Theo @eq:qho-unitless, nó phải bằng $(\xi^2 - 2\varepsilon)\,g\,e^{-\xi^2/2}$. Các số hạng có $\xi^2g$ ở hai vế như nhau nên triệt tiêu. Hàm mũ cũng vậy.
:::

Còn lại
$$ g'' - 2\xi\,g' + (2\varepsilon - 1)\,g = 0 . $$ {#eq:qho-g}
Parabol đã biến mất. Phần việc của nó nằm cả trong cái đuôi rồi.

## Từng bước một

Cho $g$ là một chuỗi luỹ thừa với các hệ số ta chưa biết:
$$ g = a_0 + a_1\xi + a_2\xi^2 + a_3\xi^3 + \dots $$
Đặt nó vào @eq:qho-g rồi gom các số hạng có $\xi^j$. Từ $g''$ có số hạng vốn là $a_{j+2}\xi^{j+2}$, nay mất hai bậc luỹ thừa. Nó mang theo thừa số $(j + 2)(j + 1)$. Từ $\xi g'$ có $j\,a_j$, còn từ $g$ có chính $a_j$. Một chuỗi luỹ thừa chỉ bằng không với mọi $\xi$ khi từng hệ số của nó bằng không. Vậy với mỗi $j$,
$$ (j + 2)(j + 1)\,a_{j+2} - 2j\,a_j + (2\varepsilon - 1)\,a_j = 0 , $$
hay
$$ a_{j+2} = \frac{2j + 1 - 2\varepsilon}{(j + 2)(j + 1)}\;a_j . $$ {#eq:qho-recursion}
Đây là một cỗ máy. Đưa cho nó một hệ số, nó trả lại bạn hệ số cách đó hai chỗ. Từ $a_0$ suy ra $a_2$, $a_4$ và mọi hệ số chẵn. Từ $a_1$ suy ra mọi hệ số lẻ. Hai dây xích ấy không bao giờ gặp nhau, @fig:qho-chains.

Giếng đối xứng gương qua điểm giữa, nên mỗi trạng thái là chẵn hoặc lẻ (@der:sst-parity). Trạng thái chẵn chỉ dùng dây thứ nhất, với $a_1 = 0$. Trạng thái lẻ chỉ dùng dây thứ hai, với $a_0 = 0$.

::: figure fig:qho-chains {fig=q2-04-chains width=0.9}
Hai dây hệ số ứng với năng lượng $\varepsilon = \frac52$. Tại $j = 2$, thừa số bằng không, và dây chẵn kết thúc. Dây lẻ thì đi tiếp mãi.
:::

::: example ex:qho-five-halves (Một dây có kết thúc)
Lấy $\varepsilon = \frac52$ và dây chẵn với $a_0 = 1$. Với $j = 0$, thừa số là $(1 - 5)/2 = -2$, nên $a_2 = -2$. Với $j = 2$, nó là $(5 - 5)/12 = 0$, nên $a_4 = 0$. Mỗi hệ số về sau là một số nhân với hệ số trước nó, nên tất cả đều bằng không. Chuỗi là
$$ g = 1 - 2\xi^2 . $$
Hãy thử lại trong @eq:qho-g. Ba số hạng là $-4$, $+8\xi^2$ và $4 - 8\xi^2$, và tổng của chúng bằng không. Vậy $\psi = (1 - 2\xi^2)\,e^{-\xi^2/2}$ là một nghiệm chính xác. Nó giảm về không ở cả hai phía, và có hai nút, tại $\xi = \pm0{,}707$. Đó là trạng thái thứ ba, có năng lượng $\frac52\hbar\omega$.
:::

## Khi dây không kết thúc

Với hầu hết các năng lượng, tử số $2j + 1 - 2\varepsilon$ không bao giờ bằng không, và dây đi tiếp mãi. Thế thì có gì xấu? Một chuỗi vô hạn vẫn có thể là một hàm tử tế. Ta phải xem nó cư xử thế nào ở xa, nơi các luỹ thừa cao quyết định. Khi $j$ lớn, thừa số trong @eq:qho-recursion gần bằng $2j/j^2 = 2/j$.

Có một chuỗi quen thuộc mang cùng thói quen ấy:
$$ e^{\xi^2} = 1 + \xi^2 + \frac{\xi^4}{2!} + \frac{\xi^6}{3!} + \dots $$
Từ luỹ thừa $\xi^j$ đến luỹ thừa tiếp theo, hệ số của nó cũng được nhân với một số gần bằng $2/j$. Vậy một chuỗi $g$ vô hạn tăng như $e^{\xi^2}$. Cái đuôi $e^{-\xi^2/2}$ quá yếu, không ghìm nổi nó, và
$$ \psi \sim e^{\xi^2}\,e^{-\xi^2/2} = e^{+\xi^2/2} . $$
Đây chính là nghiệm bị cấm ở mục trước. Nó đã quay lại.

@fig:qho-runaway cho thấy chuyện ấy diễn ra thế nào. Mọi đường cong đều bắt đầu như nhau. Nếu năng lượng sai 0,05, đường cong rời khỏi đường đúng ở gần $\xi = 1{,}5$. Nếu chỉ sai 0,001, nó trụ được đến 3,4 rồi cũng chạy mất. Bạn có thể giảm sai lệch thêm một triệu lần nữa. Đường cong trụ được đến 6,4, rồi chạy mất. Không có năng lượng nào là đủ gần. Nó phải đúng hoàn toàn.

::: figure fig:qho-runaway {fig=q2-04-runaway width=1 interactive=qho-shoot}
Các nghiệm của @eq:qho-unitless bắt đầu ở độ cao 1 với độ dốc 0. Các con số là giá trị của $\varepsilon$. Với $\varepsilon = 0{,}5$ (đường liền), đường cong kết thúc bằng một cái đuôi. Năng lượng ít hơn một chút thì nó chạy lên, nhiều hơn một chút thì nó chạy xuống. Trong hình động, hãy chọn một năng lượng bất kì và đi tìm các mức. Hai vạch đứng đánh dấu hai điểm quay lui của một quả bóng.
:::

Chuyện này dễ bị nói ngược. Ta không cắt chuỗi vì ta muốn thế. @eq:qho-unitless có nghiệm với mọi năng lượng, hiểu là một đường cong trên giấy. Nhưng một đường cong tăng như $e^{\xi^2/2}$ nói rằng hạt ở xa vô cùng. Không hạt nào trên lò xo lại như thế. Một trạng thái có thật là một nghiệm trở về không ở cả hai phía, và chỉ những dây có kết thúc mới cho nghiệm như vậy.

## Các mức

Dây kết thúc ở luỹ thừa $n$ nếu $2n + 1 - 2\varepsilon = 0$. Vậy $\varepsilon = n + \frac12$, và
$$ E_n = \bigl(n + \tfrac12\bigr)\,\hbar\omega , \qquad n = 0, 1, 2, \dots $$ {#eq:qho-levels}
Đó là tất cả các mức của một hạt trên lò xo. Chúng bắt đầu ở $\frac12\hbar\omega$ và đi lên theo những bậc bằng nhau, mỗi bậc $\hbar\omega$. Số $n$ là luỹ thừa cao nhất trong $g$. Nó cũng là số nút. Ở Chương 2 ta đếm các trạng thái từ 1. Với dao động tử thì mọi người đều đếm từ 0, nên $n$ cho biết hạt đã leo bao nhiêu bậc.

Với cacbon monoxit, các mức là 0,135; 0,404 và $\qty{0.673}{eV}$, còn mỗi bậc là $\qty{0.269}{eV}$. Dải trong @fig:qho-opening cho thấy bậc từ $n = 0$ lên $n = 1$. Độ lớn đo được của nó là $\qty{0.266}{eV}$. Hai bậc tiếp theo, 2117 và $\qty{2090}{cm^{-1}}$, mỗi bậc nhỏ hơn bậc trước hơn 1 % một chút.

Vì sao chất khí cho ta thấy bậc thứ nhất mà không thấy các bậc khác? Muốn bước lên bậc thứ hai, phân tử phải đứng sẵn trên bậc thứ nhất. Ở $\qty{300}{K}$, trong 100 000 phân tử chỉ có 3 phân tử có $n = 1$. Tất cả những phân tử khác ở trạng thái thấp nhất và chờ ở đó.

## Vì sao các bậc bằng nhau

Công thức nói rằng các bậc bằng nhau. Nhưng chuỗi không cho bạn thấy lí do. Có một cách để thấy. Hãy đếm số nửa bước sóng trong ba cái giếng ở @fig:qho-why-equal.

Trong một trạng thái có $n$ nút, giữa hai điểm quay lui có chỗ cho khoảng $n$ nửa bước sóng. Muốn đếm chính xác thì phải biết các đuôi, và ta bỏ chúng qua một bên. Số nửa bước sóng bằng bề rộng của khoảng trống chia cho độ dài của một nửa bước sóng. Nửa bước sóng ngắn khi động lượng lớn, nên số ấy tăng theo bề rộng nhân động lượng.

- Trong hộp, bề rộng lúc nào cũng thế. Muốn có số nửa bước sóng gấp đôi, bạn cần động lượng gấp đôi, tức là năng lượng gấp bốn. Các bậc cao dần.
- Trên lò xo, năng lượng lớn hơn cho bạn thêm động lượng, tỉ lệ với $\sqrt E$. Nó còn cho bạn thêm chỗ, vì hai điểm quay lui dời ra xa, cũng tỉ lệ với $\sqrt E$. Tích của chúng tăng đúng như $E$. Vậy mỗi nửa bước sóng thêm vào đều tốn cùng một năng lượng, và các bậc bằng nhau.
- Trong một thung lũng có hai sườn thẳng, $U \propto |x|$, chỗ trống tăng còn nhanh hơn nữa, tỉ lệ với $E$. Ở đây mỗi nửa bước sóng mới một rẻ hơn, và các bậc thấp dần.

::: figure fig:qho-why-equal {fig=q2-04-why-equal width=1}
Bốn mức thấp nhất trong ba cái giếng, mỗi mức được vẽ rộng bằng khoảng cách giữa hai điểm quay lui của nó. (a) Khoảng trống không đổi, và các bậc tăng theo 3, 5, 7. (b) Khoảng trống tăng vừa đúng nhịp để các bậc bằng nhau. (c) Nó tăng nhanh hơn, và các bậc thấp dần.
:::

Vậy các bậc bằng nhau không phải là một định luật tự nhiên cho mọi thứ nhỏ bé. Chúng thuộc về parabol. Và các bậc của cacbon monoxit thấp dần một chút, vì giếng của nó mở rộng nhanh hơn parabol một chút.

## Tên của các đa thức

Các đa thức $g$ được đặt theo tên Charles Hermite. Người ta viết $H_n(\xi)$, và chọn hệ số đầu của dây sao cho luỹ thừa cao nhất có thừa số $2^n$.

| $n$ | $H_n(\xi)$ | $E_n$ |
| --- | --- | --- |
| 0 | $1$ | $\frac12\hbar\omega$ |
| 1 | $2\xi$ | $\frac32\hbar\omega$ |
| 2 | $4\xi^2 - 2$ | $\frac52\hbar\omega$ |
| 3 | $8\xi^3 - 12\xi$ | $\frac72\hbar\omega$ |
| 4 | $16\xi^4 - 48\xi^2 + 12$ | $\frac92\hbar\omega$ |

: Các đa thức Hermite đầu tiên và các mức của chúng. {#tbl:qho-hermite}

Trong @tbl:qho-hermite, bạn gặp lại $1 - 2\xi^2$ của ví dụ, nhân với $-2$. Một thừa số ở phía trước không quan trọng, vì cuối cùng việc chuẩn hoá sẽ định độ cao. Với $n$ lớn hơn, có một quy tắc chỉ cần hai đa thức đứng trước (math3:N4):
$$ H_{n+1} = 2\xi\,H_n - 2n\,H_{n-1} . $$ {#eq:qho-hermite}

::: check chk:qho-series
1. Một trạng thái có $\varepsilon = \frac92$. Nó có bao nhiêu nút, nó chẵn hay lẻ, và luỹ thừa cao nhất trong $g$ là bao nhiêu?
2. Với $\varepsilon = 7{,}3$, một chương trình vẽ ra một đường cong chạy đi mất. Đường cong ấy có phải là nghiệm của @eq:qho-unitless không? Nó có phải là một trạng thái không? Hai mức nào nằm sát hai bên?
3. Với $\varepsilon = \frac52$, bạn bắt đầu bằng $a_0 = 1$, nhưng lỡ đưa thêm vào $a_1 = 0{,}01$. Ở xa, đường cong làm gì?
:::

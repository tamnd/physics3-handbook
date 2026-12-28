---
title: Định lí Noether
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/05-noe-theorem.md
source_hash: "abfbd86e"
translator: agent:m1ch12
reviewed_by: ""
---

Ba mục vừa qua tìm ra ba đại lượng bảo toàn theo cùng những bước. Thay đổi một chút mọi quỹ đạo, thấy rằng $\mathcal{L}$ không đổi, rồi dùng phương trình Lagrange để biến điều đó thành một hằng số. Có một quy tắc chung đứng sau cả ba không? Emmy Noether tìm ra nó năm 1918, và mục này phát biểu nó, rút ra nó và dùng nó cho hai đối xứng mới.

## Một họ biến đổi

Phép dời, phép quay và phép dời theo thời gian đều là một họ biến đổi, mỗi độ lớn $\varepsilon$ cho một biến đổi. Với $\varepsilon$ nhỏ, mỗi biến đổi dời mọi tọa độ một lượng tỉ lệ với $\varepsilon$:

$$ q_j \to q_j + \varepsilon K_j , $$ {#eq:noe-family}

với $K_j$ là một hàm có thể phụ thuộc vào các tọa độ, các tốc độ biến thiên và thời gian. Phép dời một đoạn $\varepsilon\mathbf{n}$ có $\mathbf{K}_i = \mathbf{n}$ cho mọi hạt. Phép quay một góc $\varepsilon$ quanh $\mathbf{n}$ có $\mathbf{K}_i = \mathbf{n}\times\mathbf{r}_i$, theo @eq:noe-turn. Các tốc độ biến thiên thay đổi $\varepsilon\dot K_j$, vì sự thay đổi của một tốc độ biến thiên là tốc độ biến thiên của sự thay đổi.

Họ biến đổi là một đối xứng khi nó biến các chuyển động thật thành chuyển động thật. @fig:noe-family cho thấy một đĩa trượt trên bàn đệm khí, buộc vào một cái chốt bằng lò xo. Quỹ đạo của nó là một elip, và cùng elip đó quay quanh chốt vẫn là một quỹ đạo mà đĩa trượt có thể đi theo. Khi lực kéo của lò xo khác nhau theo hai phương, elip đã quay hoàn toàn không phải là một quỹ đạo.

::: figure fig:noe-family {fig=m3-04-family interactive=noe-symmetry width=1}
Một đĩa trượt trên bàn đệm khí, buộc vào chốt bằng lò xo, tính trong \qty{1}{s}. (a) Lò xo kéo như nhau theo mọi phương. Quỹ đạo (xám) và quỹ đạo từ điểm đầu đã quay (đen) là cùng một elip, quay đi $40^\circ$. (b) Lò xo cứng gấp đôi theo $y$: quỹ đạo từ điểm đầu đã quay (đen) không phải là quỹ đạo đã quay (nét đứt).
:::

Trong bản chuyển động của @fig:noe-family, bạn quay điểm đầu của đĩa trượt một góc bất kì và đặt độ cứng theo $y$. Với các lò xo như nhau, quỹ đạo mới luôn là quỹ đạo cũ đã quay, và hình cho thấy $L_z$ giữ nguyên dọc theo nó. Với các lò xo khác nhau, $L_z$ lúc tăng lúc giảm, và hình cho giá trị nhỏ nhất và lớn nhất của nó.

## Định lí

Phương trình Lagrange không đổi khi $\mathcal{L}$ được cộng thêm tốc độ biến thiên của một hàm $F(q, t)$, như Chương 3 đã chỉ ra (@eq:act-total-derivative). Vậy một họ biến đổi vẫn là một đối xứng khi nó làm $\mathcal{L}$ thay đổi một đạo hàm toàn phần, và định lí cho phép điều này.

::: definition def:noe-noether (Định lí Noether)
**Định lí Noether**: giả sử họ @eq:noe-family làm hàm Lagrange thay đổi, với mọi quỹ đạo và đến bậc nhất theo $\varepsilon$, bằng tốc độ biến thiên của một hàm: $\delta\mathcal{L} = \varepsilon\,\mathrm{d}F/\mathrm{d}t$. Khi đó dọc theo mọi chuyển động thật, đại lượng
$$ Q = \sum_j p_j K_j - F $$ {#eq:noe-noether}
không đổi. Ở đây $p_j = \partial\mathcal{L}/\partial\dot q_j$ là các động lượng suy rộng.
:::

::: derivation der:noe-noether (Định lí Noether)
Sự thay đổi của $\mathcal{L}$ đến bậc nhất theo $\varepsilon$ là
$$ \delta\mathcal{L} = \varepsilon\sum_j\Bigl(\frac{\partial\mathcal{L}}{\partial q_j}K_j + \frac{\partial\mathcal{L}}{\partial\dot q_j}\dot K_j\Bigr) . $$
Trên một chuyển động thật, phương trình Lagrange @eq:noe-lagrange-p thay $\partial\mathcal{L}/\partial q_j$ bằng $\dot p_j$. Biểu thức trong ngoặc trở thành $\dot p_jK_j + p_j\dot K_j$, tức tốc độ biến thiên của $p_jK_j$. Vậy
$$ \delta\mathcal{L} = \varepsilon\,\frac{\mathrm{d}}{\mathrm{d}t}\sum_j p_jK_j . $$
Theo giả thiết, cũng sự thay đổi đó bằng $\varepsilon\,\mathrm{d}F/\mathrm{d}t$. Trừ hai biểu thức: tốc độ biến thiên của $\sum_j p_jK_j - F$ bằng không.
:::

Chứng minh chỉ dùng phương trình Lagrange một lần, ngoài ra không dùng gì khác. Nó cần một họ phụ thuộc trơn vào $\varepsilon$, để có sự thay đổi bậc nhất. Phép đối xứng gương là một đối xứng của nhiều hệ, nhưng nó không có phiên bản nhỏ, và nó không cho đại lượng bảo toàn nào.

## Lại các kết quả cũ

Tọa độ cyclic $q_k$ là trường hợp đơn giản nhất. Họ chỉ dời riêng $q_k$ có $K_k = 1$, các $K_j$ khác bằng $0$, và $F = 0$, nên @eq:noe-noether cho $Q = p_k$. Phép dời mọi hạt một đoạn $\varepsilon\mathbf{n}$ cho $Q = \mathbf{n}\cdot\mathbf{P}$, và phép quay quanh $\mathbf{n}$ cho

$$ Q = \sum_i m_i\dot{\mathbf{r}}_i\cdot(\mathbf{n}\times\mathbf{r}_i) = \mathbf{n}\cdot\sum_i \mathbf{r}_i\times m_i\dot{\mathbf{r}}_i = \mathbf{n}\cdot\mathbf{L} . $$

Phép dời theo thời gian cũng khớp, dù nó không dời điểm nào của không gian. Dời một chuyển động muộn đi $\varepsilon$: mỗi tọa độ trở thành $q_j(t - \varepsilon) = q_j - \varepsilon\dot q_j$. Ở đây $K_j = -\dot q_j$, phụ thuộc vào các tốc độ biến thiên. Nếu $t$ vắng mặt trong $\mathcal{L}$, quỹ đạo đã dời có hàm Lagrange đã dời, $\delta\mathcal{L} = -\varepsilon\,\mathrm{d}\mathcal{L}/\mathrm{d}t$, nên $F = -\mathcal{L}$. Khi đó $Q = -\sum_j p_j\dot q_j + \mathcal{L} = -h$, và hàm năng lượng @eq:noe-energy-function được giữ.

## Hàm Lagrange thay đổi một đạo hàm toàn phần

Nâng một quả bóng đang bay lên một đoạn $\varepsilon$. Động năng giữ nguyên còn $U = mgz$ tăng $mg\varepsilon$, nên hàm Lagrange thay đổi. Sự thay đổi là một hằng số, $-mg\varepsilon$, và một hằng số là tốc độ biến thiên của $-mgt$. Vậy phép nâng là một đối xứng với $K_z = 1$ và $F = -mgt$, và định lí Noether giữ

$$ Q = m\dot z + mgt . $$ {#eq:noe-fall}

Đây là động lượng theo phương thẳng đứng, cộng lại phần mất đều đặn $mgt$. Quỹ đạo đã nâng là một quỹ đạo thật, như ai từng ném bóng từ ban công đều biết. Động lượng không được giữ, nhưng vẫn có một đại lượng bảo toàn.

## Phép biến đổi Galilei

Một đoàn tàu chạy với tốc độ không đổi là một phòng thí nghiệm tốt như sân ga. Trong tàu, mọi hạt có thêm vận tốc $\varepsilon\mathbf{n}$, nên vị trí của chúng thay đổi $\varepsilon\mathbf{n}\,t$ và $\mathbf{K}_i = \mathbf{n}\,t$. Sự đổi hệ quy chiếu này là một phép biến đổi Galilei, một phép đổi vận tốc. Khoảng cách giữa các hạt không đổi, nên $U$ không đổi. Động năng thay đổi, đến bậc nhất, một lượng

$$ \delta K = \varepsilon\sum_i m_i\dot{\mathbf{r}}_i\cdot\mathbf{n} = \varepsilon\,\frac{\mathrm{d}}{\mathrm{d}t}\bigl(M\mathbf{R}\cdot\mathbf{n}\bigr) , $$

với $\mathbf{R}$ là vị trí khối tâm. Đó là một đạo hàm toàn phần, với $F = M\mathbf{R}\cdot\mathbf{n}$. Định lí Noether giữ $Q = \sum_i m_i\dot{\mathbf{r}}_i\cdot\mathbf{n}\,t - M\mathbf{R}\cdot\mathbf{n}$, và cho cả ba phương

$$ \mathbf{P}\,t - M\mathbf{R} = \text{hằng số} = -M\mathbf{R}(0) . $$ {#eq:noe-boost}

Vì $\mathbf{P}$ cũng không đổi, $\mathbf{R} = \mathbf{R}(0) + \mathbf{P}t/M$. Khối tâm chuyển động thẳng với tốc độ không đổi. M1 tìm ra điều này từ định luật thứ ba (@eq:cm-motion). Ở đây nó là đại lượng bảo toàn của phép đổi vận tốc.

::: example ex:noe-boost (Đại lượng bảo toàn của phép đổi vận tốc)
*Bài toán.* Hai xe $m_1 = \qty{1.0}{kg}$ và $m_2 = \qty{3.0}{kg}$ trên đệm khí được nối bằng lò xo độ cứng \qty{12}{N/m}, ở chiều dài tự nhiên \qty{0.50}{m}. Lúc $t = 0$ xe 1 ở $x = 0$ và chạy với \qty{0.40}{m/s}, còn xe 2 ở $x = \qty{0.50}{m}$ và chạy với \qty{-0.20}{m/s}. Tìm đại lượng bảo toàn của phép đổi vận tốc dọc theo đường ray, và vị trí khối tâm lúc $t = \qty{2.0}{s}$.

*Lời giải.* Động lượng là $P = (\qty{1.0}{kg})(\qty{0.40}{m/s}) + (\qty{3.0}{kg})(\qty{-0.20}{m/s}) = \qty{-0.20}{kg.m/s}$. Lúc $t = 0$, $MX = (\qty{3.0}{kg})(\qty{0.50}{m}) = \qty{1.5}{kg.m}$. Vậy @eq:noe-boost cho $Q = Pt - MX = \qty{-1.5}{kg.m}$, ở mọi thời điểm. Lúc \qty{2.0}{s}, $MX = Pt - Q = \qty{1.1}{kg.m}$, và $X = \qty{0.275}{m}$.

*Kiểm tra.* Lò xo không có mặt trong $P$ lẫn $Q$. Nó làm hai xe dao động quanh khối tâm với $\omega = \sqrt{k(m_1 + m_2)/(m_1m_2)} = \qty{4.0}{rad/s}$. Lúc đầu tốc độ của chúng đối với khối tâm chênh nhau $\pm\qty{0.60}{m/s}$, nên lò xo giãn nhiều nhất $\qty{0.60}{m/s}/\omega = \qty{0.15}{m}$, và hai xe không bao giờ chạm nhau.
:::

::: figure fig:noe-boost {fig=m3-04-boost width=0.8}
Hai xe của @ex:noe-boost, tính trong \qty{3}{s}. Vị trí của hai xe (xám) dao động khi lò xo giãn và co. Khối tâm (đen) chuyển động trên một đường thẳng, lùi dọc đường ray với \qty{0.05}{m/s}.
:::

Vị trí của hai xe lắc lư, nhưng khối tâm của chúng thì không (@fig:noe-boost). Đại lượng $Q$ là vị trí của khối tâm lúc $t = 0$, nhân với $-M$. Nó là một hằng số khác loại với $P$, vì công thức của nó chứa thời gian.

## Bài báo của Emmy Noether

Noether tìm ra định lí ở Göttingen năm 1918, khi Hilbert và Klein đang nghiên cứu năng lượng trong lí thuyết hấp dẫn mới của Einstein [@noether1918]. Bài báo của bà xét những họ có số tham số bất kì, và cả những đối xứng có thể thay đổi từ nơi này sang nơi khác, như trong thuyết tương đối rộng. Trường hợp thứ nhất là định lí của mục này. Trường hợp thứ hai giải thích vì sao năng lượng của trường hấp dẫn khó xác định.

Định lí cũng đúng theo chiều ngược lại. Một đại lượng bảo toàn $Q(q, p)$ sinh ra một họ biến đổi, và họ này giữ $\mathcal{L}$ không đổi, sai khác một đạo hàm toàn phần. Chương 10 chỉ ra điều này bằng ngôn ngữ của Hamilton.

::: check chk:noe-theorem
1. Với phép quay của một hạt trong mặt phẳng, $\delta x = -\varepsilon y$ và $\delta y = \varepsilon x$. Tìm $K_x$, $K_y$ và đại lượng bảo toàn $Q$.
2. Một quả bóng \qty{0.20}{kg} được ném lên với \qty{5.0}{m/s}. Tìm $Q$ của @eq:noe-fall lúc $t = 0$ và lúc $t = \qty{0.80}{s}$.
3. Vì sao phép đối xứng gương $x \to -x$ không cho đại lượng bảo toàn nào, dù nhiều hàm Lagrange không đổi dưới nó?
4. Trong @ex:noe-boost, khối tâm ở đâu lúc $t = \qty{-1.0}{s}$?
:::

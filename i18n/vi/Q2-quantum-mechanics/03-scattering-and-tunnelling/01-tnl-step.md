---
title: Một bậc thế năng
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/01-tnl-step.md
source_hash: "f944503b"
translator: agent
reviewed_by: ""
---

Một quả bóng lăn đủ nhanh đến một bậc thấp thì leo lên và lăn tiếp. Nó không bao giờ quay lại. Gặp một bậc như thế, electron làm một điều mà không quả bóng nào làm. Phần lớn các lần nó đi tiếp, và thỉnh thoảng nó quay lại. Mục này tìm xem chuyện ấy xảy ra bao nhiêu lần. Một bậc là thay đổi đơn giản nhất của thế năng, và mọi rào trong chương này đều ghép từ các bậc.

## Ba sóng

Các electron bay sang phải, tất cả có cùng năng lượng $E$. Phía trước điểm $x = 0$, thế năng của chúng bằng không. Phía sau, thế năng là $U_0$ và giữ nguyên như vậy, @fig:tnl-step. Ta bắt đầu với $E > U_0$. Quả bóng sẽ chậm lại ở bậc rồi lăn tiếp.

Chùm hạt chảy đều, và mọi electron có một năng lượng. Vậy ta cần một nghiệm của @eq:sst-tise, mỗi phía một phần. Nơi thế năng là hằng số, nghiệm là sóng, với các số sóng
$$ k_1 = \frac{\sqrt{2mE}}{\hbar} , \qquad k_2 = \frac{\sqrt{2m(E - U_0)}}{\hbar} . $$ {#eq:tnl-wave-numbers}
Phía sau bậc, electron có ít động năng hơn. Vì thế $k_2$ nhỏ hơn $k_1$, và sóng ở đó dài hơn.

::: figure fig:tnl-step {fig=q2-03-step width=0.95}
Một bậc $U_0 = \qty{1.0}{eV}$ và các electron có $E = \qty{1.5}{eV}$. Ba sóng được vẽ ở phía trên, mỗi sóng tại một thời điểm. Sóng phản xạ $B$ có cùng bước sóng với sóng tới $A$. Sóng $C$ ở phía sau bậc dài gấp 1,73 lần.
:::

Ta cần những sóng nào? Một sóng đến từ bên trái. Bậc có thể trả lại một phần của nó, và một phần có thể đi tiếp. Không ai gửi electron từ bên phải tới, nên phía sau bậc chỉ có một sóng đi sang phải:
$$ \psi = Ae^{ik_1x} + Be^{-ik_1x} \quad (x < 0) , \qquad \psi = Ce^{ik_2x} \quad (x > 0) . $$ {#eq:tnl-step-waves}

Một sóng chạy dọc cả đường thẳng thì không chuẩn hoá được. @sec:wfn-current đã cho nó một ý nghĩa khác. Nó mô tả một chùm hạt chảy đều, và $|A|^2$ là số electron đi tới trên mỗi mét (@eq:wfn-beam).

## Khớp hai phía

Tại $x = 0$, hàm $\psi$ và độ dốc của nó phải liên tục, giống như ở mép giếng (@sec:sst-finite-well). Điều này cho hai phương trình:
$$ A + B = C , \qquad k_1(A - B) = k_2C . $$
Biên độ $A$ do nguồn của chùm hạt quyết định. Hai phương trình xác định hai biên độ còn lại:
$$ \frac{B}{A} = \frac{k_1 - k_2}{k_1 + k_2} , \qquad \frac{C}{A} = \frac{2k_1}{k_1 + k_2} . $$ {#eq:tnl-step-amplitudes}

Bạn đã gặp công thức này rồi. Khi buộc một sợi dây nhẹ vào một sợi dây nặng, sóng trên dây cũng tách ra như vậy (@eq:trw-coefficients). Ánh sáng ở mặt thuỷ tinh cũng thế (@eq:frs-normal). Trong cả ba trường hợp, sóng đến một chỗ mà bước sóng của nó thay đổi đột ngột, và hai phía phải khớp nhau. Chỉ có ý nghĩa của sóng là mới.

Chừng nào $k_1$ và $k_2$ còn khác nhau thì $B$ còn khác không. Vậy có một số electron quay lại, dù tất cả đều đủ năng lượng để đi tiếp.

## Từ biên độ đến xác suất

Bao nhiêu hạt quay lại? Để đếm electron, ta cần các dòng, tức là số hạt đi qua trong mỗi giây. Dòng của một sóng bằng mật độ nhân với tốc độ $\hbar k/m$ (@eq:wfn-current). Phía trước bậc, hai sóng chạy ngược chiều nhau, và dòng tổng cộng là hiệu của hai dòng (@ex:wfn-two-way).

**Xác suất truyền qua** $T$ là dòng đi tiếp chia cho dòng đi tới. Xác suất phản xạ $R$ là dòng quay về chia cho cùng dòng đi tới ấy:
$$ R = \frac{|B|^2}{|A|^2} = \left(\frac{k_1 - k_2}{k_1 + k_2}\right)^2 , \qquad T = \frac{k_2|C|^2}{k_1|A|^2} = \frac{4k_1k_2}{(k_1 + k_2)^2} . $$ {#eq:tnl-step-rt}

Trong $R$, hai sóng có cùng tốc độ nên tốc độ mất đi. Trong $T$ thì không. Phía sau bậc, electron đi chậm hơn, và thừa số $k_2/k_1$ sinh ra từ đó. Nếu bỏ quên nó, bạn đang đếm số electron trên mỗi mét, chứ không phải số electron đi đến nơi.

Tổng của chúng là $R + T = 1$, vì $(k_1 - k_2)^2 + 4k_1k_2 = (k_1 + k_2)^2$. Phải như vậy mới được. Chùm hạt chảy đều, nên electron không dồn lại ở bậc, và mỗi hạt hoặc đi tiếp, hoặc quay về.

::: example ex:tnl-step (Mười bốn hạt thì một hạt quay về)
Các electron có $E = \qty{1.5}{eV}$ gặp một bậc $U_0 = \qty{1.0}{eV}$. Bao nhiêu phần trong số đó quay về? Phía sau bậc, chùm hạt dày đặc đến đâu?

Trong tỉ số của hai số sóng, khối lượng mất đi. Chỉ còn động năng là đáng kể, $\qty{1.5}{eV}$ ở phía trước và $\qty{0.5}{eV}$ ở phía sau:
$$ \frac{k_2}{k_1} = \sqrt{\frac{0.5}{1.5}} = 0.577 , \qquad \frac{B}{A} = \frac{1 - 0.577}{1 + 0.577} = 0.268 . $$
Vậy $R = 0{,}268^2 = 0{,}072$, khoảng một phần mười bốn số electron, và $T = 0{,}928$.

Phía sau bậc, $C/A = 2/1{,}577 = 1{,}268$ và $|C|^2/|A|^2 = 1{,}61$. Trên mỗi mét phía sau bậc có nhiều electron hơn trong chùm tới. Nhưng tốc độ của chúng chỉ bằng 0,577 lần, và $1{,}61 \times 0{,}577 = 0{,}928$. Các con số khớp nhau.
:::

@fig:tnl-step-density vẽ mật độ trong ví dụ này. Phía trước bậc, hai sóng tạo thành các vân cách nhau nửa bước sóng. Phía sau chỉ có một sóng, và mật độ của nó ở đâu cũng bằng nhau.

::: figure fig:tnl-step-density {fig=q2-03-step-density width=0.8}
Mật độ trong @ex:tnl-step, với $|A|^2 = 1$. Bậc bắt đầu tại $x = 0$ (phần xám). Các vân ở phía trước cho biết một phần của chùm hạt quay về.
:::

## Bậc xuống cũng trả electron về

Bây giờ hãy quay ngược cái bậc, để thế năng tụt xuống tại $x = 0$. Quả bóng đến đó thì chạy nhanh lên. Không có lực nào giữ nó lại, cũng không có lực nào đẩy nó về.

Hãy nhìn $R$ trong @eq:tnl-step-rt. Nếu bạn đổi chỗ $k_1$ và $k_2$ thì không có gì thay đổi. Một bậc xuống trả về số electron đúng bằng một bậc lên nằm giữa cùng hai bước sóng ấy. Đó là câu trả lời cho câu hỏi thứ nhất ở đầu chương. Với electron $\qty{1.0}{eV}$ ở một bậc xuống $\qty{10}{eV}$, $R = 0{,}29$. Ở $\qty{0.1}{eV}$, nó là 0,67: cứ ba electron chậm thì hai hạt quay lại ngay ở mép. Đến càng chậm, chúng quay về càng nhiều, @fig:tnl-step-energy.

::: figure fig:tnl-step-energy {fig=q2-03-step-energy width=0.8}
Xác suất phản xạ ở một bậc lên có độ cao $U_0$ (nét liền) và ở một bậc xuống cùng độ lớn (nét đứt). Chấm đỏ là @ex:tnl-step. Các chấm đen là electron 0,1 và $\qty{1.0}{eV}$ ở một bậc xuống $\qty{10}{eV}$.
:::

Đã có ai thấy điều này chưa? Năm 2001, Fujio Shimizu cho các nguyên tử neon rơi gần như sát mặt xuống một phiến silic [@shimizu2001]. Theo hướng vuông góc với mặt phiến, chúng chỉ đi vài milimét mỗi giây. Nguyên tử ở gần một bề mặt thì bị hút, nên thế năng của nó tụt xuống. Một quả bóng sẽ đâm vào tường. Ở tốc độ khoảng $\qty{1}{mm/s}$, hơn 30 % số nguyên tử quay về như ánh sáng gặp gương. Theo hướng này, bước sóng của chúng là $\qty{20}{\micro m}$.

## Thế nào là một mép dựng đứng?

Ở đây có gì đó không ổn. Trong $R$ không còn $\hbar$, cũng không còn khối lượng. Theo công thức của ta, một quả bóng gặp bậc lấy mất hai phần ba động năng của nó cũng phải quay về, cứ mười bốn lần thì một lần.

Câu trả lời nằm trong chữ "đột ngột". Ta đã để thế năng thay đổi tại đúng một điểm. Với sóng, điều đó có nghĩa là: trên một đoạn ngắn hơn bước sóng nhiều. Một bậc thoải có thể coi là nhiều bậc nhỏ, bậc này sau bậc kia. Mỗi bậc nhỏ trả về một sóng nhỏ, nhưng các sóng ấy về với những pha khác nhau và triệt tiêu nhau.

Có một dạng bậc thoải mà phương trình giải được chính xác, và lời giải cho thấy sự triệt tiêu ấy diễn ra nhanh đến đâu [@landau1977]. @fig:tnl-smooth vẽ $R$ cho các electron $\qty{1.5}{eV}$ của ta, có bước sóng $\qty{1.0}{nm}$. Khi thế năng dâng lên trong $\qty{0.1}{nm}$, hầu như không có gì khác. Trong $\qty{0.5}{nm}$, cứ 240 electron mới có một hạt quay về. Trong $\qty{1.0}{nm}$, tỉ lệ ấy là một phần $30\,000$.

::: figure fig:tnl-smooth {fig=q2-03-smooth width=1}
(a) Hai bậc thoải cao $\qty{1.0}{eV}$. Bề rộng $w$ là đoạn đường mà trên đó thế năng dâng từ 10 % lên 90 %, ở đây là $\qty{0.1}{nm}$ (nét liền) và $\qty{0.5}{nm}$ (nét đứt). (b) Xác suất phản xạ theo bề rộng, với electron $\qty{1.5}{eV}$. Hai chấm là hai bậc ở (a).
:::

Một quả bóng $\qty{10}{g}$ đi $\qty{1}{m/s}$ có bước sóng $\qty{7e-32}{m}$. Với nó, không có mép nào trên đời là dựng đứng. Vì thế quả bóng luôn đi tiếp, và công thức của ta không áp dụng được cho nó. Công thức đúng cho electron chậm ở mép một lớp tinh thể. Nó cũng đúng cho các nguyên tử lạnh, nếu sóng của chúng dài hơn tầm với của bề mặt.

::: check chk:tnl-step
1. Các electron $\qty{2.0}{eV}$ gặp một bậc dựng đứng cao $\qty{1.5}{eV}$. Tìm $R$ và $T$.
2. Ở câu thứ nhất, $|C|^2/|A|^2 = 16/9$. Một người bạn nói: "Vậy số electron đi tiếp nhiều hơn số electron đi tới." Bạn trả lời thế nào?
3. Các electron $\qty{0.50}{eV}$ đến một bậc xuống $\qty{4.0}{eV}$. Tìm $R$ khi mép dựng đứng. Nó thay đổi thế nào khi thế năng tụt xuống từ từ trên một đoạn $\qty{5}{nm}$?
:::

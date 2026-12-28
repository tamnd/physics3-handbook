---
title: Một phân tử thật
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/08-qho-molecules.md
source_hash: "081e7898"
translator: agent
reviewed_by: ""
---

Ở đầu chương, ta đã hứa sẽ sửa một sai số nhỏ. Với cacbon monoxit, parabol cho bậc $\qty{2170}{cm^{-1}}$, còn bậc thứ nhất đo được là $\qty{2143}{cm^{-1}}$. Các bậc tiếp theo là 2117 và 2090. Trong mục này, thêm một con số nữa là mọi chuyện đâu vào đấy. Cũng con số ấy cho biết hai nguyên tử giữ nhau chặt đến đâu, và chiếc thang kết thúc ở chỗ nào.

## Các bậc thấp dần

Hãy nhìn lại cái giếng thật trong @fig:qho-well. Lên cao, nó rộng hơn parabol. Ở đó mỗi nửa bước sóng mới có nhiều chỗ hơn nên tốn ít hơn, và các mức xích lại gần nhau. Sự sai lệch so với parabol này gọi là **độ phi điều hoà**.

Phần hiệu chỉnh tăng theo $n$ thế nào? Hãy lấy các số hạng tiếp theo của chuỗi Taylor, có $x^3$ và $x^4$. Ta đã biết trung bình của $x^4$ từ @ex:qho-x4. Nó có thừa số $2n^2 + 2n + 1$, tức là $2\,(n + \frac12)^2 + \frac12$. Số hạng có $x^3$, khi làm cẩn thận, cho cùng luỹ thừa ấy, như Chương 11 sẽ chứng tỏ. Vậy phần hiệu chỉnh đầu tiên đi theo bình phương của $n + \frac12$:
$$ E_n = \hbar\omega\,\Bigl[\bigl(n + \tfrac12\bigr) - \chi\,\bigl(n + \tfrac12\bigr)^2\Bigr] . $$ {#eq:qho-anharmonic}
Con số nhỏ $\chi$ (đọc là "khi") là của riêng từng phân tử. Hãy lấy hiệu hai mức kề nhau, và bạn có các bậc:
$$ E_{n+1} - E_n = \hbar\omega\,\bigl[1 - 2\chi\,(n + 1)\bigr] . $$ {#eq:qho-shrink}
Mỗi bậc thấp hơn bậc trước một lượng như nhau, $2\chi\,\hbar\omega$. Với cacbon monoxit, quang phổ cho $\chi = 0{,}00612$ [@huber1979]. Khi đó bậc thứ nhất là $2169{,}8 \times (1 - 0{,}0122) = \qty{2143.2}{cm^{-1}}$. Giá trị đo được là 2143,3.

## Chiếc thang hết ở đâu

Nếu các bậc cứ thấp dần, đến một độ cao nào đó chúng phải bằng không. @fig:qho-morse cho thấy điều này. Đường thẳng của @eq:qho-shrink xuống đến không tại $n + 1 = 1/(2\chi) \approx 82$. Vậy liên kết có khoảng 80 bậc. Qua bậc cuối cùng, hai nguyên tử tự do.

::: figure fig:qho-morse {fig=q2-04-morse width=1}
(a) Cái giếng mẫu của @eq:qho-morse cho cacbon monoxit, cứ năm mức thì vẽ một mức. Càng gần đỉnh, các mức càng chen sát nhau. (b) Các bậc từ $n$ lên $n + 1$. Các chấm là giá trị đo, đến $n = 19$ [@huber1979]. Đường liền là @eq:qho-shrink, còn đường đứt nét là parabol.
:::

Có một mô hình trong đó mọi điều này đúng hoàn toàn. Năm 1929, Philip Morse giải phương trình Schrödinger cho cái giếng
$$ U = D\,\bigl(1 - e^{-bx}\bigr)^2 $$ {#eq:qho-morse}
và tìm được đúng các mức của @eq:qho-anharmonic, với $\chi = \hbar\omega/(4D)$ [@morse1929]. Bạn đã gặp cái giếng này trong @exr:qho-morse. $D$ là độ sâu của nó. Vậy hai con số lấy từ những bậc thấp nhất, $\hbar\omega$ và $\chi$, cho bạn biết cần bao nhiêu năng lượng để phá vỡ liên kết:
$$ D = \frac{\hbar\omega}{4\chi} . $$ {#eq:qho-depth}

::: example ex:qho-depth (Độ bền của liên kết, tính từ những bậc đầu tiên)
Với cacbon monoxit, $\hbar\omega = \qty{0.2690}{eV}$ và $\chi = 0{,}00612$. Vậy
$$ D = \frac{\qty{0.2690}{eV}}{4 \times 0.00612} = \qty{11.0}{eV} . $$
Độ sâu đo được là $\qty{11.2}{eV}$. Ta chỉ biết các bậc ở dưới chân, vậy mà đoán được chỗ hết của chiếc thang với sai số 2 %.

Hiđrô là bài thử khó hơn, vì nó nhẹ và các bậc của nó cao. Với $\hbar\omega = \qty{0.546}{eV}$ và $\chi = 0{,}0276$, mô hình cho $D = \qty{4.95}{eV}$. Giá trị đo được là $\qty{4.75}{eV}$, tức là sai số 4 %. Mô hình này tốt, nhưng nó là một mô hình. Cái giếng thật không biết công thức @eq:qho-morse.
:::

## Hai bậc một lúc

Dải yếu ở hai mục trước bây giờ cũng có chỗ của nó. Từ 0 lên 2, năng lượng là $\hbar\omega\,(2 - 6\chi)$. Nó nhỏ hơn hai lần bậc thứ nhất một lượng $2\chi\,\hbar\omega$. Với cacbon monoxit, hai lần bậc thứ nhất là $\qty{4286.54}{cm^{-1}}$, còn dải nằm ở 4260,06. Từ hiệu của chúng, $\qty{26.48}{cm^{-1}}$, bạn tính được $\chi$. Những dải như vậy gọi là hoạ âm, như trong âm nhạc. Nhưng một dây đàn violin cho các hoạ âm cao gấp 2, 3 và 4 lần âm thấp nhất. Phân tử thì hát hơi non một chút.

## Nguyên tử mới, giếng cũ

Bây giờ ta tính cho phân tử nặng hơn được đàng hoàng. Trong $\mathrm{^{13}CO}$, cái giếng vẫn thế, với cùng $k$ và cùng $D$. Tần số giảm theo thừa số $\rho = \sqrt{6{,}8562/7{,}1724} = 0{,}97771$. Còn $\chi = \hbar\omega/(4D)$ giảm theo cùng thừa số ấy. Vậy phần hiệu chỉnh $\chi\,\hbar\omega$ giảm theo $\rho^2$, @fig:qho-isotope.

::: example ex:qho-isotope (Cacbon 13, đúng đến một phần 50 000)
Tính theo số sóng, $\hbar\omega$ trở thành $2169{,}81 \times 0{,}97771 = \qty{2121.4}{cm^{-1}}$. Phần hiệu chỉnh $\chi\,\hbar\omega = \qty{13.288}{cm^{-1}}$ trở thành $13{,}288 \times 0{,}95591 = \qty{12.702}{cm^{-1}}$. Vậy bậc thứ nhất là
$$ 2121.44 - 2 \times 12.702 = \qty{2096.04}{cm^{-1}} . $$
Các vạch trong bảng HITRAN cho $\qty{2096.07}{cm^{-1}}$ [@gordon2022]. Quy tắc đơn giản ở @sec:qho-everywhere cho 2095,5.
:::

::: figure fig:qho-isotope {fig=q2-04-isotope width=1}
Dải hồng ngoại của cacbon monoxit, với (a) $\mathrm{^{12}CO}$ và (b) $\mathrm{^{13}CO}$. Cả hai được tính ở $\qty{300}{K}$. Các mũi tên chỉ bậc năng lượng của dao động. Phân tử nặng còn quay chậm hơn, nên các vạch của nó sát nhau hơn một chút.
:::

Các ngôi sao lạnh có cacbon monoxit ở những lớp ngoài, và cả hai đồng vị đều để lại các vạch của mình trong ánh sáng. Các nhà thiên văn so sánh độ mạnh của các vạch, và nhờ thế biết ngôi sao đã tạo ra bao nhiêu cacbon 13.

## Liên kết dài ra khi nóng lên

Cái giếng thật còn có một hệ quả mà ngày nào bạn cũng gặp. Trong parabol, trung bình của $x$ bằng không ở mọi trạng thái. Giếng thật thì dốc ở bên trái và thoải ở bên phải. Vì thế một cặp nguyên tử đang dao động ở bên phải lâu hơn.

::: derivation der:qho-longer (Độ dài trung bình của liên kết)
Ở một trạng thái dừng, $\langle p\rangle$ không đổi. Theo @eq:wfn-ehrenfest, lực trung bình bằng không. Hãy lấy cái giếng của @eq:qho-morse ở gần đáy, $U \approx \frac12k\,(x^2 - bx^3)$. Lực là $-kx + \frac32kbx^2$. Trung bình của nó bằng không khi
$$ \langle x\rangle = \tfrac32\,b\,\langle x^2\rangle . $$
Lấy $\langle x^2\rangle$ của parabol, ta được $\frac32\,b\,x_0^2\,(n + \frac12)$.
:::

Trong cacbon monoxit, $b = \qty{0.0230}{pm^{-1}}$ và $x_0 = \qty{4.76}{pm}$. Vậy ở trạng thái thấp nhất, liên kết dài hơn $r_\mathrm{e}$ một đoạn $\qty{0.39}{pm}$, và mỗi bậc thêm vào $\qty{0.78}{pm}$, tức là 0,7 %.

Trong một vật rắn, mỗi nguyên tử nằm trong một cái giếng như thế, ở giữa các nguyên tử bên cạnh. Làm nóng vật lên, và ngày càng nhiều nguyên tử đứng ở các bậc cao. Mọi liên kết dài ra một chút, và cả vật nở ra. Đó là lí do cây cầu cần các khe hở cho mùa hè. Nếu mọi cái giếng đều là parabol thì không vật nào nở ra khi bị đun nóng.

::: check chk:qho-molecules
1. Một phân tử có các bậc 1000, 980 và $\qty{960}{cm^{-1}}$. Tìm $\hbar\omega$ và $\chi$. Chiếc thang của nó có khoảng bao nhiêu bậc?
2. Vì sao độ sâu $D$ không đổi khi bạn đặt vào phân tử một đồng vị nặng hơn? Và vì sao năng lượng cần để phá vỡ phân tử vẫn thay đổi?
3. Với parabol, $\langle x\rangle = 0$ ở mọi trạng thái. @der:qho-longer nói gì về một cái giếng thoải ở bên trái hơn ở bên phải?
:::

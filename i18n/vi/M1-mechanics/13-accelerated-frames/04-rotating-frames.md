---
title: Hệ quy chiếu quay
source: content/M1-mechanics/13-accelerated-frames/04-rotating-frames.md
source_hash: "a51b3927"
translator: agent:m1ch13
reviewed_by: ""
---

Mặt đất dưới chân bạn quay. Trái Đất quay một vòng so với các ngôi sao trong một ngày sao dài 86164 s, nên nó quay với $\Omega = 2\pi/\qty{86164}{s} = \qty{7.292e-5}{rad/s}$. Một [vòng quay ngựa gỗ]{.idx}, một bàn xoay và lồng của một máy giặt quay nhanh hơn nhiều. Ai đo đạc từ một hệ quy chiếu như vậy thì quay cùng với nó, và các dụng cụ đo cũng vậy. Ở Mục 13.1, hệ quy chiếu có gia tốc theo một đường thẳng và các trục của nó giữ nguyên hướng. Bây giờ các trục quay, nên quy tắc lấy đạo hàm thay đổi. Mục này tìm quy tắc mới, và từ đó tìm phương trình chuyển động.

## Đạo hàm trong một hệ quy chiếu quay {#sec:rotating-derivative}

::: definition def:rotating-frame (Hệ quy chiếu quay)
Một **hệ quy chiếu quay** $S'$ có cùng gốc với một hệ quy chiếu quán tính $S$, và các trục của nó quay so với các trục của $S$ với vận tốc góc $\boldsymbol{\Omega}$. Vectơ $\boldsymbol{\Omega}$ hướng dọc theo trục quay, theo quy tắc bàn tay phải, và độ lớn $\Omega$ của nó là tốc độ quay tính bằng radian trên giây.
:::

Người quan sát trong $S$ và trong $S'$ thống nhất về một vectơ tại một thời điểm: một mũi tên là cùng một mũi tên trong cả hai hệ. Họ không thống nhất về việc nó thay đổi nhanh đến mức nào. Một mũi tên cố định trong $S'$ không thay đổi trong $S'$, nhưng nhìn từ $S$ thì nó quay cùng $S'$. Chương 2 đã tìm xem một mũi tên quay thay đổi nhanh đến mức nào. @fig:rotating-vector-derivative vẽ kết quả cho một mũi tên $\mathbf{Q}$ cố định trong $S'$, hợp với trục một góc $\alpha$. Đầu mũi tên chuyển động trên một đường tròn bán kính $Q\sin\alpha$ quanh trục. Trong thời gian $\mathrm{d}t$, đầu mũi tên dời đi $\Omega\,Q\sin\alpha\,\mathrm{d}t$, vuông góc với cả $\boldsymbol{\Omega}$ và $\mathbf{Q}$. Đó là vectơ $\boldsymbol{\Omega} \times \mathbf{Q}\,\mathrm{d}t$ (math3:A1, Chương 1). Vậy một mũi tên cố định trong $S'$ thay đổi trong $S$ với tốc độ $\boldsymbol{\Omega} \times \mathbf{Q}$.

::: figure fig:rotating-vector-derivative {fig=m1-13-rotating-vector-derivative width=0.55}
Một mũi tên $\mathbf{Q}$ cố định trong một hệ quy chiếu quay với vận tốc góc $\boldsymbol{\Omega}$. Đầu mũi tên chuyển động trên một đường tròn bán kính $Q\sin\alpha$ quanh trục. Trong thời gian $\mathrm{d}t$, mũi tên thay đổi một lượng $\boldsymbol{\Omega} \times \mathbf{Q}\,\mathrm{d}t$, dọc theo đường tròn.
:::

::: derivation der:rotating-derivative (Đạo hàm của một vectơ trong hệ quy chiếu quay)
Gọi $\mathbf{e}'_1$, $\mathbf{e}'_2$ và $\mathbf{e}'_3$ là các vectơ đơn vị dọc theo các trục của $S'$. Mỗi vectơ cố định trong $S'$, nên theo @fig:rotating-vector-derivative nó thay đổi trong $S$ với tốc độ
$$ \left(\frac{\mathrm{d}\mathbf{e}'_i}{\mathrm{d}t}\right)_S = \boldsymbol{\Omega} \times \mathbf{e}'_i. $$
Viết một vectơ bất kì theo các thành phần của nó trong $S'$: $\mathbf{Q} = Q'_1\mathbf{e}'_1 + Q'_2\mathbf{e}'_2 + Q'_3\mathbf{e}'_3$. Một người quan sát trong $S'$ chỉ thấy các thành phần thay đổi, nên
$$ \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_{S'} = \dot Q'_1\mathbf{e}'_1 + \dot Q'_2\mathbf{e}'_2 + \dot Q'_3\mathbf{e}'_3. $$
Một người quan sát trong $S$ thấy cả các thành phần lẫn các vectơ đơn vị thay đổi. Quy tắc đạo hàm của tích cho
$$ \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_S = \sum_i \dot Q'_i\,\mathbf{e}'_i + \sum_i Q'_i\,\boldsymbol{\Omega} \times \mathbf{e}'_i. $$
Tổng thứ nhất là đạo hàm trong $S'$. Trong tổng thứ hai, đưa $\boldsymbol{\Omega}$ ra ngoài tổng, theo tính phân phối của tích có hướng: $\sum_i Q'_i\,\boldsymbol{\Omega} \times \mathbf{e}'_i = \boldsymbol{\Omega} \times \mathbf{Q}$. Vậy
$$ \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_S = \left(\frac{\mathrm{d}\mathbf{Q}}{\mathrm{d}t}\right)_{S'} + \boldsymbol{\Omega} \times \mathbf{Q}. $$ {#eq:rotating-derivative}
Quy tắc này đúng với mọi vectơ và tại mọi thời điểm, kể cả khi $\boldsymbol{\Omega}$ thay đổi theo thời gian.
:::

::: lean der:rotating-derivative
Lean kiểm tra quy tắc này tại một thời điểm $t$, trong $\mathbb{R}^3$. Nó giả thiết rằng mỗi $\mathbf{e}'_i$ có đạo hàm $\boldsymbol{\Omega} \times \mathbf{e}'_i$ tại $t$ và mỗi thành phần $Q'_i$ có đạo hàm tại $t$. Từ đó nó chỉ ra @eq:rotating-derivative tại $t$. Chỉ giá trị của $\boldsymbol{\Omega}$ tại $t$ tham gia, nên quy tắc cũng đúng khi $\boldsymbol{\Omega}$ thay đổi. Lean không cần ba vectơ có độ dài 1 hay vuông góc với nhau.
:::

Áp dụng quy tắc cho $\mathbf{Q} = \boldsymbol{\Omega}$. Khi đó $\boldsymbol{\Omega} \times \boldsymbol{\Omega} = \mathbf{0}$, và cả hai hệ thấy cùng một tốc độ biến thiên $\dot{\boldsymbol{\Omega}}$ của vận tốc góc. Vậy ta có thể viết $\dot{\boldsymbol{\Omega}}$ mà không cần nói hệ quy chiếu nào.

## Gia tốc trong một hệ quy chiếu quay {#sec:rotating-acceleration}

::: derivation der:rotating-acceleration (Gia tốc trong hệ quy chiếu quay)
Một vật ở vị trí $\mathbf{r}$, là cùng một mũi tên trong $S$ và trong $S'$, vì hai hệ có chung gốc. Vận tốc của nó trong $S'$ là $\mathbf{v}' = (\mathrm{d}\mathbf{r}/\mathrm{d}t)_{S'}$, và gia tốc của nó trong $S'$ là $\mathbf{a}' = (\mathrm{d}\mathbf{v}'/\mathrm{d}t)_{S'}$.

*Bước 1: vận tốc.* Áp dụng @eq:rotating-derivative cho $\mathbf{r}$:
$$ \mathbf{v} = \mathbf{v}' + \boldsymbol{\Omega} \times \mathbf{r}. $$ {#eq:rotating-velocity}

*Bước 2: gia tốc.* Áp dụng @eq:rotating-derivative cho vectơ $\mathbf{v}$ của Bước 1:
$$ \mathbf{a} = \left(\frac{\mathrm{d}}{\mathrm{d}t}\right)_{S'}\!\left(\mathbf{v}' + \boldsymbol{\Omega} \times \mathbf{r}\right) + \boldsymbol{\Omega} \times \left(\mathbf{v}' + \boldsymbol{\Omega} \times \mathbf{r}\right). $$

*Bước 3: đạo hàm trong $S'$.* Theo quy tắc đạo hàm của tích, $(\mathrm{d}/\mathrm{d}t)_{S'}(\boldsymbol{\Omega} \times \mathbf{r}) = \dot{\boldsymbol{\Omega}} \times \mathbf{r} + \boldsymbol{\Omega} \times \mathbf{v}'$. Vậy số hạng thứ nhất của Bước 2 là $\mathbf{a}' + \dot{\boldsymbol{\Omega}} \times \mathbf{r} + \boldsymbol{\Omega} \times \mathbf{v}'$.

*Bước 4: gom các số hạng.* Số hạng $\boldsymbol{\Omega} \times \mathbf{v}'$ xuất hiện một lần từ Bước 3 và một lần từ số hạng thứ hai của Bước 2:
$$ \mathbf{a} = \mathbf{a}' + 2\boldsymbol{\Omega} \times \mathbf{v}' + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) + \dot{\boldsymbol{\Omega}} \times \mathbf{r}. $$ {#eq:rotating-acceleration}

*Bước 5: định luật 2 Newton.* Trong $S$, $m\mathbf{a} = \mathbf{F}$, tổng các lực do các vật khác tác dụng. Giải @eq:rotating-acceleration để tìm $m\mathbf{a}'$:
$$ m\mathbf{a}' = \mathbf{F} - 2m\boldsymbol{\Omega} \times \mathbf{v}' - m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) - m\dot{\boldsymbol{\Omega}} \times \mathbf{r}. $$ {#eq:rotating-newton}
:::

::: lean der:rotating-acceleration
Lean kiểm tra các Bước 1 đến 4 trong một mô hình của hệ quy chiếu quay: ba vectơ $\mathbf{e}'_i$ trong $\mathbb{R}^3$ thay đổi với tốc độ $\boldsymbol{\Omega} \times \mathbf{e}'_i$, và một vận tốc góc $\boldsymbol{\Omega}(t)$ có đạo hàm $\dot{\boldsymbol{\Omega}}$. Vật có ba tọa độ trong $S'$ với đạo hàm cấp một và cấp hai tại mọi thời điểm. Từ @der:rotating-derivative, Lean chỉ ra @eq:rotating-velocity và @eq:rotating-acceleration tại mọi thời điểm. Một định lí thứ hai, không có nhãn riêng, cho Bước 5 từ $m\mathbf{a} = \mathbf{F}$.
:::

Nếu gốc của $S'$ cũng có gia tốc $\mathbf{A}$, thì @eq:linear-inertial-force thêm số hạng $-m\mathbf{A}$. Hệ quy chiếu gắn với mặt đất trên Trái Đất là một hệ như vậy: tâm Trái Đất rơi quanh Mặt Trời và Mặt Trăng, và mặt đất quay quanh trục. Mục 13.3 đã chỉ ra rằng sự rơi chỉ để lại thủy triều. Vậy với hầu hết các chuyển động gần mặt đất, @eq:rotating-newton với sự quay của Trái Đất là phương trình chuyển động.

## Ba lực quán tính {#sec:three-forces}

::: definition def:rotating-inertial-forces (Các lực quán tính của một hệ quy chiếu quay)
Trong một hệ quy chiếu quay, một vật khối lượng $m$ ở vị trí $\mathbf{r}$ với vận tốc $\mathbf{v}'$ chịu ba lực quán tính. **Lực quán tính li tâm** là $-m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r})$. **Lực Coriolis** là $-2m\boldsymbol{\Omega} \times \mathbf{v}'$. **Lực Euler** là $-m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$.
:::

@fig:rotating-frame-terms vẽ ba lực tác dụng lên một vật chuyển động trên một bàn xoay. Mỗi lực có một ý nghĩa đơn giản.

::: figure fig:rotating-frame-terms {fig=m1-13-rotating-frame-terms width=0.55}
Một đĩa quay ngược chiều kim đồng hồ khi nhìn từ trên xuống, với $\boldsymbol{\Omega}$ hướng ra khỏi trang giấy, và nó quay ngày càng nhanh. Một vật ở vị trí $\mathbf{r}$ chuyển động với vận tốc $\mathbf{v}'$ trên đĩa. Lực quán tính li tâm hướng ra xa trục. Lực Coriolis vuông góc với $\mathbf{v}'$, về phía bên phải của nó. Lực Euler hướng dọc theo đường tròn, ngược với chiều mà sự quay đang nhanh lên.
:::

Lực quán tính li tâm tác dụng lên mọi vật trong hệ, dù chuyển động hay không. Gọi $\rho$ là khoảng cách từ trục và $\hat{\boldsymbol{\rho}}$ là vectơ đơn vị hướng ra xa trục. Khi đó $-\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) = \Omega^2\rho\,\hat{\boldsymbol{\rho}}$, nên lực quán tính li tâm có độ lớn $m\Omega^2\rho$ và hướng thẳng ra xa trục. Nhìn từ $S$, một vật đứng yên trong $S'$ chuyển động trên một đường tròn với gia tốc hướng tâm $\Omega^2\rho$ của Chương 2. Nhìn từ $S'$, vật đứng yên, và lực quán tính li tâm cân bằng với lực thực gây ra gia tốc này. Mục 13.5 dùng nó trên Trái Đất.

Lực Coriolis chỉ tác dụng lên một vật chuyển động trong $S'$. Nó vuông góc với $\mathbf{v}'$, nên nó không sinh công trong $S'$: nó làm đổi hướng vận tốc và không bao giờ thay đổi tốc độ. Độ lớn của nó là $2m\Omega v'\sin\beta$, trong đó $\beta$ là góc giữa $\mathbf{v}'$ và trục. Trên một đĩa quay ngược chiều kim đồng hồ khi nhìn từ trên xuống, nó đẩy mỗi vật chuyển động trên đĩa về phía bên phải hướng chuyển động. Trên một đĩa quay theo chiều kim đồng hồ, nó đẩy về phía bên trái. Mục 13.6 theo dõi nó trên Trái Đất.

Lực Euler chỉ tác dụng khi tốc độ quay hoặc trục quay thay đổi. Trên một bàn xoay đang quay nhanh dần, nó hướng dọc theo đường tròn, ngược chiều quay. Đó là cú đẩy mà bạn cảm thấy trên vòng quay ngựa gỗ khi nó bắt đầu quay.

Không lực nào trong ba lực này tác dụng trong một hệ quy chiếu quán tính. Mỗi lực là do sự quay của hệ quy chiếu, chứ không do vật nào khác tác dụng.

::: example ex:turntable-earth-terms (Độ lớn của các số hạng trên một bàn xoay và trên Trái Đất)
Một bàn xoay đĩa hát quay 33⅓ vòng mỗi phút, tức là với $\Omega = \qty{3.491}{rad/s}$. Một miếng trượt trên đó ở cách trục $\rho = \qty{0.15}{m}$ và trượt ra ngoài với $v' = \qty{0.40}{m/s}$. Tìm gia tốc quán tính li tâm và gia tốc Coriolis. So sánh với gia tốc quán tính li tâm tại xích đạo của Trái Đất, với $\Omega_E = \qty{7.292e-5}{rad/s}$ và $R = \const{R_E}$.

*Lời giải.* Trên bàn xoay, $\mathbf{v}'$ vuông góc với trục, nên
$$ a_\text{cf} = \Omega^2 \rho = \qty{1.83}{m/s^2}, \qquad a_\text{Cor} = 2\Omega v' = \qty{2.79}{m/s^2}. $$
Cả hai đều là một phần đáng kể của $g$: bạn có thể thấy chúng trên một bàn xoay. Tại xích đạo của Trái Đất,
$$ a_{\text{cf},E} = \Omega_E^2 R = \qty{0.0339}{m/s^2}, $$
bằng 0,35 phần trăm của $g$.

*Kiểm tra.* Hai tốc độ quay chênh nhau $3{,}491/(7{,}292 \times 10^{-5}) = 4{,}8 \times 10^4$ lần. Với số hạng quán tính li tâm, bán kính Trái Đất bù lại phần lớn chênh lệch này. Với số hạng Coriolis thì không: một vật chuyển động với 0,40 m/s trên mặt đất chỉ chịu $2\Omega_E v' = \qty{5.8e-5}{m/s^2}$. @fig:turntable-earth-terms so sánh bốn gia tốc này với $g$.
:::

::: figure fig:turntable-earth-terms {fig=m1-13-turntable-earth-terms width=1.0 alt="Bên trái: một bàn xoay đĩa hát nhìn từ trên xuống, quay theo chiều kim đồng hồ. Một miếng trượt trên đó, cách trục 0,15 mét, trượt ra ngoài. Hai mũi tên trên miếng trượt, đúng tỉ lệ: gia tốc li tâm, 1,83 mét trên giây bình phương, chỉ ra ngoài, và gia tốc Coriolis, 2,79, chỉ sang bên trái của chuyển động. Bên phải: năm cột trên thang logarit. Cột trên cùng là g, 9,81. Trên bàn xoay, hai gia tốc là 1,83 và 2,79. Trên Trái Đất, gia tốc li tâm là 0,0339 và gia tốc Coriolis là 0,000058."}
(a) Miếng trượt của @ex:turntable-earth-terms trên một bàn xoay đĩa hát, nhìn từ trên xuống. Bàn xoay quay theo chiều kim đồng hồ, như một máy hát đĩa, nên lực Coriolis đẩy miếng trượt sang bên trái của chuyển động. Các mũi tên của hai gia tốc được vẽ đúng tỉ lệ. (b) Bốn gia tốc và $g$ trên thang logarit. Trên bàn xoay cả hai đều là một phần đáng kể của $g$. Trên Trái Đất gia tốc Coriolis của một vật chuyển động chậm chưa bằng $10^{-5}$ của $g$.
:::

## Một quả bóng trên vòng quay ngựa gỗ

Hãy đứng ở tâm một vòng quay ngựa gỗ và ném một quả bóng thẳng tới người bạn ở mép. Bạn ném trượt, dù đã nhắm đúng. @fig:turntable-paths vẽ một cú ném như vậy trong cả hai hệ quy chiếu.

::: figure fig:turntable-paths {fig=m1-13-turntable-paths width=1.0 interactive=turntable-paths}
Một quả bóng được ném từ tâm của một vòng quay ngựa gỗ bán kính 2,0 m quay ngược chiều kim đồng hồ với 1,0 rad/s. Nó rời tay với 3,0 m/s về phía một người bạn ở mép. Các chấm cách nhau những khoảng thời gian bằng nhau. (a) Trong hệ quy chiếu gắn với mặt đất, quả bóng chuyển động trên một đường thẳng, và người bạn đi được 38,2 độ quanh mép trước khi quả bóng tới. (b) Trong hệ quy chiếu gắn với vòng quay, người bạn đứng yên và đường đi của quả bóng cong về bên phải. Nó tới mép ở cách người bạn 1,33 m. Trên trang web, bạn đặt tốc độ quay và ném quả bóng.
:::

::: example ex:merry-go-round-throw (Một cú ném trượt)
Một vòng quay ngựa gỗ bán kính $R = \qty{2.0}{m}$ quay ngược chiều kim đồng hồ với $\Omega = \qty{1.0}{rad/s}$. Một em bé ở tâm ném một quả bóng với $v = \qty{3.0}{m/s}$ thẳng về phía một người bạn ở mép. Quả bóng cắt mép ở đâu? Bỏ qua trọng lực trong lúc bay ngắn, như thể quả bóng lăn trên một sàn nhẵn.

*Lời giải trong hệ quy chiếu gắn với mặt đất.* Em bé ở trên trục và không chuyển động, nên quả bóng rời tay với đúng vận tốc của cú ném. Không có lực nằm ngang nào tác dụng lên nó, nên nó chuyển động trên một đường thẳng và tới mép sau
$$ t = \frac{R}{v} = \qty{0.667}{s}. $$
Trong thời gian này, người bạn đi quanh mép một góc
$$ \phi = \Omega t = \qty{38.2}{\degree}, $$
ứng với một cung dài $s = R\,\Omega t = \qty{1.33}{m}$. Quả bóng cắt mép ở sau người bạn 1,33 m.

*Lời giải trong hệ quy chiếu gắn với vòng quay.* Người bạn đứng yên. Quả bóng rời tay với tốc độ $v$ về phía người bạn, và lực Coriolis đẩy nó về bên phải hướng chuyển động, với gia tốc $2\Omega v = \qty{6.0}{m/s^2}$ lúc bắt đầu. Theo @eq:rotating-velocity, vận tốc của quả bóng trong hệ này là $v$ hướng ra ngoài cộng với $\Omega\rho$ theo phương ngang. Phần hướng ra ngoài vẫn bằng $v$, nên phần ngang của gia tốc Coriolis vẫn bằng $2\Omega v$ trong suốt chuyến bay. Nếu đường đi không cong, quả bóng sẽ dời sang ngang một đoạn
$$ y = \tfrac12 (2\Omega v)\, t^2 = \qty{1.33}{m}, $$
cũng là 1,33 m.

*Kiểm tra.* Hai hệ quy chiếu cho cùng kết quả, đúng như phải có. Độ dời ngang trong hệ thứ hai là $\Omega v t^2 = \Omega t \cdot vt = \Omega t \cdot R$, chính là cung của hệ thứ nhất. Em bé phải nhắm về phía trước người bạn: @exr:merry-go-round-aim tìm xem trước bao nhiêu.
:::

Ví dụ này không dùng đến lực quán tính li tâm. Lực đó cũng tác dụng, nhưng không làm thay đổi thời gian bay. Trong hệ quy chiếu gắn với vòng quay, nó đẩy quả bóng ra ngoài, và lực Coriolis tác dụng lên phần ngang của vận tốc kéo nó vào trong. Cùng với độ cong của đường đi, hai lực này giữ tốc độ hướng ra ngoài ở 3,0 m/s. Trong hệ quy chiếu gắn với mặt đất, điều này hiển nhiên: quả bóng chuyển động với 3,0 m/s trên một đường thẳng đi ra từ tâm.

Một ví dụ thứ hai, với @fig:fixed-point-rotating, cho thấy hai lực này cùng tác dụng như thế nào lên một vật đứng yên trong hệ quy chiếu gắn với mặt đất.

::: figure fig:fixed-point-rotating {fig=m1-13-fixed-point-rotating width=0.6}
Một cột đèn ở cách trục của một vòng quay ngựa gỗ 5,0 m, vòng quay quay ngược chiều kim đồng hồ với 0,50 rad/s, nhìn trong hệ quy chiếu gắn với vòng quay. Cột đèn chuyển động theo chiều kim đồng hồ trên một đường tròn với $v' = \qty{2.5}{m/s}$. Lực quán tính li tâm trên một đơn vị khối lượng, $\Omega^2 r = \qty{1.25}{m/s^2}$, hướng ra xa trục. Lực Coriolis trên một đơn vị khối lượng, $2\Omega v' = \qty{2.5}{m/s^2}$, hướng về trục. Tổng của chúng, nét đứt, bằng $v'^2/r = \qty{1.25}{m/s^2}$ hướng về trục: gia tốc hướng tâm của đường tròn.
:::

::: example ex:lamp-post (Một cột đèn nhìn từ vòng quay ngựa gỗ)
Một cột đèn đứng ở cách trục của một vòng quay ngựa gỗ $r = \qty{5.0}{m}$, vòng quay quay với $\Omega = \qty{0.50}{rad/s}$. Trong hệ quy chiếu gắn với vòng quay, cột đèn chuyển động thế nào, và những lực nào giải thích chuyển động đó?

*Lời giải.* Trong hệ quy chiếu gắn với mặt đất, cột đèn đứng yên, nên theo @eq:rotating-velocity vận tốc của nó trong hệ quy chiếu quay là $\mathbf{v}' = -\boldsymbol{\Omega} \times \mathbf{r}$. Cột đèn chuyển động theo chiều kim đồng hồ trên một đường tròn bán kính $r$ với tốc độ
$$ v' = \Omega r = \qty{2.5}{m/s}. $$
Một vật trên đường tròn cần gia tốc hướng tâm
$$ a_\text{c} = \frac{v'^2}{r} = \qty{1.25}{m/s^2} $$
hướng về tâm. Các lực thực tác dụng lên cột đèn, trọng lượng của nó và lực đẩy của mặt đất, có tổng bằng không. Lực quán tính li tâm trên một đơn vị khối lượng là $a_\text{cf} = \Omega^2 r = \qty{1.25}{m/s^2}$, hướng ra xa trục. Lực Coriolis trên một đơn vị khối lượng có độ lớn $a_\text{Cor} = 2\Omega v' = \qty{2.5}{m/s^2}$, và với một vật chuyển động theo chiều kim đồng hồ nó hướng về trục. Tổng là
$$ a_\text{Cor} - a_\text{cf} = \qty{1.25}{m/s^2} $$
hướng về trục, đúng bằng gia tốc hướng tâm của đường tròn. @fig:fixed-point-rotating vẽ các lực.

*Kiểm tra.* Trong hệ này, cả thế giới quay theo chiều kim đồng hồ với 0,50 rad/s. Lực Coriolis lớn gấp đôi lực quán tính li tâm trên mỗi vật đứng yên trên mặt đất, nên các ngôi sao và các cột đèn đều giữ được đường tròn của chúng.
:::

::: check chk:rotating-frames
1. Một con bọ rùa bò ra ngoài dọc theo một bán kính của một bàn xoay quay ngược chiều kim đồng hồ, nhìn từ trên xuống. Trong hệ quy chiếu gắn với bàn xoay, lực Coriolis đẩy nó về phía nào?
2. Những lực quán tính nào tác dụng lên một vật đứng yên trên một bàn xoay quay đều? Và trên một bàn xoay đang quay nhanh dần?
3. Lồng của một máy giặt có bán kính 0,25 m và quay 1200 vòng mỗi phút. Tìm gia tốc quán tính li tâm của quần áo trên thành lồng, tính theo đơn vị $g$.
4. Chứng tỏ từ @def:rotating-inertial-forces rằng lực Coriolis không sinh công trong hệ quy chiếu quay.
:::

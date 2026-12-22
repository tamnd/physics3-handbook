---
title: Lực thế và thế năng
source: content/M1-mechanics/06-work-and-energy/03-conservative-forces.md
source_hash: "62bdffe3"
translator: agent:m1ch06
reviewed_by: ""
---

Khi bạn nhấc một cuốn sách lên giá, công của bạn không mất đi. Nếu sau này cuốn sách rơi xuống, trọng lực trả lại đúng lượng công ấy dưới dạng động năng. Bây giờ hãy đẩy cuốn sách trượt trên mặt bàn. Bạn cũng tốn công, nhưng khi bạn buông tay, cuốn sách nằm yên tại chỗ: lực ma sát không trả lại gì. @sec:work đã cho thấy sự khác nhau này từ đâu mà có. Công của trọng lực từ A đến B như nhau trên mọi đường đi, còn công của lực ma sát tăng theo chiều dài đường đi. Mục này nói rõ sự khác nhau đó bằng toán học và định nghĩa thế năng.

## Công không phụ thuộc vào đường đi

::: definition def:conservative-force (Lực thế)
Cho một lực $\mathbf{F}(\mathbf{r})$ chỉ phụ thuộc vào vị trí của vật. Lực đó là **lực thế** khi công của nó từ một điểm A bất kì đến một điểm B bất kì là như nhau trên mọi đường đi từ A đến B. Nói cách khác: công của nó trên mọi đường đi kín đều bằng không,
$$ \oint \mathbf{F}\cdot\mathrm{d}\mathbf{r} = 0 . $$ {#eq:closed-path}
:::

Để thấy vì sao cách phát biểu thứ hai suy ra từ cách thứ nhất, hãy lấy hai đường đi từ A đến B, gọi là đường 1 và đường 2. Ghép chúng thành một vòng kín: đi theo đường 1 và quay về theo đường 2. Khi đi ngược lại trên một đường, mỗi $\mathrm{d}\mathbf{r}$ đổi chiều và công đổi dấu. Vậy công trên vòng kín bằng $W_1 - W_2$, và công này bằng không chỉ khi $W_1 = W_2$. @fig:conservative-loop-test minh họa phép thử này.

::: figure fig:conservative-loop-test {fig=m1-06-conservative-loop-test width=1}
Phép thử đường đi kín. (a) Hai đường đi từ A đến B tạo thành một vòng kín. Khi lực là lực thế, công trên đường 1 bằng công trên đường 2, và công trên vòng kín bằng không. (b) Lực ma sát trên một vòng kín: mỗi đoạn của vòng cho một công âm, nên tổng không thể bằng không.
:::

Trọng lực gần mặt đất vượt qua phép thử: theo @eq:work-gravity, công của nó trên một vòng kín bằng $-mg$ nhân với tổng độ biến thiên độ cao, mà tổng này bằng không. Lực đàn hồi của lò xo $F_x = -kx$ cũng vượt qua: công của nó từ $x_A$ đến $x_B$ là $-\tfrac12 k(x_B^2 - x_A^2)$ và chỉ phụ thuộc vào hai điểm đầu và cuối. Lực ma sát trượt không vượt qua, vì nó luôn hướng ngược chiều chuyển động. Lực cản của không khí cũng không vượt qua, vì cùng lí do đó. Phản lực pháp tuyến của một mặt cố định là một trường hợp đặc biệt. Nó vuông góc với chuyển động và hoàn toàn không thực hiện công, nên nó không có mặt trong bảng cân đối năng lượng.

::: example ex:loop-test (Hai trường lực trong mặt phẳng)
Tìm công của lực $\mathbf{F}_1 = c\,(y, x)$ và của lực $\mathbf{F}_2 = c\,(-y, x)$, với $c = \qty{1}{N/m}$, trên đường tròn bán kính $R = \qty{1}{m}$ tâm tại gốc tọa độ, đi một vòng ngược chiều kim đồng hồ.

*Lời giải.* Viết đường tròn dưới dạng $x = R\cos u$, $y = R\sin u$ với $0 \le u \le 2\pi$, nên $\mathrm{d}x = -R\sin u\,\mathrm{d}u$ và $\mathrm{d}y = R\cos u\,\mathrm{d}u$. Với $\mathbf{F}_1$,
$$ \oint (y\,\mathrm{d}x + x\,\mathrm{d}y) = \int_0^{2\pi} R^2\left(-\sin^2 u + \cos^2 u\right)\mathrm{d}u = \int_0^{2\pi} R^2\cos 2u\,\mathrm{d}u = 0 . $$
Với $\mathbf{F}_2$,
$$ \oint (-y\,\mathrm{d}x + x\,\mathrm{d}y) = \int_0^{2\pi} R^2\left(\sin^2 u + \cos^2 u\right)\mathrm{d}u = 2\pi R^2 . $$
Vậy $W_1 = 0$ và $W_2 = 2\pi\,\mathrm{J} = \qty{6.28}{J}$.

*Kiểm tra.* Tại mọi điểm, $\mathbf{F}_2$ hướng dọc theo đường tròn và có độ lớn $cR$, nên công của nó bằng $cR$ nhân với chiều dài $2\pi R$. Kết quả là $2\pi\,\mathrm{J}$. $\mathbf{F}_2$ không phải là lực thế. Một vòng kín không đủ để chứng minh $\mathbf{F}_1$ là lực thế, nhưng phần tiếp theo của mục này sẽ chứng minh điều đó.
:::

## Thế năng

Khi một lực là lực thế, công của nó từ một điểm cố định O đến một điểm P bất kì chỉ phụ thuộc vào P. Vậy công đó là một hàm của vị trí, và ta có thể đặt cho nó một cái tên.

::: definition def:potential-energy (Thế năng)
Chọn một [điểm mốc]{.idx sub="của thế năng"} O. **Thế năng** của một lực thế $\mathbf{F}$ tại điểm P bằng số đối của công của lực đó từ O đến P:
$$ U(\mathbf{r}_P) = -\int_{O}^{P} \mathbf{F}\cdot\mathrm{d}\mathbf{r} . $$ {#eq:potential-energy}
Khi đó công của lực từ A đến B trên một đường đi bất kì bằng số đối của độ biến thiên của $U$:
$$ W_{A\to B} = -\left[U(\mathbf{r}_B) - U(\mathbf{r}_A)\right] = -\Delta U . $$ {#eq:work-minus-delta-u}
:::

Để có @eq:work-minus-delta-u, hãy đi từ A đến B qua O: trước hết từ A trở về O, rồi từ O đến B. Đường đi đó cho $U(\mathbf{r}_A) - U(\mathbf{r}_B)$, và mọi đường đi khác cũng cho cùng kết quả.

Dấu trừ là một lựa chọn giúp việc tính toán dễ đọc. Khi trọng lực thực hiện công dương lên một quả bóng đang rơi, thế năng giảm, và động năng tăng đúng bằng lượng đó. Công mà lực thực hiện được lấy từ $U$.

Chỉ hiệu của các giá trị $U$ mới có ý nghĩa. Một điểm mốc mới cộng thêm cùng một hằng số vào $U$ ở mọi nơi và giữ nguyên mọi $\Delta U$. Trọng lực gần mặt đất minh họa rõ điều này.

::: derivation der:u-gravity (Thế năng của trọng lực gần mặt đất)
Chọn trục $y$ hướng lên và điểm mốc tại $y = 0$. Theo @eq:work-gravity, công của trọng lực từ $y = 0$ đến độ cao $y$ là $-mgy$. Vậy
$$ U_g(y) = mgy . $$ {#eq:u-gravity}
:::

::: lean der:u-gravity
Lean kiểm tra @eq:u-gravity. Nó định nghĩa thế năng của một lực $F(y)$ dọc theo một trục là $U(y) = -\int_0^y F(y')\,\mathrm{d}y'$, với mốc tại $0$, và tính nó cho lực không đổi $-mg$.
:::

@fig:gravity-u-zero cho thấy một quả bóng trên giá với hai cách chọn gốc thế năng, mặt sàn và mặt bàn. Các giá trị của $U_g$ khác nhau, nhưng độ biến thiên của $U_g$ khi quả bóng rơi từ giá xuống bàn là như nhau trong cả hai cách chọn. Hãy chọn gốc nào làm cho phép tính ngắn gọn.

::: figure fig:gravity-u-zero {fig=m1-06-gravity-u-zero width=1}
Một quả bóng \qty{0.50}{kg} rơi từ một cái giá ở độ cao \qty{1.8}{m} xuống một mặt bàn ở độ cao \qty{0.8}{m}. Với gốc của $U_g$ tại mặt sàn, $U_g$ giảm từ \qty{8.8}{J} xuống \qty{3.9}{J}. Với gốc tại mặt bàn, nó giảm từ \qty{4.9}{J} xuống \qty{0}{J}. Độ biến thiên bằng $-\qty{4.9}{J}$ trong cả hai trường hợp.
:::

::: derivation der:u-spring (Thế năng của lò xo)
Một lò xo tuân theo $F_x = -kx$, trong đó $x$ là độ giãn so với chiều dài tự nhiên. Chọn điểm mốc tại $x = 0$. Khi đó
$$ U_s(x) = -\int_0^x (-kx')\,\mathrm{d}x' = \tfrac12 k x^2 . $$ {#eq:u-spring}
:::

::: lean der:u-spring
Lean kiểm tra @eq:u-spring với cùng định nghĩa của thế năng, $U(x) = -\int_0^x F(x')\,\mathrm{d}x'$, cho lực $F_x = -kx$.
:::

Lò xo có một gốc tự nhiên: chiều dài khi không bị biến dạng. Lò xo bị nén và lò xo bị giãn đều tích trữ năng lượng, nên $U_s$ như nhau với $+x$ và $-x$. @fig:spring-u cho thấy đường parabol và lực tại ba điểm.

::: figure fig:spring-u {fig=m1-06-spring-u width=0.9}
Thế năng $U_s = \tfrac12 kx^2$ của một lò xo. Các mũi tên chỉ lực $F_x = -kx$: lực hướng xuống theo sườn dốc của $U$, về phía $x = 0$, và lớn nhất ở nơi sườn dốc nhất.
:::

## Tìm lực từ thế năng

@eq:potential-energy cho phép tìm $U$ từ $\mathbf{F}$. Ta cũng có thể đi ngược lại và tìm $\mathbf{F}$ từ $U$. Dịch chuyển vật dọc theo trục $x$ một đoạn ngắn $\mathrm{d}x$. Công của lực là $F_x\,\mathrm{d}x$, và công này bằng $-\mathrm{d}U$. Vậy
$$ F_x = -\frac{\mathrm{d}U}{\mathrm{d}x} . $$ {#eq:force-from-u}
Lực bằng số đối của hệ số góc của đường cong thế năng, như @fig:u-from-f cho thấy. Ở nơi $U$ tăng về phía phải, lực hướng sang trái. Ở nơi $U$ nằm ngang, lực bằng không. Kiểm tra với lò xo: $-\mathrm{d}(\tfrac12kx^2)/\mathrm{d}x = -kx$. Với trọng lực: $-\mathrm{d}(mgy)/\mathrm{d}y = -mg$, một lực hướng xuống.

::: figure fig:u-from-f {fig=m1-06-u-from-f width=1}
(a) Một đường cong thế năng $U(x)$ với tiếp tuyến tại ba điểm. (b) Lực $F_x = -\mathrm{d}U/\mathrm{d}x$. Ở nơi $U$ tăng, $F_x$ âm; ở nơi $U$ có cực tiểu hay cực đại, $F_x$ bằng không.
:::

Trong không gian ba chiều, lập luận tương tự theo từng trục cho ba phương trình, $F_x = -\partial U/\partial x$, $F_y = -\partial U/\partial y$, $F_z = -\partial U/\partial z$. Gộp lại, ba phương trình này nói rằng lực bằng số đối của [gradient]{.idx} của $U$:
$$ \mathbf{F} = -\nabla U . $$ {#eq:force-gradient}
Gradient hướng theo chiều mà $U$ tăng nhanh nhất. Lực hướng theo chiều ngược lại, xuống theo sườn dốc nhất của ngọn đồi năng lượng.

Bây giờ ta có thể hoàn tất @ex:loop-test. Lực $\mathbf{F}_1 = c\,(y, x)$ bằng $-\nabla U$ với $U = -cxy$, vì $-\partial U/\partial x = cy$ và $-\partial U/\partial y = cx$. Một lực có thế năng thì có công bằng không trên mọi vòng kín, nên $\mathbf{F}_1$ là lực thế. Công dọc theo $y = x$ từ $(0,0)$ đến $(\qty{1}{m}, \qty{1}{m})$ là $U(0,0) - U(1,1) = \qty{1}{J}$, chính là đáp số của câu hỏi thứ ba trong mục “Bạn đã sẵn sàng chưa?”.

## Phép thử không cần vòng kín: rot (curl)

Bạn không thể kiểm tra lần lượt từng vòng kín, nhưng có thể kiểm tra trường lực tại từng điểm. Lấy một vòng kín hình vuông nhỏ có các cạnh $\mathrm{d}x$ và $\mathrm{d}y$ trong mặt phẳng. Đi quanh vòng đó ngược chiều kim đồng hồ và cộng công trên bốn cạnh. Cạnh dưới cho $F_x(x, y)\,\mathrm{d}x$, còn cạnh trên, đi theo chiều ngược lại, cho $-F_x(x, y + \mathrm{d}y)\,\mathrm{d}x$. Gộp lại, hai cạnh này cho $-(\partial F_x/\partial y)\,\mathrm{d}y\,\mathrm{d}x$. Tương tự, cạnh phải và cạnh trái cho $(\partial F_y/\partial x)\,\mathrm{d}x\,\mathrm{d}y$. Vậy công của $\mathbf{F}$ trên hình vuông là $\left(\partial F_y/\partial x - \partial F_x/\partial y\right)\mathrm{d}x\,\mathrm{d}y$. Tổ hợp này là thành phần $z$ của [rot]{.idx} của $\mathbf{F}$, kí hiệu $\nabla\times\mathbf{F}$. Với $\mathbf{F}_1$, nó bằng $c - c = 0$. Với $\mathbf{F}_2$, nó bằng $c - (-c) = 2c$. Nhân $2c$ với diện tích $\pi R^2$ của hình tròn, bạn được đúng $2\pi\,\mathrm{J}$ của @ex:loop-test. Định lí đứng sau điều này nằm trong math3:N2, Chương 15: trên một miền không có lỗ thủng, một lực có rot bằng không ở mọi nơi thì có thế năng, và do đó là lực thế. @fig:field-arrows-curl cho thấy hai trường lực. @exr:curl-free-potential yêu cầu bạn chứng minh định lí đó trong mặt phẳng.

::: figure fig:field-arrows-curl {fig=m1-06-field-arrows-curl width=1}
Hai trường lực trong mặt phẳng. (a) $\mathbf{F}_1 = c\,(y, x)$ có rot bằng không và là lực thế; các đường cong mảnh là các đường trên đó $U = -cxy$ không đổi, và các mũi tên cắt chúng theo góc vuông. (b) $\mathbf{F}_2 = c\,(-y, x)$ xoay quanh gốc tọa độ. Rot của nó bằng $2c$ ở mọi nơi, và công của nó trên đường tròn khác không.
:::

Thế năng thuộc về một [cặp vật]{.idx key="thế năng!của một cặp vật"}, không phải của một vật. Năng lượng $mgy$ là năng lượng của quả bóng và Trái Đất cùng nhau, được lưu giữ nhờ lực giữa chúng. Ta nói “thế năng của quả bóng” cho gọn. @sec:energy-of-systems sẽ trở lại vấn đề này.

::: check chk:conservative
1. Một lực thực hiện công $-\qty{3}{J}$ từ A đến B theo một đường đi và $-\qty{5}{J}$ theo một đường khác. Lực đó có phải là lực thế không?
2. Tìm lực ứng với $U(x) = 4x^3 - 2x$ (tính bằng jun, với $x$ tính bằng mét) tại $x = \qty{1}{m}$.
3. Một quả bóng \qty{0.20}{kg} ở cao \qty{3.0}{m} so với mặt sàn và \qty{2.2}{m} so với một mặt bàn. Tìm $U_g$ của quả bóng với mỗi cách chọn gốc, và độ biến thiên của $U_g$ khi nó rơi xuống bàn.
4. Lực $\mathbf{F} = (2x, 2y)\,\mathrm{N/m}$ có phải là lực thế không? Nếu có, hãy cho một biểu thức thế năng của nó.
:::

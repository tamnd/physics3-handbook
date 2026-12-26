---
title: Hạt phải ở đâu đó
source: content/Q2-quantum-mechanics/01-the-wave-function/03-wfn-normalization.md
source_hash: "93879d54"
translator: agent
reviewed_by: ""
---

Các mũi tên của @sec:wfn-two-slits không có độ dài xác định: ta lấy số đếm ở giữa màn làm đơn vị, và chỉ các tỉ số là có ý nghĩa. Xác suất thì đòi hỏi nhiều hơn. Nếu tìm ở khắp nơi, bạn sẽ thấy hạt, nên xác suất của mọi chỗ cộng lại bằng 1. Đòi hỏi này ấn định độ lớn của hàm sóng, và loại hẳn một số sóng.

## Một điều kiện

Cho khoảng trong @eq:wfn-interval lớn dần tới khi nó là cả đường thẳng. Xác suất tìm thấy hạt ở đâu đó trên đường thẳng bằng 1:
$$ \int_{-\infty}^{\infty} |\Psi(x,t)|^2\,\mathrm{d}x = 1 . $$ {#eq:wfn-norm}
Hàm sóng thoả mãn điều kiện này là hàm sóng đã chuẩn hoá. Q1 đã dùng điều kiện này cho hạt trong hộp ở Chương 13. Ở đây bạn học cách áp dụng nó cho một sóng bất kì.

Giả sử bạn biết hình dạng của một sóng nhưng chưa biết độ lớn của nó, chẳng hạn "một hình chuông, rộng chừng này". Gọi hàm cho hình dạng ấy là $f(x)$, và viết $\Psi = Nf$ với $N$ là một số. Phương trình Schrödinger không để ý đến $N$: nếu $f$ là nghiệm thì $Nf$ cũng là nghiệm. Khi đó điều kiện trở thành $|N|^2\int |f|^2\,\mathrm{d}x = 1$. Vậy có ba bước.

1. Bình phương môđun của hàm $f$.
2. Lấy tích phân trên mọi chỗ mà nó khác không.
3. Lấy 1 chia cho kết quả, rồi lấy căn bậc hai.

Viết gọn trong một dòng,
$$ N = \left(\int_{-\infty}^{\infty} |f(x)|^2\,\mathrm{d}x\right)^{-1/2} . $$ {#eq:wfn-constant}
Điều kiện này chỉ ấn định $|N|$. Bạn có thể nhân $N$ với $e^{i\beta}$ mà tích phân vẫn bằng 1. Theo @sec:wfn-two-slits, một pha chung cho cả sóng không có ảnh hưởng gì, nên ta chọn $N$ thực và dương.

## Ba hình dạng

@fig:wfn-states cho thấy ba hình dạng sẽ trở lại nhiều lần trong tập này. Trong mỗi hình, diện tích dưới $|\Psi|^2$ bằng 1.

::: figure fig:wfn-states {fig=q2-01-states width=1}
Ba trạng thái đã chuẩn hoá: (a) đều trên một hộp rộng $a$, (b) giảm về hai phía theo $e^{-|x|/b}$, (c) một hàm Gauss có bề rộng $s$. Các đường cong là mật độ $|\Psi|^2$. Mỗi đường có diện tích bằng 1. Phần tô màu chứa xác suất ghi trong đó.
:::

*Hộp đều.* Ngay sau một khe rộng $a = \qty{62}{nm}$, sóng gần như đều trên cả khe và bằng không ở ngoài khe. Hàm $f$ bằng 1 trên độ dài $a$. Tích phân của $|f|^2$ là $a$, nên $N = 1/\sqrt{a}$. Bằng số, $N = \qty{0.127}{nm^{-1/2}}$. Mật độ là $1/a = \qty{0.0161}{nm^-1}$: xác suất 1,6 phần trăm cho mỗi nanômét.

*Hàm mũ hai phía.* Cho $f = e^{-|x|/b}$, với $b$ là một độ dài. Đây là hình dạng của sóng khi một giếng thế hẹp và sâu giữ hạt, như bạn sẽ thấy ở chương sau. Bình phương của nó là $e^{-2|x|/b}$. Hai phía bằng nhau, nên
$$ \int_{-\infty}^{\infty} e^{-2|x|/b}\,\mathrm{d}x = 2\int_0^{\infty} e^{-2x/b}\,\mathrm{d}x = 2 \times \frac{b}{2} = b . $$
Vậy $N = 1/\sqrt{b}$. Hai đuôi kéo dài mãi, nhưng chứa rất ít. Xác suất để hạt ở cách tâm xa hơn $b$ là $e^{-2} = 0{,}135$.

*Hàm Gauss.* Cho $f = e^{-x^2/(4s^2)}$. Số 4 được đặt ở đó để mật độ là $e^{-x^2/(2s^2)}$, đường cong hình chuông có độ lệch chuẩn $s$. Tích phân của nó cần một mẹo, vì không có công thức đơn giản nào nhận hàm này làm đạo hàm.

::: derivation der:wfn-gaussian (Diện tích dưới một hình chuông)
Gọi diện tích đó là $G = \int_{-\infty}^{\infty} e^{-x^2/(2s^2)}\,\mathrm{d}x$. Mẹo là đi tính $G^2$. Viết thừa số thứ hai bằng chữ $y$, vì ta được tự do đặt tên cho biến dưới dấu tích phân:
$$ G^2 = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} e^{-(x^2 + y^2)/(2s^2)}\,\mathrm{d}x\,\mathrm{d}y . $$
Đây là một tích phân trên cả mặt phẳng, và hàm chỉ phụ thuộc vào khoảng cách $r$ tới gốc toạ độ, $r^2 = x^2 + y^2$. Vậy hãy cắt mặt phẳng thành các vành tròn thay vì các ô vuông. Vành bán kính $r$, bề rộng $\mathrm{d}r$ có diện tích $2\pi r\,\mathrm{d}r$. Khi đó
$$ G^2 = \int_0^{\infty} e^{-r^2/(2s^2)}\,2\pi r\,\mathrm{d}r = 2\pi\left[-s^2 e^{-r^2/(2s^2)}\right]_0^{\infty} = 2\pi s^2 . $$
Thừa số $r$ của vành tròn làm cho tích phân trở nên dễ. Để kiểm tra, hãy lấy đạo hàm của $-s^2e^{-r^2/(2s^2)}$: kết quả là $r\,e^{-r^2/(2s^2)}$. Vậy $G = \sqrt{2\pi}\,s$, và với $N = G^{-1/2}$, sóng đã chuẩn hoá là
$$ \Psi(x) = \frac{1}{(2\pi s^2)^{1/4}}\,e^{-x^2/(4s^2)} . $$ {#eq:wfn-gaussian}
:::

Với $s = \qty{0.1}{nm}$, cỡ của một nguyên tử, ta được $N = \qty{2.00}{nm^{-1/2}}$ và mật độ $\qty{3.99}{nm^-1}$ ở tâm. Giữa $-s$ và $s$ là xác suất 0,683, con số bạn đã biết từ độ tản mạn của các phép đo (math3:P1).

Bạn chỉ cần chuẩn hoá một lần. Nếu @eq:wfn-norm đúng ở một thời điểm thì nó đúng ở mọi thời điểm sau đó, dù sóng chuyển động và trải rộng ra. Phương trình Schrödinger bảo đảm điều này. Bạn sẽ thấy vì sao ở nửa sau của chương, khi ta theo dõi dòng chảy của xác suất.

## Một sóng không có hai đầu

Trong ví dụ của @sec:wfn-two-slits, mỗi electron có động lượng $p$. Ở Chương 13, Q1 đã cho sóng của một hạt có động lượng hoàn toàn xác định:
$$ \Psi(x,t) = A\,e^{i(kx - \omega t)} , \qquad p = \hbar k . $$ {#eq:wfn-plane}
Hãy thử chuẩn hoá nó. Môđun của $e^{i(kx - \omega t)}$ bằng 1, nên $|\Psi|^2 = |A|^2$ ở mọi nơi, từ đầu này đến đầu kia của thế giới. Tích phân trên cả đường thẳng là vô hạn, và không số $N$ nào cứu được điều đó.

Vậy không hạt nào có thể ở trạng thái này. Ta không mất gì cả: một sóng có đúng một bước sóng sẽ phải dài vô hạn, mà trong phòng thí nghiệm không có gì dài như thế. Một electron thật ở trong một đoàn sóng có đầu và có cuối. Vậy vì sao ta vẫn dùng @eq:wfn-plane? Vì nó mô tả tốt phần giữa của một đoàn sóng dài, @fig:wfn-plane-wave. Có ba cách dùng nó cho đúng.

::: figure fig:wfn-plane-wave {fig=q2-01-plane-wave width=0.8}
(a) Phần thực của một đoàn sóng có đầu và có cuối, cùng với đường bao $|\Psi|$ (đứt nét). Sóng này chuẩn hoá được. (b) Sóng phẳng trùng với phần giữa của đoàn sóng. Môđun của nó như nhau ở mọi nơi, và diện tích dưới bình phương môđun là vô hạn.
:::

Thứ nhất, coi nó là một đoàn sóng có độ dài hữu hạn. Nếu đoàn sóng dài $L$ và đều ở bên trong thì $|A|^2 = 1/L$, như với hộp đều. Những kết quả có ý nghĩa không được phụ thuộc vào $L$, và bạn kiểm tra điều này ở cuối bài tính.

Thứ hai, coi nó là một chùm. Chùm gồm nhiều hạt, hạt này nối theo hạt kia. Khi đó, ta cho $|A|^2$ là số hạt trên mỗi mét của chùm. Tích phân trên cả đường thẳng không cần bằng 1 nữa. Trong thời gian $\Delta t$, mọi hạt nằm trong đoạn dài $v\,\Delta t$ ở trước máy dò đều tới được máy. Vậy số hạt tới trong mỗi giây là
$$ R = |A|^2\,v . $$ {#eq:wfn-beam}

Thứ ba, dùng nó để lập tỉ số. Với hai khe, ta đã so sánh $P_{12}$ với $P_1$. Thừa số chung $|A|^2$ bị rút gọn, nên giá trị của nó không quan trọng.

::: example ex:wfn-beam (Một dụng cụ gần như trống rỗng)
Trong thí nghiệm với từng electron, tốc độ là $v = \qty{1.453e7}{m/s}$, và mỗi giây một electron tới máy dò. Trên mỗi mét của chùm có bao nhiêu electron?

Từ @eq:wfn-beam, $|A|^2 = R/v$. Với $R = \qty{1.0}{s^-1}$, ta được
$$ |A|^2 = \frac{R}{v} = \qty{6.88e-8}{m^-1} . $$
Khoảng cách trung bình giữa hai electron là $v/R$, tức 14 500 kilômét. Khoảng này lớn hơn đường kính Trái Đất, trong khi dụng cụ chỉ dài $\qty{1}{m}$. Mỗi electron đi qua hai khe mà không có electron nào khác ở gần.
:::

::: check chk:wfn-normalization
1. Mật độ của một trạng thái là đều từ $x = 0$ đến $x = \qty{4}{nm}$ và bằng không ở những chỗ khác. Tìm $N$ kèm đơn vị.
2. Hai sinh viên chuẩn hoá cùng một hàm $f$. Một người viết $N = \qty{2}{nm^{-1/2}}$, người kia viết $N = \qty{-2}{nm^{-1/2}}$. Ai đúng?
3. Hàm $f = 1$ với mọi $x$ có chuẩn hoá được không? Hàm $f = e^{x/b}$, tăng mãi về bên phải, thì sao?
:::

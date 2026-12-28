---
title: Phương trình không còn đơn vị
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/02-qho-equation.md
source_hash: "ce7be2bc"
translator: agent
reviewed_by: ""
---

Bây giờ dao động có hàm sóng của nó. Ta có thể giải phương trình cho cacbon monoxit, rồi giải lại cho phân tử tiếp theo, rồi cho một nguyên tử trong bẫy. Tốt hơn là giải một lần cho xong. Trong mục này các đơn vị biến mất, và chỉ còn một phương trình cho mọi lò xo. Trạng thái thấp nhất của nó là một món quà.

## Phương trình

Một hạt khối lượng $m$ gắn vào lò xo có tần số góc $\omega$. Với phân tử, hãy đọc $m$ là $\mu$. Với $k = m\omega^2$, phương trình Schrödinger không phụ thuộc thời gian (@eq:sst-tise) là
$$ -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + \tfrac12m\omega^2x^2\,\psi = E\,\psi . $$ {#eq:qho-tise}
Một hệ có phương trình này là một **dao động tử điều hoà lượng tử**. Ở đây không có vách. Thế năng tăng không giới hạn về cả hai phía, nên mọi trạng thái đều là trạng thái liên kết.

Phương trình chứa ba hằng số: $\hbar$, $m$ và $\omega$. Từ chúng chỉ ghép được một độ dài và một năng lượng. Độ dài ấy là
$$ x_0 = \sqrt{\frac{\hbar}{m\omega}} . $$ {#eq:qho-length}
Bạn có thể kiểm tra đơn vị. $\hbar$ có đơn vị $\unit{kg.m^2/s}$, chia cho một khối lượng và một tần số thì còn lại $\unit{m^2}$. Năng lượng ấy là $\hbar\omega$. Dù các mức có là gì, chúng phải bằng những số thuần tuý nhân với $\hbar\omega$, và các sóng phải rộng khoảng $x_0$.

| Dao động tử | Khối lượng | $\omega/2\pi$ | $\hbar\omega$ | $x_0$ |
| --- | --- | --- | --- | --- |
| liên kết của cacbon monoxit | $\qty{6.86}{u}$ | $\qty{65}{THz}$ | $\qty{0.269}{eV}$ | $\qty{4.8}{pm}$ |
| một electron trong một bẫy nhỏ ở tinh thể | $0{,}067\,m_\mathrm{e}$ | $\qty{0.73}{THz}$ | $\qty{3.0}{meV}$ | $\qty{19}{nm}$ |
| một ion canxi trong bẫy | $\qty{40.0}{u}$ | $\qty{1.0}{MHz}$ | $\qty{4.1}{neV}$ | $\qty{16}{nm}$ |
| một gam trên một lò xo mềm | $\qty{1.0}{g}$ | $\qty{1.0}{Hz}$ | $\qty{4.1e-15}{eV}$ | $\qty{1.3e-16}{m}$ |

: Bốn lò xo. Nhiệt của một căn phòng ứng với khoảng $\qty{0.026}{eV}$ cho mỗi kiểu chuyển động. {#tbl:qho-scales}

@tbl:qho-scales cho thấy khoảng ấy rộng đến đâu. Với phân tử, $\hbar\omega$ lớn gấp mười lần năng lượng nhiệt của căn phòng, nên các bậc lộ ra ngay cả trong khí ấm. Với một gam trên lò xo, độ dài $x_0$ còn nhỏ hơn một proton. Sẽ không ai nhìn thấy các bậc của nó.

## Bỏ các đơn vị đi

Hãy đo độ dài theo $x_0$ và đo năng lượng theo $\hbar\omega$. Ta viết $\xi$ (xi) cho độ dài và $\varepsilon$ (epsilon) cho năng lượng:
$$ \xi = \frac{x}{x_0} , \qquad \varepsilon = \frac{E}{\hbar\omega} . $$

::: derivation der:qho-units (Một phương trình cho mọi lò xo)
Đặt $x = x_0\xi$ vào @eq:qho-tise. Mỗi lần lấy đạo hàm theo $x$ cho một thừa số $1/x_0$. Trước đạo hàm bậc hai có $\hbar^2/(2mx_0^2)$, và với $x_0^2 = \hbar/(m\omega)$ thì nó bằng $\frac12\hbar\omega$. Trước $\xi^2\psi$ có $\frac12m\omega^2x_0^2$, và nó cũng bằng $\frac12\hbar\omega$. Vậy
$$ -\tfrac12\hbar\omega\,\frac{\mathrm{d}^2\psi}{\mathrm{d}\xi^2} + \tfrac12\hbar\omega\,\xi^2\,\psi = E\,\psi . $$
Chia cho $\frac12\hbar\omega$ rồi để đạo hàm bậc hai đứng riêng một vế.
:::

Trong kết quả không còn hằng số nào của tự nhiên:
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}\xi^2} = \bigl(\xi^2 - 2\varepsilon\bigr)\,\psi . $$ {#eq:qho-unitless}
Một phân tử và một ion trong bẫy có cùng các hàm sóng. Chỉ thang chia trên trục là khác.

## Nơi xa đòi hỏi điều gì

Hãy đi ra thật xa, nơi $\xi$ lớn. Ở đó $\xi^2$ lớn hơn $2\varepsilon$ nhiều, dù năng lượng là bao nhiêu. Vậy các đuôi tuân theo $\psi'' \approx \xi^2\psi$. Trong giếng hữu hạn, đuôi là $e^{-\kappa x}$ với $\kappa$ không đổi (@sec:sst-finite-well). Ở đây thế năng cứ lên cao mãi, nên đuôi phải giảm mỗi lúc một nhanh. Hãy thử $e^{-\xi^2/2}$:
$$ \frac{\mathrm{d}}{\mathrm{d}\xi}\,e^{-\xi^2/2} = -\xi\,e^{-\xi^2/2} , \qquad \frac{\mathrm{d}^2}{\mathrm{d}\xi^2}\,e^{-\xi^2/2} = \bigl(\xi^2 - 1\bigr)\,e^{-\xi^2/2} . $$ {#eq:qho-tail}
Khi $\xi$ lớn, số 1 không đáng kể, và đây đúng là cái đuôi ta cần. Hàm $e^{+\xi^2/2}$ cũng thoả mãn, với $\xi^2 + 1$. Nhưng nó lớn lên không giới hạn, và như thế hạt sẽ ở vô cực. Một trạng thái không được chứa chút nào của hàm này.

## Trạng thái thấp nhất không mất công

Bây giờ hãy nhìn lại @eq:qho-tail. Nó nói nhiều hơn điều ta hỏi. So nó với @eq:qho-unitless: nếu $2\varepsilon = 1$ thì hai phương trình trùng nhau ở mọi nơi, chứ không chỉ ở xa. Vậy $e^{-\xi^2/2}$ là một nghiệm chính xác. Nó không có nút, và theo quy tắc ở @sec:sst-shape, trạng thái không có nút là trạng thái thấp nhất. Năng lượng của nó là
$$ E_0 = \tfrac12\hbar\omega . $$ {#eq:qho-ground}
Hàm sóng là một hàm Gauss, @fig:qho-ground. So nó với @eq:wfn-gaussian, bạn có ngay độ tản mạn và hệ số chuẩn hoá:
$$ \psi_0(x) = \frac{1}{(\pi x_0^2)^{1/4}}\,e^{-x^2/(2x_0^2)} , \qquad \Delta x = \frac{x_0}{\sqrt2} . $$ {#eq:qho-psi0}

::: figure fig:qho-ground {fig=q2-04-ground width=0.9}
Trạng thái thấp nhất của mọi lò xo: hàm sóng $\sqrt{x_0}\,\psi_0$ (đường liền) và mật độ $x_0\psi_0^2$ (đường đứt nét). Tại $x = \pm x_0$ (đường chấm chấm), một quả bóng có năng lượng này sẽ quay lại, và cũng tại đó đường liền chuyển từ cong xuống sang cong lên.
:::

Đây là lời đáp cho một câu hỏi ở đầu chương. Ở trạng thái thấp nhất, hạt thường được tìm thấy nhất ở gần chính giữa. Với cacbon monoxit, $E_0 = \qty{0.135}{eV}$ và $\Delta x = \qty{3.4}{pm}$. Vậy độ dài liên kết có độ tản mạn 3 %, ngay cả khi phân tử đã cho đi hết phần năng lượng mà nó có thể cho.

## Vì sao nó không bao giờ nằm yên

Vì sao năng lượng thấp nhất không bằng không? Một quả bóng nằm yên ở đáy chẳng có chút năng lượng nào. Muốn thế, nó phải có một vị trí xác định và một động lượng xác định cùng một lúc, mà không sóng nào có cả hai. Ta có thể biến ý này thành một con số.

::: derivation der:qho-cheapest (Sự thoả hiệp rẻ nhất)
Lấy một trạng thái bất kì có vị trí trung bình bằng 0 và động lượng trung bình bằng 0. Gọi $s$ là độ tản mạn của vị trí. Thế năng trung bình là $\frac12m\omega^2\langle x^2\rangle = \frac12m\omega^2s^2$. Ở khoản này, sóng hẹp thì rẻ.

Theo hệ thức bất định, độ tản mạn của động lượng ít nhất là $\hbar/(2s)$. Vậy động năng trung bình $\langle p^2\rangle/2m$ ít nhất là $\hbar^2/(8ms^2)$. Ở khoản này, sóng rộng thì rẻ.

Gọi hai phần ấy là $a$ và $b$. Với hai số dương bất kì, $a + b \ge 2\sqrt{ab}$, vì $(\sqrt a - \sqrt b)^2$ không âm. Tích $ab$ bằng $\hbar^2\omega^2/16$, trong đó $s$ đã biến mất.
:::

Vậy với mọi trạng thái, dù có hình dạng thế nào,
$$ \langle E\rangle \ge \frac{\hbar^2}{8ms^2} + \tfrac12m\omega^2s^2 \ge \tfrac12\hbar\omega . $$ {#eq:qho-floor}
Hai phần bằng nhau khi $s = x_0/\sqrt2$, và hàm Gauss trong @eq:qho-psi0 có đúng độ tản mạn ấy. Nó là sự thoả hiệp tốt nhất có thể có, @fig:qho-costs. Bóp hẹp sóng lại thì chuyển động tốn thêm năng lượng. Trải rộng nó ra thì lò xo tốn thêm. Năng lượng thấp nhất này chính là năng lượng điểm không mà bạn đã gặp trong Q1.

::: figure fig:qho-costs {fig=q2-04-costs width=0.9}
Năng lượng của một sóng có bề rộng $s$ trên lò xo: phần ít nhất mà chuyển động phải tốn (đường đứt nét), phần của lò xo (đường chấm chấm) và tổng của chúng (đường liền). Dấu chấm là trạng thái thấp nhất.
:::

## Một liên kết khó phá vỡ hơn

Có nhìn thấy được năng lượng điểm không không? Ánh sáng chỉ cho thấy hiệu của các mức, mà trong một hiệu thì nó triệt tiêu. Nhưng hiđrô giúp được ta. Hai phân tử $\mathrm{H_2}$ và $\mathrm{D_2}$ có các electron như nhau và cùng một giếng. D là hiđrô nặng, có thêm một neutron trong hạt nhân. Khối lượng rút gọn của nó lớn gấp đôi, nên $\omega$ của nó nhỏ hơn khoảng $\sqrt2$ lần, và mức thấp nhất nằm sâu hơn trong giếng, @fig:qho-bonds.

::: figure fig:qho-bonds {fig=q2-04-bonds width=1}
Một giếng cho hai phân tử [@huber1979]. Đường cong là một mô hình có độ cứng và độ sâu đo được (@eq:qho-morse). (a) Các mũi tên chỉ năng lượng để phá vỡ phân tử, tính từ mức thấp nhất của nó: $\qty{4.48}{eV}$ với $\mathrm{H_2}$ và $\qty{4.56}{eV}$ với $\mathrm{D_2}$. (b) Đáy giếng với hai mức thấp nhất.
:::

Nếu các nguyên tử nằm yên được ở đáy, muốn phá vỡ hai phân tử sẽ cần cùng một năng lượng. Phép đo cho $\qty{4.478}{eV}$ với $\mathrm{H_2}$ và $\qty{4.556}{eV}$ với $\mathrm{D_2}$, chênh nhau $\qty{0.078}{eV}$ [@huber1979]. Bây giờ hãy tính. Các dao động nhỏ có $\hbar\omega = \qty{0.546}{eV}$ và $\qty{0.386}{eV}$. Một nửa hiệu của chúng là $\qty{0.080}{eV}$. Hai con số khớp nhau trong phạm vi 2 %, và phần còn lại vẫn là lỗi của parabol.

Hiđrô nặng nằm sâu hơn và giữ nhau chắc hơn. Các nhà hoá học tận dụng điều này. Một phản ứng phải cắt đứt liên kết với hiđrô thường chậm lại khi họ thay vào đó hiđrô nặng.

::: check chk:qho-equation
1. Bạn làm cho lò xo cứng gấp bốn lần và giữ nguyên khối lượng. Năng lượng điểm không và $x_0$ thay đổi thế nào?
2. Một electron trong bẫy ở trạng thái thấp nhất. Cách chính giữa $\qty{14}{nm}$, hàm sóng của nó giảm còn $1/e$ giá trị ở đỉnh. Tìm $x_0$ và $E_0$. Dùng $\hbar^2/m_\mathrm{e} = \qty{0.0762}{eV.nm^2}$.
3. "Ở độ không tuyệt đối, mọi chuyển động đều dừng lại." Hãy sửa câu này cho đúng với một phân tử cacbon monoxit.
:::

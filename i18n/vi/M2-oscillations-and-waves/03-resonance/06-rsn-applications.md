---
title: Cộng hưởng được dùng và cộng hưởng gây hỏng
source: content/M2-oscillations-and-waves/03-resonance/06-rsn-applications.md
source_hash: "714c780b"
translator: agent
reviewed_by: ""
---

Khi bắt đầu vắt, máy giặt thường rung mạnh trong vài giây rồi chạy êm ở tốc độ tối đa. Trên đường tăng tốc, nó đã đi qua một cộng hưởng. Nhiều cỗ máy có một dao động tử cưỡng bức bên trong: có máy dùng cộng hưởng, có máy phải tránh nó, và có máy phải chịu được nó. Trong mục này, ta áp dụng @eq:rsn-scaled và các hệ thức liên quan cho một máy đo địa chấn, một chiếc đồng hồ thạch anh, giá đỡ của một máy giặt và một tòa nhà cao tầng. Sau đó ta trở lại hai cây cầu của @sec:rsn-bridges với câu hỏi thứ tư vẫn còn để ngỏ: điều gì xảy ra nếu lực phụ thuộc vào chính chuyển động?

## Máy đo địa chấn

Một [máy đo địa chấn]{.idx} là một vật nặng trên một lò xo và một bộ giảm chấn trong một cái vỏ gắn chặt vào mặt đất, như trong @fig:rsn-seismometer (a). Khi mặt đất rung, $x_\mathrm{g} = X_\mathrm{g}\cos\omega t$, cái vỏ chuyển động theo, và vật nặng bị trễ lại. Gọi $z$ là vị trí của vật nặng so với vỏ. Lò xo và bộ giảm chấn chỉ tác dụng theo $z$, và vật nặng có gia tốc $\ddot{x}_\mathrm{g} + \ddot{z}$ trong không gian. Vì vậy định luật 2 Newton cho
$$ m\ddot{z} + b\dot{z} + kz = -m\ddot{x}_\mathrm{g} = m\omega^2X_\mathrm{g}\cos\omega t . $$
Đây là @eq:rsn-equation với biên độ lực $F_0 = m\omega^2X_\mathrm{g}$. Mặt đất rung tác dụng lên vật nặng như một lực cưỡng bức. Theo @eq:rsn-scaled, với $F_0/k = u^2X_\mathrm{g}$, chuyển động trong vỏ có biên độ
$$ \frac{Z}{X_\mathrm{g}} = \frac{u^2}{\sqrt{(1 - u^2)^2 + u^2/Q^2}} . $$ {#eq:rsn-seismometer}

Cùng một dụng cụ đo hai đại lượng khác nhau ở hai phía của cộng hưởng của nó, như @fig:rsn-seismometer (b) cho thấy. Xa phía trên cộng hưởng, $u \gg 1$, tỉ số tiến tới 1. Vật nặng đứng yên trong không gian trong khi vỏ chuyển động quanh nó, nên $z$ ghi lại độ dời của mặt đất. Xa phía dưới cộng hưởng, $u \ll 1$, tỉ số bằng $u^2$, và $Z = \omega^2X_\mathrm{g}/\omega_0^2$. Đó là gia tốc của mặt đất chia cho $\omega_0^2$, nên dụng cụ là một [gia tốc kế]{.idx}. Gần $u = 1$ số đọc phụ thuộc $Q$, và một đỉnh nhọn sẽ làm hỏng cả hai cách dùng. Vì vậy máy đo địa chấn thường được làm tắt dần tới $Q \approx 0{,}7$, gần tắt dần tới hạn. Với $Q = 0{,}71$, @eq:rsn-seismometer cho $0{,}243$ ở $u = 0{,}5$, so với $u^2 = 0{,}25$. Nó cho 0,972 ở $u = 2$ và 0,9995 ở $u = 5$, nên đáp ứng phẳng ở cả hai phía, sai lệch không quá 3 %.

::: figure fig:rsn-seismometer {fig=m2-03-seismometer width=1}
Một máy đo địa chấn. (a) Mô hình: một vật nặng $m$ trên một lò xo $k$ và một bộ giảm chấn $b$ trong một cái vỏ gắn vào mặt đất. Mặt đất dịch chuyển một đoạn $x_\mathrm{g}$, và $z$ là chuyển động của vật nặng so với vỏ. (b) $Z/X_\mathrm{g}$ theo @eq:rsn-seismometer trên các thang logarit, với $Q = 0{,}71$, 2 và 10. Phía dưới cộng hưởng các đường cong đi theo $u^2$ (nét đứt), và $z$ đo gia tốc của mặt đất. Phía trên cộng hưởng chúng tiến tới 1, và $z$ đo độ dời của nó.
:::

Một máy đo địa chấn chu kì dài cho các trận động đất ở xa có một lò xo mềm, sao cho $f_0$ nằm dưới các tần số của những sóng nó phải ghi. [Gia tốc kế trong một chiếc điện thoại]{.idx key="gia tốc kế!trong điện thoại"} làm việc ở phía bên kia của cộng hưởng. Vật nặng chuyển động của nó là một cái lược silic nhỏ xíu trên các lò xo silic, với $f_0$ cỡ vài kilôhéc. Dưới cộng hưởng, các lò xo uốn đi một đoạn $a/\omega_0^2$. Với $f_0 = \qty{2}{kHz}$, một gia tốc $\qty{1}{m/s^2}$ làm cái lược dịch đi $\qty{1}{m/s^2}/(2\pi\times\qty{2}{kHz})^2 = \qty{6.3}{nm}$, và $\const{g}$ làm nó dịch đi $\qty{62}{nm}$. Con chip đo các chuyển động nhỏ này qua sự thay đổi điện dung giữa cái lược và các bản cố định.

## Đồng hồ thạch anh

Âm thoa của @ex:rsn-quartz là một phần của một vòng lặp. Một mạch điện khuếch đại dòng điện từ âm thoa và lại dùng nó để kích thích âm thoa. Vòng lặp chạy ở tần số mà tại đó độ trễ của âm thoa có giá trị mà mạch cần, gần $\pi/2$. Gần cộng hưởng, với $u = 1 + \epsilon$ và $\epsilon$ nhỏ, @eq:rsn-lag cho $\tan\delta \approx -1/(2Q\epsilon)$, và do đó
$$ \delta \approx \frac{\pi}{2} + 2Q(u - 1) . $$ {#eq:rsn-quartz-phase}
Độ trễ quay một góc $\pi/2$, từ 45° tới 135°, qua dải rộng $1/Q$ quanh $u = 1$. Vì vậy một sai số nhỏ trong pha của mạch chỉ làm tần số dịch đi một chút. Với âm thoa trong vỏ kín của nó, có $Q = 2{,}7\times10^4$, một sai số pha $\qty{0.01}{rad}$ làm tần số dịch đi một phần $0{,}01/(2\times2{,}7\times10^4) = 1{,}85\times10^{-7}$. Đó là $\qty{0.0061}{Hz}$ của $\qty{32768}{Hz}$. Trong một tháng gồm $\qty{2.59e6}{s}$, đồng hồ chạy nhanh hay chậm $1{,}85\times10^{-7}\times\qty{2.59e6}{s} = \qty{0.48}{s}$. Trong không khí của phòng, với $Q = 7600$, cùng sai số đó sẽ gây ra $\qty{1.7}{s}$ mỗi tháng. $Q$ cao làm đồng hồ chạy đúng, vì khi đó các sai lệch của mạch hầu như không làm tần số thay đổi.

## Ngăn một rung động lan ra

Một cỗ máy rung, như một máy giặt, một cái quạt hay một máy bơm, đứng trên các [giá đỡ mềm]{.idx key="cách li rung động"} để sự rung của nó không truyền tới sàn. Mô hình hóa cỗ máy như một vật nặng $m$ trên một lò xo $k$ và một bộ giảm chấn $b$, chịu lực cưỡng bức của chính nó $F_0\cos\omega t$. Sàn chịu lực của lò xo và bộ giảm chấn, $kx + b\dot{x}$. Biên độ của lực này bằng $\sqrt{k^2 + b^2\omega^2}$ lần biên độ $A$ của cỗ máy, tức là $kA\sqrt{1 + u^2/Q^2}$. Với @eq:rsn-scaled cho $A$, phần của lực truyền tới sàn, gọi là [hệ số truyền]{.idx}, bằng
$$ T = \frac{\sqrt{1 + u^2/Q^2}}{\sqrt{(1 - u^2)^2 + u^2/Q^2}} . $$ {#eq:rsn-transmissibility}
Cùng tỉ số này cho chuyển động của một dụng cụ trên các giá đỡ mềm chia cho chuyển động của một sàn đang rung.

@fig:rsn-transmissibility cho thấy $T$ với bốn giá trị của $Q$. Mọi đường cong đều đi qua $T = 1$ ở $u = \sqrt2$, vì ở đó $(1 - u^2)^2 = 1$ và tử số và mẫu số của @eq:rsn-transmissibility bằng nhau. Dưới $\sqrt2$, giá đỡ truyền đi nhiều hơn lực mà cỗ máy tạo ra, tới $T \approx Q$ ở cộng hưởng. Trên $\sqrt2$, giá đỡ cách li, và $T$ giảm theo $1/u^2$ khi tắt dần yếu. Ở đó sự tắt dần có hại. Với $u \gg 1$, riêng bộ giảm chấn truyền đi lực $b\omega A$, lực này chỉ giảm theo $1/u$. Ở $u = 3$, @eq:rsn-transmissibility cho $T = 0{,}370$ với $Q = 1$ và 0,130 với $Q = 10$. Vì vậy người thiết kế đặt $f_0$ thấp hơn nhiều so với tần số chạy, bằng một lò xo mềm, và chỉ dùng lượng tắt dần mà cỗ máy cần để đi qua cộng hưởng khi nó khởi động.

::: figure fig:rsn-transmissibility {fig=m2-03-transmissibility width=1}
Hệ số truyền $T$ của một giá đỡ, @eq:rsn-transmissibility, trên thang logarit, theo $u = \omega/\omega_0$ với $Q = 1$, 2, 5 và 10. Mọi đường cong đi qua $T = 1$ ở $u = \sqrt2$. Phía trên điểm đó (vùng tô) giá đỡ cách li, và các đường cong có tắt dần nhiều hơn nằm cao hơn.
:::

::: example ex:rsn-washing-machine (Giá đỡ của một máy giặt)
Lồng giặt, thùng chứa và quần áo ướt của một máy giặt có khối lượng $m = \qty{80}{kg}$ trên các lò xo và bộ giảm chấn. Lồng giặt quay 1200 vòng mỗi phút, $\qty{20}{Hz}$. Người thiết kế muốn $f_0 = \qty{4}{Hz}$, nên $u = 5$. Tìm độ cứng, độ lún của các lò xo dưới trọng lượng, và phần của sự rung truyền tới sàn với $Q = 5$. Một cục vải ướt khối lượng $m_\mathrm{l} = \qty{0.5}{kg}$ nằm cách trục $\qty{0.25}{m}$. Sàn chịu một lực bằng bao nhiêu?

Độ cứng là $k = m(2\pi f_0)^2 = \qty{80}{kg}\times(2\pi\times\qty{4}{Hz})^2 = \qty{5.05e4}{N/m}$. Trọng lượng $m\const{g}$ làm các lò xo lún xuống $m\const{g}/k = \qty{1.55}{cm}$. Theo @eq:rsn-transmissibility với $u = 5$ và $Q = 5$,
$$ T = \frac{\sqrt{1 + 1}}{\sqrt{24^2 + 1}} = 0.0589 . $$
Khi không có tắt dần, $T$ sẽ là $1/(u^2 - 1) = 0{,}0417$, và với $Q = 1$ nó sẽ là 0,208. Cục vải quay trên một đường tròn bán kính $d = \qty{0.25}{m}$ và kéo lồng giặt bằng lực $m_\mathrm{l}d\omega^2 = \qty{0.5}{kg}\times\qty{0.25}{m}\times(2\pi\times\qty{20}{Hz})^2 = \qty{1970}{N}$. Lực đó bằng hai lần rưỡi trọng lượng của lồng giặt, $m\const{g} = \qty{785}{N}$. Sàn chỉ chịu $0{,}0589\times\qty{1970}{N} = \qty{116}{N}$. Bản thân lồng giặt dịch chuyển $\qty{1970}{N}/(\qty{5.05e4}{N/m}\times\sqrt{24^2 + 1}) = \qty{1.6}{mm}$. Khi tăng tới tốc độ tối đa, lồng giặt đi qua $\qty{4}{Hz}$. Ở đó lực của cục vải là $m_\mathrm{l}d\omega_0^2$, và biên độ ổn định sẽ là $Q\,m_\mathrm{l}d\omega_0^2/k = Q\,m_\mathrm{l}d/m = 5\times\qty{0.5}{kg}\times\qty{0.25}{m}/\qty{80}{kg} = \qty{7.8}{mm}$. Bộ giảm chấn có mặt ở đó để giữ cho dao động này nhỏ.
:::

## Bộ giảm chấn khối lượng điều hưởng

Một tòa nhà cao tầng hay một cầu đi bộ dài có một mode với $Q$ cao, và gió hay người đi bộ có thể kích thích nó gần cộng hưởng. Làm cứng công trình thì tốn kém. Một giải pháp rẻ hơn là một **bộ giảm chấn khối lượng điều hưởng**: một vật nặng nhỏ $m_\mathrm{d}$ trên một lò xo $k_\mathrm{d}$ và một bộ giảm chấn $b_\mathrm{d}$, gắn vào công trình ở chỗ mode của nó chuyển động nhiều nhất. Mô hình hóa công trình như một vật nặng $M$ trên một lò xo $K$ với một sự tắt dần yếu $b$, chịu lực cưỡng bức $F_0\cos\omega t$, như trong @fig:rsn-tmd (a). Gọi $x$ là vị trí của công trình và $y$ là vị trí của bộ giảm chấn khối lượng. Khi đó
$$ M\ddot{x} + b\dot{x} + Kx = F_0\cos\omega t + k_\mathrm{d}(y - x) + b_\mathrm{d}(\dot{y} - \dot{x}) , \qquad m_\mathrm{d}\ddot{y} = -k_\mathrm{d}(y - x) - b_\mathrm{d}(\dot{y} - \dot{x}) . $$ {#eq:rsn-tmd}
Đây là hai dao động tử liên kết, đề tài của Chương 4. Ở đây ta chỉ cần trạng thái ổn định của chúng ở tần số của lực cưỡng bức.

Trước hết xét một bộ giảm chấn khối lượng không có bộ giảm chấn nhớt, được điều hưởng theo công trình, $k_\mathrm{d}/m_\mathrm{d} = K/M = \omega_0^2$. Đặt $x = \mathrm{Re}(\tilde{x}e^{i\omega t})$ và $y = \mathrm{Re}(\tilde{y}e^{i\omega t})$. Phương trình thứ hai cho $\tilde{y} = \tilde{x}/(1 - u^2)$. Ở $u = 1$, điều này chỉ đúng được nếu $\tilde{x} = 0$. Công trình đứng yên, và bộ giảm chấn khối lượng dao động với $\tilde{y} = -F_0/k_\mathrm{d}$, nên lò xo của nó đẩy công trình bằng $-F_0\cos\omega t$ và triệt tiêu lực cưỡng bức. Xa $u = 1$, thay $\tilde{y}$ vào phương trình thứ nhất, với tỉ số khối lượng $r = m_\mathrm{d}/M$, sao cho $k_\mathrm{d} = rK$. Với $b = 0$, biên độ của công trình không có giới hạn ở chỗ $(1 - u^2)^2 = ru^2$, tức là ở
$$ u^2 = 1 + \frac{r}{2} \pm \sqrt{r + \frac{r^2}{4}} . $$ {#eq:rsn-tmd-split}
Một cộng hưởng đã tách thành hai, ở hai phía của $\omega_0$. Tích của chúng là $u_+^2u_-^2 = 1$.

@fig:rsn-tmd (b) cho thấy một công trình với $Q = 50$ và một bộ giảm chấn khối lượng có $r = 0{,}02$. Khi không có bộ giảm chấn khối lượng, đỉnh ở $u = 1$ bằng 50 lần $F_0/K$ (nét chấm). Bộ giảm chấn khối lượng không có bộ giảm chấn nhớt (nét đứt) làm công trình đứng yên ở $u = 1$. Nhưng theo @eq:rsn-tmd-split, nó đặt các đỉnh mới ở $u = 0{,}932$ và 1,073, cao 53,7 và 46,6, cao như trước. Một lực cưỡng bức lệch 7 % khỏi $\omega_0$ sẽ gặp một trong hai đỉnh. Vì vậy bộ giảm chấn khối lượng cần bộ giảm chấn nhớt của nó, thứ lấy năng lượng ra khỏi chuyển động ở gần cả hai đỉnh. [Den Hartog]{.idx key="Den Hartog, J. P."} đã tìm ra lựa chọn tốt nhất [@denhartog1956]. Điều hưởng bộ giảm chấn khối lượng thấp hơn một chút, tới $f_0/(1 + r)$, và cho nó tỉ số tắt dần $\sqrt{3r/8(1 + r)^3}$, theo nghĩa của Chương 2. Với $r = 0{,}02$, các giá trị này là $0{,}980\,f_0$ và 0,084. Khi đó hai đỉnh thấp và gần bằng nhau, 8,7 và 8,4 lần $F_0/K$ (nét liền). Một bộ giảm chấn khối lượng bằng 2 % khối lượng của công trình đã giảm chuyển động lớn nhất đi gần 6 lần. Cái giá phải trả là chuyển động của chính bộ giảm chấn khối lượng, khoảng 45 lần $F_0/K$ so với công trình, nên nó cần chỗ để dao động.

::: figure fig:rsn-tmd {fig=m2-03-tmd width=1}
Một bộ giảm chấn khối lượng điều hưởng. (a) Mô hình: công trình, một vật nặng $M$ trên một lò xo $K$ và một bộ giảm chấn $b$, chịu lực cưỡng bức $F_0\cos\omega t$, mang bộ giảm chấn khối lượng, một vật nặng $m_\mathrm{d}$ trên một lò xo $k_\mathrm{d}$ và một bộ giảm chấn $b_\mathrm{d}$. (b) Biên độ của công trình theo đơn vị $F_0/K$, với $Q = 50$ và $r = 0{,}02$. Các đường cong cho thấy trường hợp không có bộ giảm chấn khối lượng (nét chấm), một bộ giảm chấn khối lượng điều hưởng theo $\omega_0$ không có bộ giảm chấn nhớt (nét đứt), và bộ giảm chấn khối lượng của Den Hartog [@denhartog1956] (nét liền). Các đỉnh của nó là 8,7 và 8,4.
:::

Tòa tháp [Taipei 101]{.idx} ở Đài Loan, cao $\qty{508}{m}$, mang một bộ giảm chấn khối lượng điều hưởng nặng $\qty{660}{t}$, lớn nhất trong loại của nó [@chen2016]. Tòa tháp đung đưa ở mode thứ nhất với tần số khoảng $\qty{0.15}{Hz}$. Bộ giảm chấn khối lượng của một tòa nhà cao tầng thường là một vật nặng treo như một con lắc, và một con lắc có tần số đó có chiều dài $L = \const{g}/(2\pi f)^2 = \qty{11.0}{m}$, bằng chiều cao của ba hay bốn tầng. Trong cơn bão Soudelor ngày 8 tháng 8 năm 2015, tòa tháp và bộ giảm chấn khối lượng của nó đều đung đưa, và tầng 90 dịch chuyển tới $\qty{32.2}{cm}$ theo hướng đông tây và $\qty{44.5}{cm}$ theo hướng bắc nam [@chen2016].

## Trở lại cầu Thiên niên kỉ

Các kĩ sư trong @sec:rsn-bridges thấy rằng một người đi bộ trên một mặt cầu đang đung đưa không đẩy một cách ngẫu nhiên. Một người đi bộ cảm thấy mặt cầu dịch sang bên sẽ bước rộng chân ra để giữ thăng bằng. Khi đó lực đẩy ngang đi theo chuyển động của mặt cầu, và tính trung bình nó cùng pha với vận tốc của mặt cầu. [Dallard]{.idx key="Dallard, Pat"} và các cộng sự đã đo điều này trong các phép thử với đám đông trên cầu [@dallard2001]. Tính trung bình, mỗi người đi bộ đẩy bằng lực $b_\mathrm{w}v$, trong đó $v$ là vận tốc ngang của mặt cầu dưới chân người đó. Họ tìm được $b_\mathrm{w} \approx \qty{300}{N\,s/m}$ với sự đung đưa từ 0,5 tới $\qty{1.0}{Hz}$.

Một lực cùng pha với vận tốc là một lực cản mang dấu ngược. Nó đưa năng lượng vào chuyển động, còn bộ giảm chấn thì lấy năng lượng ra. Mặt cầu có một mode với khối lượng mode $M$ và hệ số tắt dần $\gamma$. Rải $N$ người đi bộ dọc một nhịp cầu mà mode của nó có dạng nửa hình sin. Một người đi bộ ở chỗ mode chuyển động bằng một phần $\phi$ chuyển động lớn nhất của nó sẽ cảm thấy vận tốc $\phi v$, và lại kích thích mode với trọng số $\phi$. Trên cả nhịp, giá trị trung bình của $\phi^2$ là $\tfrac12$. Vì vậy những người đi bộ thêm lực $\tfrac12Nb_\mathrm{w}v$ vào mode, và hệ số tắt dần của nó trở thành
$$ \gamma_\mathrm{eff} = \gamma - \frac{Nb_\mathrm{w}}{2M} . $$ {#eq:rsn-walkers-damping}
Khi $\gamma_\mathrm{eff}$ âm, mọi sự đung đưa nhỏ đều tự lớn lên, không cần một lực đẩy nào ở tần số của mode. Điều đó xảy ra khi số người vượt quá
$$ N_\mathrm{L} = \frac{2M\gamma}{b_\mathrm{w}} = \frac{8\pi f M}{b_\mathrm{w}}\,\frac{b}{b_\mathrm{c}} , $$ {#eq:rsn-walkers-limit}
trong đó $\gamma = 2\omega_0(b/b_\mathrm{c}) = 4\pi f(b/b_\mathrm{c})$. Đây là công thức của Dallard và các cộng sự cho số người đi bộ giới hạn [@dallard2001].

::: example ex:rsn-walkers (Bao nhiêu người đi bộ làm nhịp phía bắc đung đưa?)
Mode ngang thứ nhất của nhịp phía bắc, NL1, có $f = \qty{1.03}{Hz}$ và khối lượng mode $M = \qty{113}{t}$ theo phân tích của các kĩ sư. Tỉ số tắt dần của nó là $b/b_\mathrm{c} = 0{,}007$ [@dallard2001]. Với $b_\mathrm{w} = \qty{300}{N\,s/m}$, cần bao nhiêu người đi bộ để cầu bắt đầu đung đưa?

Hệ số tắt dần là $\gamma = 4\pi f(b/b_\mathrm{c}) = 4\pi\times\qty{1.03}{Hz}\times0{,}007 = \qty{0.0906}{1/s}$, tức là $Q = 71$. Theo @eq:rsn-walkers-limit,
$$ N_\mathrm{L} = \frac{2\times\qty{1.13e5}{kg}\times\qty{0.0906}{1/s}}{\qty{300}{N\,s/m}} = 68 . $$
Trong một phép thử trên nhịp này vào tháng 12 năm 2000, sự đung đưa đột ngột mạnh lên khi khoảng 165 người đi trên đó [@strogatz2005; @belykh2017]. Công thức cho ít người hơn phép thử, nên nếu sai thì nó sai về phía an toàn, như các kĩ sư mong muốn. Với 1,7 người mỗi mét vuông, việc đi bộ đã khó khăn, và trên nhịp phía bắc dài 81 m, rộng 4 m, đó là 550 người, gấp tám lần $N_\mathrm{L}$.
:::

@fig:rsn-millennium áp dụng @eq:rsn-walkers-damping cho ba mode ngang. Nó dùng các tần số và khối lượng mode mà các kĩ sư đã đo, từ bộ dữ liệu `millennium-bridge`, với $b/b_\mathrm{c} = 0{,}007$. Mode thứ nhất của nhịp giữa, CL1 ở $\qty{0.48}{Hz}$ với $M = \qty{128}{t}$, có giới hạn thấp nhất, $N_\mathrm{L} = 36$. Nhịp phía nam, SL1 ở $\qty{0.80}{Hz}$ với $M = \qty{160}{t}$, có $N_\mathrm{L} = 75$. Vào ngày khánh thành có hàng trăm người trên mỗi nhịp, nên mọi mode này đều không ổn định. Các kĩ sư không hạn chế người đi bộ. Họ tăng $\gamma$ bằng các bộ giảm chấn nhớt và các bộ giảm chấn khối lượng điều hưởng, tới hơn 20 % của tắt dần tới hạn [@dallard2001]. Họ thiết kế cho 2 người mỗi mét vuông. Trên nhịp giữa dài 144 m và rộng 4 m, đó là 1152 người, và theo @eq:rsn-walkers-limit, CL1 khi đó cần $b/b_\mathrm{c} = 1152\times\qty{300}{N\,s/m}/(8\pi\times\qty{0.48}{Hz}\times\qty{1.28e5}{kg}) = 0{,}22$. Các bộ giảm chấn được lắp trong nửa sau năm 2001 [@dallard2001].

::: figure fig:rsn-millennium {fig=m2-03-millennium width=1}
Một mô hình, không phải một bản ghi sự đung đưa. Tỉ số tắt dần $\gamma_\mathrm{eff}/2\omega_0$ của ba mode ngang của cầu Thiên niên kỉ, theo @eq:rsn-walkers-damping, theo số người đi bộ $N$ trên nhịp. Nó bắt đầu ở 0,7 % và giảm theo một đường thẳng. CL1, SL1 và NL1 cắt số không ở $N_\mathrm{L} = 36$, 75 và 68. Dưới số không (vùng tô), một sự đung đưa tự lớn lên. Đường nét đứt đánh dấu lúc bắt đầu đung đưa của nhịp phía bắc trong một phép thử với đám đông, ở khoảng 165 người đi bộ [@strogatz2005; @belykh2017].
:::

Vì sao lực đẩy lại đi theo vận tốc của mặt cầu? [Strogatz]{.idx key="Strogatz, Steven H."} và các cộng sự đã đưa ra một câu trả lời [@strogatz2005]. Mỗi người đi bộ có một nhịp bước riêng, hơi nhanh hơn hay chậm hơn mặt cầu một chút. Một mặt cầu đang đung đưa kéo bước chân của mỗi người về phía pha của mặt cầu, kéo càng mạnh khi sự đung đưa càng lớn. Một đám đông nhỏ trên một mặt cầu đứng yên đi lệch nhịp nhau, và các lực đẩy của họ triệt tiêu nhau, như trong @fig:rsn-walkers (a). Khi đám đông vượt một số người tới hạn, sự đung đưa nhỏ mà đám đông tạo ra kéo một số người vào nhịp. Lực đẩy của họ làm sự đung đưa lớn hơn, và điều này lại kéo thêm người vào nhịp. Khi đó sự đung đưa và sự khóa nhịp xuất hiện đột ngột và cùng lúc, như trong @fig:rsn-walkers (b). [Belykh]{.idx key="Belykh, Igor"} và các cộng sự lập luận rằng sự đung đưa có thể bắt đầu trước khi những người đi bộ khóa nhịp [@belykh2017]. Một người đi bộ chỉ bước rộng chân để giữ thăng bằng đã đẩy cùng pha với vận tốc rồi, dù lệch nhịp với những người khác. Câu hỏi này vẫn còn đang được tranh luận. Cả hai mô hình cho cùng một bài học: một lực phụ thuộc vào chuyển động có thể thay đổi sự tắt dần, và nó có thể làm sự tắt dần trở nên âm.

::: figure fig:rsn-walkers {fig=m2-03-walkers width=1 interactive=rsn-walkers}
Pha của các lực đẩy ngang của 40 người đi bộ, vẽ như các chấm trên một đường tròn, theo mô hình của Strogatz và các cộng sự [@strogatz2005]. Mũi tên là trung bình của các vectơ đơn vị hướng tới các chấm. Độ dài $R$ của nó bằng 1 khi mọi người đẩy cùng nhịp. (a) Một đám đông nhỏ trên một mặt cầu đứng yên đi lệch nhịp: $R = 0{,}21$. (b) Một đám đông lớn trên một mặt cầu đang đung đưa: phần lớn người đi bộ bị kéo về gần pha của mặt cầu, và $R = 0{,}79$. Các con số chỉ để minh họa ý tưởng.
:::

## Trở lại cầu Tacoma Narrows

Gió trên cầu Tacoma Narrows không dao động ở tần số của chuyển động xoắn. Như @sec:rsn-bridges đã cho thấy, các xoáy tách ra khỏi mặt cầu ở khoảng $\qty{1}{Hz}$, gấp năm lần chuyển động xoắn ở $\qty{0.20}{Hz}$ [@billah1991]. Nguyên nhân lại là một lực phụ thuộc vào chuyển động. Khi mặt cầu xoắn, nó gặp gió dưới một góc thay đổi. Lực của gió lên mặt cầu bị xoắn trễ sau chuyển động xoắn, và một phần của nó cùng pha với vận tốc xoắn. Giống như những người đi bộ, gió thêm vào một [sự tắt dần âm]{.idx key="tắt dần âm"}, và gió càng nhanh thì nó thêm càng nhiều. Các kĩ sư gọi hiện tượng này là [sự rung lắc khí đàn hồi]{.idx key="rung lắc khí đàn hồi"} (flutter). Trong gió khoảng $\qty{70}{km/h}$ ngày 7 tháng 11 năm 1940, sự tắt dần tổng của mode xoắn trở nên âm. Từ đó trở đi, mỗi chu kì xoắn lấy từ gió đều nhiều năng lượng hơn lượng mà mặt cầu có thể mất đi, và chuyển động xoắn lớn dần cho đến khi mặt cầu gãy [@billah1991]. @fig:rsn-tacoma-modes cho thấy hai chuyển động của buổi sáng hôm đó.

::: figure fig:rsn-tacoma-modes {fig=m2-03-tacoma-modes width=1}
Hai chuyển động của nhịp chính cầu Tacoma Narrows ngày 7 tháng 11 năm 1940, nhìn từ bên cạnh giữa hai tháp, không theo tỉ lệ [@fuller2000]. Trên: lên xuống thành chín đoạn ở $\qty{0.60}{Hz}$, vào buổi sáng. Dưới: chuyển động xoắn sau 10 giờ, thành hai đoạn với một nút ở giữa nhịp, ở $\qty{0.20}{Hz}$. Mép gần (nét liền) đi lên ở chỗ mép xa (nét đứt) đi xuống.
:::

Trường hợp Tacoma không phải là cộng hưởng theo nghĩa của @sec:rsn-response, trong đó lực dao động ở một tần số của riêng nó. Trong sự rung lắc khí đàn hồi, gió ổn định cung cấp năng lượng, và cây cầu quyết định tần số. Một cây vĩ trên dây đàn violin và một ngón tay ướt trên miệng một chiếc li hoạt động theo cùng cách. Từ đó, các kĩ sư thử mô hình mặt cầu của mỗi cây cầu dài trong [ống khí động]{.idx}, sao cho tốc độ gió gây rung lắc khí đàn hồi nằm cao hơn rất nhiều so với mọi cơn gió ở nơi xây cầu.

## Bộ dò đài

E1, Chương 11, kích thích một cuộn dây, một tụ điện và một điện trở mắc nối tiếp bằng một điện áp xoay chiều. Phương trình của nó là @eq:rsn-equation, với điện tích thay cho vị trí. Một [bộ dò đài]{.idx} là một mạch như vậy, đặt ở tần số của một đài phát. Một đài ở $\qty{1}{MHz}$ với một bộ dò đài có $Q = 100$ cho độ rộng $\Delta f = f_0/Q = \qty{10}{kHz}$ theo @eq:rsn-q-width. Nó cho một đài đi qua và loại bỏ các đài cách đó $\qty{10}{kHz}$ hay xa hơn. Theo @eq:rsn-width-time, bộ dò đài khi đó cần khoảng $1/\Delta f = \qty{0.1}{ms}$ để đáp ứng, đủ nhanh cho tiếng nói và âm nhạc.

::: check chk:rsn-applications
1. Một máy đo địa chấn có $f_0 = \qty{1.0}{Hz}$ và $Q = 0{,}71$. Nó ghi lại độ dời hay gia tốc của một chuyển động của mặt đất ở $\qty{5}{Hz}$?
2. Một máy bơm chạy ở $\qty{25}{Hz}$ trên các giá đỡ có $f_0 = \qty{20}{Hz}$. Các giá đỡ có giúp ích không?
3. Một bộ giảm chấn khối lượng điều hưởng không có bộ giảm chấn nhớt giữ một công trình đứng yên ở $\omega_0$. Vì sao như vậy là chưa đủ?
:::

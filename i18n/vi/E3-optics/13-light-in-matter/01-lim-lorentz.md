---
title: Electron gắn với lò xo
source: content/E3-optics/13-light-in-matter/01-lim-lorentz.md
source_hash: "12c2ae4e"
translator: agent
reviewed_by: ""
---

Ánh sáng là một trường dao động qua lại cỡ $10^{15}$ lần trong một giây. Trong thủy tinh, trường ấy gặp các electron, mỗi electron liên kết với nguyên tử của nó. Một electron liên kết làm gì trong trường như vậy, và chuyển động của nó làm sóng thay đổi ra sao? Mục này dựng một mô hình của electron, tìm vectơ phân cực của thủy tinh, rồi từ đó tìm chiết suất $n(\omega)$.

## Mô hình

Một electron trong nguyên tử nằm ở chỗ mà lực hút của hạt nhân và lực đẩy của các electron khác cân bằng nhau. Dời nó đi một chút, một lực sẽ kéo nó trở lại. Với độ dời nhỏ, mọi lực biến thiên trơn đều tăng tỉ lệ với độ dời, giống như lực đàn hồi của lò xo. Vì vậy electron liên kết giống như một vật nhỏ gắn vào lò xo.

::: model mod:lim-lorentz (Electron gắn với lò xo)
Một vật chứa $N_\mathrm{e}$ electron trên một đơn vị thể tích mà ánh sáng có thể làm dịch chuyển (@fig:lim-spring (a)). Mỗi electron có khối lượng $m_\mathrm{e}$ và điện tích $-e$. Các giả thiết là:

- một lực $-k_\mathrm{s}x$ kéo mỗi electron về vị trí của nó, với $x$ là độ dời và $k_\mathrm{s}$ là độ cứng của lò xo;
- một lực $-m_\mathrm{e}\gamma\dot{x}$ làm tắt dần chuyển động, với $\gamma$ là hệ số tắt dần;
- trường cưỡng bức electron là trường $E$ của sóng trong vật, còn trường của các nguyên tử lân cận bị bỏ qua;
- bước sóng lớn hơn nhiều so với nguyên tử, nên trường như nhau trên khắp nguyên tử;
- hạt nhân quá nặng để theo kịp trường, và lực từ lên electron chuyển động chậm được bỏ qua.
:::

Đây là mô hình dao động tử Lorentz, mang tên H. A. Lorentz, người đã xây dựng quang học của vật chất trên mô hình này [@lorentz1909]. Khi không có trường, electron sẽ dao động với tần số góc riêng
$$ \omega_0 = \sqrt{\frac{k_\mathrm{s}}{m_\mathrm{e}}} . $$ {#eq:lim-omega0}
Sự tắt dần lấy năng lượng ra khỏi dao động. Trong nguyên tử thật, electron dao động thì bức xạ, và trong vật đặc nó còn truyền năng lượng cho dao động của các nguyên tử.

::: figure fig:lim-spring {fig=e3-13-spring width=1}
(a) Mô hình Lorentz. Một electron điện tích $-e$ được một lò xo độ cứng $k_\mathrm{s}$ giữ gần vị trí của nó, và trường $E$ của ánh sáng đẩy nó dọc theo $x$. Hạt nhân đứng yên. (b) Nguyên tử Thomson: một quả cầu điện tích dương $+e$ phân bố đều, bán kính $a$, với một electron ở tâm. Khi bị dời đi một đoạn $x$, electron chỉ chịu tác dụng của điện tích bên trong mặt cầu nét đứt bán kính $x$, và điện tích đó kéo nó trở lại.
:::

Giả sử ánh sáng có trường $E = E_0\cos\omega t$ dọc theo $x$ tại chỗ electron. Trường đẩy electron bằng lực $-eE$. Định luật II Newton cho
$$ m_\mathrm{e}\ddot{x} = -k_\mathrm{s}x - m_\mathrm{e}\gamma\dot{x} - eE_0\cos\omega t . $$
Chia cho $m_\mathrm{e}$ và dùng @eq:lim-omega0:
$$ \ddot{x} + \gamma\dot{x} + \omega_0^2x = -\frac{e}{m_\mathrm{e}}E_0\cos\omega t . $$ {#eq:lim-motion}
Đây là dao động tử cưỡng bức của M2 (@eq:rsn-standard), với biên độ lực $F_0 = -eE_0$.

## Dao động ổn định

Sau vài lần thời gian tắt dần, lúc khởi đầu bị quên đi, và electron dao động với tần số của ánh sáng. M2 đã tìm dao động ổn định này bằng số phức (@sec:rsn-driven). Viết trường dưới dạng phần thực của $\tilde{E}\,\mathrm{e}^{\mathrm{i}\omega t}$, và độ dời dưới dạng phần thực của $\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$. Các biên độ phức $\tilde{E}$ và $\tilde{x}$ mang cả độ lớn lẫn pha của mỗi dao động.

::: derivation der:lim-steady (Dao động ổn định của một electron liên kết)
Mỗi lần lấy đạo hàm theo thời gian, $\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$ được nhân thêm $\mathrm{i}\omega$. Vậy $\dot{x}$ trở thành $\mathrm{i}\omega\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$, và $\ddot{x}$ trở thành $-\omega^2\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t}$. Thay các biểu thức này vào @eq:lim-motion, với $\tilde{E}\,\mathrm{e}^{\mathrm{i}\omega t}$ ở vế phải:
$$ \left(\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega\right)\tilde{x}\,\mathrm{e}^{\mathrm{i}\omega t} = -\frac{e}{m_\mathrm{e}}\tilde{E}\,\mathrm{e}^{\mathrm{i}\omega t} . $$
Thừa số $\mathrm{e}^{\mathrm{i}\omega t}$ không bao giờ bằng không, nên ta giản ước nó. Chia cho biểu thức trong ngoặc:
$$ \tilde{x} = -\frac{e}{m_\mathrm{e}}\,\frac{\tilde{E}}{\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega} . $$ {#eq:lim-steady}
:::

Đây là @eq:rsn-complex-amplitude với $F_0 = -e\tilde{E}$. @fig:lim-response vẽ độ lớn và pha của nó. Có ba khoảng tần số cần xét.

Khi tần số thấp hơn nhiều so với tần số cộng hưởng, $\omega \ll \omega_0$, biểu thức trong ngoặc gần bằng $\omega_0^2$. Khi đó $\tilde{x} \approx -e\tilde{E}/k_\mathrm{s}$, đúng bằng độ giãn của lò xo dưới một lực không đổi. Electron theo kịp trường ngay tức thì, và chuyển động theo chiều lực đẩy nó.

Gần cộng hưởng, $\omega \approx \omega_0$, biểu thức trong ngoặc chỉ còn $\mathrm{i}\gamma\omega$. Dao động có biên độ lớn và trễ một phần tư chu kì so với lực. M2 đã chỉ ra rằng khi đó dao động tử nhận công suất lớn nhất từ lực cưỡng bức (@sec:rsn-power).

Khi tần số cao hơn nhiều so với tần số cộng hưởng, $\omega \gg \omega_0$, biểu thức trong ngoặc gần bằng $-\omega^2$. Khi đó $\tilde{x} \approx e\tilde{E}/(m_\mathrm{e}\omega^2)$. Lò xo không còn tác dụng, và electron chuyển động như một điện tích tự do. Nó trễ nửa chu kì so với lực, nên chuyển động ngược chiều lực đẩy.

::: figure fig:lim-response {fig=e3-13-response width=1}
Dao động ổn định theo @eq:lim-steady với $\gamma = 0{,}1\,\omega_0$. (a) Biên độ, tính theo đơn vị độ giãn tĩnh $eE_0/k_\mathrm{s}$. (b) Độ trễ pha của chuyển động so với lực $-eE$. Dải màu đánh dấu ánh sáng nhìn thấy từ \qty{700}{nm} đến \qty{400}{nm} khi cộng hưởng ở \qty{97.5}{nm}, như đã tìm cho thủy tinh N-BK7 trong @ex:lim-bk7-resonance. Ở đó biên độ chỉ lớn hơn độ giãn tĩnh từ 2 đến 6 phần trăm, và dao động đồng bộ với lực.
:::

## Lò xo cứng đến đâu?

Tần số $\omega_0$ của một electron trong nguyên tử bằng bao nhiêu? J. J. Thomson hình dung nguyên tử như một quả cầu điện tích dương có các electron nằm bên trong [@thomson1904]. Mẫu nguyên tử của ông sai, nhưng nó cho đúng cỡ độ cứng của lò xo.

::: estimate est:lim-spring (Lò xo của nguyên tử Thomson)
Xét một electron bên trong một quả cầu điện tích $+e$ phân bố đều, bán kính $a$ (@fig:lim-spring (b)). Dời electron một đoạn $x < a$ khỏi tâm. Theo định luật Gauss, chỉ phần điện tích bên trong bán kính $x$ tác dụng lên nó, và phần điện tích đó bằng $e\,x^3/a^3$. Trường tại chỗ electron là trường của một điện tích điểm $ex^3/a^3$ ở khoảng cách $x$, tức là $ex/(4\pi\varepsilon_0a^3)$. Lực lên electron bằng $-e$ nhân với trường này, nên lực tỉ lệ với $x$, với độ cứng
$$ k_\mathrm{s} = \frac{e^2}{4\pi\varepsilon_0a^3} . $$ {#eq:lim-thomson-spring}
Với nguyên tử bán kính $a = \qty{1e-10}{m}$, ta có $k_\mathrm{s} = e^2/(4\pi\varepsilon_0a^3) = \qty{230}{N/m}$. Tần số riêng là $\omega_0 = \sqrt{k_\mathrm{s}/m_\mathrm{e}} = \qty{1.6e16}{rad/s}$. Bước sóng tương ứng là $\lambda_0 = 2\pi c/\omega_0 = \qty{120}{nm}$, nằm trong vùng tử ngoại.
:::

Như vậy lò xo của các electron trong nguyên tử dao động trong vùng tử ngoại, ở tần số gấp vài lần tần số của ánh sáng nhìn thấy. Cộng hưởng nằm trên mọi tần số nhìn thấy, và vì thế thủy tinh trong suốt. Ánh sáng nhìn thấy cưỡng bức các electron ở dưới tần số cộng hưởng của chúng, nơi chúng theo kịp trường.

## Từ dao động đến chiết suất

Mỗi electron bị dời đi cùng với hạt nhân của nó tạo thành một lưỡng cực. Hạt nhân đứng yên tại chỗ, còn electron điện tích $-e$ bị dời một đoạn $x$, nên mômen lưỡng cực bằng $-ex$. Với $N_\mathrm{e}$ electron như vậy trên một đơn vị thể tích, vectơ phân cực, tức mômen lưỡng cực trên một đơn vị thể tích, là
$$ \tilde{P} = -N_\mathrm{e}e\tilde{x} = \frac{N_\mathrm{e}e^2}{m_\mathrm{e}}\,\frac{\tilde{E}}{\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega} . $$
E1 đã viết vectơ phân cực của điện môi là $P = \varepsilon_0\chi E$ (@eq:cap-chi). So sánh hai biểu thức, ta được độ cảm điện của các electron
$$ \chi(\omega) = \frac{\omega_\mathrm{p}^2}{\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega} , \qquad \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}} . $$ {#eq:lim-chi}
Hằng số $\omega_\mathrm{p}$ có đơn vị của tần số góc, như bạn có thể kiểm tra từ đơn vị của $N_\mathrm{e}$, $e$, $\varepsilon_0$ và $m_\mathrm{e}$. Nó tăng theo số electron, và nó cho biết vật đáp ứng trường mạnh đến đâu. Một mục sau, về kim loại, sẽ đặt tên cho nó là tần số plasma.

Bây giờ độ cảm điện là một hàm của tần số, và nói chung là một số phức. Pha của nó cho biết vectơ phân cực trễ so với trường bao nhiêu. @sec:lim-resonance xét trường hợp phức gần cộng hưởng. Ở đây ta xét các tần số cách xa cộng hưởng, nơi $\gamma\omega$ nhỏ so với $|\omega_0^2 - \omega^2|$. Khi đó $\chi$ là số thực.

Chương 1 đã tìm ra $n = \sqrt{\kappa}$, với $\kappa = 1 + \chi$ là hằng số điện môi (@eq:lit-maxwell-index). Chương này viết đầy đủ $1 + \chi$, vì mục sau cần dùng chữ $\kappa$ cho một đại lượng khác. Chiết suất của các electron gắn với lò xo khi đó được cho bởi
$$ n^2 = 1 + \frac{\omega_\mathrm{p}^2}{\omega_0^2 - \omega^2} . $$ {#eq:lim-index}
Đây là câu trả lời cho câu hỏi của Chương 1. Chiết suất phụ thuộc vào tần số, vì dao động của các electron phụ thuộc vào tần số.

::: derivation der:lim-index-grows (Dưới tần số cộng hưởng, chiết suất tăng theo tần số)
Xét $0 \le \omega < \omega_0$. Mẫu số $\omega_0^2 - \omega^2$ dương, nên phân thức trong @eq:lim-index dương. Do đó $n^2 > 1$, và $n > 1$. Lấy đạo hàm @eq:lim-index theo $\omega$:
$$ \frac{\mathrm{d}(n^2)}{\mathrm{d}\omega} = \frac{2\omega\,\omega_\mathrm{p}^2}{\left(\omega_0^2 - \omega^2\right)^2} . $$
Với $\omega > 0$, vế phải dương. Vậy $n^2$, và cùng với nó là $n$, tăng theo $\omega$ suốt cho tới cộng hưởng.
:::

Ánh sáng lam có tần số cao hơn ánh sáng đỏ. Vì vậy dưới tần số cộng hưởng, chiết suất đối với ánh sáng lam lớn hơn, và lăng kính làm lệch ánh sáng lam nhiều hơn. Đó là thứ tự các màu trong @fig:lim-opening (a). Chiết suất tăng nhanh hơn khi gần cộng hưởng, vì mẫu số của đạo hàm tiến tới không ở đó. Đó là lí do đường cong của @fig:lim-opening (b) đi lên nhanh hơn khi tiến về vùng tử ngoại.

@fig:lim-n-squared vẽ @eq:lim-index trên một khoảng tần số rộng. Đồ thị có ba phần. Dưới $\omega_0$, chiết suất lớn hơn 1 và tăng dần. Giữa $\omega_0$ và $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$, giá trị của $n^2$ âm. Ở đó không có chiết suất thực nào, và không sóng nào truyền được vào trong vật. Ánh sáng bị phản xạ, như @sec:lim-resonance sẽ chỉ ra. Trên $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$, chiết suất lại là số thực, nhưng nhỏ hơn 1. Đó là trường hợp của tia X trong thủy tinh. Khi đó pha của sóng chuyển động nhanh hơn $c$. Không tín hiệu nào làm được như vậy, như mục sau về chiết suất nhóm sẽ chỉ ra.

::: figure fig:lim-n-squared {fig=e3-13-n-squared width=1}
Bình phương chiết suất theo @eq:lim-index, khi không có tắt dần và với $\omega_\mathrm{p} = \omega_0$. Dưới $\omega_0$, $n^2 > 1$ và tăng dần về phía cộng hưởng. Từ $\omega_0$ đến $\sqrt{2}\,\omega_0$, $n^2 < 0$: không sóng nào truyền được vào trong vật, và ánh sáng bị phản xạ (dải xám). Trên $\sqrt{2}\,\omega_0$, $0 < n^2 < 1$, nên $n < 1$. Ở tần số cao, $n^2$ tiến tới 1, và vật giống như chân không.
:::

## Vì sao sóng đi chậm hơn

Chiết suất lớn hơn 1 có nghĩa là sóng đi chậm hơn trong thủy tinh. Nhưng giữa các nguyên tử chỉ có chân không, và mọi trường đều truyền với tốc độ $c$. Vậy làm sao sóng lại chậm hơn? Feynman trả lời bằng trường của một lớp vật chất mỏng [@feynman1963, Chương 30 và 31].

::: derivation der:lim-sheet (Độ trễ do một lớp mỏng)
Một sóng $\tilde{E}_0\,\mathrm{e}^{\mathrm{i}\omega(t - z/c)}$ chiếu tới một lớp mỏng bằng vật chất loãng, dày $\Delta z$, đặt ở $z = 0$ (@fig:lim-sheet (a)). Trong vật loãng, trường tại chỗ các electron gần bằng trường của sóng, nên $\tilde{P} = \varepsilon_0\chi\tilde{E}_0$. Các điện tích chuyển động tạo ra mật độ dòng $\mathrm{d}P/\mathrm{d}t$. Lớp mỏng mang dòng điện $K$ trên một đơn vị bề rộng, với
$$ \tilde{K} = \Delta z\,\mathrm{i}\omega\tilde{P} = \mathrm{i}\omega\varepsilon_0\chi\Delta z\,\tilde{E}_0 . $$
Theo định luật Ampère, từ trường thay đổi một lượng $\mu_0K$ khi đi qua một lớp dòng điện, nên mỗi phía có một sóng với $B = \mu_0K/2$. Trong sóng phẳng $E = cB$, nên mỗi sóng có $E = \mu_0cK/2 = K/(2\varepsilon_0c)$. Cả hai sóng đều mang năng lượng ra xa lớp mỏng, vì thế trường của chúng hướng ngược chiều dòng điện. Lớp mỏng thêm vào sóng ở phía sau nó trường
$$ \tilde{E}_\mathrm{s} = -\frac{\tilde{K}}{2\varepsilon_0c} = -\mathrm{i}\,\frac{\omega\chi\Delta z}{2c}\,\tilde{E}_0 . $$
Trường tổng ở phía sau lớp mỏng là
$$ \tilde{E}_0 + \tilde{E}_\mathrm{s} = \tilde{E}_0\left(1 - \mathrm{i}\,\frac{\omega\chi\Delta z}{2c}\right) \approx \tilde{E}_0\,\mathrm{e}^{-\mathrm{i}\omega\chi\Delta z/(2c)} , $$
vì $\mathrm{e}^{-\mathrm{i}u} \approx 1 - \mathrm{i}u$ khi $u$ nhỏ. Thừa số $\mathrm{e}^{-\mathrm{i}\omega\tau}$ làm sóng $\mathrm{e}^{\mathrm{i}\omega t}$ trễ một khoảng thời gian $\tau$. Vậy lớp mỏng làm sóng trễ $\tau = \chi\Delta z/(2c)$. Một lớp chiết suất $n$, dày $\Delta z$ làm sóng trễ $(n - 1)\Delta z/c$ so với chân không. Hai độ trễ bằng nhau khi
$$ n - 1 = \frac{\chi}{2} . $$ {#eq:lim-dilute-index}
:::

Với $\chi$ nhỏ, @eq:lim-index cho $n = \sqrt{1 + \chi} \approx 1 + \chi/2$, cùng một kết quả. Lớp mỏng giải thích kết quả này. Mọi trường trong lớp mỏng đều truyền với tốc độ $c$. Sóng do lớp mỏng phát ra trễ một phần tư chu kì so với sóng cưỡng bức nó, và tổng của hai sóng có pha hơi chậm hơn pha của sóng cưỡng bức (@fig:lim-sheet (b)). Một khối thủy tinh dày gồm nhiều lớp mỏng, mỗi lớp làm sóng đi tới nó trễ thêm một chút. Sóng đi chậm hơn vì pha của nó là pha của tổng gồm sóng cũ và các sóng mới.

::: figure fig:lim-sheet {fig=e3-13-sheet width=1}
Vì sao một lớp mỏng làm ánh sáng trễ lại. (a) Một sóng chiếu tới một lớp vật chất mỏng. Trường của sóng làm rung các electron, và các điện tích chuyển động phát sóng về cả hai phía, vẽ bằng nét mảnh. (b) Các phasor ngay phía sau lớp mỏng. Trường tới $\tilde{E}_0$ được vẽ dọc theo trục thực. Trường của lớp mỏng $\tilde{E}_\mathrm{s}$ trễ một phần tư vòng so với nó, và được vẽ dài gấp mười lần thực tế. Tổng của chúng trễ so với $\tilde{E}_0$ một góc nhỏ $\omega\chi\Delta z/(2c)$.
:::

Trên tần số cộng hưởng, các electron chuyển động ngược chiều lực đẩy, và $\chi$ âm. Khi đó sóng của lớp mỏng sớm pha, và tổng đi trước sóng cưỡng bức. Vì vậy $n < 1$ trên tần số cộng hưởng, như trong @fig:lim-n-squared.

## Một cộng hưởng cho một loại thủy tinh {#sec:lim-resonance-glass}

Phổ của thủy tinh được cho theo bước sóng. Viết $\omega = 2\pi c/\lambda$ và $\omega_0 = 2\pi c/\lambda_0$, với $\lambda$ và $\lambda_0$ là bước sóng trong chân không. Chia cả tử và mẫu của phân thức trong @eq:lim-index cho $\omega_0^2$. Vì $\omega/\omega_0 = \lambda_0/\lambda$, ta có
$$ n^2 - 1 = \frac{B}{1 - \lambda_0^2/\lambda^2} = \frac{B\lambda^2}{\lambda^2 - \lambda_0^2} , \qquad B = \frac{\omega_\mathrm{p}^2}{\omega_0^2} . $$ {#eq:lim-one-term}
Số $B$ là độ mạnh của cộng hưởng. Lật ngược @eq:lim-one-term:
$$ \frac{1}{n^2 - 1} = \frac{1}{B} - \frac{\lambda_0^2}{B}\,\frac{1}{\lambda^2} . $$ {#eq:lim-straight}
Vẽ $1/(n^2 - 1)$ theo $1/\lambda^2$, mô hình cho một đường thẳng. Đường thẳng cắt trục tung tại $1/B$, và có hệ số góc $-\lambda_0^2/B$. Hai chiết suất đo được xác định đường thẳng, và do đó xác định $B$ và $\lambda_0$.

::: example ex:lim-bk7-resonance (Cộng hưởng của N-BK7)
SCHOTT cho chiết suất của thủy tinh crown N-BK7 tại hai vạch của hiđrô [@schott2014nbk7]: $n_\mathrm{F} = 1{,}52238$ ở $\lambda_\mathrm{F} = \qty{486.13}{nm}$, và $n_\mathrm{C} = 1{,}51432$ ở $\lambda_\mathrm{C} = \qty{656.27}{nm}$. Tìm $B$ và $\lambda_0$, rồi dự đoán $n_\mathrm{d}$ ở \qty{587.56}{nm}.

*Ước lượng.* Chiết suất vào khoảng 1,5 gần \qty{600}{nm}, nên $n^2 - 1 \approx 1{,}3$, và $B$ nhỏ hơn 1,3 một chút.

*Lời giải.* Tính theo micrômét. Với vạch F, $y_\mathrm{F} = 1/(n_\mathrm{F}^2 - 1) = 0{,}758932$ và $1/\lambda_\mathrm{F}^2 = 4{,}23146$. Với vạch C, $y_\mathrm{C} = 1/(n_\mathrm{C}^2 - 1) = 0{,}773296$ và $1/\lambda_\mathrm{C}^2 = 2{,}32184$. Hệ số góc của đường thẳng là
$$ s = \frac{0{,}758932 - 0{,}773296}{4{,}23146 - 2{,}32184}\ \mu\mathrm{m}^2 = -0{,}0075219\ \mu\mathrm{m}^2 . $$
Đường thẳng cắt trục tung tại $1/B = 0{,}773296 + 0{,}0075219 \times 2{,}32184 = 0{,}790761$, nên $B = 1{,}26460$. Hệ số góc bằng $-\lambda_0^2/B$, nên $\lambda_0^2 = 0{,}0075219 \times 1{,}26460\ \mu\mathrm{m}^2 = 0{,}0095122\ \mu\mathrm{m}^2$, và $\lambda_0 = \qty{97.5}{nm}$.

Ở $\lambda = 0{,}58756\ \mu\mathrm{m}$, $\lambda^2 = 0{,}345227\ \mu\mathrm{m}^2$, và @eq:lim-one-term cho
$$ n_\mathrm{d}^2 = 1 + \frac{1{,}26460 \times 0{,}345227}{0{,}345227 - 0{,}009512} = 2{,}30043 , $$
nên $n_\mathrm{d} = 1{,}51672$.

*Kiểm tra.* SCHOTT cho $n_\mathrm{d} = 1{,}51680$. Mô hình lệch $8 \times 10^{-5}$, bằng độ thay đổi của chiết suất trên khoảng \qty{2}{nm} bước sóng. SCHOTT cho bước sóng trong không khí. Nếu dùng bước sóng trong chân không, $\lambda_0$ thay đổi chưa tới \qty{0.04}{nm}.
:::

Cộng hưởng của N-BK7 nằm ở $\omega_0 = 2\pi c/\lambda_0 = \qty{1.93e16}{rad/s}$, ứng với năng lượng photon $\hbar\omega_0$ bằng \qty{12.7}{eV}. Từ độ mạnh của cộng hưởng ta có $\omega_\mathrm{p} = \sqrt{B}\,\omega_0 = \qty{2.17e16}{rad/s}$. Theo @eq:lim-chi, $N_\mathrm{e} = \varepsilon_0m_\mathrm{e}\omega_\mathrm{p}^2/e^2 = \qty{1.48e29}{m^{-3}}$.

Số electron đó có hợp lí không? Coi N-BK7 như silica, $\mathrm{SiO_2}$, có khối lượng riêng \qty{2510}{kg/m^3}. Khi đó một mét khối chứa $2{,}52 \times 10^{28}$ đơn vị $\mathrm{SiO_2}$. Mỗi đơn vị có 16 electron lớp ngoài, 4 từ silic và 6 từ mỗi nguyên tử ôxi, nên có $4{,}0 \times 10^{29}$ electron trong một mét khối. Mô hình cần 0,37 số electron đó. Bậc độ lớn đúng, một dấu hiệu tốt cho một mô hình đơn sơ như vậy.

## Một cộng hưởng tốt đến đâu?

Trong vùng nhìn thấy, đường thẳng của @eq:lim-straight khớp tốt với N-BK7. Từ \qty{400}{nm} đến \qty{700}{nm}, nó lệch khỏi giá trị của SCHOTT chưa tới $4 \times 10^{-4}$ (@fig:lim-one-term). Trong vùng hồng ngoại thì nó không còn đúng. Ở \qty{1550}{nm}, bước sóng của các tuyến cáp quang, nó cho 1,50653, trong khi chiết suất đo được là 1,50065. Độ lệch 0,006 bằng khoảng ba phần tư toàn bộ độ chênh từ lam đến đỏ, $n_\mathrm{F} - n_\mathrm{C} = 0{,}0081$.

::: figure fig:lim-one-term {fig=e3-13-one-term width=1}
Một cộng hưởng so với thủy tinh N-BK7. (a) $1/(n^2 - 1)$ theo $1/\lambda^2$, từ công thức của SCHOTT cho khoảng \qty{0.3}{\mu m} đến \qty{2.5}{\mu m}. Đường thẳng của @eq:lim-straight đi qua vạch F và vạch C. Ở $1/\lambda^2$ nhỏ, trong vùng hồng ngoại, đường cong đo được nằm cao hơn đường thẳng. (b) Chiết suất của mô hình một cộng hưởng, $n_\mathrm{one}$, trừ chiết suất $n$ của SCHOTT. Hiệu này nằm trong khoảng $\pm 4 \times 10^{-4}$ ở vùng nhìn thấy, và tăng tới $0{,}006$ ở \qty{1550}{nm}.
:::

Mô hình sai vì bốn lí do, và phần lớn trong số đó dẫn tới phần vật lí nằm ngoài chương này.

- Thủy tinh có nhiều cộng hưởng. SCHOTT khớp N-BK7 bằng ba cộng hưởng: hai trong vùng tử ngoại, gần \qty{77}{nm} và \qty{141}{nm}, và một trong vùng hồng ngoại gần \qty{10}{\mu m} [@schott2014nbk7]. Cộng hưởng hồng ngoại sinh ra từ dao động của chính các nguyên tử. Nguyên tử nặng, nên dao động chậm. Dưới tần số của nó, cộng hưởng này kéo chiết suất lên, còn trên tần số đó, ở vùng hồng ngoại gần, nó kéo chiết suất xuống. Mô hình một số hạng không có số hạng này, nên cho giá trị quá cao ở \qty{1550}{nm}.
- Một cộng hưởng đại diện cho nhiều cộng hưởng. Sự hấp thụ tử ngoại của thủy tinh là một dải rộng, gồm nhiều chuyển dời. Giá trị $\lambda_0$ khớp được là một kiểu trung bình của chúng.
- Trường tại một nguyên tử không phải là trường của sóng. Trong vật đặc, các lưỡng cực lân cận góp thêm trường của riêng chúng. Trường định xứ này làm thay đổi hệ thức giữa $N_\mathrm{e}$ và $n$, và E4, Chương 3, "Trường trong vật chất", sẽ dẫn ra nó.
- Electron trong nguyên tử tuân theo cơ học lượng tử. Nguyên tử hấp thụ ở tần số của các bước chuyển giữa các mức năng lượng, và lí thuyết lượng tử gán cho mỗi bước chuyển một trọng số. Các trọng số này giải thích vì sao phép khớp chỉ cần 0,37 số electron lớp ngoài. Dù vậy, mô hình vẫn cho đúng dạng của $n(\omega)$, vì một lí do mà các tập về vật lí lượng tử sẽ trình bày.

Như vậy mô hình là một chỉ dẫn tốt, nhưng là một bảng số kém. Một mục sau sẽ khớp công thức Sellmeier, một tổng gồm các số hạng như vậy, với chiết suất đo được.

::: example ex:lim-sunlight (Ánh sáng Mặt Trời làm electron dịch chuyển bao xa)
Ánh sáng Mặt Trời có độ rọi năng lượng $I = \qty{1000}{W/m^2}$ chiếu vào N-BK7. Coi toàn bộ độ rọi năng lượng đó ở một tần số của ánh sáng vàng, $\omega = \qty{3.20e15}{rad/s}$. Tìm biên độ của trường và biên độ dao động của electron, với cộng hưởng $\omega_0 = \qty{1.93e16}{rad/s}$ của @ex:lim-bk7-resonance.

*Lời giải.* @eq:lit-irradiance cho biên độ trường của sóng trong chân không,
$$ E_0 = \sqrt{\frac{2I}{c\varepsilon_0}} = \qty{868}{V/m} . $$
Ở xa cộng hưởng, sự tắt dần không đáng kể, và @eq:lim-steady cho
$$ x_0 = \frac{eE_0}{m_\mathrm{e}\left(\omega_0^2 - \omega^2\right)} = \qty{4.2e-19}{m} . $$

*Kiểm tra.* Nguyên tử có kích thước cỡ $10^{-10}$ m, nên electron dịch chuyển chưa tới $10^{-8}$ kích thước đó. Với độ dời nhỏ như vậy, mọi lực biến thiên trơn đều tuân theo định luật Hooke, và mô hình là tuyến tính. Chỉ trường của một laser xung mạnh mới đẩy được electron đi xa tới mức lò xo không còn tuyến tính.
:::

::: check chk:lim-lorentz
1. Một vật có một cộng hưởng duy nhất, ở \qty{100}{nm}. Chiết suất của nó ở \qty{500}{nm} lớn hơn hay nhỏ hơn 1? Chiết suất ở \qty{400}{nm} hay ở \qty{600}{nm} lớn hơn?
2. Một chất khí bị nén tới khối lượng riêng gấp đôi ở nhiệt độ không đổi. $n - 1$ thay đổi theo hệ số nào?
3. Ánh sáng có tần số cao hơn nhiều so với mọi tần số cộng hưởng chiếu vào thủy tinh. Electron chuyển động theo chiều lực đẩy của trường hay ngược lại? $n$ lớn hơn hay nhỏ hơn 1?
4. Dùng các giá trị của @ex:lim-bk7-resonance để tìm chiết suất của N-BK7 ở \qty{1550}{nm} theo @eq:lim-one-term.
:::

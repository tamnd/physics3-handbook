---
title: Đường cong cộng hưởng
source: content/F3-mathematical-methods-for-physics-i/13-second-order/04-sod-resonance.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trạng thái ổn định của @eq:sod-steady-state phụ thuộc vào tần số cưỡng bức. Đẩy một chiếc xích đu chậm hơn nhiều so với nhịp riêng của nó thì nó đi theo bàn tay; đẩy gần nhịp của nó thì nó đu cao; đẩy nhanh hơn nhiều thì nó hầu như không chuyển động. Phần này vẽ sự phụ thuộc đó, đường cong cộng hưởng, và đọc từ nó đỉnh, độ rộng và độ trễ pha, cho một mạch điện, một cây cầu và một chiếc radio.

## Biên độ và pha theo tần số

Đồ thị của biên độ $X$ và độ trễ pha $\varphi$ của @eq:sod-steady-state theo tần số cưỡng bức $\omega$ là một **đường cong cộng hưởng** (@fig:sod-resonance). Ba vùng hiện ra trong đó, và mỗi vùng suy ra từ một số hạng của mẫu số $\omega_0^2 - \omega^2 + 2i\gamma\omega$.

- *Cưỡng bức chậm*, $\omega \ll \omega_0$: số hạng lò xo $\omega_0^2$ chiếm ưu thế, $X \approx F_0/(m\omega_0^2) = F_0/k$, độ giãn tĩnh, và $\varphi \approx 0$: vật đi theo lực.
- *Cưỡng bức nhanh*, $\omega \gg \omega_0$: số hạng khối lượng $-\omega^2$ chiếm ưu thế, $X \approx F_0/(m\omega^2)$, giảm khi tần số cưỡng bức tăng, và $\varphi \approx \pi$: vật chuyển động ngược với lực.
- *Tại* $\omega = \omega_0$: hai số hạng đầu triệt tiêu nhau, chỉ còn bộ cản giữ chuyển động lại, $X = F_0/(2m\gamma\omega_0) = Q\,F_0/k$, và $\varphi = \pi/2$ đúng, với mọi độ cản.

Đỉnh của $X$ nằm thấp hơn $\omega_0$ một chút. Đặt đạo hàm của $(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2$ theo $\omega^2$ bằng không thì đỉnh nằm ở $\omega_\mathrm{r} = \sqrt{\omega_0^2 - 2\gamma^2}$, với điều kiện $\gamma < \omega_0/\sqrt 2$; khi cản nhiều hơn, $X$ giảm từ giá trị tĩnh mà không có đỉnh nào. Với $Q = 3$ đỉnh nằm ở $0{,}972\,\omega_0$ và bằng 3,04 lần độ giãn tĩnh; với $Q = 10$ nó nằm ở $0{,}9975\,\omega_0$ và bằng 10,01 lần. Với một đỉnh nhọn, độ trễ pha tại đỉnh gần $\pi/2$, không phải bằng không: khi cộng hưởng vật chậm sau lực một phần tư dao động, để lực đẩy cùng chiều với vận tốc.

::: figure fig:sod-resonance {fig=f3-13-resonance width=1 interactive=resonance-curve}
(a) Biên độ $X$ của @eq:sod-steady-state tính theo đơn vị độ giãn tĩnh $F_0/k$, theo $\omega/\omega_0$, với $Q = 1$ (nét chấm), $Q = 3$ (nét đứt) và $Q = 10$ (nét liền). Các chấm đánh dấu các đỉnh tại $\omega_\mathrm{r} = \sqrt{\omega_0^2 - 2\gamma^2}$. (b) Độ trễ pha $\varphi$ cho cùng ba giá trị của $Q$. Cả ba đường cong đi qua $\varphi = \pi/2$ tại $\omega = \omega_0$.
:::

## Độ rộng và Q

Lực cưỡng bức cấp năng lượng cho vật với tốc độ trung bình $P = \tfrac{1}{2}F_0 X\omega\sin\varphi$, bằng tốc độ mà bộ cản biến nó thành nhiệt trong trạng thái ổn định, như trong @ex:sod-steady. Với @eq:sod-steady-state, $\sin\varphi = 2\gamma\omega X m/F_0$, và
$$ P(\omega) = \frac{F_0^2}{m}\,\frac{\gamma\,\omega^2}{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2} . $$ {#eq:sod-power}
Đường cong này đạt đỉnh đúng tại $\omega_0$, nơi $P = F_0^2/(4m\gamma)$. Nó giảm còn một nửa đỉnh tại nơi $(\omega_0^2 - \omega^2)^2 = 4\gamma^2\omega^2$, tức là nơi $\omega^2 \pm 2\gamma\omega - \omega_0^2 = 0$, với các nghiệm dương $\omega_\pm = \sqrt{\omega_0^2 + \gamma^2} \pm \gamma$. Hiệu của chúng là *độ rộng tại nửa công suất*, và nó đúng với mọi độ cản:
$$ \Delta\omega = \omega_+ - \omega_- = 2\gamma = \frac{\omega_0}{Q} . $$ {#eq:sod-width}
Một hệ có $Q$ cao đáp ứng với một dải tần số hẹp (@fig:sod-width). Cùng một $Q$ đếm số dao động của một sự tắt dần tự do trong @eq:sod-quality xác định độ rộng của đỉnh, vì cả hai đều do $\gamma$ quyết định: một hệ ngân lâu khi bị gõ thì kén chọn khi bị cưỡng bức.

::: figure fig:sod-width {fig=f3-13-width width=0.8}
Công suất trung bình của @eq:sod-power mà một dao động tử với $Q = 10$ hấp thụ, tính theo đơn vị đỉnh của nó, theo $\omega/\omega_0$. Công suất bằng một nửa đỉnh (nét đứt) tại $\omega_-/\omega_0 = 0{,}9512$ và $\omega_+/\omega_0 = 1{,}0512$ (các chấm), một độ rộng $\Delta\omega = \omega_0/10$.
:::

Cầu đi bộ Millennium ở London khánh thành ngày 10 tháng 6 năm 2000 và lắc ngang dưới đám đông, với các mode ngang gần \qty{0.5}{Hz} và \qty{1.0}{Hz}; nó bị đóng cửa hai ngày sau đó [@dallard2001]. Các kĩ sư đo được độ cản từ 0,6 đến 0,8 phần trăm độ cản tới hạn, tức là $\gamma/\omega_0$ từ 0,006 đến 0,008, nên theo @eq:sod-quality $Q = \omega_0/(2\gamma)$ nằm giữa 62 và 83. Một người đi bộ lắc ngang với tần số bằng nửa tần số bước chân, gần \qty{1}{Hz}, nằm trong dải hẹp của một mode như vậy. Cách chữa là lắp thêm các bộ cản, làm giảm $Q$ và làm đỉnh rộng ra và thấp xuống. Một chiếc điện thoại để trên máy giặt bò ngang qua mặt máy vì cùng lí do, khi lồng giặt quay với tần số gần một mode của chiếc máy trên các chân của nó.

::: example ex:sod-width (Độ rộng của một mạch cộng hưởng)
Một chiếc radio thu sóng bằng một cuộn dây, một điện trở và một tụ điện mắc nối tiếp, được chỉnh tới \qty{1.000}{MHz} với $Q = 50$. Tìm độ rộng của đỉnh, các tần số tại nửa công suất, và phần công suất nó nhận từ một đài cách \qty{10}{kHz}, so với đài mà nó được chỉnh tới.

*Ước lượng.* Độ rộng là tần số chia cho $Q$, \qty{20}{kHz}, nên các điểm nửa công suất nằm cách khoảng \qty{10}{kHz} về mỗi phía, và một đài cách \qty{10}{kHz} được thu với khoảng một nửa công suất.

*Độ rộng.* Theo @eq:sod-width, $\Delta f = f_0/Q = \qty{1.000}{MHz}/50 = \qty{20.00}{kHz}$.

*Các điểm nửa công suất.* Với $\gamma/\omega_0 = 1/(2Q) = 0{,}01$, $\omega_\pm/\omega_0 = \sqrt{1 + 0{,}0001} \pm 0{,}01$, nên $f_- = \qty{990.05}{kHz}$ và $f_+ = \qty{1010.05}{kHz}$.

*Đài bên cạnh.* Với một mạch nối tiếp được cưỡng bức bởi một điện áp, công suất trên điện trở là $RI^2/2$, và dòng điện đóng vai vận tốc $\dot q$ của điện tích. Tỉ số của nó với đỉnh là tỉ số của @eq:sod-power với đỉnh của nó, $1/(1 + Q^2(\omega/\omega_0 - \omega_0/\omega)^2)$. Tại $\omega/\omega_0 = 1{,}01$, $\omega/\omega_0 - \omega_0/\omega = 1{,}01 - 0{,}990099 = 0{,}019901$, nên tỉ số là $1/(1 + 2500 \times 0{,}00039605) = 1/1{,}99012 = 0{,}5025$.

*Kiểm tra.* Đài bên cạnh nằm ngay bên trong điểm nửa công suất phía trên, nên nó phải được thu với hơi hơn một nửa công suất, và 0,5025 đúng như vậy. Một mạch cộng hưởng với $Q = 50$ không thể tách các đài cách nhau \qty{10}{kHz}; một chiếc radio cần một bộ lọc nhọn hơn sau bộ lọc đầu tiên.
:::

## Dò đài

Một chiếc radio chọn một đài bằng cách dịch chuyển đỉnh, không phải bằng cách thay đổi hình dạng của nó. Với một cuộn dây cố định, đỉnh $\omega_0 = 1/\sqrt{LC}$ do tụ điện quyết định, và vặn núm của một tụ xoay làm đỉnh trượt dọc theo dải sóng (@fig:sod-tuner). Tần số đỉnh tỉ lệ với $1/\sqrt C$, nên tăng điện dung 4 lần thì tần số giảm một nửa.

::: figure fig:sod-tuner {fig=f3-13-tuner width=1 interactive=tuner}
Công suất mà mạch của @ex:sod-tuner nhận từ một nguồn cưỡng bức có cùng cường độ ở mỗi tần số, tính theo đơn vị đỉnh của nó, với $L = \qty{0.25}{mH}$ và $Q = 50$, cho $C = \qty{101.3}{pF}$ (nét liền, chỉnh tới \qty{1000}{kHz}) và $C = \qty{99.3}{pF}$ (nét đứt, chỉnh tới \qty{1010}{kHz}). Các đường thẳng đứng là các đài cách nhau \qty{10}{kHz}.
:::

::: example ex:sod-tuner (Chỉnh một cuộn dây tới một đài)
Một cuộn dây \qty{0.25}{mH} cần được chỉnh tới \qty{1.000}{MHz}. Tìm điện dung, khoảng điện dung của một tụ xoay phủ dải sóng từ \qty{540}{kHz} đến \qty{1600}{kHz}, và độ thay đổi điện dung từ một đài sang đài kế tiếp, cao hơn \qty{10}{kHz}.

*Ước lượng.* $(2\pi \times 10^6)^2 \approx 4 \times 10^{13}$ trên giây bình phương, nhân với $2{,}5 \times 10^{-4}$ henry là $10^{10}$, nên $C \approx 10^{-10}$ fara, \qty{100}{pF}.

*Điện dung.* $C = 1/((2\pi f)^2 L) = 1/\big((\qty{6.28319e6}{s^{-1}})^2 \times \qty{2.5e-4}{H}\big) = \qty{101.321}{pF}$.

*Dải sóng.* $C$ tỉ lệ với $1/f^2$: tại \qty{540}{kHz}, $C = \qty{101.321}{pF} \times (1000/540)^2 = \qty{347.47}{pF}$; tại \qty{1600}{kHz}, $C = \qty{101.321}{pF} \times (1000/1600)^2 = \qty{39.58}{pF}$.

*Đài kế tiếp.* Tại \qty{1010}{kHz}, $C = \qty{101.321}{pF}/1{,}01^2 = \qty{99.32}{pF}$, ít hơn hai picofara.

*Kiểm tra.* Một bước một phần trăm của tần số cần một bước hai phần trăm của điện dung, vì $C \propto f^{-2}$, và $2{,}00/101{,}32 = 0{,}0197$. Dải sóng trải trên một thừa số $1600/540 = 2{,}96$ về tần số, nên tụ điện phải trải trên $2{,}96^2 = 8{,}78$, và $347{,}47/39{,}58 = 8{,}78$.
:::

::: check chk:sod-resonance
1. Ở tần số cưỡng bức nào độ trễ pha bằng đúng $\pi/2$, và nó có phụ thuộc vào độ cản không?
2. Một dao động tử có $f_0 = \qty{50}{Hz}$ và độ rộng tại nửa công suất \qty{2.0}{Hz}. Tìm $Q$ và $\gamma$.
3. Vì sao một bộ cản mạnh làm mất hẳn đỉnh của $X$?
4. Điện dung của một bộ dò đài phải thay đổi bao nhiêu lần để tần số của nó tăng gấp đôi?
:::

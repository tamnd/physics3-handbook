---
title: Đường cong cộng hưởng
source: content/F3-mathematical-methods-for-physics-i/13-second-order/04-sod-resonance.md
source_hash: "a6ff7350"
translator: agent
reviewed_by: ""
---

Treo một chùm chìa khóa vào sợi dây rồi đưa tay qua lại. Nếu đưa chậm, chùm chìa khóa đi theo tay bạn. Ở gần nhịp riêng của nó, chùm chìa khóa đu rất cao, dù tay bạn không đưa xa hơn trước. Nếu lắc tay nhanh, nó gần như đứng yên một chỗ. Trong phần này, bạn vẽ sự phụ thuộc đó thành một đường cong và đọc từ đường cong ba điều: đỉnh, độ rộng và độ trễ pha. Cũng đường cong ấy dùng được cho một cây cầu và một chiếc radio.

## Biên độ và pha theo tần số

Vẽ biên độ $X$ và độ trễ pha $\varphi$ của @eq:sod-steady-state theo tần số cưỡng bức $\omega$, ta được **đường cong cộng hưởng** (@fig:sod-resonance). Đường cong có ba vùng, và ở mỗi vùng có một số hạng của mẫu số $\omega_0^2 - \omega^2 + 2i\gamma\omega$ chiếm ưu thế.

- *Cưỡng bức chậm*, $\omega \ll \omega_0$: số hạng lò xo $\omega_0^2$ chiếm ưu thế. Khi đó $X \approx F_0/(m\omega_0^2) = F_0/k$, tức là độ giãn tĩnh, và $\varphi \approx 0$. Vật đi theo lực.
- *Cưỡng bức nhanh*, $\omega \gg \omega_0$: số hạng khối lượng $-\omega^2$ chiếm ưu thế. Khi đó $X \approx F_0/(m\omega^2)$, càng nhỏ khi tần số cưỡng bức càng cao, và $\varphi \approx \pi$. Vật chuyển động ngược với lực.
- *Tại* $\omega = \omega_0$: hai số hạng đầu triệt tiêu nhau, và chỉ còn bộ cản ghìm chuyển động lại. Khi đó $X = F_0/(2m\gamma\omega_0) = Q\,F_0/k$, và $\varphi$ bằng đúng $\pi/2$, với mọi độ cản.

Đỉnh của $X$ nằm thấp hơn $\omega_0$ một chút. Muốn tìm đỉnh, ta cho đạo hàm của $(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2$ theo $\omega^2$ bằng không. Kết quả là $\omega_\mathrm{r} = \sqrt{\omega_0^2 - 2\gamma^2}$, với điều kiện $\gamma < \omega_0/\sqrt 2$. Nếu cản mạnh hơn thế, $X$ giảm dần từ giá trị tĩnh và không có đỉnh nào. Với $Q = 3$ đỉnh nằm ở $0{,}972\,\omega_0$ và cao gấp 3,04 lần độ giãn tĩnh; với $Q = 10$ đỉnh nằm ở $0{,}9975\,\omega_0$ và cao gấp 10,01 lần. Hãy nhìn cả độ trễ pha. Bạn có thể nghĩ rằng khi cộng hưởng thì không có trễ, nhưng với một đỉnh nhọn, độ trễ ở đó gần bằng $\pi/2$. Vật chậm sau lực một phần tư dao động, nhờ vậy lực luôn đẩy cùng chiều với vận tốc.

::: figure fig:sod-resonance {fig=f3-13-resonance width=1 interactive=resonance-curve}
(a) Biên độ $X$ của @eq:sod-steady-state tính theo đơn vị độ giãn tĩnh $F_0/k$, theo $\omega/\omega_0$, với $Q = 1$ (nét chấm), $Q = 3$ (nét đứt) và $Q = 10$ (nét liền). Các chấm đánh dấu các đỉnh tại $\omega_\mathrm{r} = \sqrt{\omega_0^2 - 2\gamma^2}$. (b) Độ trễ pha $\varphi$ cho cùng ba giá trị của $Q$. Cả ba đường cong đi qua $\varphi = \pi/2$ tại $\omega = \omega_0$.
:::

## Độ rộng và Q

Đỉnh nhọn đến mức nào? Công suất trả lời câu này rõ hơn biên độ. Trong trạng thái ổn định, lực cưỡng bức cấp năng lượng cho vật với công suất trung bình $P = \tfrac{1}{2}F_0 X\omega\sin\varphi$, và bộ cản làm năng lượng ấy tỏa thành nhiệt với cùng công suất, như trong @ex:sod-steady. Theo @eq:sod-steady-state, $\sin\varphi = 2\gamma\omega X m/F_0$, và
$$ P(\omega) = \frac{F_0^2}{m}\,\frac{\gamma\,\omega^2}{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2} . $$ {#eq:sod-power}
Đường cong này đạt đỉnh đúng tại $\omega_0$, ở đó $P = F_0^2/(4m\gamma)$. Công suất còn một nửa giá trị đỉnh khi $(\omega_0^2 - \omega^2)^2 = 4\gamma^2\omega^2$, tức là khi $\omega^2 \pm 2\gamma\omega - \omega_0^2 = 0$, với các nghiệm dương $\omega_\pm = \sqrt{\omega_0^2 + \gamma^2} \pm \gamma$. Hiệu của hai nghiệm là *độ rộng tại nửa công suất*, và công thức này đúng với mọi độ cản:
$$ \Delta\omega = \omega_+ - \omega_- = 2\gamma = \frac{\omega_0}{Q} . $$ {#eq:sod-width}
Một hệ có $Q$ cao chỉ đáp ứng với một dải tần số hẹp (@fig:sod-width). Đây chính là số $Q$ đếm số dao động của dao động tắt dần tự do trong @eq:sod-quality, vì $\gamma$ quyết định cả hai. Vật nào ngân lâu khi bị gõ thì cũng kén chọn tần số khi bị cưỡng bức.

::: figure fig:sod-width {fig=f3-13-width width=0.8}
Công suất trung bình của @eq:sod-power mà một dao động tử với $Q = 10$ hấp thụ, tính theo đơn vị đỉnh của nó, theo $\omega/\omega_0$. Các chấm đánh dấu một nửa công suất đỉnh (nét đứt), tại $\omega_-/\omega_0 = 0{,}9512$ và $\omega_+/\omega_0 = 1{,}0512$, tức là độ rộng $\Delta\omega = \omega_0/10$.
:::

Cầu đi bộ Millennium ở London khánh thành ngày 10 tháng 6 năm 2000 và lắc ngang dưới chân đám đông. Hai ngày sau cầu phải đóng cửa [@dallard2001]. Cầu có các mode ngang gần \qty{0.5}{Hz} và \qty{1.0}{Hz}, và các kĩ sư đo được độ cản bằng 0,6 đến 0,8 phần trăm độ cản tới hạn. Vậy $\gamma/\omega_0$ từ 0,006 đến 0,008, và theo @eq:sod-quality $Q = \omega_0/(2\gamma)$ nằm giữa 62 và 83. Người đi bộ lắc ngang với tần số bằng nửa tần số bước chân, gần \qty{1}{Hz}, lọt vào dải hẹp của một mode như vậy. Cách chữa là lắp thêm các bộ cản, làm $Q$ giảm, đỉnh rộng ra và thấp xuống. Ở nhà, bạn cũng cảm thấy một đỉnh như thế khi đặt tay lên chiếc máy giặt lúc nó bắt đầu vắt. Máy lắc mạnh nhất trong một lúc ngắn, khi lồng giặt tăng tốc qua tần số của một mode của chiếc máy trên các chân đỡ.

::: example ex:sod-width (Độ rộng của một mạch cộng hưởng)
Một chiếc radio thu sóng bằng một cuộn dây, một điện trở và một tụ điện mắc nối tiếp, được chỉnh tới \qty{1.000}{MHz} với $Q = 50$. Tìm độ rộng của đỉnh và các tần số tại nửa công suất. So với đài đang chỉnh tới, nó nhận bao nhiêu phần công suất từ một đài cách đó \qty{10}{kHz}?

*Ước lượng.* Độ rộng là tần số chia cho $Q$, \qty{20}{kHz}, nên các điểm nửa công suất nằm cách đỉnh khoảng \qty{10}{kHz} về mỗi phía. Vậy một đài cách \qty{10}{kHz} sẽ được thu với khoảng một nửa công suất.

*Độ rộng.* Theo @eq:sod-width, $\Delta f = f_0/Q = \qty{1.000}{MHz}/50 = \qty{20.00}{kHz}$.

*Các điểm nửa công suất.* Với $\gamma/\omega_0 = 1/(2Q) = 0{,}01$, $\omega_\pm/\omega_0 = \sqrt{1 + 0{,}0001} \pm 0{,}01$, nên $f_- = \qty{990.05}{kHz}$ và $f_+ = \qty{1010.05}{kHz}$.

*Đài bên cạnh.* Trong một mạch nối tiếp có điện áp cưỡng bức, công suất trên điện trở là $RI^2/2$, và dòng điện $\dot q$ đóng vai vận tốc. Tỉ số giữa công suất này và giá trị đỉnh lấy từ @eq:sod-power: $1/(1 + Q^2(\omega/\omega_0 - \omega_0/\omega)^2)$. Tại $\omega/\omega_0 = 1{,}01$, $\omega/\omega_0 - \omega_0/\omega = 1{,}01 - 0{,}990099 = 0{,}019901$, nên tỉ số là $1/(1 + 2500 \times 0{,}00039605) = 1/1{,}99012 = 0{,}5025$.

*Kiểm tra.* Đài bên cạnh nằm ngay bên trong điểm nửa công suất phía trên, nên phải được thu với hơn nửa công suất một chút, và 0,5025 đúng như vậy. Một mạch cộng hưởng với $Q = 50$ không tách được các đài cách nhau \qty{10}{kHz}; sau nó, radio cần thêm một bộ lọc nhọn hơn.
:::

## Dò đài

Khi dò đài, bạn dịch chuyển đỉnh chứ không đổi hình dạng của đỉnh. Cuộn dây cố định, nên tụ điện quyết định đỉnh $\omega_0 = 1/\sqrt{LC}$. Núm xoay làm quay một tụ xoay, và đỉnh trượt dọc theo dải sóng (@fig:sod-tuner). Tần số đỉnh tỉ lệ với $1/\sqrt C$, nên tăng điện dung 4 lần thì tần số giảm một nửa.

::: figure fig:sod-tuner {fig=f3-13-tuner width=1 interactive=tuner}
Công suất mà mạch của @ex:sod-tuner nhận từ một nguồn cưỡng bức mạnh như nhau ở mọi tần số, tính theo đơn vị giá trị đỉnh. Mạch có $L = \qty{0.25}{mH}$ và $Q = 50$. Đường nét liền ứng với $C = \qty{101.3}{pF}$, chỉnh tới \qty{1000}{kHz}; đường nét đứt ứng với $C = \qty{99.3}{pF}$, chỉnh tới \qty{1010}{kHz}. Các đường thẳng đứng là các đài cách nhau \qty{10}{kHz}.
:::

::: example ex:sod-tuner (Chỉnh một cuộn dây tới một đài)
Một cuộn dây \qty{0.25}{mH} cần được chỉnh tới \qty{1.000}{MHz}. Tìm điện dung cần dùng. Sau đó tìm khoảng điện dung của một tụ xoay để phủ hết dải sóng từ \qty{540}{kHz} đến \qty{1600}{kHz}. Điện dung phải thay đổi bao nhiêu khi chuyển sang đài kế tiếp, cao hơn \qty{10}{kHz}?

*Ước lượng.* $(2\pi \times 10^6)^2 \approx 4 \times 10^{13}$ trên giây bình phương, nhân với $2{,}5 \times 10^{-4}$ henry là $10^{10}$, nên $C \approx 10^{-10}$ fara, \qty{100}{pF}.

*Điện dung.* $C = 1/((2\pi f)^2 L) = 1/\big((\qty{6.28319e6}{s^{-1}})^2 \times \qty{2.5e-4}{H}\big) = \qty{101.321}{pF}$.

*Dải sóng.* $C$ tỉ lệ với $1/f^2$: tại \qty{540}{kHz}, $C = \qty{101.321}{pF} \times (1000/540)^2 = \qty{347.47}{pF}$; tại \qty{1600}{kHz}, $C = \qty{101.321}{pF} \times (1000/1600)^2 = \qty{39.58}{pF}$.

*Đài kế tiếp.* Tại \qty{1010}{kHz}, $C = \qty{101.321}{pF}/1{,}01^2 = \qty{99.32}{pF}$, ít hơn hai picofara.

*Kiểm tra.* Muốn đổi tần số một phần trăm thì phải đổi điện dung hai phần trăm, vì $C \propto f^{-2}$, và $2{,}00/101{,}32 = 0{,}0197$. Hai đầu dải sóng có tần số gấp nhau $1600/540 = 2{,}96$ lần, nên điện dung phải gấp nhau $2{,}96^2 = 8{,}78$ lần, và $347{,}47/39{,}58 = 8{,}78$.
:::

::: check chk:sod-resonance
1. Ở tần số cưỡng bức nào độ trễ pha bằng đúng $\pi/2$, và nó có phụ thuộc vào độ cản không?
2. Một dao động tử có $f_0 = \qty{50}{Hz}$ và độ rộng tại nửa công suất \qty{2.0}{Hz}. Tìm $Q$ và $\gamma$.
3. Vì sao khi cản mạnh thì đỉnh của $X$ mất hẳn?
4. Điện dung của một bộ dò đài phải thay đổi bao nhiêu lần để tần số của nó tăng gấp đôi?
:::

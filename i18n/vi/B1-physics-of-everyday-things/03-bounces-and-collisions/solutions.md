---
title: Lời giải
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/solutions.md
source_hash: "5f321ddc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bnc-ready
1. $e = \sqrt{1{,}2/2{,}0} = 0{,}775$, và quả bóng giữ lại $e^2 = 0{,}60$ động năng của nó.
2. Lấy chiều rời xa bức tường là chiều dương. Xung lượng là $m(v' - v) = \qty{0.060}{kg} \times (\qty{15}{m/s} + \qty{20}{m/s}) = \qty{2.1}{N s}$, hướng ra xa bức tường.
3. $I = \frac25 m R^2 = 0{,}4 \times \qty{0.14}{kg} \times (\qty{0.026}{m})^2 = \qty{3.79e-5}{kg m^2}$.
4. $\omega = v/R = \qty{1.5}{m/s}/\qty{0.030}{m} = \qty{50}{rad/s}$.
5. $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2/4} = \sqrt{360000 - 10000}\ \mathrm{rad/s} = \qty{592}{rad/s}$.
:::

::: answer chk:bnc-measuring-e
1. $e = \sqrt{1060/1800} = 0{,}767$, và nó giữ lại $e^2 = 0{,}589$ động năng của nó.
2. Theo @eq:bnc-e-heights-unc, $\frac12\sqrt{2^2 + 0{,}5^2}$ phần trăm, tức là $1{,}0$ phần trăm.
3. Nhỏ hơn. Lực cản làm quả bóng chậm lại trên đường rơi xuống, nên nó chạm sàn chậm hơn $\sqrt{2gh_0}$, và lực cản làm quả bóng chậm lại trên đường đi lên, nên nó dừng ở dưới $v'^2/(2g)$. Cả hai điều làm $h_1$ nhỏ hơn $e^2 h_0$.
:::

::: answer chk:bnc-where-energy-goes
1. Thời gian tiếp xúc là $t_\mathrm{c} = \pi/\omega_\mathrm{d}$. Với một quả bóng có cùng $e$, tỉ số $\gamma/\omega_\mathrm{d}$ là như nhau, và $\omega_\mathrm{d}$ là một phần cố định của $\omega_0 = \sqrt{k/m}$. Khối lượng gấp bốn lần làm $\omega_0$ giảm một nửa, nên thời gian tiếp xúc tăng gấp đôi.
2. $\gamma/\omega_\mathrm{d} = -2\ln 0{,}50/\pi = 0{,}441$.
3. Năng lượng bị mất trong một lần nảy, $\left(1 - e^2\right)\frac12 m v^2$ theo @eq:bnc-loop-area. Nó trở thành nội năng, âm thanh và dao động.
4. Theo @eq:bnc-hertz-time, $t_\mathrm{c} \propto v^{-1/5}$, nên thời gian tiếp xúc trở thành $2^{-1/5} = 0{,}871$ lần thời gian cũ.
:::

::: answer chk:bnc-spin-and-angle
1. Quả bóng lăn khi nó rời đi, nên theo @eq:bnc-roll-speed với $a = 0$, $v_x' = \frac57 \times \qty{7.0}{m/s} = \qty{5.0}{m/s}$. Tốc độ xoáy là $\omega = v_x'/R = \qty{5.0}{m/s}/\qty{0.030}{m} = \qty{167}{rad/s}$, xoáy lên.
2. Ma sát tác dụng tại điểm tiếp xúc, nên nó không có mômen lực quanh điểm đó, và mômen động lượng quanh điểm đó không thay đổi, dù ma sát lớn bao nhiêu. Phản lực pháp tuyến cũng đi qua điểm đó. Hệ số ma sát chỉ quyết định quả bóng có đạt tới trạng thái lăn trước khi rời đi hay không, theo @eq:bnc-roll-condition.
3. Không có gì. Với $u = 0$ điểm tiếp xúc không trượt, nên trong mô hình không có ma sát tác dụng. Quả bóng rời đi với cùng $v_x$ và cùng tốc độ xoáy.
4. Theo @eq:bnc-superball, $v_x' = \frac37 \times \qty{3.5}{m/s} = \qty{1.5}{m/s}$, cùng chiều với trước, với $a' = \qty{5.0}{m/s}$.
:::

::: answer chk:bnc-bats-and-rackets
1. $q_\mathrm{c} = \frac23 L = \qty{0.80}{m}$ từ đầu được cầm.
2. Với $q < q_\mathrm{c}$, thừa số $m d q/I_\mathrm{P}$ trong @eq:bnc-hand-impulse nhỏ hơn 1, nên $J_\mathrm{P}$ ngược chiều với $J$. Bàn tay đẩy ngược lại lực đẩy của quả bóng, nên cán đẩy lên bàn tay theo chiều mà quả bóng đẩy cây gậy.
3. Tại một nút, cây gậy không chuyển động trong mode này. Quả bóng đẩy lên một điểm đứng yên, nên nó không thực hiện công lên mode và không truyền năng lượng cho mode. Ít dao động tới được bàn tay.
:::

::: answer chk:bnc-stacked-balls
1. Quả bóng lớn rời sàn với tốc độ $v$ hướng lên và gặp quả bóng nhỏ, vẫn đang đi xuống với tốc độ $v$. Tốc độ tương đối của chúng là $2v$. Trong một va chạm đàn hồi với một quả bóng nặng hơn nhiều, tốc độ tương đối đổi chiều, nên quả bóng nhỏ rời đi với tốc độ $2v$ so với quả bóng lớn, quả bóng này đi lên với tốc độ $v$: tổng cộng $3v$.
2. Theo @eq:bnc-stack, $v_\mathrm{top} = (3 - 1)v/2 = v$, nên quả bóng trên nảy lên tới độ cao thả. Quả bóng dưới không dừng lại. Hai quả bóng cùng khối lượng va chạm đàn hồi thì đổi vận tốc cho nhau, nên nó lại đi xuống với tốc độ $v$, và tổng động lượng vẫn bằng không. Quả bóng dưới dừng lại khi $r = 1/3$, lúc đó quả bóng trên rời đi với tốc độ $2v$.
3. $H = 9h = \qty{4.5}{m}$.
:::

## Bài tập

::: answer exr:bnc-energy-kept
(a) $0{,}884$, $0{,}555$, $0{,}588$ và $0{,}123$. (b) Sau $38$, $8$, $9$ và $3$ lần nảy.
:::

::: solution exr:bnc-energy-kept
(a) Mỗi lần nảy giữ lại phần $e^2$ của động năng: $0{,}94^2 = 0{,}884$ với quả bóng bàn, $0{,}745^2 = 0{,}555$ với quả bóng quần vợt, $0{,}767^2 = 0{,}588$ với quả bóng rổ và $0{,}35^2 = 0{,}123$ với quả bóng quần. (b) Độ cao sau $n$ lần nảy là $h_n = e^{2n}h_0$. Nó xuống dưới $0{,}01\,h_0$ khi $n > \ln 0{,}01/(2\ln e)$. Giá trị này là $37{,}2$ với quả bóng bàn, $7{,}82$ với quả bóng quần vợt, $8{,}68$ với quả bóng rổ và $2{,}19$ với quả bóng quần. Vậy lần nảy đầu tiên dưới $1$ phần trăm là lần nảy thứ $38$, $8$, $9$ và $3$. (c) Độ cao giảm theo một thừa số không đổi ở mỗi lần nảy. Trên một trục logarit, mỗi quả bóng khi đó cho các điểm nằm trên một đường thẳng, với độ dốc $2\log_{10} e$ cho mỗi lần nảy. Bốn quả bóng nằm vừa trên một hình dù các độ cao của chúng khác nhau nhiều bậc độ lớn.
:::

::: answer exr:bnc-height-unc
(a) $e = 0{,}349 \pm 0{,}006$. (b) $0{,}5$ độ bất định chuẩn: phép thử không cho biết được. (c) Khoảng $\qty{0.25}{cm}$.
:::

::: solution exr:bnc-height-unc
(a) $e = \sqrt{31/254{,}0} = 0{,}3494$. Các sai số tương đối là $1/31 = 0{,}0323$ và $0{,}5/254{,}0 = 0{,}0020$, nên theo @eq:bnc-e-heights-unc $\sigma_e/e = \frac12\sqrt{0{,}0323^2 + 0{,}0020^2} = 0{,}0162$ và $\sigma_e = 0{,}0056$. (b) Giá trị $e$ thấp nhất mà quy định cho phép là $\sqrt{0{,}12} = 0{,}3464$. Giá trị $e$ đo được cao hơn nó $0{,}0029$, tức là $0{,}52\,\sigma_e$. Một giá trị $e$ thật dưới giới hạn thường cho một số đọc cao như thế này, nên phép thử không cho biết được quả bóng có đạt hay không. (c) Quy định đòi hỏi $h_1 \ge 0{,}12\,h_0 = \qty{30.48}{cm}$, với độ bất định $0{,}12 \times \qty{0.5}{cm} = \qty{0.06}{cm}$. Hiệu số $h_1 - 0{,}12\,h_0 = \qty{0.52}{cm}$ phải ít nhất bằng hai lần độ bất định chuẩn của nó, nên $\sqrt{\sigma_1^2 + (\qty{0.06}{cm})^2} \le \qty{0.26}{cm}$, điều này cho $\sigma_1 \le \qty{0.25}{cm}$.
:::

::: answer exr:bnc-squash-model
(a) $\omega_\mathrm{d} = \qty{1047}{rad/s}$ cho cả hai. Lạnh: $\gamma = \qty{700}{s^{-1}}$, $\omega_0 = \qty{1104}{rad/s}$. Ấm: $\gamma = \qty{399}{s^{-1}}$, $\omega_0 = \qty{1066}{rad/s}$. (b) Lạnh: $k = \qty{29.3}{kN/m}$, $b = \qty{16.8}{N s/m}$. Ấm: $k = \qty{27.3}{kN/m}$, $b = \qty{9.57}{N s/m}$. (c) Hằng số giảm chấn.
:::

::: solution exr:bnc-squash-model
(a) Theo @eq:bnc-contact-time, $\omega_\mathrm{d} = \pi/t_\mathrm{c} = \pi/\qty{3.0}{ms} = \qty{1047}{rad/s}$ cho cả hai quả bóng. Theo @eq:bnc-damper-e, $\gamma/\omega_\mathrm{d} = -2\ln e/\pi$, bằng $0{,}6683$ khi lạnh và $0{,}3806$ khi ấm. Vậy $\gamma = \qty{699.9}{s^{-1}}$ khi lạnh và $\qty{398.6}{s^{-1}}$ khi ấm. Với $\omega_\mathrm{d}^2 = \omega_0^2 - \gamma^2/4$, $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2/4}$, bằng $\qty{1104}{rad/s}$ khi lạnh và $\qty{1066}{rad/s}$ khi ấm. (b) $k = m\omega_0^2$ và $b = m\gamma$. Lạnh: $k = \qty{0.024}{kg} \times (\qty{1104}{rad/s})^2 = \qty{29.3}{kN/m}$ và $b = \qty{16.8}{N s/m}$. Ấm: $k = \qty{27.3}{kN/m}$ và $b = \qty{9.57}{N s/m}$. (c) Hằng số giảm chấn giảm $43$ phần trăm, còn độ cứng chỉ giảm $7$ phần trăm. Điều này phù hợp với @sec:bnc-where-energy-goes: việc làm ấm làm giảm các mất mát của cao su. Với một thời gian tiếp xúc cố định, mô hình cũng phải làm giảm $k$ một chút; một quả bóng thật không nhất thiết giữ nguyên thời gian tiếp xúc của nó.
:::

::: answer exr:bnc-hertz-scaling
(a) $\qty{39.7}{µs}$. (b) $2{,}51$. (c) $3{,}98$, lớn hơn thừa số $3{,}16$ của tốc độ.
:::

::: solution exr:bnc-hertz-scaling
Tốc độ tại khối thép là $\sqrt{2gh}$, nên độ cao gấp mười lần cho tốc độ gấp $\sqrt{10} = 3{,}162$ lần. (a) Theo @eq:bnc-hertz-time, $t_\mathrm{c} \propto v^{-1/5}$, nên thời gian tiếp xúc trở thành $10^{-1/10} = 0{,}794$ lần thời gian cũ: $0{,}794 \times \qty{50}{µs} = \qty{39.7}{µs}$. (b) Theo @der:bnc-hertz-time, $x_\mathrm{m} \propto v^{4/5}$, nên $x_\mathrm{m}$ tăng $10^{2/5} = 2{,}51$ lần. (c) Lực đỉnh là $K x_\mathrm{m}^{3/2} \propto v^{6/5}$, nên nó tăng $10^{3/5} = 3{,}98$ lần. Lực tăng nhanh hơn tốc độ, vì sự tiếp xúc ngắn hơn: độ biến thiên động lượng tăng theo $v$, và nó diễn ra trong thời gian ngắn hơn.
:::

::: answer exr:bnc-loop-work
(a) $\qty{0.800}{J}$ vào và $\qty{0.500}{J}$ trả lại. (b) $\qty{0.300}{J}$ và $e = 0{,}791$. (c) $\qty{5.27}{m/s}$. (d) Tại $x = 0$.
:::

::: solution exr:bnc-loop-work
Viết $F_0 = \qty{250}{N}$ và $X = \qty{8}{mm}$. (a) Công của lúc nén là $\int_0^X F_0 (x/X)^{3/2}\,\mathrm{d}x = \frac25 F_0 X = \frac25 \times \qty{250}{N} \times \qty{0.008}{m} = \qty{0.800}{J}$. Quả bóng nhận lại $\int_0^X F_0 (x/X)^3\,\mathrm{d}x = \frac14 F_0 X = \qty{0.500}{J}$. (b) Vòng trễ bao một diện tích $\qty{0.800}{J} - \qty{0.500}{J} = \qty{0.300}{J}$. Toàn bộ động năng đi vào lúc nén, nên $\frac12 m v^2 = \qty{0.800}{J}$, và theo @eq:bnc-loop-area $1 - e^2 = 0{,}300/0{,}800$. Vậy $e^2 = 0{,}625$ và $e = 0{,}791$. (c) $v = \sqrt{2 \times \qty{0.800}{J}/\qty{0.0577}{kg}} = \qty{5.27}{m/s}$. (d) Cả hai đường cong chỉ về không tại $x = 0$, nên quả bóng mô hình rời sàn với hình tròn đầy đủ của nó. Một quả bóng thật lấy lại hình dạng chậm hơn tốc độ nó rời đi, và nó rời sàn khi lực giảm về không trong khi nó vẫn còn hơi dẹt.
:::

::: answer exr:bnc-squash-cooling
(a) $\qty{4.31}{W}$. (b) Một độ tăng $\qty{21.5}{K}$, nên khoảng $\qty{44.5}{°C}$. (c) $\qty{269}{s}$, khoảng bốn phút rưỡi. (d) Quả bóng thật ấm lên chậm hơn và ít hơn.
:::

::: solution exr:bnc-squash-cooling
(a) Theo @ex:bnc-squash-warm mỗi cú đánh mất $\qty{8.613}{J}$. Với 30 cú đánh một phút, một cú đánh mỗi $\qty{2}{s}$, công suất trung bình là $P = \qty{8.613}{J}/\qty{2}{s} = \qty{4.307}{W}$. (b) Quả bóng ngừng ấm lên khi nó truyền nhiệt cho không khí nhanh bằng tốc độ nó nhận nhiệt: $\beta\,\Delta T = P$, nên $\Delta T = \qty{4.307}{W}/\qty{0.20}{W/K} = \qty{21.53}{K}$, và quả bóng đạt tới $\qty{44.5}{°C}$. (c) Với $\Delta T = T - T_\mathrm{air}$, phương trình là $mc\,\mathrm{d}\Delta T/\mathrm{d}t = P - \beta\Delta T$. Từ $\Delta T = 0$ tại $t = 0$, nghiệm của nó là $\Delta T = (P/\beta)\left(1 - \mathrm{e}^{-t/t_0}\right)$ với hằng số thời gian $t_0 = mc/\beta$. Ở đây $mc = \qty{0.024}{kg} \times \qty{1880}{J/(kg K)} = \qty{45.12}{J/K}$ và $t_0 = \qty{225.6}{s}$. Độ tăng đạt $\qty{15}{K}$ tại $t = -t_0\ln(1 - 15/21{,}53) = \qty{225.6}{s} \times 1{,}193 = \qty{269}{s}$. (d) Khi quả bóng ấm lên, $e$ tăng và mỗi cú đánh mất ít năng lượng hơn, nên $P$ giảm. Quả bóng ấm lên chậm hơn mô hình nói, và độ tăng ổn định của nó nhỏ hơn $\qty{21.5}{K}$.
:::

::: answer exr:bnc-tennis-drag
(a) $v_t = \qty{22.1}{m/s}$, và quả bóng tới sàn với tốc độ $\qty{6.88}{m/s}$ thay vì $\qty{7.06}{m/s}$. (b) $e$ từ $0{,}757$ tới $0{,}793$, thay vì $0{,}728$ tới $0{,}762$. (c) $e$ từ $0{,}783$ tới $0{,}802$, thay vì $0{,}758$ tới $0{,}776$. Không khí làm thay đổi $e$ của quả bóng quần vợt nhiều hơn một chút.
:::

::: solution exr:bnc-tennis-drag
(a) Diện tích là $A = \pi (\qty{0.0335}{m})^2 = \qty{3.526e-3}{m^2}$, và $v_t = \sqrt{2mg/(\rho C_\mathrm{D} A)} = \qty{22.06}{m/s}$. Khi đó $2gh_0/v_t^2 = 0{,}1024$, và theo @eq:bnc-fall-drag $v = \qty{22.06}{m/s} \times \sqrt{1 - \mathrm{e}^{-0{,}1024}} = \qty{6.882}{m/s}$. Khi không có không khí, tốc độ là $\sqrt{2gh_0} = \qty{7.059}{m/s}$. (b) Như trong @ex:bnc-pingpong-test, $v' = v_t\sqrt{\mathrm{e}^{2gh_1/v_t^2} - 1}$. Với $h_1 = \qty{1.3462}{m}$ giá trị này là $\qty{5.210}{m/s}$, nên $e = 5{,}210/6{,}882 = 0{,}757$. Với $h_1 = \qty{1.4732}{m}$ nó là $\qty{5.457}{m/s}$ và $e = 0{,}793$. Khi không có không khí, dải cho $0{,}728$ tới $0{,}762$. (c) Với quả bóng rổ, $v_t = \qty{20.91}{m/s}$, $2gh_0/v_t^2 = 0{,}0808$, và $v = \qty{5.825}{m/s}$ thay vì $\qty{5.943}{m/s}$. Dải cho $v' = \qty{4.559}{m/s}$ tới $\qty{4.671}{m/s}$, nên $e = 0{,}783$ tới $0{,}802$. Không khí làm tăng $e$ thêm $0{,}029$ tới $0{,}031$ với quả bóng quần vợt và thêm $0{,}024$ tới $0{,}026$ với quả bóng rổ. Với quả bóng rổ, sự thay đổi lớn hơn độ rộng của dải trong quy định, $0{,}018$. Với quả bóng quần vợt, nó gần bằng độ rộng của dải, $0{,}034$. Vì vậy một phép thử bỏ qua không khí là không chính xác.
:::

::: answer exr:bnc-model-peak
(b) Lực đỉnh là $\qty{236}{N}$, tại $t = \qty{1.99}{ms}$. (c) $F = 0$ tại $t = \qty{4.55}{ms}$, tức là $0{,}942\,t_\mathrm{c}$.
:::

::: hint exr:bnc-model-peak
(a) Với $k = m\omega_0^2$ và $b = m\gamma$, $F = m(\omega_0^2 x + \gamma\dot x)$. Lấy đạo hàm $x(t)$ và gom các số hạng chứa $\sin$ và chứa $\cos$. (b) Viết $F \propto \mathrm{e}^{-\gamma t/2}(A\sin\omega_\mathrm{d}t + B\cos\omega_\mathrm{d}t)$ và đặt $\mathrm{d}F/\mathrm{d}t = 0$; điều này cho $\tan(\omega_\mathrm{d}t) = (\omega_\mathrm{d}A - \gamma B/2)/(\gamma A/2 + \omega_\mathrm{d}B)$. Lấy $\omega_\mathrm{d} = \qty{650.8}{rad/s}$, $\gamma = \qty{119.2}{s^{-1}}$ và $\omega_0 = \qty{653.6}{rad/s}$ từ ví dụ. (c) $F = 0$ tại nơi $\tan(\omega_\mathrm{d}t) = -B/A$, trong nửa sau của dao động. Một quả bóng thật rời sàn ở đó, hơi trước $t_\mathrm{c}$, trong khi nó vẫn còn bị nén.
:::

::: answer exr:bnc-lab-warm
(a) $e_n = 0{,}567$, $0{,}562$, $0{,}587$, $0{,}571$ và $0{,}558$, tại $v_n = 2{,}39$, $1{,}35$, $0{,}76$, $0{,}45$ và $\qty{0.26}{m/s}$, với $\sigma_{e_n} = 0{,}004$, $0{,}007$, $0{,}013$, $0{,}021$ và $0{,}037$. (b) Không thấy sự thay đổi nào. (c) $0{,}569 \pm 0{,}006$. (d) $e_0 = 0{,}539 \pm 0{,}002$ thấp hơn khoảng năm độ bất định chuẩn.
:::

::: solution exr:bnc-lab-warm
(a) Các khoảng thời gian $\tau_1$ tới $\tau_6 = 0{,}487$, $0{,}276$, $0{,}155$, $0{,}091$, $0{,}052$ và $\qty{0.029}{s}$. Theo @eq:e-from-intervals $e_1 = 0{,}276/0{,}487 = 0{,}567$ tại $v_1 = g\tau_1/2 = \qty{2.39}{m/s}$, và theo @eq:e-uncertainty $\sigma_{e_1} = (\qty{1}{ms}/\qty{0.487}{s})\sqrt{1 + 1{,}567^2 + 0{,}567^2} = 0{,}004$. Các lần nảy khác cho các giá trị của đáp án theo cùng cách. (b) Cả năm giá trị nằm trong khoảng một độ bất định chuẩn quanh $0{,}567$, nên bản ghi này không cho thấy sự thay đổi nào của $e$ theo tốc độ giữa $\qty{0.26}{m/s}$ và $\qty{2.4}{m/s}$. Các sai số tăng từ $0{,}004$ tới $0{,}037$ vì các khoảng thời gian trở nên ngắn. (c) $(0{,}029/0{,}487)^{1/5} = 0{,}5688$. Các khoảng $\tau_1$ và $\tau_6$ không có chung tiếng cạch nào, nên các sai số $\sqrt2\,\sigma$ của chúng độc lập, và $\sigma/0{,}5688 = \frac15\sqrt{(\sqrt2 \times 0{,}001/0{,}029)^2 + (\sqrt2 \times 0{,}001/0{,}487)^2} = 0{,}0098$, nên giá trị trung bình là $0{,}569 \pm 0{,}006$. Các giá trị liền nhau $e_n$ và $e_{n+1}$ có chung khoảng $\tau_{n+1}$, nằm ở tử số của giá trị này và mẫu số của giá trị kia. Các sai số của chúng tương quan với nhau, và một giá trị trung bình coi chúng là độc lập cho một độ bất định sai. Tích của năm giá trị $e_n$ là $\tau_6/\tau_1$, nên giá trị trung bình an toàn hơn chỉ dùng hai khoảng này. (d) Hiệu số là $0{,}569 - 0{,}539 = 0{,}030$, và độ bất định của nó là $\sqrt{0{,}0056^2 + 0{,}002^2} = 0{,}006$, nên nó vào khoảng năm độ bất định chuẩn. Lần nảy đầu tiên, ở $\qty{4.43}{m/s}$, mất nhiều năng lượng hơn các lần nảy chậm hơn: $e$ giảm ở các tốc độ cao hơn. Phép thử của quy định, ở $\qty{7.06}{m/s}$, sẽ cho một giá trị $e$ còn thấp hơn nữa. Bản ghi là mô phỏng, và mô hình tạo ra nó có sẵn xu hướng này; bản ghi của chính bạn kiểm tra xem một quả bóng thật có xu hướng đó hay không.
:::

::: answer exr:bnc-pingpong-table
(b) Nó trượt: $u = \qty{6.0}{m/s}$ lớn hơn giới hạn $\qty{3.56}{m/s}$. (c) $v_x' = \qty{4.58}{m/s}$, $a' = \qty{2.14}{m/s}$ và $v_y' = \qty{2.7}{m/s}$. (d) $26{,}6°$ trước và $30{,}5°$ sau.
:::

::: solution exr:bnc-pingpong-table
(a) Cho ma sát tạo ra xung lượng $J_x$ ngược chiều trượt. Nó làm $v_x$ thay đổi một lượng $-J_x/m$ và, nhờ mômen lực $J_x R$ của nó quanh tâm, làm $a = R\omega$ thay đổi một lượng $J_x R^2/I = J_x/(\kappa m)$. Quả bóng lăn ở cuối lần tiếp xúc nếu $v_x - J_x/m = a + J_x/(\kappa m)$, điều này cần $J_x = m u\,\kappa/(1 + \kappa)$. Sàn cho xung lượng pháp tuyến $(1 + e)m v_y$, và ma sát có thể cho nhiều nhất $\mu$ lần giá trị này. Vậy quả bóng lăn nếu $|u|\,\kappa/(1 + \kappa) \le \mu(1 + e)v_y$. Với $\kappa = \frac25$ thừa số $(1 + \kappa)/\kappa$ bằng $\frac72$, như trong @eq:bnc-roll-condition. (b) Với $\kappa = \frac23$ thừa số bằng $\frac52$, và giới hạn là $\frac52 \times 0{,}25 \times 1{,}9 \times \qty{3.0}{m/s} = \qty{3.56}{m/s}$. Khi không xoáy, $u = v_x = \qty{6.0}{m/s}$, nên quả bóng trượt trong suốt lần tiếp xúc. (c) Ma sát cho xung lượng lớn nhất của nó, $\mu(1 + e)m v_y$, nên $v_x' = \qty{6.0}{m/s} - 0{,}25 \times 1{,}9 \times \qty{3.0}{m/s} = \qty{4.575}{m/s}$ và $a' = \qty{1.425}{m/s}/\kappa = \qty{2.138}{m/s}$, xoáy lên. $v_y' = e v_y = \qty{2.7}{m/s}$. (d) Trước lần nảy, $\arctan(3{,}0/6{,}0) = 26{,}6°$. Sau lần nảy, $\arctan(2{,}7/4{,}575) = 30{,}5°$. Quả bóng rời đi dốc hơn lúc tới, vì ma sát lấy đi phần lớn hơn của $v_x$ so với phần mà lần nảy lấy đi của $v_y$.
:::

::: answer exr:bnc-racket-cop
(a) $\qty{0.509}{m}$ từ đáy cán. (b) $I_\mathrm{cm} = \qty{0.0140}{kg m^2}$, và tâm va chạm ở $\qty{0.477}{m}$ từ đáy cán. Nó dịch về phía bàn tay.
:::

::: solution exr:bnc-racket-cop
(a) Khối tâm cách bàn tay $d = \qty{0.33}{m} - \qty{0.10}{m} = \qty{0.23}{m}$. Theo @eq:bnc-percussion, $q_\mathrm{c} = \qty{0.032}{kg m^2}/(\qty{0.34}{kg} \times \qty{0.23}{m}) = \qty{0.409}{m}$ từ bàn tay, tức là $\qty{0.509}{m}$ từ đáy cán. (b) Theo định lí trục song song (M1, @eq:parallel-axis), $I_\mathrm{cm} = \qty{0.032}{kg m^2} - \qty{0.34}{kg} \times (\qty{0.23}{m})^2 = \qty{0.01401}{kg m^2}$. Với bàn tay ở $\qty{0.05}{m}$, $d = \qty{0.28}{m}$ và $I_\mathrm{P} = \qty{0.01401}{kg m^2} + \qty{0.34}{kg} \times (\qty{0.28}{m})^2 = \qty{0.04067}{kg m^2}$. Khi đó $q_\mathrm{c} = \qty{0.04067}{kg m^2}/(\qty{0.34}{kg} \times \qty{0.28}{m}) = \qty{0.427}{m}$ từ bàn tay, $\qty{0.477}{m}$ từ đáy cán. Bàn tay dịch $\qty{5}{cm}$ về phía đáy cán, và tâm va chạm dịch $\qty{3.2}{cm}$ theo cùng chiều, về phía bàn tay.
:::

::: answer exr:bnc-bat-percussion
(a) $\qty{0.513}{m}$ từ núm cán, và $I_\mathrm{P} = \qty{0.170}{kg m^2}$. (b) $\qty{0.519}{m}$ từ bàn tay, $\qty{0.669}{m}$ từ núm cán và $\qty{0.171}{m}$ từ đầu thân gậy. (c) Gần nút cách đầu thân gậy $\qty{17}{cm}$.
:::

::: solution exr:bnc-bat-percussion
(a) Thanh có tâm ở $\qty{0.42}{m}$ từ núm cán, nên khối tâm của cây gậy ở $(\qty{0.60}{kg} \times \qty{0.42}{m} + \qty{0.30}{kg} \times \qty{0.70}{m})/\qty{0.90}{kg} = \qty{0.513}{m}$ từ núm cán, và $d = \qty{0.363}{m}$ từ bàn tay. Quanh bàn tay, theo định lí trục song song, thanh cho $\frac{1}{12} \times \qty{0.60}{kg} \times (\qty{0.84}{m})^2 + \qty{0.60}{kg} \times (\qty{0.27}{m})^2 = \qty{0.0790}{kg m^2}$, và khối lượng điểm cho $\qty{0.30}{kg} \times (\qty{0.55}{m})^2 = \qty{0.0908}{kg m^2}$. Vậy $I_\mathrm{P} = \qty{0.170}{kg m^2}$. (b) Theo @eq:bnc-percussion, $q_\mathrm{c} = \qty{0.1698}{kg m^2}/(\qty{0.90}{kg} \times \qty{0.3633}{m}) = \qty{0.519}{m}$ từ bàn tay. Đó là $\qty{0.669}{m}$ từ núm cán và $\qty{0.84}{m} - \qty{0.669}{m} = \qty{0.171}{m}$ từ đầu thân gậy. (c) Cross đã tìm thấy một nút của mode thứ nhất cách đầu thân gậy $\qty{17}{cm}$. Trong mô hình này tâm va chạm nằm cách nút đó chưa tới một xentimét, nên một cú đánh ở đó không gây cho bàn tay cú giật lẫn nhiều dao động.
:::

::: answer exr:bnc-best-point
(b) $\qty{38.6}{m/s}$ tại khối tâm, $\qty{43.7}{m/s}$ tại $2L/3$ và $\qty{34.3}{m/s}$ tại đầu mút. (c) Tại $z = \qty{0.58}{m}$, cách đầu mút $\qty{0.26}{m}$, với $\qty{43.8}{m/s}$. (d) Tại khối tâm.
:::

::: hint exr:bnc-best-point
(a) Trong lúc đánh, điểm va chạm hoạt động như một vật tự do có khối lượng $m_\mathrm{eff}$ chuyển động với tốc độ $\Omega z$ về phía quả bóng. Dùng động lượng và quy tắc của @eq:collision-e cho quả bóng và vật này. (b) Ở đây $I_\mathrm{cm} = ML^2/12$ và $s = z - L/2$. Tại khối tâm $m_\mathrm{eff} = M$; tại đầu mút $m_\mathrm{eff} = M/4$. (c) Tính $v_\mathrm{out}$ tại nhiều điểm, hoặc cho đạo hàm của nó bằng không. Càng xa ra ngoài, cây gậy chuyển động càng nhanh, nhưng nó có vẻ nhẹ hơn. (d) Với $\Omega = 0$ chỉ còn lại số hạng thứ nhất, và nó lớn nhất ở nơi $m_\mathrm{eff}$ lớn nhất.
:::

::: answer exr:bnc-stack-unequal
(b) $v_\mathrm{top} = \qty{7.73}{m/s}$ và $H = \qty{3.05}{m}$. (c) $\qty{2.87}{m}$. (d) Hai quả bóng đàn hồi cho $\qty{7.02}{m}$.
:::

::: solution exr:bnc-stack-unequal
(a) Quả bóng rổ rời sàn với tốc độ $e_1 v$ hướng lên và ngay lập tức gặp quả bóng quần vợt, vẫn đang đi xuống với tốc độ $v$. Lấy chiều lên là chiều dương, và cho quả bóng rổ rời va chạm với vận tốc $V$. Động lượng cho $M e_1 v - m v = M V + m v_\mathrm{top}$, và quy tắc phục hồi cho $v_\mathrm{top} - V = e_2(e_1 v + v)$. Thay $V$ từ phương trình thứ hai vào phương trình thứ nhất và chia cho $M$, với $r = m/M$; điều này cho kết quả. (b) Ở đây $r = 57{,}7/600 = 0{,}0962$, nên $v_\mathrm{top}/v = (0{,}77 - 0{,}0962 + 0{,}70 \times 1{,}77)/1{,}0962 = 1{,}745$. Với $v = \sqrt{2\const{g} \times \qty{1.00}{m}} = \qty{4.43}{m/s}$, $v_\mathrm{top} = \qty{7.73}{m/s}$, và quả bóng nảy lên tới $v_\mathrm{top}^2/(2g) = 1{,}745^2 \times \qty{1.00}{m} = \qty{3.05}{m}$. (c) Theo @eq:bnc-rise-drag với $v_\mathrm{top}$ thay cho $v'$, $H = \frac{(\qty{22}{m/s})^2}{2\const{g}}\ln\!\left(1 + \frac{(\qty{7.73}{m/s})^2}{(\qty{22}{m/s})^2}\right) = \qty{24.67}{m} \times 0{,}1164 = \qty{2.87}{m}$. (d) Với $e_1 = e_2 = 1$ thừa số là $(3 - r)/(1 + r) = 2{,}649$, và $H = 2{,}649^2 \times \qty{1.00}{m} = \qty{7.02}{m}$. Các mất mát lấy đi hơn một nửa độ cao, và không khí lấy đi thêm $6$ phần trăm.
:::

::: answer exr:bnc-three-ball-e
(c) Năm quả bóng: bốn quả cho $9{,}50\,v$ và năm quả cho $17{,}9\,v$.
:::

::: hint exr:bnc-three-ball-e
(a) Dùng phép quy nạp. Quả bóng $n$ rời đi với tốc độ $u_n$ và gặp quả bóng $n + 1$, vẫn đang đi xuống với tốc độ $v$; tốc độ tương đối của chúng là $u_n + v$. Một quả bóng nhẹ hơn nhiều so với quả bóng bên dưới rời đi với tốc độ $u_{n+1} = u_n + e(u_n + v)$, nên $u_{n+1} + v = (1 + e)(u_n + v)$. Bắt đầu từ $u_1 = ev$, lần nảy của quả bóng dưới cùng trên sàn. (b) $(1 + e)^2 - 1 = e(2 + e)$, và với $e = 1$, $2^n - 1$. (c) Giải $(1{,}8)^n - 1 \ge 10$. (d) Hãy nghĩ tới các tỉ số khối lượng, thứ tự của các va chạm, việc căn thẳng hàng và không khí tác dụng lên một quả bóng nhỏ ở trên cùng.
:::

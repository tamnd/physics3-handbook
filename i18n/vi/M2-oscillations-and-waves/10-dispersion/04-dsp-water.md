---
title: Sóng nước
source: content/M2-oscillations-and-waves/10-dispersion/04-dsp-water.md
source_hash: "7a9fa56f"
translator: agent:m1ch13
reviewed_by: ""
---

Sóng trên mặt nước là loại sóng tán sắc quen thuộc nhất. Một đợt sóng lừng dài trên đại dương chạy nhanh hơn một con sóng ngắn do gió, và gợn sóng từ một giọt mưa lan ra theo cách mà sóng trên dây không bao giờ có. Có hai lực kéo một mặt nước bị nâng lên trở về phẳng: trọng lực, và [sức căng mặt ngoài]{.idx} $\gamma_\mathrm{s}$ của nước. Trên nước có độ sâu $h$, sóng có số sóng $k$ có tần số góc
$$ \omega^2 = \left(g k + \frac{\gamma_\mathrm{s} k^3}{\rho}\right)\tanh(k h), $$ {#eq:dsp-water}
trong đó $\rho$ là khối lượng riêng của nước và $g = \const{g}$ [@lighthill2001]. Ở đây ta phát biểu hệ thức này mà không chứng minh. Việc suy ra nó cần đến dòng chảy của nước bên dưới sóng, và tập M5 (Cơ học chất lưu) sẽ suy ra nó. Trong mục này ta dùng nó như một hệ thức tán sắc cho trước và đọc ra vật lí từ nó. Với nước ở $\qty{20}{°C}$ ta lấy $\gamma_\mathrm{s} = \qty{0.0728}{N/m}$ và $\rho = \qty{998}{kg/m^3}$.

Trước hết hãy kiểm tra đơn vị. Thừa số $\tanh(kh)$ là một số thuần túy, vì $kh$ không có đơn vị. Số hạng thứ nhất $gk$ có đơn vị $\mathrm{m/s^2} \cdot \mathrm{m^{-1}} = \mathrm{s^{-2}}$. Số hạng thứ hai có đơn vị $(\mathrm{N/m}) \cdot \mathrm{m^{-3}}/(\mathrm{kg/m^3}) = \mathrm{N/(kg\,m)} = \mathrm{s^{-2}}$. Cả hai đều khớp với $\omega^2$. Hệ thức có ba phần: trọng lực, mạnh nhất với sóng dài; sức căng mặt ngoài, tăng theo $k^3$ và thắng thế với sóng ngắn; và độ sâu, chỉ xuất hiện trong $\tanh(kh)$.

## Nước sâu và nước nông {#sec:dsp-deep-shallow}

@fig:dsp-water-tanh vẽ thừa số $\tanh(kh)$. Với $kh$ nhỏ nó gần bằng $kh$, với $kh$ lớn nó gần bằng 1. Tại $h = \lambda/2$, tức $kh = \pi$, nó đã bằng $0{,}996$. Vậy nước là sâu đối với một sóng khi độ sâu lớn hơn khoảng nửa bước sóng. Khi đó đáy hầu như không ảnh hưởng đến sóng, và
$$ \omega^2 = g k + \frac{\gamma_\mathrm{s} k^3}{\rho} \qquad (kh \gg 1). $$ {#eq:dsp-water-deep}

::: figure fig:dsp-water-tanh {fig=m2-10-water-tanh width=0.9}
Thừa số độ sâu $\tanh(kh)$ của @eq:dsp-water. Đường nét đứt là $kh$, dạng cho nước nông; đường chấm chấm là 1, dạng cho nước sâu. Điểm đánh dấu là $h = \lambda/2$.
:::

Với sóng dài trên [nước nông]{.idx key="sóng nước!nước nông"}, $kh \ll 1$, và $\tanh(kh) \approx kh$. Sóng dài có $k$ nhỏ, nên số hạng sức căng mặt ngoài cũng nhỏ. Khi đó $\omega^2 = g h k^2$, và
$$ \omega = \sqrt{g h}\,k, \qquad v_\mathrm{p} = v_\mathrm{g} = \sqrt{g h} \qquad (kh \ll 1). $$ {#eq:dsp-shallow}
Đây là hệ thức $\omega = vk$ của Chương 6, không có tán sắc. Mọi sóng dài trên nước nông chạy cùng một tốc độ, và tốc độ đó chỉ phụ thuộc vào độ sâu. Tại $kh = 0{,}3$, tức $h = \lambda/21$, thừa số $\tanh(kh)/(kh)$ bằng $0{,}971$, nên tốc độ chỉ lệch khỏi $\sqrt{gh}$ 1,5 phần trăm. "Nông" là tùy theo sóng: đại dương là nước nông đối với một sóng dài hàng trăm kilômét.

::: example ex:dsp-tsunami (Tốc độ của sóng thần)
Một trận động đất dưới biển nâng đáy của một đại dương sâu $\qty{4000}{m}$, và một sóng thần có chu kì khoảng 20 phút lan ra. Tìm tốc độ của nó, và kiểm tra rằng nó là sóng trên nước nông.

*Ước lượng.* $gh \approx \qty{10}{m/s^2} \times \qty{4000}{m} = \qty{40000}{m^2/s^2}$, nên $v \approx \qty{200}{m/s}$, bằng tốc độ của một máy bay chở khách.

*Lời giải.* Giả sử nước nông. Theo @eq:dsp-shallow,
$$ v = \sqrt{g h} = \sqrt{\const{g} \times \qty{4000}{m}} = \qty{198}{m/s} = \qty{713}{km/h}. $$
Với chu kì $T = \qty{1200}{s}$, bước sóng là $\lambda = vT = \qty{238}{km}$, và $kh = 2\pi h/\lambda = 0{,}106$.

*Kiểm tra.* $kh \ll 1$, nên giả thiết đúng: @eq:dsp-water đầy đủ chỉ làm tốc độ thay đổi theo thừa số $\sqrt{\tanh(kh)/(kh)} = 0{,}998$. Gần bờ sóng chậm lại, như @fig:dsp-tsunami-depth cho thấy: $\qty{31.3}{m/s}$ ở độ sâu $\qty{100}{m}$ và $\qty{9.9}{m/s}$ ở $\qty{10}{m}$. Phần sau của sóng, vẫn ở chỗ nước sâu hơn, đuổi kịp phần trước, và sóng dâng cao lên.
:::

::: figure fig:dsp-tsunami-depth {fig=m2-10-tsunami-depth width=0.9}
Tốc độ $\sqrt{gh}$ của sóng dài theo độ sâu. (a) Ngoài đại dương. (b) Gần bờ, với thang độ sâu nhỏ hơn 60 lần.
:::

@fig:dsp-water-regimes là bản đồ các vùng mà mỗi giới hạn đúng. Sóng ở nước sâu khi nằm phía trên dải, và ở nước nông khi nằm phía dưới dải. Cùng một đợt sóng lừng có thể ở nước sâu ngoài đại dương và ở nước nông gần bãi biển.

::: figure fig:dsp-water-regimes {fig=m2-10-water-regimes width=0.9}
Các loại sóng nước theo bước sóng và độ sâu. Dải tô đậm nằm giữa $h = \lambda/2$ và $h = \lambda/21$: phía trên nó nước là sâu đối với sóng, phía dưới nó nước là nông. Sóng ngắn hơn $\qty{1.71}{cm}$ là sóng mao dẫn. Các điểm là một sóng thần ngoài đại dương, một đợt sóng lừng chu kì $\qty{10}{s}$ ngoài đại dương và gần bãi biển, và một gợn sóng dài $\qty{1}{cm}$ trên mặt ao.
:::

## Sóng trọng lực và sóng mao dẫn {#sec:dsp-gravity-capillary}

Ở nước sâu, @eq:dsp-water-deep có hai số hạng. Số hạng trọng lực $gk$ thắng thế khi $k$ nhỏ, còn số hạng sức căng mặt ngoài $\gamma_\mathrm{s}k^3/\rho$ thắng thế khi $k$ lớn. Chúng bằng nhau tại
$$ k_\mathrm{c} = \sqrt{\frac{\rho g}{\gamma_\mathrm{s}}} = \qty{367}{rad/m}, \qquad \lambda_\mathrm{c} = 2\pi\sqrt{\frac{\gamma_\mathrm{s}}{\rho g}} = \qty{1.71}{cm}. $$ {#eq:dsp-crossover}
Sóng dài hơn $\lambda_\mathrm{c}$ nhiều là [sóng trọng lực]{.idx key="sóng nước!sóng trọng lực"}, với $\omega^2 = gk$. **Sóng mao dẫn** là sóng nước ngắn hơn $\lambda_\mathrm{c}$ nhiều, nên chính sức căng mặt ngoài, chứ không phải trọng lực, kéo mặt nước trở lại. Với nó $\omega^2 = \gamma_\mathrm{s}k^3/\rho$. Những [gợn sóng]{.idx} nhỏ mà gió nhẹ tạo ra trên mặt ao, và các vòng tròn quanh một giọt nước rơi, là sóng mao dẫn. @fig:dsp-water-relation vẽ @eq:dsp-water trên thang logarit, ở đó mỗi giới hạn là một đường thẳng.

::: figure fig:dsp-water-relation {fig=m2-10-water-relation width=0.9 interactive=dsp-water-relation}
@eq:dsp-water cho nước sâu $\qty{10}{m}$, trên thang logarit. Đường chấm chấm là dạng nước nông @eq:dsp-shallow, đường nét đứt là dạng nước sâu @eq:dsp-water-deep. Hệ số góc của đường cong là 1 với nước nông, $1/2$ với sóng trọng lực và $3/2$ với sóng mao dẫn.
:::

::: derivation der:dsp-gravity-group (Vận tốc nhóm của sóng trọng lực và sóng mao dẫn)
Với sóng trọng lực trên nước sâu, $\omega = \sqrt{gk}$. Khi đó
$$ v_\mathrm{p} = \frac{\omega}{k} = \sqrt{\frac{g}{k}}, \qquad v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{1}{2}\sqrt{\frac{g}{k}} = \frac{v_\mathrm{p}}{2}. $$ {#eq:dsp-gravity-group}
Với sóng mao dẫn, $\omega = \sqrt{\gamma_\mathrm{s}/\rho}\,k^{3/2}$. Khi đó
$$ v_\mathrm{p} = \sqrt{\frac{\gamma_\mathrm{s}k}{\rho}}, \qquad v_\mathrm{g} = \frac{3}{2}\sqrt{\frac{\gamma_\mathrm{s}}{\rho}}\,k^{1/2} = \frac{3}{2}\,v_\mathrm{p}. $$ {#eq:dsp-capillary-group}
Cả hai kết quả là trường hợp riêng của một quy tắc: nếu $\omega \propto k^p$ thì $v_\mathrm{g} = p\,v_\mathrm{p}$.
:::

::: lean der:dsp-gravity-group
Lean kiểm tra quy tắc ở dòng cuối: với $k > 0$ và mọi $c$ và $p$ thực, hàm $ck^p$ có đạo hàm $p\,(ck^p/k)$, nên $v_\mathrm{g} = p\,v_\mathrm{p}$. Nó cũng kiểm tra trực tiếp @eq:dsp-gravity-group: với $g > 0$, đạo hàm của $\sqrt{gk}$ là $\sqrt{gk}/(2k)$. Sóng mao dẫn là quy tắc với $p = 3/2$.
:::

Vậy một nhóm sóng trọng lực đi với tốc độ bằng một nửa tốc độ của các đỉnh sóng trong nó. Trong một nhóm sóng tạo ra khi ném hòn đá xuống hồ, các đỉnh sóng mới xuất hiện ở phía sau nhóm, chạy về phía trước xuyên qua nhóm rồi biến mất ở phía trước. Một nhóm sóng mao dẫn thì ngược lại: các đỉnh sóng xuất hiện ở phía trước và chạy lùi về sau. @sec:dsp-swell-speed dùng @eq:dsp-gravity-group cho sóng lừng của đại dương.

::: example ex:dsp-deep-swell (Sóng lừng chu kì 10 giây)
Một đợt sóng lừng ngoài khơi có chu kì $T = \qty{10}{s}$. Tìm bước sóng, vận tốc pha và vận tốc nhóm của nó.

*Ước lượng.* Với sóng trọng lực trên nước sâu, $v_\mathrm{p} = g/\omega = gT/(2\pi) \approx \qty{10}{m/s^2} \times \qty{10}{s}/6 \approx \qty{16}{m/s}$.

*Lời giải.* $\omega = 2\pi/T = \qty{0.628}{rad/s}$. Từ $\omega^2 = gk$, $k = \omega^2/g = \qty{0.0402}{rad/m}$, nên $\lambda = 2\pi/k = \qty{156}{m}$. Khi đó
$$ v_\mathrm{p} = \frac{\omega}{k} = \qty{15.6}{m/s}, \qquad v_\mathrm{g} = \frac{v_\mathrm{p}}{2} = \qty{7.8}{m/s}. $$

*Kiểm tra.* Sóng này dài hơn $\qty{1.71}{cm}$ rất nhiều: số hạng sức căng mặt ngoài chỉ bằng $\gamma_\mathrm{s}k^2/(\rho g) = 1{,}2 \times 10^{-8}$ lần số hạng trọng lực. Nước là sâu đối với sóng này khi $h > \lambda/2 = \qty{78}{m}$, điều này đúng ngoài đại dương.
:::

## Những sóng nước chậm nhất {#sec:dsp-min-speed}

Vận tốc pha của sóng trọng lực giảm khi $k$ tăng, còn vận tốc pha của sóng mao dẫn thì tăng. Vì vậy vận tốc pha trên nước sâu có một [giá trị nhỏ nhất]{.idx key="vận tốc pha!nhỏ nhất, của sóng nước"} ở giữa hai vùng. @fig:dsp-water-speeds vẽ cả hai vận tốc theo bước sóng.

::: figure fig:dsp-water-speeds {fig=m2-10-water-speeds width=0.9}
Vận tốc pha và vận tốc nhóm trên nước sâu, @eq:dsp-water-deep, theo bước sóng trên thang logarit. Vận tốc pha có giá trị nhỏ nhất tại $\lambda_\mathrm{c} = \qty{1.71}{cm}$, nơi hai đường cong cắt nhau.
:::

::: derivation der:dsp-min-speed (Vận tốc pha nhỏ nhất của sóng nước)
Chia @eq:dsp-water-deep cho $k^2$:
$$ v_\mathrm{p}^2 = \frac{g}{k} + \frac{\gamma_\mathrm{s}k}{\rho}. $$
Số hạng thứ nhất giảm, số hạng thứ hai tăng theo $k$. Cho đạo hàm bằng không:
$$ \frac{\mathrm{d}(v_\mathrm{p}^2)}{\mathrm{d}k} = -\frac{g}{k^2} + \frac{\gamma_\mathrm{s}}{\rho} = 0, \qquad k = \sqrt{\frac{\rho g}{\gamma_\mathrm{s}}} = k_\mathrm{c}. $$
Vậy cực tiểu nằm đúng tại điểm giao của @eq:dsp-crossover, nơi hai số hạng bằng nhau, mỗi số hạng bằng $g/k_\mathrm{c} = \sqrt{g\gamma_\mathrm{s}/\rho}$. Khi đó
$$ v_\mathrm{min} = \left(\frac{4 g\gamma_\mathrm{s}}{\rho}\right)^{1/4}. $$ {#eq:dsp-min-speed}
Tại cực tiểu, vận tốc nhóm bằng vận tốc pha. Từ $\omega = k v_\mathrm{p}$, $v_\mathrm{g} = v_\mathrm{p} + k\,\mathrm{d}v_\mathrm{p}/\mathrm{d}k$, và số hạng cuối bằng không tại nơi $v_\mathrm{p}$ cực tiểu.
:::

::: example ex:dsp-ripple-minimum (Gợn sóng chậm nhất)
Tìm vận tốc pha nhỏ nhất của sóng trên nước sâu ở $\qty{20}{°C}$, bước sóng và tần số tương ứng.

*Ước lượng.* $g\gamma_\mathrm{s}/\rho \approx \qty{10}{m/s^2} \times \qty{0.07}{N/m}/(\qty{1000}{kg/m^3}) = \qty{7e-4}{m^3/s^4}$. Bốn lần giá trị này vào khoảng $3 \times 10^{-3}$, và căn bậc bốn của nó vào khoảng $0{,}23$. Vậy $v_\mathrm{min} \approx \qty{0.23}{m/s}$.

*Lời giải.* Theo @eq:dsp-min-speed,
$$ v_\mathrm{min} = \left(\frac{4 \times \const{g} \times \qty{0.0728}{N/m}}{\qty{998}{kg/m^3}}\right)^{1/4} = \qty{0.231}{m/s}. $$
Nó xảy ra tại $\lambda_\mathrm{c} = \qty{1.71}{cm}$, nên tần số là $f = v_\mathrm{min}/\lambda_\mathrm{c} = \qty{13.5}{Hz}$.

*Kiểm tra.* Tại điểm này hai số hạng của $v_\mathrm{p}^2$ bằng nhau, với $k_\mathrm{c} = \qty{367}{rad/m}$, mỗi số hạng bằng $g/k_\mathrm{c} = \qty{0.0268}{m^2/s^2}$, và $\sqrt{2 \times 0{,}0268} = 0{,}231$. Một que mảnh cắm yên trong dòng nước chảy chậm hơn $\qty{0.23}{m/s}$ không tạo ra hình sóng đứng yên nào, vì không sóng nước nào có thể đứng yên khi ngược một dòng chảy chậm như vậy. Trong dòng chảy nhanh hơn, que tạo ra sóng mao dẫn ngắn ở phía thượng lưu và sóng trọng lực dài ở phía hạ lưu.
:::

::: check chk:dsp-water
1. Với sóng có bước sóng $\qty{10}{m}$, nước sâu $\qty{2}{m}$ là nước nông, nước sâu, hay ở giữa?
2. Vì sao sóng thần chạy cùng một tốc độ dù chu kì của nó là bao nhiêu, còn sóng lừng thì không?
3. Một nhóm gợn sóng ngắn có bước sóng $\qty{5}{mm}$ chạy trên mặt ao. Các đỉnh sóng của nó chạy về phía trước xuyên qua nhóm hay lùi về sau?
:::

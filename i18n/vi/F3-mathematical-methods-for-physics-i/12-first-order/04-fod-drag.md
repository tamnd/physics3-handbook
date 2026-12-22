---
title: Lực cản và tốc độ giới hạn
source: content/F3-mathematical-methods-for-physics-i/12-first-order/04-fod-drag.md
source_hash: "2c5e4a28"
translator: agent
reviewed_by: ""
---

Một hòn đá thả từ một cây cầu rơi ngày càng nhanh, nhưng một giọt mưa, một tờ giấy lọc cà phê hay một người nhảy dù sớm rơi với một tốc độ đều. Không khí đẩy ngược lại một vật đang chuyển động, và lực đẩy đó tăng theo tốc độ cho tới khi nó cân bằng với trọng lượng. Khi đó định luật thứ hai của Newton cho một phương trình cấp một cho tốc độ, tuyến tính hay không tùy theo cách lực cản tăng.

## Hai định luật của lực cản

Một vật khối lượng $m$ rơi với tốc độ $v$ trong không khí đứng yên chịu trọng lượng $mg$ hướng xuống và lực cản $F(v)$ hướng lên (@fig:fod-filter), nên $m\,\mathrm{d}v/\mathrm{d}t = mg - F(v)$. Hai dạng của $F$ bao gồm phần lớn các trường hợp. Với một vật nhỏ chuyển động chậm trong một chất lưu nhớt, như một giọt sương mù, lực cản tỉ lệ với tốc độ, $F = bv$; với một quả cầu bán kính $r$ trong một chất lưu có độ nhớt $\eta$, định luật Stokes cho $b = 6\pi\eta r$. Với một vật lớn hơn hay nhanh hơn, lực cản đến từ không khí mà vật đẩy sang bên, và nó tăng theo bình phương của tốc độ:
$$ F = cv^2 , \qquad c = \tfrac12 C_\mathrm{d}\,\rho_\mathrm{air}A , $$
với diện tích $A$ mà vật hướng về dòng chảy, khối lượng riêng của không khí $\rho_\mathrm{air}$, và một hệ số cản $C_\mathrm{d}$ gần 1 cho một vật cùn. Con số quyết định giữa hai dạng là số Reynolds $\rho_\mathrm{air}vd/\eta$ của một vật kích thước $d$: định luật tuyến tính đúng khi số này nhỏ hơn 1 nhiều, và định luật bình phương cho các giá trị từ khoảng $10^3$ tới $10^5$. Một tờ giấy lọc cà phê \qty{0.10}{m} ở \qty{1.2}{m/s} trong không khí có $\eta = \qty{1.8e-5}{Pa.s}$ có số Reynolds khoảng 8000.

Với lực cản tuyến tính, phương trình $\mathrm{d}v/\mathrm{d}t = g - (b/m)v$ là phương trình RC @eq:fod-rc với các chữ cái khác. Từ trạng thái nghỉ,
$$ v = v_\mathrm{t}\left(1 - e^{-t/\tau}\right) , \qquad v_\mathrm{t} = \frac{mg}{b} , \quad \tau = \frac{m}{b} = \frac{v_\mathrm{t}}{g} . $$ {#eq:fod-linear-drag}
*Tốc độ giới hạn* $v_\mathrm{t}$ là tốc độ tại đó lực cản bằng trọng lượng, và hằng số thời gian $v_\mathrm{t}/g$ là thời gian mà rơi tự do cần để đạt tới tốc độ đó.

## Lực cản bậc hai

Với $F = cv^2$ tốc độ tuân theo
$$ \frac{\mathrm{d}v}{\mathrm{d}t} = g\left(1 - \frac{v^2}{v_\mathrm{t}^2}\right) , \qquad v_\mathrm{t} = \sqrt{\frac{mg}{c}} . $$ {#eq:fod-quadratic-drag}
Bình phương làm phương trình phi tuyến, nhưng nó tách biến được. Với một vật thả từ trạng thái nghỉ, tốc độ luôn dưới $v_\mathrm{t}$, vì $v = v_\mathrm{t}$ là một nghiệm hằng mà không nghiệm nào khác có thể cắt qua, và với $w = v/v_\mathrm{t}$, @eq:fod-separation cho
$$ \int_0^{w} \frac{\mathrm{d}w'}{1 - w'^2} = \frac{gt}{v_\mathrm{t}} . $$
Phân tích thành phân thức đơn giản tách hàm dưới dấu tích phân thành $\tfrac12\bigl(1/(1 - w') + 1/(1 + w')\bigr)$, và tích phân là $\tfrac12\ln\bigl((1 + w)/(1 - w)\bigr)$, hàm ngược của tang hyperbolic, $\operatorname{artanh} w$. Vậy
$$ v(t) = v_\mathrm{t}\tanh\frac{gt}{v_\mathrm{t}} . $$ {#eq:fod-tanh}
Trong thời gian ngắn, $\tanh x \approx x$ và $v \approx gt$: lực cản còn nhỏ, và vật rơi tự do. Trong thời gian dài, $\tanh x \to 1$. Tốc độ đạt phần $w$ của $v_\mathrm{t}$ tại thời điểm $(v_\mathrm{t}/g)\operatorname{artanh} w$; với $w = 0{,}95$ thời điểm đó là $1{,}832\,v_\mathrm{t}/g$, sớm hơn $(v_\mathrm{t}/g)\ln 20 = 2{,}996\,v_\mathrm{t}/g$ của lực cản tuyến tính có cùng tốc độ giới hạn. Định luật bình phương yếu ở tốc độ thấp, nên vật rơi gần như tự do lâu hơn rồi chững lại sớm hơn (@fig:fod-drag a).

Quãng đường rơi là tích phân của tốc độ. Tích phân của $\tanh x$ là $\ln\cosh x$, nên
$$ z(t) = \frac{v_\mathrm{t}^2}{g}\,\ln\cosh\frac{gt}{v_\mathrm{t}} . $$ {#eq:fod-drag-distance}
Trong thời gian dài $\cosh x \approx e^x/2$, và $z \approx v_\mathrm{t}t - (v_\mathrm{t}^2/g)\ln 2$: vật chuyển động như thể nó đã có tốc độ giới hạn ngay từ đầu, nhưng chậm sau $(v_\mathrm{t}^2/g)\ln 2$ (@fig:fod-drag b).

::: figure fig:fod-drag {fig=f3-12-drag width=1 interactive=terminal-speed}
Sự rơi của tờ giấy lọc cà phê của @ex:fod-filter từ trạng thái nghỉ, với $v_\mathrm{t} = \qty{1.20}{m/s}$. (a) Tốc độ: rơi tự do (nét đứt), lực cản tuyến tính @eq:fod-linear-drag, và lực cản bậc hai @eq:fod-tanh (màu nhấn), cả hai có cùng tốc độ giới hạn (mức nét đứt). Các chấm đánh dấu 95 phần trăm của $v_\mathrm{t}$, tại \qty{0.224}{s} với lực cản bậc hai và \qty{0.366}{s} với lực cản tuyến tính. (b) Quãng đường rơi với lực cản bậc hai, @eq:fod-drag-distance, đường thẳng của nó ở thời gian dài (nét đứt) và đường $v_\mathrm{t}t$ (nét chấm), cao hơn \qty{0.102}{m}. Trong hình động, các thanh trượt đặt khối lượng và lực cản.
:::

::: figure fig:fod-filter {fig=f3-12-filter width=0.5}
Trọng lượng $mg$ và lực cản $cv^2$ lên một tờ giấy lọc cà phê đang rơi tại ba thời điểm: lúc thả lực cản bằng không; tại $0{,}7\,v_\mathrm{t}$ nó bằng $0{,}49\,mg$; tại $v_\mathrm{t}$ nó bằng trọng lượng, và tờ giấy lọc rơi với một tốc độ đều.
:::

::: example ex:fod-filter (Một tờ giấy lọc cà phê đang rơi)
Một tờ giấy lọc cà phê khối lượng \qty{0.90}{g} được thả từ trạng thái nghỉ, đáy xuống trước (@fig:fod-filter). Nó đi qua một vạch thấp hơn điểm thả \qty{0.30}{m}, và một vạch thứ hai thấp hơn \qty{1.20}{m} sau đó \qty{1.00}{s}. Tìm tốc độ giới hạn của nó, hằng số cản $c$, thời gian để đạt 95 phần trăm tốc độ giới hạn, và quãng đường nó đã rơi tới lúc đó.

*Ước lượng.* Nếu tờ giấy lọc rơi với tốc độ đều giữa hai vạch, $v_\mathrm{t} = \qty{1.20}{m/s}$. Rơi tự do sẽ đạt tốc độ đó trong $v_\mathrm{t}/g = \qty{0.12}{s}$, và với lực cản thì lâu hơn vài lần, vài phần mười giây.

*Tốc độ giới hạn.* $v_\mathrm{t} = \qty{1.20}{m}/\qty{1.00}{s} = \qty{1.20}{m/s}$. Phép kiểm tra ở dưới cho thấy tờ giấy lọc đã gần tốc độ này tại vạch thứ nhất.

*Hằng số cản.* Với $g = \const{g}$, $c = mg/v_\mathrm{t}^2 = (\qty{9.0e-4}{kg})(\const{g})/(\qty{1.20}{m/s})^2 = \qty{6.131e-3}{kg/m}$.

*Thời gian.* Với $v_\mathrm{t}/g = \qty{0.12232}{s}$ và $\operatorname{artanh} 0{,}95 = 1{,}83178$, thời gian là $t_{95} = \qty{0.2241}{s}$.

*Quãng đường.* Theo @eq:fod-drag-distance, $z = (v_\mathrm{t}^2/g)\ln\cosh 1{,}83178 = \qty{0.14679}{m} \times 1{,}16395 = \qty{0.1709}{m}$.

*Kiểm tra.* Tại vạch thứ nhất, $\ln\cosh(gt/v_\mathrm{t}) = \qty{0.30}{m}/\qty{0.14679}{m} = 2{,}0437$, nên $\cosh = 7{,}720$ và $\tanh = 0{,}9916$: ở đó tờ giấy lọc cách $v_\mathrm{t}$ không tới 1 phần trăm, và thời gian giữa hai vạch đo được $v_\mathrm{t}$. Lực cản tuyến tính có cùng tốc độ giới hạn sẽ cần \qty{0.3665}{s} để đạt 95 phần trăm. Đơn vị của $c$ là đơn vị của một lực chia cho bình phương của một tốc độ, $\unit{N}/(\unit{m/s})^2 = \unit{kg/m}$.
:::

Một vật nặng hơn có cùng hình dạng rơi nhanh hơn ở cuối, theo $\sqrt{m}$: hai tờ giấy lọc lồng vào nhau đạt $\sqrt2 \times \qty{1.20}{m/s} = \qty{1.70}{m/s}$. Một hòn đá có tốc độ giới hạn vài chục mét trên giây, và trên chiều cao của một cây cầu nó hầu như không cảm thấy lực cản; đó là lí do một hòn đá và một tờ giấy chỉ rơi như nhau ở nơi không có không khí.

::: check chk:fod-drag
1. Đơn vị của $b$ trong $F = bv$ và của $c$ trong $F = cv^2$ là gì?
2. Một quả bóng có tốc độ giới hạn \qty{30}{m/s}. Rơi tự do cần bao lâu để đạt tốc độ đó?
3. Tốc độ giới hạn thay đổi theo thừa số nào nếu khối lượng lớn gấp bốn lần và hình dạng giữ nguyên, với lực cản bậc hai? Với lực cản tuyến tính?
4. Vì sao đường cong của lực cản tuyến tính trong @fig:fod-drag a nằm dưới đường cong của lực cản bậc hai tại mọi thời điểm, dù cả hai có cùng tốc độ giới hạn?
:::

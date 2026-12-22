---
title: Lực cản và tốc độ giới hạn
source: content/F3-mathematical-methods-for-physics-i/12-first-order/04-fod-drag.md
source_hash: "8b6a4242"
translator: agent
reviewed_by: ""
---

Một hòn đá thả từ một cây cầu rơi ngày càng nhanh, nhưng một giọt mưa, một tờ giấy lọc cà phê hay một người nhảy dù chẳng bao lâu đã rơi với tốc độ đều. Không khí đẩy ngược lại vật đang chuyển động, và lực đẩy đó tăng theo tốc độ cho tới khi nó cân bằng với trọng lực. Sau bao lâu thì điều đó xảy ra, và tới lúc ấy vật đã rơi được bao xa? Định luật 2 Newton trả lời bằng một phương trình cấp một cho tốc độ. Phương trình này tuyến tính hay không là tùy cách lực cản tăng.

## Hai định luật của lực cản

Một vật khối lượng $m$ rơi với tốc độ $v$ trong không khí đứng yên. Nó chịu trọng lực $mg$ hướng xuống và lực cản $F(v)$ hướng lên (@fig:fod-filter), nên $m\,\mathrm{d}v/\mathrm{d}t = mg - F(v)$. Hai dạng của $F$ là đủ cho phần lớn các trường hợp. Một vật nhỏ chuyển động chậm trong chất lưu nhớt, như một giọt sương mù, chịu lực cản tỉ lệ với tốc độ, $F = bv$. Với một quả cầu bán kính $r$ trong chất lưu có độ nhớt $\eta$, theo định luật Stokes, $b = 6\pi\eta r$. Một vật lớn hơn hay nhanh hơn phải đẩy không khí sang bên, và lực cản tăng theo bình phương của tốc độ:
$$ F = cv^2 , \qquad c = \tfrac12 C_\mathrm{d}\,\rho_\text{kk}A , $$
với diện tích $A$ mà vật chắn dòng khí, khối lượng riêng của không khí $\rho_\text{kk}$, và hệ số cản $C_\mathrm{d}$ gần 1 cho một vật có mặt trước tù. Số Reynolds $\rho_\text{kk}vd/\eta$ của một vật kích thước $d$ cho biết phải dùng dạng nào. Định luật tuyến tính đúng khi số này nhỏ hơn 1 nhiều, còn định luật bình phương đúng khi nó từ khoảng $10^3$ tới $10^5$. Một tờ giấy lọc cà phê \qty{0.10}{m} ở \qty{1.2}{m/s} trong không khí có $\eta = \qty{1.8e-5}{Pa.s}$ có số Reynolds khoảng 8000.

Với lực cản tuyến tính, phương trình $\mathrm{d}v/\mathrm{d}t = g - (b/m)v$ là phương trình RC @eq:fod-rc, chỉ khác các chữ. Khi vật bắt đầu từ trạng thái nghỉ,
$$ v = v_\mathrm{t}\left(1 - e^{-t/\tau}\right) , \qquad v_\mathrm{t} = \frac{mg}{b} , \quad \tau = \frac{m}{b} = \frac{v_\mathrm{t}}{g} . $$ {#eq:fod-linear-drag}
*Tốc độ giới hạn* $v_\mathrm{t}$ là tốc độ mà ở đó lực cản bằng trọng lượng. Hằng số thời gian $v_\mathrm{t}/g$ là thời gian để vật rơi tự do đạt tốc độ đó.

## Lực cản bậc hai

Với $F = cv^2$ tốc độ tuân theo
$$ \frac{\mathrm{d}v}{\mathrm{d}t} = g\left(1 - \frac{v^2}{v_\mathrm{t}^2}\right) , \qquad v_\mathrm{t} = \sqrt{\frac{mg}{c}} . $$ {#eq:fod-quadratic-drag}
Vì có bình phương nên phương trình là phi tuyến, nhưng nó tách biến được. Hằng số $v = v_\mathrm{t}$ là một nghiệm, và không nghiệm nào khác cắt qua được nó. Vậy một vật thả từ trạng thái nghỉ luôn có tốc độ dưới $v_\mathrm{t}$. Đặt $w = v/v_\mathrm{t}$, từ @eq:fod-separation ta được
$$ \int_0^{w} \frac{\mathrm{d}w'}{1 - w'^2} = \frac{gt}{v_\mathrm{t}} . $$
Tách hàm dưới dấu tích phân thành các phân thức đơn giản: $\tfrac12\bigl(1/(1 - w') + 1/(1 + w')\bigr)$. Khi đó tích phân là $\tfrac12\ln\bigl((1 + w)/(1 - w)\bigr)$, tức là $\operatorname{artanh} w$, hàm ngược của tang hyperbolic. Vậy
$$ v(t) = v_\mathrm{t}\tanh\frac{gt}{v_\mathrm{t}} . $$ {#eq:fod-tanh}
Lúc đầu $\tanh x \approx x$ và $v \approx gt$: lực cản còn nhỏ, và vật rơi gần như tự do. Về sau $\tanh x \to 1$, và tốc độ là $v_\mathrm{t}$. Tốc độ đạt phần $w$ của $v_\mathrm{t}$ tại thời điểm $(v_\mathrm{t}/g)\operatorname{artanh} w$. Với $w = 0{,}95$ thời điểm đó là $1{,}832\,v_\mathrm{t}/g$. Lực cản tuyến tính có cùng tốc độ giới hạn thì cần lâu hơn, $(v_\mathrm{t}/g)\ln 20 = 2{,}996\,v_\mathrm{t}/g$. Ở tốc độ thấp lực cản bình phương còn yếu, nên vật rơi gần như tự do lâu hơn rồi đạt tốc độ đều sớm hơn (@fig:fod-drag a).

Quãng đường rơi là tích phân của tốc độ. Tích phân của $\tanh x$ là $\ln\cosh x$, nên
$$ z(t) = \frac{v_\mathrm{t}^2}{g}\,\ln\cosh\frac{gt}{v_\mathrm{t}} . $$ {#eq:fod-drag-distance}
Sau một thời gian dài $\cosh x \approx e^x/2$, và $z \approx v_\mathrm{t}t - (v_\mathrm{t}^2/g)\ln 2$. Khi đó vật chuyển động như thể nó đã có tốc độ giới hạn ngay từ đầu, nhưng ở sau một quãng $(v_\mathrm{t}^2/g)\ln 2$ (@fig:fod-drag b).

::: figure fig:fod-drag {fig=f3-12-drag width=1 interactive=terminal-speed}
Sự rơi của tờ giấy lọc cà phê của @ex:fod-filter từ trạng thái nghỉ, với $v_\mathrm{t} = \qty{1.20}{m/s}$. (a) Tốc độ: rơi tự do (nét đứt), lực cản tuyến tính @eq:fod-linear-drag, và lực cản bậc hai @eq:fod-tanh (màu nhấn), cả hai có cùng tốc độ giới hạn (mức nét đứt). Các chấm đánh dấu 95 phần trăm của $v_\mathrm{t}$, tại \qty{0.224}{s} với lực cản bậc hai và \qty{0.366}{s} với lực cản tuyến tính. (b) Quãng đường rơi với lực cản bậc hai, @eq:fod-drag-distance, đường thẳng của nó ở thời gian dài (nét đứt) và đường $v_\mathrm{t}t$ (nét chấm), cao hơn \qty{0.102}{m}.
:::

::: figure fig:fod-filter {fig=f3-12-filter width=0.5}
Trọng lực $mg$ và lực cản $cv^2$ tác dụng lên một tờ giấy lọc cà phê đang rơi tại ba thời điểm: lúc thả lực cản bằng không; tại $0{,}7\,v_\mathrm{t}$ nó bằng $0{,}49\,mg$; tại $v_\mathrm{t}$ nó bằng trọng lượng, và tờ giấy lọc rơi với một tốc độ đều.
:::

::: example ex:fod-filter (Một tờ giấy lọc cà phê đang rơi)
Một tờ giấy lọc cà phê khối lượng \qty{0.90}{g} được thả từ trạng thái nghỉ, đáy xuống trước (@fig:fod-filter). Nó đi qua một vạch thấp hơn điểm thả \qty{0.30}{m}, và một vạch thứ hai thấp hơn \qty{1.20}{m} sau đó \qty{1.00}{s}. Tìm tốc độ giới hạn và hằng số cản $c$. Sau bao lâu nó đạt 95 phần trăm tốc độ giới hạn, và tới lúc đó nó đã rơi được bao xa?

*Ước lượng.* Nếu tờ giấy lọc rơi với tốc độ đều giữa hai vạch, $v_\mathrm{t} = \qty{1.20}{m/s}$. Rơi tự do sẽ đạt tốc độ đó sau $v_\mathrm{t}/g = \qty{0.12}{s}$. Có lực cản thì lâu hơn, vài phần mười giây.

*Tốc độ giới hạn.* $v_\mathrm{t} = \qty{1.20}{m}/\qty{1.00}{s} = \qty{1.20}{m/s}$. Phép kiểm tra ở dưới cho thấy tờ giấy lọc đã gần tốc độ này tại vạch thứ nhất.

*Hằng số cản.* Với $g = \const{g}$, $c = mg/v_\mathrm{t}^2 = (\qty{9.0e-4}{kg})(\const{g})/(\qty{1.20}{m/s})^2 = \qty{6.131e-3}{kg/m}$.

*Thời gian.* Với $v_\mathrm{t}/g = \qty{0.12232}{s}$ và $\operatorname{artanh} 0{,}95 = 1{,}83178$, thời gian là $t_{95} = \qty{0.2241}{s}$.

*Quãng đường.* Theo @eq:fod-drag-distance, $z = (v_\mathrm{t}^2/g)\ln\cosh 1{,}83178 = \qty{0.14679}{m} \times 1{,}16395 = \qty{0.1709}{m}$.

*Kiểm tra.* Tại vạch thứ nhất, $\ln\cosh(gt/v_\mathrm{t}) = \qty{0.30}{m}/\qty{0.14679}{m} = 2{,}0437$, nên $\cosh = 7{,}720$ và $\tanh = 0{,}9916$: ở đó tờ giấy lọc cách $v_\mathrm{t}$ không tới 1 phần trăm, và thời gian giữa hai vạch đo được $v_\mathrm{t}$. Lực cản tuyến tính có cùng tốc độ giới hạn sẽ cần \qty{0.3665}{s} để đạt 95 phần trăm. Đơn vị của $c$ là đơn vị của một lực chia cho bình phương của một tốc độ, $\unit{N}/(\unit{m/s})^2 = \unit{kg/m}$.
:::

Một vật nặng hơn có cùng hình dạng thì có tốc độ giới hạn lớn hơn, tỉ lệ với $\sqrt{m}$. Hai tờ giấy lọc lồng vào nhau đạt $\sqrt2 \times \qty{1.20}{m/s} = \qty{1.70}{m/s}$. Một hòn đá có tốc độ giới hạn vài chục mét trên giây, và khi rơi từ một cây cầu nó hầu như không chịu ảnh hưởng của lực cản. Vì thế một hòn đá và một tờ giấy chỉ rơi như nhau ở nơi không có không khí.

::: check chk:fod-drag
1. Đơn vị của $b$ trong $F = bv$ và của $c$ trong $F = cv^2$ là gì?
2. Một quả bóng có tốc độ giới hạn \qty{30}{m/s}. Nếu rơi tự do, nó cần bao lâu để đạt tốc độ đó?
3. Nếu khối lượng lớn gấp bốn lần và hình dạng giữ nguyên, tốc độ giới hạn tăng mấy lần với lực cản bậc hai? Với lực cản tuyến tính?
4. Vì sao đường cong của lực cản tuyến tính trong @fig:fod-drag a nằm dưới đường cong của lực cản bậc hai tại mọi thời điểm, dù cả hai có cùng tốc độ giới hạn?
:::

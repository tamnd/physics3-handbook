---
title: Chuyển động ném trong không khí
source: content/M1-mechanics/02-motion-in-space/04-projectiles-in-air.md
source_hash: "4fea7aa9"
translator: agent:m1ch02
reviewed_by: ""
---

Ném một quả bóng bàn với tốc độ $\qty{20}{m/s}$ theo góc 45°. Theo công thức của @der:projectile-range, nó phải chạm đất ở cách $\qty{40.8}{m}$, nhưng thực ra nó rơi ở cách chưa đến $\qty{10}{m}$. Không khí đẩy mọi vật chuyển động trong nó, và với một quả bóng nhẹ ở tốc độ này, lực đẩy ấy lớn hơn trọng lượng của bóng. Mục này đưa không khí vào mô hình của @sec:projectiles. Ta giải chính xác một định luật về lực cản, và giải định luật thứ hai bằng máy tính. Sau đó ta xem không khí làm thay đổi hình dạng của đường đi và góc ném tốt nhất ra sao.

## Một mô hình của không khí {#sec:drag-model}

Đạp xe thật nhanh vào một ngày lặng gió, bạn cảm thấy không khí đẩy mình lại. Tác dụng đẩy này ngược chiều với vận tốc của bạn, và tăng theo tốc độ. Chương 3 gọi một tác dụng đẩy như vậy là lực, và Chương 4 nghiên cứu kĩ lực cản. Ở đây ta chỉ cần gia tốc mà không khí truyền cho vật. Hai định luật đơn giản mô tả tốt gia tốc này trong hai miền khác nhau của kích thước và tốc độ.

::: model mod:air-drag (Lực cản tuyến tính và lực cản bậc hai)
Một vật chuyển động trong không khí đứng yên với vận tốc $\mathbf{v}$ và tốc độ $v$. Gia tốc của nó là $\mathbf{g}$ cộng với một phần do không khí, hướng ngược với $\mathbf{v}$. Độ lớn của phần này tăng theo tốc độ, theo một trong hai cách:

$$ \mathbf{a} = \mathbf{g} - \frac{g}{v_t}\,\mathbf{v} \quad \text{(lực cản tuyến tính)}, \qquad \mathbf{a} = \mathbf{g} - \frac{g}{v_t^2}\,v\,\mathbf{v} \quad \text{(lực cản bậc hai)}. $$ {#eq:drag-laws}

Hằng số $v_t$ là tốc độ giới hạn của vật (Chương 4). Một vật rơi thẳng xuống với tốc độ $v_t$ có $\mathbf{a} = 0$, vì không khí triệt tiêu $\mathbf{g}$, và nó giữ nguyên tốc độ này.

[Lực cản tuyến tính]{.idx} đúng với những vật nhỏ ở tốc độ thấp, như một giọt sương mù hay một hạt phấn hoa, khi không khí chảy êm quanh vật. [Lực cản bậc hai]{.idx} đúng với một quả bóng trong không khí ở tốc độ của một trận đấu. Không định luật nào tính đến sự quay của vật hay gió.
:::

Chương 4 tìm tốc độ giới hạn của một quả bóng khối lượng $m$ và đường kính $d$ dưới lực cản bậc hai. Với diện tích tiết diện $A = \pi d^2/4$, khối lượng riêng $\rho_\text{air}$ của không khí và [hệ số cản]{.idx} $C_\mathrm{D}$,

$$ v_t = \sqrt{\frac{2mg}{C_\mathrm{D}\,\rho_\text{air}\,A}}. $$ {#eq:terminal-speed-ball}

Với một quả bóng nhẵn, $C_\mathrm{D}$ gần bằng $0{,}5$ trong một miền tốc độ rộng, và giảm mạnh khi tốc độ vượt quá một giá trị tới hạn [@achenbach1972]. Các vết lõm trên quả bóng golf làm cho sự giảm này xảy ra ở tốc độ thấp hơn, và một quả bóng đang quay còn chịu một lực đẩy vuông góc với đường đi [@bearman1976]. Ta dùng $C_\mathrm{D} = 0{,}5$ và $\rho_\text{air} = \qty{1.2}{kg/m^3}$ cho mọi quả bóng trong mục này.

::: estimate est:when-air-matters (Khi nào không khí đáng kể?)
Với lực cản bậc hai, không khí truyền cho một quả bóng có tốc độ $v$ gia tốc $g\,(v/v_t)^2$, nên tỉ số giữa phần do không khí và $g$ là $(v/v_t)^2$. Khi tỉ số này nhỏ, tầm xa thay đổi theo một tỉ lệ cũng vào cỡ đó.

Một viên bi thủy tinh đường kính $\qty{16}{mm}$ có khối lượng gần $\qty{5.4}{g}$. Khi đó @eq:terminal-speed-ball cho $v_t \approx \qty{30}{m/s}$. Ở $\qty{2}{m/s}$, như trong @lab:galileo-ramp, tỉ số là $(2/30)^2 \approx 0{,}004$, và mô hình chân không đúng. Một quả bóng bàn có $m = \qty{2.7}{g}$ và $d = \qty{40}{mm}$ [@ittf2022], nên $v_t = \qty{8.4}{m/s}$. Ở $\qty{20}{m/s}$, phần do không khí bằng $(20/8{,}4)^2 \approx 6$ lần $g$ lúc ném, và mô hình chân không không còn đúng.

Một quả bóng đá có khối lượng từ $\qty{410}{g}$ đến $\qty{450}{g}$ và chu vi từ $\qty{68}{cm}$ đến $\qty{70}{cm}$ [@ifab2026]. Với $m = \qty{0.43}{kg}$ và $d = \qty{0.22}{m}$, @eq:terminal-speed-ball cho $v_t \approx \qty{19}{m/s}$. Với cú sút ở $\qty{25}{m/s}$ của @ex:football-range, phần do không khí bằng $(25/19)^2 \approx 1{,}7$ lần $g$ lúc sút.
:::

## Lực cản tuyến tính: nghiệm chính xác {#sec:linear-drag}

Với lực cản tuyến tính, hai thành phần của @eq:drag-laws là $a_x = -(g/v_t)\,v_x$ và $a_y = -g - (g/v_t)\,v_y$. Mỗi biểu thức chỉ chứa thành phần vận tốc của chính nó, nên hai thành phần vẫn không ảnh hưởng đến nhau, như trong @sec:independent-components. Nhờ vậy ta giải được chính xác định luật này.

::: derivation der:linear-drag-path (Đường đi dưới lực cản tuyến tính)
Vật rời gốc tọa độ lúc $t = 0$ với các thành phần vận tốc $v_{0x} = v_0\cos\theta$ và $v_{0y} = v_0\sin\theta$. Phương trình $\dot{v}_x = -(g/v_t)\,v_x$ nói rằng $v_x$ thay đổi với tốc độ tỉ lệ với chính nó. Nghiệm của nó là $v_x = v_{0x}\,e^{-gt/v_t}$ (math3:N1, Chương 17). Với phần thẳng đứng, đặt $u = v_y + v_t$. Khi đó $\dot{u} = \dot{v}_y = -g - (g/v_t)\,v_y = -(g/v_t)\,u$, nên $u = (v_{0y} + v_t)\,e^{-gt/v_t}$. Lấy tích phân thêm một lần từ $x = y = 0$:

$$ x(t) = \frac{v_{0x}v_t}{g}\left(1 - e^{-gt/v_t}\right), \qquad y(t) = \frac{v_t}{g}\left(v_{0y} + v_t\right)\left(1 - e^{-gt/v_t}\right) - v_t\,t. $$ {#eq:linear-drag-position}

Vật không thể vượt qua đường thẳng đứng $x = v_{0x}v_t/g$. Về sau, $v_x \to 0$ và $v_y \to -v_t$, nên vật rơi thẳng xuống với tốc độ giới hạn của nó. Đỉnh của đường đi là nơi $v_y = 0$, vào thời điểm $t_\text{top} = (v_t/g)\ln(1 + v_{0y}/v_t)$. Vì $\ln(1 + v_{0y}/v_t) < v_{0y}/v_t$, thời gian này nhỏ hơn giá trị trong chân không $v_{0y}/g$.
:::

Để có đường đi, ta rút $t$ từ $x(t)$ rồi thay vào $y(t)$:

$$ y = \frac{v_{0y} + v_t}{v_{0x}}\,x + \frac{v_t^2}{g}\ln\!\left(1 - \frac{g x}{v_{0x}v_t}\right). $$ {#eq:linear-drag-path}

Ở dạng này khó nhận ra parabol. Với lực cản yếu, khai triển lôgarit thành $\ln(1 - w) = -w - w^2/2 - w^3/3 - \dotsb$. Hai số hạng đầu lại cho parabol @eq:projectile-path. Số hạng thứ ba thêm $-g^2x^3/(3v_{0x}^3 v_t)$, kéo đường đi xuống ngày càng nhiều khi $x$ tăng. Đưa số hạng này vào điều kiện $y(R) = 0$, ta được tầm xa

$$ R \approx \frac{v_0^2\sin 2\theta}{g}\left(1 - \frac{4 v_0\sin\theta}{3 v_t}\right). $$ {#eq:linear-drag-range}

Với $v_0 = \qty{20}{m/s}$, $\theta = 45°$ và $v_t = \qty{100}{m/s}$, công thức này cho $R \approx \qty{33.1}{m}$. Đường đi chính xác cho $\qty{34.2}{m}$; phần chênh lệch nằm ở số hạng tiếp theo của khai triển theo $v_0/v_t$. @fig:linear-drag-paths cho thấy các đường đi chính xác khi lực cản mạnh hơn.

::: figure fig:linear-drag-paths {fig=m1-02-linear-drag-paths width=0.9}
Các đường đi dưới lực cản tuyến tính ở $\qty{20}{m/s}$ và 45°, với các tốc độ giới hạn $\qty{40}{m/s}$, $\qty{20}{m/s}$ và $\qty{10}{m/s}$, và trong chân không (nét đứt). Tầm xa là $\qty{27.2}{m}$, $\qty{20.0}{m}$ và $\qty{12.7}{m}$. Mỗi đường đi cong xuống về phía đường thẳng đứng $x = v_{0x}v_t/g$ của nó, được vẽ với $v_t = \qty{10}{m/s}$ và $\qty{20}{m/s}$.
:::

## Lực cản bậc hai: nghiệm số {#sec:quadratic-drag}

Với lực cản bậc hai, các thành phần của @eq:drag-laws là

$$ a_x = -\frac{g}{v_t^2}\,v\,v_x, \qquad a_y = -g - \frac{g}{v_t^2}\,v\,v_y, \qquad v = \sqrt{v_x^2 + v_y^2}. $$ {#eq:quadratic-drag-components}

Bây giờ mỗi thành phần đều chứa tốc độ $v$, mà $v$ lại chứa cả hai thành phần. Chuyển động ngang phụ thuộc vào chuyển động thẳng đứng, và kết quả của @sec:independent-components không còn đúng. Nghiệm của các phương trình này không viết được bằng các hàm thông thường, nên ta giải chúng bằng máy tính.

Trạng thái của quả bóng là bốn số $(x, y, v_x, v_y)$, và @eq:quadratic-drag-components cho tốc độ thay đổi của chúng. Phương pháp số tính trạng thái ở thời điểm sau từ trạng thái ở thời điểm trước, theo những bước thời gian nhỏ $\Delta t$. Các hình của ta dùng [phương pháp Runge-Kutta]{.idx} bậc bốn với $\Delta t = \qty{1}{ms}$ (math3:N1, Chương 13). Chương trình viết sai thì máy tính vẫn cho ra số, nên ta kiểm tra nó theo hai cách. Khi không có lực cản, nó cho parabol của @eq:projectile-path chính xác đến \qty{1e-6}{m}. Khi ta giảm bước đi một nửa, tầm xa của quả bóng bàn chỉ thay đổi \qty{2e-7}{m}. @fig:quadratic-drag-paths cho thấy các đường đi với ba tốc độ giới hạn.

::: figure fig:quadratic-drag-paths {fig=m1-02-quadratic-drag-paths interactive=quadratic-drag-paths width=0.9}
Các đường đi dưới lực cản bậc hai ở $\qty{20}{m/s}$ và 45°, và trong chân không (nét đứt). Các tốc độ giới hạn là $\qty{32.4}{m/s}$ (một quả bóng golf), $\qty{16}{m/s}$ và $\qty{8.4}{m/s}$ (một quả bóng bàn). Một chấm đánh dấu đỉnh của mỗi đường đi. Khi lực cản tăng, đỉnh dời đến một phần lớn hơn của tầm xa, từ 53 đến 62 phần trăm, và đoạn rơi dốc hơn.
:::

::: example ex:table-tennis-golf (Một quả bóng bàn và một quả bóng golf)
Hai quả bóng có kích thước gần như nhau được ném với tốc độ $\qty{20}{m/s}$ theo góc 45°. Quả bóng bàn có $m = \qty{2.7}{g}$ và $d = \qty{40}{mm}$ [@ittf2022]. Quả bóng golf có $m = \qty{45.93}{g}$ và $d = \qty{42.67}{mm}$, các giới hạn của luật [@randa2019]. Tìm tốc độ giới hạn và tầm xa của chúng.

Với quả bóng bàn, diện tích là $A = \pi (\qty{0.040}{m})^2/4 = \qty{1.257e-3}{m^2}$, và @eq:terminal-speed-ball cho $v_t = \sqrt{2 \times \qty{0.0027}{kg} \times \const{g}/(0{,}5 \times \qty{1.2}{kg/m^3} \times \qty{1.257e-3}{m^2})} = \qty{8.38}{m/s}$. Với quả bóng golf, $A = \pi (\qty{0.04267}{m})^2/4 = \qty{1.430e-3}{m^2}$ và $v_t = \sqrt{2 \times \qty{0.04593}{kg} \times \const{g}/(0{,}5 \times \qty{1.2}{kg/m^3} \times \qty{1.430e-3}{m^2})} = \qty{32.4}{m/s}$. Quả bóng golf nặng gấp 17 lần và có diện tích gần như bằng, nên tốc độ giới hạn của nó lớn hơn khoảng $\sqrt{17} \approx 4$ lần.

Theo nghiệm số, quả bóng bàn có tầm xa $\qty{9.59}{m}$ và thời gian bay $\qty{1.75}{s}$. Với quả bóng golf, các giá trị này là $\qty{31.8}{m}$ và $\qty{2.69}{s}$. Trong chân không, cả hai sẽ bay $\qty{40.8}{m}$ trong $\qty{2.88}{s}$. So với tầm xa trong chân không, quả bóng bàn mất 76 phần trăm, và quả bóng golf mất 22 phần trăm.
:::

::: simulation sim:quadratic-drag (Một quả bóng trong không khí, từng bước một) {sim=trajectory}
Chương trình `sims/M1/trajectory` di chuyển một quả bóng trong không khí đứng yên bằng phương pháp Runge-Kutta bậc bốn với $\Delta t = \qty{1}{ms}$, khi không có lực cản, với lực cản tuyến tính hoặc với lực cản bậc hai. Nó tìm đỉnh ở nơi $v_y$ đổi dấu, và điểm chạm đất ở nơi $y$ đổi dấu, bằng một đoạn thẳng bên trong bước đó. Khi không có lực cản, các điểm của chuyển động nằm trên parabol của @eq:projectile-path đến $10^{-12}$ m. Đoạn thẳng của bước cuối làm điểm chạm đất lệch $8 \times 10^{-7}$ m, nên tầm xa \qty{40.77}{m} và cả đường đi khớp với parabol đến \qty{1e-6}{m}, như ở trên. Với lực cản tuyến tính, chương trình khớp với nghiệm chính xác của @sec:linear-drag đến $10^{-11}$ m. Với quả bóng bàn của @ex:table-tennis-golf, nó cho tầm xa \qty{9.59}{m}, và một bước bằng một nửa làm tầm xa thay đổi \qty{2e-7}{m}. Một phép tìm kiếm theo góc ném cho các góc tốt nhất của @sec:best-angle: 43,1° với quả bóng golf và 34,8° với quả bóng bàn. Thay đổi tốc độ ném bằng cờ `-v0`, góc bằng `-angle`, hệ số cản bằng `-cd` và bước bằng `-dt`. Chương 4 dùng cùng chương trình này cho các tờ lọc cà phê rơi.
:::

## Đường đi không đối xứng {#sec:drag-asymmetry}

Trong chân không, đường đi là một parabol có trục thẳng đứng, và nửa đi xuống đối xứng với nửa đi lên. Trong không khí, sự đối xứng này mất đi, như @fig:drag-asymmetry cho thấy. Quả bóng đi xuống lâu hơn đi lên, và đoạn đi xuống dốc hơn đoạn đi lên.

Ta chứng tỏ điều thứ nhất với một quả bóng ném thẳng lên đến độ cao $H$. Hãy tưởng tượng đoạn đi lên chạy ngược thời gian. Nó trở thành một chuyển động từ trạng thái nghỉ ở đỉnh xuống mặt đất. Khi bóng đi lên, lực của không khí và trọng lực đều hướng xuống, nên độ lớn của gia tốc ít nhất là $g$. Khi bóng đi xuống, lực của không khí hướng lên, nên độ lớn này nhiều nhất là $g$. Cùng bắt đầu từ trạng thái nghỉ, vật có gia tốc lớn hơn đi hết $H$ trong thời gian ngắn hơn. Vậy đoạn đi lên mất ít thời gian hơn đoạn rơi.

Điều thứ hai chủ yếu đến từ chuyển động ngang. Không khí luôn làm giảm $v_x$, nên khi đi xuống quả bóng tiến về phía trước chậm hơn khi đi lên. Trong @fig:drag-asymmetry, đỉnh của đường đi nằm quá điểm giữa của tầm xa, và quả bóng đi xuống theo góc 71°, dốc hơn góc 45° lúc ném.

::: figure fig:drag-asymmetry {fig=m1-02-drag-asymmetry width=0.9}
Quả bóng bàn của @ex:table-tennis-golf, sau mỗi khoảng $\qty{0.1}{s}$. Nó đi lên trong $\qty{0.75}{s}$ và rơi trong $\qty{1.00}{s}$. Đỉnh ở $x = \qty{5.9}{m}$, bằng 62 phần trăm tầm xa. Các chấm sát nhau nhất ngay sau đỉnh, và vẫn sát nhau đến cuối, nơi quả bóng đi xuống theo góc 71° dưới phương ngang với tốc độ $\qty{7.0}{m/s}$, không thấp hơn $v_t$ nhiều.
:::

## Góc tốt nhất nhỏ hơn 45° {#sec:best-angle}

Trong chân không, góc 45° cho tầm xa lớn nhất. Trong không khí, một góc thấp hơn thì tốt hơn. Bóng bay cao thì ở trong không khí lâu, và trong suốt thời gian đó không khí làm giảm tốc độ ngang của nó. Bóng bay thấp hơn ở trong không khí ít hơn và giữ được nhiều tốc độ ngang hơn.

Với lực cản tuyến tính và $v_0 \ll v_t$, đưa @eq:linear-drag-range vào điều kiện $\mathrm{d}R/\mathrm{d}\theta = 0$ và đặt $\theta = 45° + \delta$ với $\delta$ nhỏ. Đến bậc một, $\delta = -v_0/(3\sqrt{2}\,v_t)$ radian. Vậy góc tốt nhất là

$$ \theta_\text{best} \approx 45° - 13.5° \times \frac{v_0}{v_t} \quad \text{(lực cản tuyến tính)}. $$ {#eq:best-angle-linear}

Với lực cản bậc hai, nghiệm số cho kết quả trên @fig:best-angle-vs-drag. Góc tốt nhất của quả bóng golf ở $\qty{20}{m/s}$ là 43,1°, và của quả bóng bàn là 34,8°. Một quả bóng golf thật còn xoáy ngược, nên nó chịu thêm một lực nâng [@bearman1976], và góc tốt nhất lại thay đổi.

::: figure fig:best-angle-vs-drag {fig=m1-02-best-angle-vs-drag width=0.7}
Góc ném cho tầm xa lớn nhất, theo $v_0/v_t$, với lực cản tuyến tính và với lực cản bậc hai. Đường chấm chấm là @eq:best-angle-linear. Hai dấu là quả bóng golf và quả bóng bàn của @ex:table-tennis-golf ở $\qty{20}{m/s}$.
:::

::: pitfall
Không khí không chỉ rút ngắn đường đi mà còn làm thay đổi hình dạng của nó. Đừng thu nhỏ parabol trong chân không cho khớp với một tầm xa đo được, vì đường đi trong không khí thấp hơn ở đầu đoạn rơi và dốc hơn ở cuối.
:::

::: check chk:projectiles-in-air
1. Một quả bóng có $v_t = \qty{40}{m/s}$. Dưới lực cản bậc hai, gia tốc do không khí bằng bao nhiêu phần của $g$ ở các tốc độ $\qty{4}{m/s}$ và $\qty{40}{m/s}$?
2. Dưới lực cản tuyến tính, một vật ném với tốc độ $\qty{10}{m/s}$ theo góc 60° có thể đi xa nhất bao nhiêu theo phương ngang, nếu $v_t = \qty{5}{m/s}$?
3. Vì sao quả bóng của @fig:drag-asymmetry rơi lâu hơn thời gian nó đi lên?
:::

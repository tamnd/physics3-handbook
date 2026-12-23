---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/13-second-order/exercises.md
source_hash: "496570ef"
translator: agent
reviewed_by: ""
---

## Chuyển động tự do

::: exercise exr:sod-predict-check {level=1 kind=computation}
Vật của @fig:sod-predict có $\omega_0 = \qty{20}{s^{-1}}$ và $\gamma = \qty{2}{s^{-1}}$, và được cưỡng bức từ trạng thái nghỉ bởi $F_0/m = \qty{2}{m/s^2}$ ở $\omega = \qty{16}{s^{-1}}$, dao động tử của @ex:sod-steady. (a) Lấy từ ví dụ biên độ $X$ của trạng thái ổn định và các hằng số $A$ và $B$ của phần chuyển tiếp, và tìm biên độ $\sqrt{A^2 + B^2}$ của phần chuyển tiếp lúc bắt đầu. (b) Khi nào phần chuyển tiếp giảm còn một phần trăm của $X$, và đó là bao nhiêu chu kì của lực cưỡng bức? (c) Sau năm giây vật dao động ở tần số góc nào, và dao động của nó lớn bao nhiêu so với độ giãn tĩnh $F_0/k$? So sánh với dự đoán của bạn.
:::

::: exercise exr:sod-roots-read {level=1 kind=derivation}
@fig:sod-exr-roots đánh dấu các nghiệm của phương trình đặc trưng của ba dao động tử, a, b và c, trong mặt phẳng phức. (a) Với mỗi dao động tử, viết phương trình $\ddot x + b_1\dot x + b_0 x = 0$ có các nghiệm này, và nghiệm thực tổng quát của nó. (b) Dao động tử nào trong ba dao động tử dao động, và với tần số góc nào? (c) Về lâu dài, dao động tử nào tắt nhanh nhất, và dao động tử nào chậm nhất?
:::

::: figure fig:sod-exr-roots {fig=f3-13-exr-roots width=0.5}
Các nghiệm của phương trình đặc trưng của ba dao động tử của @exr:sod-roots-read, trên một lưới bước 1 theo phần thực và phần ảo; nghiệm kép của b được vẽ thành một vòng tròn quanh chấm của nó.
:::

::: exercise exr:sod-classify {level=1 kind=derivation}
Tìm các nghiệm của phương trình đặc trưng và nghiệm thực tổng quát của mỗi phương trình, và cho biết các nghiệm của nó dao động, tắt dần, tăng dần hay vừa dao động vừa tắt dần hoặc tăng dần. (a) $\ddot x - 9x = 0$. (b) $\ddot x + 9x = 0$. (c) $\ddot x + 4\dot x + 4x = 0$. (d) $\ddot x + 2\dot x + 10x = 0$. (e) $2\ddot x + 5\dot x + 2x = 0$. (f) $\ddot x - 2\dot x + 5x = 0$.
:::

::: exercise exr:sod-door {level=2 kind=computation}
Một bộ đóng cửa tự động làm cánh cửa tuân theo $\ddot\theta + 2\gamma\dot\theta + \omega_0^2\theta = 0$, với $\theta$ là góc tính từ vị trí đóng và $\omega_0 = \qty{2.0}{s^{-1}}$. Cánh cửa được thả từ trạng thái nghỉ ở $\theta = \qty{1.2}{rad}$. (a) Với một bộ đóng cửa đặt ở cản tới hạn, tìm $\theta(t)$ và thời điểm cánh cửa cách vị trí đóng không quá \qty{0.01}{rad}. (b) Một bộ đóng cửa đặt quá cứng có $\gamma = 2\omega_0$. Tìm $\theta(t)$ và cùng thời điểm đó. (c) Vì sao cánh cửa bị cản mạnh hơn lại đóng chậm hơn?
:::

::: exercise exr:sod-decay-record {level=1 kind=data}
Một vật \qty{0.50}{kg} trên một lò xo có bộ cản được nâng lên rồi thả ra, và @fig:sod-exr-decay cho thấy vị trí của nó. (a) Đọc thời gian từ đỉnh thứ nhất đến đỉnh thứ sáu, và từ đó chu kì $T_\mathrm{d}$. (b) Đọc độ cao của đỉnh thứ nhất và đỉnh thứ sáu, và tìm giảm lượng lôga và tốc độ tắt dần $\gamma$. (c) Tìm $\omega_0$, độ cứng lò xo $k$, hệ số cản $b$ và $Q$.
:::

::: figure fig:sod-exr-decay {fig=f3-13-exr-decay width=0.8}
Vị trí của vật của @exr:sod-decay-record theo thời gian, trên một lưới \qty{0.4}{s} và \qty{10}{mm}.
:::

::: exercise exr:sod-worn {level=2 kind=computation}
Bộ giảm xóc của chiếc ô tô của @ex:sod-car bị mòn, và hệ số cản của nó giảm một nửa, với cùng khối lượng và lò xo. (a) Tìm $\gamma$, $\omega_\mathrm{d}$, $Q$ mới và tỉ số của hai đỉnh kề nhau. (b) Sau bao nhiêu chu kì thì một cú nảy giảm còn một phần mười độ cao của nó, trước và sau khi mòn? (c) Vì sao chu kì hầu như không thay đổi?
:::

::: exercise exr:sod-ring-trace {level=2 kind=data}
Một tụ điện được nạp rồi nối với một cuộn dây \qty{22}{mH}, và @fig:sod-exr-ring cho thấy điện áp trên nó. (a) Đọc chu kì của tiếng ngân và thời gian để biên độ của nó giảm một nửa. (b) Tìm $\omega_\mathrm{d}$, $\gamma$ và $\omega_0$. (c) Tìm điện dung, điện trở của vòng mạch và $Q$. Giá trị $C$ thay đổi bao nhiêu nếu bạn lấy $\omega_0 = \omega_\mathrm{d}$?
:::

::: figure fig:sod-exr-ring {fig=f3-13-exr-ring width=0.8}
Điện áp trên tụ của @exr:sod-ring-trace theo thời gian, trên một lưới \qty{0.1}{ms} và \qty{0.5}{V}.
:::

::: exercise exr:sod-energy-q {level=3 kind=derivation}
(a) Chứng tỏ rằng năng lượng của một dao động tử cản nhẹ giảm theo $e^{-2\gamma t}$, nếu lấy trung bình trên một chu kì. (b) Chứng tỏ rằng phần năng lượng nó mất trong một chu kì gần bằng $2\pi/Q$ khi $Q$ lớn. (c) Tìm phần này một cách chính xác và theo $2\pi/Q$ cho âm thoa của @sec:sod-damped, với $Q = \pi \times 4400$, và cho mạch của @lab:sod-rc-rlc, với $\gamma = \qty{725.7}{s^{-1}}$ và $\omega_\mathrm{d} = \qty{9877}{s^{-1}}$. Quy tắc không còn đúng ở đâu?
:::

## Chuyển động cưỡng bức và cộng hưởng

::: exercise exr:sod-slow-fast {level=1 kind=computation}
Một dao động tử với $Q = 5$ được cưỡng bức ở $\omega = 0{,}1\,\omega_0$, ở $\omega_0$ và ở $10\,\omega_0$. Với mỗi trường hợp, tìm biên độ tính theo đơn vị độ giãn tĩnh $F_0/k$ và độ trễ pha $\varphi$, từ @eq:sod-steady-state viết theo $\omega/\omega_0$ và $Q$. Số hạng nào của mẫu số chiếm ưu thế trong mỗi trường hợp?
:::

::: exercise exr:sod-from-rest {level=2 kind=computation}
Giải $\ddot x + 2\dot x + 17x = 4\cos 3t$ với $x(0) = 0$ và $\dot x(0) = 0$. (a) Tìm trạng thái ổn định bằng biên độ phức, cùng biên độ và độ trễ pha của nó. (b) Xác định hai hằng số của phần chuyển tiếp. (c) Tìm $x(1)$, trong đó bao nhiêu là của trạng thái ổn định và bao nhiêu là của phần chuyển tiếp. (d) Khi nào phần chuyển tiếp giảm còn một phần trăm biên độ của trạng thái ổn định?
:::

::: exercise exr:sod-lag-read {level=2 kind=data}
Một máy rung cưỡng bức một vật nặng trên một lò xo ở \qty{50}{Hz}, và @fig:sod-exr-lag cho thấy lực và vị trí. Dao động tử có $Q = 5$. (a) Đọc khoảng thời gian mà vị trí trễ sau lực, và từ đó $\varphi$. (b) Tần số cưỡng bức thấp hơn hay cao hơn $\omega_0$? (c) Tìm $\omega/\omega_0$, tần số riêng $f_0$ và biên độ tính theo đơn vị $F_0/k$.
:::

::: figure fig:sod-exr-lag {fig=f3-13-exr-lag width=0.8}
Lực của máy rung tính bằng niutơn (trên, màu nhạt) và vị trí của vật nặng tính bằng milimét (dưới, nét liền) của @exr:sod-lag-read theo cùng một thời gian, trên một lưới \qty{2.5}{ms}.
:::

::: exercise exr:sod-curve-read {level=2 kind=data}
Một động cơ cưỡng bức một vật \qty{0.40}{kg} trên một lò xo ở một tần số đặt trước, với một lực có biên độ cố định, và công suất trung bình nó cung cấp được đo. @fig:sod-exr-curve cho thấy công suất theo tần số. (a) Đọc tần số của đỉnh, công suất đỉnh và hai tần số tại nửa công suất. (b) Tìm $Q$ và $\gamma$. (c) Tìm biên độ $F_0$ của lực từ @eq:sod-power.
:::

::: figure fig:sod-exr-curve {fig=f3-13-exr-curve width=0.8}
Công suất trung bình do động cơ của @exr:sod-curve-read cung cấp theo tần số cưỡng bức, trên một lưới \qty{0.05}{Hz} và \qty{1}{mW}.
:::

::: exercise exr:sod-washer {level=2 kind=computation}
Một máy giặt \qty{80}{kg} đứng trên các chân có độ cứng \qty{8.0e4}{N/m} và có $Q = 4$ cho chuyển động lên xuống của nó. Lồng giặt bị lệch tâm, tạo một lực có biên độ $m_\mathrm{u} e\,\omega^2$, với $m_\mathrm{u} e = \qty{0.010}{kg.m}$. (a) Tìm tần số riêng $f_0$. (b) Tìm biên độ của chuyển động khi lồng giặt quay ở đúng tần số riêng, và ở 1200 vòng một phút, \qty{20}{Hz}. (c) Một chiếc điện thoại nằm trên nóc máy. Tìm biên độ gia tốc của nóc máy trong mỗi trường hợp. Ở tốc độ nào trong hai tốc độ thì chuyển động lớn hơn, và ở tốc độ nào thì cảm thấy rung mạnh hơn?
:::

::: exercise exr:sod-beats {level=3 kind=derivation}
Một dao động tử không có cản với $\omega_0 = \qty{20}{s^{-1}}$ được cưỡng bức từ trạng thái nghỉ bởi $F_0/m = \qty{1}{m/s^2}$ ở $\omega = \qty{18}{s^{-1}}$, và @fig:sod-exr-beats cho thấy chuyển động của nó. (a) Tìm nghiệm, và viết nó thành tích của hai hàm sin. (b) Tìm dao động lớn nhất và các thời điểm chuyển động dừng lại, và kiểm tra chúng trên hình. (c) Điều gì xảy ra khi $\omega$ tiến gần $\omega_0$? (d) Với một độ cản nhỏ, chuyển động trở thành gì sau một thời gian dài?
:::

::: figure fig:sod-exr-beats {fig=f3-13-exr-beats width=0.8}
Vị trí của dao động tử của @exr:sod-beats theo thời gian, từ trạng thái nghỉ, trên một lưới \qty{1}{s} và \qty{0.01}{m}.
:::

::: exercise exr:sod-nine {level=2 kind=computation}
Ở châu Âu, các đài sóng trung cách nhau \qty{9}{kHz}. (a) Với mạch của @ex:sod-width, có $Q = 50$ ở \qty{1000}{kHz}, tìm phần công suất đỉnh mà nó nhận từ hai đài ở hai bên đài mà nó được chỉnh tới. (b) Cần $Q$ bằng bao nhiêu để cả hai đài bên cạnh cho không quá một phần mười công suất đỉnh? (c) Tìm độ rộng của mạch đó. Một đài phát âm thanh của nó trên một dải rộng khoảng \qty{4.5}{kHz} về mỗi phía của sóng mang: mạch hẹp làm gì với các nốt cao?
:::

## Chồng chất và bài thực hành

::: exercise exr:sod-square {level=2 kind=computation}
Một vật \qty{1}{kg} trên một lò xo \qty{9}{N/m}, tức là với $\omega_0 = \qty{3}{s^{-1}}$, và với $Q = 20$, được cưỡng bức bởi ba số hạng đầu tiên của một sóng vuông, $\sin t + \tfrac13\sin 3t + \tfrac15\sin 5t$ tính bằng niutơn. (a) Tìm biên độ và độ trễ pha của đáp ứng với mỗi số hạng. (b) Số hạng nào cho chuyển động lớn nhất, và lớn hơn bao nhiêu? (c) Chuyển động trông như thế nào?
:::

::: exercise exr:sod-lab-resistor {level=3 kind=computation}
Trong mạch RLC của @lab:sod-rc-rlc, với các giá trị danh định $L = \qty{100}{mH}$, $C = \qty{0.100}{\micro F}$, một cuộn dây \qty{38}{Ω} và bộ chia $R_\mathrm{d} = \qty{94}{kΩ}$ song song với tụ, điện áp tuân theo một phương trình cấp hai có phương trình đặc trưng
$$ s^2 + \left(\frac{R}{L} + \frac{1}{R_\mathrm{d} C}\right)s + \frac{1 + R/R_\mathrm{d}}{LC} = 0 , $$
với $R$ là điện trở của vòng mạch. (a) Điện trở \qty{100}{Ω} được thay bằng một điện trở \qty{470}{Ω}. Tìm $\gamma$, $\omega_0$, $\omega_\mathrm{d}$ và $Q$. (b) Mỗi cực trị của tiếng ngân co lại bao nhiêu lần so với cực trị trước đó? Nếu cực trị đầu tiên cách giá trị cuối \qty{2.1}{V}, có bao nhiêu cực trị cách nó hơn \qty{0.20}{V}, như phép khớp của bài thực hành cần? (c) Điện trở nào thay cho điện trở \qty{100}{Ω} làm mạch cản tới hạn?
:::

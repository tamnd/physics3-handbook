---
title: Năng lượng
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/03-sho-energy.md
source_hash: "49fc067d"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy kéo một khối gắn vào lò xo sang một bên rồi thả ra. Khối đứng yên trong khoảnh khắc, rồi chuyển động nhanh dần. Năng lượng của chuyển động này trước đó nằm trong lò xo bị giãn. Ở vị trí giữa, lò xo không biến dạng, và toàn bộ năng lượng nằm trong chuyển động. Đến điểm quay lui tiếp theo, khối lại đứng yên, và năng lượng đã trở về lò xo. Mục này tính hai phần năng lượng đó, chứng minh rằng tổng của chúng không đổi, và tìm giá trị trung bình của chúng trong một chu kì.

## Động năng và thế năng

Theo @eq:u-spring của Chương 6 của M1, lò xo tích trữ $U = \tfrac12 kx^2$. Với @eq:sho-solution và @eq:sho-velocity,
$$ U = \tfrac12 kA^2\cos^2(\omega_0 t - \varphi) , \qquad K = \tfrac12 m\dot{x}^2 = \tfrac12 mA^2\omega_0^2\sin^2(\omega_0 t - \varphi) . $$
Vì $m\omega_0^2 = k$, cả hai đều có thừa số $\tfrac12 kA^2$, và $\cos^2 u + \sin^2 u = 1$ cho
$$ E = K + U = \tfrac12 kA^2 . $$ {#eq:sho-energy}
Năng lượng tăng theo bình phương của biên độ. Biên độ gấp đôi thì năng lượng gấp bốn.

::: derivation der:sho-energy-conservation (Năng lượng của một dao động tử không đổi)
Giả sử $x(t)$ là một nghiệm bất kì của $m\ddot{x} = -kx$, và đặt $E = \tfrac12 m\dot{x}^2 + \tfrac12 kx^2$. Khi đó
$$ \dot{E} = m\dot{x}\ddot{x} + kx\dot{x} = \dot{x}\,(m\ddot{x} + kx) = 0 . $$
Vậy $E$ không đổi dọc theo mọi chuyển động. Chứng minh này không cần đến dạng của nghiệm. Ta đã làm đúng bước này trong @der:sho-uniqueness, ở đây với $x$ thay cho $d$.
:::

::: lean der:sho-energy-conservation
Lean kiểm tra phép suy ra này cho mọi chuyển động trên một đường thẳng tuân theo định luật 2 với lực $-kx$, với mọi $m$ và $k$ thực. Nó chỉ ra $E(t) = E(0)$ tại mọi thời điểm, và không dùng dạng @eq:sho-solution của chuyển động. Lean cũng kiểm tra @der:sho-means. Với $\omega_0 \ne 0$ và mọi $\varphi$, nó chỉ ra rằng trung bình của $\cos^2(\omega_0 t - \varphi)$ và trung bình của $\sin^2(\omega_0 t - \varphi)$ trong một chu kì, từ một $t_0$ bất kì tới $t_0 + 2\pi/\omega_0$, đều bằng $\tfrac12$. Ở đó Lean tính các tích phân bằng các công thức của Mathlib cho $\cos^2$ và $\sin^2$, chứ không bằng phép dịch đường cong.
:::

Chứng minh này cũng áp dụng cho lò xo treo của @der:sho-hanging. Ở đó thế năng là $\tfrac12 ky^2 + mgy$, năng lượng của lò xo và năng lượng của trọng lực. Thay $y = x - mg/k$ vào. Các số hạng chứa $x$ bậc một triệt tiêu nhau, và phần còn lại là $\tfrac12 kx^2$ cộng một hằng số. Một hằng số trong $U$ không làm thay đổi gì, nên vật treo có năng lượng @eq:sho-energy với $x$ đo từ vị trí cân bằng của nó.

@fig:sho-energy-bars cho thấy động năng và thế năng tại tám thời điểm của một chu kì. Tổng không đổi, nhưng mỗi phần thì thay đổi. @fig:sho-energy-time vẽ chúng theo thời gian. Mỗi phần dao động giữa $0$ và $E$, với tần số gấp đôi tần số của chuyển động: trong mỗi chu kì, thế năng của lò xo đạt cực đại hai lần, mỗi lần tại một điểm quay lui.

::: figure fig:sho-energy-bars {fig=m2-01-energy-bars width=1 interactive=sho-energy-bars}
Tám thời điểm của một chu kì của một khối trên một lò xo, cách nhau một phần tám chu kì, với một cột động năng $K$ và một cột thế năng $U$ dưới mỗi thời điểm. Đường nét đứt là năng lượng toàn phần. Trên trang web, khối chuyển động và hai cột thay đổi theo nó.
:::

::: figure fig:sho-energy-time {fig=m2-01-energy-time width=0.9}
Động năng, thế năng và tổng của chúng theo thời gian, trong hai chu kì của chuyển động. Đường cong mảnh ở dưới cùng là vị trí, để so thời điểm.
:::

## Giá trị trung bình trong một chu kì

[Giá trị trung bình]{.idx key="giá trị trung bình trong một chu kì"} của một đại lượng $g(t)$ trong một chu kì là
$$ \langle g \rangle = \frac{1}{T}\int_0^T g(t)\,\mathrm{d}t . $$
Để tính giá trị trung bình của $K$ và $U$, ta cần giá trị trung bình của $\cos^2$ và $\sin^2$.

::: derivation der:sho-means (Giá trị trung bình của bình phương một hàm côsin)
Đặt $u = \omega_0 t - \varphi$. Trong một chu kì, $u$ chạy trên một khoảng có độ dài $2\pi$. Hàm $\sin^2 u$ là $\cos^2 u$ dời đi một phần tư chu kì, vì $\sin u = \cos(u - \pi/2)$. Giá trị trung bình trên cả một chu kì không thay đổi khi đường cong được dời theo thời gian, vì phần rời khoảng ở một đầu quay lại ở đầu kia. Vậy $\langle\cos^2 u\rangle = \langle\sin^2 u\rangle$. Tổng của chúng là $\langle\cos^2 u + \sin^2 u\rangle = \langle 1 \rangle = 1$. Vậy
$$ \langle\cos^2(\omega_0 t - \varphi)\rangle = \langle\sin^2(\omega_0 t - \varphi)\rangle = \tfrac12 . $$
:::

Vậy động năng trung bình bằng thế năng trung bình, và mỗi đại lượng bằng một nửa năng lượng toàn phần:
$$ \langle K \rangle = \langle U \rangle = \tfrac12 E = \tfrac14 kA^2 . $$ {#eq:sho-mean-energy}
Vật lí nhiệt dùng kết quả này cho chất rắn, trong đó mỗi nguyên tử là một dao động tử nhỏ. Đây là một tính chất của parabol. Với một giếng có $U \propto x^4$, đáy giếng phẳng và thành giếng dốc, nên vật ở nơi có $U$ nhỏ trong phần lớn thời gian. Tính tương tự, ta được $\langle K \rangle = 2\langle U \rangle$. Vậy sự chia đều của @eq:sho-mean-energy là thêm một dấu hiệu của lực tuyến tính.

## Giản đồ năng lượng

Trong Chương 6 của M1, ta đã đọc chuyển động trong một giếng từ [giản đồ năng lượng]{.idx} của nó (@der:small-oscillations và @fig:small-oscillation-parabola). Với dao động tử, giếng là parabol $U = \tfrac12 kx^2$, và năng lượng là một đường nằm ngang ở mức $\tfrac12 kA^2$ (@fig:sho-energy-well). Vật chỉ có thể ở nơi đường này nằm trên parabol, giữa các điểm quay lui $x = \pm A$. Tại mỗi $x$, khoảng cách giữa đường này và parabol là động năng. Các elip của @fig:sho-phase-plane là cùng ý tưởng đó trong mặt phẳng pha: $\tfrac12 m\dot{x}^2 + \tfrac12 kx^2 = E$ là phương trình của một elip, mỗi giá trị của $E$ một elip.

::: figure fig:sho-energy-well {fig=m2-01-energy-well width=0.8}
Thế năng của một lò xo theo vị trí, và năng lượng toàn phần là một đường nằm ngang. Vật chuyển động giữa hai điểm nơi đường này cắt parabol. Tại vị trí $x$, thế năng là độ cao của parabol và động năng là khoảng cách phía trên nó.
:::

::: example ex:sho-guitar (Năng lượng của một dây đàn được gảy)
Dây trên cùng của một [cây đàn ghita]{.idx key="đàn guitar!dây"} làm bằng thép, dày \qty{0.30}{mm}, dài \qty{0.648}{m} giữa hai đầu cố định và có lực căng $F_\mathrm{T} = \qty{101}{N}$. Một ngón tay kéo điểm giữa của dây sang một bên \qty{2.0}{mm} rồi thả ra. Hãy coi điểm giữa của dây là một vật gắn vào lò xo, và tìm năng lượng mà ngón tay truyền cho dây.

*Lời giải.* Giả sử điểm giữa của một dây dài $L$ bị dời sang bên một đoạn $y$ (@fig:sho-guitar). Khi đó mỗi nửa dây tạo một góc nhỏ $\theta$ với đường nối hai đầu, với $\tan\theta = 2y/L$. Mỗi nửa kéo điểm giữa bằng lực căng $F_\mathrm{T}$ dọc theo chính nó, nên hai lực kéo cộng lại có thành phần $2F_\mathrm{T}\sin\theta$ hướng về đường nối hai đầu. Với một góc nhỏ $\sin\theta \approx \tan\theta = 2y/L$, và lực là
$$ F = -\frac{4F_\mathrm{T}}{L}\,y . $$
Đây là một lực kéo về tuyến tính với $k = 4F_\mathrm{T}/L = 4 \times (\qty{101}{N})/(\qty{0.648}{m}) = \qty{623}{N/m}$. Năng lượng là $\tfrac12 ky^2 = \tfrac12 (\qty{623}{N/m})(\qty{2.0e-3}{m})^2 = \qty{1.25e-3}{J}$.

*Kiểm tra.* Ta đã giữ lực căng không đổi. Cú kéo làm dây giãn khoảng $2y^2/L = 2(\qty{2.0e-3}{m})^2/(\qty{0.648}{m}) = \qty{12}{\mu m}$. Thép có [môđun Young]{.idx} khoảng \qty{200}{GPa}, nên độ giãn này làm lực căng của dây tăng khoảng \qty{0.3}{N}, tức 0,3 phần trăm. [Mô hình tập trung]{.idx key="mô hình tập trung"} cũng cho một tần số gần đúng. Dây có khối lượng \qty{0.36}{g}; nếu khoảng một nửa khối lượng đó chuyển động cùng điểm giữa, $\omega_0 = \sqrt{k/(\qty{0.18}{g})}$ cho $f = \qty{296}{Hz}$. Thực tế dây phát ra âm gần \qty{330}{Hz}. Mô hình tập trung cho đúng bậc độ lớn, nhưng con số sai 10 phần trăm. Chương 8 xét dây như một sóng và tìm được giá trị chính xác.
:::

::: figure fig:sho-guitar {fig=m2-01-guitar width=0.9}
Một dây có hai đầu cố định, bị kéo ở điểm giữa sang bên một đoạn $y$. Hai nửa dây kéo điểm giữa bằng lực căng dọc theo mỗi nửa; các thành phần dọc theo đường nối hai đầu triệt tiêu nhau, và các thành phần vuông góc với đường đó cộng lại. Tỉ lệ theo phương vuông góc với dây được phóng to cho dễ nhìn.
:::

::: check chk:sho-energy
1. Một dao động tử có năng lượng \qty{0.40}{J} khi biên độ của nó là \qty{5.0}{cm}. Tìm $k$. Năng lượng của nó ở biên độ \qty{10}{cm} là bao nhiêu?
2. Tại những vị trí nào động năng và thế năng bằng nhau?
3. Vị trí của một dao động tử lặp lại với tần số $f$. Động năng của nó lặp lại với tần số nào?
:::

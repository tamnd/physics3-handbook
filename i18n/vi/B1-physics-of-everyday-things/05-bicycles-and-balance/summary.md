---
title: Tóm tắt
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/summary.md
source_hash: "2d2b1584"
translator: agent
reviewed_by: ""
---

- Giữ thăng bằng bằng cách lái. Nhìn từ phía sau, một chiếc xe đạp và người đi xe của nó là một con lắc ngược nghiêng một góc $\phi$ quanh đường tiếp xúc. Với khối lượng tập trung tại một điểm ở khoảng cách $h$, một chiếc xe đạp đứng yên với tay lái được giữ thẳng tuân theo $\ddot\phi = \phi/T_\mathrm{f}^2$ khi góc nghiêng nhỏ, với hằng số thời gian $T_\mathrm{f} = \sqrt{h/\const{g}}$ (@eq:bik-fall). Từ trạng thái nghỉ ở $\phi_0$, nó tới $\phi_1$ tại $t_1 = T_\mathrm{f}\operatorname{arcosh}(\phi_1/\phi_0)$ (@eq:bik-fall-time). Với $h = \qty{1.1}{m}$, $T_\mathrm{f} = \qty{0.335}{s}$, và cú đổ từ $5°$ tới $30°$ mất $\qty{0.830}{s}$. Điểm bắt đầu chỉ có mặt qua một hàm lôgarit, nên một chiếc xe đạp đứng yên không thể đứng vững nhờ may mắn. Người đi xe giữ thăng bằng bằng cách lái để đưa các điểm tiếp xúc trở về dưới khối tâm. Một góc lái $\delta$ cho một đường tròn bán kính $R = w/\delta$ (@eq:bik-turn-radius), và với các góc nhỏ và một lần đánh lái chậm, $h\ddot\phi = \const{g}\phi - (v^2/w)\delta$ (@eq:bik-steer-lean). Góc lái giữ một góc nghiêng là $\const{g}w\phi/v^2$: $12{,}3°$ ở $\qty{2.0}{m/s}$ nhưng $1{,}59°$ ở $\qty{20}{km/h}$ với góc nghiêng $5°$, và không có góc lái nào giúp được khi xe đứng yên. Vết trước lệch qua lại quanh vết bánh sau, và tiếp tuyến của vết bánh sau vẽ về phía trước một đoạn $w$ rơi vào vết bánh trước (@sec:bik-balance-by-steering).
- Rẽ và nghiêng. Trong một lần rẽ đều trên mặt đất phẳng, lực của mặt đất hướng dọc theo xe đạp tới khối tâm, và góc nghiêng là $\tan\phi = v^2/(\const{g}R)$ (@eq:bik-lean), với $R$ là bán kính đường đi của khối tâm. Nó không phụ thuộc vào khối lượng hay độ cao: $17{,}5°$ ở $\qty{20}{km/h}$ trên một lần rẽ bán kính $\qty{10}{m}$. Lực ma sát nghỉ giới hạn góc nghiêng ở $\tan\phi \le \mu_s$ (@eq:bik-lean-limit), và bán kính nhỏ nhất là $R_\mathrm{min} = v^2/(\mu_s\const{g})$ (@eq:bik-min-radius): $\qty{3.93}{m}$ ở $\qty{20}{km/h}$ với $\mu_s = 0{,}8$. Phanh hay đạp mạnh trong một lần rẽ để lại ít lực ma sát hơn cho lần rẽ. Để nghiêng vào một lần rẽ, trước hết người đi xe đánh lái về phía kia, đó là đánh lái ngược: để rẽ trái, trước hết bạn đánh lái sang phải. Một lần đánh lái ngược $2°$ ở $\qty{20}{km/h}$ cho góc nghiêng khoảng $1°$ trong $\qty{0.20}{s}$ (@sec:bik-turning).
- Hình học của bộ lái. Trục lái làm góc cổ lái $\theta$ với mặt đất, và phuộc đặt trục bánh ở phía trước trục lái một khoảng bằng độ lệch $d$. Khoảng vết là $c = (r\cos\theta - d)/\sin\theta$ (@eq:bik-trail), và khoảng vết pháp tuyến, khoảng cách từ điểm tiếp xúc tới trục lái, là $c_\mathrm{n} = r\cos\theta - d$ (@eq:bik-normal-trail), với một lốp mỏng và bánh xe hướng thẳng về phía trước. Một xe đạp đường trường với $73°$, $\qty{45}{mm}$ và $r = \qty{0.34}{m}$ có $c = \qty{56.9}{mm}$, và một độ của góc cổ lái thay đổi khoảng vết khoảng $\qty{6}{mm}$. Với điểm tiếp xúc ở sau trục lái, một cú đẩy ngang làm bánh xe thẳng hàng với chuyển động, như trên một xe đẩy siêu thị, và một góc nghiêng quay bánh xe vào chiều nghiêng với mômen lực $F_\mathrm{N,F}c_\mathrm{n}\sin\phi$ (@eq:bik-steer-torque), $\qty{1.49}{N m}$ ở $5°$. Trong một lần rẽ đều, với lực ma sát chia theo tỉ lệ của tải trọng, mômen lực này và mômen lực của lực ma sát triệt tiêu nhau. Khoảng vết âm làm việc đi xe không cầm tay lái trở nên khó, nhưng riêng khoảng vết không làm một chiếc xe đạp tự chạy vững được (@sec:bik-steering-geometry).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| hằng số thời gian của cú đổ của một xe đạp đứng yên | $T_\mathrm{f}$ | $\sqrt{h/\const{g}}$ | $\mathrm{s}$ |
| thời gian để đổ từ $\phi_0$ tới $\phi_1$, góc nghiêng nhỏ | $t_1$ | $T_\mathrm{f}\operatorname{arcosh}(\phi_1/\phi_0)$ | $\mathrm{s}$ |
| bán kính của lần rẽ với một góc lái nhỏ | $R$ | $w/\delta$ | $\mathrm{m}$ |
| góc nghiêng của một xe đạp đang chuyển động, các góc nhỏ | $\ddot\phi$ | $(\const{g}\phi - v^2\delta/w)/h$ | $\mathrm{rad/s^2}$ |
| góc nghiêng trong một lần rẽ đều | $\phi$ | $\arctan(v^2/(\const{g}R))$ | $\mathrm{rad}$ |
| bán kính nhỏ nhất của một lần rẽ | $R_\mathrm{min}$ | $v^2/(\mu_s\const{g})$ | $\mathrm{m}$ |
| khoảng vết | $c$ | $(r\cos\theta - d)/\sin\theta$ | $\mathrm{m}$ |
| khoảng vết pháp tuyến | $c_\mathrm{n}$ | $r\cos\theta - d$ | $\mathrm{m}$ |
| mômen lái của mặt đất lên một bánh trước đang nghiêng | $\tau$ | $F_\mathrm{N,F}\,c_\mathrm{n}\sin\phi$ | $\mathrm{N\,m}$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\phi$ | góc nghiêng của xe đạp và người đi xe so với phương thẳng đứng | @sec:bik-balance-by-steering |
| $h$ | khoảng cách từ khối tâm tới đường tiếp xúc | @sec:bik-balance-by-steering |
| $T_\mathrm{f}$ | hằng số thời gian của cú đổ của một xe đạp đứng yên | @sec:bik-balance-by-steering |
| $\phi_0$, $\phi_1$ | góc nghiêng lúc bắt đầu và lúc kết thúc một lần đổ | @sec:bik-balance-by-steering |
| $t_1$ | thời gian để đổ từ $\phi_0$ tới $\phi_1$ | @sec:bik-balance-by-steering |
| $\delta$ | góc lái của bánh trước | @sec:bik-balance-by-steering |
| $w$ | chiều dài cơ sở, khoảng cách giữa hai điểm tiếp xúc | @sec:bik-balance-by-steering |
| $R$ | bán kính của một lần rẽ | @sec:bik-balance-by-steering |
| $F_\mathrm{N}$ | lực thẳng đứng của mặt đất lên hai bánh xe | @sec:bik-turning |
| $F_\mathrm{f}$ | lực ma sát của mặt đất theo phương ngang qua các bánh xe | @sec:bik-turning |
| $\mu_s$ | hệ số ma sát nghỉ giữa lốp và mặt đường | @sec:bik-turning |
| $R_\mathrm{min}$ | bán kính nhỏ nhất của một lần rẽ ở một tốc độ | @sec:bik-turning |
| $\theta$ | góc cổ lái, giữa trục lái và mặt đất | @sec:bik-steering-geometry |
| $d$ | độ lệch phuộc | @sec:bik-steering-geometry |
| $r$ | bán kính của bánh trước cùng với lốp của nó | @sec:bik-steering-geometry |
| $c$ | khoảng vết | @sec:bik-steering-geometry |
| $c_\mathrm{n}$ | khoảng vết pháp tuyến | @sec:bik-steering-geometry |
| $F_\mathrm{N,F}$ | lực thẳng đứng của mặt đất lên bánh trước | @sec:bik-steering-geometry |
| $F_\mathrm{f,F}$ | lực ma sát của mặt đất lên bánh trước | @sec:bik-steering-geometry |
| $\tau$ | mômen lực đối với trục lái | @sec:bik-steering-geometry |

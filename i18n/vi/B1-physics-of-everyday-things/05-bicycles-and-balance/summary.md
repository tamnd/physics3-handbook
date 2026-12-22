---
title: Tóm tắt
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/summary.md
source_hash: "c0c632a9"
translator: agent
reviewed_by: ""
---

- Giữ thăng bằng bằng cách lái. Nhìn từ phía sau, xe đạp và người đi xe là con lắc ngược, nghiêng góc $\phi$ quanh đường tiếp xúc. Coi khối lượng dồn vào một điểm ở khoảng cách $h$, và giữ thẳng tay lái. Khi đó xe đứng yên tuân theo $\ddot\phi = \phi/T_\mathrm{f}^2$ khi góc nghiêng nhỏ, với hằng số thời gian $T_\mathrm{f} = \sqrt{h/\const{g}}$ (@eq:bik-fall). Bắt đầu đứng yên ở $\phi_0$, xe tới $\phi_1$ lúc $t_1 = T_\mathrm{f}\operatorname{arcosh}(\phi_1/\phi_0)$ (@eq:bik-fall-time). Với $h = \qty{1.1}{m}$, $T_\mathrm{f} = \qty{0.335}{s}$, và xe đổ từ $5°$ tới $30°$ mất $\qty{0.830}{s}$. Góc ban đầu chỉ có mặt qua hàm lôgarit, nên xe đứng yên không thể đứng vững nhờ may mắn. Người đi xe giữ thăng bằng bằng cách lái để đưa các điểm tiếp xúc trở về dưới khối tâm. Góc lái $\delta$ cho đường tròn bán kính $R = w/\delta$ (@eq:bik-turn-radius). Với góc nhỏ và đánh lái chậm, $h\ddot\phi = \const{g}\phi - (v^2/w)\delta$ (@eq:bik-steer-lean). Góc lái giữ nguyên góc nghiêng là $\const{g}w\phi/v^2$. Với góc nghiêng $5°$, góc này là $12{,}3°$ ở $\qty{2.0}{m/s}$ nhưng chỉ $1{,}59°$ ở $\qty{20}{km/h}$, còn khi xe đứng yên thì lái thế nào cũng vô ích. Vết bánh trước lượn qua lại quanh vết bánh sau. Kẻ tiếp tuyến với vết bánh sau rồi đi về phía trước một đoạn $w$, ta rơi đúng vào vết bánh trước (@sec:bik-balance-by-steering).
- Rẽ và nghiêng. Khi rẽ đều trên mặt phẳng, lực của mặt đất hướng dọc theo thân xe tới khối tâm. Góc nghiêng thoả mãn $\tan\phi = v^2/(\const{g}R)$ (@eq:bik-lean), với $R$ là bán kính quỹ đạo của khối tâm. Góc này không phụ thuộc khối lượng hay độ cao, và bằng $17{,}5°$ ở $\qty{20}{km/h}$ trên khúc rẽ bán kính $\qty{10}{m}$. Lực ma sát nghỉ giới hạn góc nghiêng ở $\tan\phi \le \mu_s$ (@eq:bik-lean-limit). Bán kính nhỏ nhất là $R_\mathrm{min} = v^2/(\mu_s\const{g})$ (@eq:bik-min-radius), tức $\qty{3.93}{m}$ ở $\qty{20}{km/h}$ với $\mu_s = 0{,}8$. Phanh hay đạp mạnh khi đang rẽ làm phần ma sát còn lại cho khúc rẽ ít đi. Muốn nghiêng vào khúc rẽ, người đi xe phải lái ngược chiều trước, đó là đánh lái ngược: muốn rẽ trái, trước hết lái sang phải. Đánh lái ngược $2°$ ở $\qty{20}{km/h}$ cho góc nghiêng khoảng $1°$ sau $\qty{0.20}{s}$ (@sec:bik-turning).
- Hình học của bộ lái. Trục lái làm với mặt đất góc cổ lái $\theta$, và phuộc đặt trục bánh ở trước trục lái một đoạn bằng độ lệch $d$. Khoảng vết là $c = (r\cos\theta - d)/\sin\theta$ (@eq:bik-trail). Khoảng vết pháp tuyến, tức khoảng cách từ điểm tiếp xúc tới trục lái, là $c_\mathrm{n} = r\cos\theta - d$ (@eq:bik-normal-trail). Cả hai công thức đúng với lốp mỏng và bánh hướng thẳng về phía trước. Xe đạp đường trường với $73°$, $\qty{45}{mm}$ và $r = \qty{0.34}{m}$ có $c = \qty{56.9}{mm}$. Mỗi độ của góc cổ lái làm khoảng vết đổi chừng $\qty{6}{mm}$. Điểm tiếp xúc nằm sau trục lái, nên cú đẩy ngang làm bánh xoay thẳng theo hướng chuyển động, như bánh xe đẩy siêu thị. Khi xe nghiêng, bánh quay vào phía nghiêng nhờ mômen lực $F_\mathrm{N,F}c_\mathrm{n}\sin\phi$ (@eq:bik-steer-torque), bằng $\qty{1.49}{N m}$ ở $5°$. Khi rẽ đều, nếu ma sát chia theo tỉ lệ tải trọng, mômen này và mômen của lực ma sát triệt tiêu nhau. Khoảng vết âm làm việc buông tay lái trở nên khó, nhưng riêng khoảng vết không đủ để xe tự chạy vững (@sec:bik-steering-geometry).
- Tự ổn định. Xe đạp tự ổn định ở một tốc độ khi, không có người lái, một góc nghiêng hay góc lái nhỏ tự tắt dần. Với góc nghiêng và góc lái nhỏ ở tốc độ không đổi, xe đạp chuẩn tuân theo $\mathbf{M}\ddot{\mathbf{q}} + v\,\mathbf{C}_1\dot{\mathbf{q}} + (\const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2)\mathbf{q} = \mathbf{0}$ (@eq:bik-benchmark). Chuyển động $\mathbf{q}_0e^{\lambda t}$ cho bốn giá trị riêng (@eq:bik-eigen). Một cặp $\sigma \pm i\omega$ là dao động có biên độ biến đổi theo $e^{\sigma t}$, và xe tự ổn định khi mọi phần thực đều âm. Dao động lắc tắt dần trên $v_\mathrm{w} = \qty{4.29}{m/s}$, còn sự lật nghiêng lớn chậm trên $v_\mathrm{c} = \qty{6.02}{m/s}$, nên xe đạp chuẩn tự ổn định từ $\qty{15.5}{km/h}$ tới $\qty{21.7}{km/h}$. Ở $\qty{5}{m/s}$, một lần lắc mất $\qty{1.41}{s}$ và biên độ giảm một nửa sau $\qty{0.894}{s}$. Chuyển động quay của bánh trước xoay nó vào chiều nghiêng với mômen $L\dot\phi$, bằng $\qty{0.8}{N m}$ ở $\qty{0.2}{rad/s}$, nhưng không trực tiếp giữ xe đứng được. Xe đạp không có chuyển động quay của bánh và có khoảng vết âm vẫn tự chạy được, nhờ cách đặt các khối lượng (@sec:bik-self-stability).
- Công suất và phanh. Lực cản lăn là $F_\mathrm{r} = C_\mathrm{rr}\,m\const{g}$ (@eq:bik-rolling). Trên đường bằng, không có gió, công suất là $P = (C_\mathrm{rr}\,m\const{g} + \frac12 C_\mathrm{D}A\,\rho\,v^2)v$ (@eq:bik-power). Với người đi xe mô hình $\qty{80}{kg}$, công suất này là $\qty{107.6}{W}$ ở $\qty{25}{km/h}$. Trên khoảng $\qty{15}{km/h}$, lực cản không khí chiếm phần lớn, và gấp đôi công suất chỉ cho thêm 31 phần trăm tốc độ. Khi xe chậm dần với gia tốc $a$, tải lên bánh sau là $F_\mathrm{N,R} = m(\const{g}b - ah)/w$ (@eq:bik-rear-load). Bánh sau nhấc lên khi $a_\mathrm{max} = \const{g}b/h$ (@eq:bik-brake-limit), bằng $\qty{5.35}{m/s^2}$ với $h = \qty{1.1}{m}$ và $b = \qty{0.6}{m}$, nếu $\mu_s > b/h$. Nếu không, lốp trước trượt trước (@sec:bik-power-and-braking).
- Bài thực hành. Xe đạp không người lái được đẩy ở năm tốc độ, và điện thoại gắn trên khung ghi tốc độ nghiêng. Hai đỉnh cùng dấu cho $\sigma = \ln(A_2/A_1)/T_\mathrm{w}$ và $\omega = 2\pi/T_\mathrm{w}$ (@eq:bik-weave-rate). Trong bản ghi mẫu mô phỏng, dao động lắc lớn dần ở $\qty{3.79}{m/s}$ và tắt dần ở $\qty{4.86}{m/s}$, nên $\sigma$ đổi dấu gần $v_\mathrm{w}$ (@lab:bik-riderless).
- Quan niệm sai. Bánh xe không giữ xe đạp đứng như những con quay hồi chuyển, và khoảng vết tự nó cũng không giữ xe đứng. Người đi xe rẽ bằng cách lái ngược chiều trước, không chỉ bằng cách nghiêng người. Xe đạp chậm khó giữ thăng bằng hơn, và xe đứng yên với tay lái giữ thẳng thì không thể giữ thăng bằng (@sec:bik-misconceptions).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| hằng số thời gian khi xe đạp đứng yên đổ | $T_\mathrm{f}$ | $\sqrt{h/\const{g}}$ | $\mathrm{s}$ |
| thời gian để đổ từ $\phi_0$ tới $\phi_1$, góc nghiêng nhỏ | $t_1$ | $T_\mathrm{f}\operatorname{arcosh}(\phi_1/\phi_0)$ | $\mathrm{s}$ |
| bán kính khúc rẽ khi góc lái nhỏ | $R$ | $w/\delta$ | $\mathrm{m}$ |
| góc nghiêng của xe đạp đang chạy, góc nhỏ | $\ddot\phi$ | $(\const{g}\phi - v^2\delta/w)/h$ | $\mathrm{rad/s^2}$ |
| góc nghiêng khi rẽ đều | $\phi$ | $\arctan(v^2/(\const{g}R))$ | $\mathrm{rad}$ |
| bán kính nhỏ nhất của khúc rẽ | $R_\mathrm{min}$ | $v^2/(\mu_s\const{g})$ | $\mathrm{m}$ |
| khoảng vết | $c$ | $(r\cos\theta - d)/\sin\theta$ | $\mathrm{m}$ |
| khoảng vết pháp tuyến | $c_\mathrm{n}$ | $r\cos\theta - d$ | $\mathrm{m}$ |
| mômen lái của mặt đất lên bánh trước đang nghiêng | $\tau$ | $F_\mathrm{N,F}\,c_\mathrm{n}\sin\phi$ | $\mathrm{N\,m}$ |
| tốc độ của một chuyển động của xe đạp chuẩn | $\lambda$ | một nghiệm của $\det(\lambda^2\mathbf{M} + \lambda v\,\mathbf{C}_1 + \const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2) = 0$ | $\mathrm{s^{-1}}$ |
| mômen động lượng riêng của bánh trước | $L$ | $Iv/r$ | $\mathrm{kg\,m^2/s}$ |
| lực cản lăn | $F_\mathrm{r}$ | $C_\mathrm{rr}\,m\const{g}$ | $\mathrm{N}$ |
| công suất đạp xe trên đường bằng, không có gió | $P$ | $(C_\mathrm{rr}\,m\const{g} + \frac12 C_\mathrm{D}A\,\rho\,v^2)v$ | $\mathrm{W}$ |
| tải lên bánh sau khi phanh | $F_\mathrm{N,R}$ | $m(\const{g}b - ah)/w$ | $\mathrm{N}$ |
| gia tốc hãm lớn nhất trước khi bánh sau nhấc lên | $a_\mathrm{max}$ | $\const{g}b/h$ | $\mathrm{m/s^2}$ |
| tốc độ lớn dần của dao động lắc, từ hai đỉnh | $\sigma$ | $\ln(A_2/A_1)/T_\mathrm{w}$ | $\mathrm{s^{-1}}$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\phi$ | góc nghiêng của xe đạp và người đi xe so với phương thẳng đứng | @sec:bik-balance-by-steering |
| $h$ | khoảng cách từ khối tâm tới đường tiếp xúc | @sec:bik-balance-by-steering |
| $T_\mathrm{f}$ | hằng số thời gian khi xe đạp đứng yên đổ | @sec:bik-balance-by-steering |
| $\phi_0$, $\phi_1$ | góc nghiêng lúc bắt đầu và lúc kết thúc cú đổ | @sec:bik-balance-by-steering |
| $t_1$ | thời gian để đổ từ $\phi_0$ tới $\phi_1$ | @sec:bik-balance-by-steering |
| $\delta$ | góc lái của bánh trước | @sec:bik-balance-by-steering |
| $w$ | chiều dài cơ sở, khoảng cách giữa hai điểm tiếp xúc | @sec:bik-balance-by-steering |
| $R$ | bán kính khúc rẽ | @sec:bik-balance-by-steering |
| $F_\mathrm{N}$ | lực thẳng đứng của mặt đất lên hai bánh xe | @sec:bik-turning |
| $F_\mathrm{f}$ | lực ma sát của mặt đất theo phương ngang, vuông góc với bánh xe | @sec:bik-turning |
| $\mu_s$ | hệ số ma sát nghỉ giữa lốp và mặt đường | @sec:bik-turning |
| $R_\mathrm{min}$ | bán kính nhỏ nhất của khúc rẽ ở một tốc độ cho trước | @sec:bik-turning |
| $\theta$ | góc cổ lái, giữa trục lái và mặt đất | @sec:bik-steering-geometry |
| $d$ | độ lệch phuộc | @sec:bik-steering-geometry |
| $r$ | bán kính bánh trước tính cả lốp | @sec:bik-steering-geometry |
| $c$ | khoảng vết | @sec:bik-steering-geometry |
| $c_\mathrm{n}$ | khoảng vết pháp tuyến | @sec:bik-steering-geometry |
| $F_\mathrm{N,F}$ | lực thẳng đứng của mặt đất lên bánh trước | @sec:bik-steering-geometry |
| $F_\mathrm{f,F}$ | lực ma sát của mặt đất lên bánh trước | @sec:bik-steering-geometry |
| $\tau$ | mômen lực đối với trục lái | @sec:bik-steering-geometry |
| $\mathbf{q}$ | cột gồm góc nghiêng và góc lái | @sec:bik-self-stability |
| $\mathbf{M}$ | ma trận các khối lượng và mômen quán tính của xe đạp chuẩn | @sec:bik-self-stability |
| $\mathbf{C}_1$ | ma trận các số hạng chứa $v$ của xe đạp chuẩn | @sec:bik-self-stability |
| $\mathbf{K}_0$ | ma trận các mômen của trọng lực của xe đạp chuẩn | @sec:bik-self-stability |
| $\mathbf{K}_2$ | ma trận các số hạng chứa $v^2$ của xe đạp chuẩn | @sec:bik-self-stability |
| $\lambda$ | giá trị riêng, tốc độ của một chuyển động | @sec:bik-self-stability |
| $\sigma$ | phần thực của giá trị riêng, tốc độ lớn dần của dao động | @sec:bik-self-stability |
| $\omega$ | tần số góc của dao động | @sec:bik-self-stability |
| $v_\mathrm{w}$ | tốc độ dao động lắc | @sec:bik-self-stability |
| $v_\mathrm{c}$ | tốc độ lật nghiêng | @sec:bik-self-stability |
| $I$ | mômen quán tính của bánh trước quanh trục bánh | @sec:bik-self-stability |
| $L$ | mômen động lượng riêng của bánh trước | @sec:bik-self-stability |
| $\Omega$ | tốc độ tuế sai | @sec:bik-self-stability |
| $F_\mathrm{r}$ | lực cản lăn | @sec:bik-power-and-braking |
| $C_\mathrm{rr}$ | hệ số cản lăn | @sec:bik-power-and-braking |
| $C_\mathrm{D}A$ | hệ số cản nhân với diện tích mặt trước | @sec:bik-power-and-braking |
| $\rho$ | khối lượng riêng của không khí | @sec:bik-power-and-braking |
| $P$ | công suất của người đi xe | @sec:bik-power-and-braking |
| $a$ | gia tốc hãm | @sec:bik-power-and-braking |
| $b$ | khoảng cách từ khối tâm ra sau tới điểm tiếp xúc trước | @sec:bik-power-and-braking |
| $F_\mathrm{N,R}$ | lực thẳng đứng của mặt đất lên bánh sau | @sec:bik-power-and-braking |
| $a_\mathrm{max}$ | gia tốc hãm lớn nhất trước khi bánh sau nhấc lên | @sec:bik-power-and-braking |
| $T_\mathrm{w}$ | chu kì của dao động lắc | @lab:bik-riderless |
| $A_1$ | độ lớn của đỉnh thứ nhất của tốc độ nghiêng | @lab:bik-riderless |
| $A_2$ | độ lớn của đỉnh thứ hai của tốc độ nghiêng | @lab:bik-riderless |

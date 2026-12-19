---
title: Các đại lượng góc
source: content/M1-mechanics/08-rotation/01-angular-quantities.md
source_hash: "ff8c6aae"
translator: agent:m1ch08
reviewed_by: ""
---

Cho đến nay ta coi mỗi vật là một chất điểm, hoặc chỉ theo dõi khối tâm của nó. Như vậy là đủ cho một cái hộp trượt, nhưng không đủ cho một bánh xe. Một bánh xe trên trục cố định có thể quay nhanh trong khi tâm của nó đứng yên. Để mô tả chuyển động quay, ta cần các đại lượng mới: một góc cho biết vật đã quay được bao nhiêu, và các tốc độ biến thiên của góc đó.

## Vật rắn và góc quay của nó

::: definition def:rigid-body (Vật rắn)
**Vật rắn** là vật mà khoảng cách giữa hai điểm bất kì của nó không đổi khi vật chuyển động.
:::

Không có vật thật nào là rắn tuyệt đối. Một bánh xe hơi cong khi chịu tải, và một lon súp chứa chất lỏng có thể chảy. Nhưng với nhiều vật, sự thay đổi hình dạng quá nhỏ để có ảnh hưởng, và mô hình vật rắn cho kết quả tốt. Trước hết ta nghiên cứu một vật rắn quay quanh một trục cố định, như cánh cửa trên bản lề hay cánh quạt trên trục của nó.

Khi một vật rắn quay quanh một trục cố định, mỗi điểm của nó chuyển động trên một đường tròn quanh trục. Các đường tròn này nằm trong các mặt phẳng vuông góc với trục, và tâm của chúng nằm trên trục. @fig:rigid-body-axis cho thấy một vật phẳng nhìn dọc theo trục quay. Vẽ trên vật một đoạn thẳng từ trục O đến một điểm P. Khi vật quay, đoạn thẳng quay theo. Mọi đoạn thẳng trên vật quay được cùng một góc trong cùng một khoảng thời gian, vì khoảng cách giữa các điểm không đổi. Vì vậy một góc duy nhất mô tả vị trí của cả vật.

::: figure fig:rigid-body-axis {fig=m1-08-rigid-body-axis width=0.7}
Một vật rắn phẳng quay quanh một trục cố định đi qua O, vuông góc với trang giấy. Đoạn OP của vật hợp với một đường mốc cố định góc $\theta$. Các điểm P và Q chuyển động trên các đường tròn tâm O. Bản sao mờ cho thấy vật ở thời điểm trước đó một chút.
:::

::: definition def:angular-position (Tọa độ góc)
**Tọa độ góc** $\theta$ của một vật quay quanh một trục cố định là góc từ một đường mốc cố định đến một đường thẳng gắn với vật, cả hai đều vuông góc với trục. Ta chọn một chiều quay làm chiều dương, ngược chiều kim đồng hồ trong các hình của chương này, và ta đo $\theta$ bằng radian.
:::

Radian là đơn vị tự nhiên của góc. Trên đường tròn bán kính $r$, góc ở tâm $\theta$ chắn một cung có độ dài
$$ s = r\theta . $$ {#eq:arc-length}
@eq:arc-length là định nghĩa của góc tính bằng radian: $\theta = s/r$. Một radian là góc có cung dài bằng bán kính, khoảng $\qty{57.3}{°}$, như @fig:radian cho thấy. Một vòng quay đầy đủ có cung $2\pi r$, nên bằng $2\pi$ rad. Radian là tỉ số của hai độ dài, nên nó không có thứ nguyên, và ta có thể bỏ đơn vị "rad" trong một tích. Góc tính bằng độ không tuân theo @eq:arc-length. Mọi công thức của chương này đều cần góc tính bằng radian.

::: figure fig:radian {fig=m1-08-radian width=0.75}
(a) Góc ở tâm $\theta$ của đường tròn bán kính $r$ chắn cung $s = r\theta$. (b) Một radian là góc có cung dài bằng bán kính, khoảng $\qty{57.3}{°}$.
:::

## Vận tốc góc và gia tốc góc

Vật quay, và góc của nó thay đổi theo thời gian. Vận tốc góc là tốc độ biến thiên của góc,
$$ \omega = \frac{\mathrm{d}\theta}{\mathrm{d}t} , $$ {#eq:angular-velocity}
tính bằng rad/s. Nó dương khi vật quay ngược chiều kim đồng hồ. Độ lớn $\lvert\omega\rvert$ của nó là tốc độ góc. Các kĩ sư thường cho tốc độ góc bằng số vòng mỗi phút (vòng/phút). Một vòng mỗi phút là $2\pi/\qty{60}{s} = \qty{0.105}{rad/s}$.

::: definition def:angular-acceleration (Gia tốc góc)
**Gia tốc góc** của một vật quay quanh một trục cố định là tốc độ biến thiên của vận tốc góc của nó,
$$ \alpha = \frac{\mathrm{d}\omega}{\mathrm{d}t} = \frac{\mathrm{d}^2\theta}{\mathrm{d}t^2} , $$ {#eq:angular-acceleration}
tính bằng rad/s².
:::

Ba đại lượng $\theta$, $\omega$ và $\alpha$ đóng vai trò của vị trí $x$, vận tốc $v_x$ và gia tốc $a_x$ trong chuyển động thẳng. Phép tính vi tích phân giống nhau, nên các kết quả của Chương 1 vẫn đúng với các kí hiệu mới. Khi $\alpha$ không đổi, phép tích phân ở Chương 1 cho
$$ \omega = \omega_0 + \alpha t, \qquad \theta = \theta_0 + \omega_0 t + \tfrac12\alpha t^2, \qquad \omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0) . $$ {#eq:constant-alpha}

::: example ex:fan-stops (Một cái quạt dừng lại)
Một cái quạt quay với tốc độ 1200 vòng/phút. Bạn tắt quạt, và nó dừng lại sau $t = \qty{8.0}{s}$ với gia tốc góc không đổi. Tìm $\alpha$, và số vòng quạt quay được trước khi dừng.

*Ước lượng.* 1200 vòng/phút là 20 vòng mỗi giây. Với trung bình 10 vòng mỗi giây trong $\qty{8}{s}$, quạt quay được khoảng 80 vòng.

*Lời giải.* Vận tốc góc ban đầu là $\omega_0 = 1200 \times 2\pi/\qty{60}{s} = \qty{125.7}{rad/s}$. Quạt dừng lại tại $t = \qty{8.0}{s}$, nên @eq:constant-alpha cho
$$ \alpha = \frac{0 - \omega_0}{t} = -\frac{\qty{125.7}{rad/s}}{\qty{8.0}{s}} = \qty{-15.7}{rad/s^2} . $$
Góc quay được trong thời gian đó là
$$ \theta - \theta_0 = \omega_0 t + \tfrac12\alpha t^2 = \qty{1005.31}{rad} - \qty{502.65}{rad} = \qty{502.7}{rad} , $$
tức là $502{,}7/(2\pi) = 80{,}0$ vòng. @fig:angular-kinematics-graphs cho thấy $\alpha$, $\omega$ và $\theta$ theo thời gian.

*Kiểm tra.* Góc quay bằng vận tốc góc trung bình nhân với thời gian, $\tfrac12 \times \qty{125.7}{rad/s} \times \qty{8.0}{s} \approx \qty{503}{rad}$, giống như một chiếc xe phanh với gia tốc không đổi. Dấu của $\alpha$ ngược với dấu của $\omega$, nên quạt quay chậm dần.
:::

::: figure fig:angular-kinematics-graphs {fig=m1-08-angular-kinematics-graphs width=1}
Cái quạt của @ex:fan-stops. (a) Gia tốc góc bằng $\qty{-15.7}{rad/s^2}$ cho đến khi quạt dừng tại $\qty{8}{s}$. (b) Vận tốc góc giảm theo đường thẳng từ $\qty{125.7}{rad/s}$ về không. (c) Góc tăng theo đường parabol và dừng ở $\qty{502.7}{rad}$, tức 80 vòng.
:::

## Tốc độ và gia tốc của một điểm

Một điểm P của vật ở khoảng cách $r$ đến trục chuyển động trên đường tròn bán kính $r$. Độ dài cung của nó tính từ đường mốc là $s = r\theta$, và $r$ không đổi. Các đạo hàm của $s$ cho tốc độ của P dọc theo đường tròn và phần gia tốc của nó dọc theo đường tròn.

::: derivation der:v-omega-r (Tốc độ và gia tốc của một điểm trên vật quay)
Lấy đạo hàm $s = r\theta$ theo thời gian, với $r$ không đổi:
$$ v = \frac{\mathrm{d}s}{\mathrm{d}t} = r\frac{\mathrm{d}\theta}{\mathrm{d}t} = \omega r . $$
Vận tốc của P hướng dọc theo đường tròn, vuông góc với bán kính. Lấy đạo hàm thêm một lần:
$$ a_\parallel = \frac{\mathrm{d}v}{\mathrm{d}t} = \alpha r . $$
Đường đi của P là đường tròn bán kính $r$, nên bán kính cong của nó là $r$, và @eq:acceleration-parts cho phần gia tốc hướng vào tâm: $a_\perp = v^2/r = \omega^2 r$.
:::

Vậy một điểm ở khoảng cách $r$ đến trục có
$$ v = \omega r, \qquad a_\parallel = \alpha r, \qquad a_\perp = \omega^2 r . $$ {#eq:v-omega-r}
Mọi điểm của một vật rắn có chung một $\omega$ và một $\alpha$, nhưng tốc độ của chúng tăng tỉ lệ với khoảng cách đến trục, như @fig:v-equals-omega-r cho thấy. Một điểm nằm trên trục thì không chuyển động. @fig:tangential-radial-accel cho thấy hai phần gia tốc của một điểm trên vành của một bánh xe đang quay nhanh dần. Phần $a_\parallel$ dọc theo đường tròn làm thay đổi tốc độ. Phần $a_\perp$ hướng vào trục làm đổi hướng vận tốc. Phần này vẫn có mặt ngay cả khi $\omega$ không đổi.

::: figure fig:v-equals-omega-r {fig=m1-08-v-equals-omega-r width=1 interactive=v-equals-omega-r}
(a) Vận tốc của các điểm trên một đĩa quay ngược chiều kim đồng hồ. Mỗi vận tốc vuông góc với bán kính, và độ lớn của nó là $\omega r$. (b) Tốc độ $v$ theo khoảng cách $r$ đến trục là một đường thẳng đi qua gốc tọa độ, với hệ số góc $\omega$.
:::

::: figure fig:tangential-radial-accel {fig=m1-08-tangential-radial-accel width=0.55}
Một điểm P trên vành của một bánh xe quay ngược chiều kim đồng hồ và nhanh dần. Gia tốc $\mathbf{a}$ của nó có một phần $a_\parallel = \alpha r$ dọc theo vận tốc và một phần $a_\perp = \omega^2 r$ hướng vào trục.
:::

::: example ex:fan-tip (Đầu cánh quạt)
Đầu các cánh của cái quạt trong @ex:fan-stops ở cách trục $r = \qty{0.15}{m}$. Tại thời điểm bạn tắt quạt, tìm tốc độ của một đầu cánh và hai phần gia tốc của nó.

*Lời giải.* Theo @eq:v-omega-r, $v = \omega_0 r = \qty{125.66}{rad/s} \times \qty{0.15}{m} = \qty{18.85}{m/s}$, khoảng $\qty{68}{km/h}$. Phần hướng vào trục là $a_\perp = \omega_0^2 r = (\qty{125.7}{rad/s})^2 \times \qty{0.15}{m} = \qty{2370}{m/s^2}$, khoảng $240\,g$. Phần dọc theo đường tròn là $a_\parallel = \alpha r = \qty{-15.7}{rad/s^2} \times \qty{0.15}{m} = \qty{-2.36}{m/s^2}$.

*Kiểm tra.* Phần hướng vào trục lớn gấp 1000 lần phần dọc theo đường tròn. Vật liệu của cánh quạt phải kéo mỗi đầu cánh về phía trục với một lực bằng khoảng $240$ lần trọng lượng của nó. Một cái quạt bị vỡ sẽ ném các mảnh đi theo tiếp tuyến, với tốc độ $v$.
:::

## Vận tốc góc là một vectơ

Một số có dấu là đủ cho chuyển động quay quanh một trục cố định. Trong không gian, bản thân trục có một hướng, và ta dùng một vectơ. Vectơ $\boldsymbol{\omega}$ hướng dọc theo trục, và độ lớn của nó là tốc độ góc. Chiều của nó cho bởi quy tắc bàn tay phải: khum các ngón tay của bàn tay phải theo chiều quay, ngón cái chỉ chiều của $\boldsymbol{\omega}$. Một bánh xe quay ngược chiều kim đồng hồ khi bạn nhìn từ trên xuống có $\boldsymbol{\omega}$ hướng lên, như @fig:right-hand-rule cho thấy.

::: figure fig:right-hand-rule {fig=m1-08-right-hand-rule width=0.75}
Chiều của vận tốc góc. (a) Nhìn từ trên xuống, đĩa quay ngược chiều kim đồng hồ, và $\boldsymbol{\omega}$ hướng lên. (b) Nhìn từ trên xuống, đĩa quay cùng chiều kim đồng hồ, và $\boldsymbol{\omega}$ hướng xuống.
:::

Với vectơ này, vận tốc của một điểm ở vị trí $\mathbf{r}$ tính từ một điểm trên trục là $\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r}$. Độ lớn của nó là $\omega r\sin\phi$, trong đó $r\sin\phi$ là khoảng cách từ điểm đó đến trục, nên kết quả khớp với @eq:v-omega-r. Với một trục cố định, gia tốc góc $\boldsymbol{\alpha} = \mathrm{d}\boldsymbol{\omega}/\mathrm{d}t$ cũng hướng dọc theo trục: hướng lên khi vật quay nhanh dần theo chiều của @fig:right-hand-rule (a), và hướng xuống khi vật quay chậm dần. Chương 9 dùng các vectơ này khi bản thân trục quay.

::: check chk:angular-quantities
1. Một bánh xe quay được 3,0 vòng. Góc quay tính bằng radian là bao nhiêu? Một điểm trên vành của nó cách trục $\qty{0.30}{m}$. Điểm đó đi được bao xa?
2. Một mũi khoan quay với tốc độ 3000 vòng/phút. Vận tốc góc của nó tính bằng rad/s là bao nhiêu?
3. Hai điểm của một đĩa cách trục $\qty{5}{cm}$ và $\qty{10}{cm}$. So sánh vận tốc góc, tốc độ và gia tốc hướng vào trục của chúng.
4. Một bánh xe quay với vận tốc góc không đổi. Một điểm trên vành của nó có gia tốc không? Theo hướng nào?
5. Nhìn từ trên xuống, một vòng quay ngựa gỗ quay cùng chiều kim đồng hồ. $\boldsymbol{\omega}$ hướng theo chiều nào?
:::

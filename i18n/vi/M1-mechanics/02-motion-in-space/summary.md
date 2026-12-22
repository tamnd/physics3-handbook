---
title: Tóm tắt
source: content/M1-mechanics/02-motion-in-space/summary.md
source_hash: "6d50f782"
translator: agent:m1ch02
reviewed_by: ""
---

@fig:summary-vectors tóm tắt các vectơ của chương tại một điểm trên đường đi.

::: figure fig:summary-vectors {fig=m1-02-summary-vectors width=0.75}
Các vectơ của chương tại một điểm $P$ trên đường đi. Vectơ vị trí $\mathbf{r}$ đi từ gốc $O$ đến $P$. Vận tốc $\mathbf{v}$ tiếp tuyến với đường đi. Gia tốc $\mathbf{a}$ có phần $a_\parallel$ dọc theo đường đi và phần $a_\perp$ hướng về tâm của đường tròn cong, bán kính $\rho$.
:::

- Vectơ vị trí $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ đi từ gốc tọa độ đến vật (@def:position-vector). Độ dịch chuyển $\Delta\mathbf{r}$ là hiệu của hai vectơ vị trí, và các độ dịch chuyển được cộng như các mũi tên. Vectơ không phụ thuộc vào các trục, còn các thành phần của nó thì có (@eq:rotate-components).
- Vận tốc $\mathbf{v} = \dot{\mathbf{r}}$ và gia tốc $\mathbf{a} = \dot{\mathbf{v}}$, tính bằng m/s và m/s², được tính theo từng thành phần khi các vectơ đơn vị cố định (@prop:vector-derivative). Vận tốc tiếp tuyến với đường đi, và độ lớn của nó là tốc độ $v = \mathrm{d}s/\mathrm{d}t$.
- Gia tốc có một phần dọc theo đường đi và một phần vuông góc với nó: $a_\parallel = \mathrm{d}v/\mathrm{d}t$ làm thay đổi tốc độ, và $a_\perp = v^2/\rho$ làm quay vận tốc về phía trong của khúc cong (@prop:tangent-normal-acceleration). Bán kính cong $\rho$, tính bằng mét, là bán kính của đường tròn khớp nhất với đường đi (@def:radius-of-curvature).
- Một vật bị ném có $\mathbf{a} = \mathbf{g}$ (@def:projectile-motion). Chuyển động của nó theo phương ngang có vận tốc không đổi, theo phương thẳng đứng có gia tốc không đổi $-g$; hai chuyển động này không ảnh hưởng đến nhau, và đường đi là một parabol (@eq:projectile-path). Mô hình đúng khi tốc độ nhỏ so với tốc độ giới hạn và đường đi ngắn so với kích thước Trái Đất (@mod:projectile).
- Trên mặt đất phẳng: $t_\text{f} = 2v_0\sin\theta/g$, $R = v_0^2\sin 2\theta/g$ và $y_\text{max} = v_0^2\sin^2\theta/(2g)$. Tầm xa lớn nhất ở 45°, và $\theta$ và $90^\circ - \theta$ cho cùng một tầm xa (@der:projectile-range). Khi ném từ một độ cao, cho $y$ bằng độ cao của điểm chạm đất trong @eq:projectile-position.
- Để ném trúng một điểm, giải phương trình bậc hai theo $\tan\theta$ (@eq:aim-quadratic): hai góc, một góc, hoặc không có góc nào. Các điểm mà một vật bị ném với tốc độ $v_0$ có thể đến được nằm dưới đường bao $y = v_0^2/(2g) - gx^2/(2v_0^2)$ (@eq:safety-envelope).
- Tờ 116v của Galilei khớp với $d = A\sqrt{h}$ với độ tản mát 1,2 phần trăm, và $A$ nhỏ hơn 3 phần trăm so với giá trị của một quả cầu lăn không hao hụt (@sec:galileo-folio).
- Không khí gây thêm một gia tốc ngược hướng với vận tốc: $-(g/v_t)\,\mathbf{v}$ với lực cản tuyến tính và $-(g/v_t^2)\,v\,\mathbf{v}$ với lực cản bậc hai, trong đó $v_t$ là tốc độ giới hạn (@mod:air-drag). Tỉ số $(v/v_t)^2$ cho biết khi nào không khí đáng kể (@est:when-air-matters).
- Lực cản tuyến tính giữ các thành phần tách rời và có một nghiệm chính xác; vật không thể vượt qua $x = v_{0x}v_t/g$ (@der:linear-drag-path). Lực cản bậc hai liên kết các thành phần và cần một nghiệm số. Trong không khí, đường đi không đối xứng, đoạn rơi lâu hơn đoạn lên, và góc tốt nhất nhỏ hơn 45° (@sec:best-angle).
- Trong tọa độ cực của mặt phẳng, $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\theta}}$ quay cùng với vật: $\dot{\hat{\mathbf{r}}} = \dot{\theta}\,\hat{\boldsymbol{\theta}}$ và $\dot{\hat{\boldsymbol{\theta}}} = -\dot{\theta}\,\hat{\mathbf{r}}$ (@prop:polar-unit-derivatives), và $\mathbf{v} = \dot{r}\,\hat{\mathbf{r}} + r\dot{\theta}\,\hat{\boldsymbol{\theta}}$.
- Trong chuyển động tròn đều (@def:uniform-circular-motion) với vận tốc góc $\omega$ (@def:angular-velocity), $v = \omega r$, $T = 2\pi/\omega$, và gia tốc hướng tâm là $\mathbf{a} = -\omega^2\mathbf{r}$, có độ lớn $v^2/r$ (@der:centripetal-acceleration). Khi tốc độ thay đổi, $\mathbf{a}$ có thêm phần $\mathrm{d}v/\mathrm{d}t$ dọc theo chuyển động (@eq:circular-acceleration).
- Phép biến đổi Galilei $\mathbf{r}' = \mathbf{r} - \mathbf{v}_0 t$, $t' = t$ chuyển sang một hệ quy chiếu S' chuyển động với vận tốc không đổi $\mathbf{v}_0$ (@def:galilean-transformation). Vận tốc biến đổi theo $\mathbf{v}' = \mathbf{v} - \mathbf{v}_0$, và vận tốc của B so với A là $\mathbf{v}_\mathrm{BA} = \mathbf{v}_\mathrm{B} - \mathbf{v}_\mathrm{A}$ (@def:relative-velocity). Các vận tốc được cộng như các mũi tên: từ đó ta tìm được hướng mũi của một chiếc thuyền qua sông và độ xiên của mưa nhìn từ ô tô.
- Các hệ quy chiếu chuyển động với vận tốc không đổi so với nhau đo được những vận tốc và đường đi khác nhau, nhưng cùng một gia tốc (@prop:same-acceleration). Một quả bóng thả rơi trong tàu rơi thẳng xuống trong tàu và chuyển động trên một parabol so với mặt đất.
- Trong @lab:salad-spinner, gia tốc của một chiếc điện thoại trong một rổ quay nằm trên một đường thẳng qua gốc tọa độ khi vẽ theo $\omega^2$. Hệ số góc của nó là khoảng cách $r$ từ cảm biến đến trục.
- Phần Lean kiểm tra. physics3-lean kiểm tra @prop:vector-derivative, @prop:tangent-normal-acceleration và @der:projectile-range, và nó phát biểu mô hình của @mod:projectile. Nó lấy sự quay của tiếp tuyến, $\dot{\hat{\mathbf{t}}} = (v/\rho)\,\hat{\mathbf{n}}$, là cho trước; chương này suy ra nó từ bán kính cong.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $\mathbf{r}$; $x, y, z$ | vectơ vị trí; các thành phần của nó | m | @sec:vectors-for-motion |
| $\hat{\mathbf{x}}, \hat{\mathbf{y}}, \hat{\mathbf{z}}$ | các vectơ đơn vị cố định dọc theo các trục | 1 | @sec:vectors-for-motion |
| $\Delta\mathbf{r}$ | độ dịch chuyển | m | @sec:vectors-for-motion |
| $\varphi$ | góc giữa hai hệ trục (cục bộ) | rad | @sec:vectors-for-motion |
| $\mathbf{v}$, $v$ | vận tốc, tốc độ | m/s | @sec:velocity-and-acceleration-vectors |
| $\mathbf{a}$; $a_\parallel$, $a_\perp$ | gia tốc; các phần dọc theo và vuông góc với đường đi | m/s² | @sec:velocity-and-acceleration-vectors |
| $\hat{\mathbf{t}}$, $\hat{\mathbf{n}}$ | vectơ đơn vị tiếp tuyến, vectơ đơn vị pháp tuyến hướng về tâm cong (cục bộ) | 1 | @sec:velocity-and-acceleration-vectors |
| $\rho$ | bán kính cong (cục bộ; khối lượng riêng từ Chương 4) | m | @sec:velocity-and-acceleration-vectors |
| $\psi$ | góc quay của tiếp tuyến (cục bộ) | rad | @sec:velocity-and-acceleration-vectors |
| $\mathbf{g}$, $g$ | gia tốc rơi tự do, độ lớn của nó | m/s² | @sec:projectiles |
| $v_0$, $\theta$ | tốc độ ném, góc ném phía trên phương ngang | m/s, rad | @sec:projectiles |
| $t_\text{f}$, $R$, $y_\text{max}$ | thời gian bay, tầm xa, độ cao lớn nhất | s, m, m | @sec:projectiles |
| $v_t$ | tốc độ giới hạn | m/s | @sec:projectiles-in-air |
| $m$, $d$ | khối lượng và đường kính của một quả bóng (ở đây $d$ cũng là khoảng cách của Galilei, @sec:galileo-folio) | kg, m | @sec:projectiles-in-air |
| $C_\mathrm{D}$, $\rho_\text{air}$, $A$ | hệ số cản, khối lượng riêng của không khí, diện tích tiết diện ($A$ cũng là hằng số trong phép khớp của Galilei, @sec:galileo-folio) | 1, kg/m³, m² | @sec:projectiles-in-air |
| $r$, $\theta$ | tọa độ cực trong mặt phẳng (ở đây $\theta$ là góc cực) | m, rad | @sec:circular-motion |
| $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$ | vectơ đơn vị xuyên tâm và vectơ đơn vị góc | 1 | @sec:circular-motion |
| $\boldsymbol{\omega}$, $\omega$ | vận tốc góc | rad/s | @sec:circular-motion |
| $T$, $f$ | chu kì, tần số | s, Hz | @sec:circular-motion |
| $\mathbf{v}_0$ | vận tốc của hệ S' so với hệ S (ở đây không phải vận tốc ném) | m/s | @sec:relative-motion |
| $\mathbf{r}'$, $\mathbf{v}'$, $\mathbf{a}'$ | vị trí, vận tốc và gia tốc đo trong S' | m, m/s, m/s² | @sec:relative-motion |
| $\mathbf{v}_\mathrm{BA}$ | vận tốc của vật B so với vật A | m/s | @sec:relative-motion |

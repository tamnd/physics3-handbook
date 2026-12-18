---
title: Tóm tắt
source: content/M1-mechanics/02-motion-in-space/summary.md
source_hash: "eea08b30"
translator: agent:m1ch02
reviewed_by: ""
---

- Vectơ vị trí $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ đi từ gốc tọa độ đến vật (@def:position-vector). Một độ dịch chuyển $\Delta\mathbf{r}$ là hiệu của hai vectơ vị trí, và các độ dịch chuyển cộng với nhau như các mũi tên. Vectơ không phụ thuộc vào các trục; các thành phần của nó thì có (@eq:rotate-components).
- Vận tốc $\mathbf{v} = \dot{\mathbf{r}}$ và gia tốc $\mathbf{a} = \dot{\mathbf{v}}$, tính bằng m/s và m/s², được tính theo từng thành phần khi các vectơ đơn vị cố định (@prop:vector-derivative). Vận tốc tiếp tuyến với đường đi, và độ lớn của nó là tốc độ $v = \mathrm{d}s/\mathrm{d}t$.
- Gia tốc có một phần dọc theo đường đi và một phần vuông góc với nó: $a_\parallel = \mathrm{d}v/\mathrm{d}t$ làm thay đổi tốc độ, và $a_\perp = v^2/\rho$ làm quay vận tốc về phía trong của khúc cong (@prop:tangent-normal-acceleration). Bán kính cong $\rho$, tính bằng mét, là bán kính của đường tròn khớp nhất với đường đi (@def:radius-of-curvature).
- Một vật bị ném có $\mathbf{a} = \mathbf{g}$ (@def:projectile-motion). Chuyển động theo phương ngang của nó có vận tốc không đổi và chuyển động theo phương thẳng đứng có gia tốc không đổi $-g$; hai chuyển động không ảnh hưởng đến nhau, và đường đi là một parabol (@eq:projectile-path). Mô hình đúng khi tốc độ nhỏ so với tốc độ giới hạn và đường đi ngắn so với kích thước Trái Đất (@mod:projectile).
- Trên mặt đất phẳng: $t_\text{f} = 2v_0\sin\theta/g$, $R = v_0^2\sin 2\theta/g$ và $y_\text{max} = v_0^2\sin^2\theta/(2g)$. Tầm xa lớn nhất ở 45°, và $\theta$ và $90^\circ - \theta$ cho cùng một tầm xa (@der:projectile-range). Khi ném từ một độ cao, cho $y$ bằng độ cao của điểm chạm đất trong @eq:projectile-position.
- Để ném trúng một điểm, giải phương trình bậc hai theo $\tan\theta$ (@eq:aim-quadratic): hai góc, một góc, hoặc không có góc nào. Các điểm mà một vật bị ném với tốc độ $v_0$ có thể đến được nằm dưới đường bao $y = v_0^2/(2g) - gx^2/(2v_0^2)$ (@eq:safety-envelope).
- Tờ 116v của Galilei khớp với $d = A\sqrt{h}$ với độ tản mát 1,2 phần trăm, và $A$ nhỏ hơn 3 phần trăm so với giá trị của một quả cầu lăn không hao hụt (@sec:galileo-folio).
- Không khí thêm một gia tốc ngược với vận tốc: $-(g/v_t)\,\mathbf{v}$ với lực cản tuyến tính và $-(g/v_t^2)\,v\,\mathbf{v}$ với lực cản bậc hai, trong đó $v_t$ là tốc độ giới hạn (@mod:air-drag). Tỉ số $(v/v_t)^2$ cho biết khi nào không khí đáng kể (@est:when-air-matters).
- Lực cản tuyến tính giữ các thành phần tách rời và có một nghiệm chính xác; vật không thể vượt qua $x = v_{0x}v_t/g$ (@der:linear-drag-path). Lực cản bậc hai liên kết các thành phần và cần một nghiệm số. Trong không khí, đường đi không đối xứng, đoạn rơi lâu hơn đoạn lên, và góc tốt nhất nhỏ hơn 45° (@sec:best-angle).
- Trong tọa độ cực của mặt phẳng, $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\theta}}$ quay cùng với vật: $\dot{\hat{\mathbf{r}}} = \dot{\theta}\,\hat{\boldsymbol{\theta}}$ và $\dot{\hat{\boldsymbol{\theta}}} = -\dot{\theta}\,\hat{\mathbf{r}}$ (@prop:polar-unit-derivatives), và $\mathbf{v} = \dot{r}\,\hat{\mathbf{r}} + r\dot{\theta}\,\hat{\boldsymbol{\theta}}$.
- Trong chuyển động tròn đều (@def:uniform-circular-motion) với vận tốc góc $\omega$ (@def:angular-velocity), $v = \omega r$, $T = 2\pi/\omega$, và gia tốc hướng tâm là $\mathbf{a} = -\omega^2\mathbf{r}$, có độ lớn $v^2/r$ (@der:centripetal-acceleration). Khi tốc độ thay đổi, $\mathbf{a}$ có thêm phần $\mathrm{d}v/\mathrm{d}t$ dọc theo chuyển động (@eq:circular-acceleration).
- Lean kiểm tra gì. physics3-lean kiểm tra @prop:vector-derivative, @prop:tangent-normal-acceleration và @der:projectile-range, và nó phát biểu mô hình của @mod:projectile. Nó coi sự quay của tiếp tuyến, $\dot{\hat{\mathbf{t}}} = (v/\rho)\,\hat{\mathbf{n}}$, là cho trước; chương này suy ra nó từ bán kính cong.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Đơn vị | Mục |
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

---
title: Tóm tắt
source: content/M1-mechanics/08-rotation/summary.md
source_hash: "1838d338"
translator: agent:m1ch08
reviewed_by: ""
---

- Các đại lượng góc. Một vật rắn quay quanh một trục cố định có một tọa độ góc $\theta$, tính bằng radian, với $s = r\theta$ (@eq:arc-length). Vận tốc góc của nó là $\omega = \mathrm{d}\theta/\mathrm{d}t$, và gia tốc góc của nó là $\alpha = \mathrm{d}\omega/\mathrm{d}t$. Với $\alpha$ không đổi, các công thức của chuyển động thẳng vẫn đúng với $\theta$, $\omega$ và $\alpha$ (@eq:constant-alpha). Một điểm ở khoảng cách $r$ đến trục có $v = \omega r$, $a_\parallel = \alpha r$ và $a_\perp = \omega^2 r$ (@eq:v-omega-r). Vectơ $\boldsymbol{\omega}$ hướng dọc theo trục theo quy tắc bàn tay phải.
- Mômen quán tính. Một vật đang quay có động năng $K = \tfrac12 I\omega^2$ (@eq:rotational-kinetic-energy), với $I = \sum m_ir_i^2 = \int r^2\,\mathrm{d}m$. Mômen quán tính phụ thuộc vào khối lượng và khoảng cách của khối lượng đến trục. Một vành mỏng có $MR^2$, một đĩa $\tfrac12 MR^2$, một thanh đối với tâm của nó $\tfrac1{12}ML^2$, một vỏ cầu mỏng $\tfrac23 MR^2$ và một quả cầu đặc $\tfrac25 MR^2$. Bán kính quán tính $k = \sqrt{I/M}$ cho biết khối lượng ở xa trục đến đâu. Trái Đất có $I = 0{,}331MR^2$, vì lõi của nó đặc hơn.
- Các định lí về trục quay. Đối với một trục song song ở khoảng cách $d$ đến khối tâm, $I = I_\mathrm{cm} + Md^2$ (@thm:parallel-axis). Với một vật phẳng trong mặt phẳng $x$-$y$, $I_z = I_x + I_y$ (@thm:perpendicular-axis). Một mômen quán tính thuộc về một vật và một trục cùng nhau.
- Mômen lực. Một lực có mômen $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$ đối với một điểm (@def:torque), có độ lớn $rF\sin\phi = r_\perp F$, trong đó $r_\perp$ là cánh tay đòn. Đơn vị của nó là N m, không phải J. Với một vật rắn trên một trục cố định, $\tau_{\text{ext},z} = I\alpha$ (@eq:tau-i-alpha), khi các nội lực tác dụng dọc theo các đường nối các hạt. Trọng lực tác dụng như một lực $M\mathbf{g}$ đặt tại khối tâm. Một ròng rọc nặng cần các lực căng khác nhau ở hai bên.

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| tọa độ góc | $\theta$ | $s/r$ | rad |
| vận tốc góc | $\omega$ | $\mathrm{d}\theta/\mathrm{d}t$ | rad/s |
| gia tốc góc | $\alpha$ | $\mathrm{d}\omega/\mathrm{d}t$ | rad/s² |
| tốc độ của một điểm | $v$ | $\omega r$ | m/s |
| mômen quán tính | $I$ | $\sum m_ir_i^2 = \int r^2\,\mathrm{d}m$ | kg m² |
| động năng quay | $K$ | $\tfrac12 I\omega^2$ | J |
| bán kính quán tính | $k$ | $\sqrt{I/M}$ | m |
| mômen lực | $\boldsymbol{\tau}$ | $\mathbf{r}\times\mathbf{F}$ | N m |
| định luật quay quanh một trục cố định | | $\tau_{\text{ext},z} = I\alpha$ | |

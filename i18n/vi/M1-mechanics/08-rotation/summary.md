---
title: Tóm tắt
source: content/M1-mechanics/08-rotation/summary.md
source_hash: "b7e55cbb"
translator: agent:m1ch08
reviewed_by: ""
---

- Các đại lượng góc. Một vật rắn quay quanh một trục cố định có một tọa độ góc $\theta$, tính bằng radian, với $s = r\theta$ (@eq:arc-length). Vận tốc góc của nó là $\omega = \mathrm{d}\theta/\mathrm{d}t$, và gia tốc góc của nó là $\alpha = \mathrm{d}\omega/\mathrm{d}t$. Với $\alpha$ không đổi, các công thức của chuyển động thẳng vẫn đúng với $\theta$, $\omega$ và $\alpha$ (@eq:constant-alpha). Một điểm ở khoảng cách $r$ đến trục có $v = \omega r$, $a_\parallel = \alpha r$ và $a_\perp = \omega^2 r$ (@eq:v-omega-r). Vectơ $\boldsymbol{\omega}$ hướng dọc theo trục theo quy tắc bàn tay phải.
- Mômen quán tính. Một vật đang quay có động năng $K = \tfrac12 I\omega^2$ (@eq:rotational-kinetic-energy), với $I = \sum m_ir_i^2 = \int r^2\,\mathrm{d}m$. Mômen quán tính phụ thuộc vào khối lượng và khoảng cách của khối lượng đến trục. Một vành mỏng có $MR^2$, một đĩa $\tfrac12 MR^2$, một thanh đối với tâm của nó $\tfrac1{12}ML^2$, một vỏ cầu mỏng $\tfrac23 MR^2$ và một quả cầu đặc $\tfrac25 MR^2$. Bán kính quán tính $k = \sqrt{I/M}$ cho biết khối lượng ở xa trục đến đâu. Trái Đất có $I = 0{,}331MR^2$, vì lõi của nó đặc hơn.
- Các định lí về trục quay. Đối với một trục song song ở khoảng cách $d$ đến khối tâm, $I = I_\mathrm{cm} + Md^2$ (@thm:parallel-axis). Với một vật phẳng trong mặt phẳng $x$-$y$, $I_z = I_x + I_y$ (@thm:perpendicular-axis). Một mômen quán tính thuộc về một vật và một trục cùng nhau.
- Mômen lực. Một lực có mômen $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$ đối với một điểm (@def:torque), có độ lớn $rF\sin\phi = r_\perp F$, trong đó $r_\perp$ là cánh tay đòn. Đơn vị của nó là N m, không phải J. Với một vật rắn trên một trục cố định, $\tau_{\text{ext},z} = I\alpha$ (@eq:tau-i-alpha), khi các nội lực tác dụng dọc theo các đường nối các hạt. Trọng lực tác dụng như một lực $M\mathbf{g}$ đặt tại khối tâm. Một ròng rọc nặng cần các lực căng khác nhau ở hai bên.
- Công và công suất. Một mômen lực sinh công $W = \int\tau\,\mathrm{d}\theta$ (@eq:work-torque), là diện tích dưới đồ thị của $\tau$ theo $\theta$. Tổng công của các ngoại lực làm thay đổi động năng quay (@eq:work-energy-rotation). Công suất của một mômen lực là $P = \tau\omega$ (@eq:power-torque). Một cặp bánh răng giữ nguyên công suất nhưng thay đổi mômen lực và vận tốc góc theo tỉ số của số răng (@eq:gear-ratio). Một bánh đà tích trữ năng lượng dưới dạng $\tfrac12 I\omega^2$.
- Chuyển động lăn. Một vật lăn không trượt khi $v_\mathrm{cm} = \omega R$ (@def:rolling-without-slipping). Khi đó điểm tiếp xúc đứng yên trong một khoảnh khắc, và điểm cao nhất chuyển động với tốc độ $2v_\mathrm{cm}$. Động năng là $\tfrac12 Mv_\mathrm{cm}^2(1 + I_\mathrm{cm}/MR^2)$ (@eq:rolling-energy). Khi lăn xuống dốc, $a_\mathrm{cm} = g\sin\theta/(1 + I_\mathrm{cm}/MR^2)$ (@eq:rolling-acceleration), không phụ thuộc vào khối lượng hay bán kính. Vì vậy lon đầy thắng quả cầu, quả cầu thắng lon rỗng, và lon rỗng thắng vành. Lực ma sát nghỉ làm vật quay. Nó không sinh công lên một vật đang lăn, và vật trượt khi dốc nghiêng hơn giới hạn của @eq:rolling-limit.
- Tịnh tiến và quay cùng nhau. Khối tâm chuyển động theo $M\mathbf{a}_\mathrm{cm} = \mathbf{F}_\text{ext}$, và vật quay quanh khối tâm theo $\tau_{\mathrm{cm},z} = I_\mathrm{cm}\alpha$ (@eq:tau-cm), kể cả khi khối tâm có gia tốc. Động năng là tổng $\tfrac12Mv_\mathrm{cm}^2 + \tfrac12I_\mathrm{cm}\omega^2$ (@eq:kinetic-energy-split). Hai định luật này giải thích yo-yo, quả bóng bowling trượt trước khi lăn, và cây thước đổ.
- Lean kiểm tra gì. physics3-lean kiểm tra @der:ball-inertia bằng một tích phân trên quả cầu trong ba chiều, và @der:parallel-axis cho một tập hữu hạn các chất điểm. Nó chưa kiểm tra các kết quả khác của chương này.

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
| công của một mômen lực | $W$ | $\int\tau\,\mathrm{d}\theta$ | J |
| công suất của một mômen lực | $P$ | $\tau\omega$ | W |
| lăn không trượt | | $v_\mathrm{cm} = \omega R$ | |
| động năng của một vật lăn | $K$ | $\tfrac12Mv_\mathrm{cm}^2 + \tfrac12I_\mathrm{cm}\omega^2$ | J |
| gia tốc khi lăn xuống dốc | $a_\mathrm{cm}$ | $g\sin\theta/(1 + I_\mathrm{cm}/MR^2)$ | m/s² |
| định luật quay quanh khối tâm | | $\tau_{\mathrm{cm},z} = I_\mathrm{cm}\alpha$ | |

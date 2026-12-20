---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/02-electric-field/summary.md
source_hash: "8aa0db8f"
translator: agent:e1ch02
reviewed_by: ""
---

- Điện trường. Một điện tích làm thay đổi không gian quanh nó: nó tạo ra một điện trường ở đó. Điện trường tại một điểm là lực tác dụng lên một điện tích thử nhỏ $q_0$ tại điểm đó, chia cho $q_0$: $\mathbf{E} = \mathbf{F}/q_0$, đo bằng N/C (@def:efl-field). Một điện tích $q$ tại điểm đó chịu lực $\mathbf{F} = q\mathbf{E}$, cùng chiều $\mathbf{E}$ khi $q > 0$ và ngược chiều khi $q < 0$.
- Điện tích điểm. Một điện tích điểm $q$ cho $\mathbf{E} = kq\,\hat{\mathbf{r}}/r^2$ (@eq:efl-point), hướng ra xa điện tích dương và hướng vào điện tích âm. Điện trường của nhiều điện tích cộng lại theo quy tắc cộng vectơ (@eq:efl-superposition). Tại trung điểm của hai điện tích $\pm \qty{5.0}{nC}$ cách nhau \qty{10}{cm}, hai điện trường cộng lại thành $\qty{3.6e4}{N/C}$.
- Mạnh đến đâu. Điện trường trong tự nhiên đi từ khoảng \qty{100}{N/C} khi trời quang tới $\qty{5e11}{N/C}$ tại vị trí của electron trong nguyên tử hiđrô và khoảng $\qty{2e21}{N/C}$ tại bề mặt hạt nhân urani. Không khí bị đánh thủng ở khoảng $\qty{3e6}{N/C}$, và một tia lửa điện phóng qua.
- Đường sức điện. Một đường sức điện đi theo hướng của $\mathbf{E}$ tại mỗi điểm (@def:efl-field-line). Các đường sức bắt đầu trên các điện tích dương và kết thúc trên các điện tích âm hoặc đi ra rất xa. Số đường tỉ lệ với điện tích, chúng không bao giờ cắt nhau ở chỗ $\mathbf{E} \neq 0$, và mật độ của chúng cho biết độ mạnh của điện trường. Máy tính vẽ chúng bằng cách giải $\mathrm{d}\mathbf{r}/\mathrm{d}s = \mathbf{E}/|\mathbf{E}|$ (@eq:efl-line-ode).
- Lưỡng cực. Hai điện tích $\pm q$ cách nhau $d$ có mômen lưỡng cực điện $\mathbf{p} = q\mathbf{d}$, hướng từ $-q$ tới $+q$ (@def:efl-dipole). Ở xa, điện trường bằng $2kp/r^3$ trên trục, cùng chiều $\mathbf{p}$, và $kp/r^3$ trên đường trung trực, ngược chiều $\mathbf{p}$ (@eq:efl-dipole-far). Tại $5d$, các giới hạn này sai khác điện trường đúng không quá 2 %. Một phân tử nước là một lưỡng cực với $p = \qty{6.2e-30}{C m}$.
- Điện tích phân bố liên tục. Chia vật thành các phần nhỏ $\mathrm{d}q = \lambda\,\mathrm{d}l$, $\sigma\,\mathrm{d}A$ hoặc $\rho\,\mathrm{d}V$, rồi lấy tích phân điện trường của các phần đó (@eq:efl-continuous). Dùng tính đối xứng để bỏ các thành phần triệt tiêu nhau, và kiểm tra kết quả ở xa và ở gần.
- Bốn hình dạng. Một thanh cho $kQ/(x\sqrt{x^2 + L^2/4})$ trên đường trung trực của nó (@eq:efl-rod), và ở gần một đường dài cho $2k\lambda/x$ (@eq:efl-line). Một vòng cho $kQz/(z^2 + R^2)^{3/2}$ trên trục của nó (@eq:efl-ring). Một đĩa cho $(\sigma/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ (@eq:efl-disc), và một mặt phẳng vô hạn cho $\sigma/2\varepsilon_0$ ở mọi khoảng cách (@eq:efl-plane). Hai mặt phẳng mang $\pm\sigma$ cho $\sigma/\varepsilon_0$ ở giữa chúng và bằng không ở bên ngoài.
- Chuyển động. Một điện trường đều có cùng độ lớn và hướng ở mọi nơi (@def:efl-uniform-field). Trong đó một điện tích có gia tốc không đổi $q\mathbf{E}/m$, và một điện tích đi vào theo phương vuông góc với $\mathbf{E}$ chuyển động trên parabol $y = qEx^2/(2mv_0^2)$ (@eq:efl-parabola). Hai bản dài $l$ làm nó lệch một góc với $\tan\theta = qEl/(mv_0^2)$ (@eq:efl-deflection). Ống tia âm cực và máy in phun lái electron và giọt mực theo cách này. Thomson cân bằng độ lệch này với một độ lệch do từ trường và tìm được $m/e$ của tia âm cực, nhỏ hơn một nghìn lần so với ion hiđrô (@eq:efl-thomson).
- Lưỡng cực trong điện trường. Điện trường đều không tác dụng lực tổng hợp lên lưỡng cực nhưng cho mômen lực $\boldsymbol{\tau} = \mathbf{p} \times \mathbf{E}$ (@eq:efl-dipole-torque) và năng lượng $U = -\mathbf{p}\cdot\mathbf{E}$ (@eq:efl-dipole-energy). Điện trường không đều kéo một lưỡng cực cùng chiều $\mathbf{E}$ về phía điện trường mạnh hơn, $F_z = p\,\mathrm{d}E/\mathrm{d}z$ (@eq:efl-dipole-force). Ở nhiệt độ phòng, điện trường $10^5\ \mathrm{N/C}$ hầu như không sắp xếp được các phân tử nước, nhưng điện trường gần một ion thì làm được.
- Máy đo bằng vỏ lon. Một lá nhôm trên vỏ lon nước ngọt xòe ra với $\sin\theta \propto E^2$ (@eq:efl-can-meter). Phép khớp log-log của góc theo khoảng cách tới một quả bóng tích điện cho điện trường theo $r^{-1{,}95 \pm 0{,}11}$, phù hợp với $1/r^2$.

@fig:efl-summary-laws cho thấy điện trường giảm theo khoảng cách như thế nào với các hình dạng của chương.

::: figure fig:efl-summary-laws {fig=e1-02-summary-laws width=0.8}
Điện trường giảm theo khoảng cách $r$ như thế nào, mỗi đường được chọn bằng 1 tại $r = 1$, trên các trục log-log. Một mặt phẳng vô hạn cho cùng một điện trường ở mọi khoảng cách, một đường dài cho $1/r$, một điện tích điểm cho $1/r^2$ và một lưỡng cực ở xa cho $1/r^3$. Hệ số góc của mỗi đường là số mũ của $r$.
:::

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| điện trường | $\mathbf{E}$ | $\mathbf{F}/q_0$ | N/C |
| điện trường của một điện tích điểm | $E$ | $k\lvert q\rvert/r^2$ | N/C |
| hằng số Coulomb | $k$ | $1/(4\pi\varepsilon_0) = 8{,}99 \times 10^9$ | N m²/C² |
| mômen lưỡng cực điện | $\mathbf{p}$ | $q\mathbf{d}$ | C m |
| điện trường lưỡng cực ở xa, trên trục | $E$ | $2kp/r^3$ | N/C |
| điện trường lưỡng cực ở xa, trên đường trung trực | $E$ | $kp/r^3$ | N/C |
| mật độ điện tích dài | $\lambda$ | $\mathrm{d}q/\mathrm{d}l$ | C/m |
| mật độ điện tích mặt | $\sigma$ | $\mathrm{d}q/\mathrm{d}A$ | C/m² |
| mật độ điện tích khối | $\rho$ | $\mathrm{d}q/\mathrm{d}V$ | C/m³ |
| điện trường gần một đường dài | $E$ | $2k\lambda/x$ | N/C |
| điện trường của một mặt phẳng vô hạn | $E$ | $\sigma/2\varepsilon_0$ | N/C |
| quỹ đạo trong điện trường đều | $y$ | $qEx^2/(2mv_0^2)$ | m |
| góc lệch | $\tan\theta$ | $qEl/(mv_0^2)$ | không có |
| mômen lực lên lưỡng cực | $\boldsymbol{\tau}$ | $\mathbf{p} \times \mathbf{E}$ | N m |
| năng lượng của lưỡng cực | $U$ | $-\mathbf{p}\cdot\mathbf{E}$ | J |

---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/02-electric-field/summary.md
source_hash: "f7bea082"
translator: agent:e1ch02
reviewed_by: ""
---

- Điện trường. Một điện tích làm thay đổi không gian quanh nó: nó tạo ra một điện trường ở đó. Điện trường tại một điểm là lực tác dụng lên một điện tích thử nhỏ $q_0$ tại điểm đó, chia cho $q_0$: $\mathbf{E} = \mathbf{F}/q_0$, đo bằng N/C (@def:efl-field). Một điện tích $q$ tại điểm đó chịu lực $\mathbf{F} = q\mathbf{E}$, cùng chiều $\mathbf{E}$ khi $q > 0$ và ngược chiều khi $q < 0$.
- Điện tích điểm. Một điện tích điểm $q$ cho $\mathbf{E} = kq\,\hat{\mathbf{r}}/r^2$ (@eq:efl-point), hướng ra xa điện tích dương và hướng vào điện tích âm. Điện trường của nhiều điện tích cộng lại theo quy tắc cộng vectơ (@eq:efl-superposition). Tại trung điểm của hai điện tích $\pm 5{,}0\ \mathrm{nC}$ cách nhau 10 cm, hai điện trường cộng lại thành $3{,}6 \times 10^4\ \mathrm{N/C}$.
- Mạnh đến đâu. Điện trường trong tự nhiên đi từ khoảng 100 N/C khi trời quang tới $5 \times 10^{11}\ \mathrm{N/C}$ tại vị trí của êlectron trong nguyên tử hiđrô. Không khí bị đánh thủng ở khoảng $3 \times 10^6\ \mathrm{N/C}$, và một tia lửa điện phóng qua.
- Đường sức điện. Một đường sức điện đi theo hướng của $\mathbf{E}$ tại mỗi điểm (@def:efl-field-line). Các đường sức bắt đầu trên các điện tích dương và kết thúc trên các điện tích âm hoặc đi ra rất xa. Số đường tỉ lệ với điện tích, chúng không bao giờ cắt nhau ở chỗ $\mathbf{E} \neq 0$, và mật độ của chúng cho biết độ mạnh của điện trường. Máy tính vẽ chúng bằng cách giải $\mathrm{d}\mathbf{r}/\mathrm{d}s = \mathbf{E}/|\mathbf{E}|$ (@eq:efl-line-ode).
- Lưỡng cực. Hai điện tích $\pm q$ cách nhau $d$ có mômen lưỡng cực điện $\mathbf{p} = q\mathbf{d}$, hướng từ $-q$ tới $+q$ (@def:efl-dipole). Ở xa, điện trường bằng $2kp/r^3$ trên trục, cùng chiều $\mathbf{p}$, và $kp/r^3$ trên đường trung trực, ngược chiều $\mathbf{p}$ (@eq:efl-dipole-far). Tại $5d$, các giới hạn này sai khác điện trường đúng không quá 2 %. Một phân tử nước là một lưỡng cực với $p = 6{,}2 \times 10^{-30}\ \mathrm{C\,m}$.
- Điện tích phân bố liên tục. Chia vật thành các phần nhỏ $\mathrm{d}q = \lambda\,\mathrm{d}l$, $\sigma\,\mathrm{d}A$ hoặc $\rho\,\mathrm{d}V$, rồi lấy tích phân điện trường của các phần đó (@eq:efl-continuous). Dùng tính đối xứng để bỏ các thành phần triệt tiêu nhau, và kiểm tra kết quả ở xa và ở gần.
- Bốn hình dạng. Một thanh cho $kQ/(x\sqrt{x^2 + L^2/4})$ trên đường trung trực của nó (@eq:efl-rod), và ở gần một đường dài cho $2k\lambda/x$ (@eq:efl-line). Một vòng cho $kQz/(z^2 + R^2)^{3/2}$ trên trục của nó (@eq:efl-ring). Một đĩa cho $(\sigma/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ (@eq:efl-disc), và một mặt phẳng vô hạn cho $\sigma/2\varepsilon_0$ ở mọi khoảng cách (@eq:efl-plane). Hai mặt phẳng mang $\pm\sigma$ cho $\sigma/\varepsilon_0$ ở giữa chúng và bằng không ở bên ngoài.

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

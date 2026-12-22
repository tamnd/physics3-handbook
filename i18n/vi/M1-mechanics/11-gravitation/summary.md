---
title: Tóm tắt
source: content/M1-mechanics/11-gravitation/summary.md
source_hash: "447411ef"
translator: agent:m1ch11
reviewed_by: ""
---

- Phép thử Mặt Trăng. Mặt Trăng chuyển động trên một đường gần tròn bán kính $r = 60{,}3R_\oplus$ với chu kì \qty{27.32}{d}, nên gia tốc của nó hướng về Trái Đất là $4\pi^2 r/T^2 = \qty{2.72e-3}{m/s^2}$ (@eq:moon-acceleration). Giá trị đó là $g/3600$, gần bằng $g(R_\oplus/r)^2$: lực hút của Trái Đất giảm theo nghịch đảo bình phương khoảng cách đến tâm của nó (@xp:moon-test). Các vệ tinh của Sao Mộc cho cùng định luật đó, với hệ số góc $-2$ trên một đồ thị log-log.
- Định luật hấp dẫn. Hai chất điểm hút nhau bằng lực $\mathbf{F}_\text{1 lên 2} = -Gm_1m_2\hat{\mathbf{r}}/r^2$ (@law:gravitation), với $G = \const[3]{G}$ cho mọi cặp vật. Hai lực là một cặp lực tương tác của định luật 3 Newton. Lực hút của nhiều vật cộng với nhau như các vectơ.
- Trường hấp dẫn. Trường $\mathbf{g} = \mathbf{F}/m$ là lực tác dụng lên một vật thử nhỏ trên một đơn vị khối lượng (@def:gravitational-field). Với một chất điểm, nó bằng $-GM\hat{\mathbf{r}}/r^2$. Trường của nhiều vật cộng với nhau. Giữa Trái Đất và Mặt Trăng, trường bằng không tại điểm cách Trái Đất 0,900 khoảng cách giữa hai vật.
- Khối lượng hấp dẫn và khối lượng quán tính. Khối lượng trong định luật hấp dẫn và khối lượng trong định luật 2 Newton bằng nhau, đến vài phần $10^{15}$. Vì thế mọi vật rơi với cùng một gia tốc $\mathbf{g}$ ở nơi không khí không đáng kể.
- Định lí vỏ cầu. Một vỏ cầu đồng nhất mỏng hút một vật ở bên ngoài như thể toàn bộ khối lượng của nó tập trung ở tâm, và cho trường bằng không tại mọi điểm bên trong (@eq:shell-theorem). Chứng minh cộng các lực hút của các vành tròn (@der:shell-theorem). Vì thế một quả cầu có khối lượng riêng chỉ phụ thuộc vào $r$ hút một vật ở bên ngoài như một chất điểm đặt ở tâm của nó.
- Trường bên trong một quả cầu. Tại bán kính $r$ bên trong một quả cầu, $g = Gm(r)/r^2$, trong đó $m(r)$ là khối lượng nằm bên trong bán kính $r$ (@eq:field-inside-ball). Với một quả cầu đồng nhất, $g = g_\text{s}r/R$. Trong Trái Đất thực, với lõi có khối lượng riêng lớn, $g$ giữ ở gần \qty{10}{m/s^2} suốt lớp phủ và đạt cực đại \qty{10.7}{m/s^2} ở mặt trên của lõi.
- Đường hầm xuyên Trái Đất. Trong một Trái Đất đồng nhất, lực dọc theo một đường hầm thẳng bất kì là $-mg_\text{s}x/R$. Vì thế một quả bóng dao động điều hòa với chu kì $2\pi\sqrt{R/g_\text{s}}$, khoảng 84 phút. Với Trái Đất theo mô hình PREM, chuyến đi qua tâm mất 38,2 phút, không phải 42 phút.
- Thế năng. Công của lực hấp dẫn chỉ phụ thuộc vào khoảng cách ở hai đầu (@eq:work-gravitation), nên lực hấp dẫn là lực thế. Với mốc không ở vô cực, $U = -GMm/r$ (@der:gravitational-potential-energy). Gần mặt đất, độ biến thiên là $mg_\text{s}h(1 - h/R + \cdots)$, nên $mgh$ là số hạng đầu tiên của nó, đúng đến khoảng $h/R$.
- Thế hấp dẫn. Bên ngoài một vật hình cầu, $\Phi = U/m = -GM/r$, và trường là $\mathbf{g} = -\nabla\Phi$. Bên trong một quả cầu đồng nhất, $\Phi = -GM(3R^2 - r^2)/(2R^3)$.
- Tốc độ vũ trụ cấp II. Một vật thoát ra khi năng lượng $\tfrac12 mv^2 - GMm/r$ của nó không âm, tức là khi $v \ge v_\text{esc} = \sqrt{2GM/r}$ (@der:escape-speed), bất kể khối lượng của nó và hướng của vận tốc: \qty{11.2}{km/s} từ Trái Đất và \qty{2.38}{km/s} từ Mặt Trăng.
- g trên Trái Đất thật. $g$ giảm khoảng \qty{3.1e-6}{m/s^2} cho mỗi mét độ cao, và ở độ cao của ISS nó bằng 0,88 giá trị tại mặt đất. Sự quay và hình dạng dẹt của Trái Đất làm $g$ tăng từ \qty{9.780}{m/s^2} ở xích đạo đến \qty{9.832}{m/s^2} ở hai cực (@eq:normal-gravity). Những khối đặc hay rỗng dưới lòng đất gây ra những dị thường nhỏ. Giá trị chuẩn $g_\text{n} = \const{g_n}$ được cố định theo quy ước.
- Cân Trái Đất. Một cân xoắn quay một góc $\theta$ dưới tác dụng của một mômen lực, và chu kì của nó cho hằng số xoắn $\kappa = 4\pi^2I/T^2$. Vậy $G = 2\pi^2Lr^2\theta/(MT^2)$ (@eq:cavendish-g). 29 giá trị của Cavendish cho khối lượng riêng trung bình bằng 5,448(41) lần khối lượng riêng của nước, và $G = \qty{6.75(5)e-11}{m^3 kg^-1 s^-2}$, lớn hơn giá trị ngày nay 1,1 phần trăm. $G$ là hằng số cơ bản được biết kém chính xác nhất, đến 2,2 phần $10^5$.
- Các bài thí nghiệm. Một con lắc đo bằng điện thoại, với đồ thị $T^2L$ theo $L^2$, cho $g$ tại chỗ với độ chính xác khoảng 0,2 phần trăm. Số liệu của Cavendish cho khối lượng riêng của Trái Đất cùng với độ bất định của nó. @fig:summary-gravitation đặt trường, thế và cân xoắn cạnh nhau.

::: figure fig:summary-gravitation {fig=m1-11-summary-gravitation width=1}
Toàn bộ chương trên một trang. (a) Trường $g(r)$ của Trái Đất từ tâm đến bốn lần bán kính: tăng ở bên trong, đạt đỉnh tại lõi, và giảm theo $1/r^2$ ở bên ngoài. (b) Thế $\Phi(r)$, với năng lượng để thoát ra ở mức không. (c) Cân xoắn, cho $G$ và khối lượng của Trái Đất.
:::

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| gia tốc hướng tâm trên một quỹ đạo tròn | $a$ | $4\pi^2 r/T^2$ | $\mathrm{m/s^2}$ |
| lực hấp dẫn giữa các chất điểm | $F$ | $Gm_1m_2/r^2$ | N |
| hằng số hấp dẫn | $G$ | $\const[3]{G}$ | $\mathrm{N\,m^2/kg^2}$ |
| trường hấp dẫn | $\mathbf{g}$ | $\mathbf{F}/m$ | $\mathrm{N/kg} = \mathrm{m/s^2}$ |
| trường của một chất điểm hay một quả cầu, ở bên ngoài | $g$ | $GM/r^2$ | $\mathrm{m/s^2}$ |
| trường bên trong một vật hình cầu | $g$ | $Gm(r)/r^2$ | $\mathrm{m/s^2}$ |
| trường bên trong một quả cầu đồng nhất | $g$ | $g_\text{s}r/R$ | $\mathrm{m/s^2}$ |
| chu kì của một đường hầm xuyên qua quả cầu đồng nhất | $T$ | $2\pi\sqrt{R/g_\text{s}}$ | s |
| thế năng của hai khối lượng | $U$ | $-GMm/r$ | J |
| thế hấp dẫn | $\Phi$ | $-GM/r$ | $\mathrm{J/kg}$ |
| tốc độ vũ trụ cấp II | $v_\text{esc}$ | $\sqrt{2GM/r}$ | $\mathrm{m/s}$ |
| trường tại độ cao $h$ | $g$ | $g_\text{s}R^2/(R + h)^2$ | $\mathrm{m/s^2}$ |
| hằng số xoắn tính từ chu kì | $\kappa$ | $4\pi^2I/T^2$ | $\mathrm{N\,m/rad}$ |
| $G$ từ cân xoắn | $G$ | $2\pi^2Lr^2\theta/(MT^2)$ | $\mathrm{m^3\,kg^{-1}\,s^{-2}}$ |
| khối lượng riêng trung bình của Trái Đất | $\rho$ | $3g_\text{s}/(4\pi GR)$ | $\mathrm{kg/m^3}$ |

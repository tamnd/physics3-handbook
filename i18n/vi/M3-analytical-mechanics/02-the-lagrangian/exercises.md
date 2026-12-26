---
title: Bài tập
source: content/M3-analytical-mechanics/02-the-lagrangian/exercises.md
source_hash: "87e947dc"
translator: agent:m1ch12
reviewed_by: ""
---

## Từ d'Alembert đến Lagrange

::: exercise exr:lag-total-derivative {level=2 kind=derivation}
Cho $F(q, t)$ là một hàm trơn bất kì của các tọa độ và thời gian, và đặt $\mathcal{L}' = \mathcal{L} + \mathrm{d}F/\mathrm{d}t$. (a) Chứng tỏ rằng $\partial(\mathrm{d}F/\mathrm{d}t)/\partial\dot q_j = \partial F/\partial q_j$. (b) Chứng tỏ rằng $\mathcal{L}'$ và $\mathcal{L}$ cho cùng các phương trình Lagrange. (c) Với một quả bóng ném lên, lấy $\mathcal{L}' = \tfrac12 m\dot z^2 + mgt\dot z$. Tìm $F$, và kiểm tra rằng $\mathcal{L}'$ cho $\ddot z = -g$. Vậy một hệ có nhiều hơn một hàm Lagrange.
:::

::: exercise exr:lag-units-slip {level=1 kind=context}
Một bạn học sinh giải @ex:lag-parabola và được $(1 + x^2/a^2)\,\ddot x + x\dot x^2/a + (g/a)\,x = 0$. (a) Tìm chỗ sai bằng cách kiểm tra đơn vị. (b) Giới hạn nào sẽ không bắt được lỗi này, và vì sao?
:::

## Quy trình

::: exercise exr:lag-slope-atwood {level=1 kind=computation}
Một vật \qty{2.0}{kg} trượt trên một mặt dốc nhẵn nghiêng $30^\circ$. Một sợi dây từ vật chạy lên theo mặt dốc, vắt qua một ròng rọc nhẹ ở đỉnh, rồi thả xuống một vật treo \qty{1.5}{kg}. (a) Viết hàm Lagrange với một tọa độ, và tìm gia tốc. (b) Kiểm tra các giới hạn mặt dốc thẳng đứng và mặt bàn nằm ngang.
:::

::: exercise exr:lag-spring-pendulum {level=3 kind=derivation}
Một quả nặng \qty{0.20}{kg} treo vào một lò xo nhẹ có độ cứng \qty{20}{N/m} và chiều dài tự nhiên \qty{0.30}{m}, vừa đu vừa nảy trong một mặt phẳng thẳng đứng. (a) Dùng chiều dài $r$ của lò xo và góc $\theta$ của nó so với phương thẳng đứng hướng xuống làm tọa độ, và viết $\mathcal{L}$. (b) Tìm hai phương trình Lagrange. (c) Tìm chiều dài khi cân bằng, và tần số góc của dao động nảy nhỏ và của dao động đu nhỏ. (d) Kiểm tra giới hạn lò xo rất cứng.
:::

::: exercise exr:lag-cylinder-pipe {level=3 kind=derivation}
Một hình trụ đặc bán kính $r = \qty{5.0}{cm}$ lăn không trượt bên trong một ống nằm ngang cố định bán kính $R = \qty{20}{cm}$ (@fig:lag-exr-cylinder). Gọi $\theta$ là góc của đường nối trục ống với trục hình trụ, tính từ phương thẳng đứng hướng xuống. (a) Chứng tỏ rằng hình trụ quay với tốc độ $(R - r)\dot\theta/r$. (b) Viết $\mathcal{L}$, và chứng tỏ rằng dao động lăn nhỏ có $\omega^2 = 2g/(3(R - r))$. (c) Tìm chu kì, và so sánh với một hạt cườm nhỏ trượt không ma sát trên cùng đường tròn bán kính $R - r$.
:::

::: figure fig:lag-exr-cylinder {fig=m3-02-exr-cylinder width=0.45}
Một hình trụ đặc bán kính $r$ lăn không trượt bên trong một ống cố định bán kính $R$. Trục của nó lệch góc $\theta$ so với điểm thấp nhất, trên một đường tròn bán kính $R - r$.
:::

::: exercise exr:lag-turning-parabola {level=3 kind=derivation}
Sợi dây của @ex:lag-parabola quay đều với tốc độ $\Omega$ quanh trục thẳng đứng qua điểm thấp nhất của nó, với $a = \qty{0.50}{m}$. (a) Viết $\mathcal{L}$ với tọa độ $x$, khoảng cách từ hạt cườm đến trục. (b) Tìm thế năng hiệu dụng, và chứng tỏ rằng đáy là cân bằng bền khi $\Omega^2 < g/a$. (c) Khi $\Omega^2 = g/a$, hạt cườm có thể nằm yên ở bất kì đâu trên dây. Tìm tốc độ quay này, và giải thích kết quả bằng các lực tác dụng lên hạt cườm trong hệ quy chiếu quay.
:::

## Những hệ mà Newton làm cho dài dòng

::: exercise exr:lag-wedge {level=3 kind=derivation}
Một vật khối lượng $m = \qty{1.0}{kg}$ trượt trên mặt nghiêng nhẵn của một cái nêm khối lượng $M = \qty{3.0}{kg}$ và góc $30^\circ$. Nêm trượt trên một sàn nhẵn (@fig:lag-exr-wedge). (a) Dùng vị trí $X$ của nêm và quãng đường $s$ của vật xuôi theo mặt nghiêng, và viết $\mathcal{L}$. (b) Tìm $\ddot X$ và $\ddot s$. (c) Kiểm tra giới hạn $M \to \infty$, và chứng tỏ rằng động lượng theo phương ngang luôn bằng không nếu cả hai bắt đầu từ trạng thái nghỉ.
:::

::: figure fig:lag-exr-wedge {fig=m3-02-exr-wedge width=0.6}
Một vật trượt xuống mặt nghiêng nhẵn của một cái nêm, và nêm trượt trên một sàn nhẵn. Các tọa độ là vị trí $X$ của nêm và quãng đường $s$ của vật dọc theo mặt nghiêng.
:::

::: exercise exr:lag-double-atwood {level=3 kind=computation}
Một ròng rọc nhẹ cố định mang một vật $m_1 = \qty{3.0}{kg}$ ở một bên và một ròng rọc nhẹ di động ở bên kia. Vắt qua ròng rọc di động là $m_2 = \qty{1.0}{kg}$ và $m_3 = \qty{2.0}{kg}$ (@fig:lag-exr-double-atwood). (a) Đếm số bậc tự do, và chọn tọa độ. (b) Viết $\mathcal{L}$ và hai phương trình Lagrange. (c) Tìm gia tốc của từng vật. (d) Kiểm tra giới hạn $m_2 = m_3$.
:::

::: figure fig:lag-exr-double-atwood {fig=m3-02-exr-double-atwood width=0.45}
Một máy Atwood kép. Ròng rọc cố định mang $m_1$ ở một bên và một ròng rọc di động ở bên kia, và $m_2$ cùng $m_3$ treo vắt qua ròng rọc di động. Tọa độ $x$ là độ sâu của $m_1$ dưới ròng rọc cố định, và $y$ là độ sâu của $m_2$ dưới ròng rọc di động.
:::

::: exercise exr:lag-point-double {level=2 kind=derivation}
Một con lắc kép có hai quả nặng bằng nhau khối lượng $m$ trên các thanh nhẹ dài $L$. (a) Viết hàm Lagrange của nó bằng @eq:cns-double-pendulum-k và @eq:cns-double-pendulum-u. (b) Tìm hai phương trình Lagrange. (c) Giữ các số hạng bậc một, và chứng tỏ rằng các tần số góc chuẩn là những tần số của @eq:cpl-double-pendulum.
:::

::: exercise exr:lag-crane {level=2 kind=context}
Một cần trục cổng có xe con \qty{500}{kg} chạy trên ray, và một công-te-nơ \qty{2000}{kg} treo dưới nó \qty{10}{m}. Coi công-te-nơ là một chất điểm và dây cáp là một thanh nhẹ. (a) Tìm chu kì dao động nhỏ khi xe con lăn tự do, và khi bộ dẫn động giữ yên nó. (b) Vì sao người lái cần trục giữ phanh xe con khi tải đang đu đưa?
:::

::: exercise exr:lag-push-bolt {level=2 kind=computation}
Hai thước của @fig:lag-predict treo yên, và một ngón tay đẩy ngang chốt với một lực nhỏ $F$. (a) Tìm các lực suy rộng $Q_1$ và $Q_2$. (b) Tìm $\ddot\theta_1$ và $\ddot\theta_2$ ở thời điểm đầu tiên. (c) Tìm gia tốc của đầu dưới. So sánh nó với gia tốc của chốt khi cú đẩy đặt ở đầu dưới, như trong @sec:lag-worked-systems.
:::

## Vòng quay

::: exercise exr:lag-hoop-numbers {level=1 kind=computation}
Một hạt cườm nằm trên một cái vòng bán kính \qty{0.10}{m} quay với tốc độ \qty{12}{rad/s}. (a) Tìm $\Omega_\mathrm{c}$, và cho biết đáy vòng có bền không. (b) Tìm góc mà hạt cườm nằm yên, và tần số góc của dao động nhỏ ở đó. (c) Hạt cườm bắt đầu hơi lệch khỏi đáy. Lúc đầu góc của nó tăng với tốc độ nào?
:::

::: exercise exr:lag-governor {level=2 kind=context}
Quả cầu của bộ điều tốc trong @ex:lag-hoop-rates nằm ở độ cao $h = R - g/\Omega^2$ so với điểm thấp nhất của nó. (a) Rút ra điều này từ $\cos\theta_\mathrm{b} = g/(R\Omega^2)$. (b) Tìm $\mathrm{d}h/\mathrm{d}\Omega$ ở $1{,}2\,\Omega_\mathrm{c}$ và ở $2\,\Omega_\mathrm{c}$. (c) Ống trượt chuyển động cùng các quả cầu và điều khiển van. Ở tốc độ nào trong hai tốc độ trên bộ điều tốc giữ tốc độ chặt hơn, và vì sao khi đó nó phản ứng chậm hơn?
:::

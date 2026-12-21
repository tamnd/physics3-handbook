---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/exercises.md
source_hash: "ec0d90d7"
translator: agent
reviewed_by: ""
---

## Nguồn và sự quay

::: exercise exr:dvc-predict-check {level=1 kind=computation}
Ba dòng chảy của @fig:dvc-predict là, với P ở cách tâm \qty{1.0}{m} trong các dòng (b) và (c): dòng (a), $\mathbf{v} = (u_0 + sx)\,\hat{\mathbf{y}}$, với $u_0 = \qty{1.0}{m/s}$, $s = \qty{0.20}{s^{-1}}$ và P tại $x = \qty{1.0}{m}$; dòng (b), dòng xoáy của @eq:dvc-vortex với $\Gamma = \qty{2.0}{m^2/s}$; dòng (c), chuyển động quay như vật rắn $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ với $\Omega = \qty{0.50}{rad/s}$. (a) Tìm tốc độ của nước tại P trong mỗi dòng. (b) Tìm divergence và rôta tại P trong mỗi dòng. (c) Trong mỗi dòng, bánh xe cánh gạt tại P quay theo chiều nào, và với tốc độ bao nhiêu? So sánh với các dự đoán của bạn.
:::

::: exercise exr:dvc-div-practice {level=1 kind=computation}
Tìm divergence của mỗi trường. (a) $\mathbf{v} = x^2\,\hat{\mathbf{x}} + y^2\,\hat{\mathbf{y}} + z^2\,\hat{\mathbf{z}}$ tại điểm $(1, 2, 3)$. (b) $\mathbf{v} = y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}}$. (c) $\mathbf{v} = e^x\cos y\,\hat{\mathbf{x}} + e^x\sin y\,\hat{\mathbf{y}}$, tổng quát và tại gốc tọa độ. (d) Vectơ đơn vị $\hat{\mathbf{r}} = \mathbf{r}/r$ trong không gian, ở khoảng cách $r$ tới gốc tọa độ.
:::

::: exercise exr:dvc-curl-practice {level=1 kind=computation}
Tìm rôta của mỗi trường. (a) $\mathbf{v} = x^2 y\,\hat{\mathbf{x}} - xy^2\,\hat{\mathbf{y}}$. Rôta bằng không ở đâu trong mặt phẳng? (b) $\mathbf{v} = z\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}} + y\,\hat{\mathbf{z}}$. (c) $\mathbf{v} = (x^2 + y^2)\,\hat{\mathbf{z}}$, một dòng chảy dọc theo $z$ nhanh hơn khi càng xa trục $z$. Rôta tại điểm $(1, 0, 0)$ hướng theo chiều nào?
:::

::: exercise exr:dvc-wall-flow {level=2 kind=derivation}
Một tia nước rơi xuống một sàn phẳng rộng và loang ra dọc theo sàn. Gần điểm tia nước rơi xuống, trong mặt phẳng của @fig:dvc-exr-wall, dòng chảy là $\mathbf{v} = ax\,\hat{\mathbf{x}} - ay\,\hat{\mathbf{y}}$, với $a = \qty{0.50}{s^{-1}}$ và sàn tại $y = 0$. (a) Tìm divergence và rôta. (b) Chứng tỏ rằng các đường dòng là các đường cong $xy = C$. (c) Một hình vuông nước nhỏ có các cạnh dọc theo các trục được dòng chảy mang đi. Chứng tỏ rằng diện tích của nó giữ nguyên, và tìm thời gian để bề rộng của nó dọc theo $x$ tăng mười lần. (d) Một bánh xe cánh gạt nhỏ trong dòng chảy có quay không?
:::

::: figure fig:dvc-exr-wall {fig=f3-06-exr-wall width=0.7}
Dòng chảy $\mathbf{v} = ax\,\hat{\mathbf{x}} - ay\,\hat{\mathbf{y}}$ của @exr:dvc-wall-flow phía trên một sàn tại $y = 0$, với các đường dòng và một hình vuông nước nhỏ vẽ tại hai thời điểm.
:::

::: exercise exr:dvc-loop-circulation {level=2 kind=derivation}
Dòng chảy $\mathbf{v} = a\,(-y^2\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}})$ có $a = \qty{0.20}{m^{-1} s^{-1}}$. (a) Tìm rôta của nó. (b) Tìm lưu số quanh hình vuông có các đỉnh $(0, 0)$, $(L, 0)$, $(L, L)$ và $(0, L)$, đi ngược chiều kim đồng hồ, với $L = \qty{0.50}{m}$, tính từng cạnh một như trong @fig:dvc-exr-loop. (c) So sánh nó với rôta tại tâm hình vuông nhân với diện tích của nó. Vì sao ở đây hai giá trị trùng nhau với một hình vuông có kích thước bất kì?
:::

::: figure fig:dvc-exr-loop {fig=f3-06-exr-loop width=0.7}
Dòng chảy của @exr:dvc-loop-circulation và vòng kín hình vuông cạnh $L$ có một đỉnh tại gốc tọa độ, đi ngược chiều kim đồng hồ.
:::

::: exercise exr:dvc-sector {level=2 kind=derivation}
Một vòng kín gồm hai cung của các đường tròn quanh gốc tọa độ, có bán kính $r_1$ và $r_2 > r_1$, nối với nhau bằng hai đoạn bán kính tại các góc $0$ và $\Delta\theta$. (a) Tìm lưu số của dòng xoáy của @eq:dvc-vortex quanh vòng kín, đi ngược chiều kim đồng hồ, tính từng cạnh một. (b) Làm tương tự với chuyển động quay như vật rắn có vận tốc góc $\Omega$, và chứng tỏ rằng lưu số bằng $2\Omega$ nhân với diện tích của vòng kín. (c) Hai kết quả nói gì về rôta của mỗi dòng chảy?
:::

::: exercise exr:dvc-tornado {level=2 kind=computation}
Mô hình hóa một cơn lốc xoáy như một dòng xoáy Rankine có lõi bán kính $a = \qty{50}{m}$ và gió lớn nhất $v = \qty{60}{m/s}$ ở mép lõi. (a) Tìm vận tốc góc của lõi, rôta bên trong nó, và chu kì quay của một mảnh vụn bị mang theo trong lõi. (b) Tìm lưu số quanh một đường tròn bao quanh lõi. (c) Tìm gió ở cách trục \qty{500}{m}, và rôta ở đó.
:::

## Các trường của vật lí

::: exercise exr:dvc-charged-ball {level=2 kind=computation}
Một quả cầu bán kính $R = \qty{5.0}{cm}$ mang điện tích $Q = \qty{10}{nC}$, phân bố đều trong thể tích của nó. Bên trong quả cầu, điện trường là $\mathbf{E} = \rho\,\mathbf{r}/(3\varepsilon_0)$, trong đó $\rho$ là mật độ điện tích và $\varepsilon_0 = \const{epsilon_0}$. (a) Tìm $\rho$. (b) Tìm $\nabla \cdot \mathbf{E}$ bên trong quả cầu, và chứng tỏ rằng nó bằng $\rho/\varepsilon_0$. (c) Tìm trường tại bề mặt, và kiểm tra nó với trường $Q/(4\pi\varepsilon_0 R^2)$ của một điện tích điểm.
:::

::: exercise exr:dvc-coax {level=2 kind=computation}
Một cáp đồng trục mang $I = \qty{2.0}{A}$ dọc theo dây trong, bán kính $a = \qty{0.45}{mm}$, và quay về dọc theo vỏ dẫn điện ngoài, một ống có các bán kính $b = \qty{1.5}{mm}$ và $c = \qty{1.8}{mm}$ (@fig:dvc-exr-coax). Mỗi dòng điện phân bố đều trên tiết diện của nó. (a) Tìm rôta của từ trường bên trong dây trong, giữa hai vật dẫn, trong ống và bên ngoài cáp. (b) Tìm trường ở cách trục \qty{1.0}{mm}. (c) Bên ngoài cáp trường bằng không. Giải thích điều này bằng lưu số quanh một đường tròn bao quanh cả cáp.
:::

::: figure fig:dvc-exr-coax {fig=f3-06-exr-coax width=0.7}
Tiết diện của cáp đồng trục của @exr:dvc-coax: dây trong bán kính $a$ với dòng điện đi ra khỏi trang giấy, và ống ngoài giữa các bán kính $b$ và $c$ với dòng điện đi vào trang giấy.
:::

::: exercise exr:dvc-identities-check {level=1 kind=computation}
(a) Với $f = x^2 y z^3$, tìm $\nabla f$, và kiểm tra rằng rôta của nó bằng không, từng thành phần một. (b) Với $\mathbf{A} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$, tìm $\nabla \times \mathbf{A}$, và kiểm tra rằng divergence của nó bằng không. (c) Tìm $\nabla^2 f$.
:::

::: exercise exr:dvc-vortex-force {level=3 kind=derivation}
Một hạt cườm trượt không ma sát trên một vòng dây nằm ngang quanh gốc tọa độ, bị đẩy bởi lực $\mathbf{F} = k\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, với $k = \qty{0.20}{N m}$. (a) Chứng tỏ rằng $\nabla \times \mathbf{F} = \mathbf{0}$ tại mọi điểm ngoài gốc tọa độ. (b) Tìm công mà lực thực hiện lên hạt cườm trong một vòng quanh một vòng dây bán kính \qty{0.10}{m}, và quanh một vòng dây bán kính \qty{1.0}{m}. (c) Giải thích vì sao ở đây một trường không có rôta có thể thực hiện công quanh một đường khép kín, và vì sao điều này không mâu thuẫn với phép thử của @sec:dvc-identities. (d) Tìm một thế năng $U$ cho $\mathbf{F}$ trong nửa mặt phẳng $x > 0$.
:::

::: exercise exr:dvc-plate {level=2 kind=computation}
Một tấm kim loại mỏng có độ dẫn nhiệt $\lambda = \qty{50}{W/(m K)}$ ở trạng thái dừng. (a) Trên tấm thứ nhất nhiệt độ là $T = T_0 + a\,(x^2 - y^2)$, với $T_0 = \qty{50}{°C}$ và $a = \qty{200}{K/m^2}$. Tìm $\nabla^2 T$, nhiệt độ tại $(\qty{0.10}{m}, \qty{0.05}{m})$, và trung bình của bốn điểm lân cận ở cách điểm đó \qty{2.0}{cm}. (b) Trên tấm thứ hai, có dòng điện chạy qua, $T = T_0 - b\,(x^2 + y^2)$ với $b = \qty{500}{K/m^2}$. Tìm $\nabla^2 T$, divergence của dòng nhiệt $\mathbf{q} = -\lambda\nabla T$, và công suất mà dòng điện tạo ra trên một đơn vị thể tích. (c) Tấm nào có điểm nóng nhất nằm bên trong?
:::

## Dữ liệu trên lưới

::: exercise exr:dvc-grid-step {level=1 kind=estimation}
Dùng trường thử của @sec:dvc-grids. (a) Bước $kh$ nào cho rôta với sai số 0,1 phần trăm? (b) Nếu các ô của một mẫu xoáy rộng \qty{100}{km}, để $2\pi/k = \qty{100}{km}$, thì cần một lưới có bước bao nhiêu? (c) So sánh nó với các bước của lưới OSCAR tại xoáy của @ex:dvc-eddy.
:::

::: exercise exr:dvc-grid-wind {level=2 kind=computation}
Bốn trạm khí tượng đặt cách một thị trấn \qty{50}{km} về phía đông, tây, bắc và nam, như trong @fig:dvc-exr-grid. Chúng báo cáo gió, dưới dạng các thành phần hướng đông và hướng bắc tính bằng m/s: E $(-2{,}0; 6{,}0)$, W $(3{,}0; -5{,}0)$, N $(-6{,}0; -1{,}5)$ và S $(5{,}0; 2{,}5)$. (a) Ước lượng divergence và rôta của gió trên thị trấn. (b) Không khí quay theo chiều nào, và thị trấn nằm dưới một vùng áp cao hay áp thấp? (c) Nếu không khí không thay đổi khối lượng riêng và divergence giữ nguyên tới \qty{1.0}{km}, tìm tốc độ đi lên của không khí ở đó, với giá trị bằng không tại mặt đất. Điều này mang lại thời tiết gì?
:::

::: figure fig:dvc-exr-grid {fig=f3-06-exr-grid width=0.7}
Bốn trạm khí tượng của @exr:dvc-grid-wind quanh một thị trấn, với gió của chúng dưới dạng các mũi tên.
:::

::: exercise exr:dvc-ocean-ring {level=3 kind=data}
Trong bộ dữ liệu `ocean-currents`, tìm bốn điểm lân cận của điểm lưới tại $40{,}3333^\circ$ vĩ bắc và $62{,}0000^\circ$ kinh tây, ở phía bắc dòng Gulf Stream. (a) Đọc $v_\mathrm{E}$, $v_\mathrm{W}$, $u_\mathrm{N}$ và $u_\mathrm{S}$, và ước lượng độ xoáy tương đối với các bước của lưới tại vĩ độ đó. (b) Nước quay theo chiều nào? (c) Tìm số Rossby và chu kì quay của nước. (d) So sánh với xoáy của @ex:dvc-eddy, ở phía nam dòng chảy.
:::

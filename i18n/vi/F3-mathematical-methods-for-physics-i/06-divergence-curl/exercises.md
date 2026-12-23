---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/exercises.md
source_hash: "b4c953dc"
translator: agent
reviewed_by: ""
---

## Nguồn và sự quay

::: exercise exr:dvc-predict-check {level=1 kind=computation}
Dưới đây là số liệu của ba dòng chảy trong @fig:dvc-predict. Dòng (a) là $\mathbf{v} = (u_0 + sx)\,\hat{\mathbf{y}}$, với $u_0 = \qty{1.0}{m/s}$, $s = \qty{0.20}{s^{-1}}$ và P tại $x = \qty{1.0}{m}$. Dòng (b) là dòng xoáy của @eq:dvc-vortex với $\Gamma = \qty{2.0}{m^2/s}$. Dòng (c) là chuyển động quay như vật rắn $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ với $\Omega = \qty{0.50}{rad/s}$. Trong các dòng (b) và (c), P cách tâm \qty{1.0}{m}. (a) Tìm tốc độ của nước tại P trong mỗi dòng. (b) Tìm divergence và rôta tại P trong mỗi dòng. (c) Trong mỗi dòng, bánh xe cánh gạt tại P quay theo chiều nào, và với tốc độ góc bao nhiêu? So sánh với các dự đoán của bạn.
:::

::: exercise exr:dvc-div-practice {level=1 kind=computation}
Tìm divergence của mỗi trường. (a) $\mathbf{v} = x^2\,\hat{\mathbf{x}} + y^2\,\hat{\mathbf{y}} + z^2\,\hat{\mathbf{z}}$ tại điểm $(1, 2, 3)$. (b) $\mathbf{v} = y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}}$. (c) $\mathbf{v} = e^x\cos y\,\hat{\mathbf{x}} + e^x\sin y\,\hat{\mathbf{y}}$, tổng quát và tại gốc tọa độ. (d) Vectơ đơn vị $\hat{\mathbf{r}} = \mathbf{r}/r$ trong không gian, ở khoảng cách $r$ tới gốc tọa độ.
:::

::: exercise exr:dvc-curl-practice {level=1 kind=computation}
Tìm rôta của mỗi trường. (a) $\mathbf{v} = x^2 y\,\hat{\mathbf{x}} - xy^2\,\hat{\mathbf{y}}$. Rôta bằng không ở đâu trong mặt phẳng? (b) $\mathbf{v} = z\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}} + y\,\hat{\mathbf{z}}$. (c) $\mathbf{v} = (x^2 + y^2)\,\hat{\mathbf{z}}$, một dòng chảy dọc theo $z$, càng xa trục $z$ càng nhanh. Rôta tại điểm $(1, 0, 0)$ hướng theo chiều nào?
:::

::: exercise exr:dvc-wall-flow {level=2 kind=derivation}
Một tia nước rơi xuống một sàn phẳng rộng và loang ra dọc theo sàn. Gần điểm tia nước rơi xuống, trong mặt phẳng của @fig:dvc-exr-wall, dòng chảy là $\mathbf{v} = ax\,\hat{\mathbf{x}} - ay\,\hat{\mathbf{y}}$, với $a = \qty{0.50}{s^{-1}}$ và sàn tại $y = 0$. (a) Tìm divergence và rôta. (b) Chứng tỏ rằng các đường dòng là các đường cong $xy = C$. (c) Dòng chảy mang theo một ô nước nhỏ hình vuông có các cạnh dọc theo các trục. Chứng tỏ rằng diện tích của ô nước không đổi, và tìm thời gian để bề rộng của nó dọc theo $x$ lớn gấp mười lần. (d) Một bánh xe cánh gạt nhỏ trong dòng chảy có quay không?
:::

::: figure fig:dvc-exr-wall {fig=f3-06-exr-wall width=0.7}
Dòng chảy $\mathbf{v} = ax\,\hat{\mathbf{x}} - ay\,\hat{\mathbf{y}}$ của @exr:dvc-wall-flow phía trên một sàn tại $y = 0$, với các đường dòng và một ô nước nhỏ hình vuông vẽ tại hai thời điểm.
:::

::: exercise exr:dvc-loop-circulation {level=2 kind=derivation}
Dòng chảy $\mathbf{v} = a\,(-y^2\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}})$ có $a = \qty{0.20}{m^{-1} s^{-1}}$. (a) Tìm rôta của nó. (b) Tìm lưu số quanh hình vuông có các đỉnh $(0, 0)$, $(L, 0)$, $(L, L)$ và $(0, L)$, đi ngược chiều kim đồng hồ như trong @fig:dvc-exr-loop, với $L = \qty{0.50}{m}$. Hãy tính từng cạnh một. (c) So sánh nó với tích của rôta tại tâm hình vuông và diện tích hình vuông. Vì sao ở đây hai giá trị bằng nhau với mọi kích thước của hình vuông?
:::

::: figure fig:dvc-exr-loop {fig=f3-06-exr-loop width=0.7}
Dòng chảy của @exr:dvc-loop-circulation và vòng kín hình vuông cạnh $L$ có một đỉnh tại gốc tọa độ, đi ngược chiều kim đồng hồ.
:::

::: exercise exr:dvc-sector {level=2 kind=derivation}
Một vòng kín gồm hai cung của các đường tròn quanh gốc tọa độ, có bán kính $r_1$ và $r_2 > r_1$, nối với nhau bằng hai đoạn bán kính tại các góc $0$ và $\Delta\theta$. (a) Tìm lưu số của dòng xoáy của @eq:dvc-vortex quanh vòng kín, đi ngược chiều kim đồng hồ, tính từng đoạn một. (b) Làm tương tự với chuyển động quay như vật rắn có vận tốc góc $\Omega$, và chứng tỏ rằng lưu số bằng $2\Omega$ nhân với diện tích của vòng kín. (c) Hai kết quả cho bạn biết gì về rôta của mỗi dòng chảy?
:::

::: exercise exr:dvc-tornado {level=2 kind=computation}
Coi một cơn lốc xoáy là một dòng xoáy Rankine có lõi bán kính $a = \qty{50}{m}$ và gió mạnh nhất $v = \qty{60}{m/s}$ ở mép lõi. (a) Tìm vận tốc góc của lõi, rôta bên trong lõi, và chu kì quay của một mảnh vụn bị cuốn theo trong lõi. (b) Tìm lưu số quanh một đường tròn bao quanh lõi. (c) Tìm tốc độ gió ở cách trục \qty{500}{m}, và rôta ở đó.
:::

## Các trường của vật lí

::: exercise exr:dvc-charged-ball {level=2 kind=computation}
Một quả cầu bán kính $R = \qty{5.0}{cm}$ mang điện tích $Q = \qty{10}{nC}$, phân bố đều trong thể tích của nó. Bên trong quả cầu, điện trường là $\mathbf{E} = \rho\,\mathbf{r}/(3\varepsilon_0)$, trong đó $\rho$ là mật độ điện tích và $\varepsilon_0 = \const{epsilon_0}$. (a) Tìm $\rho$. (b) Tìm $\nabla \cdot \mathbf{E}$ bên trong quả cầu, và chứng tỏ rằng nó bằng $\rho/\varepsilon_0$. (c) Tìm trường tại bề mặt, và kiểm tra nó với trường $Q/(4\pi\varepsilon_0 R^2)$ của một điện tích điểm.
:::

::: exercise exr:dvc-coax {level=2 kind=computation}
Trong một cáp đồng trục, dòng điện $I = \qty{2.0}{A}$ chạy theo lõi dẫn, một dây bán kính $a = \qty{0.45}{mm}$, rồi quay về theo lớp vỏ dẫn điện bên ngoài, một ống có các bán kính $b = \qty{1.5}{mm}$ và $c = \qty{1.8}{mm}$ (@fig:dvc-exr-coax). Mỗi dòng điện phân bố đều trên tiết diện của vật dẫn. (a) Tìm rôta của từ trường bên trong lõi dẫn, giữa hai vật dẫn, trong ống và bên ngoài cáp. (b) Tìm trường ở cách trục \qty{1.0}{mm}. (c) Bên ngoài cáp trường bằng không. Giải thích điều này bằng lưu số quanh một đường tròn bao quanh cả cáp.
:::

::: figure fig:dvc-exr-coax {fig=f3-06-exr-coax width=0.7}
Tiết diện của cáp đồng trục của @exr:dvc-coax: lõi dẫn bán kính $a$ có dòng điện đi ra khỏi trang giấy, và ống ngoài giữa các bán kính $b$ và $c$ có dòng điện đi vào trang giấy.
:::

::: exercise exr:dvc-identities-check {level=1 kind=computation}
(a) Với $f = x^2 y z^3$, tìm $\nabla f$, và kiểm tra rằng rôta của nó bằng không, từng thành phần một. (b) Với $\mathbf{A} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$, tìm $\nabla \times \mathbf{A}$, và kiểm tra rằng divergence của nó bằng không. (c) Tìm $\nabla^2 f$.
:::

::: exercise exr:dvc-vortex-force {level=3 kind=derivation}
Một hạt cườm trượt không ma sát trên một vòng dây nằm ngang quanh gốc tọa độ, bị đẩy bởi lực $\mathbf{F} = k\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/(x^2 + y^2)$, với $k = \qty{0.20}{N m}$. (a) Chứng tỏ rằng $\nabla \times \mathbf{F} = \mathbf{0}$ tại mọi điểm ngoài gốc tọa độ. (b) Tìm công của lực lên hạt cườm khi nó đi hết một vòng, với vòng dây bán kính \qty{0.10}{m} và với vòng dây bán kính \qty{1.0}{m}. (c) Giải thích vì sao ở đây một trường không có rôta vẫn sinh công khác không trên một đường khép kín, và vì sao điều này không mâu thuẫn với phép thử của @sec:dvc-identities. (d) Tìm một thế năng $U$ cho $\mathbf{F}$ trong nửa mặt phẳng $x > 0$.
:::

::: exercise exr:dvc-plate {level=2 kind=computation}
Một tấm kim loại mỏng có độ dẫn nhiệt $\lambda = \qty{50}{W/(m K)}$ ở trạng thái dừng. (a) Trên tấm thứ nhất nhiệt độ là $T = T_0 + a\,(x^2 - y^2)$, với $T_0 = \qty{50}{°C}$ và $a = \qty{200}{K/m^2}$. Tìm $\nabla^2 T$, nhiệt độ tại $(\qty{0.10}{m}, \qty{0.05}{m})$, và trung bình của bốn điểm lân cận ở cách điểm đó \qty{2.0}{cm}. (b) Trên tấm thứ hai, có dòng điện chạy qua, $T = T_0 - b\,(x^2 + y^2)$ với $b = \qty{500}{K/m^2}$. Tìm $\nabla^2 T$, divergence của dòng nhiệt $\mathbf{q} = -\lambda\nabla T$, và công suất mà dòng điện tạo ra trên một đơn vị thể tích. (c) Tấm nào có điểm nóng nhất nằm bên trong?
:::

## Dữ liệu trên lưới

::: exercise exr:dvc-grid-step {level=1 kind=estimation}
Dùng trường thử của @sec:dvc-grids. (a) Bước $kh$ nào cho rôta với sai số 0,1 phần trăm? (b) Giả sử các ô của một dãy xoáy rộng \qty{100}{km}, tức là $2\pi/k = \qty{100}{km}$. Khi đó cần một lưới có bước bao nhiêu? (c) So sánh nó với các bước của lưới OSCAR tại xoáy của @ex:dvc-eddy.
:::

::: exercise exr:dvc-grid-wind {level=2 kind=computation}
Bốn trạm khí tượng đặt cách một thị trấn \qty{50}{km} về phía đông, tây, bắc và nam, như trong @fig:dvc-exr-grid. Mỗi trạm báo thành phần hướng đông và thành phần hướng bắc của gió, tính bằng m/s: E $(-2{,}0; 6{,}0)$, W $(3{,}0; -5{,}0)$, N $(-6{,}0; -1{,}5)$ và S $(5{,}0; 2{,}5)$. (a) Ước lượng divergence và rôta của gió trên thị trấn. (b) Không khí quay theo chiều nào, và thị trấn nằm trong một vùng áp cao hay áp thấp? (c) Giả sử khối lượng riêng của không khí không đổi và divergence như nhau lên đến độ cao \qty{1.0}{km}. Tìm tốc độ đi lên của không khí ở độ cao đó, biết nó bằng không tại mặt đất. Thời tiết khi đó thế nào?
:::

::: figure fig:dvc-exr-grid {fig=f3-06-exr-grid width=0.7}
Bốn trạm khí tượng của @exr:dvc-grid-wind quanh một thị trấn, gió ở mỗi trạm vẽ bằng một mũi tên.
:::

::: exercise exr:dvc-ocean-ring {level=3 kind=data}
Trong bộ dữ liệu `ocean-currents`, tìm bốn điểm lân cận của điểm lưới tại $40{,}3333^\circ$ vĩ bắc và $62{,}0000^\circ$ kinh tây, ở phía bắc dòng Gulf Stream. (a) Đọc $v_\mathrm{E}$, $v_\mathrm{W}$, $u_\mathrm{N}$ và $u_\mathrm{S}$, và ước lượng độ xoáy tương đối với các bước của lưới tại vĩ độ đó. (b) Nước quay theo chiều nào? (c) Tìm số Rossby và chu kì quay của nước. (d) So sánh với xoáy của @ex:dvc-eddy, ở phía nam dòng chảy.
:::

## Bài thực hành và các quan niệm sai

::: exercise exr:dvc-lab-layer {level=1 kind=data}
Một sinh viên chỉ dùng các số đọc của @lab:dvc-magnet-map trong một lớp, và lấy divergence tại $(12, 0)$ là $\partial B_x/\partial x + \partial B_y/\partial y$ theo @eq:dvc-central. (a) Tìm tổng này từ bảng số đọc cho lớp mặt bàn và cho lớp khối kê. (b) Vì sao nó không gần bằng không, trong khi divergence của bài thực hành thì gần bằng không? Nó bỏ sót gì?
:::

::: exercise exr:dvc-lab-earth {level=2 kind=data}
(a) Một sinh viên quên trừ trường của Trái Đất khỏi các số đọc của @lab:dvc-magnet-map. Những gì thay đổi: các mũi tên của @fig:dvc-lab-field, divergence hay rôta? (b) Tại điểm $(14, 0)$ của lớp mặt bàn, điện thoại bị đặt lệch $2{,}0^\circ$ ngược chiều kim đồng hồ, nhìn từ trên xuống. Nếu điện thoại đặt thẳng, số đọc trong mặt phẳng, kể cả trường của Trái Đất, sẽ là $(B_x; B_y) = (55{,}1; -4{,}6)$ tính bằng \unit{\mu T}. Tìm sự thay đổi của hai thành phần, và sự thay đổi của rôta và của divergence tại $(12, 0)$. Sự thay đổi của rôta có lớn hơn độ bất định của nó không?
:::

::: exercise exr:dvc-lab-step {level=3 kind=estimation}
Divergence tại $(12, 0)$ trong @lab:dvc-magnet-map có hai sai số. Sai số của lưới là $a h^2$, với $a = \qty{0.368}{\mu T/cm^3}$ lấy từ sai số \qty{1.47}{\mu T/cm} tại $h = \qty{2.0}{cm}$. Sai số do các số đọc là $b/h$, với $b = \sqrt{5/2}\,\sigma$ và $\sigma = \qty{1.73}{\mu T}$. Lấy sai số tổng là $E = \sqrt{a^2 h^4 + b^2/h^2}$. (a) Tìm hai sai số và sai số tổng cho $h = 1{,}0$, $2{,}0$ và \qty{3.0}{cm}. (b) Tìm bước làm $E$ nhỏ nhất, và $E$ tại đó. (c) Phần lớn $\sigma$ là do vị trí đặt điện thoại. Nếu đặt cẩn thận hơn làm $\sigma$ giảm một nửa, bước tốt nhất và sai số tổng nhỏ nhất sẽ là bao nhiêu?
:::

::: exercise exr:dvc-misc-zero {level=1 kind=computation}
Mỗi trường dưới đây bằng không ở nơi được nêu. Tìm divergence và rôta của nó ở đó. (a) $\mathbf{v} = b\,x\,\hat{\mathbf{x}}$, với $b = \qty{0.40}{s^{-1}}$, trên mặt phẳng $x = 0$. (b) $\mathbf{v} = \Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, với $\Omega = \qty{0.20}{rad/s}$, trên trục $z$. (c) $\mathbf{v} = a\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} - 2z\,\hat{\mathbf{z}})$, với $a = \qty{0.30}{s^{-1}}$, tại gốc tọa độ. Mỗi trường hợp bác bỏ quan niệm sai nào?
:::

::: exercise exr:dvc-two-parts {level=2 kind=derivation}
Một dòng chảy đi ngược chiều kim đồng hồ trên các đường tròn quanh trục $z$ với tốc độ $v = c\,r^p$, trong đó $c > 0$ và $p$ là các hằng số. (a) Dùng @eq:dvc-two-parts để tìm rôta của nó. (b) Với $p$ nào thì rôta bằng không ở ngoài trục, và đó là dòng chảy nào của @sec:dvc-examples? (c) Tìm rôta với $p = 1$, và so sánh với @ex:dvc-rigid. (d) Với $p = 2$, tìm hai phần tại bán kính $r$. Phần nào lớn hơn?
:::

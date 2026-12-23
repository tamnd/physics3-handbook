---
title: Lời giải
source: content/E3-optics/05-polarization/solutions.md
source_hash: "bc507c5e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pol-ready
1. Tấm thứ nhất cho qua một nửa, \qty{4.0}{W/m^2}. Tấm thứ hai cho qua $4{,}0\cos^2 30^\circ = \qty{3.0}{W/m^2}$.
2. Hai thành phần bằng nhau và cùng pha, nên $\mathbf{E}$ dao động dọc theo đường thẳng ở $45^\circ$, giữa trục $x$ và trục $y$. Biên độ là $\sqrt{2}\,E_0$.
3. $i = e^{i\pi/2}$, $-1 = e^{i\pi}$ và $(1 + i)/\sqrt{2} = e^{i\pi/4}$. $\lvert 3 + 4i \rvert = 5$ và $(1 + i)(1 - i) = 2$.
4. $\mathsf{A}\mathsf{B}$ có các hàng $(\tfrac12,\ \tfrac12)$ và $(0,\ 0)$. $\mathsf{B}\mathsf{A}$ có các hàng $(\tfrac12,\ 0)$ và $(\tfrac12,\ 0)$. Hai tích khác nhau.
5. Quang lộ là $nd = \qty{1.515}{mm}$. Lớp thủy tinh chứa $nd/\lambda = 1{,}515 \times 10^{-3}/633 \times 10^{-9} = 2393$ bước sóng.
:::

::: answer chk:pol-states
1. Phân cực thẳng theo $y$, với biên độ \qty{5}{V/m}.
2. $\cos^2 60^\circ = 0{,}25$.
3. Theo chiều kim đồng hồ. Sách này gọi đó là ánh sáng phân cực tròn phải.
4. $P = (60 - 20)/(60 + 20) = 0{,}50$.
:::

::: answer chk:pol-polarizers
1. $10\cos^2 60^\circ = \qty{2.5}{W/m^2}$.
2. Tỉ số dập tắt là $0{,}80/0{,}002 = 400$. Tấm cho qua $(0{,}80 + 0{,}002)/2 = 0{,}401$ ánh sáng không phân cực.
3. $T_1T_2 = 0{,}80 \times 0{,}002 = 0{,}0016$.
4. Phần tử cuối cùng của điểm ảnh là kính phân cực. Ánh sáng nào đi qua nó cũng ra theo trục của kính, và điện áp chỉ quyết định lượng ánh sáng đi qua.
:::

::: answer chk:pol-jones
1. $(1,\ -1)/\sqrt{2}$, và $(1,\ -i)/\sqrt{2}$.
2. Tỉ số $J_y/J_x = -2i$ là số ảo nhưng không bằng $\pm i$, nên ánh sáng phân cực elip, với $E_{0y} = 2E_{0x}$ và $\delta = -90^\circ$. Các trục của elip nằm theo $x$ và $y$. Phần ảo âm, nên ánh sáng là phân cực elip trái và quay ngược chiều kim đồng hồ.
3. $\mathsf{P}(45^\circ)$ có cả bốn phần tử bằng $\tfrac12$. Ma trận này biến $(1,\ i)/\sqrt{2}$ thành $\tfrac{1 + i}{2\sqrt{2}}(1,\ 1) = e^{i\pi/4}\,\tfrac12(1,\ 1)$. Đây là ánh sáng phân cực thẳng ở $45^\circ$, và $\lvert\mathbf{J}\rvert^2 = \tfrac12$.
4. $\mathsf{R}(\alpha)(1,\ i) = (\cos\alpha - i\sin\alpha,\ \sin\alpha + i\cos\alpha) = (e^{-i\alpha},\ ie^{-i\alpha})$. Chỉ có pha chung thay đổi, nên ánh sáng vẫn phân cực tròn phải. Đường tròn xoay đi góc bao nhiêu cũng vẫn là đường tròn đó.
:::

::: answer chk:pol-birefringence
1. Trong canxit $n_\mathrm{e} < n_\mathrm{o}$, nên sóng bất thường nhanh hơn. Trong thạch anh $n_\mathrm{o} < n_\mathrm{e}$, nên sóng thường nhanh hơn.
2. $1/n^2 = 0{,}75/1{,}54261^2 + 0{,}25/1{,}55165^2$, nên $n = 1{,}5449$.
3. Dọc theo quang trục, cả hai sóng có chiết suất $n_\mathrm{o}$, và @eq:pol-walk-off cho $\rho = 0$ với $\theta = 0$. Hai sóng đi cùng nhau và tạo một ảnh.
4. $\Gamma/2\pi = 0{,}17221 \times 0{,}10 \times 10^{-3}/589{,}3 \times 10^{-9} = 29{,}2$ bước sóng.
:::

## Các trạng thái phân cực

::: solution exr:pol-identify
(a) $-2\cos(\omega t - kz) = 2\cos(\omega t - kz + 180^\circ)$, nên $\delta = 180^\circ$. Ánh sáng phân cực thẳng ở $-45^\circ$, với biên độ $2\sqrt{2} = \qty{2.8}{V/m}$.

(b) $4\sin(\omega t - kz) = 4\cos(\omega t - kz - 90^\circ)$, nên $\delta = -90^\circ$ và hai biên độ bằng nhau. Ánh sáng là phân cực tròn trái.

(c) $\delta = +90^\circ$ và $E_{0y} = E_{0x}/3$. Ánh sáng là phân cực elip phải, các trục của elip nằm theo $x$ và $y$, và trục lớn nằm theo $x$.

(d) Chỉ có thành phần $y$, nên ánh sáng phân cực thẳng theo $y$. Pha riêng của thành phần $y$ chỉ dời gốc thời gian.
:::

::: solution exr:pol-ellipse-read
(a) Hình chữ nhật cho $E_{0x} = \qty{3.0}{V/m}$ và $E_{0y} = \qty{2.0}{V/m}$.

(b) Tại $z = 0$, $E_x = 0$ khi $\omega t = \pm 90^\circ$. Khi đó $E_y = E_{0y}\cos(\pm 90^\circ + \delta) = \mp E_{0y}\sin\delta$. Các giao điểm nằm ở $\pm 1{,}0$, nên $\lvert\sin\delta\rvert = 1{,}0/2{,}0 = 0{,}50$.

(c) Đầu mút quay theo chiều kim đồng hồ, nên $\sin\delta > 0$, và $\delta$ bằng $30^\circ$ hoặc $150^\circ$. Trục lớn nằm trong góc phần tư thứ nhất và thứ ba, nên $E_x$ và $E_y$ cùng lớn và cùng dấu tại cùng một lúc. Điều này cần $\cos\delta > 0$, nên $\delta = 30^\circ$.

(d) $\tan 2\psi = 2 \times 3{,}0 \times 2{,}0 \times \cos 30^\circ/(9{,}0 - 4{,}0) = 2{,}08$, nên $2\psi = 64{,}3^\circ$ và $\psi = 32{,}2^\circ$.
:::

::: solution exr:pol-helix
(a) Lúc $t = 0$, $\mathbf{E} = E_0(\cos kz,\ \sin kz)$. Trường hợp với trục $x$ góc $kz$. Khi $z$ tăng, trường quay từ $x$ về phía $y$, đó là chiều quay của ren phải tiến theo $+z$. Một vòng trọn cần $kz = 2\pi$, nên bước của đường xoắn ốc là $\lambda$.

(b) Tại $z = 0$, $\mathbf{E} = E_0(\cos\omega t,\ -\sin\omega t)$, ở góc $-\omega t$. Trường quay từ $x$ về phía $-y$. Người nhận nhìn theo $-z$ và thấy $x$ hướng sang phải, $y$ hướng lên, nên chiều quay là chiều kim đồng hồ.

(c) Trường chỉ phụ thuộc vào $\omega t - kz$. Lúc $t + \Delta t$, hình dạng của trường là hình dạng lúc $t$, dời đi $c\,\Delta t$ dọc theo $z$. Đường xoắn ốc dời dọc theo trục trông giống chính nó khi bị xoay, nên tại một điểm cố định, trường quay.
:::

::: solution exr:pol-mixture
(a) Phần không phân cực cho $I_\mathrm{u}/2$ ở mọi góc. Phần phân cực thẳng cho $I_\mathrm{p}$ ở góc thuận lợi nhất và cho 0 ở góc vuông với góc đó. Vậy $I_\mathrm{max} = I_\mathrm{u}/2 + I_\mathrm{p}$ và $I_\mathrm{min} = I_\mathrm{u}/2$.

(b) $I_\mathrm{max} - I_\mathrm{min} = I_\mathrm{p}$ và $I_\mathrm{max} + I_\mathrm{min} = I_\mathrm{u} + I_\mathrm{p}$, và @eq:pol-degree cho $P = I_\mathrm{p}/(I_\mathrm{p} + I_\mathrm{u})$.

(c) Tỉ lệ 0,66 của độ rọi năng lượng là phân cực thẳng, và 0,34 là không phân cực.
:::

## Kính phân cực và định luật Malus

::: solution exr:pol-many-sheets
(a) Ánh sáng gặp mỗi tấm ở góc $90^\circ/N$ so với trục, nên mỗi tấm cho qua $\cos^2(90^\circ/N)$, và $N$ tấm cho qua $\cos^{2N}(90^\circ/N)$. Với $N = 2$, 3, 5 và 10, tỉ lệ này là 0,250, 0,422, 0,605 và 0,781.

(b) Với $x = \pi/(2N)$, $\ln\cos x \approx -x^2/2$. Vậy lôgarit của tỉ lệ xấp xỉ $2N \times (-\pi^2/8N^2) = -\pi^2/(4N)$. Với $N = 30$, $e^{-0{,}0822} = 0{,}921$, khớp với $\cos^{60}(3^\circ) = 0{,}921$.

(c) $0{,}76^{10} \times 0{,}781 = 0{,}050$. Mỗi tấm thật mất \qty{24}{\%} ánh sáng dọc theo trục, và mười lần mất như vậy còn tệ hơn việc quay. Với các tấm này, chồng tốt nhất có ba tấm và cho qua 0,185.
:::

::: solution exr:pol-real-pair
(a) Phía sau tấm thứ nhất, độ rọi năng lượng là $T_1I_\mathrm{u}/2$ dọc theo trục và $T_2I_\mathrm{u}/2$ vuông góc với trục. Tấm thứ hai gặp phần thứ nhất ở góc $\theta$ và phần thứ hai ở góc $90^\circ - \theta$. @eq:pol-malus-real cho $\tfrac12 T_1 I_\mathrm{u}(T_1\cos^2\theta + T_2\sin^2\theta) + \tfrac12 T_2 I_\mathrm{u}(T_1\sin^2\theta + T_2\cos^2\theta)$, đó chính là kết quả.

(b) Ở $0^\circ$, $0{,}289$, so với 0,5 khi tấm lí tưởng. Ở $45^\circ$, $(T_1 + T_2)^2/4 = 0{,}145$, so với 0,25. Ở $90^\circ$, $T_1T_2 = 0{,}00076$, so với 0.
:::

::: solution exr:pol-sunglasses
(a) Theo @eq:pol-degree, $I_\mathrm{min} = \tfrac12(1 - P)(I_\mathrm{max} + I_\mathrm{min})$. Vậy tấm có trục thẳng đứng cho qua $(1 - 0{,}80)/2 = 0{,}10$ ánh chói và 0,50 ánh sáng từ cây cối.

(b) $0{,}50/0{,}10 = 5$.

(c) Khi đầu nghiêng sang một bên, trục của các tấm quay về phía phương ngang. Khi đó các tấm cho qua nhiều hơn phần trường nằm ngang của ánh chói, tới 0,90 ánh chói khi nghiêng $90^\circ$.

(d) Khi cầm theo một chiều, màn hình gửi trường vuông góc với trục thẳng đứng của các tấm, và các tấm chặn ánh sáng. Xoay điện thoại đi $90^\circ$, màn hình lại sáng.
:::

## Vectơ Jones và ma trận Jones

::: solution exr:pol-projection
(a) $\mathsf{P}(0) = \mathbf{e}_x\mathbf{e}_x^\mathsf{T}$, và $\mathsf{R}(-\theta) = \mathsf{R}(\theta)^\mathsf{T}$. Vậy $\mathsf{R}(\theta)\,\mathsf{P}(0)\,\mathsf{R}(-\theta) = (\mathsf{R}(\theta)\mathbf{e}_x)(\mathsf{R}(\theta)\mathbf{e}_x)^\mathsf{T} = \mathbf{u}\,\mathbf{u}^\mathsf{T}$.

(b) $\mathsf{P}^2 = \mathbf{u}(\mathbf{u}^\mathsf{T}\mathbf{u})\mathbf{u}^\mathsf{T} = \mathbf{u}\,\mathbf{u}^\mathsf{T}$, vì $\mathbf{u}$ là vectơ đơn vị: tấm thứ hai song song cho qua toàn bộ ánh sáng. Gọi $\mathbf{v}$ là vectơ đơn vị ở góc $\theta + 90^\circ$, thì $\mathbf{v}\,\mathbf{v}^\mathsf{T}\mathbf{u}\,\mathbf{u}^\mathsf{T} = \mathbf{v}(\mathbf{v}\cdot\mathbf{u})\mathbf{u}^\mathsf{T} = 0$: các tấm bắt chéo không cho gì đi qua.

(c) $\mathsf{P}\mathbf{J} = \mathbf{J}$ với $\mathbf{J} = c\,\mathbf{u}$, ánh sáng phân cực thẳng dọc theo trục. $\mathsf{P}\mathbf{J} = 0$ với $\mathbf{J} = c\,\mathbf{v}$, ánh sáng phân cực thẳng vuông góc với trục.
:::

::: solution exr:pol-rotator
(a) Phía sau tấm thứ nhất, ánh sáng là $(1,\ 0)$. Ống biến nó thành $(\cos\alpha,\ \sin\alpha)$, và $\mathsf{P}(90^\circ)$ giữ lại $(0,\ \sin\alpha)$. Tỉ lệ đi qua là $\sin^2\alpha$.

(b) $\sin\alpha = \pm\sqrt{0{,}050} = \pm 0{,}224$, nên $\alpha = +12{,}9^\circ$ hoặc $-12{,}9^\circ$.

(c) Xoay tấm thứ hai cho tới khi ánh sáng tắt. Chỗ tối xuất hiện ở $\alpha + 90^\circ$, nên chiều xoay cho biết dấu của $\alpha$.
:::

::: solution exr:pol-real-sheet-matrix
(a) $\sqrt{T_1} = 0{,}8718$ và $\sqrt{T_2} = 0{,}0316$. Tấm ở góc $\theta$ có ma trận $\sqrt{T_1}\,\mathbf{u}\,\mathbf{u}^\mathsf{T} + \sqrt{T_2}\,\mathbf{v}\,\mathbf{v}^\mathsf{T}$. Ở $45^\circ$, các hàng của ma trận là $(0{,}4517,\ 0{,}4201)$ và $(0{,}4201,\ 0{,}4517)$. Ở $90^\circ$, nó có 0,0316 và 0,8718 trên đường chéo.

(b) $\mathsf{M}$ có các hàng $(0{,}01245,\ 0{,}00042)$ và $(0{,}31926,\ 0{,}01245)$.

(c) $(1,\ 0)$ ra khỏi chuỗi thành $(0{,}01245,\ 0{,}31926)$, với $\lvert\mathbf{J}\rvert^2 = 0{,}1021$. $(0,\ 1)$ ra thành $(0{,}00042,\ 0{,}01245)$, với $\lvert\mathbf{J}\rvert^2 = 0{,}00016$. Ánh sáng không phân cực đi qua với tỉ lệ $\tfrac12(0{,}1021 + 0{,}00016) = 0{,}0511$. Giá trị này thấp hơn ước lượng \qty{7}{\%}. Ánh sáng lọt qua tấm giữa theo hướng vuông góc với trục có trường dọc theo $135^\circ$. Thành phần $y$ của ánh sáng này trái dấu với thành phần đó của phần chính. Vì vậy nó làm giảm ánh sáng đi qua, với thừa số $(1 - \sqrt{T_2/T_1})^2 = 0{,}93$.
:::

## Lưỡng chiết

::: solution exr:pol-two-crystals
Bản dưới tạo ảnh o tại chấm và ảnh e cách chấm khoảng $s$ theo mũi tên của bản, mỗi ảnh có $I/2$. Mỗi ảnh phân cực thẳng: ảnh o vuông góc với mặt phẳng chính của bản dưới, ảnh e nằm trong mặt phẳng đó. Mặt phẳng chính của bản trên xoay đi góc $\beta$. Vậy bản trên cho qua tỉ lệ $\cos^2\beta$ của mỗi ảnh theo cùng loại sóng, và $\sin^2\beta$ theo loại sóng kia.

Có bốn ảnh. Ảnh oo nằm yên tại chấm, còn ảnh ee bị dịch theo cả hai mũi tên, mỗi ảnh có $\tfrac12 I\cos^2\beta$. Ảnh oe bị dịch theo mũi tên trên, ảnh eo bị dịch theo mũi tên dưới, mỗi ảnh có $\tfrac12 I\sin^2\beta$.

Với $\beta = 0$, bạn thấy hai ảnh, tại chấm và cách chấm $2s$, mỗi ảnh có $I/2$. Với $\beta = 45^\circ$, bạn thấy bốn ảnh $I/4$ ở bốn đỉnh của hình thoi cạnh $s$. Với $\beta = 90^\circ$, bạn thấy hai ảnh $I/2$, cách chấm $s$ theo mỗi mũi tên và cách nhau $s\sqrt{2}$, và không có ảnh nào tại chấm. Huygens đã thấy các ảnh này. Nhưng các sóng con của ông không có hướng nào vuông góc với tia, nên ông không giải thích được độ sáng của chúng.
:::

::: hint exr:pol-two-crystals
Mỗi ảnh của bản dưới phân cực thẳng. Dùng định luật Malus để tách nó thành sóng o và sóng e của bản trên, và theo dõi mỗi phần đi đâu.
:::

::: solution exr:pol-quartz-plate
(a) $\Gamma/2\pi = \lvert\Delta n\rvert d/\lambda$. Ở \qty{632.8}{nm}, nó bằng $0{,}00904 \times 10^{-3}/632{,}8 \times 10^{-9} = 14{,}29$ bước sóng, và ở \qty{589.3}{nm}, nó bằng 15,44 bước sóng.

(b) Ở \qty{632.8}{nm}, bề dày $d$ cho $d/\qty{70.0}{\micro m}$ bước sóng. Để có 13,5 và 14,5 bước sóng cần \qty{945}{\micro m} và \qty{1015}{\micro m}.

(c) Ở \qty{589}{nm} và \qty{633}{nm}, bản dày \qty{1}{mm} cho độ lệch pha khác nhau 1,16 bước sóng. Vì vậy mỗi màu ra khỏi bản ở trạng thái khác nhau. Bản dày \qty{17.5}{\micro m} cho 0,250 bước sóng ở \qty{633}{nm} và 0,270 bước sóng ở \qty{589}{nm}, gần như cùng một trạng thái.
:::

::: solution exr:pol-split-angle
(a) $\tan(\theta + \rho) = (1{,}54421/1{,}55331)^2 = 0{,}98832$, nên $\theta + \rho = 44{,}66^\circ$ và $\rho = -0{,}34^\circ$. Khoảng cách giữa hai ảnh là $10 \times \tan 0{,}34^\circ = \qty{0.059}{mm}$.

(b) Trong thạch anh $n_\mathrm{e} > n_\mathrm{o}$, nên sóng con e là một elip nằm trong đường tròn o, dẹt theo hướng vuông góc với quang trục. Khi đó tiếp điểm nằm gần quang trục hơn vectơ sóng. Trong canxit, elip nằm ngoài đường tròn, và tiếp điểm nằm xa quang trục hơn.

(c) Khoảng cách \qty{0.06}{mm} gần bằng chi tiết nhỏ nhất mà mắt phân giải được ở khoảng cách \qty{25}{cm} (@sec:opi-resolution). Hai ảnh của mọi chấm lớn hơn cỡ này chồng lên nhau, và mắt thấy một ảnh.
:::

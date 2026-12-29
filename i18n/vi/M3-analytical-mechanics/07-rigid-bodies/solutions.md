---
title: Lời giải
source: content/M3-analytical-mechanics/07-rigid-bodies/solutions.md
source_hash: "2f5d1e71"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rgd-ready
1. $\boldsymbol\omega\times\mathbf{r} = (-3, 6, 0)$. Thành phần $5$ dọc theo $\boldsymbol\omega$ không đóng góp gì.
2. $ml^2/12$ quanh tâm, và $ml^2/12 + m(l/2)^2 = ml^2/3$ quanh một đầu.
3. Mômen quanh hai đường kính vuông góc với nhau cộng lại bằng $\tfrac12MR^2$, và chúng bằng nhau, nên mỗi mômen là $\tfrac14MR^2$.
4. Các giá trị riêng là 6 và 1, với các vectơ riêng $(2, 1)$ và $(1, -2)$. Tích vô hướng của chúng là $2 - 2 = 0$.
5. $\tfrac12Mv^2 + \tfrac12\bigl(\tfrac12MR^2\bigr)(v/R)^2 = \tfrac34Mv^2$.
:::

::: answer chk:rgd-angular-velocity
1. $\boldsymbol\omega\times\mathbf{r} = (0, 1, 0)\,\unit{m/s}$. Thành phần của $\mathbf{r}$ dọc theo $\boldsymbol\omega$ cho tích có hướng bằng không, nên độ cao của điểm không đóng góp gì.
2. Nhìn từ điểm tiếp xúc, điểm ấy ở $(r, 0, r)$. Vậy $\boldsymbol\omega\times(r, 0, r) = (15; 0{,}09; -15)\,\unit{m/s}$: hướng về phía trước với tốc độ của xe, hướng xuống với cùng tốc độ, và hơi hướng vào tâm khúc cua.
3. Dựng cuốn sách thẳng đứng, bìa quay về phía bạn và gáy ở bên trái. Quay nó quanh trục thẳng đứng, rồi quanh trục hướng về phía bạn. Khi đó gáy quay về phía bạn hoặc quay ra xa, tùy chiều của các phép quay. Theo thứ tự ngược lại, gáy kết thúc ở trên cùng hoặc ở dưới cùng.
:::

::: answer chk:rgd-inertia-tensor
1. Các phần tử đường chéo là $\sum m\,(r^2 - x_i^2)$. Tổng của chúng là $\sum m\,(3r^2 - r^2) = 2\sum m\,r^2$.
2. Mọi điểm đều có $x_2 = x_3 = 0$. Vậy $I_{11} = 0$ và mọi tích quán tính bằng không. Chỉ còn lại $I_{22} = I_{33} = ml^2/12$.
3. Nhỏ hơn. Với hình trụ, $I_3 = \tfrac12MR^2$ và $I_1 = \tfrac14MR^2 + M(2R)^2/12 = \tfrac{7}{12}MR^2$, nên $\lvert I_3 - I_1\rvert = MR^2/12$, so với $MR^2/4$ của chiếc đĩa. Mômen lực bằng một phần ba, và $\mathbf{L}$ nghiêng về phía bên kia của trục.
:::

::: answer chk:rgd-principal-axes
1. Không, vì $1 + 2 < 4$. Có, vì $2 + 3 = 5$, nhưng chỉ với vật phẳng.
2. Tấm chữ nhật có ba mặt phẳng gương: mặt phẳng của chính nó và hai mặt phẳng vuông góc với nó đi qua trung điểm các cạnh. Pháp tuyến của chúng, dọc theo hai cạnh và xuyên qua tấm, là các trục chính.
3. Với $\mathbf{d} = (l/2, 0, 0)$, tenxơ là $\mathrm{diag}(0, ml^2/12, ml^2/12) + m\,\mathrm{diag}(0, l^2/4, l^2/4) = \mathrm{diag}(0, ml^2/3, ml^2/3)$, không có tích quán tính.
4. Nhìn từ đỉnh, khối tâm nằm trên đường chéo chính, không nằm dọc một cạnh. Số hạng $-Md_id_j$ thêm cùng một tích $-Ma^2/4$ vào mọi phần tử ngoài đường chéo, nên các cạnh không còn là vectơ riêng. Đường chéo chính là một trục chính.
:::

::: answer chk:rgd-kinetic-energy
1. $\tfrac12Mv^2 + \tfrac12\bigl(\tfrac25MR^2\bigr)(v/R)^2 = \tfrac{7}{10}Mv^2$.
2. Từ $L^2/2I_3 = \qty{6}{J}$ đến $L^2/2I_1 = \qty{18}{J}$.
3. Quanh trục xuyên qua các trang, nơi năng lượng ứng với $L$ này nhỏ nhất, với tốc độ $L/I_3 = \qty{3.5}{rad/s}$.
4. Khoảng cách là $2K/L$, và vật tự do giữ nguyên cả $K$ lẫn $L$.
:::

::: answer chk:rgd-euler-equations
1. $I_1\dot\omega_1 = (I_2 - I_3)\,\omega_2\omega_3 = 0$, nên $\omega_1$ giữ nguyên.
2. $I_3\dot\omega_3 = (I_1 - I_2)\,\omega_1\omega_2 = (1 - 2)\times3\times4 = -12$ theo các đơn vị này, nên $\dot\omega_3 = \qty{-3}{rad/s^2}$.
3. $K$, vì $\mathrm{d}K/\mathrm{d}t = \boldsymbol\omega\cdot\boldsymbol\tau = 0$. Độ lớn của $\mathbf{L}$ chỉ giữ nguyên nếu $\boldsymbol\tau$ cũng vuông góc với $\mathbf{L}$.
:::

::: answer chk:rgd-intermediate-axis
1. Theo đơn vị $M/12$ nhân \unit{m^2}, cuốn sách có $I_1 = 0{,}0298$, $I_2 = 0{,}0585$ và $I_3 = 0{,}0865$. Khi đó $\lambda = \qty{5.0}{rad/s}\times\sqrt{(0{,}0287)(0{,}0280)/\bigl((0{,}0298)(0{,}0865)\bigr)} = \qty{2.79}{s^-1}$. Dao động lắc tăng gấp mười sau $\ln 10/\lambda = \qty{0.825}{s}$.
2. Sự quay quanh trục 3, với \qty{9.85}{rad/s} so với \qty{7.85}{rad/s} khi $\Omega = \qty{10}{rad/s}$.
3. Các phương trình Euler giữ nguyên dạng nếu mọi $\omega_i$ tăng gấp đôi và thời gian giảm một nửa. Vậy các lần lật cách nhau $\qty{1.61}{s}/2 = \qty{0.80}{s}$.
4. Với $\lambda = \qty{7.77}{s^-1}$, mỗi lần dao động lắc ban đầu chỉ còn một phần mười, thời gian giữa hai lần lật thêm $2\ln 10/\lambda = \qty{0.59}{s}$. Vậy khi nó chỉ còn một phần trăm, thời gian thêm \qty{1.18}{s}. Lần lật đầu tiên chỉ cần một lần tăng từ điều kiện đầu, nên nó đến muộn hơn $\ln 100/\lambda = \qty{0.59}{s}$.
:::

::: answer chk:rgd-free-top
1. $\Omega_\mathrm{b} = -\omega_3$. Nhìn từ thanh, phần của $\boldsymbol\omega$ vuông góc với nó quay ngược lại nhanh đúng bằng tốc độ quay của thanh, nên trong phòng nó đứng yên. Quay quanh chính đường thẳng của nó không cho thanh mảnh mômen động lượng nào, và thanh chỉ đơn giản quay lộn đầu đuôi quanh $\mathbf{L}$.
2. Đồng xu là một đĩa mỏng, nên $I_3 = 2I$ và $\Omega_\mathrm{s} = 2\omega_3/\cos\theta = 2\times\qty{30}{rad/s}/\cos 10^\circ = \qty{60.9}{rad/s}$.
3. Họ tìm một chu kì mười tháng, còn chu kì thật là mười bốn tháng. Dao động lắc chỉ vài phần mười giây cung, lẫn với một vòng hằng năm cùng cỡ. Một phép tìm kiếm chỉnh theo chu kì sai thì không thấy gì.
:::

::: answer chk:rgd-lab
1. Ở \qty{10}{rad/s}, lần lật đầu tiên đến sau \qty{0.94}{s}, còn bay lên nửa mét chỉ cho chuyến bay \qty{0.64}{s}. Thời gian đến lần lật tỉ lệ với $1/\Omega$, nên nó chỉ lọt vào chuyến bay khi quay nhanh hơn khoảng \qty{15}{rad/s}. Quay từ \qty{20}{rad/s} trở lên thì còn dư chỗ cho một bản ghi sạch.
2. Con quay hồi chuyển đã bị cắt. Khi lật, $\lvert\omega_y\rvert$ tiến gần đến $\Omega$, nên sự quay đã nhanh hơn khoảng \qty{35}{rad/s}. Hãy tung chậm hơn, dưới \qty{30}{rad/s}.
3. Các mômen sai, vì điện thoại thật không phải khối hộp đồng chất. Sai số của con quay hồi chuyển về thang đo hoặc điểm không. Các mẫu của cú ném hoặc lúc chạm giường lọt vào đoạn bay đã chọn. Lực cản của không khí.
:::

## Bài tập

::: answer exr:rgd-two-turns
(b) $\mathsf{R}_x\mathsf{R}_z$ đưa $(1, 0, 0)$ tới $(0, 0, 1)$, còn $\mathsf{R}_z\mathsf{R}_x$ đưa nó tới $(0, 1, 0)$. (c) $\boldsymbol\omega = (\omega\cos\Omega t, \omega\sin\Omega t, \Omega)$.
:::

::: solution exr:rgd-two-turns
(a) Các cột của một phép quay là ảnh của ba trục. Vậy $\mathsf{R}_z$ có các hàng $(0, -1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, còn $\mathsf{R}_x$ có các hàng $(1, 0, 0)$, $(0, 0, -1)$, $(0, 1, 0)$.

(b) Nhân ra. $\mathsf{R}_x\mathsf{R}_z$ có các hàng $(0, -1, 0)$, $(0, 0, -1)$, $(1, 0, 0)$. Cột đầu tiên cho biết $(1, 0, 0)$ đi tới $(0, 0, 1)$. $\mathsf{R}_z\mathsf{R}_x$ có các hàng $(0, 0, 1)$, $(1, 0, 0)$, $(0, 1, 0)$, và nó đưa $(1, 0, 0)$ tới $(0, 1, 0)$. Hai tích khác nhau, nên các phép quay hữu hạn không giao hoán.

(c) Hệ $\mathsf{R}_z(\Omega t)$ quay với $(0, 0, \Omega)$. Trong hệ ấy, vật quay quanh trục $x$ của hệ với tốc độ $\omega$. Trong hệ trục của phòng, trục ấy là $\mathsf{R}_z(\Omega t)(1, 0, 0) = (\cos\Omega t, \sin\Omega t, 0)$. Các vận tốc góc cộng lại, nên $\boldsymbol\omega = (\omega\cos\Omega t, \omega\sin\Omega t, \Omega)$. Độ lớn của nó là $\sqrt{\omega^2 + \Omega^2}$, và nó quay quanh trục $z$ một vòng sau mỗi vòng quay của hệ.
:::

::: answer exr:rgd-screw
(a) Trục vít là đường thẳng dọc $x$, cách tâm \qty{0.30}{m} về một bên, và bước vít bằng không. (b) Trục là đường thẳng dọc $z$ đi qua $(0; 0{,}5; 0)\,\unit{m}$, với bước vít \qty{0.25}{m/rad} và tốc độ trượt \qty{0.5}{m/s}.
:::

::: solution exr:rgd-screw
(a) Đặt $\mathbf{v}_C = (0, 0, 3)\,\unit{m/s}$ và $\boldsymbol\omega = (10, 0, 0)\,\unit{rad/s}$. Khi đó $\mathbf{r}_P - \mathbf{r}_C = \boldsymbol\omega\times\mathbf{v}_C/\omega^2 = (0, -30, 0)/100 = (0; -0{,}30; 0)\,\unit{m}$. Bước vít là $\boldsymbol\omega\cdot\mathbf{v}_C/\omega^2 = 0$, vì chuyển động vuông góc với trục. Kiểm tra điểm $P$: $(0, 0, 3) + (10, 0, 0)\times(0; -0{,}30; 0) = (0, 0, 3) + (0, 0, -3) = \mathbf{0}$. Tại thời điểm này, các điểm đứng yên nằm trên một đường thẳng cách tâm \qty{30}{cm}, ở ngoài chiếc điện thoại dài \qty{15}{cm}. Chúng là những điểm của không gian chuyển động cùng điện thoại, không phải điểm của chính điện thoại. Điện thoại quay quanh đường thẳng ấy như bánh xe quay quanh đường tiếp xúc của nó.

(b) $\boldsymbol\omega\times\mathbf{v}_C = (0, 0, 2)\times(1; 0; 0{,}5) = (0, 2, 0)$, nên $\mathbf{r}_P = (0, 2, 0)/4 = (0; 0{,}5; 0)\,\unit{m}$. Bước vít là $\boldsymbol\omega\cdot\mathbf{v}_C/\omega^2 = 1/4 = \qty{0.25}{m/rad}$. Tốc độ trượt là $\boldsymbol\omega\cdot\mathbf{v}_C/\omega = \qty{0.5}{m/s}$. Kiểm tra: $\mathbf{v}_P = (1; 0; 0{,}5) + (0, 0, 2)\times(0; 0{,}5; 0) = (1; 0; 0{,}5) + (-1, 0, 0) = (0; 0; 0{,}5)\,\unit{m/s}$, dọc theo trục.
:::

::: answer exr:rgd-cone
(b) Trục nón quay quanh phương thẳng đứng với $\Omega = 2\pi/T$. Sự quay quanh trục của chính nó là $\Omega/\sin\alpha$. Gộp lại, $\lvert\boldsymbol\omega\rvert = \Omega\cot\alpha$. (c) \qty{5.44}{rad/s}.
:::

::: solution exr:rgd-cone
(a) Lấy đỉnh nón, vốn đứng yên, làm $C$. Các điểm trên đường tiếp xúc không trượt, nên chúng cũng đứng yên. Một điểm chỉ đứng yên khi nó nằm trên đường thẳng qua $C$ dọc theo $\boldsymbol\omega$, nên $\boldsymbol\omega$ nằm dọc đường tiếp xúc.

(b) Trục nón quay theo đường tiếp xúc, nên nó quay quanh phương thẳng đứng với $\Omega = 2\pi/T$. Viết $\boldsymbol\omega = \Omega\hat{\mathbf{z}} + s\,\hat{\mathbf{e}}$, với $\hat{\mathbf{e}}$ dọc trục nón. Trục nón nghiêng lên một góc $\alpha$ so với đường tiếp xúc, trong mặt phẳng thẳng đứng chứa đường ấy. Tổng phải nằm ngang, dọc đường tiếp xúc. Vậy các thành phần thẳng đứng triệt tiêu nhau, $\Omega + s\sin\alpha = 0$, và sự quay quanh trục nón có độ lớn $\Omega/\sin\alpha$. Thành phần nằm ngang khi đó là $\lvert s\rvert\cos\alpha = \Omega\cot\alpha$.

(c) $\Omega = \pi\ \unit{rad/s}$, nên $\lvert\boldsymbol\omega\rvert = \pi\sqrt3 = \qty{5.44}{rad/s}$, còn sự quay quanh trục nón là $2\pi = \qty{6.28}{rad/s}$. Vật quay nhanh hơn trục của nó đi vòng, giống như bánh xe quay nhanh hơn chiếc xe vào cua.
:::

::: answer exr:rgd-trace
(a) Tổng là $\sum m\,(3r^2 - r^2) = 2\sum m\,r^2$. (b) $\tfrac25MR^2$. (c) $\tfrac23MR^2$.
:::

::: solution exr:rgd-trace
(a) Mômen quanh trục $x_i$ là $I_{ii} = \sum m\,(r^2 - x_i^2)$. Cộng ba mômen: $\sum m\,(3r^2 - x_1^2 - x_2^2 - x_3^2) = 2\sum m\,r^2$. Khoảng cách $r$ đến điểm không phụ thuộc vào hệ trục, nên tổng cũng vậy. Đó là vết của $\mathsf{I}$, đại lượng mà quy tắc biến đổi tenxơ giữ nguyên.

(b) Quả cầu có cùng mômen $I$ quanh mọi đường kính, nên $3I = 2\times\tfrac35MR^2$, và $I = \tfrac25MR^2$.

(c) Với vỏ cầu, $\sum m\,r^2 = MR^2$, nên $3I = 2MR^2$ và $I = \tfrac23MR^2$. Vỏ cầu có mômen lớn hơn, vì toàn bộ khối lượng của nó ở xa.
:::

::: answer exr:rgd-cube
(a) Mỗi phần tử đường chéo là $\tfrac23Ma^2 = \qty{1.42e-4}{kg m^2}$, và mỗi phần tử ngoài đường chéo là $-\tfrac14Ma^2 = \qty{-5.31e-5}{kg m^2}$. (b) $\tfrac16Ma^2 = \qty{3.54e-5}{kg m^2}$ dọc đường chéo chính, và $\tfrac{11}{12}Ma^2 = \qty{1.95e-4}{kg m^2}$ quanh mọi đường thẳng qua đỉnh vuông góc với nó. (c) \qty{0.461}{s}.
:::

::: solution exr:rgd-cube
(a) Quanh tâm, khối lập phương có mômen $\tfrac16Ma^2$ quanh mọi trục, không có tích quán tính. Tâm nằm tại $\mathbf{d} = (a/2, a/2, a/2)$, nên $d^2 = \tfrac34a^2$. Theo @eq:rgd-parallel, mỗi phần tử đường chéo tăng thêm $M(\tfrac34a^2 - \tfrac14a^2) = \tfrac12Ma^2$, và mỗi phần tử ngoài đường chéo tăng thêm $-\tfrac14Ma^2$. Với $M = \qty{0.085}{kg}$ và $a = \qty{0.050}{m}$, $Ma^2 = \qty{2.125e-4}{kg m^2}$, cho các số ở trên.

(b) Một ma trận có $p$ trên đường chéo và $q$ ngoài đường chéo có giá trị riêng $p + 2q$ dọc theo $(1, 1, 1)$. Mọi vectơ vuông góc với $(1, 1, 1)$ có giá trị riêng $p - q$. Ở đây $p + 2q = \tfrac23 - \tfrac12 = \tfrac16$ và $p - q = \tfrac23 + \tfrac14 = \tfrac{11}{12}$, theo đơn vị $Ma^2$. Mômen dọc đường chéo chính không đổi, vì $\mathbf{d}$ nằm dọc theo nó.

(c) Khi treo ở đỉnh, khối lập phương nằm yên với tâm ở ngay bên dưới, cách $d = \tfrac{\sqrt3}{2}a = \qty{4.33}{cm}$. Một dao động với góc nhỏ $\theta$ quanh một trục nằm ngang qua đỉnh cho $K = \tfrac12I\dot\theta^2$ và $U \approx \tfrac12Mgd\,\theta^2$. Vậy $\omega^2 = Mgd/I = 6\sqrt3\,g/(11a) = \qty{185}{s^-2}$, và $T = 2\pi/\omega = \qty{0.461}{s}$. Mọi trục nằm ngang qua đỉnh đều vuông góc với đường chéo chính, lúc này thẳng đứng. Tất cả có cùng mômen $\tfrac{11}{12}Ma^2$, nên chu kì như nhau theo mọi hướng. Khối lượng bị triệt tiêu.
:::

::: answer exr:rgd-square
(a) $\mathrm{diag}(ml^2/3, ml^2/3, 2ml^2/3)$, không có tích quán tính. (b) $ml^2/3$ quanh đường phân giác của góc vuông và $ml^2/12$ quanh đường vuông góc với nó. Quanh đường vuông góc với mặt phẳng của thước, mômen là $5ml^2/12$. (c) $\tfrac13 + \tfrac13 = \tfrac23$ và $\tfrac13 + \tfrac1{12} = \tfrac5{12}$.
:::

::: solution exr:rgd-square
(a) Thanh dọc $x_1$ có $x_2 = x_3 = 0$. Nó cho $I_{11} = 0$, $I_{22} = I_{33} = \int_0^l x^2\,(m/l)\,\mathrm{d}x = ml^2/3$, và không có tích quán tính, vì mỗi tích chứa $x_2$ hoặc $x_3$. Thanh dọc $x_2$ cho kết quả tương tự với $1$ và $2$ đổi chỗ. Vậy $\mathsf{I}_O = \mathrm{diag}(ml^2/3, ml^2/3, 2ml^2/3)$. Hai mômen trong mặt phẳng bằng nhau, nên khối trong mặt phẳng là một bội của $\mathsf{1}$. Khi đó mọi vectơ trong mặt phẳng đều là vectơ riêng. Thước chỉ có một đường gương trong mặt phẳng của nó, nên đây là một điều may mắn của góc thước, không phải một tính đối xứng.

(b) Khối lượng là $2m$ và $\mathbf{d} = (l/4, l/4, 0)$, với $d^2 = l^2/8$. Dùng @eq:rgd-parallel theo chiều ngược lại: $\mathsf{I}_\mathrm{cm} = \mathsf{I}_O - 2m(d^2\delta_{ij} - d_id_j)$. Điều này cho $I_{11} = I_{22} = ml^2/3 - 2m(l^2/8 - l^2/16) = 5ml^2/24$, $I_{12} = +2m\,l^2/16 = ml^2/8$, và $I_{33} = 2ml^2/3 - ml^2/4 = 5ml^2/12$. Khối trong mặt phẳng có các giá trị riêng $5/24 \pm 3/24$, theo đơn vị $ml^2$: $1/3$ dọc theo $(1, 1)$ và $1/12$ dọc theo $(1, -1)$. Đường thẳng $(1, 1)$ qua tâm là đường gương, đúng như tính đối xứng cho biết.

(c) Cả hai vật đều phẳng, nên hai mômen trong mặt phẳng phải cộng lại bằng mômen thứ ba, và đúng là vậy.
:::

::: answer exr:rgd-balance
(b) $I_{13} = \qty{-9.6e-4}{kg m^2}$ với các trục chọn như bên dưới, và $I_{23} = 0$. (c) \qty{2.4}{N m}, quay cùng bánh xe.
:::

::: solution exr:rgd-balance
(a) Đặt hai quả chì tại $(R, 0, w)$ và $(-R, 0, -w)$, với $R = \qty{0.20}{m}$ và $w = \qty{0.080}{m}$. Mômen khối lượng của chúng là $m(R - R, 0, w - w) = \mathbf{0}$, nên khối tâm vẫn nằm trên trục bánh.

(b) $I_{13} = -\sum m\,x_1x_3 = -(mRw + mRw) = -2mRw = -2\times\qty{0.030}{kg}\times\qty{0.20}{m}\times\qty{0.080}{m} = \qty{-9.6e-4}{kg m^2}$. Cả hai quả chì có $x_2 = 0$, nên $I_{12} = I_{23} = 0$.

(c) Bánh xe quay với $\omega = v/r = \qty{50}{rad/s}$ quanh $z$. Theo @eq:rgd-momentum, $\mathbf{L}$ có thành phần $I_{13}\omega$ vuông góc với trục bánh, và thành phần này quay cùng bánh xe với tốc độ $\omega$. Trục bánh phải cung cấp mômen lực $\omega^2\lvert I_{13}\rvert = \qty{2500}{s^-2}\times\qty{9.6e-4}{kg m^2} = \qty{2.4}{N m}$, như với chiếc đĩa lắp lệch.

(d) Trên một lưỡi dao, bánh xe chỉ chịu trọng lực tại khối tâm, vốn nằm trên trục bánh. Vì vậy nó nằm yên ở mọi vị trí, và không thể nhận ra cặp quả chì. Tác dụng của chúng là một tích quán tính, chỉ lộ ra khi bánh xe quay. Máy cân bằng quay bánh xe và đo lực đẩy lên các ổ trục.
:::

::: answer exr:rgd-predict-check
(b) Xuyên qua các trang \qty{0.072}{J}, ngang bìa \qty{0.049}{J}, dọc gáy \qty{0.025}{J}. (c) Với $L$ cố định, $K = L^2/2I$ giảm khi $I$ tăng. Với $\omega$ cố định, $K = \tfrac12I\omega^2$ tăng theo $I$.
:::

::: solution exr:rgd-predict-check
(a) Lần quay quanh gáy, có mômen nhỏ nhất, mang nhiều năng lượng nhất và nhanh nhất. Lần quay xuyên qua các trang mang ít năng lượng nhất.

(b) $K = \tfrac12I\omega^2$ với $\omega^2 = \qty{25}{s^-2}$: $\tfrac12\times\qty{5.77e-3}{kg m^2}\times\qty{25}{s^-2} = \qty{0.072}{J}$ xuyên qua các trang, \qty{0.049}{J} ngang bìa và \qty{0.025}{J} dọc gáy.

(c) Hai câu hỏi giữ cố định hai đại lượng khác nhau. Với $L$ cố định, mômen lớn hơn cần quay chậm hơn, và năng lượng $\tfrac12L\omega$ giảm. Với tốc độ cố định, mômen lớn hơn mang nhiều khối lượng ở xa trục hơn, và năng lượng tăng. "Cùng một lần tung" chưa có nghĩa cho tới khi bạn nói rõ giữ nguyên đại lượng nào.
:::

::: answer exr:rgd-bounds
(a) Nó đi theo các vòng quanh trục 1. (b) $2K - L^2/I_2 = \qty{-3.3e-7}{J}$, nên $L_3$ giữ nguyên dấu. (c) $L_1$, với $2K - L^2/I_2 = \qty{+5.6e-7}{J}$.
:::

::: solution exr:rgd-bounds
(a) Viết @eq:rgd-separatrix dưới dạng $L_1^2(1/I_1 - 1/I_2) = (2K - L^2/I_2) + L_3^2(1/I_2 - 1/I_3)$. Cả hai số hạng ở vế phải đều dương, nên $L_1^2 > 0$ ở mọi thời điểm. Vì $L_1$ biến đổi liên tục, nó không thể đổi dấu. Vậy $\mathbf{L}$ ở yên một phía của mặt phẳng $L_1 = 0$ và chạy theo một vòng quanh một đầu của trục 1.

(b) Với $\boldsymbol\omega = (0{,}10; 10; 0{,}10)\,\unit{rad/s}$, $\mathbf{L} = (I_1\omega_1, I_2\omega_2, I_3\omega_3)$, và số hạng $I_2\omega_2^2$ triệt tiêu:
$$ 2K - \frac{L^2}{I_2} = I_1\omega_1^2\Bigl(1 - \frac{I_1}{I_2}\Bigr) + I_3\omega_3^2\Bigl(1 - \frac{I_3}{I_2}\Bigr) = (5.6 - 8.9)\times10^{-7}\,\unit{J} = \qty{-3.3e-7}{J} . $$
Lập luận như ở (a), với trục 1 và trục 3 đổi chỗ, cho thấy $L_3$ không thể đi qua số không. Vậy $\mathbf{L}$ chạy theo một vòng quanh trục 3, gần các đường cong cắt nhau. $L_1$ và $L_2$ đổi dấu, và $L_2$ dao động từ gần $+L$ đến gần $-L$: đó là những cú lật của @fig:rgd-opening.

(c) Khi dao động lắc chỉ quanh trục 1, chỉ còn số hạng đầu, $\qty{+5.6e-7}{J}$, và $L_1$ giữ nguyên dấu. Điện thoại vẫn lật. Một thay đổi rất nhỏ lúc đầu quyết định nó ở trong họ vòng nào, nhưng không quyết định nó có lật hay không.
:::

::: answer exr:rgd-flat-spin
(a) \qty{0.039}{kg m^2} quanh trục dài, \qty{4.69}{kg m^2} quanh trục ngang. (b) Quanh một trục vuông góc với thanh, với tốc độ \qty{0.66}{rad/s}, khoảng 6,3 vòng mỗi phút. (c) 99,2 phần trăm. (d) Không.
:::

::: solution exr:rgd-flat-spin
(a) $I_\parallel = \tfrac12MR^2 = \tfrac12\times\qty{14}{kg}\times(\qty{0.075}{m})^2 = \qty{0.0394}{kg m^2}$. Quanh trục ngang, $I_\perp = M(3R^2 + l^2)/12 = \qty{4.69}{kg m^2}$.

(b) Tốc độ quay là $750\times2\pi/\qty{60}{s} = \qty{78.5}{rad/s}$, nên $L = I_\parallel\omega = \qty{3.09}{kg m^2/s}$. Với $L$ này, năng lượng nhỏ nhất quanh trục có mômen lớn nhất, tức là mọi đường thẳng vuông góc với thanh. Cuối cùng vệ tinh lộn đầu đuôi với tốc độ $L/I_\perp = \qty{0.66}{rad/s}$.

(c) Năng lượng giảm từ $\tfrac12I_\parallel\omega^2 = \qty{121}{J}$ xuống $L^2/2I_\perp = \qty{1.0}{J}$. Phần còn lại là $I_\parallel/I_\perp = 0{,}0084$, nên 99,2 phần trăm bị mất.

(d) Không. Với một vật rắn thật sự, sự quay quanh trục có mômen nhỏ nhất chỉ lắc nhẹ, vì $\mathbf{L}$ ở trên một vòng nhỏ. Nhưng một vật có thể mất năng lượng sẽ trượt từ vòng này sang vòng khác về phía trục có mômen lớn nhất. Chỉ sự quay quanh trục ấy là an toàn, và vì thế tàu vũ trụ quay được chế tạo dẹt, như một bánh xe.
:::

::: answer exr:rgd-euler-conserved
(a) Tổng là $\mathrm{d}K/\mathrm{d}t = 0$. (b) Tổng là $\mathrm{d}(\tfrac12L^2)/\mathrm{d}t = 0$. (c) Cả ba vế phải đều bằng không, nên $\dot\omega_i = 0$.
:::

::: solution exr:rgd-euler-conserved
(a) Với $\boldsymbol\tau = \mathbf{0}$, tổng của các $\omega_iI_i\dot\omega_i$ là
$$ \frac{\mathrm{d}K}{\mathrm{d}t} = \omega_1\omega_2\omega_3\bigl[(I_2 - I_3) + (I_3 - I_1) + (I_1 - I_2)\bigr] = 0 . $$

(b) Tổng của các $I_i\omega_i\,I_i\dot\omega_i$ là $\mathrm{d}(\tfrac12L^2)/\mathrm{d}t$, vì $L^2 = \sum I_i^2\omega_i^2$. Nó bằng
$$ \omega_1\omega_2\omega_3\bigl[I_1(I_2 - I_3) + I_2(I_3 - I_1) + I_3(I_1 - I_2)\bigr] = 0 . $$
Đó là hai quy tắc của @eq:rgd-conserved khi không có mômen lực.

(c) Với một khối lập phương, mọi hiệu $I_j - I_k$ đều bằng không, nên @eq:rgd-euler cho $\dot\omega_1 = \dot\omega_2 = \dot\omega_3 = 0$ trong hệ trục gắn với vật. Trong phòng, $\mathbf{L} = I\boldsymbol\omega$ giữ nguyên, nên $\boldsymbol\omega = \mathbf{L}/I$ cũng giữ nguyên ở đó. Một khối lập phương tự do quay đều quanh bất kì trục nào.
:::

::: answer exr:rgd-wobble-ellipse
(c) $\lvert\eta_2\rvert$ lên tới \qty{0.161}{rad/s} và $\lvert\eta_3\rvert$ lên tới \qty{0.127}{rad/s}, với tỉ số 0,789.
:::

::: solution exr:rgd-wobble-ellipse
(a) Thay $\boldsymbol\omega = (\Omega; \eta_2; \eta_3)$ vào @eq:rgd-euler không có mômen lực và giữ các số hạng bậc nhất:
$$ I_2\dot\eta_2 = (I_3 - I_1)\,\Omega\,\eta_3 , \qquad I_3\dot\eta_3 = (I_1 - I_2)\,\Omega\,\eta_2 . $$
Phương trình Euler thứ nhất cho $I_1\dot\Omega = (I_2 - I_3)\eta_2\eta_3$, là bậc hai, nên $\Omega$ giữ nguyên. Lấy đạo hàm theo thời gian của phương trình thứ nhất trong hai phương trình trên, rồi dùng phương trình thứ hai. Ta được $\ddot\eta_2 = -\Omega^2(I_1 - I_2)(I_1 - I_3)\,\eta_2/(I_2I_3)$, chính là @eq:rgd-wobble với $k = 1$. Với $\eta_3$ cũng vậy.

(b) Đặt $\eta_2 = A\cos\nu t$. Phương trình thứ nhất cho $\eta_3 = I_2\dot\eta_2/\bigl((I_3 - I_1)\Omega\bigr) = -B\sin\nu t$, với
$$ \frac{B}{A} = \frac{I_2\,\nu}{(I_3 - I_1)\,\Omega} = \sqrt{\frac{I_2(I_2 - I_1)}{I_3(I_3 - I_1)}} . $$
Vậy $(\eta_2/A)^2 + (\eta_3/B)^2 = 1$, một elip với các bán trục $A$ và $B$.

(c) Với chiếc điện thoại, $B/A = 0{,}789$. Lúc đầu, $(\eta_2/A)^2 + (\eta_3/B)^2 = 1$ cho $A^2 = 0{,}10^2 + (0{,}10/0{,}789)^2$, nên $A = \qty{0.161}{rad/s}$ và $B = \qty{0.127}{rad/s}$. Trong @fig:rgd-wobbles (a), $\omega_2$ dao động tới khoảng $\pm0{,}16$ và $\omega_3$ tới khoảng $\pm0{,}13$.
:::

::: answer exr:rgd-flat-body
(b) $\lambda = \qty{11.4}{s^-1}$, và cứ \qty{1.04}{s} lật một lần. (c) 2,07 vòng.
:::

::: solution exr:rgd-flat-body
(a) Với $I_3 = I_1 + I_2$ thì $I_3 - I_2 = I_1$. @eq:rgd-growth trở thành
$$ \lambda^2 = \Omega^2\,\frac{(I_2 - I_1)\,I_1}{I_1(I_1 + I_2)} = \Omega^2\,\frac{I_2 - I_1}{I_2 + I_1} . $$

(b) Với cây vợt, $\lambda/\Omega = \sqrt{0{,}0135/0{,}0165} = 0{,}905$, và $\Omega = 4\pi\,\unit{rad/s} = \qty{12.57}{rad/s}$. Vậy $\lambda = \qty{11.4}{s^-1}$. Hằng số của @eq:rgd-flip-time là $k' = 0{,}01\sqrt{(0{,}0165)(0{,}0150)/\bigl((0{,}0150)(0{,}0135)\bigr)} = 0{,}0111$. Khi đó $T = (2/\lambda)\ln(4/k') = \qty{1.04}{s}$. Giải số các phương trình Euler cũng cho đúng \qty{1.04}{s}.

(c) $\Omega T/2\pi = 2{,}07$ vòng. Với mọi vật phẳng, hằng số của @eq:rgd-flip-time là $\sqrt{I_3(I_3 - I_1)/\bigl(I_2(I_2 - I_1)\bigr)} = \sqrt{(I_2 + I_1)/(I_2 - I_1)} = \Omega/\lambda$. Đặt $x = \lambda/\Omega$, không lớn hơn 1. Số vòng là
$$ \frac{\Omega T}{2\pi} = \frac{1}{\pi x}\ln\frac{4x}{\varepsilon} . $$
Đạo hàm của nó theo $x$ cùng dấu với $1 - \ln(4x/\varepsilon)$, là số âm khi $4x/\varepsilon > \mathrm{e}$. Với $\varepsilon = 0{,}01$, điều đó đúng với mọi $x$ lớn hơn 0,007. Vậy số vòng nhỏ nhất đạt tại $x = 1$, ở đó nó bằng $\ln(400)/\pi = 1{,}91$. Cây vợt, với $x = 0{,}905$, khá gần cận này.
:::

::: answer exr:rgd-wing-nut
(a) \qty{126}{g mm^2} quanh $x$, \qty{1017}{g mm^2} quanh trục ren và \qty{1053}{g mm^2} quanh trục thứ ba. (b) $\lambda = \qty{6.20}{s^-1}$, và cứ \qty{1.92}{s} lật một lần. (c) 3,84 vòng, với mọi tốc độ quay.
:::

::: solution exr:rgd-wing-nut
(a) Lấy $z$ dọc trục ren và $y$ vuông góc với cả hai. Một phần của tai ở khoảng cách $r$ tính từ trục ren đóng góp $\mathrm{d}m\,r^2$ quanh $z$. Phân bố đều từ $r_1$ đến $r_2$, một tai cho $m(r_1^2 + r_1r_2 + r_2^2)/3 = 2{,}5 \times 556/3 = \qty{463}{g mm^2}$. Ống cho $\tfrac12m(a^2 + b^2) = \qty{90}{g mm^2}$. Vậy $I_z = 90 + 2\times463 = \qty{1017}{g mm^2}$.

Quanh $x$, hai tai chỉ đóng góp qua chiều cao của chúng, $2\times2{,}5\times12^2/12 = \qty{60}{g mm^2}$. Ống cho $m\bigl((a^2 + b^2)/4 + h^2/12\bigr) = \qty{66}{g mm^2}$, nên $I_x = \qty{126}{g mm^2}$. Quanh $y$, hai tai đóng góp qua cả chiều dài lẫn chiều cao, $2\times(463 + 30) = \qty{987}{g mm^2}$, nên $I_y = \qty{1053}{g mm^2}$. Thứ tự là $I_x < I_z < I_y$, và trục ren là trục giữa.

(b) Với $\Omega = 4\pi\,\unit{rad/s}$, @eq:rgd-growth cho
$$ \lambda = \qty{12.57}{rad/s}\times\sqrt{\frac{(1017 - 126)(1053 - 1017)}{126\times1053}} = \qty{6.20}{s^-1} . $$
Hằng số của @eq:rgd-flip-time là $k' = 0{,}01\sqrt{1053\times927/(1017\times890)} = 0{,}0104$, nên $T = (2/\lambda)\ln(4/k') = \qty{1.92}{s}$.

(c) $\Omega T/2\pi = 3{,}84$ vòng. Cả $\lambda$ lẫn $1/T$ đều tăng tỉ lệ với $\Omega$, nên số vòng chỉ phụ thuộc vào hình dạng và dao động lắc ban đầu. Một chiếc ốc quay ra nhanh hơn sẽ lật sớm hơn, nhưng sau cùng một số vòng.
:::

::: answer exr:rgd-spiral-pass
(a) $\Omega_\mathrm{b} = \qty{-20}{rad/s}$ và $\Omega_\mathrm{s} = \qty{30.1}{rad/s}$. (b) $\theta_\omega = 2{,}40^\circ$. Nón vật có nửa góc ở đỉnh $2{,}40^\circ$, còn nón không gian $1{,}60^\circ$. (c) Sự quay quanh trục.
:::

::: solution exr:rgd-spiral-pass
(a) @eq:rgd-body-wobble cho $\Omega_\mathrm{b} = (0{,}60 - 1)\times\qty{50}{rad/s} = \qty{-20}{rad/s}$. Dấu trừ nghĩa là trong quả bóng, dao động lắc chạy ngược chiều quay. Phần của $\mathbf{L}$ dọc trục là $L\cos\theta = I_3\omega_3$, nên @eq:rgd-space-wobble cho
$$ \Omega_\mathrm{s} = \frac{L}{I} = \frac{0.60\,\omega_3}{\cos 4.0^\circ} = \qty{30.1}{rad/s} . $$

(b) $\tan\theta_\omega = 0{,}60\tan 4{,}0^\circ$ cho $\theta_\omega = 2{,}40^\circ$. Nón vật quanh $\mathbf{e}_3$ có nửa góc ở đỉnh này. Với một vật dài, $\boldsymbol\omega$ nằm giữa $\mathbf{e}_3$ và $\mathbf{L}$, nên nón không gian có nửa góc ở đỉnh $4{,}0^\circ - 2{,}40^\circ = 1{,}60^\circ$.

(c) Quả bóng quay \qty{50}{rad/s} quanh trục của nó, còn mũi bóng quay quanh $\mathbf{L}$ với \qty{30.1}{rad/s}. Vậy mũi bóng lắc 0,60 vòng sau mỗi vòng quay của quả bóng. Người xem thấy một dao động lắc chậm trên một sự quay nhanh.
:::

::: answer exr:rgd-earth-beat
(a) 2334 ngày, tức 6,39 năm. (b) Từ gần bằng không đến \qty{6.3}{m}. (c) Từ 2,0 đến \qty{4.1}{m}.
:::

::: solution exr:rgd-earth-beat
(a) Hai vòng trở lại cùng pha khi một vòng đi nhiều hơn vòng kia đúng một vòng:
$$ \frac{1}{1/365.25 - 1/433}\ \text{days} = 2334\ \text{days} = 6.39\ \text{years} . $$

(b) Khi cùng pha, các bán kính cộng lại, thành 204,8 mas. Khi ngược pha, chúng gần như triệt tiêu, còn 0,2 mas. Trên mặt đất $1''$ ứng với \qty{30.9}{m}, nên 1 mas ứng với \qty{30.9}{mm}. Cực dao động giữa khoảng \qty{6}{mm} và \qty{6.3}{m} tính từ vị trí trung bình của nó.

(c) Bây giờ các khoảng cách là $99{,}8 - 34{,}3 = 65{,}5$ mas và $99{,}8 + 34{,}3 = 134{,}1$ mas, tức 2,0 và \qty{4.1}{m}. Vòng hằng năm giờ lớn gấp ba vòng tự do, nên hai vòng không bao giờ triệt tiêu được.
:::

::: answer exr:rgd-lab-plan
(a) Khoảng \qty{17}{rad/s}. (b) Vào khoảng \qty{0.43}{s}. (c) Khoảng \qty{0.35}{m}. Có.
:::

::: solution exr:rgd-lab-plan
(a) Thang đo là $1000^\circ$ mỗi giây, tức \qty{17.5}{rad/s}. Lúc buông tay $\omega_x = \Omega$, và khi lật $\lvert\omega_y\rvert$ đạt $0{,}99\,\Omega$. Vậy $\Omega$ phải giữ dưới khoảng \qty{17}{rad/s}.

(b) Ở \qty{10}{rad/s}, đường cong năm phần trăm trong @fig:rgd-window cho \qty{0.74}{s}. Ở \qty{17}{rad/s}, thời gian là $\qty{0.74}{s}\times10/17 = \qty{0.43}{s}$.

(c) Chuyến bay phải kéo dài \qty{0.53}{s}. Một chiếc điện thoại bay lên độ cao $h$ thì bay trong $2\sqrt{2h/g}$, nên $h = gt^2/8 = \qty{0.35}{m}$. Con số ấy dưới mức \qty{50}{cm} của quy tắc an toàn, nên bài thực hành vẫn an toàn. Dao động lắc lớn hơn lúc buông tay sẽ làm lần lật đến sớm hơn.
:::

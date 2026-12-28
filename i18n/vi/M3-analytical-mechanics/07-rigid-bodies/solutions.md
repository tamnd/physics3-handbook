---
title: Lời giải
source: content/M3-analytical-mechanics/07-rigid-bodies/solutions.md
source_hash: "91c1e83e"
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

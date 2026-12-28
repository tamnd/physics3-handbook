---
title: Thế của một điện tích bất kì
source: content/F4-mathematical-methods-for-physics-ii/11-green/04-grn-poisson.md
source_hash: "24247234"
translator: agent
reviewed_by: ""
---

Trong không gian, tải điểm là một điện tích điểm, và hình lều của nó là thế $1/r$. Chương 4 đã chỉ ra rằng $1/r$ là đáp ứng với một hàm delta, và ví dụ về vòng dây ở đó đã cộng các điện tích điểm lại thành thế của vòng. Mục này đọc tổng ấy như một hàm Green, rồi hỏi điều gì thay đổi khi có một tấm kim loại ở gần. Tấm kim loại thêm vào một điều kiện trên biên, như hai cái đinh đối với sợi dây, và hàm Green phải thỏa mãn điều kiện đó. Với một tấm phẳng, chỉ cần thêm một điện tích đặt ở phía sau tấm là đủ. Từ đó ta tìm được lực giữ một hạt mực bám trên trống của máy in laser.

## Điện tích điểm là một hàm Green

Thế của một mật độ điện tích $\rho$ thỏa mãn phương trình Poisson $-\nabla^2\phi = \rho/\varepsilon_0$. Hàm Green của nó trong toàn không gian là đáp ứng với một nguồn điểm đơn vị đặt tại $\mathbf{r}'$, tiến về không ở xa. Theo @eq:dlt-laplacian, dời tới điểm $\mathbf{r}'$,
$$ G(\mathbf{r}, \mathbf{r}') = \frac{1}{4\pi\lvert\mathbf{r} - \mathbf{r}'\rvert} , \qquad -\nabla^2 G = \delta^3(\mathbf{r} - \mathbf{r}') . $$ {#eq:grn-poisson-green}
Ta cắt điện tích thành những mẩu nhỏ, như đã cắt tải trên sợi dây thành các lát. Mẩu nằm trong thể tích $\mathrm{d}V'$ quanh $\mathbf{r}'$ là một điện tích điểm $\rho(\mathbf{r}')\,\mathrm{d}V'$, và thế của nó là $\rho(\mathbf{r}')\,\mathrm{d}V'\,G(\mathbf{r}, \mathbf{r}')/\varepsilon_0$. Phương trình tuyến tính, nên các thế cộng lại được (@fig:grn-charges):
$$ \phi(\mathbf{r}) = \frac{1}{\varepsilon_0}\int G(\mathbf{r}, \mathbf{r}')\,\rho(\mathbf{r}')\,\mathrm{d}V' = \frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\mathbf{r}')}{\lvert\mathbf{r} - \mathbf{r}'\rvert}\,\mathrm{d}V' . $$ {#eq:grn-poisson}
Đây là định luật Coulomb lấy tổng trên toàn bộ điện tích, và vòng dây của @ex:dlt-ring là một trường hợp của nó. Dạng này đúng là dạng của sợi dây, @eq:grn-string-response, với $1/\varepsilon_0$ thay cho $1/F_\mathrm{T}$. Ở đây $G$ chỉ phụ thuộc $\mathbf{r} - \mathbf{r}'$, và chỉ phụ thuộc độ dài của vectơ ấy. Không gian trống ở đâu và theo hướng nào cũng như nhau, giống như dao động tử ở mọi thời điểm đều như nhau. Và $G$ đối xứng, đúng như tính thuận nghịch đòi hỏi: thế tại $\mathbf{r}$ của một điện tích ở $\mathbf{r}'$ bằng thế tại $\mathbf{r}'$ của cùng điện tích ấy đặt ở $\mathbf{r}$.

::: figure fig:grn-charges {fig=f4-11-charges width=1}
Thế của một thanh tích điện, xem như tổng các điện tích điểm. Một thanh dài \qty{10}{cm} mang \qty{1.0}{nC} phân bố đều. (a) Thanh được cắt thành năm mẩu, mỗi mẩu là một điện tích điểm \qty{0.2}{nC} đặt ở tâm của nó, cùng khoảng cách từ mỗi mẩu tới điểm P cách trung điểm thanh \qty{5}{cm}. (b) Thế dọc đường thẳng qua P song song với thanh: tổng của năm điện tích điểm (các chấm) và tích phân @eq:grn-poisson (màu nhấn). Tại P, năm điện tích cho \qty{158.9}{V} còn tích phân cho \qty{158.4}{V}; mười mẩu cho \qty{158.5}{V}, và mỗi lần gấp đôi số mẩu thì sai số giảm còn một phần tư.
:::

## Một điện tích trước tấm kim loại nối đất

Đặt một điện tích điểm $q$ ở độ cao $z_0$ phía trên một tấm kim loại phẳng, rộng, nối với đất. Tấm kim loại giữ thế bằng không, nên giờ lời giải phải thỏa mãn một điều kiện tại $z = 0$, ngoài điều kiện ở xa. Riêng thế $q/(4\pi\varepsilon_0 r)$ của điện tích thì không thỏa mãn: nó dương trên khắp tấm. Phải thêm gì vào?

Phần thêm vào không được có điện tích trong miền phía trên tấm, vì ở đó $-\nabla^2\phi = \rho/\varepsilon_0$ phải đúng với chỉ điện tích thật. Phía dưới tấm thì không đòi hỏi gì ở nó, vì miền ấy không thuộc bài toán. Vậy ta đặt một điện tích thứ hai ở đó, $-q$ ở độ sâu $z_0$ dưới tấm, là ảnh qua gương của điện tích thứ nhất. Mọi điểm của mặt phẳng $z = 0$ cách đều hai điện tích, nên thế của chúng triệt tiêu nhau ở đó:
$$ \phi(\mathbf{r}) = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{\lvert\mathbf{r} - \mathbf{r}_0\rvert} - \frac{1}{\lvert\mathbf{r} - \mathbf{r}_0^*\rvert}\right) , \qquad \mathbf{r}_0 = (0, 0, z_0) , \quad \mathbf{r}_0^* = (0, 0, -z_0) . $$ {#eq:grn-image}
Phía trên tấm, thế này có đúng điện tích cần có, nó bằng không trên tấm và tiến về không ở xa. Liệu có thế nào khác cũng làm được như vậy không? Hiệu của hai thế như thế sẽ không có điện tích phía trên tấm, và bằng không trên tấm cũng như ở xa. Một thế không có điện tích thì không có điểm cao nhất hay thấp nhất bên trong miền của nó (@sec:pde-laplace), nên hiệu ấy nằm giữa các giá trị của nó trên biên, mà các giá trị đó đều bằng không. Vậy @eq:grn-image là lời giải. Điện tích $-q$ là ảnh của $q$. Nó không có thật; trường phía trên tấm chỉ giống hệt như khi có nó. Phía dưới tấm, kim loại che chắn không gian, và thế thật ở đó bằng không.

Bỏ điện tích đơn vị và $\varepsilon_0$ đi, @eq:grn-image là hàm Green của miền phía trên một tấm nối đất, $G(\mathbf{r}, \mathbf{r}') = \bigl(1/\lvert\mathbf{r} - \mathbf{r}'\rvert - 1/\lvert\mathbf{r} - \mathbf{r}'^*\rvert\bigr)/4\pi$, trong đó $\mathbf{r}'^*$ là điểm đối xứng gương của $\mathbf{r}'$. Nó là một hàm Green tự do cộng với một thế không có điện tích trong miền, được chọn để thỏa mãn điều kiện biên, như hình lều là một đường thẳng được chọn để đi qua từng cái đinh. Nó cũng đối xứng, vì khoảng cách từ $\mathbf{r}$ tới ảnh của $\mathbf{r}'$ bằng khoảng cách từ $\mathbf{r}'$ tới ảnh của $\mathbf{r}$.

Trường ngay phía trên kim loại là $E_z = -\partial\phi/\partial z$, và định luật Gauss đặt điện tích $\sigma = \varepsilon_0E_z$ lên mỗi mét vuông của kim loại. Lấy đạo hàm của @eq:grn-image tại $z = 0$, ở khoảng cách $s$ tính từ chân của điện tích,
$$ \sigma(s) = -\frac{q\,z_0}{2\pi\,(s^2 + z_0^2)^{3/2}} . $$ {#eq:grn-surface-charge}
Điện tích này là thật. Điện tích $q$ hút các electron từ đất lên tấm, và chúng tụ lại bên dưới nó. Chúng dày nhất ở chân, $-q/(2\pi z_0^2)$, và trải ra trên một vùng rộng vài lần $z_0$. Phần nằm trong khoảng cách $s$ là $1 - z_0/\sqrt{s^2 + z_0^2}$: một nửa nằm trong $\sqrt{3}\,z_0$, \qty{90}{\%} nằm trong $10\,z_0$, và toàn bộ, tức $-q$, khi đi ra thật xa (@fig:grn-image, @exr:grn-surface-total). Lực lên $q$ đến từ điện tích ấy, và nó bằng lực của ảnh, tức lực giữa $q$ và $-q$ cách nhau $2z_0$:
$$ F = \frac{q^2}{4\pi\varepsilon_0\,(2z_0)^2} = \frac{q^2}{16\pi\varepsilon_0\,z_0^2} , $$ {#eq:grn-image-force}
hướng về phía tấm.

::: figure fig:grn-image {fig=f4-11-image width=1 interactive=grn-image}
Một điện tích $q$ ở độ cao $z_0$ phía trên một tấm nối đất. (a) Các đường đẳng thế phía trên tấm (nét mảnh) và ảnh $-q$ ở độ sâu $z_0$ (vòng tròn nét đứt), vốn không có thật. Thế trên tấm bằng không. (b) Điện tích trên tấm, $-\sigma$ tính theo đơn vị $q/z_0^2$, theo khoảng cách $s$ tính từ chân: $1/2\pi = 0{,}159$ ở chân, và một nửa tổng điện tích $-q$ nằm trong $s = \sqrt{3}\,z_0$ (phần tô). Trong hình động, hãy đặt độ cao của điện tích. Ảnh di chuyển theo nó, và vùng điện tích trên tấm trải rộng ra khi điện tích lên cao.
:::

::: example ex:grn-toner (Một hạt mực trên trống)
Máy in laser vẽ hình của một trang giấy bằng điện tích lên một cái trống, rồi rắc mực lên trống. Mỗi hạt mực là một viên nhựa đường kính khoảng \qty{8}{\micro m}, khối lượng riêng \qty{1100}{kg/m^3}, mang điện tích \qty{20}{\micro C} trên mỗi gam. Coi trống là một tấm phẳng nối đất, và điện tích của hạt là một điểm ở tâm của nó. Hạt bám vào kim loại với lực bao nhiêu, và lực ấy so với trọng lượng của nó thế nào?

*Ước lượng.* Ảnh nằm cách hạt \qty{8}{\micro m}. Với điện tích cỡ $q \approx \qty{6e-15}{C}$, lực vào khoảng $9\times 10^9\times(6\times 10^{-15})^2/(8\times 10^{-6})^2$ niutơn, cỡ \qty{5e-9}{N}. Hạt nặng khoảng \qty{3e-12}{N}, nên lực ảnh hẳn phải lớn hơn vài nghìn lần.

*Lời giải.* Hạt có bán kính $z_0 = \qty{4}{\micro m}$ và khối lượng $\tfrac{4}{3}\pi z_0^3\times\qty{1100}{kg/m^3} = \qty{2.95e-13}{kg}$, nên nó mang $q = \qty{20}{\micro C/g}\times\qty{2.95e-10}{g} = \qty{5.90e-15}{C}$. Theo @eq:grn-image-force
$$ F = \frac{(\qty{5.90e-15}{C})^2}{16\pi\times\qty{8.854e-12}{F/m}\times(\qty{4.0e-6}{m})^2} = \qty{4.9e-9}{N} . $$
Trọng lượng là $mg = \qty{2.89e-12}{N}$, nên hạt bám với lực khoảng $1700$ lần trọng lượng của nó. Trọng lực không thể làm nó rơi ra, và lật ngược trống cũng chẳng thay đổi gì.

*Kiểm tra.* Lực này là lực giữa hai điện tích $q$ và $-q$ cách nhau \qty{8}{\micro m}, đúng như ước lượng. Một cách kiểm tra khác là công. Kéo hạt từ trống ra thật xa cần một công bằng tích phân của @eq:grn-image-force theo $z_0$, tức $q^2/(16\pi\varepsilon_0 z_0) = \qty{1.95e-14}{J}$. Nâng nó lên \qty{1}{mm} ngược trọng lực cần $mgh = \qty{2.9e-15}{J}$, nên gỡ nó khỏi kim loại cũng tốn như nâng nó lên \qty{7}{mm}.
:::

Vì vậy máy in di chuyển mực bằng điện trường, chứ không bằng trọng lực hay không khí. Một điện trường $E$ kéo hạt với lực $qE$, và muốn thắng lực ảnh thì cần $E > F/q = \qty{8.3e5}{V/m}$, tức \qty{0.83}{V} trên mỗi micrômét. Máy in chuyển mực sang giấy bằng một điện trường cỡ đó hoặc mạnh hơn. Lực đo được giữa mực và kim loại thường lớn gấp vài lần lực ảnh, vì điện tích nằm thành từng mảng gần chỗ tiếp xúc chứ không ở tâm [@schein1992]. Mô hình ảnh cho bậc độ lớn của lực và cho biết lực thay đổi thế nào khi hạt nhỏ đi: với điện tích trên mỗi gam cố định, $q$ tỉ lệ với $z_0^3$, nên lực tỉ lệ với $z_0^4$, trọng lượng tỉ lệ với $z_0^3$, và tỉ số của chúng tỉ lệ với $z_0$. Hạt nhỏ đi một nửa thì số lần trọng lượng mà nó bám được cũng giảm một nửa (@fig:grn-toner).

::: figure fig:grn-toner {fig=f4-11-toner width=1}
Hạt mực của @ex:grn-toner. (a) Hạt nằm trên trống, ảnh $-q$ của nó bên trong kim loại (nét đứt), điện tích trên kim loại (các chấm màu nhấn), và lực ảnh, \qty{4.9e-9}{N}, đặt cạnh trọng lượng, \qty{2.9e-12}{N}, vẽ dài hơn thật rất nhiều. (b) Lực ảnh và trọng lượng tính bằng niutơn theo đường kính hạt, từ \qty{2}{\micro m} tới \qty{20}{\micro m}, với \qty{20}{\micro C/g}, trên các thang lũy thừa của mười. Cả hai đường đều đi lên, lực ảnh theo $d^4$ và trọng lượng theo $d^3$; ở \qty{8}{\micro m} tỉ số của chúng là $1700$ (các chấm).
:::

::: check chk:grn-poisson
1. Vì sao thế thêm vào để thỏa mãn điều kiện trên tấm không được có điện tích phía trên tấm?
2. Một điện tích $q$ nằm cách một tấm nối đất \qty{1.0}{cm}. Một nửa điện tích bị hút lên tấm nằm trong khoảng cách bao nhiêu tính từ chân của nó?
3. Hạt mực của @ex:grn-toner ở xa kim loại gấp đôi, điện tích giữ nguyên. Lực và công để kéo nó ra thay đổi thế nào?
:::

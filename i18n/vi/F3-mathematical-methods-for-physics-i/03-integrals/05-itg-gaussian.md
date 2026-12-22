---
title: Tích phân Gauss
source: content/F3-mathematical-methods-for-physics-i/03-integrals/05-itg-gaussian.md
source_hash: "53ae1d28"
translator: agent
reviewed_by: ""
---

Dùng thước đo một độ dài nhiều lần, bạn được các số đọc phân tán quanh một giá trị trung bình. Phần lớn nằm gần giá trị trung bình, một ít nằm xa hơn. Vẽ đồ thị số lần xuất hiện của mỗi giá trị, bạn thấy một hình cái chuông: đường cong $e^{-x^2}$ được dịch đi và kéo giãn. Cái chuông này cũng mô tả vận tốc của các phân tử khí, độ tỏa của một chùm hạt và nhiễu trong một cảm biến. Muốn biến nó thành xác suất, bạn cần diện tích dưới cái chuông. Nhưng $e^{-x^2}$ không có nguyên hàm trong số các hàm sơ cấp, nên không bảng nào giúp được bạn. Vậy mà trên cả trục, diện tích lại được biết chính xác.

::: figure fig:itg-gaussian {fig=f3-03-gaussian width=0.8}
Hàm Gauss $e^{-x^2}$. Diện tích dưới đường cong trên cả trục là $\sqrt{\pi} = 1{,}7725$. Diện tích được tô từ 0 đến 2 là tích phân mà @sec:itg-numerical tính bằng ba quy tắc.
:::

## Mẹo bình phương

Gọi diện tích là $I$:
$$ I = \int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x . $$
Tích phân hội tụ, vì $e^{-x^2}$ giảm nhanh hơn mọi lũy thừa của $x$ (@sec:itg-improper). Để tìm nó, hãy lấy bình phương của $I$ và viết thừa số thứ hai với chữ $y$:
$$ I^2 = \int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x \int_{-\infty}^{\infty} e^{-y^2}\,\mathrm{d}y = \int\!\!\int e^{-(x^2 + y^2)}\,\mathrm{d}x\,\mathrm{d}y . $$
Dạng cuối cùng là thể tích dưới mặt $e^{-(x^2 + y^2)}$ trên cả mặt phẳng. Chương 4 chỉ ra vì sao một tích của hai tích phân là một tích phân kép loại này. Mặt này chỉ phụ thuộc vào khoảng cách $r = \sqrt{x^2 + y^2}$ đến gốc, nên hãy cắt mặt phẳng thành các vành mỏng quanh gốc, như trong @sec:itg-elements. Vành giữa $r$ và $r + \mathrm{d}r$ có diện tích $2\pi r\,\mathrm{d}r$, và mặt có chiều cao $e^{-r^2}$ trên khắp vành đó (@fig:itg-square-trick). Vậy
$$ I^2 = \int_0^\infty e^{-r^2}\,2\pi r\,\mathrm{d}r = \pi \Bigl[ -e^{-r^2} \Bigr]_0^\infty = \pi , $$
với phép đổi biến của @eq:itg-x-gauss. Nhờ vành, ta có thừa số $r$ mà tích phân một biến không có. Vì $I > 0$,
$$ \int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi} . $$ {#eq:itg-gauss}
Thư viện Mathlib có kết quả này dưới tên `integral_gaussian`, và ở đó một chương trình kiểm tra chứng minh đã xác nhận từng bước.

::: figure fig:itg-square-trick {fig=f3-03-square-trick width=1}
Mẹo bình phương. (a) Mặt $e^{-(x^2 + y^2)}$ nhìn từ trên xuống, dưới dạng các vòng có cùng chiều cao, và một vành mỏng bán kính $r$ và độ rộng $\mathrm{d}r$. (b) Thể tích của mỗi vành, $2\pi r e^{-r^2}\,\mathrm{d}r$, theo $r$. Diện tích dưới đường cong này là $\pi$.
:::

## Kéo giãn và các mômen

Các cái chuông trong thực tế thường rộng hơn hay hẹp hơn $e^{-x^2}$. Với $e^{-ax^2}$ và $a > 0$, đặt $u = \sqrt{a}\,x$. Khi đó $\mathrm{d}x = \mathrm{d}u/\sqrt{a}$, các cận vẫn ở $\mp\infty$, và
$$ \int_{-\infty}^{\infty} e^{-ax^2}\,\mathrm{d}x = \sqrt{\frac{\pi}{a}} . $$ {#eq:itg-gauss-a}
Nếu $x$ là một độ dài, thì $a$ có đơn vị $\mathrm{m^{-2}}$, $ax^2$ là một số thuần túy, đúng như yêu cầu đối với số mũ, và diện tích $\sqrt{\pi/a}$ có đơn vị mét. Mômen bậc hai tìm được bằng tích phân từng phần. Lấy $u = x$ và $\mathrm{d}v = x e^{-ax^2}\,\mathrm{d}x$, với $v = -e^{-ax^2}/(2a)$ từ bảng. Số hạng $uv$ bằng không ở cả hai đầu, và
$$ \int_{-\infty}^{\infty} x^2 e^{-ax^2}\,\mathrm{d}x = \frac{1}{2a}\int_{-\infty}^{\infty} e^{-ax^2}\,\mathrm{d}x = \frac{1}{2a}\sqrt{\frac{\pi}{a}} . $$ {#eq:itg-gauss-moment}
Mômen bậc hai này có đơn vị $\mathrm{m^3}$: $x^2$ tính bằng $\mathrm{m^2}$ nhân với $\mathrm{d}x$ tính bằng mét. Mômen bậc nhất, $\int x e^{-ax^2}\,\mathrm{d}x$ trên cả trục, bằng không. Hàm dưới dấu tích phân là hàm lẻ, nên diện tích bên trái gốc và diện tích bên phải triệt tiêu nhau.

## Phân bố chuẩn

Nhiều tác động nhỏ, độc lập với nhau, làm lệch số đọc trên một cái thước hay vị trí của một hạt trôi dạt. Giá trị của những đại lượng như vậy tuân theo phân bố chuẩn:
$$ p(x) = \frac{1}{\sigma\sqrt{2\pi}}\,\exp\Bigl( -\frac{(x - \mu)^2}{2\sigma^2} \Bigr) . $$ {#eq:itg-normal}
Xác suất để một số đọc rơi giữa $x$ và $x + \mathrm{d}x$ là $p(x)\,\mathrm{d}x$: ở đây phần tử là một xác suất. Xác suất toàn phần bằng 1. Với $a = 1/(2\sigma^2)$ trong @eq:itg-gauss-a, diện tích dưới hàm mũ là $\sqrt{2\pi\sigma^2} = \sigma\sqrt{2\pi}$, và thừa số đứng trước trong @eq:itg-normal chia cho đúng số này. Giá trị trung bình của $x$ là $\mu$, vì cái chuông đối xứng. Giá trị trung bình của $(x - \mu)^2$, tức phương sai, là $\sigma^2$ theo @eq:itg-gauss-moment, nên $\sigma$ là độ lệch chuẩn. Đơn vị của $p$ là nghịch đảo đơn vị của $x$, để $p\,\mathrm{d}x$ là một số thuần túy.

Xác suất để một số đọc rơi trong phạm vi $k$ độ lệch chuẩn quanh giá trị trung bình là diện tích dưới $p$ từ $\mu - k\sigma$ đến $\mu + k\sigma$. Với $t = (x - \mu)/(\sigma\sqrt{2})$, nó bằng
$$ P\bigl( \lvert x - \mu \rvert < k\sigma \bigr) = \frac{2}{\sqrt{\pi}} \int_0^{k/\sqrt{2}} e^{-t^2}\,\mathrm{d}t = \operatorname{erf}\Bigl( \frac{k}{\sqrt{2}} \Bigr) . $$ {#eq:itg-erf}
Hàm sai số $\operatorname{erf}(z) = (2/\sqrt{\pi})\int_0^z e^{-t^2}\,\mathrm{d}t$ không có công thức qua các hàm sơ cấp. Máy tính tính được nó với độ chính xác tùy ý, bằng các quy tắc của @sec:itg-numerical hoặc bằng chuỗi. Khi làm thí nghiệm, bạn nên thuộc vài giá trị: 68,27 phần trăm số đọc nằm trong phạm vi một độ lệch chuẩn quanh giá trị trung bình, 95,45 phần trăm trong phạm vi hai, và 99,73 phần trăm trong phạm vi ba (@fig:itg-normal-areas).

::: figure fig:itg-normal-areas {fig=f3-03-normal-areas width=1 interactive=gaussian-areas}
Phân bố chuẩn với giá trị trung bình $\mu$ và độ lệch chuẩn $\sigma$. Các dải được tô chứa diện tích trong phạm vi một, hai và ba độ lệch chuẩn quanh giá trị trung bình.
:::

::: example ex:itg-two-sigma (Một số đọc xa giá trị trung bình)
Một lớp học đo chu kì của một con lắc 40 lần. Các số đọc tuân theo một phân bố chuẩn. Xác suất để một số đọc lệch khỏi giá trị trung bình quá hai độ lệch chuẩn là bao nhiêu? Bạn dự đoán có bao nhiêu trong 40 số đọc như vậy?

*Ước lượng.* Khoảng 95 phần trăm rơi trong phạm vi hai độ lệch chuẩn, nên khoảng 5 phần trăm rơi ra ngoài, tức hai trong 40 số đọc.

*Tích phân.* Theo @eq:itg-erf với $k = 2$, xác suất ở bên trong là $\operatorname{erf}(2/\sqrt{2}) = \operatorname{erf}(1{,}4142) = 0{,}95450$. Xác suất ở bên ngoài là $1 - 0{,}95450 = 0{,}04550$, tức 4,550 phần trăm, mỗi bên một nửa. Trong 40 số đọc, trung bình $40 \times 0{,}04550 = 1{,}82$ số đọc rơi ra ngoài.

*Kiểm tra.* Đáp số khớp với ước lượng. Vậy hai số đọc vượt quá $2\sigma$ trong một bộ 40 số đọc không phải là dấu hiệu của một sai sót. Tám số đọc thì khác. Khi trung bình chỉ có 1,82, hầu như không bao giờ gặp tám số đọc do ngẫu nhiên, và độ phân tán thật phải lớn hơn $\sigma$ của bạn. Số đọc lệch quá $3\sigma$ xuất hiện một lần trong 370 số đọc, nên nếu gặp một số như vậy trong 40 số đọc, bạn nên xem lại nó.
:::

## Tốc độ của các phân tử

Các phân tử của một chất khí chuyển động theo mọi hướng. Xét một phân tử khối lượng $m$ ở nhiệt độ $T$. Mỗi thành phần vận tốc của phân tử tuân theo một phân bố chuẩn với giá trị trung bình bằng không và phương sai $\sigma^2 = k_\text{B}T/m$, trong đó $k_\text{B}$ là hằng số Boltzmann. Nhiệt học suy ra điều này từ năng lượng của các phân tử. Ở đây ta biến nó thành phân bố của tốc độ.

Ba thành phần là độc lập, nên xác suất của một vận tốc trong một hộp nhỏ $\mathrm{d}v_x\,\mathrm{d}v_y\,\mathrm{d}v_z$ là tích của ba phân bố chuẩn. Nó chỉ phụ thuộc vào tốc độ $v$, qua $e^{-mv^2/(2k_\text{B}T)}$. Trong không gian vận tốc, mọi vận tốc có độ lớn giữa $v$ và $v + \mathrm{d}v$ lấp đầy một vỏ mỏng. Thể tích của vỏ là $4\pi v^2\,\mathrm{d}v$, như với quả cầu trong @sec:itg-elements. Vậy phân bố tốc độ của chất khí là
$$ f(v) = 4\pi v^2 \Bigl( \frac{m}{2\pi k_\text{B}T} \Bigr)^{3/2} e^{-mv^2/(2k_\text{B}T)} , $$ {#eq:itg-maxwell}
phân bố Maxwell. Thừa số $v^2$ là do vỏ: tốc độ nhỏ thì vỏ nhỏ, nên có ít vận tốc như vậy. Hàm mũ cắt bỏ các tốc độ lớn. Ở giữa, $f$ có một đỉnh.

Đơn vị của $f$ là s/m, nên $f\,\mathrm{d}v$ là một số thuần túy, một xác suất. Tích phân của $f$ trên mọi tốc độ phải bằng 1. Với $a = m/(2k_\text{B}T)$, một nửa của @eq:itg-gauss-moment từ 0 đến $\infty$ cho $\int_0^\infty v^2 e^{-av^2}\,\mathrm{d}v = \sqrt{\pi}/(4a^{3/2})$, và $4\pi(a/\pi)^{3/2}$ nhân với giá trị này bằng 1.

::: example ex:itg-nitrogen (Tốc độ của nitơ ở nhiệt độ phòng)
Tìm tốc độ có xác suất lớn nhất, tốc độ trung bình và tốc độ căn quân phương của các phân tử nitơ, $\mathrm{N_2}$ với khối lượng mol \qty{28.0134}{g/mol}, ở \qty{300}{K}.

*Khối lượng.* Một phân tử có khối lượng $m = 28{,}0134 \times \const{m_u} = \qty{4.65173e-26}{kg}$.

*Tốc độ có xác suất lớn nhất.* Đỉnh của @eq:itg-maxwell nằm ở chỗ đạo hàm của $v^2 e^{-av^2}$ bằng không: $2v e^{-av^2}(1 - av^2) = 0$, nên $v_\text{p} = 1/\sqrt{a} = \sqrt{2k_\text{B}T/m}$. Với hằng số Boltzmann,
$$ v_\text{p} = \sqrt{\frac{2 \times \const{k_B} \times \qty{300}{K}}{\qty{4.65173e-26}{kg}}} = \sqrt{\qty{1.78083e5}{m^2/s^2}} = \qty{422.0}{m/s} . $$
*Trung bình và căn quân phương.* Tốc độ trung bình là $\int_0^\infty v f(v)\,\mathrm{d}v$, tính bằng m/s, vì $f\,\mathrm{d}v$ không có đơn vị. Hàm dưới dấu tích phân chứa $v^3 e^{-av^2}$. Đổi biến $u = v^2$ rồi lấy tích phân từng phần, ta được $\int_0^\infty v^3 e^{-av^2}\,\mathrm{d}v = 1/(2a^2)$. Vậy $\bar{v} = \sqrt{8k_\text{B}T/(\pi m)} = (2/\sqrt{\pi})\,v_\text{p} = \qty{476.2}{m/s}$. Giá trị trung bình của $v^2$ là tổng của ba phương sai, $3k_\text{B}T/m$, nên $v_\text{rms} = \sqrt{3/2}\,v_\text{p} = \qty{516.8}{m/s}$.

*Kiểm tra.* Ba tốc độ theo thứ tự $v_\text{p} < \bar{v} < v_\text{rms}$, vì một số ít phân tử nhanh kéo các giá trị trung bình lên. Các lần phân rã muộn cũng kéo thời gian sống trung bình lên như vậy trong @ex:itg-mean-life. Tốc độ âm thanh trong nitơ ở \qty{300}{K} là \qty{353}{m/s}, nhỏ hơn $v_\text{p}$ một chút. Âm thanh truyền đi nhờ va chạm của các phân tử, nên không thể nhanh hơn chúng.
:::

::: figure fig:itg-maxwell {fig=f3-03-maxwell width=0.8}
Phân bố tốc độ của nitơ ở \qty{300}{K}. Các dấu chỉ tốc độ có xác suất lớn nhất $v_\text{p}$, tốc độ trung bình $\bar{v}$ và tốc độ căn quân phương $v_\text{rms}$. Diện tích dưới đường cong bằng 1.
:::

::: check chk:itg-gaussian
1. Tìm $\int_{-\infty}^{\infty} e^{-x^2/2}\,\mathrm{d}x$ và $\int_0^\infty e^{-4x^2}\,\mathrm{d}x$.
2. Một cái cân đọc khối lượng của một đồng xu với độ lệch chuẩn \qty{0.020}{g}. Xác suất để một số đọc cao quá \qty{0.020}{g} là bao nhiêu?
3. Tốc độ có xác suất lớn nhất của các phân tử khí tăng lên bao nhiêu lần khi nhiệt độ tăng từ \qty{300}{K} lên \qty{1200}{K}? Ở cùng một nhiệt độ, phân tử nào nhanh hơn, $\mathrm{N_2}$ hay $\mathrm{H_2}$?
:::

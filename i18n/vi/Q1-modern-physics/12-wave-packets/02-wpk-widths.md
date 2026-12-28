---
title: Độ rộng trong không gian và độ rộng theo số sóng
source: content/Q1-modern-physics/12-wave-packets/02-wpk-widths.md
source_hash: "ba59e3dd"
translator: agent
reviewed_by: ""
---

Bó sóng Gauss của Mục 1 hẹp theo $x$ khi nó rộng theo $k$. Mục này làm cho hai chữ "hẹp" và "rộng" trở nên chính xác bằng độ lệch chuẩn. Sau đó mục chỉ ra rằng không bó sóng nào, dù có hình dạng gì, có thể hẹp theo cả hai.

## Độ rộng là độ lệch chuẩn

Cho $\psi$ đã chuẩn hoá. Khi đó $|\psi(x)|^2$ là một mật độ xác suất theo $x$, và theo @eq:wpk-parseval thì $|\phi(k)|^2$ là một mật độ xác suất theo $k$. Mỗi mật độ có một giá trị trung bình và một độ lệch chuẩn (math3:P1, Chương 6):
$$
\langle x\rangle = \int x\,|\psi|^2\,\mathrm{d}x, \qquad (\Delta x)^2 = \int\bigl(x - \langle x\rangle\bigr)^2|\psi|^2\,\mathrm{d}x,
$$ {#eq:wpk-width-x}
$$
\langle k\rangle = \int k\,|\phi|^2\,\mathrm{d}k, \qquad (\Delta k)^2 = \int\bigl(k - \langle k\rangle\bigr)^2|\phi|^2\,\mathrm{d}k.
$$ {#eq:wpk-width-k}
Các tích phân lấy trên toàn đường thẳng. Đây là các độ rộng căn quân phương của F4, viết cho một sóng trong không gian (@eq:ftr-rms-widths). Ý nghĩa của chúng đến từ quy tắc Born. Chuẩn bị nhiều hạt ở cùng một trạng thái $\psi$ và xác định vị trí của từng hạt. Các kết quả phân tán quanh giá trị trung bình $\langle x\rangle$ với độ lệch chuẩn $\Delta x$. Đo số sóng trên một nhóm hạt khác ở cùng trạng thái ấy. Các kết quả này phân tán quanh $\langle k\rangle$ với độ lệch chuẩn $\Delta k$.

Với bó sóng Gauss, hai mật độ là các phân bố chuẩn của @thm:wpk-gaussian, nên
$$
\Delta x = \sigma, \qquad \Delta k = \frac{1}{2\sigma}, \qquad \Delta x\,\Delta k = \frac{1}{2}.
$$ {#eq:wpk-gauss-widths}
Tích này không phụ thuộc $\sigma$. Làm bó sóng hẹp đi ba lần thì dải số sóng của nó rộng ra ba lần, @fig:wpk-gauss-widths.

::: figure fig:wpk-gauss-widths {fig=q1-12-gauss-widths width=1}
Các bó sóng Gauss với ba độ rộng. (a) Mật độ $|\psi|^2$ khi $\Delta x = 0{,}5$; 1 và $\qty{2}{nm}$. (b) Mật độ $|\phi|^2$ của chính các bó sóng ấy, với $\Delta k = 1$; $0{,}5$ và $\qty{0.25}{nm^{-1}}$. Cùng một kiểu nét đánh dấu một bó sóng trên cả hai đồ thị. Bó sóng hẹp nhất trong không gian lại rộng nhất theo số sóng, và với mỗi bó sóng thì $\Delta x\,\Delta k = 1/2$.
:::

::: example ex:wpk-dk-1nm (Một bó sóng rộng 1 nm)
Một electron $\qty{100}{eV}$ ở trong một bó sóng Gauss có $\Delta x = \qty{1.0}{nm}$. Tìm $\Delta k$ và so sánh nó với số sóng trung bình của @ex:wpk-electron-100.

Theo @eq:wpk-gauss-widths,
$$
\Delta k = \frac{1}{2\Delta x} = \frac{1}{2 \times \qty{1.0e-9}{m}} = \qty{5.0e8}{m^{-1}}.
$$
Số sóng trung bình là $k_0 = \qty{5.12e10}{m^{-1}}$, nên $\Delta k/k_0 = 0{,}0098$. Các số sóng trong bó sóng trải ra chừng 1 phần trăm giá trị trung bình, và các bước sóng cũng vậy. Giữa $-2\Delta x$ và $2\Delta x$, bó sóng chứa khoảng $4\Delta x/\lambda = 33$ đỉnh sóng.
:::

## Không bó sóng nào thắng được bó sóng Gauss

Liệu một bó sóng có hình dạng khác có thể cho tích nhỏ hơn $1/2$ không? Câu trả lời là không.

::: theorem thm:wpk-width-bound (Hệ thức giữa các độ rộng) {lean="none: the inequality from the Cauchy-Schwarz inequality and integration by parts is a target of the Lean list of Q1 that is not written yet"}
Cho $\psi$ đã chuẩn hoá, $x\psi$ và đạo hàm $\psi'$ bình phương khả tích, và $x|\psi|^2 \to 0$ khi $|x| \to \infty$. Khi đó $\Delta x$ và $\Delta k$ hữu hạn và
$$
\Delta x\,\Delta k \geq \frac{1}{2},
$$ {#eq:wpk-width-bound}
dấu bằng chỉ xảy ra với một bó sóng Gauss, @eq:wpk-gauss-x, có tâm dời tới vị trí bất kì theo $x$ và theo $k$.
:::

Sau đây là chứng minh. Trước hết dời bó sóng sao cho $\langle x\rangle = 0$, rồi nhân nó với $e^{-i\langle k\rangle x}$ để có $\langle k\rangle = 0$. Không bước nào làm thay đổi $\Delta x$ hay $\Delta k$. Biến đổi Fourier của $\psi'$ là $ik\phi$ (@eq:ftr-derivative), nên theo @eq:wpk-parseval
$$
(\Delta k)^2 = \int k^2|\phi|^2\,\mathrm{d}k = \int|\psi'|^2\,\mathrm{d}x,
$$ {#eq:wpk-dk-derivative}
cũng là quy tắc @eq:ftr-width-from-derivative. Một bó sóng biến đổi nhanh theo $x$ thì có dải $k$ rộng. Bây giờ lấy một số thực $\beta$ bất kì và xét tích phân
$$
0 \leq \int\bigl|x\psi + \beta\psi'\bigr|^2\,\mathrm{d}x = (\Delta x)^2 - \beta + \beta^2(\Delta k)^2.
$$
Số hạng ở giữa đến từ $\int x\,(\psi^*\psi' + \psi\psi'^*)\,\mathrm{d}x = \int x\,\frac{\mathrm{d}|\psi|^2}{\mathrm{d}x}\,\mathrm{d}x = -1$, nhờ tích phân từng phần. Một tam thức bậc hai theo $\beta$ không bao giờ âm thì không có hai nghiệm thực, nên biệt thức của nó không dương: $1 - 4(\Delta x)^2(\Delta k)^2 \leq 0$. Đó chính là @eq:wpk-width-bound. Dấu bằng đòi hỏi $x\psi + \beta\psi' = 0$ với một giá trị $\beta$ nào đó, và nghiệm của phương trình này là $\psi \propto e^{-x^2/(2\beta)}$, hàm Gauss với $\beta = 2\sigma^2$.

Hệ thức này là một tính chất của một hàm và biến đổi Fourier của nó. Nó đúng cho âm thanh, cho xung sáng và cho sóng trên mặt nước, với cặp $t$ và $\omega$ hoặc cặp $x$ và $k$. Cho đến đây chưa có chút vật lí nào ngoài tích phân Fourier.

## Các hình dạng khác

Các hình dạng khác cho tích lớn hơn, và @fig:wpk-shapes so sánh ba hình dạng có cùng $\Delta x$. Một tam giác $\psi \propto 1 - |x|/b$ trên $|x| < b$ có $(\Delta x)^2 = b^2/10$. Đạo hàm của nó là $\mp 1/b$, nên @eq:wpk-dk-derivative cho $(\Delta k)^2 = 3/b^2$, và $\Delta x\,\Delta k = \sqrt{3/10} = 0{,}548$ (@exr:wpk-triangle). Một bó sóng vuông, với $\psi$ không đổi trên $|x| < b$ và bằng không ở ngoài, có $\Delta x = b/\sqrt{3}$ nhưng không có $\Delta k$ hữu hạn. Biến đổi Fourier của nó là $\phi \propto \sin(kb)/k$, nên $k^2|\phi|^2$ không giảm khi $k$ lớn, và tích phân của $(\Delta k)^2$ tăng không giới hạn. Các cạnh sắc đòi hỏi sóng ở mọi số sóng.

::: figure fig:wpk-shapes {fig=q1-12-shapes width=1}
Ba bó sóng có cùng độ rộng $\Delta x = 1$, theo một đơn vị độ dài nào đó. (a) Một hàm Gauss (màu mực), một tam giác (màu nhấn) và một bó sóng vuông (nét đứt). (b) Các mật độ $|\phi|^2$ của chúng theo $k$, tính bằng đơn vị nghịch đảo. Hàm Gauss có tích $\Delta x\,\Delta k = 0{,}500$ và tam giác có tích $0{,}548$. Các thuỳ bên của bó sóng vuông chỉ giảm theo $1/k^2$, nên $\Delta k$ của nó bằng vô cùng.
:::

Với một hình dạng như bó sóng vuông, độ lệch chuẩn là một thước đo độ rộng kém. Khoảng cách tới điểm không đầu tiên của $\phi$ là một thước đo tốt hơn. Với bó sóng vuông, khoảng cách ấy là $\pi/b$, còn toàn bộ độ rộng của bó sóng là $2b$, nên tích của chúng là $2\pi$. Mỗi thước đo độ rộng có hằng số riêng, như $1/2$ cho độ lệch chuẩn và $2\pi$ ở đây. Quy tắc bó sóng hẹp thì có dải rộng đúng với mọi thước đo. Riêng giới hạn $\Delta x\,\Delta k \geq 1/2$ với đúng hằng số ấy thì cần đến độ lệch chuẩn.

## Thời gian và tần số

Định lí này cũng đúng theo thời gian. Một tín hiệu kéo dài $\Delta t$ có một dải tần số góc $\Delta\omega$ với $\Delta t\,\Delta\omega \geq 1/2$. Viết theo tần số $f = \omega/2\pi$, đó là $\sigma_t\sigma_f \geq 1/(4\pi)$, hệ thức của M2 (@eq:fou-uncertainty). Dennis Gabor đã phát biểu nó cho tín hiệu vào năm 1946, trong lí thuyết thông tin liên lạc của ông [@gabor1946]. Tiếng bíp của @fig:wpk-opening có đường bao Gauss với $\sigma_t = \qty{2}{ms}$. Phổ của nó có độ rộng nhỏ nhất có thể, $\sigma_f = 1/(4\pi \times \qty{2}{ms}) = \qty{39.8}{Hz}$. Phổ của hai tiếng bíp như thế, một ở $\qty{1000}{Hz}$ và một ở $\qty{1010}{Hz}$, gần như chồng khít lên nhau. Mục 7 đo điều này bằng một chiếc điện thoại.

::: check chk:wpk-widths
1. Một bó sóng Gauss có $\Delta x = \qty{2}{nm}$. $\Delta k$ bằng bao nhiêu?
2. Một bó sóng được làm hẹp đi một nửa mà vẫn giữ hình dạng. $\Delta k$ và tích $\Delta x\,\Delta k$ thay đổi thế nào?
3. Một bó sóng có thể có $\Delta x = \qty{1.0}{nm}$ và $\Delta k = \qty{0.40}{nm^{-1}}$ không?
:::

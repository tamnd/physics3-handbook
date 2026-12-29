---
title: Tán xạ
source: content/E3-optics/13-light-in-matter/07-lim-scattering.md
source_hash: "f54d7ac3"
translator: agent
reviewed_by: ""
---

Một electron dao động thì phát ra ánh sáng. Trong @der:lim-sheet, sóng của cả một lớp electron đi về phía trước và tạo nên chiết suất. Một phần ánh sáng cũng đi sang hai bên. Đó là lí do bầu trời sáng vào ban ngày, và một chùm nắng trong căn phòng bụi có thể nhìn thấy từ bên cạnh. Một electron ném sang bên bao nhiêu ánh sáng, và vì sao ánh sáng của bầu trời có màu lam?

## Một electron như một anten nhỏ

Một điện tích có gia tốc $a$ phát ra công suất $P = e^2a^2/(6\pi\varepsilon_0c^3)$, theo công thức Larmor (@eq:cri-larmor). Electron liên kết của @mod:lim-lorentz dao động, nên nó bức xạ. Công suất nó phát ra, chia cho độ rọi năng lượng của ánh sáng làm nó dao động, là một diện tích. Đó là tiết diện tán xạ $\sigma_\mathrm{s}$ của electron.

::: derivation der:lim-scatter (Tiết diện tán xạ của một electron liên kết)
Dao động ổn định của @eq:lim-steady có biên độ $|\tilde{x}| = (e/m_\mathrm{e})E_0/|\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega|$. Gia tốc có biên độ $\omega^2|\tilde{x}|$. Bình phương của một hàm côsin có giá trị trung bình $1/2$, nên công suất trung bình là
$$ \bar{P} = \frac{e^2\omega^4|\tilde{x}|^2}{12\pi\varepsilon_0c^3} = \frac{e^4E_0^2}{12\pi\varepsilon_0c^3m_\mathrm{e}^2}\,\frac{\omega^4}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} . $$
Sóng có độ rọi năng lượng $I = c\varepsilon_0E_0^2/2$. Chia $\bar{P}$ cho $I$:
$$ \sigma_\mathrm{s} = \sigma_\mathrm{T}\,\frac{\omega^4}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} , \qquad \sigma_\mathrm{T} = \frac{e^4}{6\pi\varepsilon_0^2m_\mathrm{e}^2c^4} = \frac{8\pi}{3}\,r_\mathrm{e}^2 . $$ {#eq:lim-scatter}
Ở đây $r_\mathrm{e} = e^2/(4\pi\varepsilon_0m_\mathrm{e}c^2) = \qty{2.818e-15}{m}$ là bán kính cổ điển của electron.
:::

Diện tích $\sigma_\mathrm{T} = \qty{6.65e-29}{m^2}$ là tiết diện tán xạ Thomson. @eq:lim-scatter có ba miền, như chiết suất đã có (@fig:lim-scatter).

- Ở xa phía trên cộng hưởng, $\omega \gg \omega_0$, phân số tiến tới 1 và $\sigma_\mathrm{s} = \sigma_\mathrm{T}$. Electron hành xử như thể nó tự do. Đây là trường hợp của tia X, mà mọi electron của nguyên tử đều tán xạ như nhau.
- Gần cộng hưởng, electron dao động mạnh, và $\sigma_\mathrm{s}$ có thể vượt $\sigma_\mathrm{T}$ nhiều bậc lũy thừa của mười. Một chất khí natri phát sáng màu vàng khi ánh sáng vàng của đèn natri chiếu vào nó.
- Ở xa phía dưới cộng hưởng, $\omega \ll \omega_0$, phân số tiến tới $\omega^4/\omega_0^4$. Vậy $\sigma_\mathrm{s} = \sigma_\mathrm{T}(\lambda_0/\lambda)^4$, định luật Rayleigh [@rayleigh1871].

Ánh sáng nhìn thấy nằm xa phía dưới các cộng hưởng tử ngoại của các phân tử không khí. Vì vậy không khí tán xạ theo $1/\lambda^4$, như B1 đã tìm ra (@eq:col-rayleigh). Mô hình cho lí do chỉ trong một dòng. Dao động có biên độ gần như nhau ở mọi màu, và công suất bức xạ tăng theo lũy thừa bậc bốn của tần số. Với $\lambda_0 = \qty{100}{nm}$, ánh sáng lục \qty{550}{nm} gặp $\sigma_\mathrm{s} = 1{,}17 \times 10^{-3}\,\sigma_\mathrm{T}$.

::: figure fig:lim-scatter {fig=e3-13-scatter width=1}
Tiết diện tán xạ của một electron liên kết theo @eq:lim-scatter, tính bằng đơn vị $\sigma_\mathrm{T}$, theo $\omega/\omega_0$, với $\gamma = 0{,}05\,\omega_0$. (a) Cả hai trục đều là trục logarit. Dưới cộng hưởng, đường cong đi theo $(\omega/\omega_0)^4$ (nét đứt), định luật Rayleigh. Trên cộng hưởng, đường cong nằm ngang ở $\sigma_\mathrm{T}$, định luật Thomson. Dải ánh sáng nhìn thấy với $\lambda_0 = \qty{100}{nm}$ được tô. (b) Dải nhìn thấy trên các trục tuyến tính, với $\lambda_0 = \qty{100}{nm}$, so với định luật trần $(\lambda_0/\lambda)^4$. Cộng hưởng nâng đầu lam lên nhiều hơn đầu đỏ một chút.
:::

## Từ chiết suất của không khí đến màu của bầu trời

Chiết suất của không khí và sự tán xạ của nó đến từ cùng một dao động. Mô hình gắn chúng với nhau, và điện tích cùng khối lượng của electron bị triệt tiêu.

::: derivation der:lim-air (Sự tán xạ của không khí suy từ chiết suất của nó)
Một chất khí loãng chứa $N$ phân tử trong một đơn vị thể tích. Coi mỗi phân tử là một electron gắn với lò xo, với tần số plasma của @eq:lim-chi viết theo $N$. Ở xa cộng hưởng, @eq:lim-dilute-index và @eq:lim-index cho
$$ n - 1 = \frac{Ne^2}{2\varepsilon_0m_\mathrm{e}(\omega_0^2 - \omega^2)} . $$
Giải ra $\omega_0^2 - \omega^2$ rồi thay vào @eq:lim-scatter với $\gamma = 0$. Các thừa số $e^4$ và $m_\mathrm{e}^2$ triệt tiêu:
$$ \sigma_\mathrm{s} = \frac{e^4\omega^4}{6\pi\varepsilon_0^2m_\mathrm{e}^2c^4}\,\frac{4\varepsilon_0^2m_\mathrm{e}^2(n - 1)^2}{N^2e^4} = \frac{2}{3\pi}\left(\frac{\omega}{c}\right)^4\frac{(n - 1)^2}{N^2} . $$
Với $\omega/c = 2\pi/\lambda$,
$$ \sigma_\mathrm{s} = \frac{32\pi^3}{3}\,\frac{(n - 1)^2}{N^2\lambda^4} . $$ {#eq:lim-rayleigh-air}
:::

@eq:lim-rayleigh-air đúng với mọi phân tử nhỏ, dù có nhiều electron hay một. Nó chỉ cần chiết suất đo được của chất khí. Không khí ở \qty{15}{°C} và một atmôtphe chứa $N = \qty{2.547e25}{m^{-3}}$ phân tử. Công thức của Edlén cho $n - 1 = 2{,}778 \times 10^{-4}$ ở \qty{550}{nm} [@edlen1966]. Vậy $\sigma_\mathrm{s} = \qty{4.30e-31}{m^2}$ cho mỗi phân tử, và hệ số tán xạ là $\beta = N\sigma_\mathrm{s} = \qty{1.10e-5}{m^{-1}}$. Trung bình, ánh sáng lục đi qua \qty{91}{km} không khí ở mực nước biển trước khi một phân tử làm nó đổi hướng.

Áp suất ở mặt đất là trọng lượng của không khí phía trên mỗi mét vuông, $\qty{101325}{N}$. Một phân tử không khí trung bình có khối lượng \qty{4.81e-26}{kg}, nên cột không khí chứa $2{,}15 \times 10^{29}$ phân tử. Độ dày quang học theo phương thẳng đứng là số phân tử trong cột nhân với $\sigma_\mathrm{s}$:
$$ \tau = 2.15 \times 10^{29}\ \mathrm{m^{-2}} \times \qty{4.30e-31}{m^2} = 0.092 . $$
Các phân tử không khí không tròn, và dao động của các electron của chúng không đi theo đúng hướng của trường. Bodhaine và các cộng sự đưa điều này vào bằng một thừa số khoảng 1,05 và tìm được 0,097 ở \qty{550}{nm} [@bodhaine1999]. B1 đã làm tròn giá trị này thành 0,1 (@eq:col-tau). Vậy độ sáng của bầu trời suy ra được từ chiết suất của không khí, đo trong phòng thí nghiệm.

::: example ex:lim-blue-red (Lam so với đỏ, dùng chiết suất của không khí)
Công thức của Edlén cho $n - 1 = 2{,}805 \times 10^{-4}$ ở \qty{450}{nm} và $2{,}758 \times 10^{-4}$ ở \qty{700}{nm} [@edlen1966]. Một phân tử không khí tán xạ ánh sáng lam \qty{450}{nm} mạnh hơn ánh sáng đỏ \qty{700}{nm} bao nhiêu lần?

*Ước lượng.* Định luật Rayleigh trần cho $(700/450)^4 = 5{,}86$, như trong B1 (@ex:col-blue-red). Chiết suất ở vùng lam lớn hơn một chút, nên tỉ số lớn hơn một chút.

*Lời giải.* Theo @eq:lim-rayleigh-air, với cùng $N$ cho cả hai màu,
$$ \frac{\sigma_\mathrm{s}(450)}{\sigma_\mathrm{s}(700)} = \left(\frac{700}{450}\right)^4\left(\frac{2.805}{2.758}\right)^2 = 5.855 \times 1.034 = 6.06 . $$

*Kiểm tra.* Chiết suất của không khí tăng về phía lam vì các cộng hưởng của các phân tử của nó nằm trong vùng tử ngoại (@der:lim-index-grows). Chính các cộng hưởng đó nâng sự tán xạ ánh sáng lam lên \qty{3.4}{\%} so với định luật trần. Một cộng hưởng duy nhất ở \qty{100}{nm} sẽ cho 6,22.
:::

## Vì sao thủy tinh trong suốt không phát sáng

Thủy tinh chứa số phân tử trong một mét khối nhiều gấp khoảng một nghìn lần không khí. Thế nhưng một khối thủy tinh trong suốt đặt trong một chùm sáng không phát sáng khi nhìn từ bên cạnh. Vì sao vậy?

Trong một vật hoàn toàn đồng đều, mọi thể tích nhỏ đều chứa cùng một số phân tử. Chọn một hướng ở bên cạnh chùm sáng. Khi đó mỗi thể tích nhỏ có một thể tích bạn mà sóng của nó tới trễ nửa chu kì theo hướng đó, nên hai sóng triệt tiêu nhau. Chỉ ở ngay phía trước, sóng của mọi phân tử mới tới đồng pha. Ở đó chúng tạo nên sóng bị làm chậm của @der:lim-sheet, tức chiết suất. Vậy một vật đồng đều không tán xạ. Nó chỉ khúc xạ.

Tán xạ đến từ sự thiếu đồng đều. Trong chất khí, các phân tử nằm ngẫu nhiên. Một thể tích chứa trung bình $\bar{N}$ phân tử thì có số phân tử thăng giáng khoảng $\sqrt{\bar{N}}$. Sóng từ những phần dư ngẫu nhiên này có pha ngẫu nhiên, nên công suất của chúng cộng lại. Tổng bằng tổng mà mỗi phân tử tán xạ riêng rẽ, trường hợp mà Rayleigh đã tính. Trong chất lỏng hay thủy tinh, các phân tử xếp sát nhau, và số phân tử thăng giáng ít hơn nhiều. Vì vậy những vật này tán xạ ít hơn nhiều so với một chất khí gồm cùng loại phân tử.

Thủy tinh vẫn tán xạ một ít. Khi thủy tinh đông cứng, nó giữ lại những thăng giáng nhỏ của mật độ mà chất lỏng có ở nhiệt độ đó. Chúng tán xạ theo $1/\lambda^4$, và chúng quyết định mức suy hao thấp nhất của sợi quang. Năm 1966, Kao và Hockham lập luận rằng thủy tinh có thể dẫn ánh sáng qua những tuyến dài khi các tạp chất của nó được loại bỏ [@kao1966]. Ngày nay các sợi quang tốt nhất chỉ suy hao 0,14 dB trên mỗi kilômét ở \qty{1550}{nm} [@tamura2018]. Sự tán xạ nhỏ hơn ở bước sóng dài. Trên khoảng \qty{1.6}{\mu m}, cộng hưởng hồng ngoại của silica trong @tbl:lim-resonances trở nên trội hơn và thủy tinh bắt đầu hấp thụ.

## Bầu trời xanh và Mặt Trời đỏ

Trong không khí sạch, mỗi phân tử tán xạ một ít ánh sáng Mặt Trời, và ánh sáng tán xạ đến từ mọi hướng của bầu trời. Quang phổ của nó là quang phổ của Mặt Trời nhân với $1/\lambda^4$, nên nó có màu lam. B1 đã giải thích điều này và màu đỏ của Mặt Trời lúc lặn (@sec:col-scattering). Với độ dày quang học của @der:lim-air, mô hình bây giờ có thể theo dõi các màu suốt cả ngày.

Xét một khí quyển đồng nhất có mật độ giảm theo độ cao như $\mathrm{e}^{-z/H}$. Ánh sáng Mặt Trời tới ở độ cao $h$ trên đường chân trời, dọc theo một đường đi qua $m$ khối khí quyển. Ánh sáng tán xạ một lần về phía một người quan sát nhìn thẳng lên có quang phổ
$$ L(\lambda) \propto S(\lambda)\left(1 + \sin^2h\right)\tau\,\mathrm{e}^{-\tau}\,\frac{1 - \mathrm{e}^{-(m - 1)\tau}}{(m - 1)\tau} , $$ {#eq:lim-zenith}
với $S$ là quang phổ của Mặt Trời phía trên khí quyển và $\tau(\lambda)$ là độ dày quang học. Thừa số $1 + \sin^2h$ là $1 + \cos^2\theta$ với góc $\theta = 90° - h$ giữa ánh sáng Mặt Trời và đường ngắm, tức giản đồ bức xạ của một lưỡng cực đối với ánh sáng không phân cực. Thừa số cuối cùng tính đến phần ánh sáng Mặt Trời mà lớp không khí phía trên đã lấy đi. Khi Mặt Trời ở cao, $m$ gần bằng 1 và thừa số này gần bằng 1.

@fig:lim-sky đi theo @eq:lim-zenith và $\mathrm{e}^{-\tau m}$ từ trưa đến lúc Mặt Trời lặn. Bầu trời trên đỉnh đầu có màu lam khi Mặt Trời còn cao hơn khoảng \qty{20}{°}, và màu lam nhạt hơn ở \qty{10}{°} và \qty{5}{°}. Thấp hơn nữa, nó nhạt thành màu lục lam nhạt ở \qty{2}{°} và gần như trắng lúc Mặt Trời lặn. Trong khi đó đĩa Mặt Trời chuyển sang vàng, rồi cam, rồi đỏ. Khi Mặt Trời xuống thấp, ánh sáng lam của Mặt Trời bị tán xạ ra khỏi chùm trên quãng đường dài của nó, trước khi tới lớp không khí trên đỉnh đầu. Vì vậy bầu trời trên đỉnh đầu nhạt đi, và nó cũng tối dần. Trong không khí thật, ôzôn hấp thụ một phần ánh sáng màu cam trên quãng đường dài lúc hoàng hôn, điều này giữ cho bầu trời chạng vạng trên đỉnh đầu có màu lam [@hulburt1953]. Mô hình bỏ qua ôzôn, bụi và ánh sáng bị tán xạ hai lần.

::: figure fig:lim-sky {fig=e3-13-sky width=1 interactive=lim-sky}
Màu của bầu trời trên đỉnh đầu và của đĩa Mặt Trời trong một mô hình không khí sạch. Mô hình lấy tán xạ một lần, độ dày quang học của @der:lim-air với thừa số 1,05, khối khí quyển của Kasten và Young [@kasten1989], và Mặt Trời là một vật đen ở \qty{5772}{K}. (a) Quang phổ của bầu trời trên đỉnh đầu theo @eq:lim-zenith, khi Mặt Trời ở \qty{60}{°} và \qty{5}{°} trên đường chân trời, mỗi quang phổ được chuẩn hoá về 1 ở đỉnh của nó. (b) Màu của bầu trời trên đỉnh đầu (hàng trên) và của Mặt Trời (hàng dưới) với độ cao của Mặt Trời từ \qty{90}{°} đến \qty{0}{°}. Mỗi ô vuông được chuẩn hoá sao cho kênh sáng nhất của nó như nhau, nên chỉ có màu thay đổi. Ôzôn, bụi và tán xạ nhiều lần được bỏ qua.
:::

## Mây và sữa

Một giọt nước trong mây có đường kính khoảng \qty{10}{\mu m}, bằng nhiều bước sóng. Một giọt lớn như vậy tác động lên ánh sáng như một viên bi thủy tinh nhỏ. Nó phản xạ và khúc xạ ánh sáng theo quang hình học của Chương 2, trong đó không có bước sóng. Vì vậy mây tán xạ mọi màu như nhau, và nó có màu trắng (@fig:col-drops). Các hạt khói và các giọt chất béo trong sữa có kích thước nằm giữa phân tử và giọt mây. Chúng tán xạ lam nhiều hơn đỏ, nhưng tăng chậm hơn $1/\lambda^4$. E4, Chương 11, "Tán xạ", tính sự tán xạ của các quả cầu với mọi kích thước và sự phân cực của bầu trời.

::: check chk:lim-scattering
1. Một electron liên kết có $\lambda_0 = \qty{100}{nm}$ tán xạ ánh sáng tím \qty{400}{nm} mạnh hơn ánh sáng đỏ \qty{700}{nm} bao nhiêu lần? So sánh với định luật trần.
2. Cột không khí phía trên \qty{1}{m^2} chứa $2{,}15 \times 10^{29}$ phân tử. Dùng $\sigma_\mathrm{s} = \qty{1.59e-30}{m^2}$ ở \qty{400}{nm} để tìm độ dày quang học theo phương thẳng đứng.
3. Vì sao một tinh thể hoàn hảo đứng yên không tán xạ ánh sáng sang bên, trong khi một chất khí gồm cùng loại phân tử thì có?
4. Vì sao ánh sáng của bầu trời trên đỉnh đầu có màu lam, trong khi Mặt Trời ở đường chân trời có màu đỏ?
:::

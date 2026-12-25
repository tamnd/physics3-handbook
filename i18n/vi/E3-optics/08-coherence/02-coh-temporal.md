---
title: Tính kết hợp theo thời gian
source: content/E3-optics/08-coherence/02-coh-temporal.md
source_hash: "c9b737d9"
translator: agent
reviewed_by: ""
---

LED trắng cho vân trong khoảng một micrômét đường đi, còn bút laser cho vân trong khoảng một milimét. Điều gì quyết định các độ dài này? @sec:coh-wave-trains đã tìm sự mờ dần của vân với một mô hình ánh sáng. Mục này tìm nó cho mọi loại ánh sáng, từ độ trải màu của ánh sáng. Tính chất này của ánh sáng là **tính kết hợp theo thời gian**, tức cách trường giữ nhịp với chính nó theo thời gian. Mục định nghĩa chính xác thời gian kết hợp và độ dài kết hợp. Mục cũng đo việc giữ nhịp bằng một con số, gọi là độ kết hợp.

## Độ kết hợp

Hãy gửi ánh sáng vào giao thoa kế Michelson, và cho một nhánh làm chùm trễ một khoảng thời gian $\tau$. Với nguồn có một tần số trung bình $\nu_0$, độ rọi năng lượng ở tâm luôn có dạng
$$ I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\lvert\gamma(\tau)\rvert\cos(2\pi\nu_0\tau + \alpha) . $$ {#eq:coh-partial}
Góc $\alpha$ thay đổi chậm theo $\tau$, và với ánh sáng trong mục này nó bằng 0. Số $\lvert\gamma(\tau)\rvert$ nằm giữa 0 và 1. Đó là **độ kết hợp** của ánh sáng với độ trễ $\tau$. Nó đo mức trường giữ nhịp với chính nó trong khoảng thời gian đó.

Khi $\lvert\gamma\rvert = 1$, ánh sáng hoàn toàn kết hợp, và @eq:coh-partial là tổng hai chùm của Chương 7 (@eq:ifr-two-beam). Khi $\lvert\gamma\rvert = 0$, các độ rọi năng lượng cộng lại. Ở giữa hai trường hợp, ánh sáng kết hợp một phần, và các vân yếu hơn. Độ rọi năng lượng lớn nhất và nhỏ nhất cho độ rõ
$$ \mathcal{V} = \frac{2\sqrt{I_1 I_2}}{I_1 + I_2}\,\lvert\gamma(\tau)\rvert . $$ {#eq:coh-visibility}
Giao thoa kế Michelson có bản chia chùm chia đôi công suất thì có $I_1 = I_2$, nên độ rõ của vân bằng $\lvert\gamma(\tau)\rvert$. Với mô hình có các bước nhảy ngẫu nhiên, @eq:coh-model-fringes cho $\lvert\gamma(\tau)\rvert = e^{-\lvert\tau\rvert/\tau_0}$.

## Vân của nhiều màu

Ánh sáng thật chứa một dải tần số. Gọi $s(\nu)\,\mathrm{d}\nu$ là phần công suất của ánh sáng nằm giữa $\nu$ và $\nu + \mathrm{d}\nu$, sao cho phổ $s(\nu)$ có diện tích bằng 1. Ánh sáng của hai tần số khác nhau tạo ra phách thay đổi trong chưa tới một micrô giây. Vì vậy số hạng giao thoa trung bình của chúng bằng 0. Khi đó mỗi màu tạo ra vân riêng, và độ rọi năng lượng của các màu cộng lại. Hai chùm bằng nhau có tổng độ rọi năng lượng $2I_1$ cho
$$ I(\tau) = 2I_1\int_0^\infty s(\nu)\left[1 + \cos(2\pi\nu\tau)\right]\mathrm{d}\nu . $$ {#eq:coh-many-colours}
Ở $\tau = 0$ mọi màu đều có vân sáng, nên $I = 4I_1$. Khi $\tau$ tăng, vân của các màu khác nhau lệch nhịp nhau, và tổng tiến về giá trị trung bình $2I_1$.

::: derivation der:coh-flat (Độ kết hợp của phổ phẳng)
Cho $s(\nu) = 1/\Delta\nu$ từ $\nu_0 - \Delta\nu/2$ tới $\nu_0 + \Delta\nu/2$, và bằng 0 ở ngoài. Tích phân của hàm cosin trong @eq:coh-many-colours là
$$ \frac{1}{\Delta\nu}\int_{\nu_0 - \Delta\nu/2}^{\nu_0 + \Delta\nu/2}\cos(2\pi\nu\tau)\,\mathrm{d}\nu = \frac{\sin(\pi\Delta\nu\,\tau)}{\pi\Delta\nu\,\tau}\cos(2\pi\nu_0\tau) , $$
theo quy tắc $\sin A - \sin B = 2\cos\frac{A + B}{2}\sin\frac{A - B}{2}$. So sánh với @eq:coh-partial:
$$ \lvert\gamma(\tau)\rvert = \left\lvert\frac{\sin(\pi\Delta\nu\,\tau)}{\pi\Delta\nu\,\tau}\right\rvert . $$ {#eq:coh-flat}
Các vân biến mất lần đầu ở $\tau = 1/\Delta\nu$, nơi các màu ở hai đầu dải lệch nhau đúng một vân.
:::

Cùng các bước đó dùng được cho mọi phổ hẹp. Các vân có tần số trung bình $\nu_0$, và độ trải màu định hình đường bao $\lvert\gamma(\tau)\rvert$. @fig:coh-spectrum-visibility vẽ ba phổ cùng bề rộng và đường bao của chúng. Phổ rộng hơn cho đường bao hẹp hơn, và tích của hai bề rộng gần bằng 1. Đây là quy tắc ở F4: tín hiệu ngắn chứa dải tần số rộng. @sec:coh-fourier-spectroscopy cho thấy $\gamma(\tau)$ là biến đổi Fourier của $s(\nu)$.

::: figure fig:coh-spectrum-visibility {fig=e3-08-spectrum-visibility width=1 interactive=coh-spectrum}
Ba phổ có cùng bề rộng $\Delta\nu$ ở nửa chiều cao, và độ kết hợp mà mỗi phổ cho. (a) Phổ phẳng, phổ dạng Gauss và phổ dạng Lorentz, theo tần số. (b) Đường bao $\lvert\gamma(\tau)\rvert$ của chúng theo độ trễ, tính theo đơn vị $1/\Delta\nu$. Phổ phẳng cho các điểm không và các búp phụ nhỏ, phổ dạng Gauss cho đường giảm trơn, và phổ dạng Lorentz cho hàm mũ có đuôi dài.
:::

## Thời gian kết hợp

Sự mờ dần của vân cần một con số. Định nghĩa **thời gian kết hợp** của mọi loại ánh sáng là
$$ \tau_\mathrm{c} = \int_{-\infty}^{\infty}\lvert\gamma(\tau)\rvert^{2}\,\mathrm{d}\tau , $$ {#eq:coh-tau-c}
và **độ dài kết hợp** là $\ell_\mathrm{c} = c\tau_\mathrm{c}$. Với mô hình có các bước nhảy ngẫu nhiên, tích phân của $e^{-2\lvert\tau\rvert/\tau_0}$ bằng $\tau_0$, độ dài trung bình của đoàn sóng, như @sec:coh-wave-trains đã nói. Với phổ phẳng của @eq:coh-flat, tích phân bằng đúng $1/\Delta\nu$ (@exr:coh-flat-tau). @tbl:coh-tau-c cho kết quả với ba dạng phổ.

::: table tbl:coh-tau-c
Thời gian kết hợp với ba dạng phổ, có bề rộng $\Delta\nu$ ở nửa chiều cao.

| Phổ | $\lvert\gamma(\tau)\rvert$ | $\tau_\mathrm{c}$ |
| --- | --- | --- |
| Phẳng | $\lvert\sin(\pi\Delta\nu\,\tau)/(\pi\Delta\nu\,\tau)\rvert$ | $1/\Delta\nu$ |
| Dạng Gauss | $\exp\!\left[-(\pi\Delta\nu\,\tau)^2/(4\ln 2)\right]$ | $0{,}664/\Delta\nu$ |
| Dạng Lorentz | $\exp(-\pi\Delta\nu\,\lvert\tau\rvert)$ | $0{,}318/\Delta\nu$ |
:::

Vậy $\tau_\mathrm{c}$ gần bằng $1/\Delta\nu$ với mọi phổ có một đỉnh, và dạng phổ chỉ thay đổi thừa số. Bề rộng thường được cho theo bước sóng. Từ $\nu = c/\lambda$, độ trải nhỏ $\Delta\lambda$ cho $\Delta\nu = c\,\Delta\lambda/\lambda^2$. Khi đó phổ phẳng cho đúng
$$ \ell_\mathrm{c} = \frac{c}{\Delta\nu} = \frac{\lambda^2}{\Delta\lambda} . $$ {#eq:coh-length}
Đây là quy tắc của Chương 7 (@eq:ifr-coherence-length), giờ chính xác với dải phẳng và đúng trong phạm vi thừa số 3 với các dạng khác.

::: example ex:coh-red-led (LED đỏ)
LED đỏ có đỉnh ở \qty{630}{nm}, và phổ rộng \qty{20}{nm} ở nửa chiều cao. Tìm thời gian kết hợp và độ dài kết hợp, và số vân mà giao thoa kế Michelson cho thấy.

*Ước lượng.* Tỉ số $\lambda/\Delta\lambda$ vào khoảng 30, nên ánh sáng giữ nhịp trong khoảng 30 bước sóng, cỡ \qty{20}{\micro m}.

*Lời giải.* @eq:coh-length cho $\ell_\mathrm{c} = (\qty{630}{nm})^2/\qty{20}{nm} = \qty{19.8}{\micro m}$. Thời gian kết hợp là $\tau_\mathrm{c} = \ell_\mathrm{c}/c = \qty{19.8e-6}{m}/\qty{2.998e8}{m/s} = \qty{66}{fs}$. Các vân lấp đầy hiệu đường đi từ $-\ell_\mathrm{c}$ tới $+\ell_\mathrm{c}$, khoảng $2 \times 19{,}8/0{,}63 \approx 63$ vân. Hiệu đường đi bằng hai lần độ dịch của gương, nên gương dịch khoảng \qty{20}{\micro m} qua hết các vân này.

*Kiểm tra.* Tỉ số $\ell_\mathrm{c}/\lambda = \lambda/\Delta\lambda = 31{,}5$, như phần ước lượng đã nói.
:::

## Đèn, LED, laser và Mặt Trời

@tbl:coh-sources và @fig:coh-lengths so sánh các nguồn thông dụng. Độ dài kết hợp trải từ một micrômét tới hàng trăm mét. Nguồn có vạch hẹp không phải lúc nào cũng sáng, và nguồn sáng mạnh không phải lúc nào cũng kết hợp.

::: table tbl:coh-sources
Bề rộng phổ và độ dài kết hợp của các nguồn thông dụng, đã làm tròn. Phần lớn các hàng dùng $\ell_\mathrm{c} = c/\Delta\nu$. Vạch natri có dạng Lorentz, nên hàng này dùng $\ell_\mathrm{c} = 0{,}318\,c/\Delta\nu$ từ @tbl:coh-tau-c, như ở @ex:coh-sodium-trains. Các bề rộng là giá trị điển hình, và một đèn hay laser cụ thể có thể khác vài lần.

| Nguồn | Bước sóng | Bề rộng | Độ dài kết hợp |
| --- | --- | --- | --- |
| Ánh sáng Mặt Trời, đèn sợi đốt | 400 tới \qty{700}{nm} | \qty{300}{nm} | \qty{1}{\micro m} |
| LED trắng | 450 tới \qty{700}{nm} | \qty{200}{nm} | \qty{2}{\micro m} |
| LED đỏ | \qty{630}{nm} | \qty{20}{nm} | \qty{20}{\micro m} |
| Kính lọc lục trên ánh sáng trắng | \qty{530}{nm} | \qty{10}{nm} | \qty{28}{\micro m} |
| Bút laser | \qty{650}{nm} | \qty{0.5}{nm} | \qty{0.8}{mm} |
| Đèn natri, một vạch | \qty{589}{nm} | \qty{1.6}{GHz} | \qty{6}{cm} |
| Laser heli-neon, một mode | \qty{633}{nm} | \qty{1}{MHz} | \qty{300}{m} |
:::

::: figure fig:coh-lengths {fig=e3-08-coherence-lengths width=1}
Độ dài kết hợp của @tbl:coh-sources trên thang lũy thừa của mười, từ một micrômét tới một kilômét. Mỗi bước của thang là thừa số 10. Bề rộng phổ theo tần số của mỗi nguồn được đánh dấu trên thang thứ hai ở phía trên, vì $\ell_\mathrm{c}$ gần bằng $c/\Delta\nu$.
:::

Bút laser là laser điốt, và nó thường chạy trên vài tần số cùng lúc, nên độ dài kết hợp vào khoảng một milimét. Laser heli-neon chạy trên một mode giữ nhịp qua hàng trăm mét. Ngay cả laser như vậy cũng mất nhịp qua đường đi đủ dài, nên không ánh sáng nào kết hợp ở mọi khoảng cách.

Điều này cũng trả lời câu hỏi ở @fig:coh-predict. Kính lọc lục cắt độ trải từ khoảng \qty{200}{nm} xuống \qty{10}{nm}. Độ dài kết hợp tăng lên $530^2/10 \approx \qty{28}{\micro m}$. Vậy các vân còn qua độ dịch của gương khoảng \qty{14}{\micro m} ở mỗi phía của chỗ hai đường đi bằng nhau. Kính lọc làm ánh sáng tối đi, nhưng làm các vân kéo dài hơn khoảng mười bốn lần.

## Vân ánh sáng trắng

Ánh sáng có phổ rộng cho đường bao ngắn, nên nó đánh dấu chỗ hai đường đi bằng nhau với sai lệch nhỏ hơn một micrômét. Khi hai đường đi bằng nhau, mọi màu đều có vân sáng, nên vân trung tâm màu trắng. Ở mỗi bên, các màu lệch nhịp ở những chỗ khác nhau. Vì vậy theo sau là vài vân màu rồi một vùng xám đều (@fig:coh-white-fringe). **Vân ánh sáng trắng** này cho thấy vị trí mà hai đường đi bằng nhau chính xác. Laser không tìm được vị trí này, vì các vân của nó đều trông giống nhau.

::: figure fig:coh-white-fringe {fig=e3-08-white-fringe width=1}
Vân ánh sáng trắng. (a) Vân của ba màu, lam, lục và đỏ, theo hiệu đường đi: chúng chỉ trùng nhau ở 0. (b) Tổng trên cả dải nhìn thấy, vẽ bằng màu mà mắt thấy: tâm trắng, vài vân màu, rồi màu xám.
:::

Michelson và Morley đã dùng vân ánh sáng trắng để chỉnh hai nhánh bằng nhau (@sec:ifr-michelson-morley). Các giao thoa kế đo hình dạng bề mặt tới một nanômét cũng dùng nó theo cách đó. Vân này sắc nét vì ánh sáng không kết hợp qua những đường đi dài.

::: check chk:coh-temporal
1. Ánh sáng \qty{500}{nm} có phổ phẳng rộng \qty{5}{nm}. Tìm độ dài kết hợp và độ trễ mà ở đó các vân biến mất lần đầu.
2. Hai chùm bằng nhau có $\lvert\gamma\rvert = 0{,}40$. Tìm độ rõ của vân. Độ rõ bằng bao nhiêu nếu $I_2 = I_1/4$?
3. Laser đơn mode có vạch rộng \qty{50}{kHz}. Tìm độ dài kết hợp.
4. Vì sao tâm của vân ánh sáng trắng màu trắng, và vì sao nó đánh dấu chỗ hai đường đi bằng nhau tốt hơn vân laser?
:::

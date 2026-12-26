---
title: Lời giải
source: content/E3-optics/08-coherence/solutions.md
source_hash: "26bec823"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:coh-ready
1. $I_\mathrm{max} = (\sqrt{I_1} + \sqrt{I_1/9})^2 = 1{,}78I_1$ và $I_\mathrm{min} = (\sqrt{I_1} - \sqrt{I_1/9})^2 = 0{,}444I_1$. Độ rõ của vân là $\mathcal{V} = 2 \times \tfrac13/(1 + \tfrac19) = 0{,}60$.
2. $N = 2x/\lambda = 2 \times 1000/500 = 4$ vân.
3. $\ell_\mathrm{c} \approx 600^2/30\ \mathrm{nm} = \qty{12}{\micro m}$.
4. Trung bình bằng 0, vì cosin dương và âm trên những phần bằng nhau của một vòng.
5. Khoảng $1/T$: tín hiệu kéo dài trong thời gian $T$ chứa một dải tần rộng khoảng $1/T$.
:::

::: answer chk:coh-wave-trains
1. Đoàn sóng dài $\qty{2.998e8}{m/s} \times \qty{1.0e-12}{s} = \qty{0.30}{mm}$, và chứa $\qty{0.30e-3}{m}/\qty{650e-9}{m} = 461$ bước sóng.
2. $\mathcal{V} = e^{-2} = 0{,}135$.
3. Trên mọi giá trị của pha ngẫu nhiên, cosin dương và âm trong những phần bằng nhau, dù phần cố định là bao nhiêu. Vậy trung bình bằng 0.
4. Các vân trượt đi một khoảng vân sau mỗi $1/\Delta\nu = \qty{1.0}{\micro s}$. Chúng chỉ đứng yên ở một chỗ trong một phần nhỏ của micrô giây.
:::

::: answer chk:coh-temporal
1. $\ell_\mathrm{c} = 500^2/5\ \mathrm{nm} = \qty{50}{\micro m}$. Các vân biến mất lần đầu ở $\tau = 1/\Delta\nu = \ell_\mathrm{c}/c = \qty{0.17}{ps}$, tức hiệu đường đi \qty{50}{\micro m}.
2. Với hai chùm bằng nhau, $\mathcal{V} = \lvert\gamma\rvert = 0{,}40$. Với $I_2 = I_1/4$, thừa số là $2 \times 0{,}5/1{,}25 = 0{,}80$, nên $\mathcal{V} = 0{,}32$.
3. $\ell_\mathrm{c} = c/\Delta\nu = \qty{2.998e8}{m/s}/\qty{5.0e4}{Hz} = \qty{6.0}{km}$, hoặc \qty{1.9}{km} nếu vạch có dạng Lorentz.
4. Ở chỗ hai đường đi bằng nhau, mọi màu đều có vân sáng, nên mọi màu cộng lại thành màu trắng. Xa chỗ đó, các màu lệch nhịp nhau, nên vân trắng đánh dấu một chỗ duy nhất. Các vân của laser đều trông giống nhau.
:::

::: answer chk:coh-fourier
1. $\Delta\sigma = \Delta\lambda/\lambda^2$, nên điểm không đầu tiên ở $x = 1/(2\Delta\sigma) = \lambda^2/(2\Delta\lambda) = (500\ \mathrm{nm})^2/(0{,}20\ \mathrm{nm}) = \qty{1.25}{mm}$.
2. Phổ hẹp hơn khoảng $1/\qty{5}{cm} = \qty{0.2}{cm^{-1}}$, và không có vạch thứ hai nào trong phạm vi đó.
3. $\Delta\sigma \approx 1/\qty{0.25}{cm} = \qty{4}{cm^{-1}}$.
4. Với ít mẫu hơn, cosin nhanh cho cùng các mẫu như cosin chậm hơn. Khi đó bước sóng ngắn sẽ trông như bước sóng dài hơn.
:::

## Đoàn sóng

::: answer exr:coh-trains-count
(a) \qty{3.00}{m} và $5{,}49 \times 10^{6}$ dao động. (b) \qty{0.300}{mm} và 549 dao động.
:::

::: solution exr:coh-trains-count
(a) Độ dài đoàn sóng bằng $c$ nhân thời gian tồn tại, $\qty{2.998e8}{m/s} \times \qty{10e-9}{s} = \qty{3.00}{m}$. Đoàn sóng chứa $\qty{3.00}{m}/\qty{546.1e-9}{m} = 5{,}49 \times 10^{6}$ bước sóng, mỗi bước sóng ứng với một dao động của trường.

(b) Giờ $\qty{2.998e8}{m/s} \times \qty{1.0e-12}{s} = \qty{0.300}{mm}$, chứa 549 bước sóng. Ánh sáng như vậy chỉ tạo ra vân ở chỗ các đường đi khớp nhau với sai lệch nhỏ hơn một milimét.
:::

::: answer exr:coh-mean-cos-proof
(a) và (b) 0. (c) $\langle\cos\delta\rangle = 2/\pi = 0{,}64$, và độ rõ của vân là 0,64.
:::

::: solution exr:coh-mean-cos-proof
(a) Trung bình theo pha phân bố đều là $\frac{1}{2\pi}\int_0^{2\pi}\cos(a + \phi)\,\mathrm{d}\phi = \frac{1}{2\pi}\left[\sin(a + \phi)\right]_0^{2\pi} = 0$, vì sin có cùng giá trị ở hai đầu.

(b) Giữ $\phi_2$ cố định và lấy trung bình theo $\phi_1$. Theo câu (a) với $a = -\phi_2$, trung bình này bằng 0 với mọi $\phi_2$. Vậy trung bình theo cả hai pha bằng 0.

(c) Giờ $\langle\cos\delta\rangle = \frac{1}{\pi}\int_{-\pi/2}^{\pi/2}\cos\delta\,\mathrm{d}\delta = \frac{2}{\pi} = 0{,}64$. Hai chùm bằng nhau cho $I = 2I_1(1 + \cos\delta)$. Vậy trung bình là $2I_1(1 + 0{,}64)$ ở chỗ phần cố định của $\delta$ bằng 0, và $2I_1(1 - 0{,}64)$ ở chỗ phần đó bằng $\pi$. Độ rõ của vân là 0,64. Pha chỉ lang thang trên nửa vòng làm các vân yếu đi nhưng không xóa sạch chúng.
:::

::: answer exr:coh-jump-chance
(b) $\tau = \tau_0\ln 2 = 0{,}693\tau_0$. (c) $\tau_0$.
:::

::: solution exr:coh-jump-chance
(a) Trong mỗi bước trong số $n$ bước dài $\tau/n$, xác suất có bước nhảy là $\tau/(n\tau_0)$. Các bước độc lập với nhau, nên xác suất không có bước nhảy nào trong mọi bước là $\left(1 - \frac{\tau/\tau_0}{n}\right)^n$. Khi $n$ tăng, biểu thức này tiến tới $e^{-\tau/\tau_0}$, theo giới hạn định nghĩa hàm mũ.

(b) Độ rõ của vân $e^{-\tau/\tau_0} = 0{,}50$ ở $\tau = \tau_0\ln 2 = 0{,}693\tau_0$.

(c) Xác suất để bước nhảy kế tiếp đến muộn hơn $t$ là $e^{-t/\tau_0}$. Vậy thời gian tới bước nhảy kế tiếp có mật độ xác suất $e^{-t/\tau_0}/\tau_0$, và giá trị trung bình là $\int_0^\infty t\,e^{-t/\tau_0}\,\mathrm{d}t/\tau_0 = \tau_0$.
:::

::: answer exr:coh-two-lasers
(a) $10^{7}$ lần mỗi giây, cứ \qty{0.10}{\micro s} một lần. (c) $T = \qty{25}{ns}$. Có: mỗi laser giữ pha trong khoảng \qty{0.3}{\micro s}.
:::

::: solution exr:coh-two-lasers
(a) Độ lệch pha quay một vòng trong $1/\Delta\nu = \qty{0.10}{\micro s}$, và mỗi vòng làm các vân dịch đi một khoảng vân. Vậy chúng trượt đi $10^{7}$ khoảng vân mỗi giây.

(b) Tại một điểm trên cảm biến, hai chùm cho $I = 2I_1[1 + \cos(2\pi\Delta\nu\,t + a)]$, với $a$ do vị trí quyết định. Trung bình trong thời gian $T$ là
$$ \frac{1}{T}\int_0^T\cos(2\pi\Delta\nu\,t + a)\,\mathrm{d}t = \frac{\sin(\pi\Delta\nu T)}{\pi\Delta\nu T}\cos(\pi\Delta\nu T + a) , $$
theo quy tắc cho hiệu của hai sin. Trên bề mặt cảm biến, $a$ nhận mọi giá trị. Vậy các vân ghi được có độ rõ $\lvert\sin(\pi\Delta\nu T)/(\pi\Delta\nu T)\rvert$.

(c) Hàm $\sin u/u$ giảm còn 0,90 ở $u = 0{,}787$. Vậy $T = 0{,}787/(\pi \times \qty{1.0e7}{Hz}) = \qty{25}{ns}$. Vạch dạng Lorentz rộng \qty{1}{MHz} có $\tau_\mathrm{c} = 0{,}318/\qty{1}{MHz} = \qty{0.32}{\micro s}$ (@tbl:coh-tau-c), lớn hơn mười lần $T$. Vậy các pha ổn định trong thời gian phơi sáng, và máy ảnh ghi được vân. Magyar và Mandel đã làm như vậy với hai laser hồng ngọc.
:::

::: hint exr:coh-two-lasers
Ở câu (b), cộng ánh sáng tại một điểm của cảm biến trong thời gian $T$, như ở @der:coh-flat.
:::

## Tính kết hợp theo thời gian

::: answer exr:coh-flat-tau
(a) $1/\Delta\nu$. (b) $\tau_0$. (c) $\tau_\mathrm{c} = 1/(\pi\Delta\nu) = 0{,}318/\Delta\nu$, và mô hình có $\Delta\nu = 1/(\pi\tau_0)$.
:::

::: solution exr:coh-flat-tau
(a) Với $u = \pi\Delta\nu\,\tau$ và $\mathrm{d}\tau = \mathrm{d}u/(\pi\Delta\nu)$, @eq:coh-flat cho
$$ \tau_\mathrm{c} = \frac{1}{\pi\Delta\nu}\int_{-\infty}^{\infty}\frac{\sin^2 u}{u^2}\,\mathrm{d}u = \frac{\pi}{\pi\Delta\nu} = \frac{1}{\Delta\nu} . $$

(b) $\tau_\mathrm{c} = \int_{-\infty}^{\infty}e^{-2\lvert\tau\rvert/\tau_0}\,\mathrm{d}\tau = 2 \times \frac{\tau_0}{2} = \tau_0$.

(c) Tương tự, $\tau_\mathrm{c} = 2\int_0^\infty e^{-2\pi\Delta\nu\,\tau}\,\mathrm{d}\tau = 1/(\pi\Delta\nu) = 0{,}318/\Delta\nu$. Mô hình có $\lvert\gamma\rvert = e^{-\lvert\tau\rvert/\tau_0}$, tức dạng Lorentz này với $\pi\Delta\nu = 1/\tau_0$. Vậy phổ của mô hình có dạng Lorentz với độ rộng $\Delta\nu = 1/(\pi\tau_0)$.
:::

::: answer exr:coh-led-sources
(a) \qty{7.9}{\micro m}. (b) \qty{0.16}{mm}. (c) \qty{6.0}{cm}. (d) \qty{0.0019}{nm}.
:::

::: solution exr:coh-led-sources
(a) $\ell_\mathrm{c} = 525^2/35\ \mathrm{nm} = \qty{7.9}{\micro m}$.

(b) $\ell_\mathrm{c} = 405^2/1{,}0\ \mathrm{nm} = \qty{164}{\micro m} = \qty{0.16}{mm}$.

(c) Dạng Lorentz có $\tau_\mathrm{c} = 0{,}318/\Delta\nu$ (@tbl:coh-tau-c), nên $\ell_\mathrm{c} = 0{,}318 \times \qty{2.998e8}{m/s}/\qty{1.6e9}{Hz} = \qty{6.0}{cm}$.

(d) $\Delta\lambda = \lambda^2\Delta\nu/c = (\qty{589e-9}{m})^2 \times \qty{1.6e9}{Hz}/\qty{2.998e8}{m/s} = \qty{1.9e-12}{m} = \qty{0.0019}{nm}$. Vạch này hẹp hơn LED đỏ mười nghìn lần.
:::

::: answer exr:coh-visibility-arms
(a) Cả hai chùm đều mang $RTI_0$. (b) 0,943. (c) $\mathcal{V} = 0{,}59$.
:::

::: solution exr:coh-visibility-arms
(a) Một chùm phản xạ ở bản chia chùm rồi đi qua nó, nên giữ lại phần $RT$ của công suất $I_0$. Chùm kia đi qua trước rồi mới phản xạ, nên giữ lại $TR$. Hai phần này bằng nhau với mọi $R$, và chỉ tổng $2RTI_0$ phụ thuộc vào $R$.

(b) Với $I_2 = I_1/2$, thừa số là $2\sqrt{0{,}5}/1{,}5 = 0{,}943$.

(c) LED đỏ có $\ell_\mathrm{c} = \qty{19.8}{\micro m}$. Vậy @eq:coh-flat với $\pi\Delta\nu\,\tau = \pi\Delta/\ell_\mathrm{c} = \pi \times 10/19{,}8 = 1{,}587$ cho $\lvert\gamma\rvert = \sin(1{,}587)/1{,}587 = 0{,}630$. Theo @eq:coh-visibility, $\mathcal{V} = 0{,}943 \times 0{,}630 = 0{,}59$.
:::

::: answer exr:coh-oct
(b) \qty{6.2}{\micro m}. (c) \qty{4.5}{\micro m}.
:::

::: solution exr:coh-oct
(a) Từ @tbl:coh-tau-c, $\lvert\gamma\rvert = \exp[-(\pi\Delta\nu\,\tau)^2/(4\ln 2)] = 1/2$ khi $(\pi\Delta\nu\,\tau)^2 = 4(\ln 2)^2$, tức ở $\tau = 2\ln 2/(\pi\Delta\nu)$. Hiệu đường đi là $c\tau = (2\ln 2/\pi)\,c/\Delta\nu = (2\ln 2/\pi)\,\lambda^2/\Delta\lambda$.

(b) Bề rộng là $0{,}441 \times 840^2/50\ \mathrm{nm} = 0{,}441 \times \qty{14.1}{\micro m} = \qty{6.2}{\micro m}$.

(c) Ánh sáng đi qua lớp có độ sâu $z$ hai lần, nên thêm quang lộ $2nz$. Gương dịch chuyển $d$ thêm $2d$. Vậy độ sâu $z$ trong mắt ứng với độ dịch chuyển $nz$, và độ phân giải trong mắt là $\qty{6.2}{\micro m}/1{,}38 = \qty{4.5}{\micro m}$.

(d) Laser giữ nhịp qua hàng milimét hoặc hàng mét. Nó sẽ tạo ra vân cho mọi lớp cùng lúc, và vì thế không cho biết gì về độ sâu.
:::

::: hint exr:coh-oct
Dùng hàng Gauss của @tbl:coh-tau-c, và $c/\Delta\nu = \lambda^2/\Delta\lambda$.
:::

## Phổ từ vân

::: answer exr:coh-doublet-sum
(c) Tỉ số là 1,5, với các cường độ 0,60 và 0,40.
:::

::: solution exr:coh-doublet-sum
(a) Hai vạch bằng nhau có $s(\sigma) = \tfrac12[\delta(\sigma - \sigma_1) + \delta(\sigma - \sigma_2)]$. @eq:coh-interferogram cho
$$ I = 2I_1\left[1 + \tfrac12\cos(2\pi\sigma_1 x) + \tfrac12\cos(2\pi\sigma_2 x)\right] = 2I_1\left[1 + \cos(\pi\Delta\sigma\,x)\cos(2\pi\bar\sigma x)\right] , $$
với $A = 2\pi\sigma_1x$ và $B = 2\pi\sigma_2x$, sao cho $(A + B)/2 = 2\pi\bar\sigma x$ và $(A - B)/2 = \pi\Delta\sigma\,x$.

(b) Giờ $I = 2I_1[1 + a\cos(2\pi\sigma_1 x) + b\cos(2\pi\sigma_2 x)]$. Gần mỗi giá trị $x$, hai cosin là các vân có khoảng vân gần như nhau, lệch nhịp nhau góc $2\pi\Delta\sigma\,x$. Chúng cộng lại như hai phasor có độ dài $a$ và $b$. Tổng có độ dài $a + b = 1$ khi chúng cùng nhịp, và $\lvert a - b\rvert$ khi chúng lệch nhau nửa vòng. Vậy độ rõ của vân dao động giữa 1 và $\lvert a - b\rvert$.

(c) $\lvert a - b\rvert = 0{,}20$ và $a + b = 1$ cho $a = 0{,}60$ và $b = 0{,}40$, tỉ số 1,5.
:::

::: answer exr:coh-mercury-yellow
(a) \qty{63.04}{cm^{-1}}. (b) \qty{79.3}{\micro m}, và \qty{79.3}{\micro m}. (c) 275 vân.
:::

::: solution exr:coh-mercury-yellow
(a) $\sigma_1 = 1/\qty{576.960}{nm} = \qty{17332.22}{cm^{-1}}$ và $\sigma_2 = 1/\qty{579.066}{nm} = \qty{17269.19}{cm^{-1}}$, nên $\Delta\sigma = \qty{63.04}{cm^{-1}}$.

(b) Điểm không đầu tiên ở $x = 1/(2\Delta\sigma) = \qty{7.93e-3}{cm} = \qty{79.3}{\micro m}$. Các điểm không cách nhau $1/\Delta\sigma = \qty{159}{\micro m}$ đường đi. Vậy gương dịch chuyển \qty{79.3}{\micro m} từ điểm không này sang điểm không kế tiếp.

(c) Một phách chứa $\bar\sigma/\Delta\sigma = 17300{,}7/63{,}04 = 274{,}5$, khoảng 275 vân.
:::

::: answer exr:coh-ftir-co
(a) \qty{0.26}{cm}, và gương dịch chuyển \qty{1.3}{mm}. (b) Một dải trơn, không có vạch nào. (c) $4{,}2 \times 10^{3}$ mẫu.
:::

::: solution exr:coh-ftir-co
(a) Các vạch được phân giải khi $x_\mathrm{max} \approx 1/\Delta\sigma = 1/\qty{3.8}{cm^{-1}} = \qty{0.26}{cm}$. Gương dịch chuyển một nửa quãng này, \qty{1.3}{mm}.

(b) Lần quét tới \qty{0.10}{cm} chỉ phân giải được khoảng \qty{10}{cm^{-1}}. Mỗi vạch bị nhòe ra trên hơn hai khoảng cách giữa các vạch. Vậy dãy vạch hòa thành một dải trơn.

(c) $\qty{0.26e-2}{m}/\qty{0.6328e-6}{m} = 4{,}2 \times 10^{3}$ mẫu.
:::

::: answer exr:coh-cadmium
(a) $\Delta\sigma = \qty{0.110}{cm^{-1}}$ và $\Delta\lambda = \qty{0.0046}{nm}$. (b) $\tau_\mathrm{c} = \qty{0.20}{ns}$ và $\ell_\mathrm{c} = \qty{6.0}{cm}$.
:::

::: solution exr:coh-cadmium
(a) Theo @exr:coh-oct (a), vạch dạng Gauss cho $\lvert\gamma\rvert = 1/2$ ở hiệu đường đi $(2\ln 2/\pi)/\Delta\sigma$, vì $c/\Delta\nu = 1/\Delta\sigma$. Vậy $\Delta\sigma = 0{,}441/\qty{4.0}{cm} = \qty{0.110}{cm^{-1}}$. Theo bước sóng, $\Delta\lambda = \lambda^2\Delta\sigma = (\qty{643.8e-7}{cm})^2 \times \qty{0.110}{cm^{-1}} = \qty{4.6e-10}{cm} = \qty{0.0046}{nm}$.

(b) $\Delta\nu = c\Delta\sigma = \qty{2.998e10}{cm/s} \times \qty{0.110}{cm^{-1}} = \qty{3.3}{GHz}$. Hàng Gauss của @tbl:coh-tau-c cho $\tau_\mathrm{c} = 0{,}664/\Delta\nu = \qty{0.20}{ns}$, và $\ell_\mathrm{c} = c\tau_\mathrm{c} = \qty{6.0}{cm}$.

(c) Hai vạch sẽ tạo ra phách. Khi đó độ rõ của vân sẽ giảm rồi lại tăng, với các điểm không nếu hai vạch bằng nhau (@exr:coh-doublet-sum). Giảm trơn mà không tăng lại nghĩa là chỉ có một vạch, không có vạch nào sát bên. Điều này đúng ít nhất trong tầm của lần quét.
:::

::: hint exr:coh-cadmium
Dùng lại nửa chiều cao của dạng Gauss từ @exr:coh-oct (a), với hiệu đường đi $x = c\tau$.
:::

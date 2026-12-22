---
title: Mẫu và biến đổi rời rạc
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/06-ftr-sampling.md
source_hash: "334af616"
translator: agent
reviewed_by: ""
---

Máy ghi âm giữ âm thanh dưới dạng các con số, cứ $1/44\,100$ giây một số. Làm sao một danh sách giá trị lại chứa được cả đường cong nằm giữa chúng? Phép biến đổi trả lời trong hai dòng. Lấy mẫu theo thời gian tạo ra các bản sao của phổ, và các bản sao vô hại chừng nào chúng không chồng lên nhau. M2, Chương 9 dùng mẫu như công cụ: biến đổi rời rạc, tần số Nyquist, chồng phổ, rò rỉ phổ và biến đổi Fourier nhanh. Mục này cho thấy vì sao công cụ ấy dùng được, và biến đổi rời rạc gần với biến đổi của @eq:ftr-transform tới mức nào.

## Mẫu tạo ra bản sao của phổ

Lấy các giá trị $f_n = f(nT_\mathrm{s})$ của tín hiệu theo bước $T_\mathrm{s}$, với tần số lấy mẫu $\nu_\mathrm{s} = 1/T_\mathrm{s}$ và tần số góc lấy mẫu $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$. Các mẫu có phổ $S(\omega) = \sum_n f_n\,e^{-i\omega nT_\mathrm{s}}$, tức biến đổi @eq:ftr-transform trong đó tích phân được thay bằng tổng theo các thời điểm lấy mẫu. Dịch $\omega$ đi $\omega_\mathrm{s}$ làm mỗi số hạng nhân thêm $e^{-2\pi in} = 1$, nên $S$ lặp lại với chu kì $\omega_\mathrm{s}$.

Đó là hàm tuần hoàn nào? Hãy cộng các bản sao của phổ thật, $P(\omega) = \sum_m \tilde{f}(\omega - m\omega_\mathrm{s})$. Hàm này cũng lặp lại với chu kì $\omega_\mathrm{s}$, nên có chuỗi Fourier theo $\omega$, theo các lũy thừa của $e^{-i\omega T_\mathrm{s}}$. Hệ số của chuỗi là tích phân trên một chu kì, và các bản sao ghép lại thành một tích phân trên toàn bộ $\omega$:
$$ \frac{1}{\omega_\mathrm{s}}\int_{0}^{\omega_\mathrm{s}} P(\omega)\,e^{i\omega nT_\mathrm{s}}\,\mathrm{d}\omega = \frac{1}{\omega_\mathrm{s}}\int_{-\infty}^{\infty}\tilde{f}(\omega)\,e^{i\omega nT_\mathrm{s}}\,\mathrm{d}\omega = \frac{2\pi}{\omega_\mathrm{s}}\,f(nT_\mathrm{s}) = T_\mathrm{s}f_n . $$
Bước thứ hai là biến đổi ngược @eq:ftr-inverse tại $t = nT_\mathrm{s}$. Vậy chuỗi của $P$ chính là $T_\mathrm{s}S$:
$$ T_\mathrm{s}\sum_{n} f(nT_\mathrm{s})\,e^{-i\omega nT_\mathrm{s}} = \sum_{m} \tilde{f}(\omega - m\omega_\mathrm{s}) . $$ {#eq:ftr-copies}
Các mẫu chỉ biết phổ qua tổng các bản sao cách nhau $\omega_\mathrm{s}$ (@fig:ftr-sample-copies). Điều này là ảnh gương của @sec:ftr-series-to-transform, nơi xung lặp lại theo thời gian cho các vạch theo tần số; ở đây mẫu lấy theo thời gian làm phổ lặp lại.

::: figure fig:ftr-sample-copies {fig=f4-03-sample-copies width=1}
Phổ của các mẫu lấy từ xung Gauss $e^{-t^2/2\sigma^2}$, tức vế phải của @eq:ftr-copies chia cho $\sigma\sqrt{2\pi}$, theo $\omega\sigma$. (a) Với $T_\mathrm{s} = \sigma$, các bản sao (nét mảnh) cách nhau $2\pi/\sigma$ và hầu như không chạm nhau. Tổng (màu nhấn) trùng với phổ thật (nét đứt) giữa các vạch tại $\pm\omega_\mathrm{s}/2$. (b) Với $T_\mathrm{s} = 2\sigma$, các bản sao cách nhau $\pi/\sigma$ và chồng lên nhau, nên tổng nằm cao hơn phổ thật gần $\pm\omega_\mathrm{s}/2$.
:::

## Định lí lấy mẫu

Khi nào có thể tách các bản sao ra lại? Chúng không chồng lên nhau khi phổ bằng không với $|\omega| \ge \omega_\mathrm{max}$ và tần số lấy mẫu đủ cao để $\omega_\mathrm{s} > 2\omega_\mathrm{max}$. Giữa $-\omega_\mathrm{s}/2$ và $\omega_\mathrm{s}/2$ chỉ có bản sao $m = 0$, nên ở đó $\tilde{f} = T_\mathrm{s}S$ và bên ngoài thì bằng không. Biến đổi ngược @eq:ftr-inverse lúc này cho $f$ tại mọi thời điểm:
$$ f(t) = \frac{T_\mathrm{s}}{2\pi}\sum_{n} f_n\int_{-\omega_\mathrm{s}/2}^{\omega_\mathrm{s}/2} e^{i\omega(t - nT_\mathrm{s})}\,\mathrm{d}\omega = \sum_{n} f(nT_\mathrm{s})\,\operatorname{sinc}\frac{\pi(t - nT_\mathrm{s})}{T_\mathrm{s}} . $$ {#eq:ftr-reconstruction}
Tích phân này là tích phân của hình chữ nhật trong @eq:ftr-rect, với thời gian và tần số đổi chỗ cho nhau. Mỗi mẫu mang một hàm sinc bằng $1$ tại thời điểm của chính nó và bằng $0$ tại mọi thời điểm lấy mẫu khác. Các hàm sinc cộng lại thành đường cong giữa các mẫu (@fig:ftr-reconstruct). Theo tần số $\nu$, điều kiện trở thành $\nu_\mathrm{s} > 2\nu_\mathrm{max}$: tín hiệu không có tần số nào bằng hoặc cao hơn nửa tần số lấy mẫu thì được các mẫu xác định hoàn toàn. Đó là **định lí lấy mẫu**, được Shannon phát biểu cho giới kĩ sư năm 1949 [@shannon1949].

::: figure fig:ftr-reconstruct {fig=f4-03-reconstruct width=1}
Tổng @eq:ftr-reconstruction cho tín hiệu không có tần số nào bằng hoặc cao hơn $\nu_\mathrm{s}/2$, theo $t/T_\mathrm{s}$. (a) Các mẫu (chấm) và hàm sinc mà mỗi mẫu mang theo (nét mảnh). (b) Tổng các hàm sinc (màu nhấn) đi qua mọi mẫu và bám theo tín hiệu (nét đứt) ở giữa chúng.
:::

Hàm sinc chỉ giảm theo $1/t$, nên mẫu ở xa vẫn có phần đóng góp, và máy ghi thật không bao giờ có đủ cả tổng. Thay vào đó, máy dùng bộ lọc giảm nhanh hơn, và tần số lấy mẫu cao hơn $2\nu_\mathrm{max}$ một chút cho bộ lọc chỗ để làm việc. Đĩa CD lấy mẫu ở \qty{44.1}{kHz} cho âm thanh tới khoảng \qty{20}{kHz}, để lại khoảng trống \qty{2.05}{kHz} dưới nửa tần số lấy mẫu.

## Chồng phổ là các bản sao chồng lên nhau

Khi phổ vượt quá $\omega_\mathrm{s}/2$, các bản sao chồng lên nhau và các mẫu không phân biệt được chúng. Phần phổ ở $\omega$ hiện lại tại $\omega - m\omega_\mathrm{s}$, bên trong dải. M2, Chương 9 gọi hiện tượng này là chồng phổ và đưa ra các quy tắc cho âm đơn. Các bản sao của @eq:ftr-copies còn cho biết sai số lớn tới đâu với một xung.

::: example ex:ftr-gauss-sampling (Lấy mẫu xung Gauss nhanh tới đâu)
Xung Gauss $e^{-t^2/2\sigma^2}$ có $\sigma = \qty{1.0}{ms}$. (a) Tìm tần số lấy mẫu thấp nhất để các bản sao thêm vào ít hơn $10^{-6}$ đỉnh phổ tại mọi nơi giữa $-\omega_\mathrm{s}/2$ và $\omega_\mathrm{s}/2$. (b) So sánh tổng $T_\mathrm{s}\sum_n f_n$ với diện tích $\sigma\sqrt{2\pi}$ khi $T_\mathrm{s} = 2\sigma$ và khi $T_\mathrm{s} = \sigma$.

*Ước lượng.* Phổ @eq:ftr-gaussian có bề rộng $1/\sigma$ theo $\omega$, khoảng \qty{160}{Hz} theo $\nu$. Để giảm tới $10^{-6}$ cần vài lần bề rộng, nên tần số lấy mẫu cỡ vài lần \qty{160}{Hz}, gần \qty{1}{kHz}.

*Lời giải.* (a) Chỗ xấu nhất là mép dải, $\omega = \omega_\mathrm{s}/2$. Ở đó bản sao có tâm tại $\omega_\mathrm{s}$ lớn bằng phổ thật. Theo @eq:ftr-gaussian, giá trị ấy bằng $e^{-\sigma^2\omega_\mathrm{s}^2/8}$ lần đỉnh, nên cần
$$ \frac{\sigma^2\omega_\mathrm{s}^2}{8} > \ln 10^6 = 13.8155 , \qquad \sigma\omega_\mathrm{s} > 10.5130 , \qquad T_\mathrm{s} < 0.59766\,\sigma = \qty{0.598}{ms} . $$
Tần số lấy mẫu phải trên $\nu_\mathrm{s} = \qty{1.673}{kHz}$. (b) Tại $\omega = 0$, @eq:ftr-copies có dạng $T_\mathrm{s}\sum_n f_n = \tilde{f}(0) + 2\sum_{m \ge 1}\tilde{f}(m\omega_\mathrm{s})$. Bản sao đầu tiên trội hơn cả, nên sai số tương đối của tổng gần bằng $2e^{-\sigma^2\omega_\mathrm{s}^2/2}$. Với $T_\mathrm{s} = 2\sigma$ thì $\sigma\omega_\mathrm{s} = \pi$ và sai số là $2e^{-\pi^2/2} = 0{,}0144$. Với $T_\mathrm{s} = \sigma$ thì $\sigma\omega_\mathrm{s} = 2\pi$ và sai số là $2e^{-2\pi^2} = 5{,}35 \times 10^{-9}$.

*Kiểm tra.* Cộng trực tiếp các mẫu: $2\sum_n e^{-2n^2} = 2{,}5426830$ và $\sum_n e^{-n^2/2} = 2{,}5066282880$, so với $\sqrt{2\pi} = 2{,}5066282746$. Sai số tương đối là $0{,}01438$ và $5{,}35 \times 10^{-9}$, đúng như các bản sao dự đoán. Bước lớn bằng $\sigma$ đã cho diện tích tới chín chữ số, vì các bản sao của phổ Gauss giảm quá nhanh.
:::

## Biến đổi rời rạc lấy mẫu phép biến đổi

Máy tính có $N$ mẫu, từ $f_0$ tới $f_{N-1}$, và tính biến đổi rời rạc $F_k = \sum_{n=0}^{N-1} f_n\,e^{-2\pi ikn/N}$ của M2, Chương 9. Hãy so nó với $S(\omega)$ tại các tần số $\omega_k = 2\pi k/(NT_\mathrm{s})$, nơi $e^{-i\omega_k nT_\mathrm{s}} = e^{-2\pi ikn/N}$. Nếu tín hiệu bằng không ngoài bản ghi thì hai tổng như nhau, và @eq:ftr-copies cho
$$ T_\mathrm{s}F_k = \sum_{m}\tilde{f}(\omega_k - m\omega_\mathrm{s}) \approx \tilde{f}(\omega_k) , \qquad \omega_k = \frac{2\pi k}{NT_\mathrm{s}} . $$ {#eq:ftr-dft-samples}
Biến đổi rời rạc nhân với bước chính là các mẫu của phép biến đổi. Độ dài $NT_\mathrm{s}$ của bản ghi quyết định khoảng cách $2\pi/(NT_\mathrm{s})$ giữa các mẫu này theo $\omega$, còn bước quyết định khoảng $\omega_\mathrm{s}$ trước khi các bản sao lặp lại. Các giá trị với $k > N/2$ đại diện cho tần số âm $\omega_k - \omega_\mathrm{s}$.

Dấu $\approx$ giấu hai điều kiện: các bản sao phải nhỏ, như trong @ex:ftr-gauss-sampling, và tín hiệu phải nằm gọn trong bản ghi. Tín hiệu bị cắt ở hai đầu bản ghi mang phổ của vết cắt, đó là rò rỉ phổ của M2, Chương 9. Còn một điểm nữa ở chỗ nhảy, nơi biến đổi ngược cho trung bình của hai phía. Mẫu lấy đúng tại đó chỉ nên tính một nửa (@exr:ftr-dft-decay).

::: figure fig:ftr-dft-samples {fig=f4-03-dft-samples width=1}
Biến đổi rời rạc của xung Gauss với $\sigma = \qty{1.0}{ms}$, từ $N = 32$ mẫu cách nhau \qty{0.5}{ms} trên bản ghi từ \qty{-8}{ms} tới \qty{8}{ms}. (a) Xung (nét đứt) và các mẫu (chấm). (b) Các giá trị $T_\mathrm{s}F_k$ chia cho $\sigma\sqrt{2\pi}$ (chấm), tại các tần số $k \times \qty{62.5}{Hz}$, trên biến đổi @eq:ftr-gaussian (màu nhấn), theo $\nu$ từ \qty{-1}{kHz} tới \qty{1}{kHz}. Các giá trị với $k > 16$ được vẽ tại tần số âm mà chúng đại diện.
:::

Tổng cho $F_k$ tốn $N$ phép nhân cho mỗi giá trị trong $N$ giá trị, tất cả là $N^2$. Năm 1965, Cooley và Tukey nhận ra rằng khối lượng tính giảm một nửa khi tách các mẫu thành mẫu chẵn và mẫu lẻ [@cooley1965]. Cứ tách mãi như vậy, số phép nhân giảm xuống cỡ $N\log_2 N$. Biến đổi Fourier nhanh này giúp phổ của một triệu mẫu chỉ mất một thoáng (@exr:ftr-fft-cost).

::: check chk:ftr-sampling
1. Mẫu được lấy cứ \qty{0.10}{ms} một lần. Các bản sao của phổ cách nhau bao nhiêu héc?
2. Tín hiệu không có tần số nào trên \qty{3}{kHz}. Tần số lấy mẫu thấp nhất để các mẫu xác định được nó là bao nhiêu?
3. Bản ghi 1000 mẫu được lấy ở \qty{10}{kHz}. Các tần số của biến đổi rời rạc cách nhau bao nhiêu?
4. Vì sao tổng các mẫu của hàm Gauss cho diện tích tốt đến thế, ngay cả khi bước lớn bằng $\sigma$?
:::

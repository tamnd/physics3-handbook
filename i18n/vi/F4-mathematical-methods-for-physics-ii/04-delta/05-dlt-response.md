---
title: Đáp ứng xung
source: content/F4-mathematical-methods-for-physics-ii/04-delta/05-dlt-response.md
source_hash: "432fc1f0"
translator: agent
reviewed_by: ""
---

Trong giây sau cú gõ, chiếc ly làm gì? Cú gõ đã xong trước khi ly kịp chuyển động, nên ly tự ngân. Mục này tìm tiếng ngân đó cho một mode của ly, tức đáp ứng với một cú hích. Sau đó mục này dựng đáp ứng với mọi lực từ các dãy cú hích, và cho thấy vì sao tiếng ngân chứa trọn hành vi của ly.

## Dao động tử bị hích

Mô hình hóa mỗi mode của ly bằng dao động tử tắt dần (M2, Chương 2), với khối lượng $m$, tần số góc $\omega_0$ và hệ số phẩm chất $Q$:
$$ m\ddot{x} + 2m\gamma\dot{x} + m\omega_0^2 x = F(t) , \qquad \gamma = \frac{\omega_0}{2Q} . $$ {#eq:dlt-oscillator}
Cho lực là cú hích $J\,\delta(t)$ tác dụng lên dao động tử đang đứng yên, rồi lấy tích phân phương trình trên khoảng ngắn quanh $t = 0$. Vị trí và vận tốc vẫn hữu hạn, nên hai số hạng cuối bên trái cho các tích phân co lại cùng khoảng. Số hạng đầu cho bước nhảy của $m\dot{x}$, còn vế phải cho $J$:
$$ x(0^+) = 0 , \qquad \dot{x}(0^+) = \frac{J}{m} . $$ {#eq:dlt-jump}
Cú hích không dời vật đi, nhưng làm vật bắt đầu chuyển động, đúng như xung lượng trong M1. Sau cú hích, lực bằng không, và dao động tử ngân tự do từ hai giá trị ban đầu này (@fig:dlt-kicked).

Chuyển động tự do bắt đầu tại $x = 0$ với vận tốc $J/m$ là sóng sin tắt dần. Đáp ứng với cú hích đơn vị $\delta(t)$ là **đáp ứng xung**
$$ h(t) = \Theta(t)\,\frac{e^{-\gamma t}\sin\omega_\mathrm{d}t}{m\,\omega_\mathrm{d}} , \qquad \omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} , $$ {#eq:dlt-impulse-response}
trong đó hàm bậc thang $\Theta(t)$ nói rằng trước cú hích không có gì xảy ra. Cú hích có xung lượng $J$ cho $J\,h(t)$. Đơn vị của $h$ là mét trên niutơn giây, tức độ dịch chuyển ứng với mỗi đơn vị xung lượng.

::: example ex:dlt-kick-ring (Tiếng ngân sau cú hích)
Một mode mô hình có $f_0 = \qty{880}{Hz}$, $Q = 50$ và khối lượng $m = \qty{0.10}{kg}$. Cú hích của @ex:dlt-tap, $J = \qty{0.010}{N s}$, khởi động nó từ trạng thái nghỉ. Tìm tốc độ sau cú hích và biên độ đầu tiên. Sau bao lâu thì biên độ giảm $e$ lần, và trong thời gian đó có bao nhiêu chu kì?

*Ước lượng.* Tốc độ là $J/m = \qty{0.1}{m/s}$. Khi đó vật lệch ra khoảng $v/\omega_0 = 0{,}1/5500$ mét, gần \qty{20}{\mu m}. Mode có $Q = 50$ ngân trong vài chục chu kì.

*Lời giải.* Tần số góc là $\omega_0 = 2\pi\times\qty{880}{Hz} = \qty{5529.2}{rad/s}$, và $\gamma = \omega_0/2Q = \qty{55.292}{s^{-1}}$. Vì $\omega_\mathrm{d} = \omega_0\sqrt{1 - 1/4Q^2}$, tiếng ngân chậm hơn $\omega_0$ một phần $20\,000$, ở \qty{879.956}{Hz}. Theo @eq:dlt-jump, tốc độ sau cú hích là $J/m = \qty{0.100}{m/s}$. Biên độ đầu tiên là $J/m\omega_\mathrm{d} = \qty{18.087}{\mu m}$. Biên độ giảm $e$ lần sau $1/\gamma = 2Q/\omega_0 = \qty{18.086}{ms}$, chứa $f_0/\gamma = Q/\pi = 15{,}9$ chu kì. Biên độ giảm còn $1\,\%$ sau $(\ln 100)/\gamma = \qty{83.29}{ms}$.

*Kiểm tra.* Đơn vị của $J/m\omega_\mathrm{d}$ là \unit{N s} chia cho \unit{kg/s}, tức mét. Chiếc ly ở phần mở đầu ngân trong \qty{0.40}{s}, lâu gấp 22 lần, nên mode của nó có $Q = \omega_0\times\qty{0.40}{s}/2 = 1106$.
:::

::: figure fig:dlt-kicked {fig=f4-04-kicked width=1}
Dao động tử bị hích của @ex:dlt-kick-ring. (a) Vận tốc trong \qty{0.6}{ms} đầu, với các cú đẩy nửa hình sin có xung lượng \qty{0.010}{N s} kéo dài \qty{0.30}{ms} (nét đứt) và \qty{0.10}{ms} (chấm). Cú hích (màu nhấn) làm vận tốc nhảy ngay lên \qty{0.100}{m/s}. (b) Tiếng ngân $J\,h(t)$ tính bằng micrômét trong \qty{50}{ms}, với biên độ đầu \qty{18.087}{\mu m} và đường bao $\pm\qty{18.087}{\mu m}\,e^{-\gamma t}$ (nét đứt).
:::

Cú hích là mô hình của cú đẩy ngắn so với chu kì. Với cú gõ bằng đầu chì của @ex:dlt-click, hai tiếng ngân khác nhau chưa tới $1\,\%$ (@exr:dlt-half-sine-ring).

## Mọi lực là dãy cú hích

Vì sao chỉ một tiếng ngân đã kể hết câu chuyện? Quy tắc chọn lọc viết mọi lực thành tổng các cú hích:
$$ F(t) = \int_{-\infty}^{\infty} F(t')\,\delta(t - t')\,\mathrm{d}t' . $$
Lát lực giữa $t'$ và $t' + \mathrm{d}t'$ là cú hích có xung lượng $F(t')\,\mathrm{d}t'$ tại thời điểm $t'$. Dao động tử là tuyến tính nên các đáp ứng cộng lại, và mỗi cú hích khởi tiếng ngân riêng $h(t - t')$. Tổng các tiếng ngân là
$$ x(t) = \int_{-\infty}^{\infty} h(t - t')\,F(t')\,\mathrm{d}t' = \int_{-\infty}^{t} h(t - t')\,F(t')\,\mathrm{d}t' , $$ {#eq:dlt-convolution}
tức tích chập $h * F$ của Chương 3. Đây là **đáp ứng bằng tích chập**: khi đã biết đáp ứng xung, ta có đáp ứng với mọi lực. Cận trên $t$ đến từ hàm bậc thang trong $h$. Cú hích sau thời điểm $t$ chưa tác dụng, nên đáp ứng chỉ phụ thuộc quá khứ, không phụ thuộc gì về sau.

@fig:dlt-kicks cộng ba cú hích bằng nhau. Cú thứ hai đến sau cú đầu đúng một chu kì, cùng nhịp với tiếng ngân, và dao động lớn lên gấp $1{,}73$ lần. Cú thứ ba đến sau đó một chu kì rưỡi, ngược chiều chuyển động, và chỉ để lại $0{,}082$ của một tiếng ngân. Lực liên tục là dãy dày đặc những cú hích như thế, và @eq:dlt-convolution là tổng của chúng.

::: figure fig:dlt-kicks {fig=f4-04-kicks width=1 interactive=kicks}
Các cú hích cộng lại. Dao động tử có $Q = 10$ nhận ba cú hích bằng nhau, tại $t = 0$, $T_0$ và $2{,}5\,T_0$, với $T_0 = 2\pi/\omega_0$. (a) Các cú hích (mũi tên) và tiếng ngân mà mỗi cú khởi ra, tính theo đơn vị $J/m\omega_\mathrm{d}$, cùng màu với cú hích. (b) Tổng các tiếng ngân. Tổng đạt $0{,}926$ trước cú thứ hai và $1{,}601$ sau đó, còn cú thứ ba để lại tiếng ngân có biên độ $0{,}082$ ngay lúc ấy. Trong hình động, thanh trượt đặt thời điểm của cú thứ hai và cú thứ ba, và tổng thay đổi theo.
:::

::: example ex:dlt-square-push (Lực đẩy đều trong thời gian định trước)
Mode mô hình của @ex:dlt-kick-ring chịu lực đều $F_0 = \qty{1.0}{N}$ từ $t = 0$ đến $t = T$, sau đó không còn lực. Tiếng ngân sau cú đẩy lớn bao nhiêu, khi $T$ bằng nửa chu kì và khi $T$ bằng trọn một chu kì?

*Ước lượng.* Lực đều dời tâm dao động tới $F_0/k$, với $k = m\omega_0^2$. Xuất phát từ trạng thái nghỉ tại $0$, vật dao động quanh tâm đó giữa $0$ và $2F_0/k$. Sau nửa chu kì, vật ở $2F_0/k$ và đứng yên, nên khi lực thôi tác dụng, vật dao động quanh $0$ với biên độ $2F_0/k$. Sau trọn một chu kì, vật trở về $0$ và đứng yên, và gần như không còn tiếng ngân.

*Lời giải.* Theo @eq:dlt-convolution, cú đẩy cho $x(t) = F_0[s(t) - s(t - T)]$, trong đó $s$ là tích phân tích lũy của $h$, tức đáp ứng với bậc thang lực đơn vị:
$$ s(t) = \frac{1}{m\omega_0^2}\left[1 - e^{-\gamma t}\left(\cos\omega_\mathrm{d}t + \frac{\gamma}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\right)\right] \qquad (t > 0) . $$
Sau cú đẩy, hai sóng tắt dần hợp thành một tiếng ngân. Biên độ của tiếng ngân ở cuối cú đẩy là $(F_0/k)\sqrt{1 + \gamma^2/\omega_\mathrm{d}^2}\,\lvert e^{(-\gamma + i\omega_\mathrm{d})T} - 1\rvert$. Với $F_0/k = \qty{0.32710}{\mu m}$ và nửa chu kì $T = \pi/\omega_\mathrm{d}$, biên độ này bằng $(1 + e^{-\gamma T})\,F_0/k$ tới năm chữ số, tức $1{,}969\,F_0/k = \qty{0.6441}{\mu m}$. Với trọn một chu kì, nó bằng $(1 - e^{-\gamma T})\,F_0/k = 0{,}0609\,F_0/k = \qty{0.01992}{\mu m}$, nhỏ hơn 32 lần.

*Kiểm tra.* Ước lượng cho $2F_0/k$ và $0$, còn sự tắt dần tạo ra các chênh lệch nhỏ. Phép biến đổi cũng cho kết quả khớp. Khi tắt dần yếu, tiếng ngân sau cú đẩy có biên độ khoảng $\lvert\tilde{F}(\omega_0)\rvert/m\omega_0$. Xung chữ nhật có $\lvert\tilde{F}(\omega_0)\rvert = 2F_0\lvert\sin(\omega_0 T/2)\rvert/\omega_0$, bằng $2F_0/\omega_0$ với nửa chu kì và bằng $0$ với trọn chu kì (@fig:dlt-square-push).
:::

::: figure fig:dlt-square-push {fig=f4-04-square-push width=1}
Đáp ứng với lực đẩy đều \qty{1.0}{N} lên mode của @ex:dlt-kick-ring, tính bằng micrômét theo thời gian tính bằng mili giây. (a) Cú đẩy kéo dài nửa chu kì, \qty{0.568}{ms} (vùng tô): vật lệch ra tới \qty{0.644}{\mu m} và tiếp tục ngân với biên độ đó. (b) Cú đẩy kéo dài trọn một chu kì, \qty{1.136}{ms}: vật trở về đứng yên, và tiếng ngân còn lại là \qty{0.020}{\mu m}. Đường nét đứt là tâm $F_0/k = \qty{0.327}{\mu m}$ trong lúc lực tác dụng.
:::

## Tiếng ngân và phổ

Điều gì quyết định cú gõ làm vang lên những nốt nào? Quy tắc tích chập @eq:ftr-convolution-rule biến @eq:dlt-convolution thành tích các biến đổi:
$$ \tilde{x}(\omega) = \tilde{h}(\omega)\,\tilde{F}(\omega) , \qquad \tilde{h}(\omega) = \frac{1}{m\,(\omega_0^2 - \omega^2 + 2i\gamma\omega)} . $$ {#eq:dlt-transfer}
Thừa số $\tilde{h}$, biến đổi của đáp ứng xung, là hàm truyền của dao động tử. Nó đạt đỉnh gần $\omega_0$ với độ cao $Q/m\omega_0^2$, và bình phương của $\tilde{h}$ giảm còn một nửa trong khoảng $\pm\gamma$ quanh đỉnh. Với mode của @ex:dlt-kick-ring, đỉnh cao \qty{16.35}{\mu m/N} và rộng \qty{17.6}{Hz}.

Cú hích có phổ phẳng $J$, nên tiếng ngân sau cú hích có phổ $J\,\tilde{h}$, chính là đường cộng hưởng của mode. Ly có nhiều mode, và tiếng ngân sau tiếng tách chứa một đỉnh cho mỗi mode, ở tần số riêng và với độ rộng riêng. Cú gõ không chọn các tần số ấy; nó chỉ đặt trọng số cho chúng, qua $\tilde{F}$ ở mỗi tần số và qua chỗ gõ. Cú gõ bằng đầu tẩy, dài \qty{1.0}{ms}, cho $0{,}443$ của $J$ ở \qty{880}{Hz} nhưng chỉ $0{,}0275$ ở \qty{2311}{Hz}. Đầu chì cho $0{,}993$ và $0{,}951$. Vì thế cú gõ mềm để mode cao gần như im lặng, và ly nghe đục. Bài thực hành của @sec:dlt-tap-lab đọc các tần số và thời gian tắt dần của một chiếc ly thật từ tiếng ngân.

::: check chk:dlt-response
1. Dao động tử \qty{0.20}{kg} đang đứng yên nhận cú hích \qty{0.050}{N s}. Ngay sau cú hích, vị trí và vận tốc của nó là bao nhiêu?
2. Vì sao cận trên của @eq:dlt-convolution là thời điểm $t$ chứ không phải $+\infty$?
3. Hai cú hích bằng nhau đến một mode tắt dần yếu, cách nhau nửa chu kì. Tiếng ngân còn lại thế nào?
:::

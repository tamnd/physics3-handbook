---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/04-delta/08-dlt-misconceptions.md
source_hash: "d55af370"
translator: agent
reviewed_by: ""
---

Vì sao hàm delta và cú hích hay gây nhầm lẫn? Hàm delta trông giống một hàm số, còn cú hích trông như mọi cú đẩy khác. Từ đó nảy ra sáu ý sai phổ biến, và mỗi ý dưới đây đi kèm mục hoặc bài thực hành trả lời nó.

::: misconception mis:dlt-infinite-function (Hàm delta là hàm vô hạn tại $0$ và bằng không ở mọi chỗ khác)
Hàm bằng không ở mọi chỗ trừ một điểm có tích phân bằng $0$, dù tại điểm ấy nó nhận giá trị nào, nên không thể chọn lọc (@sec:dlt-distributions). Hàm delta là giới hạn của các xung hẹp có diện tích $1$, và chỉ tích phân của chúng với các hàm trơn mới có giới hạn (@sec:dlt-impulse). Xét như hàm suy rộng, hàm delta là quy tắc $\langle\delta, \varphi\rangle = \varphi(0)$, hoàn toàn không có giá trị tại từng điểm.
:::

::: misconception mis:dlt-scale-free (Vì $\delta$ bằng không ở ngoài $0$ nên $\delta(2x) = \delta(x)$)
Xung $\delta_\varepsilon(2x)$ cao bằng $\delta_\varepsilon(x)$ nhưng hẹp bằng nửa, nên diện tích chỉ bằng $1/2$. Theo @eq:dlt-scale của @sec:dlt-rules, $\delta(2x) = \tfrac{1}{2}\delta(x)$. Thừa số này mang cả đơn vị: cú hích viết với thời gian tính bằng mili giây cần $\delta(t) = \delta(\tau)/\qty{1}{ms}$.
:::

::: misconception mis:dlt-point-no-density (Điện tích điểm không có mật độ, nên các phương trình cho mật độ không áp dụng được)
Điện tích điểm $q$ tại $\mathbf{r}_0$ có mật độ $q\,\delta^3(\mathbf{r} - \mathbf{r}_0)$, giới hạn của các quả cầu nhỏ mang điện tích $q$ (@sec:dlt-point-sources). Nhờ đó phương trình Poisson và tích phân cho thế đều đúng với điểm, dây, mặt và đám mây điện tích. Từ tích phân ấy, vòng của @ex:dlt-ring cho \qty{179.75}{V} tại tâm.
:::

::: misconception mis:dlt-kick-shape (Tiếng ngân sau cú hích phụ thuộc vào hình dạng cú hích)
Cú đẩy ngắn hơn nhiều so với chu kì chỉ đổi vận tốc, một lượng $J/m$ (@eq:dlt-jump), và tiếng ngân sau đó là $J\,h(t)$ (@sec:dlt-response). Tại \qty{880}{Hz}, các cú gõ nửa hình sin dài \qty{0.10}{ms} và \qty{0.30}{ms} cho $0{,}993$ và $0{,}936$ tiếng ngân của cú hích cùng xung lượng. Hình dạng chỉ bắt đầu quan trọng khi cú đẩy kéo dài cỡ một phần đáng kể của chu kì (@exr:dlt-half-sine-ring).
:::

::: misconception mis:dlt-tap-equal-weights (Cú gõ cho mọi tần số cùng trọng số, nên tiếng ngân chứa mọi tần số như nhau)
Phổ của cú gõ chỉ phẳng tới các tần số cỡ nghịch đảo độ dài cú gõ (@sec:dlt-fourier). Chiếc ly đáp lại bằng tích $\tilde{h}\tilde{F}$ của @eq:dlt-transfer, chỉ có đỉnh tại các mode của ly. Cú gõ bằng đầu tẩy dài \qty{1}{ms} chỉ cho mode tại \qty{2311}{Hz} $0{,}0275$ của xung lượng. Bài thực hành của @sec:dlt-tap-lab thấy mode ấy gần như im lặng sau cú gõ này.
:::

::: misconception mis:dlt-step-no-derivative (Hàm bậc thang không có đạo hàm, nên không thể lấy đạo hàm các phương trình có bước nhảy)
Theo nghĩa thông thường, hàm bậc thang không có độ dốc tại bước nhảy, nhưng xét như hàm suy rộng thì $\Theta' = \delta$ đúng chính xác (@sec:dlt-distributions). Vận tốc nhảy một lượng $J/m$ có gia tốc $(J/m)\,\delta(t)$, và định luật Newton vẫn đúng qua cú hích (@sec:dlt-rules). Mọi hàm suy rộng đều có đạo hàm mọi cấp, và đạo hàm của hàm delta là mật độ của lưỡng cực.
:::

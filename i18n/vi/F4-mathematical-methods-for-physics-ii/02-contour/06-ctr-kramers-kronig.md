---
title: Tán sắc và hấp thụ
source: content/F4-mathematical-methods-for-physics-ii/02-contour/06-ctr-kramers-kronig.md
source_hash: "b38f59ab"
translator: agent
reviewed_by: ""
---

Đáp ứng của một môi trường quyết định cách một sóng ánh sáng truyền trong nó. Phần thực của đáp ứng đặt tốc độ của sóng, và phần ảo đặt mức độ nhanh mà sóng bị hấp thụ. Tính nhân quả gắn hai phần với nhau: cả hai là các giá trị trên trục thực của một hàm giải tích trong nửa mặt phẳng dưới, và khi đó một tích phân quanh một đường đi kín cho mỗi phần từ phần kia. Mục này suy ra hai tích phân đó, các hệ thức Kramers-Kronig, và đọc từ chúng lí do một vật liệu làm lệch ánh sáng phải hấp thụ nó ở đâu đó.

## Sự hấp thụ và chiết suất

Một lực $F = \operatorname{Re}(\tilde F e^{i\omega t})$ tác dụng lên dao động tử của @sec:ctr-response làm nó chuyển động với vận tốc $\operatorname{Re}(i\omega\chi\tilde F e^{i\omega t})$. Trong một chu kì, tích của một lực và một vận tốc, cả hai viết dưới dạng phần thực, có giá trị trung bình $\tfrac{1}{2}\operatorname{Re}\bigl(\tilde F^*\,i\omega\chi\tilde F\bigr)$, nên công suất trung bình truyền cho dao động tử là
$$ \bar P = \frac{\omega}{2}\,|\tilde F|^2\operatorname{Re}(i\chi) = \frac{\omega}{2}\,\chi''(\omega)\,|\tilde F|^2 . $$ {#eq:ctr-absorbed-power}
Một hệ chỉ nhận năng lượng từ lực kích thích có $\chi''(\omega) \ge 0$ với $\omega > 0$. Vì $G$ là thực, @eq:ctr-chi-from-g cho $\chi(-\omega) = \chi(\omega)^*$: phần thực $\chi'$ là một hàm chẵn của $\omega$ và $\chi''$ là một hàm lẻ.

Trong một môi trường, điện trường $E$ của một sóng $e^{i\omega t}$ tạo ra sự phân cực $\varepsilon_0\chi E$, với một đáp ứng $\chi$ có cùng dạng, @eq:ctr-opening-response. Sóng biến thiên như $e^{i(\omega t - kz)}$ với $k = (\omega/c)\sqrt{1 + \chi}$. Viết
$$ \sqrt{1 + \chi(\omega)} = n(\omega) - i\kappa(\omega) . $$ {#eq:ctr-index}
Sóng trở thành $e^{i\omega(t - nz/c)}\,e^{-\kappa\omega z/c}$: nó truyền với tốc độ $c/n$, nên $n$ là chiết suất, và biên độ của nó giảm theo thừa số $e$ trên khoảng cách $c/(\kappa\omega) = \lambda/(2\pi\kappa)$, trong đó $\lambda$ là bước sóng trong chân không. Hệ số tắt $\kappa$ dương ở nơi $\chi'' > 0$. Hình (b) của @fig:ctr-opening cho thấy $n$ và $\kappa$ của một môi trường mẫu.

## Các hệ thức Kramers-Kronig

Cố định một $\omega$ thực và lấy tích phân $\chi(\omega')/(\omega' - \omega)$ quanh đường đi của @fig:ctr-kk-path. Đường đi chạy dọc trục thực từ $-R$ tới $R$, vòng qua điểm $\omega$ trên một nửa đường tròn nhỏ bán kính $\varepsilon$ ở bên dưới nó, và quay về trên một nửa đường tròn lớn qua nửa mặt phẳng dưới. Bên trong đường đi, hàm dưới dấu tích phân giải tích, vì $\chi$ giải tích trong nửa mặt phẳng dưới và điểm $\omega' = \omega$ nằm phía trên nửa đường tròn nhỏ, ở bên ngoài. Vậy tích phân quanh đường đi bằng không. Trên nửa đường tròn lớn, hàm dưới dấu tích phân giảm nhanh hơn $1/R$, và phần của nó tiến về không. Trên nửa đường tròn nhỏ, $\omega' = \omega + \varepsilon e^{i\theta}$ với $\theta$ từ $\pi$ tới $2\pi$, hàm dưới dấu tích phân gần bằng $\chi(\omega)/(\varepsilon e^{i\theta})$ và $\mathrm{d}\omega' = i\varepsilon e^{i\theta}\,\mathrm{d}\theta$, nên phần của nó là $i\pi\chi(\omega)$, một nửa của một vòng trọn quanh một cực điểm đơn. Phần còn lại của trục thực, khi $\varepsilon$ tiến về không, là *giá trị chính*
$$ \mathrm{P}\!\int_{-\infty}^{\infty} f(\omega')\,\mathrm{d}\omega' = \lim_{\varepsilon \to 0}\Bigl(\int_{-\infty}^{\omega - \varepsilon} + \int_{\omega + \varepsilon}^{\infty}\Bigr) f(\omega')\,\mathrm{d}\omega' , $$
trong đó các giá trị dương và âm lớn của hàm dưới dấu tích phân ở hai phía của $\omega$ triệt tiêu nhau. Vậy $\mathrm{P}\!\int\chi(\omega')/(\omega' - \omega)\,\mathrm{d}\omega' + i\pi\chi(\omega) = 0$, hay
$$ \chi(\omega) = \frac{i}{\pi}\,\mathrm{P}\!\int_{-\infty}^{\infty}\frac{\chi(\omega')}{\omega' - \omega}\,\mathrm{d}\omega' . $$ {#eq:ctr-hilbert}
Các giá trị của $\chi$ trên trục thực tự xác định chính chúng. Với $\chi = \chi' - i\chi''$, phần thực và phần ảo của @eq:ctr-hilbert là các **hệ thức Kramers-Kronig**
$$ \chi'(\omega) = \frac{1}{\pi}\,\mathrm{P}\!\int_{-\infty}^{\infty}\frac{\chi''(\omega')}{\omega' - \omega}\,\mathrm{d}\omega' , \qquad \chi''(\omega) = -\frac{1}{\pi}\,\mathrm{P}\!\int_{-\infty}^{\infty}\frac{\chi'(\omega')}{\omega' - \omega}\,\mathrm{d}\omega' . $$ {#eq:ctr-kk}
Sự hấp thụ ở mọi tần số cho phần thực ở mỗi tần số, và ngược lại. Theo ngôn ngữ của math3:N8, $\chi'$ và $\chi''$ là biến đổi Hilbert của nhau. Vì $\chi''$ lẻ, phần của tích phân thứ nhất từ $-\infty$ tới $0$ bằng $\int_0^\infty\chi''(\omega')/(\omega' + \omega)\,\mathrm{d}\omega'$, và hai phần cộng lại thành một tích phân chỉ trên các tần số đo được:
$$ \chi'(\omega) = \frac{2}{\pi}\,\mathrm{P}\!\int_0^{\infty}\frac{\omega'\chi''(\omega')}{\omega'^2 - \omega^2}\,\mathrm{d}\omega' . $$ {#eq:ctr-kk-even}

::: figure fig:ctr-kk-path {fig=f4-02-kk-path width=0.8}
Đường đi của các hệ thức Kramers-Kronig trong mặt phẳng của một $\omega'$ phức: trục thực từ $-R$ tới $R$, một nửa đường tròn nhỏ bán kính $\varepsilon$ bên dưới điểm $\omega$ (chấm rỗng), và một nửa đường tròn lớn quay về qua nửa mặt phẳng dưới (màu nhấn, theo chiều kim đồng hồ). Các cực điểm của $\chi$ (các chấm) nằm phía trên trục, bên ngoài đường đi.
:::

## Chiết suất từ sự hấp thụ

Lập luận chỉ dùng hai sự kiện về $\chi$: nó giải tích trong nửa mặt phẳng dưới, và nó tiến về không khi $|\omega|$ tăng. Với một môi trường chỉ hấp thụ, $1 + \chi$ không có không điểm nào trong nửa mặt phẳng dưới [@landau1984], nên $n - 1 - i\kappa = \sqrt{1 + \chi} - 1$ cũng có cả hai tính chất, và cùng các bước đó cho
$$ n(\omega) - 1 = \frac{2}{\pi}\,\mathrm{P}\!\int_0^{\infty}\frac{\omega'\kappa(\omega')}{\omega'^2 - \omega^2}\,\mathrm{d}\omega' . $$ {#eq:ctr-kk-index}
Hãy đọc trọng số $1/(\omega'^2 - \omega^2)$. Sự hấp thụ ở các tần số cao hơn $\omega$ làm tăng chiết suất tại $\omega$, và sự hấp thụ ở các tần số thấp hơn làm giảm nó. Thủy tinh hấp thụ mạnh trong vùng tử ngoại, phía trên vùng khả kiến, nên chiết suất của nó lớn hơn 1 và tăng dần về phía màu lam, như lăng kính của @fig:ctr-opening cho thấy. Phía trên vạch của môi trường mẫu, chiết suất giảm xuống dưới 1. Và nếu $\kappa$ bằng không ở mọi tần số thì $n$ sẽ bằng 1 ở mọi tần số: một vật liệu làm lệch ánh sáng phải hấp thụ nó ở đâu đó (@fig:ctr-kk-lorentz).

::: figure fig:ctr-kk-lorentz {fig=f4-02-kk-lorentz width=1 interactive=kramers-kronig}
(a) Vạch của môi trường mẫu của @fig:ctr-opening, với $\omega_\mathrm{p} = 0{,}6\,\omega_0$ và $\gamma = 0{,}05\,\omega_0$: $\chi''$ (màu nhấn) và $\chi'$ (màu mực) theo $\omega/\omega_0$, và các giá trị của $\chi'$ tính chỉ từ $\chi''$, bằng @eq:ctr-kk-even (các chấm). (b) Chiết suất $n$ của nó (màu mực) và ước lượng vạch hẹp của @ex:ctr-model-index (nét đứt) theo $\omega/\omega_0$; các chấm đánh dấu $\omega = 0{,}5\,\omega_0$ và $2\,\omega_0$. Trong hình động, các thanh trượt đặt tâm, độ rộng và cường độ của dải hấp thụ, và chiết suất mà tính nhân quả đòi hỏi thay đổi theo.
:::

## Một vạch hẹp và quy tắc tổng

Cho $\chi''$ chỉ lớn trong một dải hẹp quanh $\omega_0$. Với $\omega$ ở cách xa dải, $\omega'^2 - \omega^2$ gần bằng $\omega_0^2 - \omega^2$ trên khắp dải, và @eq:ctr-kk-even trở thành
$$ \chi'(\omega) \approx \frac{2}{\pi}\,\frac{S}{\omega_0^2 - \omega^2} , \qquad S = \int_0^{\infty}\omega'\chi''(\omega')\,\mathrm{d}\omega' . $$ {#eq:ctr-narrow-line}
Dưới vạch $\chi'$ dương, trên vạch $\chi'$ âm, và vạch chỉ tác động qua cường độ $S$ của nó. Với $\omega$ ở xa phía trên mọi vạch, @eq:ctr-kk-even cho $\chi' \approx -(2/\pi\omega^2)\int_0^\infty\omega'\chi''\,\mathrm{d}\omega'$. Ở đó mỗi điện tích chuyển động như một điện tích tự do, có đáp ứng là giới hạn $-\omega_\mathrm{p}^2/\omega^2$ của @eq:ctr-opening-response. Hai giới hạn chỉ khớp nhau nếu
$$ \int_0^{\infty}\omega'\chi''(\omega')\,\mathrm{d}\omega' = \frac{\pi}{2}\,\omega_\mathrm{p}^2 . $$ {#eq:ctr-sum-rule}
Đây là *quy tắc tổng*: diện tích có trọng số tần số dưới đường hấp thụ do $\omega_\mathrm{p}$ quyết định, đại lượng đo số điện tích nhiều hay ít, chứ không do sự tắt dần. Một $\gamma$ lớn hơn làm vạch thấp hơn và rộng hơn với cùng diện tích có trọng số (@fig:ctr-sum-rule). @exr:ctr-sum-rule-residues suy ra nó cho dao động tử bằng thặng dư. Vì $n - 1 \approx \chi/2$ khi $\chi$ nhỏ, hệ số tắt tuân theo $\int_0^\infty\omega'\kappa\,\mathrm{d}\omega' = (\pi/4)\,\omega_\mathrm{p}^2$; bài thực hành của @sec:ctr-water-lab dùng nó để đếm số electron của nước mà bảng $\kappa$ của nó chứa.

::: figure fig:ctr-sum-rule {fig=f4-02-sum-rule width=1}
Các vạch có cùng cường độ, $\omega_\mathrm{p} = 0{,}6\,\omega_0$, với $\gamma = 0{,}02\,\omega_0$ (nét liền), $0{,}05\,\omega_0$ (nét đứt) và $0{,}15\,\omega_0$ (nét chấm). (a) $\chi''$ theo $\omega/\omega_0$; các đỉnh, $9{,}0$, $3{,}6$ và $1{,}2$, bị cắt tại 4. (b) Diện tích có trọng số tới $\omega$, $\int_0^\omega\omega'\chi''\,\mathrm{d}\omega'$, tính theo tỉ lệ của $(\pi/2)\,\omega_\mathrm{p}^2$; cả ba đều đạt 1, các vạch rộng hơn thì chậm hơn.
:::

::: example ex:ctr-model-index (Chiết suất dưới và trên một vạch)
Môi trường mẫu của @fig:ctr-opening có một vạch hấp thụ tại $\omega_0$, hẹp so với $\omega_0$, và $\omega_\mathrm{p} = 0{,}6\,\omega_0$. Dùng hệ thức Kramers-Kronig và quy tắc tổng để tìm chiết suất của nó tại $\omega = 0{,}5\,\omega_0$ và tại $2\,\omega_0$, và so sánh với mô hình đầy đủ, $\gamma = 0{,}05\,\omega_0$.

*Ước lượng.* Tại $0{,}5\,\omega_0$ vạch nằm trên tần số này và làm tăng chiết suất; $\chi$ hẳn có bậc độ lớn $\omega_\mathrm{p}^2/\omega_0^2 = 0{,}36$, nên $n$ gần $\sqrt{1{,}36} = 1{,}17$. Tại $2\,\omega_0$ vạch nằm dưới và làm giảm chiết suất, xuống hơi dưới 1.

*Lời giải.* Theo @eq:ctr-sum-rule, $S = (\pi/2)\,\omega_\mathrm{p}^2$, và @eq:ctr-narrow-line cho $\chi' = \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2)$. Tại $0{,}5\,\omega_0$, $\chi' = 0{,}36/0{,}75 = 0{,}48$ và $n = \sqrt{1{,}48} = 1{,}216553$, với $\chi''$ đủ nhỏ để bỏ qua. Tại $2\,\omega_0$, $\chi' = 0{,}36/(1 - 4) = -0{,}12$ và $n = \sqrt{0{,}88} = 0{,}938083$, dưới 1.

*Kiểm tra.* Mô hình đầy đủ @eq:ctr-opening-response cho $\chi = 0{,}477876 - 0{,}031858\,i$ tại $0{,}5\,\omega_0$, nên $n - i\kappa = \sqrt{1 + \chi}$ có $n = 1{,}215750$ và $\kappa = 0{,}013102$. Tại $2\,\omega_0$ nó cho $\chi = -0{,}119469 - 0{,}007965\,i$ và $n = 0{,}938376$. Các ước lượng sai khác $0{,}0008$ và $0{,}0003$, một hiệu ứng của bề rộng vạch. Một chiết suất dưới 1 có nghĩa là một vận tốc pha $c/n$ lớn hơn $c$. Điều này không vi phạm định luật nào: mặt đầu của một tín hiệu truyền với tốc độ $c$, vì @eq:ctr-kk-index làm cho $n \to 1$ ở tần số cao, và pha của một sóng ổn định không mang tín hiệu.
:::

::: check chk:ctr-kramers-kronig
1. Tính $\mathrm{P}\!\int_0^3\mathrm{d}x/(x - 1)$.
2. Một môi trường có một vạch hấp thụ hẹp trong vùng tử ngoại và không có gì khác. Chiết suất của nó trong vùng khả kiến lớn hơn hay nhỏ hơn 1? Nó tăng hay giảm về phía màu lam?
3. Viết công suất trung bình mà dao động tử của @ex:ctr-kick hấp thụ, khi được kích thích bởi $\tilde F = \qty{0.10}{N}$ tại $\omega = \omega_0$, bằng @eq:ctr-oscillator-parts.
4. Một vạch giữ nguyên cường độ trong khi độ tắt dần của nó tăng gấp đôi. Điều gì xảy ra với giá trị đỉnh $\chi''$ của nó, và với $\chi'$ ở xa vạch?
:::

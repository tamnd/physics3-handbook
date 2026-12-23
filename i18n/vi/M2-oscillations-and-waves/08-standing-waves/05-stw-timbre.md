---
title: Âm sắc
source: content/M2-oscillations-and-waves/08-standing-waves/05-stw-timbre.md
source_hash: "56b71a25"
translator: agent:e1ch03
reviewed_by: ""
---

Một cây guitar và một cây [đàn piano]{.idx} có thể chơi cùng một nốt, với cùng [độ to]{.idx}, mà người nghe vẫn phân biệt được đâu là đàn nào. [Độ cao]{.idx key="độ cao (của âm)"} như nhau vì cả hai âm đều lặp lại với cùng một chu kì. Điều khác nhau là phần đóng góp của mỗi họa âm trong âm. Trong mục này, ta tìm các phần đóng góp đó cho một dây được gảy và một dây được gõ, và trả lời câu hỏi ở @fig:stw-predict.

## Chuyển động của một dây được gảy {#sec:stw-pluck-motion}

@sec:stw-fourier-series đã cho các hệ số của hình dạng một lần gảy. Mỗi mode chuyển động với tần số riêng của nó $\omega_n = n\omega_1$, nên dây chuyển động theo
$$ y(x, t) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L}\cos(n\omega_1 t) , $$ {#eq:stw-pluck-motion}
với $b_n$ cho bởi @eq:stw-pluck-coefficients. Mọi số hạng đều lặp lại sau chu kì $T_1 = 2\pi/\omega_1 = 2L/v$ của âm cơ bản, nên toàn bộ chuyển động lặp lại sau $T_1$. Dây phát ra một độ cao duy nhất, ở $f_1$, dù nó chuyển động theo nhiều mode cùng lúc.

Tổng này trông phức tạp, nhưng chuyển động mà nó mô tả lại đơn giản. @fig:stw-pluck-motion cho thấy chuyển động đó. Lúc buông, góc gãy tách thành hai góc gãy. Chúng chạy theo hai chiều ngược nhau với tốc độ $v$, và phần dây giữa chúng thẳng. Mỗi góc gãy phản xạ tại một đầu cố định, quay lại theo kiểu lộn ngược, và sau một thời gian $T_1$ hình tam giác trở lại như cũ. Đây là nghiệm d'Alembert, một hình dạng chạy sang phải cộng với một hình dạng chạy sang trái, mà Chương 6 xây dựng từ phương trình sóng. Chuỗi và hai góc gãy đang chạy mô tả cùng một chuyển động, và chương trình vẽ hình này kiểm tra rằng hai cách cho kết quả trùng nhau.

::: figure fig:stw-pluck-motion {fig=m2-08-pluck-motion width=1 interactive=stw-pluck-motion}
Một sợi dây được gảy tại một phần năm chiều dài, ở tám thời điểm cách nhau một phần tám chu kì $T_1$, tính từ @eq:stw-pluck-motion với 400 mode. Màu xám: hình dạng lúc buông. Hãy theo dõi hai góc gãy khi chúng chạy xa nhau, phản xạ ở hai đầu và gặp lại nhau.
:::

::: simulation sim:stw-string (Dây được gảy, từng bước một) {sim=string}
Chương trình `sims/M2/string` giải phương trình sóng của Chương 6 bằng sơ đồ nhảy cóc (leapfrog), trên một dây được chia thành 200 ô. Độ cao mới của mỗi nút được tính từ hai nút bên cạnh và hai độ cao trước đó của chính nút ấy. Khi bước thời gian bằng chiều dài một ô chia cho $v$, sơ đồ dời một hình dạng đúng một ô sau mỗi bước. Khi đó, với một lần gảy tại một phần năm chiều dài, nó khớp với hai góc chạy của @fig:stw-pluck-motion đến $2{,}8 \times 10^{-15}$ của độ cao trong suốt một chu kì. Chuỗi @eq:stw-pluck-motion với 200 số hạng lệch không quá $3{,}2 \times 10^{-3}$ của độ cao, với sai số lớn nhất tại các góc. Chương trình cũng tìm phần năng lượng trong mỗi mode. Với âm cơ bản, nó cho $0{,}8106$ khi gảy ở giữa, $0{,}5404$ khi gảy tại một phần tư và $0{,}4376$ khi gảy tại một phần năm, đúng các giá trị của @eq:stw-energy-share. Các mode 1 đến 12 khớp với công thức đến $5 \times 10^{-5}$. Gảy ở giữa không đưa năng lượng nào vào các mode chẵn, và gảy tại một phần năm không đưa năng lượng nào vào các mode 5 và 10. Đổi điểm gảy bằng cờ `-pluck` và số ô bằng `-n`.
:::

## Gảy ở đâu trên dây {#sec:stw-pluck-point}

Thừa số $\sin(n\pi d/L)$ trong @eq:stw-pluck-coefficients bằng không khi $nd/L$ là một số nguyên, nghĩa là khi mode $n$ có một nút tại điểm gảy. Gảy tại một nút của một mode thì không thể tạo ra mode đó. Gảy ở chính giữa không tạo ra mode chẵn nào, vì mỗi mode chẵn đều có một nút ở chính giữa. Gảy tại một phần tư chiều dài thì thiếu các mode $4, 8, 12, \dots$.

::: example ex:stw-quarter-pluck (Gảy tại một phần tư)
Một sợi dây được gảy tại $d = L/4$ với độ cao $h = \qty{3.0}{mm}$. Khi đó $d(L - d) = 3L^2/16$, và @eq:stw-pluck-coefficients cho $b_n = (32h/(3\pi^2 n^2))\sin(n\pi/4)$. Thừa số $32h/(3\pi^2)$ bằng $\qty{3.24}{mm}$, nên
$$ b_1 = \qty{2.29}{mm}, \qquad b_2 = \qty{0.811}{mm}, \qquad b_3 = \qty{0.255}{mm}, \qquad b_4 = 0 . $$
Họa âm thứ hai có biên độ bằng $b_2/b_1 = 0{,}354$ biên độ của âm cơ bản. Nếu gảy ở chính giữa thì nó không có mặt. Phần tiếp theo cho thấy năng lượng của một mode tỉ lệ với $n^2 b_n^2$, nên họa âm thứ hai mang $4(b_2/b_1)^2 = 0{,}50$ năng lượng của âm cơ bản.
:::

@fig:stw-pluck-point so sánh ba điểm gảy. Điểm gảy càng gần một đầu dây, các hệ số lúc đầu giảm càng chậm, và phần âm nằm ở các họa âm cao càng lớn.

::: figure fig:stw-pluck-point {fig=m2-08-pluck-point width=1}
Các hệ số $\lvert b_n\rvert / h$ của 12 mode đầu tiên khi gảy tại (a) $L/2$, (b) $L/4$ và (c) $L/5$. Các vòng tròn rỗng đánh dấu các mode vắng mặt, là những mode có nút tại điểm gảy. Hãy so sánh độ cao của các họa âm từ 2 đến 6 trong ba hình.
:::

## Năng lượng trong mỗi mode {#sec:stw-mode-energy}

Mỗi họa âm to đến mức nào? Để trả lời, ta cần năng lượng của mỗi mode. Vào lúc mode $n$ đi qua vị trí cân bằng của nó, năng lượng của nó hoàn toàn là động năng. Với động năng trên một đơn vị chiều dài $\tfrac12\mu(\partial y/\partial t)^2$ ở @sec:stw-energy, và tích phân của $\sin^2(n\pi x/L)$ dọc theo dây bằng $L/2$,
$$ E_n = \frac12\mu\omega_n^2 b_n^2\int_0^L \sin^2\frac{n\pi x}{L}\,\mathrm{d}x = \frac14\mu L\omega_n^2 b_n^2 . $$ {#eq:stw-mode-energy}
Năng lượng của các mode cộng lại với nhau, không có số hạng chéo, nhờ tính trực giao ở @eq:stw-orthogonality. Vì $\omega_n = n\omega_1$, năng lượng tỉ lệ với $n^2 b_n^2$. Với một lần gảy, $b_n$ giảm theo $1/n^2$, nên $E_n$ giảm theo $1/n^2$.

Năng lượng toàn phần là công đã thực hiện để kéo lệch dây. Một sợi dây chịu lực căng $F_\mathrm{T}$ nằm nghiêng với độ dốc nhỏ $\partial y/\partial x$ tích trữ $\tfrac12 F_\mathrm{T}(\partial y/\partial x)^2$ trên một đơn vị chiều dài (@sec:stw-energy). Hai đoạn thẳng của lần gảy có độ dốc $h/d$ và $h/(L - d)$, nên
$$ E = \frac12 F_\mathrm{T}\left(h^2/d + h^2/(L - d)\right) = \frac{F_\mathrm{T} h^2 L}{2d(L - d)} . $$ {#eq:stw-pluck-energy}
Chia @eq:stw-mode-energy cho @eq:stw-pluck-energy, với $\mu\omega_n^2 = F_\mathrm{T}(n\pi/L)^2$ và $b_n$ ở @eq:stw-pluck-coefficients. Đặt $\theta = \pi d/L$, biểu diễn điểm gảy dưới dạng một góc. Phần năng lượng của mode $n$ là
$$ \frac{E_n}{E} = \frac{2\sin^2(n\theta)}{n^2\,\theta(\pi - \theta)} . $$ {#eq:stw-energy-share}
Các phần này cộng lại bằng một, vì năng lượng của các mode cộng lại không có số hạng chéo. Vậy tổng của $\sin^2(n\theta)/n^2$ theo mọi $n$ phải bằng $\theta(\pi - \theta)/2$, một tổng đã biết của chuỗi Fourier (math3:N8).

Khi gảy ở chính giữa, $\theta = \pi/2$ và âm cơ bản chiếm phần $8/\pi^2 = 0{,}811$. Khi gảy tại một phần mười chiều dài, $\theta = \pi/10$ và phần này giảm còn $0{,}215$. Khi đó phần lớn năng lượng nằm ở các họa âm, và âm nghe sáng và mỏng. Đây là câu trả lời cho @fig:stw-predict: hai lần gảy cho cùng một độ cao, nhưng lần gảy gần đầu dây có phần âm ở các họa âm cao lớn hơn.

::: example ex:stw-pluck-energy (Năng lượng của một lần gảy)
Một dây guitar có $L = \qty{0.65}{m}$, chịu lực căng $F_\mathrm{T} = \qty{70}{N}$, được gảy tại $d = \qty{0.13}{m}$, tức là một phần năm chiều dài, với độ cao $h = \qty{3.0}{mm}$. Theo @eq:stw-pluck-energy,
$$ E = \frac{F_\mathrm{T} h^2 L}{2d(L - d)} = \qty{3.03}{mJ} . $$
Điểm gảy ứng với $\theta = \pi/5$. Theo @eq:stw-energy-share, âm cơ bản chiếm phần $0{,}438$, nên năng lượng của nó là $E_1 = \qty{1.33}{mJ}$. Phần còn lại, $\qty{1.70}{mJ}$, nằm ở các họa âm. Mỗi giây chỉ một phần nhỏ năng lượng này trở thành âm thanh: dây chỉ làm một ít không khí chuyển động, và thân đàn guitar đảm nhận phần lớn việc bức xạ.
:::

## Âm sắc {#sec:stw-timbre-def}

::: definition def:stw-timbre (Âm sắc)
**Âm sắc** của một nhạc âm là đặc tính giúp phân biệt hai âm có cùng độ cao và cùng độ to. Với một nốt kéo dài đều, âm sắc chủ yếu do phần đóng góp của các họa âm trong âm quyết định; cách âm bắt đầu và tắt dần cũng góp một phần.
:::

Tai nghe một âm tuần hoàn thành một nốt duy nhất ở độ cao $f_1$, chứ không phải một hợp âm, và nghe phần đóng góp của các họa âm thành màu sắc của nốt. Một âm có phần lớn năng lượng ở âm cơ bản nghe mềm và tròn, như tiếng sáo hay một lần gảy ở chính giữa dây. Một âm có các họa âm cao mạnh nghe sáng, như khi gảy bằng miếng gảy gần ngựa đàn.

Dây đàn piano được gõ, chứ không được gảy. Trước khi [búa]{.idx key="đàn piano!búa"} đập vào, dây thẳng và đứng yên; búa đẩy nhanh vào dây ở gần một điểm. Với một búa hẹp, tốc độ của các mode sau cú đẩy theo thừa số $\sin(n\pi d/L)$, không có thừa số $1/n^2$, nên $E_n$ theo $\sin^2(n\pi d/L)$ và không giảm theo $n$. Búa thật được bọc nỉ và tiếp xúc với dây trong khoảng một mili giây. Nó không thể đẩy dây theo các mode có chu kì ngắn hơn nhiều so với thời gian tiếp xúc, và các mode cao nhất vẫn yếu. @fig:stw-pluck-strike so sánh phần năng lượng của một lần gảy và một cú gõ hẹp tại cùng một điểm. [Helmholtz]{.idx key="Helmholtz, Hermann von"} nhận thấy rằng những người làm đàn piano đặt búa tại khoảng từ một phần bảy đến một phần chín chiều dài dây, để các họa âm thứ bảy và thứ chín, vốn không khớp với thang âm, trở nên yếu [@helmholtz1885; @fletcher1998].

::: figure fig:stw-pluck-strike {fig=m2-08-pluck-strike width=1}
Phần năng lượng $E_n/E$ của 16 mode đầu tiên với (a) một lần gảy và (b) một cú gõ hẹp, cả hai tại $d = L/7$. Một cú gõ hẹp cho các mode cao nhiều năng lượng như các mode thấp, nên với nó các phần được tính theo năng lượng trong 16 mode này. Các vòng tròn rỗng đánh dấu các mode vắng mặt 7 và 14. Hãy so sánh các phần năng lượng giảm nhanh đến đâu trong hai hình.
:::

@sim:stw-series cho các con số ứng với một lần gảy và một cú gõ tại $d = L/5$, với búa rộng $0{,}02L$. Lần gảy có $0{,}4376$ năng lượng ở mode 1 và $0{,}0626$ ở trên mode 10. Cú gõ chỉ có $0{,}0138$ ở mode 1 và $0{,}802$ ở trên mode 10, và các phần năng lượng của nó gần như bằng nhau cho đến khoảng mode 50. Cả hai đều không có năng lượng ở các mode 5, 10, 15 và 20.

Dây của một cây đàn piano thật là những sợi thép cứng, và các mode cao của chúng hơi cao hơn $nf_1$ một chút; @sec:dsp-stiff-string tính kĩ điều này. Trong chương này dây vẫn là dây lí tưởng.

Dây quyết định các họa âm, nhưng không phát chúng ra nguyên như vậy. Dây mảnh và chỉ làm một ít không khí chuyển động. Trên cây guitar, dây kéo ngựa đàn, ngựa đàn làm rung mặt đàn, và mặt đàn bức xạ âm. Mặt đàn có các mode riêng của nó và truyền một số họa âm tốt hơn những họa âm khác, nên cùng một sợi dây nghe khác nhau trên hai cây guitar. Chương 9 đo những âm như vậy và tách chúng thành các họa âm.

::: check chk:stw-timbre
1. Những họa âm nào vắng mặt khi gảy một sợi dây tại một phần ba chiều dài của nó?
2. Theo @eq:stw-energy-share, âm cơ bản chiếm bao nhiêu phần năng lượng khi gảy tại một phần tư chiều dài?
3. Hai lần gảy bắt đầu với cùng độ cao $h$, một lần ở chính giữa và một lần tại một phần mười chiều dài. Lần nào tích trữ nhiều năng lượng hơn, và nhiều hơn bao nhiêu lần?
:::

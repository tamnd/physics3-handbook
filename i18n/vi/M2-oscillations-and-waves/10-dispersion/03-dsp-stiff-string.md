---
title: Dây cứng
source: content/M2-oscillations-and-waves/10-dispersion/03-dsp-stiff-string.md
source_hash: "00ba9388"
translator: agent:m1ch13
reviewed_by: ""
---

Sợi dây lí tưởng ở Chương 6 uốn cong mà không cần chút lực nào. Chỉ có lực căng kéo nó về thẳng, và mọi sóng trên dây đều chạy cùng một tốc độ $v = \sqrt{F_\mathrm{T}/\mu}$. Các mode của nó ở Chương 8 có tần số $f_1, 2f_1, 3f_1, \dots$, một dãy điều hoà chính xác. Một sợi dây thép thật còn chống lại sự uốn. Điều này thêm một lực hồi phục thứ hai, và lực đó mạnh với sóng ngắn hơn với sóng dài. Vì vậy dây trở nên tán sắc, và các họa âm của nó không còn là bội đúng của tần số cơ bản. [Người lên dây đàn piano]{.idx key="đàn piano!lên dây"} nghe thấy hiệu ứng này ở mọi quãng tám.

## Lực uốn {#sec:dsp-bending}

Hãy uốn một sợi dây thẳng thành một cung, như ở @fig:dsp-stiff-bending (a). Mặt ngoài của cung dài ra, mặt trong ngắn lại. Thép ở mặt ngoài kéo lại như một lò xo bị kéo giãn, thép ở mặt trong đẩy lại như một lò xo bị nén. Cùng nhau chúng cố xoay hai đầu của đoạn dây trở lại và làm nó thẳng ra. Chỗ uốn càng gắt thì các biến dạng này càng lớn và lực đẩy lại càng mạnh. Khác với lực căng, lực này vẫn tác dụng cả khi dây bị chùng.

::: figure fig:dsp-stiff-bending {fig=m2-10-stiff-bending width=0.9}
(a) Một đoạn dây bị uốn. Đường nét đứt là đường giữa của dây, có độ dài không đổi. (b) Hai sóng có cùng độ cao trên một sợi dây. Độ cong của $y = A\sin kx$ tại đỉnh sóng là $Ak^2$, nên bước sóng giảm một nửa thì độ cong tăng gấp bốn.
:::

Chỗ uốn của một sóng gắt đến mức nào? Độ cong của một đường cong thoải $y(x)$ là $\partial^2 y/\partial x^2$. Với sóng $y = A\sin kx$ nó bằng $-Ak^2\sin kx$. @fig:dsp-stiff-bending (b) cho thấy sóng có bước sóng bằng một nửa làm dây cong gắt gấp bốn lần. [Mômen uốn]{.idx key="mômen uốn"} trong dây tỉ lệ với độ cong. Lực tổng hợp lên một đoạn dây ngắn đến từ sự thay đổi của mômen đó dọc theo dây, và việc này cần thêm hai lần lấy đạo hàm. Kết quả, mà tập M7 (Cơ học môi trường liên tục và đàn hồi) suy ra từ các biến dạng trong dây, là một lực trên một đơn vị chiều dài
$$ -Y I_\text{area}\,\frac{\partial^4 y}{\partial x^4} $$ {#eq:dsp-bending-force}
tác dụng lên dây. Ở đây $Y$ là [suất Young]{.idx key="môđun Young"} của vật liệu, còn $I_\text{area}$ là mômen diện tích của tiết diện. Nó đo xem vật liệu của tiết diện nằm xa đường giữa đến đâu. Với dây tròn bán kính $r$, $I_\text{area} = \pi r^4/4$. Nó không phải là mômen quán tính của M1, dù công thức trông giống nhau. Dây dày cứng hơn dây mảnh rất nhiều: bán kính gấp đôi cho lực uốn gấp 16 lần.

Cộng lực này vào lực căng của Chương 6. Định luật II Newton cho một đoạn dây ngắn, tính trên một đơn vị chiều dài, khi đó là
$$ \mu\,\frac{\partial^2 y}{\partial t^2} = F_\mathrm{T}\,\frac{\partial^2 y}{\partial x^2} - Y I_\text{area}\,\frac{\partial^4 y}{\partial x^4}. $$ {#eq:dsp-stiff-wave}
**Dây cứng** là sợi dây mà vật liệu của nó chống lại sự uốn, nên chuyển động của nó tuân theo @eq:dsp-stiff-wave chứ không chỉ theo phương trình sóng.

::: derivation der:dsp-stiff-dispersion (Hệ thức tán sắc của dây cứng)
Thử một sóng chạy $y = A\cos(\omega t - kx)$ trong @eq:dsp-stiff-wave. Mỗi lần lấy đạo hàm theo $t$ cho một thừa số $\omega$, mỗi lần lấy đạo hàm theo $x$ cho một thừa số $k$, với các dấu
$$ \frac{\partial^2 y}{\partial t^2} = -\omega^2 y, \qquad \frac{\partial^2 y}{\partial x^2} = -k^2 y, \qquad \frac{\partial^4 y}{\partial x^4} = k^4 y. $$
Thay chúng vào @eq:dsp-stiff-wave:
$$ -\mu\omega^2 y = -F_\mathrm{T}k^2 y - Y I_\text{area}k^4 y. $$
Đẳng thức này đúng với mọi $x$ và $t$ chỉ khi các hệ số của $y$ bằng nhau. Chia cho $-\mu y$ và dùng $v^2 = F_\mathrm{T}/\mu$:
$$ \omega^2 = v^2k^2 + \beta k^4, \qquad \beta = \frac{Y I_\text{area}}{\mu}. $$ {#eq:dsp-stiff-string}
Với dây tròn bán kính $r$ và khối lượng riêng $\rho$, $I_\text{area} = \pi r^4/4$ và $\mu = \rho\pi r^2$, nên
$$ \beta = \frac{Y r^2}{4\rho}. $$ {#eq:dsp-beta-wire}
:::

Hệ số uốn $\beta$ có đơn vị $\mathrm{m^4/s^2}$, để $\beta k^4$ có cùng đơn vị với $\omega^2$. Với sóng dài, $\beta k^2 \ll v^2$, và dây là dây lí tưởng: $\omega = vk$. Với sóng ngắn, số hạng $\beta k^4$ chiếm ưu thế, và $\omega$ tăng theo $k^2$. @fig:dsp-stiff-dispersion (a) vẽ đường cong này. Nó cong lên, tách khỏi đường thẳng của dây lí tưởng.

::: figure fig:dsp-stiff-dispersion {fig=m2-10-stiff-dispersion width=0.9}
(a) Hệ thức tán sắc của dây cứng, @eq:dsp-stiff-string, và của dây lí tưởng. (b) Vận tốc pha và vận tốc nhóm của dây cứng, trong cùng khoảng $k$. Đường chấm chấm là tốc độ $v$ của dây lí tưởng.
:::

Theo các định nghĩa ở @sec:dsp-phase-group, vận tốc pha và vận tốc nhóm là
$$ v_\mathrm{p} = \frac{\omega}{k} = \sqrt{v^2 + \beta k^2}, \qquad v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{v^2 + 2\beta k^2}{\sqrt{v^2 + \beta k^2}}. $$
Cả hai đều tăng theo $k$, nên trên dây cứng sóng ngắn chạy nhanh hơn sóng dài. Vận tốc nhóm lớn hơn vận tốc pha, như @fig:dsp-stiff-dispersion (b) cho thấy. Điều này ngược với nước sâu ở @sec:dsp-water. Một cú gảy mạnh trên dây cứng đưa sóng ngắn đi trước sóng dài.

## Các họa âm của dây cứng {#sec:dsp-overtones}

Giữ chặt dây tại $x = 0$ và $x = L$. Ta xét hai đầu giữ dây đứng yên nhưng để nó xoay tự do. Khi đó các mode của Chương 8 vẫn phù hợp: $y = \sin(n\pi x/L)\cos\omega_n t$ thoả mãn @eq:dsp-stiff-wave và bằng không ở cả hai đầu. Dây đàn piano thật bị giữ chặt hơn ở hai đầu, và điều đó làm kết quả dưới đây thay đổi một chút [@fletcher1998].

::: derivation der:dsp-overtones (Tần số của các họa âm)
Mode $n$ có số sóng $k_n = n\pi/L$. Thay vào @eq:dsp-stiff-string:
$$ \omega_n^2 = v^2k_n^2 + \beta k_n^4 = v^2k_n^2\left(1 + \frac{\beta k_n^2}{v^2}\right) = v^2k_n^2\left(1 + \frac{\pi^2\beta}{v^2L^2}\,n^2\right). $$
Lấy căn bậc hai rồi chia cho $2\pi$. Với $v k_n/(2\pi) = n v/(2L)$,
$$ f_n = n\,\frac{v}{2L}\sqrt{1 + Bn^2}, \qquad B = \frac{\pi^2\beta}{v^2L^2}. $$ {#eq:dsp-overtones}
Ở đây $B$ là một số thuần tuý, không phải cảm ứng từ của E1. Với dây tròn đường kính $d = 2r$, @eq:dsp-beta-wire và $v^2 = F_\mathrm{T}/\mu$ với $\mu = \rho\pi d^2/4$ cho
$$ B = \frac{\pi^3 Y d^4}{64\,F_\mathrm{T}L^2}. $$ {#eq:dsp-inharmonicity}
Tần số cơ bản là $f_1 = (v/2L)\sqrt{1 + B}$. Chia hai biểu thức:
$$ \frac{f_n}{n f_1} = \sqrt{\frac{1 + Bn^2}{1 + B}} \approx 1 + \frac{B}{2}\left(n^2 - 1\right), $$ {#eq:dsp-overtone-ratio}
trong đó bước cuối dùng $\sqrt{1 + \epsilon} \approx 1 + \epsilon/2$ với $\epsilon$ nhỏ và chỉ giữ bậc nhất theo $B$. Nó đúng khi $Bn^2 \ll 1$.
:::

::: lean der:dsp-overtones
Lean kiểm tra @eq:dsp-overtones và dạng chính xác của @eq:dsp-overtone-ratio, với $v > 0$, $L > 0$, $\beta \ge 0$ và mọi mode $n \ge 1$. Nó lấy $f_n = \omega_n/(2\pi)$ với $\omega_n^2 = v^2k_n^2 + \beta k_n^4$ và $k_n = n\pi/L$. Lean không kiểm tra phép gần đúng cho $B$ nhỏ, hay @eq:dsp-inharmonicity cho một dây tròn.
:::

Số $B$ là [độ bất điều hoà]{.idx} của dây. Khi $B = 0$, các họa âm là bội đúng của $f_1$. Khi $B > 0$, họa âm $n$ cao hơn một phần $B(n^2 - 1)/2$, và phần này tăng theo $n^2$. Nhạc sĩ đo các tỉ số tần số nhỏ bằng [cent]{.idx key="cent (âm nhạc)"}: một cent là $1/1200$ quãng tám, nên tỉ số $r$ bằng $1200\log_2 r$ cent. Với $B$ nhỏ, họa âm $n$ cao hơn khoảng $865{,}6\,B(n^2 - 1)$ cent. @fig:dsp-stiff-partials vẽ tỉ số của @eq:dsp-overtone-ratio với ba giá trị của $B$. Theo @eq:dsp-inharmonicity, $B$ tăng theo $d^4$ và giảm theo $L^2$. Dây ngắn và dày bất điều hoà nhiều nhất. Chúng nằm ở đầu cao của đàn piano, và trong những cây đàn nhỏ.

::: figure fig:dsp-stiff-partials {fig=m2-10-stiff-partials width=1.0}
(a) $f_n/(nf_1)$ theo $n$, từ @eq:dsp-overtone-ratio. Giá trị giữa của $B$ là dây A4 ở @ex:dsp-piano-inharmonicity, và giá trị lớn nhất là dây A5 của cùng cây đàn. (b) Mười hai họa âm đầu tiên trên trục tần số. Dây lí tưởng cho các vạch cách đều; dây cứng đẩy mỗi vạch lên nhiều hơn vạch trước nó.
:::

::: example ex:dsp-piano-inharmonicity (Độ bất điều hoà của một dây đàn piano)
Stulov cho số liệu dây của một cây đại dương cầm [@stulov2008, Table 1]. Dây A4 có $f_1 = \qty{440}{Hz}$, chiều dài $L = \qty{0.3993}{m}$, đường kính $d = \qty{0.950}{mm}$ và lực căng $F_\mathrm{T} = \qty{687}{N}$. Lấy suất Young của dây đàn piano $Y = \qty{2.0e11}{Pa}$, tức tỉ số $Y/\rho$ của Young [@young1952] nhân với khối lượng riêng $\rho = \qty{7860}{kg/m^3}$ của thép. Tìm $B$, và độ cao lên của họa âm 2 và 8. So sánh với số đo của Young.

*Ước lượng.* Dây mảnh hơn chiều dài của nó khoảng 400 lần, nên $(d/L)^2 \approx 6 \times 10^{-6}$. Tỉ số của $Y d^2$ với lực căng là $2 \times 10^{11} \times 10^{-6}/700 \approx 300$, và $\pi^3/64 \approx 0{,}5$. Vậy $B \approx 0{,}5 \times 300 \times 6 \times 10^{-6} \approx 10^{-3}$.

*Lời giải.* Theo @eq:dsp-inharmonicity,
$$ B = \frac{\pi^3 Y d^4}{64\,F_\mathrm{T}L^2} = 7.2 \times 10^{-4}. $$
Theo @eq:dsp-overtone-ratio, họa âm 2 cao hơn theo tỉ số $1{,}00108$, tức $1{,}9$ cent, và họa âm 8 theo tỉ số $1{,}0224$, tức 38 cent. Như vậy là hơn một phần ba nửa cung.

<!-- phb:allow N002 B here is the value of Young's measured rule or of the A5 string, not the B of the wire data of C4 -->
[Young]{.idx key="Young, Robert W."} đã đo các dây thép trơn của sáu cây đàn piano [@young1952]. Tại nốt Đô giữa (C4), ông thấy mode thứ hai cao hơn khoảng 1,2 cent so với mode của một dây không có độ cứng. Trong @eq:dsp-overtones điều này là $865{,}6\,B\,n^2 = 1{,}2$ cent với $n = 2$, nên $B = 3{,}47 \times 10^{-4}$ cho C4. Phía trên Đô giữa, ông thấy độ bất điều hoà tăng gấp đôi sau mỗi tám nửa cung. A4 cao hơn C4 chín nửa cung, nên quy tắc của ông cho $B = 3{,}47 \times 10^{-4} \times 2^{9/8} = 7{,}6 \times 10^{-4}$.

<!-- phb:allow N002 B here is the value of Young's measured rule or of the A5 string, not the B of the wire data of C4 -->
*Kiểm tra.* Số liệu dây cho $7{,}2 \times 10^{-4}$, còn quy tắc đo được cho $7{,}6 \times 10^{-4}$: hai giá trị khớp nhau trong khoảng 5 phần trăm. Lực căng cũng khớp với số liệu: $F_\mathrm{T} = \mu(2Lf_1)^2$ với $\mu = \rho\pi d^2/4$ cho $\qty{688}{N}$. Dây A5 của cùng cây đàn ($L = \qty{0.2083}{m}$, $d = \qty{0.900}{mm}$, $F_\mathrm{T} = \qty{672}{N}$) cho $B = 2{,}2 \times 10^{-3}$, còn quy tắc của Young, $3{,}47 \times 10^{-4} \times 2^{21/8}$ cho 21 nửa cung trên C4, cho $2{,}1 \times 10^{-3}$. Hai giá trị khớp nhau trong khoảng 2 phần trăm.
:::

@fig:dsp-piano-keyboard đặt hai nguồn số liệu cạnh nhau trên toàn bàn phím. Quy tắc của Young là bản tóm tắt các cây đàn thật, không phải một định luật của tự nhiên, và phía dưới Đô giữa nó phụ thuộc vào cỡ của cây đàn. Với các dây quấn ở âm trầm, nơi dây đồng được quấn quanh một lõi thép, @eq:dsp-inharmonicity không dùng trực tiếp được. Dạng của @eq:dsp-overtones vẫn khớp với chúng, với $B$ tìm từ các họa âm đo được.

::: figure fig:dsp-piano-keyboard {fig=m2-10-piano-keyboard width=1.0}
Độ bất điều hoà của các dây thép trơn trên toàn bàn phím, trên thang logarit. Đường thẳng là bản tóm tắt của Young cho sáu cây đàn [@young1952]. Các chấm tính từ @eq:dsp-inharmonicity với số liệu dây của một cây đại dương cầm [@stulov2008, Table 1].
:::

[Fletcher]{.idx key="Fletcher, Harvey"}, [Blackham]{.idx key="Blackham, E. Donnell"} và [Stratton]{.idx key="Stratton, Richard"} đã đo tần số của tới 49 họa âm của từng nốt đơn trên một cây đàn piano đứng [@fletcher1962]. @fig:dsp-piano-measured vẽ nốt thấp nhất của họ, A0. Họa âm thứ 16 của nó cao hơn 103 cent, tròn một nửa cung, và họa âm thứ 49 cao hơn 681 cent. Phép khớp của họ cho $B = 0{,}00053$. Đường cong của @eq:dsp-overtone-ratio bám theo các điểm trên toàn khoảng, dù ở các họa âm cao nhất nó nằm hơi cao hơn các điểm.

::: figure fig:dsp-piano-measured {fig=m2-10-piano-measured width=1.0}
Các họa âm của nốt thấp nhất của một cây đàn piano đứng, A0 ở $\qty{27.5}{Hz}$, do Fletcher, Blackham và Stratton đo [@fletcher1962, Table I]. Đường cong là @eq:dsp-overtone-ratio với giá trị $B$ của họ.
:::

## Quãng tám bị kéo giãn {#sec:dsp-stretch}

Người lên dây đàn piano chỉnh một quãng tám bằng tai. Hai nốt cách nhau một quãng tám nghe trong trẻo khi giữa chúng không có phách nào. Họa âm thứ hai của nốt thấp và âm cơ bản của nốt cao có tần số gần nhau, và chúng tạo phách nếu lệch nhau. Vì vậy người lên dây chỉnh nốt cao theo họa âm thứ hai của nốt thấp, chứ không theo hai lần tần số cơ bản của nó. Với C4, $B = 3{,}47 \times 10^{-4}$, họa âm thứ hai cao hơn $865{,}6 \times B \times 3 = 0{,}9$ cent. Người lên dây chỉnh C5 cao hơn hai lần tần số của C4 là 0,9 cent. @fig:dsp-piano-stretch vẽ các họa âm của hai nốt trước và sau bước này.

::: figure fig:dsp-piano-stretch {fig=m2-10-piano-stretch width=1.0}
Các họa âm của C4 và C5 nằm gần nhau, tính bằng cent trên các bội đúng $2mf_1$ của C4. C4 có $B = 3{,}47 \times 10^{-4}$ và C5 có $B = 9{,}8 \times 10^{-4}$, theo quy tắc của Young. (a) C5 được chỉnh đúng gấp đôi C4. (b) C5 được nâng lên 0,9 cent, để họa âm thứ nhất của nó trùng với họa âm thứ hai của C4. Các cặp cao hơn vẫn lệch nhau vài cent, và người lên dây phải chọn cặp nào cho trong.
:::

Sau đó người lên dây chỉnh C6 theo C5 theo cùng cách, và C5 có $B$ lớn hơn. Vì vậy độ giãn tăng dần từ quãng tám này sang quãng tám khác về phía đầu cao của bàn phím. Ở âm trầm người lên dây đi xuống, và mỗi nốt thấp hơn được chỉnh hơi non một chút. Một cây đàn piano được lên dây tốt có các quãng tám rộng hơn tỉ số đúng 2. Đây không phải lỗi của người lên dây. Đó là đáp án đúng cho những sợi dây không lí tưởng, và một cây đàn được chỉnh theo quãng tám đúng sẽ có phách ở mọi quãng tám. @exr:dsp-octave-stretch cộng dồn độ giãn qua ba quãng tám.

::: check chk:dsp-stiff-string
1. Trên dây cứng, sóng nào chạy nhanh hơn, sóng dài hay sóng ngắn? Vì sao?
2. Một nhà sản xuất đàn tăng gấp đôi đường kính của một dây trơn mà giữ nguyên chiều dài và tần số của nó. $B$ thay đổi bao nhiêu lần? (Lực căng cũng thay đổi.)
3. Vì sao độ cứng làm thay đổi họa âm thứ 10 của một dây nhiều hơn hẳn so với âm cơ bản?
:::

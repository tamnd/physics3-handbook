---
title: Từ chuỗi hạt đến sợi dây
source: content/M2-oscillations-and-waves/06-wave-equation/01-weq-continuum.md
source_hash: "54ad0bb3"
translator: agent:m1ch10
reviewed_by: ""
---

Nhìn gần, dây kéo của rèm cửa là một hàng viên bi nhỏ. Nhìn từ đầu kia căn phòng, nó là một sợi dây trơn. Một sợi dây cũng là một chuỗi hạt như vậy, với khoảng cách quá nhỏ để nhìn thấy dù đứng gần đến đâu. Trong mục này, ta lấy phương trình của chuỗi từ Chương 5 và cho khoảng cách tiến tới không. Phương trình của từng hạt trở thành một phương trình cho cả sợi dây, và [hệ thức tán sắc]{.idx} của chuỗi trở thành một đường thẳng.

## Chuỗi hạt với khoảng cách nhỏ

Chương 5 đã nghiên cứu một chuỗi hạt khối lượng $m$, cách nhau một khoảng $a$, nối với nhau bằng các liên kết có độ cứng $\kappa$. Hạt $j$ nằm tại $x_j = ja$, và $y_j(t)$ là độ dịch chuyển của nó. Mỗi liên kết kéo một hạt với lực tỉ lệ với hiệu các độ dịch chuyển của hai đầu liên kết, nên định luật 2 Newton cho hạt $j$ là
$$ m\,\frac{\mathrm{d}^2 y_j}{\mathrm{d}t^2} = \kappa\,(y_{j+1} - y_j) - \kappa\,(y_j - y_{j-1}) = \kappa\,(y_{j+1} - 2y_j + y_{j-1}) . $$ {#eq:weq-chain}
Cùng phương trình đó đúng cho các hạt buộc trên một sợi dây nhẹ có lực căng $F_\mathrm{T}$, với các chuyển động nhỏ sang bên. Đoạn dây từ hạt $j$ tới hạt $j+1$ kéo hạt $j$ theo phương của chính đoạn dây đó. Với độ dốc nhỏ, phần sang bên của lực kéo là $F_\mathrm{T}$ nhân với độ dốc $(y_{j+1} - y_j)/a$. Vậy mỗi đoạn dây tác dụng như một liên kết với $\kappa = F_\mathrm{T}/a$.

Bây giờ hãy làm cho các hạt nhỏ hơn và gần nhau hơn, như trong @fig:weq-chain-limit. Giữ nguyên chiều dài $L$ của sợi dây và tổng khối lượng $M$ của nó. Với $N$ hạt, mỗi hạt có khối lượng $m = M/N$, và khoảng cách vào khoảng $a = L/N$. Hai tổ hợp không đổi khi $N$ tăng. Một là [mật độ khối lượng dài]{.idx}
$$ \mu = \frac{m}{a} , $$
tính bằng kilôgam trên mét. Tổ hợp kia là tích $\kappa a$. Với sợi dây xâu hạt, $\kappa a = F_\mathrm{T}$, tức là lực căng, không đổi khi ta thêm hạt. Với một lò xo cắt thành $N$ phần, mỗi phần cứng gấp $N$ lần cả lò xo, nên một lần nữa $\kappa a$ không đổi (@sec:weq-string trở lại điều này). Các hạt nhẹ đi, các liên kết cứng thêm, và khoảng cách tiến tới không. Giới hạn của một chuỗi trong đó $m$ và $a$ tiến tới không với $m/a$ và $\kappa a$ cố định là **giới hạn liên tục**.

::: figure fig:weq-chain-limit {fig=m2-06-chain-limit width=0.85 interactive=weq-chain-to-string}
Các sợi dây xâu hạt với 8, 16 và 48 hạt trên cùng một chiều dài, với cùng tổng khối lượng và cùng lực căng, và sợi dây ở dưới cùng. Mỗi hàng có cùng một hình dạng xung. Hãy nhìn các đoạn dây thẳng giữa các hạt: khi các hạt gần nhau hơn, đường gấp khúc trở thành đường cong trơn của sợi dây.
:::

## Sai phân bậc hai trở thành đạo hàm bậc hai

Giả sử các độ dịch chuyển của các hạt nằm trên một đường cong trơn $y(x)$ tại một thời điểm, sao cho $y_j = y(ja)$. Vế phải của @eq:weq-chain chứa [sai phân bậc hai]{.idx} $y_{j+1} - 2y_j + y_{j-1}$ của ba hạt cạnh nhau. Chương 1 của M1 đã gặp cùng tổ hợp này theo thời gian: sai phân bậc hai của ba vị trí, chia cho $\Delta t^2$, cho gia tốc (@eq:second-difference). Ở đây bước là theo không gian. [Chuỗi Taylor]{.idx key="chuỗi Taylor"} của $y$ quanh $x = ja$ cho
$$ y(x \pm a) = y(x) \pm a\,y'(x) + \frac{a^2}{2}\,y''(x) \pm \frac{a^3}{6}\,y'''(x) + \frac{a^4}{24}\,y''''(x) \pm \dots $$
Cộng hai chuỗi và trừ đi $2y(x)$. Các số hạng lẻ triệt tiêu, và
$$ y_{j+1} - 2y_j + y_{j-1} = a^2\,y''(x) + \frac{a^4}{12}\,y''''(x) + \dots $$ {#eq:weq-second-difference}
Với khoảng cách nhỏ, số hạng đầu lớn hơn rất nhiều so với phần còn lại. Vậy sai phân bậc hai bằng $a^2$ nhân với đạo hàm bậc hai, đại lượng đo độ cong của đường cong.

@fig:weq-second-difference cho thấy điều này có nghĩa gì đối với lực. Trung điểm của dây cung nối hai hạt ngoài ở độ cao $(y_{j+1} + y_{j-1})/2$. Hạt giữa cao hơn nó một đoạn
$$ y_j - \frac{y_{j+1} + y_{j-1}}{2} = -\frac{1}{2}\,(y_{j+1} - 2y_j + y_{j-1}) . $$
Vậy hợp lực kéo $\kappa(y_{j+1} - 2y_j + y_{j-1})$ của hai liên kết luôn hướng từ hạt về phía dây cung. Trên một đoạn thẳng của chuỗi, hạt nằm trên dây cung và không chịu hợp lực nào, dù độ dốc là bao nhiêu. Ở chỗ chuỗi cong xuống, hạt nằm phía trên dây cung và bị kéo xuống. Ở chỗ chuỗi cong lên, hạt bị kéo lên. Một sợi dây căng chịu một lực sang bên chỉ ở chỗ nó bị cong.

::: figure fig:weq-second-difference {fig=m2-06-second-difference width=1}
(a) Ba hạt cạnh nhau trên một đường cong cong xuống, và dây cung của hai hạt ngoài. Độ lệch giữa hạt giữa và dây cung bằng trừ một nửa sai phân bậc hai. (b) Lực kéo của hai hạt bên cạnh lên hạt giữa, trên một đoạn thẳng và trên một đoạn cong lên. Hãy xem hợp lực hướng về đâu.
:::

## Phương trình sóng

Độ dịch chuyển của một sợi dây phụ thuộc vào hai biến: vị trí $x$ dọc theo dây và thời gian $t$. Ta viết nó là $y(x, t)$. Tốc độ biến thiên của nó theo $t$ tại một $x$ cố định là [đạo hàm riêng]{.idx} $\partial y/\partial t$ (math3:N2). Đó là vận tốc sang bên của đoạn dây tại $x$, và $\partial^2 y/\partial t^2$ là gia tốc của đoạn đó. Tốc độ biến thiên theo $x$ tại một $t$ cố định là $\partial y/\partial x$, độ dốc của sợi dây trong một ảnh chụp tức thời. Khi đó $\partial^2 y/\partial x^2$ đo độ cong của dây.

::: derivation der:weq-continuum (Từ chuỗi hạt đến phương trình sóng)
Viết @eq:weq-chain cho hạt tại $x = ja$, với $y_j(t) = y(x, t)$. Gia tốc của nó là $\partial^2 y/\partial t^2$, và theo @eq:weq-second-difference, sai phân bậc hai bằng $a^2\,\partial^2 y/\partial x^2$ cộng các số hạng chứa $a^4$ và bậc cao hơn. Chia cả hai vế cho $a$:
$$ \frac{m}{a}\,\frac{\partial^2 y}{\partial t^2} = \kappa a\,\left(\frac{\partial^2 y}{\partial x^2} + \frac{a^2}{12}\,\frac{\partial^4 y}{\partial x^4} + \dots\right) . $$
Trong giới hạn liên tục, $m/a = \mu$ và $\kappa a$ giữ cố định, và các số hạng chứa $a^2$ và bậc cao hơn tiến tới không. Phần còn lại là
$$ \mu\,\frac{\partial^2 y}{\partial t^2} = \kappa a\,\frac{\partial^2 y}{\partial x^2} . $$
Chia cho $\mu$, và đặt $v^2 = \kappa a/\mu = \kappa a^2/m$.
:::

::: lean der:weq-continuum
Lean kiểm tra giới hạn trong phép suy ra này cho một hàm $y$ của $x$ có đạo hàm $y'$ tại mọi điểm, trong đó $y'$ có đạo hàm $y''$ tại $x$. Nó chỉ ra rằng $(y(x + a) - 2y(x) + y(x - a))/a^2$ tiến tới $y''(x)$ khi $a$ tiến tới $0$. Đây là giới hạn mà phép suy ra lấy từ @eq:weq-second-difference. Lean dùng quy tắc l'Hôpital của Mathlib, và không cần đạo hàm bậc bốn. Chuỗi hạt và bước chuyển sang $\mu$ và $\kappa a$ không có trong Lean.
:::

::: definition def:weq-wave-equation (Phương trình sóng)
**Phương trình sóng** một chiều là
$$ \frac{\partial^2 y}{\partial t^2} = v^2\,\frac{\partial^2 y}{\partial x^2} . $$ {#eq:weq-wave}
Hằng số $v$ là một tốc độ. Với chuỗi hạt trong giới hạn liên tục của nó, $v = a\sqrt{\kappa/m} = \sqrt{\kappa a/\mu}$.
:::

Hãy kiểm tra đơn vị: $\partial^2 y/\partial t^2$ tính bằng $\mathrm{m/s^2}$ và $\partial^2 y/\partial x^2$ tính bằng $1/\mathrm{m}$, nên $v^2$ tính bằng $\mathrm{m^2/s^2}$. @sec:weq-dalembert chỉ ra rằng $v$ là tốc độ mà mọi hình dạng chuyển động dọc theo sợi dây. Hãy đọc phương trình như định luật 2 Newton, từng đoạn một: gia tốc của mỗi đoạn tỉ lệ với độ cong của sợi dây tại đoạn đó. Chương 13 của E1 đã tìm ra cùng phương trình này cho điện trường của một sóng ánh sáng (@eq:emw-wave-1d), với $z$ thay cho $x$ và $c$ thay cho $v$. Vật lí ở đó khác, nhưng các nghiệm thì giống nhau.

## Giới hạn sóng dài của hệ thức tán sắc

Chương 5 đã tìm ra rằng một sóng điều hòa có số sóng $k$ truyền trên chuỗi với tần số góc
$$ \omega = 2\sqrt{\frac{\kappa}{m}}\,\left|\sin\frac{ka}{2}\right| , $$
với $|k| \le \pi/a$. Với một bước sóng $\lambda = 2\pi/k$ dài bằng nhiều khoảng cách, $ka$ nhỏ và $\sin(ka/2) \approx ka/2$. Khi đó $\omega \approx a\sqrt{\kappa/m}\;k = vk$: hệ thức tán sắc trở thành một đường thẳng qua gốc tọa độ. @sec:weq-harmonic chỉ ra rằng $\omega = vk$ là hệ thức tán sắc của phương trình sóng, với mọi $k$. Vậy chuỗi hạt và sợi dây khớp nhau với sóng dài, và chỉ với sóng dài.

@fig:weq-chain-dispersion (a) cho thấy các đường cong của những chuỗi mịn hơn bám theo đường thẳng xa hơn thế nào. Tốc độ của các đỉnh sóng trên chuỗi là
$$ \frac{\omega}{k} = v\,\frac{\sin(ka/2)}{ka/2} \approx v\left(1 - \frac{(ka)^2}{24}\right) , $$ {#eq:weq-chain-speed}
trong đó bước cuối dùng $\sin u \approx u - u^3/6$ với $u$ nhỏ. Sóng trên chuỗi chậm hơn sóng trên sợi dây. Với $\lambda = 10a$, $ka = 2\pi/10 = 0{,}628$, và phần thiếu hụt là $(0{,}628)^2/24 = 0{,}0164$, tức 1,6 phần trăm. Với $\lambda = 20a$ nó nhỏ hơn bốn lần, 0,41 phần trăm. Một sóng trải dài mười hạt hoặc hơn đã chuyển động gần như trên một sợi dây.

::: figure fig:weq-chain-dispersion {fig=m2-06-chain-dispersion width=1}
(a) Hệ thức tán sắc của các chuỗi có khoảng cách $a$, $a/2$ và $a/4$ và cùng $v$, mỗi đường tới hết miền của nó, và đường thẳng $\omega = vk$ của sợi dây (nét đứt). (b) Tốc độ $\omega/k$ của một sóng điều hòa trên một chuỗi, tính theo phần của $v$, theo $a/\lambda$. Hãy nhìn đường cong rời khỏi 1 chậm thế nào.
:::

Một xung là tổng của các sóng điều hòa có nhiều bước sóng (Chương 9 chỉ ra cách làm). Trên một chuỗi, các sóng ngắn trong nó chuyển động chậm hơn các sóng dài, nên xung thay đổi hình dạng khi nó chạy. @fig:weq-chain-pulse cho thấy kết quả. Trên chuỗi thưa, xung thấp đi và để lại một dãy gợn sóng ngắn phía sau. Trên chuỗi dày, nó gần như giống trên sợi dây. Chương 10 nghiên cứu sự lan rộng này, được gọi là [tán sắc]{.idx}.

::: figure fig:weq-chain-pulse {fig=m2-06-chain-pulse width=1}
Một xung trơn có nửa bề rộng $w$ sau khi nó đi được quãng đường $10w$, trên một chuỗi thưa có khoảng cách $a = w$ và trên một chuỗi dày có $a = w/4$, tính từng hạt một từ @eq:weq-chain. Đường cong nét đứt là cùng xung đó trên một sợi dây. Hãy so sánh độ cao của mỗi xung với đường cong nét đứt, và nhìn phía sau xung trên chuỗi thưa.
:::

::: simulation sim:weq-chain (Các mode của một chuỗi N hạt) {sim=chain}
Chương trình `sims/M2/chain` tìm các mode chuẩn của một chuỗi $N$ hạt có hai đầu cố định. Nó lấy các trị riêng của ma trận của chuỗi bằng các [phép quay Jacobi]{.idx key="phép quay Jacobi"}, và nó khớp với công thức chính xác của Chương 5 tới $3 \times 10^{-14}$ của $\sqrt{\kappa/m}$. Một sợi dây có cùng chiều dài $L = (N + 1)a$, cùng khối lượng và cùng lực căng có các mode $\omega_n = n\pi v/L$ (Chương 8 suy ra chúng). Với mode 1, tỉ số của chuỗi so với sợi dây là 0,97450 với $N = 3$, 0,99660 với $N = 10$ và 0,99984 với $N = 50$. Với mode 3, nó là 0,78421, 0,96969 và 0,99858. Hình dạng các mode của chuỗi là các hình sin của sợi dây, lấy tại các hạt.
:::

@fig:weq-chain-sim vẽ các số này. Mode $n$ có $n$ nửa bước sóng trên sợi dây, nên $ka = n\pi/(N + 1)$, và @eq:weq-chain-speed dự đoán tỉ số $1 - (n\pi/(N + 1))^2/24$. Với $N = 10$ và $n = 1$, nó bằng $1 - (\pi/11)^2/24 = 0{,}99660$, giá trị của chương trình. Mode 3 có số sóng gấp ba, nên phần thiếu hụt của nó lớn gấp chín lần. Chuỗi hạt là một sợi dây đối với các mode dài của nó. Các mode ngắn của nó không bao giờ đạt tới sợi dây: mode cao nhất của một chuỗi ở gần $2\sqrt{\kappa/m}$, trong khi một sợi dây có các mode với mọi tần số.

::: figure fig:weq-chain-sim {fig=m2-06-chain-sim width=0.65}
Tần số của mode 1 và mode 3 của một chuỗi $N$ hạt, tính theo phần của tần số của cùng các mode đó của sợi dây, từ `sims/M2/chain`. Các đường cong nét đứt là @eq:weq-chain-speed với $ka = n\pi/(N + 1)$. Hãy xem mode 1 đạt giá trị của sợi dây sớm hơn mode 3 bao nhiêu.
:::

::: example ex:weq-crystal (Một thanh thép có phải là một sợi dây của các nguyên tử không?)
Các nguyên tử của một thanh thép cách nhau khoảng $a = \qty{0.25}{nm}$, và âm truyền dọc theo thanh với tốc độ khoảng \qty{5.0}{km/s} (@sec:weq-string tìm ra giá trị này). (a) Tìm bước sóng của một âm \qty{1000}{Hz} trong thanh, và phần thiếu hụt của @eq:weq-chain-speed. (b) Tìm tần số mà tại đó bước sóng bằng mười khoảng cách, để chuỗi chậm 1,6 phần trăm.

*Lời giải.* (a) Bước sóng là $\lambda = v/f = (\qty{5.0e3}{m/s})/(\qty{1000}{Hz}) = \qty{5.0}{m}$. Khi đó $ka = 2\pi a/\lambda = 2\pi \times (\qty{0.25e-9}{m})/(\qty{5.0}{m}) = 3{,}1 \times 10^{-10}$, và phần thiếu hụt là $(ka)^2/24 = 4 \times 10^{-21}$. Không phép đo nào phát hiện được nó. (b) Bước sóng $10a = \qty{2.5}{nm}$ cần $f = v/\lambda = (\qty{5.0e3}{m/s})/(\qty{2.5e-9}{m}) = \qty{2.0e12}{Hz}$.

*Kiểm tra.* Các tần số $10^{12}$ héc là tần số của các dao động nhiệt của các nguyên tử trong một chất rắn. Vậy các nguyên tử có vai trò đối với nhiệt trong một chất rắn, và môi trường liên tục là một mô hình tốt cho mọi âm mà ta nghe được.
:::

::: check chk:weq-continuum
1. Một sợi dây xâu hạt có một hạt sau mỗi \qty{2.0}{cm}. Tìm bước sóng ngắn nhất mà với nó một sóng trên dây có tốc độ sai khác không quá 1,6 phần trăm so với tốc độ trên một sợi dây trơn có cùng $\mu$ và $F_\mathrm{T}$. Sóng trên các hạt nhanh hơn hay chậm hơn?
2. Đường cong $y = x^3$ đi qua ba hạt tại $x = 1 - a$, $1$ và $1 + a$. Tìm chính xác sai phân bậc hai, và so sánh nó với $a^2 y''(1)$.
3. Trong giới hạn liên tục, các hạt nhẹ đi và các liên kết cứng thêm. Vì sao tốc độ $v = a\sqrt{\kappa/m}$ không tiến tới không hoặc tới vô cùng?
:::

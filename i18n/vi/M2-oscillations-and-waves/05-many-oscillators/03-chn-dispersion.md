---
title: Hệ thức tán sắc của một mạng
source: content/M2-oscillations-and-waves/05-many-oscillators/03-chn-dispersion.md
source_hash: "27e7c12c"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy trở lại với năm đai ốc trên sợi dây chun căng giữa hai chiếc ghế. Khi bạn lắc đầu dây nhanh hơn, dạng ổn định tiếp theo có nhiều vòm hơn, và mỗi vòm ngắn hơn. Mỗi tần số có bước sóng riêng. Trong mục này, ta viết @eq:chn-omega-n thành một quy tắc nối hai đại lượng đó. Quy tắc này không phụ thuộc vào chiều dài của chuỗi hay vào hai đầu của nó. Vì vậy các mode của mọi chuỗi có cùng các vật nặng và cùng các lò xo nằm trên một đường cong, và đường cong này cho ta biết một chuỗi có thể truyền những sóng nào.

## Số sóng

Vật $j$ nằm tại $x_j = ja$, và chuỗi có chiều dài $L = (N + 1)a$. Vậy dạng @eq:chn-sine-shape của mode $n$ là
$$ u_{nj} = \sin kx_j, \qquad k = \frac{n\pi}{L} = \frac{n\pi}{(N + 1)a}. $$ {#eq:chn-k-n}
Mode $n$ là một đường sin với $n$ nửa sóng trên chiều dài $L$, nên bước sóng của nó là $\lambda_n = 2L/n$, và $k = 2\pi/\lambda_n$.

::: definition def:chn-wave-number (Số sóng)
**Số sóng** của một đường sin trong không gian có bước sóng $\lambda$ là
$$ k = \frac{2\pi}{\lambda}. $$
Nó là độ thay đổi pha trên mỗi mét dọc theo đường cong, tính bằng radian trên mét (rad/m).
:::

Số sóng có vai trò đối với không gian như tần số góc đối với thời gian. Một hàm côsin $\cos\omega t$ đi qua $\omega$ radian pha trong một giây, và $\sin kx$ đi qua $k$ radian trong một mét. Số $k$ lớn nghĩa là sóng ngắn. @fig:chn-wave-number đánh dấu $k$ và $\lambda$ trên một mode.

::: figure fig:chn-wave-number {fig=m2-05-wave-number width=1}
Mode 3 của một chuỗi mười vật nặng, tại một thời điểm. Các chấm là các vật, và đường cong đi qua chúng là $\sin kx$ với $k = 3\pi/L$. Một bước sóng $\lambda = 2L/3$ được đánh dấu, và pha $kx$ tăng thêm $ka$ từ một vật sang vật tiếp theo.
:::

## Hệ thức tán sắc

Góc $\theta = n\pi/(N + 1)$ của @der:chn-sine-modes là $ka$, bước pha từ một vật sang vật tiếp theo. Vậy @eq:chn-omega-n là
$$ \omega = 2\omega_0\left|\sin\frac{ka}{2}\right|, \qquad \omega_0 = \sqrt{\frac{\kappa}{m}}. $$ {#eq:chn-dispersion}
Dấu giá trị tuyệt đối giữ cho $\omega$ dương khi @sec:chn-symmetry dùng $k$ âm cho các sóng truyền sang trái.

::: definition def:chn-dispersion-relation (Hệ thức tán sắc)
**Hệ thức tán sắc** của một môi trường cho tần số góc $\omega$ của các sóng trong môi trường đó như một hàm của số sóng $k$ của chúng.
:::

@eq:chn-dispersion đúng với mọi [sóng sin trên chuỗi]{.idx key="chuỗi hạt!tán sắc của"}, không chỉ với các mode của một chiều dài. Nó chứa $\kappa$, $m$ và $a$, nhưng không chứa $N$ hay $L$. Hai đầu chỉ quyết định những số sóng nào vừa khít: một chuỗi có hai đầu cố định có các mode tại $k = n\pi/L$. @fig:chn-dispersion vẽ đường cong, với năm mode của một chuỗi năm vật nặng nằm trên nó.

::: figure fig:chn-dispersion {fig=m2-05-dispersion width=0.9}
Hệ thức tán sắc @eq:chn-dispersion của một chuỗi, $\omega/\omega_0$ theo $ka$ từ 0 đến $\pi$. Các chấm là năm mode của một chuỗi năm vật nặng, tại $ka = n\pi/6$. Đường nét đứt $\omega = vk$ của các sóng dài tách khỏi đường cong khi $k$ lớn. Đường nằm ngang đánh dấu tần số cắt $2\omega_0$, và đường thẳng đứng đánh dấu biên $k = \pi/a$.
:::

Tên gọi này bắt nguồn từ quang học. Thủy tinh [tán sắc]{.idx} ánh sáng trắng thành các màu, vì các sóng ánh sáng có bước sóng khác nhau truyền qua thủy tinh với tốc độ khác nhau. @sec:dsp-packets cho thấy rằng sóng trên mọi môi trường có hệ thức tán sắc không phải là một đường thẳng đều tản ra theo cùng một cách.

## Sóng dài

Với một sóng dài bằng nhiều khoảng cách, $ka$ nhỏ, và $\sin(ka/2) \approx ka/2$. Khi đó @eq:chn-dispersion là một đường thẳng:
$$ \omega \approx vk, \qquad v = a\sqrt{\frac{\kappa}{m}}. $$ {#eq:chn-long-wave}
Các đỉnh của một sóng sin chuyển động với tốc độ $\omega/k$, nên mọi [sóng dài]{.idx key="chuỗi hạt!sóng dài trên"} chuyển động với cùng một tốc độ $v$. Với sợi dây xâu hạt, $\kappa = F_\mathrm{T}/a$ và khối lượng trên một đơn vị dài là $\mu = m/a$, nên $v = a\sqrt{F_\mathrm{T}/(am)} = \sqrt{F_\mathrm{T}/\mu}$, tốc độ trên một sợi dây trơn (@eq:weq-speed). Một sóng dài không cảm nhận được các hạt. @sec:weq-continuum cho $a$ tiến tới không và tìm ra phương trình sóng của sợi dây.

::: example ex:chn-ten-nuts (Mười đai ốc ở 20 N)
Mười đai ốc \qty{10}{g} được buộc cách nhau \qty{10}{cm} trên một sợi dây có lực căng \qty{20}{N}, giữa hai cột cách nhau \qty{1.10}{m}. Tìm tốc độ của các sóng dài, tần số của các mode 1 và 10, và tần số cao nhất mà sợi dây có thể truyền.

*Ước lượng.* Sợi dây có $\mu = \qty{0.10}{kg/m}$, nên các sóng dài chuyển động với tốc độ khoảng $\sqrt{\qty{20}{N}/\qty{0.10}{kg/m}} = \qty{14}{m/s}$, và mode 1 có $f_1 \approx v/(2L) = \qty{6.4}{Hz}$.

*Lời giải.* $\kappa = F_\mathrm{T}/a = \qty{200}{N/m}$ và $\omega_0 = \sqrt{\qty{200}{N/m}/\qty{0.010}{kg}} = \qty{141.4}{rad/s}$. Vậy $v = a\omega_0 = \qty{14.1}{m/s}$. Hai đầu cố định, và @eq:chn-omega-n với $N = 10$ cho
$$ f_1 = \frac{\omega_0}{\pi}\sin\frac{\pi}{22} = \qty{6.41}{Hz}, \qquad f_{10} = \frac{\omega_0}{\pi}\sin\frac{10\pi}{22} = \qty{44.6}{Hz}. $$
Một sợi dây trơn có cùng khối lượng trên một đơn vị chiều dài sẽ cho $f_1 = \qty{6.43}{Hz}$ và $f_{10} = 10f_1 = \qty{64.3}{Hz}$. Tần số cao nhất là $2\omega_0/(2\pi) = \qty{45.0}{Hz}$. Mode 10 thấp hơn nó \qty{1}{\%}.
:::

@fig:chn-long-wave đặt các tần số của sợi dây này cạnh các tần số của sợi dây trơn. Các mode thấp của hai sợi dây khớp nhau, còn các mode cao của chuỗi rơi xuống dưới đường thẳng của sợi dây trơn. Chương trình `chain` cho tỉ số $\omega_1/(\pi v/L)$ bằng 0,97450 với ba vật nặng, 0,99660 với mười và 0,99984 với năm mươi. Vậy một chuỗi có nhiều vật nặng hơn trên cùng chiều dài thì gần một sợi dây hơn.

::: figure fig:chn-long-wave {fig=m2-05-long-wave width=1 interactive=chn-dispersion-limit}
(a) Các tần số $f_n$ của mười đai ốc trong @ex:chn-ten-nuts (chấm) và của một sợi dây trơn có cùng chiều dài, khối lượng trên một đơn vị chiều dài và lực căng (vòng tròn rỗng trên đường thẳng $nv/(2L)$). Đường nét đứt đánh dấu tần số cao nhất, \qty{45.0}{Hz}. (b) Tỉ số $\omega_1/(\pi v/L)$ theo $N$ từ chương trình `chain`, cho các chuỗi có cùng chiều dài: nó tăng dần về 1. Trên trang web, một thanh trượt tăng $N$ với chiều dài giữ cố định.
:::

## Tần số cắt

Hàm sin trong @eq:chn-dispersion không bao giờ lớn hơn 1, nên không sóng nào trên chuỗi có tần số lớn hơn $2\omega_0$.

::: definition def:chn-cut-off (Tần số cắt)
**Tần số cắt** của một chuỗi gồm các vật nặng $m$ và các lò xo $\kappa$ là tần số góc cao nhất của các sóng trên chuỗi,
$$ \omega_\mathrm{max} = 2\sqrt{\frac{\kappa}{m}}. $$ {#eq:chn-cut-off}
:::

Hãy lắc đầu của một chuỗi dài nhanh hơn $\omega_\mathrm{max}$, và [chuyển động không truyền đi]{.idx key="tần số cắt!lực cưỡng bức trên"}. Thử chuyển động $y_j = A(-r)^j\cos\omega t$, trong đó mỗi vật chuyển động ngược chiều với vật bên cạnh với biên độ bằng $r$ lần biên độ của vật đó. Khi đó @eq:chn-chain cho $-m\omega^2 = \kappa(-r - 2 - 1/r)$, hay
$$ \frac{\omega^2}{\omega_0^2} = 2 + r + \frac{1}{r}. $$
Vế phải ít nhất bằng 4, nên chuyển động này chỉ tồn tại tại tần số cắt hoặc trên nó. Trong hai nghiệm, nghiệm có $r < 1$ giảm dần khi ra xa đầu bị lắc. Tại $\omega = 2.5\,\omega_0$, $r + 1/r = 4.25$ và $r = 0.25$: mỗi vật dao động với biên độ bằng một phần tư biên độ của vật trước. @fig:chn-above-cutoff cho thấy điều này từ chương trình `chain`, trong đó đầu của một chuỗi 400 vật nặng được lắc.

::: figure fig:chn-above-cutoff {fig=m2-05-above-cutoff width=0.8}
Biên độ ở trạng thái ổn định của 12 vật đầu tiên của một chuỗi dài có đầu được lắc với biên độ 1, từ chương trình `chain`, theo thang logarit. Tại $\omega = \omega_0$ và $1.8\,\omega_0$, dưới tần số cắt, một sóng truyền đi và mọi vật dao động với biên độ 1. Tại $2.5\,\omega_0$, trên tần số cắt, biên độ giảm theo thừa số 0,25 từ mỗi vật sang vật tiếp theo, trên đường của công thức, cho đến vật 7, nơi nó bằng $6 \times 10^{-5}$. Xa hơn, chương trình chạm tới giới hạn độ chính xác của nó, nên hình bỏ qua các vật đó.
:::

Tần số cắt quyết định tần số cao nhất của âm trong một chất rắn. Các nguyên tử của một [tinh thể]{.idx key="tinh thể!dao động của"} là các vật nặng, và các lực giữa các nguyên tử kề nhau hoạt động như các lò xo.

::: example ex:chn-lattice (Tần số cao nhất của một tinh thể)
Một mô hình của một hàng nguyên tử có $m = \qty{1.0e-25}{kg}$, khoảng 60 lần khối lượng của một nguyên tử hiđrô, và $\kappa = \qty{10}{N/m}$. Tìm tần số cắt của nó.

*Ước lượng.* Một nguyên tử nhẹ trên một liên kết yếu chuyển động nhanh. Một nguyên tử trên một liên kết có $\sqrt{\kappa/m} = \sqrt{10^{26}}\,\mathrm{s^{-1}} = \qty{1e13}{rad/s}$.

*Lời giải.* @eq:chn-cut-off cho $\omega_\mathrm{max} = 2\sqrt{\qty{10}{N/m}/\qty{1.0e-25}{kg}} = \qty{2.0e13}{rad/s}$, và $f_\mathrm{max} = \omega_\mathrm{max}/(2\pi) = \qty{3.2e12}{Hz}$, khoảng 3 terahéc. Ánh sáng hồng ngoại có tần số cỡ này. Không sóng âm nào trong tinh thể có thể có tần số cao hơn, và tập C1 Vật lí chất rắn đo các tần số cắt như vậy trong các tinh thể thật.
:::

## Sự chồng phổ

Tại biên của đường cong, $k = \pi/a$, bước sóng là $2a$, và mỗi vật chuyển động ngược chiều với các vật bên cạnh. Đó là sóng ngắn nhất mà chuỗi có thể thể hiện. Có thể vẽ một đường sin có bước sóng ngắn hơn đi qua các vật, nhưng nó không cho điều gì mới. Một sóng có số sóng $k' = 2\pi/a - k$ có giá trị tại vật $j$ là
$$ \cos k'ja = \cos(2\pi j - kja) = \cos kja, $$
vì $\cos$ có chu kì $2\pi$. Hai sóng có cùng các độ dịch chuyển tại mọi vật, như @fig:chn-aliasing cho thấy, và vì vậy chúng là cùng một chuyển động của chuỗi. Tương tự, $k + 2\pi/a$ lặp lại $k$. Chỉ các số sóng từ 0 đến $\pi/a$ cho các chuyển động khác nhau. Các mode lặp lại của @sec:chn-sine-modes chính là hiệu ứng này.

::: definition def:chn-aliasing (Sự chồng phổ)
**Sự chồng phổ** là việc một sóng có số sóng lớn hơn $\pi/a$, chỉ được nhìn tại các điểm cách nhau một khoảng $a$, có cùng các giá trị như một sóng có $k$ giữa 0 và $\pi/a$.
:::

::: figure fig:chn-aliasing {fig=m2-05-aliasing width=1 interactive=chn-aliasing}
Hai đường côsin đi qua cùng các vật: bước sóng $4a$ (nét liền, $ka = \pi/2$) và bước sóng $4a/3$ (nét đứt, $ka = 3\pi/2$). Nhìn các vật thì không thể biết chúng mang sóng nào. Trên trang web, một thanh trượt dịch $k$ qua $\pi/a$, và các vật chuyển động như với số sóng nhỏ hơn.
:::

Vậy hệ thức tán sắc của một chuỗi chỉ cần khoảng $0 \le k \le \pi/a$. Chương 9 gặp cùng hiệu ứng này theo thời gian: một tín hiệu được [lấy mẫu]{.idx} với một tốc độ cố định không thể thể hiện các tần số lớn hơn một nửa tốc độ đó. Tại biên, các đỉnh sóng chuyển động với tốc độ $\omega/k = 2\omega_0 a/\pi = 0.637\,v$, nhưng dạng sóng này không mang năng lượng dọc theo chuỗi. @sec:dsp-chain tìm tốc độ của năng lượng từ độ dốc của đường cong.

::: check chk:chn-dispersion
Một chuỗi có $\omega_0 = \qty{100}{rad/s}$ và $a = \qty{2.0}{cm}$. (a) Tìm $\omega$ với $\lambda = \qty{40}{cm}$ và với $\lambda = \qty{4.0}{cm}$. (b) Bước sóng nào lớn hơn $2a$ cho cùng các độ dịch chuyển của các vật như $\lambda = \qty{3.0}{cm}$?
:::

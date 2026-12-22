---
title: Các mode là các đường sin
source: content/M2-oscillations-and-waves/05-many-oscillators/02-chn-sine-modes.md
source_hash: "dcc7368b"
translator: agent:e1ch02
reviewed_by: ""
---

Máy tính cho ta các mode của mọi chuỗi dưới dạng những dãy số. Nó không cho biết vì sao mode 1 là một vòm, hay vì sao mỗi mode đổi dấu nhiều hơn mode trước một lần. Với chuỗi đều có hai đầu cố định, ta có thể thấy vì sao, và tìm được mọi mode bằng tay. Ta đoán các dạng từ các chuỗi nhỏ, rồi chứng minh rằng dự đoán đúng với mọi $N$.

## Một dự đoán từ các chuỗi nhỏ

Chương 4 tìm được các dạng $(1, 1)$ và $(1, -1)$ cho hai vật nặng, và @ex:chn-three tìm được $(1, \sqrt2, 1)$, $(1, 0, -1)$ và $(1, -\sqrt2, 1)$ cho ba vật. Hãy so sánh bộ thứ hai với các giá trị của một hàm sin. Với $\theta = \pi/4$,
$$ \bigl(\sin\theta, \sin2\theta, \sin3\theta\bigr) = \bigl(0.707,\; 1,\; 0.707\bigr) = 0.707\,\bigl(1, \sqrt2, 1\bigr), $$
tức là mode 1. Với $\theta = 2\pi/4$, cùng ba giá trị sin đó là $(1, 0, -1)$, tức mode 2, và với $\theta = 3\pi/4$ chúng là $(0.707, -1, 0.707)$, tức mode 3. Với hai vật nặng, $\theta = \pi/3$ và $2\pi/3$ cho $(0.866, 0.866)$ và $(0.866, -0.866)$, hai mode của Chương 4. Vậy ta đoán rằng mode $n$ của một chuỗi $N$ vật nặng có dạng
$$ u_{nj} = \sin\frac{jn\pi}{N + 1}, \qquad j = 1, 2, \dots, N. $$ {#eq:chn-sine-shape}

Có thể hình dung dự đoán này bằng hình vẽ. Hãy vẽ đường cong $\sin(n\pi x/L)$ trên chiều dài $L = (N + 1)a$ của chuỗi. Nó bằng không ở cả hai bức tường, tại $x = 0$ và $x = L$, và nó có $n$ nửa sóng giữa hai tường. Vật $j$ nằm tại $x = ja$, nơi đường cong có giá trị $\sin(jn\pi/(N + 1))$. Vậy mỗi mode là một đường sin vừa khít với chuỗi, được đọc tại các vật. @fig:chn-shapes cho thấy mọi mode của các chuỗi có từ một đến năm vật nặng.

::: figure fig:chn-shapes {fig=m2-05-shapes width=1}
Mọi mode của các chuỗi có $N = 1$ đến 5 vật nặng với hai đầu cố định. Hàng $N$ có $N$ ô, cho các mode $n = 1$ đến $N$. Trong mỗi ô, các chấm là các độ dịch chuyển của @eq:chn-sine-shape, và đường cong mảnh là $\sin(n\pi x/L)$, đi qua các chấm và qua số không ở cả hai bức tường. Hãy nhìn dọc theo một cột: mode $n$ luôn có $n$ nửa sóng.
:::

## Chứng minh

::: derivation der:chn-sine-modes (Các vectơ sin là các mode)
Đặt $\theta = n\pi/(N + 1)$ và $u_j = \sin j\theta$ với $j = 0, 1, \dots, N + 1$. Trước hết là hai đầu. $u_0 = \sin 0 = 0$, và $u_{N+1} = \sin n\pi = 0$, nên dạng này thỏa mãn các điều kiện biên @eq:chn-fixed-ends.

Bây giờ đến các vật. [Tổng của hai hàm sin]{.idx key="tổng của hai hàm sin"} (Math 3.0 S23) là
$$ \sin(\alpha + \beta) + \sin(\alpha - \beta) = 2\sin\alpha\cos\beta. $$
Với $\alpha = j\theta$ và $\beta = \theta$, nó cho $u_{j+1} + u_{j-1} = 2\cos\theta\;u_j$. Vậy vế phải của @eq:chn-chain là
$$ \kappa\,(u_{j+1} - 2u_j + u_{j-1}) = -2\kappa\,(1 - \cos\theta)\,u_j = -4\kappa\sin^2\frac{\theta}{2}\;u_j, $$
vì $1 - \cos\theta = 2\sin^2(\theta/2)$. Thừa số nhân với $u_j$ như nhau với mọi vật. Theo ngôn ngữ ma trận, $\mathsf{K}\mathbf{u} = 4\kappa\sin^2(\theta/2)\,\mathbf{u}$. Vậy $\mathbf{u}$ là một vectơ riêng của $\mathsf{K}/m$, với trị riêng
$$ \omega^2 = \frac{4\kappa}{m}\sin^2\frac{n\pi}{2(N + 1)}. $$
Hai đầu chuỗi quy định giá trị của $\theta$: một vectơ sin với $\theta$ khác cũng thỏa mãn các phương trình của các vật, nhưng không thỏa mãn $u_{N+1} = 0$.
:::

@fig:chn-sine-identity vẽ bước quyết định của chứng minh. Tổng của hai giá trị bên cạnh $u_{j+1}$ và $u_{j-1}$ luôn bằng $2\cos\theta$ nhân với giá trị ở giữa $u_j$, dù $j$ là bao nhiêu.

::: figure fig:chn-sine-identity {fig=m2-05-sine-identity width=0.7}
Đường tròn đơn vị với ba bán kính ở các góc $(j - 1)\theta$, $j\theta$ và $(j + 1)\theta$. Độ cao của các đầu mút của chúng là $u_{j-1}$, $u_j$ và $u_{j+1}$. Hai bán kính ngoài cộng lại thành một vectơ dọc theo bán kính giữa, có độ dài $2\cos\theta$, nên $u_{j+1} + u_{j-1} = 2\cos\theta\,u_j$.
:::

Vậy các [tần số chuẩn]{.idx} của một chuỗi có hai đầu cố định là
$$ \omega_n = 2\omega_0\sin\frac{n\pi}{2(N + 1)}, \qquad \omega_0 = \sqrt{\frac{\kappa}{m}}, \qquad n = 1, 2, \dots, N. $$ {#eq:chn-omega-n}
Hãy kiểm tra nó với @ex:chn-three. Với $N = 3$, $2\sin(\pi/8) = 0.765$, $2\sin(2\pi/8) = 1.414$ và $2\sin(3\pi/8) = 1.848$, đúng ba giá trị từ định thức.

## Chỉ có N mode

Công thức dường như cho phép mọi số nguyên $n$, nhưng các số khác không cho mode mới nào. Với $n = 0$ và $n = N + 1$, mọi $u_j$ đều bằng không, tức là không có chuyển động. Với $n = 2(N + 1) - n'$,
$$ \sin\frac{j\,(2(N + 1) - n')\,\pi}{N + 1} = \sin\left(2j\pi - \frac{jn'\pi}{N + 1}\right) = -\sin\frac{jn'\pi}{N + 1}, $$
tức là mode $n'$ với dấu đổi ngược, và $n + 2(N + 1)$ lặp lại mode $n$. Vậy $n = 1$ đến $N$ cho mọi mode, đúng như định lí phổ nói. @sec:chn-dispersion cho thấy ý nghĩa của các lần lặp lại này.

Với năm vật nặng, @eq:chn-omega-n cho
$$ \frac{\omega_n}{\omega_0} = 2\sin 15^\circ,\; 2\sin 30^\circ,\; 2\sin 45^\circ,\; 2\sin 60^\circ,\; 2\sin 75^\circ = 0.518,\; 1,\; 1.414,\; 1.732,\; 1.932. $$
Chương trình `chain` tìm được 0,517638; 1,000000; 1,414214; 1,732051 và 1,931852 từ ma trận, trùng khớp đến mọi chữ số mà nó in ra.

::: example ex:chn-five-nuts (Năm đai ốc trên một sợi dây)
Năm đai ốc \qty{10}{g} được buộc cách nhau \qty{15}{cm} trên một sợi dây có lực căng \qty{6.0}{N}. Hai đầu dây buộc vào hai cột cách nhau \qty{90}{cm}. Tìm tần số của năm mode.

*Ước lượng.* Một sợi dây trơn có cùng khối lượng trên một đơn vị dài, $\mu = \qty{10}{g}/\qty{15}{cm} = \qty{0.067}{kg/m}$, truyền sóng với tốc độ $\sqrt{F_\mathrm{T}/\mu} = \qty{9.5}{m/s}$ (@eq:weq-speed). Mode thấp nhất của nó có nửa bước sóng trên \qty{0.90}{m}, nên $f_1 \approx \qty{9.5}{m/s}/\qty{1.8}{m} = \qty{5.3}{Hz}$.

*Lời giải.* Theo @eq:chn-string-kappa, $\kappa = \qty{6.0}{N}/\qty{0.15}{m} = \qty{40}{N/m}$, và $\omega_0 = \sqrt{\qty{40}{N/m}/\qty{0.010}{kg}} = \qty{63.2}{rad/s}$. Hai đầu cố định, nên @eq:chn-omega-n đúng với $N = 5$. Khi đó $f_n = \omega_n/(2\pi) = (\omega_0/\pi)\sin(n\pi/12)$, với $\omega_0/\pi = \qty{20.1}{Hz}$:
$$ f_1 = \qty{5.21}{Hz}, \quad f_2 = \qty{10.1}{Hz}, \quad f_3 = \qty{14.2}{Hz}, \quad f_4 = \qty{17.4}{Hz}, \quad f_5 = \qty{19.4}{Hz}. $$
Ước lượng của $f_1$ cao hơn \qty{1}{\%}. Các mode cao hơn nằm càng xa dưới các bội số $nf_1$ của sợi dây trơn: $f_5$ thấp hơn $5f_1$ \qty{25}{\%}.
:::

## Dạng của các mode cao

@fig:chn-modes-n10 cho thấy bốn mode của một chuỗi mười vật nặng. Mode 1 là nửa sóng sin, và mode 2 là một sóng trọn vẹn. Trong mode $N$, mỗi vật chuyển động ngược chiều với các vật bên cạnh. Đồng nhất thức $\sin(j\pi - x) = (-1)^{j+1}\sin x$ cho
$$ u_{Nj} = \sin\left(j\pi - \frac{j\pi}{N + 1}\right) = (-1)^{j+1}\sin\frac{j\pi}{N + 1}, $$
nên mode cao nhất là mode 1 trong đó cứ hai vật lại có một vật bị đổi dấu. Độ lớn các dao động theo vòm của mode 1. Đây là chuyển động nhanh nhất mà chuỗi có thể có, vì mỗi lò xo giãn một đoạn bằng tổng của hai độ dịch chuyển, chứ không phải hiệu của chúng.

::: figure fig:chn-modes-n10 {fig=m2-05-modes-n10 width=1 interactive=chn-modes}
Các mode 1, 2, 5 và 10 của một chuỗi mười vật nặng, dưới dạng các chấm tại các vật, với đường cong $\sin(n\pi x/L)$ đi qua chúng. Trong mode 10, đường cong cắt trục giữa mỗi cặp vật, và các chấm nằm trên vòm nét đứt của mode 1, với dấu đổi từ vật này sang vật kia. Trên trang web, các thanh trượt chọn $N$ và $n$, và các vật nặng chuyển động theo mode.
:::

@fig:chn-omega-n vẽ các tần số của các chuỗi 5, 10 và 50 vật nặng theo $n/(N + 1)$. Mọi điểm nằm trên một đường cong, $2\sin(\pi x/2)$ với $x = n/(N + 1)$. Các mode thấp nằm gần đường thẳng đi qua gốc, nên tần số của chúng gần bằng $n$ lần $\omega_1$, như với một sợi dây. Các mode cao dồn lại bên dưới đỉnh của đường cong tại $2\omega_0$. Không mode nào của bất kì chuỗi nào nằm trên đỉnh đó.

::: figure fig:chn-omega-n {fig=m2-05-omega-n width=0.8}
Các tần số chuẩn $\omega_n/\omega_0$ của các chuỗi $N = 5$ (chấm lớn), 10 (vòng tròn rỗng) và 50 (chấm nhỏ), theo $n/(N + 1)$. Đường liền là $2\sin(\pi x/2)$, và đường nét đứt là tiếp tuyến của nó tại gốc, $\pi x$. Đỉnh của đường cong, $2\omega_0$, như nhau với mọi chuỗi.
:::

::: check chk:chn-four
Một chuỗi bốn vật nặng có hai đầu cố định. (a) Viết dạng của mode 2 bằng @eq:chn-sine-shape, và cho biết nó đổi dấu bao nhiêu lần. (b) Tìm $\omega_2/\omega_0$, và dùng hàng của vật 1 trong @eq:chn-chain để kiểm tra rằng dạng và tần số khớp với nhau.
:::

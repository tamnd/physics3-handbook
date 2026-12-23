---
title: Hằng số Stefan từ định luật Planck
source: content/Q1-modern-physics/03-heat-radiation/05-bbr-integrals.md
source_hash: "6572682b"
translator: agent
reviewed_by: ""
---

Định luật Stefan và định luật dịch chuyển Wien đến từ các phép đo, với các hằng số $\sigma$ và $b$ mà nhiệt động lực học không cho được (@sec:bbr-stefan-wien). Định luật Planck cho cả hai từ $h$, $k_\mathrm{B}$ và $c$. Mục này làm hai phép tính, một tích phân và một nghiệm, và đếm các photon trong một hốc.

## Độ chói toàn phần

Độ trưng của một vật đen là $\pi$ nhân với độ chói của nó, cộng trên mọi tần số (@sec:bbr-black-body):
$$
M = \pi\int_0^\infty B_\nu\,\mathrm{d}\nu = \frac{2\pi h}{c^2}\int_0^\infty\frac{\nu^3\,\mathrm{d}\nu}{e^{h\nu/(k_\mathrm{B}T)} - 1}.
$$
Với $x = h\nu/(k_\mathrm{B}T)$, $\nu = (k_\mathrm{B}T/h)x$ và $\mathrm{d}\nu = (k_\mathrm{B}T/h)\,\mathrm{d}x$, nên
$$
M = \frac{2\pi k_\mathrm{B}^4T^4}{h^3c^2}\int_0^\infty\frac{x^3\,\mathrm{d}x}{e^{x} - 1}.
$$ {#eq:bbr-total}
Nhiệt độ ra khỏi tích phân dưới dạng $T^4$. Đây là định luật Stefan, giờ với một con số ở phía trước, diện tích của @fig:bbr-integrand.

::: figure fig:bbr-integrand {fig=q1-03-integrand width=0.8}
Hàm dưới dấu tích phân $x^3/(e^{x} - 1)$ theo $x = h\nu/(k_\mathrm{B}T)$. Diện tích được tô dưới đường cong, kéo đến vô cùng, là $\pi^4/15 = 6{,}494$. Đỉnh ở $x = 2{,}821$, đỉnh của $B_\nu$.
:::

::: derivation der:bbr-zeta-four (Tích phân của x mũ ba chia cho e mũ x trừ 1)
Với $x > 0$, $1/(e^{x} - 1) = e^{-x}/(1 - e^{-x}) = \sum_{n=1}^{\infty}e^{-nx}$, một cấp số nhân có công bội $e^{-x} < 1$. Mọi số hạng đều dương, nên tổng và tích phân có thể đổi chỗ cho nhau (math3:N1):
$$
\int_0^\infty\frac{x^3\,\mathrm{d}x}{e^{x} - 1} = \sum_{n=1}^{\infty}\int_0^\infty x^3e^{-nx}\,\mathrm{d}x = \sum_{n=1}^{\infty}\frac{6}{n^4} = 6\zeta(4) = \frac{\pi^4}{15}.
$$
Tích phân của $x^3e^{-nx}$ là $3!/n^4$, nhờ ba lần tích phân từng phần. Euler đã tìm ra giá trị $\zeta(4) = \sum 1/n^4 = \pi^4/90$.
:::

Vậy $M = \sigma T^4$ với
$$
\sigma = \frac{2\pi^5k_\mathrm{B}^4}{15h^3c^2}.
$$ {#eq:bbr-sigma}
Với các giá trị chính xác của $h$, $k_\mathrm{B}$ và $c$, đây là $\const{sigma}$, giá trị của @eq:bbr-stefan. Từ năm 2019 hệ SI cố định $h$ và $k_\mathrm{B}$, nên $\sigma$ là chính xác. Trước năm 2019, $\sigma$ mang độ bất định của $k_\mathrm{B}$ đo được. Mật độ năng lượng của hốc là $u = 4M/c = aT^4$ với $a = 4\sigma/c = 8\pi^5k_\mathrm{B}^4/(15h^3c^3)$, hệ thức mà Planck đã dùng trong @ex:bbr-planck-numbers.

::: theorem thm:bbr-sigma (Hằng số Stefan-Boltzmann từ định luật Planck) {lean="none: the integral is a Lean target of Q1 with hasSum_zeta_four of Mathlib; it is not written yet"}
Nếu độ chói của một vật đen là @eq:bbr-planck-nu ở mọi tần số, thì độ trưng của nó là $\sigma T^4$ với $\sigma = 2\pi^5k_\mathrm{B}^4/(15h^3c^2)$.
:::

## Các đỉnh

Hằng số Wien đến từ vị trí của đỉnh, nơi độ dốc của đường cong bằng không. Vậy đỉnh của $B_\lambda$ ở chỗ $\mathrm{d}B_\lambda/\mathrm{d}\lambda = 0$. Với $x = hc/(\lambda k_\mathrm{B}T)$, ở một $T$ cố định @eq:bbr-planck-lambda là một hằng số nhân với $x^5/(e^{x} - 1)$. Đạo hàm của nó theo $x$ bằng 0 khi $5(e^{x} - 1) = x\,e^{x}$, hay
$$
x = 5(1 - e^{-x}).
$$ {#eq:bbr-root-five}
Với $B_\nu$, một hằng số nhân với $x^3/(e^{x} - 1)$, cùng các bước đó cho $x = 3(1 - e^{-x})$. Không phương trình nào có nghiệm ở dạng đóng. Vẽ cả hai vế, @fig:bbr-roots: đường thẳng $y = x$ cắt đường cong $5(1 - e^{-x})$ tại $x = 0$ và tại một điểm gần 5.

::: figure fig:bbr-roots {fig=q1-03-roots width=0.8}
Đường thẳng $y = x$ và các đường cong $y = 3(1 - e^{-x})$ và $y = 5(1 - e^{-x})$. Mỗi đường cong cắt đường thẳng tại $x = 0$ và một lần nữa, tại $2{,}821$ và $4{,}965$.
:::

::: example ex:bbr-newton-root (Nghiệm bằng phương pháp Newton)
Giải $f(x) = x - 5(1 - e^{-x}) = 0$ bằng phương pháp Newton từ $x_0 = 5$, và tìm $b$.

Với $f'(x) = 1 - 5e^{-x}$, mỗi bước là $x_{k+1} = x_k - f(x_k)/f'(x_k)$. Các bước cho $4{,}965136$, $4{,}9651142$ và $4{,}965114232$. Số chữ số đúng tăng khoảng gấp đôi sau mỗi bước (math3:N1). Khi đó $\lambda_\mathrm{max}T = hc/(4{,}965114\,k_\mathrm{B}) = \qty{2.897772e-3}{m K}$, tức là $\const{b}$. Với $x = 3(1 - e^{-x})$ nghiệm là $2{,}821439$, nên $\nu_\mathrm{max} = 2{,}821439\,k_\mathrm{B}T/h = \qty{5.879e10}{Hz/K} \times T$.
:::

Hai đỉnh ở hai giá trị khác nhau của $x$, $4{,}965$ và $2{,}821$. Vì thế các đỉnh của $B_\lambda$ và $B_\nu$ rơi vào các bước sóng khác nhau (@sec:bbr-stefan-wien). Tỉ số $4{,}965/2{,}821 = 1{,}760$ là tỉ số $1{,}76$ của @ex:bbr-cmb-peaks.

## Các photon trong một hốc

Chương 4 cho thấy năng lượng của ánh sáng đi theo từng photon có năng lượng $h\nu$. Khi đó số photon trung bình trong một mode là $\bar{\varepsilon}/(h\nu) = 1/(e^{h\nu/(k_\mathrm{B}T)} - 1)$, và số photon trong một đơn vị thể tích là
$$
n = \int_0^\infty\frac{g(\nu)\,\mathrm{d}\nu}{e^{h\nu/(k_\mathrm{B}T)} - 1} = 8\pi\left(\frac{k_\mathrm{B}T}{hc}\right)^3\int_0^\infty\frac{x^2\,\mathrm{d}x}{e^{x} - 1} = 16\pi\zeta(3)\left(\frac{k_\mathrm{B}T}{hc}\right)^3,
$$ {#eq:bbr-photon-number}
với $\zeta(3) = 1{,}2021$; tích phân bằng $2\zeta(3)$ theo các bước của @der:bbr-zeta-four. Năng lượng trung bình của một photon là $u/n = 2{,}701\,k_\mathrm{B}T$.

::: example ex:bbr-cmb-photons (Các photon của bức xạ nền trong một cái đê khâu)
Có bao nhiêu photon của bức xạ nền, ở $T = \qty{2.72548}{K}$, trong $\qty{1}{cm^3}$?

$k_\mathrm{B}T/(hc) = \qty{189.43}{m^-1}$, và @eq:bbr-photon-number cho $n = \qty{4.107e8}{m^-3}$, tức là 411 photon trong mỗi xentimét khối.
:::

::: check chk:bbr-integrals
1. Số photon trong một đơn vị thể tích của một hốc tăng theo thừa số nào khi nhiệt độ của nó tăng gấp đôi?
2. Vì sao các phương trình cho hai đỉnh chỉ khác nhau ở thừa số 5 hay 3?
3. Viết $\sigma$ theo $h$, $k_\mathrm{B}$ và $c$, và kiểm tra đơn vị của nó.
:::

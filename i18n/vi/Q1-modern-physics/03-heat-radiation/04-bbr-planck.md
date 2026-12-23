---
title: Các lượng tử của Planck
source: content/Q1-modern-physics/03-heat-radiation/04-bbr-planck.md
source_hash: "2816220c"
translator: agent
reviewed_by: ""
---

Các số đọc của @tbl:bbr-rubens cần một định luật trở thành định luật Rayleigh-Jeans khi $x = c_2/(\lambda T)$ nhỏ và định luật Wien khi $x$ lớn. Ngày 19 tháng 10 năm 1900 Planck đề xuất một định luật như vậy, một công thức nối hai giới hạn [@planck1900a]. Nhưng một công thức khớp số liệu chưa phải là một lời giải thích. Ngày 14 tháng 12 năm 1900 ông đưa ra một phép suy ra với một giả thiết mới [@planck1900b]. Năng lượng của các dao động tử hấp thụ và phát ra ánh sáng đi theo từng bậc. Mục này trình bày phép suy ra ở dạng hiện đại ngắn gọn và so sánh định luật với các số đọc. Sau đó ta theo Planck từ các phép đo năm 1900 đến các giá trị đầu tiên của $h$, $k_\mathrm{B}$, hằng số Avogadro và điện tích electron.

## Một dao động tử có các bậc năng lượng

Chương 1 đã cho mỗi mode của hốc năng lượng trung bình $k_\mathrm{B}T$ (@sec:cri-cavity). Giá trị trung bình đó đến từ thừa số Boltzmann (@eq:cri-boltzmann) với một năng lượng có thể nhận mọi giá trị từ 0 trở lên. Giả thiết của Planck chỉ thay đổi các năng lượng được phép. Một dao động tử có tần số $\nu$, một mode của hốc hay một dao động tử trong thành hốc, chỉ có thể có các năng lượng
$$
E_n = nh\nu, \qquad n = 0, 1, 2, \ldots
$$ {#eq:bbr-levels}
trong đó $h$ là một hằng số mới của tự nhiên, **hằng số Planck**. Bậc $h\nu$ là **lượng tử năng lượng** của dao động tử. Ở trạng thái cân bằng tại nhiệt độ $T$, xác suất của mức $n$ tỉ lệ với $e^{-nh\nu/(k_\mathrm{B}T)}$, @fig:bbr-levels.

::: figure fig:bbr-levels {fig=q1-03-levels width=0.8 interactive=oscillator-levels}
Các mức $0, h\nu, 2h\nu, \ldots$ của một dao động tử, với xác suất của mỗi mức là độ dài của một thanh, cho $h\nu = k_\mathrm{B}T$ (trái) và $h\nu = 3k_\mathrm{B}T$ (phải). Đường nét đứt là năng lượng trung bình $\bar{\varepsilon}$. Khi bậc lớn so với $k_\mathrm{B}T$, gần như toàn bộ xác suất nằm ở mức thấp nhất. Trong bản động, bạn đặt $h\nu/(k_\mathrm{B}T)$ từ 0,2 đến 5. Đồ thị thứ hai cho $\bar{\varepsilon}/(k_\mathrm{B}T)$, đại lượng này tiến tới 1 khi bậc nhỏ.
:::

::: derivation der:bbr-mean-energy (Năng lượng trung bình của một dao động tử có các bậc)
Viết $y = h\nu/(k_\mathrm{B}T)$. Trọng số của các mức là $e^{-ny}$. Tổng của chúng là một cấp số nhân có công bội $e^{-y}$, nhỏ hơn 1 vì $y > 0$ (math3:N1):
$$
Z = \sum_{n=0}^{\infty}e^{-ny} = \frac{1}{1 - e^{-y}}.
$$
Năng lượng trung bình là tổng của $nh\nu$ nhân với trọng số, chia cho $Z$. Vì $\sum_n n\,e^{-ny} = -\mathrm{d}Z/\mathrm{d}y = e^{-y}/(1 - e^{-y})^2$,
$$
\bar{\varepsilon} = h\nu\,\frac{e^{-y}/(1 - e^{-y})^2}{1/(1 - e^{-y})} = \frac{h\nu\,e^{-y}}{1 - e^{-y}} = \frac{h\nu}{e^{y} - 1}.
$$
:::

Vậy năng lượng trung bình của một dao động tử có tần số $\nu$ ở nhiệt độ $T$ là
$$
\bar{\varepsilon} = \frac{h\nu}{e^{h\nu/(k_\mathrm{B}T)} - 1}.
$$ {#eq:bbr-mean-energy}

::: theorem thm:bbr-mean-energy (Năng lượng trung bình của một dao động tử lượng tử hóa) {lean="none: the Lean target of Q1 for this result, quantizedOscillator_meanEnergy in Physlib, is not written yet"}
Cho một dao động tử có các năng lượng $nh\nu$, $n = 0, 1, 2, \ldots$, với $h\nu > 0$. Cho mức $n$ có xác suất tỉ lệ với $e^{-nh\nu/(k_\mathrm{B}T)}$, với $T > 0$. Khi đó năng lượng trung bình là $h\nu/(e^{h\nu/(k_\mathrm{B}T)} - 1)$, và nó nhỏ hơn $k_\mathrm{B}T$.
:::

Khẳng định cuối suy ra từ $e^{y} > 1 + y$ với $y > 0$: khi đó $y/(e^{y} - 1) < 1$. Khi $h\nu$ nhỏ so với $k_\mathrm{B}T$, $e^{y} - 1 \approx y$ và $\bar{\varepsilon} \to k_\mathrm{B}T$, giá trị cổ điển. Khi $h\nu$ lớn, $\bar{\varepsilon} \approx h\nu\,e^{-h\nu/(k_\mathrm{B}T)}$, và mode gần như không bao giờ được kích thích, @fig:bbr-mean-energy. Các bậc cắt bỏ các mode có tần số cao, và năng lượng của hốc trở nên hữu hạn.

::: figure fig:bbr-mean-energy {fig=q1-03-mean-energy width=0.8}
Năng lượng trung bình của một mode theo đơn vị $k_\mathrm{B}T$ theo $y = h\nu/(k_\mathrm{B}T)$: biểu thức $y/(e^{y} - 1)$ của Planck (đường cong) và giá trị cổ điển 1 (nét đứt). Tại $y = 1$ mode có $0{,}58$ năng lượng cổ điển; tại $y = 5$ chỉ còn $0{,}034$.
:::

::: example ex:bbr-mode-energy (Năng lượng của một mode ở nhiệt độ phòng)
Tìm năng lượng trung bình của một mode của hốc tại $T = \qty{300}{K}$ theo đơn vị $k_\mathrm{B}T$. Tính cho ánh sáng lục bước sóng $\qty{500}{nm}$ và cho tia hồng ngoại bước sóng $\qty{30}{\micro m}$.

Với $\nu = c/\lambda$, $y = hc/(\lambda k_\mathrm{B}T) = c_2/(\lambda T)$. Với $\qty{500}{nm}$, $y = \qty{1.4388e-2}{m K}/(\qty{500e-9}{m} \times \qty{300}{K}) = 95{,}9$ và $\bar{\varepsilon}/(k_\mathrm{B}T) = y/(e^{y} - 1) = \qty{2.1e-40}{}$. Trên thực tế, một mode lục ở nhiệt độ phòng không chứa năng lượng nào, và vì thế một căn phòng tối. Với $\qty{30}{\micro m}$, $y = 1{,}599$ và $\bar{\varepsilon}/(k_\mathrm{B}T) = 0{,}405$, gần giá trị cổ điển.
:::

## Định luật Planck

Đặt năng lượng trung bình @eq:bbr-mean-energy vào chỗ của $k_\mathrm{B}T$ trong mật độ năng lượng của Chương 1 (@eq:cri-rayleigh-jeans): $u_\nu = g(\nu)\bar{\varepsilon}$ với $g(\nu) = 8\pi\nu^2/c^3$. Với @eq:bbr-b-u, độ chói của một vật đen là
$$
B_\nu(T) = \frac{2h\nu^3}{c^2}\,\frac{1}{e^{h\nu/(k_\mathrm{B}T)} - 1}.
$$ {#eq:bbr-planck-nu}
Đây là **định luật Planck**. Trên một đơn vị bước sóng, theo @eq:bbr-jacobian,
$$
B_\lambda(T) = \frac{2hc^2}{\lambda^5}\,\frac{1}{e^{hc/(\lambda k_\mathrm{B}T)} - 1}.
$$ {#eq:bbr-planck-lambda}

::: law law:bbr-planck (Định luật Planck) {evidence=xp:bbr-rubens-kurlbaum lean="none: a law of nature tested by measurement; its two limits are targets of the Lean list of Q1"}
Xét một hốc kín có thành ở trạng thái cân bằng nhiệt tại $T$. Bức xạ bên trong hốc, và bức xạ đi ra từ một lỗ nhỏ trên hốc, có độ chói phổ @eq:bbr-planck-nu, dù thành làm bằng vật liệu nào. Độ chói này như nhau theo mọi hướng và cho cả hai phân cực. Một bề mặt thực ở nhiệt độ $T$ phát ra độ chói này nhân với hệ số phát xạ của nó (@law:bbr-kirchhoff).
:::

## Hai giới hạn

Một định luật mới phải trùng với các định luật cũ ở nơi chúng đã đúng. Khi $x = hc/(\lambda k_\mathrm{B}T)$ nhỏ, $e^{x} - 1 \approx x$ và @eq:bbr-planck-lambda trở thành $2ck_\mathrm{B}T/\lambda^4$, định luật Rayleigh-Jeans @eq:bbr-rj-lambda. Khi $x$ lớn, $e^{x} - 1 \approx e^{x}$ và định luật trở thành định luật Wien @eq:bbr-wien-law với $c_1 = 2hc^2$ và $c_2 = hc/k_\mathrm{B}$. Vậy hằng số $c_2$ của Wien là $hc/k_\mathrm{B}$, và $h$ đặt thang cho biến $x$ của @sec:bbr-modes. Trong @fig:bbr-three-laws, ba định luật được vẽ trên các trục logarit.

::: figure fig:bbr-three-laws {fig=q1-03-three-laws width=1}
Độ chói trên một đơn vị bước sóng của một vật đen ở $\qty{5772}{K}$ theo định luật Planck (nét liền), định luật Rayleigh-Jeans (nét đứt) và định luật Wien (nét chấm), trên các trục logarit. Định luật Rayleigh-Jeans khớp ở bước sóng dài và tăng không giới hạn ở bước sóng ngắn. Định luật Wien khớp ở bước sóng ngắn và nằm thấp hơn ở bước sóng dài.
:::

Sai số của mỗi giới hạn chỉ phụ thuộc vào $x$. Định luật Rayleigh-Jeans lớn quá theo thừa số $(e^{x} - 1)/x$, bằng $1{,}10$ tại $x = 0{,}19$. Định luật Wien nhỏ quá theo thừa số $1 - e^{-x}$, bằng $0{,}90$ tại $x = 2{,}3$. Đây là các giới hạn 10 phần trăm trong @sec:bbr-modes.

## Định luật Planck so với các số đọc

Rubens và Kurlbaum so sánh các số đọc của họ với năm công thức trong chính bảng của họ [@rubens1901]. Định luật Wien lệch 49 tại $\qty{1773}{K}$ ($147{,}5$ so với số đọc $196{,}8$). Công thức của Planck tháng 10 năm 1900 lệch nhiều nhất $3{,}2$, tại $\qty{1773}{K}$, và lệch $1{,}3$ tại $\qty{85}{K}$. Trên thang của @eq:bbr-isochromat với $c_2$ ngày nay, định luật Planck cho $-22{,}47$ tại $\qty{85}{K}$, $30{,}21$ tại $\qty{523}{K}$ và $200{,}33$ tại $\qty{1773}{K}$. Các số đọc là $-20{,}6$, $31{,}0$ và $196{,}8$, @fig:bbr-planck-fit. Từ $\qty{293}{K}$ đến $\qty{1773}{K}$ nó khác đường thẳng Rayleigh-Jeans ít hơn 1, vì $x$ nhỏ ở đó. Chỉ các điểm lạnh phân biệt được hai định luật: tại $\qty{85}{K}$ đường thẳng cho $-28{,}0$ và định luật Planck cho $-22{,}5$, so với số đọc $-20{,}6$.

::: figure fig:bbr-planck-fit {fig=q1-03-planck-fit width=0.8}
Các số đọc của Rubens và Kurlbaum cho muối mỏ (chấm), như trong @fig:bbr-isochromat, cùng với định luật Planck trên cùng thang (nét liền) và đường thẳng Rayleigh-Jeans (nét đứt). Định luật Planck đi gần cả chín điểm; đường thẳng trượt khỏi điểm tại $\qty{85}{K}$.
:::

## Các con số của Planck

Định luật Planck có hai hằng số chưa biết, và cả hai phải lấy từ phép đo. Planck không làm khớp $h$ và $k_\mathrm{B}$ với các số đọc của Rubens và Kurlbaum. Ông lấy hai con số khác đã đo ở Berlin. Số thứ nhất là hằng số của định luật dịch chuyển Wien của Lummer và Pringsheim, $\lambda_\mathrm{max}T = \qty{0.294}{cm K}$. Số thứ hai là hằng số của mật độ năng lượng trong hốc từ các phép đo của Kurlbaum, $a = \qty{7.061e-16}{J m^-3 K^-4}$ [@planck1901]. Từ @eq:bbr-planck-lambda, @sec:bbr-integrals suy ra $\lambda_\mathrm{max}T = hc/(4{,}965\,k_\mathrm{B})$ và $a = 8\pi^5k_\mathrm{B}^4/(15h^3c^3)$. Hai phương trình cho hai hằng số.

::: example ex:bbr-planck-numbers (Các giá trị h và k của Planck)
Từ $\lambda_\mathrm{max}T = \qty{0.294e-2}{m K}$ và $a = \qty{7.061e-16}{J m^-3 K^-4}$, tìm $h$ và $k_\mathrm{B}$ như Planck đã làm.

Hệ thức thứ nhất cho $h/k_\mathrm{B} = 4{,}965 \times \qty{0.294e-2}{m K}/c = \qty{4.869e-11}{s K}$. Hệ thức thứ hai cho $k_\mathrm{B} = 15ac^3(h/k_\mathrm{B})^3/(8\pi^5) = \qty{1.346e-23}{J/K}$, rồi $h = k_\mathrm{B} \times (h/k_\mathrm{B}) = \qty{6.552e-34}{J s}$. Planck viết cùng các giá trị này theo đơn vị thời của ông, $6{,}55 \times 10^{-27}$ erg s và $1{,}346 \times 10^{-16}$ erg trên kelvin. Chúng thấp hơn các giá trị chính xác ngày nay $1{,}1$ phần trăm và $2{,}5$ phần trăm.
:::

Hằng số $k_\mathrm{B}$ là mới với tư cách một con số đo được. Cùng với hằng số khí $R$, nó cho số phân tử trong một mol, $N_\mathrm{A} = R/k_\mathrm{B}$, mà Planck tìm được là $\qty{6.175e23}{mol^-1}$. Cùng với hằng số Faraday của điện phân, $F$, nó cho điện tích của một ion, $e = F/N_\mathrm{A} = \qty{1.56e-19}{C}$. Cả hai đều cách giá trị ngày nay không quá 3 phần trăm. Trước năm 1901, các giá trị của $N_\mathrm{A}$ từ thuyết động học chất khí chỉ được biết một cách thô. Vì vậy định luật bức xạ nhiệt của Planck cho các giá trị chính xác đầu tiên của kích thước nguyên tử và của điện tích electron. Điều đó xảy ra nhiều năm trước khi Millikan đo $e$ bằng các giọt dầu.

Planck coi các bậc $h\nu$ là tính chất của các dao động tử trong thành hốc, một quy tắc để đếm năng lượng của chúng. Ông không coi chúng là tính chất của ánh sáng. Năm 1905 Einstein đề xuất rằng chính ánh sáng đi theo từng lượng tử, và đó là Chương 4.

::: check chk:bbr-planck
1. Năng lượng trung bình của một dao động tử có $h\nu = k_\mathrm{B}T$ là bao nhiêu, theo đơn vị $k_\mathrm{B}T$?
2. Chứng tỏ rằng @eq:bbr-planck-lambda trở thành @eq:bbr-rj-lambda khi $hc/(\lambda k_\mathrm{B}T)$ nhỏ.
3. Planck đã dùng hai con số đo được nào để tìm $h$ và $k_\mathrm{B}$?
:::

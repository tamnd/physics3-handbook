---
title: Lời giải
source: content/Q1-modern-physics/04-photoelectric-effect/solutions.md
source_hash: "2af32ea9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pho-observations
1. $K_\mathrm{max} = eV_0 = \qty{1.5}{eV}$, tức là $1{,}5 \times \const{e} \times \qty{1}{V} = \qty{2.40e-19}{J}$.
2. Dòng bão hoà giảm còn một phần ba, vì số electron rời đi mỗi giây chỉ còn một phần ba. Hiệu điện thế hãm giữ nguyên.
3. Gần $-V_0$ dòng điện giảm về không một cách trơn, với hệ số góc cũng bằng không tại $-V_0$ (@eq:pho-retarding). Vì vậy một nhiễu nhỏ che mất chỗ nó kết thúc. Dòng bão hoà là một giá trị lớn và bằng phẳng, dễ đọc.
:::

::: answer chk:pho-waves-fail
1. Cường độ tăng gấp đôi làm độ trễ giảm một nửa. Công thoát tăng gấp đôi làm độ trễ tăng gấp đôi.
2. $\bar{K}$ tăng như $1/\omega^2$, tức là như $\lambda^2$. Bước sóng giảm một nửa cho một phần tư năng lượng trung bình.
3. Sự kích hoạt giải thích kết quả 2: nếu năng lượng đến từ nguyên tử, nó không phụ thuộc vào cường độ. Nó cũng cho phép kết quả 5, vì ánh sáng không cần cung cấp năng lượng. Kết quả 1 suy ra từ mọi lí thuyết trong đó nhiều ánh sáng hơn giải phóng nhiều electron hơn. Nó không giải thích các kết quả 3 và 4. Nó không cho biết vì sao năng lượng tăng theo một đường thẳng với tần số, với cùng một hệ số góc cho mọi kim loại. Nó cũng không cho biết vì sao mỗi kim loại có một ngưỡng tại đó đường thẳng đó bằng không.
:::

::: answer chk:pho-einstein-equation
1. $h\nu = 1239{,}84/650 = \qty{1.91}{eV}$. Giá trị này nhỏ hơn $\qty{2.30}{eV}$, nên ánh sáng đỏ không giải phóng electron nào khỏi kali, ở mọi công suất.
2. Năng lượng photon tăng gấp đôi, nhưng $K_\mathrm{max} = h\nu - \phi$ trở thành $2h\nu - \phi$, lớn hơn $2(h\nu - \phi)$. Vậy $K_\mathrm{max}$ tăng hơn gấp đôi.
3. Các đường thẳng song song, và mỗi đường nằm dưới đường thẳng đi qua gốc một khoảng $\phi/e$, nên chúng cách nhau $(\qty{4.3}{eV} - \qty{2.3}{eV})/e = \qty{2.0}{V}$.
:::

::: answer chk:pho-millikan
1. Photon có $hc/\lambda = \qty{1239.84}{eV.nm}/\qty{365.0}{nm} = \qty{3.397}{eV}$. Theo @eq:pho-millikan-line, $P_\mathrm{s} = (h\nu - \phi_\mathrm{C})/e = \qty{3.397}{V} - \qty{4.65}{V} = \qty{-1.253}{V}$. Cực phát phải âm hơn $\qty{1.253}{V}$ thì mới có dòng điện, mặc dù $h\nu - \phi_\mathrm{E} = \qty{1.10}{eV}$.
2. Có. Hệ số góc theo $\mathrm{mV/Hz}$ bằng hệ số góc theo $\mathrm{V}/(10^{14}\ \mathrm{Hz})$ nhân với $10^{3}/10^{14}$. Cùng một hệ số góc vật lí cho cùng một giá trị $h$ khi các đơn vị được viết đầy đủ.
3. Ở đây $\partial\nu_0/\partial a = -1/b$ và $\partial\nu_0/\partial b = (a + V_\mathrm{c})/b^2$ đều âm, nên tích của chúng dương, và hiệp phương sai âm: số hạng cuối cùng âm. Một đường thẳng dốc hơn gặp trục $P$ thấp hơn. Hai thay đổi này dịch điểm cắt theo hai hướng ngược nhau, nên chúng triệt tiêu nhau một phần.
:::

::: answer chk:pho-photons
1. $3{,}27 \times 10^{15}$ photon mỗi giây, nhiều hơn $2{,}68 \times 10^{15}$ của bút laser lục. Một photon đỏ có năng lượng nhỏ hơn, $\qty{1.907}{eV}$ thay vì $\qty{2.331}{eV}$, nên cùng công suất cần nhiều photon hơn.
2. $G = 3{,}5^{12} = 3{,}38 \times 10^{6}$.
3. Một số đếm tăng vào những thời điểm ngẫu nhiên, trung bình tỉ lệ với thời gian, không có hình mẫu nào. Các vân chỉ hiện ra ở vị trí của các photon.
:::

::: answer chk:pho-applications
1. $\lambda_\mathrm{g} = \qty{1239.84}{eV.nm}/\qty{0.67}{eV} = \qty{1851}{nm}$. Có: một photon $\qty{630}{nm}$ có $\qty{1.97}{eV}$, lớn hơn vùng cấm.
2. Có ít photon hơn ở trên một vùng cấm lớn hơn. Các photon nằm giữa vùng cấm cũ và vùng cấm mới đi xuyên qua. Sự mất mát này lớn hơn phần được thêm với mỗi photon khi vùng cấm ở trên giá trị tốt nhất.
3. $\sqrt{400} = 20$, tức là 5 phần trăm.
:::

## Bài tập

::: answer exr:pho-stop-energy
$\qty{3.36e-19}{J}$, $\qty{8.59e5}{m/s}$ và $2{,}50 \times 10^{12}$ electron mỗi giây.
:::

::: solution exr:pho-stop-energy
Theo @eq:pho-kmax, $K_\mathrm{max} = eV_0 = \qty{2.1}{eV} = 2{,}1 \times \const{e} \times \qty{1}{V} = \qty{3.36e-19}{J}$. Giá trị này nhỏ hơn rất nhiều so với năng lượng nghỉ của electron, $\qty{511}{keV}$, nên $K = \frac{1}{2}m_\mathrm{e}v^2$ đúng, và $v_\mathrm{max} = \sqrt{2K_\mathrm{max}/m_\mathrm{e}} = \qty{8.59e5}{m/s}$. Tại $V$ dương lớn mọi electron tới anốt, nên số electron mỗi giây là $I_\mathrm{s}/e = \qty{0.40e-6}{A}/\const{e} = 2{,}50 \times 10^{12}$.
:::

::: answer exr:pho-half-current
$x = 0{,}187$, tại $V = \qty{-0.142}{V}$.
:::

::: solution exr:pho-half-current
Đặt $f(x) = 1 - x + x\ln x$. Khi đó $f(0{,}1) = 0{,}670$, $f(0{,}2) = 0{,}478$, $f(0{,}18) = 0{,}511$, $f(0{,}19) = 0{,}494$, và phương pháp chia đôi cho $f(x) = 0{,}5$ tại $x = 0{,}187$. Hiệu điện thế là $V = -xV_0 = -0{,}187 \times \qty{0.76}{V} = \qty{-0.142}{V}$: một nửa số electron đã bị đẩy lại ở một phần năm hiệu điện thế hãm. Hệ số góc là $f'(x) = -1 + \ln x + 1 = \ln x$, bằng không tại $x = 1$.
:::

::: answer exr:pho-efficiency
$2{,}04 \times 10^{14}$ photon mỗi giây; $0{,}061$ trong số đó, khoảng một trên mười sáu.
:::

::: solution exr:pho-efficiency
Một photon $\qty{404.7}{nm}$ có $h\nu = \qty{1239.84}{eV.nm}/\qty{404.7}{nm} = \qty{3.064}{eV} = \qty{4.909e-19}{J}$. Công suất $\qty{1.00e-4}{W}$ mang tới $\qty{1.00e-4}{W}/\qty{4.909e-19}{J} = 2{,}04 \times 10^{14}$ photon mỗi giây. Dòng điện mang $\qty{2.0e-6}{A}/\const{e} = 1{,}25 \times 10^{13}$ electron mỗi giây. Tỉ lệ là $1{,}25 \times 10^{13}/(2{,}04 \times 10^{14}) = 0{,}061$. Các photon khác bị phản xạ, hoặc chúng trao năng lượng cho các electron làm mất năng lượng đó trước khi tới bề mặt. Con số này là một tính chất của hình mô hình; các catốt thật bằng kim loại nguyên chất giải phóng ít electron hơn trên mỗi photon.
:::

::: answer exr:pho-delay-sodium
$\qty{3.80e3}{s}$, khoảng một giờ.
:::

::: solution exr:pho-delay-sodium
$n = \rho N_\mathrm{A}/M = \qty{2.536e28}{m^-3}$, nên $a = n^{-2/3} = \qty{1.159e-19}{m^2}$. Công thoát là $\qty{2.75}{eV} = \qty{4.406e-19}{J}$. Theo @eq:pho-delay, $t = \phi/(Ia) = \qty{4.406e-19}{J}/(\qty{1e-3}{W/m^2} \times \qty{1.159e-19}{m^2}) = \qty{3.80e3}{s}$, khoảng 63 phút. Độ trễ đo được nhỏ hơn $\qty{3e-9}{s}$.
:::

::: answer exr:pho-thresholds
$\qty{539}{nm}$, $\qty{432}{nm}$ và $\qty{291}{nm}$. Kali và canxi phát ra electron trong ánh sáng $\qty{404.7}{nm}$; bạc thì không.
:::

::: solution exr:pho-thresholds
Theo @eq:pho-threshold, $\lambda_0 = hc/\phi = \qty{1239.84}{eV.nm}/\phi$. Biểu thức này cho $\qty{539}{nm}$ với kali, $\qty{432}{nm}$ với canxi và $\qty{291}{nm}$ với bạc. Ánh sáng giải phóng electron khi bước sóng của nó ngắn hơn $\lambda_0$. Vạch tím ngắn hơn hai ngưỡng đầu và dài hơn ngưỡng thứ ba.
:::

::: answer exr:pho-two-points
Hệ số góc là $\qty{4.197e-15}{V.s}$, $h = \qty{6.724e-34}{J.s}$ và $\phi = \qty{2.35}{eV}$.
:::

::: solution exr:pho-two-points
Các tần số là $\nu = c/\lambda$: $\qty{8.2135e14}{Hz}$ và $\qty{6.8791e14}{Hz}$, với hiệu $\qty{1.3344e14}{Hz}$. Hệ số góc là $(\qty{1.10}{V} - \qty{0.54}{V})/\qty{1.3344e14}{Hz} = \qty{4.197e-15}{V.s}$, và $h = e \times \text{hệ số góc} = \qty{6.724e-34}{J.s}$, lớn hơn $\const{h}$ 1,5 phần trăm. Theo @eq:pho-line, $\phi = h\nu - eV_0$, bằng $\qty{3.447}{eV} - \qty{1.10}{eV} = \qty{2.35}{eV}$ tại điểm thứ nhất. Mỗi $V_0$ được làm tròn tới $\qty{0.01}{V}$, nên mỗi giá trị có thể sai tới $\qty{0.005}{V}$. Hiệu $\qty{0.56}{V}$ có thể sai tới $\qty{0.01}{V}$, tức là 1,8 phần trăm. Hai điểm gần nhau cho hệ số góc kém, nên Mục 4 dùng nhiều điểm trên một khoảng tần số rộng.
:::

::: answer exr:pho-entropy-count
Khoảng 2520 lượng tử; entropy thay đổi một lượng $\qty{-2.41e-20}{J/K}$.
:::

::: solution exr:pho-entropy-count
Một photon $\qty{500}{nm}$ có $h\nu = \qty{2.480}{eV} = \qty{3.973e-19}{J}$, nên $E/(h\nu) = \qty{1e-15}{J}/\qty{3.973e-19}{J} = 2517$, khoảng 2520. Với một nửa thể tích, @eq:pho-entropy cho $S - S_0 = 2517\,k_\mathrm{B}\ln\frac{1}{2} = \qty{-2.41e-20}{J/K}$. Với khí, mỗi phân tử ở trong phần $\mathcal{V}$ với xác suất $\mathcal{V}/\mathcal{V}_0$. Các phân tử chuyển động độc lập, nên xác suất để cả $n$ phân tử ở đó là tích của $n$ thừa số như vậy, $(\mathcal{V}/\mathcal{V}_0)^n$.
:::

::: answer exr:pho-two-photon
Hai photon cùng nhau cho $\qty{3.10}{eV}$, nên $K_\mathrm{max} = \qty{0.80}{eV}$. Điều kiện một photon cho mỗi electron không còn đúng. Dòng điện tăng theo bình phương của cường độ.
:::

::: hint exr:pho-two-photon
Tính năng lượng của hai photon $\qty{800}{nm}$. Sau đó hỏi khả năng một electron gặp hai photon trong một thời gian ngắn phụ thuộc thế nào vào số photon mỗi giây.
:::

::: solution exr:pho-two-photon
Một photon $\qty{800}{nm}$ có $h\nu = \qty{1239.84}{eV.nm}/\qty{800}{nm} = \qty{1.55}{eV}$, nhỏ hơn $\phi$. Trong một xung mạnh, các photon dày đặc tới mức một electron có thể nhận hai photon. Nó nhận chúng trong thời gian ngắn mà nó còn giữ năng lượng của photon thứ nhất. Hai photon cho $2h\nu = \qty{3.10}{eV}$, và electron có thể rời đi với năng lượng tới $2h\nu - \phi = \qty{0.80}{eV}$. Điều kiện của @law:pho-einstein rằng mỗi electron nhận một photon không còn đúng. Khả năng nhận photon thứ nhất tỉ lệ với cường độ. Khả năng nhận photon thứ hai trong thời gian ngắn sau đó lại tỉ lệ với cường độ. Vậy dòng điện tăng như $I^2$: cường độ gấp đôi, dòng điện gấp bốn.
:::

::: answer exr:pho-table-two
Giá trị trung bình là $4{,}131$, độ lệch chuẩn $0{,}089$ và sai số chuẩn $0{,}030$, theo đơn vị $10^{-15}\ \mathrm{V/Hz}$. Hai giá trị phù hợp với nhau.
:::

::: solution exr:pho-table-two
Tổng của chín giá trị là 37,18, nên giá trị trung bình là $37{,}18/9 = 4{,}131$. Các bình phương độ lệch có tổng 0,0627, nên độ lệch chuẩn là $\sqrt{0{,}0627/8} = 0{,}089$, và sai số chuẩn của giá trị trung bình là $0{,}089/\sqrt{9} = 0{,}030$. Phép khớp của @xp:pho-millikan cho $4{,}171 \pm 0{,}057$. Hiệu là $0{,}040$, và hai giá trị đến từ các số đọc khác nhau, nên các sai số của chúng độc lập và cộng theo kiểu căn của tổng bình phương: $\sqrt{0{,}057^2 + 0{,}030^2} = 0{,}064$. Hiệu bằng 0,63 lần giá trị này, nên hai giá trị phù hợp với nhau.
:::

::: answer exr:pho-collector
$h = \qty{6.599e-34}{J.s}$; đường thẳng cho $\qty{4.39}{eV}$, công thoát của cực thu; $V_\mathrm{c} = \qty{2.25}{V}$.
:::

::: solution exr:pho-collector
Các tần số là $\nu_1 = c/\qty{404.7}{nm} = \qty{7.4078e14}{Hz}$ và $\nu_2 = \qty{5.4897e14}{Hz}$. Hệ số góc là $(-1{,}34 + 2{,}13)\ \mathrm{V}/(\qty{1.9181e14}{Hz}) = \qty{4.119e-15}{V.s}$, nên $h = e \times 4{,}119 \times 10^{-15}\ \mathrm{V\,s} = \qty{6.599e-34}{J.s}$, thấp hơn giá trị chính xác 0,4 phần trăm. Theo @eq:pho-millikan-line, $\phi_\mathrm{C} = h\nu_1 - eP_\mathrm{s} = \qty{3.051}{eV} + \qty{1.34}{eV} = \qty{4.39}{eV}$, với $h$ của phép khớp. Đường thẳng cho công thoát của cực thu, không phải của xesi. Theo @eq:pho-contact, $V_\mathrm{c} = (\qty{4.39}{eV} - \qty{2.14}{eV})/e = \qty{2.25}{V}$.
:::

::: answer exr:pho-end-series
$I/I_\mathrm{s} = \varepsilon^2/2 + \varepsilon^3/6 + \varepsilon^4/12 + \dots$; tại $\varepsilon = 0{,}1$ chuỗi cho $0{,}005175$ và giá trị chính xác là $0{,}005176$; tại $\varepsilon = 0{,}3$, $0{,}050175$ và $0{,}050328$.
:::

::: solution exr:pho-end-series
Với $\ln(1 - \varepsilon) = -\varepsilon - \varepsilon^2/2 - \varepsilon^3/3 - \varepsilon^4/4 - \dots$,
$$
x\ln x = (1 - \varepsilon)\left(-\varepsilon - \frac{\varepsilon^2}{2} - \frac{\varepsilon^3}{3} - \frac{\varepsilon^4}{4}\right) = -\varepsilon + \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{6} + \frac{\varepsilon^4}{12} + \dots,
$$
và $1 - x = \varepsilon$, nên $I/I_\mathrm{s} = \varepsilon^2/2 + \varepsilon^3/6 + \varepsilon^4/12 + \dots$. Tại $\varepsilon = 0{,}1$ ba số hạng cho $0{,}005175$, và giá trị chính xác là $0{,}0051755$. Tại $\varepsilon = 0{,}3$ chúng cho $0{,}050175$ so với $0{,}050328$; riêng số hạng đầu, $0{,}045$, thấp 11 phần trăm. Gần điểm dòng điện ngừng, $\sqrt{I/I_\mathrm{s}} = (\varepsilon/\sqrt{2})(1 + \varepsilon/6 + \dots)$. Đây là một đường thẳng theo $\varepsilon$ và do đó theo điện thế, với một độ cong nhỏ tăng theo $\varepsilon$.
:::

::: answer exr:pho-drop-line
$b = (4{,}152 \pm 0{,}029) \times 10^{-15}\ \mathrm{V/Hz}$ và $h = \qty{6.653e-34}{J.s}$. Hệ số góc thay đổi $0{,}019 \times 10^{-15}$, nhỏ hơn độ bất định của nó.
:::

::: solution exr:pho-drop-line
@eq:pho-lsq với năm điểm 5461, 4339, 3650, 3126 và 2535 cho $b = 4{,}152 \times 10^{-15}\ \mathrm{V/Hz}$, $a = \qty{-4.314}{V}$, $s = \qty{0.014}{V}$ và $\sigma_b = 0{,}029 \times 10^{-15}\ \mathrm{V/Hz}$. Khi đó $h = eb = \qty{6.653e-34}{J.s}$, cao hơn giá trị chính xác 0,40 phần trăm. Hệ số góc dịch từ 4,171 tới 4,152, một lượng $0{,}019 \times 10^{-15}$, bằng một phần ba sai số chuẩn của phép khớp với sáu vạch. Sai số chuẩn nhỏ hơn vì điểm bị bỏ đi có phần dư lớn nhất, nên $s$ giảm từ 0,028 xuống $\qty{0.014}{V}$. Bỏ đi một điểm vì phần dư của nó lớn làm cho độ bất định trông nhỏ hơn thực tế. Chỉ có thể bỏ một điểm vì một lí do tìm thấy trong chính phép đo.
:::

::: answer exr:pho-radio
$\qty{6.63e-26}{J}$, tức là $\qty{4.14e-7}{eV}$, và $1{,}51 \times 10^{30}$ photon mỗi giây.
:::

::: solution exr:pho-radio
$h\nu = \const{h} \times \qty{1e8}{Hz} = \qty{6.63e-26}{J}$, tức là $\qty{4.14e-7}{eV}$. Theo @eq:pho-flux, $\dot{N} = \qty{1e5}{W}/\qty{6.63e-26}{J} = 1{,}51 \times 10^{30}$ mỗi giây. Các photon nhiều tới mức tín hiệu là một sóng trơn. Mỗi photon nhỏ hơn rất nhiều so với năng lượng của nhiễu nhiệt của máy thu, $k_\mathrm{B}T = \qty{0.026}{eV}$ ở nhiệt độ phòng.
:::

::: answer exr:pho-sail
$F = \qty{0.0911}{N}$ và $a = \qty{9.11e-4}{m/s^2}$.
:::

::: solution exr:pho-sail
Cánh buồm có diện tích $\qty{1e4}{m^2}$ và nhận công suất $\qty{1.366e7}{W}$. Ánh sáng bị phản xạ thẳng trở lại trao gấp đôi động lượng của nó, nên $F = 2P/c = 2 \times \qty{1.366e7}{W}/\qty{2.998e8}{m/s} = \qty{0.0911}{N}$, và $a = F/m = \qty{9.11e-4}{m/s^2}$. Với các photon: $6{,}535 \times 10^{21} \times 10^4 = 6{,}535 \times 10^{25}$ photon mỗi giây, mỗi photon có năng lượng trung bình $\qty{2.090e-19}{J}$ và động lượng trung bình $\qty{2.090e-19}{J}/c$. Mỗi photon trao gấp đôi động lượng của nó, nên $F = 6{,}535 \times 10^{25}\ \mathrm{s^{-1}} \times 2 \times \qty{2.090e-19}{J}/c = \qty{0.0911}{N}$, cùng lực đó, vì $\dot{N}$ nhân với năng lượng trung bình là công suất.
:::

::: answer exr:pho-pmt-pulse
$G = 3{,}91 \times 10^{5}$, $q = \qty{6.26e-14}{C}$, một xung $\qty{0.78}{mV}$; $\delta = 3{,}83$.
:::

::: solution exr:pho-pmt-pulse
Theo @eq:pho-pmt-gain, $G = 5^8 = 390625$. Điện tích là $G\const{e} = \qty{6.26e-14}{C}$. Trong $\qty{4}{ns}$ đây là một dòng điện $\qty{15.6}{\micro A}$, và trên $\qty{50}{\ohm}$ là một xung $\qty{0.78}{mV}$. Với $\delta^{12} = 10^7$, $\delta = 10^{7/12} = 3{,}83$.
:::

::: answer exr:pho-faint-star
Khoảng $\qty{410}{s}$, 7 phút; khi không có số đếm tối, $\qty{159}{s}$.
:::

::: hint exr:pho-faint-star
Trong thời gian $t$ ống đếm trung bình $(s + b)t$ số đếm, với độ phân tán $\sqrt{(s + b)t}$. Ngôi sao cho $st$ trong số đó.
:::

::: solution exr:pho-faint-star
Một photon $\qty{500}{nm}$ có $\qty{3.973e-19}{J}$, nên $\qty{1e-16}{W}$ mang tới 251,7 photon mỗi giây, và ống đếm được $s = 0{,}25 \times 251{,}7 = 62{,}9$ photon trong số đó. Với tốc độ đếm tối $b = 100$ mỗi giây, tổng số đếm trong thời gian $t$ có độ phân tán $\sqrt{(s + b)t}$. Tốc độ đếm của ngôi sao có sai số tương đối $\sqrt{(s + b)t}/(st)$. Với 1 phần trăm, $t = (s + b)/(10^{-4}s^2) = 162{,}9/(10^{-4} \times 62{,}9^2) = \qty{411}{s}$. Với $b = 0$, $t = 1/(10^{-4}s) = \qty{159}{s}$. Các số đếm tối làm phép đo dài gấp 2,6 lần, mặc dù tốc độ đếm tối đã biết.
:::

::: answer exr:pho-other-gaps
Gali asenua: $\qty{873}{nm}$, $\qty{39.0}{mA/cm^2}$, 0,406. Germani: $\qty{1851}{nm}$, $\qty{80.6}{mA/cm^2}$, 0,395. Silic có 0,436.
:::

::: solution exr:pho-other-gaps
Theo @eq:pho-gap-threshold, $\lambda_\mathrm{g} = \qty{1239.84}{eV.nm}/E_\mathrm{g}$: $\qty{873}{nm}$ và $\qty{1851}{nm}$. Dòng điện là $e\dot{N}$: $\const{e} \times 2{,}435 \times 10^{21}\ \mathrm{m^{-2}\,s^{-1}} = \qty{390}{A/m^2} = \qty{39.0}{mA/cm^2}$ và $\qty{806}{A/m^2} = \qty{80.6}{mA/cm^2}$. Theo @eq:pho-ultimate, $\eta_\mathrm{u} = \qty{1.42}{V} \times \qty{390.1}{A/m^2}/\qty{1366}{W/m^2} = 0{,}406$ và $\qty{0.67}{V} \times \qty{806.1}{A/m^2}/\qty{1366}{W/m^2} = 0{,}395$. Germani dùng 92 phần trăm công suất của ánh sáng Mặt Trời, nhưng mỗi photon chỉ cung cấp $\qty{0.67}{eV}$, và 53 phần trăm công suất biến thành nhiệt. Silic nằm giữa hai chất và có hiệu suất tối hậu lớn nhất trong ba chất.
:::

::: answer exr:pho-grain
150 electron, độ phân tán 12,2, tức là 8,2 phần trăm; 16700 photon.
:::

::: solution exr:pho-grain
Giá trị trung bình là $0{,}6 \times 250 = 150$ electron, với độ phân tán $\sqrt{150} = 12{,}2$, tức là 8,2 phần trăm. Với 1 phần trăm, $1/\sqrt{\bar{N}} = 0{,}01$, nên $\bar{N} = 10000$ electron, cần $10000/0{,}6 = 16700$ photon.
:::

::: answer exr:pho-seeing-width
Với $n = 1$: $a = 0{,}223$, $0{,}916$ và $1{,}609$, tỉ số 7,21. Với $n = 6$: $a = 3{,}90$, $6{,}29$ và $7{,}91$, tỉ số 2,03.
:::

::: hint exr:pho-seeing-width
Với $n = 1$, giải $1 - e^{-a} = P_1$ để tìm $a$. Với $n = 6$, tính @eq:pho-seeing tại một vài giá trị của $a$ giữa 3 và 9, rồi thu hẹp khoảng mà trong đó nó cắt mỗi mức.
:::

::: solution exr:pho-seeing-width
Với $n = 1$, $P_1 = 1 - e^{-a}$, nên $a = -\ln(1 - P_1)$: $a = 0{,}223$, $0{,}916$ và $1{,}609$. Tỉ số của các giá trị tại 0,8 và 0,2 là $1{,}609/0{,}223 = 7{,}21$. Với $n = 6$, thử các giá trị cho $a = 3{,}90$, $6{,}29$ và $7{,}91$, và tỉ số $7{,}91/3{,}90 = 2{,}03$. Mắt hấp thụ tỉ lệ $f$ của $N$ photon tại giác mạc, nên $a = fN$ và $\log a = \log f + \log N$. Trên một trục lôgarit của $N$, một thay đổi của $f$ dịch đường cong mà không thay đổi hình dạng của nó. Vì vậy tỉ số của hai giá trị của $N$ tại hai mức của $P$ giống như với $a$. Tỉ số đo được cho $n$ mà không cần biết $f$.
:::

::: answer exr:pho-led-two
$h = \qty{7.24e-34}{J.s}$, cao hơn giá trị chính xác 9,2 phần trăm.
:::

::: solution exr:pho-led-two
Các tần số là $c/\qty{631}{nm} = \qty{4.7511e14}{Hz}$ và $c/\qty{406}{nm} = \qty{7.3841e14}{Hz}$. Hệ số góc là $(2{,}997 - 1{,}808)\ \mathrm{V}/(\qty{2.6330e14}{Hz}) = \qty{4.516e-15}{V.s}$, và $h = eb = \qty{7.24e-34}{J.s}$. Nó cao hơn $\const{h}$ 9,2 phần trăm. Hai đèn LED thuộc hai vật liệu, nên hiệu các độ chênh của chúng, $\qty{0.10}{eV}$, đi vào hệ số góc.
:::

::: answer exr:pho-led-three-ma
$V_\mathrm{on} = \qty{3.101}{V}$ tại $\qty{3}{mA}$, cao hơn giá trị tại $\qty{1}{mA}$ $\qty{0.104}{V}$; mô hình cho $\qty{0.109}{V}$.
:::

::: solution exr:pho-led-three-ma
Các số đọc ở hai bên là số đọc với $\qty{1}{k\ohm}$, $I_1 = (4{,}961 - 3{,}052)/1000 = \qty{1.909}{mA}$, và với $\qty{470}{\ohm}$, $I_2 = (4{,}961 - 3{,}130)/470 = \qty{3.896}{mA}$. Trên một đường thẳng theo $\ln I$, $V_\mathrm{on} = 3{,}052 + 0{,}078 \times \ln(3/1{,}909)/\ln(3{,}896/1{,}909) = \qty{3.101}{V}$. Giá trị tại $\qty{1}{mA}$ là $\qty{2.997}{V}$, nên hiệu là $\qty{0.104}{V}$. @eq:pho-led-model cho $3 \times \qty{25.69}{mV} \times \ln 3 + \qty{2}{mA} \times \qty{12}{\ohm} = \qty{84.7}{mV} + \qty{24}{mV} = \qty{109}{mV}$. Hai giá trị sai khác $\qty{5}{mV}$, khoảng một bước của đầu vào.
:::

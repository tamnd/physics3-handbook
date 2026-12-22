---
title: Lời giải
source: content/Q1-modern-physics/04-photoelectric-effect/solutions.md
source_hash: "95e80f5d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pho-observations
1. $K_\mathrm{max} = eV_0 = \qty{1.5}{eV}$, tức là $1{,}5 \times \const{e} \times \qty{1}{V} = \qty{2.40e-19}{J}$.
2. Dòng bão hoà giảm còn một phần ba, vì số electron rời đi mỗi giây chỉ còn một phần ba. Hiệu điện thế hãm giữ nguyên.
3. Gần $-V_0$ dòng điện giảm về không một cách trơn, với hệ số góc cũng bằng không tại $-V_0$ (@eq:pho-retarding), nên một nhiễu nhỏ che mất chỗ nó kết thúc. Dòng bão hoà là một giá trị lớn và bằng phẳng, dễ đọc.
:::

::: answer chk:pho-waves-fail
1. Cường độ tăng gấp đôi làm độ trễ giảm một nửa. Công thoát tăng gấp đôi làm độ trễ tăng gấp đôi.
2. $\bar{K}$ tăng như $1/\omega^2$, tức là như $\lambda^2$. Bước sóng giảm một nửa cho một phần tư năng lượng trung bình.
3. Sự kích hoạt giải thích kết quả 2: nếu năng lượng đến từ nguyên tử, nó không phụ thuộc vào cường độ. Nó cũng cho phép kết quả 5, vì ánh sáng không cần cung cấp năng lượng. Kết quả 1 suy ra từ mọi lí thuyết trong đó nhiều ánh sáng hơn giải phóng nhiều electron hơn. Nó không giải thích các kết quả 3 và 4: vì sao năng lượng tăng theo một đường thẳng với tần số, với cùng một hệ số góc cho mọi kim loại, và vì sao mỗi kim loại có một ngưỡng tại đó đường thẳng đó bằng không.
:::

::: answer chk:pho-einstein-equation
1. $h\nu = 1239{,}84/650 = \qty{1.91}{eV}$. Giá trị này nhỏ hơn $\qty{2.30}{eV}$, nên ánh sáng đỏ không giải phóng electron nào khỏi kali, ở mọi công suất.
2. Năng lượng photon tăng gấp đôi, nhưng $K_\mathrm{max} = h\nu - \phi$ trở thành $2h\nu - \phi$, lớn hơn $2(h\nu - \phi)$. Vậy $K_\mathrm{max}$ tăng hơn gấp đôi.
3. Các đường thẳng song song, và mỗi đường nằm dưới đường thẳng đi qua gốc một khoảng $\phi/e$, nên chúng cách nhau $(\qty{4.3}{eV} - \qty{2.3}{eV})/e = \qty{2.0}{V}$.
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
Các tần số là $\nu = c/\lambda$: $\qty{8.2135e14}{Hz}$ và $\qty{6.8791e14}{Hz}$, với hiệu $\qty{1.3344e14}{Hz}$. Hệ số góc là $(\qty{1.10}{V} - \qty{0.54}{V})/\qty{1.3344e14}{Hz} = \qty{4.197e-15}{V.s}$, và $h = e \times \text{hệ số góc} = \qty{6.724e-34}{J.s}$, lớn hơn $\const{h}$ 1,5 phần trăm. Theo @eq:pho-line, $\phi = h\nu - eV_0$, bằng $\qty{3.447}{eV} - \qty{1.10}{eV} = \qty{2.35}{eV}$ tại điểm thứ nhất. Mỗi $V_0$ được làm tròn tới $\qty{0.01}{V}$, nên mỗi giá trị có thể sai tới $\qty{0.005}{V}$, và hiệu $\qty{0.56}{V}$ có thể sai tới $\qty{0.01}{V}$, tức là 1,8 phần trăm. Hai điểm gần nhau cho một hệ số góc kém; Mục 4 dùng nhiều điểm trên một khoảng tần số rộng.
:::

::: answer exr:pho-entropy-count
Khoảng 2520 lượng tử; entropy thay đổi một lượng $\qty{-2.41e-20}{J/K}$.
:::

::: solution exr:pho-entropy-count
Một photon $\qty{500}{nm}$ có $h\nu = \qty{2.480}{eV} = \qty{3.973e-19}{J}$, nên $E/(h\nu) = \qty{1e-15}{J}/\qty{3.973e-19}{J} = 2517$, khoảng 2520. Với một nửa thể tích, @eq:pho-entropy cho $S - S_0 = 2517\,k_\mathrm{B}\ln\frac{1}{2} = \qty{-2.41e-20}{J/K}$. Với khí, mỗi phân tử ở trong phần $\mathcal{V}$ với xác suất $\mathcal{V}/\mathcal{V}_0$, và các phân tử chuyển động độc lập, nên xác suất để cả $n$ phân tử ở đó là tích của $n$ thừa số như vậy, $(\mathcal{V}/\mathcal{V}_0)^n$.
:::

::: answer exr:pho-two-photon
Hai photon cùng nhau cho $\qty{3.10}{eV}$, nên $K_\mathrm{max} = \qty{0.80}{eV}$. Điều kiện một photon cho mỗi electron không còn đúng. Dòng điện tăng theo bình phương của cường độ.
:::

::: hint exr:pho-two-photon
Tính năng lượng của hai photon $\qty{800}{nm}$. Sau đó hỏi khả năng một electron gặp hai photon trong một thời gian ngắn phụ thuộc thế nào vào số photon mỗi giây.
:::

::: solution exr:pho-two-photon
Một photon $\qty{800}{nm}$ có $h\nu = \qty{1239.84}{eV.nm}/\qty{800}{nm} = \qty{1.55}{eV}$, nhỏ hơn $\phi$. Trong một xung mạnh, các photon dày đặc tới mức một electron có thể nhận hai photon, trong thời gian ngắn mà nó còn giữ năng lượng của photon thứ nhất. Hai photon cho $2h\nu = \qty{3.10}{eV}$, và electron có thể rời đi với năng lượng tới $2h\nu - \phi = \qty{0.80}{eV}$. Điều kiện của @law:pho-einstein rằng mỗi electron nhận một photon không còn đúng. Khả năng nhận photon thứ nhất tỉ lệ với cường độ, và khả năng nhận photon thứ hai trong thời gian ngắn sau đó lại tỉ lệ với cường độ, nên dòng điện tăng như $I^2$: cường độ gấp đôi, dòng điện gấp bốn.
:::

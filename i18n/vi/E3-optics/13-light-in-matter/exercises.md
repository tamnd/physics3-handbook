---
title: Bài tập
source: content/E3-optics/13-light-in-matter/exercises.md
source_hash: "b73d6e95"
translator: agent
reviewed_by: ""
---

## Electron gắn với lò xo

::: exercise exr:lim-hydrogen-spring {level=1 kind=computation}
Đặt electron của nguyên tử hydro vào quả cầu Thomson của @est:lim-spring, với bán kính bằng bán kính quỹ đạo Bohr, $a = \qty{5.29e-11}{m}$. (a) Tìm độ cứng $k_\mathrm{s}$, tần số riêng $\omega_0$ và bước sóng $\lambda_0 = 2\pi c/\omega_0$. (b) Tìm năng lượng photon $\hbar\omega_0$ theo electronvôn. (c) Vạch hấp thụ mạnh nhất của nguyên tử hydro ở trạng thái cơ bản, vạch Lyman $\alpha$, nằm ở \qty{121.6}{nm} [@kramida2026]. Mô hình lệch bao xa?
:::

::: exercise exr:lim-water-resonance {level=2 kind=data}
Daimon và Masumura đã đo chiết suất của nước tinh khiết ở \qty{20}{°C} [@daimon2007]. Công thức khớp của họ cho $1{,}34312$ ở \qty{404.7}{nm} và $1{,}33151$ ở \qty{656.3}{nm}. (a) Khớp một cộng hưởng, @eq:lim-straight, qua hai điểm này, và tìm $B$ và $\lambda_0$. (b) Dự đoán chiết suất ở \qty{532}{nm}, và so sánh với giá trị đo được $1{,}33538$. (c) Mô hình cho chiết suất ở tần số thấp là $\sqrt{1 + B}$. So sánh giá trị này với 8,9, căn bậc hai của hằng số điện môi của nước (@sec:lit-matter), và giải thích sự khác nhau. (d) Tìm $N_\mathrm{e}$, và so sánh với số phân tử nước trong một mét khối. Mỗi phân tử có 8 electron lớp ngoài.
:::

::: exercise exr:lim-air-index {level=2 kind=estimation}
Không khí ở \qty{0}{°C} và 1 atm có chiết suất $1{,}000293$ đối với ánh sáng vàng \qty{589}{nm} (@sec:lit-matter), và chứa $2{,}69 \times 10^{25}$ phân tử trong một mét khối. Lấy một cộng hưởng ở $\lambda_0 = \qty{100}{nm}$. (a) Dùng @eq:lim-dilute-index và @eq:lim-chi để tìm $\omega_\mathrm{p}^2$ và $N_\mathrm{e}$. (b) Mỗi phân tử có bao nhiêu electron tham gia? Một phân tử nitơ có 10 electron lớp ngoài. (c) Vì sao $n - 1$ của chất khí tăng tỉ lệ với áp suất, khi nhiệt độ không đổi?
:::

::: exercise exr:lim-x-ray {level=2 kind=computation}
Tia X bước sóng \qty{0.154}{nm}, từ một ống có bia đồng, chiếu vào thủy tinh dưới một góc sượt nhỏ $\theta$, đo từ mặt thủy tinh (@fig:lim-exr-xray). Tần số của chúng cao hơn rất nhiều so với mọi tần số cộng hưởng của silic và oxy, kể cả của các electron lớp trong. Coi thủy tinh là $\mathrm{SiO_2}$ có khối lượng riêng \qty{2510}{kg/m^3}, với cả 30 electron của mỗi đơn vị đều chuyển động tự do. (a) Tìm $N_\mathrm{e}$ và $\omega_\mathrm{p}$. (b) Chứng tỏ rằng $n = 1 - \delta$ với $\delta = \omega_\mathrm{p}^2/(2\omega^2)$, và tìm $\delta$. (c) Định luật Snell với góc đo từ mặt phân cách có dạng $\cos\theta = n\cos\theta_\mathrm{t}$. Chứng tỏ rằng tia X bị phản xạ toàn phần khi góc sượt nhỏ hơn $\theta_\mathrm{c} \approx \sqrt{2\delta}$, và tìm góc đó theo độ.

::: figure fig:lim-exr-xray {fig=e3-13-exr-xray width=0.8}
Tia X gặp thủy tinh dưới góc sượt nhỏ $\theta$, được vẽ lớn hơn nhiều so với thực tế. Đối với tia X, chiết suất của thủy tinh nhỏ hơn 1 một chút, nên tia trong thủy tinh lệch về phía mặt phân cách. Dưới góc tới hạn $\theta_\mathrm{c}$, không có tia nào trong thủy tinh, và tia X bị phản xạ toàn phần.
:::
:::

## Tán sắc và hấp thụ gần cộng hưởng

::: exercise exr:lim-bk7-uv {level=1 kind=data}
Số liệu của SCHOTT cho N-BK7 cho hệ số tắt $\kappa = 2{,}86 \times 10^{-6}$ ở \qty{300}{nm} và $1{,}37 \times 10^{-6}$ ở \qty{310}{nm} [@schott2014nbk7]. (a) Tìm hệ số hấp thụ $\alpha_\mathrm{a}$ ở mỗi bước sóng. (b) Tìm phần ánh sáng đi qua được \qty{10}{mm} thủy tinh, không kể sự phản xạ ở hai mặt. So sánh với @fig:lim-opening (c).
:::

::: exercise exr:lim-dense-reflect {level=2 kind=derivation}
Xét vật đặc của @sec:lim-dense khi không có tắt dần. (a) Chứng tỏ rằng giữa $\omega_0$ và $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$, chiết suất phức là $\tilde{n} = -\mathrm{i}\kappa$, với $\kappa$ là số thực dương. (b) Chứng tỏ rằng khi đó độ phản xạ khi ánh sáng từ không khí tới vuông góc, $R = |(\tilde{n} - 1)/(\tilde{n} + 1)|^2$, đúng bằng 1. (c) Với $\omega_\mathrm{p} = 0{,}6\,\omega_0$, tìm dải phản xạ, và $\kappa$ ở $\omega = 1{,}05\,\omega_0$. Sau độ sâu bao nhiêu, tính theo bước sóng trong chân không, thì trường giảm còn $1/\mathrm{e}$?
:::

::: exercise exr:lim-power-chi {level=2 kind=derivation}
Một sóng có biên độ trường $E_0$ truyền trong một vật có chiết suất phức $n - \mathrm{i}\kappa$. Độ rọi năng lượng của sóng là $I = \tfrac12n\varepsilon_0cE_0^2$ (@eq:frs-irradiance). (a) Qua một lớp mỏng dày $\mathrm{d}z$, diện tích bằng một đơn vị, độ rọi năng lượng giảm một lượng $\alpha_\mathrm{a}I\,\mathrm{d}z$. Chứng tỏ rằng công suất mất đi trên một đơn vị thể tích là $\alpha_\mathrm{a}I = \varepsilon_0\omega n\kappa E_0^2$. (b) Dùng @eq:lim-n-kappa để chứng tỏ rằng công suất này bằng công suất mà các electron hấp thụ, @eq:lim-absorbed. (c) Vì sao sự trùng khớp này không cần giả thiết vật loãng?
:::

::: exercise exr:lim-line-area {level=3 kind=derivation}
Xét vạch trong chất khí loãng của @eq:lim-line. (a) Chứng tỏ rằng diện tích dưới đường cong $\kappa$ theo $\omega$ là
$$ \int_{-\infty}^{\infty}\kappa\,\mathrm{d}\omega = \frac{\pi\omega_\mathrm{p}^2}{4\omega_0} , $$
dù hệ số tắt dần $\gamma$ bằng bao nhiêu. (b) Cho thêm một chất khí thứ hai vào bình. Các va chạm của nó làm $\gamma$ tăng gấp đôi nhưng giữ nguyên $N_\mathrm{e}$. Khi đó $\kappa_\mathrm{max}$, độ rộng của vạch và diện tích của nó thay đổi ra sao? (c) Diện tích đó đo đại lượng nào?
:::

## Tán sắc của thủy tinh và nước

::: exercise exr:lim-cauchy-silica {level=1 kind=data}
Silica nung chảy có chiết suất $1{,}46313$ ở \qty{486.1}{nm} và $1{,}45637$ ở \qty{656.3}{nm} [@malitson1965]. (a) Khớp @eq:lim-cauchy qua hai điểm này, và tìm $A$ và $B_\mathrm{c}$. (b) Dự đoán chiết suất ở \qty{404.7}{nm}, ở \qty{1064}{nm} và ở \qty{1550}{nm}, và so sánh với các giá trị của bộ dữ liệu, $1{,}46961$, $1{,}44963$ và $1{,}44402$. (c) Phép khớp sai ở đâu, và nó thiếu số hạng nào của @eq:lim-sellmeier?
:::

::: exercise exr:lim-sellmeier-terms {level=2 kind=computation}
Công thức Sellmeier của N-BK7 có $B_1 = 1{,}03961$, $C_1 = 0{,}0060007\ \mu\mathrm{m}^2$, $B_2 = 0{,}231792$, $C_2 = 0{,}0200179\ \mu\mathrm{m}^2$, $B_3 = 1{,}01047$ và $C_3 = 103{,}5607\ \mu\mathrm{m}^2$ [@schott2014nbk7]. (a) Tìm ba số hạng của @eq:lim-sellmeier ở \qty{587.56}{nm}, và từ đó tìm $n_\mathrm{d}$. (b) Bỏ số hạng hồng ngoại. Chiết suất thay đổi bao nhiêu ở \qty{587.56}{nm} và ở \qty{1550}{nm}? (c) Vì sao số hạng hồng ngoại quan trọng hơn nhiều ở bước sóng dài hơn?
:::

::: exercise exr:lim-prism-pair {level=2 kind=computation}
Hai lăng kính mỏng được ghép với nhau, đỉnh của chúng nằm ở hai phía đối nhau (@fig:lim-exr-prism-pair). Lăng kính thứ nhất bằng N-BK7, với $A_1 = 10{,}0^\circ$, $n_\mathrm{F} = 1{,}52238$, $n_\mathrm{d} = 1{,}51680$ và $n_\mathrm{C} = 1{,}51432$. Lăng kính thứ hai bằng N-SF11, với $n_\mathrm{F} = 1{,}80651$, $n_\mathrm{d} = 1{,}78472$ và $n_\mathrm{C} = 1{,}77596$ [@schott2017catalogue]. Dùng $\delta = (n - 1)A$ cho mỗi lăng kính. (a) Tìm góc chiết quang $A_2$ để các tia F và C ló ra song song. Khi đó cặp lăng kính làm lệch ánh sáng vàng bao nhiêu? (b) Thay vào đó, tìm $A_2$ để cặp lăng kính hoàn toàn không làm lệch ánh sáng vàng. Khi đó các tia F và C ló ra lệch nhau bao nhiêu? (c) Cặp nào hợp với một kính quang phổ nhìn thẳng, và cặp nào hợp với một lăng kính làm lệch chùm tia mà không tách màu?

::: figure fig:lim-exr-prism-pair {fig=e3-13-exr-prism-pair width=0.8}
Hai lăng kính mỏng bằng hai loại thủy tinh khác nhau, đỉnh của chúng ở hai phía đối nhau, các góc được vẽ lớn hơn thực tế. Lăng kính thứ nhất làm ánh sáng lệch về một phía, và lăng kính thứ hai làm nó lệch trở lại. Với các góc thích hợp, cặp lăng kính triệt tiêu hoặc sự tách màu, hoặc góc lệch của ánh sáng vàng, nhưng không triệt tiêu được cả hai.
:::
:::

## Sự hấp thụ

::: exercise exr:lim-dye-cross-section {level=2 kind=computation}
Một chất nhuộm mạnh có hệ số hấp thụ mol $\varepsilon_\mathrm{m} = 1{,}0 \times 10^5\ \mathrm{L\,mol^{-1}\,cm^{-1}}$ ở đỉnh dải hấp thụ của nó. (a) Chứng tỏ rằng $\sigma = \varepsilon_\mathrm{m}\ln 10/N_\mathrm{A}$, và tìm tiết diện hấp thụ của một phân tử theo mét vuông. (b) Nồng độ nào cho độ hấp thụ bằng 1 trong một cuvet dài \qty{10}{mm}? Có bao nhiêu phân tử chất nhuộm trong một mét khối, và số đó bằng bao nhiêu phần số phân tử nước? (c) So sánh $\sigma$ với tiết diện của một phân tử nước đối với ánh sáng đỏ, $\qty{1.9e-29}{m^2}$ (@sec:lim-absorption), và với kích thước của phân tử chất nhuộm, khoảng $1\ \mathrm{nm^2}$.
:::

::: exercise exr:lim-diver {level=2 kind=data}
Pope và Fry cho hệ số hấp thụ của nước tinh khiết là \qty{0.0092}{m^{-1}} ở \qty{450}{nm}, \qty{0.0565}{m^{-1}} ở \qty{550}{nm} và \qty{0.340}{m^{-1}} ở \qty{650}{nm} [@pope1997]. Ánh sáng Mặt Trời chiếu thẳng xuống nước trong. (a) Bao nhiêu phần của mỗi màu tới được một thợ lặn ở độ sâu \qty{10}{m}? Bỏ qua sự tán xạ và sự phản xạ ở mặt nước. (b) Một con cá đỏ bơi bên cạnh thợ lặn. Vì sao nó trông xám sẫm? (c) Thợ lặn cầm một đèn trắng cách con cá \qty{1}{m}. Bao nhiêu phần ánh sáng đỏ của đèn trở về tới mắt thợ lặn, ở cạnh đèn?
:::

## Chiết suất nhóm

::: exercise exr:lim-group-cauchy {level=1 kind=computation}
(a) Chứng tỏ rằng @eq:lim-cauchy cho chiết suất nhóm $n_\mathrm{g} = A + 3B_\mathrm{c}/\lambda^2$. (b) Phép khớp qua các vạch F và C của N-BK7 có $A = 1{,}50453$ và $B_\mathrm{c} = 0{,}00422\ \mu\mathrm{m}^2$ (@sec:lim-dispersion). Tìm $n$ và $n_\mathrm{g}$ ở \qty{550}{nm}, và so sánh với các giá trị của công thức Sellmeier, $1{,}51852$ và $1{,}54620$. (c) Một xung cần thời gian dài hơn một đỉnh sóng bao nhiêu để đi qua một khối N-BK7 dài \qty{100}{mm}?
:::

::: exercise exr:lim-plasma-group {level=2 kind=derivation}
Xét một plasma không có tắt dần, $n^2 = 1 - \omega_\mathrm{p}^2/\omega^2$, ở trên tần số plasma của nó. (a) Dùng $n_\mathrm{g} = n + \omega\,\mathrm{d}n/\mathrm{d}\omega$ từ @der:lim-group-index để chứng tỏ rằng $n_\mathrm{g} = 1/n$. (b) Chứng tỏ rằng vận tốc pha và vận tốc nhóm thỏa mãn $v_\mathrm{p}v_\mathrm{g} = c^2$. Vận tốc nào lớn hơn tốc độ ánh sáng, và vận tốc nào nhỏ hơn? (c) Tìm $n$, $n_\mathrm{g}$, $v_\mathrm{p}$ và $v_\mathrm{g}$ khi $\omega = 2\omega_\mathrm{p}$.
:::

::: exercise exr:lim-short-pulse {level=3 kind=derivation}
Một xung có thời lượng $\Delta t$ không thể có dải tần hẹp. Với một xung có dạng Gauss và không bị chirp, tức là tần số không trôi dọc theo xung, dải tần là $\Delta\nu = 0{,}441/\Delta t$, cả hai đều đo bằng độ rộng toàn phần ở nửa chiều cao. (a) Chứng tỏ rằng dải theo bước sóng là $\Delta\lambda = 0{,}441\lambda^2/(c\,\Delta t)$, và tìm nó với $\Delta t = \qty{1}{ps}$, \qty{10}{ps} và \qty{100}{ps} ở \qty{1550}{nm}. (b) Sau chiều dài $L$ của một sợi quang có tham số tán sắc $D$, thời lượng của xung vào khoảng $\sqrt{\Delta t^2 + (DL\,\Delta\lambda)^2}$. Chứng tỏ rằng nó nhỏ nhất khi $\Delta t^2 = 0{,}441\,DL\lambda^2/c$, và khi đó xung ra dài gấp $\sqrt{2}$ lần. (c) Tìm $\Delta t$ tốt nhất này với $D = \qty{17}{ps/(nm.km)}$ và $L = \qty{100}{km}$. Vì sao một xung ngắn hơn lại ra dài hơn?
:::

## Kim loại và plasma

::: exercise exr:lim-silver-film {level=1 kind=computation}
Bạc có một electron tự do cho mỗi nguyên tử, $N_\mathrm{e} = \qty{5.86e28}{m^{-3}}$ [@ashcroft1976]. Một màng bạc trên thủy tinh tạo thành một gương cho một ít ánh sáng đi qua (@fig:lim-exr-film). (a) Tìm $\omega_\mathrm{p}$, $\hbar\omega_\mathrm{p}$ và $\lambda_\mathrm{p}$ theo mô hình electron tự do. (b) Tìm $\kappa$ ở \qty{550}{nm}, và độ sâu mà sau đó độ rọi năng lượng giảm còn $1/\mathrm{e}$. (c) Màng phải dày bao nhiêu để nó cho đi qua \qty{1}{\%} ánh sáng đi vào nó? Bạc thực trở nên trong suốt gần \qty{320}{nm}. Vì sao mô hình electron tự do đặt bờ này quá xa vào vùng tử ngoại?

::: figure fig:lim-exr-film {fig=e3-13-exr-film width=0.7}
Một màng bạc mỏng trên một tấm thủy tinh. Phần lớn ánh sáng chiếu tới màng bị phản xạ. Ánh sáng đi vào màng tắt dần trong vài chục nanômét, và một màng mỏng cho một ít ánh sáng đó đi qua.
:::
:::

::: exercise exr:lim-slant-radio {level=2 kind=derivation}
Một sóng vô tuyến rời mặt đất dưới góc $\theta_0$ so với phương thẳng đứng và đi lên một lớp phẳng của tầng điện li (@fig:lim-exr-slant). Dưới lớp này $n = 1$. Trong lớp, $n$ giảm theo độ cao, như @eq:lim-free cho. (a) Định luật Snell đúng ở mỗi độ cao, $\sin\theta_0 = n\sin\theta$. Chứng tỏ rằng sóng quay trở lại ở nơi $n = \sin\theta_0$. (b) Chứng tỏ rằng lớp này gửi trở lại các sóng có tần số đến $f = f_\mathrm{p,max}/\cos\theta_0$, với $f_\mathrm{p,max}$ là tần số plasma lớn nhất của lớp. (c) Với $f_\mathrm{p,max} = \qty{9.0}{MHz}$, tìm tần số này khi $\theta_0 = 60^\circ$ và $75^\circ$. Coi lớp như một gương ở độ cao \qty{300}{km} trên mặt đất phẳng, và tìm khoảng cách tới nơi sóng rơi xuống.

::: figure fig:lim-exr-slant {fig=e3-13-exr-slant width=0.8}
Một sóng vô tuyến phát xiên vào một lớp của tầng điện li, không theo tỉ lệ. Chiết suất giảm theo độ cao trong lớp, nên tia lệch xa phương thẳng đứng, quay đầu ở điểm cao nhất của nó và trở xuống ở xa máy phát.
:::
:::

::: exercise exr:lim-gps-tec {level=2 kind=data}
Một máy thu nhận tín hiệu của một vệ tinh định vị ở \qty{1575.42}{MHz} và ở \qty{1227.60}{MHz} (@fig:lim-exr-gps). Tín hiệu có tần số thấp hơn dường như đến từ xa hơn \qty{3.0}{m} so với tín hiệu có tần số cao hơn. Dùng @eq:lim-tec. (a) Tìm TEC dọc theo đường truyền. (b) Tìm quãng đường thêm của mỗi tín hiệu. (c) Một tổ hợp của hai quãng đường đo được loại bỏ được tầng điện li. Tìm các hệ số $a$ và $b$, với $a + b = 1$, để $aL_1 + bL_2$ không phụ thuộc vào TEC.

::: figure fig:lim-exr-gps {fig=e3-13-exr-gps width=0.8}
Một vệ tinh định vị gửi hai tín hiệu tới một máy thu trên mặt đất, không theo tỉ lệ. Cả hai đi qua tầng điện li theo cùng một đường. Độ trễ nhóm tăng theo $1/f^2$, nên tín hiệu có tần số thấp hơn đến muộn hơn.
:::
:::

::: exercise exr:lim-ito {level=3 kind=context}
Nhiều cửa kính và màn hình cảm ứng được phủ một màng mỏng indi thiếc ôxit, một chất dẫn điện trong suốt (@fig:lim-exr-low-e). Xét một màng có $N_\mathrm{e} = 1{,}0 \times 10^{27}$ electron tự do trong một mét khối. Trong vật liệu này mỗi electron chuyển động như thể nó có khối lượng $0{,}35\,m_\mathrm{e}$, và các electron liên kết tạo ra một nền $\varepsilon_\infty = 3{,}8$, sao cho $n^2 = \varepsilon_\infty - \omega_\mathrm{p}^2/\omega^2$, với $m_\mathrm{e}$ được thay bằng $0{,}35\,m_\mathrm{e}$ trong $\omega_\mathrm{p}$. Bỏ qua sự tắt dần. (a) Tìm bước sóng trong chân không mà ở trên nó màng phản xạ toàn bộ ánh sáng. (b) Tìm $n$ và độ phản xạ khi tới vuông góc ở \qty{550}{nm}. (c) Vì sao một màng như vậy giữ ấm căn phòng vào mùa đông? Một căn phòng ấm bức xạ chủ yếu gần \qty{10}{\mu m}.

::: figure fig:lim-exr-low-e {fig=e3-13-exr-low-e width=0.8}
Một cửa kính có màng mỏng chất dẫn điện trong suốt ở mặt trong, không theo tỉ lệ. Ánh sáng nhìn thấy đi qua màng. Bức xạ hồng ngoại của căn phòng ấm bị phản xạ trở lại phòng.
:::
:::

## Tán xạ

::: exercise exr:lim-sunset-light {level=1 kind=computation}
Lấy độ dày quang học của không khí sạch theo phương thẳng đứng là $\tau = 0{,}097\,(\qty{550}{nm}/\lambda)^4$ (@sec:lim-scattering). (a) Tìm $\tau$ ở \qty{450}{nm} và ở \qty{700}{nm}. (b) Bao nhiêu phần ánh sáng Mặt Trời của mỗi màu tới được mặt đất khi Mặt Trời ở thiên đỉnh, $m = 1$, và khi Mặt Trời ở đường chân trời, $m = 38$? (c) Tỉ số giữa màu lam và màu đỏ trong ánh sáng Mặt Trời trực tiếp thay đổi bao nhiêu lần từ trưa đến lúc hoàng hôn?
:::

::: exercise exr:lim-fibre-rayleigh {level=1 kind=estimation}
Các sợi quang silica nung chảy tốt nhất mất 0,14 dB mỗi kilômét ở \qty{1550}{nm} [@tamura2018]. Giả sử toàn bộ sự mất mát này đến từ sự tán xạ bởi những biến thiên mật độ bị đông cứng trong thủy tinh. (a) Khi đó định luật $1/\lambda^4$ cho mất mát bao nhiêu ở \qty{1310}{nm} và ở \qty{850}{nm}? (b) Sau chiều dài bao nhiêu thì công suất giảm còn \qty{1}{\%} ở mỗi bước sóng trong ba bước sóng? (c) Vì sao các đường truyền dài không dùng những bước sóng còn dài hơn nữa?
:::

::: exercise exr:lim-resonance-cross-section {level=3 kind=derivation}
Một electron dao động thì bức xạ, nên nó mất năng lượng ngay cả khi không có va chạm. (a) Từ công thức Larmor, chứng tỏ rằng một dao động tự do có tần số $\omega_0$ mất năng lượng với tốc độ $\gamma_\mathrm{rad} = 2r_\mathrm{e}\omega_0^2/(3c)$. (b) Thay $\gamma = \gamma_\mathrm{rad}$ vào @eq:lim-scatter và chứng tỏ rằng tại cộng hưởng $\sigma_\mathrm{s} = 3\lambda_0^2/(2\pi)$, không phụ thuộc vào điện tích hay khối lượng của electron. (c) Tìm $\gamma_\mathrm{rad}$ và $\sigma_\mathrm{s}$ cho vạch vàng của natri ở \qty{589}{nm}. Tốc độ phân rã đo được của mức trên của nó là $6{,}16 \times 10^7\ \mathrm{s^{-1}}$ [@kramida2026]. So sánh $\sigma_\mathrm{s}$ với $\sigma_\mathrm{T}$ và với kích thước của nguyên tử.
:::

## Bài thực hành lăng kính

::: exercise exr:lim-lab-apex {level=2 kind=data}
Trong bản ghi mẫu của @tbl:lim-lab-record, góc chiết quang thực của lăng kính là $60{,}20^\circ$, nhưng ảnh chụp từ trên xuống cho $60{,}3^\circ$. (a) Tìm lại chiết suất của các vạch tím và lục từ $\delta_\mathrm{m}$ của chúng, với $A = 60{,}20^\circ$. (b) Hiệu chỉnh các giá trị tham chiếu theo nhiệt độ \qty{22}{°C}, và so sánh. (c) Sự thay đổi của $A$ làm dịch chiết suất và hiệu $n(404{,}66) - n(578{,}0)$ bao nhiêu? Góc chiết quang giới hạn đại lượng nào?
:::

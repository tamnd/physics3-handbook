---
title: Bài tập
source: content/E3-optics/13-light-in-matter/exercises.md
source_hash: "2548346e"
translator: agent
reviewed_by: ""
---

## Electron gắn với lò xo

::: exercise exr:lim-hydrogen-spring {level=1 kind=computation}
Đặt electron của nguyên tử hiđrô vào quả cầu Thomson của @est:lim-spring, với bán kính bằng bán kính quỹ đạo Bohr, $a = \qty{5.29e-11}{m}$. (a) Tìm độ cứng $k_\mathrm{s}$, tần số riêng $\omega_0$ và bước sóng $\lambda_0 = 2\pi c/\omega_0$. (b) Tìm năng lượng phôtôn $\hbar\omega_0$ theo êlectron-vôn. (c) Vạch hấp thụ mạnh nhất của nguyên tử hiđrô ở trạng thái cơ bản, vạch Lyman $\alpha$, nằm ở \qty{121.6}{nm} [@kramida2026]. Mô hình lệch bao xa?
:::

::: exercise exr:lim-water-resonance {level=2 kind=data}
Daimon và Masumura đã đo chiết suất của nước tinh khiết ở \qty{20}{°C} [@daimon2007]. Công thức khớp của họ cho $1{,}34312$ ở \qty{404.7}{nm} và $1{,}33151$ ở \qty{656.3}{nm}. (a) Khớp một cộng hưởng, @eq:lim-straight, qua hai điểm này, và tìm $B$ và $\lambda_0$. (b) Dự đoán chiết suất ở \qty{532}{nm}, và so sánh với giá trị đo được $1{,}33538$. (c) Mô hình cho chiết suất ở tần số thấp là $\sqrt{1 + B}$. So sánh giá trị này với 8,9, căn bậc hai của hằng số điện môi của nước (@sec:lit-matter), và giải thích sự khác nhau. (d) Tìm $N_\mathrm{e}$, và so sánh với số phân tử nước trong một mét khối. Mỗi phân tử có 8 electron lớp ngoài.
:::

::: exercise exr:lim-air-index {level=2 kind=estimation}
Không khí ở \qty{0}{°C} và 1 atm có chiết suất $1{,}000293$ đối với ánh sáng vàng \qty{589}{nm} (@sec:lit-matter), và chứa $2{,}69 \times 10^{25}$ phân tử trong một mét khối. Lấy một cộng hưởng ở $\lambda_0 = \qty{100}{nm}$. (a) Dùng @eq:lim-dilute-index và @eq:lim-chi để tìm $\omega_\mathrm{p}^2$ và $N_\mathrm{e}$. (b) Mỗi phân tử có bao nhiêu electron tham gia? Một phân tử nitơ có 10 electron lớp ngoài. (c) Vì sao $n - 1$ của chất khí tăng tỉ lệ với áp suất, khi nhiệt độ không đổi?
:::

::: exercise exr:lim-x-ray {level=2 kind=computation}
Tia X bước sóng \qty{0.154}{nm}, từ một ống có bia đồng, chiếu vào thủy tinh dưới một góc sượt nhỏ $\theta$, đo từ mặt thủy tinh (@fig:lim-exr-xray). Tần số của chúng cao hơn rất nhiều so với mọi tần số cộng hưởng của silic và ôxi, kể cả của các electron lớp trong. Coi thủy tinh là $\mathrm{SiO_2}$ có khối lượng riêng \qty{2510}{kg/m^3}, với cả 30 electron của mỗi đơn vị đều chuyển động tự do. (a) Tìm $N_\mathrm{e}$ và $\omega_\mathrm{p}$. (b) Chứng tỏ rằng $n = 1 - \delta$ với $\delta = \omega_\mathrm{p}^2/(2\omega^2)$, và tìm $\delta$. (c) Định luật Snell với góc đo từ mặt phân cách có dạng $\cos\theta = n\cos\theta_\mathrm{t}$. Chứng tỏ rằng tia X bị phản xạ toàn phần khi góc sượt nhỏ hơn $\theta_\mathrm{c} \approx \sqrt{2\delta}$, và tìm góc đó theo độ.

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

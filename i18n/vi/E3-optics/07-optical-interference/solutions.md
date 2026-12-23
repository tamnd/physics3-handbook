---
title: Lời giải
source: content/E3-optics/07-optical-interference/solutions.md
source_hash: "4c2c0f83"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ifr-ready
1. $I_\mathrm{max} = (\sqrt{I_1} + \sqrt{I_1/4})^2 = 2{,}25I_1$ và $I_\mathrm{min} = (\sqrt{I_1} - \sqrt{I_1/4})^2 = 0{,}25I_1$.
2. $\Delta = d\sin\theta = \qty{1.0}{m} \times \sin 30^\circ = \qty{0.50}{m}$.
3. Từ không khí vào nước, $r = (1 - 1{,}333)/2{,}333 = -0{,}143$, nên trường đổi dấu. Từ nước ra không khí, $r = +0{,}143$, và dấu giữ nguyên.
4. $L_\mathrm{opt} = 1{,}333 \times \qty{1.0}{\micro m} = \qty{1.333}{\micro m}$, và $\lambda_n = \qty{600}{nm}/1{,}333 = \qty{450}{nm}$.
5. $\lvert 1 + 0{,}5e^{i\pi/3} \rvert^2 = 1 + 0{,}25 + 2 \times 0{,}5\cos 60^\circ = 1{,}75$, nên môđun bằng 1,323.
:::

::: answer chk:ifr-two-beams
1. $I_\mathrm{max} = (2 + 1)^2 = \qty{9.0}{W/m^2}$, $I_\mathrm{min} = (2 - 1)^2 = \qty{1.0}{W/m^2}$ và $\mathcal{V} = 8/10 = 0{,}8$.
2. $\delta = 2\pi \times 0{,}75/0{,}60 = 2{,}5\pi$, tức là quá hai vòng trọn một phần tư vòng. Vậy $\cos\delta = 0$ và $I = I_1 + I_2$: điểm đó ở giữa sáng và tối.
3. $I_2/I_1 = 0{,}01$, nên $\mathcal{V} = 2 \times 0{,}1/1{,}01 = 0{,}198$.
4. Hai đèn là hai nguồn riêng biệt. Pha của chúng nhảy ngẫu nhiên và độc lập, nên số hạng giao thoa có trung bình bằng không và các độ rọi năng lượng cộng lại.
:::

::: answer chk:ifr-young
1. $\Delta y = \qty{532e-9}{m} \times \qty{1.5}{m}/\qty{0.50e-3}{m} = \qty{1.60}{mm}$.
2. Giãn xa nhau hơn, vì $\Delta y = \lambda L/d$ tăng khi $d$ giảm.
3. Vân trung tâm màu trắng. Mép trong của vân sáng thứ nhất màu lam hoặc tím, vì sóng ngắn có khoảng vân nhỏ nhất.
4. Khi tới gần như sát mặt, trường phản xạ bị đổi dấu, $r \to -1$, nên hai chùm gặp nhau lệch nhịp nửa vòng.
5. $0{,}0000174 \times \qty{2.54e7}{nm} = \qty{442}{nm}$.
:::

::: answer chk:ifr-films
1. Tối ở chỗ $2nd = m\lambda$, nên $d = m\lambda/(2n) = \qty{225}{nm}$ và \qty{450}{nm}.
2. Cả hai. Từ không khí vào nước và từ nước vào thủy tinh đều là đi tới chiết suất lớn hơn.
3. $\alpha = \lambda/(2\Delta x) = \qty{550e-9}{m}/\qty{0.40e-3}{m} = \qty{1.4e-3}{rad}$.
4. $r_3 = \sqrt{3 \times \qty{589e-9}{m} \times \qty{1.0}{m}} = \qty{1.33}{mm}$.
5. $d = \qty{650}{nm}/(4 \times 1{,}377) = \qty{118}{nm}$.
:::

## Hai chùm sáng

::: answer exr:ifr-visibility
(a) $\mathcal{V} = 0{,}6$ và $I_\mathrm{max}/I_\mathrm{min} = 4$. (b) $I_2/I_1 = (2 - \sqrt{3})^2 = 0{,}0718$.
:::

::: solution exr:ifr-visibility
(a) Với $I_2 = I_1/9$, $\sqrt{I_1I_2} = I_1/3$. Vậy $\mathcal{V} = (2/3)/(10/9) = 0{,}6$. Ngoài ra $I_\mathrm{max} = (1 + 1/3)^2I_1 = 1{,}778I_1$ và $I_\mathrm{min} = (1 - 1/3)^2I_1 = 0{,}444I_1$, nên tỉ số của chúng bằng 4.

(b) Đặt $x = I_2/I_1$. Khi đó $2\sqrt{x}/(1 + x) = 0{,}5$, nên $x - 4\sqrt{x} + 1 = 0$. Đây là phương trình bậc hai theo $\sqrt{x}$, có nghiệm $\sqrt{x} = 2 - \sqrt{3} = 0{,}268$ nhỏ hơn 1. Vậy $x = 0{,}0718$: chùm có 7 phần trăm công suất cho các vân có độ rõ bằng một nửa.
:::

::: answer exr:ifr-max-visibility
(a) $(\sqrt{I_1} - \sqrt{I_2})^2 \ge 0$ cho $2\sqrt{I_1I_2} \le I_1 + I_2$. (b) Trung bình bằng $I_1 + I_2$.
:::

::: solution exr:ifr-max-visibility
(a) $(\sqrt{I_1} - \sqrt{I_2})^2 = I_1 + I_2 - 2\sqrt{I_1I_2}$, và bình phương không bao giờ âm. Vậy $2\sqrt{I_1I_2} \le I_1 + I_2$, và $\mathcal{V} \le 1$. Bình phương chỉ bằng không khi $\sqrt{I_1} = \sqrt{I_2}$, nên $\mathcal{V} = 1$ chỉ với hai chùm bằng nhau.

(b) Trung bình của $\cos\delta$ trong trọn một vòng là $(1/2\pi)\int_0^{2\pi}\cos\delta\,\mathrm{d}\delta = 0$. Vậy trung bình của @eq:ifr-two-beam là $I_1 + I_2$, tổng của riêng hai chùm. Các vân chuyển ánh sáng từ những chỗ tối sang những chỗ sáng, và tổng giữ nguyên.
:::

::: answer exr:ifr-crossed
(a) Số hạng chéo là $2E_1E_2\cos\psi\cos\delta$. (b) $\cos 90^\circ = 0$. (c) $\mathcal{V} = 0{,}5$.
:::

::: solution exr:ifr-crossed
(a) Với các trường phức $\tilde{\mathbf{E}}_1 = \mathbf{E}_1$ và $\tilde{\mathbf{E}}_2 = \mathbf{E}_2e^{i\delta}$, trung bình của bình phương trường bằng một nửa của $\lvert\mathbf{E}_1 + \mathbf{E}_2e^{i\delta}\rvert^2 = E_1^2 + E_2^2 + 2\,\mathbf{E}_1\cdot\mathbf{E}_2\cos\delta$. Tích vô hướng bằng $E_1E_2\cos\psi$. Nhân với $\tfrac12 c\varepsilon_0$ để được $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\psi\cos\delta$.

(b) Với $\psi = 90^\circ$, số hạng cuối bằng không với mọi $\delta$, nên $I = I_1 + I_2$ ở mọi nơi.

(c) Giờ số hạng chéo chỉ lớn bằng một nửa, nên $I_\mathrm{max} = 3I_1$, $I_\mathrm{min} = I_1$ và $\mathcal{V} = 2/4 = 0{,}5$.
:::

::: answer exr:ifr-coherence
(a) $\ell_\mathrm{c} \approx \qty{30}{\micro m}$. (b) Khoảng 55 vân, so với khoảng 2 vân trong ánh sáng trắng. (c) Khoảng \qty{0.2}{m}.
:::

::: solution exr:ifr-coherence
(a) $\Delta\lambda = \qty{10}{nm}$, nên $\ell_\mathrm{c} \approx 550^2/10\ \mathrm{nm} = \qty{30250}{nm}$, khoảng \qty{30}{\micro m}.

(b) Các vân còn thấy được cho tới khi hiệu đường đi đạt $\ell_\mathrm{c}$. Mỗi vân thêm một bước sóng đường đi, nên số vân vào khoảng $\ell_\mathrm{c}/\lambda = \lambda/\Delta\lambda = 55$. Ánh sáng trắng có $\Delta\lambda \approx \qty{300}{nm}$ cho $550/300$, khoảng 2, như ở @fig:ifr-white-fringes.

(c) $\ell_\mathrm{c} \approx (\qty{632.8}{nm})^2/\qty{0.002}{nm} = \qty{2.0e8}{nm} = \qty{0.20}{m}$.
:::

## Khe và gương

::: answer exr:ifr-young-measure
$\lambda = \qty{630}{nm}$.
:::

::: solution exr:ifr-young-measure
Mười một vân liên tiếp trải trên mười khoảng vân, nên $\Delta y = \qty{2.70}{mm}$. @eq:ifr-spacing cho $\lambda = \Delta y\,d/L = \qty{2.70e-3}{m} \times \qty{0.70e-3}{m}/\qty{3.00}{m} = \qty{6.3e-7}{m} = \qty{630}{nm}$. Đo qua nhiều khoảng vân làm sai số nhỏ của mỗi dấu ít ảnh hưởng hơn.
:::

::: answer exr:ifr-young-shift
(a) $\Delta y = \qty{3.80}{mm}$. (b) 8,22 vân, tức \qty{41.6}{mm}, về phía khe bị che.
:::

::: solution exr:ifr-young-shift
(a) Trong nước, bước sóng là $\lambda/n$ (@eq:lit-lambda-n), nên khoảng vân giảm còn $\qty{5.06}{mm}/1{,}333 = \qty{3.80}{mm}$. Các đường đi vẫn như cũ, nhưng mỗi đường chứa số bước sóng nhiều gấp 1,333 lần.

(b) Tấm thủy tinh thêm quang lộ $(n - 1)t = 0{,}52 \times \qty{10}{\micro m} = \qty{5.2}{\micro m}$ cho một chùm. Quang lộ này bằng $5{,}2/0{,}6328 = 8{,}22$ bước sóng, nên hình ảnh vân dịch đi 8,22 vân, tức $8{,}22 \times \qty{5.06}{mm} = \qty{41.6}{mm}$. Điểm có hai quang lộ bằng nhau dịch về phía khe bị che, vì đường đi hình học từ khe đó phải ngắn hơn. Phần thêm \qty{5.2}{\micro m} nhỏ hơn độ dài kết hợp của laser rất nhiều, nên các vân vẫn sắc nét. Trong ánh sáng trắng, các vân sẽ biến mất khỏi vùng giữa màn.
:::

::: answer exr:ifr-cliff
(b) Bằng không ở đường chân trời; cực đại thứ nhất ở $0{,}269^\circ$. (c) $0{,}537^\circ$.
:::

::: solution exr:ifr-cliff
(a) Mặt biển lặng đóng vai trò gương. Chảo ăng-ten thu sóng phản xạ như thể sóng đến từ ảnh của chảo ở độ sâu $h$ dưới mặt biển. Chảo và ảnh của chảo cách nhau $2h$ theo phương thẳng đứng, và nguồn ở xa gửi các tia song song có góc ngẩng $\theta$. Như với hai khe (@eq:itf-far-delta), hiệu đường đi là $2h\sin\theta$.

(b) Sự phản xạ thêm nửa vòng, nên $\delta = 2\pi(2h\sin\theta)/\lambda + \pi$. Ở đường chân trời $\delta = \pi$, và hai sóng triệt tiêu nhau: tín hiệu bằng không. Cực đại thứ nhất có $2h\sin\theta = \lambda/2$, nên $\sin\theta = 1{,}50/320 = 0{,}00469$ và $\theta = 0{,}269^\circ$.

(c) Hai cực đại kề nhau có $2h\sin\theta$ chênh nhau $\lambda$. Với góc nhỏ, góc ngẩng thay đổi $\lambda/(2h) = \qty{9.38e-3}{rad} = 0{,}537^\circ$. Vách đá là gương Lloyd cho sóng vô tuyến, với chảo ăng-ten ở vị trí màn, còn nguồn và ảnh của nguồn ở rất xa.
:::

::: hint exr:ifr-cliff
Thay sự phản xạ bằng ảnh của chảo ăng-ten dưới mặt biển. Sau đó coi chảo và ảnh của chảo là hai khe cùng nhận một sóng phẳng.
:::

## Màng mỏng

::: answer exr:ifr-soap-400
(a) \qty{711}{nm} và \qty{427}{nm}. (b) \qty{533}{nm}. (c) Màu tía.
:::

::: solution exr:ifr-soap-400
(a) $2nd = 2 \times 1{,}333 \times \qty{400}{nm} = \qty{1066.4}{nm}$. Các bước sóng sáng là $2nd/(m + \tfrac12)$: 2132,8; 710,9; 426,6 và \qty{304.7}{nm}. Trong vùng nhìn thấy, đó là \qty{711}{nm}, đỏ thẫm, và \qty{427}{nm}, tím.

(b) Các bước sóng tối là $2nd/m$: 1066,4; 533,2 và \qty{355.5}{nm}. Ánh sáng lục \qty{533}{nm} không bị phản xạ.

(c) Đỏ và tím mà không có lục trông màu tía. Màng ở @ex:ifr-soap-300 làm ngược lại: màng đó phản xạ lục và mất tím.
:::

::: answer exr:ifr-oil
(a) $d = \qty{536}{nm}$. (b) \qty{592}{nm} và \qty{423}{nm}.
:::

::: solution exr:ifr-oil
(a) Dầu trên nước có một lần phản xạ đổi dấu, nên các bước sóng sáng thỏa mãn $2nd = (m + \tfrac12)\lambda$. Hai bậc kề nhau cho $(m + \tfrac12) \times 630 = (m + \tfrac32) \times 450$, nên $180m = 360$ và $m = 2$. Khi đó $2nd = 2{,}5 \times \qty{630}{nm} = \qty{1575}{nm}$, và $d = 1575/(2 \times 1{,}47)\ \mathrm{nm} = \qty{536}{nm}$.

(b) Định luật Snell cho $\sin\theta_\mathrm{t} = 0{,}5/1{,}47 = 0{,}340$, nên $\cos\theta_\mathrm{t} = 0{,}940$. Theo @eq:ifr-film-rule, mỗi bước sóng sáng giảm theo thừa số này, còn $630 \times 0{,}940 = \qty{592}{nm}$ và $450 \times 0{,}940 = \qty{423}{nm}$. Các màu dịch về phía lam khi bạn nhìn xiên hơn.
:::

::: answer exr:ifr-hair
(a) $\alpha = \qty{1.18e-3}{rad}$. (b) \qty{88}{\micro m}. (c) Các vân sít lại, còn cách nhau \qty{0.188}{mm}.
:::

::: solution exr:ifr-hair
(a) 41 vân trải trên 40 khoảng vân, nên khoảng vân là $\qty{10.0}{mm}/40 = \qty{0.250}{mm}$. @eq:ifr-wedge cho $\alpha = \lambda/(2\Delta x) = \qty{589e-9}{m}/\qty{0.500e-3}{m} = \qty{1.18e-3}{rad}$.

(b) Sợi tóc ở cách đường tiếp xúc \qty{75.0}{mm}, nên độ dày sợi tóc là $\alpha \times \qty{75.0}{mm} = \qty{0.088}{mm}$, tức \qty{88}{\micro m}. Đây là độ dày điển hình của tóc người.

(c) Trong nước, bước sóng là $\lambda/1{,}333$, nên khoảng vân giảm còn $\qty{0.250}{mm}/1{,}333 = \qty{0.188}{mm}$. Các lần phản xạ từ thủy tinh vào nước và từ nước vào thủy tinh vẫn giữ cùng dấu như trước, nên đường tiếp xúc vẫn tối. Các vân mờ hơn, vì các mặt phản xạ ít hơn.
:::

::: answer exr:ifr-newton-water
(b) $1/\sqrt{1{,}333} = 0{,}866$ với các đường kính, gần với $7/8 = 0{,}875$ của Newton, và $1/1{,}333 = 0{,}750$ với các khe hở, đúng $3/4$ của ông. (c) $r_{10} = \qty{3.15}{mm}$.
:::

::: solution exr:ifr-newton-water
(a) Tia đi qua khe hở giờ có quang lộ $2nd$. Từ thủy tinh vào nước giữ nguyên dấu, còn từ nước vào thủy tinh làm đổi dấu, nên vẫn có một nửa vòng. Các vân tròn tối có $2nd = m\lambda$, và với $d = r^2/(2R)$, điều này cho $r_m = \sqrt{m\lambda R/n}$.

(b) Ở một vân tròn cho trước, khe hở bằng $1/n = 0{,}750$ lần khe hở khi có không khí, đúng tỉ số ba trên bốn của Newton. Các đường kính giảm theo $1/\sqrt{n} = 0{,}866$, gần với tỉ số bảy trên tám của ông, tức 0,875. Newton đoán rằng tỉ số các khe hở bằng tỉ số các sin trong sự khúc xạ, tức là $1/n$.

(c) $r_{10} = \qty{3.64}{mm}/\sqrt{1{,}333} = \qty{3.15}{mm}$.
:::

::: answer exr:ifr-coating-design
(b) $R \approx 0{,}0123$, so với 0,0125 từ tổng đầy đủ. (c) Thủy tinh có $n_\mathrm{g} = n_\mathrm{c}^2 = 1{,}90$.
:::

::: solution exr:ifr-coating-design
(a) Lớp một phần tư bước sóng có $D = \pi$ và $e^{-iD} = -1$, nên $r = (r_1 - r_2)/(1 - r_1r_2)$. Với $r_1 = (1 - n_\mathrm{c})/(1 + n_\mathrm{c})$ và $r_2 = (n_\mathrm{c} - n_\mathrm{g})/(n_\mathrm{c} + n_\mathrm{g})$, nhân cả tử và mẫu với $(1 + n_\mathrm{c})(n_\mathrm{c} + n_\mathrm{g})$. Tử số trở thành $2(n_\mathrm{g} - n_\mathrm{c}^2)$ và mẫu số trở thành $2(n_\mathrm{g} + n_\mathrm{c}^2)$. Bình phương $r$ cho @eq:ifr-coating-r.

(b) $r_1 = -0{,}37851/2{,}37851 = -0{,}15914$ và $r_2 = -0{,}14001/2{,}89703 = -0{,}04833$. Khi đó $r \approx -0{,}11081$ và $R \approx 0{,}0123$. Tổng đầy đủ cho 0,0125, nên hai chùm này mang gần như toàn bộ hiệu ứng.

(c) Sự phản xạ triệt tiêu khi $n_\mathrm{g} = n_\mathrm{c}^2 = 1{,}90$. Thủy tinh flint nặng có chiết suất gần 1,90 sẽ hầu như không phản xạ ở \qty{550}{nm} khi có một lớp MgF₂.
:::

::: hint exr:ifr-coating-design
Ở câu (a), đặt $e^{-iD} = -1$, viết $r_1$ và $r_2$ theo các chiết suất, rồi khử mẫu. Nhân khai triển các tích, và các số hạng chéo triệt tiêu nhau từng cặp.
:::

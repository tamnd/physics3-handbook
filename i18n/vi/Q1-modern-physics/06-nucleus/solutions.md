---
title: Lời giải
source: content/Q1-modern-physics/06-nucleus/solutions.md
source_hash: "52335e11"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rth-thomson-atom
1. Theo @eq:rth-number-density, $n = (\qty{2.70}{g/cm^3}) \times (\qty{6.022e23}{mol^{-1}})/(\qty{26.98}{g/mol}) = \qty{6.026e22}{cm^{-3}} = \qty{6.026e28}{m^{-3}}$, và @eq:rth-atom-radius cho $R = \qty{0.1582}{nm}$. Theo @eq:rth-thomson-max, $\theta_\mathrm{max} = 13 \times \qty{1.440}{MeV.fm}/(\qty{7.7}{MeV} \times \qty{1.582e5}{fm}) = \qty{1.54e-5}{rad}$, tức $0{,}00088°$, nhỏ hơn sáu lần so với vàng.
2. Các cú đẩy hướng ngẫu nhiên quanh chùm tia, nên chúng triệt tiêu nhau một phần. Với các cú đẩy độc lập, các bình phương trung bình cộng lại, nên bình phương trung bình của góc tăng theo $N$, còn góc tăng theo $\sqrt{N}$.
3. $N$ tăng gấp đôi, nên theo @eq:rth-thomson-width, $\theta_0$ tăng $\sqrt{2}$ lần. Số mũ trong @eq:rth-rayleigh giảm một nửa, nên tỉ lệ mới bằng căn bậc hai của tỉ lệ cũ, $\sqrt{6{,}7 \times 10^{-8}} = 2{,}6 \times 10^{-4}$.
:::

::: answer chk:rth-large-angles
1. Tấm chì chặn mọi hạt alpha lẽ ra đi thẳng từ nguồn tới màn. Vậy mỗi chớp sáng đều do một hạt bị vật phản xạ hắt trở lại, trừ một chớp sáng mỗi phút do không khí gây ra.
2. $(197/27)^{3/2} = 19{,}7$. Bảng cho $67/3{,}4 = 19{,}7$, trùng khớp trong phạm vi sai số làm tròn.
3. Điện trường của điện tích điểm tăng theo $1/r^2$ không giới hạn khi $r$ giảm. Điện trường của quả cầu Thomson ngừng tăng ở bề mặt, $R = \qty{0.1593}{nm}$. Tỉ số hai lực là $(R/d)^2 = (\qty{159300}{fm}/\qty{29.55}{fm})^2 = 2{,}9 \times 10^7$.
:::

::: answer chk:rth-orbits
1. Với $z = 1$, @eq:rth-closest cho $d = 79 \times \qty{1.440}{MeV.fm}/\qty{5.0}{MeV} = \qty{22.75}{fm}$.
2. Theo @eq:rth-impact, $b = (d/2)\cot 30° = 0{,}866d$. Theo @eq:rth-rmin, $r_\mathrm{min} = (d/2)(1 + 1/\sin 30°) = 1{,}5d$.
3. Lực luôn đẩy hạt ra xa, nên hạt chậm dần trên đường tiến vào. Hạt bay thẳng vào hạt nhân dừng lại ở khoảng cách $d$ rồi quay trở lại. Với vàng ở $\qty{7.7}{MeV}$, $d = \qty{29.55}{fm}$ lớn hơn hạt nhân.
:::

::: answer chk:rth-cross-section
1. $(d/4)^2$ là diện tích, còn $\sin^4(\theta/2)$ là số thuần tuý. Góc khối là diện tích trên mặt cầu chia cho bình phương bán kính, nên cũng là số thuần tuý. Đơn vị steradian chỉ được ghi ra để nói rằng diện tích được tính trên một đơn vị góc khối.
2. Cả hai đều tỉ lệ với $d^2$, tức tỉ lệ với $1/K^2$. Số đếm ở $90°$ và tỉ lệ hạt lệch quá $90°$ đều giảm 4 lần.
3. Trong lá mỏng, mỗi hạt gặp nhiều nhất một cú đẩy mạnh, nên $nt\sigma \ll 1$ và @eq:rth-count đúng. Hạt cũng mất ít năng lượng trong lá mỏng, nên mọi hạt có cùng $K$.
:::

## Bài tập

::: answer exr:rth-thick-thomson
$N = 4708$, $\theta_0 = 0{,}298°$, góc có xác suất lớn nhất là $0{,}211°$, và tỉ lệ hạt lệch quá $1°$ là $1{,}3 \times 10^{-5}$.
:::

::: solution exr:rth-thick-thomson
Theo @eq:rth-atoms-crossed, $N = 3t/(4R) = 3 \times \qty{1.0e-6}{m}/(4 \times \qty{1.593e-10}{m}) = 4708$. Theo @eq:rth-thomson-width, $\theta_0 = \sqrt{2N/3}\,\theta_\mathrm{max} = 56{,}03 \times 0{,}00531° = 0{,}298°$. Góc có xác suất lớn nhất là $\theta_0/\sqrt{2} = 0{,}211°$. Theo @eq:rth-rayleigh, $P(>1°) = \exp(-(1/0{,}298)^2) = \mathrm{e}^{-11{,}28} = 1{,}3 \times 10^{-5}$. Lá dày gấp 2,5 lần làm hình nón rộng thêm $\sqrt{2{,}5} = 1{,}58$ lần, nhưng vẫn gần như không làm hạt nào lệch quá một độ.
:::

::: answer exr:rth-heavy-light
(a) $V = Mv/(M + m)$ và $u = mv/(M + m)$. (b) $\sin\theta_\mathrm{max} = u/V = m/M$. (c) $1/7294 = \qty{1.37e-4}{rad}$, tức $0{,}0079°$.
:::

::: solution exr:rth-heavy-light
(a) Khối tâm chuyển động với vận tốc $V = Mv/(M + m)$. Trong hệ khối tâm, vật nặng chuyển động với tốc độ $u = v - V = mv/(M + m)$. (b) Va chạm đàn hồi giữ nguyên $u$ trong hệ này. Sau va chạm, vật nặng có vận tốc bằng $V$ cộng với một vectơ dài $u$ có thể hướng theo bất kì phương nào. Đầu mút của các vectơ này nằm trên đường tròn bán kính $u$ có tâm ở đầu mút của $V$. Vì $m < M$ nên $u < V$, và đường tròn không chứa gốc toạ độ. Góc lớn nhất ứng với đường thẳng từ gốc tiếp xúc với đường tròn. Bán kính tới tiếp điểm vuông góc với đường thẳng ấy, nên $\sin\theta_\mathrm{max} = u/V = m/M$. (c) Với hạt alpha và electron, $m/M = 1/7294$, và $\theta_\mathrm{max} = \qty{1.37e-4}{rad} = 0{,}0079°$.
:::

::: answer exr:rth-rayleigh
(a) $(2\theta/\theta_0^2)\exp(-\theta^2/\theta_0^2)\,\mathrm{d}\theta$. (b) Đạo hàm bằng không tại $\theta = \theta_0/\sqrt{2}$. (c) $\theta_0^2$.
:::

::: solution exr:rth-rayleigh
(a) Tỉ lệ hạt lệch trong khoảng từ $\theta$ đến $\theta + \mathrm{d}\theta$ là $P(>\theta) - P(>\theta + \mathrm{d}\theta) = -(\mathrm{d}P/\mathrm{d}\theta)\,\mathrm{d}\theta = (2\theta/\theta_0^2)\exp(-\theta^2/\theta_0^2)\,\mathrm{d}\theta$. (b) Đạo hàm của $\theta\exp(-\theta^2/\theta_0^2)$ là $(1 - 2\theta^2/\theta_0^2)\exp(-\theta^2/\theta_0^2)$. Nó bằng không tại $\theta = \theta_0/\sqrt{2}$, dương khi $\theta$ nhỏ hơn giá trị này và âm khi lớn hơn. (c) Đặt $x = \theta^2/\theta_0^2$, giá trị trung bình của $\theta^2$ là $\int_0^\infty \theta_0^2\,x\,\mathrm{e}^{-x}\,\mathrm{d}x = \theta_0^2$. Kết quả này phù hợp với @eq:rth-thomson-width, trong đó $\theta_0^2$ là bình phương trung bình của góc.
:::

::: answer exr:rth-a32
(a) Pb 208, Au 242, Pt 231, Sn 262, Ag 241, Cu 283, Fe 243, Al 242. (b) Giá trị trung bình là 244 và độ lệch chuẩn là 22. (c) Đồng, cao hơn giá trị trung bình 1,8 lần độ lệch chuẩn.
:::

::: solution exr:rth-a32
(a) Với chì, $207^{3/2} = 2978$, và $62/2978 = 208 \times 10^{-4}$; các kim loại khác tính tương tự. (b) Giá trị trung bình của tám thương số là 244,2; độ lệch chuẩn của chúng là 21,8, bằng 9 phần trăm giá trị trung bình. (c) Đồng cao hơn giá trị trung bình $(283{,}2 - 244{,}2)/21{,}8 = 1{,}8$ lần độ lệch chuẩn. Kế đến là chì, thấp hơn giá trị trung bình 1,7 lần độ lệch chuẩn. Trong tám giá trị, có một giá trị lệch 1,8 lần độ lệch chuẩn là chuyện bình thường, nên không kim loại nào thực sự nổi bật.
:::

::: answer exr:rth-field-ratio
$E = \qty{1.30e20}{V/m}$, gấp $2{,}9 \times 10^7$ lần điện trường ở bề mặt nguyên tử Thomson.
:::

::: solution exr:rth-field-ratio
Điện trường của điện tích điểm là $E = Ze/(4\pi\varepsilon_0r^2)$. Với $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$, tích $Ze/(4\pi\varepsilon_0) = 79 \times \qty{1.440}{MV.fm} = \qty{113.8}{MV.fm}$. Khi đó $E = \qty{113.8e6}{V} \times \qty{1e-15}{m}/(\qty{29.55e-15}{m})^2 = \qty{1.30e20}{V/m}$. Tỉ số so với $\qty{4.48e12}{V/m}$ là $2{,}9 \times 10^7$, đúng bằng tỉ số hai lực ở @sec:rth-large-angles.
:::

::: answer exr:rth-charge-law
Các thương số số đếm$/(Z^2/\sqrt{A})$ tản mạn 13 phần trăm, còn các thương số số đếm$/A^{3/2}$ tản mạn 9 phần trăm. Định luật $A^{3/2}$ khớp tốt hơn một chút, nhưng phép kiểm tra quá thô để phân biệt hai định luật.
:::

::: hint exr:rth-charge-law
Với từng kim loại, hãy tính thương số số đếm$/(Z^2/\sqrt{A})$. So sánh hai bộ thương số qua độ lệch chuẩn tương đối, tức độ lệch chuẩn chia cho giá trị trung bình, vì hai bộ số có đơn vị khác nhau.
:::

::: solution exr:rth-charge-law
Các thương số số đếm$/(Z^2/\sqrt{A})$, theo đơn vị $10^{-3}$, là 132,7; 150,7; 144,6; 148,4; 127,0; 137,9; 112,9 và 104,5. Giá trị trung bình của chúng là 132,3; độ lệch chuẩn là 16,7, bằng 12,6 phần trăm giá trị trung bình. Với định luật $A^{3/2}$, @exr:rth-a32 cho 8,9 phần trăm. Hai định luật khác nhau một thừa số $(Z/A)^2$, giảm từ 0,23 với nhôm xuống 0,16 với chì. Vậy số liệu nghiêng về phía $A^{3/2}$. Nhưng lập luận đằng sau cả hai định luật đều thô. Quy tắc Bragg về sự hãm hạt chỉ là gần đúng. Hạt còn mất năng lượng trên đường vào và đường ra, làm tiết diện tán xạ thay đổi theo $1/K^2$. Tấm kim loại chặn hết mọi hạt thì không thể dùng để đo điện tích. Điện tích hạt nhân được xác định từ các lá mỏng, như Mục 5 cho thấy, và từ các vạch tia X của Moseley.
:::

::: answer exr:rth-proton
$d = \qty{22.75}{fm}$, $b = \qty{19.70}{fm}$ và $r_\mathrm{min} = \qty{34.13}{fm}$.
:::

::: solution exr:rth-proton
Với $z = 1$, @eq:rth-closest cho $d = 79 \times \qty{1.440}{MeV.fm}/\qty{5.0}{MeV} = \qty{22.75}{fm}$. Theo @eq:rth-impact, $b = (d/2)\cot 30° = \qty{11.38}{fm} \times 1{,}732 = \qty{19.70}{fm}$. Theo @eq:rth-rmin, $r_\mathrm{min} = (d/2)(1 + 1/\sin 30°) = 3 \times \qty{11.38}{fm} = \qty{34.13}{fm}$.
:::

::: answer exr:rth-rmin-energy
(a) $r^2 - dr - b^2 = 0$. (b) $r_\mathrm{min} = (d/2)(1 + \sqrt{1 + (2b/d)^2}) = (d/2)(1 + 1/\sin(\theta/2))$.
:::

::: solution exr:rth-rmin-energy
(a) Tại điểm gần nhất, vận tốc $v$ vuông góc với bán kính, nên mômen động lượng là $mvr$. Nó bằng $mv_0b$, nên $v = v_0b/r$. Bảo toàn năng lượng cho $K = \frac{1}{2}mv^2 + Kd/r$, vì theo @eq:rth-closest thế năng là $zZe^2/(4\pi\varepsilon_0r) = Kd/r$. Với $\frac{1}{2}mv^2 = Kb^2/r^2$, chia cho $K$ rồi nhân với $r^2$: $r^2 = b^2 + dr$. (b) Nghiệm dương là $r = \frac{1}{2}(d + \sqrt{d^2 + 4b^2}) = (d/2)(1 + \sqrt{1 + (2b/d)^2})$. Theo @eq:rth-impact, $2b/d = \cot(\theta/2)$, và $\sqrt{1 + \cot^2 x} = 1/\sin x$. Vậy $r_\mathrm{min} = (d/2)(1 + 1/\sin(\theta/2))$, chính là @eq:rth-rmin.
:::

::: answer exr:rth-al-recoil
(a) $\tan\theta_\mathrm{lab} = \sin\theta/(\cos\theta + m/M)$. (b) $d = \qty{4.86}{fm}$, $d_\mathrm{cm} = \qty{5.58}{fm}$ và $\theta_\mathrm{lab} = 81{,}6°$.
:::

::: solution exr:rth-al-recoil
(a) Khối tâm chuyển động với vận tốc $V = mv_0/(m + M)$. Trong hệ khối tâm, hạt alpha chuyển động với tốc độ $u = v_0 - V = Mv_0/(m + M)$, cả trước và sau va chạm. Sau va chạm, nó chuyển động theo góc $\theta$. Trong hệ phòng thí nghiệm, vận tốc của hạt có thành phần $u\cos\theta + V$ dọc chùm tia và $u\sin\theta$ theo phương vuông góc. Vậy $\tan\theta_\mathrm{lab} = u\sin\theta/(u\cos\theta + V) = \sin\theta/(\cos\theta + m/M)$, vì $V/u = m/M$. (b) @eq:rth-closest cho $d = 2 \times 13 \times \qty{1.440}{MeV.fm}/\qty{7.7}{MeV} = \qty{4.86}{fm}$, và @eq:rth-recoil-d cho $d_\mathrm{cm} = \qty{4.86}{fm} \times 1{,}148 = \qty{5.58}{fm}$. Với $\theta = 90°$, $\tan\theta_\mathrm{lab} = 1/0{,}148$, nên $\theta_\mathrm{lab} = 81{,}6°$. Với nhôm, cả hai hiệu chỉnh đều cỡ 15 phần trăm.
:::

::: answer exr:rth-backscatter
(a) $K' = K\left((M - m)/(M + m)\right)^2$. (b) $\qty{1.844}{MeV}$ trên vàng và $\qty{1.124}{MeV}$ trên silic.
:::

::: solution exr:rth-backscatter
(a) Trên một đường thẳng, va chạm đàn hồi với vật đứng yên cho vật đang chuyển động vận tốc $v' = v(m - M)/(m + M)$, như ở @sec:collisions-in-1d. Động năng tỉ lệ với bình phương tốc độ, nên $K'/K = \left((M - m)/(M + m)\right)^2$. (b) Với vàng, $(196{,}92 - 4{,}0015)/(196{,}92 + 4{,}0015) = 0{,}96017$, bình phương lên được 0,92192, nên $K' = \qty{1.844}{MeV}$. Với silic, $23{,}9675/31{,}9705 = 0{,}74968$, bình phương lên được 0,56201, nên $K' = \qty{1.124}{MeV}$. Năng lượng của hạt bật trở lại cho biết khối lượng của hạt nhân đã làm nó lệch hướng.
:::

::: answer exr:rth-hard-sphere
(a) $b = a\cos(\theta/2)$. (b) $\mathrm{d}\sigma/\mathrm{d}\Omega = a^2/4$ ở mọi góc, và $\sigma = \pi a^2$. (c) Số đếm trên một đơn vị góc khối sẽ như nhau ở mọi góc.
:::

::: solution exr:rth-hard-sphere
(a) Hạt chạm quả cầu tại điểm mà bán kính hợp với chùm tia góc $\alpha$, với $\sin\alpha = b/a$. Hạt phản xạ trên mặt phẳng tiếp xúc, nên lệch một góc $\theta = 180° - 2\alpha$, và $b = a\sin\alpha = a\cos(\theta/2)$. Đây chính là @eq:hard-disc-angle khi vật thứ hai được giữ cố định. (b) $|\mathrm{d}b/\mathrm{d}\theta| = (a/2)\sin(\theta/2)$, nên @eq:rth-dsdo-general cho $a\cos(\theta/2)(a/2)\sin(\theta/2)/\sin\theta = a^2/4$. Lấy trên toàn bộ góc khối $4\pi$, ta được $\sigma = \pi a^2$, tức diện tích của đĩa mà quả cầu bày ra trước chùm tia. (c) Số đếm hoàn toàn không giảm theo góc. Số đếm của Geiger và Marsden giảm rất nhanh theo góc, như Mục 5 cho thấy. Vậy với các hạt này, hạt nhân vàng không hành xử như quả cầu cứng.
:::

::: answer exr:rth-counter
17,2 hạt mỗi phút ở $30°$, 0,31 hạt mỗi phút ở $90°$, và 0,089 hạt mỗi phút ở $150°$.
:::

::: solution exr:rth-counter
Màn nhìn lá dưới góc khối $\Delta\Omega = \qty{1}{mm^2}/(\qty{10}{mm})^2 = \qty{0.01}{sr}$. Lá có $nt = \qty{2.363e22}{m^{-2}}$, như ở @ex:rth-fraction-90. Theo @eq:rth-rutherford, $\mathrm{d}\sigma/\mathrm{d}\Omega$ bằng $\qty{121.6}{b/sr}$ ở $30°$, $\qty{2.183}{b/sr}$ ở $90°$ và $\qty{0.6268}{b/sr}$ ở $150°$. Theo @eq:rth-detector, ở $30°$ tốc độ đếm là $10^5 \times \qty{2.363e22}{m^{-2}} \times \qty{1.216e-26}{m^2} \times 0{,}01 = 0{,}287$ hạt mỗi giây, tức 17,2 hạt mỗi phút. Tương tự, tốc độ đếm là 0,31 hạt mỗi phút ở $90°$ và 0,089 hạt mỗi phút ở $150°$, tức một chớp sáng trong 11 phút.
:::

::: answer exr:rth-single
Các góc là $0{,}46°$, $1{,}46°$ và $4{,}6°$. Từ khoảng $5°$ trở lên, công thức đúng tới vài phần trăm.
:::

::: hint exr:rth-single
Giải @eq:rth-sigma-beyond để tìm $\cot(\theta/2)$ khi biết $nt\sigma$, dùng $nt = \qty{2.363e22}{m^{-2}}$ và $\pi(d/2)^2 = \qty{6.857e-28}{m^2}$. Với phần thứ hai, hãy tự hỏi nguyên tử bị che chắn làm lệch những hạt có tham số va chạm nào.
:::

::: solution exr:rth-single
Từ @eq:rth-count và @eq:rth-sigma-beyond, $\cot^2(\theta/2) = nt\sigma/(nt\pi(d/2)^2)$, với $nt\pi(d/2)^2 = 1{,}620 \times 10^{-5}$. Khi $nt\sigma = 1$, ta được $\cot(\theta/2) = 248{,}4$ và $\theta = 0{,}46°$. Với 0,1 và 0,01, ta được $\theta = 1{,}46°$ và $4{,}6°$. Đại lượng $nt\sigma(>\theta)$ là số trung bình các cú đẩy làm lệch quá $\theta$ mà một hạt nhận được. Ở chỗ nó bằng 0,01, trong số các hạt đã bị lệch quá $\theta$, khoảng một hạt trong một trăm còn nhận thêm cú đẩy thứ hai như thế. Vậy từ khoảng $5°$ trở lên, công thức đúng tới vài phần trăm. Geiger và Marsden đo từ $5°$ trở lên. Nguyên tử bị che chắn chỉ làm lệch các hạt có $b < R$. Các hạt này phủ kín đĩa $\pi R^2$, nên tiết diện tán xạ toàn phần của nguyên tử vào khoảng $\pi R^2$. Theo @eq:rth-impact, $b = R$ ứng với $\theta = 0{,}0106°$, và $\sigma(>0{,}0106°) = \pi R^2$.
:::

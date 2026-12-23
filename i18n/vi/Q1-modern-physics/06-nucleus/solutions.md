---
title: Lời giải
source: content/Q1-modern-physics/06-nucleus/solutions.md
source_hash: "eacf1f40"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rth-thomson-atom
1. Theo @eq:rth-number-density, $n = (\qty{2.70}{g/cm^3}) \times (\qty{6.022e23}{mol^{-1}})/(\qty{26.98}{g/mol}) = \qty{6.026e22}{cm^{-3}} = \qty{6.026e28}{m^{-3}}$, và @eq:rth-atom-radius cho $R = \qty{0.1582}{nm}$. Theo @eq:rth-thomson-max, $\theta_\mathrm{max} = 13 \times \qty{1.440}{MeV.fm}/(\qty{7.7}{MeV} \times \qty{1.582e5}{fm}) = \qty{1.54e-5}{rad}$, tức $0{,}00088°$, nhỏ hơn sáu lần so với vàng.
2. Các cú đẩy hướng ngẫu nhiên quanh chùm tia, nên chúng triệt tiêu nhau một phần. Với các cú đẩy độc lập, các trung bình bình phương cộng lại, nên trung bình bình phương của góc tăng theo $N$, còn góc tăng theo $\sqrt{N}$.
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

::: answer chk:rth-data
1. Định luật góc so sánh các số đếm ở những góc khác nhau với cùng nguồn và cùng lá. Số hạt trong chùm và số hạt nhân $nt$ có mặt như nhau trong mọi số đếm, nên chúng triệt tiêu trong các tỉ số.
2. Theo quy tắc thời ấy, một nguyên tử làm chậm hạt alpha tỉ lệ với $\sqrt{A}$. Nguyên tử nặng làm chậm mạnh hơn, nên chỉ cần ít nguyên tử nặng hơn để làm chậm bằng một lớp không khí.
3. Số đếm $N$ chớp sáng có độ bất định $\sqrt{N}$, nên muốn đạt 5 phần trăm thì cần $1/\sqrt{N} = 0{,}05$, tức $N = 400$. Với 33,1 chớp mỗi phút, việc này mất $400/33{,}1 = 12{,}1$ phút, nếu số đếm khi không có lá là nhỏ.
:::

::: answer chk:rth-size
1. Ở $150°$ số đếm vẫn theo đúng công thức, nên tới $\qty{30.07}{fm}$ hạt chỉ chịu lực Coulomb. Hai hạt nhân gộp lại nhỏ hơn khoảng cách này, nhưng số liệu không cho biết nhỏ hơn bao nhiêu.
2. Hạt alpha cảm nhận lực hạt nhân, nên nó lệch khỏi công thức ở nơi mép hai hạt nhân và tầm của lực gặp nhau. Electron chỉ cảm nhận điện tích, nên chỉ cho bán kính điện tích của chì.
3. Theo @eq:rth-radius-law, bán kính tăng theo $A^{1/3}$, nên tăng $(216/27)^{1/3} = 8^{1/3} = 2$ lần.
:::

::: answer chk:rth-protons-neutrons
1. Urani có $Z = 92$, nên chứa 92 proton và $238 - 92 = 146$ neutron.
2. $Z$ nguyên tử hiđrô mang theo $Z$ electron, và nguyên tử $m(A, Z)$ cũng có $Z$ electron. Khối lượng của chúng triệt tiêu trong hiệu. Chỉ còn bỏ qua năng lượng liên kết nhỏ của các electron.
3. $B = 56 \times \qty{8.79}{MeV} = \qty{492}{MeV}$. Với giá trị chưa làm tròn $B/A = \qty{8.7904}{MeV}$, ta có $\qty{492.26}{MeV}$.
:::

::: answer chk:rth-marble-lab
1. $f = 30/150 = 0{,}20$. Theo @eq:rth-marble-hits, $2(R + r) = fW = \qty{8}{cm}$, nên $R + r = \qty{4}{cm}$ và $R = \qty{3}{cm}$.
2. Tỉ lệ trúng chỉ phụ thuộc bề rộng của bia theo phương vuông góc với đường lăn. Đĩa đường kính $\qty{10}{cm}$ và hình vuông cạnh $\qty{10}{cm}$ quay mặt về phía viên bi đều rộng $\qty{10}{cm}$.
3. Hai cạnh bên. Mỗi cạnh của hình thoi hợp với đường lăn góc $45°$, nên phản xạ như gương làm viên bi lệch $90°$. Chỉ những lần trúng gần các góc được bo tròn mới đi ra cạnh khác.
:::

## Bài tập

::: answer exr:rth-thick-thomson
$N = 4708$, $\theta_0 = 0{,}298°$, góc có xác suất lớn nhất là $0{,}211°$, và tỉ lệ hạt lệch quá $1°$ là $1{,}3 \times 10^{-5}$.
:::

::: solution exr:rth-thick-thomson
Theo @eq:rth-atoms-crossed, $N = 3t/(4R) = 3 \times \qty{1.0e-6}{m}/(4 \times \qty{1.593e-10}{m}) = 4708$. Theo @eq:rth-thomson-width, $\theta_0 = \sqrt{2N/3}\,\theta_\mathrm{max} = 56{,}03 \times 0{,}00531° = 0{,}298°$. Góc có xác suất lớn nhất là $\theta_0/\sqrt{2} = 0{,}211°$. Theo @eq:rth-rayleigh, $P(>1°) = \exp(-(1/0{,}298)^2) = \mathrm{e}^{-11{,}28} = 1{,}3 \times 10^{-5}$. Lá dày gấp 2,5 lần làm hình nón rộng gấp $\sqrt{2{,}5} = 1{,}58$ lần, nhưng vẫn gần như không làm hạt nào lệch quá một độ.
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
(a) Tỉ lệ hạt lệch trong khoảng từ $\theta$ đến $\theta + \mathrm{d}\theta$ là $P(>\theta) - P(>\theta + \mathrm{d}\theta) = -(\mathrm{d}P/\mathrm{d}\theta)\,\mathrm{d}\theta = (2\theta/\theta_0^2)\exp(-\theta^2/\theta_0^2)\,\mathrm{d}\theta$. (b) Đạo hàm của $\theta\exp(-\theta^2/\theta_0^2)$ là $(1 - 2\theta^2/\theta_0^2)\exp(-\theta^2/\theta_0^2)$. Nó bằng không tại $\theta = \theta_0/\sqrt{2}$, dương khi $\theta$ nhỏ hơn giá trị này và âm khi lớn hơn. (c) Đặt $x = \theta^2/\theta_0^2$, giá trị trung bình của $\theta^2$ là $\int_0^\infty \theta_0^2\,x\,\mathrm{e}^{-x}\,\mathrm{d}x = \theta_0^2$. Kết quả này phù hợp với @eq:rth-thomson-width, trong đó $\theta_0^2$ là trung bình bình phương của góc.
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

::: answer exr:rth-z-precision
(a) $Z \propto K\sqrt{N_\mathrm{c}/N_\mathrm{in}}$ khi lá và màn cố định. (b) 5 phần trăm. (c) 7,1 phần trăm.
:::

::: solution exr:rth-z-precision
(a) Gọi số đếm là $N_\mathrm{c}$. Theo @eq:rth-detector, $\mathrm{d}\sigma/\mathrm{d}\Omega = N_\mathrm{c}/(N_\mathrm{in}\,nt\,\Delta\Omega)$. Theo @eq:rth-rutherford, đại lượng này bằng $(d/4)^2/\sin^4(\theta/2)$, và theo @eq:rth-closest thì $d \propto Z/K$. Vậy $Z^2/K^2 \propto N_\mathrm{c}/(N_\mathrm{in}\,nt)$, và $Z \propto K\sqrt{N_\mathrm{c}/(N_\mathrm{in}\,nt)}$. (b) Phép lấy căn bậc hai làm sai số tương đối giảm một nửa, nên 10 phần trăm ở $N_\mathrm{in}$ cho 5 phần trăm ở $Z$. (c) Khi các sai số độc lập, sai số tương đối của tích $N_\mathrm{in}\,nt$ cộng theo bình phương: $\sqrt{0{,}1^2 + 0{,}1^2} = 0{,}141$. Một nửa giá trị này là 7,1 phần trăm. Nếu cả hai cùng do một phép chuẩn hoá đặt ra, các sai số tương quan và có thể cộng lại thành 10 phần trăm ở $Z$. Năng lượng có mặt mà không qua căn: đổi từ $\qty{8.80}{MeV}$ sang $\qty{7.69}{MeV}$ đưa $Z$ từ 97,7 về 85,4.
:::

::: answer exr:rth-radii
$R = \qty{3.485}{fm}$, $\qty{4.490}{fm}$ và $\qty{7.102}{fm}$, so với $\qty{3.086}{fm}$, $\qty{4.189}{fm}$ và $\qty{7.257}{fm}$ theo định luật. Oxi 16 lệch xa nhất, cao hơn định luật 12,9 phần trăm.
:::

::: solution exr:rth-radii
@eq:rth-equivalent-radius nhân $r_\mathrm{rms}$ với $\sqrt{5/3} = 1{,}2910$. Kết quả là $\qty{3.485}{fm}$ cho oxi 16, $\qty{4.490}{fm}$ cho canxi 40 và $\qty{7.102}{fm}$ cho chì 208. @eq:rth-radius-law cho $1{,}2248 \times 16^{1/3} = \qty{3.086}{fm}$, $1{,}2248 \times 40^{1/3} = \qty{4.189}{fm}$ và $1{,}2248 \times 208^{1/3} = \qty{7.257}{fm}$. Số liệu cao hơn định luật 12,9 phần trăm với oxi, cao hơn 7,2 phần trăm với canxi và thấp hơn 2,1 phần trăm với chì. Định luật được khớp với $A \ge 40$, còn các hạt nhân nhẹ nằm trên đường thẳng, như @fig:rth-charge-radii cho thấy.
:::

::: answer exr:rth-departure-scaling
(a) $r_1 = \qty{1.7145}{fm}$. (b) Khoảng $\qty{26.9}{MeV}$ với vàng và $\qty{18.7}{MeV}$ với bạc. (c) Khoảng cách lệch gồm cả tầm của lực hạt nhân và phần mép mềm, chứ không chỉ hai bán kính.
:::

::: solution exr:rth-departure-scaling
(a) $208^{1/3} = 5{,}9250$ và $4^{1/3} = 1{,}5874$, nên $r_1 = \qty{12.88}{fm}/7{,}5124 = \qty{1.7145}{fm}$. (b) Ở $60°$, @eq:rth-rmin cho $r_\mathrm{min} = 1{,}5d$ với $d = 2Z \times \qty{1.440}{MeV.fm}/K$, nên $K = 3Z \times \qty{1.440}{MeV.fm}/r_\mathrm{min}$. Với vàng 197, $r_\mathrm{min} = \qty{1.7145}{fm} \times (5{,}8186 + 1{,}5874) = \qty{12.698}{fm}$, và $K = \qty{341.27}{MeV.fm}/\qty{12.698}{fm} = \qty{26.9}{MeV}$. Với bạc 108, $r_\mathrm{min} = \qty{10.886}{fm}$ và $K = \qty{203.03}{MeV.fm}/\qty{10.886}{fm} = \qty{18.7}{MeV}$. Chuyển động giật lùi của hạt nhân, bị bỏ qua ở đây, làm các giá trị này xê dịch vài phần trăm. (c) $r_0$ chỉ cho bán kính của điện tích. Hạt alpha cảm nhận lực hạt nhân từ cách mép vài femtômét, nên riêng tổng hai bán kính là quá nhỏ.
:::

::: answer exr:rth-neutron-recoil
(a) $\qty{5.35}{MeV}$; giá trị chính xác lớn hơn 0,9 phần trăm. (b) Ít nhất $\qty{5.35}{MeV}$. (c) $\qty{1.34}{MeV}$, gấp 3,4 lần $\qty{0.4}{MeV}$.
:::

::: solution exr:rth-neutron-recoil
(a) Với $m_\mathrm{p}c^2 = \qty{938.27}{MeV}$ và $v/c = 0{,}10674$, $mv^2/2 = \frac{1}{2} \times \qty{938.27}{MeV} \times 0{,}011394 = \qty{5.345}{MeV}$. Công thức tương đối tính $(\gamma - 1)m_\mathrm{p}c^2$ cho $\qty{5.391}{MeV}$, lớn hơn 0,9 phần trăm, nên $mv^2/2$ đúng tới 1 phần trăm. (b) Trong va chạm đàn hồi trực diện, neutron truyền đi phần $4mM/(m + M)^2$ năng lượng của nó. Với $m = \qty{1.008665}{u}$ và $M = \qty{1.007276}{u}$, phần này bằng 0,9999995. Vậy neutron có ít nhất $\qty{5.345}{MeV}$. (c) Với $M = \qty{13.9992}{u}$, phần truyền đi là $4 \times 1{,}008665 \times 13{,}9992/15{,}0079^2 = 0{,}2508$. Hạt nhân nitơ nhận nhiều nhất $0{,}2508 \times \qty{5.345}{MeV} = \qty{1.34}{MeV}$. Con số này gấp 3,4 lần năng lượng mà tia gamma có thể truyền, đúng như các vết nitơ mà Chadwick thấy.
:::

::: answer exr:rth-deuteron-helium
(a) $B = \qty{2.2246}{MeV}$, tức $\qty{1.1123}{MeV}$ cho mỗi nucleon. (b) $\qty{20.578}{MeV}$, gấp 2,9 lần $B/A$ của heli 4.
:::

::: solution exr:rth-deuteron-helium
(a) Theo @eq:rth-mass-defect, $\Delta m = \qty{1.007825031898}{u} + \qty{1.00866491590}{u} - \qty{2.014101777844}{u} = \qty{0.00238817}{u}$. Nhân với $\qty{931.494}{MeV}$ được $B = \qty{2.2246}{MeV}$, và $B/A = \qty{1.1123}{MeV}$. (b) Sau khi tách, ta có heli 3 và một neutron tự do. Năng lượng cần là $\left(m(^{3}\mathrm{He}) + m_\mathrm{n} - m(^{4}\mathrm{He})\right)c^2$. Các khối lượng cho $\qty{3.01602932197}{u} + \qty{1.00866491590}{u} - \qty{4.00260325413}{u} = \qty{0.02209098}{u}$, tức $\qty{20.578}{MeV}$. Giá trị này gấp 2,9 lần mức trung bình $\qty{7.074}{MeV}$ cho mỗi nucleon. Heli 4 liên kết chặt hơn hẳn các hạt nhân lân cận, nên nó nổi lên trên đường cong của @fig:rth-binding.
:::

::: answer exr:rth-fission-estimate
(a) $2 \times 46 = 92$ proton và $2 \times 73 = 146$ neutron. (b) $\qty{190.1}{MeV}$. (c) $\qty{7.71e13}{J/kg}$.
:::

::: solution exr:rth-fission-estimate
(a) Paladi có $Z = 46$, nên paladi 119 có 73 neutron. Hai hạt nhân này chứa 92 proton và 146 neutron, đúng như urani 238. (b) Năng lượng toả ra là phần năng lượng liên kết tăng thêm: $2 \times 119 \times \qty{8.3690}{MeV} - 238 \times \qty{7.5701}{MeV} = 238 \times \qty{0.7989}{MeV} = \qty{190.1}{MeV}$. (c) Một nguyên tử có khối lượng $238{,}05 \times \qty{1.66054e-27}{kg} = \qty{3.9530e-25}{kg}$. Vậy 1 kg chứa $2{,}530 \times 10^{24}$ nguyên tử, và năng lượng là $2{,}530 \times 10^{24} \times \qty{190.14}{MeV} \times \qty{1.60218e-13}{J/MeV} = \qty{7.71e13}{J/kg}$. Phân hạch thật cho hai hạt nhân không bằng nhau và vài neutron tự do, nhưng năng lượng gần với giá trị này.
:::

::: answer exr:rth-marble-square
(a) 0,232. (b) 0,862 số lần trúng.
:::

::: solution exr:rth-marble-square
(a) Viên bi trúng bia khi đường đi của tâm cách đường giữa của hình vuông không quá $S/2 + r$. Vậy bia rộng $S + 2r = \qty{11.6}{cm}$, và $f = \qty{11.6}{cm}/\qty{50}{cm} = 0{,}232$. (b) Đường đi của tâm cắt cạnh thẳng trên một bề rộng $S$. Tỉ lệ số lần trúng là $S/(S + 2r) = 10/11{,}6 = 0{,}862$. Những lần trúng còn lại gặp góc bo tròn. Một số trong đó cũng ra theo cạnh gần, nên @tbl:rth-marble-shares cho cạnh này tỉ lệ lớn hơn, 0,916.
:::

::: answer exr:rth-marble-rolls
Khoảng 1230 lần lăn.
:::

::: solution exr:rth-marble-rolls
Với $n$ lần lăn, $R = fW/2 - r$ và $u_N = \sqrt{nf(1 - f)}$, nên $u_R = (W/2)\,u_N/n = (W/2)\sqrt{f(1 - f)/n}$. Khi $n = 200$, đây chính là $u_N W/400$ của thí nghiệm. Giải ra $n$ được $n = (W/2)^2 f(1 - f)/u_R^2 = 625 \times 0{,}1771/0{,}09 = 1230$. Độ bất định chỉ giảm theo $1/\sqrt{n}$, nên muốn $u_R$ nhỏ đi 2,5 lần thì phải lăn nhiều gấp khoảng 6 lần.
:::

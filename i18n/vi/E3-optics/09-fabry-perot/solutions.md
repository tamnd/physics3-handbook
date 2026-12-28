---
title: Lời giải
source: content/E3-optics/09-fabry-perot/solutions.md
source_hash: "498eb0f9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fpi-ready
1. Với $x = 0{,}9$, tổng là $1/(1 - 0{,}9) = 10$. Với $x = 0{,}9e^{i\pi} = -0{,}9$, tổng là $1/1{,}9 = 0{,}526$.
2. Ở $\delta = 0$, giá trị là $(1 - 0{,}5)^2 = 0{,}25$, và ở $\delta = \pi$, giá trị là $(1 + 0{,}5)^2 = 2{,}25$.
3. Quang lộ thêm là $2nd = 2 \times 1{,}50 \times \qty{0.40}{\micro m} = \qty{1.20}{\micro m}$, đúng hai bước sóng. Pha là $2\pi \times 1{,}20/0{,}600 = 4\pi$.
4. $R = (0{,}52/2{,}52)^2 = 0{,}0426$.
5. $d = \qty{550}{nm}/(4 \times 2{,}35) = \qty{58.5}{nm}$.
:::

::: answer chk:fpi-many-beams
1. $F = 4 \times 0{,}70/0{,}30^2 = 31{,}1$, và độ truyền qua nhỏ nhất là $1/(1 + F) = 0{,}0311$.
2. Ở đỉnh, mọi chùm truyền qua đi ra cùng pha và cộng lại. Ánh sáng phản xạ ở mặt trước triệt tiêu ánh sáng lọt ngược ra từ khe. Vậy không có gì bị phản xạ, và gương không hấp thụ gì cho toàn bộ ánh sáng đi qua.
3. $\varepsilon = 2 \times 0{,}10/\sqrt{0{,}90} = \qty{0.211}{rad}$, tức $12{,}1^\circ$.
4. $[T/(1 - R)]^2 = (0{,}15/0{,}20)^2 = 0{,}5625$.
:::

::: answer chk:fpi-etalon
1. $\Delta\nu_\mathrm{FSR} = \qty{2.998e8}{m/s}/(2 \times 1{,}52 \times \qty{2.0e-3}{m}) = \qty{49.3}{GHz}$.
2. $\mathcal{F} = \pi\sqrt{0{,}90}/0{,}10 = 29{,}8$.
3. Chỉ năng suất phân giải. Độ mịn chỉ phụ thuộc vào các gương. Khe dài hơn làm tăng bậc giao thoa $m$, và cùng với nó là $m\mathcal{F}$.
4. $\delta\nu = \qty{10}{GHz}/30 = \qty{0.33}{GHz}$.
5. $q = r_1^2/(f^2\lambda/d) = 1{,}0/4{,}0 = 0{,}25$. Khi đó $r_3^2 = \qty{4.0}{mm^2} \times 2{,}25 = \qty{9.0}{mm^2}$, nên $r_3 = \qty{3.0}{mm}$.
:::

::: answer chk:fpi-filters-mirrors
1. $d = \qty{1064}{nm}/(4 \times 1{,}46) = \qty{182}{nm}$.
2. $Y_3 = 1{,}52 \times 1{,}6096^6 = 26{,}4$, nên $R = (25{,}4/27{,}4)^2 = 0{,}859$.
3. Ở \qty{750}{nm}, các màng không còn dày một phần tư bước sóng, nên các chùm phản xạ không đi ra cùng pha. Bước sóng này nằm ngoài dải chắn, từ 478 tới \qty{647}{nm}. Ở đó mười cặp chỉ phản xạ khoảng 31 phần trăm.
4. Về phía bước sóng ngắn hơn.
5. Xoay cả hai trong khi nhìn chúng. Nhìn xiên, màu của vỏ chuyển dần về phía lam, còn sơn giữ nguyên màu ở mọi góc.
:::

## Nhiều chùm

::: answer exr:fpi-width-exact
(a) $F = 80$, và độ truyền qua nhỏ nhất là $1/81 = 0{,}0123$. (b) $\varepsilon = \qty{0.447}{rad}$. (c) $\varepsilon = \qty{0.448}{rad}$, sai khác trong phạm vi 0,2 phần trăm.
:::

::: solution exr:fpi-width-exact
(a) @eq:fpi-airy cho $F = 4 \times 0{,}80/0{,}20^2 = 80$. Độ truyền qua nhỏ nhất đạt được khi $\sin^2(\delta/2) = 1$, và bằng $1/(1 + 80) = 0{,}0123$.

(b) @eq:fpi-width cho $\varepsilon = 4/\sqrt{80} = \qty{0.447}{rad}$, tức $25{,}6^\circ$.

(c) Nửa chiều cao cần $\sin(\delta/2) = 1/\sqrt{80} = 0{,}1118$, nên $\delta/2 = \qty{0.1120}{rad}$. Ở nửa chiều cao, đỉnh trải từ $-\delta$ tới $+\delta$, nên độ rộng toàn phần là $4 \times 0{,}1120 = \qty{0.448}{rad}$. Dạng đơn giản của @eq:fpi-width thay sin bằng góc, điều này tốt với góc nhỏ. Ngay cả với gương 80 phần trăm, nó chỉ sai 0,2 phần trăm.
:::

::: answer exr:fpi-reflected-sum
(b) $E_\mathrm{r} = rE_0(1 - e^{i\delta})/(1 - Re^{i\delta})$. (c) $F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$. (d) Tổng bằng 1.
:::

::: solution exr:fpi-reflected-sum
(a) Chùm đi ra trở lại đã qua gương thứ nhất theo chiều vào, với thừa số $t$, và theo chiều ra, với thừa số $t'$. Giữa hai lần đó, với mỗi lượt đi về, chùm phản xạ một lần trên gương thứ hai. Chùm cũng phản xạ ở mặt trong của gương thứ nhất, ít hơn số đó một lần. Sau một lượt đi về, chùm đã phản xạ một lần, với thừa số $r'$, và thêm pha $\delta$. Mỗi lượt đi về tiếp theo thêm hai lần phản xạ, tức thừa số $r'^2 = R$, và pha $\delta$. Vậy các chùm là $tt'r'e^{i\delta}E_0$, $tt'r'^3e^{2i\delta}E_0$, và cứ thế.

(b) Các chùm sau chùm thứ nhất tạo thành cấp số nhân với công bội $Re^{i\delta}$. Tổng của chúng là $tt'r'e^{i\delta}E_0/(1 - Re^{i\delta})$. Thay $r' = -r$ và $tt' = 1 - R$, rồi cộng thêm chùm thứ nhất:
$$ E_\mathrm{r} = rE_0\left[1 - \frac{(1 - R)e^{i\delta}}{1 - Re^{i\delta}}\right] = rE_0\,\frac{1 - Re^{i\delta} - e^{i\delta} + Re^{i\delta}}{1 - Re^{i\delta}} = rE_0\,\frac{1 - e^{i\delta}}{1 - Re^{i\delta}} . $$

(c) Tử số cho $\lvert 1 - e^{i\delta}\rvert^2 = 2 - 2\cos\delta = 4\sin^2(\delta/2)$. Mẫu số cho $\lvert 1 - Re^{i\delta}\rvert^2 = 1 - 2R\cos\delta + R^2 = (1 - R)^2 + 4R\sin^2(\delta/2)$. Vậy
$$ \frac{I_\mathrm{r}}{I_0} = \frac{4R\sin^2(\delta/2)}{(1 - R)^2 + 4R\sin^2(\delta/2)} = \frac{F\sin^2(\delta/2)}{1 + F\sin^2(\delta/2)} , $$
sau khi chia cả tử và mẫu cho $(1 - R)^2$.

(d) Cộng với @eq:fpi-airy-lossless: hai phần có cùng mẫu số, và tử số của chúng cộng lại thành $1 + F\sin^2(\delta/2)$. Vậy tổng bằng 1 với mọi $\delta$. Gương không mất mát thì không làm mất ánh sáng, và phần không đi qua thì bị phản xạ. Ở đỉnh, $\delta = 2\pi m$, trường phản xạ bằng không, như thừa số $1 - e^{i\delta}$ cho thấy.
:::

::: answer exr:fpi-silver
(a) 0,25 và 0,49. (b) 50,8 và 29,8. (c) Etalon thứ hai cho vạch yếu, etalon thứ nhất cho hai vạch sát nhau.
:::

::: solution exr:fpi-silver
(a) Theo @sec:fpi-many-beams, đỉnh bằng $[T/(T + A)]^2$. Etalon thứ nhất cho $(0{,}03/0{,}06)^2 = 0{,}25$, và etalon thứ hai cho $(0{,}07/0{,}10)^2 = 0{,}49$.

(b) @eq:fpi-finesse cho $\pi\sqrt{0{,}94}/0{,}06 = 50{,}8$ với etalon thứ nhất, và $\pi\sqrt{0{,}90}/0{,}10 = 29{,}8$ với etalon thứ hai.

(c) Vạch yếu cần càng nhiều ánh sáng càng tốt. Vì vậy etalon thứ hai, với đỉnh gấp đôi, phù hợp với nó. Hai vạch sát nhau cần đỉnh hẹp. Vì vậy etalon thứ nhất, với độ mịn cao hơn, phù hợp với chúng. Với bạc, mỗi lần tăng độ mịn lại tốn ánh sáng. Gương điện môi tránh được sự đánh đổi này.
:::

::: answer exr:fpi-inside
(b) \qty{100}{mW}.
:::

::: solution exr:fpi-inside
(a) Ngay bên trong gương thứ nhất, chùm đi tới đầu tiên là $\sqrt{T}E_0$, vì trường đi qua giữa không khí và không khí với thừa số $\sqrt{T}$. Mỗi lượt đi về nhân chùm đi tới với $r'^2e^{i\delta} = Re^{i\delta}$. Tổng là cấp số nhân $\sqrt{T}E_0(1 + Re^{i\delta} + \ldots) = \sqrt{T}E_0/(1 - Re^{i\delta})$.

(b) Ở đỉnh, $e^{i\delta} = 1$, nên trường là $\sqrt{T}E_0/(1 - R)$. Công suất tỉ lệ với bình phương của trường. Vậy sóng đi tới mang công suất bằng $T/(1 - R)^2$ lần công suất đi vào. Với $T = 1 - R = 0{,}01$, tỉ số này là $1/(1 - R) = 100$, và công suất là \qty{100}{mW}.

(c) Năng lượng vẫn bảo toàn. Gương thứ hai chỉ cho đi qua một phần trăm của sóng đi tới, tức \qty{1.0}{mW}, bằng công suất đi vào. Phần còn lại đi lại bên trong, và chính ánh sáng tích trữ trong khe mới lớn. Một cái xô có lỗ nhỏ vẫn chứa nhiều nước, dù chỉ một ít nước chảy qua.

(d) Ánh sáng tích trữ được tạo từ nhiều chùm, mỗi chùm chậm hơn chùm trước một lượt đi về. Lúc đầu mới chỉ có vài chùm tới, nên tổng còn nhỏ. Ánh sáng tích lũy dần trong khoảng $1/(1 - R) = 100$ lượt đi về. Với khe \qty{10}{cm}, mỗi lượt đi về mất \qty{0.67}{ns}, nên sự tích lũy kéo dài vài chục nanô giây.
:::

::: hint exr:fpi-inside
Ở câu (a), làm theo @der:fpi-airy, nhưng dừng ánh sáng ngay sau gương thứ nhất thay vì sau gương thứ hai.
:::

## Giao thoa kế Fabry-Pérot

::: answer exr:fpi-scanning
(a) \qty{3.00}{GHz}. (b) \qty{15.0}{MHz}. (c) Nửa bước sóng, \qty{0.317}{\micro m}.
:::

::: solution exr:fpi-scanning
(a) @eq:fpi-fsr cho $\qty{2.998e8}{m/s}/(2 \times \qty{0.0500}{m}) = \qty{3.00}{GHz}$.

(b) @eq:fpi-peak-width cho $\qty{3.00}{GHz}/200 = \qty{15.0}{MHz}$.

(c) Bậc giao thoa của đỉnh khi tới vuông góc là $m = 2d/\lambda$. Bậc kế tiếp rơi vào cùng vị trí khi $2d$ thay đổi một bước sóng. Vậy gương phải dịch $\lambda/2 = \qty{316.5}{nm}$, khoảng \qty{0.317}{\micro m}. Khối áp điện dịch được chừng đó với vài chục vôn.
:::

::: answer exr:fpi-sodium-gap
(a) \qty{0.291}{mm}. (b) \qty{0.868}{nm} và \qty{0.0291}{nm}. (c) $m\mathcal{F} = 20\,200$, khoảng hai mươi lần con số 987 mà vạch kép cần.
:::

::: solution exr:fpi-sodium-gap
(a) Khoảng phổ tự do theo bước sóng là $\lambda^2/(2d)$. Nó phải lớn hơn \qty{0.597}{nm}, nên $d < (\qty{589.3}{nm})^2/(2 \times \qty{0.597}{nm}) = \qty{2.91e5}{nm}$, tức \qty{0.291}{mm}.

(b) Với $d = \qty{0.20}{mm}$, khoảng phổ tự do là $(\qty{589.3}{nm})^2/\qty{4.0e5}{nm} = \qty{0.868}{nm}$. Độ mịn với $R = 0{,}90$ là 29,8, nên $\delta\lambda = \qty{0.868}{nm}/29{,}8 = \qty{0.0291}{nm}$.

(c) Bậc giao thoa là $m = 2d/\lambda = \qty{4.0e5}{nm}/\qty{589.3}{nm} = 679$. Vậy $m\mathcal{F} = 679 \times 29{,}8 = 20\,200$. Vạch kép cần $\lambda/\Delta\lambda = 589{,}3/0{,}597 = 987$. Etalon có năng suất phân giải gấp hai mươi lần thế. Nó cho thấy hai vạch tách rời rõ ràng trong một khoảng phổ tự do.
:::

::: answer exr:fpi-rings-fit
(a) 1,90, 6,66, 11,36 và \qty{16.16}{mm^2}, với bước trung bình \qty{4.75}{mm^2}. (b) $d = \qty{3.00}{mm}$. (c) $q = 0{,}40$. (d) Các vân tròn nở ra ngoài, và $q$ trở thành 0,90.
:::

::: solution exr:fpi-rings-fit
(a) Các bình phương là $1{,}38^2 = 1{,}90$, $2{,}58^2 = 6{,}66$, $3{,}37^2 = 11{,}36$ và $4{,}02^2 = 16{,}16$, tính theo \unit{mm^2}. Các bước là 4,75, 4,70 và 4,80. Trung bình của chúng là $(16{,}16 - 1{,}90)/3 = \qty{4.75}{mm^2}$.

(b) Bước (step) bằng $f^2\lambda/d$, nên
$$ d = \frac{f^2\lambda}{\text{step}} = \frac{(\qty{0.150}{m})^2 \times \qty{632.8e-9}{m}}{\qty{4.75e-6}{m^2}} = \qty{3.00e-3}{m} . $$

(c) @eq:fpi-rings với $p = 1$ cho $r_1^2 = \text{step} \times q$. Vậy $q = 1{,}90/4{,}75 = 0{,}40$.

(d) Bậc giao thoa ở tâm là $m_0 = 2d/\lambda$. Thêm một phần tư bước sóng vào $d$ là thêm nửa bậc, nên $q$ tăng từ 0,40 lên 0,90. Mỗi vân tròn có bậc cố định, và bán kính vân tăng: vân thứ nhất nở ra tới $\sqrt{4{,}75 \times 0{,}90} = \qty{2.07}{mm}$. Khi $q$ đạt tới 1, một vân tròn mới sinh ra ở tâm. Đếm các vân sinh ra ở tâm là đo được độ thay đổi của khe, như các vân của giao thoa kế Michelson.
:::

::: answer exr:fpi-thermal
(a) \qty{103}{GHz}. (b) $7{,}45 \times 10^{-6}$ mỗi kelvin. (c) \qty{1.44}{GHz} mỗi kelvin, về phía tần số thấp hơn. (d) Khoảng \qty{72}{K}.
:::

::: solution exr:fpi-thermal
(a) @eq:fpi-fsr cho $\qty{2.998e8}{m/s}/(2 \times 1{,}45 \times \qty{1.00e-3}{m}) = \qty{103}{GHz}$.

(b) Độ dày quang học là $nd$. Độ thay đổi tương đối của tích này bằng tổng các độ thay đổi tương đối của $n$ và của $d$. Với một kelvin, tổng này là $\qty{1.0e-5}{}/1{,}45 + 0{,}55 \times 10^{-6} = 7{,}45 \times 10^{-6}$.

(c) Đỉnh có $\nu_m = mc/(2nd)$. Với bậc cố định, $nd$ lớn hơn cho tần số thấp hơn, theo cùng tỉ lệ. Ánh sáng có $\nu = \qty{2.998e8}{m/s}/\qty{1550e-9}{m} = \qty{193.4}{THz}$. Vậy mỗi kelvin làm đỉnh dịch xuống $7{,}45 \times 10^{-6} \times \qty{193.4}{THz} = \qty{1.44}{GHz}$.

(d) Một khoảng phổ tự do cần $\qty{103}{GHz}/(\qty{1.44}{GHz/K}) = \qty{72}{K}$. Thay đổi \qty{0.1}{K} vẫn làm đỉnh dịch \qty{0.14}{GHz}, một phần lớn độ rộng của một đỉnh tốt. Vì vậy etalon dùng làm kính lọc cố định được đặt trong lò nhỏ giữ nhiệt độ ổn định. Cũng hiệu ứng đó cho phép chỉnh etalon bằng bộ sưởi: làm nóng vài kelvin, và các đỉnh trượt tới vạch cần chọn.
:::

::: hint exr:fpi-thermal
Ở câu (b), viết $\Delta(nd)/(nd) = \Delta n/n + \Delta d/d$, theo quy tắc cho độ thay đổi của một tích.
:::

## Kính lọc và gương

::: answer exr:fpi-pairs-needed
(a) Chín cặp. (b) Tám cặp cho 0,99870 và chín cặp cho 0,99950. (c) $d_\mathrm{H} = \qty{113.2}{nm}$ và $d_\mathrm{L} = \qty{182.2}{nm}$.
:::

::: solution exr:fpi-pairs-needed
(a) Ta cần $4/Y_N \le 0{,}001$, nên $Y_N \ge 4000$. Với $Y_N = 1{,}52 \times 1{,}6096^{2N}$, điều kiện này đòi $1{,}6096^{2N} \ge 2632$. Lấy lôgarit: $2N \ge \ln 2632/\ln 1{,}6096 = 7{,}875/0{,}476 = 16{,}5$. Vậy $N = 9$ cặp.

(b) Với $N = 8$, $Y_8 = 1{,}52 \times 1{,}6096^{16} = 3086$ và $R = (3085/3087)^2 = 0{,}99870$, chưa đủ. Với $N = 9$, $Y_9 = 7993$ và $R = (7992/7994)^2 = 0{,}99950$.

(c) @eq:fpi-layers cho $d_\mathrm{H} = \qty{1064}{nm}/(4 \times 2{,}35) = \qty{113.2}{nm}$ và $d_\mathrm{L} = \qty{1064}{nm}/(4 \times 1{,}46) = \qty{182.2}{nm}$. Chiết suất thật thay đổi một chút theo bước sóng, nên nhà sản xuất dùng các giá trị ở \qty{1064}{nm}.
:::

::: answer exr:fpi-quarter-rule
(c) $R = 0{,}323$.
:::

::: solution exr:fpi-quarter-rule
(a) Thủy tinh cho $y = n_\mathrm{g}$, và màng biến giá trị này thành $Y = n_\mathrm{c}^2/n_\mathrm{g}$. Khi đó
$$ R = \left(\frac{1 - n_\mathrm{c}^2/n_\mathrm{g}}{1 + n_\mathrm{c}^2/n_\mathrm{g}}\right)^2 = \left(\frac{n_\mathrm{g} - n_\mathrm{c}^2}{n_\mathrm{g} + n_\mathrm{c}^2}\right)^2 , $$
sau khi nhân cả tử và mẫu với $n_\mathrm{g}$. Đây là @eq:ifr-coating-r.

(b) Phần tư thứ nhất biến $y$ thành $n^2/y$, và phần tư thứ hai biến tiếp thành $n^2/(n^2/y) = y$. Vậy màng nửa bước sóng giữ nguyên $y$, và cùng với nó là hệ số phản xạ, như thể không có màng. Một lượt đi về qua màng là đúng một bước sóng, nên các phản xạ của màng không thêm gì mới ở $\lambda_0$. Ở các bước sóng khác, màng có làm thay đổi phản xạ, và người thiết kế dùng các màng như vậy để định hình đường cong.

(c) $Y = 2{,}35^2/1{,}52 = 3{,}633$, nên $R = (2{,}633/4{,}633)^2 = 0{,}323$. Một màng chiết suất cao phản xạ khoảng một phần ba ánh sáng và cho phần còn lại đi qua. Nó phản xạ gấp tám lần thủy tinh trần.
:::

::: answer exr:fpi-filter-tilt
(b) \qty{529.1}{nm}. (c) $5{,}0^\circ$.
:::

::: solution exr:fpi-filter-tilt
(a) Định luật Snell cho $\sin\theta = n_\mathrm{eff}\sin\theta'$. Vậy $\cos\theta' = \sqrt{1 - \sin^2\theta/n_\mathrm{eff}^2}$. Khi tới vuông góc, đỉnh nằm ở $\lambda_0 = 2n_\mathrm{eff}d/m$. Ở góc nghiêng, cùng bậc đó nằm ở $\lambda = 2n_\mathrm{eff}d\cos\theta'/m = \lambda_0\cos\theta'$, chính là công thức cần chứng tỏ.

(b) $\sin^2 10^\circ = 0{,}03015$, và $0{,}03015/1{,}67^2 = 0{,}01081$. Vậy $\lambda = \qty{532}{nm} \times \sqrt{0{,}98919} = \qty{529.1}{nm}$.

(c) Đỉnh phải dời tới $\qty{532}{nm} - \qty{0.74}{nm} = \qty{531.26}{nm}$. Khi đó $1 - \sin^2\theta/1{,}67^2 = (531{,}26/532)^2 = 0{,}99722$. Vậy $\sin^2\theta = 2{,}789 \times 0{,}00278 = 0{,}00775$, $\sin\theta = 0{,}0880$ và $\theta = 5{,}0^\circ$.

(d) Mỗi tia của hình nón có góc riêng, từ $0^\circ$ tới $8^\circ$. Mỗi góc làm đỉnh dời một lượng riêng, có thể hơn một độ rộng. Khi đó kính lọc cho đi qua tổng của mọi đỉnh này, tức một dải rộng hơn \qty{0.74}{nm} và có đỉnh thấp hơn. Kính lọc hẹp phải đặt trong chùm gần song song.
:::

::: answer exr:fpi-beetle-angle
(a) \qty{77.9}{nm} và \qty{88.3}{nm}, và tổng cộng \qty{1.66}{\micro m}. (b) 0,81 và 0,983. (c) \qty{475}{nm} và \qty{429}{nm}.
:::

::: solution exr:fpi-beetle-angle
(a) @eq:fpi-layers cho $\qty{530}{nm}/(4 \times 1{,}7) = \qty{77.9}{nm}$ và $\qty{530}{nm}/(4 \times 1{,}5) = \qty{88.3}{nm}$. Một cặp dày \qty{166.3}{nm}, và mười cặp dày \qty{1.66}{\micro m}, mỏng hơn sợi tóc năm mươi lần.

(b) Tỉ số chiết suất là $1{,}7/1{,}5 = 1{,}1333$. Với mười cặp, $Y_{10} = 1{,}56 \times (1{,}7/1{,}5)^{20} = 19{,}07$ và $R = (18{,}07/20{,}07)^2 = 0{,}81$. Với hai mươi cặp, $Y_{20} = 1{,}56 \times (1{,}7/1{,}5)^{40} = 233{,}0$ và $R = (232{,}0/234{,}0)^2 = 0{,}983$. Độ chênh chiết suất nhỏ thì cần nhiều cặp.

(c) Ở $45^\circ$, $\sin^2\theta/1{,}6^2 = 0{,}500/2{,}56 = 0{,}1953$, nên $\lambda = \qty{530}{nm} \times \sqrt{0{,}8047} = \qty{475}{nm}$. Ở $70^\circ$, $0{,}883/2{,}56 = 0{,}3449$, nên $\lambda = \qty{530}{nm} \times \sqrt{0{,}6551} = \qty{429}{nm}$. Phép tính đầy đủ ở @fig:fpi-beetle cũng cho \qty{475}{nm} ở $45^\circ$.

(d) Nhìn từ trên xuống, ánh sáng gặp các lớp theo phương vuông góc, và vỏ phản xạ màu lục. Nhìn từ bên cạnh, ánh sáng gặp các lớp theo phương xiên, và đỉnh dời về phía lam. Sơn tạo màu bằng cách hấp thụ các màu khác. Sự hấp thụ này không phụ thuộc vào góc, nên con cánh cứng sơn màu trông lục như nhau từ mọi phía.
:::

::: hint exr:fpi-beetle-angle
Ở câu (c), góc trong công thức là góc của ánh sáng trong không khí, đo từ pháp tuyến của các lớp.
:::

---
title: Bài tập
source: content/E3-optics/09-fabry-perot/exercises.md
source_hash: "8753fdda"
translator: agent
reviewed_by: ""
---

## Nhiều chùm

::: exercise exr:fpi-width-exact {level=1 kind=computation}
Hai gương không hấp thụ gì, mỗi gương phản xạ 80 phần trăm. (a) Tìm hệ số độ mịn $F$ và độ truyền qua nhỏ nhất. (b) Tìm độ rộng toàn phần $\varepsilon$ của đỉnh từ @eq:fpi-width. (c) Nửa chiều cao nằm ở chỗ $F\sin^2(\delta/2) = 1$. Hãy giải chính xác điều kiện này để tìm độ rộng toàn phần, rồi so sánh.
:::

::: exercise exr:fpi-reflected-sum {level=2 kind=derivation}
Hai gương giống nhau không mất mát đặt đối diện nhau. Ánh sáng từ bên ngoài gặp gương thứ nhất với hệ số phản xạ của trường $r$ và hệ số truyền qua $t$. Từ bên trong, các gương có hệ số phản xạ $r'$ và hệ số truyền qua $t'$, với $r' = -r$ và $tt' = 1 - r^2$ (@exr:frs-stokes). Viết $R = r^2$. (a) Chùm phản xạ thứ nhất là $rE_0$. Chứng tỏ rằng các chùm đi ra trở lại sau $1, 2, 3, \ldots$ vòng đi về là $tt'r'e^{i\delta}E_0$, $tt'r'^3e^{2i\delta}E_0$, và cứ thế. (b) Cộng chúng lại, và chứng tỏ rằng trường phản xạ là $E_\mathrm{r} = rE_0(1 - e^{i\delta})/(1 - Re^{i\delta})$. (c) Chứng tỏ rằng phần ánh sáng phản xạ là $F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$. (d) Chứng tỏ rằng phần phản xạ và phần truyền qua cộng lại bằng 1 với mọi $\delta$.
:::

::: exercise exr:fpi-silver {level=2 kind=computation}
Hai etalon có gương bằng bạc. Ở etalon thứ nhất, mỗi gương có $R = 0{,}94$, $T = 0{,}03$ và $A = 0{,}03$. Ở etalon thứ hai, màng mỏng hơn cho $R = 0{,}90$, $T = 0{,}07$ và $A = 0{,}03$. (a) Tìm độ truyền qua ở đỉnh của mỗi etalon. (b) Tìm độ mịn của mỗi etalon, từ @eq:fpi-finesse. (c) Bạn sẽ dùng etalon nào để đo một vạch yếu, và etalon nào để tách hai vạch sát nhau?
:::

::: exercise exr:fpi-inside {level=3 kind=context}
Chùm laser \qty{1.0}{mW} tới vuông góc hai gương không mất mát có $R = 0{,}99$, chỉnh đúng vào một đỉnh. (a) Sóng đi tới ngay bên trong gương thứ nhất là tổng của mọi chùm đi về phía trước ở đó. Chứng tỏ rằng với khe không khí, trường của sóng này là $\sqrt{T}E_0/(1 - Re^{i\delta})$. (b) Tìm công suất mà sóng đi tới này mang ở đỉnh. (c) Ở đỉnh không có ánh sáng phản xạ, và mọi ánh sáng đi ra qua gương thứ hai. Hãy giải thích vì sao công suất bên trong có thể lớn hơn công suất đi vào. (d) Hãy giải thích vì sao ánh sáng bên trong cần một thời gian để tích lũy sau khi bật laser.
:::

## Giao thoa kế Fabry-Pérot

::: exercise exr:fpi-scanning {level=1 kind=computation}
Giao thoa kế Fabry-Pérot quét dùng cho laser \qty{633}{nm} có hai gương cách nhau \qty{50.0}{mm} trong không khí, và độ mịn 200. (a) Tìm khoảng phổ tự do. (b) Tìm độ rộng của đỉnh theo tần số. (c) Một gương đặt trên khối áp điện làm nó dịch dọc theo trục. Tìm độ dịch cần thiết để quét một đỉnh tới vị trí của đỉnh kế tiếp.
:::

::: exercise exr:fpi-sodium-gap {level=2 kind=computation}
Etalon trong không khí có gương $R = 0{,}90$ cần cho thấy hai vạch vàng của natri, ở 589,0 và \qty{589.6}{nm}, cách nhau \qty{0.597}{nm}. (a) Tìm khe lớn nhất để hai vạch nằm trong một khoảng phổ tự do. (b) Lấy khe \qty{0.20}{mm}. Tìm khoảng phổ tự do theo bước sóng và $\delta\lambda$ nhỏ nhất mà etalon phân giải được. (c) Tìm năng suất phân giải $m\mathcal{F}$ với khe này, và so sánh với năng suất phân giải mà vạch kép cần.
:::

::: exercise exr:fpi-rings-fit {level=2 kind=computation}
Ánh sáng của laser heli-neon ở \qty{632.8}{nm}, được tấm tán xạ làm loe rộng, đi qua etalon trong không khí. Thấu kính tiêu cự \qty{150}{mm} tạo các vân tròn trên màn. Bốn vân tròn đầu tiên có bán kính 1,38; 2,58; 3,37 và \qty{4.02}{mm}. (a) Tìm $r_p^2$ của mỗi vân, và bước trung bình từ vân này sang vân kế tiếp. (b) Dùng @eq:fpi-rings để tìm khe $d$. (c) Tìm phần lẻ $q$ của bậc giao thoa ở tâm. (d) Khe tăng thêm một phần tư bước sóng. Hãy giải thích điều gì xảy ra với các vân tròn.
:::

::: exercise exr:fpi-thermal {level=3 kind=context}
Etalon đặc bằng silica nóng chảy, dày \qty{1.00}{mm} với $n = 1{,}45$, lọc ánh sáng gần \qty{1550}{nm}. Khi etalon nóng lên, chiết suất tăng $\qty{1.0e-5}{}$ mỗi kelvin, và độ dày tăng $0{,}55 \times 10^{-6}$ lần chính nó mỗi kelvin. (a) Tìm khoảng phổ tự do. (b) Tìm độ thay đổi tương đối của độ dày quang học $nd$ cho mỗi kelvin. (c) Tìm độ dịch của đỉnh theo tần số cho mỗi kelvin, và chiều dịch. (d) Tìm độ thay đổi nhiệt độ làm các đỉnh dịch một khoảng phổ tự do. Hãy giải thích vì sao các etalon như vậy được giữ ở nhiệt độ cố định, và bộ sưởi có thể chỉnh chúng như thế nào.
:::

## Kính lọc và gương

::: exercise exr:fpi-pairs-needed {level=1 kind=computation}
Gương laser phải phản xạ ít nhất 99,9 phần trăm ở \qty{1064}{nm}. Gương là chồng lớp một phần tư bước sóng gồm titan điôxit và silica trên thủy tinh, với các chiết suất ở @ex:fpi-ten-pairs. (a) Dùng $1 - R \approx 4/Y_N$ để tìm số cặp ít nhất. (b) Kiểm tra đáp số bằng @eq:fpi-stack với số cặp đó và với ít hơn một cặp. (c) Tìm độ dày của mỗi màng cho bước sóng này.
:::

::: exercise exr:fpi-quarter-rule {level=2 kind=derivation}
Dùng quy tắc $y_\text{front} = n^2/y_\text{back}$ của @eq:fpi-quarter-rule. (a) Chứng tỏ rằng một màng một phần tư bước sóng có chiết suất $n_\mathrm{c}$ trên thủy tinh chiết suất $n_\mathrm{g}$ phản xạ đúng như @eq:ifr-coating-r. (b) Chứng tỏ rằng màng dày nửa bước sóng, tức hai lớp một phần tư bước sóng cùng chiết suất, giữ nguyên $y$. Hãy giải thích vì sao màng như vậy không có tác dụng gì ở $\lambda_0$. (c) Tìm độ phản xạ của một màng titan điôxit một phần tư bước sóng, $n = 2{,}35$, trên thủy tinh có $n = 1{,}52$. Màng như vậy tạo thành một bản chia chùm đơn giản.
:::

::: exercise exr:fpi-filter-tilt {level=2 kind=computation}
Kính lọc giao thoa ở @fig:fpi-filter cho \qty{532}{nm} đi qua khi tới vuông góc, với đỉnh rộng \qty{0.74}{nm}. Bên trong kính lọc, ánh sáng hành xử như trong một vật liệu duy nhất có chiết suất $n_\mathrm{eff} = 1{,}67$. (a) Điều kiện cho đỉnh là $2n_\mathrm{eff}d\cos\theta' = m\lambda$, với góc $\theta'$ bên trong. Dùng định luật Snell để chứng tỏ rằng đỉnh nằm ở $\lambda(\theta) = \lambda_0\sqrt{1 - \sin^2\theta/n_\mathrm{eff}^2}$ với góc $\theta$ trong không khí. (b) Tìm đỉnh ở $10^\circ$. (c) Tìm góc nghiêng làm đỉnh dịch đi một độ rộng. (d) Thấu kính đưa ánh sáng tới kính lọc trong một hình nón có nửa góc ở đỉnh $8^\circ$. Hãy giải thích vì sao khi đó kính lọc cho đi qua một dải rộng hơn.
:::

::: exercise exr:fpi-beetle-angle {level=3 kind=context}
Lấy mô hình cánh cứng ở @fig:fpi-beetle: mười cặp lớp có chiết suất 1,7 và 1,5 trên nền 1,56, thiết kế cho \qty{530}{nm}. (a) Tìm độ dày của mỗi lớp và của cả chồng. (b) Kiểm tra độ phản xạ ở đỉnh 0,81 bằng @eq:fpi-stack, và tìm độ phản xạ đó với hai mươi cặp. (c) Coi chồng lớp như một vật liệu duy nhất có chiết suất trung bình 1,6, và dùng công thức ở @exr:fpi-filter-tilt (a). Tìm đỉnh ở $45^\circ$ và ở $70^\circ$. (d) Dưới ánh sáng Mặt Trời, cùng con cánh cứng đó trông lục khi nhìn từ trên xuống và lam khi nhìn từ bên cạnh. Hãy giải thích vì sao một mô hình cánh cứng được sơn màu sẽ không như vậy.
:::

## Hốc cộng hưởng

::: exercise exr:fpi-mode-count {level=1 kind=computation}
Laser heli-neon ở \qty{632.8}{nm} có hai gương cách nhau \qty{15.0}{cm}. Độ khuếch đại của laser lớn hơn độ hao hụt trên một dải rộng \qty{1.2}{GHz} (@fig:fpi-exr-modes). (a) Tìm khoảng cách giữa các mode. (b) Hãy giải thích vì sao một hoặc hai mode phát, tùy vị trí của dãy mode. (c) Tìm độ thay đổi chiều dài làm một mode dịch một khoảng mode. (d) Ống dài thêm \qty{0.10}{\micro m}. Tìm độ dịch tần số của mỗi mode, và chiều dịch.

::: figure fig:fpi-exr-modes {fig=e3-09-exr-modes width=0.75}
Đường cong khuếch đại của laser heli-neon theo độ lệch tần số so với tâm vạch. Dải tô đậm, rộng \qty{1.2}{GHz}, là nơi độ khuếch đại lớn hơn độ hao hụt. Bên dưới là dãy mode cách nhau $c/(2L)$.
:::
:::

::: exercise exr:fpi-photon-lifetime {level=1 kind=computation}
Hốc dài \qty{0.50}{m} trong không khí có hai gương với $R_1 = 0{,}98$ và $R_2 = 0{,}95$. (a) Tìm thời gian lưu từ @eq:fpi-storage. (b) Tìm độ rộng của đỉnh, khoảng phổ tự do và độ mịn. (c) Tìm độ mịn từ @eq:fpi-finesse với $R = \sqrt{R_1R_2}$. Hãy giải thích vì sao hai giá trị chênh nhau vài phần trăm.
:::

::: exercise exr:fpi-ringdown {level=2 kind=computation}
Hốc dài \qty{0.50}{m} có hai gương với $R = 0{,}9999$. Một xung ánh sáng ngắn làm đầy hốc, và đầu thu sau một gương ghi ánh sáng lọt ra (@fig:fpi-exr-ringdown). (a) Tìm thời gian lưu của hốc rỗng. (b) Hốc chứa đầy một chất khí hấp thụ phần $\alpha$ của ánh sáng trên mỗi mét đường đi. Chứng tỏ rằng $1/\tau = 1/\tau_0 + c\alpha$, với $\tau_0$ là thời gian lưu khi không có khí. (c) Khi có khí, thời gian lưu là \qty{12.0}{\micro s}. Tìm $\alpha$, và phần ánh sáng bị hấp thụ trong một lần đi qua \qty{0.50}{m} khí. (d) Hãy giải thích vì sao hốc đo được sự hấp thụ quá yếu để thấy được trong một lần đi qua.

::: figure fig:fpi-exr-ringdown {fig=e3-09-exr-ringdown width=0.75}
Công suất lọt ra khỏi hốc sau một xung ngắn, theo thời gian, trên thang logarit. Các đường thẳng ứng với hốc rỗng, có $\tau_0$, và hốc chứa khí hấp thụ, có $\tau$ ngắn hơn.
:::
:::

::: exercise exr:fpi-mode-cleaner {level=2 kind=computation}
Trước khi tới các nhánh, ánh sáng của LIGO đi qua một hốc vòng gồm ba gương xếp thành tam giác. Hốc này gọi là hốc lọc mode đầu vào. Ánh sáng đi quanh tam giác theo một chiều, với vòng đi về dài \qty{32.9}{m}, và độ mịn là 500 [@aasi2015] (@fig:fpi-exr-ring). (a) Tìm khoảng phổ tự do, bằng $c$ chia cho vòng đi về. (b) Tìm độ rộng của đỉnh. (c) Tìm thời gian lưu và số vòng đi về mà ánh sáng tồn tại được. (d) Tìm độ hao hụt của một vòng đi về, và so sánh với $2\pi/\mathcal{F}$. (e) Hãy giải thích vì sao hốc này trả lại ánh sáng có tần số trôi khỏi đỉnh.

::: figure fig:fpi-exr-ring {fig=e3-09-exr-ring width=0.75}
Hốc lọc mode đầu vào của LIGO, nhìn từ trên xuống, không theo tỉ lệ. Ánh sáng đi vào qua một gương, đi quanh tam giác ba gương, rồi ra qua một gương khác. Vòng đi về dài \qty{32.9}{m}.
:::
:::

::: exercise exr:fpi-arm-phase {level=3 kind=derivation}
Một nhánh của LIGO có gương vào với hệ số phản xạ của trường $-r$ từ bên ngoài và $r$ từ bên trong. Tích các hệ số truyền qua của gương theo chiều vào và chiều ra là $1 - r^2$. Gương cuối phản xạ toàn bộ ánh sáng, và $\delta$ là pha của một vòng đi về (@fig:fpi-exr-arm). (a) Cộng các chùm đi ra trở lại, như ở @exr:fpi-reflected-sum. Chứng tỏ rằng trường phản xạ là $E_\mathrm{r} = E_0(e^{i\delta} - r)/(1 - re^{i\delta})$. (b) Chứng tỏ rằng $\lvert E_\mathrm{r}\rvert = \lvert E_0\rvert$ với mọi $\delta$. (c) Gần $\delta = 0$, chứng tỏ rằng pha của $E_\mathrm{r}$ là $\delta(1 + r)/(1 - r)$. (d) Với $T = 1 - r^2 = 0{,}014$, tìm $(1 + r)/(1 - r)$ và so sánh với $4/T$. Hãy giải thích vì sao nhánh nhạy với chiều dài hơn một vòng đi về.

::: figure fig:fpi-exr-arm {fig=e3-09-exr-arm width=0.75}
Hốc của một nhánh. (a) Gương vào, với hệ số phản xạ của trường $-r$ từ bên ngoài và $r$ từ bên trong, và gương cuối, phản xạ toàn bộ ánh sáng. Trường tới là $E_0$ và trường phản xạ là $E_\mathrm{r}$. (b) Pha của $E_\mathrm{r}$ theo $\delta$ với $T = 0{,}014$. Pha nhảy trọn một vòng gần $\delta = 0$. Đường đứt nét, có hệ số góc 1, là pha của một vòng đi về.
:::
:::

## Bài thực hành

::: exercise exr:fpi-lab-slide {level=2 kind=computation}
Bài thực hành được làm lại với lam kính hiển vi rộng \qty{25}{mm}. Thước kẹp cho $d = \qty{1.02}{mm}$, và lam kính đặt cách tấm bìa $L = \qty{0.200}{m}$ (@fig:fpi-exr-slide). Laser có bước sóng \qty{650}{nm}. Bốn vân tối đầu tiên có bán kính 9,6; 15,8; 20,1 và \qty{23.6}{mm}. (a) Tìm $r_p^2$ của mỗi vân và bước trung bình. (b) Tìm chiết suất của thủy tinh bằng @eq:fpi-plate-index. (c) Tìm góc của vân thứ tư, và tiêu cự lớn nhất của thấu kính làm chùm tia rộng \qty{1.5}{mm} phủ kín góc đó. (d) Lam kính được đặt chính giữa trục. Ánh sáng của vân thứ $p$ gặp lam kính ở khoảng cách $L\theta_p$ từ trục. Chứng tỏ rằng lam kính bắt được ánh sáng của vân thứ tư. Vân thứ năm sẽ nằm ở \qty{26.7}{mm}; chứng tỏ rằng lam kính bỏ lỡ ánh sáng của vân này.

::: figure fig:fpi-exr-slide {fig=e3-09-exr-slide width=0.75}
Bài thực hành với lam kính hiển vi, nhìn từ bên cạnh, không theo tỉ lệ. Nón ánh sáng từ tiêu điểm trong tấm bìa rộng hơn lam kính. Chỉ các tia gặp lam kính mới quay về tấm bìa thành vân tròn.
:::
:::

::: exercise exr:fpi-lab-wedge {level=3 kind=context}
Trong bài thực hành, tấm kính cửa sổ được đẩy sang ngang trong mặt phẳng của nó một đoạn \qty{5.0}{cm}. Trong lúc đẩy, sáu vân tối co vào tâm và biến mất (@fig:fpi-exr-wedge). (a) Bậc ở tâm là $m_0 = 2nd/\lambda$. Chứng tỏ rằng một vân biến mất ở tâm khi $d$ giảm $\lambda/(2n)$. (b) Tìm bước này với $n = 1{,}52$ và \qty{650}{nm}. Tìm độ thay đổi độ dày trên \qty{5.0}{cm}, và góc giữa hai mặt. (c) Hãy giải thích vì sao thước kẹp của bài thực hành không thấy được thay đổi này. (d) Hãy giải thích vì sao các vân mọc ra từ tâm có nghĩa là thủy tinh ở đó dày hơn.

::: figure fig:fpi-exr-wedge {fig=e3-09-exr-wedge width=0.75}
Bản thủy tinh có hai mặt không song song hoàn toàn, với góc vẽ lớn hơn thực tế rất nhiều. Bản trượt ngang qua nón ánh sáng. Độ dày ở chỗ ánh sáng chiếu tới thay đổi, và các vân trên tấm bìa nở ra hoặc co lại.
:::
:::

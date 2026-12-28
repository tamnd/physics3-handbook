---
title: Bài tập
source: content/E3-optics/09-fabry-perot/exercises.md
source_hash: "68d5b9db"
translator: agent
reviewed_by: ""
---

## Nhiều chùm

::: exercise exr:fpi-width-exact {level=1 kind=computation}
Hai gương không hấp thụ gì, mỗi gương phản xạ 80 phần trăm. (a) Tìm hệ số độ mịn $F$ và độ truyền qua nhỏ nhất. (b) Tìm độ rộng toàn phần $\varepsilon$ của đỉnh từ @eq:fpi-width. (c) Nửa chiều cao nằm ở chỗ $F\sin^2(\delta/2) = 1$. Hãy giải chính xác điều kiện này để tìm độ rộng toàn phần, rồi so sánh.
:::

::: exercise exr:fpi-reflected-sum {level=2 kind=derivation}
Hai gương giống nhau không mất mát đặt đối diện nhau. Ánh sáng từ bên ngoài gặp gương thứ nhất với hệ số phản xạ của trường $r$ và hệ số truyền qua $t$. Từ bên trong, các gương có hệ số phản xạ $r'$ và hệ số truyền qua $t'$, với $r' = -r$ và $tt' = 1 - r^2$ (@exr:frs-stokes). Viết $R = r^2$. (a) Chùm phản xạ thứ nhất là $rE_0$. Chứng tỏ rằng các chùm đi ra trở lại sau $1, 2, 3, \ldots$ lượt đi về là $tt'r'e^{i\delta}E_0$, $tt'r'^3e^{2i\delta}E_0$, và cứ thế. (b) Cộng chúng lại, và chứng tỏ rằng trường phản xạ là $E_\mathrm{r} = rE_0(1 - e^{i\delta})/(1 - Re^{i\delta})$. (c) Chứng tỏ rằng phần ánh sáng phản xạ là $F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$. (d) Chứng tỏ rằng phần phản xạ và phần truyền qua cộng lại bằng 1 với mọi $\delta$.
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
Ánh sáng của laser heli-neon ở \qty{632.8}{nm}, được tấm tán xạ làm loe rộng, đi qua etalon trong không khí. Thấu kính tiêu cự \qty{150}{mm} tạo các vân tròn trên màn. Bốn vân tròn đầu tiên có bán kính 1,38, 2,58, 3,37 và \qty{4.02}{mm}. (a) Tìm $r_p^2$ của mỗi vân, và bước trung bình từ vân này sang vân kế tiếp. (b) Dùng @eq:fpi-rings để tìm khe $d$. (c) Tìm phần lẻ $q$ của bậc giao thoa ở tâm. (d) Khe tăng thêm một phần tư bước sóng. Hãy giải thích điều gì xảy ra với các vân tròn.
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

---
title: "Thực hành: ánh nắng và ngọn nến rắc muối"
source: content/Q1-modern-physics/08-bohr-model/08-bhr-spectra-lab.md
source_hash: "3a7c77a0"
translator: agent
reviewed_by: ""
---

Phép thử năm 1859 của Kirchhoff không cần gì hơn quang phổ kế điện thoại của Chương 1. Ánh nắng hắt từ tờ giấy trắng cho thấy H$\beta$, H$\alpha$ và các vạch D thành những chỗ trũng tối, còn ngọn nến rắc muối cho thấy các vạch D sáng. Bạn đo cả bốn vạch, so với NIST, và kiểm tra xem vạch D sáng và vạch D tối có nằm cùng một chỗ không. Bước mới là phép chuẩn hoá vươn tới vùng đỏ.

## Phép chuẩn hoá vươn tới vùng đỏ

Phép chuẩn hoá của Chương 1 dừng ở vạch vàng của thuỷ ngân, $\qty{579.07}{nm}$. Trong bản ghi mẫu dưới đây, H$\alpha$ rơi vào $X = 2642\ \mathrm{px}$, xa hơn vạch thuỷ ngân cuối cùng $568\ \mathrm{px}$. Hàm bậc hai của @eq:cri-calibration cho ở đó $\qty{667.0}{nm}$, dài hơn thực tế $\qty{10.7}{nm}$, vì một đường khớp chỉ đúng giữa các vạch của nó. Các vạch trong vùng đỏ lấy từ đèn neon, chiếc đèn nhỏ màu cam trong công tắc của một số ổ cắm kéo dài và đèn ngủ. Trong rất nhiều vạch cam và đỏ của nó, bốn vạch dễ nhận ra [@kramida2026]. Vạch $\qty{585.25}{nm}$ là vạch duy nhất trong vùng vàng, vạch $\qty{640.22}{nm}$ là vạch đỏ sáng nhất, còn hai vạch kia là $\qty{650.65}{nm}$ và $\qty{659.90}{nm}$.

Chín vạch từ $\qty{404.66}{nm}$ đến $\qty{659.90}{nm}$ trải trên một khoảng rộng hơn, và trên khoảng ấy hàm bậc hai cong quá ít. Khớp với chín vạch của bản ghi mẫu dưới đây, nó để lại các phần dư tới $\qty{1.33}{nm}$, với $s = \qty{0.87}{nm}$. Một hàm bậc ba khớp tốt với chúng:
$$
\lambda = b_0 + b_1 x + b_2 x^2 + b_3 x^3, \qquad x = X - X_\mathrm{c}.
$$ {#eq:bhr-cubic}
Nó có $9 - 4 = 5$ bậc tự do, và giá trị $s$ của nó là $\qty{0.26}{nm}$. Giống hàm bậc hai, nó chỉ đúng giữa vạch đầu và vạch cuối của nó.

## Bài thực hành

::: lab lab:bhr-sun-and-flame (Ánh nắng và ngọn nến rắc muối) {kind=home kit=phone}
*Mục tiêu.* Đo H$\beta$, H$\alpha$ và các vạch D dưới dạng vạch tối trong ánh nắng. Đo các vạch D dưới dạng vạch sáng trong ngọn nến rắc muối. So các bước sóng với NIST, và kiểm tra xem vạch D sáng và vạch D tối có nằm cùng một chỗ không.

*Dụng cụ.* Quang phổ kế điện thoại của @lab:cri-phone-spectrometer và đèn huỳnh quang đi kèm. Một đèn neon, trong công tắc của ổ cắm kéo dài hoặc trong đèn ngủ. Một tờ giấy trắng và một ngày nắng. Một cây nến trên đế vững đặt trên đĩa, muối ăn, một que xiên bằng gỗ và một cốc nước. Phải có người lớn bên cạnh khi nến cháy.

*Lắp đặt.* @fig:bhr-lab-setup cho thấy hai cách lắp đặt.

1. Dán chặt điện thoại vào hộp để nó không xê dịch trong suốt bài thực hành. Khi đó mọi ảnh dùng chung một phép chuẩn hoá.
2. Đặt tờ giấy nằm phẳng dưới nắng. Đứng trong bóng râm bên cạnh, và hướng khe xuống tờ giấy từ khoảng $\qty{20}{cm}$. Mặt Trời ở sau hộp.
3. Với ngọn nến, dùng một phòng tối. Làm ướt đầu que xiên, nhúng vào muối, rồi để sẵn bên cạnh đĩa. Đặt khe cách cây nến khoảng $\qty{25}{cm}$, ngang tầm ngọn lửa.

::: figure fig:bhr-lab-setup {fig=q1-08-lab-setup width=1}
Hai cách lắp đặt. (a) Ánh nắng từ tờ giấy trắng, hộp đặt trong bóng râm và Mặt Trời ở sau hộp. (b) Ngọn nến với que xiên rắc muối ở mép lửa, nhìn từ $\qty{25}{cm}$, có cốc nước để sẵn.
:::

*Các bước.*

1. Chụp một ảnh đèn huỳnh quang và một ảnh đèn neon. Đọc vị trí $X$ của năm vạch thuỷ ngân và bốn vạch neon. Đếm các vạch neon bắt đầu từ vạch đỏ sáng nhất, $\qty{640.22}{nm}$.
2. Chụp một ảnh tờ giấy dưới nắng. Tìm các chỗ trũng của H$\beta$, của các vạch D và của H$\alpha$, rồi đọc điểm thấp nhất của mỗi chỗ. Chỗ trũng của các vạch magie gần $\qty{517}{nm}$ cũng hiện ra.
3. Chụp một ảnh ngọn nến khi chưa có muối. Rồi giữ đầu que rắc muối ở mép ngọn lửa cho lửa bùng vàng, và chụp ảnh thứ hai. Đọc đỉnh của vạch vàng.
4. Cuối cùng chụp lại mỗi đèn một ảnh nữa. Nếu các vạch của đèn đã dịch đi thì điện thoại đã xê dịch, và các số đọc của Mặt Trời và ngọn lửa cần một phép chuẩn hoá mới.

*Phân tích.*

1. Khớp @eq:bhr-cubic với chín vạch, lấy $X_\mathrm{c} = 1600\ \mathrm{px}$. Như ở Chương 1, ma trận hiệp phương sai là $\mathbf{C} = s^2(\mathbf{A}^\mathsf{T}\mathbf{A})^{-1}$, nay các hàng của $\mathbf{A}$ là $(1, x_i, x_i^2, x_i^3)$.
2. Với mỗi số đọc, tìm $\lambda$ và $\sigma_\mathrm{fit}^2 = \mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ với $\mathbf{J} = (1, x, x^2, x^3)$. Cộng thêm sai số đọc nhân với độ dốc $\mathrm{d}\lambda/\mathrm{d}X = b_1 + 2b_2x + 3b_3x^2$ theo kiểu tổng bình phương. Chỗ trũng rộng và nông khó đọc hơn vạch sáng, nên lấy $2\ \mathrm{px}$ cho các chỗ trũng và $1{,}5\ \mathrm{px}$ cho ngọn lửa.
3. So H$\beta$ và H$\alpha$ với NIST, tức $\qty{486.135}{nm}$ và $\qty{656.279}{nm}$ trong không khí [@kramida2026]. Quang phổ kế không tách được cặp D, nên hãy so các số đọc D với tâm của cặp. Trong ngọn lửa mỏng, D2 sáng gấp đôi D1, và tâm nằm ở $\qty{589.194}{nm}$. Trong Mặt Trời, chỗ trũng của D2 lấy đi $\qty{105.8}{pm}$ của quang phổ, còn chỗ trũng của D1 lấy đi $\qty{77.0}{pm}$ [@kurucz2005]. Với các trọng số này, tâm nằm ở $\qty{589.247}{nm}$.
4. Tìm hiệu giữa ngọn lửa và Mặt Trời. Hai số đọc dùng chung các hệ số, nên sai số từ đường khớp của chúng tương quan với nhau. Phần do đường khớp trong hiệu là $(\mathbf{J}_1 - \mathbf{J}_2)\mathbf{C}(\mathbf{J}_1 - \mathbf{J}_2)^\mathsf{T}$, và hai sai số đọc cộng thêm vào đó.
5. Đổi H$\alpha$ sang bước sóng trong chân không bằng @eq:bhr-edlen, rồi tìm $R_\mathrm{H} = 36/(5\lambda_\mathrm{vac})$ từ @eq:bhr-rydberg.

*Một bản ghi mẫu.* Các số đọc trong bảng là số liệu mô phỏng, không phải số đo. Các vạch của đèn lấy từ mô hình quang phổ kế của Chương 1, cộng thêm một sai số đọc ngẫu nhiên cỡ $1{,}5\ \mathrm{px}$. Ánh nắng là bản đồ phổ Kitt Peak [@kurucz2005], nhìn qua camera mô hình với độ phân giải $6\ \mathrm{px}$. Ngọn lửa là ánh sáng của muội than ở $\qty{1700}{K}$ có thêm hai vạch D. Hãy tự chụp ảnh và dùng số liệu của chính bạn.

| Nguồn sáng | Vạch | $X$ (px) |
| --- | --- | --- |
| thuỷ ngân | $\qty{404.66}{nm}$; $\qty{435.83}{nm}$; $\qty{546.08}{nm}$ | 1120; 1282; 1876 |
| thuỷ ngân | $\qty{576.96}{nm}$; $\qty{579.07}{nm}$ | 2063; 2074 |
| neon | $\qty{585.25}{nm}$; $\qty{640.22}{nm}$ | 2116; 2508 |
| neon | $\qty{650.65}{nm}$; $\qty{659.90}{nm}$ | 2592; 2677 |
| giấy dưới nắng | chỗ trũng của H$\beta$ | 1544 |
| giấy dưới nắng | chỗ trũng của các vạch D | 2142 |
| giấy dưới nắng | chỗ trũng của H$\alpha$ | 2642 |
| nến rắc muối | đỉnh của các vạch D | 2141 |

: Bản ghi mẫu mô phỏng của bài thực hành. {#tbl:bhr-lab-record}

*Kết quả.* Đường khớp bậc ba cho $b_0 = \qty{496.51(28)}{nm}$, $b_1 = (0{,}18513 \pm 0{,}00037)\ \mathrm{nm/px}$, $b_2 = (-1{,}90 \pm 0{,}15) \times 10^{-5}\ \mathrm{nm/px^2}$ và $b_3 = (-1{,}12 \pm 0{,}14) \times 10^{-8}\ \mathrm{nm/px^3}$, @fig:bhr-lab-calibration. Chín phần dư của nó nằm trong khoảng từ $\qty{-0.31}{nm}$ đến $\qty{+0.27}{nm}$, và $s = \qty{0.26}{nm}$. Các hệ số tương quan mạnh với nhau; với $b_2$ và $b_3$, hệ số tương quan là $-0{,}97$.

::: figure fig:bhr-lab-calibration {fig=q1-08-lab-calibration width=1}
Phép chuẩn hoá của bản ghi mẫu, từ các số đọc mô phỏng, không phải một phép đo. (a) Các vạch thuỷ ngân (chấm đặc), các vạch neon (vòng tròn) và đường khớp bậc ba @eq:bhr-cubic. Đường nét đứt là hàm bậc hai của Chương 1 chỉ qua các vạch thuỷ ngân; tại điểm ảnh của H$\alpha$ nó dài hơn thực tế $\qty{10.7}{nm}$. (b) Các phần dư của hàm bậc ba, với dải $\pm s = \pm\qty{0.26}{nm}$.
:::

@fig:bhr-lab-spectra cho thấy hai quang phổ mô phỏng, và @tbl:bhr-lab-results liệt kê bốn bước sóng. Với H$\alpha$, bốn số hạng trên đường chéo của $\mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ cộng lại được $\qty{5.41}{nm^2}$. Các số hạng ngoài đường chéo lấy đi gần hết, chỉ còn $\qty{0.030}{nm^2}$. Nếu bỏ chúng đi, $\sigma_\mathrm{fit}$ sẽ là $\qty{2.33}{nm}$ thay vì $\qty{0.17}{nm}$.

::: figure fig:bhr-lab-spectra {fig=q1-08-lab-spectra width=1}
Quang phổ mô phỏng, không phải số đo, như camera mô hình của bản ghi mẫu nhìn thấy. (a) Ánh nắng từ tờ giấy trắng: bản đồ phổ Kitt Peak [@kurucz2005] nhân với vật đen ở $\qty{5772}{K}$ và độ nhạy của camera, với độ phân giải $\qty{1}{nm}$. (b) Ngọn nến rắc muối: ánh sáng của muội than ở $\qty{1700}{K}$ và hai vạch D, mà quang phổ kế cho thấy thành một đỉnh. Cả hai hàng đều được chia tỉ lệ để điểm cao nhất bằng 1.
:::

| Vạch | $\lambda$ (nm) | $\sigma_\mathrm{fit}$ (nm) | số đọc (nm) | $\sigma$ (nm) | tham chiếu (nm) | hiệu (nm) |
| --- | --- | --- | --- | --- | --- | --- |
| H$\beta$, Mặt Trời | 486,085 | 0,29 | 0,37 | 0,47 | 486,135 | $-0{,}05$ |
| D, Mặt Trời | 589,476 | 0,14 | 0,31 | 0,34 | 589,247 | $+0{,}23$ |
| H$\alpha$, Mặt Trời | 656,079 | 0,17 | 0,22 | 0,28 | 656,279 | $-0{,}20$ |
| D, ngọn lửa | 589,322 | 0,14 | 0,23 | 0,27 | 589,194 | $+0{,}13$ |

: Các bước sóng của bản ghi mẫu mô phỏng và độ bất định của chúng: từ đường khớp, từ số đọc và tổng cộng. Giá trị tham chiếu là các vạch NIST trong không khí [@kramida2026] và tâm của cặp D. {#tbl:bhr-lab-results}

Cả bốn hiệu đều nhỏ hơn độ bất định của chúng, @fig:bhr-lab-results. Vạch D sáng của ngọn lửa và vạch D tối của Mặt Trời chênh nhau $\qty{-0.15(39)}{nm}$, nên chúng nằm cùng một chỗ. Trong hiệu này, phần do đường khớp chỉ là $\qty{0.0006}{nm}$, vì hai điểm ảnh cách nhau một điểm và chịu chung sai số của phép chuẩn hoá. Nếu coi hai số đọc là độc lập, bạn sẽ được $\qty{0.44}{nm}$ thay vì $\qty{0.39}{nm}$.

::: figure fig:bhr-lab-results {fig=q1-08-lab-results width=0.85}
Các bước sóng của bản ghi mẫu mô phỏng, không phải một phép đo, trừ đi các vạch NIST trong không khí [@kramida2026] và tâm của cặp D. Các thanh là một độ lệch chuẩn.
:::

Hai vạch hiđrô còn kiểm tra công thức Balmer mà không cần hằng số nào. Theo @eq:bhr-rydberg, tỉ số bước sóng của H$\alpha$ và H$\beta$ là $(\frac{1}{4} - \frac{1}{16})/(\frac{1}{4} - \frac{1}{9}) = 1{,}35$ trong chân không, và bằng 1,3500 trong không khí. Bản ghi cho $1{,}3497 \pm 0{,}0014$. Từ bước sóng trong chân không của H$\alpha$, $\qty{656.260}{nm}$, bạn được $R_\mathrm{H} = \qty{1.09713(47)e7}{m^{-1}}$. Giá trị này khớp với giá trị ở Mục 4 trong phạm vi độ bất định.

*Những điều cần lưu ý.* Với độ phân giải $\qty{1}{nm}$, các chỗ trũng của Mặt Trời rất nông. Trong mô hình, H$\alpha$ còn giữ 0,72 phần ánh sáng xung quanh, và các vạch D giữ 0,86 phần. Vì thế hãy chụp nhiều ảnh và lấy trung bình các số đọc. Độ nhạy của camera giảm nhanh trên $\qty{650}{nm}$, nên hàng sáng dốc xuống dưới H$\alpha$ và điểm thấp nhất của nó lệch nhẹ về phía lam. Hãy đọc nó trên hàng sáng đã chia cho một đường cong trơn vẽ qua vùng quanh chỗ trũng. Ngọn nến thường cho một vạch D yếu ngay cả khi chưa có muối, do natri trong bụi và trong sáp. Ngọn lửa rắc muối chập chờn, nên hãy chụp lúc nó sáng. Một số ổ cắm kéo dài có đèn LED trong công tắc thay vì đèn neon; đèn LED cho một dải rộng và không có vạch.

*Bản ghi của bạn.* Lập các bảng như trên với số đọc của bạn và cùng cách khớp. Tìm tỉ số H$\alpha$ trên H$\beta$ và $R_\mathrm{H}$ của bạn, rồi xem quang phổ kế của bạn có phân biệt được $R_\mathrm{H}$ với $R_\infty$ không (@exr:bhr-lab-rydberg). Thử cho muối ăn kiêng chứa kali clorua vào ngọn lửa, và tìm cặp vạch tím của kali gần $\qty{404}{nm}$.

::: safety
Đừng bao giờ nhìn Mặt Trời, dù qua hộp hay không, và đừng bao giờ hướng camera vào Mặt Trời. Chỉ dùng ánh sáng hắt từ tờ giấy trắng dưới nắng. Phải có người lớn bên cạnh khi nến cháy. Đặt nến trên đĩa trên một mặt bàn vững, xa giấy và rèm, và buộc gọn tóc dài. Để sẵn cốc nước. Cầm que xiên ở đầu xa, và nhúng nó vào nước khi đã xong. Chỉ dùng đèn neon trong công tắc hay đèn ngủ còn kín, và đừng bao giờ mở nó ra. Chỉ dùng đèn huỳnh quang khi nó nằm trong đui, theo các quy tắc của Chương 1.
:::
:::

Với một quang phổ kế gần như không tốn tiền, bạn đã làm lại phép thử từng cho thấy có natri trong Mặt Trời. Kirchhoff và Bunsen tiếp tục cùng lập luận ấy để tìm ra sắt, magie và canxi ở đó [@kirchhoff1860b]. Chương sau chuyển từ ánh sáng sang electron. Franck và Hertz bắn electron vào một chất khí, và thấy rằng nguyên tử chỉ nhận năng lượng theo đúng các bước của những mức này.

---
title: Lời giải
source: content/A1-astronomy/06-distances-to-the-stars/solutions.md
source_hash: "1beb1bab"
translator: agent:m1ch12
reviewed_by: ""
---

## Thí nghiệm: thị sai với một chiếc điện thoại

::: answer exr:dst-lab-calib
(a) $\qty{3.175e-4}{rad}$, $\qty{0.01819}{°}$ trên một điểm ảnh. (b) 3151 điểm ảnh trên một radian, nên $\theta_\mathrm{px} = \qty{3.173e-4}{rad}$, nhỏ hơn (a) 0,05 phần trăm. (c) $\qty{240}{m} \pm \qty{5}{m}$; phần hiệu chỉnh là 1 phần trăm. (d) $\qty{476}{m}$; thang góc ở mức 1× cho một nửa khoảng cách đó.
:::

::: solution exr:dst-lab-calib
(a) Theo @eq:dst-lab-scale
$$ \theta_\mathrm{px} = \frac{\qty{7.32}{m}}{\qty{22.0}{m} \times 1048} = \qty{3.175e-4}{rad} = \qty{0.01819}{°} . $$
(b) Các điểm nằm trên một đường thẳng qua gốc tọa độ, $n_\mathrm{c} = (\ell/d_\mathrm{c})/\theta_\mathrm{px}$, nên hệ số góc là $1/\theta_\mathrm{px}$, tức tiêu cự của máy ảnh tính bằng điểm ảnh. Đường khớp qua gốc tọa độ cho hệ số góc $\sum x n / \sum x^2 = 2314{,}9/0{,}73462 = 3151{,}2$ điểm ảnh trên một radian, với $x = \ell/d_\mathrm{c}$. Vậy $\theta_\mathrm{px} = 1/3151{,}2 = \qty{3.173e-4}{rad}$, nhỏ hơn (a) 0,05 phần trăm. Đường khớp dùng cả sáu bức ảnh, và một khoảng cách sai ở một ảnh hiện ra thành một điểm nằm ngoài đường thẳng. (c) Theo @eq:dst-lab-pixels
$$ d_0 = \frac{\qty{4.00}{m}}{\qty{3.173e-4}{rad} \times 52.0} = \qty{242.4}{m} , $$
với độ bất định do độ dịch $1{,}0/52{,}0 = 1{,}9$ phần trăm, tức $\qty{4.7}{m}$. Theo @eq:dst-lab-hill, $1/d = 1/\qty{242.4}{m} + 1/\qty{25000}{m}$ cho $d = \qty{240.1}{m}$. Phần hiệu chỉnh, 1 phần trăm, bằng một nửa độ bất định. Nó không tốn gì nên hãy làm, nhưng một sai số trong khoảng cách đến ngọn núi hầu như không ảnh hưởng. (d) Ở mức 2× mỗi điểm ảnh chắn một nửa góc, nên $d_0 = 2 \times \qty{242.4}{m} = \qty{484.8}{m}$ và $d = \qty{475.6}{m}$, khoảng $\qty{476}{m}$. Thang góc ở mức 1× coi mỗi điểm ảnh chắn gấp đôi góc thật của nó, nên cho một nửa khoảng cách.
:::

::: answer exr:dst-lab-baseline
(a) $\qty{30.7}{m}$. (b) $\qty{13.8}{m}$. (c) 30 cặp. (d) Không: riêng thang góc đã là 0,509 phần trăm.
:::

::: solution exr:dst-lab-baseline
(a) Độ dịch phải là $2{,}30/0{,}03 = 76{,}67$ điểm ảnh, tức góc $76{,}67 \times \qty{3.342e-4}{rad} = \qty{0.02562}{rad}$. Theo @eq:dst-lab-distance, $b = \qty{1200}{m} \times \qty{0.02562}{rad} = \qty{30.7}{m}$. (b) Giá trị trung bình của năm cặp phân tán $2{,}30/\sqrt{5} = 1{,}029$ điểm ảnh, nên độ dịch phải là $1{,}029/0{,}03 = 34{,}3$ điểm ảnh và $b = \qty{1200}{m} \times 34{,}3 \times \qty{3.342e-4}{rad} = \qty{13.8}{m}$. (c) Độ dịch là $\qty{20}{m}/(\qty{1200}{m} \times \qty{3.342e-4}{rad}) = 49{,}9$ điểm ảnh. Thang góc và đường đáy, 0,509 và 0,10 phần trăm, là chung cho mọi cặp và cho $\sqrt{0{,}509^2 + 0{,}10^2} = 0{,}519$ phần trăm, dù số cặp là bao nhiêu. Khi đó độ dịch trung bình chỉ được góp $\sqrt{1 - 0{,}519^2} = 0{,}855$ phần trăm, tức 0,426 điểm ảnh. Độ phân tán 2,30 điểm ảnh giảm xuống 0,426 điểm ảnh với $(2{,}30/0{,}426)^2 = 29{,}1$ cặp, nên cần 30 cặp. (d) Không. Phần chung 0,519 phần trăm vẫn còn, dù bạn chụp bao nhiêu cặp. Chỉ một phép hiệu chuẩn tốt hơn mới hạ được nó.
:::

::: answer exr:dst-lab-two-towers
(a) $d_1 = \qty{301}{m} \pm \qty{10}{m}$ và $d_2 = \qty{752}{m} \pm \qty{29}{m}$. (b) $2{,}500 \pm 0{,}067$. (c) $\qty{451}{m} \pm \qty{23}{m}$; nếu coi là độc lập, $\pm \qty{31}{m}$.
:::

::: hint exr:dst-lab-two-towers
Tách mỗi độ bất định tương đối thành phần của thang góc và đường đáy, như nhau cho cả hai tòa tháp, và phần của độ dịch, không như nhau. Một sai số tương đối chung làm cả hai khoảng cách, và hiệu của chúng, thay đổi cùng một tỉ lệ.
:::

::: solution exr:dst-lab-two-towers
(a) Theo @eq:dst-lab-pixels
$$ d_1 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 60.0} = \qty{300.8}{m} , \qquad d_2 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 24.0} = \qty{751.9}{m} . $$
Đường đáy góp 0,33 phần trăm và thang góc 3 phần trăm cho cả hai. Các độ dịch góp $0{,}6/60{,}0 = 1{,}0$ phần trăm và $0{,}6/24{,}0 = 2{,}5$ phần trăm. Cộng theo căn bậc hai của tổng bình phương, $d_1$ có 3,18 phần trăm, tức $\qty{9.6}{m}$, và $d_2$ có 3,92 phần trăm, tức $\qty{29.5}{m}$. (b) $d_2/d_1 = \Delta n_1/\Delta n_2 = 2{,}500$: thang góc và đường đáy triệt tiêu, cùng với sai số của chúng. Chỉ còn các độ dịch, $\sqrt{1{,}0^2 + 2{,}5^2} = 2{,}69$ phần trăm, nên tỉ số là $2{,}500 \pm 0{,}067$. (c) Hiệu là $\qty{451.1}{m}$. Phần chung, $\sqrt{0{,}33^2 + 3^2} = 3{,}02$ phần trăm, làm cả hai khoảng cách thay đổi cùng một tỉ lệ, nên làm hiệu thay đổi 3,02 phần trăm của chính nó, tức $\qty{13.6}{m}$. Các độ dịch độc lập với nhau và góp $\sqrt{(\qty{3.0}{m})^2 + (\qty{18.8}{m})^2} = \qty{19.0}{m}$. Gộp lại, $\sqrt{13{,}6^2 + 19{,}0^2} = 23{,}4$, nên $d_2 - d_1 = \qty{451}{m} \pm \qty{23}{m}$. Nếu coi là độc lập, $\sqrt{9{,}6^2 + 29{,}5^2} = 31{,}0$ cho $\pm\qty{31}{m}$, quá lớn: cách làm đó để sai số chung của thang góc đẩy $d_1$ và $d_2$ theo hai chiều ngược nhau, điều mà nó không thể làm.
:::

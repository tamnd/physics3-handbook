---
title: Lời giải
source: content/A1-astronomy/05-spectra/solutions.md
source_hash: "5c99a734"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spc-lab
1. Ở đây ánh sáng của khe tới đĩa DVD dưới góc $\alpha = \qty{45}{°}$, nên theo @eq:spc-lab-oblique bậc một của $\qty{523.3}{nm}$ đi ra dọc theo pháp tuyến, và vạch lục ở $\qty{546.1}{nm}$ đi ra ở $\qty{1.8}{°}$. Ở Q1 ánh sáng chiếu vuông góc vào đĩa DVD, và vạch lục đi ra ở $\qty{47.6}{°}$.
2. $\lambda = \qty{508.519}{nm} + \qty{0.24410}{nm} \times (2400 - 1938{,}8) = \qty{621.10}{nm}$, và $\sigma_\lambda^2 = (\qty{0.189}{nm})^2 + (461{,}2 \times \qty{0.000627}{nm})^2 + (\qty{0.244}{nm})^2 = \qty{0.179}{nm^2}$, nên $\lambda = \qty{621.10}{nm} \pm \qty{0.42}{nm}$.
3. Không. Chúng nằm cách nhau $0{,}4/0{,}244 = 1{,}6$ điểm ảnh, ít hơn độ rộng của một vạch, khoảng 4 điểm ảnh, nên chúng nhập thành một.
:::

## Bài tập

## Thí nghiệm: một kính quang phổ bằng đĩa DVD

::: answer exr:spc-lab-grating
(a) $\alpha = \qty{33.37}{°}$. (b) Ở $\qty{-8.63}{°}$ và $\qty{8.63}{°}$, cách nhau 910 điểm ảnh. (c) Không, cách nhau khoảng 30 điểm ảnh.
:::

::: solution exr:spc-lab-grating
(a) Cách tử có $d = \qty{1000}{nm}$. Dọc theo pháp tuyến $\theta = 0$, nên @eq:spc-lab-oblique với $m = 1$ cho $\sin\alpha = \qty{550}{nm}/\qty{1000}{nm} = 0{,}55$ và $\alpha = \qty{33.37}{°}$. (b) Với $\qty{400}{nm}$, $\sin\theta = 0{,}400 - 0{,}55 = -0{,}15$ và $\theta = \qty{-8.63}{°}$. Với $\qty{700}{nm}$, $\sin\theta = 0{,}15$ và $\theta = \qty{8.63}{°}$. Theo @eq:spc-lab-pixel chúng rơi cách trục $3000 \times \tan\qty{8.63}{°} = 455$ điểm ảnh về hai phía, cách nhau 910 điểm ảnh. Đĩa DVD trải cùng khoảng này trên 1245 điểm ảnh, vì các vạch của nó gần nhau hơn. (c) Bậc hai của $\qty{380}{nm}$ có $\sin\theta = 2 \times 0{,}380 - 0{,}55 = 0{,}21$, nên $\theta = \qty{12.12}{°}$. Bậc một của $\qty{750}{nm}$ có $\sin\theta = 0{,}75 - 0{,}55 = 0{,}20$, nên $\theta = \qty{11.54}{°}$. Bậc hai bắt đầu xa hơn đầu đỏ của bậc một $\qty{0.58}{°}$, khoảng 30 điểm ảnh, nên hai bậc không chồng lên nhau. Một camera ghi được ánh sáng trên $\qty{760}{nm}$ sẽ thấy chúng chồng lên nhau, vì bậc một của $2 \times \qty{380}{nm}$ rơi đúng vào bậc hai của $\qty{380}{nm}$.
:::

::: answer exr:spc-lab-helium
(a) $\qty{447.79}{nm} \pm \qty{0.35}{nm}$, $\qty{501.98}{nm} \pm \qty{0.31}{nm}$, $\qty{587.41}{nm} \pm \qty{0.37}{nm}$ và $\qty{669.43}{nm} \pm \qty{0.52}{nm}$. (b) Ba vạch đầu phù hợp trong phạm vi hai độ lệch chuẩn, vạch cuối thì không. (c) Nó nằm ngoài vạch thuỷ ngân cuối cùng, nơi phép hiệu chuẩn cong đi. (d) Có.
:::

::: solution exr:spc-lab-helium
(a) Hình cho các điểm ảnh 1690, 1912, 2262 và 2598. Với vạch đầu, $x - \bar{x} = 1690 - 1938{,}8 = -248{,}8$, nên theo @eq:spc-lab-line $\lambda = \qty{508.519}{nm} - \qty{0.24410}{nm} \times 248{,}8 = \qty{447.79}{nm}$. Theo @eq:spc-lab-sigma, $\sigma_\lambda^2 = (\qty{0.189}{nm})^2 + (248{,}8 \times \qty{0.000627}{nm})^2 + (\qty{0.244}{nm})^2 = \qty{0.120}{nm^2}$, và $\sigma_\lambda = \qty{0.35}{nm}$. Ba vạch kia tính theo cùng cách, với $x - \bar{x} = -26{,}8$, $323{,}2$ và $659{,}2$ điểm ảnh.

(b) Hiệu so với NIST là $\qty{0.64}{nm}$, $\qty{0.41}{nm}$, $\qty{-0.15}{nm}$ và $\qty{1.61}{nm}$, tức 1,8, 1,3, 0,4 và 3,1 độ lệch chuẩn. Ba vạch đầu phù hợp trong phạm vi hai độ lệch chuẩn. Vạch cuối thì không.

(c) Vạch ở $\qty{667.8}{nm}$ nằm xa ngoài vạch thuỷ ngân đỏ nhất ở $\qty{579.1}{nm}$. Ở đó phép hiệu chuẩn thật cong khỏi đường thẳng, vì một điểm ảnh ứng với $(d/f)\cos^3\theta$. Trong mô hình của thí nghiệm, đường thẳng đọc dài hơn $\qty{1.86}{nm}$ ở $\qty{667.8}{nm}$. Trừ đi độ cong này, hiệu là $\qty{1.61}{nm} - \qty{1.86}{nm} = \qty{-0.25}{nm}$, và phù hợp. @eq:spc-lab-sigma bỏ qua độ cong, nên nó cho một độ bất định quá nhỏ với một vạch nằm ngoài các vạch thuỷ ngân.

(d) Vạch vàng của heli, D3 ở $\qty{587.562}{nm}$, cách D2 ở $\qty{588.995}{nm}$ một khoảng $\qty{1.433}{nm}$. Đó là $1{,}433/0{,}244 = 5{,}9$ điểm ảnh, lớn hơn độ rộng của một vạch, khoảng 4 điểm ảnh, nên bức ảnh cho thấy hai vạch. Trong cùng một bức ảnh, hai vạch dùng cùng phép hiệu chuẩn ở gần cùng một điểm ảnh, nên chỉ hai sai số đọc ảnh hưởng đến khoảng cách giữa chúng: $\sigma = \qty{0.244}{nm} \times \sqrt{2} = \qty{0.35}{nm}$. Các số đọc 2262 và 2268 cho $6 \times \qty{0.24410}{nm} = \qty{1.46}{nm} \pm \qty{0.35}{nm}$, phù hợp với NIST.
:::

::: answer exr:spc-lab-doppler
(a) $\qty{111.5}{km/s}$. (b) 0,018 điểm ảnh. (c) 0,27 điểm ảnh; cỡ một trăm bức ảnh, với điện thoại giữ yên tốt hơn nhiều so với $\qty{0.005}{°}$.
:::

::: hint exr:spc-lab-doppler
(a) Đặt độ dịch $\lambda v_\mathrm{r}/c$ bằng bước $k$ của một điểm ảnh. (c) Trung bình của $N$ số đọc, mỗi số có sai số $\sigma$, có sai số $\sigma/\sqrt{N}$.
:::

::: solution exr:spc-lab-doppler
(a) Một điểm ảnh là $k = \qty{0.2441}{nm}$, nên $v_\mathrm{r} = c\,k/\lambda = \const{c} \times \qty{0.2441}{nm}/\qty{656.279}{nm} = \qty{111.5}{km/s}$. (b) $\qty{2}{km/s}$ là $2/111{,}5 = 0{,}018$ điểm ảnh, nhỏ hơn nhiều so với độ rộng của một vạch. Không bức ảnh đơn lẻ nào cho thấy nó. (c) Độ dịch là $\qty{656.279}{nm} \times \qty{29.8}{km/s}/\const{c} = \qty{0.0652}{nm}$, tức $0{,}0652/0{,}2441 = 0{,}27$ điểm ảnh. Một phần ba của nó là 0,089 điểm ảnh, nên $1/\sqrt{N} = 0{,}089$ và $N = 126$, cỡ một trăm bức ảnh. Một góc xoay $\Delta\theta$ của điện thoại dời mọi vạch đi $f\,\Delta\theta$ điểm ảnh, nên chính độ dịch, 0,27 điểm ảnh, ứng với một góc xoay $0{,}27/3000 = \qty{9e-5}{rad}$, tức $\qty{0.005}{°}$. Giữa các bức ảnh, điện thoại phải giữ yên tốt hơn nhiều so với góc này, hoặc mỗi bức ảnh cần đèn thuỷ ngân riêng cho một phép hiệu chuẩn mới.
:::

---
title: Các hệ số
source: content/E3-optics/06-fresnel/02-frs-coefficients.md
source_hash: "d1318631"
translator: agent
reviewed_by: ""
---

Sự khớp pha quyết định hướng của sóng phản xạ và sóng truyền qua, nhưng không quyết định độ lớn của chúng. Với mỗi phân cực còn hai biên độ chưa biết, và hai điều kiện biên cho hai phương trình để tìm chúng. Lời giải là công thức Fresnel, cho biết phần trường mà mỗi sóng nhận được.

## Sóng s

Gọi biên độ của trường tới, trường phản xạ và trường truyền qua là $E_\mathrm{I}$, $E_\mathrm{R}$ và $E_\mathrm{T}$. Hệ số phản xạ $r = E_\mathrm{R}/E_\mathrm{I}$ và hệ số truyền qua $t = E_\mathrm{T}/E_\mathrm{I}$ so sánh các biên độ tại bề mặt, theo hướng quy chiếu ở @fig:frs-sp. Hệ số âm nghĩa là trường của sóng đó chỉ ngược mũi tên riêng, khi trường tới chỉ theo mũi tên của mình.

::: derivation der:frs-s (Các hệ số cho phân cực s)
Cả ba trường đều chỉ theo $y$, là hướng nằm trong bề mặt. Vậy điều kiện thứ nhất của @eq:frs-boundary cho
$$ E_\mathrm{I} + E_\mathrm{R} = E_\mathrm{T} . $$
Mỗi $\mathbf{H}$ nằm dọc theo $\hat{\mathbf{k}}\times\mathbf{E}$, với độ lớn cho bởi @eq:frs-h. Sóng tới có $\hat{\mathbf{k}} = (\sin\theta_1,\ 0,\ \cos\theta_1)$, nên trường $\mathbf{H}$ của sóng tới có thành phần $-n_1E_\mathrm{I}\cos\theta_1/(\mu_0c)$ theo $x$. Sóng phản xạ có $\hat{\mathbf{k}} = (\sin\theta_1,\ 0,\ -\cos\theta_1)$ và thành phần $+n_1E_\mathrm{R}\cos\theta_1/(\mu_0c)$. Sóng truyền qua có thành phần $-n_2E_\mathrm{T}\cos\theta_2/(\mu_0c)$. Thành phần $x$ của $\mathbf{H}$ như nhau ở hai phía, nên
$$ n_1\cos\theta_1\,(E_\mathrm{I} - E_\mathrm{R}) = n_2\cos\theta_2\,E_\mathrm{T} . $$
Thay $E_\mathrm{T} = E_\mathrm{I} + E_\mathrm{R}$ vào phương trình thứ hai và giải ra $E_\mathrm{R}/E_\mathrm{I}$. Sau đó $t_\mathrm{s} = 1 + r_\mathrm{s}$ cho sóng truyền qua. Kết quả là @eq:frs-s.
:::

## Sóng p

::: derivation der:frs-p (Các hệ số cho phân cực p)
Giờ ba trường nằm trong mặt phẳng tới, dọc theo các mũi tên ở @fig:frs-sp (b). Phần dọc theo bề mặt của chúng là $E\cos\theta$, nên điều kiện thứ nhất cho
$$ (E_\mathrm{I} + E_\mathrm{R})\cos\theta_1 = E_\mathrm{T}\cos\theta_2 . $$
Các trường $\mathbf{H}$ chỉ theo $+y$ với sóng tới và sóng truyền qua, và theo $-y$ với sóng phản xạ. Chúng nằm trong bề mặt, nên điều kiện thứ hai cùng với @eq:frs-h cho
$$ n_1(E_\mathrm{I} - E_\mathrm{R}) = n_2E_\mathrm{T} . $$
Phương trình thứ hai cho $E_\mathrm{T} = (n_1/n_2)(E_\mathrm{I} - E_\mathrm{R})$. Thay vào phương trình thứ nhất rồi nhân với $n_2$:
$$ n_2\cos\theta_1\,(E_\mathrm{I} + E_\mathrm{R}) = n_1\cos\theta_2\,(E_\mathrm{I} - E_\mathrm{R}) . $$
Giải ra $E_\mathrm{R}/E_\mathrm{I}$, rồi tìm $t_\mathrm{p} = (n_1/n_2)(1 - r_\mathrm{p})$. Kết quả là @eq:frs-p.
:::

Hai phép dẫn dùng cùng hai định luật, nhưng vai trò của $\mathbf{E}$ và $\mathbf{H}$ đổi chỗ cho nhau. Với ánh sáng s, các trường $\mathbf{E}$ nằm hoàn toàn trong bề mặt. Với ánh sáng p, các trường $\mathbf{H}$ nằm hoàn toàn trong bề mặt.

::: definition def:frs-fresnel-equations (Công thức Fresnel)
**Công thức Fresnel** cho hệ số phản xạ và truyền qua của trường tại mặt phân cách giữa hai vật liệu không có từ tính. Với phân cực s,
$$ r_\mathrm{s} = \frac{n_1\cos\theta_1 - n_2\cos\theta_2}{n_1\cos\theta_1 + n_2\cos\theta_2} , \qquad t_\mathrm{s} = \frac{2n_1\cos\theta_1}{n_1\cos\theta_1 + n_2\cos\theta_2} , $$ {#eq:frs-s}
và với phân cực p,
$$ r_\mathrm{p} = \frac{n_1\cos\theta_2 - n_2\cos\theta_1}{n_1\cos\theta_2 + n_2\cos\theta_1} , \qquad t_\mathrm{p} = \frac{2n_1\cos\theta_1}{n_1\cos\theta_2 + n_2\cos\theta_1} . $$ {#eq:frs-p}
Góc $\theta_2$ tìm từ định luật Snell.
:::

Fresnel viết ra các kết quả này năm 1823, trước khi có các phương trình Maxwell, và ở dạng gọn hơn [@fresnel1832]. Để tìm dạng đó, thay $n_2 = n_1\sin\theta_1/\sin\theta_2$ vào @eq:frs-s rồi khai triển. Tử số trở thành $\sin\theta_2\cos\theta_1 - \sin\theta_1\cos\theta_2$, tức sin của một hiệu. Với ánh sáng p, bước tương tự cho $\sin 2\theta_2 - \sin 2\theta_1$ chia cho $\sin 2\theta_2 + \sin 2\theta_1$, và tổng, hiệu của hai sin biến thành tích. Kết quả là
$$ r_\mathrm{s} = -\frac{\sin(\theta_1 - \theta_2)}{\sin(\theta_1 + \theta_2)} , \qquad r_\mathrm{p} = -\frac{\tan(\theta_1 - \theta_2)}{\tan(\theta_1 + \theta_2)} , $$ {#eq:frs-sine-forms}
tức là định luật sin và định luật tang của Fresnel. Định luật tang chứa điều bất ngờ. Khi $\theta_1 + \theta_2 = 90^\circ$, tang ở mẫu số tăng vô hạn, và $r_\mathrm{p} = 0$. Ở góc này, bề mặt hoàn toàn không phản xạ ánh sáng p, và nửa sau của chương sẽ xét góc đó.

## Tới vuông góc

Khi tới vuông góc, $\theta_1 = \theta_2 = 0$, mặt phẳng tới không xác định, nên trường hợp s và trường hợp p phải cho cùng kết quả. Chúng đúng là như vậy, vì các mũi tên ở @fig:frs-sp (b) đều chỉ cùng một hướng dọc theo bề mặt. Cả hai cặp công thức đều cho
$$ r = \frac{n_1 - n_2}{n_1 + n_2} , \qquad t = \frac{2n_1}{n_1 + n_2} . $$ {#eq:frs-normal}
Với ánh sáng đi từ không khí vào thủy tinh, $n_1 < n_2$ và $r$ âm. Tại bề mặt, trường phản xạ chỉ ngược với trường tới, tức pha dịch đi $180^\circ$, bằng nửa chu kì. Với ánh sáng đi từ thủy tinh ra không khí, $r$ dương và pha không đổi. Chương 7 cần sự khác biệt này để giải thích màu sắc của màng mỏng.

::: example ex:frs-normal (Thủy tinh và nước khi tới vuông góc)
Ánh sáng trong không khí chiếu dọc theo pháp tuyến lên thủy tinh có $n = 1{,}5168$ và lên nước có $n = 1{,}3334$. Tìm $r$ và $t$ cho mỗi trường hợp. Sau đó tìm chúng cho ánh sáng đi từ thủy tinh ra không khí.

*Ước lượng.* Với thủy tinh, $r \approx (1 - 1{,}5)/(1 + 1{,}5) = -0{,}2$. Vậy khoảng một phần năm trường quay trở lại, với dấu ngược lại.

*Lời giải.* Với thủy tinh, $r = -0{,}5168/2{,}5168 = -0{,}20534$ và $t = 2/2{,}5168 = 0{,}79466$. Với nước, $r = -0{,}3334/2{,}3334 = -0{,}14288$ và $t = 0{,}85712$. Từ thủy tinh ra không khí, $n_1 = 1{,}5168$ và $n_2 = 1$, nên $r' = +0{,}20534$ và $t' = 3{,}0336/2{,}5168 = 1{,}20534$.

*Kiểm tra.* Khi tới vuông góc, $t = 1 + r$ trong mỗi trường hợp, đúng như điều kiện biên thứ nhất đòi hỏi. Trường trong không khí khi ra khỏi thủy tinh lớn hơn trường trong thủy tinh, vì $t' > 1$. Điều này không vi phạm định luật bảo toàn năng lượng, như @sec:frs-energy chỉ ra.
:::

## Các hệ số theo góc tới

@fig:frs-coefficients vẽ bốn hệ số theo $\theta_1$. Từ không khí vào thủy tinh, $r_\mathrm{s}$ bắt đầu ở $-0{,}205$ và giảm tới $-1$ khi tới sát mặt. Hệ số $r_\mathrm{p}$ bắt đầu ở cùng giá trị, tăng qua không ở $56{,}6^\circ$ và đạt $+1$ khi tới sát mặt. Cả hai hệ số truyền qua đều giảm về không khi tới sát mặt. Khi đó gần như toàn bộ ánh sáng quay trở lại, như ở mặt hồ sáng chói lúc hoàng hôn.

Từ thủy tinh ra không khí, ánh sáng gặp góc giới hạn phản xạ toàn phần, bằng $41{,}2^\circ$ với loại thủy tinh này. Khi $\theta_1$ tiến gần góc đó, $\cos\theta_2$ tiến tới không, và @eq:frs-s cho $r_\mathrm{s} = 1$. Trong cùng giới hạn này $r_\mathrm{p} = -1$, vì mũi tên quy chiếu của sóng p phản xạ và sóng p tới chỉ khác hướng nhau. Dù theo cách nào, toàn bộ trường đều quay trở lại, như trong phản xạ toàn phần. Trường truyền qua tại góc giới hạn khá lớn, với $t_\mathrm{s} = 2$ và $t_\mathrm{p} = 2n_1/n_2 = 3{,}03$. Trường này chạy dọc theo bề mặt và không mang công suất qua bề mặt, như nửa sau của chương sẽ chỉ ra.

::: figure fig:frs-coefficients {fig=e3-06-coefficients width=1 interactive=frs-fresnel}
Các hệ số Fresnel theo góc tới $\theta_1$, với thủy tinh có $n = 1{,}5168$. (a) Từ không khí vào thủy tinh: $r_\mathrm{s}$ giảm từ $-0{,}205$ tới $-1$, còn $r_\mathrm{p}$ tăng qua không ở $56{,}6^\circ$ tới $+1$. Cả $t_\mathrm{s}$ và $t_\mathrm{p}$ đều giảm về không. (b) Từ thủy tinh ra không khí, tới góc giới hạn $41{,}2^\circ$: $r_\mathrm{s}$ tăng tới 1, $r_\mathrm{p}$ qua không ở $33{,}4^\circ$ rồi giảm về $-1$. Các hệ số $t_\mathrm{s}$ và $t_\mathrm{p}$ tăng tới 2 và 3,03. Trong hình động, hãy kéo góc tới và hai chiết suất. Bốn hệ số và các độ phản xạ $R_\mathrm{s}$, $R_\mathrm{p}$ sẽ thay đổi theo.
:::

::: check chk:frs-coefficients
1. Tìm $r$ và $t$ khi tới vuông góc, với ánh sáng trong không khí gặp kim cương, $n = 2{,}417$.
2. Với ánh sáng từ không khí vào thủy tinh, trường của sóng s phản xạ triệt tiêu ở góc nào?
3. Dùng @eq:frs-sine-forms để tìm $r_\mathrm{s}$ và $r_\mathrm{p}$ cho thủy tinh ở $30^\circ$, khi đó $\theta_2 = 19{,}247^\circ$.
4. Ánh sáng đi từ thủy tinh ra không khí dọc theo pháp tuyến. Trường phản xạ có đổi dấu không?
:::

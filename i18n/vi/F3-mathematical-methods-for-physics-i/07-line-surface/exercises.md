---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/exercises.md
source_hash: "d29632da"
translator: agent
reviewed_by: ""
---

## Công dọc theo một đường đi

::: exercise exr:lsi-predict-check {level=1 kind=computation}
Lấy hai trường của @fig:lsi-predict và đường tròn đơn vị $\mathbf{r}(t) = \cos t\,\hat{\mathbf{x}} + \sin t\,\hat{\mathbf{y}}$, với $t$ từ 0 đến $2\pi$. (a) Tính $\mathbf{F} \cdot \mathbf{r}'(t)$ cho trường xoáy và cho trường nguồn, và tích phân đường quanh đường tròn cho mỗi trường. (b) Tính lại các tích phân theo chiều kim đồng hồ, với $t$ từ 0 đến $-2\pi$. (c) So sánh với các dự đoán của bạn, và trả lời học sinh đó.
:::

::: exercise exr:lsi-parabola-work {level=1 kind=computation}
Cho $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}}$. (a) Tìm tích phân đường của $\mathbf{F}$ từ $(0, 0)$ đến $(1, 1)$ dọc theo parabol $y = x^2$. (b) Tìm tích phân đó dọc theo đường thẳng $y = x$. (c) Hai đáp số cho bạn biết gì về $\mathbf{F}$? Kiểm tra bằng @eq:lsi-curl-test.
:::

::: exercise exr:lsi-helix {level=2 kind=computation}
Một đường dốc xoắn ốc trong một bãi đỗ xe đi 4 vòng quanh một trục thẳng đứng, với bán kính \qty{3.0}{m}, và lên cao \qty{16}{m} (@fig:lsi-exr-helix). Một người có khối lượng \qty{60}{kg} đi từ chân lên đỉnh. (a) Viết đường dốc dưới dạng $\mathbf{r}(t)$ và tìm công của trọng lực theo @eq:lsi-parametric. So sánh với @eq:lsi-gravity-work. (b) Tìm chiều dài của đường dốc. (c) Một chiếc xe đẩy được đẩy lên đường dốc, chịu lực cản lăn \qty{15}{N} dọc theo đường đi. Tìm công của lực cản lăn.
:::

::: figure fig:lsi-exr-helix {fig=f3-07-exr-helix width=0.6}
Đường dốc xoắn ốc của @exr:lsi-helix: 4 vòng ở bán kính $r$, lên cao \qty{16}{m}. Các phần ở phía sau vẽ nét đứt.
:::

## Trường có thế

::: exercise exr:lsi-paths {level=1 kind=computation}
Các đường đi của @fig:lsi-exr-paths đi từ O $= (0, 0)$ đến P $= (2, 1)$: $C_1$ là đường thẳng, và $C_2$ đi dọc trục $x$ đến $(2, 0)$ rồi đi lên. Vòng $C_3$ đi quanh hình chữ nhật O, $(2, 0)$, P, $(0, 1)$, ngược chiều kim đồng hồ. (a) Với $\mathbf{F} = y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$, tìm tích phân đường trên $C_1$, $C_2$ và $C_3$, và tìm một thế. (b) Làm lại như vậy cho $\mathbf{G} = y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}}$. (c) Trường nào có tính độc lập với đường đi?
:::

::: figure fig:lsi-exr-paths {fig=f3-07-exr-paths width=0.7}
Các đường đi của @exr:lsi-paths, với các mũi tên của trường $\mathbf{G} = y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}}$.
:::

::: exercise exr:lsi-find-potential {level=2 kind=computation}
Cho $\mathbf{F} = (2x + y)\,\hat{\mathbf{x}} + (x + 3y^2)\,\hat{\mathbf{y}}$. (a) Thử trường này bằng @eq:lsi-curl-test. (b) Tìm thế $\varphi$ của trường, với $\varphi(0, 0) = 0$, dọc theo hai chặng như trong @ex:lsi-find-potential. (c) Tìm tích phân đường từ $(0, 0)$ đến $(1, 2)$ trên một đường đi bất kì.
:::

::: exercise exr:lsi-gradient-test {level=1 kind=computation}
Trường nào trong các trường sau là gradient? Tìm một thế cho mỗi trường là gradient. (a) $y^2\,\hat{\mathbf{x}} + 2xy\,\hat{\mathbf{y}}$. (b) $x^2\,\hat{\mathbf{x}} + y^2\,\hat{\mathbf{y}}$. (c) $y\,\hat{\mathbf{x}} + 2x\,\hat{\mathbf{y}}$. (d) $\cos y\,\hat{\mathbf{x}} - x\sin y\,\hat{\mathbf{y}}$.
:::

::: exercise exr:lsi-spring-2d {level=1 kind=computation}
Một quả bóng trên mặt bàn được giữ bằng các lò xo có thế năng cho bởi @eq:grd-spring-2d, với $k = \qty{50}{N/m}$. Quả bóng đi từ $(\qty{0.10}{m}, 0)$ đến $(0, \qty{0.20}{m})$ dọc theo một đường cong nào đó. Tìm công của các lò xo, và nói vì sao bạn không cần biết đường đi.
:::

::: exercise exr:lsi-satellite {level=2 kind=computation}
Một vệ tinh có khối lượng \qty{500}{kg} được nâng từ mặt Trái Đất, tại $r = R_\mathrm{E}$, lên $r = 2R_\mathrm{E}$, trên một đường đi vòng quanh Trái Đất. Dùng @eq:grd-gravity-potential với $GM_\mathrm{E} = \const{GM_E}$ và $R_\mathrm{E} = \const{R_E}$. (a) Tìm công của trọng lực. (b) So sánh với $mgR_\mathrm{E}$, là công nếu trọng lượng giữ nguyên như ở mặt đất, và giải thích sự khác nhau.
:::

::: exercise exr:lsi-closed-zero {level=2 kind=derivation}
Cho $\mathbf{F} = -\nabla U$, với $U$ là một hàm có các đạo hàm riêng liên tục. (a) Chứng minh rằng công của $\mathbf{F}$ dọc theo một đường đi bất kì từ A đến B là $U(\mathrm{A}) - U(\mathrm{B})$, bằng quy tắc đạo hàm hàm hợp. (b) Chứng minh rằng công quanh một đường đi kín bất kì bằng không. (c) Dùng (b) để chứng minh rằng lực ma sát không có dạng $-\nabla U$.
:::

## Lưu số

::: exercise exr:lsi-shear {level=2 kind=computation}
Gần bờ một con sông, nước chảy dọc theo bờ với tốc độ $v = ky$, với $y$ là khoảng cách tới bờ và $k = \qty{0.20}{s^{-1}}$ (@fig:lsi-exr-shear). (a) Tìm lưu số quanh một vòng vuông cạnh \qty{2.0}{m} đặt trên bờ, ngược chiều kim đồng hồ. (b) Lưu số đó là do cạnh nào? (c) Một bánh xe cánh gạt nhỏ đặt trong dòng chảy này có quay không, và quay theo chiều nào? Dùng tỉ số của @sec:lsi-circulation.
:::

::: figure fig:lsi-exr-shear {fig=f3-07-exr-shear width=0.6}
Dòng chảy gần bờ sông của @exr:lsi-shear, nhanh hơn ở xa bờ, và một vòng vuông trên bờ.
:::

::: exercise exr:lsi-wire-square {level=2 kind=computation}
Một dây dẫn dài mang dòng điện \qty{5.0}{A} đi ra khỏi trang giấy, qua tâm của một vòng vuông có nửa cạnh $d$ (@fig:lsi-exr-wire-square). (a) Tìm tích phân đường của $\mathbf{B}$ dọc theo một cạnh, theo @eq:lsi-parametric với trường của @eq:lsi-wire-b. (b) Tìm lưu số quanh cả hình vuông, và so sánh với @eq:lsi-ampere. (c) Đáp số có phụ thuộc vào $d$ không?
:::

::: figure fig:lsi-exr-wire-square {fig=f3-07-exr-wire-square width=0.6}
Một vòng vuông quanh một dây dẫn dài có dòng điện đi ra khỏi trang giấy, cho @exr:lsi-wire-square. Các đường tròn màu xám là các đường sức.
:::

::: exercise exr:lsi-wire-any-circle {level=2 kind=derivation}
Cho $\mathbf{F}$ là trường của @eq:lsi-wire-field. (a) Chứng minh rằng lưu số của trường quanh đường tròn bán kính $R$ có tâm tại gốc tọa độ bằng $2\pi$ với mọi $R > 0$. (b) Chứng minh rằng lưu số của trường quanh một đường tròn bất kì không bao quanh gốc tọa độ bằng không, nhờ góc cực của @ex:lsi-wire-test. (c) Giải thích vì sao trường này thỏa mãn @eq:lsi-curl-test mà vẫn không có thế trên mặt phẳng bỏ đi gốc tọa độ.
:::

## Thông lượng

::: exercise exr:lsi-cube {level=2 kind=computation}
Một hình lập phương cạnh $a = \qty{0.10}{m}$ có một đỉnh tại gốc tọa độ và các cạnh dọc theo các trục (@fig:lsi-exr-cube). Điện trường là $\mathbf{E} = (E_0 x/a)\,\hat{\mathbf{x}}$ với $E_0 = \qty{200}{N/C}$. (a) Tìm thông lượng đi ra qua mỗi mặt trong sáu mặt. (b) Tìm tổng thông lượng đi ra khỏi hình lập phương. (c) Tìm tổng thông lượng của một trường đều qua hình lập phương, và giải thích đáp số.
:::

::: figure fig:lsi-exr-cube {fig=f3-07-exr-cube width=0.6}
Hình lập phương của @exr:lsi-cube trong một trường dọc theo $x$ tăng theo $x$.
:::

::: exercise exr:lsi-panel {level=2 kind=computation}
Ánh sáng mặt trời mang \qty{1000}{W/m^2} tới một mặt hướng về phía mặt trời (một giá trị mô hình cho một ngày trời quang). Mặt trời ở độ cao $50^\circ$ so với đường chân trời. Một tấm pin mặt trời diện tích \qty{1.6}{m^2} nghiêng $30^\circ$ so với mặt đất, về phía mặt trời (@fig:lsi-exr-panel). (a) Tìm công suất tới tấm pin dưới dạng một thông lượng. (b) Tìm công suất nếu tấm pin nằm phẳng. (c) Tìm góc nghiêng tốt nhất, và công suất ở góc nghiêng đó.
:::

::: figure fig:lsi-exr-panel {fig=f3-07-exr-panel width=0.6}
Một tấm pin mặt trời nhìn từ bên cạnh, nghiêng về phía mặt trời, với pháp tuyến $\hat{\mathbf{n}}$, cho @exr:lsi-panel.
:::

::: exercise exr:lsi-pipe {level=2 kind=computation}
Nước chảy chậm qua một ống tròn bán kính $a = \qty{1.0}{cm}$. Tốc độ là $v = v_0\,(1 - s^2/a^2)$, với $s$ là khoảng cách tới trục và $v_0 = \qty{0.40}{m/s}$. (a) Tìm thể tích đi qua một tiết diện mỗi giây, với phần tử diện tích của một hình tròn trong tọa độ cực. (b) Đổi kết quả ra lít mỗi phút. (c) Tìm tốc độ trung bình, và so sánh với $v_0$.
:::

::: exercise exr:lsi-windscreen {level=2 kind=estimation}
Mưa \qty{10}{mm/h} rơi với tốc độ \qty{6.0}{m/s}. Một ô tô có kính chắn gió diện tích \qty{1.0}{m^2} nghiêng về phía sau $60^\circ$ so với phương thẳng đứng. (a) Ước tính lượng nước rơi lên kính chắn gió mỗi giờ khi xe đỗ. (b) Ước tính lượng nước này khi xe chạy \qty{25}{m/s}, với @eq:lsi-umbrella. (c) Vì sao cần gạt nước cần một chế độ nhanh hơn trên đường cao tốc?
:::

## Mặt cong và mặt kín

::: exercise exr:lsi-dome {level=2 kind=computation}
Một nửa mặt cầu bán kính $R = \qty{0.20}{m}$ đứng trên một đáy phẳng trong một trường đều $\mathbf{E} = E_0\,\hat{\mathbf{z}}$ với $E_0 = \qty{150}{N/C}$ (@fig:lsi-exr-dome). (a) Tìm thông lượng đi ra qua mái vòm với @eq:lsi-sphere-area. (b) Tìm thông lượng đi ra qua đáy. (c) Tìm tổng, và giải thích kết quả bằng @eq:lsi-gauss.
:::

::: figure fig:lsi-exr-dome {fig=f3-07-exr-dome width=0.6}
Mặt cắt của mái vòm của @exr:lsi-dome, trong một trường đều hướng lên, với các pháp tuyến hướng ra ngoài.
:::

::: exercise exr:lsi-cube-face {level=1 kind=computation}
Một điện tích \qty{2.0}{nC} nằm ở tâm của một hình lập phương. (a) Tìm thông lượng qua cả hình lập phương và qua một mặt. (b) Điện tích dịch ra xa tâm một chút, vẫn ở bên trong. Đáp số nào trong hai đáp số thay đổi?
:::

::: exercise exr:lsi-line-charge {level=2 kind=computation}
Một dây thẳng dài mang điện tích $\lambda = \qty{5.0}{nC/m}$. Trường của nó hướng ra xa dây với độ lớn $E = \lambda/(2\pi\varepsilon_0 s)$. (a) Tìm thông lượng qua mặt bên của một hình trụ bán kính $s$ và chiều dài $L = \qty{0.50}{m}$ bao quanh dây, với @eq:lsi-cylinder-area. (b) Tìm thông lượng qua hai đáy phẳng của hình trụ. (c) So sánh tổng với @eq:lsi-gauss, và nói vì sao tổng không phụ thuộc vào $s$.
:::

::: exercise exr:lsi-sphere-flux {level=3 kind=derivation}
Cho $\mathbf{F} = \mathbf{r}/r^3 = \hat{\mathbf{r}}/r^2$. (a) Chứng minh rằng thông lượng của $\mathbf{F}$ đi ra khỏi một mặt cầu bất kì có tâm tại gốc tọa độ bằng $4\pi$. (b) Chứng minh rằng thông lượng qua mảnh của @eq:lsi-sphere-area là góc khối $\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$ của mảnh đó. (c) Dùng (b) để giải thích vì sao thông lượng đi ra khỏi một hình lập phương bao quanh gốc tọa độ cũng bằng $4\pi$.
:::

## Đường đi từ dữ liệu

::: exercise exr:lsi-track {level=2 kind=data}
Một vết đường đi mô phỏng ngắn có sáu điểm định vị, dưới dạng $(x, y, h)$ tính bằng mét: $(0, 0, 12{,}0)$, $(40, 10, 15{,}5)$, $(75, 35, 21{,}0)$, $(100, 70, 26{,}5)$, $(130, 95, 30{,}0)$ và $(170, 110, 33{,}0)$. (a) Tìm chiều dài trên bản đồ và chiều dài dọc theo mặt đất. (b) Tìm độ lên cao và công của trọng lực lên một người đi bộ có khối lượng \qty{70}{kg}. (c) Mỗi điểm định vị có một sai số mô phỏng khoảng \qty{3}{m} trên bản đồ. Ước tính sai số đó làm chiều dài thay đổi bao nhiêu, với @eq:lsi-length-bias.
:::

::: exercise exr:lsi-climb {level=1 kind=context}
Một ứng dụng chạy bộ nói rằng một buổi chạy lên cao tổng cộng \qty{410}{m}, và điểm xuất phát và điểm kết thúc ở cùng một chỗ. Một ứng dụng thứ hai, trên cùng buổi chạy đó, nói \qty{365}{m}. (a) Công của trọng lực lên người chạy trong cả buổi chạy là bao nhiêu? (b) Vì sao hai ứng dụng có thể không khớp nhau về tổng độ cao leo được? (c) Ứng dụng nào có lẽ làm trơn các độ cao nhiều hơn?
:::

## Bài thực hành trên ngọn đồi

::: exercise exr:lsi-lab-heights {level=2 kind=data}
Dùng các số đọc $p$ của bảng trong @lab:lsi-two-routes, với $\rho = \qty{1.147}{kg/m^3}$ và $g = \const{g}$. (a) Tìm độ trôi từ số đọc đầu tiên và số đọc cuối cùng ở A, và trừ nó khỏi mỗi số đọc. Khi đó số đọc thứ hai tại A lệch bao nhiêu so với số đọc đầu tiên? (b) Tìm độ cao của B so với A theo các bậc thang và theo lối đi, và công của trọng lực lên một người đi bộ \qty{60}{kg} trong mỗi lần leo. (c) Mỗi giá trị trung bình có sai số ngẫu nhiên \qty{0.8}{Pa}. Tìm độ bất định của hiệu giữa hai độ cao của B, và cho biết hiệu đó có thật không. (d) Tìm tổng độ cao leo được trên lối đi, tức là tổng của các đoạn lên giữa các lần dừng, và so sánh với độ lên cao từ A đến B.
:::

::: exercise exr:lsi-lab-noise {level=1 kind=estimation}
Trong @lab:lsi-two-routes, mỗi áp suất trung bình có sai số ngẫu nhiên \qty{0.8}{Pa}, và $\rho g = \qty{11.25}{Pa/m}$. (a) Tìm độ bất định của một độ cao từ một số đọc ở B và một số đọc ở A. (b) Hiệu của hai độ cao của B có độ bất định \qty{0.11}{m} với một cặp lần leo. Bạn cần bao nhiêu cặp lần leo để thấy một hiệu \qty{1}{cm}? (c) Một cơn gió giật \qty{3.0}{m/s} thổi vào điện thoại có thể làm số đọc thay đổi đến khoảng $\tfrac12 \rho v^2$. Mức thay đổi đó ứng với độ cao bao nhiêu?
:::

::: exercise exr:lsi-lab-drag {level=2 kind=context}
Một người chạy \qty{60}{kg} tập luyện trên ngọn đồi của @lab:lsi-two-routes với tốc độ đều \qty{3.0}{m/s} trong không khí đứng yên. Lực cản của không khí là $F = \tfrac12 \rho C_d A\,v^2$, ngược với chuyển động, với $C_d A = \qty{0.24}{m^2}$ và $\rho = \qty{1.147}{kg/m^3}$. (a) Tìm lực cản. (b) Tìm công của lực cản và công của trọng lực lên người chạy khi lên theo các bậc thang, \qty{62}{m}, và khi lên theo lối đi, \qty{360}{m}, tới đỉnh cao hơn \qty{24.0}{m}. (c) Tìm hai công đó cho một lần chạy lên theo lối đi rồi xuống lại theo lối đi. (d) Lực nào trong hai lực có thế?
:::

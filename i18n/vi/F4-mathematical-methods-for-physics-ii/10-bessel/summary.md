---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/summary.md
source_hash: "d5790c0c"
translator: agent
reviewed_by: ""
---

- Mặt trống là một màng có lực căng $S$ trên một đơn vị chiều dài và khối lượng $\sigma$ trên một đơn vị diện tích. Sóng trên nó tuân theo $u_{tt} = c^2\nabla^2u$ với $c = \sqrt{S/\sigma}$.
- Mặt trống bị ấn ở tâm lõm xuống theo hàm lôgarit, $u = (F/2\pi S)\ln(r/a)$. Một lực ấn \qty{10}{N} làm mặt trống bán kính \qty{15}{cm} lõm \qty{2.3}{mm} tại \qty{8}{mm} cho $S = \qty{2.0e3}{N/m}$ và, với \qty{0.26}{kg/m^2}, $c = \qty{88}{m/s}$.
- Trong tọa độ cực, phương trình Helmholtz tách biến được. Phần theo góc là $\cos n\varphi$ hoặc $\sin n\varphi$ với $n$ nguyên, vì mặt trống khép kín quanh tâm. Phần theo bán kính thỏa mãn phương trình Bessel, $x^2y'' + xy' + (x^2 - n^2)y = 0$, một bài toán Sturm-Liouville với hàm trọng $r$.
- Nghiệm hữu hạn ở tâm là $J_n(x) = \sum(-1)^j(x/2)^{2j+n}/\bigl(j!\,(j + n)!\bigr)$. Thay giai thừa bằng hàm gamma thì công thức đúng cho mọi cấp. Năm số hạng cho $J_0(1) = 0{,}765198$.
- Sợi xích treo của Chương 8 là $J_0$: chuỗi $S(z)$ của nó là $J_0(2\sqrt{z})$.
- Nghiệm thứ hai $Y_n$ vô hạn ở tâm. Mặt trống không thủng lỗ chỉ dùng $J_n$; vành khăn cần cả hai.
- Ở xa tâm $J_n(x) \approx \sqrt{2/(\pi x)}\cos(x - n\pi/2 - \pi/4)$. Biên độ giảm như $1/\sqrt{x}$, vì một gợn sóng trải năng lượng của nó quanh một vòng ngày càng lớn. Với $J_0$, dạng này sai chưa tới \qty{2}{\%} tại $x = 1$.
- Các không điểm $j_{n,k}$ giãn dần ra tới khoảng cách $\pi$; ở xa chúng nằm gần $(k + n/2 - 1/4)\pi$. Các không điểm đầu của $J_0$ là $2{,}4048$, $5{,}5201$ và $8{,}6537$.
- Các mode của một mặt trống bán kính $a$ là $J_n(j_{n,k}r/a)\cos n\varphi$, với $f_{n,k} = j_{n,k}c/(2\pi a)$. Các tỉ số $1$, $1{,}593$, $2{,}136$, $2{,}295$ của chúng không phải số nguyên, nên một mặt trống lí tưởng không có cao độ rõ.
- Mode $(n, k)$ có $n$ đường kính nút và $k - 1$ đường tròn nút. Mode $(0, 2)$ đứng yên trên đường tròn ở $0{,}436\,a$.
- Một cú gõ gọn tại $\mathbf{r}_0$ cho mỗi mode một năng lượng $\psi(\mathbf{r}_0)^2/\int\psi^2\,\mathrm{d}A$. Gõ ở tâm chỉ nuôi các mode $n = 0$; gõ lên một đường nút thì mode ấy im lặng.
- Ở trống định âm (timpani), không khí chuyển động cùng mặt trống và hạ các mode thấp nhiều nhất, đưa $(1, 1)$, $(2, 1)$ và $(3, 1)$ tới gần $2 : 3 : 4$.
- Một hình trụ dài bắt đầu ở một nhiệt độ, với bề mặt giữ cố định, tiến về cân bằng theo $\sum 2J_0(j_{0,k}r/a)e^{-Dj_{0,k}^2t/a^2}/\bigl(j_{0,k}J_1(j_{0,k})\bigr)$. Một lon rộng \qty{7.4}{cm}, rót đầy ở \qty{70}{°C} và giữ ở \qty{121}{°C}, có tâm đạt \qty{115}{°C} sau \qty{69}{min}; hai đầu lon rút thời gian này xuống \qty{63}{min}.
- Bên trong một quả cầu, phần theo bán kính là một hàm Bessel cầu, $j_\ell(x) = \sqrt{\pi/2x}\,J_{\ell + 1/2}(x)$, với $j_0 = \sin x/x$. Ở xa, $j_\ell$ giảm như $1/x$, và khoảng cách giữa các không điểm của nó gần bằng $\pi$.
- Không khí trong một quả cầu thành cứng ngân ở $f_{\ell,k} = z_{\ell,k}c/(2\pi a)$, với $j_\ell'(z_{\ell,k}) = 0$. Các nghiệm thấp nhất là $2{,}0816$ cho $\ell = 1$, $3{,}3421$ cho $\ell = 2$ và $4{,}4934$ cho $\ell = 0$. Vậy mode không khí dồn qua lại từ bên này sang bên kia là thấp nhất, còn mode thở cao hơn nó hơn một quãng tám.
- Một quả bóng rổ có bán kính trong \qty{11.6}{cm} cho \qty{980}{Hz}, \qty{1573}{Hz} và \qty{2115}{Hz}, lệch không quá \qty{2}{\%} so với các giá trị đo \qty{963}{Hz}, \qty{1565}{Hz} và \qty{2111}{Hz}.
- Ánh sáng qua một lỗ tròn đường kính $D$ tạo ra hình nhiễu xạ Airy $I = I_0\bigl(2J_1(v)/v\bigr)^2$, với $v = \pi D\sin\theta/\lambda$. Tích phân quanh mỗi vòng của lỗ cho $J_0$, rồi tích phân theo bán kính cho $J_1$.
- Vòng tối đầu tiên nằm ở $\sin\theta_1 = 1{,}22\,\lambda/D$, ứng với không điểm $3{,}8317$ của $J_1$. Vòng sáng đầu tiên chỉ sáng bằng \qty{1.75}{\%} ở tâm, và \qty{83.8}{\%} ánh sáng rơi vào bên trong vòng tối đầu tiên.
- Theo quy tắc Rayleigh, hai điểm được thấy tách nhau ở góc $\theta_1$; khi đó tổng của chúng võng xuống \qty{73.5}{\%} giữa hai đỉnh. Đồng tử rộng \qty{3}{mm} cho \qty{0.77}{′}, và một gương \qty{20}{cm} cho \qty{0.69}{″}. Trên mặt đất, không khí làm nhòe một ngôi sao tới khoảng \qty{1}{″}, nên phóng đại thêm không cho thêm chi tiết.
- Trong bài thực hành, một điện thoại ghi tiếng ngân của một trống khung. Gõ ở tâm chỉ nuôi các mode có $n = 0$, gõ ở nửa bán kính nuôi tất cả, còn một đầu ngón tay đặt ở tâm làm tắt các mode có $n = 0$. Nhờ vậy các đỉnh tách thành hai họ.
- Không khí chuyển động cùng một mặt trống thật, trong một lớp dày chừng $1/q$ ở mỗi phía, với $q = j_{n,k}/a$. Nó cộng chừng $2\rho_\mathrm{air}a/j_{n,k}$ vào khối lượng trên mỗi đơn vị diện tích và hạ các mode sóng dài nhiều nhất. Tỉ số lí tưởng từ $(1, 1)$ tới $(4, 1)$ là $1 : 1{,}340 : 1{,}665 : 1{,}980$. Một trống khung rộng \qty{40}{cm} với lớp da \qty{0.50}{kg/m^2} sẽ cho chừng $1 : 1{,}38 : 1{,}74 : 2{,}09$, cao hơn vài phần trăm. Một trống định âm, chịu tải của chiếc nồi, đo được $1 : 1{,}50 : 1{,}98 : 2{,}44$, gần một dãy điều hòa.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a$ | bán kính của mặt trống, của lon hoặc của quả bóng | @sec:bsl-cylinder |
| $r$ | khoảng cách từ tâm | @sec:bsl-cylinder |
| $\varphi$ | góc tính từ một đường cố định quanh tâm | @sec:bsl-cylinder |
| $S$ | lực căng của màng, lực trên một đơn vị chiều dài | @sec:bsl-cylinder |
| $\sigma$ | khối lượng trên một đơn vị diện tích của màng | @sec:bsl-cylinder |
| $u$ | độ dịch chuyển của màng khỏi mặt phẳng của nó | @sec:bsl-cylinder |
| $c$ | tốc độ của sóng trên màng, hoặc của âm thanh | @sec:bsl-cylinder |
| $\omega$ | tần số góc của một mode | @sec:bsl-cylinder |
| $k$ | số sóng $\omega/c$ của một mode, hoặc số thứ tự của một không điểm | @sec:bsl-cylinder |
| $\lambda$ | giá trị riêng $k^2$ của phương trình theo bán kính, hoặc bước sóng | @sec:bsl-cylinder |
| $D$ | hệ số khuếch tán, hoặc đường kính của lỗ tròn | @sec:bsl-cylinder |
| $R(r)$ | phần theo bán kính của một mode | @sec:bsl-cylinder |
| $\Phi(\varphi)$ | phần theo góc của một mode | @sec:bsl-cylinder |
| $n$ | cấp của hàm Bessel, số đường kính nút | @sec:bsl-cylinder |
| $J_n$ | hàm Bessel cấp $n$ | @sec:bsl-functions |
| $\Gamma(s)$ | hàm gamma | @sec:bsl-functions |
| $Y_n$ | hàm Bessel loại hai | @sec:bsl-functions |
| $j_{n,k}$ | không điểm dương thứ $k$ của $J_n$ | @sec:bsl-functions |
| $f_{n,k}$ | tần số $j_{n,k}c/2\pi a$ của mode $(n, k)$ của mặt trống | @sec:bsl-drum |
| $\theta$ | mức thấp hơn nhiệt độ bề mặt, hoặc một góc | @sec:bsl-chain-cylinder |
| $\theta_0$ | độ chênh nhiệt độ ban đầu, như nhau ở mọi chỗ | @sec:bsl-chain-cylinder |
| $p$ | áp suất của âm thanh trong không khí | @sec:bsl-spherical |
| $\ell$ | bậc của hàm điều hòa cầu, cấp của $j_\ell$ | @sec:bsl-spherical |
| $j_\ell$ | hàm Bessel cầu cấp $\ell$ | @sec:bsl-spherical |
| $z_{\ell,k}$ | không điểm thứ $k$ của $j_\ell'$ | @sec:bsl-spherical |
| $R$ | bán kính của lỗ tròn | @sec:bsl-airy |
| $I(\theta)$ | độ sáng của hình nhiễu xạ Airy tại góc $\theta$ | @sec:bsl-airy |
| $v$ | góc đã đổi thang $kR\sin\theta$ của hình nhiễu xạ Airy | @sec:bsl-airy |
| $\theta_1$ | góc của vân tối đầu tiên, giới hạn phân giải Airy | @sec:bsl-airy |
| $\sigma_\mathrm{air}$ | khối lượng trên một đơn vị diện tích mà không khí chuyển động thêm vào mặt trống | @sec:bsl-drum-lab |

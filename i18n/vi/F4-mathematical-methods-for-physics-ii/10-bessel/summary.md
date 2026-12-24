---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/summary.md
source_hash: "8e70f94a"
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
- Ở trống timpani, không khí chuyển động cùng mặt trống và hạ các mode thấp nhiều nhất, đưa $(1, 1)$, $(2, 1)$ và $(3, 1)$ tới gần $2 : 3 : 4$.
- Một hình trụ dài bắt đầu ở một nhiệt độ, với bề mặt giữ cố định, tiến về cân bằng theo $\sum 2J_0(j_{0,k}r/a)e^{-Dj_{0,k}^2t/a^2}/\bigl(j_{0,k}J_1(j_{0,k})\bigr)$. Một lon rộng \qty{7.4}{cm}, rót đầy ở \qty{70}{°C} và giữ ở \qty{121}{°C}, có tâm đạt \qty{115}{°C} sau \qty{69}{min}; hai đầu lon rút thời gian này xuống \qty{63}{min}.

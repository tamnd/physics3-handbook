---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/summary.md
source_hash: "97f18569"
translator: agent
reviewed_by: ""
---

- Một vectơ riêng của một ma trận là một phương mà ma trận không làm quay: $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, với trị riêng $\lambda$. Các trị riêng là nghiệm của phương trình đặc trưng $\det(\mathsf{A} - \lambda\mathsf{I}) = 0$. Với một ma trận 2 × 2, phương trình đó là $\lambda^2 - (\operatorname{tr}\mathsf{A})\lambda + \det\mathsf{A} = 0$. Tấm cao su $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ có các trị riêng 3 và 1, theo các phương $(1, 1)$ và $(1, -1)$. Một phép quay có các trị riêng phức $\mathrm{e}^{\pm i\theta}$ và không có vectơ riêng thực.
- Các khối lượng liên kết với nhau tuân theo $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$. Một mode chuẩn $\mathbf{a}\cos(\omega t)$ đòi hỏi $\mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a}$, và dạng mode $\mathbf{a}$ là một vectơ riêng. Phần tử $K_{ij}$ là lực tác dụng lên phần $i$, lấy với dấu trừ, khi phần $j$ dịch chuyển một đơn vị độ dài.
- Hai xe \qty{0.50}{kg} và ba lò xo \qty{20}{N/m} có các mode $(1, 1)$ ở \qty{1.01}{Hz} và $(1, -1)$ ở \qty{1.74}{Hz}. Với mọi cách thả, chuyển động đều là tổng các mode, mỗi mode có tần số riêng.
- Hai con lắc dài \qty{0.50}{m} nối với nhau bằng một lò xo \qty{0.10}{N/m} có các mode cách nhau \qty{0.11}{rad/s}. Năng lượng của chúng chuyển qua lại theo phách với chu kì \qty{56.4}{s}.
- Một ma trận đối xứng thực có các trị riêng thực và các vectơ riêng vuông góc với nhau. Nó bằng $\mathsf{Q}\mathsf{\Lambda}\mathsf{Q}^\mathsf{T}$: một phép quay, một phép giãn dọc theo các trục, và một phép quay ngược lại. Trong các tọa độ chuẩn, năng lượng không có số hạng chéo, và mỗi mode là một dao động tử riêng. Các trị riêng gần nhau cho hiện tượng tránh giao cắt, và các vectơ riêng quay nhanh khi ma trận thay đổi.
- Tòa tháp ba tầng \qty{0.200}{kg} trên các tầng cột \qty{800}{N/m} có $\lambda^3 - 5\lambda^2 + 6\lambda - 1 = 0$, các trị riêng 0,198; 1,555 và 3,247, và các mode 4,48; 12,55 và \qty{18.14}{Hz}, theo tỉ số $1 : 2{,}80 : 4{,}05$. Mode $j$ đổi dấu $j - 1$ lần từ chân lên đỉnh tòa tháp. Với các khối lượng không bằng nhau, ma trận có trọng số khối lượng $\mathsf{M}^{-1/2}\mathsf{K}\mathsf{M}^{-1/2}$ là đối xứng, và các dạng mode thỏa mãn $\mathbf{a}_i^\mathsf{T}\mathsf{M}\mathbf{a}_j = 0$.
- Cacbon điôxit trên một đường thẳng có một mode không, chuyển động trượt của cả phân tử, và hai dao động co giãn. Các dao động co giãn ở 1333 và \qty{2349}{cm^-1} cho liên kết $k = \qty{1418}{N/m}$ và một lò xo giữa hai nguyên tử oxy $k' = 0{,}090k$. Dao động uốn ở \qty{667}{cm^-1} là một chuyển động vuông góc với đường thẳng, nằm ngoài mô hình.
- Tenxơ quán tính là đối xứng. Các vectơ riêng của nó là các trục quán tính chính: khi vật quay quanh một trục như vậy, $\mathbf{L}$ cùng phương với $\boldsymbol{\omega}$. Một tấm phẳng \qty{0.30}{m} nhân \qty{0.20}{m}, nặng \qty{1.0}{kg}, quay quanh góc của nó có các mômen quán tính chính \qty{0.00451}{kg m^2} và \qty{0.03883}{kg m^2}, với một trục hợp với cạnh dài góc $30{,}5^\circ$.
- Để kiểm tra các trị riêng, hãy xem tổng của chúng có bằng vết và tích của chúng có bằng định thức không. Thương Rayleigh của mọi dạng đều ít nhất bằng $\omega_1^2$: dạng thẳng cho \qty{4.66}{Hz} với tòa tháp, cao hơn mode thấp nhất \qty{4}{\%}.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{v}$ | một vectơ riêng | @sec:eig-directions |
| $\lambda$ | một trị riêng | @sec:eig-directions |
| $\mathsf{I}$ | ma trận đơn vị, hoặc tenxơ quán tính của một vật | @sec:eig-directions |
| $\operatorname{tr}\mathsf{A}$ | vết, tổng các phần tử đường chéo | @sec:eig-directions |
| $\mathsf{K}$ | ma trận độ cứng | @sec:eig-two-masses |
| $\mathsf{M}$ | ma trận khối lượng | @sec:eig-two-masses |
| $\mathbf{a}$ | một dạng mode | @sec:eig-two-masses |
| $\omega$ | tần số góc của một mode | @sec:eig-two-masses |
| $T_\mathrm{b}$ | chu kì phách | @sec:eig-two-masses |
| $\mathsf{Q}$ | ma trận trực giao của các vectơ riêng đơn vị | @sec:eig-symmetric |
| $\mathsf{\Lambda}$ | ma trận đường chéo của các trị riêng | @sec:eig-symmetric |
| $q_i$ | một tọa độ chuẩn | @sec:eig-symmetric |
| $\delta$, $c$ | độ lệch và độ liên kết của hai dao động tử | @sec:eig-symmetric |
| $k'$ | lò xo giữa các nguyên tử oxy của CO$_2$ | @sec:eig-molecules |
| $\tilde\nu$ | một số sóng | @sec:eig-molecules |
| $R(\mathbf{x})$ | thương Rayleigh | @sec:eig-checks |

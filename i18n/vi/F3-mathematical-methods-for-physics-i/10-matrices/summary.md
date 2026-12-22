---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/10-matrices/summary.md
source_hash: "c9d54be5"
translator: agent
reviewed_by: ""
---

- Quy tắc nút và quy tắc vòng cho các phương trình tuyến tính theo các dòng điện của một mạch điện. Với một dòng điện vòng cho mỗi mạch vòng, quy tắc nút tự được thỏa mãn, và mỗi mạch vòng cho một phương trình. Đây là phương pháp dòng điện vòng.
- Một hệ phương trình tuyến tính là $\mathsf{A}\mathbf{x} = \mathbf{b}$, với ma trận $\mathsf{A}$ gồm các số đứng trước các ẩn. Với một mạch điện, $A_{kk}$ là tổng các điện trở quanh mạch vòng $k$, và $A_{jk}$ là số đối của điện trở mà hai mạch vòng $j$ và $k$ dùng chung. Ma trận này đối xứng.
- Hai mạch vòng với \qty{1.0}{kΩ}, \qty{2.0}{kΩ} và \qty{3.0}{kΩ}, một nguồn \qty{9.0}{V} và một nguồn \qty{1.5}{V} có các dòng điện vòng \qty{3.68}{mA} và \qty{1.91}{mA}. Mỗi phương trình hai ẩn là một đường thẳng, và nghiệm là điểm mà các đường thẳng cắt nhau.
- Phép khử Gauss cộng các bội của một hàng chứa phần tử trụ vào các hàng bên dưới nó, cho tới khi ma trận có dạng tam giác. Sau đó phép thế ngược cho các ẩn từ hàng cuối lên. Mạch hình thang ba mạch vòng cho các phần tử trụ 4, 4 và 5, và các dòng điện vòng \qty{2.93}{mA}, \qty{1.35}{mA} và \qty{0.45}{mA}.
- Hãy kiểm tra một nghiệm bằng phần dư $\mathbf{b} - \mathsf{A}\mathbf{x}$ của nó, với ma trận ban đầu. Một chương trình đổi chỗ các hàng để lấy phần tử trụ lớn nhất của mỗi cột, đó là chọn trụ một phần. Với $n$ ẩn, phép khử cần khoảng $n^3/3$ phép nhân.
- Một ma trận là một ánh xạ: $\mathsf{A}\mathbf{x}$ là một tổ hợp tuyến tính của các cột của $\mathsf{A}$, và các cột là ảnh của các trục. Tích $\mathsf{A}\mathsf{B}$ có nghĩa là "trước hết $\mathsf{B}$, sau đó $\mathsf{A}$", và nói chung $\mathsf{A}\mathsf{B}$ khác $\mathsf{B}\mathsf{A}$.
- Một ma trận quay có $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{I}$, nên nó giữ nguyên độ dài và góc, và ma trận nghịch đảo của nó là ma trận chuyển vị của nó. Một phép quay $30^\circ$ đưa $(3{,}0; 4{,}0)$ tới $(0{,}598; 4{,}964)$, lại có độ dài 5. Trong không gian, thứ tự của hai phép quay là quan trọng.
- Định thức là hệ số mà một ánh xạ làm thay đổi diện tích hay thể tích, với một dấu trừ khi có lật. Trong hai chiều, $\det \mathsf{A} = ad - bc$. Định thức của một tích là tích các định thức, và định thức là tích các phần tử trụ.
- Một hệ vuông có đúng một nghiệm khi và chỉ khi $\det \mathsf{A}$ khác không. Quy tắc Cramer cho mỗi ẩn dưới dạng tỉ số của hai định thức, nhưng phép khử nhanh hơn khi có nhiều hơn ba ẩn.
- Một giàn cho một phương trình cân bằng lực theo $x$ và một theo $y$ tại mỗi khớp. Giàn ba thanh với một tải \qty{10}{kN} có các lực trong thanh \qty{-9.01}{kN}, \qty{-5.59}{kN} và \qty{5.00}{kN}. Định thức bằng không nghĩa là một cơ cấu không thể chịu tải.
- Đường thẳng bình phương tối thiểu là nghiệm của hệ phương trình chuẩn $\mathsf{X}^\mathsf{T}\mathsf{X}\,\mathbf{p} = \mathsf{X}^\mathsf{T}\mathbf{y}$. Khí cacbon điôxit ở Mauna Loa từ 1990 tới 2020 cho hệ số góc \qty{2.01}{µmol/mol} mỗi năm, và đường cong trong các phần dư cho thấy mức tăng ngày càng nhanh hơn.
- Số điều kiện $\kappa = \sigma_\mathrm{max}/\sigma_\mathrm{min}$ chặn trên mức một sai số tương đối của dữ liệu tăng lên trong nghiệm. Hai đường thẳng gần song song cho $\kappa = 402$, và một thay đổi 1 phần trăm của dữ liệu dời nghiệm đi 201 phần trăm. Một phần dư nhỏ không chứng tỏ một nghiệm tốt. Hãy lấy điểm giữa của dữ liệu làm gốc của một phép khớp.
- Trong @lab:mtx-network, các số đọc mô phỏng của một đồng hồ vạn năng khớp với hệ của mạng điện mở đầu trong phạm vi 0,6 phần trăm, khi hệ có các điện trở đo được và cục pin khi có tải. Với các giá trị ghi, dòng điện trong $R_8$, hiệu của hai dòng điện vòng khoảng \qty{4.6}{mA}, lệch 10 phần trăm.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{E}$ | suất điện động của một nguồn | @sec:mtx-circuits |
| $I_k$ | dòng điện vòng của mạch vòng $k$ | @sec:mtx-circuits |
| $\mathsf{A}$ | một ma trận | @sec:mtx-circuits |
| $A_{ij}$ | phần tử của $\mathsf{A}$ ở hàng $i$ và cột $j$ | @sec:mtx-circuits |
| $\mathbf{x}$ | cột các ẩn | @sec:mtx-circuits |
| $\mathbf{b}$ | cột dữ liệu | @sec:mtx-circuits |
| $\mathbf{r}$ | phần dư, $\mathbf{b} - \mathsf{A}\mathbf{x}$ | @sec:mtx-elimination |
| $\mathbf{a}_j$ | cột $j$ của một ma trận | @sec:mtx-matrices |
| $\mathsf{R}(\theta)$ | phép quay một góc $\theta$ | @sec:mtx-matrices |
| $\mathsf{A}^\mathsf{T}$ | ma trận chuyển vị của $\mathsf{A}$ | @sec:mtx-matrices |
| $\mathsf{I}$ | ma trận đơn vị | @sec:mtx-matrices |
| $\mathsf{A}^{-1}$ | ma trận nghịch đảo của $\mathsf{A}$ | @sec:mtx-matrices |
| $\det \mathsf{A}$ | định thức của $\mathsf{A}$ | @sec:mtx-determinant |
| $T$ | lực của một thanh, dương khi là lực căng | @sec:mtx-structures |
| $\mathsf{X}$ | ma trận của một phép khớp, với các hàng $(1, x_i)$ | @sec:mtx-structures |
| $\sigma_\mathrm{max}$ | hệ số kéo giãn lớn nhất của một ma trận | @sec:mtx-ill-conditioned |
| $\sigma_\mathrm{min}$ | hệ số kéo giãn nhỏ nhất của một ma trận | @sec:mtx-ill-conditioned |
| $\kappa$ | số điều kiện | @sec:mtx-ill-conditioned |

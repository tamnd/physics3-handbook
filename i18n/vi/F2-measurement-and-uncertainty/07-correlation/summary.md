---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/07-correlation/summary.md
source_hash: "f92bbd3d"
translator: agent
reviewed_by: ""
---

- Các ước lượng có sai số chung một nguyên nhân là các đại lượng đầu vào tương quan. Các nguyên nhân là một dụng cụ cho hai đầu vào, một hiệu chuẩn hay một chuẩn tham chiếu, một điều kiện, một số đọc dùng hai lần, và các số đọc lấy cùng nhau. Một sai số chung có thể là một hệ số tỉ lệ, như với một thước dây, hoặc một độ lệch, như với số không của một thước cặp. Khi đó mỗi đầu vào có một phần chung và một phần độc lập.
- Hiệp phương sai ước lượng $u(x_1, x_2)$ là hiệp phương sai của các sai số của hai ước lượng, và $r(x_1, x_2) = u(x_1, x_2)/[u(x_1)u(x_2)]$ nằm giữa $-1$ và $1$. Một đầu vào chung đi vào dưới dạng $a\delta_s$ và $b\delta_s$ cho $u(x_1, x_2) = ab\,u_s^2$: 1,28 mm² và $r = 0{,}930$ với hai chiều dài trên một thước dây. Các số đọc theo cặp cho $s(\bar{q}, \bar{w}) = s(q, w)/n$: $r = 0{,}992$ với hai nhiệt kế trong một bể có nhiệt độ trôi.
- Với các hiệp phương sai, định luật lan truyền có thêm các số hạng chéo $2c_i c_j u(x_i, x_j)$. Một tổng nhận sai số chung hai lần và một hiệu mất nó. Với hai chiều dài trên một thước dây, tổng có $u = \qty{2.348}{mm}$ và hiệu có $u = \qty{0.627}{mm}$, so với 1,719 mm cho cả hai nếu các chiều dài độc lập. Hai nhiệt kế đọc cùng nhau cho một hiệu được biết tốt hơn mười lần so với các giá trị trung bình của chúng.
- Với một tích của các lũy thừa, các số hạng chéo là $2p_i p_j u(x_i, x_j)/(x_i x_j)$. Một hệ số hiệu chuẩn chung đi vào với lũy thừa $\sum_i p_i$, nên nó triệt tiêu trong một tỉ số. Hai khối lượng trên một cái cân cho một tỉ số biết đến 0,031 phần trăm, so với 0,82 phần trăm nếu các khối lượng độc lập. Một độ lệch chung không triệt tiêu. Với một đồng xu, nó làm $u_\mathrm{r}(\rho)$ tăng 15 phần trăm, vì $D$ và $H$ đều nằm ở mẫu.
- Ma trận độ bất định $\mathsf{V}$ chứa các phương sai và hiệp phương sai, và $u_\mathrm{c}^2(y) = \mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c}$. $\mathsf{V}$ đối xứng và nửa xác định dương. Với hai chiều dài trên một thước dây, con lắc của Chương 5 có $r(\ell, d) = 0{,}13$, và $u_\mathrm{c}(g)$ của nó tăng 3,5 phần trăm.
- Các hằng số của CODATA tương quan với nhau. Khối lượng của electron và proton có chung sai số của $\alpha$, với $r = 0{,}99845$, nên tỉ số của chúng được biết đến $1{,}74 \times 10^{-11}$, tốt hơn 25 lần so với từng khối lượng. Khi $r$ gần $\pm 1$, sự làm tròn quyết định công thức, nên hãy dùng tỉ số đã công bố.
- Trong bài thực hành mô phỏng, mười đồng xu cho $\rho = 7{,}256$ g/cm³ với $u_\mathrm{c} = 0{,}025$ g/cm³. Hiệp phương sai của $D$ và $H$ từ một thước cặp cộng thêm 5,7 phần trăm. Hợp kim có khối lượng riêng gần 8,9 g/cm³, cách xa 65 lần $u_\mathrm{c}$: chồng xu không phải là một hình trụ đặc.
- Cần tránh sáu quan niệm sai. Các đầu vào tương quan là phổ biến, và một tương quan có thể có ích cũng như có hại. Một $r$ bằng không không có nghĩa là độc lập. Hai dụng cụ cùng một nhà sản xuất không tương quan nếu không có nguyên nhân chung. Một sai số chung không phải là hai sai số độc lập, và một tương quan không phải là một nguyên nhân.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $u(x_1, x_2)$ | hiệp phương sai của các sai số của hai ước lượng | @sec:cov-covariance |
| $r(x_1, x_2)$ | hệ số tương quan của hai ước lượng | @sec:cov-covariance |
| $u_s$ | độ bất định chuẩn của một sai số chung | @sec:cov-covariance |
| $s(q, w)$ | hiệp phương sai thực nghiệm của các số đọc theo cặp | @sec:cov-covariance |
| $k$ | hệ số tỉ lệ của một thước dây | @sec:cov-shared-error |
| $\mathsf{V}$ | ma trận độ bất định của các ước lượng đầu vào | @sec:cov-matrix |
| $\mathbf{c}$ | cột các hệ số độ nhạy | @sec:cov-matrix |
| $\rho$ | khối lượng riêng của kim loại làm đồng xu | @sec:cov-ratio |
| $D$ | đường kính của một đồng xu | @sec:cov-ratio |
| $H$ | bề dày của một đồng xu, hoặc chiều cao của một chồng đồng xu | @sec:cov-ratio |

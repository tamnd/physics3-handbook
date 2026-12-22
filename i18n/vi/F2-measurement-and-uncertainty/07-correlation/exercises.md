---
title: Bài tập
source: content/F2-measurement-and-uncertainty/07-correlation/exercises.md
source_hash: "7599fec2"
translator: agent
reviewed_by: ""
---

## Sai số chung và hiệp phương sai

::: exercise exr:cov-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Với hai chiều dài trên một thước dây của @ex:cov-tape, so sánh độ bất định chuẩn của hiệu của chúng với giá trị khi các chiều dài độc lập. (b) Tìm $u_\mathrm{r}$ của tỉ số của hai khối lượng trên một cân nhà bếp có hiệu chuẩn sai không quá 1 phần trăm, nếu màn hình không đóng góp gì. (c) Nêu một mô hình trong đó một tương quan làm kết quả chắc chắn hơn và một mô hình trong đó nó làm kết quả kém chắc chắn hơn.
:::

::: exercise exr:cov-paired {level=1 kind=computation}
Hai kênh của một bộ ghi dữ liệu đọc hai điện áp tại cùng năm thời điểm, và cả hai đều nhiễm nhiễu của cùng một nguồn điện (@fig:cov-exr-paired). Các số đọc, tính bằng vôn, là $q$: 1,02; 1,05; 0,99; 1,04; 1,00 và $w$: 2,01; 2,06; 1,97; 2,05; 1,99. (a) Tìm $s(q)$, $s(w)$, $s(q, w)$ và $r$. (b) Tìm $u(\bar{q})$, $u(\bar{w})$ và $u(\bar{q}, \bar{w})$. (c) Tìm $\bar{w} - \bar{q}$ và độ bất định chuẩn của nó có và không có hiệp phương sai. (d) Kiểm tra (c) từ năm hiệu $w_k - q_k$.
:::

::: figure fig:cov-exr-paired {fig=f2-07-exr-paired width=0.8}
Năm cặp số đọc của @exr:cov-paired. Số đọc $w$ theo số đọc $q$, tính bằng vôn, mỗi thời điểm một chấm. Các chấm nằm sát một đường đi lên.
:::

::: exercise exr:cov-resistors {level=1 kind=computation}
Một đồng hồ vạn năng đọc hai điện trở là $R_1 = \qty{100.00}{\Omega}$ và $R_2 = \qty{220.00}{\Omega}$ (@fig:cov-exr-resistors). Hệ số hiệu chuẩn của nó có $u_\mathrm{r}(K) = 0{,}1$ phần trăm, như nhau với cả hai, và màn hình hiện đến $\qty{0.01}{\Omega}$ của nó cộng một phân bố chữ nhật có nửa độ rộng $\qty{0.005}{\Omega}$ vào mỗi số đọc. (a) Tìm $u(R_1)$, $u(R_2)$, $u(R_1, R_2)$ và $r$. (b) Tìm $u$ của điện trở mắc nối tiếp $R_1 + R_2$, có và không có hiệp phương sai. (c) Tìm $u_\mathrm{r}$ của tỉ số $R_2/R_1$, có và không có nó.
:::

::: figure fig:cov-exr-resistors {fig=f2-07-exr-resistors width=0.8}
Hai điện trở của @exr:cov-resistors, $R_1$ và $R_2$, lần lượt được đọc bằng cùng một đồng hồ vạn năng, có các dây đo nối vào từng điện trở một.
:::

::: exercise exr:cov-bounds {level=2 kind=derivation}
Hai ước lượng có cùng độ bất định chuẩn $u$ và hệ số tương quan $r$. (a) Chứng minh rằng hiệu của chúng có độ bất định chuẩn $u\sqrt{2(1 - r)}$ và tổng của chúng có $u\sqrt{2(1 + r)}$. (b) Với $r$ bằng bao nhiêu thì hiệu được biết tốt như mỗi ước lượng? (c) Với $r$ bằng bao nhiêu thì giá trị trung bình của hai ước lượng được biết không tốt hơn mỗi ước lượng? (d) Hai chiều dài trên một thước dây có $r = 0{,}99$. Hiệu của chúng được biết tốt hơn bao nhiêu lần so với khi các chiều dài độc lập?
:::

::: exercise exr:cov-not-a-matrix {level=2 kind=computation}
Một báo cáo cho ba ước lượng, mỗi ước lượng có độ bất định chuẩn 1, và các hệ số tương quan $r_{12} = 0{,}9$, $r_{13} = -0{,}9$ và $r_{23} = 0{,}9$ (@fig:cov-exr-matrix). (a) Kiểm tra rằng mỗi $\lvert r \rvert \le 1$. (b) Tìm $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c}$ với $\mathbf{c} = (1, -1, 1)$. (c) Dấu của (b) nói gì về báo cáo? (d) Vì sao ba tương quan không thể cùng có độ lớn 0,9 với các dấu này?
:::

::: figure fig:cov-exr-matrix {fig=f2-07-exr-matrix width=0.7}
Ma trận các hệ số tương quan của @exr:cov-not-a-matrix dưới dạng một lưới ba nhân ba ô. Nó chứa 1 trên đường chéo, 0,9 với các cặp (1, 2) và (2, 3), và $-0{,}9$ với cặp (1, 3). Các ô dương tô đậm và các ô âm tô nhạt.
:::

## Định luật với hiệp phương sai

::: exercise exr:cov-rectangle {level=1 kind=computation}
Một mặt bàn được đọc bằng một thước dây là $a = \qty{0.600}{m}$ nhân $b = \qty{0.400}{m}$ (@fig:cov-exr-rectangle). Hệ số tỉ lệ của thước dây có $u(k) = 0{,}001$, và mỗi số đọc cộng thêm một $u = \qty{0.3}{mm}$ độc lập. (a) Tìm $u(a)$, $u(b)$, $u(a, b)$ và $r$. (b) Tìm $u$ của chu vi $2(a + b)$ có và không có hiệp phương sai. (c) Tìm $u$ của diện tích $ab$ có và không có hiệp phương sai. (d) Hệ số tỉ lệ chung có ích hay có hại cho mỗi kết quả?
:::

::: figure fig:cov-exr-rectangle {fig=f2-07-exr-rectangle width=0.8}
Mặt bàn của @exr:cov-rectangle: một hình chữ nhật có đánh dấu các cạnh $a$ và $b$. Cùng một thước dây được vẽ dọc theo mỗi cạnh, nơi nó lần lượt được đặt.
:::

::: exercise exr:cov-tare {level=2 kind=computation}
Một cái cân đọc một đĩa rỗng là $z = \qty{85.20}{g}$, đĩa có mẫu A là $\qty{135.64}{g}$, và đĩa có mẫu B là $\qty{120.07}{g}$ (@fig:cov-exr-tare). Mỗi số đọc có một $u = \qty{0.02}{g}$ độc lập. (a) Tìm $m_\mathrm{A}$, $m_\mathrm{B}$, các độ bất định chuẩn của chúng, $u(m_\mathrm{A}, m_\mathrm{B})$ và $r$. (b) Tìm $u$ của $m_\mathrm{A} - m_\mathrm{B}$ và của $m_\mathrm{A} + m_\mathrm{B}$. (c) Tìm $u_\mathrm{r}$ của $m_\mathrm{A}/m_\mathrm{B}$ có và không có hiệp phương sai. (d) Vì sao $z$ triệt tiêu trong hiệu nhưng không triệt tiêu trong tỉ số?
:::

::: figure fig:cov-exr-tare {fig=f2-07-exr-tare width=0.8}
Ba số đọc của @exr:cov-tare: đĩa rỗng trên một cái cân, đĩa có mẫu A, và đĩa có mẫu B, mỗi trường hợp kèm số đọc của nó.
:::

::: exercise exr:cov-three-lengths {level=2 kind=computation}
Ba cái kệ dài 0,500 m, 0,300 m và 0,200 m được đọc bằng một thước dây, với $u(k) = 0{,}001$ và $u = \qty{0.2}{mm}$ cho mỗi số đọc. (a) Viết ma trận độ bất định của ba chiều dài tính bằng mm². (b) Tìm $u$ của tổng chiều dài của chúng theo @eq:cov-matrix-law, và giá trị khi các chiều dài độc lập. (c) So sánh với một số đọc của tổng chiều dài, 1,000 m, trên cùng thước dây.
:::

::: exercise exr:cov-tree-heights {level=2 kind=computation}
Trong bài thực hành của @sec:prp-height-lab, các chiều cao ở 8 m và 15 m là $\qty{16.803}{m}$ và $\qty{16.595}{m}$, với $u_\mathrm{c} = \qty{0.169}{m}$ và $\qty{0.143}{m}$ (@fig:cov-exr-tree). Cả hai dùng cùng một độ cao của mắt, $u(h_\mathrm{e}) = \qty{0.02}{m}$, và cùng một số không của phép đo độ nghiêng, $u = 0{,}3^\circ/\sqrt{3}$. Các hệ số của góc là $c_\theta = \qty{37.271}{m/rad}$ ở 8 m và $\qty{30.190}{m/rad}$ ở 15 m. (a) Tìm hiệp phương sai của hai chiều cao và $r$ của chúng. (b) Tìm $u$ của giá trị trung bình của hai chiều cao, có và không có hiệp phương sai. (c) Trong hai đầu vào chung, đầu vào nào cho phần lớn hiệp phương sai?
:::

::: figure fig:cov-exr-tree {fig=f2-07-exr-tree width=0.9}
Cái cây của @exr:cov-tree-heights được ngắm từ 8 m và từ 15 m. Cả hai đường ngắm bắt đầu ở cùng một độ cao của mắt $h_\mathrm{e}$, và cả hai góc được đọc từ cùng một chiếc điện thoại với cùng một số không.
:::

## Tỉ số, hằng số và bài thực hành

::: exercise exr:cov-codata-ratio {level=2 kind=data}
Dùng `codata-correlations` (bảng nằm trong `data/F2/codata-correlations/extract/`). (a) $m_\mathrm{n}$ và $m_\mathrm{p}$ có $u_\mathrm{r} = 5{,}075 \times 10^{-10}$ và $3{,}109 \times 10^{-10}$, với $r = 0{,}61281$. Tìm $u_\mathrm{r}(m_\mathrm{n}/m_\mathrm{p})$ và so sánh với giá trị công bố $3{,}99 \times 10^{-10}$. (b) $m_\mathrm{d}$ và $m_\mathrm{p}$ có $u_\mathrm{r} = 2{,}991 \times 10^{-10}$ và $3{,}109 \times 10^{-10}$, với $r = 0{,}99991$. Tìm $u_\mathrm{r}(m_\mathrm{d}/m_\mathrm{p})$ bằng cùng công thức và so sánh với giá trị công bố $4{,}20 \times 10^{-12}$. (c) Giải thích sự khác nhau giữa (a) và (b).
:::

::: exercise exr:cov-lab-result {level=1 kind=computation}
Dùng kết quả mô phỏng của bài thực hành, $\rho = 7{,}2555$ g/cm³. Các số hạng của @sec:cov-coin-lab tính bằng phần trăm bình phương là 0,08667 với khối lượng, 0,01384 với $D$, 0,00856 với $H$ và 0,01289 với số hạng chéo. (a) Tìm $u_\mathrm{c}(\rho)$ có và không có số hạng chéo. (b) Một cái cân tốt hơn làm số hạng khối lượng còn 0,00500. Tìm $u_\mathrm{r}(\rho)$ có và không có số hạng chéo, và mức tăng tính bằng phần trăm. (c) Vì sao hiệp phương sai quan trọng hơn khi có cân tốt hơn?
:::

::: exercise exr:cov-lab-own {level=2 kind=context}
Làm bài thực hành của @sec:cov-coin-lab với mười đồng xu của riêng bạn. (a) Cho các số đọc và bảng tổng hợp độ bất định của bạn, có và không có hiệp phương sai của $D$ và $H$. (b) Tra cứu hợp kim của đồng xu của bạn và so sánh khối lượng riêng bạn đo được với nó. (c) Đọc bề dày của một đồng xu ở vành và ở giữa một mặt, và dùng hiệu đó để ước lượng lượng không khí trong chồng xu.
:::

::: exercise exr:cov-var-derive {level=3 kind=derivation}
Cho $X$ và $Y$ là các biến ngẫu nhiên có các phương sai $\sigma_X^2$ và $\sigma_Y^2$ và hiệp phương sai $\operatorname{Cov}(X, Y)$. (a) Suy ra $\operatorname{Var}(aX + bY) = a^2\sigma_X^2 + b^2\sigma_Y^2 + 2ab\operatorname{Cov}(X, Y)$ từ định nghĩa của phương sai. (b) Áp dụng (a) cho $X/\sigma_X \pm Y/\sigma_Y$, và chứng minh rằng $\lvert r \rvert \le 1$. (c) Khi nào thì $r = 1$ chính xác?
:::

::: exercise exr:cov-three-negative {level=3 kind=derivation}
Chứng minh rằng ba ước lượng không thể cùng có một hệ số tương quan $r$ với nhau nếu $r < -1/2$. Sau đó tìm $r$ chung nhỏ nhất mà $N$ ước lượng có thể có.
:::

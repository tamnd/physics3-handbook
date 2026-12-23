---
title: "Thực hành: khối lượng riêng của một đồng xu"
source: content/F2-measurement-and-uncertainty/07-correlation/07-cov-coin-lab.md
source_hash: "f702f627"
translator: agent
reviewed_by: ""
---

Đồng xu làm bằng gì? Khối lượng riêng sẽ cho biết, và chỉ cần cân nhà bếp với thước cặp là tìm được. Bạn cân một chồng mười đồng xu. Rồi bạn đọc đường kính một đồng xu và chiều cao cả chồng bằng cùng một thước cặp (@fig:cov-lab-setup). Vì một thước cặp đọc cả hai chiều dài, sai số của nó đi vào cả hai, nên bảng tổng hợp độ bất định cần hiệp phương sai. Kết quả còn có một điều bất ngờ: khoảng chênh mà không dòng nào của bảng tổng hợp giải thích được.

::: figure fig:cov-lab-setup {fig=f2-07-lab-setup width=1}
Cách bố trí bài thực hành. (a) Một chồng mười đồng xu trên đĩa của một cân nhà bếp. (b) Một thước cặp kẹp ngang một đồng xu để đọc đường kính $D$ của nó. (c) Cùng thước cặp đó kẹp dọc theo chồng xu để đọc chiều cao $H$ của chồng. (d) Một đồng xu cắt qua giữa, không theo tỉ lệ: vành nổi và các hình nổi trên hai mặt nhô cao hơn phần nền phẳng ở giữa chúng.
:::

Chồng xu là một hình trụ có khối lượng $m$, đường kính $D$ và chiều cao $H$, nên
$$ \rho = \frac{4m}{\pi D^2 H} . $$ {#eq:cov-coin-density}
Sao lại đo cả chồng mà không đo từng đồng? Mười đồng xu nặng gấp mười và cao gấp mười. Nhờ vậy mỗi độ bất định tương đối nhỏ đi, và độ lệch chung của thước cặp chỉ còn là phần nhỏ của $H$.

::: lab lab:cov-coin-density (Khối lượng riêng của một đồng xu) {kind=home kit=kitchen}
*Mục tiêu.* Đo khối lượng riêng của kim loại làm đồng xu bằng một chồng mười đồng xu. Tìm $u_\mathrm{c}(\rho)$ có và không có hiệp phương sai của $D$ và $H$, và so sánh kết quả với khối lượng riêng của hợp kim.

*Dụng cụ.* Mười đồng xu cùng một loại, sạch và không cong vênh. Một cân nhà bếp có màn hình hiện đến 0,1 g. Một thước cặp có màn hình hiện đến 0,01 mm, cùng sai số lớn nhất mà nhà sản xuất cho. Một mặt bàn phẳng.

*Các bước.*

1. Khép thước cặp và đọc số không của nó. Ghi lại sai số lớn nhất của nhà sản xuất, và coi nó là một sai số, như nhau ở mọi số đọc của bài thực hành này.
2. Cân chồng mười đồng xu. Tra cứu hoặc phỏng đoán hiệu chuẩn của cân; một cân nhà bếp thường sai không quá 0,5 phần trăm.
3. Đọc đường kính của năm trong số các đồng xu, mỗi lần theo một hướng khác nhau.
4. Xếp mười đồng xu thành chồng trên bàn với các mép thẳng hàng. Đọc chiều cao của chồng với hai mỏ kẹp trùm hết bề ngang của nó. Tháo chồng ra, xếp lại và đọc lần nữa, tất cả năm số đọc.
5. Tìm giá trị trung bình và $s$ của các đường kính và của các chiều cao, và $u$ của mỗi giá trị trung bình.
6. Cộng sai số của thước cặp vào mỗi chiều dài như một số hạng chung, và tìm $u(D)$, $u(H)$ và $u(D, H)$ theo @eq:cov-shared.
7. Tìm $\rho$ và $u_\mathrm{c}(\rho)$ theo @eq:cov-power, có số hạng chéo và không có nó.

::: safety
Rửa tay sau khi cầm đồng xu. Mỏ của thước cặp sắc; hãy khép chúng nhẹ nhàng. Để đồng xu xa tầm tay trẻ nhỏ, vì trẻ có thể nuốt phải.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tạo ra cho các đồng xu nặng 5,000 g, đường kính 21,21 mm và dày 1,95 mm ở vành. Hợp kim gồm 75 phần trăm đồng và 25 phần trăm niken. Cân sai không quá 0,5 phần trăm và hiện đến 0,1 g. Thước cặp sai không quá $\pm\qty{0.02}{mm}$ và hiện đến 0,01 mm.

Bắt đầu với khối lượng. Cân đọc được $m = \qty{50.0}{g}$. Hiệu chuẩn cân cho $u_\mathrm{r} = 0{,}5/\sqrt{3} = 0{,}2887$ phần trăm, tức 0,1443 g, còn màn hình cho $0{,}05/\sqrt{3}\ \mathrm{g} = \qty{0.0289}{g}$. Vậy $u(m) = \qty{0.1472}{g}$ và $u_\mathrm{r}(m) = 0{,}2944$ phần trăm. Các chiều dài cần nhiều công hơn. Đây là các số đọc, tính bằng mm:

| Đầu vào | Số đọc | Trung bình | $s$ | $s/\sqrt{5}$ |
| --- | --- | --- | --- | --- |
| $D$ | 21,20; 21,21; 21,22; 21,20; 21,21 | 21,208 | 0,0084 | 0,0037 |
| $H$ | 19,52; 19,47; 19,55; 19,49; 19,51 | 19,508 | 0,0303 | 0,0136 |

Mỗi chiều dài có ba số hạng: độ tản, sai số của thước cặp $u_0 = 0{,}02/\sqrt{3}\ \mathrm{mm} = \qty{0.011547}{mm}$, và màn hình, $0{,}005/\sqrt{3}\ \mathrm{mm} = \qty{0.0028868}{mm}$. Gộp lại, chúng cho $u(D) = \qty{0.012477}{mm}$ và $u(H) = \qty{0.018046}{mm}$. Chỉ có sai số của thước cặp là chung cho cả hai chiều dài. Vậy $u(D, H) = u_0^2 = \qty{1.3333e-4}{mm^2}$, và $r(D, H) = 0{,}592$.

Khối lượng riêng là $\rho = 4 \times 50{,}0/(\pi \times 21{,}208^2 \times 19{,}508)\ \mathrm{g/mm^3} = 7{,}2555$ g/cm³. Các số hạng của $u_\mathrm{r}^2(\rho)$ theo @eq:cov-power, tính bằng phần trăm bình phương:

| Số hạng | Giá trị |
| --- | --- |
| $m$ | 0,08667 |
| $D$, lũy thừa $-2$ | 0,01384 |
| $H$, lũy thừa $-1$ | 0,00856 |
| $D$ và $H$, số hạng chéo | 0,01289 |
| Tổng không có số hạng chéo | 0,10907 |
| Tổng có số hạng chéo | 0,12196 |

Vậy $u_\mathrm{r}(\rho)$ là 0,3303 phần trăm khi bỏ qua hiệp phương sai và 0,3492 phần trăm khi tính đến nó. Hiệp phương sai thêm vào 5,7 phần trăm. Kết quả là $\rho = 7{,}256$ g/cm³ với $u_\mathrm{c}(\rho) = 0{,}025$ g/cm³. @fig:cov-lab-results cho thấy bảng tổng hợp độ bất định và kết quả.

::: figure fig:cov-lab-results {fig=f2-07-lab-results width=1}
Các số đọc mô phỏng và kết quả của bài thực hành. (a) Năm đường kính và năm chiều cao của chồng xu dưới dạng các chấm, mỗi nhóm quanh giá trị trung bình của nó, tính bằng mm. (b) Các số hạng của $u_\mathrm{r}^2(\rho)$ tính bằng phần trăm bình phương dưới dạng các cột: khối lượng 0,087, đường kính 0,014, chiều cao 0,009 và số hạng chéo 0,013. (c) Khối lượng riêng, 7,256 g/cm³, với một thanh sai số $\pm u_\mathrm{c}$, và khối lượng riêng của hợp kim gần 8,9 g/cm³ dưới dạng một đường nét đứt.
:::

## Bảng tổng hợp nói gì

Vì sao hiệp phương sai chỉ thêm 5,7 phần trăm? Vì cân chiếm ưu thế: riêng hiệu chuẩn cân đã chiếm 68 phần trăm phương sai. Trong phần chiều dài, hiệp phương sai quan trọng hơn nhiều. Các số hạng của hai chiều dài cho $u_\mathrm{r} = 0{,}150$ phần trăm khi bỏ qua nó và 0,188 phần trăm khi tính đến nó, lớn hơn 26 phần trăm. Với cân tốt hơn, bạn sẽ thấy khoảng chênh đó trong kết quả. Đo cả chồng giúp giữ nó nhỏ. Với một đồng xu, độ lệch chung bằng 0,59 phần trăm bề dày, và số hạng chéo làm $u_\mathrm{c}$ tăng 15 phần trăm (@ex:cov-coin).

Giờ hãy so sánh. Kết quả là 7,26 g/cm³ với $u_\mathrm{c} = 0{,}025$ g/cm³, nhưng hợp kim đồng và niken có khối lượng riêng gần 8,9 g/cm³. Khoảng chênh là 1,6 g/cm³, gấp 65 lần $u_\mathrm{c}$. Không đầu vào nào trong bảng tổng hợp giải thích được nó. Vậy sai ở đâu? Ở mô hình: đồng xu không phải hình trụ. Vành và các hình nổi trên hai mặt nhô cao hơn phần nền, nên chồng xu cao hơn lượng kim loại bên trong (@fig:cov-lab-setup, hình d). Thể tích $\pi D^2 H/4$ coi cả không khí giữa các đồng xu là kim loại. Đó là sai số hệ thống của mô hình, và Chương 12 sẽ đo nó.

::: check chk:cov-lab
1. Tìm đóng góp của hiệu chuẩn của cân vào $u_\mathrm{c}(\rho)$, tính bằng g/cm³.
2. Vì sao số hạng chéo ở đây dương?
3. Trung bình một lớp không khí dày bao nhiêu giữa mỗi cặp đồng xu sẽ giải thích được khoảng chênh giữa 7,26 và 8,9 g/cm³?
:::

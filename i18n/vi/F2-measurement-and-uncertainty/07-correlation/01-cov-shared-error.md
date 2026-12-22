---
title: Sai số chung
source: content/F2-measurement-and-uncertainty/07-correlation/01-cov-shared-error.md
source_hash: "f79d7a1b"
translator: agent
reviewed_by: ""
---

Vì sao hai chiều dài ở đầu chương lại lệch cùng nhau? Vì cả hai được đọc bằng cùng một thước. Chương 6 coi sai số của mỗi đầu vào là một lần rút ngẫu nhiên riêng rẽ. Cách nhìn ấy đúng khi mỗi đầu vào có dụng cụ riêng, chỉ đọc một lần, và không chung gì với các đầu vào khác. Nó sai ngay khi hai đầu vào chung một nguyên nhân gây sai số. Các ước lượng có sai số chung một nguyên nhân là các **đại lượng đầu vào tương quan** [@jcgm2008gum]. Nếu biết sai số của ước lượng này, bạn sẽ biết được phần nào sai số của ước lượng kia.

## Sai số chung đến từ đâu

Nên tìm nguyên nhân chung ở đâu? Trong phòng thí nghiệm chỉ có ít chỗ để tìm, và @fig:cov-shared-causes vẽ cả năm. Mỗi khi lập bảng tổng hợp độ bất định, hãy xét lần lượt từng chỗ.

- *Một dụng cụ cho hai đầu vào.* Một thước dây bị giãn đọc mọi chiều dài ngắn đi cùng một tỉ lệ. Một thước cặp có hai mỏ không khép về số không cộng cùng một độ lệch vào mọi số đọc.
- *Một phép hiệu chuẩn hay một chuẩn.* Một bộ quả cân được hiệu chuẩn cùng nhau theo một chuẩn có chung sai số của chuẩn đó. Hai nhiệt kế được hiệu chuẩn trong một bể có chung sai số của nhiệt kế chuẩn của bể.
- *Một điều kiện.* Nhiệt độ của một căn phòng làm hai thước thép giãn nở cùng nhau. Một luồng gió làm chậm một con lắc thì làm chậm nó trong mọi lượt đo của một buổi.
- *Một số đọc dùng hai lần.* Một số đọc số không được trừ khỏi nhiều số đọc đưa sai số của nó vào tất cả các số đọc đó. Một giá trị trung bình dùng trong hai công thức mang một sai số vào cả hai kết quả.
- *Các số đọc lấy tại cùng các thời điểm.* Hai nhiệt kế đọc cùng nhau trong một bể nước có nhiệt độ trôi đều thấy sự trôi đó.

Nhưng có những sai số không chung, ngay cả trên cùng một dụng cụ. Màn hiển thị làm tròn mỗi số đọc theo một cách. Mắt đặt lại mỗi đầu thước dây từ đầu, và tay bấm đồng hồ mỗi lần trễ một khác. Vì thế mỗi đầu vào thường có một phần chung và một phần độc lập, và thước dây cho thấy cách tách chúng.

::: figure fig:cov-shared-causes {fig=f2-07-shared-causes width=1}
Năm nguyên nhân của một sai số chung, mỗi nguyên nhân có hai đầu vào và một nguồn chung của chúng. (a) Một thước dây cho hai chiều dài. (b) Một quả cân chuẩn cho một bộ quả cân. (c) Một nhiệt độ phòng cho hai thước thép. (d) Một số đọc số không được trừ khỏi hai số đọc. (e) Hai nhiệt kế đọc cùng nhau trong một bể. Trong mỗi hình, một mũi tên đi từ nguồn chung tới mỗi đầu vào.
:::

## Phần chung và phần độc lập

Mỗi phần lớn đến đâu? Lấy thước dây ở đầu chương. Gọi $k$ là hệ số tỉ lệ của thước: một số đọc $L$ trên thước là một chiều dài thật $(1 + k)L$. Thước đúng tới 0,2 phần trăm, nên $k$ có ước lượng 0. Theo phân bố chữ nhật, nó có độ bất định chuẩn $u(k) = 0{,}002/\sqrt{3} = 0{,}0011547$. Mỗi đầu của mỗi chiều dài được đặt bằng mắt, và hai lần đặt của một chiều dài cho nó một sai số độc lập với $u = \qty{0.3}{mm}$. Sai số của hai chiều dài là
$$ \delta_1 = L_1\, \delta_k + \varepsilon_1 , \qquad \delta_2 = L_2\, \delta_k + \varepsilon_2 , $$ {#eq:cov-tape-errors}
trong đó $\delta_k$ là sai số của hệ số tỉ lệ và $\varepsilon_1$, $\varepsilon_2$ là các sai số đọc. Số hạng thứ nhất của mỗi dòng là phần chung: một lần rút của $\delta_k$ đi vào cả hai. Số hạng thứ hai là phần độc lập.

Mỗi chiều dài vẫn có một độ bất định chuẩn, tìm như trong Chương 5 bằng cách cộng hai phần theo cầu phương. Phần chung của $L_1 = \qty{1.200}{m}$ là $L_1 u(k) = \qty{1.3856}{mm}$, và của $L_2 = \qty{0.800}{m}$ là $\qty{0.9238}{mm}$. Vậy
$$ u(L_1) = \sqrt{1.3856^2 + 0.3^2}\ \mathrm{mm} = \qty{1.4177}{mm} , \qquad u(L_2) = \sqrt{0.9238^2 + 0.3^2}\ \mathrm{mm} = \qty{0.9713}{mm} . $$
Nhưng hai con số này che mất điều quan trọng: hai chiều dài chung sai số. Phần chung chiếm 95,5 phần trăm phương sai của $L_1$ và 90,5 phần trăm phương sai của $L_2$. Bảng tổng hợp chỉ ghi $u(L_1)$ và $u(L_2)$ là đã đánh mất điều đó. @sec:cov-covariance lấy lại nó dưới dạng một con số, hiệp phương sai.

@fig:cov-shared-input tách mỗi độ bất định thành hai phần của nó. Hãy kéo thanh trượt của hình trực tuyến để thay đổi phần của hệ số tỉ lệ, và xem hai chiều dài cùng dịch chuyển hay tách xa nhau.

::: figure fig:cov-shared-input {fig=f2-07-shared-input width=1 interactive=shared-input}
Độ bất định chuẩn của mỗi đầu vào được tách thành một phần chung và một phần độc lập, vẽ thành hai cạnh góc vuông của một tam giác vuông có cạnh huyền là độ bất định chuẩn. (a) Hai chiều dài đọc bằng một thước dây: $L_1 = \qty{1.200}{m}$ có phần chung 1,386 mm và $L_2 = \qty{0.800}{m}$ có 0,924 mm, mỗi chiều dài có một phần độc lập 0,3 mm. (b) Đường kính và bề dày của một đồng xu đọc bằng một thước cặp: mỗi đại lượng có phần chung 0,0115 mm và phần độc lập 0,0029 mm.
:::

::: example ex:cov-caliper (Hai chiều dài trên một thước cặp)
Một thước cặp có màn hiển thị 0,01 mm đọc đường kính của một đồng xu là $D = \qty{21.21}{mm}$ và bề dày của nó là $H = \qty{1.95}{mm}$. Nhà sản xuất cho sai số lớn nhất $\pm\qty{0.02}{mm}$ trên 100 mm đầu tiên. Giả thiết rằng sai số này chủ yếu nằm ở số không của hai mỏ, nên nó như nhau trong cả hai số đọc. Tìm phần chung và phần độc lập của $u(D)$ và $u(H)$.

*Ước lượng.* Sai số chung có thể tới 0,02 mm, còn màn hiển thị chỉ làm tròn tới 0,01 mm. Vậy phần lớn mỗi độ bất định là phần chung.

*Giải.* Sai số chung là một độ lệch $\delta_0$, như nhau cho cả hai chiều dài, theo một phân bố chữ nhật có nửa độ rộng 0,02 mm: $u_0 = 0{,}02/\sqrt{3}\ \mathrm{mm} = \qty{0.011547}{mm}$. Màn hiển thị cộng một sai số độc lập vào mỗi số đọc, theo một phân bố chữ nhật có nửa độ rộng 0,005 mm: $u = 0{,}005/\sqrt{3}\ \mathrm{mm} = \qty{0.0028868}{mm}$. Vậy
$$ u(D) = u(H) = \sqrt{0.011547^2 + 0.0028868^2}\ \mathrm{mm} = \qty{0.011902}{mm} . $$
Phần chung chiếm $0{,}011547^2/0{,}011902^2 = 94{,}1$ phần trăm của mỗi phương sai.

*Kiểm tra.* Khác với thước dây, sai số chung ở đây không tăng theo chiều dài. Nó vẫn là 0,0115 mm trong bề dày 1,95 mm cũng như trong đường kính 21,21 mm. Vậy nó bằng 0,59 phần trăm của bề dày và 0,054 phần trăm của đường kính (@fig:cov-shared-input, hình b). @sec:cov-ratio cho thấy điều này ảnh hưởng thế nào tới khối lượng riêng của đồng xu.
:::

Như vậy, sai số chung có thể là hệ số tỉ lệ, tăng theo số đọc, hoặc độ lệch, không tăng theo số đọc. Phần còn lại của chương xử lí hai loại như nhau, vì ở cả hai, một lần rút đi vào hai đầu vào. Chúng chỉ khác nhau ở độ lớn của phần chung trong mỗi đầu vào.

::: check chk:cov-shared-error
1. Cặp nào sau đây có sai số chung một nguyên nhân? (a) Khối lượng của hai quả táo trên một cân nhà bếp. (b) Thời gian của hai con lắc, mỗi con lắc đo bằng đồng hồ bấm giờ riêng. (c) Chiều dài và chiều rộng của một tờ giấy đọc bằng một cây thước.
2. Một thước dây có $u(k) = 0{,}001$, và số đọc của mỗi chiều dài có $u = \qty{0.5}{mm}$. Tìm phần chung và phần độc lập của độ bất định của một chiều dài 2,000 m.
3. Hai số đọc $r_1$ và $r_2$ đều bị trừ đi số đọc số không $z$. Phần nào của sai số của $r_1 - z$ là chung với sai số của $r_2 - z$?
:::

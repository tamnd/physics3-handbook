---
title: Ma trận độ bất định
source: content/F2-measurement-and-uncertainty/07-correlation/05-cov-matrix.md
source_hash: "81afa788"
translator: agent
reviewed_by: ""
---

Con lắc của Chương 5 có sáu đầu vào, tức mười lăm cặp. Viết ra đầy đủ, @eq:cov-law khi đó có hai mươi mốt số hạng. Làm sao giữ chúng cho có thứ tự? Bằng một bảng. Hãy đặt phương sai của từng đầu vào trên đường chéo của một mảng vuông, và hiệp phương sai của từng cặp ở ngoài đường chéo. Mảng các $u(x_i, x_j)$ này, $N$ hàng và $N$ cột, là **ma trận độ bất định** $\mathsf{V}$ của các ước lượng [@jcgm2011gum2]. GUM gọi nó là ma trận hiệp phương sai. Giờ hãy xếp các hệ số độ nhạy thành cột $\mathbf{c}$. Khi đó @eq:cov-law trở thành tích của một hàng, một ma trận và một cột:
$$ u_\mathrm{c}^2(y) = \mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} = \sum_{i=1}^{N} \sum_{j=1}^{N} c_i\, u(x_i, x_j)\, c_j . $$ {#eq:cov-matrix-law}
Tổng kép lấy mỗi cặp hai lần, một lần là $(i, j)$ và một lần là $(j, i)$. Thừa số 2 của @eq:cov-law đến từ đó. Định luật ở dạng này cần đúng các điều kiện của @eq:cov-law.

Có phải mảng số vuông nào cũng là ma trận độ bất định không? Không. Hai tính chất suy ra từ bản chất của hiệp phương sai. $\mathsf{V}$ đối xứng, vì $u(x_i, x_j) = u(x_j, x_i)$. Và $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} \ge 0$ với mọi cột $\mathbf{c}$, vì nó là phương sai của $\sum_i c_i \delta_i$, mà phương sai thì không âm. Ma trận có tính chất này gọi là nửa xác định dương (math3:A1). Mảng số nào vi phạm nó thì không phải là ma trận độ bất định. Chuyện này xảy ra khi người ta đoán hiệp phương sai từng cặp một, hoặc làm tròn chúng. Khi đó sẽ có một tổng các đầu vào mang phương sai âm. Vậy kiểm tra $\lvert r \rvert \le 1$ cho từng cặp là cần, nhưng với từ ba đầu vào trở lên thì chưa đủ.

@fig:cov-matrix vẽ ma trận độ bất định của hai đầu vào và elip sai số của chúng. Hãy sửa ma trận trong hình trực tuyến, và $u_\mathrm{c}$ cùng elip sẽ thay đổi theo.

::: figure fig:cov-matrix {fig=f2-07-matrix width=1 interactive=uncertainty-matrix}
Ma trận độ bất định của hai chiều dài $\ell$ và $d$ của con lắc trong Chương 5, cả hai được đọc bằng một thước dây, tính bằng mm². (a) Ma trận dưới dạng một lưới hai nhân hai ô, tô đậm nhạt theo độ lớn: 0,250 và 1,583 trên đường chéo và 0,083 ngoài đường chéo. (b) Elip của các sai số của $\ell$ và $d$ tính bằng mm, gần như thẳng đứng, với các đường nét đứt có $L = \ell + d$ không đổi. Elip trải ngang qua các đường từ $L - u(L)$ đến $L + u(L)$, với $u(L) = \qty{1.414}{mm}$.
:::

::: example ex:cov-pendulum (Con lắc của Chương 5 với một thước dây)
Trong con lắc của @sec:bdg-pendulum-lab, chiều dài đến điểm treo $\ell$ có $u(\ell) = \qty{0.500}{mm}$ và độ sâu của khối tâm $d$ có $u(d) = \qty{1.2583}{mm}$. Cả hai được đọc bằng một thước dây cấp $\pm\qty{0.5}{mm}$, và mỗi bảng tổng hợp độ bất định giữ cấp này như một số hạng $(0{,}5/\sqrt{3})^2\ \mathrm{mm^2}$. Giả sử sai số cấp là một sai số duy nhất, như nhau ở cả hai. Hãy tìm ma trận độ bất định của $\ell$ và $d$ và sự thay đổi nó gây ra cho $u_\mathrm{c}(g)$.

*Ước lượng.* Phần chung là $\qty{0.289}{mm}$, nhỏ so với $u(d)$. Vậy $r$ nhỏ, và số hạng chéo làm $u_\mathrm{c}$ thay đổi nhiều nhất vài phần trăm.

*Giải.* Theo @eq:cov-shared với $a = b = 1$, $u(\ell, d) = (0{,}5/\sqrt{3})^2\ \mathrm{mm^2} = \qty{0.083333}{mm^2}$, và
$$ \mathsf{V} = \begin{pmatrix} 0.25 & 0.083333 \\ 0.083333 & 1.583333 \end{pmatrix} \mathrm{mm^2} , \qquad r(\ell, d) = \frac{0.083333}{0.500 \times 1.2583} = 0.1325 . $$
$g$ phụ thuộc vào $\ell$ và $d$ qua $L = \ell + d$, nên cả hai có hệ số độ nhạy $c_\ell = c_d = \qty{12.161}{s^{-2}}$. Định luật ma trận cộng số hạng chéo $2 c_\ell c_d\, u(\ell, d) = 2 \times 12{,}1613^2 \times (0{,}5/\sqrt{3})^2 \times 10^{-6}\ \mathrm{m^2/s^4} = \qty{2.4650e-5}{m^2/s^4}$ vào tổng các bình phương của Chương 5. Tổng đó là $u_\mathrm{c}^2 = (\qty{0.0186514}{m/s^2})^2 = \qty{3.4787e-4}{m^2/s^4}$. Vậy $u_\mathrm{c}(g)$ trở thành $\qty{0.019301}{m/s^2}$, lớn hơn 3,5 phần trăm.

*Kiểm tra.* Chỉ xét tổng $L = \ell + d$, $\mathbf{c} = (1, 1)$ và $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} = 0{,}25 + 1{,}583333 + 2 \times 0{,}083333 = \qty{2.0000}{mm^2}$, nên $u(L) = \qty{1.414}{mm}$, giá trị mà Chương 5 đã cho với một cấp chung. Kết quả $g = \qty{9.808}{m/s^2}$ giữ nguyên $u_\mathrm{c} = \qty{0.019}{m/s^2}$ đến hai chữ số. @fig:cov-pendulum cho thấy bảng tổng hợp độ bất định với số hạng mới.
:::

::: figure fig:cov-pendulum {fig=f2-07-pendulum width=1}
Bảng tổng hợp độ bất định của con lắc trong Chương 5 với hiệp phương sai của hai chiều dài của nó. Các cột của sáu số hạng $c_i^2 u^2(x_i)$ và của số hạng chéo $2 c_\ell c_d\, u(\ell, d)$, tính theo đơn vị $10^{-5}\ \mathrm{m^2/s^4}$, từ lớn nhất trở xuống. Độ sâu của khối tâm $d$ là số hạng lớn nhất, và số hạng chéo chiếm khoảng 7 phần trăm tổng.
:::

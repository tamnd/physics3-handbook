---
title: Một tòa tháp ba tầng
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/04-eig-tower.md
source_hash: "14834619"
translator: agent
reviewed_by: ""
---

Khi mặt đất rung dưới một tòa nhà, các sàn trượt ngang, sàn nọ lệch đi một ít so với sàn ngay bên dưới. Các sàn thì nặng, còn những cột giữa chúng uốn cong như lò xo. Vì thế, một tòa tháp bằng đất nặn và thước kẻ là mô hình khá tốt cho một tòa nhà. Tòa tháp này phức tạp hơn hai xe. Ba tầng cho một ma trận 3 × 3 và một phương trình bậc ba, và khi đặt một bể nước lên mái thì các khối lượng không còn bằng nhau.

## Mô hình

Mỗi tầng của tòa tháp là một khối lượng $m$, và mỗi tầng cột là một lò xo $k$ theo phương ngang. Giữ yên tầng ở dưới một tầng cột và đẩy tầng ở trên sang ngang một đoạn $x$, các cột sẽ kéo lại bằng lực $-kx$. Các tầng chỉ chuyển động theo phương ngang, với độ dịch chuyển $x_1$, $x_2$ và $x_3$ tính từ dưới lên, còn chân tháp cố định. @fig:eig-tower-model cho thấy mô hình. Quy tắc của @sec:eig-two-masses cho $\mathsf{K}$ theo từng cột. Cho tầng 1 dịch chuyển một đơn vị độ dài và giữ yên các tầng khác. Tầng cột 1 và tầng cột 2 đều bị uốn cong, nên lực lên tầng 1 là $-2k$ và lực lên tầng 2 là $+k$. Tầng 2 cũng tương tự. Tầng 3 chỉ có một tầng cột ở phía dưới, nên phần tử đường chéo của nó là $k$:
$$ \mathsf{K} = k\begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix} , \qquad \mathsf{M} = m\,\mathsf{I} . $$ {#eq:eig-tower}
Ma trận này đối xứng, đúng như @sec:eig-symmetric đòi hỏi. Ngoài ba đường chéo giữa, mọi phần tử đều bằng không, vì mỗi tầng chỉ nối với các tầng kề nó.

::: figure fig:eig-tower-model {fig=f3-11-tower-model width=1}
Tòa tháp dưới dạng một mô hình. (a) Ba tầng khối lượng $m$ trên các tầng cột có độ cứng theo phương ngang $k$, với các độ dịch chuyển $x_1$, $x_2$ và $x_3$ của các tầng. (b) Cũng mô hình đó dưới dạng một chuỗi khối lượng và lò xo đặt nằm ngang, gắn cố định ở chân và tự do ở đỉnh. (c) Ma trận độ cứng của @eq:eig-tower: mỗi lò xo cộng $k$ vào hai phần tử đường chéo và $-k$ vào hai phần tử nối các tầng của nó (được tô cho tầng cột giữa tầng 1 và tầng 2).
:::

## Phương trình bậc ba

Với $\mathsf{M} = m\mathsf{I}$, các mode là các vectơ riêng của $\mathsf{K}/k$, và $\omega^2 = (k/m)\lambda$. Khai triển $\det(\mathsf{K}/k - \lambda\mathsf{I})$ theo hàng thứ nhất, như trong @eq:mtx-det3:
$$ (2 - \lambda)\big[(2 - \lambda)(1 - \lambda) - 1\big] - (1 - \lambda) = 0 , \qquad \lambda^3 - 5\lambda^2 + 6\lambda - 1 = 0 . $$ {#eq:eig-tower-cubic}
Phương trình bậc ba này không có nghiệm đẹp. Nhưng nó dễ vẽ đồ thị, và @fig:eig-tower-cubic cho thấy đồ thị cắt trục hoành ba lần giữa 0 và 4. Chỗ đổi dấu cho biết nghiệm nằm ở đâu: đa thức bằng $-1$ tại $\lambda = 0$ và $+1$ tại $\lambda = 1$, nên có một nghiệm nằm giữa hai giá trị đó. Cứ chia đôi khoảng này, giữ lại nửa có sự đổi dấu, rồi lại chia đôi, bạn sẽ tiến sát tới nghiệm. Chương trình `examples/F3/towermodes` không hề dùng phương trình bậc ba. Nó áp dụng các phép quay Jacobi, như trong @sec:eig-directions, cho tới khi $\mathsf{K}$ thành ma trận đường chéo. Cả hai cách đều cho
$$ \lambda_1 = 0.198 , \qquad \lambda_2 = 1.555 , \qquad \lambda_3 = 3.247 . $$

::: figure fig:eig-tower-cubic {fig=f3-11-tower-cubic width=0.8}
Đa thức đặc trưng bậc ba $p(\lambda) = \lambda^3 - 5\lambda^2 + 6\lambda - 1$ của tòa tháp, @eq:eig-tower-cubic. Đa thức bằng không tại ba trị riêng 0,198; 1,555 và 3,247 (các chấm màu nhấn). Các giá trị $p(0) = -1$, $p(1) = 1$, $p(2) = -1$ và $p(4) = 7$ kẹp ba nghiệm.
:::

Ba con số này vượt qua hai phép kiểm tra cùng lúc. Tổng của chúng là 5,000, bằng vết $2 + 2 + 1$ của $\mathsf{K}/k$. Tích của chúng là 1,000, bằng định thức của $\mathsf{K}/k$. @sec:eig-checks giải thích vì sao các phép kiểm tra này đúng với mọi ma trận.

::: example ex:eig-tower (Các mode của tòa tháp)
Tòa tháp của @fig:eig-opening có $m = \qty{0.200}{kg}$ ở mỗi tầng và $k = \qty{800}{N/m}$ cho mỗi tầng cột. Tìm ba tần số mode và các dạng mode.

*Ước lượng.* Mode thấp nhất làm mọi tầng chuyển động cùng chiều. Nếu toàn bộ khối lượng nằm ở tầng trên cùng, ba tầng cột mắc nối tiếp sẽ tạo thành một lò xo $k/3$ giữ $3m$, nên $\omega = \sqrt{k/9m} = \qty{21}{rad/s}$. Nếu tòa tháp là một khối cứng duy nhất trên một tầng cột, $\omega = \sqrt{k/3m} = \qty{37}{rad/s}$. Trong tòa tháp thật, khối lượng chia đều cho ba tầng, nên $\omega$ thấp nhất nằm giữa hai giá trị này, tức từ 3,4 đến \qty{5.8}{Hz}.

*Tần số.* $\sqrt{k/m} = \sqrt{800/0{,}200} = \qty{63.25}{rad/s}$. Nhân với $\sqrt{\lambda}$ cho mỗi trị riêng:
$$ \omega = \qty{28.15}{rad/s},\ \qty{78.87}{rad/s},\ \qty{113.96}{rad/s} , \qquad f = \qty{4.48}{Hz},\ \qty{12.55}{Hz},\ \qty{18.14}{Hz} . $$

*Dạng mode.* Thay $\lambda_1 = 0{,}198$ vào hàng thứ nhất của $\mathsf{K}/k - \lambda\mathsf{I}$: $1{,}802\,x_1 = x_2$. Khi đó hàng thứ hai cho $x_3 = -x_1 + 1{,}802\,x_2$. Chia tỉ lệ sao cho phần tử lớn nhất bằng 1, và làm tương tự với hai mode kia:
$$ \mathbf{a}_1 = (0.445,\ 0.802,\ 1) , \quad \mathbf{a}_2 = (-1,\ -0.445,\ 0.802) , \quad \mathbf{a}_3 = (0.802,\ -1,\ 0.445) . $$
Các dạng mode này được vẽ trong @fig:eig-opening (b).

*Kiểm tra.* Ước lượng cho 3,4 đến \qty{5.8}{Hz}, và 4,48 nằm trong khoảng đó. Các dạng mode vuông góc với nhau: $\mathbf{a}_1 \cdot \mathbf{a}_2 = -0{,}445 - 0{,}357 + 0{,}802 = 0$. Mode $j$ đổi dấu $j - 1$ lần từ chân lên đỉnh tòa tháp.
:::

Các tần số có tỉ số $1 : 2{,}80 : 4{,}05$. Chúng không phải là bội nguyên của tần số thấp nhất, nên khi bị đẩy ở chân, tòa tháp không bao giờ lặp lại chuyển động cũ. Đó là lí do tầng trên cùng rung lắc hỗn loạn trong @fig:eig-opening (a). Các họa âm của một sợi dây hay một ống có tần số là bội nguyên của tần số thấp nhất, vì thế nó phát ra một nốt nhạc rõ ràng. Với một tòa tháp hay một cái chuông, các tần số không có tỉ số nguyên như vậy.

## Các tầng có khối lượng khác nhau

Đặt một bể nước trên mái, để tầng trên cùng có khối lượng $\mu m$. Bây giờ $\mathsf{M}$ là ma trận đường chéo với các phần tử $m$, $m$ và $\mu m$, và các mode thỏa mãn @eq:eig-generalized, $\mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a}$. Các dạng mode $\mathbf{a}$ không còn là vectơ riêng của $\mathsf{K}$. Một phép đổi biến đưa ta trở lại bài toán đối xứng thông thường. Viết $\mathbf{a} = \mathsf{M}^{-1/2}\mathbf{b}$, trong đó $\mathsf{M}^{-1/2}$ là ma trận đường chéo với các phần tử $1/\sqrt{m_i}$, rồi nhân bên trái với $\mathsf{M}^{-1/2}$:
$$ \mathsf{M}^{-1/2}\,\mathsf{K}\,\mathsf{M}^{-1/2}\,\mathbf{b} = \omega^2\,\mathbf{b} . $$ {#eq:eig-mass-weighted}
Ma trận mới có các phần tử $K_{ij}/\sqrt{m_i m_j}$, và nó vẫn đối xứng. Vậy các trị riêng $\omega^2$ là số thực, và các vectơ riêng $\mathbf{b}$ vuông góc với nhau. Trở về độ dịch chuyển của các tầng, các dạng mode $\mathbf{a}$ chỉ vuông góc với nhau khi mỗi tích được nhân thêm khối lượng tương ứng, $\mathbf{a}_i^\mathsf{T}\mathsf{M}\,\mathbf{a}_j = 0$, như trong @der:cpl-orthogonal. Các chương trình xử lí khối lượng không bằng nhau theo cách này, và @sec:eig-molecules dùng chính dạng đó cho một phân tử.

@fig:eig-mass-ratio cho thấy ba tần số khi mái nặng dần. Với $\mu = 2$, tức một bể nước nặng bằng một tầng, tần số thấp nhất giảm từ 4,48 xuống \qty{3.58}{Hz}, tức giảm \qty{20}{\%}. Tần số cao nhất chỉ giảm từ 18,14 xuống \qty{17.72}{Hz}. Trong mode này, mái nặng hầu như không chuyển động: phần tử của mái trong dạng mode giảm từ 0,445 xuống 0,19. Rất khó làm một vật nặng rung nhanh, nên trong các mode nhanh nó gần như không tham gia.

::: figure fig:eig-mass-ratio {fig=f3-11-mass-ratio width=1}
Tòa tháp của @ex:eig-tower với tầng trên cùng có khối lượng $\mu m$. (a) Ba tần số mode theo $\mu$ từ 0,25 đến 3. Các chấm đánh dấu $\mu = 1$, tòa tháp của @ex:eig-tower, và $\mu = 2$. (b) Độ dịch chuyển của tầng trên cùng trong mỗi mode, khi độ dịch chuyển lớn nhất của mode được lấy bằng 1. Khi $\mu$ tăng, tầng trên cùng chuyển động ít hơn trong mode 2 và mode 3.
:::

::: check chk:eig-tower
1. Viết $\mathsf{K}$ cho một tòa tháp hai tầng với các tầng cột $k$, và tìm $\lambda_1 + \lambda_2$ và $\lambda_1\lambda_2$ mà không giải.
2. Một tòa tháp ba tầng có các trị riêng của @eq:eig-tower-cubic. Các tầng cột của nó được làm cứng gấp đôi. Mỗi tần số thay đổi bao nhiêu lần?
3. Chứng tỏ rằng $\mathbf{a}_1 \cdot \mathbf{a}_3 = 0$ với các dạng mode của @ex:eig-tower.
:::

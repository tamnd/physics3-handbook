---
title: Tìm mode bằng phép bắn
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/06-stl-shooting.md
source_hash: "45b95a09"
translator: agent
reviewed_by: ""
---

Nếu sợi xích mang một con ốc ở đầu dưới, hay ghép từ hai loại xích, thì sao? Chuỗi $S$ không còn khớp, và không bảng nào liệt kê các mode. Máy tính vẫn tìm được chúng, bằng một phương pháp chỉ dùng phép đếm không điểm của @sec:stl-eigen. Bắt đầu ở một đầu, đi từng bước theo phương trình tới đầu kia, và đổi $\lambda$ tới khi điều kiện ở đầu xa được thoả. Phương pháp này gọi là phép bắn, theo hình ảnh người pháo thủ chỉnh góc ngắm tới khi đạn rơi trúng đích.

## Hai phương trình bậc nhất

Viết @eq:stl-form thành hai phương trình bậc nhất. Đặt $Z = p\,X'$. Với sợi xích, $Z$ là lực kéo ngang của lực căng chia cho $\mu g$. Khi đó
$$ X' = \frac{Z}{p} , \qquad Z' = \bigl(q - \lambda w\bigr)\,X . $$ {#eq:stl-shoot}
Dùng $u = x/L$ và $\Lambda = \lambda L$, để sợi xích chạy từ $u = 0$ ở đầu dưới tới $u = 1$ ở móc. Với sợi xích trơn, $p = u$ và $w = 1$. Ở đầu dưới $p = 0$, và phương trình thứ nhất thành $0/0$. Chính phương trình cho giới hạn: tại $u = 0$ nó nói $Z' = -\Lambda X$, và $Z = p X'$ bắt đầu từ không, nên $X' = Z/u \to -\Lambda X$. Đầu dưới chỉ đòi điểm xuất phát $X(0) = 1$ và $Z(0) = 0$.

Với một $\Lambda$ cho trước, đi từ $u = 0$ tới $u = 1$ bằng phương pháp Runge-Kutta bậc bốn cổ điển, qua $N$ bước bằng nhau. Giá trị $X(1)$ tại móc là độ lệch. Một mode là một giá trị $\Lambda$ có độ lệch bằng không. Độ lệch tại $\Lambda = 1{,}2$ là $+0{,}115$, và tại $\Lambda = 1{,}7$ là $-0{,}100$ (@fig:stl-shoot). Vậy có một mode nằm giữa hai giá trị ấy. Phát bắn tại $1{,}2$ không có không điểm nào trên sợi xích, còn phát tại $1{,}7$ có một, nên mode ở giữa là mode 1.

::: figure fig:stl-shoot {fig=f4-08-shoot width=1 interactive=stl-shoot}
Bắn tìm các mode của sợi xích treo, độ cao $u = x/L$ hướng lên trên trang. (a) Các phát bắn từ đầu dưới với $X(0) = 1$, cho $\Lambda = 1{,}2$ (nét đứt), $1{,}4458$ (màu nhấn) và $1{,}7$ (nét chấm). Phát đầu trượt qua bên phải móc, phát cuối qua bên trái, và phát giữa rơi đúng vào móc. (b) Độ lệch tính theo phần của biên độ lớn nhất trên phát bắn, $X(1)/X_{\max}$, theo $\Lambda$ từ $0$ tới $12$. Với sợi xích trơn (màu nhấn), biên độ lớn nhất là $X(0) = 1$, nên tỉ số chính là $X(1)$. Đường nét đứt là sợi xích có một hạt nặng bằng chính nó ở đầu dưới. Các không điểm là các giá trị riêng: $1{,}4458$ và $7{,}6178$ cho sợi xích trơn, $1{,}1160$ cho sợi xích có hạt. Trong hình động, thanh trượt đặt $\Lambda$ từ $0{,}5$ tới $12$ và khối lượng hạt từ $0$ tới $2$ lần khối lượng sợi xích. Ô số đọc cho ba số: độ lệch, tỉ số giữa độ lệch và biên độ lớn nhất, và số không điểm.
:::

## Chia đôi

Chia đôi khoảng kẹp hết lần này tới lần khác. Bắn ở điểm giữa $\Lambda = 1{,}5$, lệch $-0{,}023$. Dấu ấy trùng dấu độ lệch tại $1{,}7$, nên mode nằm trong $[1{,}2;\ 1{,}5]$. Mỗi phát bắn chia đôi khoảng kẹp. Bắt đầu từ $[1;\ 2]$, mười phát thu hẹp nó còn $[1{,}4453;\ 1{,}4463]$, và hai mươi phát còn độ rộng dưới $10^{-6}$:

| Phát | $\Lambda$ | Độ lệch $X(1)$ | Khoảng kẹp sau đó |
| --- | --- | --- | --- |
| 1 | 1,5 | $-0{,}0230$ | $[1;\ 1{,}5]$ |
| 2 | 1,25 | $+0{,}0904$ | $[1{,}25;\ 1{,}5]$ |
| 3 | 1,375 | $+0{,}0313$ | $[1{,}375;\ 1{,}5]$ |
| 4 | 1,4375 | $+0{,}0036$ | $[1{,}4375;\ 1{,}5]$ |
| 5 | 1,46875 | $-0{,}0098$ | $[1{,}4375;\ 1{,}46875]$ |
| 10 | 1,44629 | $-0{,}0002$ | $[1{,}44531;\ 1{,}44629]$ |

Phép chia đôi chậm, nhưng không thể hỏng khi khoảng kẹp chứa một lần đổi dấu. Phép đếm không điểm cho biết khoảng kẹp chứa mode nào. Một phát bắn có $k$ không điểm bên trong nằm trên $\lambda_k$ và dưới $\lambda_{k + 1}$. Vậy muốn tìm mode 3, hãy tìm $\Lambda$ tại đó số không điểm nhảy từ $2$ lên $3$.

::: example ex:stl-shoot-bead (Sợi xích có hạt)
Một hạt có khối lượng bằng sợi xích treo ở đầu dưới một sợi xích dài \qty{80}{cm}. Tìm tần số của mode thứ nhất bằng phép bắn.

*Ước lượng.* Nếu toàn bộ khối lượng dồn ở đầu dưới, sợi xích sẽ là một con lắc với $\lambda_1 L = 1$. Một nửa khối lượng nằm ở hạt hẳn kéo $\lambda_1 L$ từ $1{,}4458$ xuống khá gần $1$.

*Lời giải.* Với $m = 1$, @exr:stl-bead cho lực căng $p = u + m$ và điều kiện ở đầu dưới $X'(0) = -\Lambda X(0)$. Vậy xuất phát với $X(0) = 1$ và $Z(0) = p(0)X'(0) = -m\Lambda$. Chia đôi từ $[0{,}5;\ 2]$ với $N = 200$ bước cho
$$ \lambda_1 L = 1.11603 , \qquad f_1 = \frac{1}{2\pi}\sqrt{\frac{g\,\lambda_1 L}{L}} = \frac{1}{2\pi}\sqrt{\frac{\qty{9.81}{m/s^2}\times1.11603}{\qty{0.80}{m}}} = \qty{0.5888}{Hz} . $$
Hạt hạ tần số từ \qty{0.6701}{Hz} xuống \qty{0.5888}{Hz}.

*Kiểm tra.* Dạng thử thẳng của @exr:stl-bead cho $(1/2 + 1)/(1/3 + 1) = 1{,}125$, cao hơn $1{,}11603$ là \qty{0.80}{\%}, nằm về phía cao, đúng như một cận Rayleigh phải có. Giá trị riêng thứ hai nhảy từ $7{,}6178$ lên $16{,}660$, vì hạt nặng gần như đứng yên trong mode 2.
:::

## Bao nhiêu bước

Một phát bắn cần bao nhiêu bước? Kết quả từ một chương trình cần được kiểm tra, và sợi xích trơn có sẵn một phép kiểm tra: $\lambda_1 L = 1{,}44580$ từ chuỗi của @sec:stl-form. Bắn nó với các số bước khác nhau rồi so sánh (@fig:stl-shoot-error). Với Runge-Kutta, sai số là $5{,}7 \times 10^{-5}$ khi $N = 10$ và $4{,}3 \times 10^{-6}$ khi $N = 20$. Mỗi lần gấp đôi $N$ chia sai số cho khoảng 14, gần với $2^4 = 16$ của một phương pháp bậc bốn. Bước Euler đơn giản, $X \to X + hX'$, có sai số $0{,}17$ khi $N = 10$ và chỉ giảm một nửa mỗi lần gấp đôi. Với $N = 160$ sai số vẫn còn $0{,}012$, tức tần số lệch \qty{0.4}{\%}.

::: figure fig:stl-shoot-error {fig=f4-08-shoot-error width=0.8}
Sai số của $\lambda_1 L$ của sợi xích trơn tìm bằng phép bắn, theo số bước $N$ từ $10$ tới $160$, trên thang logarit. Runge-Kutta bậc bốn (màu nhấn) giảm khoảng 14 lần mỗi lần gấp đôi, còn bước Euler (nét đứt) chỉ giảm 2 lần.
:::

Cùng một chương trình bắn được mọi sợi xích, mọi thanh và mọi sợi dây, vì chỉ $p$, $q$ và $w$ thay đổi. Đầu bị giữ cho $X = 0$, đầu tự do cho $Z = 0$, và đầu có $p = 0$ chỉ cần một điểm xuất phát hữu hạn. Ở chỗ $p$ hay $w$ nhảy bậc, như chỗ nối của sợi dây hai mật độ, hãy cho một bước kết thúc đúng tại chỗ nhảy, để không bước nào vắt qua nó.

::: check chk:stl-shooting
1. Một phát bắn cho sợi xích trơn tại $\Lambda = 10$ có hai không điểm trên sợi xích. Số $10$ nằm giữa hai giá trị riêng nào?
2. Cần bao nhiêu lần chia đôi để khoảng kẹp rộng $1$ còn $10^{-6}$?
3. Vì sao đầu tự do cho điểm xuất phát $Z = 0$?
:::

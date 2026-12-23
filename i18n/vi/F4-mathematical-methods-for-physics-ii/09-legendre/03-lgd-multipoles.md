---
title: Các đa cực
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/03-lgd-multipoles.md
source_hash: "ebfae953"
translator: agent
reviewed_by: ""
---

Nhìn từ xa, một đám điện tích trông như một điểm. Nếu tổng điện tích bằng không, nó trông như một lưỡng cực, và nếu cả lưỡng cực cũng bằng không thì trông như thứ còn yếu hơn nữa. Nghịch đảo khoảng cách trong @eq:lgd-inverse biến hình ảnh này thành một chuỗi. Mỗi số hạng có lũy thừa riêng của $1/r$ và hình riêng $P_\ell$ trên mặt cầu, nên chỉ vài con số đã mô tả được trường của cả đám điện tích.

## Tách thế theo khoảng cách

Đặt các điện tích $q_i$ tại các điểm $\mathbf{r}_i$, tất cả cách tâm không quá $R$. Tại điểm $\mathbf{r}$ có $r > R$, thay @eq:lgd-inverse vào tổng các thế điểm, với $r_> = r$ và $r_< = r_i$:
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\sum_{\ell=0}^{\infty}\frac{1}{r^{\ell+1}}\sum_i q_i\,r_i^\ell\,P_\ell(\cos\gamma_i) , $$ {#eq:lgd-multipole}
trong đó $\gamma_i$ là góc giữa $\mathbf{r}$ và $\mathbf{r}_i$. Đây là **khai triển đa cực**. Số hạng $\ell = 0$ là đơn cực, $\ell = 1$ là lưỡng cực, $\ell = 2$ là tứ cực và $\ell = 3$ là bát cực. Với đám điện tích liên tục, tổng theo $i$ trở thành tích phân theo mật độ điện tích.

Chuỗi gọn nhất khi mọi điện tích nằm trên trục $z$. Khi đó $\gamma_i$ bằng $\theta$ với điện tích ở trên tâm và bằng $\pi - \theta$ với điện tích ở dưới tâm. Vì $P_\ell(-x) = (-1)^\ell P_\ell(x)$, cả hai trường hợp gộp được vào một mômen cho mỗi $\ell$:
$$ V(r, \theta) = \frac{1}{4\pi\varepsilon_0}\sum_{\ell=0}^{\infty}\frac{Q_\ell}{r^{\ell+1}}\,P_\ell(\cos\theta) , \qquad Q_\ell = \sum_i q_i\,z_i^\ell . $$ {#eq:lgd-axial-moments}
Ở đây $Q_0$ là tổng điện tích và $Q_1$ là mômen lưỡng cực $p$. Đây chính là @eq:lgd-axial ở bên ngoài các điện tích, nhưng nay các hệ số $B_\ell$ được gọi tên theo những điện tích tạo ra chúng.

@fig:lgd-multipoles cho thấy ba số hạng đầu. Mỗi số hạng có hình $P_\ell(\cos\theta)$ trên mọi mặt cầu quanh tâm. Đơn cực như nhau theo mọi hướng. Lưỡng cực dương ở một phía và âm ở phía kia. Tứ cực cùng dấu ở hai cực và trái dấu quanh xích đạo.

::: figure fig:lgd-multipoles {fig=f4-09-multipoles width=1}
Ba đa cực đầu tiên, mỗi đa cực gồm các điện tích điểm trên trục, với các đường đẳng thế trong một mặt phẳng chứa trục. (a) Đơn cực: một điện tích $q$. (b) Lưỡng cực: $q$ và $-q$. (c) Tứ cực: $q$, $-2q$ và $q$. Giá trị dương vẽ nét liền, giá trị âm vẽ nét đứt. Ở xa, các đường đẳng thế theo $P_0$, $P_1$ và $P_2$ của $\cos\theta$.
:::

## Ở xa, số hạng thấp nhất thắng

Số hạng $\ell$ giảm như $1/r^{\ell+1}$. Mỗi bước tăng $\ell$ thêm một thừa số $r_i/r$, nên ở xa các điện tích, các số hạng co lại như một cấp số nhân. Mômen khác không đầu tiên quyết định trường ở xa. Một phân tử trung hòa như nước có $Q_0 = 0$ và có lưỡng cực, nên thế giảm như $1/r^2$. Phân tử cacbon điôxit không có lưỡng cực do đối xứng, và thế giảm như $1/r^3$.

Từ trường tĩnh hòan toàn không có đơn cực. Bên ngoài các nguồn, $\mathbf{B} = -\mu_0\nabla\Phi$ với $\nabla^2\Phi = 0$, nên @eq:lgd-multipole đúng cho $\Phi$, chỉ thiếu số hạng $\ell = 0$. Ở xa một nam châm, hay xa lõi Trái Đất, lưỡng cực thắng. Ở gần hơn, các số hạng cao lộ ra, và đó là lí do từ trường trên Nam Mỹ yếu đến vậy.

::: example ex:lgd-three-charges (Tứ cực thẳng)
Các điện tích $q$, $-2q$ và $q$ nằm trên trục $z$ tại $z = d$, $0$ và $-d$, với $q = \qty{1}{nC}$ và $d = \qty{1}{cm}$. Tìm thế tại $r = \qty{5}{cm}$ trên trục và trên xích đạo, tính chính xác và tính từ các đa cực.

*Ước lượng.* Tổng điện tích và lưỡng cực bằng không, nên tứ cực thắng. Độ lớn của tứ cực cỡ $kq\,d^2/r^3 = \qty{7.2}{V}$, với $k = 1/(4\pi\varepsilon_0) = \qty{8.988e9}{N.m^2/C^2}$.

*Lời giải.* Các mômen là $Q_0 = 0$, $Q_1 = qd - qd = 0$, và với $\ell \ge 2$ chẵn, $Q_\ell = q\,d^\ell + q\,(-d)^\ell = 2q\,d^\ell$. Các mômen lẻ bằng không. Số hạng tứ cực là
$$ V_2 = \frac{2k\,q\,d^2}{r^3}\,P_2(\cos\theta) , $$
bằng \qty{14.380}{V} trên trục, còn trên xích đạo bằng một nửa giá trị đó và trái dấu. Tổng chính xác của ba thế điểm là \qty{14.979}{V} trên trục và \qty{-6.981}{V} trên xích đạo. Tứ cực thấp hơn \qty{4.0}{\%} trên trục và lớn hơn \qty{3.0}{\%} về độ lớn trên xích đạo. Thêm số hạng $\ell = 4$ đưa cả hai vào trong \qty{0.2}{\%}: \qty{14.955}{V} và \qty{-6.974}{V}. @fig:lgd-three-charges cho thấy điện thế trên cả đường tròn.

*Kiểm tra.* Mỗi bước tăng $\ell$ thêm thừa số $(d/r)^2 = 0{,}04$ nhân với tỉ số của các $P_\ell$. Trên trục, tỉ số các $P_\ell$ bằng $1$, và hai sai số \qty{4.0}{\%} và \qty{0.16}{\%} chênh nhau đúng thừa số ấy.
:::

::: figure fig:lgd-three-charges {fig=f4-09-three-charges width=1 interactive=lgd-three-charges}
Thế của @ex:lgd-three-charges trên đường tròn $r = \qty{5}{cm}$, theo $\theta$. (a) Giá trị chính xác (màu nhấn), số hạng tứ cực (nét đứt) và tổng tới $\ell = 4$ (nét mảnh), nằm trên đường chính xác. (b) Sai số của hai tổng, tính theo phần trăm của giá trị lớn nhất, \qty{14.979}{V}. Trong hình động, bạn chọn bán kính đường tròn và số hạng cuối của tổng, rồi xem sai số tăng lên khi đường tròn co lại về phía các điện tích.
:::

## Chỗ chuỗi thất bại

Trên trục của @ex:lgd-three-charges, tổng là một cấp số nhân. Với $\theta = 0$ mọi $P_\ell$ bằng $1$, và
$$ V = \frac{2k\,q}{r}\left(\frac{d^2}{r^2} + \frac{d^4}{r^4} + \frac{d^6}{r^6} + \dots\right) = \frac{2k\,q\,d^2}{r\,(r^2 - d^2)} . $$
Dạng đóng này đúng với $r > d$. Khi $r$ giảm xuống $d$, tỉ số $d^2/r^2$ đạt $1$, và chuỗi thôi tiến lại gần (@fig:lgd-range). Bên trong, khi $r < d$, chuỗi phân kì, dù thế giữa các điện tích vẫn hữu hạn.

Quy tắc này đúng với mọi đám điện tích. Chuỗi của @eq:lgd-multipole hội tụ bên ngoài mặt cầu đi qua điện tích xa nhất, và điểm càng gần mặt cầu đó thì càng cần nhiều số hạng. Bên trong các điện tích, khai triển phải dùng các lũy thừa $r^\ell$. Những số hạng phù hợp tùy vào chỗ ta đứng, như trong @eq:lgd-axial.

::: figure fig:lgd-range {fig=f4-09-range width=1}
Chuỗi của @ex:lgd-three-charges trên trục, theo $r/d$. (a) Trên thang logarit, các số hạng $\ell = 2$, $4$ và $6$ giảm như $(d/r)^{\ell+1}$, với hệ số góc $-3$, $-5$ và $-7$, và đều gặp nhau tại $r = d$. (b) Các tổng tới $\ell = 2$, $4$ và $10$ chia cho giá trị chính xác, với $r$ từ $d$ tới $4d$. Ở xa chúng tiến về $1$, và càng hụt nhiều khi $r$ giảm xuống $d$ (đường nét đứt).
:::

Các mômen phụ thuộc vào chỗ đặt tâm. Một điện tích $q$ tại $z = s$ có $Q_1 = qs$, một lưỡng cực, dù chẳng có lưỡng cực nào ở đó. Chỉ mômen khác không đầu tiên là như nhau với mọi tâm. Với Trái Đất điều này quan trọng: tâm tốt nhất cho lưỡng cực Trái Đất cách tâm hình học vài trăm kilômét. Phần thứ hai của chương tìm ra tâm ấy từ các hệ số bậc 2.

::: check chk:lgd-multipoles
1. Một điện tích $2q$ ở tâm và các điện tích $-q$ tại $z = \pm d$. Mômen khác không đầu tiên là gì? Ở xa thế giảm ra sao?
2. Một la bàn cách nam châm \qty{1}{m} cảm nhận chủ yếu đa cực nào của nam châm? Vì sao?
3. Vì sao chuỗi của @eq:lgd-axial-moments cho @ex:lgd-three-charges thất bại tại $r = \qty{0.5}{cm}$ trên trục?
:::

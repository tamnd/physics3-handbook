---
title: Spin theo hướng bất kì
source: content/Q2-quantum-mechanics/09-spin-one-half/03-spn-directions.md
source_hash: "26a624d9"
translator: agent
reviewed_by: ""
---

Bạn xoay nam châm của mình, và nó không chỉ dọc theo $x$, không dọc theo $y$, cũng không dọc theo $z$. Bây giờ spin trả lời thế nào? Ở Q1, thí nghiệm cho quy tắc $\cos^2\frac{\theta}{2}$, với một nửa của góc (@eq:stg-tilted). Ở đó, nó là một sự thật không có lí do. Đây là lí do.

## Bảng của một hướng

Một hướng là một mũi tên có độ dài 1. Ta cho nó bằng hai góc: $\theta$ tính từ trục $z$, và $\phi$ quanh trục này, đếm từ $x$ về phía $y$:
$$ \mathbf{n} = (\sin\theta\cos\phi,\; \sin\theta\sin\phi,\; \cos\theta) . $$ {#eq:spn-n}
Thành phần của một mũi tên bình thường dọc theo $\mathbf{n}$ là $n_xS_x + n_yS_y + n_zS_z$. Với các toán tử, ta lấy đúng tổng ấy. Ta đã làm như vậy với động lượng trong không gian, và không cách nào khác đối xử với mọi trục như nhau. Vậy thành phần của spin dọc theo $\mathbf{n}$ bằng $\frac12\hbar$ nhân với
$$ \hat{\sigma}_{\mathbf{n}} = n_x\hat{\sigma}_x + n_y\hat{\sigma}_y + n_z\hat{\sigma}_z = \begin{pmatrix} \cos\theta & \sin\theta\,e^{-i\phi} \\ \sin\theta\,e^{i\phi} & -\cos\theta \end{pmatrix} . $$ {#eq:spn-sigma-n}
Đây là một bảng có $c_0 = 0$ và mũi tên dài 1. Theo @eq:spn-values, nó có các giá trị $+1$ và $-1$. Vậy nam châm nào cũng cho hai chùm với $\pm\frac12\hbar$, dù nó hướng về đâu. Thí nghiệm đã nói thế ngay từ đầu.

## Trạng thái của một hướng

Trạng thái nào chắc chắn cho $+1$?

::: derivation der:spn-half-angle (Một nửa của góc)
Dòng đầu của $\hat{\sigma}_{\mathbf{n}}\lvert\psi\rangle = \lvert\psi\rangle$ cho danh sách $(a, b)$ là
$$ (1 - \cos\theta)\,a = \sin\theta\,e^{-i\phi}\,b . $$
Hãy dùng hai công thức $1 - \cos\theta = 2\sin^2\frac{\theta}{2}$ và $\sin\theta = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2}$. Thừa số $2\sin\frac{\theta}{2}$ mất đi, và
$$ \sin\tfrac{\theta}{2}\;a = \cos\tfrac{\theta}{2}\;e^{-i\phi}\,b . $$
Vậy $a = \cos\frac{\theta}{2}$ và $b = e^{i\phi}\sin\frac{\theta}{2}$ là một nghiệm. Nó có độ dài 1. Khi $\theta = 0$, bạn không được chia cho $\sin\frac{\theta}{2}$. Nhưng lúc ấy $\mathbf{n}$ là trục $z$, và nghiệm cho $(1, 0)$, đúng như phải có.
:::

Trạng thái của một spin dọc theo $\mathbf{n}$ là
$$ \lvert{+\mathbf{n}}\rangle = \cos\tfrac{\theta}{2}\,\lvert{+z}\rangle + e^{i\phi}\sin\tfrac{\theta}{2}\,\lvert{-z}\rangle . $$ {#eq:spn-n-state}
Hướng có góc $\theta$, còn trạng thái có một nửa của góc ấy. Góc la bàn $\phi$ của hướng là góc giữa hai kim.

Bây giờ quy tắc của Q1 chỉ là một dòng. Một nguyên tử đến từ bộ lọc $+z$, và nam châm tiếp theo hướng dọc theo $\mathbf{n}$. Tích trong $\langle{+\mathbf{n}}\vert{+z}\rangle$ là $\cos\frac{\theta}{2}$. Xác suất là bình phương của nó,
$$ P_+ = \cos^2\tfrac{\theta}{2} = \tfrac12\,(1 + \cos\theta) . $$ {#eq:spn-tilted}

Vì sao lại một nửa? Hai hướng ngược nhau, cách nhau $180°$ trong không gian, loại trừ nhau. Vậy các trạng thái của chúng phải trực giao, tức là vuông góc, ở $90°$. Góc vuông giữa hai trạng thái đóng vai trò mà góc $180°$ đóng giữa hai hướng, @fig:spn-half. Với photon không có hệ số hai này, vì ở đó đối lập với một tấm phim là tấm phim xoay đi $90°$. Công thức với $\theta$ cho ánh sáng và công thức với $\frac{\theta}{2}$ cho nguyên tử là cùng một công thức.

::: figure fig:spn-half {fig=q2-09-half width=1}
Bốn hướng trong không gian (hàng trên) và các trạng thái của chúng (hàng dưới). Mũi tên của trạng thái có hai hình chiếu là hai thành phần. Nó quay chậm bằng một nửa. Khi hướng đã đến phía đối diện, trạng thái mới vuông góc với trạng thái đầu.
:::

::: example ex:spn-sixty (Một nam châm ở $60°$)
Một nam châm nghiêng $60°$ từ $z$ về phía $x$. Hãy tìm bảng của nó, trạng thái của chùm trên, và kết quả cho các nguyên tử ở $\lvert{+z}\rangle$.

*Bảng.* Với $\phi = 0$, các hàng của $\hat{\sigma}_{\mathbf{n}}$ là $(0{,}500;\ 0{,}866)$ và $(0{,}866;\ -0{,}500)$.

*Trạng thái.* Một nửa của góc là $30°$. Vậy danh sách là $(0{,}866;\ 0{,}500)$. Hãy thử hàng thứ nhất: $0{,}500 \times 0{,}866 + 0{,}866 \times 0{,}500 = 0{,}866$. Trạng thái trở lại nguyên vẹn.

*Xác suất.* $P_+ = 0{,}866^2 = 0{,}75$ và $P_- = 0{,}25$. Trong 100 nguyên tử, khoảng 75 nguyên tử đi qua. Trung bình là $0{,}75 - 0{,}25 = 0{,}50$, tính theo đơn vị $\frac12\hbar$. Con số ở góc trên bên trái của bảng cũng nói đúng như vậy.
:::

## Trạng thái nào cũng chỉ về một hướng

Mỗi hướng có một trạng thái. Vậy mỗi trạng thái có một hướng không? Lấy một danh sách $(a, b)$ bất kì có độ dài 1. Tách ra một pha chung, sao cho $a$ là số thực không âm. Khi đó $a$ nằm giữa 0 và 1, và có một góc $\theta$ giữa $0°$ và $180°$ mà $a = \cos\frac{\theta}{2}$. Độ lớn của $b$ khi ấy là $\sin\frac{\theta}{2}$, vì các bình phương cộng lại bằng 1. Pha còn lại của $b$ chính là $\phi$. Đó là @eq:spn-n-state, và không còn thừa gì.

Vậy mọi trạng thái của spin một nửa đều cho câu trả lời chắc chắn theo một hướng nào đó. Không spin nào bỏ ngỏ theo mọi hướng. Mỗi trạng thái ứng với đúng một điểm trên một quả cầu, và ngược lại, @fig:spn-ball. Cực trên là $\lvert{+z}\rangle$, cực dưới là $\lvert{-z}\rangle$, và trên xích đạo, hai đồng hồ có kim dài bằng nhau. Sách vở gọi nó là quả cầu Bloch.

::: figure fig:spn-ball {fig=q2-09-ball width=1}
(a) Quả cầu của các hướng. Mỗi điểm ứng với một trạng thái. Hai cực là hai trạng thái của cơ sở, còn $x$ và $y$ nằm trên xích đạo. (b) Hai biên độ của điểm được đánh dấu, với $\theta = 60°$ và $\phi = 45°$. Góc $\theta$ quyết định độ dài của các kim, còn $\phi$ là góc giữa hai kim.
:::

Muốn tìm hướng của một trạng thái cho trước, hãy dùng các giá trị trung bình. Với $\lvert{+\mathbf{n}}\rangle$, trung bình của $\hat{\sigma}_z$ là $\cos^2\frac{\theta}{2} - \sin^2\frac{\theta}{2} = \cos\theta$, và đó là $n_z$. Hai trung bình kia cho $n_x$ và $n_y$. Vậy
$$ \langle\hat{\mathbf{S}}\rangle = \tfrac12\hbar\,\mathbf{n} . $$ {#eq:spn-mean-arrow}
Ba giá trị trung bình cư xử như các thành phần của một mũi tên dài $\frac12\hbar$. Đây là mũi tên trong sách vở, và nó là một hình ảnh tốt, miễn là bạn nhớ nó là gì. Nó cho các giá trị trung bình. Một phép đo riêng lẻ theo trục khác không cho hình chiếu của mũi tên. Nó cho $+\frac12\hbar$ hoặc $-\frac12\hbar$.

Với hai hướng bất kì có một quy tắc ngắn. Cho spin chỉ theo $\mathbf{m}$, và nam châm hướng theo $\mathbf{n}$. Trung bình của $\hat{\sigma}_{\mathbf{n}}$ là hình chiếu của $\mathbf{m}$ lên $\mathbf{n}$, tức là cosin của góc $\vartheta$ giữa chúng. Nó cũng bằng $P_+ - P_-$, mà $P_+ + P_- = 1$. Vậy
$$ \bigl|\langle{+\mathbf{n}}\vert{+\mathbf{m}}\rangle\bigr|^2 = \tfrac12\,(1 + \mathbf{n}\cdot\mathbf{m}) = \cos^2\tfrac{\vartheta}{2} . $$ {#eq:spn-two-directions}
Chỉ góc giữa hai hướng là quan trọng, đúng như phải thế trong một không gian không có trục nào đặc biệt.

::: example ex:spn-where (Nó chỉ về đâu?)
Hãy tìm hướng ứng với danh sách $(0{,}8;\ 0{,}6i)$ của @ex:spn-list, và trạng thái của một spin dọc theo $-y$.

*Câu thứ nhất.* $a = 0{,}8$ đã là số thực. $\cos\frac{\theta}{2} = 0{,}8$ cho $\frac{\theta}{2} = 36{,}9°$, nên $\theta = 73{,}7°$. Pha của $b$ là $90°$, nên $\phi = 90°$. Spin chỉ về phía $y$ và ngẩng lên $16{,}3°$ trên xích đạo.

*Kiểm tra.* $n_y = \sin 73{,}7° = 0{,}96$. Vậy nam châm dọc theo $y$ cho $P_+ = \frac12(1 + 0{,}96) = 0{,}98$, như trước.

*Câu thứ hai.* Với $-y$, các góc là $\theta = 90°$ và $\phi = 270°$. Vì $\cos 45° = \sin 45° = 1/\sqrt2$ và $e^{i\,270°} = -i$, danh sách là $(1, -i)/\sqrt2$. Đó là @eq:spn-y.
:::

Trạng thái nào cũng chỉ về một hướng: đó là món quà riêng của spin một nửa. Hãy xem $\lvert 1, 0\rangle$ trong @ex:agm-two-tilts. Ở đó cả ba giá trị trung bình đều bằng không. Trạng thái ấy không có hướng nào hết, dù nó là một trạng thái hoàn toàn bình thường.

Hãy nhìn @eq:spn-n-state thêm một lần. Cho $\theta$ tăng chậm từ 0, và đừng dừng ở $180°$. Ở $360°$, hướng đã về lại cực trên. Trạng thái là $\cos 180°\,\lvert{+z}\rangle = -\lvert{+z}\rangle$. Nó trở về với một dấu trừ. Với một spin đơn độc, không ai thấy được dấu chung. Nhưng hãy nhớ đến neutron ở đầu chương. Một phần sóng của nó đã quay trọn một vòng, còn phần kia thì chưa. Khi ấy dấu trừ có ý nghĩa.

::: check chk:spn-directions
1. Hãy tìm trạng thái của một spin ở $\theta = 120°$ và $\phi = 0$. Nam châm dọc theo $z$ cho thấy gì?
2. Một spin chỉ theo $+x$. Một nam châm hướng theo $+y$. $P_+$ bằng bao nhiêu? Bạn có cần đến các danh sách để trả lời không?
3. Một spin ở trạng thái $\lvert\psi\rangle$ có các trung bình $\langle\sigma_x\rangle = 0{,}6$ và $\langle\sigma_z\rangle = 0$. $\langle\sigma_y\rangle$ có thể lớn nhất là bao nhiêu?
:::

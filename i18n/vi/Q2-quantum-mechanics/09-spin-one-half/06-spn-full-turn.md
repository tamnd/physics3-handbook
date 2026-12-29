---
title: Hai vòng mới trở về
source: content/Q2-quantum-mechanics/09-spin-one-half/06-spn-full-turn.md
source_hash: "d5ff64c3"
translator: agent
reviewed_by: ""
---

Ở Mục 3, một spin đi một vòng quanh quả cầu, và trạng thái của nó trở về với một dấu trừ. Một spin đơn độc không để lộ dấu ấy. Bây giờ bạn đã có một cỗ máy quay spin, và một tinh thể tách sóng thành hai phần. Dùng cả hai, bạn làm cho dấu trừ hiện ra.

## Toán tử của một phép quay

Từ trường dọc theo $z$ đã quay spin đi một góc $\alpha = \omega_\mathrm{L}t$. Toán tử làm việc này là $e^{-i\hat{H}t/\hbar}$, và với $\hat{H} = \omega_\mathrm{L}\hat{S}_z$, nó là $e^{-i\alpha\hat{\sigma}_z/2}$. Trong đó chỉ có góc quay. Từ trường mạnh bao nhiêu, mất bao lâu, điều đó không còn quan trọng. Với phép quay quanh một trục $\mathbf{n}$ bất kì, hãy đặt $\hat{\sigma}_{\mathbf{n}}$ vào chỗ của $\hat{\sigma}_z$.

::: derivation der:spn-turn (Phép quay viết thành bảng)
Hàm của một toán tử tác dụng lên mỗi trạng thái riêng bằng chính hàm ấy của giá trị riêng (@sec:brk-basis). $\hat{\sigma}_{\mathbf{n}}$ có các giá trị $+1$ và $-1$. Vậy toán tử quay cho các thừa số
$$ e^{-i\alpha/2} = \cos\tfrac{\alpha}{2} - i\sin\tfrac{\alpha}{2} \qquad \text{và} \qquad e^{+i\alpha/2} = \cos\tfrac{\alpha}{2} + i\sin\tfrac{\alpha}{2} . $$
Cả hai có dạng $\cos\frac{\alpha}{2} - i\,(\pm1)\sin\frac{\alpha}{2}$. Hãy thay giá trị bằng toán tử của nó:
$$ \hat{R}_{\mathbf{n}}(\alpha) = e^{-i\alpha\hat{\sigma}_{\mathbf{n}}/2} = \cos\tfrac{\alpha}{2} - i\,\hat{\sigma}_{\mathbf{n}}\sin\tfrac{\alpha}{2} . $$ {#eq:spn-turn}
:::

Hãy thử nó với một phép quay bạn đã biết. Quay $\lvert{+z}\rangle$ quanh trục $y$ một góc $\theta$. $\hat{\sigma}_y$ biến $(1, 0)$ thành $(0, i)$, nên kết quả là danh sách $(\cos\frac{\theta}{2}, \sin\frac{\theta}{2})$. Đó là trạng thái ở góc $\theta$ tính từ $z$ về phía $x$, như trong @eq:spn-n-state.

Bây giờ hãy đặt vào một vòng trọn vẹn. Cosin của $180°$ là $-1$, và sin của nó bằng không:
$$ \hat{R}_{\mathbf{n}}(360°) = -1 , \qquad \hat{R}_{\mathbf{n}}(720°) = 1 . $$ {#eq:spn-full-turn}
Điều này đúng với mọi trục và mọi trạng thái. Mũi tên chỉ hướng trở về sau một vòng, còn trạng thái trở về sau hai vòng, @fig:spn-two-turns.

::: figure fig:spn-two-turns {fig=q2-09-two-turns width=1}
Một electron lúc đầu có spin dọc theo $+x$, trong từ trường dọc theo $z$. Hàng trên: hướng của spin, nhìn ngược chiều từ trường. Hàng giữa và hàng dưới: các biên độ của $\lvert{+z}\rangle$ và $\lvert{-z}\rangle$. Sau $360°$, hướng đã trở về, còn cả hai kim đều ngược với lúc đầu.
:::

Có thể bạn muốn sửa điều này bằng cách chọn pha khéo hơn. Không được đâu. Hai nửa vòng quanh cùng một trục làm thành một vòng. Nửa vòng là $-i\,\hat{\sigma}_{\mathbf{n}}$, và bình phương của nó là $-1$. Nếu bạn cho mỗi nửa vòng thêm một thừa số $i$, dấu trừ này mất đi. Nhưng các nửa vòng quanh $x$, $y$ và $z$ còn phải khớp với nhau, và ở đó một dấu trừ lại hiện ra (@exr:spn-no-repair). Bài thực hành của chương này cho thấy cùng điều đó với một chiếc thắt lưng (@lab:spn-belt).

## Hai chùm làm lộ dấu như thế nào

Một dấu chung không làm thay đổi xác suất nào. Vì vậy bạn cần một phần sóng thứ hai không bị quay. Trong @fig:spn-opening, lớp tinh thể thứ nhất tách sóng của mỗi neutron, và một phần đi qua nam châm. Ở lớp cuối, hai phần gặp nhau. Với máy đếm thứ nhất, chúng cộng lại, còn với máy đếm thứ hai, chúng trừ đi nhau.

::: derivation der:spn-two-paths (Dấu trừ trong các số đếm)
Cho neutron bắt đầu với một trạng thái spin $\lvert\psi\rangle$ bất kì. Với máy đếm thứ nhất, phần spin ở phía sau tinh thể là $\frac12(1 + \hat{R})\lvert\psi\rangle$, trong đó $\hat{R} = \hat{R}_{\mathbf{n}}(\alpha)$. Bình phương độ dài của nó là
$$ P_1 = \tfrac14\,\langle\psi\rvert\,(1 + \hat{R}^\dagger)(1 + \hat{R})\,\lvert\psi\rangle = \tfrac14\,\bigl(2 + \langle\psi\rvert\,\hat{R} + \hat{R}^\dagger\,\lvert\psi\rangle\bigr) , $$
vì $\hat{R}^\dagger\hat{R} = 1$. Trong tổng $\hat{R} + \hat{R}^\dagger$, các số hạng có $i$ triệt tiêu, và còn lại $2\cos\frac{\alpha}{2}$. Đó là một số, nên trạng thái $\lvert\psi\rangle$ biến mất khỏi kết quả.
:::

Hai máy đếm nhận được các phần
$$ P_1 = \tfrac12\,\bigl(1 + \cos\tfrac{\alpha}{2}\bigr) , \qquad P_2 = \tfrac12\,\bigl(1 - \cos\tfrac{\alpha}{2}\bigr) . $$ {#eq:spn-paths}
Không có từ trường, mọi neutron đến máy đếm thứ nhất. Sau đúng một vòng, tất cả đến máy đếm thứ hai. Sau hai vòng, các số đếm cũ trở lại. Kết quả không phụ thuộc vào spin lúc đầu. Vì thế chùm neutron không cần bộ lọc spin nào.

::: figure fig:spn-paths {fig=q2-09-paths width=1 interactive=spn-turn}
(a) Hai phần khi gặp nhau, với spin dọc theo từ trường. Kim của con đường tự do màu đen, kim của phần bị quay màu đỏ, và mũi tên đứt nét là tổng của chúng. (b) Phần của mỗi máy đếm theo góc quay, @eq:spn-paths. Trong hình động, bạn chọn từ trường và gửi từng neutron.
:::

Một tinh thể thật không hoàn hảo. Hai con đường của nó hơi khác nhau, và điều này thêm một pha cố định giữa hai phần. Nhóm năm 1975 đã tận dụng nó. Họ chỉnh pha này sao cho khi không có từ trường, phần hơn của máy đếm thứ nhất là nhỏ nhất. Vì thế phần hơn bắt đầu từ đáy rồi tăng lên trước đã, như trong @fig:spn-opening (b).

::: example ex:spn-half-way (Chuyện gì xảy ra ở nửa vòng?)
Ở $\alpha = 180°$, mỗi máy đếm nhận một nửa. Đó là vì hai phần lệch pha nhau $90°$, hay vì một lí do khác? Hãy xem hai cách bắt đầu, với từ trường dọc theo $z$.

*Dọc theo từ trường.* Với $\lvert{+z}\rangle$, phép quay chỉ là thừa số $e^{-i\,90°} = -i$. Hai phần có cùng spin, và hai kim của chúng vuông góc với nhau. Chính pha làm cho hai máy đếm nhận bằng nhau.

*Ngang với từ trường.* Với $\lvert{+x}\rangle$, phần bị quay là $-i\,\hat{\sigma}_z\lvert{+x}\rangle = -i\,\lvert{-x}\rangle$. Bây giờ spin của hai phần ngược nhau. Một bộ lọc dọc theo $x$ có thể cho bạn biết neutron đã đi đường nào. Vậy hai phần không thể tăng cường hay triệt tiêu nhau, và bạn phải cộng các xác suất.

*Đọc kết quả.* Cùng một công thức, mà có hai lí do. Trong trường hợp thứ hai, chính spin là dấu vết của đường đi.
:::

## Các số đếm nói gì

Các neutron năm 1975 có bước sóng $\qty{0.1445}{nm}$, nên chúng bay với vận tốc $\qty{2738}{m/s}$. Theo @eq:spn-angle, một vòng cần $\qty{2738}{m/s}/\qty{29.16}{MHz/T} = \qty{9.39e-5}{T.m}$. Với nam châm của nhóm này, đó là từ trường $\qty{3.5}{mT}$ trong khe, và hai vòng cần $\qty{7.0}{mT}$ [@werner1975].

@fig:spn-two-periods so sánh ba mươi điểm đo với hai đường cong. Một đường trở lại sau $360°$, đường kia sau $720°$. Đường thứ nhất hỏng ngay. Ở đúng một vòng, nó lại về giá trị thấp nhất, mà ở đó các số đếm lại cao nhất. Đường thứ hai đi cùng với các điểm.

::: figure fig:spn-two-periods {fig=q2-09-two-periods width=1}
Các số đếm đo được của @fig:spn-opening theo góc quay tính toán. (a) Với một đường cong lặp lại sau $360°$. (b) Với một đường cong lặp lại sau $720°$. Cả hai đường bắt đầu ở giá trị thấp nhất. Giá trị trung bình và biên độ dao động, yếu dần về bên phải, của chúng là những giá trị khớp tốt nhất trong (b).
:::

Sự phù hợp không hoàn hảo. Đường cong tốt nhất qua các điểm lặp lại sau $\qty{6.5}{mT}$ chứ không phải sau 7,0. Nhóm nghiên cứu tìm được $\qty{6.2}{mT}$ và nêu ra một lí do. Từ trường của nam châm lan ra ngoài khe, và khó mà đo nó trên cả con đường. Điều đó giải thích được mười phần trăm. Nếu spin trở về sau một vòng, thì nó phải giải thích được một thừa số bằng hai. Cùng năm đó, một nhóm thứ hai với một tinh thể khác đi đến cùng kết quả [@rauch1975].

Các dao động cũng yếu dần về bên phải. Lí do có lẽ là từ trường không đều trên cả bề rộng của chùm. Khi đó mỗi neutron quay một góc khác nhau, và sau vài vòng, những chênh lệch ấy xoá nhoà dao động.

Vậy dấu trừ là có thật. Phải chăng khi bạn xoay người một vòng, bạn trở về với một dấu trừ? Với một hạt có spin một nửa thì đúng thế. Nhưng bạn gồm nhiều hạt như vậy, và mỗi hạt cho một thừa số $-1$. Với số hạt chẵn, tích là $+1$. Chương 10 cho thấy có biết bao điều phụ thuộc vào những dấu như thế.

::: check chk:spn-full-turn
1. Một spin quay $360°$ quanh $x$, rồi $360°$ quanh $z$. Trạng thái của nó có mang dấu cũ không?
2. $P_1$ trong @eq:spn-paths bằng bao nhiêu khi góc quay là $120°$? Với những góc nào thì máy đếm thứ hai không nhận được gì?
3. Có người quay cả hai phần sóng đi $360°$, mỗi phần bằng một nam châm riêng. Các máy đếm cho thấy gì?
:::

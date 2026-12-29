---
title: Hai trạng thái nói chuyện với nhau
source: content/Q2-quantum-mechanics/13-transitions/01-tdp-two-states.md
source_hash: "44ec2ccc"
translator: agent
reviewed_by: ""
---

Treo hai con lắc giống nhau lên một sợi dây chùng rồi đẩy con lắc thứ nhất. Một lúc sau nó đứng yên, và con lắc thứ hai đung đưa. Rồi chuyển động quay trở lại. Bạn đã thấy điều này trong bài thực hành của M2 (@lab:cpl-coupled-pendulums). Một hệ lượng tử có hai trạng thái cũng làm như thế, và cái chạy qua chạy lại là xác suất.

## Hai phương trình

Hãy lấy một hệ có hai trạng thái với năng lượng xác định. Trạng thái 1 có $E_1$ và trạng thái 2 có $E_2$. Ta gọi trạng thái trên là 2, để $E_2 - E_1 = \hbar\omega_0$ không âm. Mọi trạng thái của hệ có dạng $c_1\lvert1\rangle + c_2\lvert2\rangle$.

Bây giờ có cái gì đó liên kết hai trạng thái. Nó đặt một con số bên cạnh đường chéo của bảng số của $\hat{H}$. Ta viết con số ấy là $\frac12\hbar\Omega$, trong đó $\Omega$ là một tần số góc. Thừa số $\frac12$ làm cho các kết quả gọn. Phương trình Schrödinger $i\hbar\,\mathrm{d}\lvert\psi\rangle/\mathrm{d}t = \hat{H}\lvert\psi\rangle$ trở thành
$$ i\hbar\,\frac{\mathrm{d}c_1}{\mathrm{d}t} = E_1c_1 + \tfrac12\hbar\Omega\,c_2 , \qquad i\hbar\,\frac{\mathrm{d}c_2}{\mathrm{d}t} = \tfrac12\hbar\Omega\,c_1 + E_2c_2 . $$ {#eq:tdp-two}
Hãy đọc dòng thứ hai. Dù $c_2$ bằng không, tốc độ thay đổi của nó vẫn khác không, miễn là có $c_1$. Trạng thái 1 nuôi trạng thái 2. Ngay khi $c_2$ đã lớn lên, trạng thái 2 lại nuôi trạng thái 1.

Khi không có liên kết, trạng thái 1 có năng lượng xác định và ở yên mãi mãi. Khi có liên kết, trạng thái 1 và trạng thái 2 không còn là các trạng thái có năng lượng xác định nữa. Bạn giải được bài toán theo cách cũ: tìm các trạng thái riêng mới rồi cho kim của chúng quay. Nhưng có một con đường ngắn hơn, và nó cho bạn một hình ảnh.

## Quay một mũi tên

Trong Chương 9, bạn đã thấy rằng mọi bảng số có hai hàng đều gồm một con số $c_0$ và một mũi tên $\mathbf{c}$ (@eq:spn-values). Vậy mọi hệ có hai trạng thái đều là một spin cải trang. Hãy vẽ trạng thái của nó thành một điểm trên quả cầu. Trạng thái 1 là cực trên và trạng thái 2 là cực dưới. Ở giữa là mọi tổng của hai trạng thái.

::: derivation der:tdp-two (Sự quay của trạng thái)
*Đọc bảng số.* Các hàng của $\hat{H}$ là $(E_1, \frac12\hbar\Omega)$ và $(\frac12\hbar\Omega, E_2)$. Nửa tổng của hai số trên đường chéo là $c_0$. Nó chỉ cho một pha chung, và ta bỏ nó đi. Nửa hiệu của chúng là $c_z = -\frac12\hbar\omega_0$. Con số bên cạnh đường chéo cho $c_x = \frac12\hbar\Omega$ và $c_y = 0$.

*Đọc chuyển động.* Với một spin, toán tử $\frac12\hbar\omega_\mathrm{L}\hat{\sigma}_z$ quay trạng thái quanh $z$ một góc $\omega_\mathrm{L}t$. Vậy $\mathbf{c}\cdot\hat{\boldsymbol{\sigma}}$ quay nó quanh hướng của $\mathbf{c}$ với tần số góc $2|\mathbf{c}|/\hbar$. Ở đây tần số ấy là
$$ \Omega_\mathrm{eff} = \sqrt{\Omega^2 + \omega_0^2} . $$

*Viết phép quay thành bảng số.* Phép quay một góc $\alpha$ quanh hướng $\mathbf{n}$ là $\cos\frac\alpha2 - i\sin\frac\alpha2\,\hat{\sigma}_{\mathbf{n}}$ (@der:spn-turn). Lúc đầu, $c_1 = 1$, $c_2 = 0$. Toán tử $\hat{\sigma}_{\mathbf{n}}$ đưa trạng thái 1 sang trạng thái 2 với thừa số $n_x = \Omega/\Omega_\mathrm{eff}$. Vậy
$$ c_2(t) = -i\,\frac{\Omega}{\Omega_\mathrm{eff}}\,\sin\tfrac12\Omega_\mathrm{eff}t . $$

*Bình phương nó*, và bạn có xác suất tìm thấy hệ ở trạng thái 2.
:::

$$ P_2(t) = \frac{\Omega^2}{\Omega^2 + \omega_0^2}\,\sin^2\!\Bigl(\tfrac12\sqrt{\Omega^2 + \omega_0^2}\;t\Bigr) . $$ {#eq:tdp-exchange}

::: figure fig:tdp-axis {fig=q2-13-axis width=1}
Sự quay của một trạng thái xuất phát từ cực trên. Quả cầu được nhìn từ bên cạnh, và mũi tên đỏ là trục quay. (a) Hai mức bằng nhau. Trục nằm ngang, và trạng thái đi qua cực dưới. (b) $\omega_0 = \Omega$. Trục nghiêng $45°$, và trạng thái xuống được tới xích đạo. (c) $\omega_0 = 3\Omega$. Trục gần như thẳng đứng, và trạng thái ở lại gần cực.
:::

@fig:tdp-axis cho thấy công thức nói gì. Liên kết kéo trục sang ngang, còn khoảng cách giữa hai mức kéo nó thẳng đứng lên. Nếu trục nằm ngang, trạng thái chạy qua cực dưới. Nếu trục dốc, trạng thái chạy quanh nó trên một vòng tròn nhỏ và không bao giờ đi được xa.

## Hai mức bằng nhau chuyển đi tất cả

::: figure fig:tdp-exchange {fig=q2-13-exchange width=1}
Xác suất của trạng thái 2 khi liên kết không đổi. (a) Theo thời gian, với ba khoảng cách giữa hai mức. (b) Xác suất lớn nhất theo khoảng cách giữa hai mức, lấy liên kết làm đơn vị.
:::

Hãy nhìn hai thừa số của @eq:tdp-exchange, @fig:tdp-exchange. Phân số đứng trước cho biết bao nhiêu được chuyển sang. Hàm sin cho biết nhanh đến đâu.

*Hai mức bằng nhau.* Với $\omega_0 = 0$, phân số bằng 1. Toàn bộ xác suất sang bên kia, *dù liên kết yếu đến đâu*. Liên kết yếu chỉ mất nhiều thời gian hơn: lần chuyển trọn vẹn đầu tiên đến sau thời gian $\pi/\Omega$.

*Hai mức khác nhau.* Phân số tụt xuống ngay khi $\hbar\omega_0$ lớn hơn liên kết $\hbar\Omega$. Với $\omega_0 = 3\Omega$, chỉ một phần mười sang bên kia, và với $\omega_0 = 10\,\Omega$ chỉ một phần trăm. Chờ đợi không giúp được gì. Trạng thái qua lại nhanh hơn trước, nhưng với biên độ nhỏ.

Vậy một liên kết nhỏ giữa hai mức khác nhau gần như chẳng làm được gì. Đó là tin vui. Mỗi nguyên tử quanh bạn đều liên kết chút ít với mọi thứ khác. Nó giữ được trạng thái của mình vì các mức không khớp nhau.

Hai con lắc cũng vậy. @eq:cpl-beat-energy cho $\sin^2$ với hai con lắc giống nhau, và $\frac12(\omega_2 - \omega_1)$ đóng vai của $\frac12\Omega$. Trong bài thực hành, bạn làm cho chúng khác nhau và đo phần được chuyển sang.

::: example ex:tdp-ammonia (Amoniac trong điện trường)
Trong amoniac, nguyên tử nitơ nằm ở trên hoặc ở dưới mặt phẳng của các nguyên tử hiđrô (@eq:brk-ammonia). Hai vị trí liên kết với nhau nhờ hiệu ứng đường hầm, với $\frac12\hbar\Omega = \qty{49.4}{\micro eV}$. Lúc đầu, nguyên tử nitơ ở trên. (a) Khi nào nó ở dưới lần đầu tiên? (b) Một điện trường làm cho một vị trí thấp hơn vị trí kia $\qty{98.7}{\micro eV}$. Điều gì thay đổi?

*(a)* Hai vị trí có năng lượng bằng nhau. $\Omega = \qty{98.7}{\micro eV}/\hbar = \qty{1.50e11}{s^{-1}}$. Việc chuyển sang mất $\pi/\Omega = \qty{21}{ps}$, bằng một nửa chu kì $\qty{42}{ps}$ mà bạn đã biết từ Chương 5.

*(b)* Bây giờ $\hbar\omega_0 = \hbar\Omega$. Phân số là $\frac12$, nên xác suất tìm thấy nguyên tử nitơ ở dưới nhiều nhất cũng chỉ là $\frac12$. Điều này xảy ra sau $\pi/(\sqrt2\,\Omega) = \qty{15}{ps}$. Điện trường giữ nguyên tử nitơ lại, vậy mà nó chuyển động nhanh hơn chứ không chậm hơn.

*Đọc kết quả.* Trong một điện trường mạnh gấp mười, phần chuyển sang nhiều nhất là $1/101$. Nguyên tử ở yên chỗ cũ.
:::

::: check chk:tdp-two-states
1. Liên kết còn một nửa, và hai mức bằng nhau. Phần chuyển sang và thời gian chuyển thay đổi ra sao?
2. Một hệ có $\omega_0 = 2\Omega$. Xác suất lớn nhất của trạng thái 2 là bao nhiêu? So với khi hai mức bằng nhau, cực đại đầu tiên đến sớm hơn hay muộn hơn?
3. Hệ xuất phát từ trạng thái 2. Xác suất lớn nhất của trạng thái 1 là bao nhiêu?
:::

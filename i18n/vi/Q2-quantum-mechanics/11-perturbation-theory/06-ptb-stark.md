---
title: Hiđrô trong điện trường
source: content/Q2-quantum-mechanics/11-perturbation-theory/06-ptb-stark.md
source_hash: "65b492a8"
translator: agent
reviewed_by: ""
---

Năm 1913, Johannes Stark cho hiđrô đi qua một điện trường mạnh và chụp ảnh vạch lam lục của nó. Vạch ấy đã tách ra thành nhiều phần [@stark1913]. Độ tách tăng tỉ lệ với trường. Nhưng trước hết trường phải kéo nguyên tử thành một lưỡng cực đã. Vậy độ dịch phải tăng theo *bình phương* của trường, như bạn thấy ở Mục 3. Ai đúng?

## Bốn trạng thái, một bảng số

Cả hai đều đúng, với những mức khác nhau. Trạng thái cơ bản có một mức cho riêng mình. Mức $n = 2$ có bốn trạng thái, và chúng trộn vào nhau được mà không phải trả gì. (Spin làm con số này tăng gấp đôi, nhưng điện trường không động đến nó.)

Số hạng nhỏ là $e\mathcal{E}z$ (@eq:ptb-field). Hãy viết bảng số của nó cho các trạng thái 2s, 2p với $m_l = 0$, 2p với $m_l = 1$ và 2p với $m_l = -1$. Bảng có 16 ô. Phần lớn bằng không, và bạn thấy được điều đó trước khi tính:

- $z$ giao hoán với $\hat{L}_z$. Vậy theo @eq:ptb-symmetry, chỉ các trạng thái có cùng $m_l$ mới được nối.
- $z$ đổi dấu khi mọi nơi chuyển sang phía bên kia proton. Các trạng thái 2s và 2p có [[parity|tính chẵn lẻ]] xác định. Nếu hai trạng thái có cùng tính chẵn lẻ, tích là phản đối xứng và tích phân của nó bằng không. Vậy mọi ô trên đường chéo bằng không, và các ô giữa 2p với 2p cũng thế.

Chỉ còn một cặp: 2s và 2p với $m_l = 0$.

::: derivation der:ptb-stark (Tích phân duy nhất)
Với $\rho = r/a_0$, hai hàm là
$$ \psi_{2\mathrm{s}} = \frac{(2 - \rho)\,e^{-\rho/2}}{\sqrt{32\pi a_0^3}} , \qquad \psi_{2\mathrm{p}} = \frac{\rho\cos\theta\;e^{-\rho/2}}{\sqrt{32\pi a_0^3}} . $$
Nhân chúng với $z = a_0\,\rho\cos\theta$ rồi lấy tích phân trên cả không gian. Phần góc cho $\int\cos^2\theta\,\mathrm{d}\Omega = \frac{4\pi}{3}$. Còn lại
$$ \langle2\mathrm{s}\rvert z\lvert2\mathrm{p}\rangle = \frac{a_0}{32\pi}\cdot\frac{4\pi}{3}\int_0^\infty(2 - \rho)\,\rho^4e^{-\rho}\,\mathrm{d}\rho = \frac{a_0}{24}\,(2 \times 24 - 120) = -3a_0 . $$
:::

Vậy toàn bộ bảng số là
$$ \begin{pmatrix} 0 & -3ea_0\mathcal{E} & 0 & 0 \\ -3ea_0\mathcal{E} & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} . $$ {#eq:ptb-stark-table}
Hai trạng thái có $m_l = \pm1$ không dời đi. Khối của hai trạng thái kia có các giá trị riêng
$$ E^{(1)} = \pm3\,e\,a_0\,\mathcal{E} . $$ {#eq:ptb-stark}
Mức tách làm ba, cách nhau $3ea_0\mathcal{E}$, @fig:ptb-stark-levels. Sự tách các vạch phổ của nguyên tử trong điện trường gọi là **hiệu ứng Stark**.

::: figure fig:ptb-stark-levels {fig=q2-11-stark-levels width=1}
Các mức của hiđrô theo điện trường. (a) $n = 2$ tách làm ba, và ở giữa có hai trạng thái vẫn đi cùng nhau. (b) $n = 1$ đi xuống theo bình phương của trường. Thang của nó mịn hơn 100 000 lần. Hình không vẽ cấu trúc tinh tế.
:::

## Những đám mây lệch

Các trạng thái đúng là tổng và hiệu, $(\lvert2\mathrm{s}\rangle \mp \lvert2\mathrm{p}\rangle)/\sqrt2$. Trông chúng ra sao? Trong 2s, hàm có cùng dấu ở hai phía của proton. Trong 2p, nó có dấu ngược nhau. Vậy trong tổng, chúng cộng vào nhau ở một phía và triệt tiêu nhau ở phía kia, @fig:ptb-stark-clouds. Trung bình của $z$ là $\pm3a_0$. Đám mây nằm bên cạnh proton chứ không bao quanh nó.

::: figure fig:ptb-stark-clouds {fig=q2-11-stark-clouds width=1}
Mật độ của bốn trạng thái đúng của $n = 2$ trong một trường hướng lên, vẽ trong một mặt phẳng đi qua proton. (a) Trạng thái có năng lượng đi xuống. Electron ở phía dưới proton. (b) Trạng thái đi lên. (c) Hai trạng thái có $m_l = \pm1$ trông giống nhau và không dời đi.
:::

Một đám mây như thế là một lưỡng cực có độ lớn $3ea_0$, và nó có đủ độ lớn ấy ngay cả trong một trường yếu. Trường không phải tạo ra nó. Trường chỉ phải chọn giữa những trạng thái tốn năng lượng như nhau. Vì vậy độ dịch tỉ lệ với trường.

Điều này có nghĩa là nguyên tử hiđrô có mômen lưỡng cực không? Ở trạng thái cơ bản thì không. Với $n = 2$, bạn dựng được một trạng thái có mômen ấy. Nhưng nếu bạn tạo ra một nguyên tử có $n = 2$ khi không có trường, không hướng nào được ưu tiên, và tính trung bình thì không có lưỡng cực nào.

::: example ex:ptb-stark (Hai độ dịch trong cùng một trường)
Một nguyên tử hiđrô nằm trong trường $\qty{1.0e7}{V/m}$, như trong thí nghiệm của Stark. Hãy so độ dịch của $n = 2$ và $n = 1$.

*$n = 2$.* $3ea_0\mathcal{E} = 3 \times \qty{5.29e-11}{m} \times \qty{1.0e7}{V/m} \times e = \qty{1.59}{meV}$.

*$n = 1$.* Theo Mục 3, trạng thái cơ bản đi xuống $\qty{23}{neV}$.

*So sánh.* Tỉ số gần bằng 70 000. Con số thứ nhất chỉ cần đến trường một lần. Con số thứ hai cần đến trường hai lần: một lần để tạo ra lưỡng cực và một lần để kéo nó.

*Nhìn vào ánh sáng.* Vạch từ $n = 2$ xuống $n = 1$ nằm ở $\qty{10.2}{eV}$. Nó tách làm ba vạch, cách nhau $\qty{1.59}{meV}$. Tính theo bước sóng, đó là $\qty{0.019}{nm}$.
:::

Với các mức cao hơn, kết quả cũng tương tự. Các độ dịch là $\frac32\,n\,k\,ea_0\mathcal{E}$, trong đó $k$ chạy từ $-(n - 1)$ đến $n - 1$ [@schrodinger1926d]. Với $n = 4$, các trạng thái ngoài cùng dời đi $18\,ea_0\mathcal{E}$, xa gấp sáu lần so với $n = 2$. Vậy vạch lam lục của Stark, từ $n = 4$ xuống $n = 2$, tách ra thành nhiều phần. Năm 1926, Erwin Schrödinger nghĩ ra lí thuyết nhiễu loạn của mình chính là để tính điều này. Những nguyên tử lớn với $n = 50$ cảm thấy cả những trường yếu hơn một vôn trên mét nhiều, và ngày nay người ta dùng chúng làm cảm biến.

Cũng có một giới hạn từ phía dưới. Bốn trạng thái chỉ chung một mức chừng nào bạn không nhìn quá kĩ. Mục sau cho thấy chúng tách nhau đến $\qty{45}{\micro eV}$. Trường phải gây ra độ dịch lớn hơn thế nhiều, nên nó phải cao hơn hẳn $\qty{3e5}{V/m}$. Trong một trường yếu hơn, trước hết bạn phải kể đến độ tách mịn hơn kia.

::: check chk:ptb-stark
1. Trong trường $\qty{2e6}{V/m}$, mức $n = 2$ tách ra bao nhiêu?
2. Với natri, hai mức 3s và 3p cách nhau $\qty{2.1}{eV}$. Trạng thái cơ bản dịch theo $\mathcal{E}$ hay theo $\mathcal{E}^2$?
3. Mức $n = 3$ tách ra thành bao nhiêu mức? Mức ở giữa có bao nhiêu trạng thái? Hãy đếm bằng quy tắc $\frac32nk$, và dùng việc số trạng thái ứng với các giá trị $k$ đi theo dãy 1, 2, 3, 2, 1.
:::

---
title: Electron chuyển động nhanh chừng nào?
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/09-hyd-momentum.md
source_hash: "fd7ff372"
translator: agent
reviewed_by: ""
---

Bạn đã biết gặp electron ở đâu. Còn nó nhanh chừng nào? Với Bohr chỉ có một câu trả lời: $\qty{2.19e6}{m/s}$ trên đường tròn thứ nhất, lúc nào cũng thế. Trong cơ học lượng tử, câu trả lời là một đám mây thứ hai, đám mây của động lượng. Bạn tính được nó từ đám mây thứ nhất. Và khác với đám mây thứ nhất, nó đã được đo từng điểm một.

## Hàm sóng của động lượng

Trong một chiều, ta tìm $\Phi(p)$ bằng cách so $\psi$ với các sóng phẳng (@eq:wfn-to-momentum). Trong không gian cũng vậy, mỗi hướng có một phép so như thế:
$$ \Phi(\mathbf{p}) = \frac{1}{(2\pi\hbar)^{3/2}}\int \psi(\mathbf{r})\,e^{-i\mathbf{p}\cdot\mathbf{r}/\hbar}\,\mathrm{d}V . $$ {#eq:hyd-to-momentum}
Khi ấy $|\Phi|^2$ là mật độ của các kết quả trong một không gian có các trục là $p_x$, $p_y$ và $p_z$.

::: derivation der:hyd-momentum (Động lượng ở trạng thái cơ bản)
*Đơn vị.* Hãy đo độ dài theo $a$ và động lượng theo $\hbar/a$. Vậy $r = a\rho$ và $p = \hbar q/a$. Đơn vị này là $\qty{1.99e-24}{kg.m/s}$, và đó là động lượng trên đường tròn thứ nhất của Bohr.

*Góc.* Trạng thái cơ bản tròn đều, nên $\Phi$ chỉ phụ thuộc độ lớn $q$. Hãy đặt trục $z$ dọc theo $\mathbf{p}$. Trên một lớp vỏ bán kính $\rho$, trung bình của $e^{-iq\rho\cos\theta}$ theo mọi hướng là
$$ \frac12\int_{-1}^{1} e^{-iq\rho s}\,\mathrm{d}s = \frac{\sin q\rho}{q\rho} . $$

*Khoảng cách.* Thể tích của một lớp vỏ là $4\pi a^3\rho^2\,\mathrm{d}\rho$. Dùng @eq:hyd-ground, còn lại tích phân
$$ \int_0^\infty \rho\,\sin(q\rho)\,e^{-\rho}\,\mathrm{d}\rho = \frac{2q}{(1 + q^2)^2} . $$
Đó là phần ảo của $\int\rho\,e^{-(1 - iq)\rho}\,\mathrm{d}\rho = 1/(1 - iq)^2 = (1 + iq)^2/(1 + q^2)^2$.

*Kết quả.* Hãy gom các thừa số rồi bình phương:
$$ |\Phi|^2 = \frac{8}{\pi^2}\left(\frac a\hbar\right)^3\frac{1}{(1 + q^2)^4} . $$ {#eq:hyd-momentum}
:::

Động lượng cũng có một đám mây, và nó dày nhất ở $q = 0$. Cũng như với khoảng cách, hãy hỏi về độ lớn của động lượng, bất kể hướng nào. Mọi động lượng có độ lớn từ $q$ đến $q + \mathrm{d}q$ nằm trong một lớp vỏ có chỗ trống $4\pi q^2\,\mathrm{d}q$. Vậy khả năng cho mỗi khoảng nhỏ của $q$ là
$$ P_q = \frac{32}{\pi}\,\frac{q^2}{(1 + q^2)^4} . $$ {#eq:hyd-momentum-shell}
Nó lớn nhất ở $q = 1/\sqrt3 = 0{,}58$, và một nửa số kết quả nằm dưới 0,74. Trung bình của $q^2$ đúng bằng 1, như sự cân bằng ở Mục 7 đòi hỏi. Vậy động lượng của Bohr không phải là giá trị dễ gặp nhất, cũng không phải là giá trị trung bình. Nó là căn trung bình bình phương, @fig:hyd-momentum (b).

## Một phép đo

Làm sao đo được động lượng của một electron đang ở trong nguyên tử? Hãy đánh bật nó ra, rồi bắt lấy mọi thứ bay đi, @fig:hyd-knock. Một electron nhanh có năng lượng chừng $\qty{1000}{eV}$ va vào electron của nguyên tử. Hai hạt có khối lượng bằng nhau. Nếu hạt bị va đứng yên, chúng sẽ bay ra theo hai hướng vuông góc, như hai quả bi-a. Hãy đặt hai máy đếm, mỗi máy lệch $45°$ so với chùm tia, và chỉ đếm những cặp đến cùng một lúc với năng lượng bằng nhau.

::: figure fig:hyd-knock {fig=q2-08-knock width=1}
(a) Một electron của chùm tia va vào electron của nguyên tử, và cả hai được bắt cùng một lúc. Nhìn từ bên cạnh, cả hai bay ra lệch $45°$ so với chùm tia. (b) Nhìn dọc theo chùm tia. Nếu hai đường đi không nằm trong cùng một mặt phẳng thì phần động lượng còn thiếu là của electron trong nguyên tử. Proton nhận động lượng ngược lại.
:::

Bây giờ hãy xoay một máy đếm quanh chùm tia một góc $\varphi$. Một hạt đứng yên không bao giờ gửi cặp nào đến đó. Nếu vẫn có những cặp đến nơi thì electron trong nguyên tử đã có động lượng riêng. Phép cân bằng động lượng cho độ lớn của nó,
$$ p = p_0\,\sin\frac\varphi2 , $$ {#eq:hyd-knock}
trong đó $p_0$ là động lượng của chùm tia. Vậy mỗi góc ứng với một $p$, và số cặp tỉ lệ với $|\Phi|^2$ ở đó.

::: derivation der:hyd-knock (Từ góc đến động lượng)
*Trước.* Chùm tia mang động lượng $p_0$ dọc theo trục của nó. Hạt bị va có động lượng $\mathbf{p}$.

*Sau.* Mỗi electron có một nửa năng lượng, nên động lượng của nó là $p_0/\sqrt2$. Ở góc $45°$, phần dọc theo chùm tia là $p_0/2$, và phần vuông góc với chùm tia cũng là $p_0/2$. Hai phần dọc cộng lại thành $p_0$. Vậy dọc theo chùm tia không thiếu gì.

*Theo phương ngang.* Hai phần vuông góc với chùm tia có độ lớn $p_0/2$, và hướng của chúng lệch nhau $180° - \varphi$. Tổng của chúng có độ lớn $2 \times \frac{p_0}{2}\,\sin\frac\varphi2$. Đó là động lượng mà hạt bị va đã có. Ta đã bỏ qua $\qty{13.6}{eV}$ dùng để giải phóng electron.
:::

::: example ex:hyd-angle (Góc nào cho thấy động lượng của Bohr?)
Chùm tia có $\qty{1200}{eV}$. Ở góc $\varphi$ nào thì bạn gặp những electron đã có động lượng $\hbar/a$?

*Chùm tia.* Một electron có $\qty{13.6}{eV}$ thì có động lượng $\hbar/a$, nếu không kể khác biệt nhỏ giữa $\mu$ và $m_\mathrm{e}$. Động lượng tỉ lệ với căn của năng lượng. Vậy $p_0 = \sqrt{1200/13{,}6}\;\hbar/a = 9{,}39\,\hbar/a$.

*Góc.* $\sin\frac\varphi2 = 1/9{,}39 = 0{,}1065$, nên $\varphi = 12{,}2°$. Với $\qty{400}{eV}$ thì là $21{,}3°$.

*Chờ đợi điều gì.* Theo @eq:hyd-momentum, mật độ ở $q = 1$ bằng $1/16$ mật độ ở $q = 0$. Vậy bạn phải đếm lâu gấp mười sáu lần so với ở $\varphi = 0$ mới được chừng ấy cặp.
:::

Birgit Lohmann và Erich Weigold đã làm việc này với hiđrô vào năm 1981, với các chùm tia 400, 800 và $\qty{1200}{eV}$ [@lohmann1981]. @fig:hyd-momentum (a) cho thấy các điểm đo của họ. Chúng tôi đọc các điểm ấy từ một hình vẽ trong một bài báo về sau [@vos1996]. Với mỗi năng lượng của chùm tia, cùng một $q$ nằm ở một góc khác. Vậy mà mọi điểm nằm trên một đường cong, và đó là đường cong của @eq:hyd-momentum.

::: figure fig:hyd-momentum {fig=q2-08-momentum width=1}
Động lượng ở trạng thái cơ bản của hiđrô. (a) Mật độ $|\Phi|^2$, đo với các chùm tia có ba năng lượng khác nhau [@lohmann1981; @vos1996]. Đường cong là @eq:hyd-momentum và không có con số nào tuỳ ý. Một electron trên đường tròn của Bohr sẽ luôn có $q = 1$. (b) Khả năng cho mỗi khoảng nhỏ của $q$. Các vạch cho biết giá trị dễ gặp nhất, trung vị và căn trung bình bình phương.
:::

Hãy nhìn ở $q = 0$. Mật độ ở đó cao nhất. Nếu chia không gian động lượng thành những ô nhỏ bằng nhau thì không ô nào nhận được nhiều kết quả hơn ô ở quanh số không. Còn *độ lớn* dễ gặp nhất vẫn là 0,58, vì số ô có độ lớn này nhiều hơn hẳn số ô có độ lớn gần không. Bạn đã gặp điều tương tự với khoảng cách ở Mục 5. Trên đường tròn của Bohr, hay trên bất kì đường đi nào có năng lượng xác định và khoảng cách không đổi, electron không bao giờ đứng yên. Khi ấy ô ở quanh số không sẽ trống.

## Hai đám mây của một trạng thái

Hai đám mây đi với nhau. Nếu đám mây trong không gian hẹp thì đám mây của động lượng rộng. Các độ tản mạn là $\Delta x = a$ dọc theo mỗi trục và $\Delta p_x = \hbar/(\sqrt3\,a)$. Tích của chúng là $0{,}577\,\hbar$. Số này chỉ cao hơn giới hạn $\frac12\hbar$ một chút (@thm:cmt-robertson), nhưng không bằng nó. Một hàm hình chuông thì chạm đến giới hạn. Trạng thái cơ bản không có hình chuông, vì nó có một đỉnh nhọn ở proton.

Bạn còn tìm được đỉnh nhọn ấy trong các động lượng. Hàm hình chuông hầu như không có động lượng lớn. Mật độ của @eq:hyd-momentum chỉ giảm như $1/q^8$, nên có một cái đuôi dài. Trong 3,4 trên 100 phép đo, $q$ lớn hơn 2. Các electron nhanh này đến từ chỗ gãy ở proton, vì phải có các sóng ngắn mới dựng được một đỉnh nhọn.

::: check chk:hyd-momentum
1. Trong ion He⁺, electron ở trạng thái cơ bản. So với hiđrô, đám mây động lượng của nó thay đổi thế nào?
2. Mật độ $|\Phi|^2$ lớn nhất ở $q = 0$, còn $P_q$ ở đó lại bằng không. Hình nào ở Mục 5 cho thấy cùng một khác biệt như thế?
3. Một thí nghiệm với chùm tia $\qty{800}{eV}$ đếm các cặp ở $\varphi = 10°$. Đó là $q$ nào?
:::

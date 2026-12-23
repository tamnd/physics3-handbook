---
title: Hàm delta thực chất là gì
source: content/F4-mathematical-methods-for-physics-ii/04-delta/06-dlt-distributions.md
source_hash: "27da95bd"
translator: agent
reviewed_by: ""
---

Hàm delta có phải là hàm số không? Tới đây, nó là giới hạn của các xung hẹp, và mỗi quy tắc đều đi kèm các xung tuân theo quy tắc ấy. Thế nhưng không hàm số nào làm được việc của hàm delta. Mục này giải thích vì sao, rồi cho hàm delta một nghĩa không cần giới hạn: quy tắc nhận một hàm trơn và trả về một số. Cách nhìn này cũng cho đạo hàm của hàm delta, chính là mật độ của lưỡng cực.

## Vì sao không hàm số nào đáp ứng được

Giả sử $\delta$ là hàm số thông thường, bằng không tại mọi $x \neq 0$. Khi đó tích phân của nó với mọi $f$ bằng không, dù giá trị tại điểm $0$ là bao nhiêu, vì một điểm không có bề rộng. Quy tắc chọn lọc đòi kết quả $f(0)$, nên không hàm số nào tuân theo nó. Các xung $\delta_\varepsilon$ thoát được điều này vì mỗi xung là một hàm số, và chỉ các tích phân của chúng mới có giới hạn. Tại mỗi $x \neq 0$ các xung tiến về $0$, tại $x = 0$ chúng tăng vô hạn, còn $\int\delta_\varepsilon f\,\mathrm{d}x$ tiến về $f(0)$.

Vậy các con số còn giữ được nghĩa là các tích phân, không phải các giá trị. Lối thoát, do Laurent Schwartz tìm ra, là lấy chính các tích phân đó làm định nghĩa. Hàm delta không phải là đường cong, mà là cách nó tác dụng lên các hàm nó gặp.

## Hàm thử

Các hàm mà hàm delta gặp phải đủ hiền để mọi bước tính đều làm được. Hàm thử là hàm trơn, có đạo hàm mọi cấp, và bằng không ngoài một khoảng bị chặn nào đó. Ví dụ quen thuộc là hàm bướu
$$ \varphi(x) = \begin{cases} e^{-1/(1 - x^2)} , & \lvert x\rvert < 1 , \\ 0 , & \lvert x\rvert \ge 1 , \end{cases} $$ {#eq:dlt-bump}
với $\varphi(0) = e^{-1} = 0{,}367879$. Gần $x = \pm 1$ số mũ tiến về $-\infty$, nên hàm bướu và mọi đạo hàm của nó tiến về không và nối liền với phần bằng không bên ngoài mà không gãy. Phép dịch, phép giãn và phép nhân với hàm trơn bất kì đều cho hàm thử mới.

Hàm suy rộng (hay phân bố) là quy tắc $T$ gán cho mỗi hàm thử $\varphi$ một số $\langle T, \varphi\rangle$, tuyến tính theo $\varphi$. Quy tắc này còn liên tục: khi các hàm thử tiến về $\varphi$ cùng mọi đạo hàm, các số tương ứng tiến về $\langle T, \varphi\rangle$. Hàm thông thường $f$ khả tích là hàm suy rộng $\langle f, \varphi\rangle = \int f\varphi\,\mathrm{d}x$. Hàm delta là quy tắc
$$ \langle \delta, \varphi\rangle = \varphi(0) , $$ {#eq:dlt-distribution}
và quy tắc chọn lọc giờ là định nghĩa của nó. Hai hàm suy rộng bằng nhau khi chúng cho cùng một số trên mọi hàm thử. Đó là nghĩa của từng quy tắc trong @sec:dlt-rules. Chẳng hạn, $\langle\delta(ax), \varphi\rangle = \varphi(0)/\lvert a\rvert$, nên $\delta(ax) = \delta(x)/\lvert a\rvert$ theo nghĩa hàm suy rộng.

Các xung hẹp tiến về hàm delta theo nghĩa này. Lấy hàm bướu dời sang phải, $\varphi(x) = e^{-1/(1 - (x - 1/2)^2)}$ với $\lvert x - 1/2\rvert < 1$, có $\varphi(0) = 0{,}263597$. Các xung Gauss có độ rộng $0{,}3$, $0{,}1$ và $0{,}03$ cho $\langle\delta_\varepsilon, \varphi\rangle = 0{,}227558$, $0{,}256938$ và $0{,}262988$, dần tới $\varphi(0)$ (@fig:dlt-bump).

Tích của hàm trơn $g$ với hàm suy rộng là hàm suy rộng, với $\langle gT, \varphi\rangle = \langle T, g\varphi\rangle$. Với hàm delta, điều này cho $g(x)\,\delta(x) = g(0)\,\delta(x)$, riêng $x\,\delta(x) = 0$. Tích của hai hàm delta không có nghĩa như vậy, và $\delta(x)^2$ không phải là hàm suy rộng.

## Đạo hàm của hàm suy rộng

Làm sao một quy tắc trên các hàm lại có đạo hàm? Với $f$ trơn, tích phân từng phần cho
$$ \int_{-\infty}^{\infty} f'\varphi\,\mathrm{d}x = -\int_{-\infty}^{\infty} f\varphi'\,\mathrm{d}x , $$
không có số hạng biên vì $\varphi$ bằng không ở xa. Vế phải có nghĩa với mọi hàm suy rộng, nên ta lấy nó làm định nghĩa:
$$ \langle T', \varphi\rangle = -\langle T, \varphi'\rangle . $$ {#eq:dlt-distribution-derivative}
Mọi hàm suy rộng đều có đạo hàm mọi cấp, kể cả hàm bậc thang. Với $\Theta$,
$$ \langle\Theta', \varphi\rangle = -\int_0^\infty \varphi'(x)\,\mathrm{d}x = \varphi(0) = \langle\delta, \varphi\rangle , $$
nên $\Theta' = \delta$ đúng chính xác, không cần giới hạn của các bậc thang trơn. Đạo hàm của hàm delta là quy tắc
$$ \langle\delta', \varphi\rangle = -\varphi'(0) . $$ {#eq:dlt-delta-prime}
Độ dốc của các xung Gauss tiến về quy tắc này. Với hàm bướu đã dời, $\varphi'(0) = 0{,}468617$, và các độ rộng $0{,}3$, $0{,}1$ và $0{,}03$ cho $\langle\delta_\varepsilon', \varphi\rangle = -0{,}377255$, $-0{,}477030$ và $-0{,}469641$.

::: figure fig:dlt-bump {fig=f4-04-bump width=1}
Hàm thử và hàm delta như một quy tắc. (a) Hàm bướu $\varphi(x) = e^{-1/(1 - (x - 1/2)^2)}$ (mực) và độ dốc $\varphi'$ (nét đứt), cả hai bằng không ngoài $(-1/2, 3/2)$, với $\varphi(0) = 0{,}2636$ và $\varphi'(0) = 0{,}4686$. (b) Các số $\langle\delta_\varepsilon, \varphi\rangle$ (chuỗi 1) và $\langle\delta_\varepsilon', \varphi\rangle$ (chuỗi 2) với các xung Gauss độ rộng $\varepsilon$. Khi $\varepsilon$ giảm từ $1$ xuống $0{,}01$, chúng dần tới $\varphi(0)$ và $-\varphi'(0)$ (nét đứt).
:::

## Lưỡng cực

Lưỡng cực có mật độ thế nào? Đặt điện tích $q$ tại $x = d/2$ và $-q$ tại $x = -d/2$ trên một đường thẳng, để mật độ là $q\,\delta(x - d/2) - q\,\delta(x + d/2)$. Cho $d$ co lại trong khi mômen lưỡng cực $p = qd$ giữ cố định. Trên hàm thử,
$$ q\left[\varphi\!\left(\tfrac{d}{2}\right) - \varphi\!\left(-\tfrac{d}{2}\right)\right] \to p\,\varphi'(0) = \langle -p\,\delta', \varphi\rangle , $$
nên lưỡng cực điểm có mật độ
$$ \rho(x) = -p\,\delta'(x) . $$ {#eq:dlt-dipole}
Năng lượng của nó trong điện thế $V$ là $U = \int\rho V\,\mathrm{d}x = pV'(0) = -pE$, tức năng lượng của lưỡng cực trong điện trường $E = -V'$ dọc đường thẳng. Hai dấu của $\delta'$, một gai lên và một gai xuống, là hai điện tích nhìn từ xa (@fig:dlt-dipole).

::: example ex:dlt-dipole (Lưỡng cực trong điện trường uốn cong)
Hai điện tích $\pm\qty{1.0}{nC}$ cách nhau \qty{2.0}{mm} trên trục $x$, điện tích dương ở $x = d/2$. Điện thế dọc trục là $V = V_0\sin(x/a)$, với $V_0 = \qty{100}{V}$ và $a = \qty{1.0}{cm}$. Tìm năng lượng của cặp điện tích, và so sánh với lưỡng cực điểm của @eq:dlt-dipole.

*Ước lượng.* Điện trường gần gốc tọa độ là $V_0/a = \qty{1.0e4}{V/m}$, còn mômen là $p = \qty{2.0e-12}{C.m}$, nên năng lượng gần $pV_0/a = \qty{2e-8}{J}$. Các điện tích cách gốc một phần mười của $a$, nơi hình sin chỉ hơi cong.

*Lời giải.* Năng lượng chính xác là
$$ U = q\left[V\!\left(\tfrac{d}{2}\right) - V\!\left(-\tfrac{d}{2}\right)\right] = 2qV_0\sin\frac{d}{2a} = 2\times\qty{1.0e-9}{C}\times\qty{100}{V}\times\sin 0.1 = \qty{1.99667e-8}{J} . $$
Lưỡng cực điểm cho $U = pV'(0) = pV_0/a = \qty{2.0e-8}{J}$. Hai kết quả chênh nhau $1 - \sin(0{,}1)/0{,}1 = 0{,}17\,\%$.

*Kiểm tra.* Chuỗi $\sin u = u - u^3/6$ với $u = d/2a$ cho chênh lệch tương đối $u^2/6 = d^2/24a^2 = 0{,}17\,\%$. Chênh lệch này đến từ độ cong của điện trường trên bề rộng của cặp, và biến mất khi $d \to 0$ với $p$ cố định.
:::

::: figure fig:dlt-dipole {fig=f4-04-dipole width=1 interactive=dipole}
Lưỡng cực như đạo hàm của hàm delta. (a) Các cặp điện tích $\pm q$ có mômen cố định $p = qd = 1$ và khoảng cách $d = 0{,}4$, $0{,}2$ và $0{,}1$. Mỗi điện tích là một xung Gauss độ rộng $0{,}05$, còn đường màu mực là $-p\,\delta_\varepsilon'$. (b) Năng lượng của cặp điện tích của @ex:dlt-dipole trong điện trường hình sin, tính theo phần của $pV_0/a$, theo $d/a$ (chuỗi 1). Lưỡng cực điểm nằm ở $1$ (nét đứt), còn cặp của ví dụ ở $d/a = 0{,}2$ (chấm). Trong hình động, thanh trượt đặt $d$, và cặp điện tích dần khớp với hình dạng của $-p\,\delta'$.
:::

Math 3.0 dựng phần còn lại của lí thuyết, cùng các chứng minh, trong math3:N7 và math3:N8. Nhà vật lí cần ba quy tắc từ mục này. Hàm suy rộng tác dụng lên các hàm thử; hai hàm suy rộng bằng nhau khi chúng tác dụng như nhau; đạo hàm chuyển sang hàm thử kèm dấu trừ.

::: check chk:dlt-distributions
1. Vì sao không hàm số nào bằng không ở ngoài điểm $0$ lại tuân theo được quy tắc chọn lọc?
2. Hàm $\delta'$ cho số nào trên hàm thử $\varphi(x) = x\,e^{-1/(1 - x^2)}$, tức $x$ nhân hàm bướu?
3. Vì sao $x\,\delta'(x) = -\delta(x)$? Hãy thử trên một $\varphi$ bất kì.
:::

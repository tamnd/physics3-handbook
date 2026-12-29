---
title: Điện tích cạnh một dòng điện, trong hai hệ quy chiếu
source: content/R1-special-relativity/11-electromagnetism-and-relativity/01-emr-wire.md
source_hash: "6f8a83db"
translator: agent
reviewed_by: ""
---

Một dây dẫn thẳng dài mang dòng điện, và một điện tích chuyển động bên cạnh, song song với dây. Trong hệ của dây, lực tác dụng lên điện tích là lực từ. Mục này tìm lực ấy trong hệ của điện tích, nơi điện tích đứng yên và không lực từ nào tác dụng lên nó được.

## Hệ của dây

Đặt dây dọc theo trục $x$ của hệ $S$, trong đó dây đứng yên. Hãy mô hình hóa kim loại như hai hàng điện tích. Các ion dương đứng yên, với điện tích $\lambda$ trên mỗi đơn vị dài. Các electron tự do chuyển động với tốc độ $v$ theo chiều $-x$, với điện tích $-\lambda$ trên mỗi đơn vị dài. Hai hàng triệt tiêu nhau, nên dây trung hòa. Dòng điện là lượng điện tích đi qua một điểm trong mỗi giây, $I = \lambda v$, theo chiều $+x$.

Một điện tích $q > 0$ ở cách dây một khoảng $r$ và chuyển động với tốc độ $u$ theo chiều $+x$, song song với dòng điện. Dây không có điện tích tổng, nên không tạo ra điện trường. Dòng điện của dây tạo ra từ trường $B = \mu_0 I/(2\pi r)$ (@eq:bsv-wire), có đường sức là những vòng tròn bao quanh dây. Theo lực Lorentz (@eq:mag-lorentz), điện tích chịu lực $q\mathbf{u} \times \mathbf{B}$. Vận tốc và từ trường vuông góc với nhau, nên lực có độ lớn

$$
F = quB = \frac{\mu_0 q u I}{2\pi r} ,
$$ {#eq:emr-lab-force}

và quy tắc bàn tay phải cho thấy lực hướng về phía dây. Một điện tích chuyển động cùng chiều dòng điện bị kéo vào dây, giống như một dòng điện thứ hai cùng chiều (@sec:bsv-parallel-wires).

## Hệ của điện tích

Bây giờ hãy lấy hệ $S'$ chuyển động cùng điện tích, với tốc độ $u$ theo chiều $+x$. Trong $S'$ điện tích đứng yên, nên không lực từ nào tác dụng lên nó, dù ở đó có từ trường nào đi nữa. Thế nhưng trong $S$ điện tích tăng tốc về phía dây. Một phép chuyển hệ dọc theo $x$ không làm thay đổi tọa độ $y$, nên trong $S'$ điện tích cũng tăng tốc về phía dây. Lực duy nhất tác dụng lên một điện tích đứng yên là lực điện. Vậy trong $S'$ dây phải mang một điện tích tổng.

Điện tích của một hạt như nhau trong mọi hệ quy chiếu. Thực nghiệm cho thấy điều đó: trong một nguyên tử, các electron chuyển động nhanh còn hạt nhân chuyển động chậm, vậy mà các nguyên tử đều trung hòa [@purcell2013]. Vì thế điện tích trên mỗi đơn vị dài của một hàng chỉ thay đổi do độ dài của hàng thay đổi. Giả sử một hàng mang điện tích $\lambda_0$ trên mỗi đơn vị dài trong hệ mà ở đó hàng đứng yên. Trong một hệ mà ở đó hàng chuyển động dọc theo chiều dài của nó với tốc độ $w$, khoảng cách giữa các hạt bị chia cho $\gamma_w$ (@eq:tdl-contraction). Khi đó hàng mang điện tích $\gamma_w\lambda_0$ trên mỗi đơn vị dài.

::: derivation der:emr-wire-charge (Điện tích của dây trong hệ của điện tích)
Các ion đứng yên trong $S$, với điện tích $\lambda$ trên mỗi đơn vị dài. Trong $S'$ chúng chuyển động với tốc độ $u$ theo chiều $-x$, nên điện tích trên mỗi đơn vị dài của chúng là

$$
\lambda'_+ = \gamma_u \lambda .
$$

Các electron chuyển động với tốc độ $v$ trong $S$, ở đó chúng mang $-\lambda$ trên mỗi đơn vị dài. Vậy trong hệ của chính chúng, chúng nằm thưa hơn, với $-\lambda/\gamma_v$ trên mỗi đơn vị dài. Vận tốc của chúng trong $S$ là $-v$. Theo @eq:lrt-add, vận tốc của chúng trong $S'$ là

$$
w = \frac{-v - u}{1 + uv/c^2} ,
$$

hướng sang trái và lớn hơn $u$ về độ lớn. Trong $S'$ chúng mang $-\gamma_w \lambda/\gamma_v$ trên mỗi đơn vị dài. Quy tắc nhân @eq:fvc-gamma-product cho $\gamma_w$. Hãy lấy hệ của dây làm hệ có dấu phẩy, trong đó các electron có vận tốc $-v$. Lấy $S'$ làm hệ còn lại, trong đó dây chuyển động với vận tốc $-u$. Khi đó $\gamma_w = \gamma_u \gamma_v (1 + uv/c^2)$, và

$$
\lambda'_- = -\frac{\gamma_w}{\gamma_v}\,\lambda = -\gamma_u \left( 1 + \frac{uv}{c^2} \right) \lambda .
$$

Cộng hai hàng lại. Các số hạng $\gamma_u\lambda$ triệt tiêu nhau, và với $\lambda v = I$,

$$
\lambda' = \lambda'_+ + \lambda'_- = -\gamma_u \frac{uv}{c^2}\,\lambda = -\frac{\gamma_u u I}{c^2} .
$$ {#eq:emr-wire-charge}
:::

Trong $S'$ dây mang điện âm. Trong hệ này các electron chuyển động nhanh hơn các ion, nên hàng electron co lại nhiều hơn, và trên mỗi đơn vị dài có nhiều electron hơn ion. @fig:emr-densities cho thấy hai hàng và tổng của chúng khi tốc độ của điện tích thay đổi.

::: figure fig:emr-densities {fig=r1-11-densities width=1 interactive=emr-wire}
Điện tích trên mỗi đơn vị dài của dây trong hệ của một điện tích chuyển động dọc theo dây với tốc độ $u$. Đơn vị là điện tích $\lambda$ của các ion trong hệ của dây. Tốc độ trôi được đặt bằng $v = 0{,}2c$ để thấy rõ độ chênh lệch; trong một dây thật, tốc độ này chỉ cỡ vài lần $10^{-12}c$ hoặc nhỏ hơn. Đường cong phía trên là điện tích của các ion, $\gamma_u\lambda$, còn đường cong phía dưới là điện tích của các electron, $-\gamma_u(1 + uv/c^2)\lambda$. Đường cong màu nhấn là tổng của chúng. Tổng bằng không khi $u = 0$, âm với một điện tích chuyển động cùng chiều dòng điện, và dương với một điện tích chuyển động ngược chiều dòng điện.
:::

Điện tích tổng tạo ra một điện trường tại điện tích $q$. Theo @eq:gau-line, một đường mang điện tích $\lambda'$ trên mỗi đơn vị dài có điện trường $\lambda'/(2\pi\varepsilon_0 r)$ ở khoảng cách $r$. Ở đây $\lambda'$ âm, nên điện trường hướng về phía dây, với độ lớn

$$
E' = \frac{\gamma_u u I}{2\pi\varepsilon_0 c^2 r} = \gamma_u u \,\frac{\mu_0 I}{2\pi r} = \gamma_u u B .
$$ {#eq:emr-wire-field}

Bước ở giữa dùng $\varepsilon_0 c^2 = 1/\mu_0$, suy ra từ $c = 1/\sqrt{\mu_0\varepsilon_0}$ (@eq:emw-c). Lực tác dụng lên điện tích trong $S'$ là $F' = qE' = \gamma_u quB$, hướng về phía dây.

## Hai hệ có đồng ý với nhau không?

Trong $S$ lực bằng $quB$, còn trong $S'$ lực bằng $\gamma_u quB$. Hai lực khác nhau một hệ số $\gamma_u$, và chúng phải khác nhau như vậy. Lực vuông góc với phép chuyển hệ. Giả sử điện tích nhận thêm một động lượng nhỏ $\Delta p_y$ hướng về phía dây. Một phép chuyển hệ dọc theo $x$ không làm đổi thành phần $y$ của động lượng (@eq:fvc-boost), nên cả hai hệ đều đếm được cùng một $\Delta p_y$. Trong $S'$ điện tích đứng yên, và nó nhận $\Delta p_y$ trong khoảng thời gian $\Delta t'$ theo đồng hồ của chính nó. Trong $S$ cũng hai sự kiện ấy cách nhau $\Delta t = \gamma_u \Delta t'$ (@eq:tdl-dilation). Vậy lực trong $S$, bằng $\Delta p_y/\Delta t$, bằng lực trong $S'$ chia cho $\gamma_u$:

$$
F = \frac{F'}{\gamma_u} .
$$ {#eq:emr-force-transverse}

Với $F' = \gamma_u quB$, hệ thức này cho $F = quB$, đúng là lực từ của @eq:emr-lab-force. Hai hệ kể hai câu chuyện khác nhau: một bên là lực từ tác dụng lên một điện tích chuyển động, bên kia là lực điện tác dụng lên một điện tích đứng yên. Nhưng cả hai dự đoán cùng một chuyển động.

::: example ex:emr-wire-force (Lực tác dụng lên một proton cạnh dây dẫn, trong hai hệ quy chiếu)
*Bài toán.* Một dây đồng tiết diện \qty{1.0}{mm^2} mang dòng \qty{10}{A}. Một proton ở cách dây \qty{1.0}{cm} và chuyển động với tốc độ \qty{1.0e5}{m/s}, song song với dòng điện. Dây có $n = \qty{8.47e28}{m^-3}$ electron tự do (@ex:cur-drift-copper). (a) Tìm lực tác dụng lên proton trong hệ của dây. (b) Tìm điện tích của dây, điện trường của dây và lực trong hệ của proton. (c) Điện tích tổng ở câu (b) bằng bao nhiêu phần điện tích của các ion?

*Lời giải.* (a) Theo @eq:bsv-wire, từ trường tại proton là

$$
B = \frac{\mu_0 I}{2\pi r} = \frac{4\pi \times 10^{-7} \times 10}{2\pi \times 0.010} = \qty{2.0e-4}{T} .
$$

Lực bằng $F = euB = 1{,}602 \times 10^{-19} \times 1{,}0 \times 10^5 \times 2{,}0 \times 10^{-4} = \qty{3.20e-18}{N}$, hướng về phía dây.

(b) Ở đây $u/c = 3{,}3 \times 10^{-4}$, nên $\gamma_u - 1 = 5{,}6 \times 10^{-8}$, và lấy $\gamma_u = 1$ là đủ cho ba chữ số. Theo @eq:emr-wire-charge,

$$
\lambda' = -\frac{uI}{c^2} = -\frac{1.0 \times 10^5 \times 10}{8.988 \times 10^{16}} = \qty{-1.11e-11}{C/m} .
$$

Theo @eq:emr-wire-field, điện trường bằng $E' = uB = 1{,}0 \times 10^5 \times 2{,}0 \times 10^{-4} = \qty{20}{V/m}$, hướng về phía dây. Lực bằng $eE' = \qty{3.20e-18}{N}$, trùng với câu (a) tới ba chữ số.

(c) Các ion mang $\lambda = neA = 8{,}47 \times 10^{28} \times 1{,}602 \times 10^{-19} \times 1{,}0 \times 10^{-6} = \qty{1.36e4}{C/m}$. Tỉ số là $1{,}11 \times 10^{-11}/1{,}36 \times 10^4 = 8{,}2 \times 10^{-16}$. Con số ấy cũng chính là $uv/c^2$, với tốc độ trôi $v = I/\lambda = \qty{7.4e-4}{m/s}$.

*Kiểm tra.* Có thể tìm điện trường ở câu (b) theo cách khác. Với $E' = \lambda'/(2\pi\varepsilon_0 r)$ và $1/(2\pi\varepsilon_0) = \qty{1.798e10}{N m^2/C^2}$, ta có $E' = 1{,}11 \times 10^{-11} \times 1{,}798 \times 10^{10}/0{,}010 = \qty{20}{V/m}$.
:::

## Vì sao một sự trôi chậm lại cho một lực mà bạn cảm nhận được

Trong hệ của proton, điện tích tổng của dây chưa bằng một phần $10^{15}$ điện tích của mỗi hàng. Các electron trôi chưa tới một milimét mỗi giây, và $uv/c^2$ là tích của hai tỉ số nhỏ, $u/c$ và $v/c$. Làm sao một lực mang hệ số như thế lại cảm nhận được?

Câu trả lời nằm ở độ lớn của các điện tích triệt tiêu nhau. Mỗi mét của dây trong @ex:emr-wire-force chứa \qty{1.36e4}{C} electron tự do. Nếu không có các ion, các electron ấy sẽ tạo ra điện trường $1{,}36 \times 10^4 \times 1{,}798 \times 10^{10}/0{,}010 = \qty{2.4e16}{V/m}$ ở khoảng cách \qty{1}{cm}. Trong một dây trung hòa, các ion triệt tiêu điện trường này tới chữ số cuối cùng. Lực từ là phần còn lại khi hai hàng chuyển động với các tốc độ khác nhau, và $8{,}2 \times 10^{-16}$ của \qty{2.4e16}{V/m} là \qty{20}{V/m}, đúng là điện trường của @ex:emr-wire-force.

Vậy từ tính là hiệu nhỏ của hai lực điện khổng lồ, và thuyết tương đối quy định độ lớn của hiệu ấy. Trên thực tế nó không nhỏ, vì vật chất chứa rất nhiều điện tích của mỗi dấu, cân bằng với nhau rất sát. Lực giữa hai dây cách nhau một mét, \qty{2e-7}{N} trên mỗi mét khi mỗi dây mang một ampe, cho thấy sự cân bằng ấy chính xác tới mức nào. @sec:emr-transform biến kết quả của mục này thành một quy tắc cho mọi trường trong mọi hệ.

::: check chk:emr-wire
1. Trong @ex:emr-wire-force, cho proton chuyển động ngược chiều dòng điện với cùng tốc độ. Tìm điện tích của dây trong hệ của proton, và chiều của lực.
2. Hãy trả lời câu hỏi ở mục Dự đoán. Đặt $u = -v$ vào @eq:emr-wire-charge và chứng tỏ rằng dây mang $\gamma_v\beta_v^2\lambda$ trên mỗi đơn vị dài, với $\beta_v = v/c$. Hãy đếm trực tiếp hai hàng để xác nhận kết quả.
3. $\gamma_u$ khác 1 bao nhiêu trong @ex:emr-wire-force? Một phép đo lực có phân biệt được $F$ với $F'$ không?
:::

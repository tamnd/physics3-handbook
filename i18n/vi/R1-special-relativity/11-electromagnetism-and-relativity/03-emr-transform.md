---
title: Các trường trong một hệ khác
source: content/R1-special-relativity/11-electromagnetism-and-relativity/03-emr-transform.md
source_hash: "3350bff7"
translator: agent
reviewed_by: ""
---

@sec:emr-wire đã tìm thấy một điện trường trong một hệ, trong khi hệ kia chỉ có từ trường. @sec:emr-moving-charge đã tìm cách một điện trường tĩnh thay đổi từ hệ này sang hệ khác. Mục này tìm quy tắc cho mọi điện trường và từ trường, rồi đối chiếu nó với cả hai kết quả ấy.

## Các bản chuyển động tạo ra cả hai trường

Các bản tích điện đứng yên tạo ra một điện trường. Nếu chúng trượt dọc theo mặt của mình, mỗi bản chuyển động còn là một lớp dòng điện, và cặp bản tạo ra cả từ trường. Vậy các bản chuyển động có thể tạo ra mọi tổ hợp của hai trường, và nhờ chúng ta có thể so sánh các trường trong hai hệ.

::: derivation der:emr-transform (Các trường trong một hệ khác)
Cho hai bản rộng song song với mặt phẳng $xz$, bản dưới mang điện dương. Trong hệ $S_0$ của chính chúng, các bản mang $\pm\sigma_0$ trên mỗi đơn vị diện tích. Trong hệ $S$ chúng chuyển động với tốc độ $v_0$ theo chiều $+x$. Theo @der:emr-plates, điện tích trên mỗi đơn vị diện tích của chúng trong $S$ là $\sigma = \gamma_0\sigma_0$, với $\gamma_0$ là hệ số ứng với $v_0$, và điện trường giữa hai bản là

$$
E_y = \frac{\sigma}{\varepsilon_0} .
$$

Mỗi bản mang dòng điện $\sigma v_0$ trên mỗi đơn vị bề rộng, theo hai chiều ngược nhau ở hai bản. Cặp bản là một ống dây dẹt, và định luật Ampère (@eq:bsv-ampere) cho từ trường giữa hai bản như ở @eq:bsv-solenoid, với dòng điện trên mỗi đơn vị dài $\sigma v_0$ thay cho $nI$. Với bản dưới mang điện dương và chuyển động theo chiều $+x$, quy tắc bàn tay phải cho từ trường hướng theo $+z$:

$$
B_z = \mu_0 \sigma v_0 .
$$

Bây giờ hãy lấy hệ $S'$, chuyển động với tốc độ $v$ theo chiều $+x$ của $S$. Trong $S'$ các bản chuyển động với tốc độ $v'_0 = (v_0 - v)/(1 - vv_0/c^2)$ (@eq:lrt-add-inverse). Hệ số $\gamma'_0$ của chúng suy ra từ @eq:fvc-gamma-product, với $S$ chuyển động với vận tốc $-v$ trong $S'$: $\gamma'_0 = \gamma\gamma_0 (1 - vv_0/c^2)$. Vậy trong $S'$ các bản mang $\sigma' = \gamma'_0\sigma_0 = \gamma\sigma(1 - vv_0/c^2)$, và

$$
E'_y = \frac{\sigma'}{\varepsilon_0} = \gamma \left( \frac{\sigma}{\varepsilon_0} - v\,\frac{\sigma v_0}{\varepsilon_0 c^2} \right) = \gamma \left( E_y - vB_z \right) .
$$

Bước cuối dùng $1/(\varepsilon_0 c^2) = \mu_0$ (@eq:emw-c). Từ trường trong $S'$ là $\mu_0\sigma' v'_0$. Thừa số $1 - vv_0/c^2$ của $\sigma'$ triệt tiêu mẫu số của $v'_0$:

$$
B'_z = \mu_0 \gamma \sigma \left( v_0 - v \right) = \gamma \left( B_z - \frac{v}{c^2}\,E_y \right) ,
$$

vì $\mu_0\sigma = \sigma/(\varepsilon_0 c^2) = E_y/c^2$. Hai cặp bản, một cặp đứng yên và một cặp chuyển động, có thể cùng tạo ra mọi $E_y$ và $B_z$, nên hai kết quả trên đúng với mọi trường có các phương này.
:::

Hãy xoay các bản một góc vuông quanh trục $x$, để chúng song song với mặt phẳng $xy$. Khi đó cũng các bước ấy liên hệ $E_z$ với $B_y$, với các dấu do phép xoay mang lại: $E'_z = \gamma(E_z + vB_y)$ và $B'_y = \gamma(B_y + vE_z/c^2)$.

Các thành phần dọc theo phép chuyển hệ không đổi. Với $E_x$, đây là trường hợp thứ hai của @der:emr-plates. Các bản vuông góc với $x$ giữ nguyên điện tích trên mỗi đơn vị diện tích ở mọi tốc độ. Khi chuyển động với mặt đi trước, chúng không tạo ra từ trường. Với $B_x$, hãy lấy một ống dây dài dọc theo $x$, với $B_x = \mu_0 nI$ (@eq:bsv-solenoid). Trong một hệ mà ở đó ống dây chuyển động dọc theo trục của nó, khoảng cách giữa các vòng dây co lại theo hệ số $\gamma$, nên $n$ tăng gấp $\gamma$ lần. Điện tích đi hết một vòng trong một giây theo đồng hồ của ống dây thì mất $\gamma$ giây trong hệ ấy (@eq:tdl-dilation), nên dòng điện giảm $\gamma$ lần. Tích $nI$ không đổi, và $B_x$ cũng vậy.

## Quy tắc

Gom sáu thành phần lại. Với một hệ $S'$ chuyển động với tốc độ $v$ theo chiều $+x$ của $S$,

$$
E'_x = E_x , \qquad E'_y = \gamma \left( E_y - vB_z \right) , \qquad E'_z = \gamma \left( E_z + vB_y \right) ,
$$ {#eq:emr-transform-e}

$$
B'_x = B_x , \qquad B'_y = \gamma \left( B_y + \frac{v}{c^2}\,E_z \right) , \qquad B'_z = \gamma \left( B_z - \frac{v}{c^2}\,E_y \right) .
$$ {#eq:emr-transform-b}

Đây là **phép biến đổi trường** ứng với một phép chuyển hệ. Với vận tốc $\mathbf{v} = v\,\hat{\mathbf{x}}$ của $S'$, các thành phần ngang qua phép chuyển hệ gộp thành một quy tắc vectơ. Vì $\mathbf{v} \times \mathbf{B} = v\,(B_y\hat{\mathbf{z}} - B_z\hat{\mathbf{y}})$,

$$
\mathbf{E}'_\parallel = \mathbf{E}_\parallel , \qquad \mathbf{E}'_\perp = \gamma \left( \mathbf{E} + \mathbf{v} \times \mathbf{B} \right)_\perp , \qquad \mathbf{B}'_\parallel = \mathbf{B}_\parallel , \qquad \mathbf{B}'_\perp = \gamma \left( \mathbf{B} - \frac{\mathbf{v} \times \mathbf{E}}{c^2} \right)_\perp .
$$ {#eq:emr-transform}

Để đi ngược từ $S'$ về $S$, hãy đổi dấu của $\mathbf{v}$, như với chính phép chuyển hệ (@eq:lrt-inverse). Không trường nào như nhau trong mọi hệ. Một trường mà hệ này gọi là thuần từ thì có phần điện trong hệ khác, và ngược lại. Hai trường gộp lại mô tả một thực thể duy nhất, trường điện từ, và mỗi hệ tách nó thành $\mathbf{E}$ và $\mathbf{B}$ theo cách riêng của mình.

@fig:emr-boost cho thấy quy tắc với một hệ chuyển động ngang qua một từ trường. Ở tốc độ thấp, điện trường tăng theo $vB$. Ở tốc độ cao, cả hai trường đều tăng. Còn hiệu các bình phương của chúng, $(\gamma B)^2 - (\gamma\beta B)^2 = B^2$, thì giữ nguyên. @sec:emr-invariants sẽ trở lại với hiệu ấy.

::: figure fig:emr-boost {fig=r1-11-boost width=1 interactive=emr-boost-fields}
Các trường trong một hệ chuyển động với tốc độ $\beta c$ ngang qua một từ trường đều $B$, trong một vùng mà hệ đứng yên không có điện trường. Đường cong phía trên là từ trường trong hệ chuyển động, $\gamma B$, còn đường cong màu nhấn là điện trường của hệ ấy chia cho $c$, $\gamma\beta B$. Cả hai tăng không giới hạn khi $\beta \to 1$. Đường chấm đánh dấu $B$. Đường thẳng đứng nét đứt ở $\beta = 0{,}6$ cắt các đường cong tại $1{,}25B$ và $0{,}75B$.
:::

## Hai phép kiểm tra

*Dây dẫn.* Trong hệ $S$ của @sec:emr-wire, dây không có điện trường. Tại điện tích, ở phía trên dây về phía $+y$, từ trường của dây hướng theo $+z$ với độ lớn $B$. Hệ $S'$ của điện tích chuyển động với tốc độ $u$ theo chiều $+x$. Theo @eq:emr-transform-e, $E'_y = \gamma_u(0 - uB) = -\gamma_u uB$. Điện trường hướng về phía dây, với độ lớn $\gamma_u uB$, đúng như @eq:emr-wire-field đã tìm được bằng cách đếm ion và electron.

*Điện tích chuyển động.* Trong hệ $S'$ của một điện tích đứng yên không có từ trường. Hãy đi ngược về hệ $S$, trong đó điện tích chuyển động với tốc độ $v$ theo chiều $+x$: đổi dấu của $v$ trong @eq:emr-transform. Các thành phần điện cho $E_x = E'_x$ và $E_y = \gamma E'_y$, chính là @eq:emr-e-static. Thành phần từ cho $B_z = \gamma vE'_y/c^2 = vE_y/c^2$, và cùng với các thành phần khác,

$$
\mathbf{B} = \frac{\mathbf{v} \times \mathbf{E}}{c^2} .
$$ {#eq:emr-moving-b}

Một điện tích chuyển động có từ trường, vuông góc với vận tốc và với điện trường của nó. Ở tốc độ thấp, $\mathbf{E}$ là điện trường của định luật Coulomb, $kq\hat{\mathbf{r}}/r^2$. Với $k/c^2 = \mu_0/(4\pi)$, từ trường bằng $\mu_0 q\,\mathbf{v} \times \hat{\mathbf{r}}/(4\pi r^2)$. Đây là định luật Biot-Savart (@eq:bsv-element) cho một điện tích điểm chuyển động, với $q\mathbf{v}$ thay cho $I\,\mathrm{d}\boldsymbol{\ell}$. E1 tìm ra định luật này từ các thí nghiệm với dòng điện, còn ở đây nó suy ra từ định luật Coulomb và phép chuyển hệ.

## Các hệ chậm

Ở những tốc độ thường gặp, $\gamma = 1$ tới rất nhiều chữ số, và quy tắc trở thành

$$
\mathbf{E}' = \mathbf{E} + \mathbf{v} \times \mathbf{B} , \qquad \mathbf{B}' = \mathbf{B} - \frac{\mathbf{v} \times \mathbf{E}}{c^2} .
$$ {#eq:emr-transform-slow}

Phần thứ nhất là lực Lorentz được đọc theo một cách mới. Một điện tích $q$ chuyển động với vận tốc $\mathbf{v}$ chịu lực $q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$ (@eq:mag-lorentz). Trong hệ của chính nó, điện tích đứng yên, nên nó chỉ chịu lực điện $q\mathbf{E}'$. Hai cách nhìn khớp nhau. Phần thứ hai thì nhỏ: khi đi với tốc độ \qty{1}{m/s} qua một điện trường \qty{1e6}{V/m}, độ thay đổi của $\mathbf{B}$ là $1 \times 10^6/8{,}988 \times 10^{16} = \qty{1.1e-11}{T}$.

::: example ex:emr-magnet-frame (Một nam châm chuyển động với tốc độ 1 m/s)
*Bài toán.* Giữa hai cực của một nam châm, từ trường bằng \qty{0.50}{T} theo chiều $+z$, và không có điện trường trong hệ của nam châm. Nam châm chuyển động với tốc độ \qty{1.0}{m/s} theo chiều $+x$ qua hệ $S$ của một phòng thí nghiệm. (a) Tìm điện trường trong $S$ giữa hai cực. (b) Từ trường trong $S$ khác \qty{0.50}{T} bao nhiêu?

*Lời giải.* (a) Gọi $S'$ là hệ của nam châm. Phòng thí nghiệm chuyển động với vận tốc $-v$ dọc theo $x$ so với $S'$, với $v = \qty{1.0}{m/s}$. Theo @eq:emr-transform-e với $-v$ thay cho $v$, $E_y = \gamma(E'_y + vB'_z) = \gamma vB'_z$. Ở đây $\gamma = 1$ tới 17 chữ số, nên

$$
E_y = vB'_z = 1.0 \times 0.50 = \qty{0.50}{V/m} ,
$$

theo chiều $+y$. (b) Theo @eq:emr-transform-b, $B_z = \gamma(B'_z + vE'_y/c^2) = \gamma B'_z$. Với $\gamma - 1 = \beta^2/2 = (1{,}0/2{,}998 \times 10^8)^2/2 = 5{,}6 \times 10^{-18}$, từ trường lớn hơn \qty{0.50}{T} một lượng bằng $5{,}6 \times 10^{-18}$ lần chính nó, tức là \qty{2.8e-18}{T}.

*Kiểm tra.* Một thanh đứng yên trong $S$, nằm ngang qua khe với chiều dài dọc theo $y$, chịu điện trường của câu (a) tác dụng lên các điện tích của nó. Trên chiều dài \qty{0.20}{m}, điện trường ấy cho $0{,}50 \times 0{,}20 = \qty{0.10}{V}$. Trong hệ của nam châm, thanh chuyển động với tốc độ \qty{1.0}{m/s} qua từ trường \qty{0.50}{T}, và suất điện động $vBL$ do chuyển động (@eq:far-motional) bằng $1{,}0 \times 0{,}50 \times 0{,}20 = \qty{0.10}{V}$. Đây là trường hợp thanh kim loại nhìn từ hai hệ quy chiếu ở Chương 2 (@ex:pst-rod), giờ với trường của mỗi hệ được tìm từ quy tắc.
:::

::: check chk:emr-transform
1. Một hệ chuyển động với tốc độ $0{,}6c$ theo chiều $+x$ qua một từ trường $B_z = \qty{1.0}{T}$, không có điện trường. Tìm $\mathbf{E}'$ và $\mathbf{B}'$.
2. Trong $S$ có điện trường $E_y = \qty{1.0e6}{V/m}$ và không có từ trường. Tìm từ trường trong một hệ chuyển động với tốc độ \qty{100}{m/s} theo chiều $+x$.
3. Trong $S$ có một điện trường dọc theo $y$ và không có từ trường. Một hệ chuyển động dọc theo $x$ có thể hoàn toàn không thấy điện trường nào không?
:::

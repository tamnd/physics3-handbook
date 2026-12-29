---
title: Điều mà mọi người quan sát đều đồng ý
source: content/R1-special-relativity/11-electromagnetism-and-relativity/04-emr-invariants.md
source_hash: "1907cae8"
translator: agent
reviewed_by: ""
---

Quy tắc của @sec:emr-transform làm thay đổi cả hai trường từ hệ này sang hệ khác. Hai hệ gán cho cùng một cặp sự kiện những khoảng thời gian và khoảng cách khác nhau, nhưng chúng đồng ý về khoảng không thời gian (@eq:std-interval). Các trường cũng có những con số loại ấy. Mục này tìm ra chúng và đem chúng ra dùng.

## Hai bất biến

Lấy các trường $\mathbf{E}$ và $\mathbf{B}$ tại một sự kiện trong hệ $S$. Lấy các trường $\mathbf{E}'$ và $\mathbf{B}'$ tại cùng sự kiện ấy trong hệ $S'$, chuyển động với tốc độ $v$ theo chiều $+x$.

::: derivation der:emr-invariants (Hai con số mà mọi hệ đều đồng ý)
Bắt đầu với tích vô hướng của hai trường. Các thành phần dọc theo $x$ không đổi, nên $E'_xB'_x = E_xB_x$. Các thành phần ngang qua phép chuyển hệ lấy từ @eq:emr-transform-e và @eq:emr-transform-b:

$$
E'_yB'_y + E'_zB'_z = \gamma^2 \left( E_y - vB_z \right) \left( B_y + \frac{v}{c^2}\,E_z \right) + \gamma^2 \left( E_z + vB_y \right) \left( B_z - \frac{v}{c^2}\,E_y \right) .
$$

Khai triển các ngoặc. Các số hạng $vE_yE_z/c^2$ và $vB_yB_z$ mỗi số hạng xuất hiện một lần với dấu cộng và một lần với dấu trừ, nên chúng triệt tiêu. Phần còn lại là $E_yB_y + E_zB_z$ nhân với $1 - v^2/c^2$, và $\gamma^2(1 - v^2/c^2) = 1$:

$$
E'_yB'_y + E'_zB'_z = E_yB_y + E_zB_z .
$$

Cộng thêm các thành phần dọc theo $x$, ta được $\mathbf{E}'\cdot\mathbf{B}' = \mathbf{E}\cdot\mathbf{B}$. Bây giờ hãy xét các bình phương. Quy tắc trộn $E_y$ với $B_z$, nên hãy xét cặp này trước:

$$
E'^2_y - c^2B'^2_z = \gamma^2 \left[ \left( E_y - vB_z \right)^2 - c^2 \left( B_z - \frac{v}{c^2}\,E_y \right)^2 \right] .
$$

Các số hạng chéo là $-2vE_yB_z$ và $+2vE_yB_z$, và chúng triệt tiêu. Phần còn lại là $(E_y^2 - c^2B_z^2)(1 - v^2/c^2)$, nên $E'^2_y - c^2B'^2_z = E_y^2 - c^2B_z^2$. Cặp $E_z$ và $B_y$ cũng cho $E'^2_z - c^2B'^2_y = E_z^2 - c^2B_y^2$ theo cách ấy. Các thành phần dọc theo $x$ không đổi. Cộng ba kết quả lại.
:::

Vậy hai con số này như nhau trong $S$ và trong $S'$:

$$
\mathbf{E}'\cdot\mathbf{B}' = \mathbf{E}\cdot\mathbf{B} , \qquad E'^2 - c^2B'^2 = E^2 - c^2B^2 .
$$ {#eq:emr-invariants}

Một phép chuyển hệ theo phương bất kì khác gồm một phép xoay các trục, một phép chuyển hệ dọc theo $x$, và phép xoay ngược lại. Phép xoay không làm đổi tích vô hướng, cũng không làm đổi bình phương của một vectơ. Vậy hai con số của @eq:emr-invariants như nhau trong mọi hệ quán tính, và chúng được gọi là các bất biến của trường. Với hệ chuyển động với tốc độ $0{,}6c$ qua từ trường \qty{1.0}{T} ở @fig:emr-boost, $B'^2 - E'^2/c^2 = 1{,}25^2 - 0{,}75^2 = 1{,}00$ theo đơn vị $\mathrm{T^2}$, bằng bình phương của từ trường trong hệ đứng yên.

## Điều mà không hệ nào làm được

Dấu của $E^2 - c^2B^2$ như nhau trong mọi hệ. Một trường thuần từ trong một hệ có $E^2 - c^2B^2 = -c^2B^2 < 0$, nên mọi hệ đều thấy $E' < cB'$. Không hệ nào thấy nó là một trường thuần điện. Trường của các điện tích đứng yên có $E^2 - c^2B^2 > 0$, và không hệ nào thấy nó là trường thuần từ. Dây dẫn của @sec:emr-wire minh họa trường hợp thứ nhất. Trong hệ của điện tích, dây có cả hai trường, $E' = \gamma_u uB$ và $B' = \gamma_u B$. Khi đó $E'^2 - c^2B'^2 = \gamma_u^2(u^2 - c^2)B^2 = -c^2B^2$, như trong hệ của dây.

Tích vô hướng cũng làm như vậy với góc giữa hai trường. Nếu $\mathbf{E}$ và $\mathbf{B}$ vuông góc với nhau trong một hệ, hoặc một trong hai bằng không, thì $\mathbf{E}\cdot\mathbf{B} = 0$, và chúng vuông góc với nhau trong mọi hệ. Nếu chúng tạo với nhau một góc khác, không hệ nào làm chúng vuông góc được.

## Các trường bắt chéo

Lấy hai trường vuông góc với nhau, $E_y = E$ và $B_z = B$, với $E < cB$. Theo @eq:emr-transform-e, một hệ chuyển động theo chiều $+x$ có $E'_y = \gamma(E - vB)$, bằng không khi

$$
v = \frac{E}{B} .
$$ {#eq:emr-drift-frame}

Tốc độ này nhỏ hơn $c$, vì $E < cB$. Chiều $+x$ là chiều của $\mathbf{E} \times \mathbf{B}$. Trong hệ ấy chỉ có từ trường, và bất biến cho độ lớn của nó: $-c^2B'^2 = E^2 - c^2B^2$, nên $B' = B\sqrt{1 - E^2/(c^2B^2)} = B/\gamma$. Khi $E > cB$, hai trường đổi vai cho nhau. Một hệ có tốc độ $c^2B/E$ thì không có từ trường, và điện trường của nó bằng $E/\gamma$.

E1 đã hai lần gặp tốc độ của @eq:emr-drift-frame. Một điện tích chuyển động với tốc độ $E/B$ đi thẳng qua bộ lọc vận tốc (@eq:mag-selector). Một điện tích xuất phát từ trạng thái đứng yên thì trôi dọc theo $\mathbf{E} \times \mathbf{B}$ với tốc độ trung bình $E/B$. Hệ của @eq:emr-drift-frame giải thích cả hai. Trong hệ ấy không có điện trường, nên một điện tích đứng yên vẫn đứng yên, còn mọi điện tích khác chuyển động tròn trong $B'$. Nhìn từ phòng thí nghiệm, vòng tròn ấy trôi với tốc độ $E/B$.

::: example ex:emr-drift (Một proton trong các trường bắt chéo)
*Bài toán.* Một proton xuất phát từ trạng thái đứng yên trong các trường $E = \qty{1.0e5}{V/m}$ theo chiều $+y$ và $B = \qty{1.0}{T}$ theo chiều $+z$, là các trường của chương trình `sims/E1/cyclotron` trong E1. (a) Tìm hệ mà ở đó không có điện trường, và từ trường trong hệ ấy. (b) Mô tả chuyển động của proton trong hệ ấy, và tìm bán kính quỹ đạo tròn cùng chu kì của nó. (c) Khi proton đứng yên lần kế tiếp trong phòng thí nghiệm, nó đã đi được bao xa dọc theo $x$?

*Lời giải.* (a) Theo @eq:emr-drift-frame, hệ chuyển động với tốc độ $v = E/B = \qty{1.0e5}{m/s}$ theo chiều $+x$. Khi đó $\beta = 1{,}0 \times 10^5/2{,}998 \times 10^8 = 3{,}34 \times 10^{-4}$ và $\gamma - 1 = \beta^2/2 = 5{,}6 \times 10^{-8}$. Từ trường bằng $B' = B/\gamma$, tức là nhỏ hơn \qty{1.0}{T} một lượng bằng $5{,}6 \times 10^{-8}$ lần chính nó.

(b) Trong hệ mới, proton xuất phát với tốc độ \qty{1.0e5}{m/s} theo chiều $-x$, và chỉ có từ trường tác dụng lên nó. Nó chuyển động trên một đường tròn (@eq:mag-radius) có bán kính

$$
r = \frac{mv}{eB'} = \frac{1.673 \times 10^{-27} \times 1.0 \times 10^5}{1.602 \times 10^{-19} \times 1.0} = \qty{1.04e-3}{m} ,
$$

với chu kì $T = 2\pi m/(eB') = \qty{65.6}{ns}$ (@eq:mag-period).

(c) Trong phòng thí nghiệm, tâm của đường tròn chuyển động với tốc độ $v$ theo chiều $+x$. Sau một chu kì, proton trở lại điểm thấp nhất của đường tròn và lại đứng yên, ở xa hơn dọc theo $x$ một khoảng $vT = 1{,}0 \times 10^5 \times 65{,}6 \times 10^{-9} = \qty{6.56e-3}{m}$.

*Kiểm tra.* Khoảng cách này bằng $2\pi r$, như với một điểm trên vành một bánh xe lăn không trượt. E1 đã tính cùng quỹ đạo ấy bằng phương pháp Boris và được chu kì \qty{65.59}{ns}.
:::

## Ánh sáng trong mọi hệ

Trong một sóng ánh sáng phẳng, hai trường vuông góc với nhau, và $E = cB$ (@eq:emw-b-equals-e-over-c). Cả hai bất biến đều bằng không. Vậy trong mọi hệ, hai trường vẫn vuông góc với nhau với $E' = cB'$. Không hệ nào thấy ánh sáng là một trường tĩnh, hay là một trường thuần điện hoặc thuần từ.

Độ lớn của các trường thì có thay đổi. Cho một sóng truyền theo chiều $+x$, với $E_y = E$ và $B_z = E/c$. Theo @eq:emr-transform-e, một hệ chuyển động với tốc độ $\beta c$ theo chiều $+x$ có

$$
E'_y = \gamma \left( E - \beta c\,\frac{E}{c} \right) = \gamma (1 - \beta)\,E = \sqrt{\frac{1 - \beta}{1 + \beta}}\;E .
$$

Thừa số này là hệ số Doppler của @eq:dop-factor ứng với một người quan sát đi ra xa nguồn. Các trường của sóng giảm theo cùng tỉ lệ với tần số của nó.

::: check chk:emr-invariants
1. Trong $S$ có các trường $E_y = \qty{3.0e8}{V/m}$ và $B_z = \qty{2.0}{T}$. Có hệ nào không có điện trường không? Nếu có, hãy tìm vận tốc và từ trường của hệ ấy.
2. Trong $S$, hai trường $\mathbf{E}$ và $\mathbf{B}$ tạo với nhau một góc $30°$. Một hệ khác có thể thấy chúng vuông góc với nhau không?
3. Một người quan sát chuyển động với tốc độ $0{,}6c$ theo phương truyền của một sóng ánh sáng phẳng. Trong hệ của người quan sát, điện trường của sóng bằng bao nhiêu phần điện trường ban đầu?
:::

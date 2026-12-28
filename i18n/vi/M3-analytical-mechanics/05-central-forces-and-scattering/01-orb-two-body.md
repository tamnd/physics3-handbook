---
title: Hai vật trở thành một
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/01-orb-two-body.md
source_hash: "47957b04"
translator: agent:m1ch12
reviewed_by: ""
---

Một hành tinh và ngôi sao của nó, Trái Đất và Mặt Trăng, một proton và một electron: mỗi cặp là hai vật kéo nhau dọc theo đường nối giữa chúng. Lực chỉ phụ thuộc vào khoảng cách giữa chúng. M1 đã đưa một cặp như vậy về một vật bằng các định luật Newton (@sec:two-bodies). Mục này làm điều đó bằng hàm Lagrange. Khi đó phép đưa về một vật suy ra từ các đối xứng của Chương 4. Phép dời cả hai vật giữ động lượng của cặp, và phép quay giữ mômen động lượng của chuyển động tương đối của chúng.

## Hàm Lagrange của hai vật

Xét hai vật khối lượng $m_1$ và $m_2$ ở các vị trí $\mathbf{r}_1$ và $\mathbf{r}_2$ (@fig:orb-two-body). Thế năng $U$ của chúng chỉ phụ thuộc vào khoảng cách $r = |\mathbf{r}_2 - \mathbf{r}_1|$ giữa chúng, nên

$$ \mathcal{L} = \tfrac12 m_1\dot{\mathbf{r}}_1^2 + \tfrac12 m_2\dot{\mathbf{r}}_2^2 - U(|\mathbf{r}_2 - \mathbf{r}_1|) . $$ {#eq:orb-two-lagrangian}

Sáu tọa độ của $\mathbf{r}_1$ và $\mathbf{r}_2$ là một lựa chọn kém, vì $U$ ràng buộc cả sáu với nhau. Hãy chuyển sang khối tâm $\mathbf{R}$ và vị trí tương đối $\mathbf{r}$:

$$ \mathbf{R} = \frac{m_1\mathbf{r}_1 + m_2\mathbf{r}_2}{M} , \qquad \mathbf{r} = \mathbf{r}_2 - \mathbf{r}_1 , \qquad M = m_1 + m_2 . $$ {#eq:orb-cm-coordinates}

Đây cũng là sáu tọa độ. Giải ra các tọa độ cũ: $\mathbf{r}_1 = \mathbf{R} - (m_2/M)\,\mathbf{r}$ và $\mathbf{r}_2 = \mathbf{R} + (m_1/M)\,\mathbf{r}$, như trong @eq:two-body-positions.

::: figure fig:orb-two-body {fig=m3-05-two-body width=1}
(a) Hai vật khối lượng $m_1$ và $m_2$. Khối tâm ở $\mathbf{R}$, trên đường nối giữa chúng và gần vật nặng hơn, và $\mathbf{r}$ hướng từ vật 1 đến vật 2. (b) Mặt Trời và Sao Mộc nhìn từ trên xuống, đúng tỉ lệ ở gần Mặt Trời. Khối tâm của chúng, tâm chung mà cả hai quay quanh, nằm hơi ra ngoài Mặt Trời một chút, và tâm Mặt Trời quay quanh nó với tốc độ \qty{12.5}{m/s}.
:::

Thế các biểu thức này vào động năng. Các số hạng chéo $\pm(m_1 m_2/M)\,\dot{\mathbf{R}}\cdot\dot{\mathbf{r}}$ triệt tiêu nhau, và

$$ \mathcal{L} = \tfrac12 M\dot{\mathbf{R}}^2 + \tfrac12\mu\dot{\mathbf{r}}^2 - U(r) , \qquad \mu = \frac{m_1 m_2}{m_1 + m_2} . $$ {#eq:orb-split}

Đại lượng $\mu$ là [[reduced-mass]] của @eq:reduced-mass. Nó nhỏ hơn cả hai khối lượng. Khi một vật nặng hơn nhiều, $\mu$ gần bằng khối lượng nhỏ hơn: với Trái Đất và Mặt Trăng, có $m_\mathrm{M}/m_\mathrm{E} = 0{,}012300$ [@pitjeva2009], $\mu = m_\mathrm{M}/1{,}0123 = 0{,}98785\,m_\mathrm{M}$.

## Khối tâm tách ra khỏi bài toán

Ba tọa độ của $\mathbf{R}$ vắng mặt trong @eq:orb-split; chỉ có các tốc độ biến thiên của chúng xuất hiện. Vậy chúng là cyclic, và theo @eq:noe-cyclic các động lượng của chúng không đổi:

$$ \mathbf{P} = \frac{\partial\mathcal{L}}{\partial\dot{\mathbf{R}}} = M\dot{\mathbf{R}} = \text{hằng số} . $$ {#eq:orb-cm-momentum}

Đây là định luật bảo toàn động lượng của @sec:noe-translations: phép dời cả hai vật giữ nguyên $U$. Khối tâm chuyển động thẳng đều. Hãy chọn hệ quy chiếu trong đó nó đứng yên. Khi đó số hạng $\tfrac12 M\dot{\mathbf{R}}^2$ là một hằng số, và một hằng số trong $\mathcal{L}$ không làm thay đổi phương trình chuyển động nào. Phần còn lại là

$$ \mathcal{L} = \tfrac12\mu\dot{\mathbf{r}}^2 - U(r) , $$ {#eq:orb-one-body}

hàm Lagrange của một vật khối lượng $\mu$ ở vị trí $\mathbf{r}$, bị kéo về một tâm cố định. Bài toán hai vật đã trở thành bài toán một vật. Giải nó để tìm $\mathbf{r}(t)$, và @eq:two-body-positions cho cả hai vật. Mỗi vật chuyển động trên một bản sao của quỹ đạo của $\mathbf{r}$, thu nhỏ theo tỉ lệ $m_2/M$ hoặc $m_1/M$, ở hai phía đối nhau của khối tâm.

Vật khối lượng $\mu$ không phải là một vật thật, và không có gì nằm ở tâm lực. Nó là một cách viết chuyển động của đường nối từ vật 1 đến vật 2.

## Chuyển động nằm trong một mặt phẳng

Thế năng $U(r)$ không đổi khi $\mathbf{r}$ quay quanh một trục bất kì đi qua gốc. Theo @sec:noe-rotations, mỗi phép quay như vậy giữ một thành phần của mômen động lượng, nên toàn bộ

$$ \boldsymbol{\ell} = \mathbf{r}\times\mu\dot{\mathbf{r}} $$ {#eq:orb-ell-vector}

là hằng số. Vị trí $\mathbf{r}$ và vận tốc $\dot{\mathbf{r}}$ luôn vuông góc với vectơ cố định $\boldsymbol{\ell}$, nên chuyển động nằm trong mặt phẳng đi qua gốc và vuông góc với $\boldsymbol{\ell}$. Nếu $\boldsymbol{\ell} = 0$, vật chuyển động dọc theo một đường thẳng đi qua tâm. Trong cả hai trường hợp, hai tọa độ là đủ.

Trong mặt phẳng chuyển động, dùng tọa độ cực $r$ và $\phi$:

$$ \mathcal{L} = \tfrac12\mu\left(\dot r^2 + r^2\dot\phi^2\right) - U(r) . $$ {#eq:orb-polar-lagrangian}

Đây là hàm Lagrange của @ex:lag-polar, với $\mu$ ở chỗ của $m$. Có hai đại lượng được giữ:

- Góc $\phi$ là cyclic, nên động lượng của nó không đổi:
  $$ \ell = \frac{\partial\mathcal{L}}{\partial\dot\phi} = \mu r^2\dot\phi . $$ {#eq:orb-ell}
  Đây là độ lớn của $\boldsymbol{\ell}$. Nó cho định luật diện tích của Kepler: đường nối từ tâm quét diện tích với tốc độ $\tfrac12 r^2\dot\phi = \ell/(2\mu)$.
- Thời gian vắng mặt trong $\mathcal{L}$, và các liên kết không chuyển động, nên theo @sec:noe-energy năng lượng được giữ:
  $$ E = \tfrac12\mu\left(\dot r^2 + r^2\dot\phi^2\right) + U(r) . $$ {#eq:orb-energy}

Phép đếm khớp nhau. Hai vật có sáu tọa độ. Động lượng $\mathbf{P}$ cố định ba trong số đó. Hướng của $\boldsymbol{\ell}$ cố định thêm hai bằng cách đặt chuyển động vào một mặt phẳng. Còn $\ell$ và $E$ là hai hằng số cho hai tọa độ $r$ và $\phi$ còn lại. Mục sau dùng $\ell$ và $E$ để giải chuyển động.

::: example ex:orb-sun-jupiter (Mặt Trời và Sao Mộc)
*Bài toán.* Coi Mặt Trời và Sao Mộc là một cặp không có vật nào khác, trên một quỹ đạo tròn bán kính $a = \qty{5.2029}{au}$ [@standish1992]. Khối lượng Mặt Trời gấp 1047,35 lần khối lượng Sao Mộc [@jplplanphys2026]. Tìm khối lượng rút gọn, vị trí của khối tâm, tốc độ của Mặt Trời quanh khối tâm, và chu kì.

*Lời giải.* Với $q = m_\mathrm{J}/M_\odot = 1/1047{,}35$, khối lượng rút gọn là $\mu = m_\mathrm{J}/(1 + q) = 0{,}99905\,m_\mathrm{J}$. Khối tâm nằm trên đường nối giữa chúng, ở khoảng cách

$$ d_\odot = \frac{m_\mathrm{J}}{M}\,a = \frac{a}{1048.35} = \qty{7.42e8}{m} $$

tính từ tâm Mặt Trời, bằng 1,07 lần bán kính Mặt Trời, \const{R_sun}. Trên quỹ đạo tròn, chuyển động tương đối có tốc độ $v$ thỏa mãn $\mu v^2/a = GM_\odot m_\mathrm{J}/a^2$, nên

$$ v^2 = \frac{G(M_\odot + m_\mathrm{J})}{a} = \frac{\const{GM_sun}\,(1 + q)}{a} , \qquad v = \qty{13.06}{km/s} . $$

Mặt Trời chuyển động trên một đường tròn bán kính $d_\odot$, bằng phần $m_\mathrm{J}/M$ của quỹ đạo tương đối, với tốc độ $v/1048{,}35 = \qty{12.5}{m/s}$. Chu kì là $2\pi a/v = \qty{3.74e8}{s} = \qty{11.9}{yr}$.

*Kiểm tra.* Hai vật kéo nhau mạnh như nhau, nhưng vật nhẹ hơn gần như làm hết phần chuyển động: Sao Mộc quay vòng với tốc độ $v\,M_\odot/M = \qty{13.05}{km/s}$, nhanh hơn Mặt Trời một nghìn lần. Một ngôi sao lắc lư với tốc độ khoảng \qty{10}{m/s} với chu kì nhiều năm chính là điều mà các nhà thiên văn tìm kiếm trong ánh sáng của các ngôi sao khác, để tìm những hành tinh giống Sao Mộc.
:::

Khối tâm của Mặt Trời và Sao Mộc nằm bên ngoài Mặt Trời (@fig:orb-two-body b). Khối tâm của Trái Đất và Mặt Trăng nằm bên trong Trái Đất, cách tâm Trái Đất \qty{4671}{km} (@sec:barycentre).

::: check chk:orb-two-body
1. Tìm khối lượng rút gọn của hai khối lượng bằng nhau $m$. Khối tâm của chúng ở đâu, và quỹ đạo của chúng lớn bao nhiêu so với quỹ đạo của $\mathbf{r}$?
2. Chứng tỏ rằng trong hệ quy chiếu khối tâm, mômen động lượng toàn phần của hai vật, $m_1\mathbf{r}_1'\times\dot{\mathbf{r}}_1' + m_2\mathbf{r}_2'\times\dot{\mathbf{r}}_2'$, bằng $\boldsymbol{\ell}$ của @eq:orb-ell-vector.
3. Hai quả cầu tích điện ở cách xa nhau ngoài không gian, một quả gắn chặt vào một khung nặng. Bạn có thể dùng khối lượng rút gọn cho quả kia không? Bạn dùng khối lượng nào?
4. Một vật chuyển động dưới một lực kéo nó về phía trục $z$ và chỉ phụ thuộc vào khoảng cách tới trục đó. Đại lượng nào trong $\mathbf{P}$, $\boldsymbol{\ell}$ và $E$ được giữ, và chuyển động có nằm trong một mặt phẳng không?
:::

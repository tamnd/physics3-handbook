---
title: Lời giải
source: content/M3-analytical-mechanics/01-constraints/solutions.md
source_hash: "24dabbc7"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cns-ready
1. Khoảng cách là $\sqrt{0{,}12^2 + 0{,}16^2} = \qty{0.20}{m}$. Góc tính từ phương thẳng đứng hướng xuống có tang bằng $0{,}12/0{,}16 = 0{,}75$, nên nó bằng $36{,}9^\circ$, về phía $+x$.
2. Góc tăng đều, nên $\ddot\theta = 0$ và chỉ còn phần $-r\dot\theta^2$ dọc theo $\hat{\mathbf{r}}$. Độ lớn của nó là $0{,}20 \times 3{,}0^2 = \qty{1.8}{m/s^2}$, hướng vào tâm.
3. Theo @eq:atwood-a, $a = (0{,}5/2{,}5)\,g = \qty{1.96}{m/s^2}$. Lực căng là $m_1(g + a) = \qty{11.8}{N}$.
4. $\dot x = R\cos\theta\,\dot\theta = 0{,}20 \times 0{,}866 \times 2{,}0 = \qty{0.346}{m/s}$.
5. $v_\mathrm{cm} = \omega R = \qty{0.60}{m/s}$. Mười vòng quay đưa tâm đi được mười lần chu vi vành, $10 \times 2\pi \times \qty{0.30}{m} = \qty{18.8}{m}$.
:::

::: answer chk:cns-count
1. Một, góc quanh vòng. Vung cái vòng không làm thay đổi phép đếm. Tay bạn xác định vị trí của vòng tại mỗi thời điểm, nên vòng là một liên kết chuyển động, và vị trí của hạt cườm trên vòng vẫn là con số tự do duy nhất.
2. Sáu tọa độ trên mặt bàn và hai thanh: $6 - 2 = 4$. Chẳng hạn, vị trí của quả cầu ở giữa và góc của hai thanh.
3. Chín tọa độ và ba khoảng cách cố định: sáu, như với mọi vật rắn có các điểm không nằm trên một đường thẳng.
4. Mỗi lưỡi kéo riêng lẻ có ba bậc trên mặt bàn, hai cho vị trí và một cho hướng. Cái chốt giữ một điểm của hai lưỡi với nhau, tức là hai phương trình: $6 - 2 = 4$. Đó là vị trí và hướng của một lưỡi, và góc mở của cái kéo.
:::

::: answer chk:cns-coordinates
1. Trên sợi dây, $y = x^2/(2a)$, nên $\dot y = x\dot x/a$. Khi đó $K = \tfrac12 m(\dot x^2 + \dot y^2) = \tfrac12 m(1 + x^2/a^2)\,\dot x^2$.
2. Quả nặng của một con lắc cầu có thể ở bất kì đâu trên một mặt cầu, nên không gian cấu hình của nó là một mặt cầu. Hai hạt cườm đi xuyên qua nhau có mỗi hạt một góc, và không gian cấu hình là một mặt xuyến, như với con lắc kép.
3. Với $\theta_1 = \theta_2 = \theta$, @eq:cns-double-pendulum-k trở thành $\tfrac12 m_1 l_1^2\dot\theta^2 + \tfrac12 m_2 (l_1^2 + l_2^2 + 2l_1 l_2)\dot\theta^2$. Khi đó quả nặng thứ hai chuyển động trên một đường tròn bán kính $l_1 + l_2$, và phần của nó là $\tfrac12 m_2 (l_1 + l_2)^2\dot\theta^2$, đúng như phải thế.
4. Ở đáy, nơi nó thấp nhất và năng lượng của nó hoàn toàn là động năng. Ở đó $R\dot\theta^2 = 4g$, nên $v = \sqrt{4gR} = \qty{2.80}{m/s}$.
:::

::: answer chk:cns-holonomic
1. Hạt cườm trên dây cố định, thanh và con lắc bị kéo dây là holonom. Con lắc bị kéo dây có $x^2 + y^2 = l(t)^2$. Quả bóng trên mặt bàn là holonom khi nó còn chạm, $z = r$; nó là một liên kết có thể buông ra.
2. Chỉ có con lắc có dây bị kéo lên. Chiều dài của nó là một hàm cho trước của thời gian.
3. Sợi dây kéo mỗi khối lên với cùng một lực, và hai khối di chuyển những quãng bằng nhau theo hai hướng ngược nhau. Với một ròng rọc nặng, lực căng ở hai bên khác nhau, và công của dây lên các khối không còn triệt tiêu. Phần chênh lệch đi vào động năng của ròng rọc đang quay. Năng lượng vẫn không đổi nếu bạn cộng thêm $\tfrac12 I\omega^2$ của ròng rọc.
4. Một bất đẳng thức: cái bát có thể đẩy quả bóng nhưng không kéo được nó. Điều đó quan trọng khi quả bóng chuyển động đủ nhanh ở phần trên của bát để lực đẩy phải trở thành âm. Khi đó quả bóng rời khỏi bề mặt.
:::

::: answer chk:cns-rolling
1. $22/(2\pi \times 0{,}35) = 10{,}0$ vòng. Trên một đường thẳng số vòng chỉ phụ thuộc vào quãng đường, vì bánh xe là một hệ holonom.
2. Không. Số vòng quay của đồng xu là chiều dài đường đi chia cho $2\pi R$, và các đường có cùng hai đầu có thể có chiều dài khác nhau.
3. Các tọa độ là vị trí $(x, y)$ của lưỡi trượt và hướng $\psi$ của nó. Liên kết là @eq:cns-no-sideslip, $\dot x\sin\psi - \dot y\cos\psi = 0$. Giày trượt có hai vận tốc độc lập: nó có thể lướt dọc theo lưỡi và có thể quay.
4. Liên kết $a\,\dot x + b\,\dot y = 0$ là phương trình vi phân $\mathrm{d}y/\mathrm{d}x = -a/b$. Qua mỗi điểm có một đường cong nghiệm, và các đường cong là các đường mức của một hàm $g(x, y)$ nào đó (math3:N4). Vậy liên kết là $g(x, y) = \text{const}$, tức là holonom.
:::

::: answer chk:cns-virtual
1. Hạt cườm có thể dịch chuyển một đoạn nhỏ theo chiều nào cũng được dọc theo dây, $\delta\mathbf{r} = \delta s\,(\cos 30^\circ, \sin 30^\circ)$. Dây cố định, nên dịch chuyển thực nằm dọc theo nó và là một trong các dịch chuyển ảo.
2. Không. Thang máy thêm một phần hướng lên vào dịch chuyển thực, nên nó rời khỏi dây như dây đang nằm tại thời điểm đó. Một dịch chuyển ảo ở trên dây.
3. Phản lực pháp tuyến và lực ma sát tác dụng tại điểm tiếp xúc, điểm này đứng yên trong một khoảnh khắc, nên chúng không sinh công ảo. Trọng lực có sinh công ảo.
4. Không. Lực ma sát trượt hướng ngược mọi dịch chuyển ảo xuống dốc, nên công ảo của nó âm. Các phương pháp của chương này tính nó là một lực hoạt động có độ lớn $\mu_\mathrm{k}F_\mathrm{N}$, với $F_\mathrm{N}$ lấy từ chuyển động theo phương vuông góc với mặt dốc.
:::

::: answer chk:cns-lab
1. Ma sát làm tăng lực kéo khi đi lên và làm giảm nó khi đi xuống những lượng gần bằng nhau. Trong trung bình, hai thay đổi đó triệt tiêu nhau, đến bậc nhất theo ma sát.
2. $\eta + \eta^2 = 1{,}55/0{,}84 = 1{,}845$, nên $\eta = 0{,}947$, gần bằng 0,95.
3. Cái chai đã nhanh dần trên đường đi xuống. Khi đó một phần trọng lượng của nó dùng cho gia tốc của nó, và cân chỉ ít hơn so với khi chai đi với tốc độ không đổi. Một số đọc chỉ là một sự cân bằng khi cái chai chuyển động với tốc độ không đổi.
:::

## Bài tập

::: answer exr:cns-count-systems
(a) 1. (b) 2. (c) 3. (d) 5. (e) 3.
:::

::: solution exr:cns-count-systems
(a) Đường xoắn ốc là một đường cong trong không gian: hai phương trình loại bỏ hai trong ba tọa độ, $3 - 2 = 1$. (b) Mặt cầu là một phương trình, $3 - 1 = 2$. (c) Hai đầu trên mặt bàn, bốn tọa độ, và một chiều dài cố định: $4 - 1 = 3$, hai cho vị trí và một cho hướng. (d) $6 - 1 = 5$, như với quả tạ đôi của @sec:cns-degrees-of-freedom. (e) Ba quả nặng trong một mặt phẳng cần sáu tọa độ, và ba thanh cố định ba khoảng cách: $6 - 3 = 3$, ba góc.
:::

::: answer exr:cns-molecule
(a) 5. (b) 6. (c) Bốn với cacbon điôxit và ba với nước.
:::

::: solution exr:cns-molecule
(a) Một vật rắn có sáu bậc tự do, ba cho vị trí và ba cho các phép quay. Với các nguyên tử trên một đường thẳng, một phép quay quanh đường đó không làm nguyên tử nào di chuyển, nên nó không được đếm: $6 - 1 = 5$. (b) Các nguyên tử của nước không nằm trên một đường thẳng, nên cả sáu đều được đếm. (c) Trong chín bậc, các chuyển động rắn chiếm năm với cacbon điôxit và sáu với nước. Còn lại $9 - 5 = 4$ và $9 - 6 = 3$ chuyển động làm thay đổi hình dạng.
:::

::: answer exr:cns-linkage
(a) 1. (b) 2.
:::

::: solution exr:cns-linkage
(a) Các khớp chuyển động A và B cần bốn tọa độ trong mặt phẳng. Các thanh OA, AB và BC cố định ba khoảng cách: $4 - 3 = 1$. (b) Các khớp A, B và D cần sáu tọa độ, và bốn thanh OA, AB, BD và DC cố định bốn khoảng cách: $6 - 4 = 2$. (c) Với một bậc tự do, một góc xác định toàn bộ cơ cấu. Khi đó một động cơ duy nhất quay tay quay OA sẽ dẫn mọi điểm đi theo một đường do thiết kế quy định.
:::

::: answer exr:cns-helix
(a) $K = \tfrac12 m(\rho^2 + c^2)\dot\phi^2$ và $U = mgc\phi$. (b) $\ddot z = -g/(1 + 4\pi^2) = -\qty{0.242}{m/s^2}$. (c) Như nhau.
:::

::: solution exr:cns-helix
(a) Vận tốc là $(-\rho\sin\phi\,\dot\phi, \rho\cos\phi\,\dot\phi, c\dot\phi)$, và bình phương của nó là $(\rho^2 + c^2)\dot\phi^2$. Độ cao là $z = c\phi$, nên $U = mgc\phi$. (b) Đạo hàm theo thời gian của $K + U$ là $m(\rho^2 + c^2)\dot\phi\ddot\phi + mgc\dot\phi = 0$. Vậy $\ddot\phi = -gc/(\rho^2 + c^2)$ và $\ddot z = c\ddot\phi = -gc^2/(\rho^2 + c^2)$. Độ cao tăng thêm trên mỗi radian là $c = 5{,}0/(2\pi) = 0{,}796$, tính bằng xentimét. Khi đó $c/\rho = 1/(2\pi)$, và $c^2/(\rho^2 + c^2) = 1/(1 + 4\pi^2) = 0{,}0247$. (c) Sợi dây leo lên với góc $\alpha$ có $\tan\alpha = c/\rho = 0{,}159$, tức $9{,}04^\circ$. Một khối trên mặt dốc như vậy có gia tốc $g\sin\alpha$ dọc theo mặt dốc, và phần hướng xuống là $g\sin^2\alpha = g\tan^2\alpha/(1 + \tan^2\alpha)$. Đó là cùng một giá trị: đường xoắn ốc là một mặt dốc quấn quanh một hình trụ.
:::

::: answer exr:cns-cone
(a) Xem lời giải. (b) $L_z = mr^2\sin^2\alpha\,\dot\phi$ giữ không đổi, và nó giữ hạt cườm cách xa đỉnh trừ khi $L_z = 0$.
:::

::: solution exr:cns-cone
(a) Hạt cườm ở khoảng cách $r\sin\alpha$ tới trục và ở độ cao $r\cos\alpha$ trên đỉnh. Vị trí của nó là $(r\sin\alpha\cos\phi, r\sin\alpha\sin\phi, r\cos\alpha)$. Bình phương vận tốc của nó là $\dot r^2 + r^2\sin^2\alpha\,\dot\phi^2$, và $U = mgr\cos\alpha$. (b) Không có mômen đối với trục, nên mômen động lượng đối với trục không đổi: $L_z = m(r\sin\alpha)^2\dot\phi$. Phần động năng ứng với nó là $L_z^2/(2mr^2\sin^2\alpha)$, phần này tăng không giới hạn khi $r$ giảm về không. Năng lượng cố định, nên hạt cườm quay lại tại một giá trị $r$ nhỏ nhất lớn hơn không.
:::

::: answer exr:cns-config-paths
(a) A: các dao động nhỏ của cả hai thanh. B: hai thanh cùng lắc, thanh dưới lắc xa hơn. C: thanh dưới quay qua đỉnh. (b) C. (c) B.
:::

::: solution exr:cns-config-paths
(a) Đường A ở gần tâm, nên cả hai góc đều nhỏ. Vòng của nó cho thấy hai góc không giữ một tỉ số không đổi. Đường B là một đường thẳng qua tâm, với $\theta_2 = \sqrt2\,\theta_1$: tại mỗi thời điểm hai thanh lắc về cùng một phía. Đường C chạm tới cạnh trên, nơi $\theta_2 = \pi$ và thanh dưới chỉ thẳng lên trên. (b) Đường C đi ra qua cạnh $\theta_2 = \pi$ và quay lại tại $\theta_2 = -\pi$. Đó là cùng một vị trí, nên thanh dưới đã đi qua đỉnh và quay trọn một vòng. (c) Đường B: trên một đường thẳng qua tâm, tỉ số $\theta_2/\theta_1$ cố định. Với các quả nặng và các thanh bằng nhau, mode chậm có tỉ số $\sqrt2$.
:::

::: answer exr:cns-sliding-support
(a) 2, chẳng hạn $x$ và $\theta$. (c) $p = (M + m)\dot x + ml\cos\theta\,\dot\theta$, động lượng theo phương ngang.
:::

::: hint exr:cns-sliding-support
Viết quả nặng ở $(x + l\sin\theta, -l\cos\theta)$ rồi lấy đạo hàm. Với câu (c), hãy hỏi những ngoại lực nào tác dụng dọc theo thanh ray.
:::

::: answer exr:cns-predict-check
(a) \qty{1.98}{m/s} và \qty{2.80}{m/s}. (b) \qty{0.196}{N} và \qty{0.491}{N}, cả hai hướng vào tâm. (c) \qty{0.133}{m}.
:::

::: solution exr:cns-predict-check
(a) Với $\theta$ tính từ đáy, sự không đổi của $K + U$ cho $v^2 = 2gR(1 + \cos\theta)$. Ở cạnh bên $v^2 = 2gR$, nên $v = \qty{1.98}{m/s}$. Ở đáy $v^2 = 4gR$, nên $v = \qty{2.80}{m/s}$. (b) Theo @sec:cns-generalized-coordinates, $F_\mathrm{N} = mg(2 + 3\cos\theta)$, hướng vào tâm khi nó dương. Ở cạnh bên nó bằng $2mg = \qty{0.196}{N}$, và ở đáy $5mg = \qty{0.491}{N}$. (c) Lực đẩy bằng không ở chỗ $\cos\theta = -2/3$, ở độ cao $2R/3 = \qty{0.133}{m}$ trên tâm.
:::

::: answer exr:cns-atwood-unequal
(a) \qty{1.09}{m/s^2}, hướng lên. (b) \qty{1.04}{m/s}. (c) \qty{21.8}{N}.
:::

::: solution exr:cns-atwood-unequal
(a) Với $y$ là độ cao của khối nhẹ hơn $m_1$, khối nặng hơn ở $-y$ cộng một hằng số. Khi đó $K = \tfrac12(m_1 + m_2)\dot y^2$ và $U = (m_1 - m_2)gy$. Đạo hàm theo thời gian của $K + U$ bằng không, nên $\ddot y = (m_2 - m_1)g/(m_1 + m_2) = (0{,}5/4{,}5)\,g = \qty{1.09}{m/s^2}$. (b) Năng lượng cho $\tfrac12 (m_1 + m_2) v^2 = (m_2 - m_1)\,gh$ khi khối nặng hơn đã rơi một đoạn $h = \qty{0.50}{m}$. Vậy $v^2 = 2\ddot y h = \qty{1.09}{m^2/s^2}$, và $v = \qty{1.04}{m/s}$. (c) Với khối nhẹ hơn, $F_\mathrm{T} - m_1 g = m_1\ddot y$, nên $F_\mathrm{T} = m_1(g + \ddot y) = (\qty{2.0}{kg})(\const{g} + \qty{1.09}{m/s^2}) = \qty{21.8}{N}$.
:::

::: answer exr:cns-classify
(a) Holonom, không có thời gian, không buông ra. (b) Holonom, có thời gian. (c) Holonom, không có thời gian, có thể buông ra. (d) Không holonom. (e) Holonom.
:::

::: solution exr:cns-classify
(a) Sợi dây cho hai phương trình giữa các tọa độ, không đổi theo thời gian, và một hạt cườm đã xỏ vào thì không thể rời dây. (b) Thanh cho $x^2 + (y - h(t))^2 = l^2$, với độ cao $h(t)$ của điểm treo do động cơ quy định. (c) Cái bát cho một bất đẳng thức: viên bi ở trên bề mặt hoặc ở phía trên nó. (d) Giày trượt tuân theo @eq:cns-no-sideslip, một liên kết đối với vận tốc mà không phương trình nào giữa các tọa độ thay thế được. (e) Trên một đường thẳng, chuyển động lăn cho $x = R\phi$ cộng một hằng số, như với bánh xe của @sec:cns-rolling. Cả (d) lẫn (e) đều không chứa thời gian, và cả hai đều không còn đúng nếu lưỡi trượt hay cái lon bị trượt.
:::

::: answer exr:cns-dome-ice
(a) \qty{0.333}{m}. (b) \qty{1.81}{m/s}, dọc theo mái vòm, $48{,}2^\circ$ dưới phương ngang.
:::

::: solution exr:cns-dome-ice
(a) Như trong @sec:cns-holonomic, khối rời đi ở chỗ $\cos\phi = 2/3$, với $\phi$ đo từ đỉnh. Đó là ở độ cao $2R/3 = \qty{0.333}{m}$. (b) Nó đã rơi $R/3$, nên $v^2 = 2gR/3 = 3{,}27$ tính bằng mét vuông trên giây bình phương, và $v = \qty{1.81}{m/s}$. Nó chuyển động dọc theo tiếp tuyến của mái vòm, tiếp tuyến này hợp góc $\phi = 48{,}2^\circ$ với phương ngang.
:::

::: answer exr:cns-ladder
(a) 1, góc $\theta$. (b) và (c): xem gợi ý.
:::

::: hint exr:cns-ladder
Đầu trên ở $(0, l\cos\theta)$ và chân thang ở $(l\sin\theta, 0)$, nên tâm chuyển động trên một đường tròn bán kính $l/2$. Hãy cộng động năng của tâm và động năng của chuyển động quay, với $I = ml^2/12$. Với câu (c), bức tường cho lực nằm ngang duy nhất, nên lực đẩy của nó là $m\ddot x_\mathrm{cm}$. Tìm $\dot\theta^2$ và $\ddot\theta$ từ năng lượng, rồi hỏi khi nào $\ddot x_\mathrm{cm}$ trở thành âm.
:::

::: answer exr:cns-coin-circle
(a) 6,67 vòng. (b) $240^\circ$ quanh vành tính từ trên cùng. (c) Một bội số của \qty{1.2}{cm}, chẳng hạn \qty{7.2}{cm} hay \qty{8.4}{cm}.
:::

::: solution exr:cns-coin-circle
(a) Vành lăn dọc theo toàn bộ đường đi, nên số vòng là chiều dài đường đi chia cho chu vi vành: $80/12 = 6{,}67$. (b) Vết đã đi quá điểm trên cùng hai phần ba vòng, tức $240^\circ$ quanh vành. (c) Số vòng là một số nguyên khi bán kính của đường tròn là một bội số nguyên của \qty{12}{mm}.
:::

::: answer exr:cns-parking
(b) \qty{0.341}{m} sang ngang và \qty{2.59}{m} về phía sau.
:::

::: solution exr:cns-parking
(a) Trên một cung bán kính $\rho$ quay một góc $\alpha$, trục xe đi được $\rho\sin\alpha$ dọc theo hướng ban đầu và $\rho(1 - \cos\alpha)$ vuông góc với nó. Cung thứ hai quay ngược lại một góc $\alpha$. Nó là cung thứ nhất quay đi nửa vòng, nên nó thêm cùng hai độ dời theo cùng các hướng. Hướng của xe kết thúc ở chỗ nó bắt đầu. (b) $10 \times (1 - 0{,}9659) = \qty{0.341}{m}$ và $10 \times 0{,}2588 = \qty{2.59}{m}$. (c) Trục xe không bao giờ di chuyển sang ngang so với xe, nhưng xe đã đổi hướng giữa các bước. Một liên kết đối với vận tốc giới hạn các hướng chuyển động tại mỗi chỗ, chứ không giới hạn các chỗ mà xe có thể tới.
:::

::: answer exr:cns-ideal-which
(a) Không. (b) Có. (c) Có. (d) Không. (e) Không.
:::

::: solution exr:cns-ideal-which
(a) Ma sát của dây hướng dọc theo dây, ngược chiều chuyển động, nên công ảo của nó trong một dịch chuyển dọc theo dây là âm. (b) Điểm tiếp xúc của quả bóng chuyển động cùng mâm quay nhưng không chuyển động so với mâm, và một dịch chuyển ảo tại một thời điểm đứng yên để nó ở nguyên chỗ trên mâm. Một liên kết chuyển động vẫn có thể là lí tưởng. (c) Cả hai lực đẩy đều vuông góc với các mặt, và hai đầu thang chuyển động dọc theo các mặt đó. (d) Sợi dây thừng trượt trên ròng rọc, và ma sát tác dụng dọc theo sợi dây ngược chiều chuyển động, như trong (a). (e) Một lốp xe trượt lết thì trượt trên mặt đường, nên ma sát là ma sát trượt, với công ảo âm.
:::

::: answer exr:cns-crowbar
(a) \qty{60}{N}. (b) \qty{0.50}{cm}.
:::

::: solution exr:cns-crowbar
(a) Một phép quay ảo $\delta\theta$ dời tay bạn một đoạn $0{,}80\,\delta\theta$ và đầu móc một đoạn $0{,}040\,\delta\theta$. Lực của điểm tựa không sinh công ảo. Vậy $F(0{,}80)\,\delta\theta - (1200)(0{,}040)\,\delta\theta = 0$, và $F = \qty{60}{N}$. (b) Mép thùng đi được $0{,}040/0{,}80 = 1/20$ quãng đường của tay bạn, tức \qty{0.50}{cm}.
:::

::: answer exr:cns-blocks
(a) \qty{1.41}{kg}. (b) $Q_s = -\qty{2.87}{N}$; khối \qty{2.0}{kg} trượt xuống.
:::

::: solution exr:cns-blocks
(a) Hãy cho $\delta s$ dời khối có khối lượng $m_1 = \qty{2.0}{kg}$ lên trên mặt của nó và khối kia, khối lượng $m_2$, xuống trên mặt của nó. Các trọng lực sinh công ảo $-m_1 g\sin 30^\circ\,\delta s + m_2 g\sin 45^\circ\,\delta s$, còn các mặt nêm, sợi dây và ròng rọc không sinh công ảo. Cân bằng đòi hỏi $m_2 = m_1\sin 30^\circ/\sin 45^\circ = \qty{1.41}{kg}$. (b) Với $m_2 = \qty{1.0}{kg}$, $Q_s = (m_2\sin 45^\circ - m_1\sin 30^\circ)\,g = (0{,}707 - 1{,}000)(\qty{1.0}{kg})\,\const{g} = -\qty{2.87}{N}$. Nó âm, nên $s$ bắt đầu giảm: khối nặng hơn trượt xuống trên mặt của nó và kéo khối nhẹ hơn đi lên.
:::

::: answer exr:cns-toggle
(b) \qty{284}{N} và \qty{572}{N}. (c) Nó tăng không giới hạn; các thanh và khung máy bị uốn.
:::

::: solution exr:cns-toggle
(a) Hãy đặt chốt cố định tại gốc tọa độ, với trục $y$ hướng lên. Khuỷu ở $(l\sin\beta, -l\cos\beta)$ và pít-tông ở $(0, -2l\cos\beta)$. Một thay đổi ảo $\delta\beta$ dời khuỷu sang ngang một đoạn $l\cos\beta\,\delta\beta$ và pít-tông lên một đoạn $2l\sin\beta\,\delta\beta$. Lực $P$ hướng về phía rãnh dẫn, nên công ảo của nó là $-Pl\cos\beta\,\delta\beta$. Phôi bên dưới đẩy pít-tông lên với lực $R$, lực này sinh công $2Rl\sin\beta\,\delta\beta$. Các chốt và rãnh dẫn không sinh công ảo. Tổng bằng không khi $R = P\cos\beta/(2\sin\beta) = P/(2\tan\beta)$. (b) $\tan 10^\circ = 0{,}1763$ và $\tan 5^\circ = 0{,}0875$, nên $R = \qty{284}{N}$ và \qty{572}{N}. (c) Khi $\beta$ tiến về không, $R$ tăng không giới hạn trong khi pít-tông dịch chuyển ngày càng ít. Công $P\,\delta x$ mà bạn đưa vào vẫn bằng $R\,\delta y$. Trong một máy ép thật, các thanh, các chốt và khung máy bị giãn và uốn, và chúng quyết định lực lớn nhất.
:::

::: answer exr:cns-wire-force
(b) Tại $x = aF/(mg)$. (c) Cách điểm thấp nhất \qty{12.7}{cm}, đo theo phương ngang.
:::

::: solution exr:cns-wire-force
(a) Hạt cườm ở $\mathbf{r} = (x, x^2/2a)$, nên $\partial\mathbf{r}/\partial x = (1, x/a)$. Trọng lực $(0, -mg)$ cho $Q_x = -mgx/a$. Kết quả tương tự suy ra từ $U = mgx^2/(2a)$ và $Q_x = -\partial U/\partial x$. (b) Nam châm cộng thêm $F$ vào $Q_x$, vì $\partial\mathbf{r}/\partial x$ có phần nằm ngang bằng 1. Cân bằng đòi hỏi $Q_x = F - mgx/a = 0$, nên $x = aF/(mg)$. (c) $x = (\qty{0.50}{m})(\qty{0.050}{N})/((\qty{0.020}{kg})\,\const{g}) = \qty{0.127}{m}$.
:::

::: answer exr:cns-turning-rod
(b) Sau \qty{1.15}{s}. (c) Lực đẩy ngang của thanh.
:::

::: solution exr:cns-turning-rod
(a) Hạt cườm ở $\mathbf{r} = r(\cos\Omega t, \sin\Omega t, 0)$. Tại một thời điểm đứng yên, nó chỉ có thể dịch chuyển dọc theo thanh, $\delta\mathbf{r} = \mathbf{e}_r\,\delta r$. Phần của gia tốc dọc theo thanh là $\ddot r - r\Omega^2$, như trong @eq:polar-acceleration. Trọng lực và lực đẩy của thanh vuông góc với thanh, nên @eq:cns-dalembert cho $-m(\ddot r - r\Omega^2)\,\delta r = 0$. (b) Từ trạng thái nghỉ, $r = r_0\cosh\Omega t$. Nó đạt \qty{50}{cm} khi $\cosh\Omega t = 5$, nên $\Omega t = 2{,}29$ và $t = \qty{1.15}{s}$. (c) Thanh đẩy hạt cườm theo phương ngang, theo hướng mà thanh quay, và hạt cườm chuyển động theo hướng đó. Lực đẩy đó sinh công thực, do động cơ trả, nhưng không sinh công ảo.
:::

::: answer exr:cns-turning-small
(a) \qty{4.90}{rad/s}. (b) \qty{8.71}{rad/s}.
:::

::: hint exr:cns-turning-small
Với (a), thay $\sin\theta \approx \theta$ và $\cos\theta \approx 1$ vào phương trình chuyển động. Với (b), viết $\theta = \theta_\mathrm{b} + \epsilon$ và giữ các số hạng bậc nhất theo $\epsilon$.
:::

::: solution exr:cns-turning-small
(a) Gần điểm thấp nhất, $\sin\theta \approx \theta$ và $\cos\theta \approx 1$, nên $\ddot\theta \approx -(g/R - \Omega^2)\,\theta$. Đây là một dao động tử điều hòa với $\omega^2 = g/R - \Omega^2 = 49{,}05 - 25{,}0 = 24{,}05$ tính bằng $\unit{rad^2/s^2}$, nên $\omega = \qty{4.90}{rad/s}$. (b) Hãy viết $f(\theta) = (\Omega^2\cos\theta - g/R)\sin\theta$ và $\theta = \theta_\mathrm{b} + \epsilon$. Khi đó $\ddot\epsilon \approx f'(\theta_\mathrm{b})\,\epsilon$, với $f'(\theta_\mathrm{b}) = -\Omega^2\sin^2\theta_\mathrm{b} + (\Omega^2\cos\theta_\mathrm{b} - g/R)\cos\theta_\mathrm{b}$. Biểu thức trong ngoặc bằng không tại chỗ nằm yên, nên $\omega = \Omega\sin\theta_\mathrm{b}$. Với $\cos\theta_\mathrm{b} = 0{,}4905$, $\sin\theta_\mathrm{b} = 0{,}8714$ và $\omega = \qty{8.71}{rad/s}$.
:::

::: answer exr:cns-atwood-pulley
(b) \qty{1.82}{m/s^2}, so với \qty{1.96}{m/s^2} khi ròng rọc nhẹ.
:::

::: solution exr:cns-atwood-pulley
(a) Sợi dây không trượt, nên ròng rọc quay một góc $\delta\phi = \delta y/r$ khi vật 1 đi lên $\delta y$, và $\ddot\phi = \ddot y/r$. Các vật cho các số hạng của @sec:cns-dalembert, và ròng rọc thêm vào $-I\ddot\phi\,\delta\phi = -(I/r^2)\,\ddot y\,\delta y$. Tổng là $\bigl[(m_2 - m_1)g - (m_1 + m_2 + I/r^2)\,\ddot y\bigr]\delta y = 0$. (b) $I/r^2 = \qty{0.20}{kg}$, nên $\ddot y = (\qty{0.5}{kg})\,\const{g}/(\qty{2.7}{kg}) = \qty{1.82}{m/s^2}$. Ròng rọc cộng thêm vào khối lượng phải được làm cho chuyển động, nên gia tốc nhỏ hơn. (c) Tại chỗ sợi dây chạm ròng rọc, hai thứ chuyển động cùng nhau, như tại một chỗ tiếp xúc lăn. Ma sát ở đó tác dụng tại những điểm không trượt, nên công ảo của nó bằng không.
:::

::: answer exr:cns-lab-efficiency
(a) \qty{1.73}{J} và \qty{1.52}{J}. (b) 0,88 và $\eta = 0{,}95$. (c) Có, sai khác 2 phần trăm.
:::

::: solution exr:cns-lab-efficiency
(a) Tay kéo với lực $(\qty{0.44}{kg})\,\const{g} = \qty{4.32}{N}$ qua quãng đường \qty{0.40}{m}, tức \qty{1.73}{J}. Cái chai đi lên \qty{0.10}{m}, nên nó nhận được $(\qty{1.55}{kg})\,\const{g}\,(\qty{0.10}{m}) = \qty{1.52}{J}$. (b) Hiệu suất là $1{,}52/1{,}73 = 0{,}88$. @eq:cns-block-pull đòi hỏi $\eta + \eta^2 + \eta^3 + \eta^4 = 1{,}55/0{,}44 = 3{,}52$, điều này đúng với $\eta = 0{,}95$. (c) Trung bình là \qty{0.395}{kg}, so với $m/n = \qty{0.3875}{kg}$. Ma sát chỉ triệt tiêu trong trung bình đến bậc nhất. Với nhiều ma sát hơn, sai số của trung bình tăng lên, nhưng ở đây nó chỉ là 2 phần trăm, gần bằng độ phân giải của cân.
:::

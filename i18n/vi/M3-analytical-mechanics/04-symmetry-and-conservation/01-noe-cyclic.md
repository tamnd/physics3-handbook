---
title: Tọa độ cyclic
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/01-noe-cyclic.md
source_hash: "7f964d92"
translator: agent:m1ch12
reviewed_by: ""
---

Chương 2 đã gặp hai hệ có một tọa độ vắng mặt trong hàm Lagrange. Khối gỗ dưới con lắc trượt dọc theo một thanh ray, và $x$ của nó vắng mặt (@ex:lag-sliding-support). Một hạt chuyển động dưới một lực xuyên tâm, và góc $\phi$ của nó vắng mặt (@ex:lag-polar). Mỗi lần như vậy, phương trình Lagrange cho tọa độ vắng mặt nói rằng một đại lượng nào đó giữ không đổi. Mục này biến điều đó thành một quy tắc và dùng nó cho viên bi trong cái bát.

## Động lượng của một tọa độ

Với mỗi tọa độ suy rộng $q_j$ của một hàm Lagrange $\mathcal{L}(q, \dot q, t)$, định nghĩa **động lượng suy rộng**

$$ p_j = \frac{\partial\mathcal{L}}{\partial\dot q_j} . $$ {#eq:noe-momentum}

Với nó, phương trình Lagrange @eq:lag-euler-lagrange trở thành

$$ \frac{\mathrm{d}p_j}{\mathrm{d}t} = \frac{\partial\mathcal{L}}{\partial q_j} . $$ {#eq:noe-lagrange-p}

Phương trình này trông giống định luật hai Newton, với $\partial\mathcal{L}/\partial q_j$ ở chỗ của lực. Với một hạt trong tọa độ Descartes, nó chính là định luật đó: $\mathcal{L} = \tfrac12 m\dot x^2 - U(x)$ cho $p_x = m\dot x$ và $\dot p_x = -U'(x)$.

Trong các tọa độ khác, động lượng suy rộng thường không phải là một khối lượng nhân một tốc độ. Trong tọa độ cực $p_\phi = mr^2\dot\phi$, là mômen động lượng đối với gốc, đo bằng jun giây. Với con lắc trên khối gỗ trượt, $p_x = (M + m)\dot x + ml\cos\theta\,\dot\theta$, là động lượng của hai vật dọc theo thanh ray. Loại đại lượng đi theo loại tọa độ: một độ dài cho một động lượng, và một góc cho một mômen động lượng.

## Tọa độ cyclic

Một tọa độ không có mặt trong $\mathcal{L}$ là một **tọa độ cyclic**. Tốc độ biến thiên $\dot q_j$ của nó có thể có mặt, nhưng bản thân $q_j$ thì không. Khi đó $\partial\mathcal{L}/\partial q_j = 0$, và @eq:noe-lagrange-p cho ngay

$$ p_j = \frac{\partial\mathcal{L}}{\partial\dot q_j} = \text{hằng số} . $$ {#eq:noe-cyclic}

Cái tên đến từ những góc như $\phi$, vốn chạy vòng theo chu kì, nhưng tọa độ nào cũng có thể là cyclic. Quy tắc không đòi lực nào và không đòi giản đồ lực nào. Viết $\mathcal{L}$, tìm một tọa độ vắng mặt, và đọc ra một hằng số của chuyển động.

## Viên bi trong cái bát

Mô hình hóa viên bi của @fig:noe-opening bằng một quả cầu nhỏ trượt không ma sát trong một cái bát tròn bán kính $R$. Viên bi thật thì lăn, và sự quay của nó lấy đi một phần năng lượng, nhưng ý tưởng vẫn như vậy. Vị trí của nó được xác định bởi góc $\theta$ tính từ điểm thấp nhất và góc $\phi$ quanh trục thẳng đứng. Nó cách trục một khoảng $\rho = R\sin\theta$ và ở độ cao $R(1 - \cos\theta)$ trên đáy. Vận tốc của nó có phần $R\dot\theta$ dọc xuống bát và phần $\rho\dot\phi$ chạy vòng, vuông góc nhau. Vậy

$$ \mathcal{L} = \tfrac12 mR^2\bigl(\dot\theta^2 + \sin^2\theta\,\dot\phi^2\bigr) + mgR\cos\theta . $$ {#eq:noe-bowl-lagrangian}

Góc $\phi$ vắng mặt, nên nó là cyclic, và

$$ p_\phi = mR^2\sin^2\theta\,\dot\phi = m\rho v_\phi = \text{hằng số} , $$ {#eq:noe-bowl-p}

với $v_\phi = \rho\dot\phi$ là tốc độ chạy vòng quanh bát. Đây là mômen động lượng đối với trục. Khi $\rho$ nhỏ đi, $v_\phi = p_\phi/(m\rho)$ tăng lên.

::: example ex:noe-bowl (Một viên bi ở hai độ cao)
*Bài toán.* Một viên bi \qty{5.0}{g} chuyển động trong một cái bát bán kính $R = \qty{0.15}{m}$. Nó bắt đầu ở nửa chiều cao, cách đáy \qty{0.075}{m}, chạy vòng theo phương ngang với tốc độ \qty{0.60}{m/s}. Tìm tốc độ chạy vòng và tốc độ toàn phần của nó khi nó cách đáy \qty{0.030}{m}.

*Lời giải.* Ở nửa chiều cao $\cos\theta = 1/2$, nên $\rho = R\sin 60^\circ = \qty{0.130}{m}$ và $p_\phi = m\rho v = \qty{3.9e-4}{J.s}$. Ở độ cao \qty{0.030}{m} trên đáy $\cos\theta = 0{,}8$, nên $\rho = 0{,}6R = \qty{0.090}{m}$. Khi đó $v_\phi = (\qty{0.130}{m})(\qty{0.60}{m/s})/\qty{0.090}{m} = \qty{0.87}{m/s}$. Bát không sinh công, nên năng lượng cho tốc độ toàn phần: $v^2 = v_0^2 + 2g\,(\qty{0.045}{m})$, và $v = \qty{1.12}{m/s}$. Phần còn lại, \qty{0.70}{m/s}, hướng dọc xuống bát.

*Kiểm tra.* Tốc độ chạy vòng, \qty{0.87}{m/s}, nhỏ hơn tốc độ toàn phần, \qty{1.12}{m/s}, nên viên bi quả thật tới được độ cao này. Một độ cao mà ở đó $v_\phi$ tính ra lớn hơn $v$ thì không thể tới được.
:::

::: figure fig:noe-bowl {fig=m3-04-bowl width=1}
Viên bi của @ex:noe-bowl, tính bằng máy trong \qty{1.7}{s}. (a) Khoảng cách $\rho$ từ nó tới trục, giữa \qty{0.062}{m} và \qty{0.130}{m}. (b) Tốc độ góc $\dot\phi$ mà nó chạy vòng, dao động giữa \qty{4.6}{rad/s} và \qty{20}{rad/s}. (c) $p_\phi/m = \rho^2\dot\phi$, giữ nằm ngang ở \qty{0.078}{m^2/s}.
:::

Điều này trả lời câu hỏi của @fig:noe-predict. Ở thấp hơn, viên bi chạy vòng nhanh hơn: cùng một $m\rho v_\phi$ cần $v_\phi$ lớn hơn ở $\rho$ nhỏ hơn. Trong @fig:noe-bowl tốc độ góc chạy vòng thay đổi gấp bốn lần, trong khi $p_\phi$ không đổi chút nào. Một tọa độ cyclic giữ động lượng của nó, không giữ tốc độ biến thiên của nó.

## Còn lại một tọa độ

Khi đã biết $p_\phi$, có thể tìm riêng chuyển động theo $\theta$. Phương trình Lagrange cho $\theta$ là $mR^2\ddot\theta = mR^2\sin\theta\cos\theta\,\dot\phi^2 - mgR\sin\theta$. Thay $\dot\phi = p_\phi/(mR^2\sin^2\theta)$ vào. Nó trở thành $mR^2\ddot\theta = -\mathrm{d}U_\mathrm{eff}/\mathrm{d}\theta$, với

$$ U_\mathrm{eff}(\theta) = \frac{p_\phi^2}{2mR^2\sin^2\theta} - mgR\cos\theta . $$ {#eq:noe-bowl-ueff}

Số hạng đầu là động năng của chuyển động chạy vòng quanh bát, viết theo hằng số $p_\phi$. Nó tăng không giới hạn khi tới gần trục, nên viên bi không bao giờ tới đáy, với mọi $p_\phi$ khác không. Hãy thay $\dot\phi$ vào phương trình, không thay vào $\mathcal{L}$. Nếu thay vào $\mathcal{L}$, số hạng đầu sẽ mang dấu sai, như @exr:noe-wrong-sign cho thấy.

Bát không sinh công, nên $\tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta)$ là năng lượng, và nó giữ cố định. Viên bi chuyển động giữa hai góc mà ở đó $U_\mathrm{eff}$ bằng năng lượng, như trong các giản đồ năng lượng của M1 (@fig:noe-bowl-ueff). Với viên bi của @ex:noe-bowl hai góc đó là $60^\circ$, nơi nó xuất phát, và $24{,}5^\circ$, cách đáy \qty{0.0135}{m}. Ở đó nó chạy vòng theo phương ngang với tốc độ \qty{1.25}{m/s}. Nó đung đưa từ trên xuống đáy rồi trở lại trong \qty{0.42}{s}, trong khi đi được $215^\circ$ quanh trục, nên đường đi của nó không khép kín.

::: figure fig:noe-bowl-ueff {fig=m3-04-bowl-ueff interactive=noe-bowl width=0.75}
Thế năng hiệu dụng @eq:noe-bowl-ueff của viên bi của @ex:noe-bowl, trên một đơn vị khối lượng, theo $\theta$. Đường nằm ngang là năng lượng của nó. Viên bi chuyển động giữa $24{,}5^\circ$ và $60^\circ$, nơi đường này cắt đường cong. Chấm đánh dấu đáy của đường cong, tại $38^\circ$, nơi một viên bi có $p_\phi$ này có thể chạy vòng ở một độ cao cố định.
:::

Trong phiên bản chuyển động của @fig:noe-bowl-ueff, bạn đặt tốc độ ban đầu của viên bi. Dưới khoảng \qty{1.49}{m/s} viên bi chìm xuống từ chỗ xuất phát, còn trên mức đó nó leo lên. Hình cho biết góc mà viên bi quay lại và tốc độ của nó ở đó.

## Một tọa độ có thể che giấu một đối xứng

Một tọa độ có cyclic hay không phụ thuộc vào cách chọn tọa độ. Một đĩa trượt tự do chuyển động thẳng đều. Trong tọa độ Descartes $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2)$, và cả $x$ lẫn $y$ đều cyclic: $p_x$ và $p_y$ không đổi. Trong tọa độ cực chỉ có $\phi$ là cyclic, và $p_\phi = mr^2\dot\phi$ không đổi. Tọa độ $r$ có mặt trong $\mathcal{L}$, nên $p_r = m\dot r$ thay đổi, dù không có lực nào tác dụng (@fig:noe-polar).

::: figure fig:noe-polar {fig=m3-04-polar width=1}
Một đĩa trượt tự do chạy với tốc độ \qty{2.0}{m/s} trên một đường thẳng cách gốc \qty{0.50}{m}. (a) Các vị trí của nó sau những khoảng thời gian bằng nhau, và các tam giác do đường nối từ gốc quét qua, tất cả có cùng diện tích. (b) Theo thời gian: khoảng cách $r$, tốc độ góc $\dot\phi$ và $r^2\dot\phi$, giữ ở \qty{1.0}{m^2/s}.
:::

Vậy một tọa độ vắng mặt cho thấy một đối xứng, nhưng một đối xứng không nhất thiết hiện ra như một tọa độ vắng mặt. Động lượng của đĩa trượt được giữ trong mọi hệ tọa độ. Trong tọa độ cực nó bị giấu giữa $r$, $\phi$ và các tốc độ biến thiên của chúng. Các mục sau tìm các đại lượng bảo toàn từ chính đối xứng, bất kể tọa độ nào.

::: check chk:noe-cyclic
1. Tìm động lượng suy rộng của góc $\theta$ của một con lắc, $\mathcal{L} = \tfrac12 ml^2\dot\theta^2 + mgl\cos\theta$. Góc $\theta$ có cyclic không?
2. Một viên bi \qty{5.0}{g} chạy vòng trong bát, cách trục \qty{0.10}{m}, với tốc độ \qty{0.80}{m/s}. Tìm $p_\phi$, và tốc độ chạy vòng của nó khi nó cách trục \qty{0.050}{m}.
3. Vì sao một viên bi có $p_\phi \neq 0$ không bao giờ đi qua đáy bát?
4. Trong @fig:noe-polar, $\dot\phi$ của đĩa trượt lớn nhất khi nó gần gốc nhất. Tìm giá trị lớn nhất đó.
:::

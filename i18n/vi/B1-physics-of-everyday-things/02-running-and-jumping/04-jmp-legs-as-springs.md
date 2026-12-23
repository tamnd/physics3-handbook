---
title: Chân như lò xo
source: content/B1-physics-of-everyday-things/02-running-and-jumping/04-jmp-legs-as-springs.md
source_hash: "e84e11ea"
translator: agent
reviewed_by: ""
---

Hãy nhìn một người chạy từ bên cạnh. Trong nửa đầu của mỗi pha tiếp xúc, hông hạ xuống và đầu gối gập lại; trong nửa sau, hông nâng lên và chân duỗi thẳng. Một quả bóng nảy cũng làm như vậy, và một vật nặng gắn trên một lò xo cũng vậy. Trong mục này chúng ta mô hình hoá chân như một lò xo. Mô hình giải thích dạng của các đường cong lực của @sec:jmp-running, và nó cho phép chúng ta đo độ cứng của một cái chân chỉ với hai khoảng thời gian, mà một chiếc điện thoại có thể ghi lại.

## Mô hình lò xo khối lượng

::: model mod:jmp-spring-mass (Một cơ thể trên một chân lò xo)
Một người chạy hoặc một người nhảy lò cò có khối lượng $m$ là một chất điểm ở khối tâm, trên một chân là một lò xo tuyến tính không khối lượng có chiều dài tự nhiên $L_0$ và độ cứng $k$. Mô hình giả thiết rằng:

- chân chỉ đẩy dọc theo chiều dài của nó, từ bàn chân về phía khối lượng, với lực $k(L_0 - L)$ khi chiều dài $L$ của nó nhỏ hơn $L_0$;
- bàn chân không trượt, nên nó ở yên tại một điểm trong pha tiếp xúc;
- chân chạm đất ở chiều dài tự nhiên của nó, ở góc $\theta_0$ so với phương thẳng đứng, và nó rời đất khi nó trở lại chiều dài tự nhiên;
- không có năng lượng nào bị mất trong pha tiếp xúc, và các cơ không thực hiện công tổng nào;
- trong pha bay, chân không tạo ra lực nào, và khối lượng chuyển động như trong @mod:projectile.
:::

Đây là **mô hình lò xo khối lượng** của Blickhan [@blickhan1989] và của McMahon và Cheng [@mcmahon1990]. Một cái chân thật được tạo thành từ xương, cơ và gân, và trong mỗi pha tiếp xúc nó mất một phần năng lượng mà các cơ phải bù lại. Mô hình chỉ đòi hỏi chân tạo ra các lực của một lò xo. Blickhan đã chỉ ra rằng độ cứng và chiều dài tự nhiên của chân, cùng với vận tốc lúc chạm đất, xác định toàn bộ chuyển động của mô hình [@blickhan1989].

@fig:jmp-spring-run cho thấy một pha tiếp xúc của một người chạy trong mô hình. Chân chạm đất ở phía sau đường thẳng đứng đi qua bàn chân, bị nén lại khi cơ thể di chuyển qua bàn chân, ngắn nhất khi cơ thể ở ngay phía trên bàn chân, và lại giãn ra. Cơ thể chuyển động trên một đường cong thoải, hạ xuống thấp hơn độ cao của nó lúc chạm đất.

::: figure fig:jmp-spring-run {fig=b1-02-spring-run width=0.8 interactive=jmp-spring-run}
Một pha tiếp xúc của một người chạy trong mô hình lò xo khối lượng, tính toán, không đo: một cơ thể $\qty{70}{kg}$ trên một chân có $k = \qty{10}{kN/m}$ và $L_0 = \qty{0.90}{m}$, ở $\qty{5}{m/s}$. Chân được vẽ đúng chiều dài thật của nó lúc chạm đất, ở một phần tư, một nửa và ba phần tư của pha tiếp xúc, và lúc rời đất. Đường cong là quỹ đạo của khối tâm, với một nửa pha bay trước và sau pha tiếp xúc; đường nét đứt là độ cao của nó lúc chạm đất. Chân chạm đất ở $\theta_0 = \qty{30.9}{°}$, và pha tiếp xúc kéo dài $\qty{0.191}{s}$. Trong hình động, các thanh trượt đặt độ cứng của chân và tốc độ tiến. Góc chạm đất, thời gian tiếp xúc và độ cứng thẳng đứng thay đổi theo, và một khung bên cạnh cho lực của chân theo thời gian.
:::

## Nhảy lò cò tại chỗ

Mô hình dễ nhất với một người nhảy lò cò tại chỗ. Chân giữ thẳng đứng, và cơ thể chỉ chuyển động lên và xuống. Khi đó mô hình là vật nặng gắn trên lò xo của M1, có thêm trọng lực và với lò xo chỉ tiếp xúc trong một phần thời gian.

::: derivation der:jmp-contact-time (Thời gian tiếp xúc chính xác của một lần nhảy lò cò)
Gọi $s$ là độ co ngắn của chân, $L_0 - L$, nên $s = 0$ lúc chạm đất. Khối lượng chạm đất với tốc độ hướng xuống $v_\mathrm{l}$. Lấy chiều xuống là chiều dương. Trong pha tiếp xúc, định luật thứ hai của Newton là
$$ m \frac{\mathrm{d}^2 s}{\mathrm{d}t^2} = mg - ks . $$
Lò xo cân bằng ở $s_\mathrm{e} = mg/k$, độ lún của chân dưới trọng lượng. Quanh điểm này khối lượng dao động với tần số góc $\omega = \sqrt{k/m}$ của @eq:oscillator-omega, nên
$$ s = s_\mathrm{e} + A \sin(\omega t - \varphi) . $$
Tại $t = 0$, $s = 0$ và $\mathrm{d}s/\mathrm{d}t = v_\mathrm{l}$. Vì vậy $A \sin\varphi = s_\mathrm{e}$ và $A\omega\cos\varphi = v_\mathrm{l}$, từ đó
$$ A = \sqrt{s_\mathrm{e}^2 + (v_\mathrm{l}/\omega)^2} . $$
Lực $ks$ lớn nhất ở điểm thấp nhất, $F_\mathrm{max} = k(s_\mathrm{e} + A) = mg + kA$. Chân rời đất khi $s$ lại bằng không. Hàm sin trở lại $-s_\mathrm{e}/A$ khi $\omega t - \varphi = \pi + \varphi$, nên thời gian tiếp xúc là $t_\mathrm{c} = (\pi + 2\varphi)/\omega$. Với $\sin\varphi = s_\mathrm{e}/A = mg/(kA) = mg/(F_\mathrm{max} - mg)$,
$$ t_\mathrm{c} = \left( \pi + 2 \arcsin \frac{mg}{F_\mathrm{max} - mg} \right) \sqrt{\frac{m}{k}} . $$ {#eq:jmp-contact-exact}
:::

Pha tiếp xúc kéo dài hơn một nửa chu kì của lò xo, vì trọng lực dời tâm dao động xuống dưới điểm chạm đất. Khối lượng ở dưới điểm đó trong hơn một nửa mỗi chu kì, và chân ở trên mặt đất trong toàn bộ thời gian đó. Khi lực đỉnh lớn so với trọng lượng, arcsin nhỏ, và
$$ t_\mathrm{c} \approx \pi \sqrt{\frac{m}{k}} , $$ {#eq:jmp-half-period}
nửa chu kì của lò xo. Điều kiện này quan trọng. Ở $F_\mathrm{max} = 3\,mg$, arcsin là $\arcsin(1/2) = \pi/6$, và thời gian tiếp xúc chính xác bằng $4/3 = 1{,}33$ lần nửa chu kì. Ở $5\,mg$ hệ số là 1,16, và ở $10\,mg$ nó là 1,07. Với các lực của một lần nhảy lò cò hoặc một bước chạy, từ 2 tới 5 lần trọng lượng, nửa chu kì ngắn hơn thực tế từ 15 tới 30 phần trăm. Blickhan cũng đã nêu điểm này: thời gian tiếp xúc không được xác định bởi tần số riêng của lò xo, mà còn phụ thuộc vào vận tốc chạm đất [@blickhan1989].

::: example ex:jmp-contact-time (Thời gian tiếp xúc của một lần nhảy lò cò)
Một người có khối lượng $m = \qty{70}{kg}$ nhảy lò cò trên một chân có độ cứng $k = \qty{20}{kN/m}$ và chạm đất với $v_\mathrm{l} = \qty{1.5}{m/s}$. Tìm nửa chu kì, lực đỉnh và thời gian tiếp xúc chính xác.

Tần số góc là $\omega = \sqrt{\qty{20000}{N/m}/\qty{70}{kg}} = \qty{16.90}{rad/s}$, nên nửa chu kì là $\pi/\omega = \qty{0.186}{s}$. Độ lún là $s_\mathrm{e} = mg/k = \qty{0.03434}{m}$, và $v_\mathrm{l}/\omega = \qty{0.08874}{m}$, nên
$$ A = \sqrt{(\qty{0.03434}{m})^2 + (\qty{0.08874}{m})^2} = \qty{0.0952}{m} . $$
Lực đỉnh là $k(s_\mathrm{e} + A) = \qty{20000}{N/m} \times \qty{0.1295}{m} = \qty{2590}{N}$, tức là $3{,}77\,mg$. Theo @eq:jmp-contact-exact,
$$ t_\mathrm{c} = \left( \pi + 2 \arcsin \frac{1}{2.77} \right) \times \qty{0.0592}{s} = \qty{0.230}{s} , $$
bằng 1,24 lần nửa chu kì. Lần nhảy rời đất với $\qty{1.5}{m/s}$, nên nó bay trong $2v_\mathrm{l}/\const{g} = \qty{0.306}{s}$.
:::

@fig:jmp-model-vs-force vẽ lực của lần nhảy này. Nó là một đoạn của một đường hình sin, nhưng không phải một nửa hình sin bắt đầu và kết thúc ở không: nó là trọng lượng cộng với một hình sin có biên độ $kA$, bị cắt ở chỗ lực bằng không. Bên cạnh nó là một nửa hình sin có cùng thời gian tiếp xúc và cùng xung lượng. Hai đường cong khác nhau dưới 3 phần trăm ở đỉnh.

::: figure fig:jmp-model-vs-force {fig=b1-02-model-vs-force width=0.9}
Lực của mặt đất trên trọng lượng trong lần nhảy lò cò của @ex:jmp-contact-time, một mô hình. Đường liền là lò xo chính xác có trọng lực. Đường nét đứt là một nửa hình sin có cùng thời gian tiếp xúc, $\qty{0.230}{s}$, và cùng xung lượng. Các đỉnh của chúng là $3{,}77\,W$ và $3{,}66\,W$. Đường chấm đánh dấu nửa chu kì của lò xo, $\qty{0.186}{s}$, ngắn hơn pha tiếp xúc. Đường nằm ngang nét đứt là trọng lượng.
:::

## Độ cứng từ hai khoảng thời gian

Một bàn đo lực đo lực. Phần lớn mọi người không có bàn đo lực, nhưng một chiếc điện thoại hoặc một đoạn video có thể đo thời gian tiếp xúc và thời gian bay. Morin và các cộng sự đã chỉ ra cách tìm lực đỉnh và độ cứng từ hai khoảng thời gian này [@morin2005]. Họ mô hình hoá lực trong pha tiếp xúc như một nửa hình sin,
$$ F_\mathrm{N}(t) = F_\mathrm{max} \sin \frac{\pi t}{t_\mathrm{c}} , \qquad 0 \le t \le t_\mathrm{c} , $$
và dùng sự cân bằng của một bước của @sec:jmp-running.

::: derivation der:jmp-sine-force (Lực đỉnh và độ hạ từ hai khoảng thời gian)
Xung lượng của nửa hình sin trong pha tiếp xúc là $F_\mathrm{max} \int_0^{t_\mathrm{c}} \sin(\pi t/t_\mathrm{c})\,\mathrm{d}t = 2F_\mathrm{max} t_\mathrm{c}/\pi$. Trong một cuộc chạy đều hoặc một chuỗi nhảy lò cò đều, nó bằng $mg(t_\mathrm{c} + t_\mathrm{a})$, như trong @der:jmp-step-force. Vì vậy
$$ F_\mathrm{max} = \frac{\pi}{2}\, mg \left( 1 + \frac{t_\mathrm{a}}{t_\mathrm{c}} \right) . $$ {#eq:jmp-fmax}
Để tìm độ hạ, xét gia tốc thẳng đứng $F_\mathrm{N}/m - g$ trong pha tiếp xúc. Lực đối xứng qua điểm giữa của pha tiếp xúc, và cơ thể chạm đất và rời đất với cùng một tốc độ. Vì vậy vận tốc thẳng đứng bằng không tại $t = t_\mathrm{c}/2$, nơi khối tâm thấp nhất. Lấy tích phân từ đó:
$$ v_y(t) = -\frac{F_\mathrm{max} t_\mathrm{c}}{\pi m} \cos\frac{\pi t}{t_\mathrm{c}} - g \left( t - \frac{t_\mathrm{c}}{2} \right) . $$
Lấy tích phân một lần nữa từ $t_\mathrm{c}/2$ tới $t_\mathrm{c}$ để tìm độ nâng của khối tâm từ điểm thấp nhất của nó tới lúc rời đất. Số hạng cosin cho $F_\mathrm{max} t_\mathrm{c}^2/(\pi^2 m)$, và trọng lực cho $-g (t_\mathrm{c}/2)^2/2$. Lúc rời đất, khối tâm ở độ cao của lúc chạm đất, nên độ nâng này cũng là độ hạ $\Delta y$:
$$ \Delta y = \frac{F_\mathrm{max}\, t_\mathrm{c}^2}{m \pi^2} - \frac{\const{g}\, t_\mathrm{c}^2}{8} . $$ {#eq:jmp-drop}
:::

Độ cứng thẳng đứng là lực đỉnh chia cho độ hạ, $k_\mathrm{vert} = F_\mathrm{max}/\Delta y$. Trong một lần nhảy lò cò thẳng đứng, chân giữ thẳng đứng, độ co ngắn của nó là độ hạ, và $k_\mathrm{vert}$ là hằng số lò xo của chân. Phương pháp cần một chuyển động đều với một pha tiếp xúc đối xứng, và một lực gần với một nửa hình sin. @fig:jmp-model-vs-force cho thấy điều kiện thứ hai đúng tới vài phần trăm với một chân lò xo. Trong các cuộc chạy từ $\qty{3.33}{m/s}$ tới tốc độ cao nhất, các giá trị của phương pháp thấp hơn các giá trị của một bàn đo lực từ 0,67 tới 6,93 phần trăm [@morin2005].

::: example ex:jmp-hop-stiffness (Độ cứng của một người nhảy lò cò)
Một người có khối lượng $m = \qty{70}{kg}$ nhảy lò cò tại chỗ. Một đoạn video cho thời gian tiếp xúc $\qty{0.20}{s}$ và thời gian bay $\qty{0.40}{s}$. Tìm lực đỉnh, độ hạ và độ cứng của chân.

Theo @eq:jmp-fmax, $F_\mathrm{max} = (\pi/2) \times (1 + 2) \times mg = 4{,}712\,mg$. Theo @eq:jmp-drop,
$$ \Delta y = \frac{4.712\,\const{g} \times (\qty{0.20}{s})^2}{\pi^2} - \frac{\const{g} \times (\qty{0.20}{s})^2}{8} = \qty{0.18734}{m} - \qty{0.04905}{m} = \qty{0.13829}{m} . $$
Khi đó $k_\mathrm{vert}/m = 4{,}712\,\const{g}/\qty{0.13829}{m} = \qty{334}{s^{-2}}$, và với $\qty{70}{kg}$, $k_\mathrm{vert} = \qty{23.4}{kN/m}$.

Để kiểm tra, một lò xo có độ cứng này có nửa chu kì $\pi/\sqrt{\qty{334}{s^{-2}}} = \qty{0.172}{s}$. Với lực đỉnh $4{,}712\,mg$, @eq:jmp-contact-exact cho $\qty{0.202}{s}$, sai khác dưới 1 phần trăm so với giá trị đo được $\qty{0.20}{s}$.
:::

## Khi chạy: chân quét một góc

Khi chạy, chân không giữ thẳng đứng. Nó chạm đất ở góc $\theta_0$ phía sau bàn chân và rời đất ở góc $\theta_0$ phía trước, như trong @fig:jmp-spring-run. Hông ở đầu trên của chân đi về phía trước một độ dài tiếp xúc $L_\mathrm{c} = v t_\mathrm{c}$ trong khi bàn chân đứng yên. Khi hông ở trên bàn chân, chân sẽ ngắn hơn $L_0$ ngay cả khi hông không hạ xuống: ngắn hơn một đoạn $L_0 - \sqrt{L_0^2 - (L_\mathrm{c}/2)^2}$. Hông cũng đã hạ xuống một đoạn $\Delta y$. Vì vậy chân co ngắn một đoạn
$$ \Delta L = L_0 - \sqrt{L_0^2 - \left(\frac{v t_\mathrm{c}}{2}\right)^2} + \Delta y . $$ {#eq:jmp-leg-shortening}
Điều này đúng với một pha tiếp xúc đối xứng, với bàn chân cố định và chân ở chiều dài tự nhiên của nó lúc chạm đất. **Độ cứng của chân** là lực đỉnh chia cho độ co ngắn của chân,
$$ k_\mathrm{leg} = \frac{F_\mathrm{max}}{\Delta L} . $$ {#eq:jmp-leg-stiffness}
Nó là $k$ của @mod:jmp-spring-mass. Vì chân quét một góc, $\Delta L$ lớn hơn $\Delta y$, và $k_\mathrm{leg}$ nhỏ hơn $k_\mathrm{vert}$. Vì vậy độ cứng thẳng đứng không phải là một tính chất của chân: nó còn phụ thuộc vào góc mà chân quét.

::: example ex:jmp-run-stiffness (Hai độ cứng của một người chạy)
Một người chạy có khối lượng $m = \qty{70}{kg}$ có chân dài $L_0 = \qty{0.90}{m}$ chạy với $\qty{5.0}{m/s}$. Một đoạn video cho thời gian tiếp xúc $\qty{0.20}{s}$ và thời gian trên không $\qty{0.12}{s}$. Tìm $k_\mathrm{vert}$ và $k_\mathrm{leg}$.

Theo @eq:jmp-fmax, $F_\mathrm{max} = (\pi/2) \times (1 + 0{,}60) \times mg = 2{,}513\,mg = \qty{1726}{N}$. Theo @eq:jmp-drop,
$$ \Delta y = \frac{\qty{1726}{N} \times (\qty{0.20}{s})^2}{\qty{70}{kg} \times \pi^2} - \frac{\const{g} \times (\qty{0.20}{s})^2}{8} = \qty{0.09993}{m} - \qty{0.04905}{m} = \qty{0.05088}{m} , $$
nên $k_\mathrm{vert} = \qty{1726}{N}/\qty{0.05088}{m} = \qty{33.9}{kN/m}$. Một nửa độ dài tiếp xúc là $\qty{5.0}{m/s} \times \qty{0.10}{s} = \qty{0.50}{m}$. Theo @eq:jmp-leg-shortening,
$$ \Delta L = \qty{0.90}{m} - \sqrt{(\qty{0.90}{m})^2 - (\qty{0.50}{m})^2} + \qty{0.05088}{m} = \qty{0.15167}{m} + \qty{0.05088}{m} = \qty{0.20255}{m} , $$
nên $k_\mathrm{leg} = \qty{1726}{N}/\qty{0.20255}{m} = \qty{8.52}{kN/m}$. Độ cứng thẳng đứng bằng bốn lần độ cứng của chân. Phần lớn độ co ngắn của chân đến từ góc quét của nó, không phải từ độ hạ của hông.
:::

@fig:jmp-stiffness-speed cho thấy hai độ cứng của người chạy mô hình của @fig:jmp-spring-run ở các tốc độ từ 2 tới $\qty{7}{m/s}$. Chân là cùng một lò xo ở mọi tốc độ, $k = \qty{10}{kN/m}$, nên $k_\mathrm{leg}$ giữ ở $\qty{10}{kN/m}$. Độ cứng thẳng đứng tăng từ $\qty{15.6}{kN/m}$ lên $\qty{57.4}{kN/m}$. Ở tốc độ cao hơn, cơ thể đi xa hơn trong pha tiếp xúc, chân quét một góc lớn hơn, và hông hạ xuống ít hơn với cùng một lò xo. Thời gian tiếp xúc giảm từ $\qty{0.330}{s}$ xuống $\qty{0.149}{s}$.

::: figure fig:jmp-stiffness-speed {fig=b1-02-stiffness-speed width=0.9}
Độ cứng thẳng đứng $k_\mathrm{vert}$ và độ cứng của chân $k_\mathrm{leg}$ (trên) và thời gian tiếp xúc (dưới) của người chạy lò xo khối lượng của @fig:jmp-spring-run theo tốc độ về phía trước lúc chạm đất; một mô hình, không phải một phép đo. Chân là một lò xo $\qty{10}{kN/m}$, và người chạy chạm đất với cùng một tốc độ hướng xuống, $\qty{0.535}{m/s}$, ở mọi tốc độ về phía trước. Độ cứng thẳng đứng tăng theo tốc độ vì chân quét một góc lớn hơn.
:::

McMahon và Cheng đã viết mô hình bằng các số không có đơn vị, để nó đúng với các con vật thuộc mọi kích thước [@mcmahon1990]. Hai trong các số đó là độ cứng của chân $K_\mathrm{leg} = kL_0/(mg)$ và tốc độ chạm đất $V = v_\mathrm{l}/\sqrt{\const{g} L_0}$. Với một cặp giá trị cố định, $K_\mathrm{leg} = 15$ và $V = 0{,}18$, mô hình của họ phù hợp với các phép đo trên những người chạy, và độ cứng thẳng đứng của nó tăng theo tốc độ về phía trước, như trong @fig:jmp-stiffness-speed [@mcmahon1990]. Người chạy của chúng ta có $V = 0{,}18$ và $K_\mathrm{leg} = 13{,}1$, gần với cặp giá trị của họ.

Hai khoảng thời gian của một đoạn video cho độ cứng của người chạy mô hình khá tốt. Với cuộc chạy của @fig:jmp-spring-run, các thời gian tính được là $t_\mathrm{c} = \qty{0.191}{s}$ và $t_\mathrm{a} = \qty{0.109}{s}$. Từ đó @eq:jmp-fmax cho $2{,}47\,mg$, so với đỉnh thật $2{,}52\,mg$. Độ cứng thẳng đứng ra $\qty{37.8}{kN/m}$, so với $\qty{38.1}{kN/m}$, và độ cứng của chân ra $\qty{9.3}{kN/m}$, so với $\qty{10.0}{kN/m}$. Độ cứng của chân thấp hơn 7 phần trăm. Phương pháp lấy độ dài tiếp xúc là $v t_\mathrm{c}$, nhưng cơ thể chậm lại một chút trong nửa đầu của pha tiếp xúc.

::: check chk:jmp-springs
1. Một em bé $\qty{30}{kg}$ nhảy lò cò trên một chân $\qty{10}{kN/m}$. Nửa chu kì của lò xo là bao nhiêu? Thời gian tiếp xúc dài hơn hay ngắn hơn giá trị này?
2. Theo @eq:jmp-contact-exact, thời gian tiếp xúc là bao nhiêu khi $F_\mathrm{max} = 2\,mg$? Đây là chuyển động nào?
3. Một người nhảy lò cò giữ nguyên thời gian tiếp xúc nhưng tăng gấp đôi thời gian bay. Theo @eq:jmp-fmax, lực đỉnh có tăng gấp đôi không?
4. Hai người chạy ở cùng một tốc độ có cùng lực đỉnh, cùng thời gian tiếp xúc và cùng độ hạ của hông. Một người có chân dài hơn. Theo @eq:jmp-leg-shortening, người nào có độ cứng của chân lớn hơn?
:::

---
title: Động năng của vật rắn
source: content/M3-analytical-mechanics/07-rigid-bodies/04-rgd-kinetic-energy.md
source_hash: "96c013bc"
translator: agent:m1ch12
reviewed_by: ""
---

Chiếc điện thoại bị tung lên vừa chuyển động vừa quay. Với vật chuyển động trong mặt phẳng, M1 đã tách động năng thành hai phần (@eq:kinetic-energy-split). Một phần thuộc về khối tâm, phần kia thuộc về sự quay. Mục này tách như vậy cho mọi chuyển động trong không gian. Sau đó nó giữ mômen động lượng cố định. Với một mômen động lượng cho trước, vật có thể có bao nhiêu năng lượng? Câu trả lời giải quyết câu hỏi về cuốn sách. Nó cũng vẽ ra các đường mà mômen động lượng có thể đi bên trong một vật tự do.

## Chuyển động và quay

Lấy khối tâm làm điểm $C$ của @eq:rgd-velocity, và viết vị trí mỗi phần tử khối lượng là $\mathbf{r} = \mathbf{r}_\mathrm{cm} + \mathbf{s}$. Phần tử ấy chuyển động với vận tốc $\mathbf{v}_\mathrm{cm} + \boldsymbol\omega\times\mathbf{s}$. Bình phương lên rồi cộng trên toàn vật:

$$ K = \tfrac12Mv_\mathrm{cm}^2 + \mathbf{v}_\mathrm{cm}\cdot\Bigl(\boldsymbol\omega\times\sum m\,\mathbf{s}\Bigr) + \tfrac12\sum m\,\lvert\boldsymbol\omega\times\mathbf{s}\rvert^2 . $$

Số hạng giữa bằng không, vì $\sum m\,\mathbf{s} = \mathbf{0}$ quanh khối tâm. Số hạng cuối là năng lượng của sự quay quanh khối tâm, đã cho ở @eq:rgd-energy. Vậy

$$ K = \tfrac12Mv_\mathrm{cm}^2 + \tfrac12\,\boldsymbol\omega\cdot\mathsf{I}_\mathrm{cm}\boldsymbol\omega . $$ {#eq:rgd-split}

Cách tách này chỉ đúng quanh khối tâm. Quanh một điểm khác, số hạng giữa vẫn còn. Ngoại lệ duy nhất là một điểm $O$ của vật đứng yên, tức là một chốt quay. Khi đó $K = \tfrac12\boldsymbol\omega\cdot\mathsf{I}_O\boldsymbol\omega$ với tenxơ quanh $O$, và @eq:rgd-parallel biến biểu thức này thành @eq:rgd-split.

Với bánh xe của @ex:rgd-wheel, sự quay khi vào cua thêm rất ít. Coi bánh xe là một đĩa đồng chất \qty{15}{kg}. Sự quay \qty{50}{rad/s} quanh trục bánh cho \qty{844}{J}, còn sự quay \qty{0.30}{rad/s} quanh một đường kính chỉ cho \qty{0.015}{J}. Chuyển động của moay ơ thêm \qty{1688}{J}.

## Năng lượng với mômen động lượng cho trước

Trong hệ trục chính, $L_i = I_i\omega_i$. Thay $\omega_i = L_i/I_i$ vào @eq:rgd-principal:

$$ K = \frac{L_1^2}{2I_1} + \frac{L_2^2}{2I_2} + \frac{L_3^2}{2I_3} . $$ {#eq:rgd-energy-l}

Đây là $p^2/2m$ với mỗi trục một khối lượng. Cố định độ lớn $L$ của mômen động lượng. Khi đó năng lượng lớn nhất khi $\mathbf{L}$ nằm dọc trục có mômen nhỏ nhất, và nhỏ nhất khi dọc trục có mômen lớn nhất:

$$ \frac{L^2}{2I_3} \le K \le \frac{L^2}{2I_1} . $$

Đạo hàm của @eq:rgd-energy-l là $\partial K/\partial L_i = L_i/I_i = \omega_i$. Vậy vận tốc góc là gradien của năng lượng trong không gian của $\mathbf{L}$, giống như $v = \partial K/\partial p$ với một hạt.

::: example ex:rgd-book (Cuốn sách với cùng một mômen động lượng)
*Bài toán.* Cuốn sách của @fig:rgd-predict có $M = \qty{0.80}{kg}$, với các cạnh \qty{24}{cm} dọc gáy, \qty{17}{cm} ngang bìa và \qty{3.0}{cm} xuyên qua các trang. Nó được tung ba lần với $L = \qty{0.020}{kg m^2/s}$, mỗi lần quanh một trục. Tìm động năng và tốc độ quay của mỗi lần tung.

*Ước lượng.* Một khối hộp có mômen nhỏ nhất quanh cạnh dài nhất và mômen lớn nhất quanh trục xuyên qua cạnh mỏng nhất. Vậy lần quay quanh gáy có nhiều năng lượng nhất, còn lần quay xuyên qua các trang có ít nhất.

*Lời giải.* Theo @eq:tns-box, F4 đã tìm được $I_1 = \qty{1.99e-3}{kg m^2}$ dọc gáy, $I_2 = \qty{3.90e-3}{kg m^2}$ ngang bìa và $I_3 = \qty{5.77e-3}{kg m^2}$ xuyên qua các trang. Với $K = L^2/2I$ và $\omega = L/I$,
$$ K_1 = \qty{0.101}{J} ,\ \omega_1 = \qty{10.1}{rad/s} ; \qquad K_2 = \qty{0.051}{J} ,\ \omega_2 = \qty{5.1}{rad/s} ; \qquad K_3 = \qty{0.035}{J} ,\ \omega_3 = \qty{3.5}{rad/s} . $$
Lần quay quanh gáy có năng lượng gấp 2,9 lần lần quay xuyên qua các trang. Nó cũng nhanh gấp 2,9 lần.

*Kiểm tra.* Với $L$ cố định, cả $K = \tfrac12L\omega$ lẫn $\omega$ đều tăng theo $1/I$, nên các tỉ số của chúng phải bằng nhau, và đúng là vậy. Năng lượng lớn nhất trong ba năng lượng bằng năng lượng khi cuốn sách rơi \qty{1.3}{cm}. Đơn vị: $(\unit{kg m^2/s})^2/\unit{kg m^2} = \unit{J}$.
:::

Vậy cách quay có nhiều năng lượng nhất cũng là cách quay nhanh nhất, và đó là câu trả lời cho câu hỏi về cuốn sách. Câu hỏi ấy không phải vô ích. Một vật mất chút năng lượng khi bay, qua một trang giấy rung hay một bộ phận uốn cong, vẫn giữ nguyên mômen động lượng. Nó phải trượt dần về trục có mômen lớn nhất, nơi năng lượng ứng với $L$ ấy là nhỏ nhất.

## Hai mặt trong vật

Bây giờ cho vật bay tự do. Mômen động lượng $\mathbf{L}$ của nó giữ nguyên trong phòng. Năng lượng cũng giữ nguyên, vì không lực nào sinh công lên sự quay. Nhìn từ vật, $\mathbf{L}$ trông ra sao? Nó chuyển động, vì vật quay bên dưới nó. Hai quy tắc ràng buộc các thành phần của nó trong hệ trục gắn với vật. Độ dài của $\mathbf{L}$ như nhau trong mọi hệ trục, nên $L_1^2 + L_2^2 + L_3^2 = L^2$, một mặt cầu. Theo @eq:rgd-energy-l, $\mathbf{L}$ cũng nằm trên một elipxoit với các bán trục $\sqrt{2KI_1}$, $\sqrt{2KI_2}$ và $\sqrt{2KI_3}$. Vậy đầu mút của $\mathbf{L}$ chạy dọc một đường cong nơi mặt cầu và elipxoit cắt nhau (@fig:rgd-ellipsoid).

::: figure fig:rgd-ellipsoid {fig=m3-07-ellipsoid interactive=rgd-ellipsoid width=0.8}
Elipxoit năng lượng của cuốn sách trong không gian của $\mathbf{L}$. Trên đó là các đường cong mà đầu mút của $\mathbf{L}$ có thể chạy theo, mỗi đường ứng với một độ lớn của $L$. Gần trục có mômen nhỏ nhất (1) và gần trục có mômen lớn nhất (3), các đường cong là những vòng nhỏ. Qua trục giữa (2) có hai đường cong cắt nhau tại đó, nằm trong hai mặt phẳng lệch $59{,}9^\circ$ so với trục 1. Chúng tách các vòng quanh trục 1 khỏi các vòng quanh trục 3. Các phần nét đứt của hai đường cong cắt nhau nằm ở mặt sau của elipxoit.
:::

Giữ năng lượng cố định và cho $L$ tăng từ giá trị nhỏ nhất $\sqrt{2KI_1}$. Lúc đầu mặt cầu chỉ chạm elipxoit tại hai đầu của trục 1, và giao tuyến là hai vòng nhỏ quanh chúng. Tại giá trị lớn nhất $\sqrt{2KI_3}$, nó chỉ chạm tại hai đầu của trục 3. Ở giữa, khi $L^2 = 2KI_2$, mặt cầu đi qua hai đầu của trục 2. Lấy hai lần @eq:rgd-energy-l rồi trừ đi phương trình mặt cầu chia cho $I_2$:

$$ L_1^2\Bigl(\frac{1}{I_1} - \frac{1}{I_2}\Bigr) - L_3^2\Bigl(\frac{1}{I_2} - \frac{1}{I_3}\Bigr) = 2K - \frac{L^2}{I_2} . $$ {#eq:rgd-separatrix}

Khi vế phải bằng không, vế trái tách thành hai thừa số bậc nhất. Giao tuyến khi đó là hai mặt phẳng qua trục 2, cắt mặt cầu theo hai đường tròn lớn. Với cuốn sách, chúng lệch $\arctan 1{,}72 = 59{,}9^\circ$ so với trục 1.

Các đường này kể một câu chuyện trước cả khi có phương trình chuyển động nào. Một sự quay gần trục 1 hoặc trục 3 giữ $\mathbf{L}$ trên một vòng nhỏ, nên vật chỉ lắc nhẹ. Một sự quay gần trục 2 đặt $\mathbf{L}$ trên một đường gần các đường cong cắt nhau. Các đường cong ấy dẫn từ đầu này của trục 2 sang đầu kia, nên vật lật ngược. Đó là chiếc điện thoại của @fig:rgd-opening. Quay với \qty{10}{rad/s} chỉ quanh trục 2, nó có $L = \qty{3.113e-3}{kg m^2/s}$ và $2K = L^2/I_2 = \qty{0.0311}{J}$. Với $L$ này, các cận chạy từ $L^2/I_3 = \qty{0.0253}{J}$ đến $L^2/I_1 = \qty{0.131}{J}$, và lần tung nằm trên các đường cong cắt nhau. Nó rời trục 2 nhanh đến đâu thì cần đến các phương trình chuyển động của @sec:rgd-euler-equations, và @sec:rgd-intermediate-axis sẽ tính điều đó.

## Bức tranh của Poinsot

Cùng ý tưởng ấy cho một bức tranh về chuyển động trong phòng. Đặt năng lượng vào không gian của $\boldsymbol\omega$: mặt $\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega = 2K$ là **elipxoit quán tính** của F4 (@sec:tns-inertia), phóng theo tỉ lệ $\sqrt{2K}$. Nó gắn cố định với vật và quay cùng vật. Pháp tuyến của nó tại điểm $\boldsymbol\omega$ là gradien $2\mathsf{I}\boldsymbol\omega = 2\mathbf{L}$. Vậy mặt phẳng tiếp xúc với elipxoit tại $\boldsymbol\omega$ vuông góc với $\mathbf{L}$. Khoảng cách từ nó đến tâm là $\boldsymbol\omega\cdot\mathbf{L}/L = 2K/L$.

Với vật tự do, cả $\mathbf{L}$ lẫn $2K/L$ đều giữ nguyên. Vậy mặt phẳng tiếp xúc cố định trong phòng. Tiếp điểm là $\boldsymbol\omega$, nằm trên trục quay. Các điểm của vật trên trục ấy đứng yên. Vậy elipxoit quán tính lăn không trượt trên một mặt phẳng cố định, còn tâm của nó vẫn ở khối tâm. Đây là bức tranh của Poinsot về vật tự do. Mọi kiểu lắc của vật tự do, dù trông kì lạ đến đâu, đều là chính elipxoit này lăn trên chính mặt phẳng này.

::: check chk:rgd-kinetic-energy
1. Một quả cầu đặc khối lượng $M$, bán kính $R$ lăn không trượt với tốc độ $v$. Dùng @eq:rgd-split để tìm động năng của nó.
2. Một vật có $I_1 = 1$, $I_2 = 2$ và $I_3 = 3$, theo đơn vị \unit{kg m^2}, và $L = \qty{6}{kg m^2/s}$. Động năng của nó nằm giữa những cận nào?
3. Trong @ex:rgd-book, cuốn sách mất năng lượng dần khi bay và giữ nguyên $L$. Cuối cùng nó quay quanh trục nào, và với tốc độ bao nhiêu?
4. Vì sao mặt phẳng tiếp xúc trong bức tranh của Poinsot phải giữ nguyên khoảng cách đến tâm?
:::

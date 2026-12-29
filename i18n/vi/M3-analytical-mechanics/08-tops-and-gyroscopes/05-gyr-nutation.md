---
title: Chương động
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/05-gyr-nutation.md
source_hash: "f39ffa0d"
translator: agent:m1ch12
reviewed_by: ""
---

Con quay ở phần mở đầu gật trong khi đi vòng, và đầu trục của nó vẽ thành một vòng gồm các vòm. @sec:gyr-effective đã tìm hai độ nghiêng mà trục dao động giữa chúng, và @sec:gyr-precession đã tìm cách khởi đầu đặc biệt hoàn toàn không có dao động. Mục này theo dõi trục giữa hai trường hợp ấy: hình dạng đường đi của nó, sự gật nhỏ và nhanh của con quay nhanh, và con quay đứng thẳng như không chuyển động.

## Vòng xoắn, điểm lùi và đường lượn sóng

Trong khi độ nghiêng dao động, trục cũng đi vòng. Tốc độ của nó suy ra từ $p_\phi$, theo @eq:gyr-phidot. Theo $u = \cos\theta$ và các hằng số của @sec:gyr-effective,

$$ \dot\phi = \frac{b - au}{1 - u^2} . $$ {#eq:gyr-phidot-u}

Tốc độ này cùng dấu với $b - au$, và nó chỉ đổi dấu tại $u = b/a$. Vậy vị trí của $b/a$ so với hai điểm quay lui $u_2 \le u_1$ quyết định hình dạng của đường đi (@fig:gyr-paths).

- Nếu $b/a$ nằm ngoài khoảng từ $u_2$ đến $u_1$, $\dot\phi$ giữ nguyên dấu. Trục đi vòng liên tục và vẽ đường lượn sóng giữa hai đường tròn của nó.
- Nếu $b/a$ nằm giữa $u_2$ và $u_1$, $\dot\phi$ đổi dấu hai lần trong mỗi lần gật. Gần đường tròn trên, trục đi lùi, nên nó vẽ các vòng xoắn.
- Nếu $b/a = u_1$, $\dot\phi$ bằng không tại đường tròn trên. Trục dừng lại ở đó trong một khoảnh khắc và vẽ các điểm lùi.

Các điểm lùi chỉ xuất hiện ở đường tròn trên. Tại một điểm lùi, $\dot\theta = 0$ và $\dot\phi = 0$, nên con quay đứng yên ở đó, trừ sự tự quay. Từ trạng thái đứng yên, trọng lượng chỉ có thể kéo khối tâm xuống, nên trục bắt đầu rơi, và điểm đứng yên là điểm cao nhất. Con quay được thả không vận tốc đầu bắt đầu tại một điểm lùi, với $b = au_0$, và con quay ở phần mở đầu cũng vậy.

::: figure fig:gyr-paths {fig=m3-08-paths width=1}
Đầu trục của con quay mẫu nhìn từ trên xuống, trong một vòng quanh phương thẳng đứng. Con quay quay 20 vòng mỗi giây và bắt đầu ở $30^\circ$ với $\dot\theta = 0$. (a) Bắt đầu đi lùi với $\dot\phi = \qty{-4}{rad/s}$, nó dao động xuống tới $43{,}5^\circ$ và vẽ các vòng xoắn. (b) Được thả không vận tốc đầu, nó dao động xuống tới $38{,}1^\circ$ và vẽ các điểm lùi. (c) Bắt đầu đi tới với $\dot\phi = \qty{3}{rad/s}$, nó dao động xuống tới $33{,}9^\circ$ và vẽ đường lượn sóng. Các đường tròn nét đứt là hai độ nghiêng quay lui.
:::

Trong cả ba đường đi của @fig:gyr-paths, trục đi hết một vòng trong thời gian gần như nhau. Tốc độ trung bình là \qty{5.64}{rad/s} với các vòng xoắn, \qty{5.72}{rad/s} với các điểm lùi và \qty{5.76}{rad/s} với đường lượn sóng, và một vòng mất \qty{1.11}{s}, \qty{1.10}{s} và \qty{1.09}{s}. Tốc độ đều chậm ở $30^\circ$ là \qty{5.78}{rad/s}. Cách khởi đầu làm thay đổi biên độ của sự gật và hình dạng của đường đi, nhưng chỉ làm tuế sai trung bình thay đổi vài phần trăm. Khởi đầu đi tới đúng với tốc độ chậm thì hoàn toàn không gật, đó là tuế sai đều của @sec:gyr-precession.

## Sự gật của con quay nhanh

Con quay nhanh được thả không vận tốc đầu chỉ chúc xuống một chút, như @ex:gyr-let-go đã tìm. Với độ chúc nhỏ, chuyển động có thể tìm ở dạng tường minh. Đặt $x = u_0 - u$ là độ giảm của $\cos\theta$ so với lúc đầu. Với $b = au_0$ và $\alpha = \beta u_0$, đa thức bậc ba của @ex:gyr-let-go là $f = x\left[\beta(1 - u^2) - a^2x\right]$. Với $x$ nhỏ, $1 - u^2$ luôn gần $\sin^2\theta_0$, và

$$ \dot x^2 = x\left(\beta\sin^2\theta_0 - a^2x\right) . $$

Nghiệm của nó là một dao động điều hòa,

$$ x = \frac{\Delta}{2}\left(1 - \cos at\right) , \qquad \Delta = \frac{\beta\sin^2\theta_0}{a^2} , $$ {#eq:gyr-fast-nod}

như có thể kiểm tra bằng cách thay vào. Vậy con quay nhanh gật với tần số góc $a = I_3\omega_3/I_1$, tốc độ của dao động lắc của con quay tự do trong @sec:rgd-free-top. Chu kì của nó là $T_\theta = 2\pi I_1/(I_3\omega_3)$. Độ sâu $\Delta$ theo $u$ ứng với độ chúc $2I_1\,mgl\sin\theta_0/(I_3\omega_3)^2$ theo góc, đúng quy tắc của @ex:gyr-let-go.

Thay $x$ vào @eq:gyr-phidot-u, với $b - au = ax$ và $1 - u^2 \approx \sin^2\theta_0$:

$$ \dot\phi = \frac{\beta}{2a}\left(1 - \cos at\right) = \frac{mgl}{I_3\omega_3}\left(1 - \cos at\right) . $$

Tốc độ dao động giữa $0$ tại các điểm lùi và hai lần giá trị trung bình của nó, và giá trị trung bình ấy là tốc độ chậm $mgl/(I_3\omega_3)$ của M1. Đầu trục đi dọc đường tròn một đoạn $\phi\sin\theta_0$ và hạ xuống một đoạn $x/\sin\theta_0$, cả hai tính theo đơn vị chiều dài của trục. Đường đi của nó là một đường cycloid, đường cong do một điểm trên vành của một bánh xe lăn vẽ ra.

Với con quay mẫu ở 100 vòng mỗi giây, điều này cho một lần gật sau mỗi \qty{0.0250}{s} và độ chúc $0{,}237^\circ$. Giá trị chính xác là \qty{0.0252}{s} và $0{,}240^\circ$. Trục gật bốn mươi lần mỗi giây, mỗi lần một phần tư độ, quá nhanh và quá nhỏ để mắt thấy được. Con quay thật còn chịu ma sát ở mũi. Ma sát làm tắt dần sự gật trong vài giây, và chỉ còn lại tuế sai đều của @sec:gyr-precession. Vậy sự gật của con quay đến từ cách khởi đầu, và ma sát lấy nó đi.

## Con quay ngủ

Hãy quay nhanh một con quay và đặt nó thẳng đứng. Nó đứng yên, và sự tự quay êm đến mức nó như không quay. Con quay như thế là một **con quay ngủ**. Trục của nó giữ ở $\theta = 0$, nơi $L_z$ và $\mathbf{L}\cdot\mathbf{e}_3$ như nhau, nên $p_\phi = p_\psi$. Vị trí thẳng đứng có bền không? @sec:gyr-effective đã thấy rằng hàng rào thế tại $\theta = 0$ biến mất khi $p_\phi = p_\psi$. Khi đó $(1 - \cos\theta)/\sin\theta = \tan(\theta/2)$, và @eq:gyr-veff trở thành

$$ V(\theta) = \frac{p_\psi^2}{2I_1}\tan^2\frac{\theta}{2} + mgl\cos\theta \approx mgl + \left(\frac{p_\psi^2}{8I_1} - \frac{mgl}{2}\right)\theta^2 $$

với độ nghiêng nhỏ. Sự tự quay biến vị trí thẳng đứng thành một hố thế, còn trọng lượng biến nó thành một đồi thế. Hố thế thắng khi biểu thức trong ngoặc dương (@fig:gyr-sleeping):

$$ I_3^2\omega_3^2 > 4I_1\,mgl . $$ {#eq:gyr-sleeping}

Đây là @eq:gyr-least-spin tại $\theta = 0$. Con quay quay đủ nhanh thì ngủ, còn con quay chậm hơn không thể đứng.

::: figure fig:gyr-sleeping {fig=m3-08-sleeping width=1}
Con quay ngủ. (a) Thế năng hiệu dụng $V - mgl$ của con quay mẫu với $p_\phi = p_\psi$, ở 20, 12,87 và 10 vòng mỗi giây. Ở 20 vòng, vị trí thẳng đứng là đáy của một hố thế. Ở 12,87 vòng, nó phẳng gần $\theta = 0$, và ở 10 vòng, nó là đỉnh của một đồi thế. (b) Hai tốc độ mà trục của con quay thẳng đứng đi vòng sau một cú đẩy nhỏ, theo sự tự quay. Chúng gặp nhau tại \qty{80.86}{rad/s}. Dưới sự tự quay ấy không có chuyển động đi vòng với biên độ cố định, và đường nét đứt cho tốc độ tăng của độ nghiêng.
:::

Gần phương thẳng đứng, một cú đẩy làm trục đi vòng. Nói chung chuyển động là tổng của hai đường tròn, được đi với hai nghiệm của $I_1\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$, tức các tốc độ của @eq:gyr-two-rates tại $\theta = 0$. Khi sự tự quay giảm xuống dưới giới hạn, các nghiệm trở thành phức. Khi đó trục đi vòng với tốc độ $I_3\omega_3/2I_1$, và độ nghiêng tăng theo $\mathrm{e}^{\gamma t}$, với

$$ \gamma = \frac{\sqrt{4I_1\,mgl - I_3^2\omega_3^2}}{2I_1} . $$

Con quay thật mất dần sự tự quay vì ma sát. Nó ngủ khi sự tự quay còn trên giới hạn. Khi sự tự quay vượt qua giới hạn, con quay thức dậy: trục của nó bắt đầu lắc, dao động lắc lớn dần, và con quay nghiêng hẳn sang, vừa gật vừa tuế sai ở một độ nghiêng lớn. Ít lâu sau nó đổ.

::: example ex:gyr-sleeping (Khi con quay mẫu thức dậy)
*Bài toán.* Tìm sự tự quay nhỏ nhất để con quay mẫu của @ex:gyr-model-top có thể ngủ. Ở 20 vòng mỗi giây, tìm hai tốc độ mà trục của nó đi vòng gần phương thẳng đứng. Ở 10 vòng mỗi giây, tìm xem một độ nghiêng nhỏ tăng nhanh thế nào.

*Ước lượng.* @ex:gyr-top-precession đã tìm $\omega_\mathrm{min} = \qty{75.25}{rad/s}$ ở $30^\circ$, và @eq:gyr-least-spin tăng theo $\sqrt{\cos\theta}$. Tại $\theta = 0$, giới hạn hẳn cao hơn vài phần trăm, khoảng \qty{81}{rad/s}, tức 13 vòng mỗi giây.

*Lời giải.* Với $I_1 = \qty{5.625e-5}{kg m^2}$, $mgl = \qty{0.01471}{J}$ và $I_3 = \qty{2.250e-5}{kg m^2}$, @eq:gyr-sleeping cho
$$ \omega_3 > \frac{2\sqrt{I_1\,mgl}}{I_3} = \frac{2\sqrt{8.274\times10^{-7}}}{2.250\times10^{-5}}\ \unit{rad/s} = \qty{80.86}{rad/s} , $$
tức 12,87 vòng mỗi giây. Ở 20 vòng mỗi giây $I_3\omega_3 = \qty{2.827e-3}{kg m^2/s}$, và các nghiệm của $I_1\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$ là \qty{5.89}{rad/s} và \qty{44.37}{rad/s}. Ở 10 vòng mỗi giây $I_3^2\omega_3^2 = \qty{2.00e-6}{kg^2 m^4/s^2}$, nhỏ hơn $4I_1\,mgl = \qty{3.31e-6}{kg^2 m^4/s^2}$. Khi đó $\gamma = \qty{10.2}{s^-1}$, nên một độ nghiêng nhỏ tăng lên $\mathrm{e}$ lần sau mỗi \qty{0.098}{s}.

*Kiểm tra.* Tỉ số giữa giới hạn và $\omega_\mathrm{min}$ ở $30^\circ$ là $80{,}86/75{,}25 = 1{,}075 = 1/\sqrt{\cos30^\circ}$, đúng như phải thế. Đơn vị khớp nhau: $I_1\,mgl$ có đơn vị $\unit{kg^2 m^4/s^2}$, căn của nó chia cho $I_3$ có đơn vị $\unit{s^-1}$. Tại giới hạn, hai tốc độ gặp nhau ở $I_3\omega_3/2I_1 = \qty{16.2}{rad/s}$.
:::

Con quay ngủ ở phương thẳng đứng cũng có thể nghiêng. @eq:gyr-least-spin cho biết con quay nghiêng cần ít sự tự quay hơn để tuế sai đều, theo thừa số $\sqrt{\cos\theta}$, nên vị trí thẳng đứng là vị trí khó giữ nhất. Con quay vừa thức dậy có quá ít sự tự quay để đứng thẳng, nhưng nó vẫn có thể đi vòng ở tư thế nghiêng.

::: check chk:gyr-nutation
1. Con quay mẫu quay 20 vòng mỗi giây và bắt đầu ở $30^\circ$ với $\dot\theta = 0$ và $\dot\phi = \qty{-1}{rad/s}$. Trục của nó vẽ vòng xoắn, điểm lùi hay đường lượn sóng?
2. Vì sao điểm lùi chỉ có thể xuất hiện ở đường tròn trên của đường đi, không bao giờ ở đường tròn dưới?
3. Con quay mẫu ngủ ở 20 vòng mỗi giây, và ma sát làm sự tự quay giảm một nửa sau mỗi \qty{40}{s}. Kể từ lúc bắt đầu, sau bao lâu thì nó thức dậy?
:::

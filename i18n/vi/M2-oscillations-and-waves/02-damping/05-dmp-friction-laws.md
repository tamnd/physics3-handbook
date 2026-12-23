---
title: Những định luật ma sát khác
source: content/M2-oscillations-and-waves/02-damping/05-dmp-friction-laws.md
source_hash: "9210be21"
translator: agent
reviewed_by: ""
---

Kéo một vật gắn lò xo trên mặt bàn rồi thả ra. Nó trượt qua trượt lại vài lần, dừng lại và nằm yên ở đó. Nếu chỉ chịu lực cản $-b\dot{x}$ của @sec:dmp-equation, nó sẽ không bao giờ dừng. Lực đó lấy đi cùng một tỉ lệ biên độ trong mỗi lần dao động, nên biên độ giảm theo hàm mũ. @sec:dmp-decay đã lưu ý rằng lực cản của không khí lên một vật đang đưa hiếm khi tỉ lệ bậc nhất với tốc độ. Có hai lực khác hay gặp hơn. Ma sát khô, ở một trục quay hay giữa một vật và mặt bàn, có cùng độ lớn ở mọi tốc độ. Lực cản bậc hai, lực cản của không khí lên một quả nặng lớn, tăng theo bình phương tốc độ. Trong mục này ta tìm sự tắt dần mà mỗi lực gây ra, và ta thấy rằng hình dạng của một bản ghi tắt dần cho biết lực nào đang tác dụng.

## Ma sát khô

Đặt vật của @fig:dmp-dashpot-fbd lên một mặt bàn không nhẵn, và bỏ bộ giảm chấn đi. Khi vật trượt, mặt bàn đẩy nó bằng [lực ma sát trượt]{.idx key="ma sát!trượt"} của M1, Chương 4, một lực có độ lớn $F_\mathrm{f} = \mu_k mg$ ngược chiều vận tốc. Độ lớn của nó không phụ thuộc tốc độ, chỉ chiều của nó phụ thuộc chiều chuyển động. Sự mất năng lượng kiểu này gọi là **ma sát khô**, hay [ma sát Coulomb]{.idx key="ma sát!Coulomb"}. Ta lấy hệ số ma sát nghỉ bằng $\mu_k$, để vật đứng yên ở bất cứ chỗ nào lò xo kéo nó bằng một lực nhỏ hơn $F_\mathrm{f}$.

::: derivation der:dmp-coulomb (Sự tắt dần khi có ma sát khô)
Cho vật bắt đầu đứng yên ở $x = A_0$, bên phải vị trí cân bằng, với $kA_0 > F_\mathrm{f}$. Vật chuyển động sang trái, nên lực ma sát hướng sang phải, và định luật 2 Newton có dạng
$$ m\ddot{x} = -kx + F_\mathrm{f} = -k\,(x - x_\mathrm{f}) , \qquad x_\mathrm{f} = \frac{F_\mathrm{f}}{k} . $$ {#eq:dmp-coulomb-force}
Đây là phương trình của Chương 1 với tâm dời đến $x = x_\mathrm{f}$. Vật thực hiện nửa lần dao động của dao động tử Chương 1 quanh điểm đó, với cùng $\omega_0 = \sqrt{k/m}$. Nó bắt đầu ở bên phải tâm một đoạn $A_0 - x_\mathrm{f}$, nên nó dừng ở bên trái tâm một đoạn $A_0 - x_\mathrm{f}$, tại $x = -(A_0 - 2x_\mathrm{f})$, sau thời gian $\pi/\omega_0$. Trên đường về, lực ma sát hướng sang trái, và tâm dời đến $-x_\mathrm{f}$. Mỗi nửa lần dao động là nửa chu kì của dao động tử tự do quanh tâm $+x_\mathrm{f}$ hoặc $-x_\mathrm{f}$, và mỗi nửa lần làm điểm quay lui nhỏ đi cùng một lượng:
$$ A_{n+1} = A_n - 2x_\mathrm{f} = A_n - \frac{2F_\mathrm{f}}{k} . $$ {#eq:dmp-coulomb-step}
Năng lượng cho cùng kết quả. Trong nửa lần dao động, vật trượt quãng đường $A_n + A_{n+1}$, và lực ma sát lấy đi công $F_\mathrm{f}(A_n + A_{n+1})$. Công đó bằng phần năng lượng mất đi của lò xo, $\tfrac12 k(A_n^2 - A_{n+1}^2) = \tfrac12 k(A_n - A_{n+1})(A_n + A_{n+1})$. Chia hai vế cho $A_n + A_{n+1}$, ta được @eq:dmp-coulomb-step.
:::

Từ @eq:dmp-coulomb-step suy ra ba điều, và mỗi điều khác với lực cản bậc nhất [@marchewka2004]. Thứ nhất, biên độ giảm cùng một lượng sau mỗi nửa lần dao động, chứ không phải cùng một tỉ lệ. Đường bao của nó là một đường thẳng, giảm $4x_\mathrm{f}$ sau mỗi chu kì. Thứ hai, mỗi nửa lần dao động kéo dài đúng $\pi/\omega_0$, nên ma sát khô hoàn toàn không làm thay đổi chu kì. Thứ ba, chuyển động dừng lại sau một số hữu hạn lần dao động. Khi một điểm quay lui rơi vào khoảng cách nhỏ hơn $x_\mathrm{f}$ tính từ vị trí cân bằng, lò xo kéo bằng một lực nhỏ hơn $F_\mathrm{f}$, và vật đứng yên ở đó. Dải $-x_\mathrm{f} \le x \le x_\mathrm{f}$ là **vùng chết**. Vật dừng lại trong vùng này, nhưng hiếm khi dừng đúng ở $x = 0$.

::: example ex:dmp-coulomb-block (Một vật dừng lại)
Một vật $\qty{0.50}{kg}$ gắn vào một lò xo có $k = \qty{20}{N/m}$ trượt trên một mặt bàn với $\mu_k = 0{,}020$. Nó được thả không vận tốc đầu ở $\qty{10}{cm}$. Nó dừng ở đâu, và khi nào?

*Lời giải.* Lực ma sát là $F_\mathrm{f} = \mu_k mg = 0{,}020 \times \qty{0.50}{kg} \times \const{g} = \qty{0.098}{N}$, nên $x_\mathrm{f} = F_\mathrm{f}/k = \qty{0.49}{cm}$. Mỗi nửa lần dao động lấy đi \qty{0.98}{cm} của điểm quay lui: 10,00, 9,02, 8,04 cm, và cứ thế, lần lượt ở hai bên. Điểm quay lui thứ chín cách vị trí cân bằng \qty{1.17}{cm}, ở ngoài vùng chết, nên vật tiếp tục chuyển động. Điểm thứ mười cách vị trí cân bằng \qty{0.19}{cm}, ở trong vùng chết, và vật dừng ở đó. Mười nửa lần dao động kéo dài $5T$, với $T = 2\pi\sqrt{m/k} = \qty{0.99}{s}$ khi $m = \qty{0.50}{kg}$ và $k = \qty{20}{N/m}$, nên nó dừng sau \qty{5.0}{s}.

*Kiểm tra.* Một vật chịu lực cản bậc nhất sẽ không bao giờ dừng, và những lần dao động cuối của nó nhỏ đến mức không nhìn thấy. Ở đây chuyển động kết thúc vào một thời điểm xác định, cách vị trí cân bằng \qty{2}{mm}, như @fig:dmp-coulomb cho thấy.
:::

::: figure fig:dmp-coulomb {fig=m2-02-coulomb width=1}
Vật của @ex:dmp-coulomb-block. (a) Vị trí theo thời gian. Các điểm quay lui nằm trên hai đường thẳng, và chuyển động dừng lại sau mười nửa lần dao động, cách vị trí cân bằng \qty{0.19}{cm}. Dải tô màu là vùng chết, $|x| \le x_\mathrm{f} = \qty{0.49}{cm}$. (b) Cùng chuyển động đó trong mặt phẳng $x$ và $v/\omega_0$. Mỗi nửa lần dao động là một nửa đường tròn quanh $+x_\mathrm{f}$ hoặc $-x_\mathrm{f}$.
:::

## Lực cản bậc hai

Một quả nặng cỡ vài xentimét đưa trong không khí với tốc độ vài phần mười mét trên giây có số Reynolds từ một nghìn trở lên. Như @sec:dmp-decay đã chỉ ra, lực cản lên nó gần với định luật bậc hai của M1, Chương 4. Ta viết nó là
$$ F = -B\,\dot{x}\,|\dot{x}| , \qquad B = \tfrac12 C_\mathrm{D}\rho S , $$ {#eq:dmp-quadratic-drag}
trong đó $S$ là diện tích của quả nặng nhìn theo phương chuyển động. Ta dùng $S$ chứ không dùng $A$ cho diện tích, vì trong chương này $A$ là biên độ. Tích $\dot{x}|\dot{x}|$ có độ lớn $v^2$ và dấu của vận tốc, nên lực luôn chống lại chuyển động. Phương trình chuyển động không còn tuyến tính, và nghiệm của nó không viết được bằng một công thức kín. Khi năng lượng mất đi trong mỗi chu kì nhỏ, năng lượng cho ta đường bao.

::: derivation der:dmp-quadratic-envelope (Đường bao khi có lực cản bậc hai)
Khi năng lượng mất đi trong một chu kì nhỏ, chuyển động trong chu kì đó gần với $x = A\cos\omega_0t$, với vận tốc $\dot{x} = -A\omega_0\sin\omega_0t$. Lực cản lấy năng lượng với tốc độ $|F\dot{x}| = B|\dot{x}|^3$, nên trong một chu kì nó lấy đi
$$ \Delta E = BA^3\omega_0^3\int_0^T|\sin\omega_0t|^3\,\mathrm{d}t = BA^3\omega_0^2\int_0^{2\pi}|\sin\theta|^3\,\mathrm{d}\theta = \frac83\,B\omega_0^2A^3 , $$
vì $\int_0^\pi\sin^3\theta\,\mathrm{d}\theta = \tfrac43$ và nửa chu kì sau cho cùng giá trị. Năng lượng là $E = \tfrac12 m\omega_0^2A^2$, nên $\mathrm{d}E/\mathrm{d}t = m\omega_0^2A\,\mathrm{d}A/\mathrm{d}t$. Qua nhiều chu kì, $\mathrm{d}E/\mathrm{d}t = -\Delta E/T$ với $T = 2\pi/\omega_0$. Khi đó
$$ m\omega_0^2A\,\frac{\mathrm{d}A}{\mathrm{d}t} = -\frac{\omega_0}{2\pi}\,\frac83\,B\omega_0^2A^3 , \qquad\text{so}\qquad \frac{\mathrm{d}A}{\mathrm{d}t} = -\kappa A^2 , \qquad \kappa = \frac{4B\omega_0}{3\pi m} . $$ {#eq:dmp-kappa}
Chia cho $A^2$: vế trái là $-\mathrm{d}(1/A)/\mathrm{d}t$. Vậy $1/A$ tăng với tốc độ không đổi $\kappa$:
$$ \frac{1}{A} = \frac{1}{A_0} + \kappa t . $$ {#eq:dmp-quadratic-envelope}
:::

Biên độ giảm một nửa ở thời điểm $t_1 = 1/(\kappa A_0)$, khi $1/A$ đã tăng gấp đôi. Nó chỉ giảm một nửa lần nữa khi $1/A$ tăng gấp đôi thêm một lần, sau thêm $2t_1$, rồi sau $4t_1$. Một lần đưa lớn mất một phần lớn biên độ trong mỗi chu kì, và một lần đưa nhỏ mất một phần nhỏ. Sự tắt dần bắt đầu nhanh rồi chậm dần, và nó không bao giờ dừng.

Cùng phương pháp đó cho năng lượng mất đi do lực cản bậc nhất của @sec:dmp-energy-q. Tốc độ mất năng lượng là $b\dot{x}^2$, và trung bình của $\sin^2$ trong một chu kì là $\tfrac12$, nên $\Delta E = \tfrac12 bA^2\omega_0^2T = \pi b\omega_0A^2$. Với $E = \tfrac12 m\omega_0^2A^2$, ta được $2\pi E/\Delta E = m\omega_0/b = \omega_0/\gamma$, chính là $Q$ của @eq:dmp-q.

## Phân biệt các định luật

Ba lực lấy năng lượng của một chu kì tỉ lệ với những lũy thừa khác nhau của biên độ, $A$, $A^2$ và $A^3$. Với ma sát khô, công trong một chu kì là $F_\mathrm{f}$ nhân với quãng đường $4A$. Bảng dưới đây liệt kê ba trường hợp.

| Lực | Năng lượng mất trong một chu kì | Đường bao | Đường thẳng trên đồ thị |
| --- | --- | --- | --- |
| ma sát khô, $F_\mathrm{f}$ | $4F_\mathrm{f}A$ | $A_0 - (2F_\mathrm{f}\omega_0/\pi k)\,t$ | $A$ theo $t$ |
| lực cản bậc nhất, $b\dot{x}$ | $\pi b\omega_0A^2$ | $A_0e^{-\gamma t/2}$ | $\ln A$ theo $t$ |
| lực cản bậc hai, $B\dot{x}\lvert\dot{x}\rvert$ | $\tfrac83 B\omega_0^2A^3$ | $A_0/(1 + \kappa A_0t)$ | $1/A$ theo $t$ |

Quy tắc chung đằng sau bảng này như sau. Nếu năng lượng mất trong một chu kì tăng theo $A^p$, thì phần năng lượng mất trong một chu kì tăng theo $A^{p-2}$, và $Q = 2\pi E/\Delta E$ biến thiên theo $A^{2-p}$. Chỉ lực cản bậc nhất, $p = 2$, cho một $Q$ không phụ thuộc biên độ. Với ma sát khô, lần đưa lớn có $Q$ lớn hơn, còn với lực cản bậc hai thì lần đưa lớn có $Q$ nhỏ hơn. Với vật của @ex:dmp-coulomb-block, $2\pi E/\Delta E = \pi A/4x_\mathrm{f}$ bằng 16 lúc đầu và chỉ bằng 3 khi biên độ là \qty{2}{cm}. Vậy một giá trị $Q$ duy nhất chỉ mô tả một bản ghi tắt dần khi sự mất năng lượng là bậc nhất, hoặc trong một khoảng biên độ đủ hẹp để $Q$ gần như không đổi.

Vậy hình dạng của một bản ghi tắt dần cho biết lực gây ra nó, như @sec:dmp-decay đã hứa. @fig:dmp-friction-kinds cho thấy ba sự tắt dần từ cùng một điểm xuất phát. Đo biên độ của mỗi lần đưa, và vẽ $A$, $\ln A$ và $1/A$ theo thời gian. Đồ thị nào là đường thẳng thì cho biết đó là lực nào, như @fig:dmp-friction-tests cho thấy. Ở một dao động tử thật, hai hoặc ba lực cùng tác dụng, và khi đó không đồ thị nào là đường thẳng. [Lelas]{.idx key="Lelas, K."} và [Pezer]{.idx key="Pezer, R."} cho đường bao khi cả ba loại lực yếu cùng tác dụng [@lelas2025]. Ở bậc nhất, tốc độ tắt dần là một tổng, $\mathrm{d}A/\mathrm{d}t = -2F_\mathrm{f}\omega_0/\pi k - \gamma A/2 - \kappa A^2$. Mỗi số hạng chiếm ưu thế trong một khoảng khác nhau: lực cản bậc hai ở biên độ lớn, lực cản bậc nhất ở khoảng giữa và ma sát khô ở cuối. Bài thực hành trong @sec:dmp-decay-lab dùng tổng này.

::: figure fig:dmp-friction-kinds {fig=m2-02-friction-kinds width=1 interactive=dmp-friction-kinds}
Cùng một dao động tử, $T = \qty{1}{s}$, được thả không vận tốc đầu ở $x_0$ dưới ba loại ma sát. Mỗi loại được chọn để lúc đầu biên độ giảm cùng một tốc độ, $0{,}1\,x_0$ mỗi giây. (a) Ma sát khô: một đường bao thẳng, và chuyển động dừng lại sau khoảng \qty{10}{s}. (b) Lực cản bậc nhất: một đường bao hàm mũ. (c) Lực cản bậc hai: một đường bao lúc đầu giảm nhanh rồi mỗi lúc một chậm hơn. Trong hình động, bạn chọn lực và độ mạnh của nó.
:::

::: figure fig:dmp-friction-tests {fig=m2-02-friction-tests width=1}
Các điểm quay lui của @fig:dmp-friction-kinds, mỗi nửa lần dao động một chấm, vẽ theo thời gian bằng ba cách. (a) $A/x_0$ thẳng với ma sát khô. (b) $\ln(A/x_0)$ thẳng với lực cản bậc nhất. (c) $x_0/A$ thẳng với lực cản bậc hai. Trong mỗi hình, hai định luật còn lại cong ra khỏi đường thẳng.
:::

::: simulation sim:dmp-damped (Một dao động tử tắt dần) {sim=damped}
Chương trình tích phân phương trình chuyển động bằng [phương pháp Runge-Kutta]{.idx} bậc 4, với 1000 bước trong mỗi chu kì, từ trạng thái nghỉ ở $x_0$. Nó được kiểm tra với các nghiệm chính xác trong ba chế độ của @sec:dmp-regimes. Nó cũng cho lại đúng số chu kì $\sqrt{Q^2 - 1/4}$ mà sau đó biên độ chỉ còn $e^{-\pi}$ giá trị ban đầu, và các điểm quay lui khi có ma sát khô, mỗi điểm gần tâm hơn điểm trước $2x_\mathrm{f}$. Bạn chọn $\gamma/\omega_0$, vị trí ban đầu, ma sát khô và lực cản bậc hai, và bạn thấy ba đường bao của mục này.
:::

::: check chk:dmp-friction-laws
1. Một vật chịu ma sát khô có các điểm quay lui 12,0, 10,6 và 9,2 cm. Điểm tiếp theo ở đâu, và $x_\mathrm{f}$ bằng bao nhiêu?
2. Khi có lực cản bậc hai, một lần đưa giảm một nửa biên độ trong \qty{30}{s}. Cần bao lâu để nó giảm còn một phần tư biên độ ban đầu?
3. Một bản ghi tắt dần cho một đường thẳng khi vẽ $\ln A$ theo $t$, trong một khoảng biên độ rộng 5 lần. Điều đó chỉ đến định luật ma sát nào?
:::

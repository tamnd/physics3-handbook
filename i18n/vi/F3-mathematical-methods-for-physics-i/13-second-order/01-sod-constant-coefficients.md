---
title: Hệ số hằng
source: content/F3-mathematical-methods-for-physics-i/13-second-order/01-sod-constant-coefficients.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một vật nặng trên một lò xo, một con lắc ở góc nhỏ và một mạch có cuộn dây và tụ điện tuân theo các phương trình nối một đại lượng với đạo hàm cấp một và cấp hai của nó. Khi các hệ số là hằng số, một phỏng đoán giải được tất cả. Phần này đưa ra phỏng đoán đó, tìm ba loại đáp số mà nó cho, và xác định hai hằng số mà một phương trình cấp hai còn để ngỏ.

## Phương trình và phỏng đoán

Một *phương trình tuyến tính cấp hai với hệ số hằng* có dạng
$$ a\,\ddot x + b\,\dot x + c\,x = 0 , $$ {#eq:sod-homogeneous}
với các hằng số thực $a \ne 0$, $b$ và $c$, và các dấu chấm chỉ đạo hàm theo thời gian $t$. Nó là phương trình *thuần nhất*: vế phải bằng không. Hai điều suy ra từ tính tuyến tính. Nếu $x_1$ và $x_2$ là nghiệm thì mỗi tổ hợp $C_1 x_1 + C_2 x_2$ cũng là nghiệm, vì đạo hàm của một tổng là tổng các đạo hàm. Và phương trình xác định đạo hàm cấp hai từ hai đại lượng đầu, nên một nghiệm được xác định khi cho $x(0)$ và $\dot x(0)$: hai giá trị ban đầu, giống như định luật Newton cần một vị trí và một vận tốc. Các định lí của math3:N4, Chương 2 và 3, khẳng định điều này, và ở đây chúng đúng trên cả trục thời gian, vì các hệ số là hằng số.

Hãy thử $x = e^{st}$ với một hằng số $s$, hàm mà các phương trình cấp một của Chương 12 đã cho. Mỗi đạo hàm đưa xuống một thừa số $s$, nên @eq:sod-homogeneous trở thành $(a s^2 + b s + c)\,e^{st} = 0$. Hàm mũ không bao giờ bằng không, nên $e^{st}$ là nghiệm đúng khi
$$ a s^2 + b s + c = 0 , $$ {#eq:sod-characteristic}
*phương trình đặc trưng*. Một phương trình vi phân đã trở thành một phương trình bậc hai. Các nghiệm của nó là
$$ s_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a} , $$
và dấu của $b^2 - 4ac$ chia các nghiệm thành ba loại.

## Hai nghiệm thực

Nếu $b^2 - 4ac > 0$, các nghiệm là thực và khác nhau, và
$$ x(t) = C_1\,e^{s_1 t} + C_2\,e^{s_2 t} . $$ {#eq:sod-real-roots}
Với $\ddot x + 5\dot x + 4x = 0$, phương trình đặc trưng $s^2 + 5s + 4 = (s + 1)(s + 4) = 0$ cho $s = -1$ và $s = -4$. Với $x(0) = 1$ và $\dot x(0) = 0$, hai điều kiện $C_1 + C_2 = 1$ và $-C_1 - 4C_2 = 0$ cho $C_1 = 4/3$ và $C_2 = -1/3$, nên $x = (4e^{-t} - e^{-4t})/3$. Số hạng có nghiệm nhanh hơn tắt trước, và nghiệm chậm quyết định chuyển động kéo dài bao lâu. Khi cả hai nghiệm đều âm, nghiệm trở về không một cách chậm rãi mà không cắt qua không quá một lần.

## Một nghiệm kép

Nếu $b^2 - 4ac = 0$, nghiệm duy nhất $s = -b/(2a)$ chỉ cho một hàm mũ, mà một phương trình cấp hai cần hai nghiệm độc lập. Nghiệm thứ hai là $t\,e^{st}$. Để kiểm tra nó cho $\ddot x + 2\gamma\dot x + \gamma^2 x = 0$, phương trình có nghiệm kép $s = -\gamma$: với $x = t\,e^{-\gamma t}$, ta có $\dot x = (1 - \gamma t)\,e^{-\gamma t}$ và $\ddot x = (\gamma^2 t - 2\gamma)\,e^{-\gamma t}$, và tổng $\ddot x + 2\gamma \dot x + \gamma^2 x$ bằng $(\gamma^2 t - 2\gamma + 2\gamma - 2\gamma^2 t + \gamma^2 t)\,e^{-\gamma t} = 0$. Vậy
$$ x(t) = (C_1 + C_2\,t)\,e^{st} . $$ {#eq:sod-double-root}

## Nghiệm phức

Nếu $b^2 - 4ac < 0$, các nghiệm là một cặp phức $s = -\gamma \pm i\omega$ với $\gamma = b/(2a)$ và $\omega = \sqrt{4ac - b^2}/(2a)$. Hàm mũ của một số phức, theo công thức Euler @eq:vec-euler, là $e^{(-\gamma + i\omega)t} = e^{-\gamma t}(\cos\omega t + i\sin\omega t)$. Vì các hệ số là thực, phần thực và phần ảo của một nghiệm phức cũng là nghiệm, và chúng cho
$$ x(t) = e^{-\gamma t}\,(A\cos\omega t + B\sin\omega t) . $$ {#eq:sod-complex-roots}
Nghiệm dao động với tần số góc $\omega$, phần ảo của nghiệm, bên trong một đường bao $e^{-\gamma t}$ do phần thực quyết định. Với $b = 0$ không có sự tắt dần, và dao động kéo dài mãi: $\ddot x + \omega^2 x = 0$ có $x = A\cos\omega t + B\sin\omega t$.

Một nghiệm trong mặt phẳng phức cho biết nghiệm của phương trình vi phân hành xử thế nào (@fig:sod-roots). Khoảng cách của nó về bên trái trục ảo là tốc độ tắt dần; độ cao của nó trên trục thực là tần số góc. Một nghiệm ở bên phải trục ảo sẽ cho một nghiệm tăng dần, điều mà không lò xo hay mạch thụ động nào làm.

::: figure fig:sod-roots {fig=f3-13-roots width=1 interactive=root-locus}
(a) Các nghiệm của $s^2 + 2\gamma s + \omega_0^2 = 0$ với $\omega_0 = \qty{1}{s^{-1}}$ trong mặt phẳng phức, cho $\gamma$ từ 0 đến \qty{2}{s^{-1}}. Khi $\gamma$ tăng từ không, cặp nghiệm đi từ $\pm i$ dọc theo đường tròn đơn vị (nét liền) tới $-1$, nơi hai nghiệm gặp nhau, rồi tách ra dọc theo trục thực (nét đứt). Các chấm là các nghiệm cho $\gamma = 0{,}25$, $1$ và \qty{1.5}{s^{-1}}. (b) Các nghiệm với $x(0) = 1$ và $\dot x(0) = 0$ cho cùng ba giá trị của $\gamma$: 0,25 (nét liền), 1 (nét đứt) và 1,5 (nét chấm).
:::

::: example ex:sod-complex (Hai giá trị ban đầu)
Giải $\ddot x + 4\dot x + 13x = 0$ với $x(0) = 1$ và $\dot x(0) = 0$. Tìm $x$ tại $t = 0{,}5$ và thời điểm đầu tiên mà $x = 0$, và kiểm tra nghiệm bằng cách đặt nó trở lại phương trình.

*Ước lượng.* Dao động có $\omega^2 \approx 13$, nên $\omega$ nằm giữa 3 và 4 và một phần tư dao động mất khoảng $\pi/7 \approx 0{,}45$; số hạng cản sẽ làm điểm không đầu tiên đến muộn hơn một chút.

*Các nghiệm.* Phương trình đặc trưng là $s^2 + 4s + 13 = 0$, với $b^2 - 4ac = 16 - 52 = -36$, nên $s = -2 \pm 3i$: $\gamma = 2$ và $\omega = 3$.

*Các hằng số.* Theo @eq:sod-complex-roots, $x = e^{-2t}(A\cos 3t + B\sin 3t)$. Tại $t = 0$, $x = A = 1$. Đạo hàm là $\dot x = e^{-2t}\big((3B - 2A)\cos 3t - (3A + 2B)\sin 3t\big)$, nên $\dot x(0) = 3B - 2A = 0$ và $B = 2/3$:
$$ x(t) = e^{-2t}\left(\cos 3t + \tfrac{2}{3}\sin 3t\right) . $$

*Các giá trị.* Tại $t = 0{,}5$: $e^{-1} = 0{,}367879$, $\cos 1{,}5 = 0{,}070737$ và $\sin 1{,}5 = 0{,}997495$, nên $x = 0{,}367879 \times 0{,}735734 = 0{,}270661$. Điểm không đầu tiên là nơi $\tan 3t = -3/2$ với $3t$ ở góc phần tư thứ hai: $3t = \pi - \arctan 1{,}5 = 2{,}158799$, nên $t = 0{,}719600$.

*Kiểm tra.* Với $A = 1$ và $B = 2/3$, đạo hàm là $\dot x = -\tfrac{13}{3}\,e^{-2t}\sin 3t$, và lấy đạo hàm thêm lần nữa, $\ddot x = e^{-2t}\big(\tfrac{26}{3}\sin 3t - 13\cos 3t\big)$. Khi đó $\ddot x + 4\dot x + 13x = e^{-2t}\big(\tfrac{26}{3} - \tfrac{52}{3} + \tfrac{26}{3}\big)\sin 3t + e^{-2t}(-13 + 13)\cos 3t = 0$. Điểm không đầu tiên ở 0,72 nằm sau một phần tư dao động $\pi/6 = 0{,}52$ của $\cos 3t$, như ước lượng đã nói.
:::

::: check chk:sod-constant-coefficients
1. Tìm các nghiệm của phương trình đặc trưng của $\ddot x + 6\dot x + 9x = 0$ và viết nghiệm tổng quát.
2. Phương trình $2\ddot x + \dot x + 3x = 0$ có loại nghiệm nào trong ba loại?
3. Chứng tỏ rằng $x = \cos 2t$ là nghiệm của $\ddot x + 4x = 0$, và tìm nghiệm với $x(0) = 0$ và $\dot x(0) = 1$.
4. Vì sao một phương trình cấp hai cần hai giá trị ban đầu?
:::

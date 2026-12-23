---
title: Hệ số hằng
source: content/F3-mathematical-methods-for-physics-i/13-second-order/01-sod-constant-coefficients.md
source_hash: "0e85b594"
translator: agent
reviewed_by: ""
---

Đẩy cánh cửa lật của một gian bếp nhà hàng, nó đung đưa qua lại mấy lần rồi mới đứng yên. Một cánh cửa có bộ đóng tự động thì khép lại từ từ, không vượt qua khung cửa. Cả hai đều có lò xo kéo về, và đều có thứ lấy dần năng lượng đi. Chúng chỉ khác nhau ở độ lớn của các con số trong cùng một phương trình, nối góc mở của cửa với đạo hàm cấp một và cấp hai. Khi các con số đó là hằng số, chỉ cần một phép đoán là giải được phương trình. Phần này đưa ra phép đoán ấy, tìm ba loại đáp số, và chỉ ra bạn còn phải biết thêm gì để chọn đúng một chuyển động.

## Phương trình và phỏng đoán

Một *phương trình tuyến tính cấp hai với hệ số hằng* có dạng
$$ a\,\ddot x + b\,\dot x + c\,x = 0 , $$ {#eq:sod-homogeneous}
với các hằng số thực $a \ne 0$, $b$ và $c$, và các dấu chấm chỉ đạo hàm theo thời gian $t$. Đây là phương trình *thuần nhất*: vế phải bằng không. Vì phương trình tuyến tính nên ta có hai điều. Thứ nhất, nếu $x_1$ và $x_2$ là nghiệm thì mọi tổ hợp $C_1 x_1 + C_2 x_2$ cũng là nghiệm, vì đạo hàm của một tổng bằng tổng các đạo hàm. Thứ hai, hễ biết $x$ và $\dot x$ thì phương trình cho ngay $\ddot x$. Vì vậy chỉ cần cho $x(0)$ và $\dot x(0)$ là nghiệm được xác định. Đó là hai giá trị ban đầu, giống như định luật Newton cần một vị trí và một vận tốc. Các định lí của math3:N4, Chương 2 và 3, khẳng định điều này, và ở đây chúng đúng trên cả trục thời gian, vì các hệ số là hằng số.

Các phương trình cấp một ở Chương 12 có nghiệm là hàm mũ, nên ta thử $x = e^{st}$ với $s$ là hằng số. Mỗi lần lấy đạo hàm lại nhân thêm $s$, và @eq:sod-homogeneous trở thành $(a s^2 + b s + c)\,e^{st} = 0$. Hàm mũ không bao giờ bằng không, nên $e^{st}$ là nghiệm khi và chỉ khi
$$ a s^2 + b s + c = 0 , $$ {#eq:sod-characteristic}
Đây là *phương trình đặc trưng*. Thay cho một phương trình vi phân, giờ bạn chỉ phải giải một phương trình bậc hai. Các nghiệm là
$$ s_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a} , $$
và dấu của $b^2 - 4ac$ chia các nghiệm thành ba loại.

## Hai nghiệm thực

Nếu $b^2 - 4ac > 0$, các nghiệm là thực và khác nhau, và
$$ x(t) = C_1\,e^{s_1 t} + C_2\,e^{s_2 t} . $$ {#eq:sod-real-roots}
Với $\ddot x + 5\dot x + 4x = 0$, phương trình đặc trưng $s^2 + 5s + 4 = (s + 1)(s + 4) = 0$ cho $s = -1$ và $s = -4$. Giả sử lúc đầu $x(0) = 1$ và $\dot x(0) = 0$. Hai điều kiện là $C_1 + C_2 = 1$ và $-C_1 - 4C_2 = 0$. Từ đó $C_1 = 4/3$ và $C_2 = -1/3$, nên $x = (4e^{-t} - e^{-4t})/3$. Số hạng $e^{-4t}$ tắt trước, còn số hạng chậm $e^{-t}$ quyết định chuyển động kéo dài bao lâu. Khi cả hai nghiệm đặc trưng đều âm, $x$ từ từ trở về không và đi qua giá trị không nhiều nhất một lần.

## Một nghiệm kép

Nếu $b^2 - 4ac = 0$, nghiệm duy nhất $s = -b/(2a)$ chỉ cho một hàm mũ, mà phương trình cấp hai cần hai nghiệm độc lập. Nghiệm thứ hai là $t\,e^{st}$. Hãy kiểm tra với $\ddot x + 2\gamma\dot x + \gamma^2 x = 0$, phương trình có nghiệm kép $s = -\gamma$. Lấy $x = t\,e^{-\gamma t}$, ta có $\dot x = (1 - \gamma t)\,e^{-\gamma t}$ và $\ddot x = (\gamma^2 t - 2\gamma)\,e^{-\gamma t}$. Khi đó tổng $\ddot x + 2\gamma \dot x + \gamma^2 x$ bằng $(\gamma^2 t - 2\gamma + 2\gamma - 2\gamma^2 t + \gamma^2 t)\,e^{-\gamma t} = 0$. Vậy
$$ x(t) = (C_1 + C_2\,t)\,e^{st} . $$ {#eq:sod-double-root}

## Nghiệm phức

Nếu $b^2 - 4ac < 0$, các nghiệm là một cặp phức $s = -\gamma \pm i\omega$ với $\gamma = b/(2a)$ và $\omega = \sqrt{4ac - b^2}/(2a)$. Một hàm mũ có số mũ phức trông như thế nào? Công thức Euler @eq:vec-euler cho $e^{(-\gamma + i\omega)t} = e^{-\gamma t}(\cos\omega t + i\sin\omega t)$. Vì các hệ số là số thực, phần thực và phần ảo của một nghiệm phức cũng là nghiệm, và gộp lại ta được
$$ x(t) = e^{-\gamma t}\,(A\cos\omega t + B\sin\omega t) . $$ {#eq:sod-complex-roots}
Đại lượng $x$ dao động bên trong đường bao $e^{-\gamma t}$. Phần ảo của nghiệm đặc trưng là tần số góc $\omega$ của dao động, còn phần thực quyết định đường bao giảm nhanh hay chậm. Với $b = 0$ thì không có tắt dần và dao động kéo dài mãi: $\ddot x + \omega^2 x = 0$ có nghiệm $x = A\cos\omega t + B\sin\omega t$.

Vì thế, nhìn vị trí của nghiệm đặc trưng trong mặt phẳng phức là bạn biết chuyển động diễn ra thế nào (@fig:sod-roots). Khoảng cách từ nghiệm tới trục ảo, tính về bên trái, là tốc độ tắt dần; độ cao so với trục thực là tần số góc. Nghiệm nằm bên phải trục ảo sẽ cho một chuyển động lớn dần lên, điều mà không lò xo hay mạch thụ động nào làm được.

::: figure fig:sod-roots {fig=f3-13-roots width=1 interactive=root-locus}
(a) Các nghiệm của $s^2 + 2\gamma s + \omega_0^2 = 0$ với $\omega_0 = \qty{1}{s^{-1}}$ trong mặt phẳng phức, cho $\gamma$ từ 0 đến \qty{2}{s^{-1}}. Khi $\gamma$ tăng từ không, cặp nghiệm đi từ $\pm i$ dọc theo đường tròn đơn vị (nét liền) tới $-1$. Ở đó hai nghiệm gặp nhau, rồi tách ra dọc theo trục thực (nét đứt). Các chấm là các nghiệm ứng với $\gamma = 0{,}25$, $1$ và \qty{1.5}{s^{-1}}. (b) Các nghiệm với $x(0) = 1$ và $\dot x(0) = 0$ cho cùng ba giá trị của $\gamma$: 0,25 (nét liền), 1 (nét đứt) và 1,5 (nét chấm).
:::

::: example ex:sod-complex (Hai giá trị ban đầu)
Giải $\ddot x + 4\dot x + 13x = 0$ với $x(0) = 1$ và $\dot x(0) = 0$. Tìm $x$ tại $t = 0{,}5$ và thời điểm đầu tiên mà $x = 0$, và kiểm tra bằng cách thay nghiệm trở lại phương trình.

*Ước lượng.* Dao động có $\omega^2 \approx 13$, nên $\omega$ nằm giữa 3 và 4, và một phần tư dao động mất khoảng $\pi/7 \approx 0{,}45$. Số hạng chứa $\dot x$ sẽ làm $x$ bằng không lần đầu muộn hơn thời điểm đó.

*Các nghiệm.* Phương trình đặc trưng là $s^2 + 4s + 13 = 0$, với $b^2 - 4ac = 16 - 52 = -36$, nên $s = -2 \pm 3i$: $\gamma = 2$ và $\omega = 3$.

*Các hằng số.* Theo @eq:sod-complex-roots, $x = e^{-2t}(A\cos 3t + B\sin 3t)$. Tại $t = 0$, $x = A = 1$. Đạo hàm là $\dot x = e^{-2t}\big((3B - 2A)\cos 3t - (3A + 2B)\sin 3t\big)$, nên $\dot x(0) = 3B - 2A = 0$ và $B = 2/3$:
$$ x(t) = e^{-2t}\left(\cos 3t + \tfrac{2}{3}\sin 3t\right) . $$

*Các giá trị.* Tại $t = 0{,}5$: $e^{-1} = 0{,}367879$, $\cos 1{,}5 = 0{,}070737$ và $\sin 1{,}5 = 0{,}997495$, nên $x = 0{,}367879 \times 0{,}735734 = 0{,}270661$. Lần đầu tiên $x$ bằng không là khi $\tan 3t = -3/2$ với $3t$ ở góc phần tư thứ hai: $3t = \pi - \arctan 1{,}5 = 2{,}158799$, nên $t = 0{,}719600$.

*Kiểm tra.* Với $A = 1$ và $B = 2/3$, đạo hàm là $\dot x = -\tfrac{13}{3}\,e^{-2t}\sin 3t$, và lấy đạo hàm thêm lần nữa, $\ddot x = e^{-2t}\big(\tfrac{26}{3}\sin 3t - 13\cos 3t\big)$. Khi đó $\ddot x + 4\dot x + 13x = e^{-2t}\big(\tfrac{26}{3} - \tfrac{52}{3} + \tfrac{26}{3}\big)\sin 3t + e^{-2t}(-13 + 13)\cos 3t = 0$. Thời điểm 0,72 muộn hơn một phần tư dao động $\pi/6 = 0{,}52$ của $\cos 3t$, như ước lượng đã nói.
:::

::: check chk:sod-constant-coefficients
1. Tìm các nghiệm của phương trình đặc trưng của $\ddot x + 6\dot x + 9x = 0$ và viết nghiệm tổng quát.
2. Phương trình $2\ddot x + \dot x + 3x = 0$ có loại nghiệm nào trong ba loại?
3. Chứng tỏ rằng $x = \cos 2t$ là nghiệm của $\ddot x + 4x = 0$, và tìm nghiệm với $x(0) = 0$ và $\dot x(0) = 1$.
4. Vì sao một phương trình cấp hai cần hai giá trị ban đầu?
:::

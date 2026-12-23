---
title: Đạo hàm thành phép nhân
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/02-lpl-derivatives.md
source_hash: "de777e96"
translator: agent
reviewed_by: ""
---

Vì sao phép biến đổi đáng công tính tích phân? Vì nó biến đạo hàm thành phép nhân với $s$. Khi đó phương trình vi phân trở thành phương trình đại số, và các giá trị ban đầu nằm sẵn bên trong. Mục này rút ra quy tắc ấy và dùng nó giải một phương trình bậc nhất và một phương trình bậc hai.

## Quy tắc

Lấy biến đổi của đạo hàm $f'$ rồi tích phân từng phần, như trong F3, Chương 3:
$$ \int_{0^-}^{\infty} f'(t)\,e^{-st}\,\mathrm{d}t = \Bigl[f(t)\,e^{-st}\Bigr]_{0^-}^{\infty} + s\int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t . $$
Ở nơi $F(s)$ tồn tại, tích $f\,e^{-st}$ tắt đi khi $t$ lớn, và dấu ngoặc chỉ còn lại $-f(0^-)$. Vậy
$$ \mathcal{L}\{f'\} = s\,F(s) - f(0^-) . $$ {#eq:lpl-derivative}
Đạo hàm theo thời gian là phép nhân với $s$ trong biến đổi, trừ đi giá trị ban đầu. Áp dụng quy tắc cho $f'$ thay cho $f$ để có đạo hàm bậc hai:
$$ \mathcal{L}\{f''\} = s^2 F(s) - s\,f(0^-) - f'(0^-) . $$ {#eq:lpl-second}
Mỗi đạo hàm mang thêm một lũy thừa của $s$ và một giá trị ban đầu. Các giá trị ban đầu là của hệ đứng yên trước $t = 0$, hoặc của hệ được thiết lập lúc ấy. Từ đây ta viết $f(0)$ thay cho $f(0^-)$.

So với quy tắc Fourier @eq:ftr-derivative, ở đó đạo hàm là phép nhân với $i\omega$ và không gì khác. Tích phân Fourier bắt đầu từ $-\infty$, nơi tín hiệu bằng không, nên không có điều kiện ban đầu nào xuất hiện. Tích phân Laplace bắt đầu tại $t = 0$, và trạng thái lúc ấy đi vào phần đại số.

## Phương trình bậc nhất

Tụ $C$ nạp qua điện trở $R$ từ nguồn $V_0$ được bật tại $t = 0$. Điện áp $v$ trên tụ tuân theo, như trong F3, Chương 12,
$$ \tau\,v' + v = V_0 , \qquad \tau = RC , $$
với $t > 0$, và điện áp ban đầu $v(0) = v_0$. Nguồn là hằng số, nên biến đổi là $V_0/s$. Theo @eq:lpl-derivative phương trình trở thành
$$ \tau\bigl(s\,V - v_0\bigr) + V = \frac{V_0}{s} . $$
Đây là đại số theo $V$, có sẵn điều kiện ban đầu bên trong. Giải ra $V$ và tách kết quả thành hai phân thức đơn giản:
$$ V(s) = \frac{V_0 + \tau s\,v_0}{s\,(1 + \tau s)} = \frac{V_0}{s} - \frac{V_0 - v_0}{s + 1/\tau} . $$ {#eq:lpl-rc}
Bảng đọc ngược từng phân thức: $1/s$ là hằng số $1$, còn $1/(s + 1/\tau)$ là sự tắt dần $e^{-t/\tau}$. Vậy $v(t) = V_0 - (V_0 - v_0)\,e^{-t/\tau}$.

@fig:lpl-two-ways đặt con đường này cạnh con đường của F3. Ở đó ta giải phương trình không kể điều kiện ban đầu và cộng thêm sự tắt dần tự do với hằng số chưa biết. Sau đó ta khớp hằng số với $v_0$. Phép biến đổi đi theo ba cạnh còn lại của hình vuông và không bao giờ gặp hằng số chưa biết.

::: figure fig:lpl-two-ways {fig=f4-05-two-ways width=1}
Hai cách tìm quá trình nạp tụ. Góc trên bên trái là phương trình $\tau v' + v = \qty{5}{V}$ với $v(0) = \qty{1}{V}$, góc trên bên phải là đáp số. Phép biến đổi đi xuống, giải ra $V$ bằng đại số dọc cạnh dưới, rồi đi lên lại nhờ bảng. Mũi tên nét đứt dọc cạnh trên là con đường của F3: giải theo thời gian, rồi khớp điều kiện ban đầu.
:::

::: example ex:lpl-rc-charge (Nạp tụ bằng phép biến đổi)
Tụ \qty{1.0}{\mu F} đang giữ \qty{1.0}{V}. Tại $t = 0$, khóa nối nó qua \qty{10}{k\Omega} tới nguồn \qty{5.0}{V}. Tìm $v(t)$, điện áp sau một hằng số thời gian, và thời điểm điện áp đạt \qty{4.0}{V}.

*Ước lượng.* Hằng số thời gian là $\tau = RC = \qty{10}{k\Omega} \times \qty{1.0}{\mu F} = \qty{10}{ms}$. Khoảng cách cần lấp là \qty{4}{V}. Sau một hằng số thời gian, phần $1 - 1/e \approx 0{,}63$ của khoảng ấy đã được lấp, nên $v(\tau)$ phải gần $1 + 2{,}5 = \qty{3.5}{V}$.

*Lời giải.* Với $V_0 = \qty{5.0}{V}$ và $v_0 = \qty{1.0}{V}$, @eq:lpl-rc cho
$$ V(s) = \frac{\qty{5}{V}}{s} - \frac{\qty{4}{V}}{s + 1/\tau} , $$
nên $v(t) = \qty{5}{V} - \qty{4}{V}\,e^{-t/\tau}$. Sau một hằng số thời gian, $v(\tau) = 5 - 4/e = \qty{3.5285}{V}$. Điện áp đạt \qty{4.0}{V} khi $e^{-t/\tau} = 1/4$, tức tại $t = \tau\ln 4 = \qty{13.863}{ms}$ (@fig:lpl-rc-charge).

*Kiểm tra.* Tại $t = 0$ công thức cho \qty{1}{V}, khớp điều kiện ban đầu, còn khi $t$ lớn nó cho \qty{5}{V}, đúng điện áp nguồn. Trong phương trình, $\tau v' = \qty{4}{V}\,e^{-t/\tau} = \qty{5}{V} - v$, như phải thế. Đơn vị cũng khớp: $V(s)$ tính bằng $\unit{V.s}$, vì $1/s$ là thời gian.
:::

::: figure fig:lpl-rc-charge {fig=f4-05-rc-charge width=1}
Tụ của @ex:lpl-rc-charge, với $\tau = \qty{10}{ms}$. Điện áp $v = 5 - 4e^{-t/\tau}$ tính bằng vôn (màu nhấn) bắt đầu từ \qty{1}{V} và vượt \qty{4.0}{V} lúc \qty{13.9}{ms} (chấm). Đường nạp từ \qty{0}{V} (nét đứt) tăng theo cùng cách, thấp hơn $e^{-t/\tau}$ vôn. Cả hai tiến về mức \qty{5}{V} (nét chấm).
:::

## Phương trình bậc hai

Đạo hàm bậc hai thay đổi điều gì? Lấy mạch điện ở đầu chương và bỏ nguồn: $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$ mắc thành vòng. Tại $t = 0$ tụ giữ $v_0$, còn dòng điện là $i_0$. Các điện áp quanh vòng cộng lại bằng không, và $i = C v'$, nên
$$ v'' + 2\alpha\,v' + \omega_0^2\,v = 0 , \qquad \alpha = \frac{R}{2L} , \qquad \omega_0^2 = \frac{1}{LC} . $$ {#eq:lpl-rlc}
Ở đây $\alpha = \qty{1000}{s^{-1}}$ và $\omega_0^2 = \qty{1e7}{s^{-2}}$. Độ dốc ban đầu là $v'(0) = i_0/C$. Theo @eq:lpl-second và @eq:lpl-derivative phương trình trở thành
$$ s^2 V - s\,v_0 - v'(0) + 2\alpha\bigl(s\,V - v_0\bigr) + \omega_0^2 V = 0 , $$
và do đó
$$ V(s) = \frac{(s + 2\alpha)\,v_0 + v'(0)}{s^2 + 2\alpha s + \omega_0^2} . $$ {#eq:lpl-free}
Mẫu số là $(s + \alpha)^2 + \omega_\mathrm{d}^2$, với $\omega_\mathrm{d}^2 = \omega_0^2 - \alpha^2$, nên $\omega_\mathrm{d} = \qty{3000}{s^{-1}}$. Viết tử số thành $(s + \alpha)\,v_0 + \bigl(\alpha v_0 + v'(0)\bigr)$. Khi đó các dòng tắt dần của bảng cho
$$ v(t) = e^{-\alpha t}\Bigl[v_0\cos\omega_\mathrm{d}t + \frac{\alpha v_0 + v'(0)}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\Bigr] . $$
Từ $v_0 = \qty{5}{V}$ và không có dòng điện, kết quả là $\qty{5}{V}\,e^{-\alpha t}\bigl(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t\bigr)$. Từ tụ rỗng với $i_0 = \qty{10}{mA}$, độ dốc là $v'(0) = \qty{1e4}{V/s}$. Khi đó đáp số là $\qty{3.3333}{V}\,e^{-\alpha t}\sin\omega_\mathrm{d}t$.

@fig:lpl-initial vẽ cả hai và tổng của chúng. Đáp số tuyến tính theo các giá trị ban đầu, nên hai điều kiện ban đầu cộng lại cho tổng hai đáp số. Điều kiện ban đầu chỉ quyết định tử số của @eq:lpl-free. Mẫu số thuộc về mạch, và các điểm $-\alpha \pm i\omega_\mathrm{d}$ nơi nó triệt tiêu cũng vậy. Với mọi điều kiện ban đầu, mạch dao động cùng tần số và tắt cùng tốc độ.

::: figure fig:lpl-initial {fig=f4-05-initial width=1}
Dao động tự do của mạch ở đầu chương từ ba điều kiện ban đầu. Đó là \qty{5}{V} và không có dòng (nét liền), tụ rỗng với dòng \qty{10}{mA} (nét đứt), và cả hai cùng lúc (màu nhấn). Đường cuối là tổng của hai đường kia. Cả ba dao động ở $\omega_\mathrm{d} = \qty{3000}{s^{-1}}$ và tắt dần theo $e^{-\alpha t}$.
:::

::: check chk:lpl-derivatives
1. Thử @eq:lpl-derivative với $f = \cos 2t$: tính $s F(s) - f(0)$ và so với biến đổi của $f' = -2\sin 2t$.
2. Giải $y' + 3y = 0$ với $y(0) = 2$ bằng phép biến đổi.
3. Trong @ex:lpl-rc-charge, số hạng nào của $V(s)$ mang điều kiện ban đầu, và $V(s)$ bằng bao nhiêu với tụ bắt đầu rỗng?
:::

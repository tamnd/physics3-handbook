---
title: Gần vị trí cân bằng
source: content/F3-mathematical-methods-for-physics-i/02-series/06-ser-equilibrium.md
source_hash: "6c877e84"
translator: agent
reviewed_by: ""
---

Đẩy nhẹ một viên bi nằm trong bát, nó sẽ lăn qua lăn lại quanh đáy. Con lắc, hai nguyên tử trong một phân tử hay cây cầu trong gió cũng vậy: tất cả đều có một vị trí cân bằng bền và dao động quanh đó. Lực thì khác nhau, nhưng gần vị trí cân bằng, chuyển động lại giống nhau. Lí do nằm ở chuỗi Taylor của thế năng.

## Parabol ở đáy

Xét một vật chuyển động dọc theo tọa độ $x$, có thế năng $U(x)$ đạt cực tiểu tại $x_0$. Khai triển $U$ quanh cực tiểu bằng @eq:ser-taylor:
$$ U(x) = U(x_0) + U'(x_0)\,(x - x_0) + \frac12 U''(x_0)\,(x - x_0)^2 + \frac16 U'''(x_0)\,(x - x_0)^3 + \dots $$
Tại một cực tiểu, hệ số góc bằng không, $U'(x_0) = 0$, nên không có số hạng bậc nhất. Số hạng đầu tiên thay đổi theo $x$ là parabol. Ở sát cực tiểu, $x - x_0$ nhỏ và số hạng bậc ba nhỏ so với parabol, nên
$$ U(x) \approx U(x_0) + \frac12 k\,(x - x_0)^2 , \qquad k = U''(x_0) . $$ {#eq:ser-harmonic}
Lực là $F = -\mathrm{d}U/\mathrm{d}x = -k(x - x_0)$, đúng như lực của lò xo, và một vật khối lượng $m$ gắn với lò xo đó dao động với tần số góc
$$ \omega = \sqrt{\frac{k}{m}} = \sqrt{\frac{U''(x_0)}{m}} . $$ {#eq:ser-omega}
Đây là **gần đúng điều hòa**: gần một cực tiểu, thay thế năng bằng parabol trong chuỗi Taylor của nó, và chuyển động trở thành dao động điều hòa với tần số của @eq:ser-omega. Độ cong của thế năng ở đáy quyết định tần số. Với các dao động nhỏ, những đặc điểm khác của thế năng không ảnh hưởng gì.

@fig:ser-parabola-minimum minh họa ý này. Khi năng lượng thấp, vật chỉ ở quanh đáy giếng thế, nơi parabol khớp tốt, và tần số là $\omega$. Khi năng lượng cao hơn, vật ra đến chỗ hai đường cong tách nhau, và tần số thay đổi theo biên độ. Đó chính là điều ta đã xét ở @sec:ser-pendulum.

::: figure fig:ser-parabola-minimum {fig=f3-02-parabola-minimum width=0.85 interactive=parabola-minimum}
Thế năng $U(x)$ có cực tiểu tại $x_0$ (nét liền) và parabol $U(x_0) + \tfrac12 k(x - x_0)^2$ (nét đứt). Hai đường cong trùng nhau gần đáy và tách ra ở xa hơn. Một đường nằm ngang đánh dấu một năng lượng $E$; dải tô màu là miền chuyển động, nơi parabol là một mô hình tốt khi năng lượng thấp. Trên trang web, bạn nâng $E$ lên bằng thanh trượt và đọc ở ô hiển thị tần số tính từ thế năng chính xác và từ parabol.
:::

## Lại là con lắc

Với một con lắc, tọa độ là góc $\theta$, và thế năng là $U = mgL(1 - \cos\theta)$. Chuỗi của hàm côsin, @eq:ser-cos, cho
$$ U = mgL\left(\frac{\theta^2}{2} - \frac{\theta^4}{24} + \dots\right) . $$ {#eq:ser-pendulum-potential}
Parabol là $\tfrac12 mgL\,\theta^2$. Mômen quán tính $mL^2$ đóng vai trò của khối lượng, nên tần số là $\omega = \sqrt{mgL/(mL^2)} = \sqrt{g/L}$, và chu kì là $T_0 = 2\pi\sqrt{L/g}$. Quy tắc góc nhỏ của con lắc chính là gần đúng điều hòa.

Số hạng $-\theta^4/24$ làm cho giếng thế thực thấp hơn parabol (@fig:ser-pendulum-potential). Ở các góc lớn, lực kéo về yếu hơn lực lò xo, nên con lắc mất nhiều thời gian hơn để quay lại, và chu kì tăng theo biên độ. Tại $90^\circ$, parabol cho $U/(mgL)$ bằng $\pi^2/8 = 1{,}234$, trong khi giá trị thực là 1. Đó là chu kì dài ở @sec:ser-pendulum, nhìn từ phía thế năng.

::: figure fig:ser-pendulum-potential {fig=f3-02-pendulum-potential width=0.85}
Thế năng của một con lắc, $U/(mgL) = 1 - \cos\theta$ (nét liền), và parabol $\theta^2/2$ (nét đứt), với $\theta$ từ $-180^\circ$ đến $180^\circ$. Ở các góc lớn, giếng thế thực thấp hơn parabol, nên lực kéo về yếu hơn và chu kì dài hơn. Tại $90^\circ$, parabol cao hơn 23 phần trăm (màu nhấn).
:::

## Một viên bi trong một cái bát

Một hạt nhỏ trượt không ma sát trong một cái bát tròn bán kính $R$. Khi cách đáy một khoảng $x$ theo phương ngang, hạt ở độ cao $y = R - \sqrt{R^2 - x^2}$. Với chuỗi nhị thức và tham số nhỏ $x/R$:
$$ y = R\left(1 - \sqrt{1 - x^2/R^2}\right) \approx \frac{x^2}{2R} . $$
Thế năng là $mgy \approx \tfrac12 (mg/R)\,x^2$, nên $k = mg/R$, $\omega = \sqrt{g/R}$, và chu kì là $2\pi\sqrt{R/g}$: chu kì của một con lắc chiều dài $R$. Với bát có $R = \qty{0.10}{m}$, chu kì là \qty{0.63}{s}. Viên bi lăn chứ không trượt thì chậm hơn, vì một phần năng lượng chuyển vào chuyển động quay. Với quả cầu đặc, chu kì là $2\pi\sqrt{7R/(5g)} = \qty{0.75}{s}$. Quay phim bằng điện thoại ở 240 khung hình mỗi giây, bạn phân biệt được hai trường hợp. Hãy thử với một cái bát trộn salad.

## Hai nguyên tử argon

M1, Chương 6 mô hình hóa lực giữa hai nguyên tử argon bằng thế Lennard-Jones,
$$ U(r) = 4U_0\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right] , $$ {#eq:ser-lennard-jones}
trong đó $r$ là khoảng cách giữa hai nguyên tử, $U_0$ là độ sâu của giếng thế và $\sigma$ là khoảng cách tại đó $U = 0$ (@fig:ser-lennard-jones). M1 kí hiệu độ sâu là $\varepsilon$; chương này dành $\varepsilon$ cho tham số nhỏ. Với argon, $U_0/k_B = \qty{120}{K}$ và $\sigma = \qty{0.34}{nm}$ [@rahman1964]. Từ gần đúng điều hòa, ta tìm được tần số dao động của cặp nguyên tử.

::: example ex:ser-argon-spring (Lò xo giữa hai nguyên tử argon)
Tìm độ cứng của thế Lennard-Jones tại cực tiểu, và tần số góc của một cặp nguyên tử argon.

*Cực tiểu.* Đặt $U'(r) = 0$: $12\sigma^{12}/r^{13} = 6\sigma^6/r^7$, nên $r_0 = 2^{1/6}\sigma = \qty{0.382}{nm}$, và $U(r_0) = -U_0$.

*Độ cong.* Lấy đạo hàm hai lần và thay $r_0$ vào: $U''(r_0) = 72U_0/(2^{1/3}\sigma^2) = 57{,}1\,U_0/\sigma^2$. Với $U_0 = \qty{1.66e-21}{J}$ và $\sigma = \qty{0.34}{nm}$, $k = 57{,}1 \times \qty{1.66e-21}{J}/(\qty{0.34e-9}{m})^2 = \qty{0.82}{N/m}$.

*Tần số.* Hai nguyên tử chuyển động ngược nhau, nên khối lượng trong @eq:ser-omega là khối lượng rút gọn, bằng nửa khối lượng của một nguyên tử: $\mu = \qty{3.32e-26}{kg}$. Khi đó $\omega = \sqrt{k/\mu} = \qty{5.0e12}{rad/s}$, đúng là giá trị của M1, Chương 6. Chu kì vào khoảng \qty{1.3}{ps}.

*Kiểm tra.* Dao động có đủ nhỏ để dùng parabol không? Năng lượng thấp nhất mà cơ học lượng tử cho phép là $\tfrac12\hbar\omega = \qty{2.6e-22}{J}$ trên đáy, bằng 16 phần trăm độ sâu $U_0$. Vậy ngay cả khi ở trạng thái thấp nhất, cặp nguyên tử cũng không nằm gần đáy giếng thế. Tần số điều hòa chỉ đúng đến vài chục phần trăm, không hơn. Một phân tử cứng như $\mathrm{N_2}$ nằm sát đáy giếng thế hơn nhiều.
:::

::: figure fig:ser-lennard-jones {fig=f3-02-lennard-jones width=0.85}
Thế Lennard-Jones $U/U_0$ theo $r/\sigma$ từ 0,95 đến 2,5 (nét liền), và parabol tại cực tiểu $r_0 = 2^{1/6}\sigma$ (nét đứt). Đường nằm ngang (màu nhấn) là năng lượng lượng tử thấp nhất của một cặp argon, cao hơn đáy $0{,}16\,U_0$. Giếng thế không đối xứng: nó dốc ở phía trong và rộng ở phía ngoài.
:::

## Khi nào phép gần đúng không dùng được

Gần đúng điều hòa cần hai điều. Số hạng bậc ba hoặc bậc bốn phải nhỏ trong miền chuyển động, và vì thế biên độ bị giới hạn, như ta đã thấy ở con lắc. Và $U''(x_0)$ phải khác không. Nếu đáy giếng thế phẳng, như với $U = cx^4$, thì không có parabol. Khi đó chu kì phụ thuộc vào biên độ ngay cả với các dao động nhỏ nhất (@exr:ser-quartic-well). Phép gần đúng cũng cần một cực tiểu. Tại một cực đại, $U''(x_0) < 0$, và $\omega$ tính theo @eq:ser-omega là số ảo. Vật rời xa vị trí cân bằng với tốc độ tăng như $e^{\lvert\omega\rvert t}$, giống cây bút chì dựng trên đầu nhọn.

::: check chk:ser-equilibrium
1. Một vật khối lượng $m$ chuyển động trong thế năng $U(x) = -U_0/(1 + x^2/a^2)$, với $U_0 > 0$. Tìm tần số của các dao động nhỏ quanh $x = 0$.
2. Tìm chu kì của một hạt nhỏ trong một cái bát có $R = \qty{0.20}{m}$.
3. Một vật treo trên một lò xo thẳng đứng có độ cứng $k$. Do trọng lực, thế năng có thêm số hạng $-mgx$, với $x$ tính theo chiều đi xuống. Chứng tỏ rằng tần số của các dao động nhỏ vẫn là $\sqrt{k/m}$.
:::

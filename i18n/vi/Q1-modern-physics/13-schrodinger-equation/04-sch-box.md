---
title: Hạt trong hộp thế
source: content/Q1-modern-physics/13-schrodinger-equation/04-sch-box.md
source_hash: "ad189d59"
translator: agent
reviewed_by: ""
---

Cách đơn giản nhất để giữ một hạt là đặt nó trong một hộp có những bức tường mà hạt không vào được. Hộp là một mô hình, không phải một vật thật, nhưng Mục 6 sẽ tìm thấy nó bên trong các chất màu và các hạt bán dẫn. Mục này giải trọn vẹn bài toán, bằng phương trình của Mục 3 và các điều kiện tại bức tường.

## Giếng thế vô hạn

Cho $U = 0$ với $0 < x < L$, và cho $U$ vô hạn ở bên ngoài, @fig:sch-box-levels. Một hạt trong giếng này là một **hạt trong hộp thế**. Bên ngoài hộp $\psi = 0$. Bên trong, @eq:sch-tise với $U = 0$ có dạng
$$
\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -k^2\psi, \qquad k = \frac{\sqrt{2mE}}{\hbar}.
$$ {#eq:sch-box-ode}
Đây là phương trình của dao động tử điều hoà, trong đó vị trí đóng vai trò của thời gian (@sec:sho-solution). Với $E > 0$, nghiệm của nó là $\psi = A\sin kx + B\cos kx$ (math3:N1, Chương 17). Với $E \leq 0$, nghiệm là đường thẳng hoặc hàm mũ, và không nghiệm nào bằng không ở cả hai bức tường trừ khi nó bằng không ở mọi nơi.

Hai bức tường cho hai điều kiện. Từ $\psi(0) = 0$ suy ra $B = 0$. Từ $\psi(L) = 0$ suy ra $A\sin kL = 0$. Chọn $A = 0$ thì không còn hạt nào, nên $\sin kL = 0$, và $kL = n\pi$ với $n$ là số nguyên. Giữa hai bức tường vừa khít một số nguyên nửa bước sóng, như trên một sợi dây có hai đầu cố định (@sec:stw-string-modes). Số $n = 0$ lại cho $\psi = 0$, còn một $n$ âm cho cùng trạng thái với $-n$ nhưng đổi dấu, nên không phải trạng thái mới.

::: theorem thm:sch-box (Các trạng thái của một hộp) {lean="none: a target of the Lean list of Q1 that is not written yet"}
Một hạt khối lượng $m$ trong một hộp bề rộng $L$ có các trạng thái dừng
$$
\psi_n(x) = \sqrt{\frac{2}{L}}\,\sin\frac{n\pi x}{L} \quad (0 \leq x \leq L), \qquad n = 1, 2, 3, \ldots,
$$ {#eq:sch-box-psi}
với $\psi_n = 0$ ở bên ngoài, và các năng lượng
$$
E_n = \frac{n^2h^2}{8mL^2} = \frac{n^2\pi^2\hbar^2}{2mL^2}.
$$ {#eq:sch-box-energy}
Mỗi $\psi_n$ đã được chuẩn hoá, và hai trạng thái có số khác nhau thì trực giao: $\int_0^L\psi_m\psi_n\,\mathrm{d}x = 0$ với $m \neq n$.
:::

Năng lượng suy ra từ $k = n\pi/L$ và $E = \hbar^2k^2/(2m)$. Để chuẩn hoá, viết $\sin^2\theta = (1 - \cos 2\theta)/2$. Hàm côsin chạy qua một số nguyên chu kì giữa $0$ và $L$, nên tích phân của nó bằng không, và $\int_0^L\sin^2(n\pi x/L)\,\mathrm{d}x = L/2$ (math3:N1, Chương 11). Khi đó $A^2L/2 = 1$ cho $A = \sqrt{2/L}$. Để chứng tỏ tính trực giao, dùng $\sin a\sin b = \frac{1}{2}[\cos(a - b) - \cos(a + b)]$, và khi $m \neq n$ cả hai hàm côsin lại chạy qua một số nguyên chu kì.

::: figure fig:sch-box-levels {fig=q1-13-box-levels width=0.8}
Bốn trạng thái đầu tiên của một hạt trong hộp thế. Mỗi sóng $\psi_n$ được vẽ trên đường của năng lượng $E_n = n^2E_1$ của nó, với thang đo riêng. Trạng thái $n$ chứa $n$ nửa bước sóng và có $n - 1$ nút bên trong hộp.
:::

## Năng lượng, nút và năng lượng điểm không

Năng lượng tăng theo $n^2$: $E_2 = 4E_1$, $E_3 = 9E_1$, và cứ thế, @fig:sch-box-levels. Khoảng cách giữa hai mức liền nhau, $E_{n+1} - E_n = (2n + 1)E_1$, tăng theo $n$. Trạng thái $\psi_n$ có $n - 1$ nút bên trong hộp, những chỗ hàm bằng không. Nhiều nút hơn nghĩa là bước sóng ngắn hơn, uốn nhiều hơn, và do đó động năng lớn hơn.

Năng lượng tỉ lệ với $1/L^2$. Thu hộp lại còn một nửa, mọi mức đều cao gấp bốn. Năng lượng cũng tỉ lệ với $1/m$, nên một proton trong cùng hộp có các mức thấp hơn của electron 1836 lần. Một hạt nhẹ trong một hộp nhỏ có khoảng cách mức rộng nhất.

::: example ex:sch-box-electron (Một electron trong hộp)
Tìm năng lượng thấp nhất của một electron trong hộp bề rộng $\qty{1.0}{nm}$ và trong hộp bề rộng $\qty{0.10}{nm}$. Tìm bước sóng của photon mà electron trong hộp rộng hơn phát ra khi nó rơi từ $n = 2$ xuống $n = 1$.

Theo @eq:sch-box-energy,
$$
E_1 = \frac{h^2}{8m_\mathrm{e}L^2} = \frac{(\qty{6.626e-34}{J.s})^2}{8 \times \qty{9.109e-31}{kg} \times (\qty{1.0e-9}{m})^2} = \qty{6.025e-20}{J} = \qty{0.376}{eV}.
$$
Hộp $\qty{0.10}{nm}$ hẹp hơn mười lần, nên năng lượng thấp nhất của nó cao hơn một trăm lần, bằng $\qty{37.6}{eV}$. Đó là bậc độ lớn của năng lượng các electron trong nguyên tử, chẳng hạn $\qty{13.6}{eV}$ cần để giải phóng electron của hiđrô. Một nguyên tử giữ các electron của nó trong một khoảng không gian cỡ bề rộng ấy.

Photon mang năng lượng $E_2 - E_1 = 3E_1 = \qty{1.128}{eV}$. Bước sóng của nó là $hc/(E_2 - E_1) = \qty{1099}{nm}$, trong vùng hồng ngoại gần. Một hộp $\qty{1}{nm}$ với một electron không cho màu nhìn thấy được. Mục 6 sẽ tìm thấy màu nhìn thấy được trong những hộp chứa nhiều electron.
:::

Năng lượng thấp nhất $E_1$ không bằng không. Một hạt trong hộp thế không bao giờ đứng yên. Một trạng thái có $E = 0$ cần $k = 0$ và một đường thẳng cho $\psi$, mà các bức tường buộc đường thẳng ấy bằng không ở mọi nơi. Năng lượng nhỏ nhất này là năng lượng điểm không của hộp, mà Chương 12 đã gặp ở một lò xo (@sec:wpk-estimates).

Hệ thức bất định cũng cho kết quả phù hợp. Ở trạng thái $\psi_1$ toàn bộ năng lượng là động năng, nên trung bình của $p_x^2$ là $2mE_1 = (\pi\hbar/L)^2$. Trung bình của $p_x$ bằng không, vì sóng không ưu tiên hướng nào. Vậy $\Delta p_x = \pi\hbar/L$. Với $\Delta x = 0{,}181\,L$ từ @exr:sch-box-widths, tích bằng $0{,}568\,\hbar$, lớn hơn cận $\hbar/2$ của @eq:wpk-heisenberg.

::: example ex:sch-neutron-nucleus (Một neutron trong hạt nhân)
Coi một neutron trong hạt nhân như một hạt trong hộp bề rộng $\qty{10}{fm}$. Tìm năng lượng điểm không của nó.

Với $m_\mathrm{n} = \qty{1.675e-27}{kg}$,
$$
E_1 = \frac{h^2}{8m_\mathrm{n}L^2} = \frac{(\qty{6.626e-34}{J.s})^2}{8 \times \qty{1.675e-27}{kg} \times (\qty{1.0e-14}{m})^2} = \qty{3.277e-13}{J} = \qty{2.05}{MeV}.
$$
Mô hình hộp còn thô: hạt nhân có ba chiều và không có tường sắc nét. Dù vậy, đáp số có bậc độ lớn của năng lượng hạt nhân, vài megaêlectronvôn, như năng lượng liên kết khoảng $\qty{8}{MeV}$ cho mỗi nuclôn trong @fig:rth-binding. Hộp hẹp hơn nguyên tử $10^4$ lần, điều đó nâng mức lên $10^8$ lần, và hạt nặng hơn lấy lại một thừa số 1836. Vậy mức này cao khoảng $5 \times 10^4$ lần mức của một electron trong hộp cỡ nguyên tử.
:::

## Nơi tìm thấy hạt

Ở trạng thái $\psi_n$, mật độ là $|\psi_n|^2 = (2/L)\sin^2(n\pi x/L)$, @fig:sch-box-density. Ở trạng thái thấp nhất, mật độ lớn nhất ở giữa và bằng không tại các bức tường. Một viên bi cổ điển nảy qua lại giữa hai bức tường với tốc độ không đổi ở lại những quãng dài bằng nhau trong những thời gian bằng nhau, nên mật độ của nó bằng $1/L$ ở mọi nơi.

::: figure fig:sch-box-density {fig=q1-13-box-density width=1}
Mật độ $|\psi_n|^2$ với $n = 1$, 2 và 10, so với mật độ cổ điển $1/L$ (nét đứt). Mỗi bướu cao $2/L$. Khi $n$ lớn, các bướu sát nhau đến mức một máy dò bất kì có kích thước hữu hạn đều lấy trung bình trên nhiều bướu, và thấy mật độ cổ điển.
:::

::: example ex:sch-middle-third (Một phần ba ở giữa hộp)
Tìm xác suất tìm thấy hạt trong một phần ba ở giữa hộp, $L/3 < x < 2L/3$, ở các trạng thái $n = 1$ và $n = 2$.

Theo @eq:sch-interval với $\sin^2\theta = (1 - \cos 2\theta)/2$,
$$
P_n = \frac{2}{L}\int_{L/3}^{2L/3}\sin^2\frac{n\pi x}{L}\,\mathrm{d}x = \frac{1}{3} - \frac{1}{2n\pi}\left[\sin\frac{4n\pi}{3} - \sin\frac{2n\pi}{3}\right].
$$
Với $n = 1$, biểu thức trong ngoặc bằng $-\sqrt{3}$, nên $P_1 = 1/3 + \sqrt{3}/(2\pi) = 0{,}609$. Với $n = 2$, nó bằng $+\sqrt{3}$, nên $P_2 = 1/3 - \sqrt{3}/(4\pi) = 0{,}196$. Viên bi cổ điển cho $1/3$. Trạng thái thấp nhất dồn hạt vào giữa, còn trạng thái $n = 2$ có nút ở đó.
:::

Một hạt ở trạng thái $\psi_2$ được tìm thấy ở cả hai phía của nút tại $L/2$, và không bao giờ ở chính nút. Nó không cần đi qua nút để sang được phía bên kia. Hàm sóng cho xác suất tìm thấy hạt ở từng chỗ, chứ không cho một đường đi giữa các chỗ ấy.

## Tổng của hai trạng thái thì chuyển động

Mỗi trạng thái dừng có một mật độ đứng yên. Thế nhưng một hạt trong hộp vẫn có thể chuyển động. Lấy tổng của hai trạng thái thấp nhất, cùng với các thừa số thời gian của chúng:
$$
\Psi(x, t) = \frac{1}{\sqrt{2}}\left(\psi_1(x)\,e^{-iE_1t/\hbar} + \psi_2(x)\,e^{-iE_2t/\hbar}\right).
$$ {#eq:sch-two-states}
Nhờ tính tuyến tính nó là nghiệm của phương trình, và nhờ tính trực giao trong @thm:sch-box nó đã được chuẩn hoá. Các trạng thái là hàm thực, nên
$$
|\Psi(x, t)|^2 = \frac{1}{2}\psi_1^2 + \frac{1}{2}\psi_2^2 + \psi_1\psi_2\cos\frac{(E_2 - E_1)t}{\hbar}.
$$ {#eq:sch-two-density}
Số hạng cuối dao động với chu kì $T = h/(E_2 - E_1)$. Mật độ dồn từ nửa trái sang nửa phải rồi trở lại, @fig:sch-box-sloshing. Vị trí trung bình, theo @eq:sch-mean, là
$$
\langle x\rangle = \frac{L}{2} - \frac{16L}{9\pi^2}\cos\frac{(E_2 - E_1)t}{\hbar},
$$ {#eq:sch-two-mean}
dao động giữa $0{,}32\,L$ và $0{,}68\,L$.

::: figure fig:sch-box-sloshing {fig=q1-13-box-sloshing width=1 interactive=sch-states}
Mật độ của tổng @eq:sch-two-states của hai trạng thái thấp nhất ở năm thời điểm trong một chu kì $T = h/(E_2 - E_1)$. Chấm tròn đánh dấu vị trí trung bình @eq:sch-two-mean. Mật độ dao động từ trái sang phải rồi trở lại, và sau một chu kì thì lặp lại.
:::

Với một electron trong hộp $\qty{1.0}{nm}$, $E_2 - E_1 = \qty{1.128}{eV}$ và $T = \qty{3.67}{fs}$. Điện tích dao động với tần số $(E_2 - E_1)/h$, đúng bằng tần số của photon phát ra khi electron chuyển từ $n = 2$ xuống $n = 1$. Quy tắc tần số ánh sáng của Bohr ở đây có được một hình ảnh: điện tích dao động với tần số nào thì bức xạ ở tần số ấy. Q2 sẽ đi tiếp theo hướng này.

## Giới hạn cổ điển

Các mức của một hộp tách rời nhau. Vậy vì sao một viên bi trong hộp không chuyển động theo từng bậc? Lấy một hạt cườm $\qty{1.0}{g}$ trong một hộp rộng $\qty{1.0}{cm}$, chuyển động với tốc độ $\qty{1.0}{cm/s}$. Năng lượng của nó là $\frac{1}{2}mv^2 = \qty{5.0e-8}{J}$. Theo @eq:sch-box-energy, mức thấp nhất của nó là $E_1 = \qty{5.5e-61}{J}$, nên nó ở mức $n = \sqrt{E/E_1} = 3{,}0 \times 10^{26}$.

Hai mức liền nhau khác nhau một phần $(2n + 1)/n^2 \approx 2/n$ của năng lượng, ở đây là $7 \times 10^{-27}$. Không cân hay đồng hồ nào thấy được một bậc như vậy. Mật độ $|\psi_n|^2$ có $n$ bướu, mỗi bướu rộng $\qty{3e-29}{m}$, nhỏ hơn rất xa kích thước của một hạt nhân. Mọi máy dò thật đều lấy trung bình trên vô số bướu và thấy mật độ cổ điển phẳng của @fig:sch-box-density. Đây là nguyên lí tương ứng của Chương 8 thể hiện trong một hộp. Ở các số lượng tử lớn, kết quả lượng tử chuyển thành kết quả cổ điển.

::: check chk:sch-box
1. Một hộp được làm rộng gấp ba. $E_1$ thay đổi bao nhiêu lần?
2. $\psi_5$ có bao nhiêu nút bên trong hộp?
3. $E_3 - E_2$ bằng bao nhiêu đơn vị $E_1$?
:::

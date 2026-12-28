---
title: Các trục của một hệ quy chiếu chuyển động
source: content/R1-special-relativity/05-spacetime-diagrams/02-std-moving-axes.md
source_hash: "5c99a510"
translator: agent
reviewed_by: ""
---

Giản đồ của @sec:std-world-lines dùng thước và đồng hồ của một hệ quy chiếu, $S$. Một hệ quy chiếu $S'$ chuyển động dọc theo trục $x$ với tốc độ $v$ có thước và đồng hồ riêng của nó. Những người quan sát trong đó gán cho mỗi sự kiện các tọa độ $x'$ và $ct'$ của @eq:lrt-boost. Cả hai bộ tọa độ cùng mô tả những sự kiện ấy, nên chúng có chỗ trên cùng một tờ giấy. Mục này tìm xem các trục của $S'$ nằm ở đâu trên giản đồ của $S$, và các vạch chia trên chúng cách nhau bao xa.

## Hai trục của $S'$

Mỗi trục của một hệ quy chiếu là một đường sự kiện. Trục thời gian của $S'$ chứa các sự kiện có $x' = 0$, còn trục không gian của nó chứa các sự kiện có $ct' = 0$. Cả hai đường đều suy ra từ phép biến đổi.

::: derivation der:std-axes (Các trục của $S'$ trên giản đồ của $S$)
*Trục thời gian.* Các sự kiện có $x' = 0$ là các sự kiện tại gốc $O'$ của $S'$. Chúng tạo thành đường vũ trụ của $O'$, điểm chuyển động với tốc độ $v$ và đi qua gốc của $S$ tại thời điểm không. Với $\beta = v/c$, dòng không gian của @eq:lrt-boost có dạng $x' = \gamma(x - \beta\,ct)$. Nó bằng không khi $x = \beta\,ct$.

*Trục không gian.* Các sự kiện có $ct' = 0$ xảy ra tại thời điểm không của $S'$. Dòng thời gian của @eq:lrt-boost, nhân với $c$, có dạng $ct' = \gamma(ct - \beta x)$. Nó bằng không khi $ct = \beta x$.

*Các góc.* Đường $x = \beta\,ct$ nghiêng khỏi trục $ct$ một góc $\theta$ với $\tan\theta = \beta$. Đường $ct = \beta x$ nâng lên khỏi trục $x$ đúng một góc như vậy. Vậy trên giản đồ của $S$, các trục của $S'$ là

$$
ct' \text{ (trục):}\ x = \beta\,ct , \qquad x' \text{ (trục):}\ ct = \beta x , \qquad \tan\theta = \beta .
$$ {#eq:std-axes}
:::

Hai trục của $S'$ quay về phía nhau, giống hai lưỡi kéo đang khép lại (@fig:std-axes). Tia sáng $x = ct$ nằm chính giữa chúng. Ở $0{,}6c$, mỗi trục quay một góc $\arctan 0{,}6 = 31{,}0^\circ$, và hai trục của $S'$ hợp với nhau một góc $90^\circ - 2 \times 31{,}0^\circ = 28{,}1^\circ$. Ở $0{,}9c$, chúng hợp với nhau một góc $6{,}0^\circ$. Khi $\beta$ tiến tới 1, cả hai trục gập dần vào tia sáng. Với một hệ quy chiếu chuyển động về phía $-x$, $\beta$ âm, và các trục quay về phía tia sáng kia, $x = -ct$.

Tia sáng chia đôi góc giữa hai trục của $S$ và góc giữa hai trục của $S'$. Vậy tia sáng có $x = ct$ trong $S$ và $x' = ct'$ trong $S'$, và ánh sáng có tốc độ $c$ trong cả hai hệ quy chiếu. Tiên đề thứ hai đã nằm sẵn trong hình vẽ.

## Đọc tọa độ của $S'$

Trên giấy, các trục của $S'$ không vuông góc với nhau, nên tọa độ của một sự kiện trong $S'$ không có được bằng cách hạ đường vuông góc. Chúng có được nhờ các đường song song với các trục. Một đường cùng thời điểm trong $S'$ có $ct' = \gamma(ct - \beta x)$ không đổi, nên nó là một đường $ct - \beta x = \text{hằng số}$, song song với trục $x'$. Theo cách tương tự, một đường cùng vị trí trong $S'$ song song với trục $ct'$. Muốn đọc thời điểm của một sự kiện trong $S'$, hãy vẽ qua nó đường song song với trục $x'$, rồi xem đường ấy cắt trục $ct'$ ở đâu. Muốn đọc vị trí của nó, hãy vẽ đường song song với trục $ct'$, rồi xem đường ấy cắt trục $x'$ ở đâu. Giản đồ của $S$ có lưới ô vuông, còn lưới của $S'$ gồm những hình thoi hẹp.

::: figure fig:std-axes {fig=r1-05-axes width=1 interactive=std-axes}
Các trục của một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$, vẽ trên giản đồ của $S$ với $x$ và $ct$ tính bằng kilômét. (a) Trục $ct'$ là đường vũ trụ của gốc của $S'$, còn trục $x'$ chứa các sự kiện tại thời điểm không của $S'$. Mỗi trục quay một góc $31{,}0^\circ$ về phía tia sáng đứt nét, tia chia đôi góc giữa chúng. (b) Lần lóe sáng của @ex:lrt-flash, tại $x = \qty{1.20}{km}$ và $ct = \qty{3.00}{km}$. Các đường đứt nét qua nó, song song với các trục của $S'$, cắt các trục ấy tại $ct' = \qty{2.85}{km}$ và $x' = \qty{-0.75}{km}$. Các vạch trên các trục của $S'$ là các kilômét của nó.
:::

## Thang chia trên các trục nghiêng

Các vạch của $S'$ cần một thang chia. Sự kiện đơn vị của trục thời gian của $S'$ có $x' = 0$ và $ct' = \qty{1}{m}$. Phép biến đổi ngược @eq:lrt-inverse cho tọa độ của nó trong $S$: $x = \beta\gamma$ và $ct = \gamma$, tính bằng mét. Ở $0{,}6c$, đó là sự kiện $x = \qty{0.75}{m}$, $ct = \qty{1.25}{m}$. Trên giấy, nó cách gốc xa gấp $\sqrt{1{,}25^2 + 0{,}75^2} = 1{,}46$ lần sự kiện đơn vị của $S$. Đây chính là độ giãn mà các năm của con tàu đã cho thấy trong @fig:std-chase.

Có một đường cong đi qua các vạch đơn vị của mọi hệ quy chiếu cùng một lúc. Sự kiện đơn vị của trục thời gian của $S'$ có $c^2t'^2 - x'^2 = \qty{1}{m^2}$. Theo @eq:lrt-invariant, cả hai hệ quy chiếu cùng công nhận đại lượng này. Vậy sự kiện ấy nằm trên đường cong

$$
c^2t^2 - x^2 = \qty{1}{m^2}
$$ {#eq:std-hyperbola}

của giản đồ của $S$, bất kể $S'$ chuyển động nhanh tới đâu. Đường cong này là một hypebol, nhận hai tia sáng làm tiệm cận. Sự kiện đơn vị của trục không gian của $S'$ có $x' = \qty{1}{m}$ và $ct' = 0$, nên nó nằm trên hypebol $x^2 - c^2t^2 = \qty{1}{m^2}$. Các vạch ở \qty{2}{m} nằm trên các hypebol ứng với \qty{4}{m^2}, và cứ thế tiếp tục. Các đường cong này chia độ cho các trục của mọi hệ quy chiếu (@fig:std-hyperbolas). Hermann Minkowski đã vẽ chúng năm 1908, trong bài giảng đã đưa giản đồ không thời gian vào vật lí [@minkowski1909].

Sự kiện đơn vị của trục thời gian của $S'$ là sự kiện $(x, ct) = (\beta\gamma, \gamma)$. Với độ nhanh $\phi$ của @sec:lrt-rapidity, đó là $(\sinh\phi, \cosh\phi)$. Độ nhanh là tham số dời vạch đơn vị dọc theo hypebol, giống như góc dời một điểm quanh một đường tròn.

Một tính chất nữa của hypebol sẽ có ích ở @sec:std-reading. Tiếp tuyến của nó tại sự kiện đơn vị của trục thời gian của $S'$ song song với trục không gian của $S'$.

::: derivation der:std-tangent (Tiếp tuyến tại một vạch đơn vị)
Lấy hypebol của @eq:std-hyperbola, $c^2t^2 - x^2 = 1$ tính bằng mét. Đi một bước nhỏ dọc theo nó từ sự kiện $(x, ct)$ tới $(x + dx, ct + d(ct))$. Vế trái vẫn bằng 1, nên tới bậc nhất ta có $2\,ct\,d(ct) - 2x\,dx = 0$. Do đó độ dốc của hypebol là

$$
\frac{d(ct)}{dx} = \frac{x}{ct} .
$$

Tại sự kiện đơn vị của trục thời gian của $S'$, $x/ct = \beta\gamma/\gamma = \beta$. Trục không gian của $S'$, $ct = \beta x$, cũng có độ dốc $\beta$. Vậy tiếp tuyến tại sự kiện đơn vị song song với trục $x'$. Đó là đường $ct' = \qty{1}{m}$ của $S'$.
:::

Hypebol tiếp xúc với đường của mỗi thời điểm của $S'$ tại vạch mà đường ấy gặp trục $ct'$. Với $S$ cũng vậy: hypebol tiếp xúc với đường nằm ngang $ct = \qty{1}{m}$ tại sự kiện $x = 0$. Nhìn từ hệ quy chiếu nào, hình vẽ cũng như nhau, đúng như nguyên lí tương đối đòi hỏi.

::: figure fig:std-hyperbolas {fig=r1-05-hyperbolas width=1}
Các hypebol chia độ cho các trục, trên giản đồ của $S$ với $x$ và $ct$ tính bằng mét. Đường cong phía trên, $c^2t^2 - x^2 = \qty{1}{m^2}$, cắt mỗi trục thời gian tại mét đầu tiên của nó. Nó cắt trục $ct$ của $S$, trục $ct'$ của một hệ quy chiếu chuyển động với tốc độ $0{,}6c$ tại $x = 0{,}75$, $ct = 1{,}25$, và trục thời gian của một hệ quy chiếu chuyển động với vận tốc $-0{,}6c$. Các đường cong hai bên, $x^2 - c^2t^2 = \qty{1}{m^2}$, cắt các trục không gian tại mét đầu tiên của chúng. Các tia sáng đứt nét là tiệm cận của cả bốn nhánh. Tại vạch của trục $ct'$, tiếp tuyến của hypebol song song với trục $x'$.
:::

## Lần lóe sáng trên giản đồ

Lần lóe sáng của Chương 4 là một phép thử cho phương pháp này.

::: example ex:std-flash-diagram (Đọc tọa độ của lần lóe sáng trên giản đồ)
*Bài toán.* Lần lóe sáng của @ex:lrt-flash xảy ra tại $x = \qty{1.20}{km}$ và $t = \qty{10.0}{\micro s}$ trong hệ quy chiếu $S$ của Trái Đất. Một tên lửa chuyển động với tốc độ $0{,}6c$ dọc theo trục $x$. Hãy tìm vị trí và thời điểm của lần lóe sáng trong hệ quy chiếu của tên lửa bằng giản đồ, rồi so với phép biến đổi.

*Lời giải.* Tính bằng kilômét, $ct = 0{,}29979 \times 10{,}0 = \qty{3.00}{km}$. Vẽ các trục của $S'$ theo @eq:std-axes: trục $ct'$ qua $(x, ct) = (0{,}6, 1)$ và trục $x'$ qua $(1, 0{,}6)$. Chia độ chúng theo kilômét nhờ các hypebol: kilômét đầu tiên của trục $ct'$ ở $(0{,}75, 1{,}25)$, và kilômét đầu tiên của trục $x'$ ở $(1{,}25, 0{,}75)$. Qua lần lóe sáng, vẽ đường song song với trục $x'$. Nó cắt trục $ct'$ ngay trước vạch thứ ba, ở khoảng $ct' = \qty{2.85}{km}$. Đường song song với trục $ct'$ cắt trục $x'$ ở phía sau gốc, tại ba phần tư quãng tới vạch $-1$, nên $x' = \qty{-0.75}{km}$ (@fig:std-axes b). Phép biến đổi cho

$$
ct' = 1.25\,(3.00 - 0.6 \times 1.20) = \qty{2.85}{km} , \qquad x' = 1.25\,(1.20 - 0.6 \times 3.00) = \qty{-0.75}{km} .
$$

*Kiểm tra.* @ex:lrt-flash đã tìm được $t' = \qty{9.50}{\micro s}$, nên $ct' = 0{,}29979 \times 9{,}50 = \qty{2.85}{km}$, và $x' = \qty{-748}{m}$. Giản đồ cho hai chữ số, và một hình vẽ chỉ cho được chừng ấy. Công dụng của nó là cho thấy ngay rằng lần lóe sáng ở phía sau tên lửa và muộn hơn $t' = 0$.
:::

::: check chk:std-moving-axes
1. Tìm góc mà mỗi trục của $S'$ quay ở $0{,}8c$, và góc giữa hai trục.
2. Trên giản đồ của $S$, các sự kiện đơn vị của hai trục của $S'$ ở $0{,}8c$ nằm ở đâu? Kiểm tra rằng mỗi sự kiện nằm trên hypebol của nó.
3. Một đường trên giản đồ của $S$ song song với trục $x'$ của $S'$. Các sự kiện trên đường ấy có điểm gì chung?
4. Vì sao trên giấy các trục của $S'$ không vuông góc với nhau, dù $S'$ cũng là một hệ quy chiếu tốt như $S$?
:::

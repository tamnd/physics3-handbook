---
title: Các phương trình Euler
source: content/M3-analytical-mechanics/07-rigid-bodies/05-rgd-euler-equations.md
source_hash: "d0bee4de"
translator: agent:m1ch12
reviewed_by: ""
---

Các đường đi của @sec:rgd-kinetic-energy đến từ hai đại lượng mà một vật tự do giữ nguyên. Chúng cho biết $\mathbf{L}$ có thể đi đâu bên trong vật, nhưng không cho biết nó đi nhanh đến đâu. Muốn biết điều đó, ta cần các phương trình chuyển động. Định luật của sự quay, $\mathrm{d}\mathbf{L}/\mathrm{d}t = \boldsymbol\tau$ quanh khối tâm (@eq:torque-l-cm), đúng trong hệ trục của căn phòng. Còn tenxơ quán tính chỉ giữ nguyên trong hệ trục gắn với vật. Lối ra của Euler là viết định luật trong hệ trục gắn với vật, và trả giá cho sự quay của các trục ấy bằng một số hạng thêm vào.

## Tốc độ biến thiên trong một hệ quy chiếu quay

M1 đã tìm ra tốc độ biến thiên của một vectơ trông thế nào khi nhìn từ một hệ quy chiếu quay (@eq:rotating-derivative). Tốc độ nhìn trong phòng bằng tốc độ nhìn trong hệ quay, cộng với tích có hướng của vận tốc góc của hệ với vectơ ấy. Lấy hệ trục gắn với vật làm hệ quay. Các trục này quay cùng vật, với vận tốc góc $\boldsymbol\omega$. Với mômen động lượng quanh khối tâm, ta được

$$ \Bigl(\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t}\Bigr)_\mathrm{room} = \Bigl(\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t}\Bigr)_\mathrm{body} + \boldsymbol\omega\times\mathbf{L} = \boldsymbol\tau . $$ {#eq:rgd-body-rate}

Số hạng đầu ở vế phải là tốc độ biến thiên của ba thành phần $L_1$, $L_2$ và $L_3$ dọc các trục của vật. Đó là thứ mà một con kiến đứng trên vật sẽ đo được. Số hạng thứ hai là cái giá của các trục đang quay.

Với một vật tự do thì $\boldsymbol\tau = \mathbf{0}$, và $\mathbf{L}$ đứng yên trong phòng. Con kiến vẫn thấy nó chuyển động, với tốc độ $-\boldsymbol\omega\times\mathbf{L}$. Nó quay ngược lại quanh trục quay, giống như các vì sao quay ngược trên bầu trời của Trái Đất đang quay (@fig:rgd-euler a). Sự thay đổi này không có thành phần nào dọc $\mathbf{L}$, nên độ dài của $\mathbf{L}$ cũng giữ nguyên trong vật.

::: figure fig:rgd-euler {fig=m3-07-euler width=1}
(a) Mômen động lượng $\mathbf{L}$ của một vật tự do đứng yên trong phòng, còn các trục của vật quay với $\boldsymbol\omega$. Trong vật, $\mathbf{L}$ chuyển động với tốc độ $-\boldsymbol\omega\times\mathbf{L}$, vuông góc với cả hai. (b) Ba thành phần của $\mathbf{L}$ dọc các trục của vật trong lần tung của @fig:rgd-opening, tính theo phần của $L$. Chúng thay đổi liên tục, còn tổng bình phương của chúng luôn bằng một.
:::

## Ba phương trình

Dùng các trục chính làm hệ trục gắn với vật. Khi đó $L_i = I_i\omega_i$, và các mômen $I_i$ không đổi theo thời gian. Vậy tốc độ biến thiên của $L_i$ trong vật chỉ là $I_i\dot\omega_i$. Thành phần thứ nhất của tích có hướng là $\omega_2L_3 - \omega_3L_2 = (I_3 - I_2)\,\omega_2\omega_3$, và hai thành phần kia có được bằng cách hoán vị vòng các chỉ số. Thay chúng vào @eq:rgd-body-rate:

$$ I_1\dot\omega_1 = (I_2 - I_3)\,\omega_2\omega_3 + \tau_1 , \qquad I_2\dot\omega_2 = (I_3 - I_1)\,\omega_3\omega_1 + \tau_2 , \qquad I_3\dot\omega_3 = (I_1 - I_2)\,\omega_1\omega_2 + \tau_3 . $$ {#eq:rgd-euler}

Đó là **các phương trình Euler** của vật rắn [@euler1765]. Mỗi phương trình gắn sự thay đổi của một thành phần của sự quay với tích của hai thành phần kia. Chính các tích ấy làm vật lộn nhào. Với một quả cầu hay một khối lập phương, cả ba mômen bằng nhau, và các tích biến mất. Khi đó $I\dot{\boldsymbol\omega} = \boldsymbol\tau$, y như với một bánh xe trên trục cố định. Một vật có ba mômen khác nhau thì xử sự khác hẳn, ngay cả khi không có mômen lực nào.

Mômen lực trong @eq:rgd-euler cũng được viết trong hệ trục gắn với vật. Trọng lực tác dụng lên một vật bị ném không gây mômen lực quanh khối tâm. Vì vậy các phương trình đúng với $\boldsymbol\tau = \mathbf{0}$ trong suốt chuyến bay. Trong các hệ trục khác gắn với vật, không phải các trục chính, các tích quán tính thêm vào nhiều số hạng nữa. Đó là lí do các trục chính đáng với công sức của @sec:rgd-principal-axes. Chương 8 rút ra cùng các phương trình này từ hàm Lagrange, với ba góc làm tọa độ.

::: example ex:rgd-disc-euler (Lại là chiếc đĩa lệch)
*Bài toán.* Đĩa máy mài của @ex:rgd-crooked-disc quay với $\omega = \qty{1152}{rad/s}$ trên một trục lệch $1{,}0^\circ$ so với trục của đĩa. Dùng @eq:rgd-euler để tìm mômen lực mà các ổ trục tác dụng.

*Ước lượng.* Mômen lực phải là \qty{2.26}{N m} như ở @ex:rgd-crooked-disc, vì đằng sau nó là cùng một hiện tượng vật lí.

*Lời giải.* Trục quay gắn cố định trong đĩa, nên trong hệ trục gắn với vật, $\boldsymbol\omega = \omega(\sin\alpha; 0; \cos\alpha)$ không đổi. Cả ba $\dot\omega_i$ đều bằng không, và các phương trình cho ngay mômen lực. Với $I_1 = I_2$ thì $\tau_1 = (I_3 - I_2)\,\omega_2\omega_3 = 0$ và $\tau_3 = (I_2 - I_1)\,\omega_1\omega_2 = 0$. Phương trình giữa cho
$$ \tau_2 = -(I_3 - I_1)\,\omega_3\omega_1 = -(I_3 - I_1)\,\omega^2\sin\alpha\cos\alpha . $$
Với $I_3 - I_1 = \qty{9.77e-5}{kg m^2}$, giá trị này là \qty{-2.26}{N m}, dọc trục 2 của vật.

*Kiểm tra.* Trục 2 của vật vuông góc với cả trục quay lẫn trục của đĩa. Nó quay theo đĩa, nên mômen lực quay một vòng sau mỗi vòng quay, đúng như @ex:rgd-crooked-disc đã tìm ra. Độ lớn cũng khớp.
:::

## Khi không có mômen lực

Bây giờ cho vật bay tự do. Cho nó quay chỉ quanh một trục chính, chẳng hạn $\boldsymbol\omega = (0; \Omega; 0)$. Mỗi tích ở vế phải của @eq:rgd-euler đều chứa một thừa số không. Vậy không thành phần nào thay đổi, và sự quay kéo dài mãi. Điều ngược lại cũng đúng. Giả sử hai thành phần khác không, chẳng hạn $\omega_1$ và $\omega_2$, với $I_1 \ne I_2$. Khi đó phương trình thứ ba làm $\omega_3$ thay đổi. Vậy một vật tự do có ba mômen khác nhau chỉ quay đều quanh một trục chính, như @sec:rgd-principal-axes đã tìm ra từ $\mathbf{L} = \mathsf{I}\boldsymbol\omega$.

Đều không có nghĩa là bền. Một lần tung thật không bao giờ bắt đầu đúng trên một trục. Các thành phần nhỏ vuông góc với trục ăn vào thành phần lớn qua các tích. Liệu chúng có giữ được nhỏ không? @fig:rgd-opening đã trả lời cho một lần tung. Hình ấy được vẽ bằng cách tính dần @eq:rgd-euler theo thời gian với $\boldsymbol\tau = \mathbf{0}$, từ $\boldsymbol\omega = (0{,}10; 10; 0{,}10)\,\unit{rad/s}$. @sec:rgd-intermediate-axis tìm câu trả lời cho mọi lần tung.

## Hai đại lượng giữ nguyên

Nhân mỗi phương trình của @eq:rgd-euler với $\omega_i$ của chính nó rồi cộng cả ba lại. Vế trái là tốc độ biến thiên của $\tfrac12\sum I_i\omega_i^2$, động năng của @eq:rgd-principal. Ở vế phải, các tích cho $(I_2 - I_3 + I_3 - I_1 + I_1 - I_2)\,\omega_1\omega_2\omega_3 = 0$. Chỉ còn lại các mômen lực:

$$ \frac{\mathrm{d}K}{\mathrm{d}t} = \boldsymbol\omega\cdot\boldsymbol\tau , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\tfrac12L^2\Bigr) = \mathbf{L}\cdot\boldsymbol\tau . $$ {#eq:rgd-conserved}

Đẳng thức thứ hai có được theo cùng cách. Lần này nhân mỗi phương trình với $L_i = I_i\omega_i$. Các tích khi đó cho $\bigl(I_1(I_2 - I_3) + I_2(I_3 - I_1) + I_3(I_1 - I_2)\bigr)\,\omega_1\omega_2\omega_3$, và sáu số hạng triệt tiêu nhau từng cặp.

Quy tắc thứ nhất nói rằng một mômen lực sinh công với tốc độ $\boldsymbol\omega\cdot\boldsymbol\tau$. Khi không có mômen lực, cả hai tốc độ đều bằng không. Vậy các phương trình Euler giữ $\mathbf{L}$ trên mặt cầu và trên elipxoit năng lượng của @sec:rgd-kinetic-energy. Nghiệm của chúng chạy dọc các giao tuyến của @fig:rgd-ellipsoid, như @fig:rgd-euler (b) cho thấy với chiếc điện thoại.

Một vật tự do giữ nhiều hơn hai con số này. Vectơ $\mathbf{L}$ của nó cố định trong phòng, tức là ba con số, nhưng các trục của vật chỉ thấy được độ dài của nó. Hướng của $\mathbf{L}$ quyết định vật quay trong phòng ra sao, và đó là phần chuyển động mà @eq:rgd-euler bỏ qua.

Hai quy tắc này cũng là một phép thử tốt cho mọi lời giải bằng máy tính. Lần tung mở đầu được tính với bước thời gian \qty{1}{ms} trong \qty{6}{s}. Trong thời gian ấy, $K$ và $L^2$ thay đổi chưa đến một phần $10^{10}$, nên các bước đủ nhỏ.

::: check chk:rgd-euler-equations
1. Viết phương trình Euler thứ nhất cho một vật tự do có $I_2 = I_3$. Bạn có thể nói gì về $\omega_1$?
2. Một vật quay với $\boldsymbol\omega = (3; 4; 0)\,\unit{rad/s}$, và $I_1 = 1$, $I_2 = 2$, $I_3 = 4$ theo đơn vị \unit{kg m^2}. Không có mômen lực nào. Tìm $\dot\omega_3$.
3. Một mômen lực luôn vuông góc với $\boldsymbol\omega$ tác dụng lên một vật. Đại lượng nào trong $K$ và $L$ giữ nguyên?
:::

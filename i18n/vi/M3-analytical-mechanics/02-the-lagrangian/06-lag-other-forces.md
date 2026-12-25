---
title: Những lực không đến từ thế năng nào
source: content/M3-analytical-mechanics/02-the-lagrangian/06-lag-other-forces.md
source_hash: "06a5f64d"
translator: agent:m1ch12
reviewed_by: ""
---

Một em bé trên chiếc xích đu ở sân chơi thôi nhún, và sau vài phút xích đu gần như đứng yên. Con lắc kép bằng thước cũng chậm dần, vì chốt bị cọ xát và không khí cản các thước. Phương trình Lagrange ở dạng @eq:lag-euler-lagrange giữ nguyên năng lượng, nên không mô tả được cả hai hiện tượng. Ma sát và lực cản không đến từ thế năng nào. Phương pháp này có chỗ cho chúng không?

Có, và chỗ đó đã có sẵn từ đầu. @eq:lag-lagrange-k chứa mọi lực hoạt động qua lực suy rộng của chúng. Chỉ những lực có thế năng mới được chuyển vào $\mathcal{L}$; các lực còn lại ở lại vế phải. Với lực cản tăng theo tốc độ, Rayleigh tìm ra một hàm chứa toàn bộ lực cản, như $U$ chứa mọi trọng lực.

## Hai loại lực hoạt động

Tách lực suy rộng của các lực hoạt động thành một phần có thế năng, $-\partial U/\partial q_j$, và phần còn lại, $Q_j'$. Chuyển phần thứ nhất vào $\mathcal{L}$ như trong @sec:lag-from-dalembert, và giữ phần còn lại ở vế phải:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = Q_j' , \qquad Q_j' = \sum_{i=1}^{N} \mathbf{F}_i'\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} .
$$ {#eq:lag-nonpotential}

Các lực $\mathbf{F}_i'$ là những lực hoạt động không có thế năng: cú đẩy của bàn tay, mômen lực của động cơ, ma sát và lực cản. Bạn đã dùng @eq:lag-nonpotential rồi. Ngón tay ở @sec:lag-worked-systems đẩy đầu dưới của các thước, và cho $Q_1 = Fl\cos\theta_1$ và $Q_2 = Fl\cos\theta_2$. Các trọng lực đi vào $\mathcal{L}$, còn cú đẩy ở lại vế phải.

## Hàm tiêu tán Rayleigh

Phần lớn lực cản ở tốc độ thấp là tuyến tính: một lực $-b\mathbf{v}$ ngược chiều vận tốc, như @eq:dmp-linear-drag. Cho hạt $i$ chịu lực cản $\mathbf{F}_i' = -b_i\dot{\mathbf{r}}_i$. Khi đó @eq:lag-dots biến lực suy rộng của nó thành một đạo hàm theo một vận tốc suy rộng:
$$ Q_j' = -\sum_{i} b_i\,\dot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = -\sum_{i} b_i\,\dot{\mathbf{r}}_i\cdot\frac{\partial\dot{\mathbf{r}}_i}{\partial\dot q_j} = -\frac{\partial\mathcal{F}}{\partial\dot q_j} , $$
với

$$
\mathcal{F} = \tfrac12\sum_{i=1}^{N} b_i\,\dot{\mathbf{r}}_i^{\,2} .
$$ {#eq:lag-rayleigh}

Đây là **hàm tiêu tán**, và phương trình Lagrange có lực cản được viết là

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} + \frac{\partial\mathcal{F}}{\partial\dot q_j} = 0 .
$$ {#eq:lag-dissipation}

Giờ đây một hàm vô hướng cho mọi lực cản, như $U$ cho mọi trọng lực. Bạn viết $\mathcal{F}$ theo các tốc độ, trong bất kì tọa độ nào bạn thích, rồi lấy đạo hàm. Cùng dạng đó áp dụng được cho mômen ma sát $-c\,\dot\phi$ ở một khớp quay với tốc độ góc $\dot\phi$, với số hạng $\tfrac12 c\dot\phi^2$ trong $\mathcal{F}$. Đơn vị của $\mathcal{F}$ là đơn vị của $b v^2$, tức là đơn vị công suất.

Với một con lắc có quả nặng chịu lực cản $-b\mathbf{v}$, tốc độ là $l\dot\theta$, nên $\mathcal{F} = \tfrac12 bl^2\dot\theta^2$. @eq:lag-dissipation cho $ml^2\ddot\theta + bl^2\dot\theta + mgl\sin\theta = 0$, hay $\ddot\theta + \gamma\dot\theta + (g/l)\sin\theta = 0$ với $\gamma = b/m$. Với góc nhỏ, đây là dao động tắt dần của M2, @eq:dmp-standard, với @eq:dmp-gamma.

## Năng lượng đi đâu

Cái tên nói lên điều mà $\mathcal{F}$ đo. Với các liên kết cố định, $K$ là tổng các số hạng $\tfrac12 a_{jk}(q)\,\dot q_j\dot q_k$, và $\mathcal{F}$ có cùng dạng đó. Mỗi $\dot{\mathbf{r}}_i$ tuyến tính theo các vận tốc suy rộng, nên bình phương của nó là bậc hai theo chúng.

::: derivation der:lag-energy-loss (Năng lượng mà lực cản lấy đi)
Nhân @eq:lag-dissipation với $\dot q_j$ rồi cộng theo $j$. Thời gian không có mặt trong $\mathcal{L}$, nên quy tắc đạo hàm hàm hợp cho $\mathrm{d}\mathcal{L}/\mathrm{d}t = \sum_j(\partial\mathcal{L}/\partial q_j\,\dot q_j + \partial\mathcal{L}/\partial\dot q_j\,\ddot q_j)$. Khi đó hai số hạng đầu của tổng trở thành
$$ \sum_j \Bigl(\dot q_j\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \dot q_j\frac{\partial\mathcal{L}}{\partial q_j}\Bigr) = \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\sum_j \dot q_j\frac{\partial\mathcal{L}}{\partial\dot q_j} - \mathcal{L}\Bigr) . $$
Với một tổng các số hạng bậc hai theo các vận tốc suy rộng, $\sum_j \dot q_j\,\partial K/\partial\dot q_j = 2K$, và điều tương tự đúng cho $\mathcal{F}$. $U$ không chứa vận tốc nào. Vậy biểu thức trong ngoặc là $2K - (K - U) = K + U = E$, và
$$
\frac{\mathrm{d}E}{\mathrm{d}t} = -2\mathcal{F} .
$$ {#eq:lag-energy-loss}
:::

Lực cản lấy đi năng lượng với tốc độ $2\mathcal{F}$, không bao giờ âm. Với một vật gắn vào lò xo, $\mathcal{F} = \tfrac12 b\dot x^2$, và @eq:lag-energy-loss chính là @eq:dmp-energy-rate của M2. Chương 4 cho thấy biểu thức trong ngoặc $\sum_j \dot q_j\,\partial\mathcal{L}/\partial\dot q_j - \mathcal{L}$ đến từ đâu trong trường hợp tổng quát.

## Ma sát ở chốt

Chốt của các thước bị cọ xát. Ma sát của nó phụ thuộc vào việc thước dưới quay nhanh thế nào so với thước trên, chứ không phụ thuộc vào việc mỗi thước quay nhanh thế nào so với căn phòng. Ở mode chậm hai thước quay cùng nhau, còn ở mode nhanh chúng quay ngược nhau. Mode nào sẽ tắt trước?

::: example ex:lag-bolt-friction (Chốt của các thước bị cọ xát)
*Bài toán.* Chốt của các thước tác dụng lên thước dưới mômen ma sát $-c(\dot\theta_2 - \dot\theta_1)$, và lên thước trên mômen ngược lại. Hãy tìm $\mathcal{F}$ và các phương trình chuyển động. Sau đó so sánh mỗi mode chuẩn mất năng lượng nhanh thế nào.

*Lời giải.* Khớp quay với tốc độ góc $\dot\theta_2 - \dot\theta_1$, nên $\mathcal{F} = \tfrac12 c(\dot\theta_1 - \dot\theta_2)^2$. Khi đó $\partial\mathcal{F}/\partial\dot\theta_1 = c(\dot\theta_1 - \dot\theta_2)$ và $\partial\mathcal{F}/\partial\dot\theta_2 = -c(\dot\theta_1 - \dot\theta_2)$. Với $\kappa = 6c/(ml^2)$, @eq:lag-rulers có thêm một số hạng ở mỗi dòng:
$$ 8\ddot\theta_1 + 3\cos\Delta\,\ddot\theta_2 + 3\sin\Delta\,\dot\theta_2^2 + 9\,\frac{g}{l}\sin\theta_1 + \kappa(\dot\theta_1 - \dot\theta_2) = 0 , $$
$$ 3\cos\Delta\,\ddot\theta_1 + 2\ddot\theta_2 - 3\sin\Delta\,\dot\theta_1^2 + 3\,\frac{g}{l}\sin\theta_2 - \kappa(\dot\theta_1 - \dot\theta_2) = 0 . $$
Khi ma sát yếu, mỗi mode dao động gần như trước, $\theta_j = A_j\cos\omega t$, và mất năng lượng chậm. Ma trận khối lượng của @eq:lag-rulers-lagrangian là $ml^2$ nhân với $\bigl(\begin{smallmatrix} 4/3 & 1/2 \\ 1/2 & 1/3 \end{smallmatrix}\bigr)$, nên năng lượng là $E = \tfrac12\omega^2 ml^2\bigl(\tfrac43 A_1^2 + A_1A_2 + \tfrac13 A_2^2\bigr)$. Trong một chu kì, $2\mathcal{F}$ có giá trị trung bình $\tfrac12 c\,\omega^2(A_1 - A_2)^2$. Theo @eq:lag-energy-loss, năng lượng giảm theo $e^{-\Gamma t}$, với
$$ \Gamma = \frac{c\,(A_1 - A_2)^2}{ml^2\bigl(\tfrac43 A_1^2 + A_1A_2 + \tfrac13 A_2^2\bigr)} . $$
Mode chậm có $A_2 = 1{,}43\,A_1$, cho $\Gamma_1 = 0{,}054\,c/(ml^2)$. Mode nhanh có $A_2 = -2{,}10\,A_1$, cho $\Gamma_2 = 13{,}7\,c/(ml^2)$. Mode nhanh mất năng lượng nhanh gấp khoảng 250 lần (mode chậm).

*Kiểm tra.* Nếu hai thước quay như một, với $A_1 = A_2$, chốt sẽ không quay và $\Gamma$ sẽ bằng không. $\Gamma$ có đơn vị của $c/(ml^2)$, tức là $\mathrm{N\,m\,s}/(\mathrm{kg\,m^2}) = \mathrm{s^{-1}}$.
:::

@fig:lag-bolt-friction cho thấy một lần chạy. Thước dưới bắt đầu ở $10^\circ$ còn thước trên treo thẳng, một hỗn hợp của hai mode. Gợn nhanh biến mất trong vòng ba giây. Dao động chậm tiếp tục gần như không hao hụt, và sau đó hai thước chuyển động cùng nhau. Một con lắc kép thật cũng làm như vậy, và bài thực hành ở @sec:lag-double-pendulum-lab tận dụng điều này.

::: figure fig:lag-bolt-friction {fig=m3-02-bolt-friction width=0.85}
Các góc của con lắc kép bằng thước dài \qty{0.30}{m} có ma sát ở chốt, từ các phương trình của @ex:lag-bolt-friction với $c/(ml^2) = \qty{0.146}{s^{-1}}$. Cả hai bắt đầu đứng yên, với $\theta_1 = 0$ và $\theta_2 = 10^\circ$. Mode nhanh mất năng lượng với $\Gamma_2 = \qty{2.0}{s^{-1}}$ và tắt trong vòng ba giây. Mode chậm có $\Gamma_1 = \qty{0.008}{s^{-1}}$ và tiếp tục dao động.
:::

## Những lực không hàm nào chứa được

Không phải lực nào cũng đưa được vào $\mathcal{F}$. Ma sát trượt có độ lớn $\mu_\mathrm{k}F_\mathrm{N}$ không tăng theo tốc độ. Nó vẫn đi vào @eq:lag-nonpotential, nhưng độ lớn của nó cần đến phản lực $F_\mathrm{N}$, một lực liên kết. Một nhân tử của @sec:lag-multipliers cho phản lực đó, nên hai công cụ làm việc cùng nhau (@exr:lag-rim-friction). Lực cản tăng theo $v^2$, như trong @eq:dmp-quadratic-drag, có một hàm riêng, với $v^3$ thay cho $v^2$.

Lực từ lên một điện tích chuyển động cũng phụ thuộc vào vận tốc, nhưng nó không sinh công, và nó không thuộc về $\mathcal{F}$. Nó đến từ một loại thế năng mới, loại có chứa vận tốc. Một tập sau sẽ viết hàm Lagrange đó.

::: check chk:lag-other-forces
1. Chứng tỏ rằng $\mathcal{F}$ của @eq:lag-rayleigh có đơn vị công suất.
2. Một quả nặng con lắc \qty{0.20}{kg} treo trên sợi dây \qty{0.80}{m} chịu lực cản $-b\mathbf{v}$ với $b = \qty{0.010}{kg/s}$. Hãy tìm $\gamma$ và hệ số phẩm chất $Q$ của @eq:dmp-q.
3. Vì sao $\mathcal{F}$ của chốt chứa $\dot\theta_1 - \dot\theta_2$ chứ không phải $\dot\theta_1 + \dot\theta_2$?
4. Một động cơ giữ cho một cái vòng quay với tốc độ không đổi. Mômen lực của nó có đến từ một thế năng không?
:::

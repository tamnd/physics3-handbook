---
title: Gần vị trí cân bằng
source: content/M3-analytical-mechanics/06-small-oscillations/01-sml-linearize.md
source_hash: "e9b28f0e"
translator: agent:m1ch12
reviewed_by: ""
---

Một con lắc, một phân tử và một cây cầu đều nằm yên ở vị trí cân bằng, và mỗi vật đều rung lên khi bị lệch đi một chút. Sự rung trông giống nhau ở tất cả: vài tần số, mỗi tần số có một kiểu chuyển động riêng. Lí do là gần vị trí cân bằng, mọi thế năng đều trông như một cái bát, và mọi động năng đều trông như động năng của các khối lượng cố định. Mục này nói điều đó một cách chính xác bằng hàm Lagrange. Nó cho hai ma trận, mỗi ma trận từ một dạng năng lượng, và các phương trình chuyển động của mọi dao động nhỏ.

## Độ lệch khỏi vị trí cân bằng

Xét một hệ có $n$ tọa độ suy rộng $q_1, \dots, q_n$, với các liên kết không đổi theo thời gian. Khi đó mỗi vận tốc $\dot{\mathbf{r}}_i$ là tổng của các số hạng theo các tốc độ biến thiên $\dot q_j$, theo @eq:cns-velocity, và động năng là tổng các tích của chúng,

$$ K = \tfrac12\sum_{j,k} M_{jk}(q)\,\dot q_j\dot q_k , $$ {#eq:sml-kinetic}

với các hệ số $M_{jk}$ có thể phụ thuộc vào tọa độ. Con lắc kép của @eq:cns-double-pendulum-k có dạng này, với thừa số $\cos(\theta_1 - \theta_2)$ trong số hạng chéo. Mỗi tích $\dot q_j\dot q_k$ xuất hiện hai lần trong tổng, một lần với $M_{jk}$ và một lần với $M_{kj}$. Chia đều hệ số của nó cho hai số hạng đó, khi đó $M_{jk} = M_{kj}$.

Thế năng $U(q)$ chỉ phụ thuộc vào tọa độ. Vị trí cân bằng là một điểm $q^0$ tại đó mọi lực suy rộng $Q_j = -\partial U/\partial q_j$ đều bằng không, như trong @sec:cns-virtual-work. Hệ được đặt đứng yên ở đó sẽ ở yên đó. Viết các tọa độ gần điểm này dưới dạng

$$ q_j = q_j^0 + \eta_j , $$

trong đó các độ lệch nhỏ $\eta_j$ là các tọa độ mới. Tốc độ biến thiên của chúng chính là các tốc độ biến thiên cũ, $\dot\eta_j = \dot q_j$.

## Hàm Lagrange bậc hai

Khai triển thế năng thành chuỗi Taylor quanh $q^0$ (math3:N2):

$$ U = U(q^0) + \sum_j \frac{\partial U}{\partial q_j}\,\eta_j + \frac12\sum_{j,k}\frac{\partial^2 U}{\partial q_j\,\partial q_k}\,\eta_j\eta_k + \dots $$

Số hạng đầu là một hằng số, và một hằng số trong $\mathcal{L}$ không làm thay đổi phương trình chuyển động nào. Số hạng thứ hai bằng không, vì mọi đạo hàm bậc nhất đều triệt tiêu tại vị trí cân bằng. Số hạng thứ ba là số hạng đầu tiên có ý nghĩa. Các hệ số của nó là

$$ K_{jk} = \left.\frac{\partial^2 U}{\partial q_j\,\partial q_k}\right|_{q^0} , $$ {#eq:sml-stiffness}

các phần tử của [[stiffness-matrix]] $\mathsf{K}$. Chúng là những con số, do hình dạng của $U$ tại vị trí cân bằng quyết định.

Động năng cần ít công sức hơn. Nó vốn đã là bậc hai theo các tốc độ biến thiên nhỏ. Nếu $M_{jk}(q)$ thay đổi theo các độ lệch, thì phần thay đổi đó nhân với $\dot\eta_j\dot\eta_k$ và tạo ra một số hạng bậc ba. Vậy tới bậc hai, các hệ số lấy giá trị tại vị trí cân bằng, $M_{jk} = M_{jk}(q^0)$. Giữ mọi số hạng bậc hai và bỏ phần còn lại. Kết quả là hàm Lagrange bậc hai,

$$ \mathcal{L}_2 = \tfrac12\sum_{j,k} M_{jk}\,\dot\eta_j\dot\eta_k - \tfrac12\sum_{j,k} K_{jk}\,\eta_j\eta_k = \tfrac12\,\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta} - \tfrac12\,\boldsymbol\eta^\mathsf{T}\mathsf{K}\,\boldsymbol\eta . $$ {#eq:sml-quadratic}

**Ma trận khối lượng** $\mathsf{M}$ là ma trận các hệ số $M_{jk}(q^0)$ của động năng tại vị trí cân bằng. Các phần tử của nó không nhất thiết là khối lượng. Với một góc, chúng là mômen quán tính, và các phần tử ngoài đường chéo liên kết hai tọa độ với nhau qua chuyển động. **Gần đúng dao động nhỏ** là bước đi từ $\mathcal{L}$ tới $\mathcal{L}_2$: giữ các số hạng bậc hai theo các độ lệch và tốc độ biến thiên của chúng, và bỏ mọi số hạng bậc cao hơn.

::: derivation der:sml-linear (Các phương trình của dao động nhỏ)
Áp dụng phương trình Lagrange @eq:lag-euler-lagrange cho @eq:sml-quadratic, lần lượt cho từng tọa độ $\eta_j$. Tốc độ biến thiên $\dot\eta_j$ xuất hiện trong các số hạng chứa $M_{jk}$ và $M_{kj}$, nên với $M_{jk} = M_{kj}$
$$ \frac{\partial\mathcal{L}_2}{\partial\dot\eta_j} = \sum_k M_{jk}\,\dot\eta_k , \qquad \frac{\partial\mathcal{L}_2}{\partial\eta_j} = -\sum_k K_{jk}\,\eta_k . $$
Các hệ số là hằng số, nên đạo hàm theo thời gian của biểu thức thứ nhất là $\sum_k M_{jk}\ddot\eta_k$. Phương trình Lagrange đặt nó bằng biểu thức thứ hai:
$$ \mathsf{M}\,\ddot{\boldsymbol\eta} + \mathsf{K}\,\boldsymbol\eta = 0 . $$ {#eq:sml-linear}
Đây là $n$ phương trình tuyến tính với hệ số hằng. Mỗi số hạng lực đều tuyến tính theo các độ lệch, như với một lò xo.
:::

@eq:sml-linear có dạng của các phương trình trong @eq:cpl-matrix, với các khối lượng và lò xo của M2 được thay bằng hai ma trận. M2 tìm các ma trận từ các lực tác dụng lên từng khối. Ở đây chúng đến từ hai dạng năng lượng, trong tọa độ bất kì phù hợp với các liên kết.

Cả hai ma trận đều đối xứng. $\mathsf{M}$ đối xứng vì các số hạng chéo đã được chia đều. $\mathsf{K}$ đối xứng vì thứ tự của hai đạo hàm riêng không quan trọng. Ma trận khối lượng còn xác định dương: $\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\dot{\boldsymbol\eta}$ bằng hai lần động năng, nên nó lớn hơn không mỗi khi có bất kì phần nào chuyển động. Nếu $\boldsymbol\eta^\mathsf{T}\mathsf{K}\boldsymbol\eta > 0$ với mọi độ lệch, thì $U$ tăng theo mọi hướng ra xa $q^0$. Vị trí cân bằng là một cực tiểu của $U$, và đó là một [[stable-equilibrium|vị trí cân bằng bền]], như trong M1.

## Nhỏ đến mức nào thì là nhỏ?

Phép gần đúng bỏ các số hạng bậc ba và bậc cao hơn. Nó tốt khi các số hạng đó nhỏ so với số hạng bậc hai. Con lắc cho thấy điều đó đúng tới đâu. Thế năng của nó là $U = mgl(1 - \cos\theta)$, và hàm Lagrange bậc hai giữ $\tfrac12 mgl\theta^2$. Chuỗi $1 - \cos\theta = \theta^2/2 - \theta^4/24 + \dots$ cho thấy parabol nằm trên đường cong thật, cao hơn một phần gần bằng $\theta^2/12$.

::: figure fig:sml-parabola {fig=m3-06-parabola width=0.7}
Thế năng của một con lắc, $mgl(1 - \cos\theta)$, và parabol $\tfrac12 mgl\theta^2$ của gần đúng dao động nhỏ. Dải này đánh dấu các góc tại đó hai đường khác nhau chưa tới một phần trăm.
:::

@fig:sml-parabola so sánh hai đường cong. Tới $20^\circ$ chúng khác nhau khoảng một phần trăm, và tới $45^\circ$ thì năm phần trăm. Con lắc gặp may, vì $U$ của nó là hàm chẵn theo $\theta$, nên nó không có số hạng bậc ba. Một phân tử bị kéo giãn thì không dễ dàng như vậy. Liên kết của nó kéo lại yếu hơn khi bị giãn so với khi bị nén, và số hạng bậc ba lộ ra trước tiên. Trong mọi trường hợp, các độ lệch phải nhỏ so với khoảng cách mà trên đó độ cong của $U$ thay đổi. Với con lắc, khoảng cách đó vào cỡ một radian.

## Lại con lắc kép

Chương 2 đã tìm hai mode của con lắc kép bằng thước. Trước hết nó viết các phương trình đầy đủ @eq:lag-rulers, rồi mới bỏ các số hạng nhỏ. Hàm Lagrange bậc hai làm cùng việc đó với ít bước hơn, vì nó bỏ các số hạng nhỏ ngay từ đầu.

::: example ex:sml-rulers-matrices (Các ma trận của con lắc kép bằng thước)
*Bài toán.* Tìm ma trận khối lượng và ma trận độ cứng của con lắc kép bằng thước tại vị trí cân bằng thấp nhất của nó, từ hàm Lagrange @eq:lag-rulers-lagrangian.

*Lời giải.* Vị trí cân bằng là $\theta_1 = \theta_2 = 0$, nên các độ lệch chính là các góc. Phần động năng của @eq:lag-rulers-lagrangian là
$$ K = \tfrac23 ml^2\dot\theta_1^2 + \tfrac16 ml^2\dot\theta_2^2 + \tfrac12 ml^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 . $$
Tại vị trí cân bằng, côsin bằng 1. So sánh với @eq:sml-kinetic: $\tfrac12 M_{11} = \tfrac23 ml^2$, $\tfrac12 M_{22} = \tfrac16 ml^2$, và số hạng chéo là $M_{12}\dot\theta_1\dot\theta_2$. Vậy
$$ \mathsf{M} = ml^2\begin{pmatrix} 4/3 & 1/2 \\ 1/2 & 1/3 \end{pmatrix} . $$
Thế năng là $U = -\tfrac32 mgl\cos\theta_1 - \tfrac12 mgl\cos\theta_2$. Các đạo hàm bậc hai của nó tại vị trí cân bằng là $\tfrac32 mgl$ và $\tfrac12 mgl$, còn đạo hàm hỗn hợp bằng không:
$$ \mathsf{K} = mgl\begin{pmatrix} 3/2 & 0 \\ 0 & 1/2 \end{pmatrix} . $$
Nhân cả hai với $6/(ml^2)$. Khi đó $\mathsf{M}$ trở thành ma trận có các hàng $(8, 3)$ và $(3, 2)$, còn $\mathsf{K}$ trở thành $g/l$ nhân với ma trận đường chéo gồm 9 và 3. Đây là các phương trình của @ex:lag-ruler-modes.

*Kiểm tra.* Hàn chặt chốt nối, để $\theta_1 = \theta_2 = \theta$. Khi đó $K = \tfrac12(\tfrac43 + 2\cdot\tfrac12 + \tfrac13)\,ml^2\dot\theta^2 = \tfrac43 ml^2\dot\theta^2$, đúng bằng động năng của một cây thước khối lượng $2m$ và chiều dài $2l$ quay quanh một đầu.
:::

Ở con lắc thước, ma trận khối lượng liên kết hai góc với nhau còn ma trận độ cứng thì không. Trọng lượng của mỗi cây thước chỉ phụ thuộc vào góc của chính nó, nhưng chuyển động của thước trên kéo theo chốt nối, và cùng với nó là thước dưới. Sự liên kết nằm trong động năng.

Sự liên kết nằm trong $\mathsf{M}$ hay trong $\mathsf{K}$ là do tọa độ, không phải do hệ. Xét con lắc kép gồm hai chất điểm giống nhau khối lượng $m$ trên các thanh dài $l$ (@fig:sml-couplings). Theo các góc, @eq:cns-double-pendulum-k và @eq:cns-double-pendulum-u cho $\mathsf{M} = ml^2$ nhân với ma trận có các hàng $(2, 1)$ và $(1, 1)$, và $\mathsf{K} = mgl$ nhân với ma trận đường chéo gồm 2 và 1. Bây giờ hãy dùng các độ lệch ngang của các quả lắc, tới bậc nhất là $x_1 = l\theta_1$ và $x_2 = l(\theta_1 + \theta_2)$. Động năng là $\tfrac12 m(\dot x_1^2 + \dot x_2^2)$, không có số hạng chéo. Thế năng $mgl\theta_1^2 + \tfrac12 mgl\theta_2^2$ trở thành

$$ U = \frac{mg}{2l}\left(3x_1^2 - 2x_1x_2 + x_2^2\right) , $$

có một số hạng chéo. Sự liên kết đã chuyển từ $\mathsf{M}$ sang $\mathsf{K}$.

::: figure fig:sml-couplings {fig=m3-06-couplings width=0.8}
Cùng một con lắc kép gồm hai quả lắc giống nhau trong hai hệ tọa độ. (a) Các góc $\theta_1$ và $\theta_2$ của các thanh: ma trận khối lượng liên kết chúng. (b) Các độ lệch ngang $x_1$ và $x_2$ của các quả lắc: ma trận độ cứng liên kết chúng.
:::

Các tần số không thay đổi. Theo các độ lệch ngang, điều kiện $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ của mục sau có dạng $(3g/l - \omega^2)(g/l - \omega^2) - (g/l)^2 = 0$. Các nghiệm của nó là $\omega^2 = (2 \mp \sqrt2)\,g/l$, tức các giá trị $0{,}765$ và $1{,}848$ lần $\sqrt{g/l}$ của @eq:cpl-double-pendulum. Rayleigh đã nói điều này năm 1877: các chu kì là "những đại lượng nội tại của hệ", không đổi dù chọn tọa độ nào [@rayleigh1877, §87].

::: check chk:sml-linearize
1. Vì sao hàm Lagrange bậc hai không có số hạng bậc nhất theo các độ lệch?
2. Một cây thước đồng chất khối lượng $m$ và chiều dài $l$ treo trên một cái đinh xuyên qua một đầu. Tìm ma trận khối lượng và ma trận độ cứng cỡ $1 \times 1$ của nó theo góc lệch, và tần số góc của các dao động nhỏ.
3. Gần một vị trí cân bằng tại gốc tọa độ, $U = x^2 + 3xy + y^2$, tính bằng jun với $x$ và $y$ tính bằng mét. Vị trí cân bằng có bền không? Hãy thử độ lệch $x = -y$.
4. Một hạt chuyển động trên một đường thẳng với $U = U_0(x/a)^4$. Gần đúng dao động nhỏ cho gì về chuyển động của nó gần $x = 0$, và vì sao phép gần đúng thất bại ở đó?
:::

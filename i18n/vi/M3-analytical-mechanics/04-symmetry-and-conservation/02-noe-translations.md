---
title: Không gian ở đâu cũng như nhau
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/02-noe-translations.md
source_hash: "de1c048e"
translator: agent:m1ch12
reviewed_by: ""
---

M1 rút ra định luật bảo toàn động lượng từ định luật ba Newton: bên trong một hệ, các lực đi thành từng cặp bằng nhau và ngược chiều, nên chúng triệt tiêu nhau trong tổng (@sec:conservation-of-momentum). Vì sao các lực lại đi thành cặp? Mục này tìm lí do nằm bên dưới. Một phòng thí nghiệm dời sang trái một mét cho cùng kết quả, vì không gian không có chỗ nào đặc biệt. Sự giống nhau đó giữ động lượng toàn phần, mà không cần nói gì đến các cặp lực.

## Dời mọi vị trí

Xét $N$ hạt có khối lượng $m_i$ ở các vị trí $\mathbf{r}_i$, với hàm Lagrange

$$ \mathcal{L} = \sum_i \tfrac12 m_i\dot{\mathbf{r}}_i^2 - U(\mathbf{r}_1, \dots, \mathbf{r}_N) . $$

Dời mọi hạt đi cùng một bước nhỏ $\varepsilon\mathbf{n}$, với $\mathbf{n}$ là một vectơ đơn vị (@fig:noe-shift). Các vận tốc không đổi. Giả sử $U$ cũng không đổi. Điều này đúng khi $U$ chỉ phụ thuộc vào các hiệu $\mathbf{r}_i - \mathbf{r}_k$, như với lò xo, với lực hấp dẫn giữa các vật và với lực điện giữa chúng. Khi đó độ biến thiên của $\mathcal{L}$ bằng không:

$$ \delta\mathcal{L} = \varepsilon\sum_i \frac{\partial\mathcal{L}}{\partial\mathbf{r}_i}\cdot\mathbf{n} = 0 . $$

Ở đây $\partial\mathcal{L}/\partial\mathbf{r}_i$ là vectơ gồm ba đạo hàm theo $x_i$, $y_i$ và $z_i$. Theo phương trình Lagrange, mỗi đạo hàm đó là tốc độ biến thiên của $\partial\mathcal{L}/\partial\dot{\mathbf{r}}_i = m_i\dot{\mathbf{r}}_i$. Vậy

$$ \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\mathbf{n}\cdot\sum_i m_i\dot{\mathbf{r}}_i\Bigr) = 0 , \qquad \mathbf{n}\cdot\mathbf{P} = \text{hằng số} , $$ {#eq:noe-momentum-kept}

với $\mathbf{P}$ là động lượng toàn phần @eq:system-momentum. Nếu $\mathcal{L}$ không đổi dưới phép dời theo mọi hướng, cả ba thành phần của $\mathbf{P}$ đều không đổi.

::: figure fig:noe-shift {fig=m3-04-shift width=0.7}
Ba vật nối với nhau bằng lò xo (màu xám), và cùng hệ đó dời đi $\varepsilon\mathbf{n}$ (nét mực). Mọi khoảng cách giữa hai vật giữ nguyên, nên thế năng và hàm Lagrange giữ nguyên.
:::

Định luật ba hiện ra trên đường đi. Tổng lực tác dụng lên các hạt là $-\sum_i\partial U/\partial\mathbf{r}_i$. Khi $U$ chỉ phụ thuộc vào các hiệu, một phép dời không làm nó đổi, và tổng này bằng không. Các cặp lực bằng nhau và ngược chiều là một cách để có tổng bằng không. Sự giống nhau của không gian là lí do của nó.

## Phép dời như một tọa độ

Cùng kết quả đó suy ra từ @eq:noe-cyclic với một cách chọn tọa độ tốt. Dùng vị trí khối tâm, $\mathbf{R} = \sum_i m_i\mathbf{r}_i/M$, với $M$ là khối lượng toàn phần, và vị trí các hạt đo từ nó. Một phép dời hệ làm đổi $\mathbf{R}$ và không gì khác. M1 đã cho thấy động năng tách thành $\tfrac12 M\dot{\mathbf{R}}^2$ cộng động năng đối với khối tâm (@eq:k-cm-rel). Nếu $U$ chỉ phụ thuộc vào các hiệu, $\mathbf{R}$ vắng mặt trong $\mathcal{L}$. Ba thành phần của nó là cyclic, và động lượng của chúng là ba thành phần của $M\dot{\mathbf{R}} = \mathbf{P}$. Khối tâm chuyển động thẳng đều, như @eq:cm-motion nói.

## Một hệ trên mặt dốc

Một đối xứng chỉ theo một hướng thì chỉ giữ một thành phần của động lượng. Gần mặt đất, trọng lực làm phương thẳng đứng trở nên đặc biệt: một phép dời lên trên làm đổi $U$, còn một phép dời theo phương ngang thì không. Vì thế một quả bóng ném lên giữ động lượng theo phương ngang và mất động lượng theo phương thẳng đứng, như cú ném ở Chương 3.

::: example ex:noe-slope (Hai đĩa trượt trên mặt dốc)
*Bài toán.* Hai đĩa trượt $m_1 = \qty{0.20}{kg}$ và $m_2 = \qty{0.30}{kg}$ nằm trên một mặt dốc nhẵn nghiêng $\alpha = 10^\circ$, chẳng hạn một bàn đệm khí đặt nghiêng. Một lò xo độ cứng \qty{20}{N/m} nối chúng dọc theo một đường nằm ngang trên mặt dốc. Đĩa 1 được búng dọc theo đường đó, ra xa đĩa 2, với tốc độ \qty{0.50}{m/s}. Những thành phần nào của động lượng giữ không đổi, và khối tâm ở đâu sau \qty{0.50}{s}?

*Lời giải.* Lấy $x$ theo phương ngang trên mặt dốc và $y$ dọc xuống dốc. Một phép dời theo $x$ giữ nguyên mọi độ cao, nên $U$ không đổi và $P_x$ không đổi. Một phép dời $\varepsilon$ theo $y$ hạ cả hai đĩa xuống $\varepsilon\sin\alpha$, nên $\delta\mathcal{L} = Mg\sin\alpha\,\varepsilon$, và @eq:noe-lagrange-p cho $\dot P_y = Mg\sin\alpha$. Như vậy $P_x = \qty{0.10}{kg.m/s}$ mãi mãi, và khối tâm chuyển động theo phương ngang với tốc độ $P_x/M = \qty{0.20}{m/s}$. Theo chiều xuống dốc nó tăng tốc với gia tốc $g\sin\alpha = \qty{1.70}{m/s^2}$. Sau \qty{0.50}{s} nó đã đi ngang \qty{0.10}{m} và xuống dốc \qty{0.21}{m} so với chỗ xuất phát.

*Kiểm tra.* Lò xo không có mặt trong $\dot P_y$ hay $P_x$, vì các lực giữa hai đĩa triệt tiêu nhau. Nó chỉ quyết định chuyển động của hai đĩa đối với khối tâm: một dao động dọc theo lò xo với $\omega = \sqrt{k(m_1 + m_2)/(m_1 m_2)} = \qty{12.9}{rad/s}$.
:::

::: figure fig:noe-slope {fig=m3-04-slope width=1}
Hai đĩa trượt của @ex:noe-slope, tính bằng máy. (a) Mặt dốc, với phương ngang $x$ và phương $y$ xuống dốc. (b) Nhìn thẳng góc với mặt dốc, đường đi của hai đĩa trong \qty{0.50}{s} (màu xám) và của khối tâm của chúng (nét mực), với $y$ hướng sang phải và $x$ hướng lên trên trang. Khối tâm đi trên một parabol, đều đặn theo phương ngang và ngày càng nhanh xuống dốc; hai đĩa dao động quanh nó.
:::

Hai đĩa trượt cho thấy quy tắc đang làm việc. Một đối xứng, phép dời ngang, giữ một con số, $P_x$. Phép dời xuống dốc không phải là đối xứng, và $P_y$ thay đổi với tốc độ bằng thành phần của trọng lực dọc theo dốc. Chuyển động của hai đĩa đối với khối tâm không cảm nhận mặt dốc. Hàm Lagrange của nó cũng không đổi dưới các phép quay trong mặt phẳng dốc, và @sec:noe-rotations tìm xem điều đó giữ cái gì.

::: check chk:noe-translations
1. Một điện trường đều hướng theo $z$. Những thành phần nào của động lượng của một hạt mang điện trong đó giữ không đổi?
2. Hai ngôi sao quay quanh nhau, xa mọi vật khác. Vì sao khối tâm của chúng chuyển động thẳng đều?
3. Trong @ex:noe-slope, $P_y$ bằng bao nhiêu sau \qty{0.50}{s}, nếu lúc đầu nó bằng không?
4. Một thế năng $U = \tfrac12 k(x_1 - x_2)^2 + \tfrac12 k' x_1^2$ liên kết hai khối lượng trên một đường thẳng. Động lượng toàn phần có được giữ không? Số hạng nào quyết định?
:::

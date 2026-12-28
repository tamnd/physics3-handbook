---
title: Không gian theo hướng nào cũng như nhau
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/03-noe-rotations.md
source_hash: "345517e8"
translator: agent:m1ch12
reviewed_by: ""
---

Một phòng thí nghiệm quay mặt về hướng bắc thay vì hướng đông cho cùng kết quả, vì không gian không có hướng nào đặc biệt. @sec:noe-translations đã rút ra định luật bảo toàn động lượng từ sự giống nhau của không gian ở mọi chỗ. Mục này làm điều tương tự cho các hướng, và đại lượng bảo toàn là mômen động lượng. Mục cũng cho thấy chuyện gì xảy ra khi chỉ một số phép quay giữ nguyên hàm Lagrange, như với cái bát.

## Quay mọi vị trí

Quay mọi hạt của một hệ đi một góc nhỏ $\varepsilon$ quanh một trục đi qua gốc, dọc theo vectơ đơn vị $\mathbf{n}$ (@fig:noe-turn). Mỗi vị trí dịch đi $\varepsilon\,\mathbf{n}\times\mathbf{r}_i$, vuông góc với trục và với $\mathbf{r}_i$. Mỗi vận tốc quay theo cùng cách:

$$ \delta\mathbf{r}_i = \varepsilon\,\mathbf{n}\times\mathbf{r}_i , \qquad \delta\dot{\mathbf{r}}_i = \varepsilon\,\mathbf{n}\times\dot{\mathbf{r}}_i . $$ {#eq:noe-turn}

Một phép quay giữ nguyên độ lớn của mỗi vận tốc, nên động năng không đổi. Giả sử $U$ cũng không đổi, như khi nó chỉ phụ thuộc vào khoảng cách giữa các hạt và khoảng cách từ chúng tới gốc. Khi đó

$$ \delta\mathcal{L} = \varepsilon\sum_i\Bigl(\frac{\partial\mathcal{L}}{\partial\mathbf{r}_i}\cdot(\mathbf{n}\times\mathbf{r}_i) + \frac{\partial\mathcal{L}}{\partial\dot{\mathbf{r}}_i}\cdot(\mathbf{n}\times\dot{\mathbf{r}}_i)\Bigr) = 0 . $$

Theo phương trình Lagrange $\partial\mathcal{L}/\partial\mathbf{r}_i = \dot{\mathbf{p}}_i$, với $\mathbf{p}_i = m_i\dot{\mathbf{r}}_i$. Theo quy tắc đạo hàm của tích, biểu thức trong ngoặc khi đó là tốc độ biến thiên của $\mathbf{p}_i\cdot(\mathbf{n}\times\mathbf{r}_i)$. Tích hỗn tạp đó bằng $\mathbf{n}\cdot(\mathbf{r}_i\times\mathbf{p}_i)$. Vậy

$$ \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\mathbf{n}\cdot\sum_i\mathbf{r}_i\times\mathbf{p}_i\Bigr) = 0 , \qquad \mathbf{n}\cdot\mathbf{L} = \text{hằng số} , $$ {#eq:noe-l-kept}

với $\mathbf{L}$ là mômen động lượng toàn phần đối với gốc, @eq:l-system. Mỗi trục mà phép quay quanh nó giữ nguyên $\mathcal{L}$ thì giữ một thành phần của $\mathbf{L}$.

::: figure fig:noe-turn {fig=m3-04-turn width=0.7}
Một hệ ba vật (màu xám) quay đi một góc nhỏ $\varepsilon$ quanh một trục qua $O$, hướng ra khỏi trang giấy (nét mực). Mỗi vật dịch đi $\varepsilon\,\mathbf{n}\times\mathbf{r}_i$, vuông góc với đường nối nó với $O$. Các khoảng cách tới $O$ và giữa các vật giữ nguyên.
:::

Như với phép dời, có thể biến phép quay thành một tọa độ. Quay cả hệ đi góc $\phi$ quanh $\mathbf{n}$, và đo các tọa độ khác trong hệ đã quay. Nếu một phép quay giữ nguyên $\mathcal{L}$, thì $\phi$ là cyclic, và $p_\phi$ là thành phần của $\mathbf{L}$ dọc theo $\mathbf{n}$. Với viên bi của @sec:noe-cyclic, $\phi$ là một góc như vậy, và $p_\phi$ là mômen động lượng đối với trục của bát.

## Một hành tinh giữ mặt phẳng của nó

Lực hấp dẫn của Mặt Trời chỉ phụ thuộc vào khoảng cách tới Mặt Trời. Một phép quay quanh trục bất kì qua Mặt Trời giữ nguyên hàm Lagrange của một hành tinh, nên cả ba thành phần của $\mathbf{L}$ không đổi. Vị trí và vận tốc của hành tinh luôn vuông góc với $\mathbf{L}$ cố định, nên quỹ đạo nằm trong một mặt phẳng. Độ lớn của $\mathbf{L}$ quyết định tốc độ quét diện tích của đường nối từ Mặt Trời, @eq:kepler-second. Định luật hai Kepler là sự giống nhau của không gian theo mọi hướng quanh Mặt Trời.

## Phép quay quanh chỉ một trục

Cái bát trông như cũ sau một phép quay quanh trục thẳng đứng của nó, và sau không phép quay nào khác. Một phép quay quanh một trục nằm ngang làm nghiêng bát, và dời đáy bát đi. Vì thế chỉ $L_z$, thành phần theo phương thẳng đứng, được giữ. Điều tương tự đúng với trọng lực gần mặt đất, vốn đánh dấu phương thẳng đứng nhưng không đánh dấu phương ngang nào.

Một mặt nón đặt mũi xuống dưới có cùng đối xứng như cái bát. Trên mặt nón, khác với trong cái bát, có thể tìm bằng tay chỗ hạt cườm quay đầu.

::: example ex:noe-cone (Một hạt cườm trên mặt nón)
*Bài toán.* Một hạt cườm trượt không ma sát bên trong một mặt nón đặt mũi xuống dưới, trục thẳng đứng. Thành nón hợp với trục góc $\alpha = 30^\circ$. Hạt cườm bắt đầu ở độ cao \qty{0.10}{m} trên mũi nón và chạy vòng theo phương ngang quanh nón với tốc độ \qty{0.80}{m/s}. Tìm điểm thấp nhất trên đường đi của nó và tốc độ của nó ở đó.

*Lời giải.* Ở độ cao $z$ trên mũi nón, hạt cườm cách trục $\rho = z\tan\alpha$. Một phép quay quanh trục giữ nguyên $\mathcal{L}$, nên $L_z = m\rho v_\phi$ được giữ, và $v_\phi = v_0 z_0/z$. Thành nón không sinh công, nên $\tfrac12 v^2 + gz$ cũng được giữ. Tại điểm thấp nhất hạt cườm chuyển động theo phương ngang, $v = v_\phi$, nên

$$ \tfrac12 v_0^2\frac{z_0^2}{z^2} + gz = \tfrac12 v_0^2 + gz_0 . $$

Nhân với $z^2$. Phương trình bậc ba theo $z$ có nghiệm $z = z_0$, là điểm xuất phát, và chia cho $z - z_0$ còn lại $gz^2 - \tfrac12 v_0^2 z - \tfrac12 v_0^2 z_0 = 0$. Nghiệm dương của nó là

$$ z_\mathrm{low} = \frac{\tfrac12 v_0^2 + \sqrt{\tfrac14 v_0^4 + 2gv_0^2 z_0}}{2g} = \qty{0.076}{m} . $$ {#eq:noe-cone-low}

Ở đó hạt cườm chạy vòng với tốc độ $v_0 z_0/z_\mathrm{low} = \qty{1.06}{m/s}$.

*Kiểm tra.* Một hạt cườm chạy vòng ở một độ cao cố định cần lực đẩy của thành nón cung cấp lực hướng tâm, và điều này cho $v^2 = gz$. Ở \qty{0.10}{m} tốc độ đó là \qty{0.99}{m/s}. Hạt cườm xuất phát chậm hơn, nên nó phải trượt xuống, đúng như đã tìm được. Với $v_0^2 = gz_0$, @eq:noe-cone-low cho $z_\mathrm{low} = z_0$: nó không lên không xuống.
:::

::: figure fig:noe-cone {fig=m3-04-cone width=1}
Hạt cườm của @ex:noe-cone, tính bằng máy. (a) Mặt nón nhìn từ bên cạnh, với dải giữa \qty{0.076}{m} và \qty{0.10}{m} mà trong đó hạt cườm chuyển động. (b) Đường đi của nó nhìn từ trên xuống trong \qty{1.2}{s}. Mỗi lần trượt xuống rồi lên lại đưa nó đi khoảng $415^\circ$ quanh trục.
:::

Vậy mặt nón và cái bát giữ cùng một đại lượng, vì cùng một lí do, và câu hỏi dự đoán của @fig:noe-predict có cùng câu trả lời cho cả hai. Hai hình dạng chỉ khác nhau ở $U_\mathrm{eff}$, vốn quyết định chỗ hạt cườm quay đầu.

## Hai đĩa trượt trên mặt dốc

Hai đĩa trượt của @ex:noe-slope có một đối xứng còn nhỏ hơn. Một phép quay quanh một trục vuông góc với mặt dốc làm đổi hướng của dốc, nên mômen động lượng đối với một điểm cố định không được giữ. Nhưng chuyển động đối với khối tâm chỉ phụ thuộc vào khoảng cách giữa hai đĩa. Quay hai đĩa quanh khối tâm của chúng, trong mặt phẳng dốc, thì hàm Lagrange của chuyển động tương đối giữ nguyên. Vì thế mômen động lượng của chúng đối với khối tâm, vuông góc với mặt dốc, được giữ. Trong @ex:noe-slope nó bằng không, vì cú búng dọc theo lò xo, và lò xo không bao giờ quay.

::: check chk:noe-rotations
1. Một hạt chuyển động dưới một lực luôn hướng về một đường cố định, trục $z$, với độ lớn chỉ phụ thuộc vào khoảng cách tới đường đó. Thành phần nào của $\mathbf{L}$ được giữ?
2. Chứng tỏ rằng $\mathbf{p}\cdot(\mathbf{n}\times\mathbf{r}) = \mathbf{n}\cdot(\mathbf{r}\times\mathbf{p})$ với $\mathbf{n} = (0, 0, 1)$.
3. Một hạt cườm trên mặt nón của @ex:noe-cone xuất phát ở \qty{0.10}{m} với tốc độ \qty{0.99}{m/s}, theo phương ngang. Nó làm gì?
4. Vì sao một quỹ đạo dưới lực xuyên tâm nằm trong một mặt phẳng?
:::

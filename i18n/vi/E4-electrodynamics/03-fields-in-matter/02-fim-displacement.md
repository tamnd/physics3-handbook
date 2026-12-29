---
title: D và các điều kiện biên
source: content/E4-electrodynamics/03-fields-in-matter/02-fim-displacement.md
source_hash: "d82f62af"
translator: agent
reviewed_by: ""
---

E1 đã chia điện tích trong một điện môi thành điện tích tự do, mà ta đặt vào và đo được, và điện tích liên kết, do chính điện trường gọi ra. E1 đã định nghĩa vectơ cảm ứng điện $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$, mà thông lượng qua một mặt kín chỉ đếm điện tích tự do (@eq:cap-gauss-d). Mục này viết định luật đó tại từng điểm, tìm xem $\mathbf{D}$ và $\mathbf{E}$ thay đổi thế nào ở nơi hai chất tiếp giáp nhau, và chỉ ra những trường hợp mà $\mathbf{D}$ không được xác định bởi điện tích tự do.

## Định luật Gauss cho D

Tại mỗi điểm, mật độ điện tích là tổng $\rho = \rho_\mathrm{f} + \rho_\mathrm{b}$, và định luật Gauss ở dạng vi phân là $\varepsilon_0\nabla\cdot\mathbf{E} = \rho$ (@sec:gau-divergence). Với $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P}$ từ @eq:fim-bound, phần liên kết chuyển sang vế trái:
$$ \nabla\cdot\mathbf{D} = \rho_\mathrm{f} , \qquad \mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P} . $$ {#eq:fim-gauss-d}
Định lí divergence cho lại dạng tích phân của E1. Trường tĩnh vẫn không có rôta, $\nabla\times\mathbf{E} = 0$, vì trường của mọi điện tích, tự do hay liên kết, đều là gradien của một thế.

## Các điều kiện ở một mặt phân cách

Ở nơi hai chất tiếp giáp nhau, $\mathbf{P}$ nhảy bậc, và $\mathbf{E}$ và $\mathbf{D}$ cũng vậy. Hai hình nhỏ vắt ngang mặt phân cách cho biết chúng nhảy thế nào (@fig:fim-pillbox). Gọi $\hat{\mathbf{n}}$ là pháp tuyến hướng từ chất 1 sang chất 2.

::: derivation der:fim-boundary (Các điều kiện của D và E ở một mặt phân cách)
Một hộp dẹt có hai đáy diện tích $A$ nằm ở hai phía của mặt phân cách, với chiều cao co lại về không, bao quanh điện tích mặt tự do $\sigma_\mathrm{f}A$. Các mặt bên của hộp không còn diện tích, nên @eq:fim-gauss-d ở dạng tích phân cho $(D_{2\perp} - D_{1\perp})A = \sigma_\mathrm{f}A$. Một vòng chữ nhật mảnh có hai cạnh dài $\ell$ song song với mặt phân cách, mỗi cạnh ở một phía, và hai đầu co lại về không, không bao diện tích nào. Vì $\oint\mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = 0$, nên $(E_{2\parallel} - E_{1\parallel})\ell = 0$. Vậy
$$ D_{2\perp} - D_{1\perp} = \sigma_\mathrm{f} , \qquad \mathbf{E}_{2\parallel} = \mathbf{E}_{1\parallel} . $$ {#eq:fim-boundary}
Thành phần của $\mathbf{D}$ theo pháp tuyến nhảy một lượng bằng điện tích mặt tự do, còn thành phần của $\mathbf{E}$ dọc theo mặt phân cách không nhảy.
:::

Cũng hộp dẹt ấy, dùng với $\varepsilon_0\mathbf{E}$, đếm mọi điện tích, cả tự do lẫn liên kết: $\varepsilon_0(E_{2\perp} - E_{1\perp}) = \sigma_\mathrm{f} + \sigma_\mathrm{b}$. Thế liên tục khi đi qua mặt phân cách, vì một điện trường hữu hạn trên một khoảng cách tiến về không không tạo ra bước nhảy nào. Các điều kiện này, cùng với các phương trình bên trong mỗi chất, xác định trường trong hai chất.

::: figure fig:fim-pillbox {fig=e4-03-pillbox width=1}
Một mặt phân cách giữa chất 1 (bên dưới) và chất 2 (bên trên), với pháp tuyến $\hat{\mathbf{n}}$ hướng lên. (a) Một hộp dẹt vắt ngang mặt phân cách: thông lượng của $\mathbf{D}$ qua hai đáy của nó đếm điện tích tự do trên mảnh mặt mà nó cắt ra, $\sigma_\mathrm{f}A$. (b) Một vòng mảnh vắt ngang mặt phân cách: công của $\mathbf{E}$ theo vòng bằng không, nên thành phần của $\mathbf{E}$ dọc theo mặt phân cách như nhau ở hai phía.
:::

## Đường sức gãy khúc ở mặt phân cách

Lấy hai chất không có điện tích tự do trên mặt phân cách giữa chúng, và trong mỗi chất có $\mathbf{D} = \varepsilon_0\varepsilon_\mathrm{r}\mathbf{E}$, một quy tắc mà @sec:fim-linear trình bày đầy đủ. Gọi $\theta_1$ là góc giữa điện trường trong chất 1 và pháp tuyến, và $\theta_2$ là góc đó trong chất 2. Khi đó $E_1\sin\theta_1 = E_2\sin\theta_2$ từ các thành phần song song, và $\varepsilon_1E_1\cos\theta_1 = \varepsilon_2E_2\cos\theta_2$ từ các thành phần pháp tuyến của $\mathbf{D}$, với $\varepsilon_1$ và $\varepsilon_2$ là hai độ điện thẩm tương đối. Chia đẳng thức này cho đẳng thức kia,
$$ \frac{\tan\theta_2}{\tan\theta_1} = \frac{\varepsilon_2}{\varepsilon_1} . $$ {#eq:fim-refraction}
Các đường sức đi vào một chất có độ điện thẩm lớn hơn thì gãy ra xa pháp tuyến, về phía mặt phân cách (@fig:fim-refraction). Một điện trường gặp dầu có $\varepsilon_\mathrm{r} = 3$, hợp với pháp tuyến góc $45°$ ở phía dầu, đi ra không khí với góc $18{,}4°$. Từ nước có $\varepsilon_\mathrm{r} = 78$, nó đi ra với góc $0{,}73°$, gần như dọc theo pháp tuyến. Nhìn từ bên ngoài, một vật có độ điện thẩm lớn hút các đường sức vào, và điện trường trong không khí gần nó gần như vuông góc với mặt của nó, như ở một vật dẫn.

::: figure fig:fim-refraction {fig=e4-03-refraction width=1}
Các đường sức đi qua một mặt phẳng phân cách giữa không khí (bên trên) và dầu có $\varepsilon_\mathrm{r} = 3$ (bên dưới), không có điện tích tự do trên mặt phân cách. Trong dầu, các đường sức hợp với pháp tuyến góc $45°$; trong không khí, góc đó là $18{,}4°$. Thành phần của $\mathbf{E}$ dọc theo mặt phân cách (mũi tên ngắn) như nhau ở hai phía, và thành phần của $\mathbf{D}$ theo pháp tuyến cũng vậy. Các đường sức của $\mathbf{E}$ thưa hơn trong dầu, nơi điện trường yếu hơn.
:::

::: example ex:fim-charge-in-ball (Điện tích ở tâm một quả cầu điện môi)
Một điện tích $q$ nằm ở tâm một quả cầu bán kính $a$ làm bằng một chất có $\varepsilon_\mathrm{r} = 3$, đặt trong chân không. Tìm $\mathbf{D}$ và $\mathbf{E}$ ở mọi nơi, và các điện tích liên kết.

*Ước lượng.* Chất này quay các lưỡng cực của nó hướng về điện tích, đầu âm vào trong, nên một điện tích liên kết âm tụ lại sát $q$ và che bớt một phần của nó. Cả quả cầu vẫn trung hoà, nên một điện tích dương bằng như thế phải nằm trên mặt của nó.

*Lời giải.* Bài toán đối xứng quanh tâm, nên $\mathbf{D}$ hướng theo bán kính và chỉ phụ thuộc vào $r$. Khi đó định luật Gauss cho $\mathbf{D}$ trên một mặt cầu bán kính $r$ cho $D = q/(4\pi r^2)$ cả bên trong lẫn bên ngoài. Bên trong, $E = D/(3\varepsilon_0) = q/(4\pi\cdot3\varepsilon_0r^2)$, và bên ngoài, $E = q/(4\pi\varepsilon_0r^2)$. Vectơ phân cực bên trong là $P = D - \varepsilon_0E = \tfrac23\,q/(4\pi r^2)$. Divergence của nó bằng không ở ngoài tâm, nên không có điện tích liên kết trong khối của quả cầu. Trên mặt cầu, $\sigma_\mathrm{b} = P(a) = \tfrac23\,q/(4\pi a^2)$, tổng cộng là $\tfrac23 q$. Ở tâm, điện tích liên kết là $-\tfrac23 q$, để lại $\tfrac13 q$ ở đó.

*Kiểm tra.* Nhìn từ bên trong, điện tích trông như $q/3$, cho điện trường $q/(4\pi\cdot3\varepsilon_0r^2)$. Nhìn từ bên ngoài, tổng là $q - \tfrac23 q + \tfrac23 q = q$, và điện trường là điện trường của $q$ trong chân không. $D_\perp$ liên tục tại $r = a$, đúng như phải thế khi ở đó không có điện tích tự do, còn $E_\perp$ nhảy một lượng $\sigma_\mathrm{b}/\varepsilon_0$.
:::

## Điều mà D không cho biết

Định luật $\nabla\cdot\mathbf{D} = \rho_\mathrm{f}$ trông giống định luật Gauss cho $\mathbf{E}$ trong chân không, và ta dễ nghĩ rằng điện tích tự do xác định $\mathbf{D}$ như điện tích xác định $\mathbf{E}$. Không phải vậy. Một trường được xác định bởi cả divergence lẫn rôta của nó, và rôta của $\mathbf{D}$ là $\nabla\times\mathbf{P}$, không nhất thiết bằng không.

Quả cầu bị phân cực của @sec:fim-polarization hoàn toàn không có điện tích tự do, vậy mà $\mathbf{D} = \tfrac23\mathbf{P}$ bên trong và bằng $\varepsilon_0$ nhân với một trường lưỡng cực bên ngoài (@fig:fim-sphere). Ở mặt cầu, thành phần tiếp tuyến của $\mathbf{P}$ nhảy từ một giá trị nào đó về không, và bước nhảy ấy là một rôta của $\mathbf{P}$ tập trung trên mặt cầu. Một trường hợp khác là một thanh điện môi nửa trong nửa ngoài một tụ điện. Điện tích tự do trên hai bản đã biết, nhưng $\mathbf{D}$ gần đầu thanh phụ thuộc vào hình dạng của thanh.

Điện tích trong quả cầu của @ex:fim-charge-in-ball dễ tính vì tính đối xứng làm $\mathbf{D}$ hướng theo bán kính, và khi đó định luật Gauss cho $\mathbf{D}$ xác định độ lớn của nó. Điều tương tự đúng với mặt phẳng và với hình trụ dài, khi mọi mặt của chất đều theo cùng tính đối xứng. Dời điện tích ra khỏi tâm quả cầu thì tính đối xứng mất đi. Khi đó $\mathbf{D}$ không còn là $q/4\pi r^2$ tính từ điện tích, và bài toán cần đến thế và các điều kiện ở mặt phân cách, như trong mục sau.

::: check chk:fim-displacement
1. Một mặt phân cách giữa thuỷ tinh ($\varepsilon_\mathrm{r} = 6$) và không khí không mang điện tích tự do. Trong thuỷ tinh, điện trường bằng \qty{1000}{V/m} và hợp với pháp tuyến góc $30°$. Tìm điện trường trong không khí và góc của nó.
2. Một bản kim loại mang điện tích tự do \qty{2}{\micro C/m^2} và được phủ một lớp dầu có $\varepsilon_\mathrm{r} = 3$. $D$, $E$ và $P$ trong dầu bằng bao nhiêu?
3. Một thanh electret có $\mathbf{P}$ đều dọc theo chiều dài và không có điện tích tự do. $\mathbf{D}$ có bằng không ở mọi nơi không? Các đường của $\mathbf{D}$ đi đâu?
:::

---
title: Lưỡng cực điện
source: content/E4-electrodynamics/02-multipoles/02-mpl-dipole.md
source_hash: "02c84906"
translator: agent
reviewed_by: ""
---

E1 đã tìm trường của lưỡng cực trên trục và trên đường trung trực của nó, và cho trường theo các hướng khác mà không chứng minh (@eq:efl-dipole-far). E1 cũng đã tìm mômen lực và năng lượng của lưỡng cực trong điện trường đều. Mục này suy ra trường theo mọi hướng từ số hạng thứ hai của @eq:mpl-expansion, rồi tìm năng lượng và lực trong một điện trường biến thiên. Sau đó mục này rải các lưỡng cực lên một mặt, và tìm các điện tích của phân tử nước từ mômen đo được của nó.

## Trường của một lưỡng cực

Một lưỡng cực điểm là giới hạn của một điện tích $q$ và một điện tích $-q$ cách nhau $d$, khi $d \to 0$ và $qd$ giữ không đổi. Mọi mômen của nó đều bằng không, trừ $\mathbf{p}$, nên ở mọi khoảng cách, thế của nó là số hạng thứ hai của @eq:mpl-expansion:
$$ V = \frac{1}{4\pi\varepsilon_0}\,\frac{\mathbf{p}\cdot\mathbf{r}}{r^3} = \frac{1}{4\pi\varepsilon_0}\,\frac{p\cos\theta}{r^2} , $$ {#eq:mpl-dipole-potential}
với $\theta$ đo từ $\mathbf{p}$. Ở ngoài gốc toạ độ, thế này thoả mãn phương trình Laplace, vì nó bằng $-\mathbf{p}\cdot\nabla(1/r)$, một đạo hàm của hàm điều hoà (@exr:mpl-dipole-lines). Trường bằng trừ gradien của thế. Với $\partial_i(p_jx_j) = p_i$ và $\partial_i r^{-3} = -3x_i/r^5$,
$$ E_i = -\frac{1}{4\pi\varepsilon_0}\left(\frac{p_i}{r^3} - \frac{3\,p_jx_j\,x_i}{r^5}\right) , \qquad \mathbf{E} = \frac{1}{4\pi\varepsilon_0}\,\frac{3(\mathbf{p}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{p}}{r^3} . $$ {#eq:mpl-dipole-field}
Đây là @eq:efl-dipole-far, nay đã được suy ra. Trong toạ độ cầu, các thành phần của nó là
$$ E_r = \frac{2p\cos\theta}{4\pi\varepsilon_0r^3} , \qquad E_\theta = \frac{p\sin\theta}{4\pi\varepsilon_0r^3} . $$
Một đường sức thoả mãn $\mathrm{d}r/(r\,\mathrm{d}\theta) = E_r/E_\theta = 2\cot\theta$, từ đó $r = C\sin^2\theta$. Mỗi đường sức rời lưỡng cực dọc theo trục của nó rồi quay về từ phía bên kia, và đường sức đi qua điểm cách lưỡng cực $C$ trên mặt phẳng xích đạo không đi xa hơn điểm ấy (@fig:mpl-dipole).

::: figure fig:mpl-dipole {fig=e4-02-dipole width=1}
Các đường sức trong một mặt phẳng chứa trục của lưỡng cực. (a) Một lưỡng cực điểm, $\mathbf{p}$ hướng lên: các đường $r = C\sin^2\theta$ (màu mực) với sáu giá trị của $C$, và các đường đẳng thế (màu xám). (b) Một điện tích $+q$ và một điện tích $-q$ cách nhau $d$, vẽ cùng tỉ lệ với cùng sáu giá trị của $C$, thêm một đường với $C = 0{,}75d$, và đoạn trục giữa hai điện tích. Ở xa hơn vài lần $d$, các đường sức giống như ở (a), còn giữa hai điện tích chúng chạy từ $+q$ tới $-q$, ngược chiều $\mathbf{p}$.
:::

Giữa hai điện tích của một lưỡng cực thật, trường hướng từ $+q$ tới $-q$, ngược chiều $\mathbf{p}$, và ở đó trường rất mạnh. Lưỡng cực điểm giấu vùng này vào trong một điểm.

## Mômen lực, năng lượng và lực

Đặt một hệ điện tích cứng vào một thế ngoài $V_\mathrm{e}$ biến thiên chậm trên phạm vi của hệ. Năng lượng của nó là $U = \sum q_nV_\mathrm{e}(\mathbf{r}_n)$. Khai triển $V_\mathrm{e}$ quanh gốc toạ độ, $V_\mathrm{e}(\mathbf{r}_n) = V_\mathrm{e}(0) + x_{n,i}\,\partial_iV_\mathrm{e} + \cdots$, và tổng trở thành
$$ U = q\,V_\mathrm{e}(0) - \mathbf{p}\cdot\mathbf{E}(0) + \cdots , $$ {#eq:mpl-dipole-energy}
vì $\partial_iV_\mathrm{e} = -E_i$. Với một vật trung hoà, số hạng đầu bằng không, và năng lượng là $-pE\cos\theta$, như ở E1 (@eq:efl-dipole-energy). Năng lượng thấp nhất khi $\mathbf{p}$ cùng chiều $\mathbf{E}$. Quay một góc $\mathrm{d}\theta$ làm năng lượng thay đổi một lượng $pE\sin\theta\,\mathrm{d}\theta$, bằng trừ công của mômen lực, nên $\boldsymbol{\tau} = \mathbf{p}\times\mathbf{E}$.

Dời cả vật một đoạn $\mathrm{d}\mathbf{r}$, giữ nguyên $\mathbf{p}$, làm $U$ thay đổi một lượng $-\mathrm{d}\mathbf{r}\cdot\nabla(\mathbf{p}\cdot\mathbf{E})$. Lực là
$$ \mathbf{F} = \nabla(\mathbf{p}\cdot\mathbf{E}) = (\mathbf{p}\cdot\nabla)\,\mathbf{E} . $$ {#eq:mpl-dipole-force}
Hai dạng này bằng nhau vì trường tĩnh không có rôta. Điện trường đều làm lưỡng cực quay chứ không đẩy nó đi. Trong một điện trường biến thiên, lưỡng cực cùng chiều trường bị kéo về phía trường mạnh hơn (@fig:mpl-torque). Một phân tử nước ở gần một ion, dù ion mang dấu nào, cũng quay đầu trái dấu về phía ion và bị hút lại. Ở khoảng cách $r$ tính từ điện tích $Q$, trường bằng $Q/(4\pi\varepsilon_0r^2)$, và @eq:mpl-dipole-force cho lực kéo $2pQ/(4\pi\varepsilon_0r^3)$ lên một lưỡng cực hướng dọc theo trường. Đó là cách một lớp vỏ phân tử nước tụ lại quanh mỗi ion của muối hoà tan trong nước.

::: figure fig:mpl-torque {fig=e4-02-torque width=1}
Một lưỡng cực trong điện trường. (a) Trong điện trường đều $\mathbf{E}$, hai lực $q\mathbf{E}$ và $-q\mathbf{E}$ bằng nhau và ngược chiều, và mômen lực $\mathbf{p}\times\mathbf{E}$ quay $\mathbf{p}$ về phía $\mathbf{E}$. (b) Gần một điện tích dương, trường ở phía $-q$ mạnh hơn, và một lưỡng cực hướng ra xa điện tích bị kéo lại với lực $(\mathbf{p}\cdot\nabla)\mathbf{E}$.
:::

::: example ex:mpl-torque (Phân tử nước trong điện trường 1 MV/m)
Một phân tử nước có mômen $p = \qty{6.2e-30}{C.m}$. Tìm mômen lực lớn nhất tác dụng lên nó trong điện trường \qty{1}{MV/m}, và so sánh năng lượng $pE$ với năng lượng nhiệt $k_\mathrm{B}T$ ở \qty{300}{K}. Điện trường có làm các phân tử hơi nước xếp hàng không?

*Ước lượng.* Điện trường \qty{1}{MV/m} bằng một phần ba điện trường đánh thủng không khí, mạnh cỡ điện trường mạnh nhất có thể tạo trong chất khí ở phòng thí nghiệm. Mômen bằng điện tích electron nhân với \qty{0.04}{nm}.

*Lời giải.* Mômen lực lớn nhất ở $\theta = 90°$: $\tau = pE = \qty{6.2e-30}{C.m} \times \qty{1e6}{V/m} = \qty{6.2e-24}{N.m}$. Năng lượng $pE$ bằng \qty{6.2e-24}{J}, còn $k_\mathrm{B}T = \qty{4.14e-21}{J}$. Tỉ số là $1{,}5 \times 10^{-3}$. Va chạm làm các phân tử quay mạnh hơn nhiều so với điện trường, nên điện trường chỉ làm lệch chút ít hướng của chúng. Cơ học thống kê cho trung bình của $\cos\theta$ bằng $pE/(3k_\mathrm{B}T) = 5{,}0 \times 10^{-4}$ khi $pE \ll k_\mathrm{B}T$. Muốn $pE$ bằng $k_\mathrm{B}T$ thì cần \qty{6.7e8}{V/m}.

*Kiểm tra.* Độ lệch nhỏ, nhưng mỗi mét khối hơi nước có khoảng $10^{25}$ phân tử, mỗi phân tử có một mômen trung bình nhỏ dọc theo trường. @exr:mpl-steam cộng chúng lại, và Chương 3 biến tổng ấy thành một độ điện thẩm.
:::

## Lớp lưỡng cực

Rải các lưỡng cực lên một mặt, tất cả hướng theo pháp tuyến $\hat{\mathbf{n}}$ của mặt, với mômen $\mathcal{D}$ trên mỗi mét vuông. Một lớp lưỡng cực như thế là hai tấm điện tích $\pm\sigma$ cách nhau một khoảng nhỏ $t$, với $\mathcal{D} = \sigma t$. Thế của một mảnh $\mathrm{d}A'$ tại $\mathbf{r}'$ là @eq:mpl-dipole-potential với $\mathbf{p} = \mathcal{D}\hat{\mathbf{n}}\,\mathrm{d}A'$:
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\int\mathcal{D}\,\frac{\hat{\mathbf{n}}\cdot(\mathbf{r} - \mathbf{r}')}{\lvert\mathbf{r} - \mathbf{r}'\rvert^3}\,\mathrm{d}A' = \frac{\mathcal{D}\,\Omega}{4\pi\varepsilon_0} \quad (\mathcal{D}\ \text{đều}) . $$ {#eq:mpl-layer}
Biểu thức dưới dấu tích phân là góc khối mà mảnh ấy chiếm khi nhìn từ $\mathbf{r}$, nên $\Omega$ là góc khối của cả lớp, lấy dương khi $\mathbf{r}$ nhìn vào tấm dương (@fig:mpl-layer). Sát phía trước lớp, nó chiếm nửa bầu trời, $\Omega = 2\pi$. Sát phía sau lớp, $\Omega = -2\pi$. Khi đi qua lớp, thế nhảy một lượng
$$ \Delta V = \frac{\mathcal{D}}{\varepsilon_0} . $$ {#eq:mpl-layer-jump}
Trường giữa hai tấm bằng $\sigma/\varepsilon_0$ trên khoảng nhỏ $t$, và tích phân của nó chính là bước nhảy. Bên ngoài, trường của một lớp phẳng rộng bằng không. Một lớp kín còn đáng chú ý hơn. Nếu tấm dương của nó quay vào trong, $\Omega = 4\pi$ tại mọi điểm bên trong và bằng không bên ngoài. Vậy không có trường ở bất cứ đâu ngoài lớp, và thế bên trong cao hơn bên ngoài $\mathcal{D}/\varepsilon_0$. Nếu tấm dương quay ra ngoài, $\Omega = -4\pi$ bên trong, và thế bên trong thấp hơn đúng chừng ấy.

::: figure fig:mpl-layer {fig=e4-02-layer width=1}
Một lớp lưỡng cực. (a) Hai tấm $+\sigma$ và $-\sigma$ cách nhau một khoảng nhỏ $t$, và thế dọc một đường thẳng cắt qua chúng: phẳng, tăng vọt một lượng $\sigma t/\varepsilon_0$ giữa hai tấm, rồi lại phẳng. (b) Một lớp hữu hạn nhìn từ điểm P: thế tại P bằng $\mathcal{D}\,\Omega/4\pi\varepsilon_0$, với $\Omega$ là góc khối của lớp nhìn từ P (hình nón màu nhấn).
:::

Lớp lưỡng cực thường gặp ở các bề mặt. Ở mặt một kim loại, các electron tràn ra một chút ra ngoài hàng ion cuối cùng, để lại một lớp có mặt âm quay ra ngoài. Lớp này góp phần vào công cần để kéo một electron ra khỏi kim loại, và hai kim loại tiếp xúc nhau có lớp này khác nhau, đó là một nguồn gốc của hiệu điện thế tiếp xúc giữa chúng. Lớp kép ion ở một điện cực nhúng trong nước và lớp điện tích trên hai mặt màng tế bào là hai ví dụ nữa. Màng có điện tích trên hai mặt nhưng bên trong hầu như không có, nên trường của nó nằm trong màng, và thế bên trong tế bào thấp hơn bên ngoài vài chục milivôn.

## Phân tử nước

E1 đã vẽ phân tử nước theo đúng tỉ lệ (@fig:efl-water) và cho mômen của nó, $p = \qty{6.19e-30}{C.m}$ hay 1,855 đơbai, đo từ độ dịch các vạch vi ba của nó trong điện trường [@clough1973]. Mômen là tổng theo mọi electron và hạt nhân, nhưng một mô hình đơn giản giúp ta hình dung nó: một điện tích $+\delta$ trên mỗi nguyên tử hiđro và $-2\delta$ trên nguyên tử oxi (@fig:mpl-water).

::: figure fig:mpl-water {fig=e4-02-water width=0.8}
Mô hình điện tích điểm của phân tử nước: $-2\delta$ trên nguyên tử oxi, $+\delta$ trên mỗi nguyên tử hiđro, các liên kết dài \qty{95.8}{pm} hợp với nhau góc $104{,}5°$ [@hoy1979]. Mỗi liên kết mang một lưỡng cực $\delta b$ hướng từ nguyên tử oxi tới nguyên tử hiđro, và hai lưỡng cực cộng lại dọc theo đường phân giác của góc. Mômen $\mathbf{p}$ hướng từ nguyên tử oxi tới trung điểm của hai nguyên tử hiđro.
:::

::: example ex:mpl-water (Các điện tích của phân tử nước)
Tìm điện tích $\delta$ mà mômen đo được đòi hỏi trong mô hình của @fig:mpl-water. Một mô hình nước lỏng dùng trong nhiều mô phỏng đặt $\delta = 0{,}417\,e$ trên các liên kết dài \qty{95.72}{pm} hợp với nhau góc $104{,}52°$ [@jorgensen1983]. Mô hình ấy cho mômen bằng bao nhiêu, và vì sao nó lớn hơn?

*Ước lượng.* Phân tử trung hoà, nên mômen của nó không phụ thuộc vào gốc toạ độ (@thm:mpl-first-moment). Đặt gốc ở nguyên tử oxi. Mỗi nguyên tử hiđro cách đó khoảng \qty{0.1}{nm}, nên $p \approx 2\delta \times \qty{0.1}{nm} \times \cos 52°$. Với $\delta = e$, giá trị đó khoảng \qty{2e-29}{C.m}, gấp ba giá trị đo được, nên $\delta$ phải gần $e/3$.

*Lời giải.* Đối với nguyên tử oxi, chỉ hai nguyên tử hiđro đóng góp. Các thành phần vuông góc với đường phân giác triệt tiêu nhau, còn dọc theo đường phân giác mỗi nguyên tử cho $\delta\,b\cos(\alpha/2)$, với $b = \qty{95.8}{pm}$ và $\alpha = 104{,}5°$. Vậy $p = 2\delta b\cos(\alpha/2)$, và
$$ \delta = \frac{p}{2b\cos(\alpha/2)} = \frac{\qty{6.19e-30}{C.m}}{2 \times \qty{95.8e-12}{m} \times 0.6122} = \qty{5.28e-20}{C} = 0.329\,e . $$
Mô hình nước lỏng cho $p = 2 \times 0{,}417\,e \times \qty{95.72}{pm} \times \cos 52{,}26° = \qty{7.83e-30}{C.m}$, tức 2,35 đơbai, lớn hơn mômen của một phân tử tự do khoảng một phần tư.

*Kiểm tra.* Các electron được dùng chung, nên điện tích bằng một phần ba $e$ trên mỗi nguyên tử hiđro là một cách tóm tắt đám mây electron, chứ không phải số hạt đếm được. Trong chất lỏng, mỗi phân tử nằm trong trường của các phân tử bên cạnh, trường này kéo các electron của nó lệch thêm về phía oxi và làm mômen của nó tăng lên. Một mô hình với điện tích cố định phải gộp phần mômen thêm ấy vào $\delta$, và mô hình này đã làm như vậy.
:::

::: check chk:mpl-dipole
1. Tại điểm $r = \qty{1}{nm}$, $\theta = 45°$ tính từ một phân tử nước, $E_r$ và $E_\theta$ bằng bao nhiêu, và trường hợp với $\hat{\mathbf{r}}$ một góc bằng bao nhiêu?
2. Một lưỡng cực nằm trong trường của một dây dài tích điện, $E = \lambda/(2\pi\varepsilon_0s)$, và hướng ra xa dây. Lực hướng về phía nào, và nó giảm theo $s$ như thế nào?
3. Một lớp lưỡng cực kín có $\mathcal{D} = \qty{1e-12}{C/m}$. Bước nhảy của thế qua lớp bằng bao nhiêu, và trường bên ngoài bằng bao nhiêu?
:::

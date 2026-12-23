---
title: Phân tử và vật rắn
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/05-eig-molecules.md
source_hash: "c870963d"
translator: agent
reviewed_by: ""
---

Mở một chai nước có ga, và khí cacbon điôxit xì ra. Trong mỗi phân tử khí, các nguyên tử dao động so với nhau, nhanh đến mức không máy quay nào ghi được, nhưng phương pháp của tòa tháp vẫn tìm ra các mode của chúng. Các nguyên tử là các khối lượng, và các liên kết là các lò xo. Trường hợp thứ hai trông khác hẳn: một bánh xe không cân bằng làm trục của nó rung lắc. Ở đó, ma trận là tenxơ quán tính, và các vectơ riêng là những trục mà vật quay quanh chúng không bị lắc như vậy.

## Các dao động co giãn của cacbon điôxit

Phân tử cacbon điôxit có dạng thẳng, O=C=O, với nguyên tử cacbon ở giữa. Cho ba nguyên tử của nó chuyển động dọc theo đường thẳng của phân tử, với các độ dịch chuyển $x_1$, $x_2$ và $x_3$. Mỗi liên kết C=O là một lò xo $k$, và một lò xo yếu hơn $k'$ đóng vai trò lực đẩy giữa hai nguyên tử oxy. Quy tắc của @sec:eig-two-masses cho
$$ \mathsf{K} = \begin{pmatrix} k + k' & -k & -k' \\ -k & 2k & -k \\ -k' & -k & k + k' \end{pmatrix} , \qquad \mathsf{M} = \begin{pmatrix} m_\mathrm{O} & 0 & 0 \\ 0 & m_\mathrm{C} & 0 \\ 0 & 0 & m_\mathrm{O} \end{pmatrix} . $$ {#eq:eig-co2}
Tập M2 đã giải mô hình này với $k' = 0$ trong @ex:cpl-co2, và tỉ số hai tần số tìm được không đúng với số đo. Ở đây ta giữ lại $k'$, và để số liệu xác định nó. @fig:eig-co2-modes vẽ ba mode.

::: figure fig:eig-co2-modes {fig=f3-11-co2-modes width=1}
Ba mode của @eq:eig-co2 với một phân tử CO$_2$ thẳng, các mũi tên vẽ theo đúng tỉ lệ. (a) Mode không $(1, 1, 1)$: phân tử trượt đi như một khối, và không liên kết nào bị giãn. (b) Dao động co giãn đối xứng $(1, 0, -1)$: các nguyên tử oxy rời xa nhau rồi lại gần nhau, còn nguyên tử cacbon đứng yên. (c) Dao động co giãn phản đối xứng $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$: nguyên tử cacbon chuyển động ngược chiều với cả hai nguyên tử oxy. (d) Dao động uốn, một chuyển động vuông góc với đường thẳng của phân tử, mà mô hình trên đường thẳng không có.
:::

Mọi hàng của $\mathsf{K}$ đều có tổng bằng không. Vậy $\mathsf{K}(1, 1, 1) = \mathbf{0}$: khi cả phân tử dịch chuyển như một khối, ta có một vectơ riêng với $\omega = 0$, một **mode không**. Không có gì kéo phân tử trở lại, vì khi mọi nguyên tử cùng dịch chuyển như nhau thì không liên kết nào bị giãn. Mọi vật tự do đều có những mode như vậy, mỗi mode ứng với một cách vật chuyển động như một khối.

Hai mode còn lại suy ra từ tính đối xứng của phân tử. Hãy nhìn nó trong một tấm gương làm hai đầu đổi chỗ cho nhau. Trong gương, $\mathsf{K}$ và $\mathsf{M}$ vẫn thế, nhưng một dịch chuyển sang phải trở thành sang trái. Vậy qua gương, mỗi mode hoặc chẵn, với $x_3 = -x_1$, hoặc lẻ, với $x_3 = x_1$. Mode không và dao động co giãn phản đối xứng có $x_3 = x_1$, còn dao động co giãn đối xứng có $x_3 = -x_1$.

::: example ex:eig-co2 (Các liên kết của cacbon điôxit)
Hai dao động co giãn của CO$_2$ có các số sóng đo được $\tilde\nu_\mathrm{s} = \qty{1333}{cm^-1}$ và $\tilde\nu_\mathrm{a} = \qty{2349}{cm^-1}$ [@herzberg1945; @cccbdb2022]. Với $m_\mathrm{O} = \qty{15.995}{u}$ và $m_\mathrm{C} = \qty{12.000}{u}$, tìm các trị riêng của @eq:eig-co2, và từ đó tìm $k$ và $k'$.

*Ước lượng.* Liên kết C=O là liên kết đôi, nên nó phải cứng hơn một liên kết đơn, $k$ vào cỡ \qty{1000}{N/m}. Hai nguyên tử oxy không liên kết với nhau, nên $k'$ phải nhỏ hơn $k$ nhiều.

*Trị riêng.* Thử $\mathbf{a}_\mathrm{s} = (1, 0, -1)$. Khi đó $\mathsf{K}\mathbf{a}_\mathrm{s} = (k + 2k')(1, 0, -1)$, và nguyên tử cacbon không chuyển động, nên $m_\mathrm{O}\,\omega_\mathrm{s}^2 = k + 2k'$. Thử $\mathbf{a}_\mathrm{a} = (1, c, 1)$. Hàng thứ nhất cho $(k - kc) = \omega^2 m_\mathrm{O}$ và hàng thứ hai cho $2k(c - 1) = \omega^2 m_\mathrm{C}c$. Chia phương trình thứ hai cho phương trình thứ nhất được $c = -2m_\mathrm{O}/m_\mathrm{C}$, dạng mode giữ khối tâm đứng yên, và khi đó
$$ \omega_\mathrm{a}^2 = k\Big(\frac{1}{m_\mathrm{O}} + \frac{2}{m_\mathrm{C}}\Big) , \qquad \omega_\mathrm{s}^2 = \frac{k + 2k'}{m_\mathrm{O}} . $$
Lò xo $k'$ không bị giãn trong mode phản đối xứng, vì cả hai nguyên tử oxy chuyển động cùng chiều.

*Liên kết.* $\omega = 2\pi\const{c}\tilde\nu$ cho $\omega_\mathrm{a} = \qty{4.425e14}{rad/s}$ và $\omega_\mathrm{s} = \qty{2.511e14}{rad/s}$. Với $\qty{1}{u} = \qty{1.6605e-27}{kg}$, phương trình thứ nhất cho $k = \qty{1418}{N/m}$. Phương trình thứ hai cho $k + 2k' = \qty{1675}{N/m}$, nên $k' = \qty{128}{N/m}$, tức $0{,}090k$.

*Kiểm tra.* Với $k' = 0$, mô hình cho $\tilde\nu_\mathrm{s} = \tilde\nu_\mathrm{a}/\sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}} = \qty{1227}{cm^-1}$, thấp hơn giá trị đo được \qty{8}{\%}, như M2 đã thấy. Một lò xo bằng \qty{9}{\%} của liên kết lấp được khoảng chênh lệch này. Vết của $\mathsf{M}^{-1/2}\mathsf{K}\mathsf{M}^{-1/2}$ là $2(k + k')/m_\mathrm{O} + 2k/m_\mathrm{C}$, và nó bằng $0 + \omega_\mathrm{s}^2 + \omega_\mathrm{a}^2$, như bạn có thể tự kiểm tra.
:::

Ta dùng hai giá trị đo để tìm hai lò xo, nên phép khớp lúc nào cũng thành công, và nó không kiểm tra được gì. Muốn thử mô hình, ta cần một con số chưa dùng đến. Thay nguyên tử cacbon bằng cacbon-13: các lò xo không đổi, vì chúng do các electron tạo ra, nhưng $m_\mathrm{C}$ thì đổi. Khi đó mô hình dự đoán $\tilde\nu_\mathrm{a}$ cho $^{13}$CO$_2$, và @exr:eig-co2-isotope so sánh giá trị này với phép đo năm 1938 [@nielsen1938].

@fig:eig-co2-data so sánh mô hình với phổ đo được. Dao động co giãn đối xứng không làm thay đổi mômen lưỡng cực của phân tử, nên nó không hấp thụ ánh sáng hồng ngoại. Người ta quan sát nó trong tán xạ Raman. Dao động co giãn phản đối xứng có làm thay đổi mômen lưỡng cực, và dải mạnh của nó ở \qty{4.26}{\mu m} là dải mà một cảm biến CO$_2$ đo. Dao động uốn ở \qty{667}{cm^-1} là dải nhờ đó CO$_2$ trong không khí giữ lại nhiệt mà mặt đất bức xạ. Một mô hình trên một đường thẳng có ba tọa độ nên có ba mode. Phân tử thật có chín tọa độ, mỗi nguyên tử ba tọa độ. Ba trong số đó dành cho chuyển động tịnh tiến của cả phân tử, hai cho chuyển động quay, và bốn cho dao động. Bốn dao động này là hai dao động co giãn và hai dao động uốn, theo hai phương vuông góc với nhau và có cùng tần số.

::: figure fig:eig-co2-data {fig=f3-11-co2-data width=1}
Các dao động của CO$_2$, đo được và theo mô hình, biểu diễn bằng số sóng từ 0 đến \qty{2600}{cm^-1}. Hàng trên: các dao động cơ bản đo được, dao động uốn ở 667, dao động co giãn đối xứng ở 1333 và dao động co giãn phản đối xứng ở \qty{2349}{cm^-1} [@herzberg1945; @cccbdb2022]. Hàng giữa: mô hình đường thẳng với $k' = 0$ và $k$ khớp với dao động co giãn phản đối xứng, mô hình này đặt dao động co giãn đối xứng ở \qty{1227}{cm^-1}. Hàng dưới: mô hình với $k$ và $k' = 0{,}090k$ của @ex:eig-co2, khớp với cả hai dao động co giãn và không có dao động uốn. Mode không nằm ở 0 trong cả hai mô hình.
:::

## Các trục của một tấm phẳng đang quay

Một vật rắn quay với vận tốc góc $\boldsymbol{\omega}$ có mômen động lượng $\mathbf{L} = \mathsf{I}\boldsymbol{\omega}$, trong đó $\mathsf{I}$ là [tenxơ quán tính]{.idx} của nó. Với một tấm phẳng nằm trong mặt phẳng $xy$, quay quanh một trục nằm trong mặt phẳng đó và đi qua gốc tọa độ, $\mathsf{I}$ là ma trận 2 × 2
$$ \mathsf{I} = \begin{pmatrix} \int y^2\,\mathrm{d}m & -\int xy\,\mathrm{d}m \\ -\int xy\,\mathrm{d}m & \int x^2\,\mathrm{d}m \end{pmatrix} . $$ {#eq:eig-inertia}
Các phần tử đường chéo là các mômen quán tính đối với trục $x$ và trục $y$. Các phần tử còn lại, gọi là các tích quán tính, ghép cặp hai trục đó, giống như cách $k_\mathrm{c}$ ghép cặp hai con lắc. Ma trận này đối xứng, nên nó có hai trị riêng thực, các [mômen quán tính chính]{.idx key="mômen quán tính chính"}, và hai vectơ riêng vuông góc với nhau, các **trục quán tính chính**. Khi quay quanh một trục quán tính chính, vật có $\mathbf{L}$ cùng phương với $\boldsymbol{\omega}$. Khi quay quanh bất kì trục nào khác, $\mathbf{L}$ lệch khỏi trục và quay cùng với vật. Khi đó các ổ trục phải liên tục tác dụng một mômen lực lên trục quay, như tập M1 chỉ ra với một quả tạ đôi đặt nghiêng trong @sec:l-not-parallel-to-omega.

::: example ex:eig-plate (Một tấm phẳng quay quanh góc của nó)
Một tấm phẳng \qty{1.0}{kg}, kích thước \qty{0.30}{m} nhân \qty{0.20}{m}, quay quanh các trục nằm trong mặt phẳng của nó và đi qua một góc. Đặt góc đó tại gốc tọa độ, cạnh dài dọc theo $x$ và cạnh ngắn dọc theo $y$. Tìm các mômen quán tính chính và các trục quán tính chính.

*Ước lượng.* Khối lượng nằm ở phía trên bên phải của góc, nên trục có mômen quán tính nhỏ nhất phải hướng vào trong tấm, gần đường chéo ở góc $\arctan(0{,}20/0{,}30) = 33{,}7^\circ$.

*Ma trận.* Với một tấm đồng chất khối lượng $M$ và các cạnh $a = \qty{0.30}{m}$ và $b = \qty{0.20}{m}$, $\int y^2\,\mathrm{d}m = Mb^2/3$, $\int x^2\,\mathrm{d}m = Ma^2/3$ và $\int xy\,\mathrm{d}m = M(a/2)(b/2) = Mab/4$. Vậy, tính bằng \unit{kg m^2},
$$ \mathsf{I} = \begin{pmatrix} 0.01333 & -0.01500 \\ -0.01500 & 0.03000 \end{pmatrix} . $$

*Trị riêng.* Theo @eq:eig-sym2, $\lambda = 0{,}02167 \pm \sqrt{0{,}00833^2 + 0{,}01500^2} = 0{,}02167 \pm 0{,}01716$. Các mômen quán tính chính là \qty{0.00451}{kg m^2} và \qty{0.03883}{kg m^2}.

*Các trục.* Với mômen nhỏ hơn, hàng thứ nhất cho $(0{,}01333 - 0{,}00451)\,v_x = 0{,}01500\,v_y$, nên $v_y/v_x = 0{,}588$, và trục hợp với cạnh dài một góc $30{,}5^\circ$. Trục kia vuông góc với nó.

*Kiểm tra.* Trục nằm gần đường chéo, như đã ước lượng, nhưng không nằm trên đường chéo. Tổng các mômen quán tính chính, $0{,}04333$, bằng vết $M(a^2 + b^2)/3$, chính là mômen quán tính đối với trục $z$ đi qua góc, như định lí trục vuông góc @eq:perpendicular-axis cho biết.
:::

@fig:eig-plate-axes cho thấy điều gì xảy ra khi trục quay lệch khỏi các trục chính. Cho tấm quay quanh cạnh dài của nó, $\boldsymbol{\omega} = \omega(1, 0)$. Khi đó $\mathbf{L} = \omega(0{,}01333; -0{,}01500)$, lệch $48^\circ$ so với trục quay. Quanh trục ở góc $30{,}5^\circ$, $\mathbf{L}$ nằm dọc theo $\boldsymbol{\omega}$, và không cần mômen lực nào đối với góc của tấm. Trục quay vẫn phải kéo cho tâm của tấm chạy trên một đường tròn. Một bánh xe phải tránh được cả hai điều đó. Người ta cân bằng nó bằng cách gắn thêm các vật nặng nhỏ, cho tới khi trục quay đi qua khối tâm và là một trục quán tính chính.

::: figure fig:eig-plate-axes {fig=f3-11-plate-axes width=1}
Tấm phẳng của @ex:eig-plate, \qty{0.30}{m} nhân \qty{0.20}{m}, quay quanh góc của nó. (a) Hai trục quán tính chính (màu nhấn), hợp với cạnh dài các góc $30{,}5^\circ$ và $120{,}5^\circ$, cùng với đường chéo (nét đứt) để so sánh. (b) Mômen động lượng $\mathbf{L}$ khi quay với $\boldsymbol{\omega}$ dọc theo cạnh dài: $\mathbf{L}$ lệch $48^\circ$. (c) Khi quay dọc theo trục quán tính chính, $\mathbf{L}$ nằm dọc theo $\boldsymbol{\omega}$.
:::

::: check chk:eig-molecules
1. Chứng tỏ rằng dạng mode phản đối xứng $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$ giữ khối tâm của CO$_2$ đứng yên.
2. Vì sao ma trận $\mathsf{K}$ của mọi phân tử tự do đều có một trị riêng bằng không?
3. Tấm phẳng của @ex:eig-plate quay quanh cạnh ngắn của nó, $\boldsymbol{\omega} = \omega(0, 1)$. Tìm góc giữa $\mathbf{L}$ và $\boldsymbol{\omega}$.
:::

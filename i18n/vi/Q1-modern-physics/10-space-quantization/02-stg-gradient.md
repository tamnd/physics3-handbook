---
title: Lực trong từ trường không đều
source: content/Q1-modern-physics/10-space-quantization/02-stg-gradient.md
source_hash: "280e7ca9"
translator: agent
reviewed_by: ""
---

Muốn phân loại nguyên tử theo hướng nam châm của chúng, Stern cần một từ trường đẩy được nam châm chứ không chỉ làm nó quay. Từ trường đều không làm được điều đó. Nó kéo hai cực của kim la bàn bằng hai lực bằng nhau và ngược chiều. Kim quay, nhưng tâm của nó đứng yên. Từ trường mạnh ở bên này hơn bên kia thì kéo một cực mạnh hơn, và kim dịch chuyển. Mục này tìm lực ấy và vết mà vật lí cổ điển chờ đợi từ một chùm nguyên tử.

## Lực tác dụng lên một nam châm nhỏ

Nam châm có mômen từ cố định $\boldsymbol{\mu}$ thì có năng lượng $U = -\boldsymbol{\mu}\cdot\mathbf{B}$ trong từ trường $\mathbf{B}$ (@eq:mag-dipole-energy). Ở nơi năng lượng này thay đổi theo vị trí, một lực đẩy nam châm về phía năng lượng thấp hơn, $\mathbf{F} = -\nabla U$:
$$
\mathbf{F} = \nabla(\boldsymbol{\mu}\cdot\mathbf{B}).
$$ {#eq:stg-force}
Quy tắc này cần hai điều kiện. Mômen từ phải giữ nguyên độ lớn và hướng khi nam châm chuyển động. Nam châm cũng phải nhỏ so với khoảng cách mà trên đó từ trường thay đổi. Nguyên tử rộng một phần mười nanômét, còn từ trường thay đổi trên một phần mười milimét. Điều kiện thứ hai được thoả với hệ số một triệu. Trong từ trường đều, gradient bằng không và lực cũng bằng không, như với kim la bàn.

Trong nam châm của Gerlach và Stern, từ trường chủ yếu hướng theo một phương, trục $z$, và độ lớn của nó thay đổi nhanh nhất dọc theo $z$. Khi đó @eq:stg-force cho $F_z$ ba số hạng, mỗi số hạng ứng với một thành phần của $\boldsymbol{\mu}$. Mômen từ tuế sai quanh từ trường (@sec:stg-atomic-magnets), nên $\mu_x$ và $\mu_y$ quay nhiều vòng trong lúc nguyên tử bay. Nguyên tử ở trong nam châm khoảng $\qty{5.5e-5}{s}$, nên trong từ trường một tesla, mômen từ quỹ đạo quay khoảng $8 \times 10^5$ vòng. Các số hạng chứa $\mu_x$ và $\mu_y$ có trung bình bằng không, chỉ còn lại $\mu_z$:
$$
F_z = \mu_z\,\frac{\partial B_z}{\partial z}.
$$ {#eq:stg-force-z}
Từ trường không thể chỉ thay đổi dọc theo $z$. Đường sức từ không bao giờ bắt đầu hay kết thúc, nên $\nabla\cdot\mathbf{B} = 0$ và $\partial B_x/\partial x + \partial B_y/\partial y = -\partial B_z/\partial z$. Từ trường cũng thay đổi theo phương ngang, nhưng các thay đổi ấy tác dụng lên $\mu_x$ và $\mu_y$, và chuyển động tuế sai làm chúng triệt tiêu khi lấy trung bình. Lực chỉ phụ thuộc vào thành phần của mômen từ dọc theo từ trường và vào gradient $G = \partial B_z/\partial z$. @fig:stg-dipole-gradient cho thấy hai trường hợp cực biên.

::: figure fig:stg-dipole-gradient {fig=q1-10-dipole-gradient width=0.93}
Nam châm nhỏ trong từ trường tăng dần lên phía trên. (a) Mômen hướng theo từ trường đi lên, về phía từ trường mạnh hơn. (b) Mômen hướng ngược từ trường đi xuống. Lực là $F_z = \mu_z G$, @eq:stg-force-z.
:::

## Nam châm có gradient lớn

Gradient vài tesla trên mét, như gần một thanh nam châm, là quá yếu. Stern cần một từ trường thay đổi một tesla trên một milimét. Erwin Madelung gợi ý hình dạng của các má cực [@toennies2011]. Một cực có đầu là một lưỡi dao sắc, còn cực kia có một rãnh chạy dọc, @fig:stg-pole-pieces. Các đường sức dồn vào lưỡi dao, nên từ trường mạnh nhất ở đó và giảm nhanh khi ra xa. Gần lưỡi dao, gradient đạt khoảng $\qty{10}{T/cm}$, tức là $\qty{1000}{T/m}$ [@friedrich2003]. Gerlach và Stern đo nó ở bốn khoảng cách bên dưới lưỡi dao, @fig:stg-pole-pieces (b). Chùm là một dải hẹp chạy dọc theo lưỡi dao, thấp hơn nó một chút.

::: figure fig:stg-pole-pieces {fig=q1-10-pole-pieces width=1}
Mặt cắt nam châm của Gerlach và Stern. (a) Các đường sức tính cho một mô hình của các má cực [@mostafaeipour2024]. Nêm $64^\circ$ có đỉnh cao hơn một rãnh rộng $\qty{1.5}{mm}$ là $\qty{1}{mm}$. Các đường sức dồn vào lưỡi dao, nên từ trường mạnh nhất ở đó. Chùm chạy dọc theo lưỡi dao, đi vào trang giấy. (b) Gradient mà Gerlach và Stern đo bên dưới lưỡi dao [@gerlach1922b], đọc từ một hình vẽ lại [@mostafaeipour2024]. Nó giảm một nửa từ 0,15 đến $\qty{0.40}{mm}$.
:::

::: example ex:stg-force (Lực tác dụng lên một nguyên tử bạc)
Một nguyên tử bạc có $\mu_z = \mu_\mathrm{B}$ bay qua gradient $\qty{1000}{T/m}$. Nguyên tử có khối lượng $m_\mathrm{Ag} = \qty{1.791e-25}{kg}$. Tìm lực và so sánh nó với trọng lượng. Sau đó tìm độ lệch sau quãng $D = \qty{3.5}{cm}$ ở tốc độ $\qty{639}{m/s}$, một tốc độ điển hình trong chùm ở Mục 3.

Theo @eq:stg-force-z, $F_z = \qty{9.274e-24}{J/T} \times \qty{1000}{T/m} = \qty{9.27e-21}{N}$. Trọng lượng của nguyên tử là $\qty{1.757e-24}{N}$, nên lực từ lớn hơn 5280 lần. Gia tốc là $F_z/m_\mathrm{Ag} = \qty{5.18e4}{m/s^2}$. Chuyến bay mất $t = D/v = \qty{5.48e-5}{s}$, nên nguyên tử lệch sang bên $\tfrac12(F_z/m_\mathrm{Ag})t^2 = \qty{0.078}{mm}$. Nguyên tử có mômen ngược lại lệch về phía kia, nên hai nguyên tử sẽ cách nhau $\qty{0.155}{mm}$. Trong cùng thời gian ấy, trọng lực kéo nguyên tử xuống $\qty{15}{nm}$, một lượng ta có thể bỏ qua.
:::

## Chùm cổ điển phải cho vết thế nào

Trong lò, các nguyên tử va chạm liên tục, nên mômen của chúng hướng theo mọi phương với cùng xác suất. Hãy hình dung mỗi mômen là một mũi tên đi từ tâm một mặt cầu tới một điểm trên mặt cầu. Mọi hướng có cùng xác suất nghĩa là các điểm phủ đều mặt cầu, @fig:stg-classical-band. Điều đó nói gì về $\mu_z = \mu\cos\theta$?

::: derivation der:stg-classical-band (Sự phân bố của thành phần dọc theo từ trường)
Xét các mômen độ lớn $\mu$ có hướng phủ đều mặt cầu. Trên mặt cầu đơn vị, đới cầu nằm giữa các góc cực $\theta$ và $\theta + \mathrm{d}\theta$ có diện tích $2\pi\sin\theta\,\mathrm{d}\theta$, trên tổng số $4\pi$. Vậy phần mômen nằm trong đới ấy là
$$
\mathrm{d}P = \frac{1}{2}\sin\theta\,\mathrm{d}\theta = \frac{1}{2}\,\bigl|\mathrm{d}(\cos\theta)\bigr|.
$$ {#eq:stg-uniform-cos}
Mọi giá trị của $\cos\theta$ từ $-1$ đến $1$ có cùng xác suất. Do đó $\mu_z = \mu\cos\theta$ phân bố đều từ $-\mu$ đến $+\mu$. Archimedes đã tìm ra hình học đứng sau điều này. Một đới cầu có diện tích bằng đới cùng chiều cao trên mặt trụ bao quanh mặt cầu.
:::

Trong nam châm, không gì làm thay đổi sự phân bố này. Chân không tốt đến mức nguyên tử không gặp nguyên tử nào khác trên đường đi, nên không gì làm mômen của nó quay. Từ trường làm mỗi mômen tuế sai với góc không đổi, nên $\mu_z$ giữ nguyên. Ngay cả ở trạng thái cân bằng, các mômen cũng hầu như không xếp hàng, vì $\mu_\mathrm{B}B$ nhỏ hơn một phần nghìn của $k_\mathrm{B}T$ (@ex:stg-thermal). Vậy lực $\mu_zG$ nhận mọi giá trị từ $-\mu G$ đến $+\mu G$ với cùng xác suất. Với các nguyên tử cùng tốc độ, các độ lệch phủ đều một khoảng, từ độ lệch lớn nhất hướng lên tới độ lệch lớn nhất hướng xuống. Chùm thật có nhiều tốc độ. Nguyên tử chậm trải rộng, nguyên tử nhanh trải ít, nên tất cả chồng lên nhau ở giữa. Vết cổ điển là một dải duy nhất, dày nhất dọc theo đường giữa và không có khe hở, như ở @fig:stg-opening a.

::: figure fig:stg-classical-band {fig=q1-10-classical-band width=0.95}
Hướng ngẫu nhiên của 4000 mômen nguyên tử, lấy từ một lần rút ngẫu nhiên trên máy tính với hạt giống cố định. (a) Đầu mút của 400 mômen trên nửa mặt cầu phía trước. Chúng phủ đều bề mặt, và chỉ trông dày hơn ở mép vì ở đó bề mặt quay đi khỏi mắt ta. (b) Thành phần $\mu_z/\mu$ của cả 4000 mômen phân bố đều từ $-1$ đến $1$, @eq:stg-uniform-cos. Đường nét đứt là chiều cao kì vọng của mỗi cột.
:::

::: check chk:stg-gradient
1. Một kim la bàn nằm trong từ trường đều. Từ trường làm kim dịch chuyển, làm kim quay, hay cả hai?
2. Gradient trong nam châm tăng gấp đôi. Độ lệch của một nguyên tử thay đổi bao nhiêu lần?
3. Các mômen trong một chùm hướng ngẫu nhiên. Bao nhiêu phần trong số chúng có $\mu_z > \mu/2$?
:::

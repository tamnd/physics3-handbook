---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/08-mul-misconceptions.md
source_hash: "61221d63"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về tích phân bội và các đại lượng mà chúng cho là phổ biến, cả ở những sinh viên tính được các tích phân đó. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:mul-polar-element (Trong tọa độ cực, phần tử diện tích là dr dφ)
Hộp nhỏ giữa $r$ và $r + \mathrm{d}r$ và giữa $\varphi$ và $\varphi + \mathrm{d}\varphi$ có các cạnh $\mathrm{d}r$ và $r\,\mathrm{d}\varphi$, nên $\mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\varphi$ (@eq:mul-polar-element). Bỏ quên $r$, và "diện tích" của một đĩa ra $\int_0^{2\pi}\int_0^R \mathrm{d}r\,\mathrm{d}\varphi = 2\pi R$, một chiều dài. Đơn vị cho thấy lỗi đó, nhưng không cho thấy lỗi ở hệ số của một đĩa, ra $\tfrac13$ thay vì $\tfrac12$. Điều tương tự đúng trong ba chiều: phần tử có thừa số $s$ trong tọa độ trụ và $r^2\sin\theta$ trong tọa độ cầu, các Jacobian của @sec:mul-jacobian.
:::

::: misconception mis:mul-cm-on-body (Khối tâm nằm trên vật)
Khối tâm là một vị trí trung bình, và một giá trị trung bình có thể rơi vào chỗ không có khối lượng. Một vành có khối tâm ở khoảng trống chính giữa. Một sợi dây uốn thành nửa đường tròn bán kính $R$ có khối tâm cách tâm $2R/\pi = 0{,}637R$, bên trong nửa đường tròn và ở ngoài sợi dây (@sec:mul-polar). Cắt một chữ L từ bìa cứng, với hai cánh dài \qty{10}{cm} tính ở mép ngoài và rộng \qty{2}{cm}. Khối tâm của nó cách cả hai mép ngoài \qty{3.22}{cm}, nhưng tấm bìa chỉ kéo dài đến \qty{2}{cm} từ các mép đó (@fig:mul-misc-off-body). Một vận động viên nhảy cao uốn người qua xà có thể vượt xà trong khi khối tâm đi qua bên dưới xà (@exr:mul-high-jump).
:::

::: figure fig:mul-misc-off-body {fig=f3-04-misc-off-body width=0.9}
Ba vật có khối tâm (chấm màu nhấn) nằm ngoài vật. Một vành có khối tâm ở tâm của nó, và một sợi dây uốn thành nửa đường tròn bán kính $R$ có khối tâm cách tâm $2R/\pi$. Một chữ L bằng bìa với các cánh dài \qty{10}{cm} và rộng \qty{2}{cm} có khối tâm ở $(3{,}22;\ 3{,}22)$ cm tính từ góc ngoài, trong góc trống của chữ L.
:::

::: misconception mis:mul-order-limits (Đổi thứ tự lấy tích phân là đổi chỗ các tích phân)
Khi thứ tự thay đổi, các cận thay đổi, và phải đọc lại chúng từ hình vẽ (@sec:mul-double). Trên tam giác $0 \le y \le x \le 1$, trong các đơn vị không có tên, $\int_0^1\int_0^x y\,\mathrm{d}y\,\mathrm{d}x = \tfrac16$. Đổi chỗ hai tích phân và đổi chỗ các chữ trong các cận, thì $\int_0^1\int_0^y y\,\mathrm{d}x\,\mathrm{d}y = \tfrac13$: đó là tích phân trên nửa kia của hình vuông, $x \le y$. Các cận đúng của $x$ tại $y$ cố định chạy từ cạnh xiên đến cạnh phải, và $\int_0^1\int_y^1 y\,\mathrm{d}x\,\mathrm{d}y = \tfrac16$ như trước. Chỉ với một hình chữ nhật, các cận của hai thứ tự mới là cùng các con số.
:::

::: misconception mis:mul-heavier-slower (Một vật nặng hơn luôn lăn chậm hơn)
Trong @eq:mul-rolling của @sec:mul-cylindrical-spherical, khối lượng và bán kính triệt tiêu, và chỉ còn lại hệ số $\beta$. Một viên bi thép và một viên bi thủy tinh mất cùng \qty{1.81}{s} để lăn xuống con dốc của @ex:mul-rolling-race, nếu chúng lăn không trượt, và một quả cầu đồng chất ở kích thước bất kì cũng vậy. Một vành nặng thua một đĩa nhẹ. Một lon đầy và một lon rỗng đúng là lăn với tốc độ khác nhau, nhưng đó là vì súp trong lon đầy hầu như không quay theo lon (@sec:mul-cylindrical-spherical), chứ không phải vì lon đầy nặng hơn.
:::

::: misconception mis:mul-centre-larger (Khối lượng nằm ở đâu không ảnh hưởng đến mômen quán tính)
Mômen quán tính cân mỗi mẩu khối lượng với bình phương khoảng cách của nó đến trục (@eq:mul-plate-inertia). Với cùng khối lượng và bán kính, một vành có $I = MR^2$, một đĩa $\tfrac12 MR^2$, một quả cầu $\tfrac25 MR^2$ và Trái Đất $0{,}3307\,MR^2$. Khối lượng ở mép được tính đầy đủ, còn khối lượng gần trục hầu như không được tính. Đó là lí do một vận động viên trượt băng quay nhanh hơn khi thu tay vào, và lí do mômen quán tính của Trái Đất cho ta biết về nhân của nó (@sec:mul-earth), điều mà riêng khối lượng không làm được.
:::

::: misconception mis:mul-inertia-axis (Một vật có một mômen quán tính)
Một mômen quán tính thuộc về một vật và một trục. Một đĩa đồng chất có $\tfrac12 MR^2$ đối với trục của nó (@sec:mul-polar), $\tfrac14 MR^2$ đối với một đường kính, và $\tfrac32 MR^2$ đối với một trục vuông góc với đĩa đi qua một điểm trên vành đĩa (@fig:mul-misc-axis). Một thanh chiều dài $\ell$ có $M\ell^2/12$ đối với điểm giữa của nó và $M\ell^2/3$ đối với một đầu, gấp bốn lần. Hãy luôn gọi tên trục, và dùng định lí trục song song của @exr:mul-parallel-axis để dời trục.
:::

::: figure fig:mul-misc-axis {fig=f3-04-misc-axis width=0.9}
Một đĩa đồng chất và ba trục. Đối với trục đi qua tâm và vuông góc với đĩa, $I = \tfrac12 MR^2$; đối với một đường kính, $\tfrac14 MR^2$; đối với một trục song song đi qua vành đĩa, $\tfrac32 MR^2$ (màu nhấn). Các cột bên dưới cho thấy ba hệ số 0,25; 0,5 và 1,5 trên cùng một thang.
:::

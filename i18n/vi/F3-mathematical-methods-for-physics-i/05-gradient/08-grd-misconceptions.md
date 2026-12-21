---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/05-gradient/08-grd-misconceptions.md
source_hash: "6ae217ba"
translator: agent
reviewed_by: ""
---

Sáu ý nghĩ sai về trường và gradient là phổ biến, cả ở những học sinh tính được một gradient. Mỗi ý dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:grd-along-contours (Gradient hướng dọc theo các đường đồng mức)
Dọc theo một đường đồng mức, trường không thay đổi, nên với một bước $\mathrm{d}\mathbf{r}$ dọc theo đường đó $\mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r} = 0$ (@eq:grd-df trong @sec:grd-gradient). Gradient vuông góc với mọi bước dọc theo đường: nó cắt ngang các đường đồng mức, về phía các giá trị cao hơn (@fig:grd-gradient-map). Một người leo núi đi dọc theo một đường đồng mức thì ở nguyên một độ cao, còn đường lên dốc nhất thì cắt ngang các đường. Gió trên một bản đồ thời tiết thổi gần như dọc theo các đường đẳng áp, và điều đó có thể làm bạn hiểu sai. Lực đẩy của áp suất hướng ngang qua chúng, và sự quay của Trái Đất làm gió lệch đi (@exr:grd-weather-map).
:::

::: misconception mis:grd-only-arrows (Một trường chỉ được xác định ở những chỗ có vẽ mũi tên)
Các mũi tên của một bản đồ trường là các mẫu. Trường có giá trị tại mọi điểm giữa chúng, như gió vẫn thổi giữa các mũi tên của @fig:grd-wind và một nhiệt kế đặt giữa hai mũi tên của căn phòng vẫn chỉ một nhiệt độ. Một đường sức chạy giữa các mũi tên, và gradient tại một điểm dùng trường tại các điểm xung quanh nó. Lưới SRTM của @sec:grd-maps cho độ cao cách nhau \qty{30}{m}, nhưng mặt đất giữa các điểm lưới cũng có độ cao. Một con mương rộng \qty{10}{m} có thể nằm giữa hai điểm lưới, và lưới bỏ sót nó.
:::

::: misconception mis:grd-cold-attracts (Nhiệt chảy về phía lạnh vì cái lạnh hút nó)
Định luật Fourier $\mathbf{q} = -\lambda \nabla T$ (@eq:grd-fourier trong @sec:grd-gradient) chỉ dùng gradient tại điểm đó. Nhiệt không biết cửa sổ lạnh ở đâu. Mỗi mẩu nhỏ của căn phòng trao năng lượng cho các mẩu lạnh hơn ngay cạnh nó, và không có gì tác dụng từ xa. Trong bức tường gạch của @ex:grd-wall, gradient như nhau ở mọi độ sâu, và dòng nhiệt cũng vậy. Tại điểm D của @fig:grd-opening, gần cửa ra vào, nhiệt chảy gần như dọc theo tường của cửa, không thẳng tới cửa sổ. Ở chỗ nhiệt độ như nhau theo mọi hướng thì không có nhiệt chảy, dù xa hơn trời lạnh đến đâu.
:::

::: misconception mis:grd-same-units (Gradient của một trường có cùng đơn vị với trường)
Gradient là một độ thay đổi trên một đơn vị độ dài, nên đơn vị của nó là đơn vị của trường trên mét. Bức tường của @ex:grd-wall có \qty{16}{K} qua \qty{0.25}{m}, tức gradient \qty{64}{K/m}, không phải \qty{16}{K}. Trong @lab:grd-stairwell áp suất khoảng \qty{101}{kPa} và gradient của nó là \qty{11.7}{Pa/m}. Gradient của một độ cao là một độ cao trên một độ dài, tức một số thuần túy: ở sườn dốc của Núi Bà Đen nó bằng 0,46 (@ex:grd-srtm-slope). Kiểm tra đơn vị sẽ tìm ra lỗi: $\lambda \nabla T$ phải có đơn vị oát trên mét vuông.
:::

::: misconception mis:grd-steep-large (Các đường đồng mức sát nhau nghĩa là trường lớn)
Các đường đồng mức sát nhau nghĩa là gradient lớn, không phải giá trị lớn; giá trị đến từ nhãn của các đường (@sec:grd-scalar-fields). Trong @fig:grd-misc-steep, hai bản đồ có cùng một tỉ lệ và các đường cách nhau \qty{2}{m} độ cao. Vùng đất cao gần \qty{2000}{m} có các đường cách nhau \qty{40}{m} và gradient 0,05. Một đụn cát cao nhiều nhất \qty{12}{m} có các đường cách nhau 5 đến \qty{7}{m} và gradient lớn gấp tám lần. Đỉnh của một ngọn đồi có độ cao lớn nhất và gradient bằng không. Trong không khí, áp suất giảm \qty{12}{Pa/m} theo chiều lên, và chỉ khoảng \qty{1.6e-3}{Pa/m} theo chiều ngang trên một bản đồ thời tiết, ở cùng một áp suất (@exr:grd-weather-map).
:::

::: figure fig:grd-misc-steep {fig=f3-05-misc-steep width=1}
Hai bản đồ đường đồng mức cùng một tỉ lệ, hình vuông cạnh \qty{100}{m}, với các đường cách nhau \qty{2}{m}. (a) Vùng đất cao trên sườn một ngọn núi: các đường 2000, 2002 và \qty{2004}{m} cách nhau khoảng \qty{40}{m}, và gradient tại A là 0,05. (b) Một đụn cát trên bãi biển, cao nhiều nhất \qty{12}{m}: các vòng từ 2 đến \qty{10}{m} cách nhau 5 đến \qty{7}{m}, và gradient tại B là 0,40.
:::

::: misconception mis:grd-lines-paths (Đường sức là quỹ đạo của các vật)
Một đường sức đi theo hướng của trường (@sec:grd-vector-fields), và trường của một lực cho hướng của gia tốc, không phải của vận tốc. Một quả bóng ném trong phòng bay theo một đường cong cắt ngang các đường sức thẳng đứng của trọng trường (@fig:grd-misc-paths). Một trạm vũ trụ bay vòng quanh Trái Đất cắt ngang các đường sức, vốn hướng vào tâm (@ex:grd-gravity-orbit). Chỉ khi trường là một vận tốc, như với một dòng sông không thay đổi theo thời gian, thì một đường sức mới là quỹ đạo của một chiếc lá nhỏ trôi trên đó (@fig:grd-river).
:::

::: figure fig:grd-misc-paths {fig=f3-05-misc-paths width=1}
Một đường sức của trọng trường không phải là quỹ đạo của một vật. (a) Một quả bóng ném với vận tốc \qty{7.0}{m/s} và góc $45^\circ$ từ độ cao \qty{1.0}{m} trên mặt đất đi theo một đường cong (màu nhấn) cắt ngang các đường sức thẳng đứng (nét đứt). Tại mỗi điểm, vận tốc $\mathbf{v}$ của nó dọc theo đường cong, còn trường $\mathbf{g}$ dọc theo đường sức. (b) Một vệ tinh trên một đường tròn có bán kính bằng 1,8 lần bán kính Trái Đất (màu nhấn): vận tốc của nó vuông góc với đường sức đi qua nó.
:::

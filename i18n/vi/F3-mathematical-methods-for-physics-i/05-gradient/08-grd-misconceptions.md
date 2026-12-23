---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/05-gradient/08-grd-misconceptions.md
source_hash: "306c053f"
translator: agent
reviewed_by: ""
---

Nhiều bạn tính gradient không sai chỗ nào mà vẫn mắc một trong sáu quan niệm sai sau đây. Mỗi quan niệm đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:grd-along-contours (Gradient hướng dọc theo các đường đồng mức)
Dọc theo một đường đồng mức, trường không thay đổi. Vậy với một bước $\mathrm{d}\mathbf{r}$ dọc theo đường đó, $\mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r} = 0$ (@eq:grd-df trong @sec:grd-gradient). Gradient vuông góc với mọi bước như thế: nó cắt ngang các đường đồng mức, chỉ về phía giá trị cao hơn (@fig:grd-gradient-map). Người leo núi đi dọc theo một đường đồng mức thì vẫn ở nguyên độ cao, còn lối lên dốc nhất thì cắt ngang các đường. Trên bản đồ thời tiết, gió thổi gần như dọc theo các đường đẳng áp, và điều đó dễ làm bạn hiểu nhầm. Lực đẩy của áp suất vẫn vuông góc với chúng, chỉ là Trái Đất quay làm đường đi của gió lệch đi (@exr:grd-weather-map).
:::

::: misconception mis:grd-only-arrows (Một trường chỉ được xác định ở những chỗ có vẽ mũi tên)
Các mũi tên trên bản đồ trường chỉ là các mẫu. Trường có giá trị tại mọi điểm ở giữa. Gió vẫn thổi ở giữa các mũi tên của @fig:grd-wind, và nhiệt kế đặt giữa hai mũi tên trong căn phòng vẫn chỉ một nhiệt độ. Lưới SRTM ở @sec:grd-maps chỉ có số liệu cứ mỗi \qty{30}{m}, nhưng mặt đất giữa các điểm lưới cũng có độ cao. Một con mương rộng \qty{10}{m} có thể nằm lọt giữa hai điểm lưới, và lưới bỏ sót nó.
:::

::: misconception mis:grd-cold-attracts (Nhiệt truyền về phía lạnh vì cái lạnh hút nó)
Định luật Fourier $\mathbf{q} = -\lambda \nabla T$ (@eq:grd-fourier trong @sec:grd-gradient) chỉ chứa gradient tại đúng điểm đang xét. Nhiệt không biết cửa sổ lạnh ở đâu. Mỗi phần nhỏ của căn phòng truyền năng lượng cho phần lạnh hơn ngay cạnh, và không có gì tác dụng từ xa. Trong bức tường nét đứt ở @ex:grd-wall, gradient như nhau ở mọi độ sâu, và mật độ dòng nhiệt cũng vậy. Tại điểm D ở @fig:grd-opening, gần cửa ra vào, nhiệt truyền gần như dọc theo bức tường có cửa, chứ không thẳng tới cửa sổ. Chỗ nào gradient bằng không thì nhiệt không truyền, dù ở xa hơn có lạnh đến đâu.
:::

::: misconception mis:grd-same-units (Gradient của một trường có cùng đơn vị với trường)
Gradient là độ thay đổi trên một đơn vị độ dài, nên đơn vị của nó là đơn vị của trường chia cho mét. Hai mặt tường ở @ex:grd-wall chênh nhau \qty{16}{K} trên \qty{0.25}{m}, nên gradient là \qty{64}{K/m}, không phải \qty{16}{K}. Trong @lab:grd-stairwell, áp suất khoảng \qty{101}{kPa}, còn gradient của áp suất là \qty{11.7}{Pa/m}. Gradient của độ cao là độ cao chia cho độ dài, tức một số thuần túy: trên sườn dốc của Núi Bà Đen, nó bằng 0,46 (@ex:grd-srtm-slope). Chỉ cần kiểm tra đơn vị là thấy lỗi: $\lambda \nabla T$ phải có đơn vị oát trên mét vuông.
:::

::: misconception mis:grd-steep-large (Các đường đồng mức sát nhau nghĩa là trường lớn)
Các đường đồng mức sát nhau nghĩa là gradient lớn, không phải giá trị lớn. Muốn biết giá trị, hãy đọc nhãn của các đường (@sec:grd-scalar-fields). Hai bản đồ ở @fig:grd-misc-steep có cùng tỉ lệ, và hai đường liền nhau chênh nhau \qty{2}{m} độ cao. Trên vùng đất cao gần \qty{2000}{m}, các đường cách nhau \qty{40}{m}, và gradient là 0,05. Trên một đụn cát cao nhiều nhất \qty{12}{m}, các đường cách nhau 5 đến \qty{7}{m}, và gradient lớn gấp tám lần. Ở đỉnh đồi, độ cao lớn nhất mà gradient bằng không. Trong không khí, khi lên cao, áp suất giảm \qty{12}{Pa/m}. Còn theo phương ngang trên bản đồ thời tiết, áp suất chỉ thay đổi khoảng \qty{1.6e-3}{Pa/m}, dù bản thân áp suất vẫn như nhau (@exr:grd-weather-map).
:::

::: figure fig:grd-misc-steep {fig=f3-05-misc-steep width=1}
Hai bản đồ đường đồng mức cùng một tỉ lệ, hình vuông cạnh \qty{100}{m}, với các đường cách nhau \qty{2}{m}. (a) Vùng đất cao trên sườn một ngọn núi: các đường 2000, 2002 và \qty{2004}{m} cách nhau khoảng \qty{40}{m}, và gradient tại A là 0,05. (b) Một đụn cát trên bãi biển, cao nhiều nhất \qty{12}{m}: các vòng từ 2 đến \qty{10}{m} cách nhau 5 đến \qty{7}{m}, và gradient tại B là 0,40.
:::

::: misconception mis:grd-lines-paths (Đường sức là quỹ đạo của các vật)
Đường sức đi theo hướng của trường (@sec:grd-vector-fields), mà trường của một lực cho hướng của gia tốc, không phải của vận tốc. Quả bóng ném trong phòng bay theo một đường cong cắt ngang các đường sức thẳng đứng của trọng trường (@fig:grd-misc-paths). Trạm vũ trụ bay vòng quanh Trái Đất, cắt ngang các đường sức hướng vào tâm (@ex:grd-gravity-orbit). Chỉ khi trường là vận tốc, như với một dòng sông không đổi theo thời gian, đường sức mới là quỹ đạo của một chiếc lá nhỏ trôi trên đó (@fig:grd-river).
:::

::: figure fig:grd-misc-paths {fig=f3-05-misc-paths width=1}
Một đường sức của trọng trường không phải là quỹ đạo của một vật. (a) Một quả bóng ném với vận tốc \qty{7.0}{m/s} và góc $45^\circ$ từ độ cao \qty{1.0}{m} trên mặt đất đi theo một đường cong (màu nhấn) cắt ngang các đường sức thẳng đứng (nét đứt). Tại mỗi điểm, vận tốc $\mathbf{v}$ của nó dọc theo đường cong, còn trường $\mathbf{g}$ dọc theo đường sức. (b) Một vệ tinh trên một đường tròn có bán kính bằng 1,8 lần bán kính Trái Đất (màu nhấn): vận tốc của nó vuông góc với đường sức đi qua nó.
:::

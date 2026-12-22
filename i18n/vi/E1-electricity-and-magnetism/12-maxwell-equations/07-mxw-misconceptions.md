---
title: Quan niệm sai
source: content/E1-electricity-and-magnetism/12-maxwell-equations/07-mxw-misconceptions.md
source_hash: "2e53a22f"
translator: agent:m1ch12
reviewed_by: ""
---

Năm [quan niệm sai về các phương trình Maxwell]{.idx key="quan niệm sai!về các phương trình Maxwell"} rất phổ biến, kể cả ở những học sinh giải được các bài tập của chương này. Dưới đây, mỗi quan niệm đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:mxw-displacement-charges (Dòng điện dịch là một dòng điện tích)
Trong chân không, dòng điện dịch là một điện trường biến thiên và không gì khác. Giữa hai bản của một tụ điện trong không khí, không có điện tích nào đi qua khe, nhưng $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ tạo ra từ trường như một dòng điện (@def:mxw-displacement, @sec:mxw-displacement). Trong một điện môi, một phần của $\partial\mathbf{D}/\partial t$ là dòng điện phân cực của các điện tích liên kết, nhưng phần $\varepsilon_0\,\partial\mathbf{E}/\partial t$ vẫn là một trường (@ex:mxw-dielectric-gap). Cái tên bắt nguồn từ mô hình của Maxwell, trong đó chân không là một môi trường có các phần dịch chuyển. @fig:mxw-mis-charges so sánh ba trường hợp.
:::

::: figure fig:mxw-mis-charges {fig=e1-12-mis-charges width=0.8}
Tổng dòng điện gồm những gì. Trong một dây đồng, các điện tích chuyển động mang toàn bộ dòng; ở \qty{50}{Hz}, điện trường biến thiên chỉ thêm khoảng 5 phần $10^{17}$. Trong khe của một tụ điện trong không khí, điện trường biến thiên mang toàn bộ dòng. Trong một khe chứa đầy giấy, các điện tích liên kết mang 63 phần trăm và điện trường biến thiên mang 37 phần trăm.
:::

::: misconception mis:mxw-only-capacitors (Dòng điện dịch chỉ có giữa hai bản của một tụ điện)
Nó có ở mọi nơi điện trường biến thiên. Nó có quanh một quả cầu rò điện tích (@ex:mxw-leaking-sphere), trong đất dưới một cột ăng ten phát thanh, và trong mọi sóng điện từ, nơi nó là dòng điện duy nhất. Trong kim loại ở tần số thấp, nó rất nhỏ so với dòng điện tích (@sec:mxw-displacement), vì vậy tụ điện là nơi dễ thấy nó nhất. @fig:mxw-mis-everywhere cho thấy hai nơi hoàn toàn không có bản tụ.
:::

::: figure fig:mxw-mis-everywhere {fig=e1-12-mis-everywhere width=1}
Dòng điện dịch có ở mọi nơi $\mathbf{E}$ biến thiên. (a) Quanh một cột ăng ten phát thanh, điện trường trong không khí giữa cột và mặt đất tăng giảm theo tín hiệu, và một dòng điện dịch đi qua không khí. (b) Trong một sóng ở không gian trống, $\varepsilon_0\,\partial\mathbf{E}/\partial t$ đi trước $\mathbf{E}$ một phần tư bước sóng, và nó là dòng điện duy nhất ở đó.
:::

::: misconception mis:mxw-vacuum-only (Các phương trình Maxwell chỉ đúng trong chân không)
Bốn phương trình cũng đúng trong vật chất, nếu $\rho$ và $\mathbf{J}$ tính mọi điện tích, kể cả các điện tích liên kết. Dạng với $\mathbf{D}$ và $\mathbf{H}$ là cùng hệ phương trình đó, với các điện tích và dòng điện liên kết được giấu trong hai trường mới (@sec:mxw-matter). Chỉ có một thứ phụ thuộc vào vật liệu: mối liên hệ giữa $\mathbf{D}$ và $\mathbf{E}$, giữa $\mathbf{H}$ và $\mathbf{B}$. Mối liên hệ đó là một mô hình, không phải một định luật. @fig:mxw-mis-matter tách hai phần này ra.
:::

::: figure fig:mxw-mis-matter {fig=e1-12-mis-matter width=1}
Trong vật chất, các định luật vẫn là bốn phương trình đó, viết với $\mathbf{D}$ và $\mathbf{H}$. Vật liệu đi vào qua các mối liên hệ giữa các trường, một mô hình cho một vật liệu. Các định luật và mô hình cùng nhau cho $\mathbf{E}$ và $\mathbf{B}$.
:::

::: misconception mis:mxw-independent (Bốn phương trình là bốn định luật độc lập)
Hai phương trình divergence suy ra từ hai phương trình rôta, một khi chúng đúng tại một thời điểm và điện tích được bảo toàn (@sec:mxw-conservation). Các phương trình rôta đưa các trường tiến theo thời gian, còn các phương trình divergence là điều kiện ban đầu. Sự bảo toàn điện tích cũng không phải là định luật thứ năm: nó suy ra từ định luật Ampère-Maxwell và định luật Gauss cùng nhau (@eq:mxw-continuity). @fig:mxw-mis-independent cho thấy điều gì suy ra từ điều gì.
:::

::: figure fig:mxw-mis-independent {fig=e1-12-mis-independent width=1}
Điều gì suy ra từ điều gì. Divergence của định luật Faraday giữ cho $\nabla\cdot\mathbf{B} = 0$ luôn đúng. Divergence của định luật Ampère-Maxwell, cùng với định luật Gauss, cho sự bảo toàn điện tích.
:::

::: misconception mis:mxw-c-defined (Tốc độ ánh sáng được định nghĩa bởi hai hằng số của các lực)
Các phương trình dự đoán rằng sóng truyền với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$, và năm 1856 tốc độ này được đo chỉ bằng các lực (@xp:mxw-weber-kohlrausch). Tuy nhiên, từ năm 1983, $c$ là một số chính xác dùng để định nghĩa mét, và từ năm 2019 $\mu_0$ được đo còn $\varepsilon_0 = 1/(\mu_0 c^2)$ suy ra từ nó (@sec:mxw-c-lab). Vì vậy ngày nay tốc độ định nghĩa các đơn vị, còn hai hằng số được đo. @fig:mxw-mis-c-defined so sánh hai cách.
:::

::: figure fig:mxw-mis-c-defined {fig=e1-12-mis-c-defined width=1}
Cái gì được đo và cái gì suy ra. (a) Năm 1856, các lực cho $\varepsilon_0$ và $\mu_0$, và tốc độ được suy ra. (b) Từ năm 2019, $c$ là chính xác và định nghĩa mét, $\mu_0$ được đo, và $\varepsilon_0$ được suy ra.
:::

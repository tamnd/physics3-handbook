---
title: Những quan niệm sai
source: content/M3-analytical-mechanics/01-constraints/09-cns-misconceptions.md
source_hash: "c518c272"
translator: agent:m1ch12
reviewed_by: ""
---

Sáu [quan niệm sai]{.idx key="quan niệm sai!về liên kết"} về liên kết và công ảo thường gặp, kể cả ở những sinh viên giải được các bài toán của chương này. Mỗi quan niệm dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:cns-force-perpendicular (Lực của một liên kết luôn vuông góc với chuyển động)
Lực đẩy của một dây nhẵn cố định vuông góc với dây, và do đó vuông góc với chuyển động của hạt cườm. Một dây chuyển động phá vỡ quy tắc này. Vòng dây quay đẩy hạt cườm theo phương ngang, theo hướng mà hạt cườm chuyển động quanh trục, và sinh công lên nó (@sec:cns-holonomic). Một thanh cứng kéo mỗi hạt trong hai hạt của nó dọc theo thanh, phương này không nhất thiết vuông góc với chuyển động của hạt nào; chỉ tổng của hai công là bằng không. Điều đúng cho mọi liên kết lí tưởng thì yếu hơn: các lực của nó không sinh công trong một dịch chuyển ảo (@eq:cns-ideal, @fig:cns-virtual-real).
:::

::: misconception mis:cns-virtual-is-real (Một dịch chuyển ảo là một dịch chuyển thực nhỏ)
Một dịch chuyển thực xảy ra trong một thời gian $\mathrm{d}t$, và các liên kết có thể chuyển động trong lúc đó. Một dịch chuyển ảo được thực hiện tại một thời điểm đứng yên, và nó không nhất thiết phải xảy ra (@sec:cns-virtual-displacement). Hai dịch chuyển khác nhau ở chuyển động của các liên kết, số hạng $(\partial\mathbf{r}_i/\partial t)\,\mathrm{d}t$ của @eq:cns-real-displacement. Trên vòng dây quay, dịch chuyển thực của hạt cườm rời khỏi vòng dây như nó đã nằm, trong khi mọi dịch chuyển ảo đều ở trên nó (@fig:cns-virtual-real). Một hạt cườm nằm yên tại điểm thấp nhất của một vòng dây cố định không có dịch chuyển thực, nhưng nó có các dịch chuyển ảo theo cả hai chiều dọc theo dây.
:::

::: misconception mis:cns-always-3n (Một hệ N hạt có 3N bậc tự do)
Chỉ các hạt tự do mới như vậy. Mỗi liên kết holonom độc lập lấy đi một bậc tự do, nên $n = 3N - k$ (@eq:cns-count). Một con lắc kép có hai hạt và hai bậc tự do, không phải sáu (@ex:cns-double-pendulum-count). Một vật rắn có cỡ $10^{23}$ nguyên tử và sáu bậc tự do, vì ba điểm của nó xác định mọi điểm khác (@sec:cns-degrees-of-freedom). Chuyển động lăn làm cho việc đếm tinh tế hơn nữa: một đồng xu trên mặt bàn có bốn tọa độ nhưng chỉ có hai vận tốc độc lập (@sec:cns-rolling).
:::

::: misconception mis:cns-rolling-work (Ma sát tại một chỗ tiếp xúc lăn sinh công)
Với một vật lăn không trượt, điểm tiếp xúc đứng yên trong một khoảnh khắc (@def:rolling-without-slipping). Ma sát tác dụng tại điểm đó, nên nó không sinh công, dù thực hay ảo (@sec:cns-virtual-displacement, @fig:cns-ideal). Nó chuyển năng lượng giữa chuyển động của tâm và chuyển động quay, và tổng hai phần chuyển đó bằng không. Một quả bóng thật đúng là chậm dần khi nó lăn trên thảm. Sự hao hụt đó đến từ tấm thảm và quả bóng bị biến dạng tại chỗ tiếp xúc, không phải từ ma sát của liên kết lăn.
:::

::: misconception mis:cns-nonholonomic-fewer (Một hệ không holonom đến được ít chỗ hơn)
Một đồng xu lăn không thể trượt ngang, nhưng nó đến được mọi vị trí và mọi hướng trên mặt bàn, với mặt của nó quay theo bất kì cách nào (@sec:cns-rolling). Một chiếc ô tô cũng không thể đi ngang, và nó đỗ được vào chỗ bằng ba lần di chuyển (@fig:cns-parking). Một liên kết không holonom giới hạn các vận tốc tại mỗi thời điểm, không giới hạn những chỗ mà hệ đến được. Đó là lí do nó không thể được viết thành một phương trình giữa các tọa độ: một phương trình như vậy sẽ cấm một số chỗ. Hai đường đi có cùng hai đầu có thể để mặt của đồng xu quay những lượng khác nhau (@fig:cns-two-paths).
:::

::: misconception mis:cns-coordinates-units (Các tọa độ suy rộng phải là độ dài hoặc góc)
Bất kì tập $n$ số nào xác định được cấu hình đều dùng được (@sec:cns-generalized-coordinates). Độ cao $z = -R\cos\theta$ của hạt cườm xác định nó trên một nửa vòng dây. Một tọa độ cũng có thể là một diện tích, một thể tích, hay một số không có đơn vị. Khi đó lực suy rộng của nó có đơn vị là đơn vị năng lượng chia cho đơn vị của tọa độ, như @eq:cns-generalized-force cho thấy. Độ dài và góc thường gặp vì chúng làm cho động năng đơn giản, không phải vì phương pháp cần chúng.
:::

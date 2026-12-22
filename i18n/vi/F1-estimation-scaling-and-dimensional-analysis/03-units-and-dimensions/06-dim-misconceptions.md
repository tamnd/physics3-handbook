---
title: "Các quan niệm sai"
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/06-dim-misconceptions.md
source_hash: "8489d7c0"
translator: agent:f1
reviewed_by: ""
---

Có sáu ý sai thường gặp về đơn vị và thứ nguyên.

::: misconception mis:dim-unit-is-dimension (Đơn vị và thứ nguyên là một)
Mét, foot và năm ánh sáng là ba đơn vị của cùng một thứ nguyên, $\mathsf{L}$ (@sec:dim-dimensions). Một đơn vị là một độ lớn mà mọi người thống nhất với nhau, còn một thứ nguyên là loại của đại lượng. Hai đại lượng có cùng thứ nguyên có thể cộng được sau khi đổi về cùng một đơn vị. Hai đại lượng khác thứ nguyên không bao giờ cộng được.
:::

::: misconception mis:dim-dimensionless-empty (Một đại lượng không thứ nguyên thì không có ý nghĩa)
Biến dạng 0,25 nói rằng một sợi dây dài hơn trước một phần tư, và góc 1,5 rad nói rằng cung dài bằng một bán kính rưỡi (@sec:dim-dimensionless). Con số như nhau trong mọi đơn vị, và điều đó làm nó hữu ích hơn chứ không kém đi. Chương 5 xây dựng cả những định luật vật lí từ những con số như vậy.
:::

::: misconception mis:dim-homogeneous-right (Một công thức đồng nhất thì đúng)
Tính đồng nhất là một phép kiểm tra mà một công thức phải qua được, không phải một chứng minh rằng nó đúng. Công thức $s = ut + at^{2}$ đồng nhất nhưng sai một thừa số $\frac{1}{2}$ (@sec:dim-homogeneity). Phép kiểm tra tìm ra một lũy thừa sai hay một đại lượng bị thiếu, nhưng nó không tìm ra được một số thuần túy sai.
:::

::: misconception mis:dim-log-of-length (Có thể lấy lôgarit của 5 m)
Lôgarit, hàm mũ và hàm sin nhận các số thuần túy. Một trục lôgarit ghi theo mét vẽ lôgarit của độ dài chia cho 1 m, và một phép đổi đơn vị dời trục đi nhưng không đổi khoảng cách giữa các vạch (@sec:dim-homogeneity). Hãy viết $\ln(x/x_0)$ với một $x_0$ được nêu rõ.
:::

::: misconception mis:dim-degree-derivative (Độ và rađian cho cùng một đạo hàm của sin)
Với $\theta$ tính bằng độ, $\mathrm{d}(\sin\theta)/\mathrm{d}\theta = (\pi/180)\cos\theta$, nhỏ hơn quy tắc của giải tích một thừa số 0,01745 (@sec:dim-dimensionless). Quy tắc $\mathrm{d}(\sin\theta)/\mathrm{d}\theta = \cos\theta$ chỉ đúng với rađian. Hãy viết góc theo rađian trước khi lấy một đạo hàm hay một chuỗi.
:::

::: misconception mis:dim-constant-no-unit (Một hằng số trong công thức không có đơn vị)
Số 20 của quy tắc $d = v + v^{2}/20$ là 20 mph²/ft, và theo đơn vị SI nó là gia tốc $2a_\text{b} = 13.1$ m/s² (@sec:dim-stopping-lab). Một hằng số làm hai vế của một quy tắc khớp nhau mang các đơn vị còn thiếu. Hãy tìm đơn vị của nó trước khi dùng quy tắc với các đơn vị khác.
:::

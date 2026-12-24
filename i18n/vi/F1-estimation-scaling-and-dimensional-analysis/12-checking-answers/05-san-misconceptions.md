---
title: "Các quan niệm sai"
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/05-san-misconceptions.md
source_hash: "ed2847c5"
translator: agent:f1
reviewed_by: ""
---

Sáu ý sai về việc kiểm tra đáp số là phổ biến.

::: misconception mis:san-units-enough (Một công thức qua được phép kiểm tra đơn vị là đúng)
Phép kiểm tra đơn vị tìm ra một số hạng sai thứ nguyên, nhưng không tìm ra một con số sai. Tầm xa $v^{2}\sin\theta\cos\theta/g$ có đơn vị đúng và bằng một nửa tầm xa thật. Một con số theo pound-lực giây được đọc như niutơn giây có thứ nguyên đúng và nhỏ hơn 4,45 lần (@sec:san-units, @sec:san-limits).
:::

::: misconception mis:san-computer (Kết quả của máy tính không cần kiểm tra)
Một máy tính làm đúng những gì chương trình và dữ liệu vào của nó nói. Phần mềm của Mars Climate Orbiter đã chạy nhiều tháng, và mỗi bước tự nó đều đúng. Lỗi nằm trong một tệp giữa hai chương trình, và các con số của nó trông hợp lí (@sec:san-units).
:::

::: misconception mis:san-new-physics (Một kết quả đáng ngạc nhiên nghĩa là vật lí mới)
Một điều ngạc nhiên lớn thường là một lỗi hơn nhiều so với một khám phá. Các neutrino của OPERA dường như nhanh hơn ánh sáng $2.5 \times 10^{-5}$, gấp mười nghìn lần cận từ SN 1987A. Nguyên nhân là một sợi cáp không được nối đúng cách (@sec:san-size).
:::

::: misconception mis:san-rounding (Làm tròn ở mỗi bước không gây hại gì)
Mỗi lần làm tròn thêm một sai số, và các sai số cộng dồn qua nhiều bước. Hiệu của hai số gần nhau có thể mất hết các chữ số của nó. 60,7 ns của OPERA ở @sec:san-size chỉ bằng 25 phần triệu thời gian của ánh sáng, nên thời gian của ánh sáng làm tròn còn bốn chữ số sẽ che mất chúng. Hãy giữ nhiều hơn mức cần hai hoặc ba chữ số ở các bước giữa, và chỉ làm tròn kết quả (@exr:san-rounding).
:::

::: misconception mis:san-one-case (Kiểm tra một trường hợp đặc biệt là đủ)
Mỗi trường hợp chỉ kiểm tra một phần của công thức. Tầm xa $v^{2}\sin\theta/g$ qua được trường hợp $\theta = 0$ và không qua được trường hợp $\theta = 90°$. Hãy kiểm tra mọi giới hạn mà bạn biết, tính đối xứng và dấu (@sec:san-limits).
:::

::: misconception mis:san-two-methods (Nếu hai cách cho cùng kết quả thì cả hai đều đúng)
Hai cách dùng chung một dữ liệu vào thì cũng chung sai số của nó. Hai chương trình đọc cùng một tệp của Mars Climate Orbiter sẽ cùng cho một quỹ đạo sai. Một phép kiểm tra chỉ có ích khi nó không dùng chung bước có thể sai (@sec:san-units, @exr:san-two-methods).
:::

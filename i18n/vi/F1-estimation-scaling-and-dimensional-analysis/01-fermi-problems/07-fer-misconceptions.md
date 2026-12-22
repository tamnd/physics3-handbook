---
title: Các quan niệm sai
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/07-fer-misconceptions.md
source_hash: "6f46626c"
translator: agent:f1
reviewed_by: ""
---

Sáu ý tưởng sai về ước lượng là phổ biến, cả ở những người làm được các phép tính của chương này. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:fer-guess-worthless (Một ước lượng không có số liệu là một giá trị đoán, và một giá trị đoán không có giá trị gì)
Một ước lượng Fermi là một giá trị đoán với một hệ số bất định được nêu ra, và số liệu có thể kiểm tra khẳng định đó. Cây của số thợ lên dây đàn piano không dùng số đếm thợ nào. Nó cho một thợ lên dây cho mỗi 60 000 người, và số đếm của BLS cho cả nước khớp trong phạm vi 5 % (@sec:fer-checking). Cả 12 điểm của @fig:fer-tuners-bls nằm trong hệ số bất định 2,64. Những mẩu giấy của Fermi cho năng lượng của Trinity trong phạm vi một hệ số 2,5 (@fig:fer-opening). Một giá trị đoán với các cận mà bạn bảo vệ được mang theo điều bạn biết, và cây cho thấy điều đó.
:::

::: misconception mis:fer-more-factors (Nhiều thừa số hơn làm ước lượng tệ hơn)
Mỗi thừa số thêm một độ trải, nhưng các độ trải cộng theo căn bậc hai của tổng bình phương, không phải theo tổng (@eq:fer-spread-sum, @sec:fer-errors-cancel). Hãy đoán số thợ lên dây ở Chicago trong một bước, là 50 đến 5000. Độ trải là $\tfrac12 \ln 100 = 2.30$, một hệ số bất định 10. Cây bốn thừa số cho 2,64 (@ex:fer-tuner-spread). Thêm thừa số có ích khi mỗi thừa số mới dễ đoán hơn thừa số mà nó thay thế. Nó không có ích khi bạn tách một thừa số thành các phần mà bạn không biết rõ hơn, hoặc thành các phần có chung một sai số.
:::

::: misconception mis:fer-arithmetic-middle (Điểm giữa của hai cận là trung bình cộng của chúng)
Với một thừa số trong một tích, điều quan trọng là tỉ số của giá trị đoán với giá trị thật. Với hai cận 10 và 1000, trung bình cộng 505 bằng 50 lần cận dưới và một nửa cận trên. Trung bình nhân 100 cách mỗi cận một hệ số 10 (@sec:fer-bounds, @eq:fer-geomean, @fig:fer-bounds-axes). Hai trung bình chỉ gần nhau khi hai cận gần nhau: với hai cận cách nhau một hệ số 2, chúng khác nhau 6 %. Quy tắc này áp dụng cho một đại lượng chỉ có thể dương. Với một nhiệt độ theo độ Celsius, nó không có nghĩa.
:::

::: misconception mis:fer-worst-case (Độ bất định của một tích là tích các độ bất định)
Đó là trường hợp xấu nhất, khi mọi giá trị đoán nằm ở cận xấu nhất của nó theo cùng một hướng. Các sai số độc lập bù trừ nhau một phần. Năm thừa số, mỗi thừa số bất định một hệ số 3, có trường hợp xấu nhất $3^{5} = 243$, nhưng hệ số bất định là $3^{\sqrt 5} = 12$ (@sec:fer-errors-cancel, @eq:fer-n-factors, @fig:fer-spread-vs-n). Trong mô phỏng số thợ lên dây ở @fig:fer-monte-carlo, khoảng hai phần ba số lần chạy nằm trong hệ số 2,64, và trường hợp xấu nhất, một hệ số 6,0, rộng hơn nhiều. Trường hợp xấu nhất chỉ đúng với các sai số có chung một nguyên nhân. Một giá trị đoán dùng hai lần, như cạnh của một phòng vuông, cộng độ trải của nó hai lần (@eq:fer-spread-cov).
:::

::: misconception mis:fer-many-digits (Một đáp số nhiều chữ số hơn thì chính xác hơn)
Cây của số thợ lên dây cho 156,8 trên máy tính, nhưng hệ số bất định của nó là 2,64: giá trị thật nằm giữa 59 và 414, với tỉ lệ cược hai ăn một. Chữ số thứ hai của 157 mang ít thông tin, và chữ số thứ ba không mang thông tin nào. Hãy cho đáp số là "khoảng 160" và khoảng của nó, như @sec:fer-errors-cancel làm. Các chữ số của một đáp số phải nói bạn biết nó rõ đến đâu. Một con số dài che đi phần có ích nhất của kết quả, hệ số bất định của nó.
:::

::: misconception mis:fer-agreement-means (Một sự khớp sát cho thấy một ước lượng tốt, và một lần trượt cho thấy một ước lượng tồi)
Một ước lượng đưa ra một khẳng định với tỉ lệ cược hai ăn một: cứ ba lần thì một lần, một ước lượng trung thực trượt khỏi khoảng của nó. Sự khớp của số thợ lên dây với số đếm của cả nước trong phạm vi 5 % là may mắn, được giúp bởi hai sai số của số đếm kéo theo hai hướng ngược nhau (@sec:fer-checking). Trong @lab:fer-water-day, hai lá mỗi lá trượt 25 % và bù trừ nhau. Một lần trượt, như lượng nước của New York năm 1979 (@fig:fer-nyc-water), không phải là thất bại của phương pháp. Nó nói rằng một lá đã sai cho thành phố đó trong năm đó, và cây cho bạn biết cần kiểm tra những lá nào.
:::

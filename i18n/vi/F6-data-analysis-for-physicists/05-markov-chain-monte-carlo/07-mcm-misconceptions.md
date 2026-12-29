---
title: "Những quan niệm sai"
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/07-mcm-misconceptions.md
source_hash: "0ac707fc"
translator: agent:m1ch08
reviewed_by: ""
---

Bốn ý tưởng sai về chuỗi Markov, mỗi ý tưởng kèm bằng chứng của chương này chống lại nó.

::: misconception mis:mcm-start (Mỗi điểm của một chuỗi đều là một mẫu của hậu nghiệm)
Một chuỗi chỉ là mẫu của hậu nghiệm sau khi nó đã quên điểm xuất phát. Trước lúc đó, các điểm của nó mô tả điểm xuất phát. Từ hai điểm xuất phát nằm xa ngoài hậu nghiệm của các siêu tân tinh, các chuỗi tới nơi ở bước 94 và bước 66 (@sec:mcm-tuning). Trên hình sin tắt dần, chuỗi xuất phát từ 4,5 Hz trôi chừng 650 bước rồi mới ổn định gần 4,18 Hz (@sec:mcm-convergence). Những điểm đầu ấy phải bỏ đi. $\hat R$ tách đôi được làm ra để bắt chúng: sau 50 bước, nó bằng 1,85, so với 1,25 của $\hat R$ không tách trên cùng các bước đó.
:::

::: misconception mis:mcm-high-acceptance (Tỉ lệ chấp nhận cao nghĩa là chuỗi tốt)
Một chuỗi chấp nhận gần như mọi bước là một chuỗi bước quá ngắn để có ý nghĩa. Trên các siêu tân tinh, chuỗi rụt rè chấp nhận 92,7 phần trăm số bước, còn chuỗi đã chỉnh chấp nhận 21,4 phần trăm. Thế nhưng tính theo bình phương trung bình, chuỗi đã chỉnh nhảy xa gấp 36 lần (@sec:mcm-tuning). Trên một phân bố đích Gauss, bước nhảy lớn nhất khi tỉ lệ gần 0,44 trong một chiều và 0,234 trong nhiều chiều. Monte Carlo Hamilton là ngoại lệ làm rõ quy tắc. Nó chấp nhận 96,5 phần trăm số quỹ đạo vì mỗi quỹ đạo dài và gần như giữ nguyên năng lượng, chứ không phải vì các bước của nó ngắn (@sec:mcm-hamiltonian). Thước đo của một chuỗi là nó đi được bao xa, không phải nó được chấp nhận bao nhiêu lần.
:::

::: misconception mis:mcm-one-chain (Nếu vết của một chuỗi trông ổn định thì chuỗi đã hội tụ)
Một vết cho biết chuỗi đã ổn định hay chưa, chứ không cho biết nó ổn định ở đâu. Trên hình sin tắt dần, chuỗi xuất phát từ 3,5 Hz lang thang đều quanh 3,47 Hz suốt 20 000 bước. $\hat R$ tách đôi của nó bằng 1,038, và không có gì trong vết của nó trông bất thường. Nhưng $\chi^2$ của nó là 2419, so với 64 ở đỉnh thật, và $\ln p$ thấp hơn chừng 1170 (@sec:mcm-convergence). Nhiều chuỗi xuất phát từ những điểm rải khắp tiên nghiệm sẽ vạch trần một chuỗi như thế: $\hat R$ bằng 33 cho $f$. Nhiều chuỗi cùng xuất phát trong một đỉnh giả thì không. Chúng cho $\hat R = 1.0035$, và cả bốn đều sai. Không phép kiểm định nào trên các chuỗi có thể bảo đảm sự hội tụ. Một phép kiểm định chỉ có thể không tìm thấy vấn đề.
:::

::: misconception mis:mcm-independent (Các điểm của một chuỗi là những lần rút độc lập từ hậu nghiệm)
Mỗi điểm của một chuỗi sinh ra từ điểm trước nó. Một bước bị từ chối lặp lại điểm cũ, nên trên phân bố Gauss tương quan của @sec:mcm-hamiltonian, chuỗi Metropolis đứng yên ở 83 phần trăm số bước. Một bước được chấp nhận rơi gần điểm cũ. Về lâu dài, các điểm là một mẫu đúng của hậu nghiệm, nhưng chúng tương quan với nhau. Trung bình trên $N$ điểm như thế có sai số lớn hơn $\sigma/\sqrt{N}$. Chương 6 đo độ tương quan của một chuỗi và cho sai số của trung bình. Cho tới lúc đó, hãy so trung bình của nhiều chuỗi, như $\hat R$ vẫn làm.
:::

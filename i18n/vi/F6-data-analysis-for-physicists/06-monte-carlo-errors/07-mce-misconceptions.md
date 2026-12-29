---
title: "Những quan niệm sai"
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/07-mce-misconceptions.md
source_hash: "eb81e291"
translator: agent:m1ch08
reviewed_by: ""
---

Ba ý tưởng sai về sai số của các kết quả Monte Carlo, mỗi ý tưởng kèm bằng chứng của chương này chống lại nó.

::: misconception mis:mce-million (Một triệu mẫu cho sai số cỡ 0,001)
Quy tắc $\sigma/\sqrt{N}$ đúng cho các lần rút độc lập. Các điểm của một chuỗi không độc lập, và sai số của trung bình của chúng là $\sigma\sqrt{2\tau_\mathrm{int}/N}$. Chuỗi rụt rè ở phần mở đầu có một triệu điểm và độ lệch chuẩn 3,6, nên quy tắc hứa hẹn 0,0036. Thời gian tự tương quan tích phân của nó là 241, và sai số của nó là 0,079, gấp 22 lần (@sec:mce-autocorrelation). Một triệu điểm ấy được tính như 2075 lần rút độc lập. Trước khi đưa ra một sai số từ $N$, hãy đo $\tau_\mathrm{int}$, hoặc vùng phẳng của sai số từ các khối (@sec:mce-binning).
:::

::: misconception mis:mce-new-data (Bootstrap tạo ra dữ liệu mới)
Một mẫu bootstrap chỉ chứa các số đo, khoảng 64 phần trăm trong số đó, có số đo lặp lại (@sec:mce-bootstrap). Nó cho thấy một thống kê sẽ tản mát ra sao nếu mật độ chính là bản thân mẫu. Nó không thêm thông tin nào. Sai số của trung bình của 15 chu kì tự nó đã bất định 19 phần trăm, và 10 000 mẫu không thay đổi điều đó. Ở chỗ mẫu là một hình ảnh kém của mật độ, bootstrap thừa hưởng khiếm khuyết ấy. Với ba số đo phân bố chuẩn, khoảng 95 phần trăm của nó chứa trung bình thật 74 lần trong 100. Các cực đại mà nó cho không bao giờ nằm trên số đo lớn nhất, dù đầu mút thật nằm ở đâu (@sec:mce-failures).
:::

::: misconception mis:mce-thinning (Cứ mười điểm của một chuỗi giữ lại một thì trung bình chính xác hơn)
Tỉa chuỗi làm cho các điểm của chuỗi ít tương quan hơn, nhưng nó vứt bỏ các điểm. Với chuỗi AR(1) gồm $2^{20}$ bước với $\phi = 0.9$, cứ mười điểm lấy một thì mỗi điểm có hệ số tương quan $0.9^{10} = 0.35$ với điểm kế tiếp. Giữa các điểm này, $\tau_\mathrm{int}$ bằng 1,02 thay vì 9,3. Nhưng chỉ còn lại 104 858 điểm, và sai số của trung bình tăng từ 0,00420 lên 0,00440. Cứ một trăm điểm lấy một thì mỗi điểm gần như độc lập với điểm kế tiếp, với $\tau_\mathrm{int} = 0.51$, và sai số tăng lên 0,0099. Các sai số chính xác là 0,00426, 0,00444 và 0,00977 (@sec:mce-autocorrelation và @exr:mce-thin). Tỉa chuỗi không bao giờ làm giảm sai số của một trung bình. Nó tiết kiệm bộ nhớ và ổ đĩa, điều có thể quan trọng với một chuỗi nhiều tham số.
:::

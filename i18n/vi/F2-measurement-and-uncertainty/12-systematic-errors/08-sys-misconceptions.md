---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/12-systematic-errors/08-sys-misconceptions.md
source_hash: "59df2d59"
translator: agent
reviewed_by: ""
---

Sai số hệ thống ẩn trong những phần của một phép đo trông như đã xong. Sáu ý tưởng sai về chúng thường gặp trong các báo cáo thực hành và trong lịch sử của các hằng số. Mỗi ý tưởng được nêu ở đây cùng bằng chứng của chương này bác bỏ nó, và gộp lại, chúng trả lời phần Dự đoán.

::: misconception mis:sys-more-readings (Nhiều số đọc hơn làm giảm sai số hệ thống)
Giá trị trung bình của $n$ số đọc tiến tới $\mu + b$, không tới $\mu$ (@sec:sys-what). Điều này trả lời câu hỏi thứ nhất của phần Dự đoán. Một cái cân đọc cao hơn 0,25 g vẫn đọc cao như thế trong giá trị trung bình của một nghìn số đọc. Thêm số đọc chỉ làm nhỏ phần ngẫu nhiên, theo $\sigma/\sqrt{n}$. Trong @fig:sys-offset, giá trị trung bình của 1000 số đọc của thước dây ngoài nắng ổn định gần $b = \qty{-4.908}{mm}$, và dải hẹp của nó không bao giờ chạm tới không. Chỉ một hiệu chính, một dụng cụ tốt hơn hoặc một thay đổi phương pháp mới loại bỏ được $b$.
:::

::: misconception mis:sys-covers (Một độ bất định được công bố phủ giá trị thật khoảng hai lần trong ba)
Điều đó chỉ đúng nếu bảng ngân sách chứa mọi hiệu ứng. Điều này trả lời câu hỏi thứ hai và thứ ba của phần Dự đoán. Sai số giới hạn 51 km/s của Michelson không phủ $c$; kết quả của ông nằm cao hơn nó 151,5 km/s (@sec:sys-michelson). Trong 60 lần dịch chuyển của các hằng số khuyến nghị, 33 lần vượt quá một độ bất định cũ, trong khi phân bố chuẩn dự đoán 19,0 (@sec:sys-history). Một hiệu ứng chưa biết không có dòng nào trong bảng ngân sách. Vì vậy độ bất định được công bố là một cận dưới của độ bất định thật, và các đuôi của các kết quả thật là đuôi nặng.
:::

::: misconception mis:sys-agreement (Một kết quả khớp với giá trị được chấp nhận thì không có sai số hệ thống)
Sự khớp có thể đến từ một sai số được bù bởi một sai số khác, hoặc từ một cuộc tìm kiếm dừng lại khi kết quả trông có vẻ đúng. Điều này trả lời câu hỏi thứ tư của phần Dự đoán. Các kết quả so với các giá trị trung bình của thời của chúng cho $\chi^2 = 131{,}2$ với 83 bậc tự do, và 249,7 quanh các giá trị tìm được về sau (@sec:sys-blind). Bốn tốc độ ánh sáng của thập niên 1930 khớp với nhau, Birge khuyến nghị một giá trị ở giữa chúng, và tất cả đều thấp (@sec:sys-history). Một phân tích mù tìm sai số với cùng một công sức dù kết quả thế nào.
:::

::: misconception mis:sys-average-conflict (Khi hai phương pháp lệch nhau, hãy lấy trung bình và nới rộng độ bất định)
Một tỉ số Birge lớn hơn 1 nhiều trong một phương pháp đòi hỏi một độ bất định rộng hơn, như PDG làm với các bình chứa. Một khoảng cách giữa hai phương pháp thì khác: nó nói rằng ít nhất một bảng ngân sách thiếu một hiệu ứng. Các bình chứa và các chùm tia của thời gian sống neutron lệch nhau với $\zeta = -4{,}66$ (@sec:sys-neutron). Một giá trị trung bình sẽ che mâu thuẫn sau một con số, nên PDG để các chùm tia ra ngoài giá trị trung bình của mình và nói rõ điều đó. Bỏ đi kết quả bình chứa đóng góp nhiều nhất vào $\chi^2$ cũng không giúp gì: @exr:sys-neutron-drop cho thấy khoảng cách tăng lên $\zeta = -4{,}79$. Hãy báo cáo mâu thuẫn, và tìm hiệu ứng còn thiếu.
:::

::: misconception mis:sys-correction-free (Một hiệu chính loại bỏ sai số và không thêm độ bất định nào)
Một hiệu chính là một ước lượng, và độ bất định của nó đi vào bảng ngân sách như mọi đầu vào khác (@sec:sys-what). Thước dây ngoài nắng cần $c = \qty{4.908}{mm}$ với $u(c) = \qty{0.538}{mm}$. Con số đó lớn hơn độ bất định loại A của giá trị trung bình, 0,474 mm, nên chiều dài đã hiệu chính kém chắc chắn hơn mức độ tản gợi ý. Trong bài thực hành, độ trễ của âm thanh được đo chứ không được giả định. Đường thẳng cho $t_\mathrm{f}$ với $u = \qty{0.367}{ms}$, và độ bất định đó đi vào $g$ (@sec:sys-amplitude-lab).
:::

::: misconception mis:sys-kind (Một sai số là ngẫu nhiên hay hệ thống do bản chất của nó)
Cùng một hiệu ứng có thể là loại này hoặc loại kia, tùy phép đo. Cấp chính xác của một thước dây thép thay đổi từ thước này sang thước khác, nên xét trên nhiều thước nó là ngẫu nhiên. Với một thước, nó như nhau trong mọi số đọc, nên nó là hệ thống. Trong bài thực hành, nó đi vào $\ell$, $d$ và $H$ như nhau, và làm hai giá trị của $g$ tương quan với nhau (@sec:sys-amplitude-lab). Vì lí do đó GUM phân loại các độ bất định theo cách chúng được đánh giá, loại A hay loại B [@jcgm2008gum]. GUM không phân loại chúng theo loại sai số. Hãy hỏi một hiệu ứng là chung cho những số đọc nào, và xử lí nó như một hiệp phương sai ở đó.
:::

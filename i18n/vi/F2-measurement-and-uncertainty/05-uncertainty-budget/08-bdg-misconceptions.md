---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/08-bdg-misconceptions.md
source_hash: "03085d18"
translator: agent
reviewed_by: ""
---

Bảng tổng hợp là một cái bảng, và một cái bảng trông như đã xong ngay cả khi nó sai. Dưới đây là sáu ý sai về bảng tổng hợp lấy từ các báo cáo thực hành, mỗi ý kèm bằng chứng bác bỏ nó.

::: misconception mis:bdg-add (Các độ bất định cộng lại)
Với các đầu vào độc lập, các bình phương cộng lại, không phải các độ bất định (@eq:bdg-rss, @sec:bdg-combining). Tổng thông thường của sáu thành phần trong @ex:bdg-g-steps là 0,090 m/s², so với $u_\mathrm{c} = \qty{0.071}{m/s^2}$. Các tổng thông thường phóng đại $u_\mathrm{c}$, tới $\sqrt{N}$ lần với $N$ số hạng bằng nhau. Chúng có một cách dùng đúng: một sai số hoàn toàn chung cho hai đầu vào cộng lại tuyến tính, và Chương 7 chỉ ra cách xử lí nó.
:::

::: misconception mis:bdg-largest-u (Đầu vào có độ bất định lớn nhất chiếm ưu thế)
Các độ bất định chuẩn của các đầu vào có đơn vị khác nhau, và không thể so sánh với nhau. Biên độ của con lắc có độ bất định tương đối lớn nhất trong sáu đầu vào, 4,8 phần trăm. Thế nhưng nó có một trong các thành phần nhỏ nhất, 0,0017 m/s² (@sec:bdg-dominant). Hãy xếp hạng các thành phần $u_i(y)$, theo đơn vị của đầu ra.
:::

::: misconception mis:bdg-leave-out (Một nguồn mà bạn không đánh giá được có thể bỏ qua)
Bỏ qua một nguồn là gán cho nó giá trị không và không có độ bất định, đó là khẳng định tự tin nhất có thể. Một nguồn mà bạn không đánh giá được cần một giới hạn từ một phán đoán. Hoặc nó cần một thay đổi phương pháp để loại bỏ nó hay làm nó đo được (@sec:bdg-sources). Khối tâm của điện thoại không thể đo được từ bên ngoài, và lời đoán $\pm 10$ mm cho số hạng chiếm ưu thế. Sau đó một chiếc bút chì đã đo được nó.
:::

::: misconception mis:bdg-many-lines (Một bảng tổng hợp là đầy đủ khi nó có nhiều dòng)
Một bảng tổng hợp là đầy đủ khi nó chứa mọi nguồn có thể quan trọng. Hai mươi dòng về thước dây và đồng hồ, mà không có dòng nào về khối tâm, bỏ sót số hạng chiếm 98 phần trăm phương sai trong @ex:bdg-g-steps. Một sơ đồ nhân quả giúp tìm ra những gì còn thiếu (@sec:bdg-sources). Một danh sách các nguồn đã được xem xét và thấy là nhỏ cũng là một phần của một bảng tổng hợp đầy đủ.
:::

::: misconception mis:bdg-improve-any (Cải thiện đầu vào nào cũng giúp ích như nhau)
Sau khi dùng bút chì, giảm một nửa thành phần chiếm ưu thế làm $u_\mathrm{c}$ giảm 30 phần trăm. Giảm một nửa thành phần lớn thứ ba làm nó giảm 4 phần trăm, và giảm một nửa chu kì sẽ chỉ lợi được 0,2 phần trăm (@ex:bdg-improve). Hãy cải thiện đầu vào có thành phần lớn nhất, và dừng lại khi đạt tới mức sàn của các đầu vào khác (@sec:bdg-dominant).
:::

::: misconception mis:bdg-drop-correction (Một hiệu chính nhỏ có thể bỏ đi cùng với độ bất định của nó)
Một hiệu chính có một giá trị và một độ bất định, và chúng được xét riêng. Giá trị đi vào kết quả mỗi khi nó được biết, ngay cả khi nó nhỏ (@sec:ins-calibration). Độ bất định của nó ở lại trong bảng tổng hợp, trừ khi nó được chỉ ra là nhỏ hơn khoảng một phần mười $u_\mathrm{c}$. Hệ số không khí chỉ làm $g$ thay đổi 0,06 phần trăm, bằng một phần ba $u_\mathrm{c}$. Nếu bỏ đi, nó sẽ làm $g$ lệch 0,0059 m/s² và xóa một số hạng 0,0030 m/s² khỏi bảng tổng hợp.
:::

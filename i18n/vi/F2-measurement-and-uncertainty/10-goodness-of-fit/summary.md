---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/summary.md
source_hash: "7192060b"
translator: agent
reviewed_by: ""
---

- Khi bình phương của một phép khớp là tổng bình phương các phần dư chuẩn hóa của nó, $\chi^2 = \sum_i z_i^2$ với $z_i = d_i/u(y_i)$. Nếu mô hình đúng, các $u(y_i)$ đúng và các sai số độc lập, giá trị trung bình của nó là $\nu$ và độ lệch chuẩn là $\sqrt{2\nu}$; các xác suất đuôi còn cần các sai số tuân theo phân bố Gauss. Con lắc mô phỏng của Chương 9 cho $\chi^2 = 1{,}58$, và 4000 phép khớp mô phỏng cho mỗi giá trị $\nu = 3$, 10 và 30 tái hiện được giá trị trung bình và độ tản.
- Một phép khớp có $n_\mathrm{p}$ tham số với $n$ điểm độc lập có $\nu = n - n_\mathrm{p}$ bậc tự do, vì hệ phương trình chuẩn buộc $n_\mathrm{p}$ phần dư vào các phần dư còn lại. Khi bình phương rút gọn $\chi^2/\nu$ là bình phương của tỉ số Birge, và nó tản cỡ $\sqrt{2/\nu}$: với $\nu = 4$, 95 phần trăm các phép khớp đúng nằm giữa 0,12 và 2,79. Hãy báo cáo $\chi^2$ và $\nu$ cùng nhau. Con lắc có $\chi^2/\nu = 0{,}40$, nằm trong dải đó.
- Xác suất của một khi bình phương lớn hơn là diện tích đuôi của mật độ khi bình phương phía trên giá trị quan sát được: 0,021 với $\chi^2 = 18$ và $\nu = 8$. Một khi bình phương quá lớn có nghĩa là mô hình sai hoặc các $u$ quá nhỏ, và đồ thị phần dư cho biết là trường hợp nào. Một khi bình phương quá nhỏ có nghĩa là các $u$ quá lớn, các điểm tương quan hoặc dữ liệu đã bị chọn lọc: một khi bình phương rút gọn bằng 0,2 với $\nu = 8$ có xác suất 0,009. Không khi bình phương nào thấy được một sai số mà mọi điểm cùng chịu.
- Một đồ thị phần dư theo đơn vị $u$ cho thấy những gì khi bình phương đã cộng gộp mất: một đường cong, một hình phễu, một bậc nhảy và một điểm lẻ loi, mỗi thứ để lại một hình dạng riêng. Phép kiểm tra loạt đếm các đoạn cùng một dấu, với $\langle R \rangle = 1 + 2n_+n_-/(n_+ + n_-)$ khi thứ tự là ngẫu nhiên. Sợi dây cao su có 3 loạt trong khi kì vọng 5,2, và xác suất có ít loạt như vậy là 0,083.
- Thêm một tham số luôn làm giảm $\chi^2$. Nếu mô hình đơn giản hơn là đúng, độ giảm $\Delta\chi^2$ tuân theo phân bố khi bình phương với một bậc tự do, và nó vượt 3,84 trong 5 phần trăm số trường hợp; nó bằng $(C/u(C))^2$ khi $u$ tính từ các $u(y_i)$ đã nêu. Sợi dây cao su cho $\Delta\chi^2 = 38{,}8$ và $C = -108 \pm 17$ mm/kg², còn lò xo chỉ cho 0,24. Hãy chọn mô hình theo vật lí trước tiên.
- Cảm biến lực trong bộ Pontius của NIST có hai lượt đo trên 20 tải, cho sai số thuần túy $s_\mathrm{pe} = 2{,}147 \times 10^{-4}$ với 20 bậc tự do. Đường thẳng của nó có $\chi^2 = 3885$ với $\nu = 38$ và 5 loạt trong khi kì vọng 20,2. Đường bậc hai cho $\chi^2 = 33{,}8$ với $\nu = 37$, xác suất 0,62, và $\Delta\chi^2 = 3852$. Phép khớp tái hiện mọi giá trị được chứng nhận tới ít nhất 11 chữ số có nghĩa.
- Trong bài thực hành mô phỏng, mức âm của một chiếc cốc đang ngân giảm theo một đường thẳng, $L_p = L_0 - (20/\ln 10)\,t/\tau$, được một điện thoại đọc theo từng khối 100 ms trên một thang chưa hiệu chuẩn. Phép khớp từ 0 đến 3,0 s cho $B = -10{,}320 \pm 0{,}080$ dB/s, nhưng $\chi^2 = 140{,}7$ với $\nu = 29$, và các phần dư cho thấy một phách có chu kì 0,8 s. Khi nhân với tỉ số Birge 2,20, $\tau = 0{,}842(14)$ s, so với giá trị 0,850 s đã dùng. Một phép khớp trên ba chu kì phách trọn vẹn cho 0,850 s.
- Sáu quan niệm sai thường gặp. Khi bình phương rút gọn bằng 1 không chứng tỏ mô hình đúng, và một khi bình phương rút gọn nhỏ không phải là tin tốt. Một phép khớp qua được phép kiểm tra vẫn cần đồ thị phần dư của nó, và nhiều tham số hơn không làm nên mô hình tốt hơn. Một hệ số tương quan gần 1, như giá trị 0,999994 của Pontius, không kiểm tra được một phép khớp, và không nên bỏ một điểm chỉ vì nó nằm xa đường thẳng.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi^2$ | khi bình phương của một phép khớp, tổng bình phương các phần dư chuẩn hóa | @sec:gof-chi-square |
| $z_i$ | phần dư chuẩn hóa của điểm thứ $i$, $d_i/u(y_i)$ | @sec:gof-chi-square |
| $n$ | số điểm của một phép khớp | @sec:gof-chi-square |
| $\nu$ | số bậc tự do của một phép khớp | @sec:gof-chi-square |
| $n_\mathrm{p}$ | số tham số tự do của một phép khớp | @sec:gof-degrees-of-freedom |
| $\chi^2/\nu$ | khi bình phương rút gọn | @sec:gof-degrees-of-freedom |
| $\varphi_\nu$ | mật độ khi bình phương với $\nu$ bậc tự do | @sec:gof-reading |
| $\chi^2_\mathrm{obs}$ | khi bình phương mà một phép khớp tìm được | @sec:gof-reading |
| $P(\dots)$ | xác suất của biến cố trong ngoặc | @sec:gof-reading |
| $n_+$ | số phần dư dương | @sec:gof-residual-patterns |
| $n_-$ | số phần dư âm | @sec:gof-residual-patterns |
| $R$ | số loạt cùng một dấu trong các phần dư | @sec:gof-residual-patterns |
| $C$ | hệ số của số hạng bậc hai | @sec:gof-model-choice |
| $\Delta\chi^2$ | độ giảm của $\chi^2$ khi thêm một tham số | @sec:gof-model-choice |
| $s_\mathrm{pe}$ | độ lệch chuẩn của sai số thuần túy, tính từ các số đọc lặp lại | @sec:gof-pontius |
| $L_p$ | mức áp suất âm của chiếc cốc, tính bằng decibel | @sec:gof-sound-decay-lab |
| $\tau$ | thời gian tắt dần của biên độ âm | @sec:gof-sound-decay-lab |

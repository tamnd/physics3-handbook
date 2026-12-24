---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/08-rpt-misconceptions.md
source_hash: "b1ef7964"
translator: agent
reviewed_by: ""
---

Một kết quả có thể được đo tốt mà vẫn bị báo cáo tồi. Sáu ý tưởng sai về việc báo cáo thường gặp trong các báo cáo thực hành và trong các bài báo. Mỗi ý tưởng được nêu ở đây cùng bằng chứng của chương này bác bỏ nó, và gộp lại, chúng trả lời phần Dự đoán.

::: misconception mis:rpt-k-two (Một khoảng hai độ bất định chuẩn luôn chứa 95 phần trăm)
Quy tắc này đúng khi đầu ra gần với phân bố chuẩn và $u_\mathrm{c}$ được biết rõ (@sec:rpt-expanded). Điều này trả lời câu hỏi thứ nhất của phần Dự đoán. Một phân bố $t$ với 4 bậc tự do chỉ đặt 88,4 phần trăm vào trong $\pm 2u$. Một phân bố chữ nhật đặt toàn bộ độ rộng của nó vào đó. Thước kẹp của @sec:rpt-dof, với $\nu_\mathrm{eff} = 6{,}9$, nhận được 90,8 phần trăm từ $k = 2$. Chỉ với cột mốc, có $\nu_\mathrm{eff} = 254{,}1$, thì $k = 2$ mới cho 95,34 phần trăm, và lần chạy Monte Carlo xác nhận điều đó (@sec:rpt-milestone-lab). Hãy tìm hình dạng và $\nu_\mathrm{eff}$ trước khi chọn $k$.
:::

::: misconception mis:rpt-digits (In nhiều chữ số hơn làm một kết quả chính xác hơn)
Các chữ số của một độ bất định chỉ có nghĩa vào mức độ mà chính độ bất định đó được biết rõ. Điều này trả lời câu hỏi thứ hai của phần Dự đoán. Một độ bất định từ $\nu$ bậc tự do có độ bất định khoảng $1/\sqrt{2\nu}$: 24 phần trăm cho mười số đọc và 4,3 phần trăm cho cột mốc (@sec:rpt-rounding). Vậy 0,014312944 m/s² mang hai chữ số thông tin, và sáu chữ số còn lại là nhiễu trông giống độ chính xác. Hãy in $u_\mathrm{c}$ và $U$ với nhiều nhất hai chữ số có nghĩa, và làm tròn giá trị tới cùng vị trí đó.
:::

::: misconception mis:rpt-round-early (Làm tròn các bước trung gian tới ba chữ số không gây hại gì)
Mỗi lần làm tròn sớm thêm một sai số mà bảng ngân sách không chứa. Làm tròn $T_0 = \qty{1.798621}{s}$ thành 1,80 s dời $g$ đi $\qty{0.015024}{m/s^2}$, bằng 0,78 độ bất định chuẩn của nó (@sec:rpt-rounding). Ngay cả 1,799 s cũng dời nó đi một phần năm của $u_\mathrm{c}$. Bảng ngân sách cuối cùng của @tbl:rpt-final cộng mười một số hạng, và $\nu_\mathrm{eff}$ của nó phụ thuộc vào lũy thừa bậc bốn của từng số hạng. Hãy giữ mọi chữ số cho đến dòng cuối, và chỉ làm tròn những gì được in ra.
:::

::: misconception mis:rpt-overlap (Các kết quả có thanh sai số không chồng lên nhau là mâu thuẫn)
Các thanh $\pm u$ thôi chạm nhau ở $\zeta = 1{,}41$, trong khi phép kiểm tra của @eq:cmb-compatible cho phép $\lvert \zeta \rvert$ tới 2 (@sec:rpt-plots). Điều này trả lời câu hỏi thứ ba của phần Dự đoán. Trên @fig:rpt-overlap, hai kết quả cách nhau $2{,}4u$ có các thanh tách rời, thế nhưng $\zeta = 1{,}70$, và chúng tương thích. Hai kết quả cách nhau $3{,}4u$ với các thanh $\pm 2u$ thì chồng lên nhau, thế nhưng $\zeta = 2{,}40$. Các thanh bằng $s$, bằng $s/\sqrt{n}$ và bằng $U$ khác nhau tới 3,2 lần, nên một đồ thị phải nói nó vẽ loại nào. Hãy tính $\zeta$, với hiệp phương sai khi có.
:::

::: misconception mis:rpt-notebook (Sổ ghi chép chỉ dành cho người giữ nó)
Sổ ghi chép là bản ghi cho phép người khác kiểm tra một kết quả, hay chính bạn một năm sau (@sec:rpt-notebook). Bài thực hành của Chương 12 dùng lại được các lần thả của Chương 8 chỉ vì chúng được giữ đúng như đã đọc. Bảng ngân sách cuối cùng cần mỗi đầu vào với $u$ và số bậc tự do của nó, và chúng đến từ sổ ghi chép, không phải từ trí nhớ. Một số đọc bị gạch đi kèm lí do, được viết trước khi biết giá trị trung bình, cho thấy kết quả đã không lái sự lựa chọn.
:::

::: misconception mis:rpt-agreement (Sự khớp với một giá trị đối chiếu cho thấy bảng ngân sách là đúng)
Sự khớp chỉ cho thấy khoảng cách nhỏ so với độ bất định. Cột mốc khớp với trọng lực chuẩn ở 49,21° với $\zeta = 0{,}85$ (@sec:rpt-milestone-lab). Thế nhưng dải $g \pm U$ của nó gặp đường cong $\gamma_0$ ở mọi vĩ độ từ 30,4° đến cực. Một bảng ngân sách lớn gấp đôi cũng qua được, và một bảng ngân sách bỏ sót một hiệu ứng nhỏ hơn $U$ cũng vậy. Một phép so sánh không qua thì nói được nhiều hơn: một người đọc ở Hà Nội với cùng giá trị sẽ nhận được $\zeta = 2{,}46$ và biết rằng có điều gì đó bị thiếu.
:::

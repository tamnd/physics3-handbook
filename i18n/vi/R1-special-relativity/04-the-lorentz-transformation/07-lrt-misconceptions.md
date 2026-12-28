---
title: Những quan niệm sai
source: content/R1-special-relativity/04-the-lorentz-transformation/07-lrt-misconceptions.md
source_hash: "6fdcc909"
translator: agent
reviewed_by: ""
---

Có sáu [quan niệm sai về phép biến đổi Lorentz và phép cộng vận tốc]{.idx key="misconceptions!about the Lorentz transformation"} thường gặp. Mỗi quan niệm dưới đây đi kèm với bằng chứng bác bỏ nó.

::: misconception mis:lrt-factors-cancel (Thời gian và độ dài thay đổi theo cùng một hệ số, nên vận tốc vẫn cộng như cũ)
Một thanh chuyển động ngắn đi $\gamma$ lần, và một đồng hồ chuyển động chạy chậm đi $\gamma$ lần. Vậy một tốc độ, tức một quãng đường chia cho một khoảng thời gian, có vẻ như giữ nguyên giá trị Galilei. Trong @der:lrt-add của @sec:lrt-velocities, các hệ số $\gamma$ quả thật triệt tiêu nhau. Sự khác biệt đến từ độ trễ của các đồng hồ của hệ quy chiếu chuyển động, tức số hạng $v\,\Delta x'/c^2$ trong dòng thời gian. Chính số hạng ấy đặt $1 + u'v/c^2$ vào mẫu số của @eq:lrt-add. Hai tốc độ $0{,}6c$ cho $0{,}882c$, chứ không phải $1{,}2c$ (@ex:lrt-probe). Nếu không có độ trễ, ánh sáng phát về phía trước từ một tên lửa sẽ đi nhanh hơn $c$.
:::

::: misconception mis:lrt-many-boosts (Đủ nhiều phép chuyển hệ sẽ đưa một vật vượt tốc độ ánh sáng)
Mỗi phép chuyển hệ thêm vào cùng một độ nhanh, và độ nhanh tăng không giới hạn. Tốc độ là $c\tanh\phi$, và $\tanh\phi$ luôn nhỏ hơn 1 với mọi $\phi$ hữu hạn (@sec:lrt-rapidity). Ba phép chuyển hệ $0{,}5c$ cho $0{,}929c$, còn mười phép chuyển hệ $0{,}1c$ cho $0{,}763c$. Theo @eq:lrt-add-limit, tổng của hai tốc độ nhỏ hơn $c$ vẫn nhỏ hơn $c$, dù ta cộng bao nhiêu lần. Tên lửa của @ex:lrt-rocket-year giữ gia tốc bằng $g$ lâu bao nhiêu tùy ý, và tốc độ của nó chỉ tiến gần $c$.
:::

::: misconception mis:lrt-broken-clocks (Phép biến đổi mô tả những đồng hồ và thước bị hỏng)
Đồng hồ và thước của mỗi hệ quy chiếu đều hoạt động đúng như chúng phải thế, và mỗi hệ quy chiếu chỉnh đồng hồ của mình theo cùng một quy tắc của @sec:pst-synchronising. Phép biến đổi không làm thay đổi sự kiện nào. Một ngọn đèn hoặc lóe sáng hoặc không, và hai vật hoặc va chạm hoặc lướt qua nhau. Cả hai hệ quy chiếu đều đồng ý về điều đó. Phép biến đổi chỉ gán cho cùng một sự kiện các tọa độ của một hệ quy chiếu khác, như một phép quay các trục gán cho một điểm các tọa độ mới. Cũng vì thế mà đại lượng $c^2t^2 - x^2$ của @eq:lrt-invariant như nhau trong cả hai hệ quy chiếu.
:::

::: misconception mis:lrt-dragged-ether (Kết quả của Fizeau cho thấy nước chảy kéo theo ête)
Năm 1818, Fresnel giải thích hệ số $1 - 1/n^2$ bằng một lớp ête mà vật chuyển động kéo theo một phần. Thuyết tương đối thu được cùng hệ số ấy từ @eq:lrt-add, với ánh sáng đi với tốc độ $c/n$ trong hệ quy chiếu của nước và hoàn toàn không có ête (@der:lrt-drag trong @sec:lrt-fizeau-lab). Hệ số suy ra từ chiết suất của nước và quy tắc cộng vận tốc. Nó không nhắc gì tới ête. Phép thử của Fizeau với không khí chuyển động \qty{25}{m/s} không cho thấy vân dịch chuyển, và cùng quy tắc ấy cũng dự đoán không có dịch chuyển, vì với không khí $f$ chỉ bằng 0,0006.
:::

::: misconception mis:lrt-rapidity-speed (Độ nhanh là một tốc độ)
Độ nhanh không có đơn vị, và nó không có giới hạn trên. Ở các tốc độ nhỏ, nó bằng tốc độ tính theo đơn vị $c$, và sự giống nhau ấy là gốc của quan niệm này. Ở $0{,}99c$ độ nhanh bằng 2,647, mà không vật nào chuyển động với tốc độ $2{,}647c$. Độ nhanh cộng được khi các phép chuyển hệ nối tiếp nhau dọc theo một đường thẳng; tốc độ thì không. Muốn tìm tốc độ từ một độ nhanh, hãy lấy $c\tanh\phi$ (@sec:lrt-rapidity).
:::

::: misconception mis:lrt-inverse-form (Phép biến đổi ngược có dạng khác)
Theo nguyên lí tương đối, không hệ quy chiếu nào đặc biệt. Vậy quy tắc đi từ $S'$ sang $S$ phải có cùng dạng với quy tắc đi từ $S$ sang $S'$. Hệ quy chiếu $S$ chuyển động với vận tốc $-v$ dọc theo $S'$, nên quy tắc đi ngược là @eq:lrt-boost với $-v$ thay cho $v$ (@eq:lrt-inverse). Phép kiểm tra bằng ma trận ở @sec:lrt-matrix xác nhận điều đó: $\Lambda(\beta)\Lambda(-\beta)$ là ma trận đơn vị. Quy tắc cho vận tốc cũng vậy, với @eq:lrt-add-inverse là phép biến đổi ngược của @eq:lrt-add.
:::

---
title: Tóm tắt
source: content/M1-mechanics/09-angular-momentum/summary.md
source_hash: "7d542f39"
translator: agent:m1ch09
reviewed_by: ""
---

- Mômen động lượng. Một hạt có động lượng $\mathbf{p}$ ở vị trí $\mathbf{r}$ tính từ một điểm $O$ có mômen động lượng $\mathbf{L} = \mathbf{r}\times\mathbf{p}$ đối với $O$ (@def:angular-momentum). Độ lớn của nó là $r_\perp p$, trong đó cánh tay đòn $r_\perp$ là khoảng cách từ $O$ đến giá của $\mathbf{p}$. Nó vuông góc với $\mathbf{r}$ và $\mathbf{p}$, theo quy tắc bàn tay phải. Nó phụ thuộc vào điểm $O$. Đơn vị: $\mathrm{kg\,m^2/s} = \mathrm{J\,s}$. Một hạt chuyển động thẳng đều có $\mathbf{L}$ không đổi đối với mọi điểm.
- Định lí mômen động lượng. $\mathrm{d}\mathbf{L}/\mathrm{d}t = \boldsymbol{\tau}$, với mômen lực $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$ lấy đối với cùng một điểm cố định (@der:torque-angular-momentum). Mômen lực dọc theo $\mathbf{L}$ làm thay đổi độ lớn của nó; mômen lực vuông góc với $\mathbf{L}$ làm nó quay. Lực xuyên tâm không tạo ra mômen nào đối với tâm của nó, nên $\mathbf{L}$ không đổi, quỹ đạo nằm trong một mặt phẳng, và đoạn thẳng nối từ tâm quét được những diện tích bằng nhau trong những khoảng thời gian bằng nhau: $\mathrm{d}A/\mathrm{d}t = L/(2m)$ (@eq:area-rate).
- Hệ nhiều hạt. Với nhiều hạt, $\mathrm{d}\mathbf{L}/\mathrm{d}t = \boldsymbol{\tau}^{\text{ext}}$ (@der:angular-momentum-conservation-system). Các mômen nội lực triệt tiêu nhau khi hai lực của mỗi cặp bằng nhau, ngược chiều và nằm trên đường thẳng nối hai hạt.
- Bảo toàn. Khi tổng mômen ngoại lực đối với một điểm cố định bằng không, mômen động lượng toàn phần đối với điểm đó không đổi (@law:conservation-of-angular-momentum). Khi không có mômen lực đối với một trục, thành phần dọc theo trục đó không đổi. Một chiếc ghế xoay, một vận động viên trượt băng hay một vận động viên nhảy cầu chỉ có thể thay đổi tốc độ quay bằng cách thay đổi hình dạng.
- Quỹ đạo và riêng. $\mathbf{L} = \mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm} + \mathbf{L}_{\text{cm}}$ (@eq:l-orbital-spin): phần quỹ đạo của khối tâm và phần riêng đối với khối tâm. Phần riêng tuân theo $\mathrm{d}\mathbf{L}_{\text{cm}}/\mathrm{d}t = \boldsymbol{\tau}_{\text{cm}}^{\text{ext}}$ ngay cả khi khối tâm có gia tốc. Trọng lực trong một trường đều không tạo ra mômen nào đối với khối tâm, nên một vật rơi tự do giữ nguyên mômen động lượng riêng của nó.
- Vật rắn quay quanh một trục cố định. $L_z = I\omega$ (@eq:l-i-omega). Khi không có mômen lực đối với trục, $I\omega$ không đổi: một vận động viên trượt băng thu người từ $I_1$ về $I_2$ sẽ quay nhanh hơn $I_1/I_2$ lần.
- Năng lượng. Với $L$ cố định, $K = L^2/(2I)$ (@eq:k-rot-l). Khi $I$ giảm, $K$ tăng, và cơ bắp cung cấp phần chênh lệch. Trong một va chạm làm một vật dính vào một vật đang quay, $L$ được bảo toàn còn $K$ thì không. Động lượng, mômen động lượng và năng lượng là ba định luật riêng biệt: mỗi định luật có thể đúng khi các định luật kia không đúng.
- Tuế sai. Một mômen lực vuông góc với $\mathbf{L}$ làm $\mathbf{L}$ quay và không làm thay đổi độ lớn của nó (@sec:precession). Một con quay hồi chuyển có tâm cách điểm treo một khoảng $d$ tuế sai với tốc độ $\Omega = Mgd/(I\omega)$, nếu $\Omega$ nhỏ hơn $\omega$ rất nhiều. Độ nghiêng của trục không làm thay đổi tốc độ này. Điểm treo vẫn chịu toàn bộ trọng lượng. Mômen lực của Mặt Trời và Mặt Trăng lên phần phình ở xích đạo làm trục Trái Đất quay trên một mặt nón trong khoảng 25 800 năm.
- $\mathbf{L}$ và $\boldsymbol{\omega}$. Với một vật không đối xứng quanh trục quay, $\mathbf{L}$ không cùng phương với $\boldsymbol{\omega}$ (@sec:l-not-parallel-to-omega). Khi đó $\mathbf{L}$ quay cùng với vật, và các ổ trục phải tạo ra một mômen lực ở mỗi vòng quay. Một bánh xe được cân bằng khi $\mathbf{L}$ của nó nằm dọc theo trục.
- Độ dài của ngày. Với phần rắn của Trái Đất, một ngày là $T = 2\pi I/L$, nên một thay đổi nhỏ cho $\Delta T/T = \Delta I/I - \Delta L/L$ (@sec:length-of-the-day). Gió lấy mômen động lượng từ phần rắn của Trái Đất và trả lại theo các mùa. Thủy triều chuyển mômen động lượng từ chuyển động tự quay của Trái Đất sang quỹ đạo của Mặt Trăng, nên ngày dài ra và Mặt Trăng lùi ra xa.
- Các bài thí nghiệm. Một người ngồi trên ghế xoay, hai tay cầm chai nước, đo $\omega_2/\omega_1 = I_{\text{out}}/I_{\text{in}}$ bằng con quay hồi chuyển của điện thoại. Hai lần đo cho mômen quán tính của cơ thể, và lần đo thứ ba kiểm tra dự đoán (@lab:swivel-chair). Số liệu của IERS cho thấy sự trao đổi mômen động lượng với không khí trong mỗi năm. Qua nhiều thập kỉ, lõi của Trái Đất làm thay đổi độ dài ngày nhiều hơn thủy triều, nên chuỗi số liệu quá ngắn để đo sự quay chậm lại do thủy triều (@lab:length-of-day).
- Những quan niệm sai. Một vật không cần quay mới có mômen động lượng, và mômen động lượng của nó phụ thuộc vào điểm được chọn. Con quay hồi chuyển không triệt tiêu trọng lực. Vận động viên trượt băng giữ nguyên mômen động lượng nhưng không giữ nguyên động năng. Sự quay của Trái Đất quá yếu để quyết định chiều xoáy trong bồn rửa (@sec:angular-momentum-misconceptions).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| mômen động lượng của một hạt | $\mathbf{L}$ | $\mathbf{r}\times\mathbf{p}$ | $\mathrm{kg\,m^2/s}$ |
| độ lớn của mômen động lượng | $L$ | $r_\perp p = rp\sin\phi$ | $\mathrm{kg\,m^2/s}$ |
| mômen lực | $\boldsymbol{\tau}$ | $\mathbf{r}\times\mathbf{F}$ | $\mathrm{N\,m}$ |
| tốc độ quét diện tích | $\mathrm{d}A/\mathrm{d}t$ | $L/(2m)$ | $\mathrm{m^2/s}$ |
| mômen động lượng của một hệ | $\mathbf{L}$ | $\sum_i \mathbf{r}_i\times\mathbf{p}_i$ | $\mathrm{kg\,m^2/s}$ |
| mômen động lượng riêng | $\mathbf{L}_{\text{cm}}$ | $\sum_i \mathbf{r}_i'\times m_i\mathbf{v}_i'$ | $\mathrm{kg\,m^2/s}$ |
| mômen động lượng đối với một trục cố định | $L_z$ | $I\omega$ | $\mathrm{kg\,m^2/s}$ |
| động năng quay | $K$ | $\tfrac12 I\omega^2 = L^2/(2I)$ | $\mathrm{J}$ |
| tốc độ tuế sai | $\Omega$ | $Mgd/(I\omega)$ | $\mathrm{rad/s}$ |

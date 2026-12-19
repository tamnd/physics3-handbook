---
title: Tóm tắt
source: content/M1-mechanics/10-statics/summary.md
source_hash: "2c122b1e"
translator: agent:m1ch10
reviewed_by: ""
---

- Cân bằng. Một vật rắn tiếp tục đứng yên khi các ngoại lực có tổng bằng không và các mômen của chúng đối với một điểm có tổng bằng không (@der:equilibrium-conditions). Điều kiện thứ nhất giữ cho khối tâm đứng yên, và điều kiện thứ hai giữ cho vật không bắt đầu quay. Các lực có tổng bằng không vẫn có thể làm một vật quay, như một ngẫu lực. Trong mặt phẳng, các điều kiện này là ba phương trình, $\sum F_x = 0$, $\sum F_y = 0$ và $\sum \tau_z = 0$ (@eq:three-equations), nên chúng xác định nhiều nhất ba ẩn số.
- Điểm để tính mômen lực. Khi các lực có tổng bằng không, mômen của chúng như nhau đối với mọi điểm (@der:torque-any-point). Vậy bạn tự chọn điểm: đặt nó ở nơi có các lực chưa biết tác dụng, và các lực đó không có mặt trong phương trình mômen lực. Một phương trình mômen lực thứ hai đối với một điểm khác là một phép kiểm tra.
- Phương pháp. Tách riêng vật, vẽ mỗi lực tại điểm đặt của nó, chọn các trục và điểm để tính mômen lực, viết ba phương trình, giải và kiểm tra đơn vị và độ lớn. Trong @ex:sign-cable, một sợi cáp hợp góc $40^\circ$ giữ một tấm biển với lực $145\ \mathrm{N}$, còn ở $20^\circ$ nó cần $272\ \mathrm{N}$.
- Trọng tâm. Trọng lượng của mọi phần của một vật có cùng mômen lực như toàn bộ trọng lượng đặt tại một điểm, đó là trọng tâm (@def:centre-of-gravity). Trong một trường đều, trọng tâm là khối tâm. Một dây dọi treo từ một đinh ghim bất kì xuyên qua vật đi qua trọng tâm, và hai cái cân dưới một tấm ván tìm được trọng tâm của một người. Trong một trường giảm theo độ cao, như ở gần một ngọn tháp cao, trọng tâm nằm thấp hơn khối tâm, một khoảng $1{,}8\ \mathrm{cm}$ với một ngọn tháp $830\ \mathrm{m}$.
- Đòn bẩy. Một đòn bẩy đứng yên có $F_1 d_1 = F_2 d_2$ đối với điểm tựa của nó (@eq:lever-law): các lực tỉ lệ nghịch với cánh tay đòn của chúng. Đòn bẩy không cho không công. Ở cẳng tay, cơ nhị đầu kéo với lực khoảng chín lần trọng lượng của vật trong bàn tay, và khuỷu tay chịu một lực gần bằng như vậy.
- Dầm và khung. Các mômen lực đối với mỗi gối đỡ của một cái dầm cho lực của gối đỡ kia. Một cái dầm bị lật khi lực của một gối đỡ giảm đến không, như tấm ván trên @fig:beam-two-supports ở $3{,}50\ \mathrm{m}$. Một dầm công xôn cần một chỗ giữ tạo ra mômen lực. Các thanh của một giàn có chốt tại các nút chịu kéo hoặc chịu nén dọc theo chiều dài của chúng, và điều kiện cân bằng của mỗi nút cho các lực.
- Giới hạn của tĩnh học. Một vật có nhiều lực đỡ chưa biết hơn số phương trình, như một cái bàn bốn chân, là siêu tĩnh (@def:statically-indeterminate). Những thay đổi nhỏ về hình dạng của các gối đỡ quyết định chúng chia nhau tải trọng thế nào, và mô hình vật rắn không làm được điều đó.
- Cái thang. Một cái thang đồng chất bị trượt khi góc nhỏ hơn $\theta_\text{min}$ với $\tan\theta_\text{min} = (1 - \mu_w\mu_f)/(2\mu_f)$ (@eq:ladder-slip). Khối lượng và chiều dài triệt tiêu, và ma sát của sàn quan trọng nhất: $\mu_f = 0{,}40$ với một bức tường nhẵn cho $51^\circ$. Một người ở phần $s$ của chiều dài cần một lực ma sát tăng theo $s$ (@eq:ladder-climber), nên thang dễ trượt nhất khi người ở gần đỉnh. Quy tắc bốn trên một, $76^\circ$, để lại một khoảng an toàn lớn.
- Tính bền của cân bằng. Một vị trí cân bằng là bền, không bền hay phiếm định khi độ cao của trọng tâm có cực tiểu, cực đại hay không đổi tại đó (@def:stability-of-equilibrium). Một vật còn đứng khi đường thẳng đứng qua trọng tâm của nó còn đi qua bên trong mặt chân đế của nó. Một cái hộp có chiều rộng $b$ và chiều cao $h$ bị lật ở $\tan\phi_\text{tip} = b/h$ (@eq:tipping-angle), góc này phụ thuộc vào hình dạng, không phụ thuộc vào khối lượng. Một chiếc xe buýt có trọng tâm cao $1{,}2\ \mathrm{m}$ và khoảng cách bánh xe $2{,}5\ \mathrm{m}$ bị lật ở $46^\circ$.
- Tháp Pisa. Nếu là một vật rắn trên nền cứng, tháp sẽ bị lật ở $23^\circ$. Tháp đã gần sụp đổ ở $5{,}5^\circ$, vì lớp đất mềm dưới mép phía nam của nó bị lún. Đến năm 2008 các công trình đã giảm độ nghiêng của tháp đi $0{,}54^\circ$ (@lab:leaning-tower).

| Kí hiệu | Ý nghĩa | Đơn vị SI |
| --- | --- | --- |
| $\tau_z$ | mômen lực đối với một trục vuông góc với mặt phẳng, $xF_y - yF_x$ | N m |
| $\mathbf{F}_i$, $\mathbf{r}_i$ | lực tác dụng lên một vật, và vị trí của điểm đặt lực | N, m |
| $F_T$ | lực căng của một sợi cáp hay một sợi dây | N |
| $F_1$, $F_2$; $d_1$, $d_2$ | các lực tác dụng lên một đòn bẩy; cánh tay đòn của chúng đối với điểm tựa | N; m |
| $\mathbf{R}_\mathrm{cm}$ | vị trí của khối tâm, ở đây cũng là của trọng tâm | m |
| $m$, $M$ | khối lượng của một phần; khối lượng của cả vật | kg |
| $g$ | gia tốc rơi tự do tại nơi đặt vật | m/s² |
| $\mu_f$, $\mu_w$ | hệ số ma sát nghỉ ở sàn và ở tường | 1 |
| $\theta$, $\theta_\text{min}$ | góc của cái thang với sàn; góc mà dưới nó thang bị trượt | rad hoặc ° |
| $N_f$, $N_w$; $f_f$, $f_w$ | phản lực pháp tuyến của sàn và của tường; lực ma sát của chúng | N |
| $s$ | vị trí của một người trên cái thang, tính bằng phần của chiều dài từ chân thang | 1 |
| $\phi$, $\phi_\text{tip}$ | góc nghiêng của một vật; góc lật của nó | rad hoặc ° |
| $b$, $h$ | chiều rộng và chiều cao của một cái hộp | m |

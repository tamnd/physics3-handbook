---
title: Tóm tắt
source: content/M1-mechanics/10-statics/summary.md
source_hash: "23139c9c"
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

| Kí hiệu | Ý nghĩa | Đơn vị SI |
| --- | --- | --- |
| $\tau_z$ | mômen lực đối với một trục vuông góc với mặt phẳng, $xF_y - yF_x$ | N m |
| $\mathbf{F}_i$, $\mathbf{r}_i$ | lực tác dụng lên một vật, và vị trí của điểm đặt lực | N, m |
| $F_T$ | lực căng của một sợi cáp hay một sợi dây | N |
| $F_1$, $F_2$; $d_1$, $d_2$ | các lực tác dụng lên một đòn bẩy; cánh tay đòn của chúng đối với điểm tựa | N; m |
| $\mathbf{R}_\mathrm{cm}$ | vị trí của khối tâm, ở đây cũng là của trọng tâm | m |
| $m$, $M$ | khối lượng của một phần; khối lượng của cả vật | kg |
| $g$ | gia tốc rơi tự do tại nơi đặt vật | m/s² |

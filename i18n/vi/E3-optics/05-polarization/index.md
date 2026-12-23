---
title: Phân cực ánh sáng
source: content/E3-optics/05-polarization/index.md
source_hash: "806a32f6"
translator: agent
reviewed_by: ""
---

Hãy đứng bên bờ hồ vào một buổi chiều nắng và nhìn ra mặt nước. Ánh chói sáng lóa phủ trên mặt nước và che khuất những gì ở bên dưới. Đeo kính râm phân cực vào, ánh chói mờ đi và bạn thấy những hòn đá dưới đáy. Nghiêng đầu sang một bên, ánh chói lại hiện ra, còn cây cối, bầu trời và bờ bên kia gần như không đổi (@fig:pol-opening).

::: figure fig:pol-opening {fig=e3-05-opening width=1}
Mặt hồ dưới nắng chiều, nhìn qua tấm kính phân cực. (a) Trục của tấm nằm ngang, như kính râm xoay nghiêng sang một bên, và ánh chói phủ kín mặt nước. (b) Trục thẳng đứng, như kính râm đeo theo cách thông thường. Ánh chói yếu đi nhiều và lộ ra những hòn đá dưới đáy. Cây cối và bờ bên kia trông gần như nhau ở cả hai hình. Các vạch ngắn trên mỗi tấm cho biết trục của tấm.
:::

Với mắt, ánh chói và ánh sáng từ cây cối trông giống nhau, vì cả hai đều trắng và đều có thể rất sáng. Chỗ khác nhau nằm ở một tính chất mà mắt không thấy: hướng dao động của điện trường trong ánh sáng. E1 gọi tính chất này là sự phân cực của sóng (@def:emw-polarization). Trong ánh chói từ mặt nước, điện trường dao động chủ yếu theo phương ngang. Tấm phân cực trong kính râm cho qua phần thẳng đứng của trường và hấp thụ phần nằm ngang. Vì vậy nó loại bỏ phần lớn ánh chói, nhưng chỉ bớt một nửa ánh sáng còn lại.

Vậy ánh chói khác ở chỗ nào, và làm sao một tấm nhựa phân loại được những ánh sáng mà mắt thấy như nhau? Chương này đưa câu trả lời đi xa hơn E1. Trước hết, chương mô tả mọi trạng thái phân cực bằng ba con số (@sec:pol-states), rồi đo xem kính phân cực thật làm gì (@sec:pol-polarizers). Tiếp theo, chương viết mỗi trạng thái thành vectơ gồm hai số phức, và mỗi phần tử quang học thành ma trận (@sec:pol-jones). Cuối cùng, chương giải thích vì sao tinh thể canxit cho hai ảnh của cùng một chấm (@sec:pol-birefringence). Sau đó, các bản tinh thể mỏng biến trạng thái này thành trạng thái khác (@sec:pol-wave-plates). Chương tìm ánh sáng phân cực trên bầu trời và ở động vật (@sec:pol-nature). Sau cùng, chương đo định luật Malus bằng điện thoại và máy tính xách tay (@sec:pol-malus-lab).

## Mục tiêu

Sau chương này bạn có thể:

- mô tả ánh sáng phân cực thẳng, tròn, elip bằng đường đi của đầu mút $\mathbf{E}$, nêu chiều quay, viết vectơ Jones;
- dùng định luật Malus cho kính phân cực lí tưởng và thật, ma trận Jones cho chúng, bộ quay phân cực, bản tinh thể;
- giải thích lưỡng chiết bằng tia thường, tia bất thường, các chiết suất $n_\mathrm{o}$, $n_\mathrm{e}$ và độ lệch pha của bản tinh thể;
- tạo phân cực tròn bằng bản một phần tư bước sóng, giải thích màu của nhựa bị ứng suất giữa hai kính phân cực;
- đo định luật Malus bằng cảm biến ánh sáng của điện thoại và màn hình tinh thể lỏng.

## Bạn đã sẵn sàng chưa?

Chương này dùng sóng phẳng và kính phân cực ở Chương 13 của E1, cùng với số phức. Chương cũng dùng các ma trận $2 \times 2$ ở Chương 3 và quang lộ ở Chương 1. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:pol-ready
1. Hai kính phân cực lí tưởng có trục hợp với nhau góc $30^\circ$. Ánh sáng không phân cực có độ rọi năng lượng \qty{8.0}{W/m^2} chiếu vào kính thứ nhất. Tìm độ rọi năng lượng phía sau mỗi tấm. (E1, Chương 13, @sec:emw-plane-waves)
2. Một sóng truyền theo $z$ với $E_x = E_0\cos(\omega t - kz)$ và $E_y = E_0\cos(\omega t - kz)$. $\mathbf{E}$ dao động theo phương nào, và biên độ dao động bằng bao nhiêu? (E1, Chương 13, @sec:emw-plane-waves)
3. Viết $i$, $-1$ và $(1 + i)/\sqrt{2}$ dưới dạng $e^{i\varphi}$. Tìm $\lvert 3 + 4i \rvert$ và $(1 + i)(1 - i)$. (F3, Chương 1)
4. Ma trận $\mathsf{A}$ có các hàng $(1,\ 0)$ và $(0,\ 0)$, còn ma trận $\mathsf{B}$ có các hàng $(\tfrac12,\ \tfrac12)$ và $(\tfrac12,\ \tfrac12)$. Tìm các tích $\mathsf{A}\mathsf{B}$ và $\mathsf{B}\mathsf{A}$. (Chương 3, @sec:lns-matrices)
5. Ánh sáng đỏ \qty{633}{nm} đi qua tấm thủy tinh dày \qty{1.00}{mm} có $n = 1{,}515$. Tìm quang lộ qua tấm, và số bước sóng nằm vừa trong lớp thủy tinh. (Chương 1, @sec:lit-matter)
:::

## Dự đoán

::: figure fig:pol-predict {fig=e3-05-predict width=0.75}
Tinh thể canxit trong suốt đặt trên trang giấy có một chấm đen. (a) Nhìn từ trên xuống, chấm hiện thành hai ảnh nằm sát nhau. (b) Cũng tinh thể đó xoay $90^\circ$ trên trang, không vẽ các chấm.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:pol-predict. Trước hết bạn xoay chậm tinh thể trên trang giấy, rồi xoay một tấm kính phân cực đặt phía trên nó. Trong mỗi trường hợp, hai chấm thay đổi thế nào? @sec:pol-birefringence cho câu trả lời.

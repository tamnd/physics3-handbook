---
title: Thực hành
source: content/M1-mechanics/05-momentum/07-momentum-lab.md
source_hash: "684a7f4b"
translator: agent:m1ch05
reviewed_by: ""
---

Chương này có hai bài thực hành. Trong bài thứ nhất, bạn quay phim va chạm của hai xe đồ chơi và kiểm tra định luật bảo toàn động lượng bằng số liệu của chính mình. Trong bài thứ hai, bạn kiểm tra phương trình tên lửa trên số liệu của một chuyến bay thật.

::: lab lab:toy-car-collisions (Va chạm của hai xe đồ chơi) {kind=home kit=phone}
*Mục tiêu.* Đo tổng động lượng của hai xe đồ chơi trước và sau va chạm, kèm độ bất định, cho các va chạm dính và các va chạm nảy.

*Dụng cụ.* Hai xe đồ chơi lăn thật trơn, mỗi xe nặng từ $100$ đến $\qty{300}{g}$. Một cục đất nặn và một sợi dây chun chắc. Một cân nhà bếp chỉ tới $\qty{1}{g}$. Một điện thoại quay được 240 hình mỗi giây, và một điện thoại thứ hai, một chân máy hoặc một chồng sách để giữ nó. Một thước mét hoặc một dải giấy có vạch chia mỗi $\qty{10}{cm}$. Phần mềm miễn phí Tracker, hoặc bất kì phần mềm nào cho vị trí của một điểm trong từng hình của video.

*Bố trí.* @fig:cart-lab-setup vẽ cách bố trí.

1. Cân từng xe, kèm đất nặn hoặc dây chun của nó. Ghi lại khối lượng.
2. Đặt thước mét trên một mặt sàn phẳng, nhẵn và nằm ngang. Các xe lăn dọc theo thước.
3. Cố định điện thoại ở độ cao khoảng $\qty{1}{m}$ phía trên thước, camera nhìn thẳng xuống.
4. Dán một mẩu băng dính nhỏ lên nóc mỗi xe. Tracker sẽ bám theo các dấu này.

::: figure fig:cart-lab-setup {fig=m1-05-cart-lab-setup width=1}
Cách bố trí bài thực hành, nhìn từ bên cạnh. Một điện thoại gắn trên giá nhìn thẳng xuống một thước mét đặt trên sàn. Xe A lăn về phía xe B đang đứng yên. Đất nặn ở đầu hai xe làm chúng dính vào nhau; dây chun trên xe B làm chúng nảy ra. Dấu băng dính trên mỗi xe cho Tracker một điểm để bám theo.
:::

*Cách làm.*

1. Gắn đất nặn vào đầu cả hai xe. Đặt xe B đứng yên ở giữa thước.
2. Bắt đầu quay. Đẩy xe A về phía xe B, và thả tay khi nó còn cách xe B khoảng $\qty{30}{cm}$.
3. Dừng quay khi hai xe đã lăn được $\qty{30}{cm}$ sau va chạm.
4. Làm lại với một vật nặng khoảng $\qty{100}{g}$ dán trên xe B.
5. Thay đất nặn bằng dây chun trên xe B để hai xe nảy ra. Làm lại các bước 1 đến 4.

*Xử lí số liệu.*

1. Trong Tracker, đặt thang đo theo thước mét và đặt tốc độ quay là 240 hình mỗi giây.
2. Bám theo dấu của mỗi xe trong từng hình.
3. Trước va chạm, khớp một đường thẳng với $x(t)$ trên 12 hình cho mỗi xe. Hệ số góc là vận tốc.
4. Sau va chạm, làm tương tự. Với hai xe dính nhau, khớp một đường thẳng cho cả hai dấu.
5. Lấy các đoạn khớp càng gần va chạm càng tốt, nhưng bỏ các hình của chính lúc va chạm.
6. Tính động lượng $p = m v$ của mỗi xe và tổng động lượng trước và sau.

@fig:cart-lab-tracks vẽ vị trí theo thời gian của hai xe ở lần đo 1 trong bộ số liệu mẫu mô phỏng dưới đây. Trước va chạm, hai dấu chuyển động theo hai đường thẳng có hệ số góc khác nhau; sau va chạm, chúng theo hai đường song song, vì hai xe đi cùng nhau. Các khung hình của chính va chạm nằm trong dải xám. Chúng kéo dài khoảng $\qty{12}{ms}$, ba khung hình, và các phép khớp bỏ chúng ra.

::: figure fig:cart-lab-tracks {fig=m1-05-cart-lab-tracks width=1}
Vị trí các dấu của hai xe trong lần đo 1 của bộ số liệu mẫu mô phỏng, mỗi khung hình một chấm. Các đường đen là các phép khớp trên 12 khung hình ở mỗi bên của va chạm (dải xám); hệ số góc của chúng là các vận tốc trong bảng. Sai số của một vị trí, $\qty{1}{mm}$, nhỏ hơn một chấm.
:::

Độ bất định của một vận tốc khớp được vào khoảng $\qty{0.02}{m/s}$ khi vị trí của dấu có sai số $\qty{1}{mm}$ trong mỗi hình. Phần mềm khớp sẽ cho bạn con số này. Cân cho mỗi khối lượng với độ chính xác $\qty{1}{g}$. Khi đó độ bất định của một động lượng là $\sigma_p = \sqrt{(m\,\sigma_v)^2 + (v\,\sigma_m)^2}$. Độ bất định của các số hạng độc lập cộng theo căn bậc hai của tổng bình phương: độ bất định của tổng động lượng là căn bậc hai của tổng bình phương độ bất định của các số hạng.

*Một bộ số liệu mẫu.* Bảng dưới cho kết quả của năm lần đo. Bộ số liệu này được tính từ một mô hình của các lần đo như vậy, giống như số liệu ở phần mở đầu. Nó không phải là một phép đo. Động lượng tính bằng $\mathrm{kg\,m/s}$, và mỗi độ bất định là một độ bất định chuẩn.

| Lần đo | Va chạm | $m_A$ (kg) | $m_B$ (kg) | Tổng trước | Tổng sau |
| --- | --- | --- | --- | --- | --- |
| 1 | dính | 0,152 | 0,148 | $0{,}103 \pm 0{,}004$ | $0{,}096 \pm 0{,}006$ |
| 2 | dính | 0,152 | 0,148 | $0{,}116 \pm 0{,}004$ | $0{,}123 \pm 0{,}006$ |
| 3 | dính | 0,152 | 0,248 | $0{,}134 \pm 0{,}006$ | $0{,}144 \pm 0{,}008$ |
| 4 | nảy | 0,152 | 0,148 | $0{,}108 \pm 0{,}004$ | $0{,}102 \pm 0{,}004$ |
| 5 | nảy | 0,152 | 0,248 | $0{,}129 \pm 0{,}006$ | $0{,}140 \pm 0{,}006$ |

@fig:cart-lab-momentum-table vẽ bảng này. Trong mỗi lần đo, hiệu của hai tổng vào cỡ một độ bất định tổng hợp, đúng như ta chờ đợi ở sai số ngẫu nhiên. Vậy số liệu phù hợp với định luật bảo toàn động lượng, cả cho va chạm dính lẫn va chạm nảy. Trong các lần đo dính, động năng giảm khoảng một nửa hoặc hơn, nhưng động lượng thì không đổi.

::: figure fig:cart-lab-momentum-table {fig=m1-05-cart-lab-momentum-table width=1}
Tổng động lượng trước (vòng tròn rỗng) và sau (vòng tròn đặc) của từng lần trong năm lần đo của bộ số liệu mẫu mô phỏng, với thanh sai số bằng một độ bất định chuẩn. Các lần 1 đến 3 dính, các lần 4 và 5 nảy. Trong mỗi lần đo, hai điểm phù hợp với nhau trong phạm vi thanh sai số.
:::

*Số liệu của bạn.* Lập một bảng cho các lần đo của bạn. Tổng sau có phù hợp với tổng trước trong phạm vi độ bất định tổng hợp $\sqrt{\sigma_\text{before}^2 + \sigma_\text{after}^2}$ không? Nếu mọi tổng sau của bạn đều nhỏ hơn, hãy tìm ma sát. Khớp gần va chạm hơn, hoặc đo mức chậm dần của một xe chạy một mình rồi hiệu chỉnh.

::: safety
Dọn sạch sàn quanh đường chạy, và để đường chạy xa cầu thang. Không đứng lên xe hay lên thước. Đặt chân máy ở chỗ không ai vấp phải.
:::
:::

::: lab lab:saturn-v (Tầng thứ nhất của Saturn V) {kind=data data=saturn-v-as506}
*Mục tiêu.* Kiểm tra phương trình tên lửa trên tầng thứ nhất của [AS-506]{.idx}, tên lửa Saturn V của Apollo 11, và tìm phần tốc độ bị mất do trọng lực và lực cản.

*Số liệu.* Số liệu lấy từ báo cáo đánh giá chuyến bay AS-506 do Trung tâm Bay Vũ trụ Marshall của NASA viết năm 1969 [@msfc1969]. Báo cáo là một tác phẩm của chính phủ Hoa Kỳ và thuộc phạm vi công cộng. Bộ số liệu `saturn-v-as506` (trong `data/M1/saturn-v-as506/`) chứa các số trong bảng dưới đây và các góc của quỹ đạo. Bộ số liệu cũng chứa lực đẩy, xung lượng riêng và lưu lượng của từng động cơ, kèm bảng của báo cáo cho mỗi số. Tốc độ đo trong hệ quy chiếu gắn với không gian của @sec:rocket-equation, lấy từ Table 4-2 của báo cáo. Khối lượng là tổng khối lượng thực của tên lửa, lấy từ Table 20-1.

| Sự kiện | Thời điểm (s) | Khối lượng (kg) | Tốc độ (m/s) | Tốc độ dự báo (m/s) | Độ cao (km) |
| --- | --- | --- | --- | --- | --- |
| Rời bệ | 0,3 | $2\,899\,008$ | 408, tính toán | | 0,0 |
| Tắt động cơ giữa | 135,2 | $1\,110\,189$ | 1979,0 | 1989,8 | 44,0 |
| Tắt các động cơ ngoài | 161,6 | $827\,292$ | 2764,1 | 2755,6 | 66,1 |

Tốc độ lúc rời bệ là tốc độ của bệ phóng do Trái Đất quay, ở vĩ độ $28{,}6^\circ$. Ta tính nó từ bán kính Trái Đất và độ dài ngày sao. Báo cáo không cho độ bất định. Thước đo chất lượng số liệu của chính báo cáo là độ lệch giữa giá trị thực và giá trị dự báo. Khối lượng phù hợp với dự báo trong phạm vi 0,5 phần trăm.

*Xử lí số liệu.*

1. Từ các khối lượng, tìm tốc độ trung bình mà tầng đốt khối lượng của nó, từ lúc rời bệ đến lúc tắt động cơ giữa. Sau đó tìm tốc độ ấy từ lúc tắt động cơ giữa đến lúc tắt các động cơ ngoài.
2. So sánh tỉ số của hai tốc độ đốt với $4/5$. Sau lần tắt thứ nhất, bốn trong năm động cơ vẫn hoạt động.
3. Tính tỉ số khối lượng và tốc độ theo phương trình tên lửa tại cả hai lần tắt, với $u = \qty{2.594}{km/s}$ và tốc độ ban đầu bằng tốc độ của bệ phóng.
4. Tìm tổn hao tại mỗi lần tắt: tốc độ lí tưởng trừ tốc độ đo được.
5. Tính tổn hao do trọng lực $g t$ của một chuyến bay thẳng đứng tại mỗi lần tắt. Tổn hao bạn tìm được lớn hơn hay nhỏ hơn? Vì sao?

*Kết quả.* Hai tốc độ đốt là $\qty{13260}{kg/s}$ và $\qty{10716}{kg/s}$. Tỉ số của chúng là 0,81, gần với $4/5$. Tốc độ thứ nhất phù hợp với năm động cơ F-1 ở @sec:rocket-equation, mỗi động cơ đốt $\qty{2.59}{t}$ mỗi giây. Lúc tắt động cơ giữa, tốc độ lí tưởng là $\qty{2.90}{km/s}$, tốc độ đo được là $\qty{1.98}{km/s}$, và tổn hao là $\qty{0.92}{km/s}$. Lúc tắt các động cơ ngoài, tốc độ lí tưởng là $\qty{3.66}{km/s}$, tốc độ đo được là $\qty{2.76}{km/s}$, và tổn hao là $\qty{0.90}{km/s}$. @fig:saturn-v-budget vẽ bảng cân đối thứ hai.

::: figure fig:saturn-v-budget {fig=m1-05-saturn-v-budget width=1}
Bảng cân đối tốc độ của tầng thứ nhất AS-506 lúc tắt các động cơ ngoài. Phương trình tên lửa cho $\qty{3.25}{km/s}$. Tầng này thêm $\qty{2.36}{km/s}$ vào tốc độ của bệ phóng; $\qty{0.90}{km/s}$ còn lại mất do trọng lực và lực cản. Ba số này đã được làm tròn, nên tổng của chúng lệch $\qty{0.01}{km/s}$. Thanh màu xám là tổn hao $g t$ của một chuyến bay thẳng đứng, một cận trên của tổn hao do trọng lực khi quỹ đạo nghiêng dần.
:::

Tổn hao nhỏ hơn cận $g t$, vốn bằng $\qty{1.32}{km/s}$ ở lần tắt thứ nhất và $\qty{1.58}{km/s}$ ở lần thứ hai. Tên lửa chỉ bay thẳng đứng trong vài giây đầu, rồi nghiêng dần. Chỉ thành phần của trọng lượng dọc theo quỹ đạo làm nó chậm lại, và lúc tắt các động cơ ngoài quỹ đạo chỉ còn chếch $19^\circ$ so với phương ngang. Các con số giữa hai lần tắt cho thấy một điều lạ. Tốc độ đo được tăng thêm $\qty{785}{m/s}$, nhiều hơn $\qty{763}{m/s}$ của phương trình tên lửa, dù trọng lực vẫn tác dụng. Nguyên nhân là tốc độ phụt khí. Trên độ cao $\qty{40}{km}$ không khí loãng và đẩy ít hơn vào luồng khí ở miệng loa phụt. Vì thế động cơ F-1 cho lực đẩy trên mỗi kilôgam khí lớn hơn ở mực nước biển, như thể nó phụt khí nhanh hơn.

*Điều còn ngờ.* Mô hình dùng tốc độ phụt khí ở mực nước biển cho toàn bộ quá trình đốt. Tốc độ phụt khí thực tăng khi không khí loãng dần, nên tốc độ lí tưởng thực lớn hơn, và tổn hao thực cũng lớn hơn: tổn hao ta tìm được là một cận dưới. Mô hình cũng so sánh các tốc độ chứ không phải các vận tốc. Với các hướng trong Table 4-2, độ biến thiên vận tốc lúc tắt các động cơ ngoài có độ lớn $\qty{2.40}{km/s}$, và tổn hao là $\qty{0.86}{km/s}$ thay vì $\qty{0.90}{km/s}$. Khối lượng tính cả mọi khối lượng rời tên lửa, không chỉ nhiên liệu đã đốt. Bộ số liệu chỉ có ba điểm, nên nó không cho thấy hình dạng của đường cong giữa các điểm.
:::

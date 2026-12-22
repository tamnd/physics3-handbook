---
title: Nhiệt dung và ẩn nhiệt
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/index.md
source_hash: "caec40fb"
translator: agent
reviewed_by: ""
---

::: figure fig:cal-opening {fig=t1-04-opening width=1}
Một mặt hồ trong đêm đông lặng gió, vẽ theo mặt cắt và không theo tỉ lệ. (a) Không khí phía trên ở \qty{-15}{°C}. Dưới lớp băng dày \qty{10}{cm}, nước vẫn lỏng, ở \qty{0}{°C} ngay sát lớp băng và gần \qty{4}{°C} ở đáy hồ. (b) Nhiệt độ theo độ sâu.
:::

Trong một đêm lặng gió, không khí trên mặt hồ xuống tới \qty{-15}{°C}, vậy mà đến sáng lớp băng chỉ dày thêm vài xentimét. Bên dưới, nước vẫn lỏng suốt mùa đông, ở \qty{0}{°C} gần mặt và gần \qty{4}{°C} ở đáy (@fig:cal-opening). Để mỗi mét vuông mặt hồ có thêm một xentimét băng, nước phải nhả ra khoảng \qty{3}{MJ} cho không khí lạnh bên trên. Đó là lượng năng lượng một ấm đun nước dùng trong nửa giờ. Lớp băng bên trên chỉ cho nhiệt thoát ra chậm, nên mỗi xentimét băng phải mất vài giờ mới hình thành.

Trong bếp cũng vậy. Trên bếp \qty{2}{kW}, một chiếc nồi thép rỗng nặng \qty{1}{kg} nóng lên trong khoảng \qty{20}{s}. Đổ vào nồi một lít nước, nước cần gần ba phút mới sôi, và thêm gần hai mươi phút nữa mới cạn hết. Vì sao nước cần nhiều nhiệt đến thế để nóng lên, và còn cần nhiều hơn nữa để hoá băng hay hoá hơi?

Chương này đo nhiệt lượng mà một vật cần cho mỗi kelvin, tức nhiệt dung của nó. Ta bắt đầu với nhiệt dung của chất rắn và chất lỏng, và tìm hiểu vì sao nhiệt dung của nước lớn. Tiếp đó ta trộn vật nóng với vật lạnh trong bình để đo nhiệt dung, cách mà các nhà hoá học vẫn dùng ngày nay. Chất khí có hai nhiệt dung, một khi thể tích không đổi và một khi áp suất không đổi. Tỉ số của chúng chính là $\gamma$ của Chương 3, và từ đó ta suy ra đường đoạn nhiệt. Sau đó là nhiệt nóng chảy và nhiệt hoá hơi, những nhiệt lượng làm đổi trạng thái của vật mà không đổi nhiệt độ. Nhiệt dung của nhiều chất rắn hoá ra bằng nhau cho mỗi nguyên tử, như Petit và Dulong tìm ra năm 1819. Chương kết thúc bằng bài thực hành với ấm đun nước, ổ cắm đo điện năng và vài đồng xu.

Chương này dùng nguyên lí thứ nhất và công $W = -\int p\,\mathrm{d}V$ của Chương 3, cùng định luật khí lí tưởng của Chương 2.

## Mục tiêu

Học xong chương này, bạn có thể:

- dùng nhiệt dung, nhiệt dung riêng và nhiệt dung mol của một vật, và phân biệt $C_p$ với $C_V$;
- tìm nhiệt độ cuối của một hỗn hợp, có tính nhiệt dung của bình và hiệu chỉnh phần nhiệt bị mất;
- dùng nhiệt nóng chảy riêng và nhiệt hoá hơi riêng, và đọc một đường đun nóng;
- dùng entanpi như nhiệt lượng khi áp suất không đổi, chứng minh $C_p - C_V = nR$ cho khí lí tưởng, và suy ra đường đoạn nhiệt $pV^\gamma$ không đổi;
- kiểm tra định luật Dulong và Petit trên số liệu năm 1819 của hai ông, và chỉ ra chỗ nó sai;
- đo nhiệt dung riêng của nước bằng ấm đun và ổ cắm đo điện năng, và của đồng xu bằng phương pháp hỗn hợp.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu sau trước. Nếu trả lời sai, hãy đọc lại @sec:hwk-first-law và @sec:hwk-pv-work, hoặc @sec:gas-ideal-law.

::: check chk:cal-ready
1. Một khối khí nhận \qty{500}{J} nhiệt lượng, và được thực hiện lên nó một công \qty{200}{J}. Tìm độ biến thiên nội năng của khí.
2. Một khối khí nở ra ở áp suất không đổi \qty{100}{kPa}, từ \qty{2.0}{L} đến \qty{3.0}{L}. Tìm công thực hiện lên khí.
3. Tìm nội năng của \qty{2.0}{mol} heli ở \qty{300}{K}.
4. Một máy sưởi điện \qty{1.5}{kW} chạy trong \qty{4.0}{min}. Nó toả ra bao nhiêu năng lượng?
5. Tìm lượng chất trong \qty{54}{g} nhôm, biết khối lượng mol là \qty{27.0}{g/mol}.
:::

## Dự đoán

::: figure fig:cal-predict {fig=t1-04-predict width=0.85}
Hai khối \qty{1}{kg} ở \qty{100}{°C}, một bằng đồng và một bằng nhôm, được thả vào hai bình kín, mỗi bình chứa \qty{1}{kg} nước ở \qty{20}{°C}.
:::

Trước khi đọc tiếp, hãy xem @fig:cal-predict. Khối đồng và khối nhôm có cùng khối lượng và cùng nhiệt độ. Mỗi khối được thả vào cùng một lượng nước lạnh. Khối nào làm nước ấm lên nhiều hơn, hay cả hai như nhau? Hãy đoán nhiệt độ cuối của mỗi bình và ghi lại. @sec:cal-calorimetry sẽ cho câu trả lời.

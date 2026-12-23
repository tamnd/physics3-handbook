---
title: Truyền nhiệt
source: content/T1-thermal-physics/05-heat-transfer/index.md
source_hash: "47ff0c71"
translator: agent
reviewed_by: ""
---

::: figure fig:htr-opening {fig=t1-05-opening width=1}
Hai ngôi nhà cạnh nhau trong đêm đông, nhìn qua máy ảnh nhiệt. Không khí ngoài trời ở \qty{0}{°C}, trong nhà ở \qty{20}{°C}, và chỗ nào đỏ đậm hơn thì bề mặt ấm hơn. Nhà cũ có tường gạch trần và cửa kính một lớp. Nhà mới có tường ốp \qty{10}{cm} bông thủy tinh và cửa kính hai lớp. Các nhiệt độ được tính theo cách của @sec:htr-conduction.
:::

Đứng ngoài phố trong một đêm lạnh với máy ảnh nhiệt trên tay, bạn thấy ngay mỗi ngôi nhà mất nhiệt ở đâu. Trên @fig:htr-opening, các cửa sổ của nhà cũ đỏ rực, còn tường nhà thì ửng đỏ. Tường nhà mới gần như trắng, tức là chỉ ấm hơn trời đêm chút ít, dù trong cả hai nhà đều là \qty{20}{°C}. Nhiệt của căn phòng ấm tìm đường ra ngoài qua gạch, qua kính và qua lớp không khí ở hai phía. Bao nhiêu nhiệt thoát ra, và nên sửa chỗ nào của ngôi nhà trước?

Ngăn kéo trong bếp cũng giấu một câu đố như thế, nhỏ hơn. Thìa kim loại và thìa gỗ nằm cạnh nhau trong đó từ hôm qua. Nhiệt kế cho biết hai chiếc có cùng nhiệt độ, nhưng cầm lên thì chiếc kim loại lại lạnh. Xem ra bàn tay không phải là nhiệt kế. Vậy nó đo cái gì?

Chương 3 định nghĩa nhiệt là năng lượng đi qua biên của vật vì có chênh lệch nhiệt độ. Chương đó chưa hỏi nhiệt đi nhanh đến đâu, và đấy là câu hỏi của chương này. Nhiệt có ba cách đi. Khi dẫn nhiệt, nó truyền từ phân tử này sang phân tử kia trong một vật đứng yên. Khi đối lưu, một chất lưu chuyển động chở nó theo. Khi bức xạ, nó vượt qua cả khoảng không, như ánh sáng và tia hồng ngoại. Ta xét lần lượt ba cách, và dừng lại sau cách thứ nhất để giải câu đố hai chiếc thìa. Tiếp đó, một phương trình theo dõi nhiệt độ bên trong vật khi thời gian trôi qua (@sec:htr-heat-equation). Nó cho biết hơi ấm mùa hè mất bao lâu mới xuống tới căn hầm. Cuối chương, hai cốc nước nóng nguội dần trên bàn, một cốc có nắp đậy (@sec:htr-cup-lab). Số đọc của chúng giúp ta tách riêng từng cách mất nhiệt.

Chương này dùng nhiệt độ của Chương 1 và nhiệt lượng của Chương 3. B1 theo nhiệt đi vào thức ăn với cùng những định luật này (@sec:cok-heat-flow). Ở đây các ví dụ là tường, cửa sổ, quần áo và mặt đất.

## Mục tiêu

Sau chương này bạn có thể:

- dùng định luật Fourier về dẫn nhiệt với độ dẫn nhiệt, và cộng nhiệt trở của các lớp nối tiếp;
- giải thích vì sao kim loại cho cảm giác lạnh hơn gỗ, bằng nhiệt độ tiếp xúc của hai vật;
- dùng hệ số truyền nhiệt cho đối lưu, và suy ra định luật làm nguội Newton từ đó;
- dùng định luật Stefan-Boltzmann với hệ số phát xạ cho bức xạ của một vật, và dạng tuyến tính của nó gần nhiệt độ phòng;
- phát biểu phương trình truyền nhiệt một chiều, và ước lượng thời gian nhiệt cần để đi qua một lớp;
- khớp một đường nguội dần đã ghi được, và tách riêng phần do bay hơi.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu hỏi này trước. Câu nào sai thì đọc lại @sec:tem-equilibrium hoặc @sec:hwk-heat-and-work.

::: check chk:htr-ready
1. Một phích trà nóng đặt trong căn phòng lạnh. Nhiệt đi theo chiều nào, và điều gì phải đúng thì mới không có dòng nhiệt?
2. Một lò sưởi cung cấp cho căn phòng \qty{3.6}{MJ} nhiệt trong một giờ. Tìm công suất của lò theo oát.
3. Cần \qty{4186}{J} để làm \qty{1}{kg} nước ấm lên \qty{1}{K}. Bao nhiêu nhiệt rời khỏi \qty{0.25}{kg} nước khi nó nguội đi \qty{30}{K}?
4. Hai điện trở \qty{2}{Ω} và \qty{6}{Ω} mắc nối tiếp. Tìm điện trở của cả cặp. Tìm cả khi chúng mắc song song.
5. Một đại lượng cứ \qty{10}{min} lại giảm còn một nửa. Sau nửa giờ nó còn lại bao nhiêu phần?
:::

## Dự đoán

::: figure fig:htr-predict {fig=t1-05-predict width=0.85}
Hai viên đá bằng nhau, lấy từ cùng một ngăn đá, được đặt xuống cùng một lúc, (a) lên một chảo nhôm dày và (b) lên một chiếc thớt gỗ. Chảo và thớt đã ở trong bếp cả ngày.
:::

Trước khi đọc tiếp, hãy nhìn @fig:htr-predict. Áp lòng bàn tay lên chảo rồi lên thớt, bạn thấy chảo lạnh hơn hẳn. Mỗi thứ nhận một viên đá. Viên nào tan trước, hay chúng tan cùng lúc? Hãy viết câu trả lời kèm lí do, và nếu có khay đá thì thử luôn. @sec:htr-contact giải thích kết quả.

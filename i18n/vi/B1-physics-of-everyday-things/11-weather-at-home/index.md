---
title: Thời tiết quanh nhà
source: content/B1-physics-of-everyday-things/11-weather-at-home/index.md
source_hash: "3af89ace"
translator: agent
reviewed_by: ""
---

::: figure fig:wth-opening {fig=b1-11-opening width=1}
(a) Hình vẽ phác bầu trời Hà Nội lúc 13:00 ngày 5 tháng 7 năm 2024: những đám mây tích nhỏ có chân phẳng, tất cả ở cùng một độ cao. Sân bay Nội Bài báo cáo có ít mây với chân mây ở $\qty{1250}{m}$. (b) Nhiệt độ $T$ và điểm sương $T_\mathrm{d}$ trong các bản tin nửa giờ một lần của sân bay hôm đó [@smith2011]. Lúc 13:00, không khí ở mặt đất có nhiệt độ $\qty{34}{°C}$ và điểm sương $\qty{24}{°C}$.
:::

Hãy nhìn lên trời vào một buổi chiều nóng của mùa mưa. Những đám mây trắng nhỏ trôi trên thành phố, và đám nào cũng bị cắt phẳng ở dưới đáy. Các chân phẳng đều ở cùng một độ cao, như thể chúng đặt trên một sàn kính. Lúc 13:00 ngày 5 tháng 7 năm 2024, sân bay Hà Nội báo cáo những đám mây đó có chân ở $\qty{1250}{m}$. Cùng bản tin cho biết không khí ở mặt đất: $\qty{34}{°C}$, với điểm sương $\qty{24}{°C}$. Nhân hiệu số, 10 độ, với 125, bạn lại được $\qty{1250}{m}$. @fig:wth-opening cho thấy ngày hôm đó.

Vậy câu hỏi của chương này là: hôm nay chân mây trên nhà bạn cao bao nhiêu? Hai con số trong một ứng dụng thời tiết trả lời được câu hỏi đó. Không khí gần mặt đất mang theo hơi nước, và áp suất của hơi nước là một phần của áp suất không khí. Khối khí ấm bốc lên sẽ tới chỗ áp suất thấp hơn, giãn ra và nguội đi. Tới một độ cao nào đó, nó nguội tới nhiệt độ mà hơi nước phải ngưng thành giọt. Mây bắt đầu ở đó.

Ta bắt đầu với áp suất không khí: khí áp kế chỉ gì, vì sao số đọc dao động hai lần mỗi ngày, và nó giảm thế nào trước một cơn bão. Rồi ta đo lượng nước trong không khí bằng độ ẩm tương đối và điểm sương. Ta sẽ thấy vì sao nóng ẩm thấy nóng hơn nóng khô. Tiếp theo ta theo một khối khí bốc lên và tìm xem nó nguội nhanh tới đâu. Số liệu của cả một năm sẽ kiểm tra quy tắc 125. @sec:wth-clouds dựng mây, sương mù và mưa từ những mảnh ghép này, và @sec:wth-storms theo một frông lạnh và một cơn bão qua Hà Nội. Trong bài thực hành của @sec:wth-station-lab, bạn đo điểm sương bằng một cốc nước đá.

## Mục tiêu

Sau chương này bạn có thể:

- đọc áp suất trong bản tin thời tiết, đổi áp suất ở trạm ra áp suất ở mực nước biển, và đọc bản đồ thời tiết;
- phân biệt dao động hằng ngày của áp suất với sự sụt áp trước một cơn bão, trên số liệu thật;
- tìm áp suất hơi nước, độ ẩm tương đối và điểm sương của không khí từ nhiệt độ của nó, bằng công thức Magnus;
- giải thích sương, sương mù và tường ẩm bằng điểm sương, và đọc chỉ số nhiệt;
- suy ra tốc độ nguội của không khí khô khi bốc lên, và tìm chân của một đám mây tích từ nhiệt độ và điểm sương;
- kiểm tra quy tắc chân mây trên số liệu một năm của sân bay và trên số liệu thám không của bóng thời tiết;
- giải thích vì sao giọt nước cần hạt bụi để hình thành, tạo mây trong một chai nhựa, và giải thích sương mù và dông;
- đọc bản ghi của một frông lạnh và của một cơn bão, và ước lượng bề dày của lớp không khí lạnh và độ ấm của lõi bão;
- đo điểm sương ở nhà bằng một cốc nước đá, và dự đoán chân mây trong ngày.

## Bạn đã sẵn sàng chưa?

Chương này dùng áp suất của một cột chất lưu, áp suất riêng phần, áp suất hơi bão hoà của nước và hàm lôgarit. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:wth-ready
1. Không khí ép lên mặt đất với áp suất $\qty{101}{kPa}$. Mỗi mét vuông mặt đất đỡ bao nhiêu khối lượng không khí? (@ex:bol-air-mass)
2. Trong không khí ở $\qty{1000}{hPa}$, cứ 100 phân tử thì có 3 phân tử nước. Áp suất riêng phần của hơi nước là bao nhiêu? (@eq:gas-partial)
3. Đọc @fig:bol-vapour-pressure. Áp suất hơi bão hoà của nước ở $\qty{30}{°C}$ gần $\qty{1}{kPa}$, $\qty{4}{kPa}$ hay $\qty{40}{kPa}$ hơn? (@sec:bol-boiling-point)
4. Giải $6 = 2\,e^{x}$ để tìm $x$. (Math 3.0, S18 Hàm mũ và lôgarit)
:::

## Dự đoán

Lấy một cái cốc khô, rót đầy nước máy, rồi thả từng viên đá vào. Khuấy, và quan sát mặt ngoài của cốc. Trước khi đọc tiếp, hãy viết ra các dự đoán của bạn. Nước trong cốc ở nhiệt độ nào thì mặt ngoài cốc bắt đầu mờ đi vì những giọt nhỏ: gần $\qty{0}{°C}$, hay cao hơn thế khá nhiều? Câu trả lời có khác nhau giữa một ngày hè ẩm và một ngày đông khô không? Hãy đoán thêm một điều: vào một ngày nắng, chân mây cao hơn lúc 9:00 hay lúc 14:00? @sec:wth-humidity trả lời câu hỏi thứ nhất, và @sec:wth-lapse-rate trả lời câu hỏi thứ hai.

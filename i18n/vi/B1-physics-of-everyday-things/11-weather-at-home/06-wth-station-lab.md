---
title: "Thực hành: trạm thời tiết tại nhà"
source: content/B1-physics-of-everyday-things/11-weather-at-home/06-wth-station-lab.md
source_hash: "080d09e3"
translator: agent
reviewed_by: ""
---

Một trạm thời tiết cần khí áp kế, nhiệt kế và một cách tìm điểm sương. Điện thoại có sẵn khí áp kế, còn nhà bếp có những thứ còn lại. Trong bài thực hành này, bạn đo điểm sương bằng một cốc nước đá, làm lạnh cho tới khi thành cốc sáng bóng mờ đi. Từ điểm sương và nhiệt độ, bạn tìm độ cao chân mây theo @eq:wth-cloud-base. Sau đó bạn so cả hai với bản tin của sân bay gần nhất. Một chai nhựa tạo ra đám mây của @sec:wth-clouds.

::: lab lab:wth-home-station (Trạm thời tiết tại nhà) {kind=home kit=kitchen}
*Mục tiêu.* Đo điểm sương của không khí ngoài trời trong nhiều ngày bằng một cốc nước đá và một nhiệt kế nhà bếp. Từ đó tìm độ cao chân mây, và so cả hai với bản tin của sân bay. Tạo một đám mây trong chai, và xem khói làm gì.

*Dụng cụ.* Một cốc kim loại mỏng, mặt ngoài sáng bóng, như ca thép hay vỏ hộp đồ ăn đã rửa sạch, miệng không sắc. Một nhiệt kế nhà bếp có que đo, đọc tới $\qty{0.1}{°C}$ hoặc $\qty{0.5}{°C}$. Đá và nước, một cái thìa và một đèn pin. Một điện thoại có ứng dụng thời tiết, hoặc một trang web cho các bản tin của sân bay gần nhất. Cho phần cái chai, một chai nhựa trong $\qty{1.5}{L}$ có nắp, một ít nước máy ấm và một hộp diêm.

::: safety
Chỉ người lớn mới quẹt diêm. Thổi tắt que diêm phía trên bồn rửa trước khi cho khói vào chai, và không bao giờ thả que diêm đang cháy vào trong. Không hơ nóng chai và không bao giờ dùng bơm với nó: chai bị bơm có thể nổ. Lau ngay nước và đá đổ ra, vì sàn ướt thì trơn.
:::

@fig:wth-lab-glass cho thấy cái cốc.

::: figure fig:wth-lab-glass {fig=b1-11-lab-glass width=0.8}
Cốc đo điểm sương. Nước trong một cốc kim loại mỏng được làm lạnh bằng những mẩu đá nhỏ và được khuấy, với que đo của nhiệt kế nhúng trong nước. Một đèn pin chiếu vào mặt ngoài của cốc. Khi cốc xuống tới điểm sương của không khí, một lớp nước mỏng màu xám hình thành trên thành cốc.
:::

*Cách làm.*

1. Làm ngoài trời trong bóng râm, hoặc ở ban công, vào khoảng cùng một giờ mỗi ngày. Không khí trong nhà có thể khô hơn hoặc ẩm hơn bên ngoài, nhất là trong phòng có máy điều hoà.
2. Đổ nước máy vào cốc tới hai phần ba. Nhúng que đo vào và chờ tới khi số đọc ổn định.
3. Thả một mẩu đá nhỏ vào và khuấy. Quan sát thành cốc dưới ánh đèn pin. Thêm đá, mỗi lần một mẩu, và khuấy liên tục.
4. Khi một lớp mờ bắt đầu lan trên thành cốc sáng bóng, đọc nhiệt kế. Đây là $T_1$.
5. Vớt phần đá còn lại ra, và để nước ấm lên trong khi bạn khuấy. Khi lớp mờ vừa biến mất, đọc nhiệt kế lần nữa. Đây là $T_2$. Điểm sương của bạn là trung bình của $T_1$ và $T_2$.
6. Đọc nhiệt độ không khí $T$ bằng chính que đo đó, giữ khô trong bóng râm trong một phút.
7. Ghi lại nhiệt độ, điểm sương và chân mây trong bản tin mới nhất của sân bay gần nhất. Ghi cả lượng mây. Quy tắc đúng nhất với mây tích có chân phẳng, được báo là ít mây hoặc mây rải rác.
8. Lặp lại trong càng nhiều ngày càng tốt.
9. Với cái chai, cho một ít nước ấm vào, đậy nắp và lắc. Bóp mạnh, giữ năm giây rồi buông ra. Tìm xem có làn mù không. Sau đó nhờ người lớn thổi tắt một que diêm và giữ nó ở miệng chai đang mở, cho một ít khói đi vào. Đậy nắp, bóp, giữ rồi buông ra lần nữa.

*Phân tích.* Với mỗi ngày, so điểm sương của bạn với điểm sương của sân bay. Từ $T$ và điểm sương của bạn, chân mây ở độ cao
$$ z_\mathrm{b} = \qty{125}{m/K} \times (T - T_\mathrm{d}) $$
theo @eq:wth-cloud-base. Sai $\qty{1}{K}$ trong $T - T_\mathrm{d}$ thì $z_\mathrm{b}$ lệch đi $\qty{125}{m}$. Hãy so kết quả với chân mây trong bản tin.

*Số đọc mẫu.* Các giá trị $T$, $T_\mathrm{d}$ và chân mây dưới đây là bản tin thật của sân bay Nội Bài lúc 13:00 trong bảy ngày của tháng 10 năm 2024, ngày nào cũng ít mây hoặc mây rải rác và không mưa [@smith2011]. Các số đọc của cốc là mô phỏng, không phải đo được. Chúng lấy điểm sương của sân bay, giả sử cốc đọc thấp nửa độ, và thêm một sai số ngẫu nhiên nửa độ. Với $T$, ta dùng giá trị của sân bay.

| Ngày | $T$ (°C) | $T_\mathrm{d}$ (°C) | Cốc, mô phỏng (°C) | Chân mây theo cốc (m) | Chân mây theo bản tin (m) |
| --- | --- | --- | --- | --- | --- |
| 12/10 | 32 | 21 | 20,5 | 1438 | 1372 |
| 13/10 | 32 | 21 | 20,0 | 1500 | 1372 |
| 14/10 | 32 | 23 | 22,5 | 1188 | 1189 |
| 15/10 | 32 | 23 | 23,0 | 1125 | 1036 |
| 16/10 | 31 | 22 | 21,0 | 1250 | 1067 |
| 17/10 | 32 | 23 | 22,5 | 1188 | 1463 |
| 18/10 | 31 | 24 | 23,5 | 938 | 1006 |

Trung bình, cốc đọc thấp hơn điểm sương của sân bay $\qty{0.6}{K}$. Chân mây tính từ cốc trung bình cao hơn chân mây trong bản tin $\qty{17}{m}$, và hai giá trị lệch nhau $\qty{143}{m}$ theo căn quân phương. @fig:wth-lab-dew vẽ cả hai phép so sánh.

::: figure fig:wth-lab-dew {fig=b1-11-lab-dew width=1}
Cốc so với sân bay, trong bảy ngày của tháng 10 năm 2024 ở Nội Bài. (a)~Điểm sương từ cốc so với điểm sương trong bản tin của sân bay. (b)~Chân mây tính theo @eq:wth-cloud-base với số đọc của cốc, so với chân mây trong bản tin. Các đường nét đứt đánh dấu chỗ hai giá trị bằng nhau. Các số đọc của cốc là mô phỏng, không phải đo được; các giá trị của sân bay là bản tin thật [@smith2011].
:::

*Mô hình và giới hạn.* Các số đọc mô phỏng cho thấy cỡ của sai số, chứ không kiểm chứng được phương pháp. Cốc thật đọc thấp vì một lí do đơn giản: nước đọng ở mặt ngoài của thành cốc, và thành cốc ấm hơn nước bên trong một chút. Cốc kim loại mỏng và khuấy đều làm khoảng chênh này nhỏ. Sân bay báo $T$ và $T_\mathrm{d}$ theo độ nguyên và chân mây theo bước $\qty{100}{ft}$, khoảng $\qty{30}{m}$, nên các giá trị của sân bay cũng có sai số. Nhà bạn có thể cách sân bay hàng chục kilômét. Quy tắc chân mây giả định không khí được khuấy đều từ mặt đất lên tới mây, điều này đúng nhất vào những buổi chiều nắng. Ngày 17 tháng 10, chân mây trong bản tin cao hơn $\qty{338}{m}$ so với quy tắc áp dụng cho số liệu của sân bay. Một đám mây tích riêng lẻ có thể cao hơn hoặc thấp hơn các đám bên cạnh.

*Câu hỏi.* Khi không có khói, cái chai có tạo ra làn mù không, và khói đã thay đổi nó ra sao? Vào một ngày nồm, điểm sương chỉ cách nhiệt độ không khí chưa tới một độ. Quy tắc cho chân mây ở độ cao nào, và bạn có nhìn thấy đỉnh một toà nhà cao trong thành phố của mình không?
:::

Các câu trả lời đến từ @sec:wth-clouds. Không khí sạch trong chai có ít nhân ngưng kết, nên khi không có khói, làn mù rất mờ hoặc không hình thành. Có khói thì hàng triệu hạt nhỏ sẵn sàng làm chỗ bắt đầu cho giọt nước, và một đám mây xám lấp đầy chai ngay lập tức. Vào một ngày nồm với $T - T_\mathrm{d} = \qty{1}{K}$, quy tắc cho chân mây gần $\qty{125}{m}$. Khi đó đỉnh của những toà tháp cao hơn mức đó bị che khuất trong mây.

Bước tiếp theo là một trạm tự ghi số liệu. Một bo mạch nhỏ có cảm biến áp suất, nhiệt độ và độ ẩm, cấp điện từ một cục sạc USB, có thể ghi một số đọc mỗi mười phút trong suốt một tuần. Áp suất nó ghi được cho thấy thuỷ triều hằng ngày của @fig:wth-tide, và điểm sương của nó có thể được kiểm tra bằng cái cốc.

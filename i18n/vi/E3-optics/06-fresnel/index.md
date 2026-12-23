---
title: Công thức Fresnel
source: content/E3-optics/06-fresnel/index.md
source_hash: "f4240f72"
translator: agent
reviewed_by: ""
---

Ban ngày, hãy đứng trong căn phòng sáng đèn và nhìn ra cửa sổ. Bạn thấy đường phố, còn trên mặt kính chỉ có bóng mờ nhạt của căn phòng. Khi trời tối, chính cửa sổ đó biến thành tấm gương: bạn thấy căn phòng và thấy mình, còn đường phố biến mất. Ra hồ lúc hoàng hôn, bạn thấy mặt nước là tấm sáng chói. Buổi trưa, cũng mặt nước đó lại cho bạn thấy những hòn đá dưới đáy (@fig:frs-opening).

::: figure fig:frs-opening {fig=e3-06-opening width=1}
Sự phản xạ trên thủy tinh và trên mặt nước. (a) Cửa sổ ban ngày: đường phố bên ngoài sáng, và khó thấy ảnh mờ của căn phòng trên mặt kính. (b) Cũng cửa sổ đó vào ban đêm: đường phố tối, và ảnh của căn phòng sáng đèn hiện rõ. (c) Mặt hồ khi Mặt Trời lên cao: ánh sáng rơi xuống mặt nước gần phương pháp tuyến, và phần lớn đi vào nước. (d) Mặt hồ lúc hoàng hôn: ánh sáng gặp mặt nước gần như sát mặt, và nhiều ánh sáng bị hắt trở lại.
:::

Chương 2 cho biết ánh sáng phản xạ và ánh sáng khúc xạ đi về đâu (@sec:rfr-reflection, @sec:rfr-snell). Chương đó không cho biết bao nhiêu ánh sáng đi theo mỗi hướng. Vậy ban đêm cửa sổ có phản xạ mạnh hơn không, và bao nhiêu ánh hoàng hôn từ mặt hồ hắt trở lại? Chương 5 thấy rằng ánh chói trên mặt hồ bị phân cực, nhưng chưa nói vì sao (@sec:pol-nature). Câu trả lời đến từ các trường của sóng ánh sáng. Tại mặt phân cách, các trường ở hai bên phải khớp nhau. Sự khớp này quyết định sóng phản xạ và sóng truyền qua.

Trước hết, chương tìm các quy tắc mà trường tuân theo tại mặt phân cách (@sec:frs-boundary). Từ các quy tắc này, chương dẫn ra công thức Fresnel cho biên độ của sóng phản xạ và sóng truyền qua (@sec:frs-coefficients). Sau đó, chương đổi biên độ thành công suất. Chương tìm xem cửa sổ, mặt hồ và ống kính máy ảnh phản xạ bao nhiêu ánh sáng (@sec:frs-energy). Tiếp theo, chương tìm góc mà ở đó một phân cực hoàn toàn không bị phản xạ (@sec:frs-brewster). Chương cũng nhìn vào bên trong hiện tượng phản xạ toàn phần (@sec:frs-tir). Chương kết thúc bằng bài thực hành tìm góc này nhờ màn hình máy tính xách tay (@sec:frs-brewster-lab).

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu điều kiện biên cho trường của ánh sáng, rồi từ đó dẫn ra định luật phản xạ và định luật khúc xạ;
- tách ánh sáng tại bề mặt thành phần s và phần p, và dẫn ra công thức Fresnel cho mỗi phần;
- tìm độ phản xạ và độ truyền qua của bề mặt, và kiểm tra rằng tổng của chúng bằng 1;
- ước lượng lượng ánh sáng mà cửa sổ, mặt hồ, chồng tấm kính và ống kính máy ảnh phản xạ;
- tìm góc Brewster, và giải thích vì sao ánh chói bị phân cực;
- mô tả sự đổi pha và sóng phù du trong phản xạ toàn phần.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Snell và góc giới hạn phản xạ toàn phần ở Chương 2. Chương cũng dùng độ rọi năng lượng ở Chương 1 và sóng phẳng ở E1. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:frs-ready
1. Ánh sáng trong không khí gặp thủy tinh có $n = 1{,}52$ dưới góc $50^\circ$ so với pháp tuyến. Tìm góc khúc xạ. (Chương 2, @sec:rfr-snell)
2. Tìm góc giới hạn phản xạ toàn phần với ánh sáng đi từ cũng loại thủy tinh đó ra không khí. (Chương 2, @sec:rfr-tir)
3. Sóng phẳng trong chân không có biên độ điện trường $E_0 = \qty{100}{V/m}$. Tìm độ rọi năng lượng của sóng. (Chương 1, @sec:lit-em-wave)
4. Cũng biên độ điện trường đó, $E_0 = \qty{100}{V/m}$, nhưng ở trong thủy tinh có $n = 1{,}50$. Tìm biên độ $B_0$ của từ trường. (E1, Chương 13, @sec:emw-wave-equation)
5. Viết $\sin(\alpha - \beta)$ và $\cos(\alpha + \beta)$ theo sin và cos của $\alpha$ và $\beta$. (F3, Chương 1)
:::

## Dự đoán

::: figure fig:frs-predict {fig=e3-06-predict width=0.75}
Ngọn đèn và tấm kính trong. (a) Mắt nhìn tấm kính dọc theo pháp tuyến và thấy ảnh mờ của ngọn đèn. (b) Mắt nhìn tấm kính gần như sát mặt, ở góc $85^\circ$ so với pháp tuyến. Ngọn đèn được dời đi để phản xạ vào mắt.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:frs-predict. Trong mỗi trường hợp, tấm kính phản xạ vào mắt bao nhiêu phần ánh sáng của ngọn đèn? Hãy đoán cho từng trường hợp, rồi cho biết ảnh nào sáng hơn và sáng hơn bao nhiêu. @sec:frs-energy cho câu trả lời.

---
title: Giao thoa nhiều chùm
source: content/E3-optics/09-fabry-perot/index.md
source_hash: "61eae88c"
translator: agent
reviewed_by: ""
---

Hãy cầm kính lọc vạch laser hướng về phía ngọn đèn. Đó là đĩa thủy tinh có các lớp trong suốt dày khoảng \qty{2}{\micro m} trên một mặt, và trông nó như một tấm gương. Thế nhưng nó cho ánh sáng lục \qty{532}{nm} của laser đi qua, trong dải hẹp chưa tới một nanômét. Nó phản xạ gần như mọi màu khác (@fig:fpi-opening). Mỗi nhánh của máy dò sóng hấp dẫn LIGO dài \qty{4}{km}, với một gương ở mỗi đầu. Ánh sáng đi lại giữa hai gương rất nhiều lần. Máy dò đo được những thay đổi độ dài của nhánh nhỏ hơn rất nhiều so với một proton [@abbott2016].

::: figure fig:fpi-opening {fig=e3-09-opening width=1}
Hai ứng dụng của nhiều chùm. (a) Độ truyền qua của kính lọc giao thoa cho \qty{532}{nm} theo bước sóng, tính cho 23 lớp titan điôxit và silica trên thủy tinh. Kính lọc cho đi qua dải rộng \qty{0.74}{nm} và phản xạ các màu ở hai bên. (b) Một nhánh của LIGO, không theo tỉ lệ: hai gương cách nhau \qty{4}{km}, ánh sáng đi lại giữa chúng rất nhiều lần rồi mới ra ngoài.
:::

Chương 7 tạo vân bằng hai chùm, và độ rọi năng lượng của chúng lên xuống theo $\cos^2(\delta/2)$, trơn và rộng. Làm sao nhiều chùm hơn lại cho đỉnh hẹp hơn thế rất nhiều? Chương này cộng nhiều chùm cùng pha và lệch pha. Chương cho thấy tổng gần bằng không với hầu hết mọi màu. Tổng chỉ lớn ở chỗ mọi chùm đều khớp pha. Cũng ý tưởng đó giải thích tấm gương làm hoàn toàn bằng thủy tinh trong suốt mà phản xạ tốt hơn mọi kim loại.

Trước hết, chương cộng các chùm giữa hai gương song song như một cấp số nhân. Chương tìm ra hàm truyền qua Airy cùng hệ số độ mịn (@sec:fpi-many-beams). Sau đó chương xét giao thoa kế Fabry-Pérot, với khoảng phổ tự do, độ mịn và khả năng tách hai vạch sát nhau (@sec:fpi-etalon). Tiếp theo, chương dựng gương điện môi và kính lọc giao thoa từ các lớp dày một phần tư bước sóng. Nhờ chúng, chương giải thích màu của vài loài cánh cứng (@sec:fpi-filters-mirrors). Sau đó chương chuyển sang hốc cộng hưởng của laser và các mode của hốc, cùng ánh sáng tích trữ trong các nhánh của LIGO (@sec:fpi-cavity). Chương kết thúc bằng bài thực hành tìm chiết suất của bản thủy tinh từ các vân tròn và độ dày của bản (@sec:fpi-plate-lab).

## Mục tiêu

Sau chương này bạn có thể:

- cộng nhiều chùm giữa hai gương song song như một cấp số nhân, và suy ra hàm truyền qua Airy;
- định nghĩa và tính khoảng phổ tự do, độ mịn và năng suất phân giải của giao thoa kế Fabry-Pérot;
- giải thích các vân tròn của etalon, gương điện môi và kính lọc giao thoa;
- mô tả hốc cộng hưởng của laser và các mode của hốc, và hốc như nơi tích trữ ánh sáng trong một thời gian sống;
- tìm chiết suất của bản thủy tinh từ các vân tròn và độ dày của bản.

## Bạn đã sẵn sàng chưa?

Chương này dùng màng mỏng ở Chương 7, hệ số phản xạ ở Chương 6 và tổng của cấp số nhân. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:fpi-ready
1. Tìm tổng $1 + x + x^2 + x^3 + \ldots$ với $x = 0{,}9$, và với số phức $x = 0{,}9e^{i\pi}$. (math3:N1)
2. Tìm $\lvert 1 - 0{,}5e^{i\delta}\rvert^2$ với $\delta = 0$ và với $\delta = \pi$. (Chương 7, @sec:ifr-two-beams)
3. Ánh sáng \qty{600}{nm} tới vuông góc một màng có chiết suất 1,50 và độ dày \qty{0.40}{\micro m}. Tìm quang lộ thêm của chùm đi qua màng hai lần, và độ lệch pha mà quang lộ đó tạo ra. (Chương 7, @eq:ifr-film-path)
4. Tìm độ phản xạ của một mặt thủy tinh có $n = 1{,}52$ trong không khí khi tới vuông góc. (Chương 6, @eq:frs-normal-rt)
5. Tìm độ dày của lớp một phần tư bước sóng có chiết suất 2,35 cho \qty{550}{nm}. (Chương 7, @eq:ifr-quarter-wave)
:::

## Dự đoán

::: figure fig:fpi-predict {fig=e3-09-predict width=0.8}
Chùm laser gặp hai gương phẳng đặt đối diện nhau, cách nhau vài milimét. Mỗi gương phản xạ 99 phần trăm ánh sáng và không hấp thụ gì. Một máy đo sau gương thứ hai đọc phần ánh sáng đi qua được.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:fpi-predict. Gương thứ nhất cho 1 phần trăm ánh sáng đi qua, và gương thứ hai cho 1 phần trăm của phần đó đi qua. Máy đo đọc 0,01 phần trăm của chùm, 1 phần trăm, hay một giá trị khác? Hãy nghĩ thêm về việc khe hở thay đổi một phần nhỏ của bước sóng. @sec:fpi-many-beams cho câu trả lời.

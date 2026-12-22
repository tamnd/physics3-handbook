---
title: Khoảng cách đến các sao
source: content/A1-astronomy/06-distances-to-the-stars/index.md
source_hash: "530a4cb8"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:dst-opening {fig=a1-06-opening width=1}
Toàn bộ bầu trời trong Gaia DR3, vẽ từ số nguồn trong mỗi ô của 12 288 ô có diện tích bằng nhau [@vallenari2023]. Bản đồ dùng tọa độ thiên hà, trong một phép chiếu giữ diện tích: mặt phẳng của Ngân Hà chạy ngang qua giữa bản đồ, tâm của nó ở chính giữa, và kinh độ thiên hà tăng về bên trái. Ô càng sẫm thì càng có nhiều nguồn trên mỗi độ vuông, theo thang lôgarit từ khoảng 2300 đến khoảng 1,3 triệu. Đường nhạt hơn dọc giữa dải sáng là bụi trong mặt phẳng Ngân Hà, nó che các sao phía sau. Hai mảng sẫm bên dưới mặt phẳng, phía bên phải, là Đám Mây Magellan Lớn và Đám Mây Magellan Nhỏ. Các số đếm lấy từ một truy vấn đến kho dữ liệu Gaia của ESA.
:::

Năm 2022, sứ mệnh Gaia của Cơ quan Vũ trụ châu Âu (ESA) công bố vị trí của 1 811 709 771 nguồn trên bầu trời, gần như tất cả đều là sao [@vallenari2023]. @fig:dst-opening đếm chúng trong các ô có diện tích bằng nhau. Dải Ngân Hà chứa phần lớn số nguồn: dải trời trong vòng $\qty{10}{°}$ quanh mặt phẳng của nó phủ chừng một phần sáu bầu trời nhưng chứa hơn hai phần ba số nguồn. Một ô trong mặt phẳng có thể chứa nhiều gấp hơn 400 lần một ô gần cực bắc thiên hà. Gaia không chỉ cho vị trí. Với 1 467 744 818 nguồn trong số đó, nó còn đo được chúng ở xa bao nhiêu.

Một bản đồ bầu trời chỉ cho biết các hướng. Nó không nói gì về khoảng cách, như Chương 1 đã lưu ý: hai sao nằm cạnh nhau trên bầu trời có thể ở những khoảng cách rất khác nhau. Vậy câu hỏi của chương này là: sao gần nhất ở xa bao nhiêu? Không thước dây nào với tới nó, và không tiếng vọng radar nào từ nó quay về. Câu trả lời đến từ hình học. Khi Trái Đất đi quanh Mặt Trời, các sao gần dịch đi một chút so với các sao xa, và độ lớn của sự dịch chuyển đó cho biết khoảng cách.

@sec:dst-parallax đo khoảng cách bằng sự dịch chuyển này, tức thị sai, từ ngón tay cái ở cách một sải tay cho đến các sao, và kể vì sao các sao đã giấu thị sai của chúng lâu đến thế. @sec:dst-parsec định nghĩa parsec, đơn vị khoảng cách sinh ra từ thị sai, và đo sao gần nhất. @sec:dst-gaia theo chân Hipparcos và Gaia đến một tỉ thị sai, và @sec:dst-motions thêm vào chuyển động của các sao. @sec:dst-luminosity biến thông lượng của Chương 4 và khoảng cách thành độ sáng thật của một sao. Trong bài thực hành ở @sec:dst-parallax-lab, bạn đo khoảng cách đến một tòa tháp ở xa bằng một điện thoại, và @sec:dst-misconceptions sửa những hiểu lầm thường gặp.

## Mục tiêu

Sau chương này, bạn có thể:

- đo thị sai của một vật ở xa bằng camera của điện thoại và một đường đáy dài vài mét, rồi tính khoảng cách đến nó;
- giải thích thị sai của một sao và parsec, và tính khoảng cách đến một sao từ thị sai của nó, kèm độ bất định;
- nói vì sao các sao không cho thấy thị sai nào cho đến Bessel năm 1838, và Hipparcos và Gaia đã đạt đến một tỉ sao như thế nào;
- nói khi nào $d = 1/\varpi$ dùng được an toàn, và vì sao nó hỏng với một thị sai có sai số tương đối lớn;
- tìm vận tốc trong không gian của một sao từ chuyển động riêng, khoảng cách và vận tốc xuyên tâm của nó;
- chuyển một cấp sao biểu kiến thành cấp sao tuyệt đối bằng môđun khoảng cách, và tìm khoảng cách đến đám sao Hyades từ Gaia DR3.

## Bạn đã sẵn sàng chưa?

Chương này dùng độ, phút cung và giây cung, radian, tang của một góc nhỏ, tốc độ của Trái Đất trên quỹ đạo và tốc độ ánh sáng. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi đó.

::: check chk:dst-ready
1. Viết $\qty{1}{°}$ theo phút cung và theo giây cung, và $\qty{1}{″}$ theo radian. (math3:S16)
2. Tìm $\tan \qty{1}{°}$ và $\qty{1}{°}$ theo radian. Hai số này khác nhau một phần bao nhiêu? (@eq:ems-small-angle)
3. Một đồng xu rộng $\qty{2.3}{cm}$ ở cách mắt bạn $\qty{2.5}{m}$. Nó chắn một góc bao nhiêu, theo độ và theo phút cung? (@eq:ems-small-angle)
4. Trái Đất đi hết một vòng quanh Mặt Trời trong một năm, trên một quỹ đạo gần tròn bán kính $\qty{1}{au}$. Tìm tốc độ của nó theo kilômét trên giây. (@ex:sky-orbit-speed)
5. Ánh sáng đi hết $\qty{1}{au}$ trong bao lâu? (@sec:sky-celestial-sphere)
6. Vào khoảng ngày nào hoàng kinh của Mặt Trời là $\qty{90}{°}$, và vào ngày nào là $\qty{270}{°}$? (@sec:sky-sun-year)
:::

## Dự đoán

Một nhà thiên văn chụp cùng một vùng sao nhỏ qua kính thiên văn vào tháng 1, rồi chụp lại vào tháng 7, @fig:dst-predict. Hai tấm ảnh là một mô hình, được vẽ để hiệu ứng dễ thấy.

::: figure fig:dst-predict {fig=a1-06-predict width=0.8}
Hai tấm ảnh của cùng một vùng sao nhỏ, chụp vào tháng 1 và tháng 7, với hướng bắc ở trên và hướng đông ở bên trái. Đây là một mô hình, không phải ảnh thật: một sao gần giữa ảnh nằm ở chỗ khác vào tháng 7. Sự dịch chuyển của nó được vẽ lớn hơn nhiều so với của bất kì sao thật nào.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Sao nào đã dịch chuyển? Vì sao nó dịch chuyển trong khi các sao khác đứng yên? Tháng 1 năm sau nó sẽ ở đâu? Bạn sẽ thấy gì trên hai tấm ảnh chụp cách nhau đúng một năm? @sec:dst-parallax trả lời các câu hỏi đó.

---
title: Các ngôi sao chết như thế nào
source: content/A1-astronomy/09-how-stars-die/index.md
source_hash: cee06735
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:die-opening {fig=a1-09-opening width=0.8}
Tinh vân Con Cua trong vùng hồng ngoại, do hai camera NIRCam và MIRI của Kính viễn vọng Không gian James Webb chụp [@esawebb2023crab]. Những sợi khí do một ngôi sao nổ năm 1054 ném ra bao quanh một đám mây được chiếu sáng từ bên trong. Vòng tròn đánh dấu sao xung ở tâm, một ngôi sao quay khoảng 30 vòng mỗi giây. Bức ảnh rộng 5,5 phút cung; ở khoảng cách của Tinh vân Con Cua, chừng 2000 parsec [@trimble1973], con số này ứng với 10 năm ánh sáng. Ảnh: NASA, ESA, CSA, STScI, T. Temim (Đại học Princeton) (CC BY 4.0), vẽ lại thành ảnh âm bản từ một bản sao xám cỡ nhỏ, nên chỗ khí sáng nhất là chỗ tối nhất.
:::

Ngày 4 tháng 7 năm 1054, các nhà thiên văn của triều Tống ở Trung Quốc thấy một ngôi sao mới gần sừng chòm Kim Ngưu. Sao sáng đến mức nhìn thấy được giữa ban ngày trong 23 ngày, và còn thấy được vào ban đêm gần hai năm [@stephenson2002]. Ngày nay, kính thiên văn hướng vào chỗ đó cho thấy đám mây ở @fig:die-opening. Khí của nó vẫn bay ra ngoài với tốc độ hơn một nghìn kilômét mỗi giây. Ở tâm là một ngôi sao quay khoảng 30 vòng mỗi giây, ngôi sao mà M1 đã gặp trong bài thực hành về chuyển động quay (@lab:crab-pulsar). Vậy năm 1054 một ngôi sao đã kết thúc ở đó, và có thứ gì đó còn lại.

Các ngôi sao không sống mãi. Chương 7 cho thấy Mặt Trời đốt hiđrô trong khoảng mười tỉ năm, và Chương 8 cho thấy sao nặng hơn đốt nhiên liệu nhanh hơn nhiều. Câu hỏi của chương này là: khi một ngôi sao hết nhiên liệu, còn lại gì? Câu trả lời tùy vào khối lượng của sao. Một ngôi sao như Mặt Trời kết thúc thành một quả cầu nóng to cỡ Trái Đất. Sao nặng hơn kết thúc bằng một vụ nổ, để lại một quả cầu to cỡ một thành phố, hoặc một thứ còn lạ hơn nữa.

Ta bắt đầu với Mặt Trời. @sec:die-giants theo một ngôi sao một khối lượng Mặt Trời sau khi lõi hết hiđrô, khi nó phồng lên thành sao khổng lồ đỏ và đốt heli. @sec:die-white-dwarfs xem phần còn lại, một sao lùn trắng, và hỏi cái gì giữ nó đứng vững khi phản ứng nhiệt hạch đã ngừng; câu trả lời đặt ra một khối lượng lớn nhất cho loại sao này. @sec:die-massive-stars theo các sao nặng hơn khối lượng đó, qua hết nhiên liệu này đến nhiên liệu khác, tới một lõi sắt. Các mục sau theo sự sụp đổ của lõi ấy, vụ nổ và những gì nó để lại: sao neutron, sao xung và lỗ đen. Một bài thực hành đo xem sao xung Con Cua quay chậm lại thế nào.

## Mục tiêu

Sau chương này, bạn có thể:

- theo một ngôi sao như Mặt Trời từ dãy chính đến sao khổng lồ đỏ, tinh vân hành tinh và sao lùn trắng;
- tính khối lượng riêng của sao lùn trắng, giải thích ở mức ước lượng vì sao nó không sụp đổ, và phát biểu giới hạn Chandrasekhar;
- giải thích vì sao sao nặng đốt hết nhiên liệu này đến nhiên liệu khác, vì sao mỗi giai đoạn ngắn hơn giai đoạn trước, và vì sao chuỗi ấy dừng ở sắt;
- theo một sao nặng đến lúc lõi sụp đổ và thành siêu tân tinh, với các neutrino của SN 1987A làm bằng chứng;
- tìm tốc độ quay chậm lại của sao xung Con Cua từ chu kì và tốc độ thay đổi của chu kì, cùng công suất nó mất đi;
- tính bán kính Schwarzschild, và kể ra các bằng chứng về lỗ đen;
- nói được các nguyên tố trong cơ thể bạn được tạo ra ở đâu.

## Bạn đã sẵn sàng chưa?

Chương này dùng độ trưng của sao tính từ bán kính và nhiệt độ, thời gian sống của Mặt Trời, áp suất gần đúng ở tâm sao, và năng lượng nghỉ. Chương cũng dùng tốc độ thoát của M1 và biểu đồ HR của Chương 8. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại phần được ghi sau câu đó.

::: check chk:die-ready
1. Một ngôi sao có bán kính gấp đôi Mặt Trời và cùng nhiệt độ bề mặt. Độ trưng của nó gấp mấy lần? (@eq:str-luminosity-radius)
2. Vì sao một ngôi sao 10 khối lượng Mặt Trời sống ngắn hơn Mặt Trời, dù nó có nhiều nhiên liệu hơn? (@ex:str-lifetime)
3. Ước lượng áp suất ở tâm một ngôi sao từ khối lượng $M$ và bán kính $R$ của nó. (@ex:str-central-pressure)
4. Theo $E = mc^2$, $\qty{1}{g}$ khối lượng ứng với bao nhiêu năng lượng? (@eq:fst-rest-energy)
5. Tìm tốc độ cần để thoát khỏi bề mặt Trái Đất. (@eq:escape-speed)
6. Trên biểu đồ HR, các sao nóng và sáng nằm ở đâu, các sao lạnh mà sáng nằm ở đâu? (Chương 8)
:::

## Dự đoán

Trước khi đọc tiếp, hãy thử đoán. @fig:die-predict cho thấy ba ngôi sao trên dãy chính, nặng 1, 15 và 25 khối lượng Mặt Trời. Ngôi sao nào cũng sẽ đốt hết nhiên liệu rồi chết. Với mỗi sao, hãy đoán thứ còn lại: không còn gì, một quả cầu to cỡ Trái Đất, một quả cầu to cỡ thành phố, hay một thứ không phát ra ánh sáng. Sao nặng hơn có luôn để lại tàn dư nặng hơn không? Hãy ghi lại các phỏng đoán. Chương này sẽ lần lượt trả lời từng câu.

::: figure fig:die-predict {fig=a1-09-predict width=0.8}
Ba ngôi sao trên dãy chính, nặng 1, 15 và 25 khối lượng Mặt Trời, vẽ với bán kính đúng tỉ lệ. Khi chết, mỗi sao sẽ để lại gì?
:::

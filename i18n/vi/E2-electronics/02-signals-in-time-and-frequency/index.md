---
title: Tín hiệu theo thời gian và theo tần số
source: content/E2-electronics/02-signals-in-time-and-frequency/index.md
source_hash: "e1787ea7"
translator: agent
reviewed_by: ""
---

::: figure fig:sig-opening {fig=e2-02-opening width=1}
Hai sợi cáp cùng dài $\qty{5}{m}$, đặt cạnh bước sóng trong chân không của tín hiệu mà mỗi sợi mang. (a) Cáp loa mang âm thanh có tần số đến $\qty{20}{kHz}$, với bước sóng $\qty{15}{km}$: cả sợi cáp chỉ dài bằng một phần ba nghìn bước sóng, và tại mỗi thời điểm hiệu điện thế gần như như nhau từ đầu này đến đầu kia. (b) Cáp ăng-ten mang tín hiệu vô tuyến $\qty{100}{MHz}$, với bước sóng $\qty{3.0}{m}$: sợi cáp chứa hơn một bước sóng rưỡi, và hiệu điện thế đổi dấu dọc theo nó.
:::

Nối loa với bộ khuếch đại, gần như cặp dây nào cũng dùng được: dây chuông điện, dây đèn, hai sợi dây cắm xoắn vào nhau. Tiếng nhạc nghe vẫn thế. Nhưng nối máy thu thanh với ăng-ten trên mái nhà, cửa hàng sẽ bán cho bạn một sợi cáp đồng trục đúng loại, có tổng trở định sẵn, và dặn đừng dùng thứ gì khác. Cả hai sợi cáp đều đưa một tín hiệu từ chỗ này đến chỗ khác cách vài mét. Vì sao sợi thứ nhất loại nào cũng được, còn sợi thứ hai thì không?

Câu trả lời nằm ở chỗ mỗi tín hiệu thay đổi nhanh đến đâu. Những nốt cao nhất của bản nhạc ở gần $\qty{20}{kHz}$. Một thay đổi trong sợi cáp lan dọc theo nó với tốc độ khoảng hai phần ba tốc độ ánh sáng, nên trong một chu kì của nốt cao nhất nó đi được khoảng $\qty{10}{km}$, còn trong chân không bước sóng là $\qty{15}{km}$. Cáp loa dài $\qty{5}{m}$. Tại mỗi thời điểm, hiệu điện thế của nó gần như như nhau từ đầu này đến đầu kia, và sợi cáp chỉ là hai sợi dây có điện trở nhỏ (@fig:sig-opening (a)). Một đài phát thanh ở gần $\qty{100}{MHz}$ có bước sóng $\qty{3.0}{m}$, ngắn hơn sợi cáp. Lúc này hai đầu cáp cùng một lúc gặp hai phần khác nhau của sóng, và sợi cáp không còn là một cặp dây nữa mà là một đường đi cho sóng. Sóng có thể phản xạ ở đầu cáp, và phản xạ nhiều hay ít là do sợi cáp (@fig:sig-opening (b)).

Vậy câu hỏi "dây dẫn có quan trọng không?" chưa có câu trả lời chừng nào bạn chưa nói tín hiệu nào đi qua nó. Chương này cho ta ngôn ngữ để nói điều đó. Một tín hiệu có thể đọc theo hai cách: như một hiệu điện thế thay đổi theo thời gian, đường vẽ trên màn hình máy hiện sóng, hoặc như một tổng các hàm sin có tần số khác nhau, mỗi hàm có độ lớn riêng. Cách thứ hai rất mạnh, vì một mạch gồm điện trở, tụ điện và cuộn cảm xử lí từng hàm sin riêng rẽ: một hàm sin đi vào thì một hàm sin cùng tần số đi ra, chỉ lớn hơn hoặc nhỏ hơn và bị dịch đi. Cho nên chỉ một đường cong, đáp ứng ở mỗi tần số, đã cho biết mạch làm gì với mọi tín hiệu.

Trước hết, chương tách các tín hiệu thành những hàm sin. Sau đó nó tìm đáp ứng của một mạch ở mỗi tần số bằng phasor và tổng trở của E1, vẽ đáp ứng đó thành đồ thị Bode, và dùng nó để thiết kế các bộ lọc bậc một và bậc hai. Nửa sau của chương nối hai bức tranh, thời gian và tần số, với nhau, chỉ ra khi nào kích thước của mạch làm mô hình thông số tập trung không còn đúng, và biến card âm thanh của máy tính thành một dụng cụ đo cho phòng thí nghiệm tại nhà.

Chương này dùng tụ điện và mạch RC của E1, Chương 5 và 6, cùng phasor, tổng trở và cộng hưởng của E1, Chương 11. Từ Chương 1, nó lấy mạch chia điện áp, phương pháp điện thế nút và mạch tương đương Thévenin; các công cụ này dùng với tổng trở cũng như với điện trở. Nó dùng số phức và logarit.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một tín hiệu bằng dạng sóng của nó theo thời gian và bằng các hàm sin tạo nên nó, bằng lời và bằng một phổ đọc trên máy tính;
- dùng phasor và tổng trở của E1 để tìm tỉ số giữa tín hiệu ra và tín hiệu vào của một mạng ở mỗi tần số;
- vẽ và đọc đồ thị Bode của hệ số khuếch đại và độ lệch pha, với các độ dốc tính bằng đêxiben trên đêcac và các tần số gãy;
- thiết kế các bộ lọc thông thấp, thông cao và thông dải bậc một và bậc hai, và tìm đáp ứng của mỗi bộ lọc với một bước nhảy và với một sóng vuông;
- nói khi nào kích thước của mạch, so với bước sóng, làm mô hình thông số tập trung không còn đúng;
- đo đáp ứng tần số của một bộ lọc RC và một bộ lọc RLC bằng card âm thanh.

## Bạn đã sẵn sàng chưa?

Chương này dùng điện kháng, tổng trở, hằng số thời gian, giá trị hiệu dụng và logarit. Hãy thử các câu hỏi. Nếu có câu trả lời sai, hãy đọc lại E1: @eq:lac-reactance, @eq:lac-impedances, @eq:lac-z-size, @eq:cur-rc-charge và @eq:lac-rms.

::: check chk:sig-ready
1. Tìm điện kháng của một tụ điện $\qty{10}{nF}$ ở $\qty{1.59}{kHz}$, và của một cuộn cảm $\qty{10}{mH}$ ở $\qty{5.03}{kHz}$.
2. Một điện trở $\qty{100}{Ω}$ mắc nối tiếp với một cuộn cảm $\qty{10}{mH}$. Tìm độ lớn và góc của tổng trở của chúng ở $\qty{1.59}{kHz}$.
3. Một tụ điện $\qty{10}{nF}$ được nạp qua $\qty{10}{kΩ}$ từ một nguồn $\qty{5.0}{V}$. Tìm hằng số thời gian, và hiệu điện thế của tụ sau một hằng số thời gian kể từ lúc bắt đầu.
4. Một sóng hình sin có biên độ $\qty{1.0}{V}$. Giá trị hiệu dụng của nó là bao nhiêu?
5. Tìm $\log_{10} 1000$, $\log_{10} 2$, $\log_{10} 0{,}5$ và $10^{-1{,}5}$.
:::

## Dự đoán

::: figure fig:sig-predict {fig=e2-02-predict width=0.9}
Một sóng vuông $\qty{1}{kHz}$, từ $\qty{0}{V}$ đến $\qty{1}{V}$, đi vào một bộ lọc thông thấp RC có tần số gãy cũng là $\qty{1}{kHz}$. Cái gì đi ra?
:::

Trước khi đọc tiếp, hãy nhìn @fig:sig-predict. Một sóng vuông $\qty{1}{kHz}$ đi vào một bộ lọc thông thấp gồm một điện trở và một tụ điện, được chọn sao cho tần số gãy của nó, tần số mà từ đó nó bắt đầu cắt, cũng là $\qty{1}{kHz}$. Hãy phác dạng sóng đi ra. Nó còn vuông không? Nó có nhỏ đi không? Nó có còn đi từ gần $\qty{0}{V}$ đến gần $\qty{1}{V}$ không? Hãy viết ra hình phác của bạn và một lí do. @ex:sig-predict-square trả lời câu hỏi theo hai cách, bằng các hàm sin và bằng hằng số thời gian, và hai cách cho cùng một kết quả.

---
title: Dòng điện và điện trở
source: content/E1-electricity-and-magnetism/06-current/index.md
source_hash: "d00b7406"
translator: agent
reviewed_by: ""
---

::: figure fig:cur-opening {fig=e1-06-opening width=1}
Một cục pin làm cho dòng điện $I$ chạy quanh một mạch kín qua một bóng đèn. Ô vuông cho thấy một đoạn ngắn của dây đồng, được phóng to. Các ion đồng nằm trên một mạng đều đặn. Các electron tự do chuyển động nhanh theo những hướng hỗn loạn (mũi tên xám), và cả đám cùng trôi chậm ngược chiều dòng điện. Với dòng điện $\qty{1}{A}$ trong một dây có tiết diện $\qty{1}{mm^2}$, tốc độ trôi nhỏ hơn một phần mười milimét mỗi giây.
:::

Bấm công tắc, và bóng đèn sáng ngay. Có một cái gì đó chuyển động trong dây, nhưng đó là cái gì, và nó đi nhanh đến đâu? Có thể bạn nghĩ rằng các electron lao vút từ cục pin tới bóng đèn. Không phải vậy. Trong một dây đồng có dòng điện $\qty{1}{A}$, các electron trôi với tốc độ nhỏ hơn $\qty{0.1}{mm/s}$, chậm hơn một con ốc sên. Một electron rời cục pin cần nhiều giờ mới tới được một bóng đèn cách đó một mét. Thế nhưng bóng đèn sáng lên trong chưa tới một micrô giây.

Câu hỏi của chương này là: cái gì chuyển động trong dây dẫn, và nó đi nhanh đến đâu?

Trong @sec:cur-current, ta định nghĩa dòng điện và mật độ dòng điện, và ta đếm các điện tích chuyển động. Phép đếm cho ta tốc độ trôi chậm, và điện tích chuyển động trong một mạch kín cho ta định luật liên tục. Trong @sec:cur-ohm, ta thấy rằng dòng điện trong một kim loại tỉ lệ với hiệu điện thế giữa hai đầu nó. Đó là định luật Ohm. Một mô hình đơn giản, trong đó các electron va chạm với các ion, giải thích định luật này, và số liệu của đồng, vônfram và thuỷ ngân cho thấy nó đúng ở đâu và sai ở đâu. Trong @sec:cur-emf, ta nhìn vào bên trong một cục pin thật: một nguồn năng lượng lí tưởng và một điện trở nhỏ. Điều này giải thích vì sao hiệu điện thế của một cục pin giảm khi nó cho một dòng điện lớn. Ở đó ta cũng tìm công suất mà một dòng điện mang theo, và nhiệt lượng mà nó toả ra trong một điện trở. Trong @sec:cur-circuits, ta ghép các nguồn và các điện trở thành mạng, và giải chúng bằng hai quy tắc của Kirchhoff. Trong @sec:cur-rc, một tụ điện nạp điện và phóng điện qua một điện trở, và ta tìm xem năng lượng đi đâu; một mô phỏng theo dõi quá trình nạp điện từng bước một. Trong @sec:cur-rc-lab, bạn ghi lại sự phóng điện của một tụ điện bằng một bo mạch vi điều khiển và đo hằng số thời gian của nó. @sec:cur-misconceptions liệt kê sáu quan niệm sai phổ biến về mạch điện.

## Mục tiêu

- Định nghĩa dòng điện và mật độ dòng điện, và tìm tốc độ trôi của các electron trong một dây dẫn từ cường độ dòng điện.
- Dùng phương trình liên tục để cho biết điều gì xảy ra với điện tích tại một nút mạch và trong một mặt kín.
- Phát biểu định luật Ohm, và tính điện trở của một dây dẫn từ điện trở suất và hình dạng của nó.
- Giải thích định luật Ohm bằng mô hình Drude, và cho biết mô hình này sai ở đâu.
- Đọc điện trở suất của một kim loại từ một bảng số liệu, và tìm sự thay đổi của nó theo nhiệt độ.
- Mô hình hoá một cục pin bằng một suất điện động mắc nối tiếp với một điện trở trong, và đo điện trở trong của một viên pin AA bằng một đồng hồ vạn năng.
- Tính công suất của một dòng điện và nhiệt lượng toả ra trong một điện trở, và tìm tải nhận được công suất lớn nhất từ một nguồn.
- Giải một mạng gồm các nguồn và các điện trở bằng quy tắc nút và quy tắc vòng, và dùng các quy tắc cho điện trở mắc nối tiếp và mắc song song.
- Mắc đúng một ampe kế và một vôn kế, và ước lượng sai số mà mỗi dụng cụ gây ra.
- Tìm điện tích, hiệu điện thế và cường độ dòng điện của một tụ điện nạp điện hay phóng điện qua một điện trở, và năng lượng mà điện trở nhận.
- Đo hằng số thời gian của một mạch RC bằng một bo mạch vi điều khiển.

## Kiến thức cần có

Bạn cần các điện tích tự do của một vật dẫn điện (Chương 1), điện trường và lực tác dụng lên một điện tích (Chương 2), thông lượng qua một mặt (Chương 3), và điện thế cùng hiệu điện thế (Chương 4). Từ M1 Cơ học, bạn cần định luật II Newton (Chương 3) và công và công suất của Chương 6. Phần toán là tích phân mặt của math3:N2, Chương 14, mà Chương 3 đã dùng cho thông lượng, và đạo hàm riêng.

## Bạn đã sẵn sàng chưa?

::: check chk:cur-ready
1. Một điện tích $\qty{3.0}{\mu C}$ đi từ một điểm có điện thế $\qty{12}{V}$ tới một điểm có điện thế $\qty{0}{V}$. Điện trường thực hiện lên nó một công bằng bao nhiêu (Chương 4)?
2. Hai bản phẳng cách nhau $\qty{2.0}{mm}$ có hiệu điện thế $\qty{6.0}{V}$. Tìm độ lớn của điện trường đều giữa chúng.
3. Một vật khối lượng $m$ chịu tác dụng của lực $F$ và bắt đầu chuyển động từ trạng thái nghỉ. Tìm tốc độ của nó sau thời gian $t$ (M1, Chương 3).
4. Một động cơ thực hiện công $\qty{600}{J}$ trong $\qty{4.0}{s}$. Công suất trung bình của nó bằng bao nhiêu (M1, Chương 6)?
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Một bóng đèn cách cục pin một mét dây. Khi bạn đóng công tắc, các electron từ cục pin tới được bóng đèn sau một micrô giây, một giây hay một giờ?
2. Một dây đồng dài gấp đôi một dây đồng khác có cùng độ dày. Điện trở của nó lớn gấp hai, lớn gấp bốn hay bằng điện trở của dây kia?
3. Bạn nối một sợi dây to thẳng qua hai cực của một viên pin AA trong chốc lát. Hiệu điện thế giữa hai cực có còn là $\qty{1.5}{V}$ không?
4. Một cục pin nạp điện cho một tụ điện qua một điện trở. Một điện trở lớn hơn có làm lãng phí nhiều năng lượng hơn dưới dạng nhiệt, ít năng lượng hơn, hay bằng như vậy?

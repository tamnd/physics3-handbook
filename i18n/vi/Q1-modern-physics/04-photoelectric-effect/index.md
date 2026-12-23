---
title: Hiện tượng quang điện
source: content/Q1-modern-physics/04-photoelectric-effect/index.md
source_hash: "d8e355d1"
translator: agent
reviewed_by: ""
---

::: figure fig:pho-opening {fig=q1-04-opening width=1}
Ý tưởng của thiết bị của Millikan năm 1916, vẽ lại thành một hình phác theo mô tả trong bài báo của ông, không theo tỉ lệ [@millikan1916]. Một bánh xe trong chân không mang các trụ natri, kali và liti. Một con dao, được một nam châm điều khiển từ bên ngoài, cắt một bề mặt mới trên mỗi kim loại. Ánh sáng của một vạch của đèn hồ quang thuỷ ngân chiếu vào bề mặt mới, và một lồng bằng lưới đồng thu các electron. Bánh xe có thể quay mỗi kim loại tới trước một tấm dùng để đo hiệu điện thế tiếp xúc.
:::

Năm 1916 ở Chicago, Robert Millikan làm một xưởng cơ khí nhỏ bên trong chân không, @fig:pho-opening. Trong một bình thuỷ tinh được bơm tới áp suất thấp, một bánh xe giữ các trụ của ba kim loại kiềm. Một con dao, do nam châm điều khiển từ bên ngoài, cắt một lớp mỏng khỏi một trụ và để lại bề mặt mà không khí chưa chạm vào. Sau đó Millikan cho ánh sáng của một vạch của đèn hồ quang thuỷ ngân chiếu vào kim loại mới cắt. Ông đo hiệu điện thế làm dừng các electron mà ánh sáng đó làm bật ra. Ông làm như vậy với nhiều vạch của thuỷ ngân, từ tử ngoại đến lục [@millikan1916]. Millikan không tin vào lượng tử ánh sáng, và ông chờ đợi một công thức của Einstein sẽ sai. Nhưng các điểm của ông nằm trên đường thẳng của Einstein.

Câu hỏi của chương này: ánh sáng tím yếu giải phóng electron khỏi kali ngay lập tức, nhưng ánh sáng đỏ mạnh không giải phóng electron nào. Điều đó xảy ra thế nào?

Câu trả lời là ánh sáng trao năng lượng cho vật chất theo từng lượng tử có độ lớn $h\nu$, một lượng tử cho một electron. Một ánh sáng yếu có ít lượng tử, nhưng mỗi lượng tử đủ lớn để giải phóng một electron. Một ánh sáng đỏ mạnh có nhiều lượng tử, nhưng không lượng tử nào đủ lớn. Hằng số $h$ là hằng số Planck của Chương 3, và hiện tượng quang điện đo nó theo một cách mới.

Mục đầu tiên thu thập các sự kiện. Tế bào quang điện cho dòng điện tăng theo công suất của ánh sáng, nhưng hiệu điện thế hãm của nó không tăng theo công suất. Thay vào đó, hiệu điện thế hãm tăng theo tần số. Dưới tần số ngưỡng thì hoàn toàn không có dòng điện, và dòng điện bắt đầu không có độ trễ (@sec:pho-observations). Các phép ước lượng cho thấy sóng cổ điển không thể cho các kết quả này. Sóng cần nhiều giây hoặc nhiều ngày để giải phóng một electron trong ánh sáng yếu. Năng lượng mà sóng trao cũng sẽ tăng theo cường độ và giảm theo tần số (@sec:pho-waves-fail). Các lượng tử ánh sáng của Einstein năm 1905 cho tất cả các kết quả đó bằng một phương trình, $K_\mathrm{max} = h\nu - \phi$. Phương trình này còn tiên đoán một đường thẳng của hiệu điện thế hãm theo tần số, với hệ số góc $h/e$ (@sec:pho-einstein-equation). Phần còn lại của chương đo đường thẳng đó. Mục 4 làm khớp số liệu của Millikan cho natri và tìm $h$ cùng độ bất định. Mục 5 đếm các photon trong một chùm sáng. Mục 6 áp dụng hiện tượng này cho pin mặt trời, máy ảnh và mắt. Trong thí nghiệm ở nhà của Mục 7, bạn đo $h$ bằng các đèn LED, một bảng mạch nhỏ và máy quang phổ của Chương 1. Mục 8 thu thập sáu quan niệm sai phổ biến cùng các bằng chứng chống lại chúng.

## Mục tiêu

- Mô tả tế bào quang điện và năm kết quả của nó, với dòng điện theo hiệu điện thế cho nhiều công suất và nhiều màu của ánh sáng.
- Định nghĩa hiệu điện thế hãm và tần số ngưỡng, và đọc động năng lớn nhất của các electron từ một hiệu điện thế hãm.
- Chứng tỏ bằng một phép ước lượng rằng một sóng cổ điển không thể cho ngưỡng, sự không có độ trễ và sự phụ thuộc vào tần số.
- Phát biểu phương trình Einstein $K_\mathrm{max} = h\nu - \phi$ cùng các điều kiện của nó, và đọc $h/e$ và $\phi$ từ đường thẳng của $V_0$ theo $\nu$.
- Làm khớp số liệu năm 1916 của Millikan cho natri bằng bình phương tối thiểu, và cho $h$ cùng độ bất định của nó.
- Đếm các photon trong một chùm sáng, và giải thích một ống nhân quang điện, một pin mặt trời và ngưỡng của thị giác.
- Đo $h$ bằng các đèn LED và máy quang phổ dùng điện thoại, và nêu tên các sai số hệ thống.

## Kiến thức cần có

Từ Chương 1, bạn cần các sự kiện của Lenard và phép ước lượng đầu tiên của độ trễ (@sec:cri-light-electrons). Từ Chương 3, bạn cần hằng số Planck và lượng tử năng lượng (@sec:bbr-planck), và từ Chương 2 là electronvôn (@sec:fst-units). Từ E1 Điện học và từ học, bạn cần điện thế và cường độ của sóng điện từ (@sec:emw-energy). Phần toán là đường thẳng và phép khớp bình phương tối thiểu (math3:P2, Chương 10).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn kiểm tra chúng trong chương.

1. Bạn tăng gấp đôi công suất của ánh sáng chiếu vào một kim loại. Tốc độ của các electron nhanh nhất tăng, giảm hay giữ nguyên?
2. Ánh sáng đỏ với công suất bất kì không giải phóng electron nào khỏi kẽm. Nếu bạn chờ một giờ, nó có giải phóng một vài electron không?
3. Ánh sáng đổi từ lục sang tím. Hiệu điện thế làm dừng các electron tăng, giảm hay giữ nguyên?
4. Trong ánh sáng yếu, electron đầu tiên rời đi ngay lập tức, hay sau một độ trễ?

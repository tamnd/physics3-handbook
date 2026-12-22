---
title: Các số đọc bị tản
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/01-rep-scatter.md
source_hash: "a1c4063e"
translator: agent
reviewed_by: ""
---

Một lần bấm giờ bằng tay một dao động có hai cú bấm, một lúc bắt đầu và một lúc dừng. Mỗi cú bấm đến hơi sau hay hơi trước thời điểm bạn định: mắt bạn phải thấy điện thoại đi qua vạch, và ngón tay cái của bạn phải cử động. Độ trễ vào khoảng 0,2 s, và nó thay đổi vài phần trăm giây từ cú bấm này sang cú bấm khác. Tính trung bình, độ trễ lúc bắt đầu và độ trễ lúc dừng triệt tiêu nhau, nhưng các chênh lệch của chúng thì không. Vậy mỗi lần bấm giờ là chu kì cộng với hiệu của hai sai số bấm. Dao động thêm phần riêng của nó, vì điện thoại không bao giờ ở đúng cùng một chỗ khi bạn bắt đầu. Và một lần bấm giờ đọc trên màn hiển thị được làm tròn đến 0,01 s.

Đó là các nguyên nhân của độ tản, và trong một lần bấm giờ bằng tay các cú bấm chiếm ưu thế. Với độ tản 0,05 s cho mỗi cú bấm, hiệu của hai cú bấm độc lập tản ra $\sqrt{2} \times 0{,}05 = 0{,}07$ s (@eq:msr-u-difference). Con số đó gấp bảy lần độ phân giải của đồng hồ bấm giây.

## Các điều kiện của một lần lặp lại

Độ tản bạn thấy phụ thuộc vào những gì bạn giữ cố định. VIM gọi tên hai bộ điều kiện [@jcgm2012vim]. Một **điều kiện lặp lại** giữ nguyên quy trình, người đo, hệ thống đo, điều kiện vận hành và địa điểm. Phép đo được lặp lại trên cùng một đối tượng trong một thời gian ngắn. Hai mươi lần bấm giờ do bạn làm, với một đồng hồ bấm giây, trên một con lắc, trong năm phút, được thực hiện trong điều kiện lặp lại. Độ trải của chúng cho thấy phần sai số thay đổi từ lần bấm này sang lần bấm khác.

Một **điều kiện tái lập** cho phép một số yếu tố đó thay đổi: người đo khác, đồng hồ bấm giây khác, địa điểm khác, ngày khác. VIM yêu cầu bạn nói rõ những yếu tố nào đã thay đổi. Hai mươi lần bấm giờ do ba người bạn làm, mỗi người dùng điện thoại của mình làm đồng hồ bấm giây, được thực hiện trong điều kiện tái lập. Mỗi người bạn có độ trễ phản ứng riêng, và có người bắt đầu muộn thường hơn là dừng muộn. Độ chệch đó như nhau trong mọi lần bấm của một người bạn, nên nó không hiện ra trong độ trải của các lần bấm đó. Nhưng nó làm dịch giá trị trung bình của chúng.

@fig:rep-conditions cho thấy hai trường hợp. Trong điều kiện lặp lại, các số đọc tản quanh một tâm. Trong điều kiện tái lập, mỗi người đo có tâm riêng, và độ trải của tất cả các số đọc rộng hơn độ trải của bất kì người đo nào. Đó là lời cảnh báo đầu tiên của chương này: một sai số giữ nguyên qua mọi lần lặp lại thì không thấy được trong độ trải.

::: figure fig:rep-conditions {fig=f2-03-conditions width=1}
Các lần bấm giờ mô phỏng một dao động trong hai bộ điều kiện. (a) Lặp lại: hai mươi lần bấm giờ do một người đo với một đồng hồ bấm giây, dưới dạng một biểu đồ chấm quanh một tâm. (b) Tái lập: hai mươi lần bấm giờ do mỗi người trong ba người đo làm với đồng hồ bấm giây của riêng họ, mỗi người đo một hàng. Tâm của các hàng chênh nhau tới 0,04 s. (c) Biểu đồ tần số của 200 lần bấm giờ do người đo của hình (a) làm, với các khoảng rộng 0,02 s. Hai mươi lần bấm của hình (a) là các chấm bên dưới.
:::

## Biểu đồ chấm và biểu đồ tần số

Một ít số đọc được thể hiện tốt nhất bằng một biểu đồ chấm: mỗi số đọc là một chấm trên một đường thẳng, các chấm cùng giá trị xếp chồng lên nhau. Bạn thấy ngay tâm, độ trải và bất kì số đọc nào nằm xa các số còn lại. Hình (a) của @fig:rep-conditions là một biểu đồ chấm của hai mươi lần bấm giờ.

Với hàng trăm số đọc, các chấm chen chúc nhau, và một biểu đồ tần số rõ hơn. Chia đường thẳng thành các khoảng có độ rộng bằng nhau, đếm số đọc trong mỗi khoảng, và vẽ một cột có chiều cao bằng số đó. Hình dạng phụ thuộc vào độ rộng của các khoảng: quá hẹp thì phần lớn các khoảng có không hoặc một số đọc, quá rộng thì gần như mọi số đọc rơi vào một khoảng. Một độ rộng chừng một phần tư độ trải, như trong hình (c), cho thấy hình dạng. Biểu đồ gợi ra một hình chuông, mà Chương 4 sẽ gọi tên.

Trước khi tính bất cứ điều gì từ một tập số đọc, hãy vẽ chúng theo thứ tự bạn đã lấy, cũng như dưới dạng một biểu đồ chấm. Một độ trôi, một bước nhảy sau khi thay đổi thiết bị, hay một số đọc gõ sai hiện ra trên đồ thị theo thứ tự. Chúng có thể ẩn đi trong một giá trị trung bình. @sec:rep-cavendish tìm thấy một bước nhảy và một lỗi in trong dữ liệu của Cavendish.

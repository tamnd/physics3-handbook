---
title: Phân tích mù
source: content/F2-measurement-and-uncertainty/12-systematic-errors/06-sys-blind.md
source_hash: "16d9e251"
translator: agent
reviewed_by: ""
---

Viên bi của Chương 8 đọc thấp, nên ta đã tìm một nguyên nhân và thấy âm thanh đến muộn (@sec:cmb-free-fall-lab). Nếu nó đọc gần giá trị của con lắc thì đã không ai tìm. Đó là cái bẫy. Việc tìm sai số dừng lại khi kết quả trông có vẻ đúng, và "đúng" nghĩa là gần với điều ta chờ đợi. Khi đó những hiệu ứng đẩy kết quả về phía giá trị chờ đợi không bao giờ được tìm ra. Các kết quả khi đó tụ lại quanh giá trị được chấp nhận, như các tốc độ ánh sáng của thập niên 1930 trong @sec:sys-history.

Klein và Roodman đã đưa ra bằng chứng về lực kéo này [@klein2005, tr. 143-144]. Họ lấy các kết quả về thời gian sống của neutron và các đại lượng khác, mỗi kết quả được so với giá trị trung bình đã biết vào lúc nó xuất hiện. Quanh các giá trị trung bình trước đó, các kết quả cho $\chi^2 = 131{,}2$ với 83 bậc tự do. Quanh các giá trị cuối cùng được biết về sau, chúng cho 249,7. Vậy các kết quả khớp với điều được chờ đợi tốt hơn là với các giá trị tìm được về sau. MacCoun và Perlmutter cũng nói như thế về các hằng số: các ước lượng mới của các hằng số vật lí cơ bản thường gần với các giá trị đã công bố hơn mức mà sai số chuẩn của phép đo cho phép chờ đợi [@maccoun2015, tr. 187].

## Giấu đáp số

Một phân tích mù giấu một khía cạnh nào đó của dữ liệu hoặc của kết quả để ngăn thiên kiến của người làm thí nghiệm [@klein2005, tr. 147]. Những người phân tích chọn các điều kiện lọc, tìm các hiệu chính và chạy các phép kiểm tra chéo mà không thấy con số họ sẽ công bố. Khi mọi lựa chọn đã được ấn định, họ gỡ bỏ phần giấu và công bố kết quả đúng như nó là. @fig:sys-blind cho thấy các bước.

::: figure fig:sys-blind {fig=f2-12-blind width=1}
Các bước của một phân tích mù với một độ lệch được giấu, dưới dạng một trục thời gian. Những người phân tích lập kế hoạch phân tích và cộng một độ lệch bí mật vào kết quả. Họ tìm các hiệu chính và chạy các phép kiểm tra trên kết quả đã bị che, rồi đóng băng phân tích. Chỉ khi đó họ mới gỡ độ lệch ra và công bố. Khoảng tô bóng đánh dấu thời gian kết quả bị giấu.
:::

Có nhiều cách giấu đáp số. Một cuộc tìm kiếm tín hiệu hiếm có thể giấu hộp tín hiệu, tức vùng dữ liệu nơi tín hiệu sẽ xuất hiện. Vùng này bị giấu cho tới khi các điều kiện lọc được ấn định [@klein2005, tr. 149]. Một phép đo một con số có thể cộng một độ lệch bí mật vào nó [@klein2005, tr. 153]. Những người phân tích vẫn thấy độ tản, các phần dư và các phép thử tính nhất quán, nên họ có thể tìm ra lỗi. Họ không thể thấy kết quả có khớp với người khác hay không.

## Các phép đo mù của neutron và muon

Bẫy từ năm 2018 giấu đáp số của nó trong đồng hồ. Một hệ số mà những người phân tích không biết đã nhân mọi thời gian lưu giữ. Điều đó dời $\tau_\mathrm{n}$ đi một độ lệch ngẫu nhiên tới 15 s về mỗi phía. Ba nhóm phân tích dữ liệu một cách độc lập và so các giá trị đã bị che của họ trước khi hệ số được gỡ ra [@pattie2018]. Đợt đo năm 2021 dùng cùng cách đó. Nó được gỡ phần giấu khi ba giá trị của $\tau_\mathrm{n}$ khớp nhau trong phạm vi 0,1 s [@gonzalez2021].

Thí nghiệm muon $g-2$ ở Fermilab đo một tần số so với một đồng hồ 40 MHz. Hai người ngoài nhóm cộng tác đặt đồng hồ đó ở một tần số bí mật giữa 39 997 và 39 999 kHz [@abi2021; @albahri2021]. Mỗi nhóm phân tích còn thêm một lớp che bằng phần mềm của riêng mình. Cả hai lớp che chỉ được gỡ ra sau khi các nhóm đã quyết định công bố [@albahri2021].

## Điều một phân tích mù không làm được

Một phân tích mù không tìm ra một sai số hệ thống, và không loại bỏ nó. Nó làm cho công sức tìm sai số như nhau dù kết quả thế nào. Một hiệu ứng mà không ai nghĩ tới vẫn ở lại trong một kết quả mù. Các bình chứa và các chùm tia của @sec:sys-neutron vẫn lệch nhau, dù có che hay không. Điều mà việc che loại bỏ là lực kéo về phía giá trị chờ đợi. Nó cũng làm độ bất định được công bố trung thực hơn, vì không ai có thể chỉnh phân tích cho tới khi nó khớp. MacCoun và Perlmutter lập luận rằng phương pháp này giúp các nhà khoa học tránh tự lừa mình, và nhiều ngành hơn nên dùng nó [@maccoun2015, tr. 188].

Một kết quả mù đi kèm một quy tắc: công bố điều mà phân tích đã đóng băng cho ra. Một lỗi tìm thấy sau khi gỡ phần giấu có thể được sửa, nhưng thay đổi đó và độ lớn của nó phải được báo cáo.

::: check chk:sys-blind
1. Vì sao một cuộc tìm sai số dừng lại khi kết quả trông có vẻ đúng lại làm kết quả bị chệch?
2. Một phân tích mù cộng một độ lệch bí mật vào $g$. Những người phân tích vẫn có thể làm những phép kiểm tra nào, và phép nào thì không?
3. Một phân tích mù có loại bỏ ảnh hưởng của một sai số hệ thống mà không ai nghĩ tới không?
:::

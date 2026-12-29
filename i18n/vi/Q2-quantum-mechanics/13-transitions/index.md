---
title: Lí thuyết nhiễu loạn phụ thuộc thời gian
source: content/Q2-quantum-mechanics/13-transitions/index.md
source_hash: "c1e155c4"
translator: agent
reviewed_by: ""
---

::: figure fig:tdp-opening {fig=q2-13-opening width=1}
Một cộng hưởng của hạt nhân liti 7. (a) Đường đi của các phân tử. Nam châm A và nam châm B bẻ chùm về hai phía ngược nhau. Ở giữa, một vòng dây đẩy các hạt nhân bằng một từ trường qua lại 5,585 triệu lần mỗi giây. (b) Phần chùm tới được máy thu theo từ trường tĩnh ở giữa, tính bằng phần trăm. Các điểm được đọc từ bài báo năm 1939 [@rabi1939].
:::

Năm 1938, Isidor Rabi và nhóm của ông ở New York cho một chùm phân tử mảnh đi qua ba nam châm. Nam châm đầu bẻ chùm sang một bên, và nam châm cuối bẻ nó trở lại, vào đúng máy thu. Ở giữa, họ đặt một vòng dây. Trong dây có một dòng điện chạy qua chạy lại vài triệu lần mỗi giây. Nó tạo ra một từ trường yếu, và từ trường ấy đẩy các hạt nhân trong phân tử.

Ở hầu hết các giá trị cài đặt, cú đẩy chẳng làm được gì. Rồi họ chỉnh từ trường tĩnh ở giữa đi khoảng 1 phần trăm, và hơn một phần ba chùm biến mất, @fig:tdp-opening. Đi thêm một bước nữa, mọi thứ lại như cũ.

Các phân tử thiếu mất không hề bị chặn lại. Hạt nhân của chúng đã lật ngược. Nam châm cuối bẻ một hạt nhân đã lật về phía sai, và phân tử của nó trượt khỏi máy thu. Từ trường yếu đã làm việc này, nhưng chỉ tại một chỗ trên thang đo. Ở đó, nhịp của cú đẩy khớp với các mức của hạt nhân: $\hbar\omega$ là khoảng cách giữa chúng.

Bạn biết rằng ánh sáng có năng lượng $\hbar\omega$ đưa được một nguyên tử từ mức này lên mức kế tiếp. Bạn đã dùng quy tắc ấy từ Q1, mà chưa ai nói cho bạn biết vì sao nó đúng. Cho tới giờ, mọi toán tử $\hat{H}$ trong sách này đều đứng yên theo thời gian. Trong một thế giới như thế, trạng thái có năng lượng xác định giữ nguyên năng lượng ấy mãi mãi. Không có gì nhảy cả. Chương này cho $\hat{H}$ thay đổi.

Mở đầu là hai trạng thái và một liên kết không đổi (@sec:tdp-two-states). Rồi liên kết có nhịp, và bạn theo dõi được trạng thái một cách chính xác (@sec:tdp-rabi). Từ đó ta có hình dạng của đường cong ở trên (@sec:tdp-resonance), và nghệ thuật quay một trạng thái đi một góc tuỳ chọn (@sec:tdp-pulses). Những đồng hồ tốt nhất hoạt động theo cách này.

Nửa sau nói về những cú đẩy quá yếu để làm được nhiều. Một tích phân cho xác suất nhỏ của một thay đổi (@sec:tdp-first-order). Nếu có nhiều trạng thái cuối, các xác suất nhỏ cộng lại thành một tốc độ đều đặn (@sec:tdp-golden-rule). Với quy tắc này, bạn nói được một nguyên tử nhận và phát ánh sáng nào (@sec:tdp-light), và một trạng thái kích thích tàn đi ra sao (@sec:tdp-decay). Trong bài thực hành, hai con lắc trên một sợi dây tuân theo cùng một công thức với các hạt nhân (@lab:tdp-pendulums).

## Mục tiêu

Học xong chương này, bạn có thể:

- theo dõi một hệ có hai trạng thái và một liên kết không đổi;
- dùng công thức Rabi cho một cú đẩy có nhịp, và nói được nó từ đâu mà ra;
- đọc độ rộng của một cộng hưởng, và gắn nó với thời gian của cú đẩy;
- chọn một xung làm lật một trạng thái, hoặc chỉ quay nó nửa chừng;
- tìm xác suất nhỏ của một lần chuyển mức từ một tích phân, và nói được khi nào có thể tin nó;
- dùng quy tắc vàng Fermi, và nêu được các giới hạn của nó;
- cho biết ánh sáng gây ra được những chuyển mức nào, và tính thời gian sống của trạng thái 2p của hiđrô.

## Kiến thức cần có

Chương 9 quan trọng hơn cả. Bạn cần quả cầu của các trạng thái spin (@fig:spn-ball) và bảng số gồm một con số và một mũi tên (@eq:spn-values). Bạn cũng cần sự quay của spin trong từ trường (@eq:spn-precession, @eq:spn-angle). Từ Chương 5, bạn cần cách viết trạng thái thành một danh sách các số, và sự thay đổi của nó theo thời gian (@eq:brk-evolution). Chương 11 đã cho bạn ý tưởng về số hạng nhỏ (@eq:ptb-split). Cho phần ánh sáng, bạn cần các trạng thái 1s và 2p (@eq:hyd-ground), quy tắc lọc lựa của phân tử quay (@sec:agm-molecule), và độ rộng của một vạch (@eq:cmt-line). Hai con lắc liên kết có trong M2 (@eq:cpl-beat-energy). Hệ phương trình vi phân tuyến tính có trong math3:N4.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Hai con lắc giống nhau treo trên một sợi dây chùng. Bạn đẩy một con lắc. Một lúc sau nó đứng yên, còn con lắc kia đung đưa. Bây giờ bạn làm một con lắc dài hơn một chút. Năng lượng có còn sang hết bên kia không?
2. Một từ trường có nhịp đúng làm lật một hạt nhân. Bạn làm từ trường ấy mạnh gấp đôi và để nó tác dụng trong cùng thời gian. Cuối cùng hạt nhân ở trạng thái nào?
3. Một cú đẩy có nhịp sai. Bạn chờ lâu hơn nhiều. Rốt cuộc trạng thái có lật không?
4. Bạn muốn biết tần số của một cộng hưởng càng chính xác càng tốt. Bạn sẽ đẩy mạnh và ngắn, hay đẩy nhẹ và lâu?
5. Một cú đẩy chậm làm thay đổi một hạt ở trạng thái cơ bản, rồi trở về không. Một cú đẩy đột ngột cùng độ mạnh cũng làm như vậy. Cú nào dễ để lại hạt ở trạng thái kích thích hơn?
6. Một nguyên tử đã ở trạng thái kích thích suốt mười lần thời gian sống của nó. Nó có dễ phân rã trong nanogiây tới hơn một nguyên tử vừa được kích thích không?

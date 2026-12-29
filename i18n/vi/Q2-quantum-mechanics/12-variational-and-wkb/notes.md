---
title: Ghi chú
source: content/Q2-quantum-mechanics/12-variational-and-wkb/notes.md
source_hash: "34d57d41"
translator: agent
reviewed_by: ""
---

## Lịch sử

Nửa đầu của chương này bắt đầu từ những sợi dây và những tấm kim loại. Trong cuốn sách về âm thanh năm 1877, Huân tước Rayleigh đoán hình dạng của một sợi dây đang rung, rồi tính âm của nó từ lời đoán ấy. Ông thấy rằng âm tính được luôn cao hơn một chút, và một hình dạng kém vẫn cho một âm tốt. Năm 1909, nhà vật lí Thuỵ Sĩ Walter Ritz biến điều đó thành một phương pháp [@ritz1909]. Ông dựng lời đoán từ nhiều hàm đơn giản và để đại số tìm hỗn hợp tốt nhất của chúng. Bằng cách này, ông tính được những hình mà cát vẽ ra trên một tấm vuông đang rung, một bài toán chưa ai giải được. Ông mất ngay trong năm ấy, khi mới 31 tuổi.

Heli là cuộc thử thách lớn của cơ học lượng tử mới. Thuyết quỹ đạo đã thất bại ở đó, dù những người thử sức đều tài giỏi. Egil Hylleraas làm việc với nó ở Göttingen và ở Oslo, bằng một chiếc máy tính cơ để bàn. Ý tưởng của ông là viết khoảng cách giữa hai electron vào lời đoán. Ba số hạng đã đưa ông đến gần giá trị đúng trong vòng vài phần trăm electronvôn [@hylleraas1929]. Ngày nay, máy tính dùng hàng nghìn số hạng cùng loại. Với một hạt nhân đứng yên, người ta đã biết năng lượng của heli đến hơn 40 chữ số [@nakashima2007].

Phân tử đến cùng lúc ấy. Năm 1927, Øyvind Burrau tính năng lượng của ion $\mathrm{H_2^+}$ [@burrau1927]. Cùng năm đó, Walter Heitler và Fritz London giải bài toán $\mathrm{H_2}$ với hai electron [@heitler1927]. Từ đây, một liên kết hoá học được suy ra từ các định luật vật lí. Nhưng năng lượng của nó từ đâu mà có? Năm 1933, Hans Hellmann chỉ vào động năng của các electron [@hellmann1933]. @tbl:vwk-bond-parts cho thấy vì sao câu hỏi này không có câu trả lời ngắn.

::: note {for=history}
Năm 1926, ba người ở ba nước viết ra sóng WKB: Gregor Wentzel [@wentzel1926], Hendrik Kramers [@kramers1926] và Léon Brillouin. Kramers còn tìm ra phần của các bức tường mềm, và cùng với nó là số $\frac12$ trong $n - \frac12$. Trong thuyết cũ, người ta tự tay thêm một nửa này vào. Nhưng Harold Jeffreys đã công bố cùng phép toán ấy trước họ, không dính dáng gì đến vật lí lượng tử [@jeffreys1925]. Vì thế ở Anh, bạn gặp cái tên WKBJ. Còn xưa hơn nữa là các bài báo năm 1837 của Joseph Liouville và của George Green. Green nghĩ đến những con sóng trong một con kênh hẹp dần.
:::

Trong một thời gian dài, neutron nảy chỉ là một bài tập trong sách giáo khoa. Một bài báo năm 1978 bàn về cách tìm nó bằng các neutron chậm, và nhóm ở Grenoble có trích dẫn bài ấy [@nesvizhevsky2005]. Khe ở Grenoble cho thấy mức thấp nhất lần đầu tiên vào năm 2002 [@nesvizhevsky2002]. Số liệu tốt hơn của năm 2005 là số liệu trong bài thực hành.

## Ứng dụng ngày nay

Phương pháp biến phân là công việc hằng ngày của hoá học. Các chương trình dựng những orbital của một phân tử từ hàng trăm hàm đơn giản, rồi vặn các số tự do cho đến khi năng lượng thấp nhất. Các hàm ấy thường là hàm Gauss. Như bạn đã biết, một hàm Gauss là một lời đoán kém cho nguyên tử. Nhưng tổng của vài hàm thì tốt, và các tích phân của nó tính rất nhanh. Trong những chương trình khác, một mạng nơron giữ vai lời đoán. Số tự do của nó lên tới hàng triệu, còn quy tắc thì vẫn là quy tắc của @thm:vwk-bound.

Các kĩ sư dùng phương pháp này cho cầu và tháp. Họ đoán hình dạng của một toà nhà khi nó đung đưa, rồi tính tần số thấp nhất của nó từ các năng lượng.

WKB có mặt ở mọi nơi mà một sóng chạy qua một thứ thay đổi chậm. Âm thanh đi trong đại dương qua hàng nghìn kilômét. Nó chạy trong một lớp nước có tốc độ âm thấp nhất, giữa hai điểm quay lui mềm. Sóng vô tuyến quay trở lại ở tầng khí quyển cao, và pha của tiếng vọng cho biết các electron ở đó phân bố thế nào. Dòng điện xuyên hầm trong một tranzito tí hon được tính bằng @eq:vwk-tunnel.

Các neutron nảy đang được dùng để tìm những lực mới. Một lực chỉ tác dụng trong vài micrômét sẽ làm các mức trên gương dời đi. Cho đến nay, chúng vẫn nằm đúng ở nơi trọng lực đặt chúng.

## Sách khác

Griffiths và Schroeter dành cho mỗi phương pháp một chương, có heli, ion $\mathrm{H_2^+}$ và nhiều bài tập [@griffiths2018]. Shankar nối WKB với tổng theo các đường đi [@shankar1994]. Cohen-Tannoudji, Diu và Laloë tính ion $\mathrm{H_2^+}$ đến từng chi tiết, với cả những lời đoán tốt hơn [@cohentannoudji1977]. Bài báo năm 2005 về neutron thì dài mà dễ đọc, và nó cho thấy một ý tưởng đơn giản như thế đòi hỏi bao nhiêu công phu [@nesvizhevsky2005].

## Thảo luận

- Một phương pháp không nói được sai số của nó lớn bao nhiêu: khi nào thì bạn tin nó?
- Hai lời đoán có cùng năng lượng, như cái lều và quả chuông trong hộp. Chúng tốt ngang nhau theo nghĩa nào?
- Hylleraas có một ý tưởng, còn máy tính có hàng triệu số tự do. Mỗi bên dạy bạn điều gì về heli?
- "Electron giữ hai proton lại như keo dán." Trong bức tranh này, điều gì đúng, và điều gì sai?
- Một lời đoán có thể chứng minh rằng một ion tồn tại. Có bao giờ một lời đoán chứng minh được rằng một ion *không* tồn tại không?
- Sóng WKB lớn vô hạn ở điểm quay lui, vậy mà nó vẫn có ích. Còn ở đâu nữa bạn dùng một công thức ngoài phạm vi tốt nhất của nó?
- Một sóng đi qua nơi mọi thứ thay đổi chậm thì không bị phản xạ. Bạn có biết ví dụ nào với âm thanh, ánh sáng hay nước không?
- Một neutron không thể nằm yên trên gương. Một quyển sách có thể nằm yên trên bàn không?
- Vì sao thí nghiệm của bài thực hành cần nhiều ngày để đếm? Nếu không phải lo về tiền, bạn sẽ thay đổi gì trong thí nghiệm?
- Trong bài thực hành, có một quy luật chỉ lớn bằng sai số. Làm sao bạn quyết định được nó có thật hay không?
- Bạn sẽ dùng phương pháp nào trong hai phương pháp để tìm âm của một quả chuông nhà thờ, và vì sao?

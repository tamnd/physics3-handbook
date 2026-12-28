---
title: Hàm sóng là gì?
source: content/Q2-quantum-mechanics/01-the-wave-function/09-wfn-meaning.md
source_hash: "86fbf343"
translator: agent
reviewed_by: ""
---

Bây giờ bạn đã biết tính toán với hàm sóng. Vậy nó là gì? Các nhà vật lí đã tranh luận về điều này suốt một trăm năm, và đến nay vẫn chưa xong. Mục này cho biết mọi người đồng ý ở đâu, các quan điểm rẽ ra ở đâu, và thí nghiệm có thể góp thêm điều gì.

## Điều không ai bàn cãi

Mọi nhà vật lí đều dùng chung bốn quy tắc, và đều tính ra những con số như nhau.

1. Giữa các phép đo, $\Psi$ tuân theo phương trình Schrödinger.
2. Khi có nhiều đường dẫn đến một chỗ, các biên độ của chúng cộng lại.
3. Xác suất của một kết quả là bình phương môđun của biên độ của nó.
4. Sau phép đo, bạn đi tiếp với một hàm sóng mới, hàm phù hợp với kết quả vừa đo.

Mọi dự đoán của tập này đều suy ra từ bốn quy tắc ấy. Chưa quy tắc nào từng sai trong một phép kiểm tra, mà một số phép kiểm tra thuộc loại chính xác nhất trong vật lí. Vậy người ta không tranh luận về các con số. Người ta tranh luận về câu chuyện đằng sau chúng.

Hãy đặt quy tắc 1 và quy tắc 4 cạnh nhau. Giữa các phép đo, sóng thay đổi đều đặn, không có gì ngẫu nhiên. Khi đo, nó thay đổi ngay lập tức, và thay đổi ra sao là do ngẫu nhiên. Nhưng máy dò cũng làm từ nguyên tử, mà nguyên tử thì tuân theo quy tắc 1. Thế thì tại sao phép đo lại cần một quy tắc riêng? Đó là [bài toán phép đo]{.idx}.

## Ba câu trả lời

*Bước nhảy là một phần của quy tắc.* Đây là quan điểm của phần lớn sách giáo khoa, bắt nguồn từ Niels Bohr và Werner Heisenberg. Hàm sóng là công cụ để dự đoán các dụng cụ sẽ chỉ gì, và khi đo, nó nhảy, hay sụp đổ, sang một hàm sóng mới. Nhiều người theo quan điểm này nói thêm rằng $\Psi$ mô tả điều chúng ta biết về electron, mà hiểu biết thì có thể thay đổi đột ngột. Cái giá phải trả là không ai nói được chính xác bộ phận nào của máy đo gây ra bước nhảy.

*Không có bước nhảy nào.* Năm 1957, Hugh Everett coi quy tắc 1 là toàn bộ sự thật, cho cả máy dò lẫn con người [@everett1957]. Khi đó, một electron có thể rơi vào hai chỗ sẽ để lại hai nhánh của thế giới. Mỗi nhánh có chấm sáng riêng và người quan sát riêng nhìn thấy nó. Người quan sát nào cũng chỉ thấy một kết quả, nên bước nhảy chỉ là vẻ ngoài. Cái giá phải trả là số nhánh nhiều vô kể, và một câu hỏi khó: xác suất nghĩa là gì, nếu mọi kết quả đều xảy ra?

*Electron lúc nào cũng có một vị trí.* Louis de Broglie đề xuất điều này năm 1927, và David Bohm xây dựng nó đầy đủ năm 1952 [@bohm1952a; @bohm1952b]. Sóng đi qua cả hai khe và dẫn đường cho electron. Electron thì đi qua một khe, với vận tốc $j/|\Psi|^2$ của @sec:wfn-current. Nếu có lúc nào đó vị trí của nhiều electron phân bố theo $|\Psi|^2$ thì về sau chúng luôn phân bố như thế, nên các chấm vẽ ra những vân quen thuộc. Cái giá phải trả hiện ra khi có hai hạt: vận tốc của hạt này phụ thuộc tức thời vào vị trí của hạt kia, dù hạt kia ở xa đến đâu.

@tbl:wfn-readings đặt ba câu trả lời cạnh nhau. Còn những câu trả lời khác nữa, và câu nào cũng có những người nghiêm túc ủng hộ.

| Cách hiểu | $\Psi$ là vật thật hay là hiểu biết của ta? | Có bước nhảy không? | Trước khi bạn nhìn, electron có vị trí không? |
|---|---|---|---|
| Sách giáo khoa | là công cụ; với nhiều người, là một dạng hiểu biết | có | câu hỏi không có nghĩa |
| Nhiều thế giới | là vật thật, và ngoài nó không có gì khác | không | không |
| Sóng dẫn đường | là vật thật, dẫn đường cho các hạt | không | có |

: Ba cách hiểu cùng một bộ bốn quy tắc. {#tbl:wfn-readings}

## Vì sao số đếm không phân xử được

Một cặp khe khéo hơn có cho biết ai đúng không? Không. Ba cách hiểu này được dựng lên sao cho chúng cho đúng các xác suất của quy tắc 3, với mọi thứ mà một máy dò có thể ghi được. Nếu hai câu chuyện khớp nhau ở mọi số đếm thì không số đếm nào phân biệt được chúng. Bạn có thể thích một câu chuyện hơn vì nó đơn giản, hoặc vì nó không để lại chỗ trống nào. Đó là một lí do, nhưng không phải là một phép đo.

Chuyện sẽ khác nếu có người sửa phương trình. Năm 1986, Giancarlo Ghirardi, Alberto Rimini và Tullio Weber đề xuất rằng các bước nhảy tự xảy ra, không cần phép đo nào [@ghirardi1986]. Một hạt đơn lẻ nhảy khoảng ba trăm triệu năm một lần. Trong một quả bóng gồm $10^{23}$ hạt thì cứ một phần mười micrô giây lại có một hạt nhảy, và nó kéo cả quả bóng theo. Vì thế một electron có thể đi hai đường, còn một quả bóng thì không. Đề xuất này có thể sai, và kiểm tra được, vì theo nó các vật nặng phải mất vân giao thoa.

Vậy là người ta đi tìm vân giao thoa của những vật ngày càng nặng. Năm 2019, một nhóm ở Viên cho các phân tử bay qua một dãy cách tử. Mỗi phân tử gồm tới 2000 nguyên tử và có khối lượng hơn 25 000 đơn vị khối lượng nguyên tử. Vân vẫn hiện ra, rõ đúng như phương trình Schrödinger đòi hỏi [@fein2019]. Kết quả này loại bỏ một số phiên bản có bước nhảy dày. Phiên bản năm 1986 thì vẫn đứng vững: với tốc độ của nó, một phân tử như vậy chỉ nhảy khoảng mười nghìn năm một lần.

## Đi tiếp thế nào

Trong tập này bạn chỉ cần bốn quy tắc trên. Khi cần một câu chuyện cho dễ nghĩ, hãy dùng câu chuyện của sách giáo khoa, và nhớ rằng nó chỉ là một trong nhiều câu chuyện. Khi nghe ai nói cơ học lượng tử "chứng minh" rằng ý thức tạo ra thế giới, hoặc rằng có nhiều thế giới, hãy hỏi thí nghiệm nào phân biệt được câu chuyện ấy với các câu chuyện khác. Đến nay chưa có thí nghiệm nào như thế.

Dù vậy, có một câu hỏi thuộc loại này cuối cùng đã được trả lời trong phòng thí nghiệm. Các hạt có mang theo những ghi chép giấu kín, mỗi hạt một bản riêng, định sẵn kết quả của chúng không? Muốn trả lời, ta cần hai hạt và một ý tưởng của John Bell. Câu chuyện đó nằm ở Q5.

---
title: Hàm sóng và ý nghĩa của nó
source: content/Q2-quantum-mechanics/01-the-wave-function/index.md
source_hash: "3307c865"
translator: agent
reviewed_by: ""
---

::: figure fig:wfn-opening {fig=q2-01-opening width=1}
Một cặp khe và ba lần đo, nhìn từ trên xuống. Hình là sơ đồ, không theo tỉ lệ. Electron bay từ dưới lên. Sau hai khe có một tấm chắn trượt ngang, để hở (a) riêng khe 1, (b) cả hai khe, hoặc (c) riêng khe 2. Đường cong ở phía trên mỗi hình cho biết electron rơi vào đâu, tính cho hai khe của Bach và các cộng sự [@bach2013]. Như trong bài báo của họ, mỗi đường cong được vẽ theo đỉnh của chính nó, nên các hình không cho biết đường nào cao hơn đường nào.
:::

Vào những năm 1960, Richard Feynman mô tả một thí nghiệm cho sinh viên của ông ở Caltech. Bắn electron vào một vách có hai lỗ, rồi đếm xem chúng rơi vào đâu ở phía sau. Sau đó bịt một lỗ và đếm lại. Ông dặn sinh viên đừng thử dựng thí nghiệm này, vì dụng cụ sẽ phải nhỏ đến mức không làm nổi [@feynman1965, Chương 1].

Nửa thế kỉ sau, người ta đã làm được những thứ nhỏ như thế. Năm 2013, Roger Bach, Damian Pope, Sy-Hwang Liou và Herman Batelaan công bố trọn vẹn thí nghiệm này [@bach2013]. Họ dùng một chùm ion cắt hai khe trên một màng dày $\qty{100}{nm}$. Mỗi khe rộng $\qty{62}{nm}$, và tâm của hai khe cách nhau $\qty{272}{nm}$. Trước đó đã có người cho electron đi qua những khe nhỏ. Cái mới là một tấm chắn trượt được ở phía sau hai khe, @fig:wfn-opening. Tấm chắn có thể che khe 1, che khe 2, hoặc để hở cả hai, trên cùng một cặp khe và trong cùng một chùm electron.

Khi chỉ một khe mở, electron toả ra thành một bướu rộng. Khi cả hai khe mở, chúng tạo thành các vân. Giữa các vân sáng là các vân tối, nơi hầu như không có electron nào rơi vào. Các vân tối này nằm ngay giữa bướu. Khi chỉ mở một khe, dù là khe nào, vẫn có nhiều electron rơi vào đó.

Câu hỏi của chương này là: vì sao thêm một đường để đến một chỗ lại làm cho chỗ ấy khó đến hơn?

Chương 11 của Q1 đã trả lời ngắn gọn: cộng biên độ của hai đường, rồi bình phương. Chương 13 của Q1 đã viết ra phương trình mà các biên độ tuân theo. Chương này xem xét kĩ từng phần của quy tắc ấy và đem nó ra dùng. Mục 1 tính ba đường cong của thí nghiệm và tìm ra số hạng làm cho một chỗ trở nên tối (@sec:wfn-two-slits). Mục 2 đi từ sóng đến số đếm electron cùng độ tản mạn của nó, và hỏi cần bao nhiêu electron để thấy một vân (@sec:wfn-density). Mục 3 định độ lớn của hàm sóng từ đòi hỏi rằng hạt phải ở đâu đó (@sec:wfn-normalization). Mục 4 hỏi làm sao ta biết quy tắc ấy là một phép bình phương, và kiểm tra điều đó bằng ba khe (@sec:wfn-three-slits). Nửa sau của chương tính các giá trị trung bình, theo dõi dòng chảy của xác suất, đọc động lượng từ sóng, và hỏi hàm sóng là gì.

## Mục tiêu

Học xong nửa đầu của chương, bạn có thể:

- tính số đếm phía sau hai khe từ biên độ của hai đường, và nói được vì sao các số đếm không cộng với nhau;
- vẽ các biên độ thành mũi tên, và phân biệt pha có ảnh hưởng với pha không có ảnh hưởng;
- đổi một hàm sóng thành số đếm kì vọng trong một khoảng, kèm theo độ tản mạn;
- ước lượng một thí nghiệm cần bao nhiêu hạt để cho thấy một hiệu ứng;
- chuẩn hoá một hàm sóng, và nói được một sóng không chuẩn hoá được thì dùng vào việc gì;
- giải thích ba khe kiểm tra phép bình phương trong quy tắc Born thế nào, và đọc một kết quả có sai lệch nhỏ.

## Kiến thức cần có

Từ M2, bạn cần giao thoa của hai sóng (@sec:itf-two-sources) và biên độ phức (@sec:sho-complex). Từ Q1, bạn cần cách đếm các sự kiện ngẫu nhiên (@sec:dcy-poisson), sóng vật chất và quy tắc Born ở Chương 11, và hàm sóng ở Chương 13. Về toán, bạn cần môđun của số phức và các tích phân, kể cả tích phân kép trong toạ độ cực (math3:N2).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Khi một khe mở, mỗi phút có 100 electron rơi vào một dải hẹp ở giữa màn. Khi cả hai khe mở, mỗi phút có bao nhiêu electron rơi vào dải đó?
2. Khi cả hai khe mở, số electron rơi trên toàn màn bằng mấy lần so với khi một khe mở?
3. Bảy electron đầu tiên đã rơi xuống màn. Nhìn bảy chấm, bạn có biết được một khe mở hay cả hai khe mở không?
4. Giả sử bạn đã đo hình ảnh của từng khe riêng và của từng cặp khe. Hình ảnh của ba khe còn có thể làm bạn bất ngờ không?

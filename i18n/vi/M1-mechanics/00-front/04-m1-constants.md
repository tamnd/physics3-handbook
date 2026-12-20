---
title: Hằng số và dữ liệu
source: content/M1-mechanics/00-front/04-m1-constants.md
source_hash: "4b2eb209"
translator: agent
reviewed_by: ""
---

Cuốn sách lấy mọi hằng số từ một tệp duy nhất, `constants.yaml` trong mã nguồn của sách, và văn bản không gõ tay một hằng số nào. Phần cuối sách in bảng các hằng số mà cuốn sách dùng, từ cùng tệp đó. Trang này nói các giá trị lấy từ đâu, cuốn sách dùng giá trị nào của $g$, và các quy tắc về con số và về dữ liệu.

## Các hằng số lấy từ đâu

- Hệ SI năm 2019, trong ấn bản thứ 9 của SI Brochure. Nó cố định bảy hằng số thành những con số chính xác, trong đó có tốc độ ánh sáng $c$ và hằng số Planck $h$. Giây, mét và kilôgam suy ra từ chúng. Một độ dài hay một khoảng thời gian trong cuốn sách này không có sai số nào do định nghĩa của đơn vị.
- Bộ giá trị CODATA năm 2022, cho các hằng số đo được. Trong cơ học, hằng số chính là hằng số hấp dẫn $G$. Độ bất định chuẩn tương đối của nó vào khoảng 2 phần 100 000, lớn hơn của mọi hằng số khác trong cuốn sách. Chương 11 kể Cavendish đã đo nó lần đầu như thế nào.
- IAU, cho thiên văn học: đơn vị thiên văn, được cố định thành một số mét chính xác vào năm 2012, và các giá trị danh định năm 2015 của Trái Đất và Mặt Trời. Tích $GM$ của Trái Đất lấy từ quỹ đạo của các vệ tinh, và được biết đến khoảng 2 phần $10^9$, tốt hơn nhiều so với $G$ hay $M$. Vì vậy, ở đâu có thể, cuốn sách dùng $GM$ chứ không dùng $M$.

Mỗi giá trị nêu nguồn và phiên bản của nó, như "CODATA 2022". Khi có một bộ giá trị mới, một thay đổi trong `constants.yaml` cập nhật toàn bộ cuốn sách, và danh sách thay đổi ghi lại điều đó.

## Gia tốc rơi tự do

Hai giá trị của $g$ xuất hiện trong cuốn sách. Giá trị chuẩn $g_\mathrm{n}$ là một quy ước, do Đại hội Cân đo Quốc tế cố định năm 1901. Nó là giá trị chính xác, và nó định nghĩa các đơn vị như kilôgam lực. Giá trị địa phương của $g$ là một phép đo, và nó thay đổi theo từng nơi.

@fig:m1-g-latitude cho thấy sự thay đổi lớn nhất, theo vĩ độ. Trái Đất quay, và hình dạng của nó dẹt ở hai cực, nên $g$ ở mực nước biển tăng từ xích đạo đến hai cực. Mô hình Trái Đất của hệ WGS 84, hệ dùng cho định vị vệ tinh, cho $g$ ở mực nước biển tại vĩ độ $\lambda$:

$$ g(\lambda) = g_\mathrm{e}\,\frac{1 + k\sin^2\lambda}{\sqrt{1 - e^2\sin^2\lambda}} $$

Ở đây $g_\mathrm{e} = 9{,}7803253359$ m/s² là giá trị ở xích đạo, $k = 0{,}00193185265241$, và $e^2 = 0{,}00669437999013$ là bình phương tâm sai của Trái Đất mô hình. Chương 11 suy ra độ lớn của sự thay đổi này từ chuyển động quay và hình dạng của Trái Đất.

::: figure fig:m1-g-latitude {fig=m1-00-g-latitude width=0.95}
Gia tốc rơi tự do ở mực nước biển theo vĩ độ, từ mô hình Trái Đất WGS 84. Nó tăng khoảng 0,5 phần trăm từ xích đạo đến hai cực. Đường cong gặp giá trị chuẩn $g_\mathrm{n}$ gần 45 độ. Hà Nội ở vĩ độ 21,0 độ, Thành phố Hồ Chí Minh ở 10,8 độ và Paris ở 48,9 độ.
:::

Giá trị này cũng giảm theo độ cao, khoảng 3,1 µm/s² cho mỗi mét bạn đi lên, và thay đổi một chút theo lớp đất đá bên dưới. Với một bài thí nghiệm trong nhà, các thay đổi này nhỏ hơn độ bất định của một điện thoại. Hãy dùng công thức cho vĩ độ của bạn khi so sánh một bài thí nghiệm với một giá trị được chấp nhận: nó cho 9,787 m/s² ở Hà Nội và 9,782 m/s² ở Thành phố Hồ Chí Minh.

Mỗi bài tập nêu giá trị của $g$ mà nó dùng. Khi bài tập không nêu, hãy dùng 9,81 m/s².

## Con số

- Mỗi con số có đơn vị SI, với một dấu cách giữa số và đơn vị: 9,81 m/s², 384 400 km. Các nhóm ba chữ số cách nhau bằng một dấu cách, không dùng dấu chấm hay dấu phẩy. Trong bản tiếng Việt, dấu thập phân là dấu phẩy.
- Một kết quả đo có độ bất định chuẩn của nó. Cuốn sách viết độ bất định trong ngoặc đơn sau các chữ số cuối: 9,807(3) m/s² nghĩa là 9,807 m/s² với độ bất định chuẩn 0,003 m/s². Độ bất định có một hoặc hai chữ số có nghĩa, và kết quả dừng ở cùng hàng đó.
- Một ví dụ mẫu giữ mọi chữ số đến cuối và chỉ làm tròn một lần, ở bước cuối cùng.
- Một kết quả được so sánh với một giá trị được chấp nhận qua khoảng cách đến giá trị đó, tính theo đơn vị độ bất định $u$ của nó, như @fig:m1-compare cho thấy. Trong khoảng 2 $u$, hai giá trị phù hợp. Ngoài 3 $u$, hãy tìm lỗi trong phương pháp trước khi khẳng định một kết quả mới.

::: figure fig:m1-compare {fig=m1-00-compare width=1.0}
Ba kết quả của một bài thí nghiệm con lắc ở Hà Nội, mỗi kết quả kèm độ bất định chuẩn $u$, so với giá trị được chấp nhận. Kết quả A phù hợp. Kết quả B chính xác, nhưng nó cách 6 $u$: phương pháp có một lỗi cần tìm, như một độ dài đo đến sai điểm. Kết quả C phù hợp, nhưng độ bất định của nó lớn đến mức sự phù hợp không nói lên được nhiều.
:::

F2 Phép đo và Độ bất định, đọc song song với cuốn sách này, trình bày phương pháp đầy đủ: các nguồn của độ bất định, cách chúng kết hợp, và cách khớp một đường thẳng. Ở phổ thông, S23 Thí nghiệm và Dữ liệu cho những bước đầu tiên.

## Dữ liệu

Các bài dữ liệu dùng dữ liệu của các thí nghiệm và quan sát thật. Ví dụ là cái búa và chiếc lông chim của Apollo 15, thời gian từng đoạn của một cuộc chạy 100 m và tầng đầu tiên của tên lửa Saturn V. Các ví dụ khác là sự quay chậm dần của sao xung Con Cua, các phép đo của Cavendish [@cavendish1798] và quỹ đạo của Sao Hỏa. Mỗi bộ dữ liệu nằm trong thư mục `data/M1/` của mã nguồn. Đi kèm nó là một chương trình tải nó từ nguồn, một mã kiểm tra và giấy phép của nó. Cũng đi kèm nó là cách trích dẫn và phần mà bài thí nghiệm dùng. Mỗi bài thí nghiệm nêu tên bộ dữ liệu của nó, để bạn tìm được.

Hãy giữ dữ liệu của chính bạn theo cùng cách đó. Lưu tệp gốc của mỗi lần đo với ngày và các điều kiện. Làm phần phân tích trên một bản sao, và giữ chương trình hoặc bảng tính đã làm nó.

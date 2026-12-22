---
title: Bảng tổng hợp độ bất định
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/index.md
source_hash: "4bb9d3d2"
translator: agent
reviewed_by: ""
---

::: figure fig:bdg-opening {fig=f2-05-opening width=1}
Một con lắc điện thoại và bảng tổng hợp độ bất định của nó, từ các số đọc mô phỏng. (a) Một chiếc điện thoại trong túi zip treo trên một sợi chỉ và dao động với một góc nhỏ. Chiều dài $L$ của nó đi từ điểm treo đến khối tâm, được đoán là nằm ở giữa điện thoại. (b) Sáu thành phần độ bất định của $g$ dưới dạng các cột nằm ngang, tính bằng m/s². Cột của khối tâm, 0,070 m/s², dài khoảng chín lần cột kế tiếp.
:::

Treo chiếc điện thoại của bạn trên một sợi chỉ, như trong bài thực hành của Chương 3, và để nó tự bấm giờ các dao động của mình. Năm lượt, mỗi lượt hai mươi dao động, cho chu kì tới khoảng 0,1 ms, tức một phần 15 000. Chiều dài từ điểm treo đến khối tâm vào khoảng 0,8 m, đọc trên một thước dây tới nửa milimét. Với một công thức hiệu chính cho kích thước của điện thoại, biên độ và không khí, các số này cho $g = \qty{9.857}{m/s^2}$. Độ bất định chuẩn của nó là 0,071 m/s², tức bảy phần nghìn.

Con số 0,071 đó đến từ đâu? Không phải từ chu kì. @fig:bdg-opening sắp xếp nó theo nguyên nhân, và một cột dài hơn hẳn các cột còn lại. Không ai đo khối tâm của điện thoại nằm ở đâu. Lời đoán "ở giữa điện thoại, xê dịch một xentimét" đóng góp 0,070 m/s². Phép bấm giờ, chiếm trọn Chương 3, đóng góp 0,0013 m/s².

Danh sách các nguyên nhân, mỗi nguyên nhân với phần của nó trong độ bất định của kết quả, là một bảng tổng hợp độ bất định. Chương này xây dựng một bảng như thế. Chương viết phép đo thành một mô hình, với mỗi hiệu chính là một đầu vào, và tìm các nguồn độ bất định bằng một sơ đồ. Chương đánh giá mỗi đầu vào theo loại A hoặc loại B và tổng hợp chúng thành một độ bất định chuẩn. Sau đó chương tìm đầu vào chiếm ưu thế và quyết định cần cải thiện điều gì. Một chiếc bút chì sửa được cột của @fig:bdg-opening trong một phút. Tiếp theo, chương đặt bảng của điện thoại cạnh bảng của một trọng lực kế tuyệt đối, đạt tới vài phần tỉ. Chương kết thúc với một bài thực hành, trong đó bạn xây dựng bảng đầy đủ cho con lắc điện thoại của chính mình.

## Mục tiêu

Sau chương này bạn có thể:

- viết một mô hình đo cùng các hiệu chính của nó, và gọi tên các đại lượng đầu vào và đại lượng đầu ra của nó;
- liệt kê các nguồn độ bất định của một phép đo bằng một sơ đồ nhân quả, và xếp mỗi nguồn: vào mô hình, bị phương pháp loại bỏ, hay nhỏ khi đánh giá;
- đánh giá mỗi đầu vào theo loại A hoặc loại B, và ghi nó vào một bảng tổng hợp cùng với phân bố và số bậc tự do của nó;
- tổng hợp các đầu vào độc lập thành độ bất định chuẩn tổng hợp, tìm mỗi thành phần bằng cách thay đổi từng đầu vào, và nói khi nào cách đó chính xác hay gần đúng;
- tìm đầu vào chiếm ưu thế, và đánh giá việc cải thiện mỗi đầu vào đem lại bao nhiêu;
- so sánh bảng tổng hợp của một con lắc điện thoại với bảng của một trọng lực kế tuyệt đối, từng số hạng một.

## Bạn đã sẵn sàng chưa?

Chương này dùng Chương 2, phân bố chữ nhật, các hiệu chính và đánh giá loại B (@sec:ins-rectangular, @sec:ins-calibration, @sec:ins-type-b). Chương dùng Chương 3, đánh giá loại A và phương sai của một tổng (@sec:rep-standard-error, @sec:rep-type-a), và Chương 4, các phân bố dưới dạng mật độ (@sec:dis-uniform). Hãy thử trả lời các câu hỏi.

::: check chk:bdg-ready
1. Một thước dây được đọc tới milimét gần nhất ở cả hai đầu của một chiều dài. Tìm độ bất định chuẩn của chiều dài từ hai số đọc. (@sec:ins-rectangular)
2. Đồng hồ của một chiếc điện thoại chính xác trong phạm vi $\pm 50$ ppm. Tìm độ bất định chuẩn mà nó gây ra cho một chu kì 1,8 s. (@sec:ins-type-b)
3. Năm lượt cho các chu kì với $s = \qty{0.25}{ms}$. Tìm độ bất định chuẩn của giá trị trung bình của chúng và số bậc tự do của nó. (@sec:rep-type-a)
4. Hai sai số độc lập có độ lệch chuẩn 0,3 mm và 0,4 mm. Tìm độ lệch chuẩn của tổng của chúng. (@sec:rep-standard-error)
5. Tìm $1/1{,}001^2$ tới sáu chữ số. Khi $x$ tăng 0,1 phần trăm thì $1/x^2$ giảm khoảng bao nhiêu phần?
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Ba đầu vào độc lập đóng góp 0,3 mm, 0,4 mm và 1,2 mm vào độ bất định của một chiều dài. Độ bất định chuẩn tổng hợp gần 1,3 mm hay 1,9 mm hơn? (2) Bạn có thể giảm một nửa thành phần lớn nhất hoặc thành phần lớn thứ hai. Cách nào làm giảm độ bất định tổng hợp nhiều hơn? (3) Một hiệu chính làm thay đổi một kết quả một lượng bằng một phần mười độ bất định của nó. Bạn có được bỏ nó, cùng với độ bất định của nó không? @sec:bdg-combining, @sec:bdg-dominant và @sec:bdg-misconceptions cho câu trả lời, và @exr:bdg-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.

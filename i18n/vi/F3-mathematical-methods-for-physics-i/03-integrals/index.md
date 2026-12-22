---
title: Tích phân
source: content/F3-mathematical-methods-for-physics-i/03-integrals/index.md
source_hash: "6a0c0fec"
translator: agent
reviewed_by: ""
---

::: figure fig:itg-opening {fig=f3-03-opening width=1}
(a) Một sợi dây chun treo trên một cái móc, và một chai nước kéo giãn nó một đoạn $x$. (b) Lực tác dụng lên dây chun theo độ giãn của nó, đo bằng các chai có khối lượng đã biết. Lực tăng khi dây chun giãn ra, và diện tích được tô dưới đường cong là công thực hiện lên dây chun.
:::

Hãy treo một sợi dây chun lên một cái móc và kéo đầu dưới xuống. Lúc đầu dây giãn ra mà gần như không tốn sức. Càng kéo càng nặng, và gần cuối, mỗi xentimét thêm vào cần một lực lớn. Bạn đã thực hiện bao nhiêu công lên dây chun? Vật lí phổ thông tính công bằng lực nhân quãng đường. Nhưng lực nào? Lực lúc bắt đầu bằng không, lực lúc cuối là lớn nhất, và cả hai lực đó nhân với độ giãn đều không ra công.

Thay vào đó, hãy cắt độ giãn thành nhiều bước nhỏ, như trong @fig:itg-opening b. Trong một bước nhỏ, lực gần như không đổi, nên công của bước đó gần bằng lực nhân với độ dài của bước. Cộng công của tất cả các bước, bạn có công toàn phần. Bước càng nhỏ, tổng càng tiến tới một con số: diện tích dưới đường cong của lực theo độ giãn. Con số này là tích phân của lực theo độ giãn. Với dây chun của hình vẽ, nó vào khoảng \qty{1.7}{J}, và bài thực hành của chương này, @lab:itg-rubber-band, sẽ đo nó.

Nhiều đại lượng toàn phần của vật lí được tính theo cùng ý tưởng đó. Khối lượng của một thanh có khối lượng riêng thay đổi dọc theo thanh là tổng của các khối lượng nhỏ. Khối lượng không khí phía trên đầu bạn cũng vậy. Điện tích trên một sợi dây, công để đưa một vật ra xa Trái Đất và xác suất để một số đọc lệch xa giá trị trung bình cũng là các tích phân. Bạn sẽ học cách cắt mỗi đại lượng toàn phần thành các mảnh nhỏ, viết ra một mảnh, tức phần tử của tích phân, rồi cộng các mảnh lại. Phép đổi biến, tích phân từng phần và bảng tích phân sau đó biến nhiều tích phân thành công thức. Một số tích phân chạy ra vô cùng, và một số không có công thức nào cả. Nổi tiếng nhất trong số này là tích phân Gauss, nền tảng của cả một ngành thống kê. Với những tích phân còn lại, có ba quy tắc mà máy tính dùng được cho mọi tích phân, kể cả tích phân của dữ liệu đo.

Ở đây mỗi tích phân bắt đầu từ một đại lượng vật lí và kết thúc bằng một con số mà bạn có thể kiểm tra. Trong bài thực hành, bạn treo các chai nước lên một sợi dây chun và đo độ giãn, khi tăng tải rồi khi giảm tải. Từ các số đọc này, bạn tìm công đưa vào và công lấy ra mà không cần công thức nào cho lực. Các chứng minh nằm trong Math 3.0. Ở math3:N1, tích phân như giới hạn của các tổng có trong Chương 10, định lí cơ bản trong Chương 11. Các phương pháp tính có trong Chương 12, các quy tắc tích phân số trong Chương 13. Phân bố chuẩn có trong math3:P1.

## Mục tiêu

Sau chương này bạn có thể:

- viết một đại lượng vật lí toàn phần, như công, khối lượng, điện tích hay xác suất, dưới dạng giới hạn của một tổng các mảnh nhỏ, và lập tích phân tương ứng với phần tử và các cận;
- dùng phép đổi biến, tích phân từng phần và bảng tích phân, rồi kiểm tra mỗi kết quả bằng đạo hàm và bằng đơn vị;
- tính một tích phân suy rộng và cho biết khi nào nó hữu hạn, như với công để thoát khỏi Trái Đất và điện trường của một sợi dây dài tích điện;
- dùng tích phân Gauss cho phân bố chuẩn và cho tốc độ của các phân tử khí;
- tính tích phân của một bảng số bằng quy tắc hình thang và bằng quy tắc Simpson, và ước lượng sai số từ độ dài của bước;
- đo đường cong lực theo độ giãn của một sợi dây chun và tính công bằng quy tắc hình thang, kèm độ bất định.

## Bạn đã sẵn sàng chưa?

Chương này dùng đạo hàm của các hàm sơ cấp, từ Chương 2 và từ giải tích phổ thông, và các khái niệm công, khối lượng riêng và lò xo của vật lí phổ thông (S15). Hãy thử trả lời các câu hỏi sau. Nếu sai câu nào, hãy đọc lại phần của Chương 2 hoặc của S15 ghi ở cuối câu đó.

::: check chk:itg-ready
1. Tìm đạo hàm của $x^3$, $\sin 2x$, $e^{-3x}$ và $\ln x$. (Chương 2, đạo hàm)
2. Một tam giác có đáy \qty{0.10}{m} và chiều cao \qty{20}{N}. Tìm diện tích của tam giác, kèm đơn vị. (hình học phổ thông)
3. Một lực \qty{12}{N} đẩy một cái hộp đi \qty{0.50}{m} theo hướng của lực. Tìm công thực hiện lên cái hộp. (S15, công)
4. Một lò xo với $k = \qty{200}{N/m}$ bị kéo giãn \qty{5.0}{cm}. Tìm lực của lò xo. (S15, lò xo)
5. Một thanh đồng chất dài \qty{0.50}{m} có khối lượng \qty{2.0}{kg}. Tìm khối lượng trên một đơn vị chiều dài và vị trí khối tâm của thanh. (S15, khối tâm)
:::

## Dự đoán

::: figure fig:itg-predict {fig=f3-03-predict width=0.8}
Ba định luật lực kéo giãn ba sợi dây chun thêm \qty{0.10}{m}. Mỗi lực bắt đầu từ không và kết thúc ở \qty{20}{N}: (A) lực tăng nhanh lúc đầu, (B) lực tăng tỉ lệ với độ giãn, (C) lực tăng chậm lúc đầu.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi sau về @fig:itg-predict. Dây nào trong ba dây cần nhiều công nhất, và dây nào cần ít nhất? Một học sinh nói rằng dây nào cũng cần $(\qty{20}{N})(\qty{0.10}{m}) = \qty{2.0}{J}$, vì lực đạt tới \qty{20}{N}. Học sinh đó có đúng với dây nào trong ba dây không? Câu trả lời có trong @sec:itg-sums, và @exr:itg-predict-check yêu cầu bạn tính các công này.

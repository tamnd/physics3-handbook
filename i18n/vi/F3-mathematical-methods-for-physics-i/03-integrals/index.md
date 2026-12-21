---
title: Tích phân
source: content/F3-mathematical-methods-for-physics-i/03-integrals/index.md
source_hash: "82b1298a"
translator: agent
reviewed_by: ""
---

::: figure fig:itg-opening {fig=f3-03-opening width=1}
(a) Một sợi dây chun treo trên một cái móc, và một chai nước kéo giãn nó một đoạn $x$. (b) Lực tác dụng lên dây chun theo độ giãn của nó, đo bằng các chai có khối lượng đã biết. Lực tăng khi dây chun giãn ra, và diện tích được tô dưới đường cong là công thực hiện lên dây chun.
:::

Hãy treo một sợi dây chun lên một cái móc và kéo đầu dưới của nó xuống. Lúc đầu dây chun giãn ra mà không cần bao nhiêu sức. Sau đó lực kéo cần thiết tăng lên, và gần cuối mỗi xentimét thêm vào cần một lực lớn. Bạn đã thực hiện bao nhiêu công lên dây chun? Vật lí phổ thông cho công bằng lực nhân quãng đường. Nhưng lực nào? Lực lúc bắt đầu bằng không, lực lúc cuối là lớn nhất, và không lực nào nhân với độ giãn cho ra công.

Thay vào đó, hãy cắt độ giãn thành nhiều bước nhỏ, như trong @fig:itg-opening b. Trong một bước nhỏ, lực gần như không đổi, nên công của bước đó bằng lực nhân với bước, với một độ gần đúng tốt. Cộng công của tất cả các bước, bạn có công toàn phần. Làm các bước nhỏ hơn nữa, và tổng tiến tới một con số: diện tích dưới đường cong của lực theo độ giãn. Con số này là tích phân của lực theo độ giãn. Với dây chun của hình vẽ, nó vào khoảng \qty{1.7}{J}, và bài thực hành của chương này, @lab:itg-rubber-band, đo nó.

Cùng một ý tưởng cho nhiều đại lượng toàn phần của vật lí. Khối lượng của một thanh có khối lượng riêng thay đổi dọc theo nó là một tổng của các khối lượng nhỏ. Điện tích trên một sợi dây, công để đưa một vật ra khỏi trường hấp dẫn của Trái Đất, xác suất để một phép đo rơi xa giá trị trung bình của nó và khối lượng của không khí phía trên đầu bạn đều là các tích phân. Chương này chỉ ra cách cắt mỗi đại lượng toàn phần thành các mảnh nhỏ, cách viết một mảnh, tức phần tử của tích phân, và cách tính tổng. Sau đó chương đưa ra các phương pháp biến một tích phân thành một công thức: phép đổi biến, tích phân từng phần và bảng tích phân. Một số tích phân chạy ra vô cùng, và một số không có công thức nào cả. Cho những tích phân này, chương đưa ra tích phân Gauss, nền tảng của cả một ngành thống kê, và ba quy tắc mà máy tính dùng cho bất kì tích phân nào, kể cả tích phân của dữ liệu đo.

Math 3.0 cho các chứng minh. Tích phân như giới hạn của các tổng có trong math3:N1, Chương 10, định lí cơ bản trong Chương 11, các phương pháp trong Chương 12 và các quy tắc tích phân số trong Chương 13. Phân bố chuẩn có trong math3:P1. Ở đây mỗi tích phân bắt đầu từ một đại lượng toàn phần vật lí và kết thúc bằng một con số mà bạn có thể kiểm tra. Trong bài thực hành, bạn treo các chai nước lên một sợi dây chun, đo độ giãn khi tăng tải và khi giảm tải, và tìm công đưa vào và công lấy ra từ các số đo của bạn, mà không cần công thức nào cho lực.

## Mục tiêu

Sau chương này bạn có thể:

- viết một đại lượng toàn phần vật lí, như một công, một khối lượng, một điện tích hay một xác suất, dưới dạng giới hạn của một tổng các mảnh nhỏ, và lập tích phân của nó với phần tử và các cận;
- dùng phép đổi biến, tích phân từng phần và bảng tích phân, và kiểm tra mỗi kết quả bằng đạo hàm và bằng đơn vị của nó;
- tính một tích phân suy rộng và nói khi nào nó hữu hạn, như với công để thoát khỏi Trái Đất và trường của một sợi dây dài tích điện;
- dùng tích phân Gauss cho phân bố chuẩn và cho tốc độ của các phân tử khí;
- tính tích phân của một bảng số bằng quy tắc hình thang và bằng quy tắc Simpson, và ước lượng sai số từ bước;
- đo đường cong lực theo độ giãn của một sợi dây chun và tính công của nó bằng quy tắc hình thang, kèm một độ bất định.

## Bạn đã sẵn sàng chưa?

Chương này dùng đạo hàm của các hàm sơ cấp, từ Chương 2 và từ giải tích phổ thông, và các khái niệm công, khối lượng riêng và lò xo của vật lí phổ thông (S15). Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của Chương 2 hoặc của S15 được nêu sau câu hỏi.

::: check chk:itg-ready
1. Tìm đạo hàm của $x^3$, $\sin 2x$, $e^{-3x}$ và $\ln x$. (Chương 2, đạo hàm)
2. Một tam giác có đáy \qty{0.10}{m} và chiều cao \qty{20}{N}. Tìm diện tích của nó, và cho đơn vị của diện tích. (hình học phổ thông)
3. Một lực \qty{12}{N} đẩy một cái hộp đi \qty{0.50}{m} theo hướng chuyển động của nó. Tìm công thực hiện lên cái hộp. (S15, công)
4. Một lò xo với $k = \qty{200}{N/m}$ bị kéo giãn \qty{5.0}{cm}. Tìm lực của lò xo. (S15, lò xo)
5. Một thanh đồng chất dài \qty{0.50}{m} có khối lượng \qty{2.0}{kg}. Tìm khối lượng trên một đơn vị chiều dài của nó, và vị trí khối tâm của nó. (S15, khối tâm)
:::

## Dự đoán

::: figure fig:itg-predict {fig=f3-03-predict width=0.8}
Ba định luật lực kéo giãn ba sợi dây chun thêm \qty{0.10}{m}. Mỗi lực bắt đầu từ không và kết thúc ở \qty{20}{N}: (A) lực tăng nhanh lúc đầu, (B) lực tăng tỉ lệ với độ giãn, (C) lực tăng chậm lúc đầu.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi này về @fig:itg-predict. Độ giãn nào trong ba độ giãn cần nhiều công nhất, và độ giãn nào cần ít nhất? Một học sinh nói rằng mỗi độ giãn cần $(\qty{20}{N})(\qty{0.10}{m}) = \qty{2.0}{J}$, vì lực đạt tới \qty{20}{N}. Học sinh đó có đúng với độ giãn nào trong ba độ giãn không? @sec:itg-sums cho các câu trả lời, và @exr:itg-predict-check yêu cầu bạn tính chúng.

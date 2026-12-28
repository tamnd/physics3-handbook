---
title: Tích phân
source: content/F5-computational-physics/05-integration/index.md
source_hash: "ed4ed361"
translator: agent
reviewed_by: ""
---

::: figure fig:qdr-opening {fig=f5-05-opening width=1}
Số đọc mô phỏng của một gia tốc kế nằm yên trong một giờ, cứ 0,01 s đọc một lần, được lấy tích phân hai lần. (a) Sai số vị trí khi độ lệch nền 0,0163 m/s² vẫn còn trong các số đọc. Đường cong thấp hơn giữ lại phần dư 0,0017 m/s² sau khi đã trừ độ lệch nền. Các đường cong là $b t^2/2$. (b) Sai số vị trí chỉ do sai số ngẫu nhiên 0,0314 m/s² gây ra, trong một lần chạy mô phỏng, cùng với dải một độ lệch chuẩn $\pm\sigma\sqrt{\Delta t\, t^3/3}$.
:::

Một tàu ngầm dưới lớp băng vùng cực không nhìn thấy sao, và tín hiệu vô tuyến của vệ tinh không tới được nó. Nó vẫn phải biết mình đang ở đâu. Một *hệ dẫn đường quán tính* cho nó biết điều đó mà không cần tín hiệu nào từ bên ngoài. Ba gia tốc kế đo gia tốc theo ba trục, và các con quay giữ cho biết hướng của ba trục ấy. Một máy tính lấy tích phân mỗi gia tốc một lần để được vận tốc, rồi thêm một lần nữa để được vị trí.

Điện thoại cũng mang loại gia tốc kế như vậy. Trong bài thực hành ở @sec:drv-phone-lab, một chiếc điện thoại nằm trên bàn, một ngón tay đẩy nó, và nó trượt tới khi dừng. Bản ghi 400 gia tốc của nó không nói gì về chỗ chiếc điện thoại dừng lại. Vì thế chương này hỏi: điện thoại đã đi được bao xa, nếu chỉ dựa vào gia tốc kế của chính nó? Cây thước cho $0{,}363 \pm 0{,}002$ m.

Câu trả lời gồm hai phần. Phần thứ nhất là quy tắc biến các mẫu thành một tích phân. Chương 3 của Tập F3 đã đưa ra ba quy tắc như thế: quy tắc trung điểm, quy tắc hình thang và quy tắc Simpson. Chúng khác nhau ở chỗ sai số giảm nhanh đến đâu khi bước nhỏ lại, và chương này xây dựng những quy tắc nhanh hơn.

Phần thứ hai là sai số của số liệu, và nó quan trọng hơn. Khi nằm yên, gia tốc kế của điện thoại đọc trung bình 0,0163 m/s² chứ không phải 0. Lấy tích phân độ lệch nền $b$ ấy một lần thì vận tốc tăng theo $b t$. Lấy tích phân lần nữa thì vị trí tăng theo $b t^2/2$. Sau một giờ, con số đó là

$$ \frac{b t^2}{2} = \frac{0.0163\ \mathrm{m/s^2} \times (3600\ \mathrm{s})^2}{2} = 105.6\ \mathrm{km}. $$

@fig:qdr-opening (a) cho thấy độ trôi này trong một lần chạy mô phỏng. Trừ đi độ lệch nền đo được lúc nằm yên, phần dư 0,0017 m/s² vẫn làm vị trí trôi 11 km trong một giờ. Sai số ngẫu nhiên của các số đọc gây hại ít hơn nhiều: khoảng 390 m sau một giờ (@fig:qdr-opening b). Một hệ dẫn đường quán tính phải giữ sai số dưới 1 km trong một giờ thì cần độ lệch nền nhỏ hơn $2 \times 1000/3600^2 = 1{,}5 \times 10^{-4}$ m/s². Đó là 16 phần triệu của $g$.

Chương này xây dựng các công cụ theo thứ tự. @sec:qdr-trapezoid đưa ra sai số của quy tắc hình thang và quy tắc Simpson, và ước lượng sai số từ hai bước. @sec:qdr-romberg lần lượt khử các số hạng sai số đứng đầu trong bảng Romberg, và giải thích vì sao các hàm tuần hoàn không cần sự giúp đỡ ấy. @sec:qdr-gauss đặt các điểm của quy tắc vào những chỗ có lợi nhất. @sec:qdr-singular xử lí các hàm dưới dấu tích phân trở nên vô hạn và các khoảng không có điểm cuối, với chu kì của con lắc và định luật Stefan-Boltzmann. @sec:qdr-twice lấy tích phân hai lần các gia tốc đo được và theo dõi độ lệch nền và nhiễu đi vào vị trí. Bài thực hành ở @sec:qdr-phone-lab tìm xem chiếc điện thoại đã đi bao xa.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính tích phân của một hàm bằng quy tắc hình thang và quy tắc Simpson hợp thành, và nêu sai số của mỗi quy tắc cùng bậc và điều kiện của nó;
- ước lượng sai số của một quy tắc từ kết quả với hai bước, và hiệu chỉnh kết quả bằng ước lượng đó;
- lập bảng Romberg, và giải thích vì sao quy tắc hình thang hội tụ nhanh với một hàm tuần hoàn trơn;
- tìm các nút và trọng số của một quy tắc Gauss-Legendre, và dùng nó khi có thể tính hàm dưới dấu tích phân tại bất kì điểm nào;
- khử một hàm dưới dấu tích phân vô hạn hoặc một khoảng vô hạn bằng một phép đổi biến;
- lấy tích phân hai lần một bản ghi gia tốc, và nêu sai số vị trí do độ lệch nền và do nhiễu gây ra;
- đo một quãng đường bằng gia tốc kế của điện thoại, cùng với độ bất định của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng tích phân xác định như giới hạn của các tổng, và quy tắc hình thang và quy tắc Simpson của Chương 3 của Tập F3. Nó cũng dùng chuỗi Taylor và phép ngoại suy Richardson (@sec:drv-richardson). Hãy thử trả lời các câu hỏi sau.

::: check chk:qdr-ready
1. Tính chính xác $\int_0^\pi \sin x\,\mathrm{d}x$.
2. Viết quy tắc hình thang cho $\int_a^b f\,\mathrm{d}x$ với $n$ khoảng có độ rộng $h$.
3. Một phương pháp có sai số $c h^2$. Nó cho 0,53960 với bước $h$ và 0,54020 với bước $h/2$. Hãy cho giá trị ngoại suy.
4. Các số đọc có sai số độc lập với độ lệch chuẩn $\sigma$. Độ lệch chuẩn của tổng $N$ sai số như thế là bao nhiêu?
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Quy tắc hình thang với 4 khoảng cho $\int_0^\pi \sin x\,\mathrm{d}x$ với sai số khoảng $-0{,}10$. Với 8 khoảng, sai số của nó vào khoảng bao nhiêu: $-0{,}05$, $-0{,}025$ hay $-0{,}006$? (2) Với $\int_0^{2\pi} e^{\cos x}\,\mathrm{d}x$, quy tắc Simpson với 8 khoảng tốt hơn hay kém hơn quy tắc hình thang với 8 khoảng? (3) Một gia tốc kế nằm yên có độ lệch nền 0,01 m/s². Sau bao lâu thì vị trí tính được trôi đi 1 m? @sec:qdr-trapezoid, @sec:qdr-romberg và @sec:qdr-twice cho câu trả lời, và @exr:qdr-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.

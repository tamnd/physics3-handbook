---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/03-integrals/notes.md
source_hash: "f3c1ce12"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Khoảng năm 250 trước Công nguyên, Archimedes tìm ra diện tích của một mảnh parabol bằng cách lấp đầy nó bằng các tam giác có diện tích cộng lại thành một chuỗi. Để tìm thể tích của một quả cầu, ông cắt nó thành các lát mỏng rồi cân chúng trên một đòn bẩy với một hình trụ và một hình nón. Đó là ý tưởng phần tử của @sec:itg-elements, sớm hơn hai nghìn năm. Newton vào những năm 1660 và Leibniz vào những năm 1670, độc lập với nhau, tìm ra định lí cơ bản của @sec:itg-sums. Tính diện tích dưới một đường cong và tính hệ số góc của một đường cong là hai phép toán ngược nhau. Leibniz đưa ra kí hiệu: chữ S dài của một tổng, viết lần đầu trong một bản thảo năm 1675, và $\mathrm{d}x$ của một bước nhỏ. Riemann đưa ra định nghĩa bằng giới hạn của các tổng năm 1854, và những người đi sau mở rộng định nghĩa này; Edwards kể lại câu chuyện đó [@edwards1979]. Tích phân Gauss xuất hiện trong công trình của de Moivre về các trò chơi may rủi năm 1733 và trong công trình của Laplace. Năm 1809, Gauss dùng phân bố chuẩn cho sai số của các quan sát thiên văn [@stigler1986]. Năm 1860, Maxwell tìm ra phân bố tốc độ của các phân tử [@maxwell1860]. Ông giả thiết rằng ba thành phần vận tốc độc lập với nhau và phân bố chỉ phụ thuộc vào tốc độ. Quy tắc Simpson xuất hiện trong cuốn sách năm 1743 của Thomas Simpson [@simpson1743].
:::

## Đi tiếp về đâu

Chương 4 đi từ thanh đến tấm và quả cầu, cắt các vật thành những hộp nhỏ, vành và vỏ. Chương đó tìm mômen quán tính của một đĩa và của Trái Đất, và giải thích tích phân kép mà @sec:itg-gaussian đã mượn. Chương 7 dùng các phần tử của chương này để tính công dọc theo một đường cong và thông lượng của một trường qua một mặt. Chương 8 nối các tích phân đó với đạo hàm của trường. Chương 12 giải phương trình của sự nguội đi và của sự phân rã bằng cách lấy tích phân hai vế. Chương 14 tìm các hệ số của một chuỗi Fourier dưới dạng tích phân trên một chu kì. Ngoài tập này, M1 dùng công của một lực thay đổi và tốc độ thoát, còn E1 cộng trường của các đường, vòng và đĩa tích điện. Một giáo trình nhiệt học bắt đầu từ phân bố Maxwell. F5 quay lại các quy tắc của @sec:itg-numerical, với các bước tự điều chỉnh theo đường cong. Tập đó cũng trình bày cầu phương Gauss, phương pháp chọn cả các điểm của tổng lẫn các trọng số.

## Tích phân bằng cách lấy mẫu

Các quy tắc của @sec:itg-numerical đặt các điểm của tổng trên một lưới. Cách thứ hai là chọn chúng ngẫu nhiên. Chọn $N$ điểm ngẫu nhiên trong khoảng, và lấy giá trị trung bình của $f$ tại các điểm này nhân với độ rộng: theo @eq:itg-mean, kết quả tiến tới tích phân. Sai số chỉ giảm theo $1/\sqrt{N}$, chậm hơn nhiều so với quy tắc hình thang trên một biến. Nhưng dù có bao nhiêu biến, sai số vẫn giảm theo quy luật đó, trong khi một lưới với 10 điểm dọc theo mỗi biến trong 10 biến cần $10^{10}$ điểm. Vì vậy các nhà vật lí dùng phép lấy mẫu ngẫu nhiên, phương pháp Monte Carlo, cho các tích phân trên nhiều biến, như vị trí của tất cả các nguyên tử của một chất lỏng. Cũng bằng cách đó, từ các điểm ngẫu nhiên trong một hình vuông, ta tìm được diện tích của một hình tròn, và vài nghìn điểm cho giá trị của $\pi$ đến hai chữ số.

## Các sách khác

Boas [@boas2006, Chapter 5] dùng tích phân cho khối lượng, khối tâm và mômen quán tính, và [@boas2006, Chapter 11] trình bày hàm gamma và hàm sai số, với nhiều bài tập. Feynman, Leighton và Sands [@feynman1963, Chapter 40] suy ra phân bố tốc độ của các phân tử. Bài báo năm 1860 của Maxwell [@maxwell1860] ngắn và rõ ràng, và các mệnh đề đầu tiên của nó không cần gì hơn chương này. Các công thức dùng để lập bộ dữ liệu của @ex:itg-air-column có trong Khí quyển chuẩn Hoa Kì [@ussa1976], và các giá trị CODATA của các hằng số có trong Mohr và các cộng sự [@mohr2025].

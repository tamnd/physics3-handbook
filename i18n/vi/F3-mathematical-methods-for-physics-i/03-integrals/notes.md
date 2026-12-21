---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/03-integrals/notes.md
source_hash: "72471f1f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Archimedes tìm ra diện tích của một mảnh parabol, vào khoảng năm 250 trước Công nguyên, bằng cách lấp đầy nó bằng các tam giác có diện tích cộng lại thành một chuỗi, và thể tích của một quả cầu bằng cách cắt nó thành các lát mỏng rồi cân chúng trên một đòn bẩy với một hình trụ và một hình nón. Đó là ý tưởng phần tử của @sec:itg-elements, sớm hơn hai nghìn năm. Newton vào những năm 1660 và Leibniz vào những năm 1670, mỗi người một cách độc lập, tìm ra rằng diện tích dưới một đường cong và hệ số góc của một đường cong triệt tiêu tác dụng của nhau, tức định lí cơ bản của @sec:itg-sums. Leibniz đưa ra kí hiệu: chữ S dài của một tổng, viết lần đầu trong một bản thảo năm 1675, và $\mathrm{d}x$ của một bước nhỏ. Riemann đưa ra định nghĩa bằng giới hạn của các tổng năm 1854, và các công trình sau đó mở rộng nó; Edwards kể lại câu chuyện này [@edwards1979]. Tích phân Gauss xuất hiện trong công trình của de Moivre về các trò chơi may rủi năm 1733 và trong công trình của Laplace, và Gauss dùng phân bố chuẩn cho sai số của các quan sát thiên văn năm 1809 [@stigler1986]. Năm 1860, Maxwell tìm ra phân bố tốc độ của các phân tử [@maxwell1860], từ giả thiết rằng ba thành phần vận tốc là độc lập và rằng phân bố chỉ phụ thuộc vào tốc độ: lập luận của @sec:itg-gaussian. Quy tắc Simpson xuất hiện trong cuốn sách năm 1743 của Thomas Simpson [@simpson1743].
:::

## Đi tiếp về đâu

Mọi chương sau chương này đều dùng tích phân. Chương 4 cắt các vật thành các hộp nhỏ, các vành và các vỏ, và biến phần tử của một thanh thành phần tử của một tấm và của một quả cầu; nó tìm mômen quán tính của một đĩa và của Trái Đất, và nó đưa ra tích phân kép mà @sec:itg-gaussian đã mượn. Chương 7 cộng công của một lực dọc theo một đường cong và thông lượng của một trường qua một mặt, cả hai với các phần tử của chương này. Chương 8 nối các tích phân đó với các đạo hàm của trường. Chương 12 giải phương trình của sự nguội đi và của sự phân rã bằng cách lấy tích phân hai vế, và Chương 14 tìm các hệ số của một chuỗi Fourier dưới dạng các tích phân trên một chu kì. Ngoài tập này, M1 dùng công của một lực thay đổi và tốc độ thoát, E1 cộng các trường của các đường, các vòng và các đĩa tích điện, và một giáo trình vật lí nhiệt bắt đầu từ phân bố Maxwell. F5 quay lại các quy tắc của @sec:itg-numerical, với các bước thích nghi theo đường cong và với cầu phương Gauss, phương pháp chọn cả các điểm của tổng lẫn các trọng số.

## Tích phân bằng cách lấy mẫu

Các quy tắc của @sec:itg-numerical đặt các điểm của tổng trên một lưới. Một cách thứ hai đặt chúng một cách ngẫu nhiên. Chọn $N$ điểm ngẫu nhiên trong khoảng, và lấy giá trị trung bình của $f$ tại các điểm này nhân với độ rộng: theo @eq:itg-mean, kết quả tiến tới tích phân. Sai số chỉ giảm theo $1/\sqrt{N}$, chậm hơn nhiều so với quy tắc hình thang trên một biến. Nhưng nó giảm với cùng tốc độ trong bất kì số biến nào, trong khi một lưới với 10 điểm dọc theo mỗi biến trong 10 biến cần $10^{10}$ điểm. Vì vậy các nhà vật lí dùng phép lấy mẫu ngẫu nhiên, phương pháp Monte Carlo, cho các tích phân trên nhiều biến, như vị trí của tất cả các nguyên tử của một chất lỏng. Cùng phép lấy mẫu đó cho diện tích của một hình tròn từ các điểm ngẫu nhiên trong một hình vuông, và giá trị của $\pi$ đến hai chữ số từ vài nghìn điểm.

## Các sách khác

Boas [@boas2006, Chapter 5] dùng tích phân cho khối lượng, khối tâm và mômen quán tính, và [@boas2006, Chapter 11] đưa ra hàm gamma và hàm sai số, với nhiều bài tập. Feynman, Leighton và Sands [@feynman1963, Chapter 40] suy ra phân bố tốc độ của các phân tử. Bài báo năm 1860 của Maxwell [@maxwell1860] ngắn và rõ ràng, và các mệnh đề đầu tiên của nó không cần gì hơn chương này. Khí quyển chuẩn Hoa Kì [@ussa1976] cho các công thức đứng sau bộ dữ liệu của @ex:itg-air-column, và các giá trị CODATA của các hằng số có trong Mohr và các cộng sự [@mohr2025].

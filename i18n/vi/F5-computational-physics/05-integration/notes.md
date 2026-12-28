---
title: Ghi chú
source: content/F5-computational-physics/05-integration/notes.md
source_hash: "b47cfa62"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Thomas Simpson in quy tắc dùng parabol qua ba điểm vào năm 1743 [@simpson1743]. Nó xuất hiện trong một cuốn sách gồm các tiểu luận về hình dạng Trái Đất và về giải tích. Việc quy tắc này được dùng trong giảng dạy đã gắn tên ông với nó. Quy tắc hình thang còn cổ hơn cả phép tính vi tích phân. Cả hai đều là trường hợp riêng của một họ quy tắc với các bước bằng nhau, được gọi là các quy tắc Newton-Cotes.
:::

::: note {for=history}
Năm 1814, Carl Friedrich Gauss phát hiện rằng một quy tắc với $n$ điểm đặt tự do có thể đúng chính xác với các đa thức bậc $2n - 1$ [@davis1984]. Ông tìm ra các nút qua liên phân số. Về sau, Carl Jacobi gắn chúng với các đa thức Legendre, như ở @sec:qdr-gauss. Năm 1969, Gene Golub và John Welsch chỉ ra rằng các nút và trọng số là các trị riêng và vectơ riêng của một ma trận ba đường chéo nhỏ [@golub1969]. Ngày nay phần lớn các thư viện tính chúng theo cách đó.
:::

::: note {for=history}
Werner Romberg đề xuất bảng của mình năm 1955, trong một bài báo ngắn ở Na Uy [@davis1984]. Đó là phương pháp tiến dần tới giới hạn của Richardson (@sec:drv-richardson), áp dụng cho quy tắc hình thang. Trong những năm 1960, nó trở thành một chương trình tiêu chuẩn để tính tích phân trên các máy tính đời đầu, vì mỗi hàng dùng lại các giá trị của hàng trên.
:::

::: note {for=history}
Dẫn đường quán tính phát triển từ việc điều khiển tên lửa và dẫn đường cho tàu thủy và tàu ngầm trong những năm 1950. Các gia tốc kế và con quay của nó từng chiếm cả một tủ máy. Ngày nay điện thoại mang cùng ba trục ấy trên một con chip vài milimét. Woodman [@woodman2007] suy ra độ trôi do độ lệch nền và do nhiễu, như ở @sec:qdr-twice, và chỉ ra cách các hệ dẫn đường cho người đi bộ đặt lại vận tốc ở mỗi bước chân.
:::

## Đi tiếp về đâu

Chương 6 lấy tích phân các phương trình chuyển động, trong đó hàm dưới dấu tích phân phụ thuộc vào chính ẩn số. Các bậc của chương này trở lại ở đó dưới dạng bậc của các bước tích phân. Chương 10 gặp lại quy tắc hình thang cho hàm tuần hoàn: phép biến đổi Fourier rời rạc chính là quy tắc đó áp dụng cho $f(\theta)e^{-im\theta}$. Chương 12 lấy tích phân trong nhiều chiều bằng các điểm ngẫu nhiên, nơi các quy tắc của chương này cần quá nhiều giá trị. Tích phân Riemann được trình bày dưới góc độ toán học ở math3:N1, còn các quy tắc của chương này cùng sai số của chúng ở math3:C1.

## Các sách khác

Davis và Rabinowitz [@davis1984] là cuốn tổng quan kinh điển về tích phân số, có lịch sử của các quy tắc và chứng minh các sai số của chúng. Press và các đồng tác giả [@press2007] đưa ra các chương trình thực dụng ở Chương 4, với phương pháp Romberg, các quy tắc Gauss và các phép đổi biến cho hàm dưới dấu tích phân kì dị. Newman [@newman2013] trình bày tích phân ở Chương 5, với các chương trình Python ngắn. Trefethen và Weideman [@trefethen2014] giải thích vì sao quy tắc hình thang hội tụ nhanh như vậy với hàm tuần hoàn, kèm nhiều ví dụ. Trefethen [@trefethen2019] so sánh quy tắc Gauss và quy tắc Clenshaw-Curtis ở Chương 19.

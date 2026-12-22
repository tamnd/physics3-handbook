---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/notes.md
source_hash: "692d4f95"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1635 Cavalieri biến việc so sánh các lát cắt thành một quy tắc: hai khối có các lát cắt ở mọi độ cao có diện tích bằng nhau thì có thể tích bằng nhau [@cavalieri1635]. @exr:mul-two-cylinders cũng dùng ý tưởng đó. Newton chứng minh trong cuốn Principia rằng một vỏ cầu đồng chất hút một vật ở bên ngoài nó như thể toàn bộ khối lượng của vỏ nằm ở tâm, và hoàn toàn không hút một vật ở bên trong nó [@newton1687, Book I, Propositions 71 and 70]. Đó là kết quả của @exr:mul-shell-potential. Năm 1765 Euler đặt tên cho mômen quán tính và dựa vào đó xây dựng lí thuyết về sự quay của vật rắn [@euler1765]. Năm 1841 Jacobi nghiên cứu định thức của các đạo hàm riêng [@jacobi1841]. Bên trong Trái Đất được hiểu sau cùng: năm 1981 Dziewonski và Anderson khớp một phân bố duy nhất với các sóng, với sự rung của cả Trái Đất, và với khối lượng cùng mômen quán tính của nó [@dziewonski1981].
:::

## Đi tiếp về đâu

Trong chương này, ta cộng một mật độ trên một miền. Chương 5 hỏi một câu khác: từ chỗ này sang chỗ khác, một đại lượng thay đổi thế nào? Câu trả lời là gradient. Chương 7 lấy tổng trên các đường cong và các mặt, với các phần tử $\mathrm{d}\boldsymbol{\ell}$ và $\mathrm{d}\mathbf{A}$. Chương 8 biến một tích phân thể tích của một nguồn thành một tích phân mặt của một thông lượng, với các phần tử thể tích của chương này. Trong Chương 9, mỗi hệ tọa độ có các đường tọa độ vuông góc với nhau được gắn với ba hệ số tỉ lệ, và tích của chúng là Jacobian của @sec:mul-jacobian. Chương 11 tìm các trục quán tính chính, tức các trục mà vật quay quanh đó không bị lắc. Đó là các vectơ riêng của một ma trận gồm các tích phân của chương này. Ngoài cuốn sách này, M1 dùng mômen quán tính cho mọi vật quay. E1 cộng điện tích trên các thể tích và các mặt với cùng các phần tử đó, trong định luật Gauss.

## Lưới, điểm ngẫu nhiên và nhiều chiều

Một lưới có $n$ điểm dọc theo mỗi trục cần $n^d$ điểm trong $d$ chiều. Trong hai chiều, một lưới $10^6$ điểm cho hệ số của một đĩa chính xác hơn mười lần so với cùng số điểm ngẫu nhiên (@exr:mul-go-disc). Trong nhiều chiều, lưới thua. Sai số của các điểm ngẫu nhiên giảm như $1/\sqrt{N}$ dù số chiều là bao nhiêu, trong khi một lưới có mười điểm trên mỗi trục cần $10^{30}$ điểm cho 30 chiều. Một chất khí gồm mười nguyên tử có 30 tọa độ vị trí, và các giá trị trung bình của nó là các tích phân trên tất cả các tọa độ đó. Đó là lí do vật lí thống kê, đường đi của các hạt qua một máy dò và việc định giá quyền chọn được tính bằng các điểm ngẫu nhiên, theo phương pháp gọi là Monte Carlo. Trong hai và ba chiều, lưới, vành và vỏ cầu của chương này cho kết quả nhanh hơn.

## Các sách khác

Feynman, Leighton và Sands [@feynman1963, Chapter 19] tính khối tâm và mômen quán tính của các vật đơn giản, với định lí trục song song của @exr:mul-parallel-axis. Kleppner và Kolenkow [@kleppner2014] xét vật lăn, lực ma sát mà nó cần và sự quay quanh một trục cố định ở trình độ của một giáo trình năm đầu. Yoder [@yoder1995] cho khối lượng, hình dạng, các mômen quán tính và sự quay của Trái Đất và các hành tinh trong các bảng, với các hệ số $C/(Ma^2)$ mà @sec:mul-earth so sánh với PREM. Báo cáo của Hệ Trắc địa Thế giới [@nima2000] định nghĩa ellipsoid của @exr:mul-ellipsoid.

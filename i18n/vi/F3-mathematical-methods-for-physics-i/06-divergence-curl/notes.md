---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/notes.md
source_hash: "f665fdda"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Ý tưởng về rôta bắt nguồn từ sự quay của chất lưu. Năm 1858 Hermann Helmholtz tách chuyển động của một phần tử nhỏ của chất lưu thành một phép dời, một phép kéo giãn và một phép quay. Ông thấy rằng phần tử quay với tốc độ góc bằng một nửa đại lượng mà ngày nay ta gọi là rôta của vận tốc. Ông cũng chỉ ra rằng trong một chất lưu không có ma sát, các đường của sự quay này chuyển động cùng với chất lưu [@helmholtz1858]. Tên curl (rôta) là do James Clerk Maxwell đặt. Trong một bài nói tại Hội Toán học London ngày 9 tháng 3 năm 1871, ông đặt tên cho ba phép toán trên một trường vectơ: slope (độ dốc), tức là gradient, convergence (độ hội tụ), tức là âm của divergence ngày nay, và curl. Ông phát biểu rằng một độ dốc không có curl và một curl không có độ hội tụ, chính là hai kết quả bằng không của @sec:dvc-identities [@maxwell1871]. Maxwell viết bằng ngôn ngữ của quaternion. Trong những năm 1880, Josiah Willard Gibbs và Oliver Heaviside rút gọn nó thành giải tích vectơ của cuốn sách này, với dấu chấm và dấu nhân trong $\nabla \cdot \mathbf{v}$ và $\nabla \times \mathbf{v}$. Crowe kể lại câu chuyện này [@crowe1967].
:::

## Đi tiếp về đâu

Chương 7 cộng một trường dọc theo một đường đi bất kì và qua một mặt bất kì, dù lớn hay nhỏ: lưu số quanh một vòng kín lớn và thông lượng qua một mặt lớn. Chương 8 nối chúng với chương này. Theo định lí Gauss, thông lượng ra khỏi một mặt kín là tổng của divergence trên thể tích bên trong. Theo định lí Stokes, lưu số quanh một vòng kín là thông lượng của rôta qua một mặt có biên là vòng kín đó. Ta có được cả hai bằng cách xếp cạnh nhau các hộp nhỏ và các vòng kín nhỏ của @sec:dvc-sources và @sec:dvc-turning. Cũng trong chương đó, bạn dùng điện thoại đo thông lượng của từ trường một nam châm qua một hộp kín. Chương 9 viết divergence, rôta và toán tử Laplace trong tọa độ cực, tọa độ trụ và tọa độ cầu, ở đó trường của một hành tinh, của một dây dẫn và của một lưỡng cực đều viết gọn được trong một dòng. Ngoài tập này, E1 viết các định luật của điện trường và từ trường thành các phát biểu về divergence và rôta của chúng. Một giáo trình về chất lưu, hay về đại dương và khí quyển, theo dõi độ xoáy $\zeta$ khi dòng chảy mang nó đi, kéo giãn và làm nghiêng nó.

## Độ xoáy trên một Trái Đất đang quay

@ex:dvc-eddy so sánh rôta của một xoáy với $f = 2\Omega\sin\varphi$. Nhìn từ không gian, nước trong xoáy vừa quay cùng Trái Đất vừa quay quanh tâm xoáy, nên thành phần thẳng đứng của rôta là $\zeta + f$, độ xoáy tuyệt đối. Với một cột nước không có ma sát, tỉ số giữa độ xoáy tuyệt đối và chiều cao của cột không đổi. Giả sử một cột nước giữ nguyên chiều cao và đi về phía bắc, nơi $f$ lớn hơn. Khi đó độ xoáy tương đối của nó phải giảm, và nó quay thêm theo chiều kim đồng hồ. Quy tắc này, sự bảo toàn độ xoáy thế, dẫn đường cho các xoáy và các dòng hải lưu lớn, và một giáo trình về đại dương sẽ rút ra nó.

## Các sách khác

Boas [@boas2006, Chapter 6] định nghĩa divergence và rôta từ các thành phần và giải nhiều bài toán, với các đồng nhất thức trong một bảng. Schey [@schey2005] dùng điện trường. Ông xây dựng hai đạo hàm từ thông lượng của nó qua một mặt nhỏ và lưu số của nó quanh một vòng kín nhỏ, như chương này làm với một dòng chảy. Feynman, Leighton và Sands [@feynman1964, Chapters 2 and 3] giải thích divergence và rôta bằng các trường của vật lí, và trở lại với rôta của một chất lưu trong các chương về dòng chảy ở cuối tập. Purcell và Morin [@purcell2013, Chapter 2] và Griffiths [@griffiths2017, Chapter 1] trình bày các toán tử như chúng được dùng trong điện và từ học, với trường của một dây dẫn và của một lưỡng cực. Bonjean và Lagerloef mô tả mô hình đã tính ra các dòng hải lưu của @sec:dvc-grids [@bonjean2002].

---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/notes.md
source_hash: "ef756b65"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Ý tưởng về rôta đến từ sự quay của chất lưu. Năm 1858 Hermann Helmholtz tách chuyển động của một phần tử chất lưu nhỏ thành một phép dời, một phép kéo giãn và một phép quay, thấy rằng phần tử quay với một nửa cái mà ngày nay ta gọi là rôta của vận tốc, và chỉ ra rằng trong một chất lưu không có ma sát các đường của sự quay này chuyển động cùng với chất lưu [@helmholtz1858]. Tên curl (rôta) đến từ James Clerk Maxwell. Trong một bài nói tại Hội Toán học London ngày 9 tháng 3 năm 1871, ông đặt tên cho ba phép toán trên một trường vectơ: slope (độ dốc), tức là gradient, convergence (độ hội tụ), tức là âm của divergence ngày nay, và curl. Ông phát biểu rằng một độ dốc không có curl và một curl không có độ hội tụ, hai số không của @sec:dvc-identities [@maxwell1871]. Maxwell viết bằng ngôn ngữ của quaternion. Josiah Willard Gibbs và Oliver Heaviside rút gọn nó trong những năm 1880 thành giải tích vectơ của cuốn sách này, với dấu chấm và dấu nhân được viết trong $\nabla \cdot \mathbf{v}$ và $\nabla \times \mathbf{v}$; Crowe kể lại câu chuyện này [@crowe1967].
:::

## Đi tiếp về đâu

Chương 7 cộng một trường dọc theo một đường đi có kích thước bất kì và qua một mặt có kích thước bất kì: lưu số quanh một vòng kín lớn và thông lượng qua một mặt lớn. Chương 8 nối chúng với chương này. Thông lượng ra khỏi một mặt kín là tổng của divergence trên thể tích bên trong, theo định lí Gauss, và lưu số quanh một vòng kín là thông lượng của rôta qua một mặt mà nó bao quanh, theo định lí Stokes; cả hai đều đến từ việc xếp chồng các hộp nhỏ và các vòng kín nhỏ của @sec:dvc-sources và @sec:dvc-turning. Cũng chương đó đo thông lượng của trường của một nam châm qua một hộp kín bằng chiếc điện thoại. Chương 9 viết divergence, rôta và toán tử Laplace trong tọa độ cực, tọa độ trụ và tọa độ cầu, nơi các trường của một hành tinh, một dây dẫn và một lưỡng cực mỗi trường chỉ chiếm một dòng. Ngoài tập này, E1 viết các định luật của điện trường và từ trường dưới dạng các phát biểu về divergence và rôta của chúng, và một giáo trình về chất lưu hay về đại dương và khí quyển theo dõi độ xoáy $\zeta$ khi nó bị dòng chảy mang đi, kéo giãn và làm nghiêng.

## Độ xoáy trên một Trái Đất đang quay

@ex:dvc-eddy so sánh rôta của một xoáy với $f = 2\Omega\sin\varphi$. Nhìn từ không gian, nước của xoáy quay cùng với Trái Đất cũng như quanh xoáy, nên thành phần thẳng đứng của rôta của nó là $\zeta + f$, độ xoáy tuyệt đối. Một cột nước giữ nguyên khối lượng và chiều cao, không có ma sát, giữ một tỉ số cố định giữa độ xoáy tuyệt đối và chiều cao của nó. Một cột nước đi về phía bắc, nơi $f$ lớn hơn, phải mất độ xoáy tương đối và quay theo chiều kim đồng hồ nhiều hơn. Quy tắc này, sự bảo toàn độ xoáy thế, lái các xoáy và các dòng hải lưu lớn, và một giáo trình về đại dương sẽ rút ra nó.

## Các sách khác

Boas [@boas2006, Chapter 6] định nghĩa divergence và rôta từ các thành phần và giải nhiều bài toán, với các đồng nhất thức trong một bảng. Schey [@schey2005] xây dựng hai đạo hàm từ thông lượng qua một mặt nhỏ và lưu số quanh một vòng kín nhỏ của điện trường, như chương này làm với một dòng chảy. Feynman, Leighton và Sands [@feynman1964, Chapters 2 and 3] trình bày divergence và rôta của các trường bằng con mắt của nhà vật lí, và trở lại với rôta của một chất lưu trong các chương về dòng chảy ở cuối tập. Purcell và Morin [@purcell2013, Chapter 2] và Griffiths [@griffiths2017, Chapter 1] trình bày các toán tử như chúng được dùng trong điện và từ học, với trường của một dây dẫn và của một lưỡng cực. Mô hình đứng sau các dòng hải lưu của @sec:dvc-grids được Bonjean và Lagerloef mô tả [@bonjean2002].

---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/notes.md
source_hash: "8416b637"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Bài toán trị riêng ra đời từ cơ học và thiên văn học. Vào những năm 1750, Leonhard Euler tìm ra các trục quán tính chính của một vật rắn. Joseph-Louis Lagrange viết các dao động nhỏ của một hệ vật thành một hệ phương trình tuyến tính. Lagrange và Pierre-Simon Laplace dùng chính các phương trình đó cho những thay đổi chậm của quỹ đạo các hành tinh. Ở đó, các nghiệm của một phương trình đặc trưng phải là số thực, nếu không các quỹ đạo sẽ không ổn định. Năm 1829, khi tìm các trục của một mặt bậc hai, Augustin-Louis Cauchy chứng minh rằng các nghiệm là thực với mọi ma trận đối xứng. Ông thấy rằng chính định lí đó giải quyết các câu hỏi của cơ học và thiên văn học [@hawkins1975]. Năm 1846, Carl Gustav Jacobi cần tính bằng số những thay đổi chậm của quỹ đạo, và ông đưa ra phương pháp quay ma trận từng bước cho đến khi thành ma trận đường chéo [@jacobi1846]. Cuốn *Theory of Sound* năm 1877 của Lord Rayleigh nghiên cứu các mode của dây, thanh và tấm, cùng với thương số mang tên ông [@rayleigh1877]. Từ tiếng Đức "eigen" đi vào toán học qua công trình của David Hilbert về phương trình tích phân năm 1904. Gerhard Herzberg tập hợp các dao động của phân tử vào năm 1945 [@herzberg1945], và các số sóng của CO$_2$ trong @sec:eig-molecules là của ông.
:::

## Vì sao các trị riêng là thực

@sec:eig-symmetric đã chứng minh rằng các trị riêng của một ma trận đối xứng 2 × 2 là thực. Với kích thước bất kì, giả sử $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, trong đó $\lambda$ và $\mathbf{v}$ có thể là phức, và gọi $\bar{\mathbf{v}}$ là cột các số phức liên hợp. Khi đó $\bar{\mathbf{v}}^\mathsf{T}\mathsf{A}\mathbf{v} = \lambda\,\bar{\mathbf{v}}^\mathsf{T}\mathbf{v}$. Số $\bar{\mathbf{v}}^\mathsf{T}\mathbf{v} = |v_1|^2 + \dots + |v_n|^2$ là thực và dương. Số $\bar{\mathbf{v}}^\mathsf{T}\mathsf{A}\mathbf{v}$ cũng là thực, vì nó bằng liên hợp của chính nó khi $\mathsf{A}$ là thực và đối xứng. Vậy $\lambda$ là tỉ số của hai số thực. Chứng minh đầy đủ, cùng với định lí phổ, có trong math3:A1, Chương 12.

## Đi tiếp về đâu

Chương 13 giải phương trình của một dao động tử có tắt dần và có lực cưỡng bức. Mỗi mode của chương này là một dao động tử như vậy, nên khi chân tháp bị rung, tòa tháp lắc mạnh nhất ở gần các tần số mode. Ở Chương 14, mọi tín hiệu tuần hoàn được viết thành một tổng các hàm sin, cũng như mọi chuyển động ở đây là một tổng các mode. @lab:eig-tower đo các mode của tòa tháp trong @sec:eig-tower trên video. Ngoài tập này, các mức năng lượng của một hệ lượng tử là các trị riêng của một ma trận, và các trạng thái là các vectơ riêng của nó. Các kĩ sư tìm các mode của một tòa nhà, một cây cầu hay một thân xe ô tô bằng cùng phương pháp đó, với hàng nghìn tầng và lò xo.

## Máy tính tìm trị riêng như thế nào

Chương trình máy tính không lập đa thức đặc trưng của một ma trận lớn. Khi các hệ số bị làm tròn, các nghiệm của một đa thức có thể thay đổi rất nhiều. Phương pháp Jacobi dùng nhiều phép quay phẳng nối tiếp nhau, và mỗi phép làm cho một phần tử ngoài đường chéo bằng không. Chương trình `sims/M2/chain` và gói `examples/F3/towermodes` dùng phương pháp này, và nó hợp với các ma trận nhỏ. Các ma trận đối xứng lớn trước hết được đưa về dạng ba đường chéo, rồi thuật toán QR của những năm 1960 đưa nó về một ma trận đường chéo. Với những ma trận thưa khổng lồ của một tòa nhà hay một phân tử, chương trình chỉ tìm vài mode thấp nhất, bằng những phương pháp chỉ cần các tích $\mathsf{K}\mathbf{x}$.

## Các sách khác

Strang [@strang2016, Chapter 6] dạy trị riêng với nhiều hình vẽ và với các phương trình vi phân mà chúng giúp giải. Boas [@boas2006, Chapter 3] và Riley, Hobson và Bence [@riley2006, Chapter 8] trình bày trị riêng, phép chéo hóa và mode chuẩn cho các ngành khoa học vật lí, với nhiều bài tập. French [@french1971waves] trình bày các dao động tử liên kết và mode chuẩn với những ví dụ có số đo. Trefethen và Bau [@trefethen1997] giải thích máy tính tìm trị riêng như thế nào. Các dao động của CO$_2$ lấy từ Computational Chemistry Comparison and Benchmark Database của NIST [@cccbdb2022].

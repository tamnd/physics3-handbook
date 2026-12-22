---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/notes.md
source_hash: "ac40cb2c"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Bài toán trị riêng ra đời từ cơ học và thiên văn học. Vào những năm 1750, Leonhard Euler tìm ra các trục quán tính chính của một vật rắn, và Joseph-Louis Lagrange viết các dao động nhỏ của một hệ vật thành một hệ phương trình tuyến tính. Pierre-Simon Laplace và Lagrange dùng chính các phương trình đó cho những thay đổi chậm của quỹ đạo các hành tinh, và họ cần các nghiệm của một phương trình đặc trưng là thực, nếu không các quỹ đạo sẽ không ổn định. Năm 1829, Augustin-Louis Cauchy chứng minh rằng các nghiệm là thực với mọi ma trận đối xứng, khi tìm các trục của một mặt bậc hai, và ông thấy rằng cùng định lí đó giải quyết các câu hỏi của cơ học và thiên văn học [@hawkins1975]. Năm 1846, Carl Gustav Jacobi đưa ra phương pháp quay ma trận từng bước cho đến khi nó thành ma trận đường chéo, để giải bằng số các phương trình về những thay đổi chậm của quỹ đạo [@jacobi1846]. Cuốn *Theory of Sound* năm 1877 của Lord Rayleigh nghiên cứu các mode của dây, thanh và tấm, cùng với thương số mang tên ông [@rayleigh1877]. Từ tiếng Đức "eigen" đi vào toán học cùng công trình của David Hilbert về phương trình tích phân năm 1904. Gerhard Herzberg tập hợp các dao động của phân tử vào năm 1945 [@herzberg1945], và các số sóng của CO$_2$ trong @sec:eig-molecules là của ông.
:::

## Vì sao các trị riêng là thực

@sec:eig-symmetric đã chứng minh rằng các trị riêng của một ma trận đối xứng 2 nhân 2 là thực. Với kích thước bất kì, giả sử $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, trong đó $\lambda$ và $\mathbf{v}$ có thể là phức, và gọi $\bar{\mathbf{v}}$ là cột các số phức liên hợp. Khi đó $\bar{\mathbf{v}}^\mathsf{T}\mathsf{A}\mathbf{v} = \lambda\,\bar{\mathbf{v}}^\mathsf{T}\mathbf{v}$. Số $\bar{\mathbf{v}}^\mathsf{T}\mathbf{v} = |v_1|^2 + \dots + |v_n|^2$ là thực và dương. Số $\bar{\mathbf{v}}^\mathsf{T}\mathsf{A}\mathbf{v}$ cũng là thực, vì nó bằng liên hợp của chính nó khi $\mathsf{A}$ là thực và đối xứng. Vậy $\lambda$ là tỉ số của hai số thực. Chứng minh đầy đủ, cùng với định lí phổ, có trong math3:A1, Chương 12.

## Đi tiếp về đâu

Chương 13 giải phương trình của một dao động tử có tắt dần và có lực cưỡng bức. Mỗi mode của chương này là một dao động tử như vậy, nên một tòa tháp bị rung ở chân đáp ứng mạnh nhất gần các tần số mode của nó. Ở Chương 14, một tổng các hàm sin dựng nên mọi tín hiệu tuần hoàn, như một tổng các mode dựng nên mọi chuyển động ở đây. Bài thực hành ở các trang tiếp theo đo các mode của tòa tháp trong @sec:eig-tower. Ngoài tập này, các mức năng lượng của một hệ lượng tử là các trị riêng của một ma trận, và các trạng thái là các vectơ riêng của nó. Các kĩ sư tìm các mode của một tòa nhà, một cây cầu hay một thân xe ô tô bằng cùng phương pháp đó, với hàng nghìn tầng và lò xo.

## Máy tính tìm trị riêng như thế nào

Một chương trình không bao giờ lập đa thức đặc trưng của một ma trận lớn, vì các nghiệm của một đa thức thay đổi rất nhiều khi các hệ số của nó bị làm tròn. Phương pháp Jacobi quay ma trận bằng những phép quay phẳng nối tiếp nhau, mỗi phép đưa một phần tử ngoài đường chéo về không. Chương trình `sims/M2/chain` và gói `examples/F3/towermodes` dùng phương pháp này, và nó hợp với các ma trận nhỏ. Các ma trận đối xứng lớn trước hết được biến thành một ma trận ba đường chéo, rồi thuật toán QR của những năm 1960 đưa nó về một ma trận đường chéo. Với những ma trận thưa khổng lồ của một tòa nhà hay một phân tử, chương trình chỉ tìm vài mode thấp nhất, bằng những phương pháp chỉ cần các tích $\mathsf{K}\mathbf{x}$.

## Các sách khác

Strang [@strang2016, Chapter 6] dạy trị riêng với nhiều hình vẽ và với các phương trình vi phân mà chúng giúp giải. Boas [@boas2006, Chapter 3] và Riley, Hobson và Bence [@riley2006, Chapter 8] trình bày trị riêng, phép chéo hóa và mode chuẩn cho các ngành khoa học vật lí, với nhiều bài tập. French [@french1971waves] trình bày các dao động tử liên kết và mode chuẩn với những ví dụ có số đo. Trefethen và Bau [@trefethen1997] giải thích máy tính tìm trị riêng như thế nào. Các dao động của CO$_2$ lấy từ Computational Chemistry Comparison and Benchmark Database của NIST [@cccbdb2022].

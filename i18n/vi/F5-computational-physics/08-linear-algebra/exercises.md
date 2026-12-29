---
title: Bài tập
source: content/F5-computational-physics/08-linear-algebra/exercises.md
source_hash: "0ea0890f"
translator: agent
reviewed_by: ""
---

## Phép khử

::: exercise exr:lin-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Nếu phép khử 800 phương trình mất 0,32 s thì 1600 phương trình mất bao lâu? Máy chủ của @fig:lin-time đo được bao nhiêu, và vì sao thời gian đo được lại dài hơn? (b) Một lần giải 12 phương trình có phần dư ở mức sai số làm tròn. Đáp số có bao nhiêu chữ số đúng? Hãy trả lời cho ma trận Hilbert cỡ 12 và cho ma trận rút gọn của lưới điện 14 nút. (c) Hai đường thẳng cắt nhau dưới một góc nhỏ. Dịch một đường đi 0,001 có thể làm giao điểm dịch đi gấp 1000 lần như thế không?
:::

::: exercise exr:lin-pivot-float {level=2 kind=computation}
Giải @eq:lin-tiny-pivot với $\epsilon$ thay cho 0,0001, bằng float64 và không đổi hàng. (a) Làm theo các bước của @sec:lin-elimination. Chứng tỏ rằng $y$ tính được có sai số cỡ $\epsilon_\mathrm{m}$. (b) Khi đó hàng 1 cho $x = (1 - y)/\epsilon$. Giải thích vì sao sai số của $x$ vào cỡ $\epsilon_\mathrm{m}/\epsilon$. (c) Dự đoán sai số của $x$ với $\epsilon = 10^{-4}$, $10^{-8}$ và $10^{-12}$. Với $\epsilon$ nào thì $x$ không còn chữ số nào đúng? (d) Sửa `Example_smallPivot` để kiểm tra các dự đoán của bạn.
:::

::: exercise exr:lin-count {level=1 kind=derivation}
(a) Bước $k$ của phép khử làm sạch cột $k$ ở dưới phần tử trụ. Chứng tỏ rằng bước ấy cần $N - k$ phép chia để có các hệ số nhân. Chứng tỏ rằng sau đó nó cần $(N - k)^2$ phép nhân và cũng chừng ấy phép trừ ở phần còn lại của ma trận. (b) Lấy tổng theo $k$ và kiểm tra @eq:lin-cost. Dùng $\sum_{m=1}^{M} m^2 = M(M + 1)(2M + 1)/6$. (c) Chứng tỏ rằng phép thế ngược cần khoảng $N^2$ phép tính. (d) Với $N$ nào thì phép khử tốn gấp 100 lần phép thế ngược?
:::

::: exercise exr:lin-growth {level=3 kind=derivation}
Ví dụ của Wilkinson có số 1 trên đường chéo, $-1$ ở mọi chỗ bên dưới đường chéo, số 1 ở cột cuối, và 0 ở những chỗ còn lại. (a) Viết ma trận ấy với $N = 4$. (b) Khử có chọn phần tử trội theo cột. Chứng tỏ rằng không hàng nào đổi chỗ, và cột cuối trở thành $(1, 2, 4, 8)$. (c) Chứng tỏ rằng với cỡ $N$, phần tử cuối bằng $2^{N-1}$, mức tăng trưởng lớn nhất mà @sec:lin-elimination cho phép. (d) Với $N$ nào thì mức tăng trưởng này ăn hết 16 chữ số của một số float64?
:::

::: exercise exr:lin-time-own {level=2 kind=computation}
Chạy `TestTime` trên máy tính của bạn bằng lệnh `LINSOLVE_TIME=1 go test -run TestTime`. (a) Khớp một đường thẳng cho $\log t$ theo $\log N$, một lần với mọi $N$ và một lần chỉ với $N \ge 400$. So sánh hai hệ số góc với số 3 của @eq:lin-cost. (b) Tìm tốc độ, tính bằng số phép tính mỗi giây, với từng $N$. Tốc độ giảm ở $N$ nào, và ở đó ma trận chiếm bao nhiêu byte? So sánh con số ấy với dung lượng các bộ nhớ đệm của bộ xử lí trong máy bạn. (c) Từ đường khớp của bạn, hãy dự đoán thời gian với $N = 6400$.
:::

::: exercise exr:lin-arrow {level=2 kind=derivation}
Một *ma trận mũi tên* cỡ $N$ có các phần tử khác 0 trên đường chéo, ở hàng đầu và ở cột đầu, còn các chỗ khác đều bằng 0. Giả sử đường chéo đủ lớn để không hàng nào phải đổi chỗ. (a) Khử cột 1. Những phần tử nào trở thành khác 0? (b) Đếm số phần tử khác 0 của $\mathsf{U}$ với thứ tự này. (c) Bây giờ đánh số các ẩn theo thứ tự ngược lại, để hàng và cột đầy đủ nằm ở cuối. Chứng tỏ rằng không chỗ nào bị lấp. (d) Bạn sẽ chọn thứ tự nào cho lưới điện 14 nút, và vì sao @fig:lin-elim chọn các nút có ít đường dây trước?
:::

## Phân tích LU và nhiều vế phải

::: exercise exr:lin-lu-hand {level=1 kind=computation}
Cho ma trận có các hàng $(2, 1, 1)$, $(4, 3, 3)$ và $(8, 7, 9)$. (a) Tìm $\mathsf{L}$ và $\mathsf{U}$ bằng phép khử không đổi hàng. Kiểm tra rằng $\mathsf{L}\mathsf{U} = \mathsf{A}$. (b) Giải $\mathsf{A}\mathbf{x} = (4, 10, 24)$ bằng một lần thế xuôi và một lần thế ngược. (c) Giải lại với vế phải $(1, 0, 0)$ bằng cùng các thừa số. Bạn vừa tìm được cột nào của $\mathsf{A}^{-1}$? (d) Phép chọn phần tử trội theo cột sẽ chọn một phần tử trụ đầu tiên khác. Đó là phần tử nào?
:::

::: exercise exr:lin-triangle {level=2 kind=derivation}
Ba nút tạo thành một tam giác. Mỗi đường dây 1-2, 1-3 và 2-3 có điện kháng $x$. (a) Viết ma trận $\mathsf{B}$ cỡ $3 \times 3$ của @eq:lin-balance. Chứng tỏ rằng $(1, 1, 1)$ là nghiệm của $\mathsf{B}\boldsymbol{\theta} = \mathbf{0}$, nên $\mathsf{B}$ suy biến. (b) Cố định $\theta_1 = 0$ và viết ma trận rút gọn cỡ $2 \times 2$. (c) Thêm một phụ tải 1 đơn vị tương đối ở nút 2. Giải tìm các góc pha và tìm dòng công suất trên mỗi đường dây. (d) Phần nào đi thẳng theo đường dây 1-2? Giải thích điều đó bằng hai lối đi và các điện kháng $x$ và $2x$ của chúng.
:::

::: exercise exr:lin-det {level=3 kind=derivation}
(a) Từ @eq:lin-plu, chứng tỏ rằng $\det\mathsf{A} = \pm u_{11}u_{22}\cdots u_{NN}$. Điều gì quyết định dấu? (b) Tìm định thức của ma trận rút gọn trong @exr:lin-triangle với $x = 1$. (c) Một *cây khung* của mạng là một tập các đường dây nối mọi nút của mạng mà không tạo thành vòng kín nào. Đếm số cây khung của tam giác. Năm 1847, Kirchhoff phát hiện rằng với các đường dây có $x = 1$, hai con số này luôn bằng nhau [@kirchhoff1847]. (d) Vì sao bạn không bao giờ nên tính định thức để kiểm tra xem một ma trận cỡ 1000 có gần suy biến hay không? Gợi ý: nhân ma trận với 0,1.
:::

::: exercise exr:lin-ladder-error {level=2 kind=computation}
Trong mạch thang của @eq:lin-ladder, gọi $e_N$ là sai số $R_\mathrm{in}/R - (1 + \sqrt 5)/2$ khi có $N$ bậc. (a) Dùng các giá trị mà `Example_ladder` in ra để tìm $e_1$ đến $e_5$, và các tỉ số $e_{N+1}/e_N$. (b) So sánh tỉ số ấy với $\varphi^{-4}$, trong đó $\varphi = (1 + \sqrt 5)/2$. (c) Mỗi bậc thêm vào bao nhiêu chữ số đúng? Cần bao nhiêu bậc để $R_\mathrm{in}$ bằng tỉ lệ vàng trong phạm vi sai số làm tròn của float64? (d) Kiểm tra câu trả lời bằng chương trình.
:::

::: exercise exr:lin-inverse {level=2 kind=derivation}
(a) Đã biết các thừa số của $\mathsf{A}$. Chứng tỏ rằng tìm $\mathsf{A}^{-1}$ từng cột một cần $N$ lần giải, mỗi lần $2N^2$ phép tính. Tổng số ấy so với chi phí của các thừa số thì thế nào? (b) Một chương trình phải giải với 5 vế phải. So sánh chi phí của các thừa số cộng 5 lần giải với chi phí của ma trận nghịch đảo cộng 5 phép nhân $\mathsf{A}^{-1}\mathbf{b}$. (c) Nêu thêm một lí do nữa để chọn các thừa số.
:::

## Còn lại bao nhiêu chữ số đúng

::: exercise exr:lin-cond-family {level=1 kind=derivation}
Cho $\mathsf{A}$ có các hàng $(1, 1)$ và $(1, 1 + d)$, với $d > 0$. (a) Tìm $\mathsf{A}^{-1}$. (b) Chứng tỏ rằng $\kappa_\infty = (2 + d)^2/d$, và kiểm tra giá trị 404,01 khi $d = 0{,}01$. (c) Với $d$ nào thì $\kappa_\infty$ bằng $1/\epsilon_\mathrm{m}$? (d) Khi đó hai đường thẳng trông như thế nào?
:::

::: exercise exr:lin-hilbert-two {level=1 kind=computation}
(a) Viết ma trận Hilbert cỡ 2 và tìm ma trận nghịch đảo của nó bằng tay. (b) Tìm $\kappa_\infty$, và so sánh $\log_{10}\kappa_\infty$ với hàng đầu tiên mà `Example_hilbert` in ra. (c) Ma trận nghịch đảo của mọi ma trận Hilbert đều có các phần tử là số nguyên. Vì sao một lần giải bằng float64 không thể cho đúng các số ấy khi $N = 12$?
:::

::: exercise exr:lin-scaling {level=2 kind=derivation}
Cho $\mathsf{A}$ có các hàng $(10^6, 10^6)$ và $(1, 2)$. (a) Tìm $\kappa_\infty$. (b) Chia phương trình thứ nhất cho $10^6$, rồi tìm lại $\kappa_\infty$. (c) Hai hệ có cùng nghiệm. Vì sao số điều kiện của chúng chênh nhau khoảng $2 \times 10^5$ lần? (d) Đơn vị đo cũng có thể gây ra điều tương tự: một mạng viết theo vôn và micrôampe vẫn là cùng mạch điện viết theo vôn và ampe. Bạn nên làm gì trước khi gán ý nghĩa cho một giá trị $\kappa$ lớn?
:::

::: exercise exr:lin-grid-kappa {level=2 kind=computation}
(a) Sửa `Example_gridRounding` để nó dịch ngẫu nhiên mỗi phụ tải và mỗi công suất phát đi tới 0,05 MW. Đó là nửa đơn vị ở chữ số thập phân cuối của tệp dữ liệu. Tìm độ thay đổi lớn nhất của một dòng công suất. (b) So sánh nó với cận trên của @eq:lin-cond, với $\kappa_\infty = 180$. (c) Bây giờ dịch mỗi điện kháng đi 1 phần trăm. Độ thay đổi lớn nhất của một dòng công suất có còn nhỏ so với 9 MW mà mô hình DC bị lệch không?
:::

---
title: Tóm tắt
source: content/F5-computational-physics/08-linear-algebra/summary.md
source_hash: "15e9d555"
translator: agent
reviewed_by: ""
---

- Bài toán mẫu IEEE 14 nút là một phần lưới điện miền Trung Tây nước Mỹ vào tháng 2 năm 1962, được giữ lại làm bài toán thử. Nó có 14 nút và 20 nhánh, gồm 17 đường dây và 3 máy biến áp. Hai máy phát tạo ra 272,4 MW, các phụ tải tiêu thụ 259,0 MW, và 13,4 MW bị tổn hao trên các đường dây.
- Mô hình DC @eq:lin-dc-flow tính dòng công suất trên một đường dây từ hiệu các góc pha ở hai đầu của nó. Mô hình bỏ qua tổn hao, độ lớn của điện áp và công suất phản kháng. Điều kiện cân bằng ở mỗi nút @eq:lin-balance cho một hệ tuyến tính $\mathsf{B}\boldsymbol{\theta} = \mathbf{P}$.
- Khi có cả 14 nút, $\mathsf{B}$ suy biến: mỗi hàng có tổng bằng 0, vì chỉ hiệu các góc pha mới làm công suất truyền đi. Cố định $\theta_1 = 0$ để lại 13 phương trình có đúng một nghiệm, giống như việc chọn điểm nối đất trong một mạch điện.
- So với lời giải AC trong tệp dữ liệu, 15 trong 20 dòng công suất DC khớp trong phạm vi 1 MW và tất cả khớp trong phạm vi 9 MW. Căn quân phương của các độ chênh là 2,4 MW. Độ chênh lớn nhất, 9,0 MW trên đường dây 1-2, đến từ tổn hao mà mô hình bỏ qua.
- Phần tử trụ bằng 0 làm phép khử dừng lại, ngay cả khi hệ có đúng một nghiệm. Phần tử trụ rất nhỏ còn tệ hơn. Với ba chữ số, @eq:lin-tiny-pivot cho $x = 0$ thay vì 1 nếu không đổi hàng, và cho cả hai ẩn đúng nếu có đổi hàng.
- Phép chọn phần tử trội theo cột đưa phần tử lớn nhất của cột vào vị trí phần tử trụ, nên mọi hệ số nhân đều có $\lvert l_{ik} \rvert \le 1$. Khi đó các phần tử chỉ có thể tăng nhiều nhất $2^{N-1}$ lần, và trong thực tế chúng tăng rất ít. Một ma trận chéo trội, như $\mathsf{B}$ của lưới điện, không cần đổi hàng.
- Phép khử tốn $2N^3/3$ phép tính @eq:lin-cost, còn phép thế ngược tốn $N^2$. Trên một lõi của máy chủ, đường khớp với $N \ge 400$ có hệ số góc 3,1. Các cỡ nhỏ bị loại ra, vì chi phí cố định và bộ nhớ đệm làm sai lệch chúng. Tốc độ giảm từ 1,4 xuống 0,9 tỉ phép tính mỗi giây khi ma trận vượt quá dung lượng bộ nhớ đệm.
- Một ma trận cỡ 1600 mất 2,9 s, so với 2,5 s dự đoán từ $N = 800$. Giải theo kiểu dày đặc bài toán mẫu châu Âu có 13 659 nút sẽ mất khoảng 1900 s.
- $\mathsf{B}$ của lưới điện có 49 phần tử khác 0 trong tổng số 169. Phép khử theo thứ tự số hiệu nút lấp 44 chỗ 0. Một thứ tự lấy trước các nút có ít nút kề nhất chỉ lấp 8 chỗ.
- Phép khử giữ các hệ số nhân trong $\mathsf{L}$ và để lại $\mathsf{U}$, nên $\mathsf{P}\mathsf{A} = \mathsf{L}\mathsf{U}$ @eq:lin-plu. Các thừa số tốn $2N^3/3$ một lần, sau đó mỗi vế phải tốn $2N^2$, qua một lần thế xuôi và một lần thế ngược. Ma trận nghịch đảo tốn gấp ba lần các thừa số và kém chính xác hơn.
- Phân tích $\mathsf{B}$ của lưới điện một lần rồi giải 13 lần cho biết phần chia của một megaoát tăng thêm ở mỗi nút mà các đường dây 1-2 và 1-5 phải tải. Ở nút 2, đường dây 1-2 tải 84 phần trăm. Ngay cả ở nút 5, nằm ở cuối đường dây 1-5, nó vẫn tải 61 phần trăm, vì các lối đi qua nút 2 dễ đi hơn.
- Mạch thang điện trở cho hệ ba đường chéo @eq:lin-ladder. Phép khử của nó không lấp chỗ nào và không cần đổi hàng, chỉ tốn khoảng $8N$ phép tính. Điện trở vào của nó tiến tới $R(1 + \sqrt 5)/2$, @eq:lin-ladder-limit, đúng đến 8 chữ số sau 10 bậc. Một triệu bậc mất 0,02 s, trong khi giải theo kiểu dày đặc sẽ mất cỡ 20 năm.
- Phần dư nhỏ không có nghĩa là sai số nhỏ. Với hai đường thẳng gần song song của tập F3, đáp số sai $(2, 0)$ để lại phần dư $(0;\ 0{,}01)$ và sai số 1.
- Với các chuẩn @eq:lin-norm, độ thay đổi tương đối của đáp số không vượt quá $\kappa_\infty = \lVert\mathsf{A}\rVert_\infty\lVert\mathsf{A}^{-1}\rVert_\infty$ lần độ thay đổi tương đối của dữ liệu, @eq:lin-cond. Với hai đường thẳng gần song song, $\kappa_\infty = 404{,}01$.
- Phép khử có chọn phần tử trội theo cột là ổn định ngược: nó giải đúng một hệ chỉ cách hệ đã cho vài sai số làm tròn. Vì thế sai số tương đối không vượt quá khoảng $\kappa\,\epsilon_\mathrm{m}$, @eq:lin-digits, và $\log_{10}\kappa$ là một ước lượng trên của số chữ số bị mất, không phải lượng mất thật trong mỗi lần giải.
- Với các ma trận Hilbert cỡ 2 đến 13, lượng chữ số mất nằm dưới $\log_{10}\kappa_\infty$ từ 0,6 đến 2,2 chữ số. Ở cỡ 12, lượng mất lên tới 15,6 chữ số, và ở cỡ 13, sai số lớn hơn cả đáp số, trong khi phần dư vẫn ở gần $10^{-16}$.
- Ma trận rút gọn của lưới điện có $\kappa_\infty = 180$ và mất khoảng 1 chữ số trong phép giải. Dịch mọi điện kháng trong phạm vi làm tròn khi in ra không làm dòng công suất nào dịch quá 0,004 MW. Cận trên cho phép các góc pha dịch đi tới 11 phần trăm của góc pha lớn nhất, tức 16 MW trên đường dây 1-2. Sai số 9 MW của mô hình DC mới là sai số đáng kể.
- Khi có cả 14 nút, phép khử $\mathsf{B}$ bằng float64 kết thúc ở phần tử trụ $9{,}8 \times 10^{-15}$ thay vì 0, không báo lỗi, và cho $\kappa \approx 10^{17}$, lớn hơn $1/\epsilon_\mathrm{m}$. Một chương trình phải kiểm tra $\kappa$, chứ không chỉ tìm phần tử trụ bằng 0.
- Hai đường thẳng, mỗi đường có một dải sai số, cắt nhau thành một mảng giao. Mảng giao nhỏ khi hai đường cắt nhau dưới góc rộng, và dài, hẹp khi chúng gần song song, tức khi $\kappa$ lớn.

- Phổ FIRAS của bức xạ phông vi sóng vũ trụ có 43 điểm, từ 2,27 đến 21,33 sóng trên mỗi cm. Một vật đen khớp với nó chỉ bằng một con số, $T = 2{,}725$ K, với $\chi^2 = 45{,}1$ cho 42 bậc tự do.
- Một phép khớp có nhiều phương trình hơn số ẩn tìm $\mathbf{c}$ làm $\lVert\mathsf{A}\mathbf{c} - \mathbf{y}\rVert$ nhỏ nhất. Khi mỗi hàng được chia cho $\sigma_i$ của nó, bình phương độ dài chính là chi bình phương @eq:lin-chi2.
- Hệ phương trình chuẩn @eq:lin-normal bình phương số điều kiện, @eq:lin-kappa-square. Trong ma trận Läuchli với $\delta = 10^{-8}$, $1 + \delta^2$ được làm tròn thành 1, và $\mathsf{A}^\mathsf{T}\mathsf{A}$ đã suy biến trước khi bắt đầu giải.
- Các phép phản xạ Householder @eq:lin-householder giữ nguyên mọi độ dài và biến $\mathsf{A}$ thành $\mathsf{R}$ với $\kappa(\mathsf{R}) = \kappa(\mathsf{A})$. Chi bình phương nhỏ nhất là $\lVert\mathbf{y}_2\rVert^2$, @eq:lin-qr-split. Với một ma trận nhiều hàng, QR tốn gấp khoảng hai lần hệ phương trình chuẩn.
- Với cơ sở là các lũy thừa của $\nu$, $\kappa(\mathsf{R})$ tăng khoảng 40 lần sau mỗi bậc, đến $2{,}6 \times 10^{18}$ ở bậc 12. Ở đó hệ phương trình chuẩn cho $\chi^2 = 44{,}05$ thay vì 39,87. Khoảng cách 4,2 lớn hơn mức 3,84 đánh dấu một số hạng thật sự cần.
- Chi bình phương phẳng gần điểm thấp nhất: một sai số $\boldsymbol{\delta}$ của các hệ số chỉ làm nó tăng $\lVert\mathsf{A}\boldsymbol{\delta}\rVert^2$. Vì vậy đến bậc 10 cả hai phương pháp đều cho đúng chi bình phương, dù hệ phương trình chuẩn đã mất 13 chữ số của các hệ số. QR cho đúng chi bình phương ở mọi bậc.
- Với các lũy thừa của $x = (\nu - 11{,}80)/9{,}53$, $\kappa(\mathsf{R})$ ở bậc 12 là $4{,}2 \times 10^4$. QR mất khoảng $\log_{10}\kappa$ chữ số của các hệ số, còn hệ phương trình chuẩn mất gấp khoảng hai lần: 6,1 và 11,3 ở bậc 16. Với các lũy thừa của $\nu$, số chữ số bị mất đi theo $\kappa$ của ma trận có các cột cùng độ dài.
- Một nguyên tử cacbon trong silic cho một vạch ở 607 sóng trên mỗi cm, cao hơn dao động nhanh nhất của tinh thể, 520,2 sóng trên mỗi cm. Đó là một mode định xứ. Trong một chuỗi có một nguyên tử nhẹ với tỉ số khối lượng $\mu$, độ dịch chuyển được nhân với $z = \mu/(2 - \mu)$ từ nguyên tử này sang nguyên tử kế tiếp. Khi đó $\lambda_\mathrm{L} = 4/(\mu(2 - \mu))$, @eq:lin-local. Với cacbon-12, con số ấy là 635 sóng trên mỗi cm, cao hơn 5 phần trăm, và các đồng vị được xếp đúng thứ tự.
- Phương pháp lũy thừa nhân với $\mathsf{A}$ hết lần này đến lần khác. Thương Rayleigh sai một lượng bằng $\varepsilon^2$ nhân với khoảng cách giữa hai giá trị riêng @eq:lin-rayleigh. Vì vậy sau mỗi bước, sai số của nó được nhân với $(\lambda_2/\lambda_1)^2$. Hệ số ấy là 0,45 khi có cacbon, và phương pháp chạy 47 bước. Trong chuỗi tinh khiết, nó là 0,9986, và phương pháp chạy 13 839 bước.
- Một phép kiểm tra độ thay đổi sau mỗi bước dừng lại với sai số bằng $1/(1 - r)$ lần độ thay đổi. Trong chuỗi tinh khiết, đó là 700 lần: $3{,}0 \times 10^{-11}$, so với dung sai $4 \times 10^{-14}$. Với ma trận đối xứng, phần dư $\lVert\mathsf{A}\mathbf{x} - \rho\mathbf{x}\rVert$ là cận của sai số, dù phương pháp nhanh hay chậm.
- Phép lặp nghịch đảo phân tích $\mathsf{A} - s\mathsf{I}$ một lần và tìm giá trị riêng gần độ dịch $s$ nhất. Độ dịch 0 tìm ra mode chậm nhất, $\lambda = 0{,}000959$, sau 9 bước, và độ dịch 6 tìm ra mode định xứ sau 7 bước, với tỉ số 0,024.
- Các phép quay Jacobi tìm mọi mode: các mode của chuỗi tinh khiết đúng đến $10^{-13}$ sau 11 lượt quét. Khi có cacbon, giá trị riêng thứ hai là $\lambda_{100}$ của chuỗi tinh khiết, vì các mode chẵn có một nút ở nguyên tử cacbon. Một lượt quét tốn khoảng $9N^3$ phép tính, nên phương pháp Jacobi chậm hơn cách của thư viện, qua dạng ba đường chéo và QR.
- Trong bài thực hành, các phương trình cân bằng dòng điện ở ba nút cho @eq:lin-network, một ma trận đối xứng, có đường chéo trội, với $\kappa_\infty = 4{,}5$. Phép giải mất chưa đến một chữ số, nên mọi chênh lệch đều đến từ số liệu đầu vào hoặc từ mô hình.
- Các chênh lệch được tính trước khi lắp mạng. Điện trở 5 % có thể làm các điện thế dịch tới 53 đến 76 mV. Điện trở đọc đến 0,1 % làm chúng dịch 1,0 đến 1,5 mV. Một đồng hồ 10 MΩ làm các nút giảm chưa đến 0,2 mV do tải. Sai số hệ số co giãn của đồng hồ triệt tiêu trong các điện thế. Một ampe kế 10 Ω làm dòng điện giảm 0,3 %.
- Với số liệu mô phỏng, dự đoán từ các điện trở danh định lệch tới 8,6 mV. Dự đoán từ các điện trở đo được lệch nhiều nhất 0,9 mV. Dòng điện đọc được 1,078 mA, so với 1,080 mA dự đoán khi tính điện trở gánh. Phần 0,2 % còn lại là sai số hệ số co giãn của ba thang đo.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta_i$ | góc pha của điện áp ở nút $i$, tính bằng radian | @sec:lin-elimination |
| $x_{ij}$ | điện kháng của đường dây từ nút $i$ đến nút $j$, theo hệ đơn vị tương đối | @sec:lin-elimination |
| $P_{ij}$ | công suất tác dụng từ nút $i$ đến nút $j$, theo hệ đơn vị tương đối | @sec:lin-elimination |
| $P_i$ | công suất ròng đi vào nút $i$, bằng công suất phát trừ phụ tải | @sec:lin-elimination |
| $\mathsf{B}$ | ma trận của mô hình DC, với $\sum_j 1/x_{ij}$ trên đường chéo | @sec:lin-elimination |
| $N$ | số ẩn | @sec:lin-elimination |
| $l_{ik}$ | hệ số nhân dùng để khử phần tử $(i, k)$ | @sec:lin-elimination |
| $\mathsf{L}$ | thừa số tam giác dưới, với các số 1 trên đường chéo | @sec:lin-lu |
| $\mathsf{U}$ | thừa số tam giác trên | @sec:lin-lu |
| $\mathsf{P}$ | ma trận hoán vị ghi các lần đổi hàng | @sec:lin-lu |
| $v_i$ | điện áp của nút $i$ trong mạch thang, với nguồn 1 V | @sec:lin-lu |
| $R_\mathrm{in}$ | điện trở vào của mạch thang | @sec:lin-lu |
| $\lVert\mathbf{x}\rVert_\infty$ | độ lớn lớn nhất của một thành phần của $\mathbf{x}$ | @sec:lin-condition |
| $\lVert\mathsf{A}\rVert_\infty$ | tổng độ lớn theo hàng lớn nhất của $\mathsf{A}$ | @sec:lin-condition |
| $\kappa_\infty$ | số điều kiện $\lVert\mathsf{A}\rVert_\infty\lVert\mathsf{A}^{-1}\rVert_\infty$ | @sec:lin-condition |
| $\epsilon_\mathrm{m}$ | epsilon máy của float64, $2^{-52}$ | @sec:lin-condition |
| $\mathsf{H}$ | ma trận Hilbert, với các phần tử $1/(i + j - 1)$; ở @sec:lin-least-squares, một phép phản xạ Householder | @sec:lin-condition |
| $\nu$ | số sóng của một điểm trong phổ, trên mỗi cm | @sec:lin-least-squares |
| $\sigma_i$ | độ bất định chuẩn của điểm $i$ | @sec:lin-least-squares |
| $\mathbf{c}$ | các hệ số của đa thức khớp | @sec:lin-least-squares |
| $\chi^2$ | tổng có trọng số của bình phương các phần dư của một phép khớp | @sec:lin-least-squares |
| $\mathsf{Q}$ | thừa số trực giao của QR, tích của các phép phản xạ | @sec:lin-least-squares |
| $\mathsf{R}$ | thừa số tam giác trên của QR | @sec:lin-least-squares |
| $x$ | biến đã dịch và co giãn $(\nu - 11{,}80)/9{,}53$ | @sec:lin-least-squares |
| $\mu$ | khối lượng của nguyên tử nhẹ chia cho khối lượng của silic | @sec:lin-eigen |
| $\lambda$ | một giá trị riêng, bình phương của một tần số theo đơn vị $k/M$ | @sec:lin-eigen |
| $u_n$ | độ dịch chuyển của nguyên tử $n$ trong một mode | @sec:lin-eigen |
| $z$ | hệ số nhân độ dịch chuyển của mode định xứ từ nguyên tử này sang nguyên tử kế tiếp | @sec:lin-eigen |
| $\rho$ | thương Rayleigh, ước lượng của một giá trị riêng | @sec:lin-eigen |
| $s$ | độ dịch của phép lặp nghịch đảo | @sec:lin-eigen |
| $G$ | độ dẫn điện $1/R$ của một điện trở | @sec:lin-network-lab |
| $V_k$ | điện thế của nút $k$ trong bài thực hành so với g, với $k$ = a, b, c, d | @sec:lin-network-lab |
| $R_\mathrm{m}$ | điện trở vào của một vôn kế | @sec:lin-network-lab |

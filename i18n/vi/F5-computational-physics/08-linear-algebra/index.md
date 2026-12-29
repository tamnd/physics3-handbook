---
title: Đại số tuyến tính
source: content/F5-computational-physics/08-linear-algebra/index.md
source_hash: "415e1198"
translator: agent
reviewed_by: ""
---

::: figure fig:lin-opening {fig=f5-08-opening width=1}
Lưới thử nghiệm 14 nút của IEEE, một phần hệ thống điện American Electric Power ở vùng Trung Tây nước Mỹ vào tháng 2 năm 1962. (a) 14 nút và 20 nhánh nối giữa chúng, gồm 17 đường dây và 3 máy biến áp, máy biến áp vẽ nét đứt. Nhánh càng tải nhiều công suất trong mô hình DC thì được vẽ càng dày, và mũi tên chỉ chiều của dòng công suất. Hình vuông đánh dấu hai nút có máy phát tạo ra công suất tác dụng, 232,4 MW ở nút 1 và 40 MW ở nút 2. (b) Dòng công suất DC của từng nhánh so với dòng công suất AC lưu trong tệp dữ liệu. Đường nét đứt là DC = AC. Chênh lệch lớn nhất nằm ở đường dây 1-2, 147,8 MW so với 156,8 MW.
:::

Một lưới điện không thể đưa công suất đi đâu tùy ý. Máy phát bơm công suất vào lưới, rồi công suất tự chia ra trên mọi đường dây theo các định luật của mạch điện. Người vận hành muốn biết một đường dây có bị quá nhiệt hay không thì phải tính được cách chia ấy.

@fig:lin-opening là lưới thử nghiệm 14 nút của IEEE. Một *nút* là một điểm của lưới, nơi các đường dây gặp nhau, máy phát đưa công suất vào và phụ tải lấy công suất ra. Lưới có 14 nút và 20 nhánh nối giữa chúng: 17 đường dây và 3 máy biến áp. Các số liệu của nó mô tả một phần hệ thống American Electric Power ở vùng Trung Tây nước Mỹ, như nó từng có vào tháng 2 năm 1962 [@christie1993]. Các kĩ sư dùng nó để thử phương pháp của mình. Đây không phải là trạng thái của một lưới điện đang vận hành ngày nay. Hai máy phát tạo ra công suất tác dụng, 232,4 MW ở nút 1 và 40 MW ở nút 2. Các phụ tải lấy 259,0 MW. Phần 13,4 MW còn lại làm nóng đường dây.

Trong lưới điện cao áp, điện áp ở mỗi nút là điện áp xoay chiều có góc pha $\theta$. Công suất tác dụng trên một đường dây chủ yếu phụ thuộc vào hiệu các góc pha ở hai đầu của nó. *Mô hình DC* chỉ giữ lại phần đó:

$$ P_{ij} = \frac{\theta_i - \theta_j}{x_{ij}} . $$ {#eq:lin-dc-flow}

Ở đây $P_{ij}$ là công suất đi từ nút $i$ sang nút $j$, còn $x_{ij}$ là điện kháng của đường dây. Cả hai đều tính trong *hệ đơn vị tương đối* của bộ dữ liệu: công suất bằng 1 nghĩa là 100 MW, còn $\theta$ tính bằng radian. Tên gọi là DC, nhưng mô hình này mô tả một lưới xoay chiều. Nó bỏ qua ba thứ [@stott2009]:

- điện trở của đường dây, và do đó cả tổn hao;
- độ lớn của các điện áp, mà nó coi đều bằng 1 đơn vị tương đối;
- công suất phản kháng, phần công suất chạy qua chạy lại trong mỗi chu kì.

Ở mỗi nút, công suất đi vào phải đi ra theo các đường dây. Gọi $P_i$ là công suất ròng đi vào nút $i$: công suất phát trừ công suất tải. Khi đó $P_i$ bằng tổng các dòng công suất @eq:lin-dc-flow đi từ nút $i$ sang các nút kề nó:

$$ P_i = \sum_j \frac{\theta_i - \theta_j}{x_{ij}} . $$ {#eq:lin-balance}

Mỗi nút cho một phương trình như vậy, tất cả là 14 phương trình, và mỗi phương trình đều tuyến tính theo 14 góc pha. Gộp lại, chúng tạo thành một hệ tuyến tính $\mathsf{B}\boldsymbol{\theta} = \mathbf{P}$. Phần tử trên đường chéo $B_{ii}$ là tổng các $1/x_{ij}$ của những đường dây nối vào nút $i$. Phần tử $B_{ij}$ bằng $-1/x_{ij}$ nếu có đường dây nối $i$ với $j$, và bằng 0 nếu không có. Máy biến áp cũng vào hệ theo cách ấy, với điện kháng chia cho tỉ số biến áp, như MATPOWER vẫn làm [@zimmerman2011]. Năm 1847, Kirchhoff đã viết đúng loại hệ phương trình này cho một mạng dây dẫn [@kirchhoff1847].

Không thể giải 14 phương trình này như chúng đang có. Mỗi hàng của $\mathsf{B}$ có tổng bằng 0. Vì thế, cộng cùng một góc vào mọi nút thì không hiệu nào thay đổi, và không dòng công suất nào thay đổi. Nếu $\boldsymbol{\theta}$ là một nghiệm thì $\boldsymbol{\theta}$ cộng một hằng số bất kì cũng là nghiệm. Ma trận có tính chất này gọi là *suy biến*: nó không có ma trận nghịch đảo. Chỉ hiệu các góc pha là có nghĩa, cũng như trong mạch điện chỉ hiệu điện thế là có nghĩa. Cách chữa cũng giống như chọn điểm nối đất. Ta cố định $\theta_1 = 0$ ở nút 1 và bỏ phương trình của nút ấy. Khi đó nút 1 cấp đúng phần công suất mà các nút khác cần. 13 phương trình còn lại có đúng một nghiệm. Đây là ma trận suy biến đầu tiên của chương, và @sec:lin-condition sẽ trở lại với nó.

Nghiệm cho ta các dòng công suất của hình (a). Hình (b) so chúng với lời giải AC lưu trong tệp dữ liệu, lời giải giữ đủ mọi thứ mà mô hình DC bỏ đi. Mười lăm trong 20 dòng công suất khớp nhau trong phạm vi 1 MW, và mọi dòng đều khớp trong phạm vi 9 MW. Căn quân phương của các chênh lệch là 2,4 MW. Các góc pha khớp nhau trong phạm vi 1,2 độ.

Những chênh lệch lớn nhất nằm cạnh các máy phát. Mô hình DC không có tổn hao, nên nút 1 chỉ phát 219,0 MW thay vì 232,4 MW. Trong lời giải AC, các đường dây 1-2, 1-5 và 2-3 tổn hao 9,4 trong số 13,4 MW. Vì thế các dòng công suất DC trên những đường dây này bị thiếu, thiếu 9,0 MW trên đường dây 1-2. Mô hình sai vài phần trăm trên các đường dây tải nặng, nhưng nó tuyến tính, và nhờ vậy nó tính nhanh.

Mười bốn nút chỉ là một món đồ chơi. MATPOWER còn có một lưới 13 659 nút, với kích thước và độ phức tạp như lưới cao áp châu Âu, dù các số liệu của nó là số liệu giả định [@josz2016]. Vậy chương này hỏi: máy tính giải $\mathsf{A}\mathbf{x} = \mathbf{b}$ với rất nhiều ẩn như thế nào, tốn bao nhiêu công, và khi nào ta tin được đáp số?

Tập F3 đã giải các hệ nhỏ bằng phép khử (@sec:mtx-elimination) và đã gặp những hệ mong manh (@sec:mtx-ill-conditioned). Chương này xem điều gì xảy ra khi máy tính làm việc ấy, với 16 chữ số và rất nhiều ẩn. @sec:lin-elimination cho thấy vì sao một phần tử trụ quá nhỏ làm hỏng các chữ số, và việc đổi chỗ hai hàng cứu chúng ra sao. Mục ấy đếm công, $2N^3/3$ phép tính cho $N$ ẩn, và đo thời gian. @sec:lin-lu giữ lại công của phép khử để dùng cho nhiều vế phải, và giải một chuỗi $N$ ẩn với $O(N)$ phép tính. @sec:lin-condition hỏi đáp số có bao nhiêu chữ số đúng. Mục ấy gặp một ma trận làm mất cả mười sáu chữ số, rồi quay lại với ma trận suy biến của lưới điện. @sec:lin-least-squares khớp một đa thức với phổ của bức xạ phông vi sóng vũ trụ. Mục ấy cho thấy vì sao hệ phương trình chuẩn có thể làm mất số chữ số nhiều gấp đôi QR. @sec:lin-eigen tìm dao động của một nguyên tử cacbon trong silic từ các giá trị riêng của một chuỗi vật nặng. @sec:lin-network-lab thử lại toàn bộ chuỗi lập luận trên một mạng điện trở lắp trên bảng mạch cắm.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết cân bằng công suất trên một lưới điện, hay cân bằng dòng điện trong một mạng, thành một hệ tuyến tính;
- giải thích vì sao hệ ấy suy biến cho đến khi cố định một nút;
- giải một hệ tuyến tính bằng phép khử Gauss có chọn phần tử trội theo cột, bằng tay với ba ẩn và bằng máy tính với nhiều ẩn;
- giải thích vì sao một phần tử trụ bằng 0 hay quá nhỏ làm hỏng phép khử, và đổi chỗ hai hàng chữa được điều đó ra sao;
- đếm số phép tính của phép khử và của hai lần giải hệ tam giác, và dự đoán thời gian từ một lần đo;
- phân tích một ma trận thành $\mathsf{L}$ và $\mathsf{U}$ một lần rồi dùng các thừa số ấy cho nhiều vế phải;
- giải một hệ ba đường chéo với $O(N)$ phép tính;
- tính chuẩn của một vectơ và của một ma trận, và số điều kiện $\kappa(\mathsf{A})$;
- phân biệt phần dư của một đáp số với sai số của nó, và ước lượng số chữ số bị mất từ $\kappa$;
- khớp một mô hình có nhiều phương trình hơn số ẩn bằng QR, và giải thích vì sao hệ phương trình chuẩn bình phương số điều kiện;
- chọn biến của một phép khớp đa thức sao cho ma trận của nó có điều kiện tốt;
- tìm giá trị riêng lớn nhất bằng phương pháp lũy thừa, và một giá trị riêng gần một độ dịch cho trước bằng phép lặp nghịch đảo;
- dừng một phép lặp dựa trên phần dư, chứ không dựa trên độ thay đổi giữa hai bước liên tiếp;
- tìm mọi giá trị riêng của một ma trận đối xứng nhỏ bằng các phép quay Jacobi, và đếm chi phí;
- tính trước khi đo xem mỗi nguyên nhân có thể làm kết quả dịch đi bao xa, rồi đối chiếu dự đoán với số đọc.

## Bạn đã sẵn sàng chưa?

Chương này dùng phép khử và phần dư của Tập F3 (@sec:mtx-elimination), cùng các số dấu phẩy động của Chương 2 (@sec:flt-floats). Hãy thử trả lời các câu hỏi sau.

::: check chk:lin-ready
1. Giải hệ $x + y = 3$, $x - y = 1$.
2. Nhân ma trận $\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$ với vectơ $(1, 2)$.
3. Ba điện trở 1 kΩ nối chung vào một nút. Đầu kia của chúng lần lượt ở 5 V, 2 V và 0 V. Điện áp của nút bằng bao nhiêu?
4. Một số `float64` mang khoảng bao nhiêu chữ số thập phân có nghĩa?
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. (1) Phép khử giải 800 phương trình trong 0,32 s. Với 1600 phương trình thì mất khoảng bao lâu: 0,6 s, 1,3 s hay 2,6 s? (2) Máy tính giải một hệ 12 phương trình. Thế đáp số trở lại, hai vế khớp nhau đến 16 chữ số. Đáp số có bao nhiêu chữ số đúng: khoảng 16, khoảng 8, hay không chữ số nào? (3) Hai đường thẳng trong mặt phẳng cắt nhau tại một điểm. Bạn tịnh tiến một đường đi 0,001 mà không xoay nó. Giao điểm có thể dịch đi nhiều hơn 0,001 không? Gấp 1000 lần chừng ấy thì sao? @sec:lin-elimination và @sec:lin-condition sẽ cho câu trả lời, và @exr:lin-predict-check đề nghị bạn kiểm tra lại dự đoán của mình.

---
title: Tóm tắt
source: content/F5-computational-physics/02-numbers-in-a-computer/summary.md
source_hash: "f7aee81d"
translator: agent
reviewed_by: ""
---

- Máy tính giữ mọi số bằng một số bit cố định, nên số nguyên có thể bị tràn và số thực bị làm tròn. Ngày 25 tháng 2 năm 1991, một khẩu đội Patriot ở Dhahran đã chạy khoảng 100 giờ. Đồng hồ của nó đếm phần mười giây và nhân số đếm với 1/10 giữ trong 24 bit. Việc cắt 1/10 bỏ đi $9{,}54 \times 10^{-8}$ s ở mỗi phần mười giây, và đồng hồ chậm 0,3433 s. Khẩu đội đã không bám được tên lửa Scud làm chết 28 binh sĩ. Mỗi bước đều đúng tới một đơn vị ở chữ số cuối của thanh ghi; sai số gây hại vì nó lặp lại theo một chiều.
- Một số nguyên trong hệ nhị phân là một tổng các lũy thừa của 2, và $n$ bit chứa $2^n$ mẫu. Các kiểu có dấu dùng mã bù hai, nên một `int16` chứa từ $-32768$ đến 32767. Trong Go, một số đếm có dấu vượt quá đỉnh sẽ quay vòng về đáy mà không báo lỗi, như `Example_wrap` cho thấy. Một số đếm giây có dấu từ năm 1970 trong 32 bit sẽ quay vòng vào ngày 19 tháng 1 năm 2038. Đổi một `float64` nằm ngoài khoảng của một kiểu số nguyên cho một kết quả phụ thuộc vào máy. Trên Ariane 501, chính phép đổi độ lệch ngang sang số nguyên 16 bit như thế đã không được bảo vệ. Nó gây ra một lỗi toán hạng làm tắt cả hai hệ quy chiếu quán tính, và tên lửa vỡ tan khoảng 39 s sau khi cất cánh. `ToInt16` kiểm tra khoảng giá trị và `NaN` trước khi đổi.
- Một `float64` có một bit dấu, một trường số mũ $e$ gồm 11 bit với độ dời 1023 và một phần phân số $f$ gồm 52 bit. Với $1 \le e \le 2046$, nó bằng $(-1)^s (1 + f/2^{52})\, 2^{e - 1023}$, với 53 bit độ chính xác. Số dấu phẩy động gần 0,1 nhất có $e = 1019$ và phần phân số $\mathtt{999999999999a}$, đã làm tròn lên. Nó lớn hơn 1/10 một phần tư của $2^{-52}$ lần giá trị của nó. Epsilon máy là $\epsilon_\mathrm{m} = 2^{-52} = 2{,}220446 \times 10^{-16}$, khoảng cách ở trên 1. Với một số chuẩn, khoảng cách tới số dấu phẩy động kế tiếp nằm giữa $\tfrac12\epsilon_\mathrm{m}\lvert x \rvert$ và $\epsilon_\mathrm{m}\lvert x \rvert$, cho khoảng 16 chữ số thập phân. Mọi số nguyên tới $2^{53}$ đều chính xác. Mỗi phép tính trả về số dấu phẩy động gần kết quả chính xác nhất, cách đều thì về số chẵn. Vì thế $\lvert \mathrm{fl}(x) - x \rvert \le \tfrac12\epsilon_\mathrm{m}\lvert x \rvert$ trong khoảng chuẩn từ $2^{-1022}$ đến $1{,}797693 \times 10^{308}$. Chỉ những phân số tạo bởi các lũy thừa của 1/2 là chính xác. Tổng 0,1 + 0,2 cho 0,30000000000000004, trong khi tổng hằng số `0.1 + 0.2` được làm tròn một lần và cho 0,3. Dưới khoảng chuẩn, các số dưới chuẩn giữ khoảng cách ở $2^{-1074}$; vượt quá nó là `±Inf` và `NaN`.
- Một phép tính tuân theo $\mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta)$ với $\lvert \delta \rvert \le \tfrac12\epsilon_\mathrm{m}$, nếu kết quả nằm trong khoảng chuẩn. Với 0,1 + 0,2, việc làm tròn rơi vào trường hợp cách đều và $\delta = 0{,}417\,\epsilon_\mathrm{m}$. Sai số của một tổng là tổng các sai số của các bước. Mỗi sai số không quá nửa khoảng cách tại tổng riêng, nên cận tăng như $n^2$ với các số hạng cùng dấu. Hãy cộng các số hạng như thế từ số nhỏ nhất trở lên. Tổng của $1/k^2$ tới $N = 10^6$ bằng `float32` ngừng thay đổi tại $k = 4097$ khi cộng xuôi, và lệch $-2{,}077 \times 10^{-4}$. Cộng ngược thì nó lệch $-8{,}15 \times 10^{-8}$. Tổng bù của Kahan mang phần bị mất trong một biến thứ hai, và cận của nó không tăng theo $n$ chừng nào $n\epsilon_\mathrm{m} \ll 1$. Với một triệu số giữa 0 và 1, tổng thường lệch $-1{,}148 \times 10^{-8}$ và tổng Kahan lệch $-1{,}743 \times 10^{-11}$, so với cận $1{,}894 \times 10^{-5}$. Các lần làm tròn độc lập, không nghiêng về phía nào, cộng lại như một bước ngẫu nhiên, ở đây là $1{,}247 \times 10^{-8}$, tăng như $N^{3/2}$. Các phép tính lặp lại trên cùng các số, hay các số hạng nhỏ hơn nửa khoảng cách, làm sai số làm tròn trở nên hệ thống. Khi đó cận mới là ước lượng trung thực.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s$ | bit dấu của một số dấu phẩy động | @sec:flt-floats |
| $e$ | trường số mũ có độ dời của một số dấu phẩy động | @sec:flt-floats |
| $f$ | trường phân số của một số dấu phẩy động | @sec:flt-floats |
| $\epsilon_\mathrm{m}$ | epsilon máy, khoảng cách ở trên 1 | @sec:flt-floats |
| $\operatorname{gap}(x)$ | khoảng cách từ $\lvert x \rvert$ tới số dấu phẩy động kế tiếp ở trên nó | @sec:flt-floats |
| $\mathrm{fl}(x)$ | số dấu phẩy động gần số thực $x$ nhất | @sec:flt-floats |
| $\delta$ | sai số tương đối của một phép tính đã làm tròn | @sec:flt-roundoff |
| $\hat S_k$ | tổng riêng được giữ sau $k$ số hạng | @sec:flt-roundoff |
| $S$ | tổng chính xác | @sec:flt-roundoff |
| $e_k$ | sai số làm tròn ở bước $k$ của một tổng | @sec:flt-roundoff |

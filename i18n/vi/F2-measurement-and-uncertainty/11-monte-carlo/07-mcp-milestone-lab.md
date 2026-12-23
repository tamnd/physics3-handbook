---
title: "Bài thực hành: cột mốc theo Monte Carlo"
source: content/F2-measurement-and-uncertainty/11-monte-carlo/07-mcp-milestone-lab.md
source_hash: "91c81ff7"
translator: agent
reviewed_by: ""
---

Chương 5 đã xây dựng bảng tổng hợp độ bất định của con lắc điện thoại, và Chương 7 đã thêm hiệp phương sai của hai chiều dài đọc bằng cùng một thước dây. Cả hai đều dùng luật lan truyền. Luật này có đủ tốt cho bảng tổng hợp này không, và $g \pm 1{,}96\,u$ có phải là khoảng 95 phần trăm đúng không? Một triệu bộ đầu vào mô phỏng trả lời cả hai câu hỏi.

::: lab lab:mcp-milestone (Bảng tổng hợp của con lắc theo Monte Carlo) {kind=reproduction}
*Mục tiêu.* Gán một phân bố cho mỗi đầu vào của bảng tổng hợp của con lắc, và chạy $10^6$ lần thử của mô hình. So sánh ước lượng, độ bất định chuẩn và khoảng 95 phần trăm với luật lan truyền. Xác nhận luật lan truyền bằng phép kiểm tra của @sec:mcp-validation.

*Dụng cụ.* Một máy tính có bảng tính, hoặc có Python cùng thư viện numpy. Bảng tổng hợp của @sec:bdg-pendulum-lab và hiệp phương sai của @sec:cov-matrix.

*Các bước.*

1. Viết mô hình @eq:bdg-pendulum-model thành một công thức của sáu đầu vào, với $L = \ell + d$.
2. Gán cho mỗi đầu vào một phân bố theo cách nó đã được đánh giá, như trong @tbl:mcp-lab-inputs. Tách $\ell$ và $d$ thành các phần của chúng, sao cho cấp chính xác của thước dây là một phần chung của cả hai.
3. Rút $10^6$ lần thử. Mỗi lần thử rút mỗi phần một lần, và sai số do cấp chính xác của thước dây đi vào cả $\ell$ lẫn $d$. Trong một bảng tính, một cột RAND() cho các số đều, và @eq:mcp-rect-tri biến chúng thành các phân bố chữ nhật. Trong Python, numpy cho một mảng $10^6$ giá trị rút chỉ bằng một lệnh gọi.
4. Tính $g$ cho mỗi lần thử. Tìm trung bình, độ lệch chuẩn và khoảng 95 phần trăm đối xứng từ các giá trị đã sắp xếp, tại các vị trí $25\,000$ và $975\,000$.
5. Tính khoảng của luật lan truyền $g \pm 1{,}96\,u_\mathrm{c}(g)$, và các hiệu $d_\mathrm{low}$ và $d_\mathrm{high}$ của @eq:mcp-validation. Xác nhận luật lan truyền tới một và tới hai chữ số có nghĩa.
6. Thay đổi một phán đoán: rút $r_\mathrm{g}^2$ từ một phân bố chuẩn có cùng $u$, rồi chạy lại.
7. Chạy thêm $10^4$ lần thử, và so sánh khoảng của chúng với khoảng của $10^6$ lần thử.
:::

| Đầu vào | Ước lượng | Các phần và phân bố của chúng | $u$ theo luật lan truyền |
| --- | --- | --- | --- |
| $\ell$ | 704,0 mm | hai đầu của số đọc, mỗi đầu phân bố chữ nhật $\pm 0{,}5$ mm; cấp chính xác của thước dây, phân bố chữ nhật $\pm 0{,}5$ mm, chung với $d$ | 0,500 mm |
| $d$ | 96,0 mm | điểm cân bằng, phân bố chữ nhật $\pm 2$ mm; hai đầu, mỗi đầu phân bố chữ nhật $\pm 0{,}5$ mm; cấp chính xác của thước dây, dùng chung | 1,258 mm |
| $T$ | 1,800226 s | trung bình của năm lượt chạy, một phân bố $t$ co giãn với 4 bậc tự do và thang 0,1109 ms; đồng hồ, phân bố chữ nhật $\pm 0{,}090$ ms | 0,1225 ms |
| $\theta_0$ | 0,120 rad | phân bố chữ nhật $\pm 0{,}010$ rad | 0,0058 rad |
| $r_\mathrm{g}^2$ | 0,002602 m² | phân bố chữ nhật $\pm 0{,}000901$ m², một phán đoán 20 phần trăm | 0,00052 m² |
| $C_\mathrm{b}$ | 1,000606 | phân bố chữ nhật $\pm 0{,}000525$ | 0,000303 |

: Các đầu vào của bảng tổng hợp độ bất định của con lắc ở Chương 5, với các phân bố của bài thực hành. Mỗi phân bố chữ nhật có nửa độ rộng $\sqrt{3}\,u$ của phần tương ứng. {#tbl:mcp-lab-inputs}

Chu kì cần được nói thêm. Trong JCGM 101, trung bình của $n$ số đọc với độ lệch chuẩn thực nghiệm $s$ nhận một phân bố $t$ [@jcgm2008mc]. Phân bố này có $n - 1$ bậc tự do và thang $s/\sqrt{n}$. Độ lệch chuẩn của nó là $s/\sqrt{n}$ nhân với $\sqrt{\nu/(\nu - 2)}$, bằng $\sqrt{2}$ khi $\nu = 4$. Vì vậy mô phỏng gán cho độ tản của chu kì một độ bất định chuẩn 0,157 ms, trong khi luật lan truyền dùng 0,111 ms. Đây là cách phương pháp Monte Carlo dùng bậc tự do của một đánh giá loại A.

## Phân tích

*Các lần thử mô phỏng.* Các lần thử của mục này được mô phỏng từ bảng tổng hợp của Chương 5, mà các số đọc của nó cũng được mô phỏng. Luật lan truyền cho $g = \qty{9.808492}{m/s^2}$ và, với hiệp phương sai của thước dây, $u_\mathrm{c}(g) = \qty{0.019301}{m/s^2}$. Khoảng 95 phần trăm của nó chạy từ 9,770663 m/s² đến 9,846321 m/s².

$10^6$ lần thử cho $\tilde{y} = \qty{9.808528}{m/s^2}$ và $u(\tilde{y}) = \qty{0.019332}{m/s^2}$. Khoảng 95 phần trăm đối xứng của chúng chạy từ 9,771571 m/s² đến 9,845477 m/s², và khoảng ngắn nhất khớp với nó tới $10^{-5}$ m/s². Vậy đầu ra đối xứng, và biểu đồ tần suất của nó gần với hình chuông của luật lan truyền (@fig:mcp-lab-pendulum).

*Xác nhận.* Các hiệu là $d_\mathrm{low} = \qty{0.00091}{m/s^2}$ và $d_\mathrm{high} = \qty{0.00084}{m/s^2}$. Với hai chữ số, $u = \qty{0.019}{m/s^2}$ cho $\delta = \qty{0.0005}{m/s^2}$, và luật lan truyền không đạt. Với một chữ số, $u = \qty{0.02}{m/s^2}$ cho $\delta = \qty{0.005}{m/s^2}$, và luật đạt với khoảng dư rộng. Lượt chạy đủ chính xác cho phép kiểm tra đó: mỗi đầu của khoảng tản cỡ $2{,}7\,u/\sqrt{M} = \qty{0.00005}{m/s^2}$, dưới $\delta/5 = \qty{0.0001}{m/s^2}$.

::: figure fig:mcp-lab-pendulum {fig=f2-11-lab-pendulum width=1}
Con lắc điện thoại qua mô phỏng, từ bảng tổng hợp của Chương 5 với thước dây dùng chung của Chương 7. (a) Biểu đồ tần suất của $g$ từ $10^6$ lần thử mô phỏng, vẽ như mật độ từ 9,72 m/s² đến 9,90 m/s². Một đường cong cho thấy mật độ chuẩn của luật lan truyền, với trung bình 9,8085 m/s² và độ lệch chuẩn 0,0193 m/s². Các thanh bên dưới đánh dấu các khoảng 95 phần trăm: khoảng của luật từ 9,7707 m/s² đến 9,8463 m/s², và khoảng của mô phỏng từ 9,7716 m/s² đến 9,8455 m/s². (b) Hai đầu của khoảng mô phỏng với $M = 10^4$, $10^5$ và $10^6$, dưới dạng các điểm. Thang đo cho hiệu của chúng so với các đầu của khoảng của luật, từ $-0{,}006$ m/s² đến $+0{,}006$ m/s². Các dải tô bóng đánh dấu $\pm\delta$ cho một chữ số, 0,005 m/s², và cho hai chữ số, 0,0005 m/s².
:::

## So sánh và giới hạn

Khoảng mô phỏng ngắn hơn khoảng của luật 0,0018 m/s², trong khi $u$ của nó lớn hơn 0,16 phần trăm. Các hiệu này từ đâu ra? Mỗi hiệu có một nguyên nhân trong bảng tổng hợp:

- *Hình dạng.* Trong bảng tổng hợp của Chương 5, khoảng cách $d$ đóng góp 67 phần trăm phương sai. Phần lớn $u(d)$, 1,155 mm trong 1,258 mm, là phân bố chữ nhật của điểm cân bằng. Phần phẳng đó truyền sang $g$ và làm đầu ra phẳng hơn hình chuông một chút. Khoảng 95 phần trăm của nó là $\pm 1{,}91\,u$ thay vì $\pm 1{,}96\,u$.
- *Chu kì.* Phân bố $t$ của chu kì trung bình cộng thêm $c_T^2 s^2(\bar{T})$ vào phương sai. Lượng đó là $(10{,}897 \times 0{,}1109 \times 10^{-3})^2 = \qty{1.46e-6}{m^2/s^4}$, nâng $u$ lên 0,019339 m/s², gần với giá trị mô phỏng 0,019332 m/s².
- *Độ cong.* Trung bình chỉ nằm cao hơn $g$ của luật 0,000036 m/s². Trên độ trải của các đầu vào, mô hình gần như tuyến tính.

Các phán đoán về các đầu vào nhỏ hầu như không quan trọng. Với $r_\mathrm{g}^2$ có phân bố chuẩn thay vì phân bố chữ nhật, $u(\tilde{y}) = \qty{0.019347}{m/s^2}$. Khi đó khoảng chạy từ 9,771578 m/s² đến 9,845507 m/s², cách lượt chạy đầu không quá 0,00003 m/s². $10^4$ lần thử đầu tiên cho $u(\tilde{y}) = \qty{0.019432}{m/s^2}$ và khoảng từ 9,770831 m/s² đến 9,845749 m/s². Các đầu của nó cách các đầu của $10^6$ lần thử tới 0,0007 m/s², đủ cho một phép kiểm tra tới một chữ số nhưng không tới hai.

Vậy cột mốc của cuốn sách vẫn đứng vững: $g = \qty{9.8085}{m/s^2}$ với $u_\mathrm{c}(g) = \qty{0.0193}{m/s^2}$, và luật lan truyền được xác nhận tới một chữ số có nghĩa. Khi báo cáo với hai chữ số, khoảng 95 phần trăm nên là khoảng mô phỏng, từ 9,7716 m/s² đến 9,8455 m/s². Mô phỏng không thể kiểm tra những gì bảng tổng hợp bỏ sót, chẳng hạn không khí bị điện thoại kéo theo. Chương 12 quay lại vấn đề đó, và Chương 13 báo cáo kết quả cùng hệ số phủ của nó.

---
title: "Thực hành: báo cáo cột mốc"
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/07-rpt-milestone-lab.md
source_hash: "42dc84cf"
translator: agent
reviewed_by: ""
---

Đây là bài thực hành cuối cùng của cột mốc của cuốn sách. Chương 5 lập bảng ngân sách của con lắc điện thoại, và Chương 8 thả một viên bi. Chương 11 kiểm tra định luật bằng mô phỏng, và Chương 12 đo hai hiệu chính rồi kết hợp hai phương pháp. Việc còn lại là báo cáo giá trị thành một kết quả mà người khác dùng được. Sau đó ta kiểm tra nó với mô hình của @sec:rpt-gravity-model tại nơi đo.

::: lab lab:rpt-milestone (Báo cáo cột mốc) {kind=home kit=phone}
*Mục tiêu.* Lập bảng ngân sách cuối cùng của $g$ từ hai phương pháp của @sec:sys-amplitude-lab. Tìm số bậc tự do hiệu dụng và độ bất định mở rộng của nó, và kiểm tra chúng bằng một lần chạy Monte Carlo. So kết quả với trọng lực chuẩn ở nơi của bạn, và viết một báo cáo dài hai trang.

*Dụng cụ.* Sổ ghi chép của bạn với các số đọc của @sec:sys-amplitude-lab, hoặc các số đọc mô phỏng được in ở đó. Một bảng tính, hoặc chương trình của @sec:mcp-milestone-lab. Một bản đồ hay một điện thoại cho biết vĩ độ của bạn và độ cao của bạn so với mực nước biển.

*Các bước.*

1. Liệt kê mọi đầu vào của cả hai phương pháp, với độ bất định chuẩn $u$, số bậc tự do $\nu$ và hệ số độ nhạy của nó.
2. Viết bảng ngân sách của giá trị kết hợp theo các đầu vào độc lập. Cho cấp chính xác của thước dây một hàng, vì nó đi vào $\ell$, $d$ và $H$. Nhân mỗi hàng với trọng số của phương pháp của nó.
3. Tìm $u_\mathrm{c}$, rồi $\nu_\mathrm{eff}$ bằng @eq:rpt-welch, và các hệ số phủ $t_{95}(\nu_\mathrm{eff})$ và $k = 2$.
4. Rút $10^6$ lần thử của cả hai mô hình với thước dây dùng chung, và kết hợp chúng với cùng các trọng số. Kiểm tra định luật bằng @eq:mcp-validation cho cả hai hệ số phủ.
5. Đọc vĩ độ và độ cao của bạn, và ghi chúng vào sổ. Tìm $\gamma$ bằng @eq:rpt-somigliana và @eq:rpt-gamma-h, và $\zeta$ bằng @eq:rpt-zeta-model.
6. Viết báo cáo, với kết quả được làm tròn theo các quy tắc của @sec:rpt-rounding.

::: safety
Bài thực hành không cần dụng cụ mới. Nếu bạn lặp lại các lần thả hay các lượt dao động, hãy theo các lưu ý an toàn của @sec:sys-amplitude-lab. Lấy độ cao của bạn từ bản đồ hay điện thoại, và đừng trèo lên vật gì để đo nó.
:::
:::

## Bảng ngân sách cuối cùng

*Số đọc mô phỏng.* Các con số của mục này đến từ các số đọc mô phỏng của Chương 12, được tạo ra cho $g = \qty{9.8100}{m/s^2}$. Chúng cho thấy phương pháp, không phải một phép đo.

Giá trị kết hợp là $g = w_\mathrm{p}\, g_\text{pend} + w_\mathrm{b}\, g_\text{ball}$, với các trọng số 0,526 và 0,474 của @sec:sys-amplitude-lab. Công thức Welch-Satterthwaite cần các đầu vào độc lập, nên hai đầu vào cần được xử lí cẩn thận. Cấp chính xác của thước dây đi vào cả hai phương pháp, và đó là lí do hai giá trị tương quan. Nó được đưa vào như một đầu vào, với tổng của ba hệ số độ nhạy của nó, mỗi hệ số nhân với trọng số của nó. Thời gian rơi $t_\mathrm{f}$ được đọc trên đường thẳng tại $h_\mathrm{p} = H/2$. Đường thẳng tuyến tính theo ba giá trị trung bình, nên $t_\mathrm{f}$ là một tổng có trọng số của chúng. Các trọng số là 0,308; 0,385 và 0,308, gần với 4/13, 5/13 và 4/13. Ba giá trị trung bình độc lập này, mỗi giá trị có $\nu = 9$, cho cùng $u(t_\mathrm{f}) = \qty{0.367}{ms}$ như đường thẳng với hiệp phương sai của nó.

| Đầu vào | $u_i(g)$ tính bằng m/s² | $\nu_i$ | phần của $u_\mathrm{c}^2$, % |
| --- | --- | --- | --- |
| cấp chính xác của thước dây, trong $\ell$, $d$ và $H$ | 0,005041 | $\infty$ | 12,4 |
| $\ell$, hai đầu | 0,002613 | $\infty$ | 3,3 |
| $d$, điểm cân bằng và hai đầu | 0,007840 | $\infty$ | 30,0 |
| $T_0$, độ tản của các lượt | 0,000946 | 4 | 0,4 |
| đồng hồ | 0,000298 | $\infty$ | 0,0 |
| $r_\mathrm{g}^2$ | 0,004181 | 8 | 8,5 |
| $C_\mathrm{b}$ | 0,001563 | 8 | 1,2 |
| $H$, hai đầu và viên bi | 0,005707 | $\infty$ | 15,9 |
| $\bar{t}$ tại $h_\mathrm{p} = 0$ | 0,004492 | 9 | 9,8 |
| $\bar{t}$ tại $h_\mathrm{p} = \qty{0.5}{m}$ | 0,004710 | 9 | 10,8 |
| $\bar{t}$ tại $h_\mathrm{p} = \qty{1.0}{m}$ | 0,003914 | 9 | 7,5 |
| kết hợp | 0,014313 | 254,1 | 100 |

: Bảng ngân sách cuối cùng của $g$ từ bài thực hành của Chương 12, với số đọc mô phỏng. Mỗi $u_i(g)$ là hệ số độ nhạy nhân với độ bất định chuẩn của đầu vào, nhân với trọng số của phương pháp của nó. Các đầu vào độc lập, và tổng các bình phương là $u_\mathrm{c}^2$. {#tbl:rpt-final}

Tổng các bình phương cho $u_\mathrm{c} = \qty{0.014313}{m/s^2}$, giá trị của Chương 12, giờ không còn số hạng hiệp phương sai. @fig:rpt-final-budget xếp các hàng theo thứ tự. Các chiều dài dẫn đầu: bốn hàng chiều dài cho 0,011237 m/s², bằng 62 phần trăm của $u_\mathrm{c}^2$. Ba giá trị trung bình của các lần thả cho 28 phần trăm.

::: figure fig:rpt-final-budget {fig=f2-13-final-budget width=1}
Bảng ngân sách cuối cùng của $g$ từ bài thực hành của Chương 12, với số đọc mô phỏng. Mỗi thanh là đóng góp $u_i(g)$ của một đầu vào độc lập, theo đơn vị $10^{-3}$ m/s², xếp từ lớn nhất. Con số ở cuối thanh là phần của nó trong $u_\mathrm{c}^2$. Các thanh có màu là các đầu vào có số bậc tự do hữu hạn, các thanh xám là các đầu vào được coi là biết chính xác. Dòng trên cùng cho $u_\mathrm{c}$ và $\nu_\mathrm{eff}$.
:::

Chỉ sáu hàng có $\nu_i$ hữu hạn. Các số hạng $u_i^4/\nu_i$ của chúng cộng lại được $1{,}652 \times 10^{-10}\ \mathrm{m^4/s^8}$, và ba giá trị trung bình của các lần thả chiếm 76 phần trăm tổng đó. Với $u_\mathrm{c}^4 = 4{,}197 \times 10^{-8}\ \mathrm{m^4/s^8}$, @eq:rpt-welch cho $\nu_\mathrm{eff} = 254{,}1$. Khi đó $t_{95}(254) = 1{,}969$, và $k = 2$ chứa 95,34 phần trăm. Quy tắc kinh nghiệm của @sec:rpt-dof áp dụng được: với $\nu_\mathrm{eff}$ trên 61, $k = 2$ cho ít nhất 95 phần trăm.

## Phép kiểm tra Monte Carlo

Công thức của Welch và Satterthwaite dựa trên hai điều kiện: các đầu vào độc lập và một đầu ra gần với phân bố chuẩn. Một mô phỏng kiểm tra cả hai cùng lúc. Mỗi lần trong $10^6$ lần thử rút mọi đầu vào từ phân bố của nó, như ở @tbl:mcp-lab-inputs. Các giới hạn là phân bố chữ nhật, và một lần rút cấp chính xác của thước dây đi vào $\ell$, $d$ và $H$. Mỗi đầu vào Loại A là một phân bố $t$ đã co giãn, với số bậc tự do riêng của nó. Các lần thử chạy đầy đủ cả hai mô hình, không có bước tuyến tính hóa nào, và kết hợp chúng với cùng các trọng số.

*Các lần thử mô phỏng.* $10^6$ lần thử cho $\tilde{y} = \qty{9.822185}{m/s^2}$ và $u(\tilde{y}) = \qty{0.014908}{m/s^2}$. Khoảng 95 phần trăm đối xứng của chúng chạy từ 9,793104 đến 9,851263 m/s², và khoảng ngắn nhất khớp với nó tới $3 \times 10^{-5}$ m/s². Hiệp phương sai của hai phương pháp trong các lần thử là $\qty{1.962e-5}{m^2/s^4}$, so với $\qty{1.994e-5}{m^2/s^4}$ theo định luật. @fig:rpt-milestone cho thấy biểu đồ tần suất.

::: figure fig:rpt-milestone {fig=f2-13-milestone width=1}
Báo cáo cột mốc, với số đọc mô phỏng và các lần thử mô phỏng. (a) Biểu đồ tần suất của $10^6$ lần thử mô phỏng của $g$ kết hợp, và đường cong chuẩn của định luật, với $u_\mathrm{c} = \qty{0.014313}{m/s^2}$. Bên dưới là ba khoảng 95 phần trăm: khoảng của các lần thử, $\pm 2u_\mathrm{c}$ và $\pm t_{95}\,u_\mathrm{c}$. (b) Dải $g \pm U$ với $k = 2$ phía trên đường cong trọng lực chuẩn theo vĩ độ. Chấm rỗng là 9,8100 m/s² của các số đọc mô phỏng, ở 49,21°.
:::

Độ rộng của các lần thử lớn hơn $u_\mathrm{c}$ 4 phần trăm. JCGM 101 gán cho giá trị trung bình của $n$ số đọc một phân bố $t$, có độ lệch chuẩn bằng $\sqrt{\nu/(\nu - 2)}$ lần $s/\sqrt{n}$ (@sec:mcp-milestone-lab). Với $\nu = 9$, thừa số đó là 1,134, và các giá trị trung bình của các lần thả mang 28 phần trăm của $u_\mathrm{c}^2$. Nửa độ rộng của khoảng của các lần thử là $2{,}03\,u_\mathrm{c}$.

Giờ hãy áp dụng phép kiểm tra của @sec:mcp-validation. Với $u_\mathrm{c}$ cho đến hai chữ số, 0,014 m/s², dung sai của @eq:mcp-tolerance là $\delta = \qty{0.0005}{m/s^2}$. Khoảng $g \pm 2u_\mathrm{c}$ cho $d_\mathrm{low} = 0{,}00042$ và $d_\mathrm{high} = 0{,}00049$ m/s², nên nó qua được. Khoảng $g \pm t_{95}\,u_\mathrm{c}$ cho 0,00086 và 0,00093 m/s², nên nó không qua được ở hai chữ số và chỉ qua được ở một chữ số. Hệ số tròn thắng ở đây vì nó tình cờ bù cho độ rộng lớn hơn của các đầu vào $t$. Ở hai chữ số, các lần thử và $k = 2$ đều cho $U = \qty{0.029}{m/s^2}$, còn $t_{95}$ cho 0,028 m/s².

## Kết quả

Với $k = 2$, $U = \qty{0.028626}{m/s^2}$. Theo các quy tắc của @sec:rpt-rounding, phát biểu của @sec:rpt-expanded như sau.

"$g = (9{,}822 \pm 0{,}029)\ \mathrm{m/s^2}$, trong đó số sau $\pm$ là độ bất định mở rộng $U = k u_\mathrm{c}$. Nó dựa trên $u_\mathrm{c} = \qty{0.014}{m/s^2}$ và $k = 2$, với $\nu_\mathrm{eff} = 254$, và khoảng được ước tính có xác suất phủ khoảng 95 phần trăm. Một lần chạy Monte Carlo với $10^6$ lần thử xác nhận khoảng này ở hai chữ số. Các số đọc là mô phỏng."

Theo cách viết gọn, nó là $g = 9{,}822(14)\ \mathrm{m/s^2}$. Độ bất định chuẩn tương đối là $u_\mathrm{r} = 1{,}46 \times 10^{-3}$. Mục tiêu của cuốn sách là gần một phần nghìn, và bài thực hành trượt khỏi nó khoảng một nửa. Để đạt $10^{-3}$, $u_\mathrm{c}$ phải giảm xuống 0,0098 m/s², nên $u_\mathrm{c}^2$ phải mất 53 phần trăm. Không hàng nào lớn đến thế. Tuy vậy, các chiều dài giữ 62 phần trăm. Không có độ bất định của chúng, $u_\mathrm{c}$ sẽ là 0,0089 m/s², tức $u_\mathrm{r} = 0{,}90 \times 10^{-3}$. Một điểm cân bằng tốt hơn cho $d$ và một thước dây có cấp chính xác tốt hơn là con đường phía trước.

## Phép so sánh

Mô phỏng dùng $g = \qty{9.8100}{m/s^2}$, trọng lực chuẩn ở 49,2146° trên elipxoit. Vậy người đọc mô phỏng đứng ở 49,21° Bắc và ở độ cao 0. Ở đó $\gamma = \qty{9.810000}{m/s^2}$, và khoảng cách là $g - \gamma = \qty{0.012150}{m/s^2}$. Với $u_\mathrm{d} = \qty{0.00048}{m/s^2}$, mẫu số của @eq:rpt-zeta-model là $\sqrt{0{,}014313^2 + 0{,}00048^2} = \qty{0.014321}{m/s^2}$, chỉ cao hơn $u_\mathrm{c}$ 0,06 phần trăm. Vậy $\zeta = 0{,}85$, và kết quả tương thích với mô hình.

Một người đọc ở Hà Nội, tại 21,03° và 10 m, có $\gamma = \qty{9.786947}{m/s^2}$. Cùng giá trị $g$ đó sẽ nằm trên nó 0,035203 m/s², với $\zeta = 2{,}46$. Phép kiểm tra không qua, và nó sẽ đưa cô ấy trở lại sổ ghi chép để tìm một lỗi. Mô hình không giúp tìm ra lỗi đó. Nó chỉ nói rằng có một lỗi, hoặc rằng bảng ngân sách quá nhỏ.

Phép kiểm tra sắc đến đâu? Dải $g \pm U$ trên @fig:rpt-milestone gặp đường cong $\gamma_0$ ở mọi vĩ độ từ 30,4° đến cực. $u_\mathrm{c}$ của ta lớn gấp 30 lần $u_\mathrm{d}$, nên mô hình tốt hơn bài thực hành rất nhiều. Dù vậy, một bài thực hành tốt đến mức này không phân biệt được Paris với Oslo. Và một $\zeta$ bằng 0,85 không cho thấy bảng ngân sách là đúng. Một bảng ngân sách lớn gấp đôi cũng qua được, và một số bảng ngân sách bỏ sót một hiệu ứng nhỏ hơn $U$ cũng vậy.

## Báo cáo

Một báo cáo dài hai trang cho phép người đọc kiểm tra kết quả mà không cần hỏi bạn điều gì. Nó gồm các phần sau.

1. Đại lượng đo: gia tốc rơi tự do ở một nơi đã nêu, bằng hai phương pháp kết hợp.
2. Nơi và ngày: vĩ độ, độ cao so với mực nước biển, ngày và căn phòng.
3. Các mô hình của cả hai phương pháp, với các hiệu chính cho biên độ và cho vị trí của điện thoại.
4. Bảng ngân sách, như ở @tbl:rpt-final, với nguồn của mỗi $u$ và số bậc tự do của nó.
5. Sự tương quan qua thước dây, và các trọng số của phép kết hợp.
6. Kết quả theo dạng ở trên, và phép kiểm tra bằng lần chạy Monte Carlo.
7. Phép so sánh với trọng lực chuẩn, với $\gamma$, $u_\mathrm{d}$ và $\zeta$.
8. Điều gì giới hạn kết quả, và các số đọc cùng các chương trình được lưu ở đâu.

Nếu các số đọc của bạn là mô phỏng, dù chỉ một phần, báo cáo nói điều đó ngay trong những dòng đầu.

::: check chk:rpt-milestone
1. Vì sao cấp chính xác của thước dây xuất hiện như một hàng trong @tbl:rpt-final, chứ không phải ba hàng?
2. Bảng ngân sách cho $t_{95} = 1{,}969$. Vì sao báo cáo dùng $k = 2$?
3. Kết quả khớp với trọng lực chuẩn ở 49,21° với $\zeta = 0{,}85$. Điều này có cho thấy $u_\mathrm{c}$ là đúng không?
:::

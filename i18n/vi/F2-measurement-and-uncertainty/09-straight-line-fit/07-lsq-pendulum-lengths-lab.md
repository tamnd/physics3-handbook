---
title: "Thực hành: con lắc ở sáu chiều dài"
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/07-lsq-pendulum-lengths-lab.md
source_hash: "4c8adce7"
translator: agent
reviewed_by: ""
---

Ở Chương 5, bạn đã bấm giờ một con lắc và tìm khối tâm của điện thoại bằng cách đặt nó thăng bằng trên một cây bút chì. Một phép khớp ở nhiều chiều dài tự tìm ra vị trí đó, từ tung độ gốc (@fig:lsq-lab-setup). Liệu một đường thẳng có cho được cả $g$ lẫn chiều dài bị che khuất, mỗi đại lượng kèm độ bất định của nó?

::: figure fig:lsq-lab-setup {fig=f2-09-lab-setup width=1}
Cách bố trí bài thực hành, không theo tỉ lệ. (a) Một cuốn sách nặng giữ sợi chỉ trên kệ, và sợi chỉ vắt qua mép sắc của kệ. Điện thoại trong túi zip treo bên dưới và dao động trong một mặt phẳng. Thước dây đo $L$ từ mép kệ đến đỉnh túi. Khối tâm của điện thoại, đánh dấu bằng dấu chữ thập, nằm dưới đỉnh túi một khoảng $c$. (b) Sáu chiều dài, từ 0,300 m đến 1,500 m với bước 0,240 m, vẽ cạnh nhau thành sáu sợi chỉ dài ngắn khác nhau.
:::

::: lab lab:lsq-pendulum-lengths (Con lắc ở sáu chiều dài) {kind=home kit=phone}
*Mục tiêu.* Đo chu kì của con lắc điện thoại ở sáu chiều dài, và khớp $T^2$ theo $L$ có trọng số. Tìm $g$ từ hệ số góc và độ lệch $c$ từ tung độ gốc, cùng các độ bất định và hiệp phương sai của chúng.

*Dụng cụ.* Một điện thoại có ứng dụng ghi con quay hồi chuyển kèm dấu thời gian, như phyphox [@staacks2018]. Một túi zip. Sợi chỉ mảnh và bền, khoảng 2 m. Một thước dây thép. Một cuốn sách nặng, một cái kệ có mép sắc, và một cái gối.

*Các bước.*

1. Cho điện thoại vào túi zip, đóng kín, và buộc sợi chỉ vào đỉnh túi. Vắt sợi chỉ qua mép kệ và giữ nó bằng cuốn sách nặng (@fig:lsq-lab-setup). Đặt cái gối trên sàn bên dưới.
2. Đặt $L = \qty{0.300}{m}$ từ mép kệ đến đỉnh túi, và đọc $L$ bằng thước dây.
3. Bắt đầu ghi con quay hồi chuyển. Kéo điện thoại sang bên một đoạn bằng một phần hai mươi của $L$, khoảng 3 độ, rồi thả từ trạng thái nghỉ. Để nó dao động ít nhất 22 chu kì.
4. Từ bản ghi tốc độ quay, đọc thời điểm của các đỉnh liên tiếp, và bỏ qua lần dao động đầu. Lấy 20 chu kì, rồi tìm giá trị trung bình $\bar{T}$ và độ lệch chuẩn thực nghiệm $s$ của chúng.
5. Lặp lại các bước 2 đến 4 ở $L = 0{,}540$; 0,780; 1,020; 1,260 và 1,500 m.
6. Tìm $u(\bar{T}) = s/\sqrt{20}$, $T^2$ và $u(T^2)$ theo @eq:lsq-u-t2. Tìm $u(L)$ từ thước dây và cách bạn đọc, rồi so $B\,u(L)$ với $u(T^2)$.
7. Trừ $(4\pi^2/g)\,r_\mathrm{g}^2/(L + c)$ khỏi mỗi $T^2$ để tính đến kích thước của điện thoại, với $r_\mathrm{g}^2$ và $c$ lấy từ Chương 5 và $g = \qty{9.81}{m/s^2}$. Khớp $T^2 = A + BL$ với các trọng số $1/u_\mathrm{eff}^2$ của @eq:lsq-effective-variance. Vẽ các phần dư.
8. Tìm $g$, $c$ và các độ bất định của chúng. Dự đoán chu kì ở $L = \qty{0.900}{m}$ cùng độ bất định, rồi đo nó.

::: safety
Giữ sợi chỉ bằng một cuốn sách nặng không thể trượt, và để cái gối dưới đường dao động phòng khi nút buộc tuột. Giữ mặt và tay tránh khỏi đường đi của điện thoại. Đứng trên sàn, không đứng lên ghế, khi đặt các chiều dài lớn. Đừng cho điện thoại dao động theo cung rộng: dao động nhỏ cũng chính là điều định luật cần.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải số đo. Chúng được tạo ra cho $g = \qty{9.8100}{m/s^2}$ và $c = \qty{0.0800}{m}$, với độ tản 0,010 s ở mỗi chu kì và 0,5 mm ở mỗi chiều dài. Phép mô phỏng bỏ qua kích thước của điện thoại và biên độ dao động, nên phần phân tích không làm phép hiệu chính của bước 7. Các chu kì trung bình là những chu kì của @sec:lsq-linear-laws:

| $L$ (m) | $\bar{T}$ (s) | $s$ (ms) | $u(\bar{T})$ (ms) | $u_\mathrm{eff}(T^2)$ (s²) |
| --- | --- | --- | --- | --- |
| 0,300 | 1,23700 | 9,25 | 2,07 | 0,00550 |
| 0,540 | 1,58315 | 10,43 | 2,33 | 0,00765 |
| 0,780 | 1,86170 | 7,69 | 1,72 | 0,00671 |
| 1,020 | 2,10435 | 8,15 | 1,82 | 0,00792 |
| 1,260 | 2,32310 | 9,92 | 2,22 | 0,01050 |
| 1,500 | 2,52130 | 7,96 | 1,78 | 0,00920 |

@fig:lsq-lab-periods cho thấy 20 chu kì ở mỗi chiều dài, với độ tản gần như nhau ở mọi chiều dài, đúng như phép mô phỏng giả định. Trong bản ghi của chính bạn, hãy để ý xem độ tản có thay đổi theo $L$ không, hay có trôi dần trong một lần đo không.

::: figure fig:lsq-lab-periods {fig=f2-09-lab-periods width=1}
20 chu kì mô phỏng ở mỗi chiều dài trong sáu chiều dài, vẽ thành các chấm, mỗi chu kì trừ đi chu kì trung bình ở chiều dài đó, tính bằng mili giây. Một thanh ngắn đánh dấu $\pm u(\bar{T})$ quanh không ở mỗi chiều dài. Các chấm trải trong khoảng $\pm 20$ ms ở mọi chiều dài.
:::

Phép khớp có trọng số, với các phương sai hiệu dụng, cho
$$ A = \qty{0.32704}{s^2} , \quad u(A) = \qty{0.00641}{s^2} , \quad B = \qty{4.02217}{s^2/m} , \quad u(B) = \qty{0.00753}{s^2/m} , $$
với $u(A, B) = \qty{-4.2515e-5}{s^4/m}$, nên $r(A, B) = -0{,}881$. Các phần dư nằm giữa $-0{,}64$ và $+0{,}96$ lần $u_\mathrm{eff}$ của chúng, không theo dạng nào (@fig:lsq-opening).

*Giá trị của g.* $g = 4\pi^2/B = \qty{9.81520}{m/s^2}$, và $u(g) = g\,u(B)/B = \qty{0.01837}{m/s^2}$. Vậy $g = 9{,}815(18)$ m/s².

*Độ lệch c.* $c = A/B = \qty{0.081308}{m}$. Nó phụ thuộc cả $A$ lẫn $B$, nên độ bất định của nó cần hiệp phương sai của hai tham số này. Với $\partial c/\partial A = 1/B$ và $\partial c/\partial B = -c/B$, @eq:cov-law cho
$$ u^2(c) = \frac{u^2(A) + c^2 u^2(B) - 2c\, u(A, B)}{B^2} , $$ {#eq:lsq-u-c}
và $u(c) = \qty{1.73}{mm}$, so với 1,60 mm khi bỏ hiệp phương sai. Hiệp phương sai âm, nên số hạng mang dấu trừ lại cộng thêm, và độ bất định trung thực lớn hơn: $c = 81{,}3(1{,}7)$ mm.

*Hiệp phương sai của g và c.* Cả hai đến từ cùng một đường thẳng, nên chúng tương quan. Hệ số tương quan của chúng là $+0{,}90$: phép khớp nào cho $g$ quá lớn thì cũng thường cho $c$ quá lớn. @fig:lsq-lab-result biểu diễn cặp giá trị này thành một hình elip.

::: figure fig:lsq-lab-result {fig=f2-09-lab-result width=0.8}
Kết quả của bài thực hành mô phỏng trong mặt phẳng $g$ (trục ngang) và $c$ (trục đứng). Chấm là kết quả khớp, $g = 9{,}8152$ m/s² và $c = 81{,}3$ mm. Elip một độ bất định chuẩn quanh chấm nghiêng lên về bên phải, ứng với tương quan $+0{,}90$. Các giá trị dùng để mô phỏng số đọc, 9,8100 m/s² và 80,0 mm, đánh dấu bằng dấu chữ thập, nằm ngay bên ngoài mép dưới bên phải của elip.
:::

*Cột mốc.* Dự đoán chu kì ở $L = \qty{0.900}{m}$. Đường thẳng cho $T^2 = A + 0{,}900\,B = \qty{3.94699}{s^2}$, và @eq:lsq-band cho $u(T^2) = \qty{0.00323}{s^2}$, có tính hiệp phương sai. Vậy $T = \qty{1.98670}{s}$ với $u(T) = u(T^2)/(2T) = \qty{0.00081}{s}$. Nếu coi $g$ và $c$ là độc lập, bạn sẽ được 0,00255 s, lớn gấp ba. Bây giờ hãy đặt $L = \qty{0.900}{m}$, bấm giờ 20 chu kì, và so sánh bằng phép kiểm tra của @sec:cmb-two-results.

## So sánh và giới hạn

Các số đọc mô phỏng trả lại $g$ cách giá trị dùng để tạo ra chúng 0,28 độ bất định chuẩn, và $c$ cách 0,76. Xét riêng từng đại lượng, cả hai đều gần. Xét cả cặp, chúng nằm ngay bên ngoài elip của @fig:lsq-lab-result. Với tương quan $+0{,}90$, một giá trị $c$ thấp 0,76 lần $u$ của nó lẽ ra phải đi kèm một giá trị $g$ thấp khoảng 0,68 lần $u$ của nó, chứ không phải 0,28. Với số đọc thật, hãy so $g$ với con lắc của bạn ở Chương 5 và viên bi rơi ở Chương 8, bằng phép kiểm tra tính tương thích. Hãy so $c$ với đường thăng bằng ở Chương 5.

Phép khớp dựa trên một mô hình, và mô hình có giới hạn:

- Điện thoại không phải là một điểm. Một vật rắn có bán kính quán tính $r_\mathrm{g}$ cộng thêm $(4\pi^2/g)\,r_\mathrm{g}^2/\ell$ vào $T^2$, với $\ell = L + c$, nhiều nhất ở chiều dài ngắn nhất. Đồ thị phần dư không cho thấy số hạng này. Với chiếc điện thoại của Chương 5, số hạng này sẽ làm $g$ tăng $\qty{0.045}{m/s^2}$, gấp 2,5 lần $u(g)$, và làm $c$ tăng 7,9 mm. Thế nhưng không phần dư nào dịch đi quá 0,55 lần $u_\mathrm{eff}$ của nó, vì phép khớp giấu số hạng này trong $A$ và $B$. Với điện thoại thật, hãy trừ số hạng này trước khi khớp, như ở bước 7 và @exr:lsq-phone-size.
- Chu kì tăng theo biên độ, cỡ $\theta_0^2/16$ với dao động biên độ $\theta_0$ radian. Ở 3 độ, lượng đó là 0,017 phần trăm, và nó làm $g$ thấp đi 0,034 phần trăm nếu mọi lần dao động đều có biên độ ấy.
- Một thước dây đọc cả sáu chiều dài, nên sai số thang chia của thước làm mọi $L$ đổi theo cùng tỉ lệ. Phép khớp không thấy được sai số này, vì các sai số như thế của $x_i$ là chung, không độc lập. Nó dời $g$ đi cùng một lượng tương đối, nên hãy thêm nó như một đầu vào đánh giá loại B.

Một kết quả lệch xa giá trị được chấp nhận không có nghĩa là bài thực hành thất bại. Trước hết hãy nhìn đồ thị phần dư: nó cho thấy một điểm hỏng, một mô hình sai hay các độ bất định sai khi hiệu ứng đủ lớn. Một số hạng nhỏ và trơn, như kích thước của điện thoại, ẩn vào các tham số, nên hãy kiểm tra cả từng số hạng của mô hình.

---
title: Đánh giá các đầu vào
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/03-bdg-evaluating.md
source_hash: "245b7c32"
translator: agent
reviewed_by: ""
---

Mỗi đầu vào của mô hình cần một ước lượng $x_i$ và một độ bất định chuẩn $u(x_i)$. Chương 2 và 3 đã cho hai cách tìm chúng. Một đánh giá loại A dùng độ tản của các số đọc lặp lại (@sec:rep-type-a). Một đánh giá loại B dùng mọi thứ khác: một thang đo, một bảng dữ liệu, một cấp, một giấy chứng nhận, một phán đoán (@sec:ins-type-b). Cả hai cho một độ lệch chuẩn cùng loại, và một đầu vào có thể cần cả hai.

Mục này đánh giá sáu đầu vào của con lắc trong @fig:bdg-opening. Các số đọc là số đọc mô phỏng, và được đánh dấu như vậy. @sec:bdg-pendulum-lab cho các bước tạo ra chúng, và bạn có thể tự tạo các số đọc của mình.

## Sáu đầu vào

*Chiều dài sợi chỉ, $\ell$.* Khi điện thoại đang treo, thước dây đọc 704 mm từ điểm treo đến đỉnh của chiếc túi. Mỗi đầu được đọc tới milimét gần nhất, cho 0,408 mm từ hai đầu (@ex:ins-two-ends). Thước dây thuộc cấp II, với sai số cho phép lớn nhất $\pm 0{,}5$ mm tới 1 m, nên hình chữ nhật của nó cho $0{,}5/\sqrt{3} = 0{,}289$ mm (@sec:ins-calibration). Gộp lại, $u(\ell) = \sqrt{0{,}408^2 + 0{,}289^2}\ \mathrm{mm} = \qty{0.500}{mm}$, loại B.

*Khoảng cách đến khối tâm, $d$.* Đỉnh của chiếc túi cao hơn điện thoại 20 mm, và điện thoại dài 160 mm. Nếu khối tâm ở giữa điện thoại thì $d = \qty{100}{mm}$. Nhưng pin và máy ảnh không phân bố đều, nên khối tâm có thể nằm ở bất cứ đâu trong khoảng $\pm 10$ mm quanh điểm giữa. Hình chữ nhật cho $u(d) = \qty{10}{mm}/\sqrt{3} = \qty{5.77}{mm}$, loại B.

*Chu kì, $T$.* Năm lượt, mỗi lượt hai mươi chu kì, bấm giờ từ các đỉnh của vận tốc góc, cho giá trị trung bình $\bar{T} = \qty{1.800226}{s}$ với $s = \qty{0.248}{ms}$. Vậy $s(\bar{T}) = \qty{0.248}{ms}/\sqrt{5} = \qty{0.1109}{ms}$, loại A với $\nu = 4$. Mỗi lượt có một sai số lấy mẫu khoảng $\qty{10}{ms}/(20\sqrt{6}) = \qty{0.204}{ms}$ (@eq:ins-peak-time), nhưng nó thay đổi từ lượt này sang lượt khác. Nó đã nằm trong độ tản, và không được tính hai lần. Đồng hồ thì khác. Sai số của nó, trong phạm vi $\pm 50$ ppm, như nhau trong mọi lượt, nên lấy trung bình không làm nó giảm. Nó thêm một số hạng loại B bằng $\qty{1.800}{s} \times 50 \times 10^{-6}/\sqrt{3} = \qty{0.0520}{ms}$. Khi đó $u(T) = \sqrt{0{,}1109^2 + 0{,}0520^2}\ \mathrm{ms} = \qty{0.1225}{ms}$.

*Biên độ, $\theta_0$.* Điện thoại ghi vận tốc góc của nó, có giá trị đỉnh $\omega_\mathrm{max} = 2\pi\theta_0/T$ với một dao động hình sin. Dao động tắt dần trong một lượt, từ khoảng 0,13 rad xuống 0,11 rad. Mô hình cần một giá trị, nên hãy lấy điểm giữa, $\theta_0 = \qty{0.120}{rad}$. Coi nó là một hình chữ nhật có nửa độ rộng 0,010 rad, cho $u(\theta_0) = \qty{0.0058}{rad}$, loại B.

*Bán kính quán tính, $r_\mathrm{g}^2$.* Với một tấm đồng chất 160 mm nhân 75 mm, $r_\mathrm{g}^2 = \qty{0.002602}{m^2}$. Một chiếc điện thoại thật không đồng chất, và chiếc túi thêm vào một chút. Một phán đoán 20 phần trăm cho $u(r_\mathrm{g}^2) = \qty{0.00052}{m^2}$, loại B.

*Hệ số không khí, $C_\mathrm{b}$.* Với $\rho_\mathrm{a} = \qty{1.2}{kg/m^3}$ và $\rho_\mathrm{p} = \qty{1980}{kg/m^3}$, $C_\mathrm{b} = 1{,}000606$. Không khí cũng chuyển động cùng điện thoại và thêm vào một chút nữa. Chương 12 sẽ tính phần này. Ở đây một nửa hiệu chính được dùng làm độ bất định chuẩn của nó: $u(C_\mathrm{b}) = 0{,}000303$, loại B.

@fig:bdg-input-shapes cho thấy các phân bố đứng sau bốn trong các con số này. Hình dạng của chúng khác nhau, nhưng mỗi phân bố được tóm tắt bằng độ lệch chuẩn của nó, và @sec:bdg-combining không cần gì khác.

::: figure fig:bdg-input-shapes {fig=f2-05-input-shapes width=1}
Các phân bố được gán cho bốn đầu vào của con lắc, mỗi phân bố có ước lượng của nó và dải $\pm u$ được tô màu. (a) Chiều dài sợi chỉ: hai đầu được làm tròn và cấp của thước dây cho ba hình chữ nhật rộng 1 mm. Chúng cộng lại thành một hình chuông tròn đỉnh kết thúc ở $\pm 1{,}5$ mm, $u = \qty{0.500}{mm}$. (b) Khoảng cách đến khối tâm: một hình chữ nhật rộng 20 mm, $u = \qty{5.77}{mm}$. (c) Chu kì: một đường cong chuẩn với $u = \qty{0.1225}{ms}$. (d) Biên độ: một hình chữ nhật từ 0,110 rad đến 0,130 rad, $u = \qty{0.0058}{rad}$.
:::

## Bảng tổng hợp

Một **bảng tổng hợp độ bất định** là một bản nêu độ bất định của một phép đo, các thành phần của nó, và cách chúng được tính và tổng hợp [@jcgm2012vim]. TCVN 6165:2009 gọi nó là *bảng tổng hợp độ không đảm bảo đo*. Phần lớn các bảng tổng hợp có dạng một bảng với một hàng cho mỗi đầu vào. Các cột cho ước lượng, độ bất định chuẩn, loại đánh giá, phân bố và số bậc tự do. @sec:bdg-combining thêm hai cột nữa: thành phần của mỗi đầu vào trong độ bất định của đầu ra, và tỉ phần của nó.

| Đầu vào | Ước lượng $x_i$ | $u(x_i)$ | Loại | Phân bố | $\nu$ |
| --- | --- | --- | --- | --- | --- |
| $\ell$ | 704,0 mm | 0,500 mm | B | hai đầu và một cấp | lớn |
| $d$ | 100 mm | 5,77 mm | B | chữ nhật, $\pm 10$ mm | khoảng 8 |
| $T$ | 1,800226 s | 0,1225 ms | A và B | chuẩn | 4 cho độ tản |
| $\theta_0$ | 0,120 rad | 0,0058 rad | B | chữ nhật, $\pm 0{,}010$ rad | lớn |
| $r_\mathrm{g}^2$ | 0,002602 m² | 0,00052 m² | B | phán đoán | khoảng 8 |
| $C_\mathrm{b}$ | 1,000606 | 0,000303 | B | phán đoán | khoảng 8 |

Cột cuối cần một lời giải thích. Một số hạng loại A từ năm lượt có $\nu = 4$. Một số hạng loại B có các giới hạn mà bạn tin cậy, như cấp của thước dây, có $\nu$ lớn. Một phán đoán được tin cậy tới khoảng 25 phần trăm có $\nu \approx 8$ (@sec:ins-type-b). Các giá trị của $\nu$ không đi vào độ bất định chuẩn tổng hợp. Chương 13 dùng chúng để chọn hệ số phủ của kết quả cuối cùng.

Hai quy tắc giữ cho bảng trung thực. Mỗi nguồn xuất hiện một lần: sai số lấy mẫu của chu kì nằm trong độ tản, nên nó không có hàng riêng. Và mỗi hàng nói con số của nó đến từ đâu, để người đọc có thể kiểm tra hoặc cải thiện nó.

::: check chk:bdg-evaluating
1. Vì sao sai số đồng hồ của điện thoại không giảm khi lấy trung bình qua năm lượt, trong khi sai số lấy mẫu thì có?
2. Dao động trong một lượt giảm từ 0,15 rad xuống 0,11 rad. Tìm $\theta_0$ và $u(\theta_0)$ theo phương pháp của mục này.
3. Những đầu vào nào của bảng dựa trên một phán đoán, và phép đo nào sẽ thay thế mỗi phán đoán đó?
:::

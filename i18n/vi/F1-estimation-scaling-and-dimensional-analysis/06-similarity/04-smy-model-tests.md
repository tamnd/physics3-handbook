---
title: "Thử nghiệm mô hình"
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/04-smy-model-tests.md
source_hash: "6c693354"
translator: agent:f1
reviewed_by: ""
---

Bây giờ hãy trở lại con tàu dài 300 m chạy ở 12 m/s và mô hình dài 6,0 m của nó. Lực cản $F$ lên một thân tàu có một hình dạng phụ thuộc vào $\rho$, $v$, $L$, $\eta$ và $g$. Danh sách có sáu đại lượng và hạng 3, nên nó có ba nhóm. Với diện tích ướt $S$ của thân tàu, tức diện tích phần nằm dưới nước, một cách chọn tốt là
$$ C_\mathrm{T} = \frac{F}{\frac{1}{2}\rho v^{2} S} = f(\mathrm{Re}, \mathrm{Fr}) . $$ {#eq:smy-ship-law}
Định luật đúng cho một thân tàu có một hình dạng ở một độ ngập, trong nước sâu hơn nhiều so với thân tàu và xa các thành. Theo định luật đồng dạng, mô hình cho lực cản của con tàu nếu nó có cùng $\mathrm{Re}$ và cùng $\mathrm{Fr}$.

## Hai điều kiện không thể cùng đúng

Mô hình và con tàu chịu cùng một $g$. Khi đó cùng $\mathrm{Fr}$ đòi hỏi $v_\text{m}^{2}/L_\text{m} = v^{2}/L$, nên
$$ v_\text{m} = \frac{v}{\sqrt{\lambda}} . $$ {#eq:smy-froude-speed}
Với $\lambda = 50$, điều này cho $v_\text{m} = 12/\sqrt{50} = \qty{1.70}{m/s}$. Mô hình phải chạy chậm hơn con tàu 7,07 lần.

Cùng $\mathrm{Re}$ đòi hỏi $v_\text{m}L_\text{m}/\nu_\text{m} = vL/\nu$. Trong nước ngọt với $\nu_\text{m} = \qty{1.004e-6}{m^2/s}$ và nước biển với $\nu = \qty{1.19e-6}{m^2/s}$, điều này cho $v_\text{m} = \qty{506}{m/s}$. Tốc độ đó nhanh hơn âm thanh trong không khí. @fig:smy-model-speeds cho hai điều kiện với mọi hệ số tỉ lệ: một đường đi lên và đường kia đi xuống, và chúng chỉ gặp nhau tại $\lambda = 1$.

::: figure fig:smy-model-speeds {fig=f1-06-model-speeds width=1 interactive=smy-model-ship}
Tốc độ của một mô hình chia cho tốc độ của vật theo hệ số tỉ lệ, với một mô hình trong cùng chất lưu. Một đường giữ $\mathrm{Re}$ không đổi, và đường kia giữ $\mathrm{Fr}$ không đổi. Các chấm nằm ở hệ số tỉ lệ của mô hình con tàu.
:::

Ở tốc độ 1,70 m/s, mô hình có $\mathrm{Re}_\text{m} = 1.697 \times 6.0/(1.004 \times 10^{-6}) = 1.01 \times 10^{7}$, còn con tàu có $\mathrm{Re} = 3.03 \times 10^{9}$, lớn hơn 298 lần. Một chất lưu khớp cả hai nhóm ở tốc độ 1,70 m/s sẽ cần $\nu_\text{m} = \nu/\lambda^{3/2} = \qty{3.4e-9}{m^2/s}$, nhỏ hơn 354 lần so với nước biển. Không chất lỏng nào đến gần giá trị đó: ngay cả thủy ngân cũng có khoảng $\qty{1.1e-7}{m^2/s}$. Vì vậy không mô hình nào trong bể có cả hai nhóm của con tàu của nó.

## Phương pháp Froude

Trong những năm 1870, William Froude so sánh lực cản của các mô hình trong bể của ông ở Torquay, nước Anh, với lực cản của một con tàu cỡ thật, HMS Greyhound [@froude1874]. Ông chia lực cản của một thân tàu thành hai phần:
$$ C_\mathrm{T} = C_\mathrm{F}(\mathrm{Re}) + C_\mathrm{R}(\mathrm{Fr}) . $$ {#eq:smy-froude-split}
Phần ma sát $C_\mathrm{F}$ là lực cản của nước cọ xát dọc theo bề mặt. Người ta lấy nó bằng lực cản của một tấm phẳng có cùng chiều dài và cùng diện tích ướt, chỉ phụ thuộc vào $\mathrm{Re}$. Froude đo nó trên các tấm ván mà ông kéo đi. Phần dư $C_\mathrm{R}$ là phần còn lại, chủ yếu là việc tạo sóng, và người ta lấy nó chỉ phụ thuộc vào $\mathrm{Fr}$.

Cách chia này là một giả thiết, không phải một kết quả của định lí pi. Định lí cho phép mọi hàm của hai nhóm, còn @eq:smy-froude-split là tổng của hai hàm, mỗi hàm của một nhóm. Giả thiết này đủ tốt để các bể kéo vẫn dùng nó, với các hiệu chỉnh cho hình dạng của thân tàu và độ nhám của bề mặt.

Ngày nay phần ma sát lấy từ đường ITTC 1957, một tương quan cho ma sát của mô hình và tàu dựa trên các tấm phẳng [@ittc2021]:
$$ C_\mathrm{F} = \frac{0.075}{(\log_{10}\mathrm{Re} - 2)^{2}} . $$ {#eq:smy-ittc}
Phương pháp có năm bước (@fig:smy-ship-drag).

1. Kéo mô hình ở tốc độ của @eq:smy-froude-speed, đo lực, và tìm $C_\mathrm{T}$ của mô hình.
2. Tìm $C_\mathrm{F}$ của mô hình từ @eq:smy-ittc tại $\mathrm{Re}$ của nó.
3. Trừ: $C_\mathrm{R} = C_\mathrm{T} - C_\mathrm{F}$ cho mô hình.
4. Dùng cùng $C_\mathrm{R}$ cho con tàu, vì con tàu có cùng $\mathrm{Fr}$. Cộng thêm $C_\mathrm{F}$ của con tàu tại $\mathrm{Re}$ của chính nó.
5. Tìm lực lên con tàu từ $C_\mathrm{T}$ của nó và $\rho$, $v$ và $S$ của chính nó.

::: figure fig:smy-ship-drag {fig=f1-06-ship-drag width=1}
Phương pháp Froude trên đường ITTC 1957. Mô hình và con tàu có chung một phần dư, nên mỗi giá trị toàn phần nằm cao hơn đường một bậc như nhau, tại số Reynolds của chính nó.
:::

::: example ex:smy-froude-method (Lực cản của tàu container)
Con tàu có diện tích ướt $S = \qty{12500}{m^2}$, nên mô hình có $S_\text{m} = S/\lambda^{2} = \qty{5.0}{m^2}$. Trong nước ngọt với $\rho_\text{m} = \qty{998}{kg/m^3}$ ở tốc độ $v_\text{m} = 12/\sqrt{50} = \qty{1.697}{m/s}$, mô hình chịu lực cản $F_\text{m} = \qty{29.0}{N}$. Hãy tìm lực cản và công suất chống lại lực cản của con tàu trong nước biển với $\rho = \qty{1025}{kg/m^3}$.

*Bước 1.* $C_\mathrm{T} = 29.0/(\frac{1}{2} \times 998 \times 1.697^{2} \times 5.0) = 0.004036$.

*Bước 2.* Tại $\mathrm{Re}_\text{m} = 1.01 \times 10^{7}$, @eq:smy-ittc cho $C_\mathrm{F} = 0.002993$.

*Bước 3.* $C_\mathrm{R} = 0.004036 - 0.002993 = 0.001043$.

*Bước 4.* Tại $\mathrm{Re} = 3.03 \times 10^{9}$, $C_\mathrm{F} = 0.001340$. Vậy con tàu có $C_\mathrm{T} = 0.001340 + 0.001043 = 0.002383$.

*Bước 5.* $F = 0.002383 \times \frac{1}{2} \times 1025 \times 12^{2} \times 12500 = \qty{2.20e6}{N}$. Công suất là $Fv = \qty{26.4}{MW}$.

*Kiểm tra.* Nếu toàn bộ lực cản của mô hình tuân theo $\mathrm{Fr}$, lực sẽ tăng theo $\rho\lambda^{3}$ theo @eq:smy-force-ratio và @eq:smy-froude-speed. Điều đó cho $29.0 \times (1025/998) \times 50^{3} = \qty{3.72e6}{N}$, lớn hơn 1,69 lần. Phần ma sát của con tàu nhỏ hơn của mô hình, vì $C_\mathrm{F}$ giảm khi $\mathrm{Re}$ tăng.
:::

## Các nhóm khác

Một mô hình phải khớp mọi nhóm quan trọng đối với vật của nó, và chỉ những nhóm đó. Hai nhóm nữa hay xuất hiện. Số Mach $\mathrm{Ma} = v/c$, tốc độ chia cho tốc độ âm thanh $c$, quan trọng khi chất lưu bị nén: trong không khí, trên khoảng $\mathrm{Ma} = 0.3$. Số Weber $\mathrm{We} = \rho v^{2} L/\gamma_\mathrm{s}$ so sánh quán tính với sức căng bề mặt $\gamma_\mathrm{s}$. Nó quan trọng đối với các giọt, các tia phun và các gợn sóng. Nó cũng quan trọng đối với các mô hình nhỏ trong bể, nơi các gợn sóng của @sec:dan-waves xuất hiện trên mô hình nhưng không có trên con tàu.

| Nhóm | Dạng | Tỉ số của các lực | Quan trọng đối với |
|---|---|---|---|
| Reynolds | $\rho v L/\eta$ | quán tính so với độ nhớt | mọi dòng chảy có thành |
| Froude | $v^{2}/(gL)$ | quán tính so với trọng lực | mặt thoáng, đi bộ |
| Mach | $v/c$ | quán tính so với sự nén | dòng khí nhanh |
| Weber | $\rho v^{2} L/\gamma_\mathrm{s}$ | quán tính so với sức căng bề mặt | giọt, gợn sóng, mô hình nhỏ |

::: check chk:smy-model-tests
1. Một mô hình của một con tàu với $\lambda = 16$ được kéo trong một bể. Con tàu chạy ở 8,0 m/s. Hãy tìm tốc độ của mô hình.
2. Vì sao mô hình và con tàu của @ex:smy-froude-method có thể dùng chung một giá trị của $C_\mathrm{R}$ nhưng không dùng chung một giá trị của $C_\mathrm{F}$?
3. Hãy tìm $C_\mathrm{F}$ của @eq:smy-ittc tại $\mathrm{Re} = 10^{8}$.
:::

---
title: Những quan niệm sai về mômen động lượng
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/06-amo-misconceptions.md
source_hash: "ac90b0e7"
translator: agent
reviewed_by: ""
---

Mỗi khung dưới đây nêu một ý sai về mômen động lượng, và nói vì sao nó dễ được tin. Rồi khung chỉ tới mục giải quyết nó. Cuối mỗi khung là một phép thử nhanh bằng số.

::: misconception mis:amo-torque-to-spin (Vật đang quay cần mômen lực để tiếp tục quay)
Bánh xe được quay rồi chậm dần và dừng lại. Vì vậy chuyển động quay dường như cần một lực vặn đều đặn, như xe đẩy dường như cần một lực đẩy đều đặn. Nhiều sinh viên cũng nhầm lẫn lực với mômen lực [@rimoldini2005]. Thật ra, ma sát ở trục và lực cản của không khí gây ra một mômen lực ngược chiều quay. Khi không có mômen lực tổng hợp từ bên ngoài, $L$ không đổi, như phần mở đầu của chương và @sec:amo-angular-momentum cho thấy. Thử nhanh: một bánh xe có $I = \qty{0.40}{kg m^2}$ quay với \qty{5.0}{rad/s} trên một trục không ma sát. Tìm $L$, và mômen lực cần để giữ cho bánh xe quay trong một phút.
:::

::: misconception mis:amo-rigid-only (Mômen động lượng chỉ được bảo toàn với vật rắn)
Công thức $L = I\omega$ cần một giá trị của $I$, và vật rắn giữ nguyên $I$. Vì vậy định luật dường như chỉ đúng khi hình dạng giữ nguyên. Thật ra, @eq:amo-conservation đúng cho mọi vật không chịu mômen lực tổng hợp từ bên ngoài, kể cả khi hình dạng của vật thay đổi. Khi đó $I$ thay đổi, và $\omega$ thay đổi theo chiều ngược lại. Vận động viên trượt băng, vận động viên nhảy cầu và con mèo ở @sec:amo-conservation đều thay đổi hình dạng. Thử nhanh: một ngôi sao quay một vòng trong 30 ngày. Ngôi sao co lại tới khi bán kính chỉ còn 1/100, với cùng khối lượng và hình dạng, nên $I$ của nó chỉ còn 1/10 000. Tìm thời gian quay một vòng.
:::

::: misconception mis:amo-k-conserved (Khi mômen động lượng được bảo toàn thì động năng cũng được bảo toàn)
Cả hai đại lượng đều phụ thuộc vào $I$ và $\omega$, và cả hai đều không đổi trong nhiều bài toán. Vì vậy dường như cái này suy ra cái kia. Thật ra, theo @eq:amo-krot, $K_\text{rot} = L^2/(2I)$, nên với cùng $L$, $I$ nhỏ hơn cho năng lượng lớn hơn. Cơ bắp hoặc một va chạm cung cấp hoặc lấy đi phần chênh lệch (@sec:amo-spin-energy). Thử nhanh: hai bánh xe đều có $L = \qty{6.0}{kg m^2/s}$, một bánh có $I = \qty{0.50}{kg m^2}$ và bánh kia có $I = \qty{2.0}{kg m^2}$. Tìm $K_\text{rot}$ của mỗi bánh.
:::

::: misconception mis:amo-line-no-l (Vật chuyển động thẳng không có mômen động lượng)
Mômen động lượng nghe như gắn với chuyển động quay, mà vật đi trên đường thẳng thì không quay. Thật ra, vật có $L = m v r_\perp$ đối với mọi điểm nằm ngoài đường thẳng mà nó đi theo (@sec:amo-angular-momentum). Khi không có hợp lực, $m$, $v$ và $r_\perp$ không đổi, nên $L$ không đổi trên suốt đường thẳng. Chỉ đối với một điểm nằm trên đường thẳng, $L$ mới bằng không. Thử nhanh: một viên đạn nhỏ \qty{2.0}{g} bay với tốc độ \qty{150}{m/s}, vuông góc với một cánh cửa, và đập vào cửa ở chỗ cách bản lề \qty{0.80}{m}. Tìm $L$ của viên đạn đối với trục của bản lề.
:::

---
title: Lực Magnus
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/03-kck-magnus.md
source_hash: "6cac8d33"
translator: agent
reviewed_by: ""
---

Lực cản của @sec:kck-drag hướng ngược chiều chuyển động. Nó làm chậm một quả bóng, nhưng nó không thể làm quả bóng rẽ sang bên. Một quả bóng xoáy còn chịu một lực vuông góc với đường đi của nó. Lực này làm một cú sút phạt đi vòng qua hàng rào, và trong mục này chúng ta tìm độ lớn, hướng của nó và đường cong mà nó tạo ra.

## Một quả bóng xoáy làm không khí đổi hướng

Hãy hình dung một quả bóng chuyển động sang phải và xoáy, nhìn từ bên cạnh, như trong @fig:kck-magnus-flow. Trong hệ quy chiếu của quả bóng, không khí chảy qua nó từ phải sang trái. Quả bóng có xoáy ngược: mặt trên của nó chuyển động sang trái, cùng chiều với không khí, và mặt dưới của nó chuyển động sang phải, ngược chiều với không khí.

Bề mặt kéo lớp biên theo nó. Ở mặt trên, nơi bề mặt và không khí chuyển động cùng chiều, lớp biên bám trên quả bóng lâu hơn và rời nó xa hơn về phía sau. Ở mặt dưới, nơi chúng chuyển động ngược chiều nhau, lớp biên rời sớm hơn. Vì vậy vùng xoáy phía sau quả bóng không thẳng về phía sau: nó bị lệch xuống. Quả bóng đẩy không khí của vùng xoáy xuống. Theo định luật thứ ba của Newton, không khí đẩy quả bóng lên. Lực đẩy ngang này lên một quả bóng xoáy là **lực Magnus**, mang tên Gustav Magnus, người đã đo nó trên một hình trụ quay trong một dòng không khí và công bố kết quả của mình năm 1853 [@magnus1853].

::: figure fig:kck-magnus-flow {fig=b1-01-magnus-flow width=0.8}
Một quả bóng có xoáy ngược trong một dòng không khí, trong hệ quy chiếu của quả bóng, được vẽ, không phải tính toán. Quả bóng chuyển động sang phải, nên không khí chảy qua nó sang trái. Mặt trên chuyển động cùng chiều với không khí, và dòng chảy bám trên nó lâu hơn; mặt dưới chuyển động ngược chiều với không khí, và dòng chảy rời nó sớm hơn. Vùng xoáy phía sau bị lệch xuống, và lực $\vec F_\mathrm{M}$ lên quả bóng hướng lên.
:::

## Độ lớn và hướng

Lực Magnus có cùng dạng với lực cản, với một hệ số mới. Tỉ số của tốc độ của bề mặt với tốc độ của quả bóng đo quả bóng xoáy nhanh thế nào. Một quả bóng bán kính $r$ quay với tốc độ góc $\omega$ có **tham số quay**
$$ S = \frac{r\omega}{v} . $$ {#eq:kck-spin-parameter}
Tham số quay không có đơn vị. $S = 0$ là một quả bóng không xoáy, và ở $S = 1$ bề mặt ở một bên không chuyển động so với không khí.

::: model mod:kck-magnus (Lực Magnus)
Một quả bóng có diện tích tiết diện $A$ chuyển động trong không khí đứng yên với vận tốc $\vec v$ và quay với vận tốc góc $\vec\omega$. Ngoài lực cản, không khí đẩy lên nó với lực
$$ \vec F_\mathrm{M} = \tfrac12 \rho C_\mathrm{L} A v^2 \, (\hat\omega \times \hat v) , $$ {#eq:kck-magnus}
trong đó $\hat\omega$ và $\hat v$ là các vectơ đơn vị dọc theo $\vec\omega$ và $\vec v$. **Hệ số nâng** $C_\mathrm{L}$ là một số phụ thuộc vào tham số quay $S$, vào số Reynolds và vào bề mặt của quả bóng. Nó bằng không ở $S = 0$ và tăng theo $S$. Khi trục quay vuông góc với vận tốc, $|\hat\omega \times \hat v| = 1$; ở góc $\psi$, độ lớn là $\sin\psi$. Mô hình giả thiết một dòng chảy dừng và một quả bóng có xoáy và tốc độ thay đổi chậm so với thời gian không khí đi qua nó.
:::

Tích có hướng cho hướng của lực. Lực vuông góc với cả vận tốc lẫn trục quay, và nó hướng về phía mà mặt trước của quả bóng quay tới. @fig:kck-spin-directions cho thấy ba trường hợp. Xoáy ngược nâng quả bóng lên, xoáy xuôi đẩy nó xuống, và xoáy quanh một trục thẳng đứng đẩy nó sang một bên.

::: figure fig:kck-spin-directions {fig=b1-01-spin-directions width=1}
Hướng $\hat\omega \times \hat v$ của lực Magnus với ba kiểu xoáy. (a) Xoáy ngược, nhìn từ bên cạnh: lực hướng lên. (b) Xoáy xuôi, nhìn từ bên cạnh: lực hướng xuống. (c) Xoáy quanh một trục thẳng đứng, nhìn từ trên xuống, ngược chiều kim đồng hồ: lực hướng sang bên trái của chuyển động. Trong mỗi hình, trục quay hướng ra khỏi trang hoặc vào trong trang.
:::

Với một quả bóng đá, hệ số nâng lấy từ các thí nghiệm trong ống khí động. Asai và các đồng nghiệp đã đo lực ngang lên các quả bóng đá xoáy [@asai2007]. Hệ số tăng theo $S$. Nó khoảng 0,1 ở $S = 0{,}1$. Với một quả bóng đang bay có $S$ gần 0,18, họ ước tính khoảng 0,25. Chúng ta lấy $C_\mathrm{L} = 0{,}25$ làm giá trị mô hình cho một cú sút phạt có $S$ gần 0,2. Bài thực hành của chương này đo $C_\mathrm{L}$ cho một quả bóng nhẹ.

::: example ex:kck-spin (Độ xoáy của một cú sút phạt)
Một quả bóng đá bán kính $r = \qty{0.11}{m}$ rời chân ở $\qty{25}{m/s}$ và quay 8 vòng một giây quanh một trục thẳng đứng. Tìm tham số quay, lực Magnus với $C_\mathrm{L} = 0{,}25$, và tỉ số của nó với trọng lượng.

Tốc độ góc là $\omega = 2\pi \times \qty{8}{s^{-1}} = \qty{50.3}{rad/s}$, nên
$$ S = \frac{r\omega}{v} = \frac{\qty{0.11}{m} \times \qty{50.3}{rad/s}}{\qty{25}{m/s}} = 0.221 . $$
Với $A = \qty{0.0380}{m^2}$, @eq:kck-magnus cho
$$ F_\mathrm{M} = \tfrac12 \times \qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2} \times (\qty{25}{m/s})^2 = \qty{3.56}{N} . $$
Trọng lượng là $\qty{0.43}{kg} \times \const{g} = \qty{4.22}{N}$, nên lực ngang bằng 0,84 lần trọng lượng. Lực hướng về phía mà mặt trước của quả bóng quay tới, theo quy tắc của @fig:kck-spin-directions (c).
:::

## Một lực làm rẽ nhưng không làm chậm

Lực Magnus vuông góc với vận tốc. Chỉ một điều này quyết định hình dạng của đường cong.

::: derivation der:kck-no-work (Một lực vuông góc với vận tốc giữ nguyên tốc độ)
Công suất của một lực $\vec F$ lên một vật có vận tốc $\vec v$ là $P = \vec F \cdot \vec v$. Với lực Magnus, $\hat\omega \times \hat v$ vuông góc với $\hat v$, nên $\vec F_\mathrm{M} \cdot \vec v = 0$. Lực không sinh công, và động năng $\tfrac12 m v^2$ không thay đổi. Tốc độ giữ không đổi, và chỉ hướng của vận tốc quay đi.

Một lực có độ lớn không đổi vuông góc với vận tốc, trong một mặt phẳng cố định, cho chuyển động trên một đường tròn với tốc độ không đổi. Độ lớn của nó là $m v^2/R$, như với mọi chuyển động tròn, nên
$$ R = \frac{m v^2}{F_\mathrm{M}} = \frac{m v^2}{\tfrac12 \rho C_\mathrm{L} A v^2} = \frac{2m}{\rho C_\mathrm{L} A} . $$ {#eq:kck-curve-radius}
:::

Bán kính này đúng với các điều kiện sau: một $C_\mathrm{L}$ không đổi, một trục quay vuông góc với mặt phẳng của chỗ rẽ, và không có lực nào khác trong mặt phẳng đó. Với một cú sút có trục quay thẳng đứng trên một đường gần như nằm ngang, trọng lực tác dụng ra ngoài mặt phẳng của chỗ rẽ, và lực cản chỉ làm chậm quả bóng. Tốc độ bị triệt tiêu khỏi @eq:kck-curve-radius. Vì vậy với một $C_\mathrm{L}$ không đổi, bán kính không thay đổi khi lực cản làm chậm quả bóng.

Bán kính có dạng của độ dài cản trong @eq:kck-drag-length với $C_\mathrm{L}$ thay cho $C_\mathrm{D}$: $R = L_\mathrm{D}\, C_\mathrm{D}/C_\mathrm{L}$. Với một quả bóng đá có $C_\mathrm{D} = C_\mathrm{L} = 0{,}25$, hai độ dài bằng nhau.

Quả bóng dịch sang bên bao xa? Lấy điểm xuất phát ở gốc toạ độ, chuyển động dọc theo $x$, với tâm của đường tròn ở $(0, R)$.

::: derivation der:kck-shift (Độ dịch ngang trên một đường tròn)
Đường tròn là $x^2 + (y - R)^2 = R^2$. Trên phần gần điểm xuất phát, $y = R - \sqrt{R^2 - x^2}$. Nhân và chia cho $R + \sqrt{R^2 - x^2}$:
$$ y = \frac{x^2}{R + \sqrt{R^2 - x^2}} . $$
Với $0 \le x \le R$, $\sqrt{R^2 - x^2} \le R$, và $\sqrt{R^2 - x^2} \ge R - x^2/R$, vì $(R - x^2/R)^2 = R^2 - x^2 - x^2(1 - x^2/R^2) \le R^2 - x^2$. Vậy
$$ \frac{x^2}{2R} \le y \le \frac{x^2}{2R}\,\frac{1}{1 - x^2/(2R^2)} . $$
Với $x$ nhỏ hơn nhiều so với $R$, cả hai cận đều gần bằng
$$ y \approx \frac{x^2}{2R} . $$ {#eq:kck-shift}
:::

Parabol của @eq:kck-shift nằm thấp hơn đường tròn một chút. Sai số tương đối nhỏ hơn $x^2/(2R^2)$ chia cho $1 - x^2/(2R^2)$, tức là dưới 6 phần trăm với $x < R/3$.

::: example ex:kck-curve-radius (Một cú sút phạt cong bao nhiêu)
Với quả bóng đá của @ex:kck-spin, với $C_\mathrm{L} = 0{,}25$, tìm bán kính của đường cong và độ dịch ngang ở hàng rào, cách $\qty{9.15}{m}$, và ở khung thành, cách $\qty{25}{m}$.

Theo @eq:kck-curve-radius,
$$ R = \frac{2 \times \qty{0.43}{kg}}{\qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2}} = \qty{75.4}{m} . $$
Ở hàng rào, @eq:kck-shift cho $y = (\qty{9.15}{m})^2/(2 \times \qty{75.4}{m}) = \qty{0.555}{m}$. Ở khung thành nó cho $y = \qty{4.14}{m}$, và đường tròn cho $\qty{4.26}{m}$. Quả bóng dịch sang bên ít ở hàng rào và hơn một nửa chiều rộng của khung thành, $\qty{7.32}{m}$ [@ifab2026], ở vạch cầu môn, vì độ dịch tăng theo bình phương của quãng đường. Một cú sút nhắm khoảng $\qty{4}{m}$ ra ngoài mục tiêu sẽ cong trở lại vào mục tiêu.
:::

@fig:kck-curve so sánh đường tròn và parabol với $C_\mathrm{L} = 0{,}15$, $0{,}25$ và $0{,}35$. Với $C_\mathrm{L} = 0{,}25$, quả bóng đã quay đi một góc $x/R = \qty{0.33}{rad}$, tức là $\qty{19}{°}$, khi tới vạch cầu môn.

::: figure fig:kck-curve {fig=b1-01-curve width=0.9 interactive=kck-magnus}
Một quả bóng đá nhìn từ trên xuống, xuất phát dọc theo trục $x$, với $C_\mathrm{L} = 0{,}15$, $0{,}25$ và $0{,}35$, với các bán kính của @eq:kck-curve-radius. Các đường cong nét liền là các đường tròn, và các đường cong nét đứt là các parabol $y = x^2/(2R)$. Các đường thẳng đứng đánh dấu hàng rào ở $\qty{9.15}{m}$ và vạch cầu môn ở $\qty{25}{m}$. Trong hình động, các thanh trượt đặt hệ số nâng và độ nghiêng của trục quay, và mũi tên lực cùng đường đi nhìn từ trên xuống thay đổi.
:::

Điều này trả lời câu hỏi Dự đoán. Nhìn từ trên xuống, quả bóng quay ngược chiều kim đồng hồ, nên $\vec\omega$ hướng lên. Quả bóng chuyển động lên trang, và $\hat\omega \times \hat v$ hướng sang trái. Quả bóng đi theo đường A. Ở tốc độ gấp đôi với cùng độ xoáy, $S$ chỉ lớn bằng một nửa. Asai và các đồng nghiệp thấy rằng ở một độ xoáy cố định, hệ số lực ngang giảm khi tốc độ tăng [@asai2007]. Vậy $C_\mathrm{L}$ nhỏ hơn, bán kính lớn hơn, và quả bóng cong sang trái trên một cung rộng hơn.

## Hiệu ứng Magnus ngược

Mô hình nói rằng $C_\mathrm{L}$ dương mỗi khi quả bóng xoáy. Điều này không phải luôn đúng. Gần khủng hoảng lực cản, ở một độ xoáy thấp, một quả bóng nhẵn có thể bị đẩy theo hướng ngược lại. Ở phía mà bề mặt chuyển động ngược chiều không khí, tốc độ của bề mặt so với không khí lớn hơn. Ở đó lớp biên chuyển sang chảy rối trước và bám trên quả bóng lâu hơn. Khi đó vùng xoáy phía sau bị lệch theo hướng kia, và lực cũng vậy. Kim và các đồng nghiệp đã đo hiệu ứng Magnus ngược này trên một quả cầu quay trong một ống khí động và tìm ra các điều kiện tốc độ và độ xoáy mà ở đó nó xảy ra [@kim2014]. Ngoài các điều kiện đó, ở các độ xoáy cao hơn của một cú sút phạt cuộn, lực có hướng của @eq:kck-magnus.

::: check chk:kck-magnus
1. Một quả bóng tennis chuyển động sang phải với xoáy xuôi. Mặt trên của nó chuyển động về phía trước. Lực Magnus có hướng nào?
2. Một quả bóng có $C_\mathrm{L} = 0{,}25$ và độ dài cản $\qty{40}{m}$ với $C_\mathrm{D} = 0{,}5$. Tìm bán kính đường cong của nó.
3. Một quả bóng cong trên một đường tròn bán kính $\qty{60}{m}$. Sau $\qty{12}{m}$ nó đã dịch sang bên bao xa?
:::

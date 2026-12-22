---
title: Số Reynolds
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/02-smy-reynolds.md
source_hash: "62d2f7cb"
translator: agent:f1
reviewed_by: ""
---

Chương 5 đã tìm nhóm $\rho v D/\eta$ cho một quả cầu. Cùng nhóm đó áp dụng cho mọi vật trong một chất lưu, với một độ dài bất kì của vật thay cho $D$. Với một vật có chiều dài $L$ chuyển động với tốc độ $v$ trong một chất lưu có khối lượng riêng $\rho$ và độ nhớt $\eta$, **số Reynolds** là
$$ \mathrm{Re} = \frac{\rho v L}{\eta} = \frac{v L}{\nu} , \qquad \nu = \frac{\eta}{\rho} . $$ {#eq:smy-re}
Tỉ số $\nu$ là độ nhớt động học, có thứ nguyên $\mathsf{L}^{2}\mathsf{T}^{-1}$. Nó bằng $\qty{1.503e-5}{m^2/s}$ với không khí ở \qty{20}{°C}, $\qty{1.004e-6}{m^2/s}$ với nước ngọt ở \qty{20}{°C} và khoảng $\qty{1.19e-6}{m^2/s}$ với nước biển ở \qty{15}{°C}. Không khí có $\nu$ lớn hơn, nên với cùng một tốc độ và cùng một độ dài, $\mathrm{Re}$ của nó nhỏ hơn trong nước 15 lần.

## Số này so sánh những gì

Chất lưu sát một vật thay đổi tốc độ khoảng $v$ trên một độ dài khoảng $L$. Để tăng tốc một đơn vị thể tích chất lưu, cần một lực cỡ $\rho v^{2}/L$ trên mỗi đơn vị thể tích. Lực nhớt trên một đơn vị thể tích có cỡ $\eta v/L^{2}$. Tỉ số của hai lực là
$$ \frac{\rho v^{2}/L}{\eta v/L^{2}} = \frac{\rho v L}{\eta} = \mathrm{Re} . $$
Vậy $\mathrm{Re}$ là cỡ của tỉ số giữa lực quán tính và lực nhớt. Tỉ số này chỉ là một bậc độ lớn. Nó đúng khi vận tốc thay đổi trên chiều dài $L$ của vật. Gần bề mặt, trong một lớp mỏng, vận tốc thay đổi trên một độ dài ngắn hơn nhiều, và ở đó lực nhớt lớn với mọi giá trị $\mathrm{Re}$.

Với ý nghĩa này, hai giới hạn của @sec:bpi-drag trở thành hai quy tắc. Khi $\mathrm{Re} \ll 1$, độ nhớt thắng, và khối lượng riêng rời khỏi danh sách. Khi $\mathrm{Re} \gg 1$, quán tính thắng trong dòng chảy chính, và độ nhớt rời khỏi lực cản trong các khoảng mà $C_\mathrm{D}$ nằm ngang. Không quy tắc nào nói các khoảng nằm ngang bắt đầu và kết thúc ở đâu. Các thí nghiệm cho điều đó.

## Kiểu của dòng chảy

Số Reynolds xác định kiểu của dòng chảy, như định luật đồng dạng nói. @fig:smy-wakes cho thấy dòng chảy qua một hình trụ dài tại bốn giá trị của $\mathrm{Re}$. Ảnh chụp các dòng chảy này có trong tập ảnh của Van Dyke [@vandyke1982].

::: figure fig:smy-wakes {fig=f1-06-wakes width=1 interactive=smy-reynolds}
Dòng chảy qua một hình trụ dài, nhìn dọc theo trục của nó, tại bốn giá trị của số Reynolds. Đây là các hình phác của những kiểu mà ảnh chụp cho thấy, không phải các dòng chảy tính toán.
:::

- Khi $\mathrm{Re}$ nhỏ, các đường dòng khép lại phía sau hình trụ, và kiểu dòng chảy gần như giống nhau ở phía trước và phía sau.
- Khi $\mathrm{Re}$ lớn hơn, hai xoáy hình thành phía sau hình trụ và nằm yên ở đó. Vệt sau hình trụ là dừng khi dưới $\mathrm{Re} = 49$ [@williamson1996].
- Từ 49 đến khoảng 190, các xoáy lần lượt tách ra từ hai bên. Chúng tạo thành hai hàng xoáy trôi theo dòng chảy, một dãy xoáy [@williamson1996].
- Trên khoảng 190, các xoáy trở thành ba chiều, nhưng sự tách xoáy lần lượt vẫn tiếp tục. Từ khoảng $10^{3}$ đến $2 \times 10^{5}$, các lớp rời hai bên hình trụ trở nên rối ngay gần vật, và vệt phía sau chúng là rối [@williamson1996].

Các số 49 và 190 đúng với mọi hình trụ dài và nhẵn trong mọi chất lưu. Một sợi dây trong gió và một cái cột trong dòng sông có cùng một giá trị $\mathrm{Re}$ thì tách xoáy theo cùng một kiểu.

## Từ vi khuẩn đến tàu thủy

@fig:smy-re-ladder đặt tám vật chuyển động trên một trục $\mathrm{Re}$. Mỗi giá trị lấy từ @eq:smy-re với một độ dài, một tốc độ và $\nu$ của chất lưu. Các giá trị trải qua 14 lũy thừa của 10.

::: figure fig:smy-re-ladder {fig=f1-06-re-ladder width=1}
Số Reynolds của tám vật chuyển động, từ chiều dài của mỗi vật, một tốc độ thường gặp và độ nhớt động học của chất lưu của nó. Phần tô bóng là $\mathrm{Re} < 1$.
:::

Purcell gọi đầu bên trái của trục là "sự sống ở số Reynolds thấp" [@purcell1977]. Các giá trị thô của ông là $10^{-4}$ đến $10^{-5}$ với một vi sinh vật đang bơi và khoảng $10^{4}$ với một người bơi. Với chiều dài của cả cơ thể và tốc độ của một cuộc đua, người bơi ở gần $10^{6}$. Dù theo cách nào, hai bên sống trong hai thứ vật lí khác nhau, dù chúng bơi trong cùng một loại nước.

::: example ex:smy-bacterium (Một vi khuẩn ngừng bơi)
Một vi khuẩn, một quả cầu đường kính $D = \qty{2.0}{µm}$ có khối lượng riêng của nước, bơi với tốc độ $v = \qty{30}{µm/s}$ trong nước ở \qty{20}{°C}. Nó tắt động cơ của mình. Nó trôi được bao xa?

*Số Reynolds.* $\mathrm{Re} = vD/\nu = 3.0 \times 10^{-5} \times 2.0 \times 10^{-6}/(1.004 \times 10^{-6}) = 6.0 \times 10^{-5}$. Độ nhớt thắng, nên lực cản theo định luật Stokes, @eq:bpi-stokes.

*Thời gian.* Lực cản $3\pi\eta D v$ làm chậm khối lượng $m = \rho\pi D^{3}/6$. Tốc độ giảm theo $e^{-t/\tau}$ với $\tau = m/(3\pi\eta D) = \rho D^{2}/(18\eta)$. Vậy $\tau = 998 \times (2.0 \times 10^{-6})^{2}/(18 \times 1.002 \times 10^{-3}) = \qty{2.2e-7}{s}$.

*Quãng đường.* Quãng đường đến khi dừng là $v\tau = 3.0 \times 10^{-5} \times 2.2 \times 10^{-7} = \qty{6.6e-12}{m}$. Một nguyên tử có cỡ khoảng $10^{-10}$ m, lớn hơn 15 lần.

*Điều kiện.* Định luật Stokes đúng với một dòng chảy dừng. Ở đây tốc độ thay đổi trong thời gian $\tau$, còn dòng chảy thay đổi trong thời gian $D^{2}/\nu = \qty{4.0e-6}{s}$. Vì thế định luật dừng chỉ là một ước lượng, nhưng không hiệu chỉnh nào có thể làm quãng đường lớn bằng một nguyên tử.

*Ý nghĩa.* Với vi khuẩn, không có sự trôi theo đà. Chuyển động của nó dừng khi động cơ của nó dừng, và chỉ một lực đang tác dụng mới làm nó chuyển động.
:::

::: example ex:smy-same-air (Một mô hình máy bay trong cùng không khí)
Một máy bay nhẹ bay với tốc độ $v = \qty{50}{m/s}$. Một mô hình với $\lambda = 5$ được thử trong một hầm gió với không khí ở cùng áp suất và nhiệt độ. (a) Tìm tốc độ của mô hình để có cùng $\mathrm{Re}$. (b) So sánh lực tác dụng lên mô hình với lực tác dụng lên máy bay. (c) Tìm số Mach của mô hình, tốc độ của nó chia cho tốc độ âm thanh, $\qty{343.2}{m/s}$.

*Tốc độ.* Cùng $\nu$ và cùng $vL$ cho $v_\text{m} = \lambda v = \qty{250}{m/s}$.

*Lực.* Theo @eq:smy-force-ratio với $\rho = \rho_\text{m}$, $F/F_\text{m} = (v/v_\text{m})^{2}\lambda^{2} = (1/5)^{2} \times 25 = 1$. Mô hình nhỏ chịu toàn bộ lực của máy bay, và các giá đỡ của nó phải chịu được lực đó.

*Số Mach.* $\mathrm{Ma} = 250/343.2 = 0.73$. Máy bay bay ở $\mathrm{Ma} = 0.15$. Ở $\mathrm{Ma} = 0.73$, khối lượng riêng của không khí thay đổi dọc theo mô hình, và dòng chảy không đồng dạng.

*Ý nghĩa.* Cùng $\mathrm{Re}$ trong cùng không khí cần một tốc độ lớn hơn $\lambda$ lần, và điều đó đưa vào một nhóm mới. Vì thế các hầm gió cho máy bay dùng không khí ở áp suất cao hơn, làm tăng $\rho$, hoặc khí lạnh, làm giảm $\eta$. Cả hai cách đều làm tăng $\mathrm{Re}$ ở một tốc độ thấp hơn.
:::

::: check chk:smy-reynolds
1. Một chiếc thìa rộng 2 cm chuyển động với tốc độ 5 cm/s trong mật ong có $\nu = \qty{7e-3}{m^2/s}$. Tìm $\mathrm{Re}$. Lực nào thắng?
2. Một sợi dây đường kính 0,30 mm ở trong gió có tốc độ 5,0 m/s. Tìm $\mathrm{Re}$. Sợi dây có tạo ra một dãy xoáy không?
3. Vì sao tỉ số các lực trong $\mathrm{Re}$ chỉ là một bậc độ lớn?
:::

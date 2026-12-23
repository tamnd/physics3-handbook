---
title: Tiết diện tán xạ
source: content/Q1-modern-physics/06-nucleus/04-rth-cross-section.md
source_hash: "7bb0b1ce"
translator: agent
reviewed_by: ""
---

Mục 3 liên hệ góc lệch với tham số va chạm, nhưng không ai có thể nhắm hạt alpha vào đúng một hạt nhân. Tham số va chạm $\qty{15}{fm}$ nhỏ hơn kích thước nguyên tử mười nghìn lần. Chùm tia rơi lên lá kim loại một cách ngẫu nhiên, với đủ mọi tham số va chạm. Thứ mà máy đếm đo được là tỉ lệ hạt tới một góc cho trước. Ở đây ta chuyển quỹ đạo thành tỉ lệ ấy. Công cụ để làm việc đó là tiết diện tán xạ, tức diện tích mà mỗi hạt nhân bày ra trước chùm tia.

## Chùm tia, bia và số đếm

Một quỹ đạo cho một góc, còn thí nghiệm đếm rất nhiều hạt với đủ loại tham số va chạm. Chùm $N_\mathrm{in}$ hạt chiếu vào lá kim loại dày $t$, có $n$ hạt nhân trong mỗi đơn vị thể tích. Nhìn từ phía chùm tia, lá chứa $nt$ hạt nhân trên mỗi đơn vị diện tích. Hạt bị lệch một góc lớn hơn $\theta$ khi nó đi qua hạt nhân ở khoảng cách nhỏ hơn $b(\theta)$ cho bởi @eq:rth-impact. Vậy mỗi hạt nhân bày ra trước chùm tia một đĩa nhỏ diện tích $\pi b^2$. Hạt rơi vào một đĩa thì bị lệch quá $\theta$; hạt trượt khỏi mọi đĩa thì không. Phần diện tích lá bị các đĩa che phủ là $nt\pi b^2$, nên

$$
\frac{N(>\theta)}{N_\mathrm{in}} = nt\,\sigma(>\theta), \qquad \sigma(>\theta) = \pi b(\theta)^2.
$$ {#eq:rth-count}

Điều này đúng khi các đĩa không chồng lên nhau và mỗi hạt gặp nhiều nhất một đĩa, tức là khi $nt\sigma \ll 1$.

Diện tích $\sigma$ là **tiết diện tán xạ** của quá trình: diện tích mà một hạt bia bày ra trước chùm tia. Nó được định nghĩa qua số đếm, bằng số sự kiện trên mỗi hạt bia chia cho số hạt của chùm trên một đơn vị diện tích. Trong @eq:rth-count nó là diện tích một đĩa, nhưng định nghĩa không cần đến đĩa. Tiết diện tán xạ của hạt nhân có bậc $\qty{1e-28}{m^2}$, và đơn vị này được gọi là barn, $\qty{1}{b} = \qty{1e-28}{m^2} = \qty{100}{fm^2}$.

Với @eq:rth-impact, tiết diện tán xạ ứng với độ lệch lớn hơn $\theta$ là

$$
\sigma(>\theta) = \pi\left(\frac{d}{2}\right)^2\cot^2\frac{\theta}{2}.
$$ {#eq:rth-sigma-beyond}

::: example ex:rth-fraction-90 (Tỉ lệ hạt bị lá vàng hắt trở lại)
Hạt alpha $\qty{7.7}{MeV}$ chiếu vào lá vàng dày $\qty{0.4}{\micro m}$. Tỉ lệ hạt bị lệch quá $90°$ là bao nhiêu?

Theo @eq:rth-sigma-beyond với $\cot 45° = 1$, $\sigma(>90°) = \pi(d/2)^2 = \qty{685.7}{fm^2}$, tức $\qty{6.857}{b}$. Theo @eq:rth-number-density, $nt = \qty{5.907e28}{m^{-3}} \times \qty{4e-7}{m} = \qty{2.363e22}{m^{-2}}$. Vậy @eq:rth-count cho $nt\sigma = \qty{2.363e22}{m^{-2}} \times \qty{6.857e-28}{m^2} = 1{,}62 \times 10^{-5}$, tức một hạt trong 61 700 hạt. Với hạt alpha $\qty{5.0}{MeV}$, tỉ lệ này lớn gấp $(7{,}7/5{,}0)^2 = 2{,}37$ lần, tức một hạt trong 26 000. Theo tường thuật của Rutherford về các thí nghiệm năm 1909, với lá dày cỡ này tỉ lệ vào khoảng một trong 20 000 [@rutherford1911]. Hạt alpha trong các thí nghiệm ấy đến từ nhiều nguồn khác nhau và bị cửa sổ cùng lá kim loại làm chậm, nên năng lượng của chúng thấp hơn và trải rộng.
:::

## Vành tròn và hình nón

Số hạt lệch quá một góc không phải là thứ máy đếm ghi được. Màn đặt ở góc $\theta$ hứng các hạt bị lệch những góc nằm giữa $\theta$ và $\theta + \mathrm{d}\theta$. Những tham số va chạm nào đưa hạt tới đó?

Các hạt có tham số va chạm giữa $b$ và $b + \mathrm{d}b$ đi qua một vành tròn mỏng diện tích $\mathrm{d}\sigma = 2\pi b\,|\mathrm{d}b|$ quanh hạt nhân, @fig:rth-ring-cone. Chúng bay ra giữa $\theta$ và $\theta + \mathrm{d}\theta$, trên một hình nón mỏng quanh trục chùm tia. Độ lớn của một hình nón các hướng được đo bằng [[solid-angle]]: diện tích mà hình nón cắt ra trên mặt cầu bán kính đơn vị. Dải giữa $\theta$ và $\theta + \mathrm{d}\theta$ trên mặt cầu đơn vị có bán kính $\sin\theta$ và bề rộng $\mathrm{d}\theta$, nên

$$
\mathrm{d}\Omega = 2\pi\sin\theta\,\mathrm{d}\theta.
$$ {#eq:rth-solid-angle}

::: figure fig:rth-ring-cone {fig=q1-06-ring-cone width=1}
Vành tròn và hình nón. Các hạt đi qua vành tròn giữa $b$ và $b + \mathrm{d}b$ bay ra giữa hai góc $\theta$ và $\theta + \mathrm{d}\theta$. Trên mặt cầu bao quanh hạt nhân, chúng đi qua một dải có góc khối $\mathrm{d}\Omega = 2\pi\sin\theta\,\mathrm{d}\theta$. Tham số $b$ càng nhỏ thì góc $\theta$ càng lớn.
:::

Tỉ số giữa hai đại lượng này là tiết diện tán xạ trên một đơn vị góc khối, gọi là **tiết diện tán xạ vi phân**:

$$
\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{b}{\sin\theta}\left|\frac{\mathrm{d}b}{\mathrm{d}\theta}\right|.
$$ {#eq:rth-dsdo-general}

Công thức này đúng với mọi lực xuyên tâm mà ở đó mỗi góc ứng với đúng một tham số va chạm. Đại lượng này có đơn vị diện tích trên steradian, thường là barn trên steradian. Máy đếm diện tích $A$ đặt cách lá kim loại khoảng $r$, ở góc $\theta$, nhìn lá dưới góc khối $\Delta\Omega = A/r^2$. Theo lập luận dẫn tới @eq:rth-count, máy đếm được

$$
\Delta N = N_\mathrm{in}\,nt\,\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega}\,\Delta\Omega
$$ {#eq:rth-detector}

hạt, nếu máy đếm nhỏ và lá kim loại mỏng.

## Công thức Rutherford

Giờ hãy đưa quỹ đạo ở Mục 3 vào @eq:rth-dsdo-general.

::: derivation der:rth-rutherford (Công thức Rutherford)
Từ @eq:rth-impact, vì đạo hàm của $\cot x$ là $-1/\sin^2x$, ta có
$$
\frac{\mathrm{d}b}{\mathrm{d}\theta} = -\frac{d}{4}\,\frac{1}{\sin^2(\theta/2)}.
$$
Với $\sin\theta = 2\sin(\theta/2)\cos(\theta/2)$,
$$
\frac{b}{\sin\theta} = \frac{d}{2}\,\frac{\cos(\theta/2)}{\sin(\theta/2)}\,\frac{1}{2\sin(\theta/2)\cos(\theta/2)} = \frac{d}{4}\,\frac{1}{\sin^2(\theta/2)}.
$$
Tích của hai biểu thức này là @eq:rth-rutherford.
:::

::: theorem thm:rth-rutherford (Công thức Rutherford) {lean="none: the algebra of der:rth-rutherford is a target of the Lean list of Q1 that is not written yet"}
Các hạt điện tích $ze$, động năng $K$ bị hạt nhân điện tích $Ze$ đứng yên tán xạ. Nếu cả hai là điện tích điểm và lực Coulomb là lực duy nhất, tiết diện tán xạ vi phân là
$$
\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \left(\frac{d}{4}\right)^2\frac{1}{\sin^4(\theta/2)} = \left(\frac{zZe^2}{16\pi\varepsilon_0K}\right)^2\frac{1}{\sin^4(\theta/2)}.
$$ {#eq:rth-rutherford}
:::

Đây là định luật **tán xạ Rutherford**, tức sự tán xạ của hạt mang điện chỉ do lực Coulomb, không có lực nào khác. Định luật đưa ra ba dự đoán mà thí nghiệm có thể kiểm tra. Số đếm tăng theo bình phương điện tích hạt nhân, nên tính trên mỗi hạt nhân, vàng tán xạ nhiều gấp $(79/13)^2 = 37$ lần nhôm. Số đếm tỉ lệ nghịch với bình phương năng lượng. Và nó giảm theo góc như $1/\sin^4(\theta/2)$, @fig:rth-cross-section. Với hạt alpha $\qty{7.7}{MeV}$ trên vàng, $(d/4)^2 = \qty{0.5457}{b}$. Tiết diện tán xạ vi phân giảm từ 9457 b/sr ở $10°$ xuống 2,18 b/sr ở $90°$ và 0,546 b/sr ở $180°$. Từ $10°$ đến $180°$, nó giảm 17 000 lần. Mục 5 kiểm tra cả ba dự đoán bằng số đếm năm 1913.

::: figure fig:rth-cross-section {fig=q1-06-cross-section width=1 interactive=rutherford-curve}
Công thức Rutherford, @eq:rth-rutherford, cho hạt alpha $\qty{7.7}{MeV}$ trên vàng, vẽ theo thang logarit. Phần lớn hạt chỉ bị lệch những góc nhỏ. Đường cong thoải dần về phía $180°$, nơi nó bằng $(d/4)^2 = \qty{0.546}{b/sr}$.
:::

::: example ex:rth-ratio (Số đếm ở 30° và ở 120°)
Một máy đếm, giữ nguyên diện tích và khoảng cách tới lá vàng, lần lượt đếm ở $30°$ và ở $120°$. @eq:rth-rutherford dự đoán tỉ số hai số đếm bằng bao nhiêu?

Theo @eq:rth-detector, tỉ số hai số đếm bằng tỉ số hai tiết diện tán xạ vi phân. Mọi thứ trừ góc đều triệt tiêu:
$$
\frac{\Delta N(30°)}{\Delta N(120°)} = \frac{\sin^4 60°}{\sin^4 15°} = \frac{0.5625}{0.004487} = 125.4.
$$
Tỉ số này không phụ thuộc năng lượng, điện tích hay bề dày lá kim loại. Vì thế nó chỉ kiểm tra dạng của định luật, và Mục 5 so sánh nó với số đếm của Geiger và Marsden.
:::

## Góc nhỏ và các electron

Tiết diện tán xạ toàn phần, ứng với độ lệch một góc bất kì, bằng bao nhiêu? Cho $\theta$ tiến tới không trong @eq:rth-sigma-beyond. Khi đó $\cot(\theta/2)$ tăng không giới hạn, và $\sigma(>\theta)$ cũng vậy. Điện tích điểm làm lệch mọi hạt đi ngang qua, dù ở xa đến đâu, nên tiết diện tán xạ toàn phần là vô hạn. Điều này đúng với mọi lực giảm theo $1/r^2$.

Trong nguyên tử thật, các electron che chắn hạt nhân. Hạt đi bên ngoài nguyên tử, $b > R$, chỉ thấy một nguyên tử trung hoà và không bị lệch. Vậy công thức chỉ đúng khi $b$ nhỏ hơn hẳn $R$. Theo @eq:rth-impact, $b = R$ cho góc $\theta \approx d/R$, bằng $0{,}0106°$ với hạt alpha $\qty{7.7}{MeV}$ trên vàng. Dưới góc này công thức không còn đúng. Khi đó tiết diện tán xạ toàn phần của nguyên tử bị che chắn vào khoảng $\pi R^2$, tức diện tích của nguyên tử.

Lá kim loại đặt ra giới hạn thứ hai. @eq:rth-count cần $nt\sigma(>\theta) \ll 1$, để mỗi hạt bị nhiều nhất một hạt nhân làm lệch. Với lá vàng của Rutherford, $nt\sigma(>\theta)$ đạt 1 ở $\theta = 0{,}46°$. Dưới khoảng nửa độ, mọi hạt đều bị nhiều hạt nhân làm lệch, và các độ lệch nhỏ cộng dồn lại như ở Mục 1. Vì thế hình nón $0{,}87°$ mà Geiger đo được chủ yếu là hình nón của nhiều lần lệch Coulomb nhỏ do các hạt nhân gây ra, chứ không phải do các quả cầu Thomson. Trên vài độ, mỗi hạt gặp nhiều nhất một cú đẩy mạnh, và @eq:rth-rutherford nghiệm đúng.

Điều kiện cuối cùng liên quan đến sóng vật chất. Chương 11 cho thấy mỗi hạt có bước sóng $h/p$, bằng $\qty{5.2}{fm}$ với hạt alpha $\qty{7.7}{MeV}$. Bước sóng này nhỏ hơn $d$ sáu lần, nên quỹ đạo được xác định rõ. Với lực Coulomb giữa các điện tích điểm, cơ học lượng tử cho đúng công thức ấy, @eq:rth-rutherford. Đây là một lí do khiến phép tính cổ điển của Rutherford cho kết quả đúng.

Vậy @eq:rth-rutherford dựa trên sáu điều kiện. Các điện tích là điện tích điểm, và lực Coulomb là lực duy nhất. Hạt nhân đứng yên, hoặc ta dùng hệ khối tâm. Tốc độ nhỏ, góc lệch lớn hơn góc che chắn, và lá kim loại mỏng.

::: check chk:rth-cross-section
1. Chứng tỏ đơn vị của @eq:rth-rutherford là diện tích trên steradian. Vì sao steradian không được viết ra trong công thức?
2. Bạn tăng gấp đôi động năng của hạt alpha. Số đếm ở $90°$ thay đổi bao nhiêu lần? Tỉ lệ hạt lệch quá $90°$ thay đổi bao nhiêu lần?
3. Vì sao lá kim loại dùng cho thí nghiệm này phải mỏng?
:::

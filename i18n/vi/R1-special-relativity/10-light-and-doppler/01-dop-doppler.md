---
title: Hệ số Doppler dọc theo đường thẳng
source: content/R1-special-relativity/10-light-and-doppler/01-dop-doppler.md
source_hash: "0d30e30e"
translator: agent
reviewed_by: ""
---

Một nguồn sáng và một máy thu tiến lại gần nhau hoặc rời xa nhau dọc theo đường thẳng nối chúng. Trong hệ quy chiếu của mình, nguồn phát ánh sáng có tần số $f_0$. Mục này tìm tần số $f$ mà máy thu đo được, trước hết bằng cách đếm các đỉnh sóng, sau đó từ động lượng bốn chiều của một photon.

## Các đỉnh sóng như những tín hiệu

Một sóng ánh sáng là một chuỗi đỉnh sóng. Trong hệ quy chiếu của nguồn, cứ sau $T_0 = 1/f_0$ lại có một đỉnh rời đi. Hãy coi mỗi đỉnh là một tín hiệu. Chương 6 đã tìm khoảng thời gian giữa hai tín hiệu mà một nguồn gửi tới một máy thu trong khi hai bên rời xa nhau với tốc độ $\beta c$ (@der:twn-signal-rate). Các đỉnh tới cách nhau $\kappa T_0$, với $\kappa = \sqrt{(1 + \beta)/(1 - \beta)}$. Khi hai bên tiến lại gần nhau, các đỉnh tới cách nhau $T_0/\kappa$. Phép suy ra đó chỉ dùng sự giãn thời gian và thời gian truyền của mỗi tín hiệu. Vì vậy nó đúng cho các đỉnh sóng cũng như cho những xung vô tuyến gửi đi mỗi năm một lần.

Tần số là nghịch đảo của khoảng thời gian giữa hai đỉnh. Vậy máy thu đo được $f = f_0/\kappa$ khi hai bên rời xa nhau, và $f = \kappa f_0$ khi chúng tiến lại gần. Ta gộp hai trường hợp vào một công thức. Gọi $\beta c$ là tốc độ mà nguồn và máy thu tiến lại gần nhau, với $\beta < 0$ khi chúng rời xa nhau. Khi đó tỉ số của hai tần số là

$$
D = \frac{f}{f_0} = \sqrt{\frac{1 + \beta}{1 - \beta}} .
$$ {#eq:dop-factor}

Số $D$ là hệ số Doppler. Ánh sáng tiến lại gần có $D > 1$, và tần số của nó tăng. Ánh sáng lùi xa có $D < 1$, và tần số của nó giảm. Sự thay đổi tần số theo chuyển động của nguồn hay của máy thu như vậy là **hiệu ứng Doppler tương đối tính**.

Bước sóng thay đổi theo chiều ngược lại. Trong mỗi hệ quy chiếu, ánh sáng đi với tốc độ $c$, nên $\lambda = c/f$ và $\lambda_0 = c/f_0$. Tỉ số của chúng là

$$
\frac{\lambda}{\lambda_0} = \frac{f_0}{f} = \frac{1}{D} = \sqrt{\frac{1 - \beta}{1 + \beta}} .
$$ {#eq:dop-wavelength}

Trong hệ quy chiếu của mình, nguồn luôn phát bước sóng $\lambda_0$. Ánh sáng của một nguồn lùi xa tới nơi với bước sóng dài hơn, về phía đầu đỏ của quang phổ. Ánh sáng của một nguồn tiến lại gần tới nơi với bước sóng ngắn hơn, về phía đầu xanh.

Ngay từ đây có hai điều. Thứ nhất, hãy đổi chiều chuyển động. Một nguồn tiến lại gần với tốc độ $\beta c$ có hệ số $D(\beta)$, còn một nguồn lùi xa với cùng tốc độ có hệ số $D(-\beta)$. Tích của chúng là

$$
D(\beta)\,D(-\beta) = \sqrt{\frac{1 + \beta}{1 - \beta}} \sqrt{\frac{1 - \beta}{1 + \beta}} = 1 .
$$

Sự dịch chuyển trên đường đi xóa đúng sự dịch chuyển trên đường về. Thứ hai, trong @exr:lrt-doppler-rapidity bạn đã thấy $\gamma(1 + \beta) = e^\phi$, với $\phi$ là độ nhanh của @eq:lrt-rapidity. Tích đó chính là $D$, vì $\gamma(1 + \beta) = (1 + \beta)/\sqrt{(1 - \beta)(1 + \beta)} = \sqrt{(1 + \beta)/(1 - \beta)}$. Vậy $D = e^\phi$, và $\ln D$ là độ nhanh của máy thu đối với nguồn.

## Hệ số Doppler từ động lượng bốn chiều của photon

Ánh sáng cũng đến dưới dạng các photon. Photon không có khối lượng, nên năng lượng và động lượng của nó liên hệ với nhau bởi $E = pc$ (@eq:emc-relation với $m = 0$). Năng lượng của nó là $E = hf$, với $h$ là hằng số Planck, như tập Q1 sẽ chỉ ra. Phép chuyển hệ áp lên động lượng bốn chiều cho lại hệ số đó mà không cần đếm đỉnh sóng.

::: derivation der:dop-photon (Hệ số Doppler từ động lượng bốn chiều)
Cho nguồn đứng yên trong hệ quy chiếu $S$, và cho nó phát một photon theo trục $+x$. Trong $S$ photon có năng lượng $E_0 = hf_0$ và động lượng $p_x = E_0/c$, với $p_y = p_z = 0$. Động lượng bốn chiều của nó là

$$
P = \left( \frac{E_0}{c},\ \frac{E_0}{c},\ 0,\ 0 \right) .
$$

Cho máy thu đứng yên trong hệ quy chiếu $S'$, hệ này chuyển động dọc theo $x$ với tốc độ $\beta' c$ đối với $S$. Dòng thứ nhất của phép chuyển hệ (@eq:fvc-boost) cho năng lượng trong $S'$:

$$
\frac{E'}{c} = \gamma \left( \frac{E_0}{c} - \beta' p_x \right) = \gamma\,(1 - \beta')\,\frac{E_0}{c} .
$$

Khi $\beta' > 0$, máy thu chuyển động theo chiều $+x$, rời xa nguồn. Khi $\beta' < 0$, nó tiến về phía nguồn. Do đó tốc độ tiến lại gần của nó là $\beta c$ với $\beta = -\beta'$, và năng lượng mà nó đo được là

$$
E' = \gamma\,(1 + \beta)\,E_0 = \frac{1 + \beta}{\sqrt{(1 - \beta)(1 + \beta)}}\,E_0 = \sqrt{\frac{1 + \beta}{1 - \beta}}\,E_0 .
$$

Bước ở giữa viết $\gamma = 1/\sqrt{1 - \beta^2}$ thành $1/\sqrt{(1 - \beta)(1 + \beta)}$. Trong $S'$ photon có $E' = hf$, nên $f/f_0 = E'/E_0$, và đây chính là @eq:dop-factor.
:::

Hai con đường cho cùng một kết quả, và chúng phải như vậy. Việc đếm đỉnh sóng là chuyện của đồng hồ và thời gian truyền. Năng lượng của một photon là một thành phần của một vectơ bốn chiều. Cả hai đều thay đổi theo hệ số $D$, và @eq:dop-factor đúng cho mọi loại ánh sáng, từ sóng vô tuyến tới tia gamma.

## Ánh sáng không phải là âm thanh

Âm thanh cũng đổi cao độ khi có chuyển động, nhưng sự dịch chuyển của nó không chỉ phụ thuộc vào tốc độ tiến lại gần. Âm thanh truyền trong không khí, và không khí có hệ quy chiếu riêng của nó. Gọi $c_\mathrm{s}$ là tốc độ âm thanh và $\beta_\mathrm{s} = v/c_\mathrm{s}$. Một nguồn tiến về phía một người nghe đứng yên trong không khí cho hệ số $1/(1 - \beta_\mathrm{s})$: mỗi đỉnh sóng rời đi từ một điểm gần người nghe hơn. Một người nghe tiến về phía một nguồn đứng yên trong không khí thấy hệ số $1 + \beta_\mathrm{s}$: người đó gặp các đỉnh sóng sớm hơn. Với $\beta_\mathrm{s} = 0{,}5$, hai hệ số này là 2 và 1,5. Hai trường hợp có cùng tốc độ tiến lại gần nhưng có sự dịch chuyển khác nhau. Vì vậy, khi đã biết tốc độ, sự dịch chuyển cho biết nguồn hay người nghe chuyển động trong không khí.

Ánh sáng không có không khí. Theo tiên đề thứ nhất, không thí nghiệm nào phân biệt được nguồn hay máy thu đang chuyển động. Vì vậy sự dịch chuyển của ánh sáng chỉ có thể phụ thuộc vào tốc độ mà hai bên tiến lại gần nhau. @eq:dop-factor là một hàm của tốc độ đó và không của gì khác. Nó cũng là trung bình nhân của hai hệ số của âm thanh, với $\beta$ thay cho $\beta_\mathrm{s}$:

$$
\sqrt{\frac{1}{1 - \beta} \times (1 + \beta)} = \sqrt{\frac{1 + \beta}{1 - \beta}} .
$$

Ở tốc độ thấp, ba hệ số trùng nhau tới bậc nhất. Hãy khai triển chúng theo lũy thừa của $\beta$. Với nguồn chuyển động, $1/(1 - \beta) = 1 + \beta + \beta^2 + \dots$, còn với người nghe chuyển động, hệ số là $1 + \beta$. Với ánh sáng, viết $D = (1 + \beta)(1 - \beta^2)^{-1/2}$ và dùng $(1 - x)^{-1/2} = 1 + x/2 + \dots$:

$$
D = (1 + \beta)\left( 1 + \frac{\beta^2}{2} + \dots \right) = 1 + \beta + \frac{\beta^2}{2} + \dots
$$ {#eq:dop-series}

Các số hạng bậc nhất như nhau, đều là $1 + \beta$. Chúng khác nhau ở bậc hai, và ở đó ánh sáng nằm giữa hai trường hợp của âm thanh. @fig:dop-factor vẽ ba đường cong trên toàn bộ khoảng tốc độ.

::: figure fig:dop-factor {fig=r1-10-factor width=1}
Hệ số Doppler $D = f/f_0$ theo tốc độ tiến lại gần $\beta$, với $D$ trên thang logarit; $\beta$ âm nghĩa là nguồn và máy thu rời xa nhau. Đường liền là ánh sáng, @eq:dop-factor. Đường gạch là âm thanh từ một nguồn chuyển động trong không khí, $1/(1 - \beta)$. Đường chấm là âm thanh mà một người nghe chuyển động trong không khí nghe được, $1 + \beta$. Với âm thanh, $\beta$ là tốc độ chia cho tốc độ âm thanh. Gần $\beta = 0$, ba đường cong chạm nhau. Trên thang logarit, đường cong của ánh sáng đối xứng: $D(-\beta) = 1/D(\beta)$.
:::

::: example ex:dop-factor-06 (Một nguồn ở $0{,}6c$, tiến lại và lùi xa)
*Bài toán.* Một nguồn phát vạch đỏ của hydro ở \qty{656.3}{nm}. Hãy tìm hệ số Doppler và bước sóng thu được khi nguồn tiến lại gần với tốc độ $0{,}6c$ và khi nó lùi xa với tốc độ $0{,}6c$. So sánh với âm thanh ở cùng tỉ số tốc độ.

*Lời giải.* Trước hết, nguồn tiến lại gần. Theo @eq:dop-factor, với $\beta = 0{,}6$,

$$
D = \sqrt{\frac{1.6}{0.4}} = \sqrt{4} = 2 .
$$

Tần số tăng gấp đôi, và theo @eq:dop-wavelength bước sóng giảm một nửa, còn \qty{328.2}{nm}, trong vùng tử ngoại. Bây giờ nguồn lùi xa, với $\beta = -0{,}6$:

$$
D = \sqrt{\frac{0.4}{1.6}} = \frac{1}{2} .
$$

Bước sóng tăng gấp đôi, thành \qty{1312.6}{nm}, trong vùng hồng ngoại. Mắt không nhìn thấy vạch nào trong hai vạch đó.

Với âm thanh và $\beta_\mathrm{s} = 0{,}6$, một nguồn tiến lại gần cho $1/0{,}4 = 2{,}5$, và một người nghe tiến lại gần thấy $1{,}6$. Một nguồn lùi xa cho $1/1{,}6 = 0{,}625$, và một người nghe lùi xa thấy $0{,}4$.

*Kiểm tra.* Hai hệ số của ánh sáng nhân với nhau được $2 \times 0{,}5 = 1$. Giá trị của chúng nằm giữa các giá trị của âm thanh: $2$ là trung bình nhân của $2{,}5$ và $1{,}6$, còn $0{,}5$ là trung bình nhân của $0{,}625$ và $0{,}4$.
:::

::: check chk:dop-doppler
1. Một nguồn lùi xa với tốc độ $0{,}8c$ và phát ánh sáng \qty{500}{nm} trong hệ quy chiếu của nó. Hãy tìm hệ số Doppler và bước sóng thu được.
2. Một vạch mà một ngôi sao phát ở \qty{500.0}{nm} tới bạn ở \qty{501.0}{nm}. Ngôi sao đang tiến lại gần hay lùi xa, và với tốc độ bao nhiêu?
3. Một người bạn nói rằng một nguồn tiến về phía bạn với tốc độ $0{,}5c$ và một máy thu tiến về phía một nguồn với tốc độ $0{,}5c$ phải cho những sự dịch chuyển khác nhau, như với âm thanh. Bạn trả lời thế nào?
:::

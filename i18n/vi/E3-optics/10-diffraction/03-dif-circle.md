---
title: Lỗ tròn
source: content/E3-optics/10-diffraction/03-dif-circle.md
source_hash: "55760b41"
translator: agent
reviewed_by: ""
---

Hãy nhìn một ngôi sao sáng qua một kính thiên văn tốt ở độ phóng đại cao. Bạn không thấy một điểm. Bạn thấy một đĩa nhỏ có một hay hai vòng mờ bao quanh, và kính thiên văn lớn hơn làm đĩa nhỏ hơn. George Airy tính ra ảnh này năm 1835 [@airy1835]. Chương 4 đã dùng hai kết quả của ảnh này. Vân tối thứ nhất nằm ở $1{,}22\lambda/D$, và kính hiển vi phân biệt được các điểm cách nhau $0{,}61\lambda/\mathrm{NA}$. Mục này suy ra cả hai, từ cùng tích phân như với khe.

## Ảnh nhiễu xạ Airy

Xét một lỗ tròn đường kính $D$, được chiếu vuông góc, và nhìn ở xa. Mỗi điểm của lỗ gửi một sóng con. Điểm xa nằm ở góc $\theta$ so với trục. Xoay hình vẽ để điểm này nằm sang bên, theo hướng $x$. Khi đó pha của sóng con chỉ phụ thuộc vào tọa độ $x'$, như với khe. Chia lỗ thành các dải vuông góc với $x$. Dải tại $x'$ có độ dài $2\sqrt{(D/2)^2 - x'^2}$. Nên lỗ đóng vai trò một khe rộng $D$ có các dải dài hơn ở giữa và ngắn hơn ở mép. Trường là
$$ E(\theta) = C\int_{-D/2}^{D/2} 2\sqrt{(D/2)^2 - x'^2}\;e^{ikx'\sin\theta}\,\mathrm{d}x' . $$
Tích phân này không có đáp số viết bằng sin và cos. Đáp số là hàm Bessel $J_1$ bậc một, được định nghĩa và lập bảng ở math3:N23. Ở phía thẳng trước, tích phân bằng diện tích của lỗ, còn theo các hướng khác thì bằng diện tích này nhân với $2J_1(u)/u$. Độ rọi năng lượng là
$$ I = I_0\left[\frac{2J_1(u)}{u}\right]^2 , \qquad u = \frac{\pi D\sin\theta}{\lambda} . $$ {#eq:dif-airy}
Đây là **ảnh nhiễu xạ Airy**: một đĩa sáng ở giữa, gọi là đĩa Airy, có các vòng mờ bao quanh (@fig:dif-airy). Chương 8 đã gặp cùng hàm này trong độ rõ của vân do một nguồn tròn tạo ra (@eq:coh-disc).

::: figure fig:dif-airy {fig=e3-10-airy width=1}
Ảnh nhiễu xạ Airy, tính từ @eq:dif-airy. (a) Ảnh nhìn chính diện, tô bóng theo thang lôgarit để thấy các vòng. (b) Mặt cắt qua tâm theo $D\sin\theta/\lambda$, trên thang lôgarit, với ảnh nhiễu xạ của một khe rộng $D$ vẽ nét đứt. Các điểm không của lỗ nằm ở 1,22; 2,23 và 3,24, còn của khe ở 1, 2 và 3. Hai vòng đầu tiên đạt 0,0175 và 0,0042 của tâm.
:::

Các nghiệm của $J_1$ nằm ở $u = 3{,}832$; $7{,}016$ và $10{,}17$. Chia cho $\pi$, và các vân tối nằm ở $\sin\theta = 1{,}220$; 2,233 và $3{,}238$ lần $\lambda/D$. Vậy vân tối thứ nhất nằm ở
$$ \sin\theta_1 = 1.22\,\frac{\lambda}{D} . $$ {#eq:dif-airy-zero}
Khe rộng $D$ có điểm không thứ nhất ở $\lambda/D$. Lỗ tròn làm ánh sáng loe ra nhiều hơn một chút, vì các dải gần mép của lỗ ngắn. Lỗ đóng vai trò một khe hẹp hơn $D$ một chút. Các vòng cũng yếu hơn các vân sáng phụ của khe. Vòng thứ nhất đạt 1,75 phần trăm của tâm, và vòng thứ hai đạt 0,42 phần trăm. Đĩa nằm trong vân tối thứ nhất chứa 84 phần trăm ánh sáng.

Ảnh nhiễu xạ giải đáp câu đố ở đầu mục này. Bán kính của đĩa Airy tỉ lệ với $1/D$, nên kính thiên văn có đường kính gấp đôi cho đĩa nhỏ bằng một nửa. Ngôi sao ở xa đến mức đĩa thật của sao nhỏ hơn thế rất nhiều. Cái mà kính thiên văn cho thấy là đĩa Airy của chính lỗ của kính, chứ không phải ngôi sao.

## Tiêu chuẩn Rayleigh

Hai ngôi sao gần nhau trên bầu trời tạo ra hai ảnh nhiễu xạ Airy cạnh nhau. Ánh sáng của hai ngôi sao không kết hợp, nên các độ rọi năng lượng cộng lại, chứ không phải các trường. Hai ngôi sao có thể gần nhau đến đâu trước khi nhòe thành một? Năm 1879, Lord Rayleigh đưa ra một quy tắc [@rayleigh1879]. Hai điểm vừa đủ phân biệt được khi tâm của ảnh này rơi vào vân tối thứ nhất của ảnh kia. Với lỗ tròn, quy tắc này đặt hai điểm cách nhau góc
$$ \theta_\mathrm{R} = 1.22\,\frac{\lambda}{D} , $$ {#eq:dif-rayleigh}
đó là dạng mà Chương 4 đã dùng.

::: figure fig:dif-rayleigh {fig=e3-10-rayleigh width=1 interactive=dif-rayleigh}
Tổng độ rọi năng lượng của hai ngôi sao như nhau nhìn qua một lỗ tròn, dọc theo đường thẳng qua cả hai. Khoảng cách góc là (a) $1{,}5\theta_\mathrm{R}$, (b) $\theta_\mathrm{R}$ và (c) $0{,}6\theta_\mathrm{R}$. Các đường mảnh là hai ảnh nhiễu xạ Airy, và đường đậm là tổng của chúng. Tại $\theta_\mathrm{R}$, tổng lõm xuống còn 0,735 của các đỉnh ở giữa hai ngôi sao. Tại $0{,}6\theta_\mathrm{R}$, tổng chỉ có một đỉnh. Trong hình động, hãy đưa hai ngôi sao lại gần nhau và xem chỗ lõm đầy dần.
:::

Ở giới hạn Rayleigh, tổng của hai ảnh lõm xuống còn 0,735 của các đỉnh, ở chính giữa hai đỉnh (@fig:dif-rayleigh). Mắt nhận ra ngay chỗ lõm cỡ này. Người quan sát cẩn thận, hoặc máy ảnh cùng máy tính, có thể tách các ngôi sao gần nhau hơn $\theta_\mathrm{R}$ một chút. Vậy quy tắc này là một quy ước, nhưng là quy ước có ích, vì chỗ lõm biến mất không xa dưới giới hạn đó. Với Kính thiên văn Không gian Hubble, có $D = \qty{2.4}{m}$, ở \qty{550}{nm}, quy tắc cho $\theta_\mathrm{R} = 2{,}80 \times 10^{-7}$ rad, tức là $0{,}058''$.

::: example ex:dif-headlights (Hai đèn pha)
Ban đêm, một chiếc ô tô chạy về phía bạn trên con đường dài và thẳng. Hai đèn pha của xe cách nhau \qty{1.4}{m}. Đồng tử của mắt bạn rộng \qty{5.0}{mm} trong bóng tối. Lấy \qty{550}{nm} cho ánh sáng. Tìm khoảng cách lớn nhất mà nhiễu xạ còn cho bạn phân biệt được hai đèn.

*Ước lượng.* Chương 4 tìm được $46''$ với đồng tử \qty{3}{mm}, khoảng $2 \times 10^{-4}$ rad. Đồng tử rộng hơn thì tốt hơn, nên lấy khoảng $1{,}5 \times 10^{-4}$ rad. Khi đó \qty{1.4}{m} chắn góc này ở khoảng cách cỡ $1{,}4/(1{,}5 \times 10^{-4})$, tức là \qty{9}{km}.

*Lời giải.* @eq:dif-rayleigh cho
$$ \theta_\mathrm{R} = 1.22 \times \frac{550 \times 10^{-9}\,\mathrm{m}}{5.0 \times 10^{-3}\,\mathrm{m}} = 1.34 \times 10^{-4}\,\mathrm{rad} . $$
Ở khoảng cách $L$, hai đèn chắn góc $s/L$. Chúng còn phân biệt được khi $s/L \ge \theta_\mathrm{R}$, tức là tới
$$ L = \frac{s}{\theta_\mathrm{R}} = \frac{1.4\,\mathrm{m}}{1.34 \times 10^{-4}} = \qty{10.4}{km} . $$

*Kiểm tra.* Đáp số gần với ước lượng. Mắt thật kém hơn trong bóng tối. Thủy tinh thể và giác mạc làm nhòe ảnh qua đồng tử rộng nhiều hơn nhiễu xạ, và mắt phân biệt được khoảng $1'$, tức là $2{,}9 \times 10^{-4}$ rad. Điều đó cho khoảng \qty{4.8}{km}, nên trên đường, nhiễu xạ không phải là thứ giới hạn bạn.
:::

## Giới hạn của kính hiển vi

Kính hiển vi nhìn một điểm của vật nhỏ từ khoảng cách gần. Vật kính thu ánh sáng rời điểm đó trong một hình nón có nửa góc ở đỉnh $\alpha$. Khẩu độ số là $\mathrm{NA} = n\sin\alpha$, với $n$ là chiết suất giữa vật và thấu kính, như ở Chương 4. Thừa số 0,61 từ đâu ra? Cho ánh sáng đi ngược lại. Ánh sáng đi lại đúng đường cũ, nên một điểm của ảnh gửi ánh sáng ngược qua vật kính. Ánh sáng rời vật kính thành một sóng hội tụ vào mặt phẳng vật, trong cùng hình nón có nửa góc ở đỉnh $\alpha$.

Sóng hội tụ từ thấu kính tròn đường kính $D$ và tiêu cự $f$ tạo ra ảnh nhiễu xạ Airy trên mặt phẳng tiêu. Vân tối thứ nhất nằm ở góc $1{,}22\lambda/D$ nhìn từ thấu kính, tức là bán kính $1{,}22\lambda f/D$ trên mặt phẳng tiêu. Hình nón có $\tan\alpha = D/(2f)$, nên bán kính này bằng $0{,}61\lambda/\tan\alpha$. Với hình nón nhỏ, $\tan\alpha$ và $\sin\alpha$ gần bằng nhau. Vật kính tốt tuân theo điều kiện sin Abbe, và khi đó $\sin\alpha$ là dạng đúng ngay cả với hình nón rộng. Giữa vật và thấu kính, bước sóng là $\lambda/n$. Nên vân tối thứ nhất trên mặt phẳng vật có bán kính
$$ d_\mathrm{min} = \frac{0.61\,\lambda/n}{\sin\alpha} = \frac{0.61\,\lambda}{n\sin\alpha} = \frac{0.61\,\lambda}{\mathrm{NA}} . $$
Hai điểm của vật gần nhau hơn khoảng này có ảnh chồng lên nhau nhiều hơn mức tiêu chuẩn Rayleigh cho phép. Đây là giới hạn của @eq:opi-microscope-limit, và 0,61 là một nửa của 1,22.

::: check chk:dif-circle
1. Tìm góc của vân tối thứ nhất của kính thiên văn có $D = \qty{100}{mm}$ ở \qty{550}{nm}, tính bằng giây cung.
2. Vì sao lỗ tròn đường kính $D$ làm ánh sáng loe ra nhiều hơn một chút so với khe rộng $D$?
3. Thay kính thiên văn bằng một kính có đường kính gấp ba. Góc của vân tối thứ nhất và công suất thu được từ một ngôi sao thay đổi thế nào?
4. Tìm giới hạn $0{,}61\lambda/\mathrm{NA}$ của vật kính dầu có $\mathrm{NA} = 1{,}40$ trong ánh sáng \qty{500}{nm}.
:::

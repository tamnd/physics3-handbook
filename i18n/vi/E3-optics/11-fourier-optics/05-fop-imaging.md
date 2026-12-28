---
title: Tạo ảnh như một phép lọc
source: content/E3-optics/11-fourier-optics/05-fop-imaging.md
source_hash: "393ac9c2"
translator: agent
reviewed_by: ""
---

Vì sao kính hiển vi không thể cho thấy chi tiết mịn hơn nhiều so với nửa bước sóng, dù thị kính mạnh tới đâu? Chương 4 đã tìm ra giới hạn này từ đĩa Airy của mỗi điểm (@sec:opi-resolution). Abbe thấy cùng giới hạn đó từ phía biến đổi Fourier. Thấu kính nào cũng chỉ hứng được một phần ánh sáng mà vật phát ra. Vì thế vành thấu kính đóng vai một lỗ trong mặt phẳng Fourier. Mục này theo ý của Abbe trong kính hiển vi, rồi trong máy ảnh.

## Kính hiển vi của Abbe

Đặt cách tử chu kì $d$ dưới kính hiển vi, và chiếu nó bằng sóng phẳng dọc theo trục. Cách tử gửi ánh sáng vào các bậc. Trong môi trường chiết suất $n$, bậc $m$ đi ra theo góc $\theta$ với
$$ n\sin\theta = \frac{m\lambda}{d} , $$
trong đó $\lambda$ là bước sóng trong chân không. Trong không khí, đây là @eq:fop-angle với $f_x = m/d$. Vật kính thu nhận một nón ánh sáng có nửa góc ở đỉnh $\alpha$. Vậy vật kính hứng các bậc có $n|\sin\theta| \le n\sin\alpha$, và $n\sin\alpha$ là khẩu độ số $\mathrm{NA}$ của @eq:opi-na. Các bậc được hứng gặp nhau trong mặt phẳng tiêu sau của vật kính. Mặt phẳng này là mặt phẳng Fourier của kính hiển vi, và vành vật kính là tấm bìa. Từ đó ánh sáng đi tiếp để tạo ảnh.

Ảnh cần những bậc nào? Riêng bậc 0 là sóng phẳng, và nó chiếu sáng ảnh đều. Sóng phẳng không mang chi tiết nào. Các vạch của cách tử chỉ hiện ra khi bậc 0 và ít nhất một bậc một tới được ảnh, và giao thoa ở đó. Các vân của chúng có chu kì $d$, đúng chu kì của cách tử. Vậy cách tử chỉ hiện ra nếu $\lambda/d \le \mathrm{NA}$. Chu kì nhỏ nhất mà ảnh cho thấy là
$$ d_\mathrm{min} = \frac{\lambda}{\mathrm{NA}} . $$ {#eq:fop-abbe-axial}
Cách tử mịn hơn gửi các bậc một ra ngoài nón, và ảnh chỉ là ánh sáng trơn. Đây là **lí thuyết tạo ảnh Abbe**: vật kính tạo ảnh từ các bậc mà nó hứng được, và chỉ từ chúng mà thôi [@abbe1873]. Thêm bậc không cho thấy chu kì mịn hơn. Các bậc thêm làm vạch sắc hơn, với mép dốc hơn (@fig:fop-orders).

::: figure fig:fop-orders {fig=e3-11-orders width=1}
Ảnh của cách tử vạch, dựng từ một số bậc, tính toán. Mỗi ô cho thấy độ rọi năng lượng ngang qua ba chu kì. (a) Chỉ bậc 0: ảnh sáng đều. (b) Các bậc tới $|m| = 1$: các vạch trơn với chu kì đúng. (c) Các bậc tới $|m| = 3$: các vạch sắc hơn. (d) Mọi bậc: chính cách tử.
:::

Giờ chiếu ánh sáng nghiêng, sao cho bậc 0 vào ở một mép nón, tại $n\sin\theta = -\mathrm{NA}$. Khi đó bậc 1 vào tại $n\sin\theta = -\mathrm{NA} + \lambda/d$. Bậc này còn ở trong nón chừng nào $\lambda/d \le 2\,\mathrm{NA}$. Vậy ánh sáng xiên cho thấy các chu kì nhỏ tới
$$ d_\mathrm{min} = \frac{\lambda}{2\,\mathrm{NA}} , $$ {#eq:fop-abbe-oblique}
tức một nửa chu kì mà ánh sáng dọc trục cho thấy (@fig:fop-abbe). Kính tụ sáng lấp đầy nón của vật kính bằng ánh sáng từ mọi hướng cũng đạt cùng giới hạn [@goodman2017]. Vậy tần số không gian cao nhất mà vật kính có thể cho qua là $2\,\mathrm{NA}/\lambda$.

::: figure fig:fop-abbe {fig=e3-11-abbe width=1 interactive=fop-abbe}
Cách nhìn của Abbe về vật kính khô có $\mathrm{NA} = 0{,}65$, trong ánh sáng lục \qty{550}{nm}. Hàng trên là cách tử, các bậc và nón ánh sáng mà vật kính thu nhận. Hàng dưới là ảnh. (a) Ánh sáng dọc trục, chu kì \qty{1.0}{\micro m}: các bậc 0 và $\pm 1$ đi vào, và ảnh cho thấy các vạch. (b) Ánh sáng dọc trục, chu kì \qty{0.70}{\micro m}: chỉ bậc 0 đi vào, và ảnh trơn. (c) Ánh sáng xiên, chu kì \qty{0.70}{\micro m}: các bậc 0 và 1 đi vào, và các vạch trở lại. Trong hình động, hãy đổi khẩu độ, chu kì và ánh sáng, rồi xem những bậc nào đi vào.
:::

::: example ex:fop-microscope-cutoff (Chu kì nhỏ nhất với vật kính khô)
Vật kính khô có $\mathrm{NA} = 0{,}65$, và ánh sáng là ánh sáng lục \qty{550}{nm}. Tìm chu kì nhỏ nhất của cách tử mà vật kính cho thấy trong ánh sáng dọc trục và trong ánh sáng xiên. So sánh chúng với giới hạn \qty{0.52}{\micro m} cho hai điểm ở @sec:opi-resolution.

*Ước lượng.* Khẩu độ số nhỏ hơn 1 một chút. Vậy chu kì nhỏ nhất hẳn lớn hơn một bước sóng một chút trong ánh sáng dọc trục, và bằng nửa chừng ấy trong ánh sáng xiên.

*Lời giải.* Theo @eq:fop-abbe-axial, trong ánh sáng dọc trục
$$ d_\mathrm{min} = \frac{550\,\mathrm{nm}}{0.65} = \qty{846}{nm} . $$
Theo @eq:fop-abbe-oblique, ánh sáng xiên giảm giá trị này một nửa, còn \qty{423}{nm}. Tần số không gian cao nhất mà vật kính cho qua là $2\,\mathrm{NA}/\lambda = \qty{2.36}{\micro m^{-1}}$, tức 2360 vạch trên milimét.

*Kiểm tra.* Cách tử chu kì \qty{1.0}{\micro m} gửi các bậc một ra ở $\sin\theta = 0{,}55$, trong nón, nên các vạch hiện ra. Cách tử \qty{0.70}{\micro m} gửi các bậc một tới $\sin\theta = 0{,}79$, ngoài nón. Trong ánh sáng xiên với bậc 0 ở $\sin\theta = -0{,}60$, bậc 1 vào ở $0{,}19$, và các vạch hiện ra. Giới hạn cho hai điểm là $0{,}61\lambda/\mathrm{NA} = \qty{516}{nm}$ theo @eq:opi-microscope-limit. Giới hạn này nằm giữa hai đáp số. Các phép thử khác nhau, nhưng mỗi giới hạn đều gần bằng bước sóng chia cho khẩu độ số.
:::

Số bội giác lớn hơn không đem lại được một bậc mà vật kính đã bỏ lỡ. Nó chỉ trải cùng các bậc ra trên ảnh lớn hơn. Khi chi tiết mịn nhất mà các bậc mang theo đã đủ lớn cho mắt, số bội giác lớn hơn không cho thấy gì mới. Chương 4 gọi đó là số bội giác vô ích (@sec:opi-resolution). Chỉ khẩu độ số lớn hơn, hay bước sóng ngắn hơn, mới cho thấy chi tiết mịn hơn.

## Hàm truyền

Máy ảnh nhìn các vật được Mặt Trời hay đèn chiếu sáng, chứ không phải laser. Ánh sáng từ hai điểm của vật như vậy không giữ pha ổn định, nên độ rọi năng lượng của hai điểm cộng lại (@sec:coh-wave-trains). Khi đó máy ảnh truyền các vạch tốt tới đâu? Cho các vạch biến thiên theo hàm cosin dọc theo $x$, với tần số không gian $f_x$. Độ tương phản của các vạch là
$$ \mathcal{V} = \frac{I_\mathrm{max} - I_\mathrm{min}}{I_\mathrm{max} + I_\mathrm{min}} , $$
như với độ rõ của các vân ở Chương 7. Thấu kính không có khuyết tật giữ chu kì của các vạch, nhưng làm giảm độ tương phản. Cho các vạch có độ tương phản 1 đi ra với độ tương phản $M$. Số $M$ ứng với mỗi $f_x$ là hàm truyền điều biến của thấu kính. Cùng với độ lệch pha mà các vạch có thể dịch đi, nó tạo thành **hàm truyền quang học**.

Giao thoa quyết định độ lớn của $M$. Các vạch trong ảnh sinh ra từ những cặp sóng gặp nhau ở đó. Hai sóng của một cặp đi qua đồng tử của thấu kính tại hai điểm. Theo @eq:fop-scale, hai điểm cách nhau $\Delta\rho = \lambda f f_x$. Cả hai điểm phải nằm trong đồng tử. Vậy các vạch giữ lại phần đồng tử nơi đồng tử chồng lên bản sao của đồng tử dịch đi $\Delta\rho$ [@goodman2017]. Với đồng tử tròn đường kính $D$, phần chồng lên bằng không khi $\Delta\rho$ đạt tới $D$. Điều này cho tần số cắt
$$ f_\mathrm{c} = \frac{D}{\lambda f} = \frac{1}{\lambda N} , $$ {#eq:fop-mtf-cutoff}
trong đó $N = f/D$ là số f của @eq:opi-f-number. Trong mục này $N$ là số f, không phải số khe của cách tử. Hai hình tròn đường kính $D$, có tâm cách nhau $\Delta\rho$, chồng lên nhau trên diện tích $(D^2/2)[\arccos(\Delta\rho/D) - (\Delta\rho/D)\sqrt{1 - \Delta\rho^2/D^2}\,]$. Chia diện tích này cho diện tích $\pi D^2/4$ của một hình tròn, và đặt $\Delta\rho/D = f_x/f_\mathrm{c}$:
$$ M = \frac{2}{\pi}\left[\arccos\frac{f_x}{f_\mathrm{c}} - \frac{f_x}{f_\mathrm{c}}\sqrt{1 - \frac{f_x^2}{f_\mathrm{c}^2}}\,\right] $$ {#eq:fop-mtf}
với $f_x < f_\mathrm{c}$, và $M = 0$ khi lớn hơn. Độ tương phản giảm trơn từ 1 tại $f_x = 0$ tới 0 tại tần số cắt (@fig:fop-mtf). Tần số cắt này gấp đôi tần số cắt của laser qua cùng lỗ. Với laser, một tần số chỉ tới được ảnh nếu chính sóng ứng với tần số ấy qua được lỗ. Khi đó @eq:fop-lowpass cho $D/(2\lambda f)$ (@exr:fop-coherent-cutoff).

::: figure fig:fop-mtf {fig=e3-11-mtf width=1}
Hàm truyền của thấu kính không có khuyết tật, trong ánh sáng lục \qty{550}{nm}, tính toán. (a) Độ tương phản $M$ theo $f_x$ ở f/1,8 và f/8. Các tần số cắt nằm ở 1010 và \qty{227}{mm^{-1}}. (b) Các vạch có độ tương phản 1 ở 100, 250 và \qty{500}{mm^{-1}}, khi mỗi thấu kính truyền chúng. Ở f/8, các vạch 250 và \qty{500}{mm^{-1}} đã mất.
:::

## Camera điện thoại

Camera điện thoại ở @sec:opi-camera làm việc ở f/1,8. Trong ánh sáng lục \qty{550}{nm}, @eq:fop-mtf-cutoff cho tần số cắt:
$$ f_\mathrm{c} = \frac{1}{550 \times 10^{-9}\,\mathrm{m} \times 1.8} = 1.01 \times 10^{6}\,\mathrm{m^{-1}} = \qty{1010}{mm^{-1}} . $$
Cảm biến lấy mẫu ảnh bằng các điểm ảnh. Mỗi chu kì của các vạch cần ít nhất hai điểm ảnh. Vậy các điểm ảnh chỉ ghi được các vạch tới nửa tần số của chính các điểm ảnh (F4, Chương 3, @sec:ftr-sampling). Cảm biến 12 triệu điểm ảnh ở @sec:opi-resolution có các điểm ảnh cách nhau \qty{1.41}{\micro m}. Vậy cảm biến ghi được các vạch tới $1/(2 \times \qty{1.41}{\micro m}) = \qty{355}{mm^{-1}}$. Ở đó thấu kính truyền độ tương phản $M = 0{,}56$, theo @eq:fop-mtf. Cảm biến 48 triệu điểm ảnh có các điểm ảnh cách nhau \qty{0.70}{\micro m}. Cảm biến này đạt tới \qty{714}{mm^{-1}}, nơi độ tương phản đã giảm còn 0,18. Trong cảnh tối, các vạch mờ như vậy chìm trong nhiễu. Vì thế những điện thoại này thường gộp các điểm ảnh thành từng nhóm bốn.

Máy ảnh lớn ở f/8 có tần số cắt \qty{227}{mm^{-1}}. Các điểm ảnh cách nhau khoảng \qty{5}{\micro m}, nên ghi được các vạch tới \qty{100}{mm^{-1}}, nơi $M = 0{,}46$. Khép màn chắn sáng tới f/16, và độ tương phản ở \qty{100}{mm^{-1}} giảm còn 0,05 (@exr:fop-mtf-values). Đây là sự mất chi tiết do nhiễu xạ mà @sec:opi-resolution đã tìm ra bằng đĩa Airy.

::: check chk:fop-imaging
1. Vật kính dầu có $\mathrm{NA} = 1{,}25$. Tìm chu kì nhỏ nhất mà vật kính cho thấy trong ánh sáng xiên \qty{550}{nm}.
2. Vì sao cách tử mịn hơn $\lambda/\mathrm{NA}$ trông như ánh sáng trơn khi được chiếu dọc trục?
3. Tìm tần số cắt của thấu kính ở f/4 trong ánh sáng \qty{550}{nm}.
4. Thấu kính truyền các vạch \qty{200}{mm^{-1}} với độ tương phản 0,6. Các vạch có độ tương phản 0,5 ở tần số này đi ra với độ tương phản bao nhiêu?
:::

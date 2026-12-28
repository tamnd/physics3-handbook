---
title: Bài tập
source: content/E3-optics/11-fourier-optics/exercises.md
source_hash: "2f735ab5"
translator: agent
reviewed_by: ""
---

## Trường xa là một biến đổi Fourier

::: exercise exr:fop-frequencies {level=1 kind=computation}
Tìm tần số không gian của mỗi mẫu vạch, theo vạch trên milimét, và góc của các chấm thứ nhất trong ánh sáng đỏ \qty{650}{nm}. (a) Một trang in với 300 chấm trên inch, trong đó một inch là \qty{25.4}{mm}. (b) Các rãnh của đĩa CD, cách nhau \qty{1.6}{\micro m}. (c) Các rãnh của đĩa DVD, cách nhau \qty{0.74}{\micro m}. (d) Một đĩa Blu-ray có các rãnh cách nhau \qty{0.32}{\micro m}. Giải thích vì sao trong ánh sáng này đĩa không phát ra chấm thứ nhất nào.
:::

::: exercise exr:fop-cosine-contrast {level=2 kind=derivation}
Một cách tử có hệ số truyền qua $t = \frac{1}{2}[1 + \mu\cos(2\pi x'/d)]$, trong đó số $\mu$ nằm giữa 0 và 1. (a) Viết $t$ thành tổng của ba hàm mũ. (b) Chứng tỏ rằng mỗi chấm bên có độ rọi năng lượng bằng $\mu^2/4$ lần chấm giữa. (c) Một ảnh chụp trường xa cho thấy các chấm bên có độ rọi năng lượng bằng $1/9$ chấm giữa. Tìm $\mu$.
:::

::: exercise exr:fop-phase-grating {level=2 kind=derivation}
Một tấm nhựa trong có các gờ mảnh. Tấm nhựa không hấp thụ ánh sáng. Nó làm pha của ánh sáng dịch đi một lượng thay đổi theo hàm cosin ngang qua tấm, sao cho $t = e^{i\phi_0\cos(2\pi x'/d)}$ với $\phi_0 = 0{,}20$ rad (@fig:fop-exr-phase-grating). (a) Với $\phi_0$ nhỏ, dùng $e^{iu} \approx 1 + iu$ để viết $t$ thành tổng của ba hàm mũ. (b) Tìm độ rọi năng lượng của mỗi chấm bên theo tỉ lệ so với chấm giữa. (c) Giải thích vì sao tấm nhựa tạo ra các chấm dù không hấp thụ gì. Giải thích thêm vì sao bạn không thấy các gờ của tấm trong một chùm tia rộng và đều.

::: figure fig:fop-exr-phase-grating {fig=e3-11-exr-phase-grating width=0.75}
(a) Độ dịch pha của một tấm trong có gờ theo $x'$, là một hàm cosin biên độ $\phi_0$ và chu kì $d$. (b) Các chấm sáng của tấm trong trường xa, với các chấm bên vẽ theo thang cao gấp mười lần chấm giữa.
:::
:::

::: exercise exr:fop-triangle {level=2 kind=context}
Hình (c) của @fig:fop-apertures cho thấy ảnh nhiễu xạ của một tam giác. (a) Giải thích vì sao ảnh nhiễu xạ có sáu nhánh, dù tam giác chỉ có ba cạnh. (b) Mỗi nhánh vuông góc với một cạnh. Giải thích điều này bằng ảnh nhiễu xạ của khe. (c) Dự đoán số nhánh trong ảnh nhiễu xạ của một hình vuông, và của một ngũ giác đều.
:::

## Thấu kính tính ra cái gì

::: exercise exr:fop-lens-path {level=1 kind=computation}
Một thấu kính tiêu cự \qty{100}{mm} và đường kính \qty{25}{mm} được dùng trong ánh sáng lục \qty{532}{nm}. (a) Quang trình qua thủy tinh ở vành thấu kính ngắn hơn trên trục bao nhiêu? (b) Lượng đó bằng bao nhiêu bước sóng? (c) Trả lời cùng các câu hỏi cho một thấu kính cùng đường kính với tiêu cự \qty{50}{mm}.
:::

::: exercise exr:fop-lens-aperture {level=2 kind=computation}
Một chùm tia đỏ hẹp \qty{650}{nm} đi qua một cách tử đặt phía trước một thấu kính, cách thấu kính \qty{200}{mm}. Thấu kính có tiêu cự \qty{200}{mm} và đường kính \qty{25}{mm}, và chùm tia chạy dọc theo trục của thấu kính (@fig:fop-exr-lens-aperture). (a) Cách tử có tần số không gian $f_x$. Tìm khoảng cách tới trục tại đó bậc thứ nhất tới thấu kính. (b) Tìm tần số không gian cao nhất mà các chấm thứ nhất vẫn tới được mặt phẳng tiêu. (c) Cách tử 100 vạch trên milimét có cho thấy các chấm thứ nhất không? Thay vào đó mặt phẳng tiêu cho thấy gì?

::: figure fig:fop-exr-lens-aperture {fig=e3-11-exr-lens-aperture width=0.75}
Một chùm tia hẹp đi qua một cách tử. Cách tử gửi các bậc $-1$, 0 và 1 về phía một thấu kính cách một khoảng $f$. Bậc nào đi ra theo góc quá lớn sẽ đi qua bên ngoài thấu kính.
:::
:::

::: exercise exr:fop-curved-phase {level=3 kind=derivation}
Trường trong mặt phẳng tiêu của thấu kính mang pha $e^{-ikX^2/(2f)}$ của @eq:fop-lens-transform. (a) Một nguồn điểm nằm ở tâm thấu kính. Chứng tỏ rằng, gần trục, sóng cầu $e^{-ikr}$ của nguồn có pha $e^{-ikf}e^{-ikX^2/(2f)}$ trên một màn phẳng cách một khoảng $f$. (b) Ánh sáng trong mặt phẳng tiêu dường như loe ra từ điểm nào? (c) Giải thích vì sao một thấu kính thứ hai tiêu cự $f$, đặt trong mặt phẳng tiêu, sẽ khử pha này.
:::

## Dãy lỗ và cách tử

::: exercise exr:fop-missing-order {level=1 kind=computation}
Hai khe rộng \qty{0.04}{mm}, có tâm cách nhau \qty{0.16}{mm}, đặt áp sát một thấu kính tiêu cự \qty{300}{mm}. Chúng được chiếu bằng ánh sáng lục \qty{532}{nm}, và @fig:fop-exr-two-slits cho thấy ảnh nhiễu xạ trong mặt phẳng tiêu. (a) Tìm khoảng cách giữa hai vân kề nhau. (b) Tìm độ rộng của vân sáng giữa của đường bao. (c) Bậc nào là bậc đầu tiên vắng mặt, và có bao nhiêu vân sáng nằm trong vân sáng giữa?

::: figure fig:fop-exr-two-slits {fig=e3-11-exr-two-slits width=0.75}
Ảnh nhiễu xạ của hai khe rộng \qty{0.04}{mm} có tâm cách nhau \qty{0.16}{mm}, theo khoảng cách $X$ tới trục. Ảnh nằm trong mặt phẳng tiêu của một thấu kính \qty{300}{mm}, trong ánh sáng lục \qty{532}{nm}. Đường bao của một khe vẽ nét đứt.
:::
:::

::: exercise exr:fop-dot-width {level=2 kind=derivation}
(a) Từ @eq:fop-n-slits, chứng tỏ rằng $|H| = N$ tại $f_x = m/d$. (b) Chứng tỏ rằng các điểm không đầu tiên bên cạnh bậc $m$ nằm tại $f_x = m/d \pm 1/(Nd)$. (c) Một cách tử 100 vạch trên milimét được chiếu bằng một chùm tia rộng \qty{1.0}{mm}, phủ $N = 100$ vạch. Ánh sáng có bước sóng \qty{650}{nm}, và sau cách tử có một thấu kính \qty{200}{mm}. Tìm khoảng cách giữa hai điểm không ở hai bên mỗi chấm trong mặt phẳng tiêu. So sánh nó với khoảng cách giữa các chấm.
:::

::: exercise exr:fop-curtain {level=2 kind=context}
Ban đêm, hãy nhìn một đèn đường ở xa qua một tấm rèm lưới mảnh giữ sát mắt. Bạn thấy ngọn đèn ở giữa một mạng nhỏ các vết sáng (@fig:fop-exr-curtain). Các sợi chỉ cách nhau \qty{0.25}{mm} theo cả hai hướng, và đèn phát ánh sáng vàng của natri, \qty{589}{nm}. (a) Mắt bạn điều tiết vào ngọn đèn ở xa. Giải thích vì sao màng lưới cho thấy ảnh nhiễu xạ ở xa của tấm rèm, và vì sao các vết sáng nằm trên một mạng vuông. (b) Tìm góc giữa hai vết sáng kề nhau, theo phút cung, và so sánh với Mặt Trăng, rộng khoảng $31'$. (c) Bạn xoay tấm rèm $30^\circ$ trong chính mặt phẳng chứa tấm rèm. Mạng vết sáng thay đổi thế nào?

::: figure fig:fop-exr-curtain {fig=e3-11-exr-curtain width=0.75}
Một đèn đường ở xa nhìn qua tấm rèm lưới sát mắt, vẽ như mắt nhìn thấy. Ngọn đèn nằm ở giữa một mạng vuông gồm các vết sáng mờ hơn.
:::
:::

::: exercise exr:fop-beam-spot {level=1 kind=computation}
Một chùm tia laser \qty{1064}{nm} có bán kính $w = \qty{1.0}{mm}$ đi qua một thấu kính tiêu cự \qty{100}{mm}. (a) Tìm bán kính của vết sáng trong mặt phẳng tiêu. (b) Chùm tia phải rộng bao nhiêu để tạo vết sáng bán kính \qty{10}{\micro m} với cùng thấu kính?
:::

::: exercise exr:fop-random-holes {level=3 kind=derivation}
Một tấm bìa có $N$ lỗ tròn bằng nhau ở các vị trí ngẫu nhiên $x_n$ dọc theo một đường. (a) Viết tấm bìa thành tích chập của một lỗ với $N$ xung hẹp, và chứng tỏ rằng $|H|^2 = N + \sum_{n \ne m} e^{i2\pi f_x(x_n - x_m)}$. (b) Giải thích vì sao, xa tâm của ảnh nhiễu xạ, tổng thứ hai tính trung bình gần bằng không. (c) Chứng tỏ rằng khi đó ảnh nhiễu xạ bằng $N$ lần ảnh nhiễu xạ Airy của một lỗ. (d) Một tấm kính phủ nhiều hạt tròn bằng nhau được giữ trước một ngọn đèn. Dùng nguyên lí Babinet (@sec:dif-babinet) để giải thích vì sao quanh ngọn đèn hiện ra các vòng màu.
:::

## Hệ 4f

::: exercise exr:fop-4f-magnification {level=1 kind=computation}
Hệ 4f có $f_1 = \qty{50}{mm}$ và $f_2 = \qty{150}{mm}$, trong ánh sáng đỏ \qty{650}{nm}. Lưới có các vạch cách nhau \qty{0.10}{mm} đặt trong mặt phẳng tiêu trước của thấu kính thứ nhất. (a) Các chấm trong mặt phẳng Fourier cách nhau bao xa? (b) Các vạch của ảnh cách nhau bao xa, và ảnh quay chiều nào? (c) Đổi chỗ hai thấu kính, rồi trả lời lại (a) và (b).
:::

::: exercise exr:fop-slot-rotate {level=2 kind=derivation}
Lưới của @fig:fop-opening đặt trong hệ 4f có hai thấu kính \qty{200}{mm}. Khe hở dọc theo một đường chéo của mặt phẳng Fourier chỉ cho qua các chấm có $m = n$ (@fig:fop-exr-slot). (a) Những tần số không gian $(f_x, f_y)$ nào đi qua được? (b) Chứng tỏ rằng trường của ảnh chỉ phụ thuộc vào $x + y$. Giải thích vì sao ảnh là một tập vạch vuông góc với khe hở. (c) Tìm khoảng cách giữa các vạch.

::: figure fig:fop-exr-slot {fig=e3-11-exr-slot width=0.75}
Mặt phẳng Fourier của lưới, với khe hở dọc theo một đường chéo. Chỉ các chấm nằm trong khe hở đi qua được.
:::
:::

::: exercise exr:fop-pinhole-size {level=2 kind=computation}
Laser lục \qty{532}{nm} có chùm tia bán kính $w = \qty{1.0}{mm}$. Thấu kính tiêu cự \qty{25}{mm} hội tụ chùm tia vào lỗ kim. (a) Tìm bán kính của vết sáng. (b) Tìm đường kính của lỗ kim cho qua 99 phần trăm chùm tia. (c) Lỗ kim rộng gấp đôi cho qua nhiều ánh sáng hơn một chút. Lỗ kim này cho qua thứ gì mà lỗ nhỏ hơn chặn lại?
:::

::: exercise exr:fop-dark-ground {level=3 kind=derivation}
Cách tử có hệ số truyền qua $t = \frac{1}{2} + \frac{1}{2}\cos(2\pi x'/d)$. Cách tử đặt trong hệ 4f có hai thấu kính bằng nhau, và một vật chặn nhỏ chặn chấm giữa (@fig:fop-exr-dark-ground). (a) Viết trường của ảnh khi không có vật chặn và khi có vật chặn. (b) Chứng tỏ rằng khi có vật chặn, ảnh có các vạch sáng với chu kì $d/2$. (c) Ảnh sáng hay tối ở chỗ cách tử trong suốt, và ở chỗ cách tử không cho ánh sáng qua?

::: figure fig:fop-exr-dark-ground {fig=e3-11-exr-dark-ground width=0.75}
(a) Cách tử có hệ số truyền qua biến thiên theo hàm cosin. (b) Ba chấm của cách tử trong mặt phẳng Fourier, với một vật chặn nhỏ trên chấm giữa.
:::
:::

::: exercise exr:fop-phase-contrast {level=3 kind=derivation}
Tế bào sống trong nước gần như trong suốt. Tế bào làm ánh sáng trễ một pha nhỏ $\phi(x')$, tính so với nước xung quanh, sao cho $t = e^{i\phi}$ với $|\phi| \ll 1$. (a) Dùng $e^{iu} \approx 1 + iu$, và chứng tỏ rằng ảnh trong hệ 4f có độ rọi năng lượng gần như bằng nhau ở mọi chỗ. (b) Nước chiếm phần lớn thị trường, nên chấm giữa mang số hạng 1. Một bản mỏng trong mặt phẳng Fourier chỉ làm chấm giữa trễ một phần tư sóng, tức nhân chấm giữa với $i$. Chứng tỏ rằng độ rọi năng lượng của ảnh trở thành khoảng $1 + 2\phi$. (c) Một tế bào làm ánh sáng trễ hơn nước 0,10 rad. Tìm độ tương phản của tế bào so với nước, tức hiệu của hai độ rọi năng lượng chia cho độ rọi năng lượng của nước.
:::

## Tạo ảnh như một phép lọc

::: exercise exr:fop-oil-objective {level=1 kind=computation}
Vật kính dầu có $\mathrm{NA} = 1{,}40$, và ánh sáng là ánh sáng lam \qty{450}{nm}. (a) Tìm chu kì nhỏ nhất mà vật kính cho thấy trong ánh sáng dọc trục. (b) Tìm chu kì đó trong ánh sáng xiên. (c) Trong hai cách tử có chu kì 200 và \qty{150}{nm}, cách tử nào hiện ra trong ánh sáng xiên?
:::

::: exercise exr:fop-empty-magnification {level=2 kind=context}
Kính hiển vi ở trường có vật kính với $\mathrm{NA} = 0{,}25$, và kính tụ sáng lấp đầy nón của vật kính. Ánh sáng là ánh sáng lục \qty{550}{nm}. (a) Tìm chu kì nhỏ nhất mà ảnh có thể cho thấy. (b) Mắt dễ dàng thấy các vạch cách nhau \qty{0.15}{mm} ở \qty{25}{cm}. Tìm số bội giác làm chu kì nhỏ nhất rộng bằng chừng ấy. (c) Với vật kính $10\times$, một học sinh thay thị kính $10\times$ bằng thị kính $25\times$. Số bội giác tăng từ 100 lên 250. Học sinh được thêm gì, và không được thêm gì?
:::

::: exercise exr:fop-mtf-values {level=1 kind=computation}
Dùng @eq:fop-mtf, hoặc đọc @fig:fop-exr-mtf. Thấu kính không có khuyết tật được dùng trong ánh sáng lục \qty{550}{nm}. (a) Tìm độ tương phản mà thấu kính truyền cho các vạch \qty{200}{mm^{-1}}, ở f/2,8, f/5,6 và f/11. (b) Một người chụp ảnh muốn độ tương phản ở \qty{200}{mm^{-1}} luôn lớn hơn 0,5. Tìm số f lớn nhất cho phép điều đó.

::: figure fig:fop-exr-mtf {fig=e3-11-exr-mtf width=0.75}
Hàm truyền của đồng tử tròn không có khuyết tật, theo $f_x/f_\mathrm{c}$.
:::
:::

::: exercise exr:fop-coherent-cutoff {level=2 kind=derivation}
Thấu kính đường kính $D$, tiêu cự $f$, tạo ảnh của một vật được laser chiếu dọc trục. (a) Coi vành thấu kính là màn chắn sáng của hệ 4f. Dùng @eq:fop-lowpass để chứng tỏ rằng ảnh giữ các tần số không gian tới $D/(2\lambda f)$. (b) So sánh với @eq:fop-mtf-cutoff cho ánh sáng của đèn. Giải thích thừa số 2 bằng các cặp sóng của @sec:fop-imaging. (c) Tìm cả hai tần số cắt cho thấu kính ở f/1,8, trong ánh sáng \qty{550}{nm}.
:::

## Bài thực hành

::: exercise exr:fop-lab-gamma {level=1 kind=computation}
Điện thoại lưu tâm của ảnh nhiễu xạ thành giá trị điểm ảnh 255, và đỉnh của một vân thành 64. Giá trị tối gần bằng 0. (a) Tìm độ rọi năng lượng của vân theo phần của tâm, với $(p/255)^{2{,}2}$. (b) Nếu không đổi, bạn sẽ báo cáo phần nào? (c) Đó có thể là vân nào trong ảnh nhiễu xạ của khe?
:::

::: exercise exr:fop-lab-mesh {level=2 kind=context}
Trong bài thực hành, lưới dây có các lỗ mở cách nhau \qty{0.25}{mm}, và kính lão có $f = \qty{0.50}{m}$. Chùm tia \qty{650}{nm} có bán kính \qty{0.5}{mm}. Trong phép thử này, lưới dây đặt trước kính, cách kính \qty{0.625}{m}. (a) Hai dải giấy trong mặt phẳng tiêu để hở một khe rộng \qty{0.6}{mm} dọc theo hàng chấm giữa. Kiểm tra rằng khe cho qua hàng ấy và không cho qua hàng nào khác. (b) Sau mặt phẳng tiêu, ánh sáng lại loe ra. Tìm vị trí kính tạo ảnh của lưới dây, và ảnh lớn gấp bao nhiêu lần. Tìm khoảng cách giữa các vạch của vệt sáng ở đó khi không có khe. (c) Dự đoán khe làm gì với vệt sáng.
:::

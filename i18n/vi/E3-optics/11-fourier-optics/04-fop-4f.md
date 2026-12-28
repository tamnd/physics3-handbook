---
title: Hệ 4f
source: content/E3-optics/11-fourier-optics/04-fop-4f.md
source_hash: "bf8649bd"
translator: agent
reviewed_by: ""
---

Ở phần mở đầu chương, một tấm bìa trong mặt phẳng tiêu đã xóa các vạch ngang khỏi ảnh của lưới. Làm sao tấm bìa đổi được một ảnh trước khi ảnh hình thành? Câu trả lời cần thấu kính thứ hai. Thấu kính thứ nhất tạo ra biến đổi Fourier của mặt nạ, còn thấu kính thứ hai biến đổi Fourier đó trở lại thành ảnh. Mục này dựng cặp thấu kính, rồi đặt các tấm bìa vào giữa hai thấu kính.

## Hai thấu kính nối tiếp

Đặt mặt nạ trong mặt phẳng tiêu trước của thấu kính tiêu cự $f_1$, và chiếu nó bằng sóng phẳng dọc theo trục. Theo @sec:fop-lens, mặt phẳng tiêu sau của thấu kính chứa đúng biến đổi Fourier, không có pha cong. Trường ở đó là $C\,T(X/\lambda f_1)$. Giờ đặt thấu kính thứ hai, tiêu cự $f_2$, sau mặt phẳng này một khoảng $f_2$. Khi đó mặt phẳng này là mặt phẳng tiêu trước của thấu kính thứ hai. Màn đặt trong mặt phẳng tiêu sau của thấu kính thứ hai. Với hai thấu kính bằng nhau, ánh sáng đi một quãng $4f$ từ mặt nạ tới màn. Cách bố trí này là **hệ 4f** (@fig:fop-4f).

::: figure fig:fop-4f {fig=e3-11-4f width=1}
Hệ 4f, không theo tỉ lệ. Mặt nạ đặt trong mặt phẳng tiêu trước của thấu kính thứ nhất, tiêu cự $f_1$. Mặt phẳng Fourier là mặt phẳng tiêu sau của thấu kính thứ nhất. Nó cũng là mặt phẳng tiêu trước của thấu kính thứ hai, tiêu cự $f_2$. Màn đặt trong mặt phẳng tiêu sau của thấu kính thứ hai. Hai tia từ một điểm của mặt nạ cho thấy ảnh bị lộn ngược và lớn gấp $f_2/f_1$ lần.
:::

Thấu kính thứ hai tạo ra biến đổi Fourier của trường trong mặt phẳng tiêu trước của chính nó. Vậy trường tại điểm $x$ của màn là
$$ E(x) \propto \int T\!\left(\frac{X}{\lambda f_1}\right) e^{i2\pi Xx/(\lambda f_2)}\,\mathrm{d}X . $$
Đặt $X = \lambda f_1 f_x$, để $\mathrm{d}X = \lambda f_1\,\mathrm{d}f_x$. Số mũ trở thành $i2\pi f_x (f_1 x/f_2)$, và
$$ E(x) \propto \int T(f_x)\,e^{i2\pi f_x f_1 x/f_2}\,\mathrm{d}f_x . $$
Biến đổi Fourier ngược đưa $T$ trở về $t$ (F4, Chương 3, @eq:ftr-inverse). Với dấu của @eq:fop-transform, số mũ của biến đổi ngược có dấu trừ. Khi biến số là $f_x$, nó không có thừa số $1/2\pi$:
$$ t(x') = \int T(f_x)\,e^{-i2\pi f_x x'}\,\mathrm{d}f_x . $$
Tích phân cho $E(x)$ có dấu cộng. Vậy nó là biến đổi ngược này tại điểm $x' = -f_1 x/f_2$, và
$$ E(x) \propto t\!\left(-\frac{f_1}{f_2}\,x\right) . $$ {#eq:fop-4f-image}
Màn lại cho thấy mặt nạ. Điểm $x'$ của mặt nạ rơi vào $x = -(f_2/f_1)x'$. Vậy ảnh bị lộn ngược, và lớn gấp $f_2/f_1$ lần mặt nạ. Hai thấu kính bằng nhau cho ảnh cùng cỡ, là $t(-x, -y)$ trong hai chiều. Hai phép biến đổi Fourier nối tiếp lật mặt nạ qua trục.

Các tia cho cùng kết quả. Xét một tia rời điểm $x'$ song song với trục. Tia cắt trục tại tiêu điểm sau của thấu kính thứ nhất, theo góc $x'/f_1$. Thấu kính thứ hai lại bẻ tia thành song song với trục, ở độ cao $-f_2 x'/f_1$.

Mặt phẳng giữa hai thấu kính chứa biến đổi Fourier của mặt nạ. Đó là **mặt phẳng Fourier** của hệ. Theo @eq:fop-scale, mỗi điểm của mặt phẳng này mang một tần số không gian, cách trục một khoảng $X = \lambda f_1 f_x$.

## Tấm bìa trong mặt phẳng Fourier

Giờ đặt một tấm bìa vào mặt phẳng Fourier. Gọi hệ số truyền qua của tấm bìa ở khoảng cách $X$ tính từ trục là $t_\mathrm{F}(X)$. Ngay sau tấm bìa, trường là $t_\mathrm{F}(X)\,C\,T(X/\lambda f_1)$. Thấu kính thứ hai biến đổi Fourier tích này, và các bước như trước cho
$$ E(x) \propto \int t_\mathrm{F}(\lambda f_1 f_x)\,T(f_x)\,e^{i2\pi f_x f_1 x/f_2}\,\mathrm{d}f_x . $$ {#eq:fop-filter}
Ảnh được dựng từ các tần số không gian mà tấm bìa cho qua, mỗi tần số với trọng số $t_\mathrm{F}$. Tần số nào rơi vào phần tối của tấm bìa thì vắng mặt trong ảnh. Việc chọn những tần số tới được ảnh như thế là **lọc không gian**.

Tấm bìa không chỉ tác động lên một phần của ảnh. Mỗi chấm sáng của mặt phẳng Fourier gom ánh sáng từ toàn bộ mặt nạ (@sec:fop-lens). Vậy tấm bìa chặn một chấm sáng sẽ đổi toàn bộ ảnh cùng lúc.

Giờ khe hở ở phần mở đầu được giải thích bằng @eq:fop-filter. Khe hở cho qua hàng chấm giữa, nơi $f_y = 0$, và mọi $f_x$ dọc theo hàng ấy. Vậy ảnh giữ mọi chi tiết theo $x$, và không giữ chi tiết nào theo $y$. Các dây ngang của lưới thay đổi theo $y$, nên chúng biến mất. Xoay khe hở cho thẳng đứng, thì các dây dọc biến mất. Khe hở dọc theo một đường chéo cho qua các chấm của đường chéo ấy. Khi đó các vạch của ảnh chạy vuông góc với đường chéo (@exr:fop-slot-rotate).

## Tần số thấp và tần số cao

Lỗ tròn đường kính $D$ trên trục của mặt phẳng Fourier cho qua các tần số có $\lambda f_1 f_r \le D/2$. Ở đây $f_r = \sqrt{f_x^2 + f_y^2}$, như với lỗ tròn của @eq:fop-circle. Vậy lỗ cho qua mọi tần số không gian tới tần số cắt
$$ f_\mathrm{c} = \frac{D}{2\lambda f_1} . $$ {#eq:fop-lowpass}
Chi tiết mịn hơn chu kì $1/f_\mathrm{c}$ bị mất, và ảnh trở nên mượt hơn. Xét lưới ở phần mở đầu, với $f_1 = \qty{200}{mm}$ và ánh sáng đỏ \qty{650}{nm}. Màn chắn sáng có lỗ rộng \qty{3.0}{mm} cho
$$ f_\mathrm{c} = \frac{3.0 \times 10^{-3}\,\mathrm{m}}{2 \times 650 \times 10^{-9}\,\mathrm{m} \times 0.200\,\mathrm{m}} = \qty{11.5}{mm^{-1}} . $$
Bốn chấm gần nhất, ở $f_x = \pm\qty{10}{mm^{-1}}$ hoặc $f_y = \pm\qty{10}{mm^{-1}}$, cách trục \qty{1.3}{mm} và đi qua được. Các chấm trên các đường chéo cách trục \qty{1.84}{mm}, và màn chắn sáng chặn chúng. Vậy ảnh giữ chu kì của lưới, với các mép mềm thay cho mép sắc. Màn chắn sáng có lỗ \qty{2.0}{mm} có $f_\mathrm{c} = \qty{7.7}{mm^{-1}}$, và chỉ chấm giữa đi qua được. Chấm giữa là sóng phẳng, nên màn được chiếu sáng đều, và lưới biến mất (@fig:fop-lowpass).

::: figure fig:fop-lowpass {fig=e3-11-lowpass width=1 interactive=fop-filter}
Màn chắn sáng trong mặt phẳng Fourier của hệ 4f có $f_1 = f_2 = \qty{200}{mm}$, trong ánh sáng đỏ \qty{650}{nm}, tính toán. Mặt nạ là lưới ở phần mở đầu, với các vạch cách nhau \qty{0.10}{mm}. Hàng trên là mặt phẳng Fourier với màn chắn sáng. Hàng dưới là ảnh. (a) Không có màn chắn sáng: ảnh là lưới sắc nét. (b) Màn chắn sáng có lỗ rộng \qty{3.0}{mm} cho qua chấm giữa và bốn chấm gần nhất. Ảnh giữ chu kì, với các mép mềm. (c) Màn chắn sáng có lỗ rộng \qty{2.0}{mm} chỉ cho qua chấm giữa, và ảnh sáng đều. Trong hình động, hãy tự chặn hoặc cho qua các chấm và xem ảnh thay đổi.
:::

Một chấm tối nhỏ trên trục làm điều ngược lại. Nó chặn các tần số thấp, và cho qua các tần số cao. Vùng sáng đều chỉ có tần số không, nên vùng ấy tối đi. Mép chứa các tần số cao, nên mép vẫn sáng. Xét hình vuông sáng rộng \qty{1.0}{mm} trên nền tối, và chấm tối rộng \qty{0.5}{mm}. Với cùng thấu kính, chấm tối chặn mọi tần số dưới $f_\mathrm{c} = \qty{1.9}{mm^{-1}}$. Ảnh cho thấy các mép của hình vuông thành những đường sáng, với phần giữa tối (@fig:fop-highpass).

::: figure fig:fop-highpass {fig=e3-11-highpass width=1}
Chấm tối trong mặt phẳng Fourier, tính toán cho cùng hệ 4f. (a) Mặt nạ, là hình vuông sáng rộng \qty{1.0}{mm}. (b) Biến đổi Fourier của mặt nạ trong mặt phẳng Fourier, tô bóng theo thang logarit, với chấm tối rộng \qty{0.5}{mm} trên trục. (c) Ảnh. Phần giữa hình vuông tối đi, còn các mép vẫn sáng.
:::

## Lỗ kim làm sạch chùm tia

Chùm tia laser nhặt thêm bụi và vết xước ở mỗi thấu kính và mỗi gương. Mỗi thứ như vậy thêm một gợn ngang qua phân bố trơn của chùm tia. Các gợn là chi tiết mịn, nên có tần số không gian cao. Phân bố trơn thì có tần số thấp. Vậy một lỗ nhỏ trong mặt phẳng Fourier có thể cho chùm tia qua và chặn các gợn. Một thấu kính hội tụ chùm tia vào lỗ kim, và thấu kính thứ hai làm chùm tia song song trở lại (@fig:fop-pinhole). Đây là hệ 4f với tấm bìa là một lỗ tròn.

::: example ex:fop-pinhole (Lỗ kim làm sạch chùm tia)
Chùm tia laser đỏ \qty{650}{nm} có bán kính $w = \qty{0.50}{mm}$. Thấu kính tiêu cự $f_1 = \qty{50}{mm}$ hội tụ chùm tia vào lỗ kim rộng \qty{60}{\micro m}. Bụi trên gương đã thêm một gợn có chu kì \qty{0.10}{mm}. Tìm phần chùm tia đi qua lỗ kim, và chỗ ánh sáng của gợn rơi vào. Thấu kính thứ hai tiêu cự \qty{200}{mm} làm chùm tia song song trở lại. Tìm bán kính mới của chùm tia.

*Ước lượng.* Vết sáng có bán kính gần $\lambda f_1/w = \qty{65}{\micro m}$ chia cho $\pi$, tức khoảng \qty{20}{\micro m}. Lỗ kim bán kính \qty{30}{\micro m} hẳn cho qua phần lớn chùm tia.

*Lời giải.* Theo @eq:fop-beam-spot, vết sáng có bán kính
$$ X_w = \frac{650 \times 10^{-9}\,\mathrm{m} \times 0.050\,\mathrm{m}}{\pi \times 0.50 \times 10^{-3}\,\mathrm{m}} = \qty{20.7}{\micro m} . $$
Trong vết sáng, độ rọi năng lượng giảm theo $e^{-2\rho^2/X_w^2}$, với $\rho$ là khoảng cách tới trục. Cộng nó trên các vành có diện tích $2\pi\rho\,\mathrm{d}\rho$, ra tới bán kính $r$ của lỗ kim. Phần công suất bên trong là $1 - e^{-2r^2/X_w^2}$. Với $r = \qty{30}{\micro m}$, số mũ là $2 \times 30^2/20{,}7^2 = 4{,}2$, và lỗ kim cho qua $1 - e^{-4{,}2} = 0{,}985$ chùm tia. Gợn có $f_x = \qty{10}{mm^{-1}}$, và theo @eq:fop-scale ánh sáng của gợn rơi cách trục
$$ X = 650 \times 10^{-9}\,\mathrm{m} \times 0.050\,\mathrm{m} \times 1.0 \times 10^{4}\,\mathrm{m^{-1}} = \qty{325}{\micro m} $$
Khoảng cách đó gấp mười lần bán kính lỗ kim, nên tấm bìa chặn ánh sáng này. Theo @eq:fop-4f-image, thấu kính thứ hai làm chùm tia rộng gấp $200/50 = 4$ lần, với bán kính \qty{2.0}{mm}.

*Kiểm tra.* Lỗ kim cho qua các tần số không gian tới $r/(\lambda f_1) = \qty{0.92}{mm^{-1}}$. Mọi gợn có chu kì ngắn hơn khoảng \qty{1.1}{mm} đều bị loại bỏ. Chính chùm tia chỉ trải tới $1/(\pi w) = \qty{0.64}{mm^{-1}}$ ở mức $1/e^2$, nên chùm tia đi qua được.
:::

::: figure fig:fop-pinhole {fig=e3-11-pinhole width=1}
Lỗ kim làm sạch chùm tia, với các số của @ex:fop-pinhole. (a) Cách bố trí, không theo tỉ lệ: thấu kính \qty{50}{mm}, lỗ kim rộng \qty{60}{\micro m} trong mặt phẳng tiêu, và thấu kính \qty{200}{mm}. (b) Độ rọi năng lượng ngang qua mặt phẳng tiêu, theo thang logarit. Vết sáng của chùm tia nằm gọn trong lỗ kim, có mép vẽ nét đứt. Ánh sáng của gợn rơi cách trục \qty{325}{\micro m} ở mỗi bên. (c) Chùm tia trước và sau, theo bề ngang: gợn đã mất, và chùm tia rộng gấp bốn lần.
:::

Những thí nghiệm kiểu này đã có từ lâu. Porter mô tả chúng vào năm 1906, với đèn hồ quang, thấu kính và lưới dây [@porter1906]. Khoảng ba mươi năm trước đó, Abbe đã dùng cùng ý này để giải thích kính hiển vi, như @sec:fop-imaging cho thấy.

::: check chk:fop-4f
1. Hệ 4f có hai thấu kính \qty{200}{mm}. Ảnh của một điểm trên mặt nạ, cách trục \qty{2.0}{mm} về phía trên, nằm ở đâu? Giờ thay thấu kính thứ hai bằng thấu kính \qty{100}{mm}, rồi dời thấu kính ấy và màn tới các mặt phẳng tiêu của thấu kính mới. Khi đó ảnh nằm ở đâu?
2. Tấm bìa nào trong mặt phẳng Fourier xóa các vạch dọc của lưới và giữ các vạch ngang?
3. Màn chắn sáng có lỗ rộng \qty{1.0}{mm} đặt trong mặt phẳng Fourier của thấu kính \qty{200}{mm}, trong ánh sáng \qty{650}{nm}. Tìm tần số cắt, và chu kì nhỏ nhất mà ảnh cho thấy.
4. Vì sao lỗ kim cho qua chùm tia laser nhưng không cho qua các gợn?
:::

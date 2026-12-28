---
title: Nhiễu xạ Fresnel
source: content/E3-optics/10-diffraction/05-dif-fresnel.md
source_hash: "94365669"
translator: agent
reviewed_by: ""
---

Đặt một lỗ kim rộng \qty{1.0}{mm} vào chùm sáng của bút laser đỏ, và dịch một tấm bìa trắng phía sau nó. Ở \qty{0.38}{m}, giữa vệt sáng trên tấm bìa sáng gấp bốn lần chùm sáng không bị chắn. Ở \qty{0.19}{m}, chỗ giữa lại tối. Các ảnh nhiễu xạ xa của ba mục trước không giải thích được điều này, vì ở đây $N_\mathrm{F}$ vào khoảng 1. Mục này xét **nhiễu xạ Fresnel**, ảnh nhiễu xạ ở gần lỗ, nơi $N_\mathrm{F}$ vào khoảng 1 hoặc lớn hơn. Fresnel tìm ra cách cộng các sóng con ở đó bằng cách chia lỗ thành các vành.

## Các đới Fresnel

Cho sóng phẳng chiếu vuông góc vào một lỗ tròn, và xét điểm $P$ trên trục, ở sau lỗ một khoảng $L$. Một vành của lỗ ở bán kính $\rho$ cách $P$ một khoảng $r = \sqrt{L^2 + \rho^2}$. Khi $\rho$ nhỏ hơn $L$ nhiều, khoảng này xấp xỉ $L + \rho^2/(2L)$, như ở @sec:dif-huygens-fresnel. Vậy đường đi tăng theo bình phương của bán kính.

Chia lỗ thành các vành tại những bán kính mà đường đi từ vành tới $P$ dài hơn $L$ một lượng $\lambda/2$, $2\lambda/2$, $3\lambda/2$, cứ thế tiếp tục. Đường chia thứ $n$ nằm ở chỗ $\rho_n^2/(2L) = n\lambda/2$, tại bán kính
$$ \rho_n = \sqrt{n\lambda L} . $$ {#eq:dif-zone-radii}
Vành nằm giữa hai đường chia được gọi là một **đới Fresnel** (@fig:dif-zones (a)). Qua mỗi đới, đường đi tăng nửa bước sóng, nên pha của các sóng con quay nửa vòng. Nhìn chung, sóng con của hai đới kề nhau tới nơi với pha ngược nhau.

Các đới có diện tích bằng nhau. Đới thứ $n$ có diện tích $\pi\rho_n^2 - \pi\rho_{n-1}^2 = \pi n\lambda L - \pi(n - 1)\lambda L = \pi\lambda L$. Trong ánh sáng đỏ \qty{650}{nm}, nhìn từ \qty{1.0}{m}, đới thứ nhất là một đĩa bán kính \qty{0.81}{mm}. Các đường chia tiếp theo nằm ở 1,14 và \qty{1.40}{mm}, ngày càng sít nhau. Một lỗ bán kính $b$ chứa $b^2/(\lambda L)$ đới. Đây là số Fresnel của @eq:dif-fresnel-number. Vậy $N_\mathrm{F}$ đếm số đới mà một lỗ tròn để hở.

::: figure fig:dif-zones {fig=e3-10-zones width=1 interactive=dif-zones}
Các đới Fresnel của điểm $P$ trên trục, ở sau một lỗ tròn \qty{1.0}{m}, trong ánh sáng \qty{650}{nm}, tính toán. (a) Tám đới đầu tiên, tô xen kẽ. Các đới có diện tích bằng nhau, nên càng ra ngoài càng hẹp. (b) Các phasor của những vành mỏng của lỗ, nối đuôi nhau. Mỗi đới quay nửa vòng. Dây cung qua nửa vòng đầu là trường của một đới để hở. Mũi tên bên dưới, dài bằng dây cung từ điểm đầu tới tâm, là trường của sóng không bị chắn. Trong hình động, hãy mở lỗ từng đới một, và xem ánh sáng trên trục tăng lên rồi giảm xuống.
:::

## Ánh sáng trên trục

Các đới cho dạng của kết quả, còn @eq:dif-huygens-fresnel cho các con số. Gần trục, hệ số nghiêng $K$ gần bằng 1. Chia lỗ thành các vành mỏng bán kính $\rho$, bề rộng $\mathrm{d}\rho$, mỗi vành có diện tích $2\pi\rho\,\mathrm{d}\rho$.

::: derivation der:dif-axis (Ánh sáng trên trục của lỗ tròn)
Trường trong lỗ bằng $E_A$ ở mọi chỗ, nên @eq:dif-huygens-fresnel cho
$$ E_P = \frac{i}{\lambda}\int_0^b E_A\,\frac{e^{-ikr}}{r}\,2\pi\rho\,\mathrm{d}\rho . $$
Đổi biến từ $\rho$ sang $r$. Từ $r^2 = L^2 + \rho^2$ suy ra $r\,\mathrm{d}r = \rho\,\mathrm{d}\rho$. Nên $2\pi\rho\,\mathrm{d}\rho/r = 2\pi\,\mathrm{d}r$, và thừa số $1/r$ mất đi. Mép lỗ nằm ở $R = \sqrt{L^2 + b^2}$:
$$ E_P = \frac{2\pi i E_A}{\lambda}\int_L^R e^{-ikr}\,\mathrm{d}r = \frac{2\pi i E_A}{\lambda}\,\frac{e^{-ikR} - e^{-ikL}}{-ik} . $$
Vì $k = 2\pi/\lambda$, thừa số phía trước bằng $-E_A$. Đưa $e^{-ikL}$ ra ngoài ngoặc:
$$ E_P = E_A e^{-ikL}\left[1 - e^{-ik(R - L)}\right] . $$
Đường đi thêm là $R - L \approx b^2/(2L)$, nên pha $k(R - L)$ bằng $\pi b^2/(\lambda L) = \pi N_\mathrm{F}$. Bình phương của ngoặc là $|1 - e^{-i\pi N_\mathrm{F}}|^2 = 2 - 2\cos(\pi N_\mathrm{F}) = 4\sin^2(\pi N_\mathrm{F}/2)$. Gọi $I_A$ là độ rọi năng lượng của chùm sáng không bị chắn, ta có
$$ I_P = 4I_A\sin^2\frac{\pi N_\mathrm{F}}{2} . $$ {#eq:dif-axis}
:::

Ánh sáng trên trục tăng rồi giảm khi lỗ mở rộng ra. Một đới để hở, $N_\mathrm{F} = 1$, cho $4I_A$, gấp bốn lần chùm sáng không bị chắn. Hai đới cho không. Ba đới lại cho $4I_A$. Các phasor của @fig:dif-zones (b) cho thấy lí do. Đới thứ nhất quay nửa vòng, và dây cung của đới dài gấp đôi bán kính của đường xoắn. Đới thứ hai quay ngược lại theo nửa kia của đường tròn, và khép đường tròn lại.

Chuyện gì xảy ra khi không có màn chắn nào? Khi đó $R$ tăng mãi, và @eq:dif-axis cứ dao động mãi. Ở đây hệ số nghiêng trở nên quan trọng. Ở xa trục, hệ số này nhỏ hơn 1, và mỗi đới góp ít hơn đới trước một chút. Nên các phasor cuộn dần vào trong, như ở @fig:dif-zones (b), và dừng ở tâm của đường xoắn. Dây cung từ điểm đầu tới tâm là bán kính $E_A$, đúng như phải thế. Riêng đới thứ nhất cho trường gấp đôi trường của cả sóng. Các đới còn lại gộp lại triệt tiêu một nửa trường đó.

::: example ex:dif-pinhole (Lỗ kim trong chùm sáng laser)
Một lỗ kim rộng \qty{1.0}{mm} đặt trong chùm sáng đỏ \qty{650}{nm}. Tìm các khoảng cách mà tại đó giữa vệt sáng trên tấm bìa sáng nhất và tối nhất. Sau đó tìm độ rọi năng lượng trên trục ở \qty{2.0}{m}.

*Ước lượng.* Đới thứ nhất lấp đầy lỗ khi $\lambda L = b^2$, tức ở $L = (\qty{0.5}{mm})^2/\qty{650}{nm}$, hơi dưới \qty{0.4}{m}.

*Lời giải.* Lỗ có bán kính $b = \qty{0.50}{mm}$. Theo @eq:dif-axis, chỗ giữa sáng nhất khi $N_\mathrm{F} = 1$, 3, 5, và tối khi $N_\mathrm{F} = 2$, 4, 6. Từ $N_\mathrm{F} = b^2/(\lambda L)$, khoảng cách là $L = b^2/(N_\mathrm{F}\lambda)$. Với một đới,
$$ L = \frac{(0.50 \times 10^{-3}\,\mathrm{m})^2}{650 \times 10^{-9}\,\mathrm{m}} = \qty{0.385}{m} . $$
Hai đới cho chỗ giữa tối ở \qty{0.192}{m}, và ba đới cho chỗ giữa sáng ở \qty{0.128}{m}. Ở \qty{2.0}{m}, $N_\mathrm{F} = 0{,}192$, và @eq:dif-axis cho $I_P = 4I_A\sin^2(0{,}302) = 0{,}354\,I_A$. @fig:dif-pinhole-axis cho thấy toàn bộ đường cong.

*Kiểm tra.* Xa hơn \qty{0.385}{m}, lỗ chứa chưa tới một đới, và ánh sáng trên trục yếu dần. Ở xa, sin của một góc nhỏ gần bằng chính góc đó, và @eq:dif-axis trở thành $I_P = (\pi N_\mathrm{F})^2 I_A$. Đó là $(\pi b^2/\lambda L)^2 I_A$, tâm của ảnh nhiễu xạ Airy của lỗ. Ở \qty{2.0}{m}, biểu thức này cho $0{,}365\,I_A$, gần với giá trị chính xác.
:::

::: figure fig:dif-pinhole-axis {fig=e3-10-pinhole-axis width=1}
Độ rọi năng lượng trên trục sau một lỗ kim rộng \qty{1.0}{mm} trong ánh sáng \qty{650}{nm}, tính từ @eq:dif-axis. Độ rọi được so với chùm sáng không bị chắn, theo khoảng cách $L$ trên thang logarit. Độ rọi đạt $4I_A$ khi lỗ chứa 1, 3 hoặc 5 đới, và giảm về không khi lỗ chứa 2, 4 hoặc 6 đới. Xa hơn \qty{0.385}{m}, lỗ chứa chưa tới một đới. Ở đó đường cong đi theo tâm của ảnh nhiễu xạ xa (nét đứt).
:::

## Bản đới Fresnel

Nếu các đới ngược pha triệt tiêu nhau, thì một màn chắn chặn cứ cách một đới sẽ để các đới còn lại cộng vào nhau. In các đới của @eq:dif-zone-radii lên phim, và tô đen các đới chẵn. Các đới để hở đều gửi ánh sáng tới $P$ cùng pha, và mỗi đới góp trường $2E_A$. Với $N$ đới để hở, trường trên trục vào khoảng $2NE_A$, và độ rọi năng lượng vào khoảng $4N^2I_A$. Màn chắn như vậy được gọi là **bản đới Fresnel**. Bản hội tụ ánh sáng về điểm $P$ như một thấu kính (@fig:dif-zone-plate).

Bản đới Fresnel được làm cho một khoảng cách $L$, chính là tiêu cự $f$ của bản. Đới thứ nhất có bán kính $\rho_1 = \sqrt{\lambda f}$, nên
$$ f = \frac{\rho_1^2}{\lambda} . $$ {#eq:dif-zone-plate}
Tiêu cự phụ thuộc vào màu. Ánh sáng đỏ hội tụ gần bản hơn ánh sáng xanh lam, ngược với thấu kính thủy tinh. Bản còn có các tiêu điểm ở $f/3$, $f/5$, và cứ thế tiếp tục. Ở $f/3$, mỗi đới để hở của bản chứa ba đới của điểm mới. Hai trong số đó triệt tiêu nhau, còn lại một. Nên mỗi đới để hở vẫn góp $2E_A$, và trục sáng như ở $f$. Nhưng các đới của điểm mới hẹp hơn. Nên vết sáng nhỏ hơn ba lần và chứa ít ánh sáng hơn.

::: figure fig:dif-zone-plate {fig=e3-10-zone-plate width=1}
Bản đới Fresnel có đới thứ nhất bán kính \qty{0.50}{mm}, tính toán. (a) Bản với 20 đới, các đới chẵn tô đen. Bản rộng \qty{4.5}{mm}. (b) Độ rọi năng lượng trên trục của bản trong ánh sáng \qty{650}{nm}, so với chùm sáng không bị chắn, theo khoảng cách $L$. Tiêu điểm chính nằm ở $f = \qty{0.385}{m}$, sáng gấp 400 lần chùm sáng không bị chắn. Các tiêu điểm khác nằm ở $f/3$ và $f/5$, sáng như vậy trên trục nhưng hẹp hơn.
:::

::: example ex:dif-zone-plate-focus (Tiêu cự của bản đới Fresnel)
Một bản đới Fresnel có đới thứ nhất bán kính \qty{0.50}{mm}, và tất cả 20 đới, trong đó 10 đới để hở. Tìm tiêu cự của bản trong ánh sáng đỏ \qty{650}{nm} và trong ánh sáng lục \qty{532}{nm}. Tìm cả bề rộng của đới ngoài cùng.

*Ước lượng.* Bản được làm cho ánh sáng đỏ ở \qty{0.385}{m}, như ở @ex:dif-pinhole. Ánh sáng lục có bước sóng ngắn hơn, nên tiêu điểm nằm xa hơn một chút.

*Lời giải.* Theo @eq:dif-zone-plate, trong ánh sáng đỏ $f = (0{,}50 \times 10^{-3}\,\mathrm{m})^2/(650 \times 10^{-9}\,\mathrm{m}) = \qty{0.385}{m}$. Trong ánh sáng lục, $f = (0{,}50 \times 10^{-3}\,\mathrm{m})^2/(532 \times 10^{-9}\,\mathrm{m}) = \qty{0.470}{m}$. Bán kính các đới tỉ lệ với $\sqrt{n}$. Nên đới ngoài cùng chạy từ $\rho_{19} = \sqrt{19} \times \qty{0.50}{mm} = \qty{2.179}{mm}$ tới $\rho_{20} = \sqrt{20} \times \qty{0.50}{mm} = \qty{2.236}{mm}$. Đới này rộng \qty{57}{\micro m}.

*Kiểm tra.* Hai tiêu điểm chênh nhau đúng tỉ số $650/532 = 1{,}22$ của hai bước sóng. Đới rộng \qty{57}{\micro m} có thể in lên phim. Bản cho tia X cần các đới hẹp hơn nhiều, vì $\lambda$ nhỏ hơn cả nghìn lần. Kính hiển vi tia X dùng những bản như vậy, vì thủy tinh hầu như không bẻ cong tia X.
:::

## Vết Poisson

Năm 1818, Fresnel gửi bản luận văn về nhiễu xạ tới Viện Hàn lâm Khoa học ở Paris. Một giám khảo, Siméon Denis Poisson, không tin ánh sáng là sóng. Từ các tổng của Fresnel, ông tính ra rằng tâm bóng của một đĩa tròn phải sáng bằng chùm sáng không bị chắn. Với ông, điều này thật vô lí. François Arago, một giám khảo khác, làm thí nghiệm và tìm thấy vết sáng đó [@arago1819]. Ngày nay nó được gọi là vết Poisson, hay vết Arago.

Nguyên lí Babinet cho ra vết sáng chỉ trong một dòng. Một đĩa và một lỗ có cùng bán kính $b$ là hai màn chắn bù. Theo @eq:dif-babinet, trường trên trục sau đĩa bằng trường của sóng không bị chắn trừ đi trường sau lỗ. Phép suy ra ở trên cho cả hai trường:
$$ E_P = E_A e^{-ikL} - E_A e^{-ikL}\left[1 - e^{-i\pi N_\mathrm{F}}\right] = E_A e^{-ikL}e^{-i\pi N_\mathrm{F}} . $$
Độ lớn của trường này bằng $E_A$ với mọi đĩa và mọi khoảng cách. Vậy tâm bóng của một đĩa tròn sáng bằng chùm sáng không bị chắn. Xét theo các đới, đĩa che $N_\mathrm{F}$ đới đầu tiên. Phần còn lại của đường xoắn ở @fig:dif-zones (b) vẫn cuộn vào tâm. Dây cung của phần này dài gần bằng cả bán kính.

Vết sáng nhỏ. Lấy tổng trên vành đĩa thì thấy vòng tối thứ nhất nằm ở bán kính $0{,}38\lambda L/b$. Với viên bi thép rộng \qty{3.0}{mm} trong ánh sáng đỏ, nhìn ở \qty{2.0}{m}, bán kính này là \qty{0.33}{mm} (@fig:dif-poisson). Vành đĩa còn phải tròn tới một phần nhỏ của bề rộng đới ở vành. Bề rộng đó là $\lambda L/(2b)$, ở đây bằng \qty{0.43}{mm}. Viên bi của ổ bi tròn tới khoảng một micrômét, nên cho thấy vết sáng rõ. Chùm sáng phải rộng hơn viên bi. Một thấu kính tiêu cự ngắn đặt trước laser sẽ làm chùm sáng loe rộng ra.

::: figure fig:dif-poisson {fig=e3-10-poisson width=1}
Bóng của một đĩa tròn rộng \qty{3.0}{mm} trong sóng phẳng \qty{650}{nm}, trên màn ở sau đĩa \qty{2.0}{m}, tính toán. (a) Bóng nhìn thẳng mặt, với các vân quanh mép và một vết sáng ở giữa. (b) Độ rọi năng lượng ngang qua bóng, so với chùm sáng không bị chắn, theo khoảng cách $X$ tới trục. Vết sáng đạt độ sáng của chùm sáng không bị chắn, và vòng tối thứ nhất của vết cách trục \qty{0.33}{mm}.
:::

## Mép thẳng

Mép thẳng, như một lưỡi dao cạo, là màn chắn đơn giản nhất. Chương 1 đã cho thấy ảnh nhiễu xạ của mép thẳng (@fig:lit-edge-fringes). Mép bóng nhận một phần tư ánh sáng. Phía được chiếu sáng có các vân, còn phía tối mờ dần đều đặn. Với mép thẳng, các dải song song với mép dùng tốt hơn các vành.

Đặt mép dọc theo đường $x' = 0$, với nửa để hở ở $x' > 0$. Xét điểm $P$ ở sau mép một khoảng $L$, ở độ cao $X$ so với mép. Dải ở $x'$ thêm đường đi $(x' - X)^2/(2L)$, như ở @sec:dif-huygens-fresnel. Nên pha của dải trễ đi $\pi(x' - X)^2/(\lambda L)$. Đo khoảng cách từ chân của $P$ theo đơn vị $\sqrt{\lambda L/2}$, với $w = (x' - X)\sqrt{2/(\lambda L)}$. Khi đó pha bằng $\pi w^2/2$, và tổng trên các dải để hở cần hai tích phân
$$ C(w) = \int_0^w \cos\frac{\pi t^2}{2}\,\mathrm{d}t , \qquad S(w) = \int_0^w \sin\frac{\pi t^2}{2}\,\mathrm{d}t , $$
gọi là các tích phân Fresnel. Chúng không viết được qua sin và cos, nên người ta lập bảng và tính số.

Các phasor của các dải, nối đuôi nhau, tạo thành đường cong gồm các điểm $(C(w), S(w))$, gọi là đường xoắn Cornu (@fig:dif-edge (a)). Hai nhánh của đường xoắn cuộn vào các điểm $(\tfrac{1}{2}, \tfrac{1}{2})$ và $(-\tfrac{1}{2}, -\tfrac{1}{2})$, khi $w$ tiến tới dương và âm vô cùng. Sóng không bị chắn có các dải ở cả hai phía của $P$. Nên trường của sóng là dây cung nối hai đầu, có độ dài $\sqrt{2}$. Khi có mép, các dải bắt đầu ở $w_0 = -X\sqrt{2/(\lambda L)}$. Khi đó trường là dây cung từ điểm $w_0$ tới đầu $(\tfrac{1}{2}, \tfrac{1}{2})$. So bình phương của dây cung này với bình phương của $\sqrt{2}$:
$$ \frac{I}{I_A} = \frac{1}{2}\left\{\left[\tfrac{1}{2} - C(w_0)\right]^2 + \left[\tfrac{1}{2} - S(w_0)\right]^2\right\} . $$ {#eq:dif-edge}

Ở mép bóng $X = 0$, nên $w_0 = 0$, và dây cung chạy từ tâm đường xoắn tới một đầu. Dây cung này bằng nửa dây cung đầy đủ, và $I = I_A/4$. Đi vào trong bóng, $w_0$ chạy lên nhánh cuộn vào $(\tfrac{1}{2}, \tfrac{1}{2})$, và dây cung ngắn dần đều. Nên ánh sáng mờ dần mà không có vân. Đi về phía được chiếu sáng, $w_0$ chạy vòng quanh nhánh kia. Dây cung dài ra rồi ngắn lại khi nó chạy vòng. Dây cung dài nhất ở $w_0 = -1{,}22$, nơi $I = 1{,}37I_A$. Trong ánh sáng đỏ ở \qty{2.0}{m}, đơn vị $\sqrt{\lambda L/2}$ bằng \qty{0.81}{mm}. Nên vân thứ nhất này cách mép bóng \qty{0.98}{mm}. Các vân tiếp theo nằm ở 1,89 và \qty{2.48}{mm}, ngày càng sít nhau (@fig:dif-edge (b)).

::: figure fig:dif-edge {fig=e3-10-edge width=1}
Mép thẳng trong ánh sáng \qty{650}{nm}, tính toán. (a) Đường xoắn Cornu, gồm các điểm $(C(w), S(w))$, với dây cung từ một điểm tới đầu $(\tfrac{1}{2}, \tfrac{1}{2})$ cho trường. (b) Độ rọi năng lượng trên màn ở sau mép \qty{2.0}{m}, tính từ @eq:dif-edge. Độ rọi được so với chùm sáng không bị chắn, theo độ cao $X$ so với mép bóng. Mô hình tia cho bậc thang vẽ nét đứt.
:::

Mọi độ dài của ảnh nhiễu xạ ở mép đều tỉ lệ với $\sqrt{\lambda L}$. Dời màn ra xa gấp bốn lần, và các vân rộng gấp đôi. Ảnh nhiễu xạ xa tăng tỉ lệ với $L$, nên các vân ở mép lớn lên chậm hơn ảnh nhiễu xạ xa. Mọi bóng dưới ánh nắng đều có những vân như vậy ở mép. Nhưng ánh nắng đến từ một đĩa rộng nửa độ. Mỗi điểm của Mặt Trời tạo các vân riêng, lệch đi một chút, và gộp lại thì chúng nhòe mất. Ánh sáng laser như thể phát ra từ một điểm, nên cho thấy các vân này.

::: check chk:dif-fresnel
1. Tìm bán kính của đới Fresnel thứ nhất cho một điểm ở sau lỗ \qty{0.50}{m}, trong ánh sáng \qty{500}{nm}.
2. Một lỗ tròn chứa đúng hai đới đối với một điểm trên trục của lỗ. Điểm đó sáng thế nào, và vì sao?
3. Một bản đới Fresnel có tiêu cự \qty{0.40}{m} trong ánh sáng đỏ. Ánh sáng lục hội tụ gần bản hơn hay xa bản hơn?
4. Tìm độ rọi năng lượng ở mép bóng của một mép thẳng, tính theo phần của chùm sáng không bị chắn.
:::

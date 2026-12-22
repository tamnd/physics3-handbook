---
title: Quang sai
source: content/E3-optics/03-lenses-mirrors/06-lns-aberrations.md
source_hash: "e3811f70"
translator: agent
reviewed_by: ""
---

Mọi kết quả cho tới giờ đều dựa trên gần đúng cận trục. Thấu kính thật nhận cả những tia ở xa trục, và cả ánh sáng trắng. Khi đó điều gì sai lệch, và người thiết kế thấu kính sửa lại bằng cách nào? Mục này xét hai lỗi chính của thấu kính đơn. Tia ở các độ cao khác nhau hội tụ ở các điểm khác nhau, và các màu cũng vậy.

## Quang sai cầu của quả cầu thủy tinh

Tia ở xa trục hội tụ ngắn đi bao nhiêu? Ta có thể lần theo tia qua quả cầu thủy tinh một cách chính xác bằng tay, nên nó cho thấy rõ lỗi này. Tia song song với trục ở độ cao $h$ gặp mặt trước với góc tới $\theta_1$, trong đó $\sin\theta_1 = h/R$. Trong thủy tinh, tia hợp với pháp tuyến góc $\theta_2$, với $\sin\theta_1 = n\sin\theta_2$. Quả cầu đối xứng, nên tia gặp mặt sau cũng ở góc $\theta_2$ và ló ra ở góc $\theta_1$. Mỗi mặt làm tia lệch đi $\theta_1 - \theta_2$, nên tia cắt trục ở góc $2(\theta_1 - \theta_2)$. Định lí sin trong tam giác gồm tâm, điểm ló và giao điểm với trục cho khoảng cách từ tâm tới giao điểm:
$$ z(h) = \frac{h}{\sin\big(2(\theta_1 - \theta_2)\big)} . $$ {#eq:lns-ball-exact}
Với $h$ nhỏ, các sin trở thành góc, $\theta_1 - \theta_2 \approx (h/R)(1 - 1/n)$, và $z$ tiến tới $nR/\big(2(n - 1)\big)$, tiêu điểm cận trục của @ex:lns-ball. Với $h$ lớn hơn, tia cắt trục gần quả cầu hơn. Đó là **quang sai cầu**: mặt cầu đưa các tia ở độ cao khác nhau tới những điểm khác nhau trên trục. Khoảng cách từ tiêu điểm cận trục tới giao điểm của một tia với trục là quang sai cầu dọc của tia đó.

::: example ex:lns-ball-aberration (Quang sai cầu của thấu kính cầu)
Quả cầu thủy tinh của @ex:lns-ball có $D = \qty{10}{mm}$ và $n = 1{,}52$. Một tia song song với trục đi vào ở $h = \qty{3.0}{mm}$. Tia cắt trục ở trước tiêu điểm cận trục bao xa?

*Ước lượng.* Mặt cầu đơn của @sec:lns-surface đưa tia ở \qty{3}{mm} tới trước tiêu điểm khoảng \qty{0.6}{mm}. Quả cầu có hai mặt và tiêu điểm ngắn hơn, nên độ lệch cùng cỡ, kém \qty{1}{mm} một ít.

*Lời giải.* Với $R = \qty{5.0}{mm}$, $\sin\theta_1 = 3{,}0/5{,}0 = 0{,}600$, nên $\theta_1 = 36{,}87^\circ$. Khi đó $\sin\theta_2 = 0{,}600/1{,}52 = 0{,}3947$, nên $\theta_2 = 23{,}25^\circ$. Tia cắt trục ở góc $2(\theta_1 - \theta_2) = 27{,}24^\circ$. @eq:lns-ball-exact cho $z = 3{,}0/\sin 27{,}24^\circ = 3{,}0/0{,}4577 = \qty{6.55}{mm}$ tính từ tâm. Tiêu điểm cận trục ở \qty{7.31}{mm}, nên tia cắt trục ở trước đó \qty{0.75}{mm}.

*Kiểm tra.* Với độ cao nhỏ, độ lệch tăng theo $h^2$. Lần theo tia ở $h = \qty{1.0}{mm}$ được độ lệch \qty{0.080}{mm}, và chín lần số đó là \qty{0.72}{mm}, gần với \qty{0.75}{mm}. Tia ở \qty{3}{mm} không còn nhỏ, nên độ lệch lớn hơn một chút so với luật $h^2$.
:::

@fig:lns-caustic vẽ các tia qua cả quả cầu. Chúng không gặp nhau tại một điểm. Đường bao của chúng là một đường cong sáng, gọi là tụ quang, có đỉnh ở tiêu điểm cận trục. Đường cong sáng như vậy cũng hiện trên mặt sữa trong cốc, nơi các tia phản xạ từ thành cốc cong.

::: figure fig:lns-caustic {fig=e3-03-caustic width=1}
Các tia song song qua quả cầu thủy tinh có $D = \qty{10}{mm}$ và $n = 1{,}52$, lần theo chính xác bằng định luật Snell. (a) Các tia tới độ cao $h = \qty{3}{mm}$ cắt trục trong khoảng từ \qty{6.55}{mm} tới \qty{7.31}{mm} tính từ tâm $C$. Đường bao của chúng là tụ quang, và chỗ thắt hẹp nhất của chùm tia là vòng tán xạ nhỏ nhất. (b) Quang sai cầu dọc theo độ cao $h$. Kết quả lần tia chính xác (nét liền) và luật $h^2$ khớp ở độ cao nhỏ (nét đứt) trùng nhau khi $h$ dưới khoảng \qty{1.5}{mm}.
:::

## Vòng tán xạ nhỏ nhất

Khi các tia không gặp nhau, ảnh rõ nhất của một điểm nằm ở đâu? Trên màn đặt tại tiêu điểm cận trục, các tia tới $h = \qty{3}{mm}$ tạo một đĩa bán kính \qty{0.39}{mm}. Dời màn về phía quả cầu thì đĩa nhỏ lại, cho tới khi các tia biên cắt qua nhau. Đĩa nhỏ nhất là vòng tán xạ nhỏ nhất. Lần tia cho thấy nó nằm cách khoảng ba phần tư quãng đường tới tiêu điểm của tia biên, với các tia tới $h = \qty{3}{mm}$. Bán kính ở đó là \qty{0.088}{mm}, nhỏ hơn bốn lần so với ở tiêu điểm cận trục.

Cách chữa là dùng lỗ chắn, một lỗ chặn các tia ở xa trục. Độ lệch dọc tăng theo $h^2$, còn góc của tia tăng theo $h$. Vì vậy bán kính vết mờ tăng theo $h^3$. Khi khép lỗ chắn tới $h = \qty{1.5}{mm}$, vòng tán xạ nhỏ nhất có bán kính \qty{0.0095}{mm}, nhỏ hơn chín lần. Cái giá phải trả là ánh sáng: bán kính giảm một nửa thì chỉ còn một phần tư ánh sáng đi qua. Vì thế ống kính camera rẻ tiền cho ảnh nét hơn khi khép khẩu.

Người thiết kế cũng có thể đổi hình dạng thấu kính. Thấu kính phẳng lồi quay mặt cong về phía ánh sáng song song chia việc bẻ tia cho cả hai mặt. Quay ngược lại thì một mặt làm hết việc bẻ tia, và quang sai cầu lớn hơn vài lần. Mặt không phải mặt cầu có thể khử lỗi này cho một khoảng cách vật. Ibn Sahl đã vẽ thấu kính hyperbol như thế vào thế kỉ thứ mười [@rashed1990]. Thấu kính điện thoại là nhựa đúc phi cầu.

## Sắc sai

Tiêu cự có như nhau với mọi màu không? Chiết suất của thủy tinh giảm từ lam tới đỏ, như lăng kính của @sec:rfr-plates-prisms đã cho thấy. Theo @eq:lns-lensmaker, $1/f$ tỉ lệ với $n - 1$, nên ánh sáng lam hội tụ gần hơn ánh sáng đỏ. Đó là **sắc sai**. Ảnh của một điểm trắng có viền màu. Ở một phía của chỗ nét nhất, viền có màu đỏ, còn ở phía kia viền có màu lam.

Người làm thủy tinh đo độ tán sắc của chiết suất bằng số Abbe,
$$ V_\mathrm{d} = \frac{n_\mathrm{d} - 1}{n_\mathrm{F} - n_\mathrm{C}} , $$ {#eq:lns-abbe}
với các chiết suất ở vạch vàng d của heli (\qty{587.6}{nm}), vạch lam F của hiđrô (\qty{486.1}{nm}) và vạch đỏ C của hiđrô (\qty{656.3}{nm}). $V_\mathrm{d}$ nhỏ nghĩa là tán sắc mạnh. Vì $1/f$ tỉ lệ với $n - 1$, tiêu cự với ánh sáng lam và đỏ chênh nhau
$$ \Delta f = \frac{f}{V_\mathrm{d}} . $$ {#eq:lns-chromatic}
Thủy tinh crown N-BK7 có $V_\mathrm{d} = 64{,}17$ [@schott2014nbk7]. Vậy thấu kính N-BK7 có $f = \qty{100}{mm}$ hội tụ ánh sáng lam gần hơn ánh sáng đỏ \qty{1.56}{mm} (@fig:lns-chromatic).

::: figure fig:lns-chromatic {fig=e3-03-chromatic width=1}
(a) Thấu kính đơn bằng thủy tinh crown đưa ánh sáng lam (F, \qty{486.1}{nm}) tới tiêu điểm gần hơn ánh sáng đỏ (C, \qty{656.3}{nm}). Hình vẽ phóng đại độ chênh. (b) Thấu kính tiêu sắc: thấu kính hội tụ bằng thủy tinh crown dán với thấu kính phân kì yếu hơn bằng thủy tinh flint. Tia lam và tia đỏ gặp nhau tại một tiêu điểm.
:::

## Thấu kính tiêu sắc

Hai loại thủy tinh có số Abbe khác nhau có thể triệt tiêu lỗi này. Lấy thấu kính hội tụ bằng thủy tinh crown, có độ tụ $P_1$ và số Abbe $V_1$. Ghép sát nó với thấu kính phân kì bằng thủy tinh flint, có $P_2$ và $V_2$. Theo @eq:lns-chromatic, độ tụ của mỗi thấu kính thay đổi $P/V_\mathrm{d}$ từ đỏ tới lam. Các thay đổi này triệt tiêu nhau khi
$$ \frac{P_1}{V_1} + \frac{P_2}{V_2} = 0 , \qquad P_1 + P_2 = P . $$ {#eq:lns-achromat}
Hai điều kiện cho $P_1 = PV_1/(V_1 - V_2)$ và $P_2 = -PV_2/(V_1 - V_2)$. Với thấu kính tiêu sắc $P = 10{,}0\ \mathrm{D}$ làm từ N-BK7, với $V_1 = 64{,}17$, và thủy tinh flint N-F2, với $V_2 = 36{,}43$ [@schott2017nf2], ta được $P_1 = +23{,}13\ \mathrm{D}$ và $P_2 = -13{,}13\ \mathrm{D}$. Thấu kính crown mạnh hơn cả cặp tới hơn hai lần.

Thấu kính tiêu sắc đưa hai màu tới một tiêu điểm, còn các màu khác rơi ở gần đó. Hai mặt trong cong mạnh cũng giúp người thiết kế giảm quang sai cầu cùng lúc. Vật kính của kính thiên văn nhỏ hay của ống nhòm là một cặp thấu kính như vậy.

::: check chk:lns-aberrations
1. Dùng @eq:lns-ball-exact để tìm chỗ tia ở $h = \qty{2.0}{mm}$ cắt trục sau quả cầu của @ex:lns-ball-aberration.
2. Lỗ chắn làm bán kính chùm tia giảm một nửa. Bán kính vết mờ giảm đi bao nhiêu lần?
3. Vì sao ánh sáng lam hội tụ gần thấu kính hơn ánh sáng đỏ?
4. Thấu kính có $f = \qty{200}{mm}$ làm bằng thủy tinh có $V_\mathrm{d} = 50$. Tìm khoảng cách giữa tiêu điểm lam và tiêu điểm đỏ.
5. Trong thấu kính tiêu sắc crown và flint, thủy tinh nào làm thấu kính hội tụ, và vì sao nó phải mạnh hơn cả cặp?
:::

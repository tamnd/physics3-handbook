---
title: Bài tập
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/exercises.md
source_hash: "3596a69a"
translator: agent:m1ch12
reviewed_by: ""
---

## Tọa độ cyclic

::: exercise exr:noe-bowl-circle {level=1 kind=computation}
Một viên bi chạy vòng trong cái bát của @ex:noe-bowl, bán kính \qty{0.15}{m}, ở một độ cao không đổi. (a) Dùng cực tiểu của @eq:noe-bowl-ueff để chứng tỏ rằng ở góc $\theta$ tốc độ của nó là $v^2 = gR\sin^2\theta/\cos\theta$. (b) Tìm tốc độ ở nửa độ cao. (c) Kiểm tra (a) bằng các lực tác dụng lên viên bi: lực đẩy của cái bát theo bán kính, và trọng lực.
:::

::: exercise exr:noe-wrong-sign {level=2 kind=derivation}
Một sinh viên thế $\dot\phi = p_\phi/(mR^2\sin^2\theta)$ vào hàm Lagrange @eq:noe-bowl-lagrangian của viên bi, thay vì vào phương trình chuyển động. (a) Chứng tỏ rằng cách đó cho $\mathcal{L}' = \tfrac12 mR^2\dot\theta^2 + p_\phi^2/(2mR^2\sin^2\theta) + mgR\cos\theta$. (b) Tìm phương trình Lagrange của $\mathcal{L}'$ theo $\theta$, và so sánh nó với phương trình đúng. (c) Theo phương trình sai, viên bi của @ex:noe-bowl sẽ đi đâu? (d) Vì sao không được thế $p_\phi$ vào $\mathcal{L}$ trước khi lấy đạo hàm?
:::

::: exercise exr:noe-hole {level=2 kind=computation}
Một đĩa trượt \qty{0.10}{kg} trượt trên một mặt bàn nằm ngang nhẵn. Một sợi dây buộc vào nó đi qua một lỗ nhỏ trên bàn và giữ một vật \qty{0.20}{kg} treo bên dưới (@fig:noe-exr-hole). Dây luôn căng. (a) Viết hàm Lagrange theo khoảng cách $r$ từ đĩa trượt đến lỗ và góc $\phi$ của nó, rồi tìm tọa độ cyclic. (b) Đĩa trượt phải có tốc độ bao nhiêu để chạy theo một đường tròn bán kính \qty{0.30}{m}? (c) Thay vào đó, ở \qty{0.30}{m} nó chuyển động với \qty{1.5}{m/s} vuông góc với dây. Nó đến gần lỗ nhất bao nhiêu, và ở đó nó đi nhanh bao nhiêu?
:::

::: figure fig:noe-exr-hole {fig=m3-04-exr-hole width=0.6}
Một đĩa trượt trên mặt bàn nhẵn, buộc bằng một sợi dây qua một lỗ vào một vật treo bên dưới. Đĩa trượt ở khoảng cách $r$ đến lỗ và góc $\phi$; vật nâng lên đúng bằng quãng đĩa trượt đi ra.
:::

::: exercise exr:noe-boat {level=1 kind=computation}
Một người \qty{70}{kg} đứng ở đuôi một chiếc thuyền \qty{140}{kg} đang nổi yên trên mặt nước lặng. Người đó đi \qty{3.0}{m} lên mũi thuyền. Bỏ qua lực cản của nước. (a) Phép dời nào giữ nguyên hàm Lagrange của người và thuyền, và nó giữ đại lượng nào? (b) Thuyền dịch đi bao xa, và theo hướng nào?
:::

## Phép dời và phép quay

::: exercise exr:noe-helix {level=3 kind=derivation}
Một hạt cườm chuyển động không ma sát trên một sợi dây uốn thành đường xoắn ốc bán kính $a$, trục theo $z$. Mỗi vòng dây lên cao $2\pi b$, nên trên dây $z = b\phi$. Một trường lực không đổi qua một phép quay $\varepsilon$ quanh trục $z$ đi kèm với một độ nâng $b\varepsilon$, tức một chuyển động xoắn (@fig:noe-exr-helix). (a) Chứng tỏ rằng với một hạt có $U(\rho, \phi - z/b)$, đại lượng $L_z + bP_z$ được giữ, dù từng cái $L_z$ hay $P_z$ không nhất thiết được giữ. (b) Với một hạt cườm trên dây xoắn trong trọng trường đều theo $-z$, viết $\mathcal{L}$ với tọa độ $\phi$. $\phi$ có phải là tọa độ cyclic không? Tìm $\ddot\phi$. (c) So sánh hạt cườm với một vật trên mặt dốc: cái gì đóng vai trò góc nghiêng?
:::

::: figure fig:noe-exr-helix {fig=m3-04-exr-helix width=0.5}
Một đường xoắn ốc bán kính $a$, mỗi vòng lên cao $2\pi b$. Một phép quay $\varepsilon$ quanh trục đi kèm với độ nâng $b\varepsilon$ đưa đường xoắn trùng lại chính nó.
:::

::: exercise exr:noe-comet {level=1 kind=context}
Sao chổi Halley đến gần Mặt Trời nhất \qty{0.586}{au} và đi ra xa nhất \qty{35.1}{au}. Ở cả hai điểm đó nó chuyển động vuông góc với đường nối đến Mặt Trời. (a) Đối xứng nào cố định tỉ số tốc độ của nó ở hai điểm này? (b) Tìm tỉ số đó. (c) Tỉ số có đổi không nếu Mặt Trời nặng gấp đôi?
:::

::: exercise exr:noe-cone-circle {level=1 kind=computation}
Một hạt cườm chạy vòng bên trong mặt nón của @ex:noe-cone với \qty{1.2}{m/s}, ở một độ cao không đổi. (a) Nó ở độ cao bao nhiêu so với mũi nón? (b) Nó bị đẩy nhẹ xuống phía mũi nón. Dùng $L_z$ và năng lượng để giải thích vì sao nó quay lên lại.
:::

## Thời gian và hàm năng lượng

::: exercise exr:noe-euler-k {level=2 kind=derivation}
Cho $K = \tfrac12\sum_{jk}a_{jk}(q)\,\dot q_j\dot q_k + \sum_j b_j(q, t)\,\dot q_j + c(q, t)$, tổng $K_2 + K_1 + K_0$ của @eq:noe-h-split. (a) Chứng tỏ rằng $\sum_j\dot q_j\,\partial K_2/\partial\dot q_j = 2K_2$ và $\sum_j\dot q_j\,\partial K_1/\partial\dot q_j = K_1$. (b) Từ đó suy ra @eq:noe-h-split. (c) Tìm $K_2$, $K_1$ và $K_0$ cho một hạt trong mặt phẳng, với $x$ đo từ một điểm chuyển động dọc theo $x$ với tốc độ không đổi $u$.
:::

::: exercise exr:noe-rod {level=2 kind=computation}
Một hạt cườm \qty{5.0}{g} trượt không ma sát trên một thanh thẳng mà một động cơ quay trong mặt phẳng nằm ngang với tốc độ góc không đổi $\Omega = \qty{5.0}{rad/s}$ quanh một đầu (@fig:noe-exr-rod). Lúc đầu nó nằm yên trên thanh, cách trục \qty{0.050}{m}. (a) Viết $\mathcal{L}$ theo khoảng cách $r$ dọc theo thanh, rồi tìm $h$ và $E$. (b) Chứng tỏ rằng $r = r_0\cosh\Omega t$. (c) Khi hạt cườm ra đến \qty{0.20}{m}, tìm thời điểm đó, tốc độ của nó dọc theo thanh, và công động cơ đã sinh ra.
:::

::: figure fig:noe-exr-rod {fig=m3-04-exr-rod width=0.6}
Một hạt cườm trên một thanh mà động cơ quay với tốc độ góc không đổi $\Omega$ trong mặt phẳng nằm ngang, nhìn từ trên xuống. Hạt cườm ở khoảng cách $r$ dọc theo thanh; đường đi của nó trên mặt bàn là một đường xoắn.
:::

::: exercise exr:noe-hoop-slow {level=1 kind=computation}
Bây giờ vòng của @ex:noe-hoop-energy quay với \qty{6.0}{rad/s}. Hạt cườm được thả không vận tốc trên vòng ở $30^\circ$. (a) Tốc độ quay này lớn hơn hay nhỏ hơn $\Omega_\mathrm{c}$? (b) Hạt cườm quay đầu ở đâu? (c) Động cơ sinh bao nhiêu công khi hạt cườm đi từ $30^\circ$ xuống đáy? Ai sinh công lên ai?
:::

::: exercise exr:noe-rising-support {level=3 kind=derivation}
Điểm treo của một con lắc chiều dài $l$ đi lên với tốc độ không đổi $u$, nên quả nặng ở $(l\sin\theta,\ ut - l\cos\theta)$. (a) Chứng tỏ rằng $\mathcal{L} = \tfrac12 ml^2\dot\theta^2 + mul\sin\theta\,\dot\theta + \tfrac12 mu^2 - mg(ut - l\cos\theta)$. (b) Tìm $h$ và $\mathrm{d}h/\mathrm{d}t$ từ @eq:noe-energy-rate. (c) Chứng tỏ rằng $\mathcal{L}$ khác hàm Lagrange của con lắc có điểm treo cố định một đạo hàm toàn phần, nên các dao động như nhau (@sec:act-constraints). (d) Sự thay đổi của $h$ trong (b) có phải là dấu hiệu của một chuyển động mới không? Nó đo cái gì?
:::

## Định lí Noether

::: exercise exr:noe-slope-shift {level=1 kind=computation}
Xét các đĩa trượt của @ex:noe-slope, tổng khối lượng \qty{0.50}{kg}, trên mặt dốc $10^\circ$. (a) Phép dời một đoạn $\varepsilon$ xuống dốc làm $\mathcal{L}$ thay đổi $Mg\sin\alpha\,\varepsilon$. Viết lượng này dưới dạng $\varepsilon\,\mathrm{d}F/\mathrm{d}t$ và tìm đại lượng bảo toàn $Q$ của @eq:noe-noether. (b) Lúc đầu $P_y$ bằng không. Tìm nó lúc \qty{0.50}{s}.
:::

::: exercise exr:noe-skaters {level=1 kind=computation}
Hai người trượt băng \qty{50}{kg} và \qty{75}{kg} đứng yên trên mặt băng nhẵn, ở $x = 0$ và $x = \qty{1.0}{m}$. Họ đẩy nhau ra, và người nhẹ hơn chạy đi với \qty{-1.5}{m/s}. (a) Tìm đại lượng bảo toàn $Pt - MX$ của phép đổi vận tốc. (b) Tìm tốc độ của người nặng hơn, và vị trí của cả hai sau \qty{4.0}{s}. (c) Kiểm tra rằng khối tâm không dịch chuyển.
:::

::: exercise exr:noe-plane-turn {level=2 kind=derivation}
Hàm Lagrange $\mathcal{L}(x, y, \dot x, \dot y)$ của một hạt trong mặt phẳng không đổi dưới phép quay $\delta x = -\varepsilon y$, $\delta y = \varepsilon x$. (a) Chứng tỏ rằng $Q = xp_y - yp_x$ được giữ. (b) Với $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2) - U(x^2 + y^2)$, chứng tỏ rằng $Q = L_z$. (c) Một điện tích $q$ trong từ trường đều $B$ dọc theo $z$ có $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2) + \tfrac12 qB(x\dot y - y\dot x)$. Coi điều này là đã biết. Kiểm tra rằng nó không đổi dưới phép quay, và tìm $Q$. Nó có phải là mômen động lượng $m(x\dot y - y\dot x)$ không?
:::

::: exercise exr:noe-mercury {level=1 kind=context}
Trục lớn của quỹ đạo Sao Thủy quay thêm khoảng 43 giây cung mỗi thế kỉ so với mức mà lực kéo của các hành tinh khác giải thích được. (a) Phần quay thêm này cần bao lâu để đưa trục quay trọn một vòng? (b) Sao Thủy đi quanh Mặt Trời trong 88 ngày. Phần quay thêm này làm trục quay bao nhiêu trong một vòng quỹ đạo?
:::

## Đối xứng ẩn

::: exercise exr:noe-ex-ey {level=2 kind=derivation}
Với đĩa trượt của @eq:noe-puck, xét họ $\delta x = \varepsilon\dot x$, $\delta y = -\varepsilon\dot y$. (a) Chứng tỏ rằng nó làm $\mathcal{L}$ thay đổi một đạo hàm toàn phần, và tìm $F$. (b) Tìm đại lượng bảo toàn $Q$, và cho biết nó là hằng số nào trong các hằng số của @sec:noe-hidden.
:::

::: exercise exr:noe-puck-axes {level=2 kind=derivation}
(a) Với quỹ đạo $x = a\cos\omega t$, $y = b\sin\omega t$ của đĩa trượt @eq:noe-puck, tìm $A_{xx}$, $A_{yy}$ và $A_{xy}$. (b) Quay quỹ đạo một góc $\beta$. Vì sao hai giá trị $\lambda$ thỏa mãn $(A_{xx} - \lambda)(A_{yy} - \lambda) = A_{xy}^2$ vẫn là $\tfrac12 ka^2$ và $\tfrac12 kb^2$? (c) Chứng tỏ rằng $L_z = m\omega ab$.
:::

::: exercise exr:noe-lissajous {level=2 kind=computation}
Một đĩa trượt \qty{0.10}{kg} trên bàn đệm khí được giữ bằng lò xo $k_x = \qty{1.0}{N/m}$ theo $x$ và $k_y = \qty{4.0}{N/m}$ theo $y$. Nó bắt đầu ở $(\qty{0.10}{m}, 0)$ với vận tốc $(0, \qty{0.40}{m/s})$ (@fig:noe-exr-lissajous). (a) Tìm $x(t)$ và $y(t)$, và chứng tỏ rằng quỹ đạo khép kín. Sau bao lâu? (b) Tìm $L_z$ lúc đầu và khi đĩa trượt đi qua chốt. (c) Những đại lượng nào trong $A_{xx}$, $A_{yy}$, $A_{xy}$, $L_z$ được giữ?
:::

::: figure fig:noe-exr-lissajous {fig=m3-04-exr-lissajous width=0.6}
Đĩa trượt của @exr:noe-lissajous, tính trong một chu kì. Quỹ đạo của nó là một hình số tám đi qua chốt.
:::

::: exercise exr:noe-runge-lenz {level=3 kind=derivation}
Một hành tinh khối lượng $m$ chuyển động trong thế năng $U = -\kappa/r$, nên $\dot{\mathbf{p}} = -\kappa\mathbf{r}/r^3$ và $\mathbf{L}$ không đổi. (a) Chứng tỏ rằng $\mathbf{A}$ của @eq:noe-runge-lenz không đổi. (b) Gọi $\phi$ là góc giữa $\mathbf{r}$ và $\mathbf{A}$. Từ $\mathbf{A}\cdot\mathbf{r}$, chứng tỏ rằng $r = (L^2/m\kappa)/(1 + e\cos\phi)$ với $e = A/(m\kappa)$, một elip khi $e < 1$. (c) Tìm $\mathbf{A}$ cho quỹ đạo tròn.
:::

## Vòng quay

::: exercise exr:noe-hoop-camera {level=2 kind=computation}
Một điện thoại quay phim vòng của @sec:noe-hoop-lab, bán kính \qty{0.12}{m}, từ \qty{0.80}{m}, ngang tầm tâm vòng. Hạt cườm nằm yên ở $50^\circ$ (@fig:noe-exr-camera). (a) Tìm độ sâu của nó dưới tâm, và khoảng cách lớn nhất của nó đến mặt phẳng qua trục vuông góc với hướng nhìn của máy ảnh. (b) Một khung hình cho góc bao nhiêu khi hạt cườm ở gần nhất, ở xa nhất, và khi vòng nghiêng $45^\circ$ so với máy ảnh? (c) Điện thoại phải ở xa bao nhiêu để khung hình tệ nhất sai dưới $1^\circ$?
:::

::: figure fig:noe-exr-camera {fig=m3-04-exr-camera width=0.8}
Vòng của @exr:noe-hoop-camera nhìn từ trên, không theo tỉ lệ. Khi vòng quay, hạt cườm chạy trên một đường tròn quanh trục, lúc gần điện thoại hơn, lúc xa hơn.
:::

::: exercise exr:noe-friction-band {level=2 kind=computation}
Vòng của @sec:noe-hoop-lab quay với \qty{10}{rad/s}, và ma sát giữa hạt cườm và dây có $\mu = 0{,}1$. (a) Tìm lực trên một đơn vị khối lượng dọc theo dây do trọng lực và chuyển động quay gây ra ở $20^\circ$, $35^\circ$ và $48^\circ$. Tìm cả lực ép của dây trên một đơn vị khối lượng. (b) Hạt cườm có thể nằm yên ở đâu? (@fig:noe-exr-band.) (c) Ở \qty{8}{rad/s} nó có thể nằm yên ở đâu?
:::

::: figure fig:noe-exr-band {fig=m3-04-exr-band width=0.7}
Vòng của @exr:noe-friction-band ở \qty{10}{rad/s}, tính bằng máy. Lực trên một đơn vị khối lượng dọc theo dây hướng về đáy (đen) và $\mu$ lần lực ép của dây (xám, cả hai dấu). Hạt cườm có thể nằm yên ở nơi đường đen nằm giữa hai đường xám: từ đáy đến $48^\circ$.
:::

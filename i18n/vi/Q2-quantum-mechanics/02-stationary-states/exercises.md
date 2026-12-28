---
title: Bài tập
source: content/Q2-quantum-mechanics/02-stationary-states/exercises.md
source_hash: "d5594d77"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Với electron trong hộp, hãy dùng $h^2/8m_\mathrm{e} = \qty{0.376}{eV.nm^2}$.

## Trạng thái có một năng lượng

::: exercise exr:sst-scale (Một electronvôn) {level=1 kind=computation}
(a) Một hộp phải rộng bao nhiêu để trạng thái thấp nhất của electron có năng lượng $\qty{1.0}{eV}$? (b) Proton nặng gấp 1836 lần. Với cùng năng lượng thấp nhất ấy, hộp của nó rộng bao nhiêu? (c) So hai bề rộng này với khoảng cách giữa hai nguyên tử trong tinh thể, khoảng $\qty{0.25}{nm}$. Trong chất rắn, hạt nào trong hai hạt có các mức năng lượng tách rời nhau cỡ này?
:::

::: exercise exr:sst-floor (Nâng đáy lên) {level=2 kind=derivation}
Có người cộng cùng một hằng số $W$ vào thế năng ở mọi nơi. (a) Chứng minh rằng mỗi $\psi_n$ vẫn là nghiệm của @eq:sst-tise, và tìm năng lượng mới của nó. (b) Chu kì của mỗi đồng hồ thay đổi thế nào? (c) Một electron ở trong chồng chất của hai trạng thái. Chứng minh rằng ở mọi thời điểm, mật độ của nó vẫn như trước. (d) Một bạn muốn đo tốc độ quay của đồng hồ của một trạng thái dừng. Bạn trả lời thế nào?
:::

::: exercise exr:sst-push (Lực đẩy lên vách) {level=2 kind=computation}
Một electron ở trạng thái thấp nhất của một hộp $a = \qty{1.0}{nm}$. Bạn dịch vách phải ra ngoài thật chậm, trong nhiều vòng quay của đồng hồ. Khi đó electron luôn ở trạng thái thấp nhất. (a) Năng lượng giảm khi hộp rộng ra. Chứng minh rằng electron đẩy vách với lực $F = 2E_1/a$, và tính lực ấy. (b) Một quả bóng có động năng $K$ bay qua bay lại giữa hai vách. Chứng minh rằng lực đẩy trung bình của nó lên một vách cũng là $2K/a$. (c) Khi hộp rộng $\qty{2.0}{nm}$, electron đã mất bao nhiêu năng lượng? (d) Trong @ex:sst-doubled, hộp cũng rộng ra từ $a$ đến $2a$, thế mà electron không mất gì. Giải thích sự khác nhau ấy.
:::

## Dựng một trạng thái bất kì từ các trạng thái của hộp

::: exercise exr:sst-mix (Hai biên độ) {level=1 kind=computation}
Một electron trong hộp $\qty{1.0}{nm}$ có hàm sóng $\Psi(x,0) = 0{,}6\,\psi_1 + 0{,}8i\,\psi_2$. (a) Nó đã chuẩn hoá chưa? (b) Phép đo năng lượng cho $E_1$, $E_2$ và $E_3$ với những xác suất nào? (c) Tìm năng lượng trung bình. (d) Có người nhân cả hàm sóng với $i$. Câu trả lời nào của bạn thay đổi?
:::

::: exercise exr:sst-half-box (Electron ở nửa bên trái) {level=2 kind=computation}
Lúc $t = 0$, một electron trải đều trên nửa trái của hộp, còn nửa phải trống, @fig:sst-ex-half-box. (a) Tìm độ cao của $\Psi$. (b) Chứng minh rằng $c_n = \frac{2}{n\pi}\left(1 - \cos\frac{n\pi}{2}\right)$. (c) Tìm $|c_n|^2$ với $n$ từ 1 đến 4. (d) Tìm $n^2|c_n|^2$ với các $n$ lẻ. Kết quả này nói gì về năng lượng trung bình? (e) Đặc điểm nào của khởi đầu gây ra điều đó?
:::

::: figure fig:sst-ex-half-box {fig=q2-02-ex-half-box width=0.8}
Khởi đầu trong @exr:sst-half-box (nét đứt), và tổng của tám số hạng đầu tiên của nó.
:::

::: exercise exr:sst-orthogonal (Năng lượng khác nhau, không chồng phủ) {level=2 kind=derivation}
Hai trạng thái liên kết $\psi_m$ và $\psi_n$ của cùng một giếng, cả hai đều thực, có năng lượng $E_m$ và $E_n$. (a) Từ @eq:sst-tise, chứng minh rằng $\frac{\mathrm{d}}{\mathrm{d}x}\left(\psi_m\psi_n' - \psi_m'\psi_n\right) = \frac{2m}{\hbar^2}(E_m - E_n)\,\psi_m\psi_n$. (b) Lấy tích phân cả hai vế trên toàn đường thẳng. Vế trái bằng bao nhiêu? (c) Khi $E_m \ne E_n$, ta suy ra điều gì về độ chồng phủ của hai trạng thái? (d) Bạn đã dùng hình dạng của giếng ở chỗ nào?
:::

## Chuyển động từ những trạng thái đứng yên

::: exercise exr:sst-narrow (Hẹp đi một nửa) {level=1 kind=computation}
Hộp trong @ex:sst-slosh được làm hẹp đi một nửa, còn $\qty{0.50}{nm}$, và electron lại ở trong tổng hai phần bằng nhau của hai trạng thái thấp nhất. (a) Tìm chu kì mới mà không tính lại các năng lượng. (b) Bây giờ vị trí trung bình lệch xa nhất bao nhiêu? (c) Tốc độ lớn nhất thay đổi thế nào? (d) Tìm bước sóng của ánh sáng ứng với dao động này. Mắt có nhìn thấy nó không?
:::

::: exercise exr:sst-phase-start (Cùng năng lượng, khác khởi đầu) {level=2 kind=derivation}
Một electron trong hộp $\qty{1.0}{nm}$ có $\Psi(x,0) = (\psi_1 + i\psi_2)/\sqrt{2}$. (a) Chứng minh rằng mật độ của nó là $\tfrac12\psi_1^2 + \tfrac12\psi_2^2 + \psi_1\psi_2\sin(2\pi t/T)$. (b) Lúc $t = 0$, vị trí trung bình ở đâu, và nó chuyển động về phía nào trước? (c) Tìm động lượng trung bình lúc $t = 0$, kèm theo dấu. (d) So sánh các kết quả đo năng lượng với những kết quả của trạng thái trong @ex:sst-slosh. Pha của các biên độ cho bạn biết điều gì mà các xác suất $|c_n|^2$ không cho biết?
:::

::: exercise exr:sst-odd-pair (Trạng thái co giãn) {level=2 kind=computation}
Một electron trong hộp $\qty{1.0}{nm}$ ở trạng thái $\Psi(x,0) = (\psi_1 + \psi_3)/\sqrt{2}$, @fig:sst-ex-odd-pair. (a) Tìm chu kì của mật độ. (b) Chứng minh rằng mật độ ở chính giữa hộp là $\frac{2}{a}\left(1 - \cos\frac{2\pi t}{T}\right)$. (c) Vì sao vị trí trung bình không chuyển động? (d) Một điện tích chuyển động như thế có tác dụng như một ăng-ten, giống điện tích trong @ex:sst-slosh, không?
:::

::: figure fig:sst-ex-odd-pair {fig=q2-02-ex-odd-pair width=1}
Mật độ của trạng thái trong @exr:sst-odd-pair lúc đầu, sau một phần tư chu kì và sau nửa chu kì.
:::

::: exercise exr:sst-mirror (Ảnh trong gương) {level=3 kind=derivation}
Một bó sóng bắt đầu trong hộp với hàm sóng $\Psi(x,0)$. (a) Chứng minh rằng sau nửa thời gian hồi sinh, hàm sóng là $-\Psi(a - x, 0)$. (b) Chứng minh rằng sau một phần tư thời gian hồi sinh, nó là
$$ \Psi\left(x, \tfrac14 T_\mathrm{rev}\right) = \frac{1 - i}{2}\,\Psi(x,0) - \frac{1 + i}{2}\,\Psi(a - x,0) . $$
(c) Lúc đầu bó sóng hẹp và nằm ở nửa trái. Tại thời điểm một phần tư, bạn thấy electron ở đâu, với những xác suất nào? (d) Lúc ấy có một electron hay hai electron?
:::

## Tự tay giải giếng hữu hạn

::: exercise exr:sst-read-circle (Đọc một đường tròn) {level=1 kind=data}
@fig:sst-ex-circle vẽ đường tròn của một giếng dành cho electron. Giếng rộng $\qty{0.60}{nm}$. (a) Đọc $z_0$, và tìm độ sâu của giếng. (b) Có bao nhiêu trạng thái liên kết? Kiểm tra bằng @eq:sst-count. (c) Đọc $z$ của trạng thái thấp nhất và của trạng thái cao nhất, rồi tìm cả hai năng lượng. (d) Phải tăng độ sâu thêm bao nhiêu để có trạng thái thứ năm?
:::

::: figure fig:sst-ex-circle {fig=q2-02-ex-circle width=0.8}
Đường tròn của giếng trong @exr:sst-read-circle, với các nhánh của trạng thái chẵn (liền nét) và của trạng thái lẻ (đứt nét).
:::

::: exercise exr:sst-single (Chỉ đủ chỗ cho một) {level=1 kind=computation}
(a) Chứng minh rằng một giếng sâu $U_0$ có đúng một trạng thái liên kết nếu nó hẹp hơn $a = \pi\hbar/\sqrt{2mU_0}$. (b) Tính bề rộng này cho electron với $U_0 = \qty{10}{eV}$, và với $U_0 = \qty{1.0}{eV}$. (c) Chứng minh rằng một hộp rộng như thế, có vách cao vô hạn, có $E_1 = U_0$.
:::

::: exercise exr:sst-tail (Phần ở ngoài giếng) {level=2 kind=derivation}
Lấy một trạng thái chẵn của giếng hữu hạn, $\cos kx$ ở trong giếng và $\cos(ka/2)\,e^{-\kappa(x - a/2)}$ ở ngoài, bên phải. (a) Chứng minh rằng diện tích dưới $\psi^2$ ở ngoài giếng, tính cả hai bên, là $\cos^2 z/\kappa$. (b) Chứng minh rằng diện tích ở trong giếng là $\frac{a}{2} + \frac{\sin z\cos z}{k}$. (c) Dùng $\kappa = k\tan z$ để chứng minh rằng hai diện tích cộng lại bằng $\frac{a}{2} + \frac{1}{\kappa}$. (d) Suy ra @eq:sst-outside. Dùng $\cos^2 z = E/U_0$.
:::

::: exercise exr:sst-deuteron (Hạt nhân vừa đủ liên kết) {level=3 kind=computation}
Deuteron gồm một proton và một neutron, liên kết với nhau chỉ với $B = \qty{2.22}{MeV}$. Một mô hình đơn giản có một toạ độ, là khoảng cách $r$ giữa hai hạt. Hàm $u(r)$ tuân theo @eq:sst-tise với khối lượng bằng một nửa khối lượng của một nuclôn, $m = \qty{8.37e-28}{kg}$, và $u = 0$ tại $r = 0$, @fig:sst-ex-half-well. Lực giữa hai hạt chỉ tác dụng khi $r < R = \qty{2.1}{fm}$. Ở đó thế năng thấp hơn giá trị ở ngoài một lượng $U_0$. (a) Những trạng thái nào của một giếng đầy đủ rộng $2R$ thoả mãn điều kiện tại $r = 0$? (b) Nửa giếng phải sâu bao nhiêu thì mới giữ được ít nhất một trạng thái? (c) Tìm $U_0$ cho ra đúng $B$ đã đo. (d) Đuôi dài bao nhiêu, và nó nói gì về kích thước của deuteron?
:::

::: figure fig:sst-ex-half-well {fig=q2-02-ex-half-well width=0.8}
Mô hình của @exr:sst-deuteron: một vách cứng tại $r = 0$, một giếng sâu $U_0$ cho đến $r = R$, và hàm $u(r)$ của trạng thái liên kết.
:::

## Đọc hàm sóng từ thế năng

::: exercise exr:sst-sketches (Ba hình vẽ sai) {level=1 kind=data}
Một hộp có đáy là một bậc: nửa phải cao hơn nửa trái. Bốn bạn học sinh vẽ trạng thái thứ ba từ dưới lên, @fig:sst-ex-sketches. Năng lượng nằm cao hơn bậc. Chỉ một hình có thể đúng. Tìm hình ấy, và nói mỗi hình còn lại sai ở đâu.
:::

::: figure fig:sst-ex-sketches {fig=q2-02-ex-sketches width=1}
Bốn hình vẽ trạng thái thứ ba trong một hộp có một bậc ở đáy. Khối màu xám là phần đáy nâng cao.
:::

::: exercise exr:sst-neutron (Neutron trên một tấm gương) {level=2 kind=context}
Các neutron chậm nảy trên một tấm kính mài nhẵn như quả bóng nảy trên sàn. Phía trên tấm kính, thế năng là $mgy$, với $mg = \qty{0.1025}{peV/\micro m}$, @fig:sst-ex-neutron. Trạng thái thấp nhất có năng lượng $\qty{1.41}{peV}$. (a) Một quả bóng có năng lượng này rơi từ độ cao nào? (b) Phác hoạ hai trạng thái thấp nhất theo các quy tắc của @sec:sst-shape. (c) Tìm tốc độ của một neutron có năng lượng này tại tấm kính, và bước sóng của nó ở đó. Khối lượng là $\qty{1.675e-27}{kg}$. (d) Năm 2002, một nhóm ở Grenoble cho neutron bay giữa tấm kính và một trần nhám nuốt mất các neutron chạm vào nó [@nesvizhevsky2002]. Khi khe hở nhỏ hơn khoảng $\qty{15}{\micro m}$, không có neutron nào đi qua. Vì sao?
:::

::: figure fig:sst-ex-neutron {fig=q2-02-ex-neutron width=0.8}
Thế năng của một neutron ở trên một tấm cứng, và năng lượng của trạng thái thấp nhất.
:::

## Giếng nào cũng giải được bằng ma trận

::: exercise exr:sst-three-points (Ba điểm) {level=1 kind=computation}
Lấy hộp $\qty{1.0}{nm}$ với chỉ ba điểm bên trong, nên $h = \qty{0.25}{nm}$. (a) Tìm $\varepsilon$ của electron. (b) Viết ma trận. (c) Các trạng thái chẵn có các giá trị $(u, v, u)$. Tìm hai mức chẵn. (d) Mức nào ứng với $(1, 0, -1)$? (e) So sánh ba mức với các mức thật: 0,376; 1,504 và $\qty{3.384}{eV}$.
:::

::: exercise exr:sst-grid-test (Tin được bao nhiêu chữ số) {level=2 kind=data}
Thế năng $U = F|x|$ với $F = \qty{10}{eV/nm}$ trông như chữ V, @fig:sst-ex-vee. Với một electron, chương trình cho các giá trị sau của $E_1$: $\qty{1.5882}{eV}$ khi $h = \qty{0.02}{nm}$, rồi $\qty{1.5905}{eV}$ khi $\qty{0.01}{nm}$, và $\qty{1.5910}{eV}$ khi $\qty{0.005}{nm}$. (a) Sai số giảm theo $h$ hay theo $h^2$? (b) Hãy ước lượng giá trị khi bước bằng không. (c) Các điểm quay lui của trạng thái thứ nhất ở đâu? (d) Hãy kết hợp $F$ và $\hbar^2/2m$ thành một năng lượng. (e) Dùng câu (d) để tìm $E_1$ khi dốc đứng hơn 8 lần, không cần chương trình.
:::

::: figure fig:sst-ex-vee {fig=q2-02-ex-vee width=0.8}
Thế năng của @exr:sst-grid-test với ba trạng thái đầu tiên.
:::

::: exercise exr:sst-spring-steps (Một lò xo trong chương trình) {level=2 kind=data}
Một sinh viên đặt $U_j = Kx_j^2$ vào danh sách `u`. Với electron và $K = \qty{5}{eV/nm^2}$, chương trình cho các mức 0,4364; 1,3092; 2,1819 và $\qty{3.0545}{eV}$. Với $K = \qty{20}{eV/nm^2}$, nó cho 0,873; 2,619; 4,364 và $\qty{6.110}{eV}$. (a) Bạn nhận thấy gì trong dãy số thứ nhất? (b) Khoảng cách giữa hai mức phụ thuộc vào $K$ thế nào? (c) Một quả bóng gắn vào lò xo này dao động với $\omega = \sqrt{2K/m}$. Hãy so sánh $\hbar\omega$ với khoảng cách ấy khi $K = \qty{5}{eV/nm^2}$. (d) Một electron bắt đầu trong một tổng bất kì của các trạng thái này. Khi nào mật độ của nó lại giống như lúc đầu?
:::

::: exercise exr:sst-chain (Mọi mức của một cái lưới) {level=3 kind=derivation}
Một hộp rộng $a$ có $N$ điểm bên trong, nên $a = (N + 1)h$. (a) Chứng tỏ rằng $\psi_j = \sin(jkh)$ thoả mãn @eq:sst-grid với $U = 0$, và tìm $E(k)$. (b) Những $k$ nào vừa khớp với hộp? Có bao nhiêu trạng thái khác nhau? (c) Suy ra @eq:sst-grid-error từ $E(k)$ của bạn. (d) Năng lượng lớn nhất mà một cái lưới có thể có là bao nhiêu? Nó ứng với sóng nào? (e) Một hạt không ở trên lưới có những mức cao đến bất kì năng lượng nào. Chương trình làm gì với một trạng thái có nửa bước sóng ngắn hơn $h$?
:::

## Hai giếng cạnh nhau

::: exercise exr:sst-read-split (Đọc một độ tách) {level=1 kind=data}
Hai giếng $\qty{0.4}{nm}$, $\qty{5}{eV}$ đứng cạnh nhau. @fig:sst-ex-split cho độ tách $\Delta$ của cặp mức thấp nhất với bốn cái rào. Một giếng đơn có mức $\qty{1.11}{eV}$. (a) Đọc $\Delta$ với các rào 0,2 và $\qty{0.5}{nm}$. (b) Tìm $\kappa$ từ hai giá trị ấy. (c) So sánh nó với $\kappa$ tính từ mức năng lượng. (d) Dự đoán $\Delta$ với rào $\qty{0.6}{nm}$. (e) Khi ấy electron cần bao lâu để sang bên kia?
:::

::: figure fig:sst-ex-split {fig=q2-02-ex-split width=0.8}
Độ tách của cặp mức thấp nhất với hai giếng $\qty{0.4}{nm}$, $\qty{5}{eV}$, trên thang lôgarit.
:::

::: exercise exr:sst-nd3 (Hiđrô nặng hơn) {level=1 kind=computation}
Trong $\mathrm{ND_3}$, mỗi nguyên tử hiđrô của amoniac được thay bằng đơteri. Vạch phổ khi ấy nằm ở gần $\qty{1.6}{GHz}$ chứ không ở gần $\qty{23.87}{GHz}$. (a) Tìm độ tách. (b) Tìm thời gian để sang bên kia. (c) Thế năng của hai phân tử như nhau, vì nó do các electron và các điện tích tạo ra. Vậy vì sao độ tách lại nhỏ hơn nhiều đến thế?
:::

::: exercise exr:sst-warm (Khí ấm trên hai bậc) {level=2 kind=context}
Trong một chất khí ở nhiệt độ $T$, tỉ số giữa số phân tử ở hai mức là $e^{-\Delta/k_\mathrm{B}T}$. (a) So sánh $k_\mathrm{B}T$ ở $\qty{300}{K}$ với độ tách của amoniac. (b) Cứ 1000 phân tử ở trạng thái dưới thì có bao nhiêu phân tử ở trạng thái trên? (c) Một sóng $\qty{23.87}{GHz}$ nâng một phân tử lên từ trạng thái dưới, hoặc kéo một phân tử xuống từ trạng thái trên. Hai việc ấy có xác suất như nhau. Phần nào trong số phân tử của cặp mức có ích cho sự hấp thụ? (d) Sóng ấy làm gì trong một chất khí mà phần lớn phân tử ở trạng thái trên?
:::

::: exercise exr:sst-three-wells (Ba giếng một hàng) {level=3 kind=derivation}
Ba giếng giống nhau đứng thành một hàng, @fig:sst-ex-three. Trong một mô hình đơn giản, mỗi trạng thái được cho bởi các biên độ $u$, $v$, $w$ của nó trong ba giếng. Một giếng đơn có mức $E_1$. Mỗi cái rào nối hai giếng cạnh nhau. Với hai giếng, mô hình phải cho các mức $E_1 \mp \Delta/2$. (a) Chứng tỏ rằng ma trận $\begin{pmatrix} E_1 & -\Delta/2 \\ -\Delta/2 & E_1 \end{pmatrix}$ làm được điều đó. (b) Viết ma trận cho ba giếng. (c) Tìm các mức và các trạng thái của nó. Hãy dùng gương. (d) Với ba giếng $\qty{0.5}{nm}$, $\qty{10}{eV}$ và các rào $\qty{0.2}{nm}$, chương trình cho 0,9374; 0,9605 và $\qty{0.9839}{eV}$. So sánh với mô hình của bạn. (e) Trong một tinh thể có $10^8$ giếng một hàng. Bạn chờ đợi các mức trông ra sao?
:::

::: figure fig:sst-ex-three {fig=q2-02-ex-three width=0.8}
Ba giếng của @exr:sst-three-wells, với các biên độ $u$, $v$ và $w$ của ba bướu.
:::

## Những cái giếng làm bằng tinh thể

::: exercise exr:sst-layer (Đặt làm một màu) {level=1 kind=data}
@fig:sst-ex-thickness cho năng lượng của vạch thứ nhất của một lớp GaAs ở $\qty{2}{K}$. (a) Một nhà sản xuất muốn ánh sáng $\qty{780}{nm}$. Tìm năng lượng photon của nó, rồi đọc bề dày của lớp. (b) Thêm một mặt phẳng nguyên tử thì lớp dày thêm $\qty{0.28}{nm}$. Bước sóng thay đổi khoảng bao nhiêu? (c) Có lớp GaAs nào cho vạch thứ nhất ở $\qty{850}{nm}$ không?
:::

::: figure fig:sst-ex-thickness {fig=q2-02-ex-thickness width=0.8}
Năng lượng photon của vạch thứ nhất theo bề dày của lớp, tính từ @eq:sst-photon. Đường đứt nét: năng lượng mà một tinh thể dày cần đến.
:::

::: exercise exr:sst-one-level (Chỉ một mức cho electron) {level=2 kind=computation}
Trong một lớp GaAs, electron có khối lượng $0{,}067\,m_\mathrm{e}$ và độ sâu $\qty{0.155}{eV}$. Với lỗ trống, các giá trị là $0{,}38\,m_\mathrm{e}$ và $\qty{0.095}{eV}$. (a) Mỏng hơn bề dày nào thì electron chỉ có một trạng thái liên kết? (b) Ở bề dày ấy lỗ trống có bao nhiêu trạng thái? (c) Bạn chờ đợi bao nhiêu vạch từ một lớp như thế? (d) Vì sao không có bề dày nào làm mất được mức cuối cùng?
:::

::: exercise exr:sst-grain (Một hạt tinh thể phát sáng) {level=2 kind=context}
Một khối lập phương tí hon của tinh thể cađimi selenua giữ một electron và một lỗ trống theo cả ba chiều. Mỗi chiều cộng thêm năng lượng của một hộp có vách cứng. Năng lượng để bứt electron ra là $E_\mathrm{g} = \qty{1.74}{eV}$, và hai khối lượng là $0{,}13\,m_\mathrm{e}$ và $0{,}45\,m_\mathrm{e}$. (a) Chứng tỏ rằng với khối lập phương cạnh $L$, năng lượng photon thấp nhất là $E_\mathrm{g} + C/L^2$, với $C = \qty{11.2}{eV.nm^2}$. (b) $L$ nào cho ánh sáng đỏ $\qty{620}{nm}$? $L$ nào cho ánh sáng xanh lam $\qty{480}{nm}$? (c) Trong một mẻ thật, cỡ của các hạt chênh nhau 5 phần trăm. Bước sóng của ánh sáng xanh lam chênh nhau bao nhiêu? (d) Vách thật có độ cao hữu hạn. Để có cùng một màu, hạt thật phải lớn hơn hay nhỏ hơn kết quả của bạn?
:::

## Thực hành: hai ống dùng chung một âm thanh

::: exercise exr:sst-find-hole (Tìm cái lỗ) {level=2 kind=data}
Một người bạn nối hai ống kín $\qty{250}{mm}$ qua một vòng đệm và không cho bạn biết cỡ của lỗ. Đường kính trong của ống là $\qty{36.4}{mm}$, vòng đệm dày $\qty{1.5}{mm}$, và $v = \qty{343}{m/s}$. Bạn tìm thấy hai đỉnh ở 686 và $\qty{853}{Hz}$. (a) Đỉnh nào không cho biết gì về cái lỗ? Bạn có thể dùng nó để kiểm tra điều gì? (b) Tìm $k$ và $kL$ của đỉnh kia. (c) Tìm $A/l$ từ @eq:sst-lab-hole. (d) Bạn ấy có các vòng đệm với lỗ 6, 7, 8 và $\qty{9}{mm}$. Đó là cái nào? Dùng $l = \qty{1.5}{mm} + 1{,}7\,r\,(1 - 1{,}25\,r/R)$.
:::

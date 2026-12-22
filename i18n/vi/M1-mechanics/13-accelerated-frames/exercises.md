---
title: Bài tập
source: content/M1-mechanics/13-accelerated-frames/exercises.md
source_hash: "8c449329"
translator: agent:m1ch13
reviewed_by: ""
---

Lấy $g = \qty{9.81}{m/s^2}$, $G = \const[4]{G}$ và $c = \const[4]{c}$, trừ khi bài cho khác.

## Hệ quy chiếu có gia tốc trên đường thẳng

::: exercise exr:car-curve {level=1 kind=computation}
Một ô tô đi qua một khúc cua bằng phẳng sang trái với tốc độ không đổi 15 m/s, trên một đường tròn bán kính 50 m. Một món đồ chơi nhỏ treo bằng sợi dây trên gương chiếu hậu, như trong @fig:exr-car-curve. (a) Tìm gia tốc của ô tô trong hệ quy chiếu gắn với mặt đường. (b) Trong hệ quy chiếu gắn với ô tô, tìm góc $\theta$ giữa sợi dây và phương thẳng đứng, và cho biết dây nghiêng về phía nào. (c) Lực căng của dây lớn hơn bao nhiêu lần so với khi ô tô đứng yên?
:::

::: figure fig:exr-car-curve {fig=m1-13-exr-car-curve width=0.5 alt="Một chiếc ô tô nhìn từ phía sau trên đường phẳng. Tâm của khúc cua ở bên trái, chỉ bằng một mũi tên. Trong xe, một món đồ chơi treo vào một sợi dây từ trần; sợi dây nghiêng sang phải, ra xa tâm, một góc theta so với một đường thẳng đứng nét đứt."}
Ô tô của @exr:car-curve, nhìn từ phía sau. Tâm khúc cua ở bên trái.
:::

::: exercise exr:lift-scale-reading {level=1 kind=computation}
Một người khối lượng 70,0 kg đứng trên một cái cân sức khỏe trong thang máy. Cân hiển thị lực tác dụng lên nó chia cho $g$, tính bằng kilôgam. Trong vài giây, cân chỉ 63,0 kg. (a) Tìm độ lớn và hướng của gia tốc của thang máy. (b) Nêu hai chuyển động của thang máy phù hợp với số chỉ này. (c) Cân chỉ bao nhiêu nếu dây cáp đứt và thang máy rơi tự do?
:::

::: exercise exr:car-accelerometer {level=1 kind=computation}
Một điện thoại nằm phẳng trên sàn ô tô. Ô tô tăng tốc trên đường bằng với gia tốc $2{,}0\ \mathrm{m/s^2}$. Dùng @eq:accelerometer để tìm độ lớn số chỉ của điện thoại và góc giữa số chỉ đó với phương thẳng đứng. Số chỉ nghiêng về phía nào?
:::

::: exercise exr:strap-period {level=2 kind=derivation}
Một xe buýt hãm với gia tốc không đổi $A$, và một quai treo dài $L$ treo trên trần xe, như trong @ex:bus-pendulum. Gọi $\varphi$ là góc giữa quai treo và phương thẳng đứng, dương khi nghiêng về phía trước. (a) Trong hệ quy chiếu gắn với xe buýt, dùng trọng lượng, lực căng và lực quán tính để chứng tỏ rằng $L\ddot\varphi = -g\sin\varphi + A\cos\varphi$. (b) Chứng tỏ rằng quai treo đứng yên ở góc $\varphi_0$ với $\tan\varphi_0 = A/g$. (c) Đặt $\varphi = \varphi_0 + \epsilon$ với $\epsilon$ nhỏ, và chứng tỏ rằng $L\ddot\epsilon = -\sqrt{g^2 + A^2}\,\epsilon$. Vậy quai treo dao động quanh đường nghiêng với chu kì $2\pi\sqrt{L/\sqrt{g^2 + A^2}}$. (d) Tìm chu kì khi $L = 0{,}50\ \mathrm{m}$ và $A = 5{,}0\ \mathrm{m/s^2}$, và so sánh với chu kì trong xe buýt đứng yên.
:::

## Nguyên lí tương đương

::: exercise exr:helium-balloon {level=2 kind=context}
Một em bé cầm một quả bóng bơm khí heli bằng sợi dây trong một ô tô đóng kín. Ô tô tăng tốc với gia tốc $3{,}0\ \mathrm{m/s^2}$. Một quả bóng lăn tự do trên sàn lăn về phía sau. Quả bóng bay chuyển động về phía nào? Giải thích bằng nguyên lí tương đương, và tìm góc giữa sợi dây và phương thẳng đứng.
:::

::: exercise exr:light-in-a-box {level=2 kind=estimation}
Một cái hộp rộng 3 m tăng tốc với gia tốc $g$ trong không gian, xa mọi ngôi sao. Một tia sáng đi vào hộp qua một lỗ nhỏ trên một vách, vuông góc với gia tốc. (a) Trong hệ quy chiếu gắn với hộp, tia sáng rơi xuống bao nhiêu khi đi qua hộp? (b) Nguyên lí tương đương nói rằng ánh sáng phải rơi đúng như thế trong một cái hộp đứng yên trên Trái Đất. Vì sao không thí nghiệm nào trong phòng thí nghiệm trên Trái Đất thấy trực tiếp được sự rơi này? So sánh độ rơi với kích thước của một proton, khoảng $10^{-15}\ \mathrm{m}$.
:::

## Thủy triều

::: exercise exr:moon-overhead {level=1 kind=estimation}
Dùng @ex:moon-sun-tides. Một người khối lượng 70 kg đứng trên một cái cân chính xác. (a) Số chỉ của cân thay đổi một phần bao nhiêu khi Mặt Trăng ở ngay trên đỉnh đầu, và số chỉ lớn hơn hay nhỏ hơn? (b) Điều đó ứng với khoảng bao nhiêu miligam? (c) Số chỉ thế nào khi Mặt Trăng ở ngay dưới chân, phía bên kia Trái Đất?
:::

::: exercise exr:black-hole {level=2 kind=computation}
Một nhà du hành cao 2,0 m rơi chân trước về phía một lỗ đen 10 lần khối lượng Mặt Trời, như trong @fig:exr-black-hole. Lấy $GM_\odot = \const[4]{GM_sun}$. (a) Tìm hiệu gia tốc giữa chân và đầu của bà khi chân cách tâm 1000 km, theo đơn vị $g$. (b) Ở khoảng cách nào tới tâm thì hiệu này bằng $g$? (c) Bán kính chân trời của lỗ đen là $r_s = 2GM/c^2$. Tìm nó. (d) Tìm cùng hiệu đó tại chân trời của một lỗ đen $4 \times 10^6$ lần khối lượng Mặt Trời, như lỗ đen ở tâm thiên hà của chúng ta. Dùng @eq:tidal-acceleration của Newton cho mọi câu; với câu (d) nó chỉ cho bậc độ lớn.
:::

::: figure fig:exr-black-hole {fig=m1-13-exr-black-hole width=0.9 alt="Một chấm đen, lỗ đen, ở bên trái. Xa về bên phải, một nhà du hành nằm dọc theo đường thẳng tới lỗ đen, chân hướng về nó. Một dấu ngoặc đánh dấu khoảng cách r từ tâm lỗ đen đến chân, và một dấu ngoặc khác đánh dấu chiều cao 2 mét từ chân đến đầu. Không theo tỉ lệ."}
Nhà du hành của @exr:black-hole. Không theo tỉ lệ.
:::

::: exercise exr:boston-tide-data {level=2 kind=data source=noaa2026}
Phép khớp với bản ghi Boston của @fig:tide-gauge-record cho biên độ 1,33 m với M2, 0,19 m với S2 và 0,22 m với N2. Độ lớn triều của một thủy triều chỉ có một chu kì bằng hai lần biên độ của nó. (a) Nếu thủy triều chỉ có M2 và S2, độ lớn triều lúc triều cường và lúc triều kém là bao nhiêu? So sánh với độ lớn triều lớn nhất và nhỏ nhất đo được, 3,72 m và 2,16 m. (b) N2 sinh ra do khoảng cách tới Mặt Trăng thay đổi. Nó có thể làm độ lớn triều thay đổi nhiều nhất bao nhiêu? Như vậy có đủ để giải thích hiệu 0,63 m giữa hai lần triều kém của tháng 1 năm 2025 không? (c) Bản ghi cho bạn biết gì về thủy triều cân bằng, vốn cho phần của Mặt Trời là 0,46?
:::

::: exercise exr:equilibrium-tide {level=3 kind=derivation}
Suy ra @eq:equilibrium-tide. (a) Chứng tỏ rằng gia tốc thủy triều của @eq:tidal-acceleration bằng $-\nabla U$ với thế năng trên một đơn vị khối lượng $U = -\dfrac{GM}{2d^3}\left[3(\mathbf{r}\cdot\hat{\mathbf{d}})^2 - r^2\right]$. (b) Mặt biển là một mặt có thế năng không đổi. Gần mặt đất, thế năng trên một đơn vị khối lượng do trọng lực của Trái Đất thay đổi một lượng $gh$ khi độ cao thay đổi $h$, với $g = GM_E/R^2$. Tìm $h(\theta)$, sai khác một hằng số. (c) Tìm hằng số đó từ điều kiện thủy triều không làm thay đổi thể tích của biển. (d) Tìm $H$ cho Mặt Trăng và cho Mặt Trời, với $M_M/M_E = 0{,}012\,30$, $M_\odot/M_E = 3{,}329 \times 10^5$, $R = \const[4]{R_E}$, $d_M = \qty{3.844e8}{m}$ và $d_\odot = \const[4]{au}$.
:::

## Hệ quy chiếu quay

::: exercise exr:merry-go-round-aim {level=2 kind=computation}
Trên vòng quay ngựa gỗ của @ex:merry-go-round-throw, em bé ở tâm muốn quả bóng đến được chỗ người bạn ở mép. (a) Em phải ném theo góc $\beta$ bao nhiêu so với đường nối tới người bạn, và về phía nào? Xem @fig:exr-merry-go-round-aim. (b) Mô tả đường đi của quả bóng trong hệ quy chiếu gắn với vòng quay. (c) Tìm $\beta$ nếu em ném với tốc độ 6,0 m/s.
:::

::: figure fig:exr-merry-go-round-aim {fig=m1-13-exr-merry-go-round-aim width=0.5 alt="Một đĩa nhìn từ trên xuống quay ngược chiều kim đồng hồ. Một em bé đứng ở tâm và một người bạn ở mép đĩa bên phải. Một đường nét đứt đi từ em bé đến người bạn; một đường nét đứt thứ hai, đường ném, rời em bé theo một góc beta chưa biết so với đường thứ nhất."}
Vòng quay ngựa gỗ của @exr:merry-go-round-aim, nhìn từ trên xuống.
:::

::: exercise exr:rotating-axes-2d {level=2 kind=derivation}
Một hệ quy chiếu $S'$ quay với tốc độ không đổi $\Omega$ quanh trục $z$ của một hệ quy chiếu quán tính $S$. Một điểm trong mặt phẳng $xy$ có tọa độ $(x, y)$ trong $S$ và $(x', y')$ trong $S'$, với
$$ x = x'\cos\Omega t - y'\sin\Omega t, \qquad y = x'\sin\Omega t + y'\cos\Omega t. $$
Lấy đạo hàm hai lần, và dùng $m\ddot x = F_x$ và $m\ddot y = F_y$. Chứng tỏ rằng
$$ m\ddot x' = F'_x + 2m\Omega\dot y' + m\Omega^2 x', \qquad m\ddot y' = F'_y - 2m\Omega\dot x' + m\Omega^2 y', $$
trong đó $F'_x$ và $F'_y$ là các thành phần của lực theo các trục của $S'$. Sau đó chứng tỏ rằng đây là các thành phần của @eq:rotating-newton với $\boldsymbol{\Omega} = \Omega\,\mathbf{e}_z$.
:::

::: exercise exr:space-station {level=2 kind=context}
Một trạm vũ trụ là một vành bán kính 100 m, quay sao cho một người đứng yên trên sàn, tức vách ngoài, cảm thấy trọng lượng bình thường của mình. (a) Tìm tốc độ quay theo rad/s và theo số vòng mỗi phút, và chu kì quay. (b) Một người cao 1,8 m đứng trên sàn. Lực quán tính li tâm trên một đơn vị khối lượng ở đầu người đó nhỏ hơn ở chân bao nhiêu phần trăm? (c) Người đó đi dọc sàn với tốc độ 1,0 m/s, trước hết theo chiều quay rồi ngược chiều quay. Tìm số chỉ của một cái cân trong giày trong mỗi trường hợp, theo tỉ lệ với trọng lượng bình thường. Lực quán tính nào gây ra phần lớn sự thay đổi?
:::

::: exercise exr:euler-turntable {level=3 kind=computation}
Một bàn xoay bắt đầu từ trạng thái nghỉ và quay nhanh dần với tốc độ không đổi $\dot\Omega = 2{,}0\ \mathrm{rad/s^2}$. Một đồng xu nằm trên bàn, cách trục $r = 0{,}10\ \mathrm{m}$, như trong @fig:exr-euler-turntable. Hệ số ma sát nghỉ là 0,30. (a) Trong hệ quy chiếu gắn với bàn xoay, những lực quán tính nào tác dụng lên đồng xu, và theo hướng nào? (b) Tìm tốc độ quay và thời điểm đồng xu bắt đầu trượt. (c) Lúc bắt đầu, lực ma sát lên đồng xu hướng về phía nào?
:::

::: figure fig:exr-euler-turntable {fig=m1-13-exr-euler-turntable width=0.5 alt="Một bàn xoay nhìn từ trên xuống, có một đồng xu nằm trên đó ở khoảng cách r tính từ tâm. Một mũi tên cong chỉ chiều quay, ngược chiều kim đồng hồ, với các nhãn Omega theo t và tốc độ biến thiên của nó."}
Bàn xoay và đồng xu của @exr:euler-turntable, nhìn từ trên xuống.
:::

## Lực quán tính li tâm trên Trái Đất

::: exercise exr:scale-equator {level=1 kind=computation}
Một cái cân sức khỏe chỉ lực tác dụng lên nó chia cho $g = \const{g}$, tính bằng kilôgam. Một người khối lượng 70,0 kg đứng trên nó. (a) Trong mô hình tròn của @sec:effective-gravity, chỉ vì sự quay của Trái Đất, ở xích đạo cân chỉ ít hơn ở cực bao nhiêu? (b) Gia tốc rơi tự do của Trái Đất quy chiếu là $\qty{9.7803}{m/s^2}$ ở xích đạo và $\qty{9.8322}{m/s^2}$ ở hai cực. Hiệu thật của hai số chỉ là bao nhiêu? (c) Một ngày phải ngắn đến đâu để người đó không còn trọng lượng ở xích đạo?
:::

::: exercise exr:bead-on-rod {level=2 kind=derivation}
Một thanh thẳng nằm ngang quay đều với tốc độ $\Omega$ quanh một trục thẳng đứng đi qua một đầu của nó, như trong @fig:exr-bead-on-rod. Một hạt cườm trượt trên thanh không ma sát. Nó bắt đầu đứng yên so với thanh, cách trục một khoảng $r_0$. (a) Trong hệ quy chiếu của thanh, chứng minh rằng khoảng cách $r$ từ hạt cườm tới trục thỏa mãn $\ddot r = \Omega^2 r$, và kiểm tra rằng $r = r_0\cosh(\Omega t)$. (b) Lấy $r_0 = \qty{0.10}{m}$, $\Omega = \qty{2.0}{rad/s}$ và một thanh dài 0,50 m. Khi nào hạt cườm tới đầu thanh, và khi đó nó chuyển động dọc theo thanh nhanh đến đâu? (c) Hạt cườm có khối lượng 50 g. Vào lúc hạt cườm rời thanh, thanh đẩy nó sang ngang mạnh đến đâu? Lực đẩy này cân bằng với lực quán tính nào?
:::

::: figure fig:exr-bead-on-rod {fig=m1-13-exr-bead-on-rod width=0.5 alt="Một thanh nhìn từ trên xuống quay ngược chiều kim đồng hồ quanh một đầu, được đánh dấu bằng một chấm. Một hạt cườm nằm trên thanh ở khoảng cách r tính từ trục. Một mũi tên cong chỉ sự quay Omega, và một mũi tên dọc theo thanh cho thấy hạt cườm trượt ra ngoài."}
Thanh và hạt cườm của @exr:bead-on-rod, nhìn từ trên xuống.
:::

::: exercise exr:liquid-surface {level=2 kind=derivation}
Một cái xô tròn bán kính $\qty{0.15}{m}$ chứa nước tới độ cao 0,10 m. Nó quay với tốc độ $\Omega$ quanh trục của nó. (a) Dùng thế năng của @eq:centrifugal-potential để chứng minh rằng mặt nước là mặt paraboloid của @eq:paraboloid. (b) Chứng minh rằng độ cao trung bình của mặt paraboloid trên đáy xô bằng một nửa độ cao của nó ở thành xô, nên ở tâm nước hạ xuống bằng đúng lượng nước dâng lên ở thành. (c) Ở tốc độ quay nào thì đáy xô bắt đầu khô ở tâm? Cái xô phải cao bao nhiêu?
:::

## Lực Coriolis

::: exercise exr:foucault-latitude {level=1 kind=computation}
(a) Ở Đà Nẵng, vĩ độ $16{,}05^\circ$ bắc, mặt phẳng dao động của một con lắc Foucault quay với tốc độ nào? Nó cần bao lâu để quay một vòng? (b) Tìm tốc độ đó ở vĩ độ của chính bạn. (c) Ở vĩ độ nào thì mặt phẳng quay một vòng trong 48 giờ? Lấy ngày sao là 23,934 h.
:::

::: exercise exr:cannon-ball {level=2 kind=computation}
Một khẩu pháo ở vĩ độ $45^\circ$ bắc bắn một quả đạn về đúng hướng bắc, như trong @fig:exr-cannon-ball. Nếu không có không khí và Trái Đất không quay, quả đạn sẽ bay 60 s và rơi cách 20 km. (a) Tìm tốc độ nằm ngang và tốc độ thẳng đứng lúc bắt đầu. (b) Chuyển động nằm ngang cho một gia tốc Coriolis $2\Omega v'_y\sin\lambda$ về phía đông. Tìm độ lệch mà nó gây ra. (c) Chuyển động thẳng đứng cho gia tốc $-2\Omega v'_z\cos\lambda$ dọc theo $x$. Chứng minh rằng nó làm quả đạn dời về phía tây một đoạn $\Omega\cos\lambda\,(g T^3/6)$ trong thời gian bay $T$, và tính đoạn đó. (d) Quả đạn rơi ở đâu?
:::

::: figure fig:exr-cannon-ball {fig=m1-13-exr-cannon-ball width=0.5 alt="Một bản đồ nhìn từ trên xuống, hướng bắc ở phía trên. Một khẩu pháo ở phía dưới bắn một quả đạn về phía bắc dọc theo một đường nét đứt dài 20 kilômét tới một mục tiêu ở phía trên. Một mũi tên nhỏ gần mục tiêu chỉ về phía đông, sang phải, có ghi một dấu hỏi."}
Quả đạn của @exr:cannon-ball, nhìn từ trên xuống. Hướng bắc ở phía trên và hướng đông ở bên phải.
:::

::: exercise exr:football-kick {level=2 kind=estimation}
Một cầu thủ ở vĩ độ $45^\circ$ bắc sút một quả bóng về đúng hướng bắc với 25 m/s, hợp với mặt đất $45^\circ$. Bỏ qua không khí. (a) Tìm thời gian bay và tầm xa. (b) Ước lượng độ lệch về phía đông do chuyển động nằm ngang và về phía tây do chuyển động thẳng đứng, như trong @exr:cannon-ball. (c) Lực Coriolis có giúp gì cho cầu thủ không? So sánh độ lệch tổng cộng với kích thước của quả bóng, 22 cm.
:::

::: exercise exr:foucault-no-coriolis {level=2 kind=computation sim=foucault}
Chương trình `foucault` chỉ có thành phần thẳng đứng $\Omega\sin\lambda$ của sự quay của Trái Đất, nên một lần chạy với `-lat 0` là một lần chạy không có số hạng Coriolis. (a) Chạy nó với `-lat 48.85` và với `-lat 0`, và vẽ góc của mặt phẳng dao động trong `turn.csv` theo thời gian cho cả hai. Khi tắt số hạng Coriolis thì còn lại gì? (b) Trong `path.csv` của lần chạy cho Paris, với sự quay lớn gấp 200 lần, tìm góc mà mặt phẳng quay được trong một chu kì. So sánh nó với 200 lần góc quay thật trong một chu kì. (c) Chạy với `-lat -33.9`, vĩ độ của Sydney. Mặt phẳng quay theo chiều nào, và nhanh đến đâu?
:::

::: exercise exr:foucault-equations {level=3 kind=derivation}
Bắt đầu từ @eq:foucault-equations, và viết $\Omega_z = \Omega\sin\lambda$. (a) Đặt $\zeta = x + \mathrm{i}y$ và chứng minh rằng $\ddot\zeta + 2\mathrm{i}\Omega_z\dot\zeta + \omega_0^2\zeta = 0$. (b) Đặt $\zeta = \mathrm{e}^{-\mathrm{i}\Omega_z t}w$ và chứng minh rằng $\ddot w + (\omega_0^2 + \Omega_z^2)w = 0$ một cách chính xác. (c) Chuyển động của $w$ trông như thế nào, và thừa số $\mathrm{e}^{-\mathrm{i}\Omega_z t}$ làm gì với nó? Ở nửa bắc của Trái Đất, mặt phẳng quay theo chiều nào? (d) Quả cầu được thả không vận tốc đầu ở $x = A$, $y = 0$. Tìm $w(t)$, và chứng minh rằng đường đi có một đỉnh nhọn ở mỗi đầu của dao động.
:::

## Giới hạn của cơ học Newton

::: exercise exr:electron-tube {level=1 kind=computation}
Một hiệu điện thế 25 kV tăng tốc các electron từ trạng thái nghỉ trong một đèn hình tivi, nên mỗi electron có động năng $K = \qty{25}{keV}$. Năng lượng nghỉ của một electron là $m c^2 = \qty{511.0}{keV}$. (a) Tìm tốc độ từ công thức $K = \tfrac12 m v^2$ của Newton, tính theo phần của $c$. (b) Trong thuyết tương đối, $K = (\gamma - 1)m c^2$. Tìm $\gamma$ và tốc độ. (c) Tốc độ theo Newton lớn quá bao nhiêu phần trăm?
:::

## Các bài thực hành

::: exercise exr:marble-lab {level=2 kind=computation}
Dùng lần lăn 4 của bộ số liệu mẫu của @lab:rotating-marble: $\Omega = \qty{1.92}{rad/s}$, $v = \qty{0.28}{m/s}$ và $\kappa = 14{,}4 \pm 0{,}7$ trên mét. (a) Tìm gia tốc Coriolis $2\Omega v$ của viên bi ở gần trục, và bán kính cong $1/\kappa$ của đường đi. (b) Tìm gia tốc li tâm ở mép cửa sổ, cách trục 4 cm, tính theo phần của gia tốc Coriolis. Dùng điều đó để giải thích vì sao phép khớp chỉ dùng một cửa sổ nhỏ, và vì sao độ cong đo được hơi quá lớn. (c) Nếu viên bi lăn nhanh gấp đôi với cùng tốc độ quay, bạn sẽ chờ đợi độ cong bằng bao nhiêu?
:::

::: exercise exr:equivalence-data {level=2 kind=data source=will2014}
Dùng bảng và phép khớp của @lab:equivalence-tests. (a) Giới hạn đã giảm $0{,}51 \pm 0{,}07$ bậc độ lớn mỗi thập kỉ từ 1922 đến 2022. Nếu xu hướng tiếp tục từ giá trị $6{,}9 \times 10^{-15}$ của năm 2022, nó sẽ đạt tới $10^{-17}$ vào năm nào? Cho một khoảng từ độ bất định của hệ số góc. (b) Một lí thuyết dự đoán $\eta = 1 \times 10^{-14}$ cho titan và bạch kim. Kết quả cuối cùng của MICROSCOPE, $\eta = (-1{,}5 \pm 2{,}7) \times 10^{-15}$, khác giá trị đó bao nhiêu độ bất định chuẩn? (c) Roll, Krotkov và Dicke tìm được $\eta = (1{,}3 \pm 1{,}0) \times 10^{-11}$. Họ có tìm thấy một sự vi phạm nguyên lí tương đương không? Giải thích bằng độ lệch chuẩn hóa.
:::

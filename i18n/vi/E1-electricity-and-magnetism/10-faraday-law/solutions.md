---
title: Lời giải
source: content/E1-electricity-and-magnetism/10-faraday-law/solutions.md
source_hash: "b8516dbe"
translator: agent:m1ch07
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:far-ready
1. $F = evB = \const{e} \times \qty{2.0e5}{m/s} \times \qty{0.50}{T} = \qty{1.6e-14}{N}$.
2. $I = \qty{1.5}{V}/\qty{3.0}{\ohm} = \qty{0.50}{A}$, và công suất là $I^2R = (\qty{0.50}{A})^2 \times \qty{3.0}{\ohm} = \qty{0.75}{W}$.
3. Thông lượng là $EA\cos 60^\circ = \qty{200}{N/C} \times (\qty{0.10}{m})^2 \times 0{,}5 = \qty{1.0}{N m^2/C}$.
4. $\mathrm{d}(\cos\omega t)/\mathrm{d}t = -\omega\sin\omega t$. Theo quy tắc đạo hàm hàm hợp, $\mathrm{d}(v_0e^{-t/\tau})/\mathrm{d}t = -(1/\tau)\,v_0e^{-t/\tau}$, tức là $-v/\tau$.
:::

::: answer chk:far-induction
1. $\Phi_B = BA\cos\theta = \qty{0.30}{T} \times \qty{0.020}{m^2} \times 0{,}5 = \qty{3.0e-3}{Wb}$.
2. Từ thông qua mỗi vòng thay đổi $\qty{0.50}{T} \times \qty{4.0e-4}{m^2} = \qty{2.0e-4}{Wb}$ trong $\qty{0.25}{s}$. Theo @eq:far-faraday-n, suất điện động có độ lớn $50 \times \qty{2.0e-4}{Wb}/\qty{0.25}{s} = \qty{0.040}{V}$.
3. Không. Từ thông qua cuộn dây lớn, nhưng nó không biến thiên, nên $\mathrm{d}\Phi_B/\mathrm{d}t = 0$ và suất điện động bằng không. Suất điện động đến từ sự biến thiên của từ thông, chứ không phải từ từ thông.
4. Bằng không. Theo @eq:far-pulse, diện tích bằng $-N$ nhân với độ biến thiên của từ thông từ $t_1$ tới $t_2$, mà độ biến thiên đó bằng không. Suất điện động dương trong một phần thời gian và âm trong phần còn lại.
:::

::: answer chk:far-lenz
1. Ngược chiều kim đồng hồ. Các đường sức đi vào cực nam, nên từ trường qua vòng hướng lên, về phía nam châm. Nam châm ra xa, nên từ thông này giảm. Từ trường cảm ứng cũng hướng lên, để giữ từ thông, và nhìn từ trên xuống, tức là từ phía nam châm, một dòng điện tạo ra từ trường hướng về phía bạn chạy ngược chiều kim đồng hồ.
2. Ngược chiều kim đồng hồ. Từ thông hướng lên giảm, nên từ trường cảm ứng hướng lên, và một dòng điện tạo ra từ trường hướng lên chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống.
3. Nam châm trong vòng nhựa. Nhựa không có điện tích tự do, nên không có dòng điện chạy trong nó, và nam châm rơi tự do. Trong vòng đồng, dòng điện cảm ứng đẩy nam châm ngược với chuyển động của nó, khi nó tới gần và cả khi nó ra xa, nên nam châm đó rơi chậm hơn một chút.
:::

::: answer chk:far-motional
1. Hiệu điện thế là $vB\ell = \qty{250}{m/s} \times \qty{45e-6}{T} \times \qty{40}{m} = \qty{0.45}{V}$. Bạn không thể thắp sáng bóng đèn bằng nó. Dây nối từ đầu cánh này tới đầu cánh kia chuyển động cùng cánh qua cùng một từ trường, nên cùng một suất điện động tác dụng trong dây, và hai suất điện động triệt tiêu nhau quanh mạch. Nói theo định luật Faraday: từ thông qua mạch gồm cánh và dây không biến thiên.
2. Lực $B^2\ell^2v/R$ của @eq:far-rod-force tăng gấp đôi. Công suất $Fv$ tăng 4 lần.
3. Suất điện động đỉnh $NBA\omega$ tỉ lệ với $\omega$, nên nó giảm còn một nửa: $\qty{63}{V}/2 = \qty{31}{V}$.
:::

::: answer chk:far-induced-field
1. Bằng không. Với một dòng điện không đổi, từ trường $B$ không biến thiên, nên vế phải của @eq:far-integral bằng không với mọi đường cong.
2. Tốc độ biến thiên là $\mathrm{d}B/\mathrm{d}t = \qty{0.0126}{T/s}$, như trong @ex:far-solenoid. Từ thông qua vòng là từ thông bên trong ống dây, nên suất điện động có độ lớn $\pi \times (\qty{0.050}{m})^2 \times \qty{0.0126}{T/s} = \qty{9.9e-5}{V}$. Nó không phụ thuộc vào bán kính của vòng, miễn là vòng bao quanh ống dây.
3. Không. Khi đi một vòng quanh đường tròn, theo chiều của điện trường, công là $qE \times 2\pi r = q\pi r^2\,\mathrm{d}B/\mathrm{d}t$, khác không. Công của một trường thế trên mọi đường cong kín bằng không (@eq:pot-loop).
:::

::: answer chk:far-eddy
1. Dao động tạo ra các dòng điện Foucault trong đồng ở chỗ nó đi vào và đi ra khỏi khe, và chúng biến động năng của nó thành nhiệt trong đồng, $I^2R$. Một con lắc bằng nhựa không mang dòng điện nào, nên nó tiếp tục dao động và chỉ chậm dần do ma sát của không khí và của trục quay.
2. Theo @ex:far-pipe-speed, $v_\text{t}$ tỉ lệ với $1/w$ với cùng nam châm và cùng $a$, nên tốc độ giới hạn giảm còn một nửa.
3. Thuỷ tinh là chất cách điện. Từ trường biến thiên tạo ra một điện trường cảm ứng trong nó, nhưng không có dòng điện nào chạy, nên không có nhiệt nào được tạo ra.
:::

::: answer chk:far-transformer
1. $V_\text{s} = \qty{230}{V} \times 50/1000 = \qty{11.5}{V}$. Với ắc quy, dòng điện trong cuộn sơ cấp không đổi, nên từ thông không biến thiên và cuộn thứ cấp không cho điện áp nào, trừ một xung ngắn khi nối hoặc ngắt ắc quy.
2. $I_\text{p} = \qty{5.0}{A} \times \qty{12}{V}/\qty{230}{V} = \qty{0.26}{A}$.
3. Hao phí tỉ lệ với $1/V^2$, nên nó giảm còn một phần tư, $\qty{4.0}{MW}$.
:::

::: answer chk:far-pipe-lab
1. Nam châm đạt tốc độ giới hạn sau một khoảng thời gian cỡ $v_\text{t}/g = \qty{11}{ms}$, trong vòng khoảng một milimét từ đầu trên. Nó rơi hết phần còn lại của ống với tốc độ giới hạn.
2. $v_\text{Al}/v_\text{Cu} = (\qty{4.9e7}{S/m} \times \qty{1.0}{mm})/(\qty{3.2e7}{S/m} \times \qty{1.5}{mm}) = 1{,}02$: hai ống cho tốc độ gần như bằng nhau.
3. Một sai số $\qty{0.1}{s}$ bằng 22 phần trăm của lần rơi tự do $\qty{0.45}{s}$, nhưng chỉ bằng 1 phần trăm của một lần rơi $\qty{9}{s}$ trong ống đồng.
:::

## Bài tập

::: answer exr:far-flux-tilt
(a) $\qty{8.7e-3}{Wb}$. (b) $\qty{0.17}{V}$.
:::

::: solution exr:far-flux-tilt
(a) Diện tích là $A = \qty{0.10}{m} \times \qty{0.20}{m} = \qty{0.020}{m^2}$, và theo @eq:far-flux-flat
$$ \Phi_B = BA\cos\theta = \qty{0.50}{T} \times \qty{0.020}{m^2} \times \cos 30^\circ = \qty{8.66e-3}{Wb} . $$
(b) Lúc cuối $\cos 90^\circ = 0$, nên từ thông bằng không. Nó giảm $\qty{8.66e-3}{Wb}$ trong $\qty{0.050}{s}$, và suất điện động trung bình có độ lớn
$$ \frac{\qty{8.66e-3}{Wb}}{\qty{0.050}{s}} = \qty{0.17}{V} . $$
:::

::: answer exr:far-flux-graph
(a) $\qty{-0.10}{V}$, bằng không và $\qty{+0.10}{V}$, với suất điện động dương theo chiều mà bàn tay phải cho từ pháp tuyến của $\Phi_B$. (c) Tại $t = 0$ và tại $t = \qty{7}{s}$. Tại $t = \qty{7}{s}$, suất điện động là $\qty{0.10}{V}$, không bằng không.
:::

::: solution exr:far-flux-graph
(a) Từ 0 tới $\qty{2}{s}$, từ thông tăng đều với tốc độ $\qty{4.0e-3}{Wb}/\qty{2.0}{s} = \qty{2.0e-3}{Wb/s}$. Theo @eq:far-faraday-n
$$ \mathcal{E} = -N\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} = -50 \times \qty{2.0e-3}{Wb/s} = \qty{-0.10}{V} . $$
Từ $\qty{2}{s}$ tới $\qty{5}{s}$, từ thông không biến thiên, và suất điện động bằng không. Từ $\qty{5}{s}$ tới $\qty{8}{s}$, từ thông giảm từ $\qty{4}{mWb}$ xuống $\qty{-2}{mWb}$, với tốc độ $\qty{-6.0e-3}{Wb}/\qty{3.0}{s} = \qty{-2.0e-3}{Wb/s}$, nên $\mathcal{E} = \qty{+0.10}{V}$.

(b) Suất điện động là một hàm bậc thang: $\qty{-0.10}{V}$, rồi bằng không, rồi $\qty{+0.10}{V}$. Mỗi bậc nằm ở một góc gãy của đồ thị từ thông.

(c) Từ thông bằng không tại $t = 0$, và một lần nữa khi $\qty{4}{mWb} - (\qty{2}{mWb/s})(t - \qty{5}{s}) = 0$, tại $t = \qty{7}{s}$. Ở đó suất điện động là $\qty{+0.10}{V}$. Suất điện động đi theo độ dốc của đồ thị, chứ không theo độ cao của nó.
:::

::: answer exr:far-earth-coil
(a) $\qty{3.1e-4}{Wb}$. (b) $\qty{3.1e-3}{V}$.
:::

::: solution exr:far-earth-coil
(a) Lúc đầu, từ thông móc vòng là
$$ NBA = 100 \times \qty{50e-6}{T} \times \pi \times (\qty{0.10}{m})^2 = \qty{1.57e-4}{Wb} . $$
Sau nửa vòng, từ trường cắt qua cuộn dây từ phía bên kia, và từ thông móc vòng là $\qty{-1.57e-4}{Wb}$. Độ biến thiên gấp đôi giá trị ban đầu, $\qty{3.1e-4}{Wb}$.

(b) Suất điện động trung bình có độ lớn $\qty{3.14e-4}{Wb}/\qty{0.10}{s} = \qty{3.1e-3}{V}$. Một đồng hồ đo cộng dồn suất điện động theo thời gian, như trong @eq:far-pulse, cho $2NBA$ dù lật nhanh tới đâu, và do đó cho $B$.
:::

::: answer exr:far-mri-ring
Suất điện động khoảng $\qty{6}{mV}$, dòng điện khoảng $\qty{13}{A}$ và công suất khoảng $\qty{0.08}{W}$. Sự nóng lên là nhỏ.
:::

::: solution exr:far-mri-ring
Từ thông qua nhẫn biến thiên với tốc độ
$$ \pi r^2\,\frac{\mathrm{d}B}{\mathrm{d}t} = \pi \times (\qty{0.010}{m})^2 \times \qty{20}{T/s} = \qty{6.3e-3}{V} , $$
và đây là độ lớn của suất điện động. Dòng điện là
$$ I = \frac{\qty{6.3e-3}{V}}{\qty{0.50e-3}{\ohm}} = \qty{13}{A} , $$
một dòng điện lớn, vì nhẫn là một vòng dày bằng kim loại dẫn điện tốt. Công suất là
$$ P = I^2R = (\qty{12.6}{A})^2 \times \qty{0.50e-3}{\ohm} = \qty{0.079}{W} . $$
Một chiếc nhẫn vàng nặng vài gam cần khoảng $\qty{1}{J}$ để nóng thêm $\qty{1}{K}$, nên công suất này làm nó nóng lên chưa tới một phần mười kelvin mỗi giây. Hơn nữa, từ trường chỉ biến thiên trong những xung ngắn. Sự nóng lên do nguyên nhân này là nhỏ. Các máy chụp vẫn yêu cầu bạn tháo đồ kim loại, vì những lí do khác: sóng vô tuyến của máy có thể làm nóng kim loại nhiều hơn nhiều, và từ trường không đổi mạnh hút sắt rất mạnh.
:::

::: answer exr:far-wire-loop
(a) Hướng xuống. (b) Ngược chiều kim đồng hồ. (c) Nó bị đẩy ra xa.
:::

::: solution exr:far-wire-loop
(a) Chỉ ngón cái phải theo dòng điện, ra xa bạn. Các ngón tay khum quanh dây, và ở bên phải dây chúng hướng xuống mặt bàn (Chương 8).

(b) Từ thông hướng xuống qua vòng tăng, nên từ trường cảm ứng bên trong vòng hướng lên. Một dòng điện tạo ra từ trường hướng lên chạy ngược chiều kim đồng hồ, khi nhìn từ trên xuống.

(c) Ở cạnh của vòng gần dây nhất, dòng điện chạy về phía bạn, ngược chiều dòng điện trong dây. Các dòng điện ngược chiều thì đẩy nhau (@sec:bsv-parallel-wires), và cạnh này nằm trong từ trường mạnh nhất, nên lực tổng hợp đẩy vòng ra xa dây. Định luật Lenz cho ngay kết quả này: bằng cách ra xa, vòng làm cho sự tăng từ thông của nó nhỏ đi.
:::

::: answer exr:far-falling-loop
(a) $\mathcal{E} = B\ell v$, $I = B\ell v/R$, và lực $B^2\ell^2v/R$ hướng lên. (c) $v_\text{t} = \qty{2.0}{m/s}$. (d) $\tau = \qty{0.20}{s}$.
:::

::: hint exr:far-falling-loop
Gọi $y$ là chiều dài phần cạnh bên của vòng nằm trong từ trường, để từ thông là $B\ell y$, và $y$ giảm với tốc độ $v$. Chỉ cạnh trên của vòng nằm trong từ trường và chịu một lực cắt ngang nó; các lực tác dụng lên hai cạnh ngắn triệt tiêu nhau. Viết định luật Newton, $m\,\mathrm{d}v/\mathrm{d}t = mg - B^2\ell^2v/R$, và so sánh nó với phương trình của thanh trôi tự do trong @der:far-coast. Tốc độ giới hạn là tốc độ tại đó vế phải bằng không.
:::

::: answer exr:far-square-loop
(a) Từ thông bằng không cho tới $x = 0$, tăng tuyến tính tới $Ba^2$ tại $x = a$, giữ ở $Ba^2$ cho tới $x = 2a$, giảm tuyến tính về không tại $x = 3a$, và giữ bằng không. (b) Suất điện động có độ lớn $Bav$ trong khi vòng đi vào, với dòng điện ngược chiều kim đồng hồ. Nó bằng không trong khi vòng nằm hoàn toàn bên trong. Nó có độ lớn $Bav$ trong khi vòng đi ra, với dòng điện cùng chiều kim đồng hồ. (c) Trong khi vòng đi vào và trong khi nó đi ra, với lực $B^2a^2v/R$ dọc theo $\mathbf{v}$.
:::

::: solution exr:far-square-loop
(a) Với $0 < x < a$, phần của vòng nằm trong từ trường là một hình chữ nhật rộng $x$ và cao $a$, nên $\Phi_B = Bax$, với pháp tuyến hướng vào trong trang giấy. Với $a < x < 2a$, vòng nằm hoàn toàn bên trong, $\Phi_B = Ba^2$. Với $2a < x < 3a$, phần rộng $3a - x$ vẫn còn bên trong, $\Phi_B = Ba(3a - x)$. Ngoài các khoảng này, từ thông bằng không.

(b) Độ lớn của suất điện động bằng độ lớn của độ dốc của từ thông theo thời gian, $|\mathrm{d}\Phi_B/\mathrm{d}t| = |\mathrm{d}\Phi_B/\mathrm{d}x|\,v$. Nó bằng $Bav$ trong khi vòng đi vào, bằng không khi ở bên trong, và bằng $Bav$ trong khi vòng đi ra. Trong khi vòng đi vào, từ thông hướng vào trong trang giấy tăng, từ trường cảm ứng hướng ra ngoài trang giấy, và dòng điện chạy ngược chiều kim đồng hồ. Trong khi vòng đi ra, từ thông hướng vào trong trang giấy giảm, và dòng điện chạy cùng chiều kim đồng hồ. Suất điện động là suất điện động chuyển động của cạnh duy nhất nằm trong từ trường: cạnh phải trong khi vòng đi vào, cạnh trái trong khi nó đi ra.

(c) Dòng điện là $Bav/R$, và từ trường đẩy cạnh của vòng nằm trong nó bằng lực $(Bav/R)\,aB = B^2a^2v/R$, ngược với $\mathbf{v}$ trong cả hai trường hợp, theo định luật Lenz. Để giữ tốc độ không đổi, bạn phải đẩy bằng một lực như vậy dọc theo $\mathbf{v}$ trong khi vòng đi vào và trong khi nó đi ra. Khi vòng nằm hoàn toàn bên trong, các lực tác dụng lên cạnh trái và cạnh phải sẽ triệt tiêu nhau ngay cả khi có dòng điện, và không có dòng điện nào chạy; không cần lực đẩy.
:::

::: answer exr:far-rotating-rod
(c) $\qty{0.50}{V}$.
:::

::: solution exr:far-rotating-rod
(a) Một điểm của thanh cách O một khoảng $s$ chuyển động với tốc độ $\omega s$, vuông góc với thanh và với $\mathbf{B}$. Lực từ tác dụng lên một điện tích $q$ ở đó là $q\omega sB$, dọc theo thanh. Công của nó lên điện tích từ O tới thanh ray, tính trên một đơn vị điện tích, là
$$ \int_0^L \omega Bs\,\mathrm{d}s = \tfrac12 B\omega L^2 . $$
(b) Trong thời gian $\mathrm{d}t$, thanh quay một góc $\omega\,\mathrm{d}t$ và quét một hình quạt mỏng có diện tích $\tfrac12 L^2\omega\,\mathrm{d}t$. Một mạch gồm thanh, một cung của thanh ray và một dây dẫn quay về O được thêm diện tích này, và cùng với nó là từ thông $B \times \tfrac12 L^2\omega\,\mathrm{d}t$. Theo định luật Faraday, suất điện động có độ lớn $\tfrac12 B\omega L^2$, như trong (a).

(c)
$$ \tfrac12 B\omega L^2 = 0.5 \times \qty{0.40}{T} \times \qty{10}{rad/s} \times (\qty{0.50}{m})^2 = \qty{0.50}{V} . $$
Một đĩa là nhiều thanh như vậy đặt cạnh nhau, tất cả được nối với nhau ở trục và ở vành, nên suất điện động giữa trục và vành của một đĩa quay có cùng giá trị. Đĩa của Faraday cho một suất điện động không đổi, không đổi dấu, nhưng nó nhỏ.
:::

::: answer exr:far-rail-power
$v = \qty{3.5}{m/s}$, và lực đẩy là $\qty{0.28}{N}$.
:::

::: solution exr:far-rail-power
Công suất trong điện trở là $P = \mathcal{E}^2/R$, nên
$$ \mathcal{E}^2 = PR = \qty{1.0}{W} \times \qty{2.0}{\ohm} = \qty{2.0}{V^2} , $$
và $\mathcal{E} = \qty{1.41}{V}$. Theo @eq:far-motional, tốc độ là
$$ v = \frac{\mathcal{E}}{B\ell} = \frac{\qty{1.41}{V}}{\qty{0.80}{T} \times \qty{0.50}{m}} = \qty{3.5}{m/s} . $$
Ở tốc độ không đổi, lực đẩy của bạn cân bằng với lực từ, và công suất của nó bằng công suất trong điện trở, nên
$$ F = \frac{P}{v} = \frac{\qty{1.0}{W}}{\qty{3.54}{m/s}} = \qty{0.28}{N} . $$
:::

::: answer exr:far-rail-battery
(a) Lực tác dụng lên dòng điện trong thanh đẩy nó sang trái. (c) Tốc độ cuối cùng là $\mathcal{E}_0/(B\ell)$, và $\tau = mR/(B^2\ell^2)$. (d) Một nửa năng lượng của nguồn điện trở thành động năng của thanh, và nửa còn lại trở thành nhiệt trong điện trở.
:::

::: hint exr:far-rail-battery
Dùng các chiều của @fig:far-rod-rails: $\mathbf{B}$ hướng vào trong trang giấy, và dòng điện chạy lên qua thanh. Suất điện động quanh mạch là $\mathcal{E}_0 - B\ell v$, nên dòng điện là $(\mathcal{E}_0 - B\ell v)/R$. Đặt $u = \mathcal{E}_0/(B\ell) - v$; phương trình trở thành phương trình của @der:far-coast cho $u$. Với (d), điện tích mà nguồn điện đẩy đi quanh mạch là $\int I\,\mathrm{d}t$, và $B\ell\int I\,\mathrm{d}t$ là động lượng của thanh lúc cuối.
:::

::: answer exr:far-bike-dynamo
(a) $\omega = \qty{600}{rad/s}$, tức là $\qty{95}{Hz}$. (b) $\qty{6.0}{m/s}$, khoảng $\qty{22}{km/h}$. (c) Suất điện động đỉnh tỉ lệ với $\omega$, và do đó tỉ lệ với tốc độ của xe đạp.
:::

::: solution exr:far-bike-dynamo
(a) Suất điện động đỉnh là $NBA\omega$, như trong @eq:far-generator. Trước hết $NBA = 500 \times \qty{0.10}{T} \times \qty{2.0e-4}{m^2} = \qty{0.010}{Wb}$, nên
$$ \omega = \frac{\qty{6.0}{V}}{\qty{0.010}{Wb}} = \qty{600}{rad/s} , $$
và $f = \omega/2\pi = \qty{95}{Hz}$.

(b) Con lăn lăn trên lốp xe không trượt, nên vành của nó chuyển động với tốc độ của lốp xe, cũng là tốc độ của xe đạp: $v = \omega r = \qty{600}{rad/s} \times \qty{0.010}{m} = \qty{6.0}{m/s}$, hay $\qty{22}{km/h}$.

(c) Ở tốc độ bằng một nửa, suất điện động lớn bằng một nửa, và công suất trong đèn, tỉ lệ với bình phương của suất điện động, chỉ còn một phần tư. Khi đó một bóng đèn có cùng điện trở sẽ mờ. Các đinamô hiện đại được chế tạo sao cho đèn sáng ngay từ tốc độ thấp và không bị cháy ở tốc độ cao.
:::

::: answer exr:far-generator-power
(a) $\qty{3.1}{A}$. (b) $\qty{99}{W}$. (c) $\qty{0.31}{N m}$.
:::

::: solution exr:far-generator-power
(a) Từ @ex:far-generator, suất điện động đỉnh là $\qty{62.8}{V}$, nên dòng điện đỉnh là $I = \qty{62.8}{V}/\qty{20}{\ohm} = \qty{3.14}{A}$.

(b) Công suất là $\mathcal{E}^2/R$, với $\mathcal{E} = \mathcal{E}_0\sin\omega t$. Giá trị trung bình của $\sin^2\omega t$ trong một chu kì là $1/2$, nên công suất trung bình là
$$ \frac{\mathcal{E}_0^2}{2R} = \frac{(\qty{62.8}{V})^2}{2 \times \qty{20}{\ohm}} = \qty{99}{W} . $$
(c) Không có năng lượng nào bị mất trong cuộn dây, nên công suất trung bình của động cơ bằng công suất trung bình trong điện trở. Công suất của một mômen lực bằng mômen lực nhân với $\omega$, nên mômen lực trung bình là
$$ \frac{\qty{98.6}{W}}{\qty{314}{rad/s}} = \qty{0.31}{N m} . $$
Khi không có điện trở nào nối với cuộn dây, không có dòng điện chạy, và động cơ không cần mômen lực nào, ngoài phần để thắng ma sát.
:::

::: answer exr:far-ac-solenoid
(a) $\qty{1.6}{T/s}$. (b) $\qty{0.016}{V/m}$. (c) $\qty{20}{mV}$ và $\qty{7.9e-3}{V/m}$.
:::

::: solution exr:far-ac-solenoid
(a) Bên trong, $B = \mu_0 n I$, với đỉnh
$$ B_0 = \const{mu_0} \times \qty{2000}{m^-1} \times \qty{2.0}{A} = \qty{5.03e-3}{T} . $$
Từ trường là $B_0\sin\omega t$, nên $\mathrm{d}B/\mathrm{d}t = \omega B_0\cos\omega t$, với đỉnh
$$ \omega B_0 = 2\pi \times \qty{50}{Hz} \times \qty{5.03e-3}{T} = \qty{1.58}{T/s} . $$
(b) Theo @eq:far-e-inside, tại lớp dây quấn, $r = \qty{2.0}{cm}$:
$$ E = \frac{r}{2}\,\frac{\mathrm{d}B}{\mathrm{d}t} = \qty{0.010}{m} \times \qty{1.58}{T/s} = \qty{0.0158}{V/m} . $$
(c) Từ thông qua mỗi vòng của cuộn dây là từ thông bên trong ống dây, qua diện tích $\pi \times (\qty{0.020}{m})^2$. Suất điện động đỉnh là
$$ 10 \times \pi \times (\qty{0.020}{m})^2 \times \qty{1.58}{T/s} = \qty{0.020}{V} . $$
Một vòng nhận một phần mười của nó, $\qty{1.99e-3}{V}$, và đó là công trên một đơn vị điện tích của điện trường cảm ứng khi đi một lần quanh vòng. Điện trường có cùng độ lớn dọc theo toàn bộ vòng, nên
$$ E = \frac{\qty{1.99e-3}{V}}{2\pi \times \qty{0.040}{m}} = \qty{7.9e-3}{V/m} . $$
Kết quả này khớp với @eq:far-e-outside.
:::

::: answer exr:far-curl-solenoid
(b) $\nabla\times\mathbf{E} = (0, 0, -\dot{B})$. (c) Mỗi thành phần của rôta đều bằng không.
:::

::: solution exr:far-curl-solenoid
(a) Tại điểm $(r, 0, 0)$, điện trường là $\tfrac12 \dot{B}\,(0, -r, 0)$: nó hướng về phía $-y$, và tại $(0, r, 0)$ nó là $\tfrac12 \dot{B}\,(r, 0, 0)$, hướng về phía $+x$. Nhìn từ $+z$, đây là chiều kim đồng hồ. Độ lớn của nó tại khoảng cách $r = \sqrt{x^2 + y^2}$ là $\tfrac12 \dot{B}\sqrt{y^2 + x^2} = \tfrac12 \dot{B}r$, đúng như @eq:far-e-inside cho. Chiều này là chiều của định luật Lenz: từ thông hướng ra ngoài trang giấy tăng, nên dòng điện cảm ứng trong một vòng dây sẽ chạy cùng chiều kim đồng hồ.

(b) Với $E_x = \tfrac12 \dot{B}y$, $E_y = -\tfrac12 \dot{B}x$ và $E_z = 0$, các thành phần $x$ và $y$ của rôta chỉ chứa đạo hàm theo $z$, hoặc đạo hàm của $E_z$, nên bằng không. Thành phần $z$ là
$$ \frac{\partial E_y}{\partial x} - \frac{\partial E_x}{\partial y} = -\tfrac12 \dot{B} - \tfrac12 \dot{B} = -\dot{B} . $$
Vậy $\nabla\times\mathbf{E} = (0, 0, -\dot{B})$, và $-\partial\mathbf{B}/\partial t = (0, 0, -\dot{B})$ cũng vậy, đúng như @eq:far-curl nói.

(c) Viết $\rho^2$ thay cho $x^2 + y^2$ và bỏ đi thừa số hằng $\tfrac12 \dot{B}R^2$, thừa số này không làm thay đổi kết quả. Khi đó các thành phần là $y/\rho^2$ và $-x/\rho^2$, và
$$ \frac{\partial}{\partial x}\left(\frac{-x}{\rho^2}\right) = -\frac{\rho^2 - 2x^2}{\rho^4} = \frac{x^2 - y^2}{\rho^4} , \qquad \frac{\partial}{\partial y}\left(\frac{y}{\rho^2}\right) = \frac{\rho^2 - 2y^2}{\rho^4} = \frac{x^2 - y^2}{\rho^4} . $$
Thành phần $z$ của rôta bằng biểu thức thứ nhất trừ biểu thức thứ hai, tức là bằng không. Bên ngoài ống dây, $\mathbf{B}$ bằng không và không biến thiên, nên kết quả này khớp với @eq:far-curl. Công quanh một vòng ở bên ngoài không bao quanh ống dây bằng không; quanh một vòng có bao quanh ống dây, công khác không.
:::

::: answer exr:far-betatron-ratio
(a) $p = \tfrac12 eB_0r_0$. (b) Nó bằng một nửa giá trị cần thiết. (c) Quỹ đạo co lại, còn khoảng $r_0/2$.
:::

::: hint exr:far-betatron-ratio
Trên đường tròn bán kính $r_0$, @eq:far-integral cho $E \times 2\pi r_0 = \pi r_0^2\,\mathrm{d}B/\mathrm{d}t$. Lực $eE$ dọc theo quỹ đạo bằng tốc độ biến thiên của động lượng. Cộng dồn từ $B = 0$ tới $B_0$. Với (c), hãy tìm bán kính mà tại đó từ trường $B_0$ giữ được một electron có động lượng này trên một đường tròn.
:::

::: answer exr:far-pipe-integral
$v_\text{t} = \dfrac{1024}{45}\,\dfrac{Mga^4}{\sigma w\mu_0^2\mu^2}$.
:::

::: hint exr:far-pipe-integral
Vòng thấy nam châm chuyển động, nên $\mathrm{d}\Phi_B/\mathrm{d}t = v\,\mathrm{d}\Phi_B/\mathrm{d}z$, và suất điện động trong một vòng là $\tfrac32\mu_0\mu a^2 vz/(a^2 + z^2)^{5/2}$. Công suất bằng bình phương suất điện động chia cho điện trở của vòng. Đặt $z = ax$ trong tích phân: tổng công suất là $P = 45\sigma wv^2\mu_0^2\mu^2/(1024a^4)$.
:::

::: answer exr:far-pipe-result
(a) $v_\text{Al}/v_\text{Cu} = 1{,}63 \pm 0{,}01$. (b) $\sigma_\text{Al} = \qty{3.0e7}{S/m}$, gần với hợp kim 6063. (c) $\mu = \qty{0.80}{A m^2}$.
:::

::: solution exr:far-pipe-result
(a) Hai ống có cùng chiều dài, nên tỉ số các tốc độ bằng nghịch đảo tỉ số các thời gian: $9{,}1/5{,}6 = 1{,}63$. Độ bất định của các thời gian trung bình là $\qty{0.15}{s}/\sqrt{10} = \qty{0.047}{s}$ và $\qty{0.12}{s}/\sqrt{10} = \qty{0.038}{s}$, tức 0,52 phần trăm và 0,68 phần trăm. Gộp lại, chúng cho $\sqrt{0{,}52^2 + 0{,}68^2} = 0{,}85$ phần trăm, nên tỉ số là $1{,}63 \pm 0{,}01$. Sai số ở lúc bắt đầu mỗi lần đo và sai số của $w$ không nằm trong con số này. (b) Thành ống và lòng ống như nhau, nên $\sigma_\text{Al} = \sigma_\text{Cu}/1{,}63 = \qty{3.0e7}{S/m}$. Giá trị này gần với giá trị $\qty{3.2e7}{S/m}$ của hợp kim 6063, và xa giá trị $\qty{2.5e7}{S/m}$ của 6061. (c) Tốc độ trong ống đồng là $\qty{1.00}{m}/\qty{9.1}{s} = \qty{0.110}{m/s}$. @ex:far-pipe-speed cho $\qty{0.109}{m/s}$ với $\mu = \qty{0.80}{A m^2}$, và $v_\text{t}$ tỉ lệ với $1/\mu^2$. Vậy $\mu = \qty{0.80}{A m^2} \times \sqrt{0{,}109/0{,}110} = \qty{0.80}{A m^2}$: nam châm của bạn đọc có mômen bằng mômen trong ví dụ, sai khác dưới 1 phần trăm.
:::

::: answer exr:far-doorbell
(a) 60 vòng. (b) $\qty{0.052}{A}$.
:::

::: solution exr:far-doorbell
(a) Theo @eq:far-transformer, $N_\text{s} = 1150 \times \qty{12}{V}/\qty{230}{V} = 60$. (b) Một máy biến áp lí tưởng không mất công suất, nên $V_\text{p}I_\text{p} = V_\text{s}I_\text{s}$ và $I_\text{p} = \qty{1.0}{A} \times \qty{12}{V}/\qty{230}{V} = \qty{0.052}{A}$.
:::

::: answer exr:far-line-loss
(a) $\qty{180}{A}$ và $\qty{17}{kW}$, 0,83 phần trăm. (b) $\qty{8700}{A}$ và $\qty{38}{MW}$, lớn hơn cả công suất được gửi đi.
:::

::: solution exr:far-line-loss
(a) $I = \qty{2.0e6}{W}/\qty{11e3}{V} = \qty{182}{A}$, và hao phí là $I^2R = (\qty{182}{A})^2 \times \qty{0.50}{\ohm} = \qty{1.65e4}{W}$, tức 0,83 phần trăm của $\qty{2.0}{MW}$. (b) $I = \qty{2.0e6}{W}/\qty{230}{V} = \qty{8.7e3}{A}$, và $I^2R = \qty{3.8e7}{W}$. Đường dây không thể tải $\qty{2.0}{MW}$ ở $\qty{230}{V}$: độ sụt áp $IR = \qty{4300}{V}$ dọc theo đường dây lớn hơn $\qty{230}{V}$ rất nhiều. Hao phí tỉ lệ với $I^2$, và với cùng một công suất thì $I$ tỉ lệ với $1/V$, nên hao phí tỉ lệ với $1/V^2$. Máy biến áp, thiết bị đổi điện áp gần như không hao phí, làm cho điện áp cao trở nên khả thi (@est:far-grid).
:::

::: answer exr:far-rails-program
(a) $\tau = \qty{0.125}{s}$. Tại $t = \tau$, chương trình cho $v = \qty{0.733}{m/s}$ và quãng đường $\qty{0.158}{m}$, so với giá trị chính xác $\qty{0.736}{m/s}$ và $\qty{0.158}{m}$. Tại $\qty{1.0}{s}$, nó cho $v = \qty{6.5e-4}{m/s}$ và $\qty{0.250}{m}$, so với $\qty{6.7e-4}{m/s}$ và $\qty{0.250}{m}$. (b) Nhiệt là $\qty{0.200}{J}$, bằng $\tfrac12mv_0^2$. (c) $\qty{0.50}{m/s}$, tốc độ giới hạn $FR/(B^2\ell^2)$.
:::

::: solution exr:far-rails-program
(a) Hằng số thời gian là $\tau = mR/(B^2\ell^2) = \qty{0.10}{kg} \times \qty{0.20}{\ohm}/[(\qty{0.80}{T})^2 \times (\qty{0.50}{m})^2] = \qty{0.125}{s}$. Chương trình lặp lại $v \leftarrow v - (v/\tau)\Delta t$ và $x \leftarrow x + v\,\Delta t$. Các giá trị chính xác là $v = v_0e^{-t/\tau}$, bằng $\qty{0.736}{m/s}$ tại $t = \tau$ và $\qty{6.7e-4}{m/s}$ tại $\qty{1.0}{s}$, và $x = v_0\tau(1 - e^{-t/\tau})$, bằng $\qty{0.158}{m}$ và $\qty{0.250}{m}$. Mỗi bước Euler làm mất một phần $\Delta t/\tau = 0{,}008$ của tốc độ, nhiều hơn một chút so với giá trị chính xác $1 - e^{-\Delta t/\tau}$, nên tốc độ của chương trình hơi thấp. Sai số tăng theo số bước, tới 3 phần trăm của tốc độ nhỏ tại $\qty{1.0}{s}$, và nó giảm tỉ lệ với $\Delta t$. (b) Dòng điện là $B\ell v/R$, nên nhiệt của một bước là $(B\ell v)^2\Delta t/R$. Tổng là $\qty{0.200}{J}$, bằng động năng $\tfrac12 \times \qty{0.10}{kg} \times (\qty{2.0}{m/s})^2$ lúc đầu. (c) Định luật Newton trở thành $m\,\mathrm{d}v/\mathrm{d}t = F - B^2\ell^2v/R$. Tốc độ tăng theo $v_\text{t}(1 - e^{-t/\tau})$ tới tốc độ giới hạn $v_\text{t} = FR/(B^2\ell^2) = \qty{0.40}{N} \times \qty{0.20}{\ohm}/\qty{0.16}{T^2 m^2} = \qty{0.50}{m/s}$, mà nó đạt tới với sai khác dưới $10^{-3}$ phần trăm sau $\qty{1.0}{s}$, tức tám hằng số thời gian. Ở tốc độ đó, lực từ bằng lực kéo, và lực kéo thực hiện công với tốc độ $\qty{0.20}{W}$, toàn bộ biến thành nhiệt.
:::

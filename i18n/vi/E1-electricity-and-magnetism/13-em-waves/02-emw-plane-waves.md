---
title: Sóng phẳng và sự phân cực
source: content/E1-electricity-and-magnetism/13-em-waves/02-emw-plane-waves.md
source_hash: "20a9687e"
translator: agent:e1ch13
reviewed_by: ""
---

Hãy nhìn màn hình điện thoại qua một cặp kính râm phân cực, rồi xoay kính từ từ. Với nhiều màn hình, hình ảnh tối hẳn ở một góc và hiện trở lại khi bạn xoay tiếp. Vậy ánh sáng không chỉ có màu và độ sáng: nó còn có một hướng nằm ngang với đường truyền. Đó là hướng của $\mathbf{E}$, gọi là sự phân cực. Mục này tìm hướng của hai trường trong một sóng, và dùng hình dạng đơn giản nhất của @sec:emw-wave-equation, hình sin. Một đài phát thanh phát một sóng sin có một tần số, một laser phát ánh sáng gần như chỉ có một tần số, và mọi sóng khác là tổng của các sóng sin (định lí Fourier).

## Một sóng sin

Lấy hình dạng $f(s) = E_0\cos(ks)$ ở @sec:emw-wave-equation, với $s = z - ct$. Khi đó
$$ E_x = E_0\cos(kz - \omega t) , \qquad B_y = \frac{E_0}{c}\cos(kz - \omega t) , \qquad \omega = ck . $$ {#eq:emw-sine}
Hằng số $E_0$ là *biên độ*, giá trị lớn nhất của trường. Tại một thời điểm, trường lặp lại dọc theo $z$ sau một *bước sóng* $\lambda$, với $k\lambda = 2\pi$; hằng số $k = 2\pi/\lambda$ là *[số sóng]{.idx}*. Tại một điểm, trường lặp lại theo thời gian sau một *chu kì* $T$, với $\omega T = 2\pi$; *tần số* là $f = 1/T = \omega/(2\pi)$. Vậy $\omega = ck$ nói rằng
$$ c = f\lambda . $$ {#eq:emw-c-f-lambda}
Trong một chu kì, sóng đi được một bước sóng. @fig:emw-sine cho hai cách nhìn của cùng một sóng: một ảnh chụp dọc theo $z$ và một đồ thị theo thời gian tại một điểm.

::: figure fig:emw-sine {fig=e1-13-sine width=1}
Sóng sin @eq:emw-sine. (a) Một ảnh chụp dọc theo $z$ tại $t = 0$ (nét liền) và sau một phần tư chu kì (nét đứt): đỉnh sóng dịch sang phải $\lambda/4$. (b) Trường tại điểm $z = 0$ theo thời gian. Hãy đọc bước sóng từ (a) và chu kì từ (b).
:::

::: example ex:emw-fm (Một sóng vô tuyến FM)
Một đài FM phát ở $f = \qty{100}{MHz}$. Tìm bước sóng, số sóng và tần số góc.

Theo @eq:emw-c-f-lambda,
$$ \lambda = \frac{c}{f} = \frac{\const{c}}{\qty{1.00e8}{Hz}} = \qty{3.00}{m} , $$
và $k = 2\pi/\lambda = \qty{2.10}{m^{-1}}$, $\omega = 2\pi f = \qty{6.28e8}{s^{-1}}$. Ăng ten của ô tô, một thanh dài khoảng \qty{0.75}{m}, bằng một phần tư bước sóng.
:::

## Sóng phẳng theo hướng bất kì

Các trường của @eq:emw-sine có cùng giá trị tại mọi điểm của một mặt phẳng $z = \text{const}$. Một sóng như vậy là một sóng phẳng: các mặt sóng của nó, những mặt có cùng pha, là các mặt phẳng song song. Một sóng ở xa nguồn trông giống như vậy trên một vùng nhỏ, cũng như sóng biển trông thẳng trên một đoạn bờ biển ngắn ở xa cơn bão đã tạo ra chúng.

::: definition def:emw-plane-wave (Sóng phẳng)
Một **sóng phẳng** có một tần số, truyền theo hướng của vectơ đơn vị $\hat{\mathbf{k}}$, có các trường
$$ \mathbf{E} = \mathbf{E}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t) , \qquad \mathbf{B} = \mathbf{B}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t) , $$ {#eq:emw-plane-wave}
với các vectơ hằng $\mathbf{E}_0$ và $\mathbf{B}_0$ và *vectơ sóng* $\mathbf{k} = k\hat{\mathbf{k}}$, $k = 2\pi/\lambda$.
:::

Phương trình sóng @eq:emw-wave-3d đúng cho mỗi thành phần của mỗi trường. Với một sóng phẳng, $\nabla^2\mathbf{E} = -k^2\mathbf{E}$ và $\partial^2\mathbf{E}/\partial t^2 = -\omega^2\mathbf{E}$, nên phương trình sóng lại cho $\omega = ck$. Nhưng các phương trình Maxwell nói nhiều hơn phương trình sóng, và chúng quyết định hướng của các trường.

::: derivation der:emw-transverse (Các trường của một sóng phẳng)
Viết $\phi = \mathbf{k}\cdot\mathbf{r} - \omega t$. Gradient của $\cos\phi$ là $-\mathbf{k}\sin\phi$, và đạo hàm của nó theo thời gian là $\omega\sin\phi$.

*Định luật Gauss.* $\nabla\cdot\mathbf{E} = -(\mathbf{k}\cdot\mathbf{E}_0)\sin\phi$. Biểu thức này bằng không tại mọi điểm chỉ khi
$$ \mathbf{k}\cdot\mathbf{E}_0 = 0 . $$
Tương tự, $\nabla\cdot\mathbf{B} = 0$ cho $\mathbf{k}\cdot\mathbf{B}_0 = 0$. Cả hai trường vuông góc với hướng truyền: sóng là *sóng ngang*.

*Định luật Faraday.* Với một vectơ hằng $\mathbf{a}$ và một hàm vô hướng $h$, $\nabla\times(\mathbf{a}\,h) = \nabla h\times\mathbf{a}$. Vậy
$$ \nabla\times\mathbf{E} = -\sin\phi\,(\mathbf{k}\times\mathbf{E}_0) , \qquad -\frac{\partial\mathbf{B}}{\partial t} = -\omega\sin\phi\,\mathbf{B}_0 . $$
Hai biểu thức này bằng nhau tại mọi điểm và mọi thời điểm khi $\omega\mathbf{B}_0 = \mathbf{k}\times\mathbf{E}_0$. Với $\omega = ck$,
$$ \mathbf{B}_0 = \frac{1}{c}\,\hat{\mathbf{k}}\times\mathbf{E}_0 , \qquad B_0 = \frac{E_0}{c} . $$ {#eq:emw-b0}
Định luật Ampère-Maxwell không cho gì mới: nó đúng khi @eq:emw-b0 đúng và $\omega = ck$.
:::

Vậy trong một sóng phẳng trong chân không:

- $\mathbf{E}$, $\mathbf{B}$ và $\hat{\mathbf{k}}$ vuông góc với nhau từng đôi, và $\mathbf{E}\times\mathbf{B}$ hướng theo $\hat{\mathbf{k}}$;
- $E = cB$ tại mọi điểm và mọi thời điểm;
- hai trường cùng pha: chúng bằng không ở cùng những chỗ và lớn nhất ở cùng những chỗ.

Điểm cuối giải quyết @fig:emw-predict: hình (a) đúng. Hình ảnh con lắc sai vì một sóng không phải là một hệ đứng yên ở một chỗ. Năng lượng của nó không chuyển qua lại giữa $\mathbf{E}$ và $\mathbf{B}$; nó đi tới cùng với sóng (@sec:emw-energy). @fig:emw-plane-wave cho các trường dọc theo một đường thẳng của một sóng phẳng.

::: figure fig:emw-plane-wave {fig=e1-13-plane-wave-3d width=1 interactive=plane-wave}
Các trường của một sóng phẳng tại một thời điểm, vẽ dọc theo trục $z$. $\mathbf{E}$ (màu mực) nằm trong mặt phẳng của $x$ và $z$, $\mathbf{B}$ (màu nhấn) trong mặt phẳng của $y$ và $z$. Hãy kiểm tra tại vài điểm rằng $\mathbf{E}\times\mathbf{B}$ hướng theo hướng truyền. Cùng khuôn mẫu đó lấp đầy mọi đường thẳng song song với $z$.
:::

::: example ex:emw-b-field (Từ trường của một sóng vô tuyến)
Gần một máy phát mạnh, một sóng phẳng truyền về phía bắc, theo $+y$, với $\mathbf{E}$ thẳng đứng. Tại một thời điểm $\mathbf{E}$ hướng lên và có độ lớn \qty{30}{V/m}. Tìm $\mathbf{B}$.

Theo @eq:emw-b0, $B = E/c = (\qty{30}{V/m})/\const{c} = \qty{1.0e-7}{T}$, hay \qty{0.10}{\mu T}. Lấy $x$ hướng đông, $y$ hướng bắc và $z$ hướng lên. Khi đó $\hat{\mathbf{k}} = \hat{\mathbf{y}}$ và $\mathbf{E} \propto \hat{\mathbf{z}}$, nên $\mathbf{B} \propto \hat{\mathbf{y}}\times\hat{\mathbf{z}} = \hat{\mathbf{x}}$: hướng đông. Từ trường của Trái Đất khoảng \qty{50}{\mu T}, lớn gấp 500 lần. Một la bàn không nhận thấy sóng, nhưng trường của sóng đổi chiều $10^{8}$ lần mỗi giây, và một ăng ten được điều hưởng theo nó thì nhận thấy.
:::

## Sự phân cực

Hãy lắc đầu một sợi dây thừng lên xuống, và một sóng dao động lên xuống chạy dọc theo dây. Lắc nó sang hai bên, và sóng dao động sang hai bên. Điện trường $\mathbf{E}$ cũng tự do như thế, vì nó chỉ cần vuông góc với đường truyền. Trong @eq:emw-plane-wave, hướng của $\mathbf{E}_0$ cố định. Một sóng như vậy *[phân cực thẳng]{.idx key="phân cực!thẳng"}*, và hướng của $\mathbf{E}$ là hướng phân cực của nó. Đầu mút của $\mathbf{E}$, nhìn tại một điểm, đi qua đi lại dọc theo một đường thẳng. Với một sóng truyền theo $z$, trường có thể theo bất kì hướng nào trong mặt phẳng của $x$ và $y$.

Cộng hai sóng phân cực thẳng truyền theo $z$ có cùng tần số, một sóng phân cực theo $x$ và một sóng theo $y$. Tổng lại là một nghiệm, vì các phương trình là tuyến tính:
$$ E_x = E_{0x}\cos(kz - \omega t) , \qquad E_y = E_{0y}\cos(kz - \omega t + \delta) . $$ {#eq:emw-two-components}
Nếu độ lệch pha $\delta$ bằng không, tổng phân cực theo một đường thẳng nằm giữa hai trục. Nếu $\delta = \pm 90°$ và $E_{0x} = E_{0y}$, đầu mút của $\mathbf{E}$ tại một điểm đi vòng trên một đường tròn, mỗi chu kì một vòng: sóng *[phân cực tròn]{.idx key="phân cực!tròn"}*. Với các giá trị khác, đầu mút đi vòng trên một elip: sóng *[phân cực elip]{.idx key="phân cực!elip"}*. @fig:emw-polarization cho các đường đi.

::: figure fig:emw-polarization {fig=e1-13-polarization width=1}
Đường đi của đầu mút $\mathbf{E}$ tại một điểm, nhìn với sóng đi về phía bạn, cho tổng @eq:emw-two-components. (a) Thẳng, $\delta = 0$. (b) Tròn, $E_{0x} = E_{0y}$ và $\delta = 90°$. (c) Elip. (d) Ánh sáng không phân cực: hướng thay đổi ngẫu nhiên, quá nhanh để mọi cảm biến theo kịp.
:::

::: definition def:emw-polarization (Sự phân cực của sóng)
**Sự phân cực của sóng**, với một sóng có một tần số, là đường đi mà đầu mút của $\mathbf{E}$ vạch ra tại một điểm: một đường thẳng, một đường tròn hay một elip. Ánh sáng của Mặt Trời và của một ngọn đèn *[không phân cực]{.idx key="ánh sáng không phân cực"}*: nó là tổng của các sóng từ một số rất lớn nguyên tử với hướng và pha ngẫu nhiên. Hướng của $\mathbf{E}$ thay đổi ngẫu nhiên cứ sau vài femtô giây, nhanh đến mức không con mắt hay cảm biến nào theo kịp.
:::

## Kính phân cực

Để tìm hướng của $\mathbf{E}$, ta cần một thứ phân biệt được hai hướng. Một *[kính phân cực]{.idx}* cho qua phần của $\mathbf{E}$ theo một hướng, là trục của nó, và chặn phần vuông góc với hướng đó. Loại đơn giản nhất là một lưới các dây kim loại song song, đặt gần nhau hơn bước sóng (@fig:emw-wire-grid). Phần của $\mathbf{E}$ dọc theo các dây làm dòng điện chạy trong chúng. Các dòng điện này lại tạo ra một sóng, sóng này triệt tiêu sóng tới ở phía sau lưới, và chúng mất năng lượng dưới dạng nhiệt. Phần của $\mathbf{E}$ cắt ngang các dây không thể làm dòng điện chạy xa, nên nó đi qua. Trục của một [lưới dây]{.idx key="kính phân cực!lưới dây"} vuông góc với các dây. Một lưới dây cách nhau vài xentimét là một kính phân cực cho vi sóng; [Hertz]{.idx key="Hertz, Heinrich"} đã dùng một lưới như vậy năm 1888.

::: figure fig:emw-wire-grid {fig=e1-13-wire-grid width=1}
Một lưới dây thẳng đứng làm kính phân cực. (a) Một sóng có $\mathbf{E}$ dọc theo các dây làm dòng điện $I$ chạy trong chúng và không đi qua. (b) Một sóng có $\mathbf{E}$ cắt ngang các dây thì đi qua. Lưu ý rằng trục của kính phân cực vuông góc với các dây.
:::

Với ánh sáng, các dây phải gần nhau hơn vài trăm nanômét. [Edwin Land]{.idx key="Land, Edwin"} làm ra một tấm như vậy năm 1938: một màng nhựa được kéo căng để các phân tử dài của nó xếp thẳng hàng, rồi nhuộm iốt, chất cho phép electron chuyển động dọc theo các phân tử [@land1951]. Màng này hoạt động như một lưới dây phân tử. Nó có trong kính râm, trong kính lọc máy ảnh, và trong mọi [màn hình tinh thể lỏng]{.idx} (LCD): ánh sáng rời một màn hình LCD đã đi qua một kính phân cực ở cuối cùng, nên nó phân cực thẳng. Phần lớn màn hình OLED cũng có một kính phân cực ở trên cùng, để giảm chói do ánh sáng trong phòng.

::: derivation der:emw-malus (Định luật Malus)
Một sóng phân cực thẳng có biên độ $E_0$ chiếu vào một kính phân cực lí tưởng có trục hợp với $\mathbf{E}_0$ một góc $\theta$. Viết $\mathbf{E}_0$ thành một phần $E_0\cos\theta$ dọc theo trục và một phần $E_0\sin\theta$ vuông góc với trục. Chỉ phần thứ nhất đi qua. Cường độ của một sóng, tức công suất trên một đơn vị diện tích, tỉ lệ với bình phương biên độ của nó (@sec:emw-energy chỉ ra điều này). Vậy cường độ phía sau kính phân cực là
$$ I = I_0\cos^2\theta , $$ {#eq:emw-malus}
trong đó $I_0$ là cường độ của sóng chiếu vào nó. Với ánh sáng không phân cực, $\theta$ nhận mọi giá trị với trọng số như nhau. Giá trị trung bình của $\cos^2\theta$ trên một vòng đầy đủ là $\tfrac{1}{2}$, nên một kính phân cực lí tưởng cho qua một nửa cường độ của ánh sáng không phân cực, và ánh sáng phía sau nó phân cực theo trục.
:::

[Étienne-Louis Malus]{.idx key="Malus, Étienne-Louis"} công bố [định luật này]{.idx key="định luật Malus"} năm 1809, từ ánh sáng phản xạ trên thủy tinh, rất lâu trước khi người ta biết ánh sáng là một sóng của các trường. @fig:emw-polarizer cho hai kính phân cực đặt nối tiếp, và @fig:emw-malus cho định luật. Khi hai trục vuông góc, không có ánh sáng nào đi qua. Đặt một kính phân cực thứ ba ở giữa chúng ở góc $45°$, và ánh sáng lại đi qua: mỗi kính phân cực lấy một phần mới của trường đã đi qua kính trước nó (@exr:emw-three-polarizers).

::: figure fig:emw-polarizer {fig=e1-13-polarizer width=1}
Ánh sáng không phân cực đi qua kính phân cực thứ nhất, P1, rồi qua kính phân cực thứ hai, P2, có trục xoay một góc $\theta$. Các vạch ngắn trên mỗi tấm cho trục của nó. Giữa hai tấm, mũi tên cho $\mathbf{E}$ và phần của nó dọc theo trục của P2.
:::

::: figure fig:emw-malus {fig=e1-13-malus width=0.8}
Định luật Malus @eq:emw-malus: cường độ phía sau P2 tính theo phần của cường độ phía trước nó, theo góc $\theta$. Các dấu đánh ở các bước $15°$, các góc của bài thực hành dưới đây. Đường nét đứt ở một nửa: giá trị trung bình trên mọi góc.
:::

## Thực hành: ánh sáng phân cực từ một điện thoại

::: lab lab:emw-malus-phone (Định luật Malus với hai điện thoại và một chiếc kính râm) {kind=home kit=phone}
*Dụng cụ.* Hai điện thoại. Điện thoại A có màn hình LCD hoặc OLED; điện thoại B có ứng dụng miễn phí phyphox, đọc cảm biến ánh sáng gần camera trước. Một chiếc kính râm phân cực (hãy thử: nhìn điện thoại A qua một tròng kính và xoay kính; nếu màn hình tối đi ở một góc nào đó, kính là kính phân cực). Một thước đo góc bằng giấy, băng dính, một cây bút chì, và mỗi bên điện thoại A một chồng sách hoặc hộp cao khoảng \qty{10}{cm}. Một căn phòng mà bạn có thể làm tối.

*Các bước.*

1. Dán thước đo góc xuống bàn. Đặt điện thoại A ngửa lên trên nó, với tâm màn hình ở tâm thước đo góc. Kẻ một đường dọc theo cạnh dài của điện thoại trên giấy làm vạch không. Hiển thị một trang trắng trên điện thoại A ở độ sáng tối đa, và tắt chế độ tự động chỉnh độ sáng.
2. Dán phẳng một tròng của kính râm lên đỉnh hai chồng sách, ngay trên tâm màn hình, cao khoảng \qty{10}{cm} so với màn hình. Đặt điện thoại B úp xuống trên tròng kính, với cảm biến ánh sáng của nó ở trên tâm tròng kính. (Tìm cảm biến: trong phyphox, mở *Light* và dùng ngón tay che từng phần phía trên của điện thoại cho đến khi số đọc giảm.)
3. Làm tối căn phòng. Bắt đầu phép đo *Light* trong phyphox, và đọc độ rọi khi điện thoại A ở $0°$.
4. Xoay điện thoại A theo các bước $15°$, từ $0°$ đến $180°$, giữ tâm màn hình ở tâm thước đo góc. Ở mỗi góc, đợi hai giây rồi ghi lại số đọc.
5. Tắt màn hình điện thoại A và đọc mức tối $I_\mathrm{d}$. Đó là do ánh sáng còn sót lại trong phòng.
6. Lặp lại các bước 3 đến 5 hai lần.

::: safety
Không bao giờ nhìn vào Mặt Trời, dù có hay không có kính râm: tròng kính phân cực không làm cho việc nhìn Mặt Trời trở nên an toàn. Không tháo rời điện thoại hay màn hình của nó; bên trong có kính và pin. Cố định tròng kính và các chồng sách để điện thoại B không thể rơi. Bài thực hành không dùng điện lưới, ngoài bộ sạc điện thoại nếu có.
:::
:::

*Phân tích.* Trừ mức tối khỏi mỗi số đọc, $I = I_\mathrm{read} - I_\mathrm{d}$. Tìm góc của số đọc lớn nhất, $\theta_0$, và đặt $\theta$ là góc tính từ đó. Vẽ $I$ theo $\cos^2\theta$. Định luật Malus tiên đoán một đường thẳng đi qua gốc tọa độ. Kính râm thật không chặn hết ánh sáng ở $90°$, nên bạn sẽ được một đường $I = I_\mathrm{min} + (I_\mathrm{max} - I_\mathrm{min})\cos^2\theta$ với $I_\mathrm{min}$ nhỏ. Tỉ số $I_\mathrm{max}/I_\mathrm{min}$ cho bạn biết tròng kính tốt đến đâu khi làm kính phân cực. @fig:emw-phone-lab cho cách bố trí.

::: figure fig:emw-phone-lab {fig=e1-13-phone-lab width=0.9}
Cách bố trí bài thực hành, nhìn từ bên cạnh. Điện thoại A nằm ngửa trên thước đo góc và chiếu ánh sáng phân cực lên qua tròng kính râm, đặt trên hai chồng sách. Điện thoại B nằm úp trên tròng kính, với cảm biến ánh sáng ở trên tâm màn hình.
:::

*Độ bất định.* Bạn có thể đọc góc chính xác đến khoảng $2°$. Gần $45°$, nơi $\cos^2\theta$ thay đổi nhanh nhất, $2°$ làm $\cos^2\theta$ thay đổi khoảng 0,035, ba đến bốn phần trăm của $I_0$. Cảm biến của điện thoại B tự đổi thang đo và không hoàn toàn tuyến tính khi ánh sáng yếu. Hãy kiểm tra nó: đặt một, rồi hai tờ giấy trắng lên tròng kính ở $\theta = 0$; nếu mỗi tờ cho qua cùng một tỉ lệ, các số đọc tạo thành một cấp số nhân. Một màn hình nhấp nháy (nhiều màn hình OLED giảm độ sáng bằng cách nhấp nháy) làm số đọc nhảy; hãy lấy giá trị ở giữa của các số đọc trong hai giây.

::: check chk:emw-plane-waves
1. Một sóng phẳng truyền theo $-x$, với $\mathbf{E}$ theo $+z$ tại một điểm. $\mathbf{B}$ hướng về phía nào ở đó?
2. Ánh sáng xanh lục có bước sóng \qty{550}{nm}. Tìm tần số của nó.
3. Hai kính phân cực lí tưởng có trục hợp với nhau góc $60°$. Ánh sáng không phân cực có cường độ $I_\mathrm{u}$ chiếu vào kính thứ nhất. Ánh sáng ra khỏi kính thứ hai có cường độ bao nhiêu?
4. Vì sao một lưới dây là kính phân cực cho vi sóng, nhưng không phải cho ánh sáng nhìn thấy, nếu các dây cách nhau \qty{1}{mm}?
:::

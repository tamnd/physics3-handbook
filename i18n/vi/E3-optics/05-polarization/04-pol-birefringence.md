---
title: Lưỡng chiết
source: content/E3-optics/05-polarization/04-pol-birefringence.md
source_hash: "f6323d7f"
translator: agent
reviewed_by: ""
---

Năm 1669, Rasmus Bartholin đặt một tinh thể trong suốt từ Iceland lên trang sách và thấy mỗi chữ hiện thành hai. Đó là tinh thể canxit. Năm 1690, Huygens giải thích hai ảnh bằng hai loại sóng con [@huygens1690]. Vì sao một mẩu tinh thể tạo ra hai ảnh, và vì sao hai ảnh đó thay đổi khác nhau dưới kính phân cực?

## Hai chiết suất trong một tinh thể

Chiết suất của một môi trường là $n = \sqrt{\kappa}$ (@eq:lit-maxwell-index). Ở đây $\kappa$ đo trường của ánh sáng đẩy các electron của môi trường mạnh đến mức nào. Trong thủy tinh, các electron đáp ứng như nhau theo mọi hướng. Trong nhiều tinh thể, các nguyên tử xếp thành hàng và thành lớp. Electron chuyển động theo một số hướng dễ hơn theo các hướng khác. Khi đó $\kappa$, và do đó chiết suất, phụ thuộc vào hướng của $\mathbf{E}$ trong tinh thể.

Canxit và thạch anh có một hướng đặc biệt, gọi là **quang trục của tinh thể**. Đó là một hướng chứ không phải một đường, nên mọi đường song song với hướng đó đều là quang trục. Ánh sáng có trường vuông góc với quang trục gặp chiết suất $n_\mathrm{o}$, gọi là chiết suất thường. Ánh sáng có trường dọc theo quang trục gặp chiết suất bất thường $n_\mathrm{e}$. Tinh thể loại này là tinh thể đơn trục. Hiệu $\Delta n = n_\mathrm{e} - n_\mathrm{o}$ gọi là **lưỡng chiết** của tinh thể.

| Tinh thể | $\lambda$ (nm) | $n_\mathrm{o}$ | $n_\mathrm{e}$ | $\Delta n$ |
| --- | --- | --- | --- | --- |
| canxit | 589,3 | 1,65834 | 1,48613 | $-0{,}17221$ |
| canxit | 632,8 | 1,65569 | 1,48491 | $-0{,}17078$ |
| thạch anh | 589,3 | 1,54421 | 1,55331 | $+0{,}00910$ |
| thạch anh | 632,8 | 1,54261 | 1,55165 | $+0{,}00904$ |

: Chiết suất của canxit và của thạch anh tinh thể ở nhiệt độ phòng. Các giá trị tính từ công thức tán sắc mà Ghosh khớp với các chiết suất đo được [@ghosh1999]. Canxit có lưỡng chiết âm và lớn, còn thạch anh có lưỡng chiết dương và nhỏ. {#tbl:pol-indices}

Lưỡng chiết của canxit lớn gấp khoảng 19 lần của thạch anh (@tbl:pol-indices). Vì thế qua canxit ta thấy hai ảnh, còn qua thạch anh thì mắt không thấy.

## Sóng thường và sóng bất thường

Giờ cho sóng phẳng đi qua tinh thể, với vectơ sóng $\mathbf{k}$ hợp với quang trục góc $\theta$. Mặt phẳng chứa $\mathbf{k}$ và quang trục là mặt phẳng chính của tinh thể. Tinh thể cho hai trạng thái phân cực thẳng đi qua mà không đổi. Trong sóng thường, $\mathbf{E}$ vuông góc với mặt phẳng chính, nên cũng vuông góc với quang trục. Chiết suất của sóng này là $n_\mathrm{o}$ theo mọi hướng. Trong sóng bất thường, $\mathbf{E}$ nằm trong mặt phẳng chính. Chiết suất của sóng bất thường thay đổi theo hướng truyền:
$$ \frac{1}{n^2(\theta)} = \frac{\cos^2\theta}{n_\mathrm{o}^2} + \frac{\sin^2\theta}{n_\mathrm{e}^2} . $$ {#eq:pol-index-ellipse}
Dọc theo quang trục, $n(0) = n_\mathrm{o}$ và hai sóng như nhau (@fig:pol-wavelets). Vuông góc với quang trục, $n(90^\circ) = n_\mathrm{e}$. Ánh sáng ở mọi trạng thái khác tách thành phần thường và phần bất thường. Hai phần này đi qua tinh thể độc lập với nhau.

::: figure fig:pol-wavelets {fig=e3-05-wavelets width=0.8}
Các sóng con từ một điểm trong canxit, sau cùng một khoảng thời gian, trong mặt phẳng chứa quang trục. Sóng con thường là đường tròn bán kính $c/n_\mathrm{o}$. Sóng con bất thường là một elip, tiếp xúc với đường tròn trên quang trục. Theo hướng vuông góc với quang trục, elip đạt tới $c/n_\mathrm{e}$. Canxit có $n_\mathrm{e} < n_\mathrm{o}$, nên elip nằm ngoài đường tròn. Xét mặt sóng phẳng có vectơ sóng $\mathbf{k}$ hợp với quang trục góc $\theta$. Mặt sóng tiếp xúc với elip tại điểm $Q$ nằm ngoài đường thẳng của $\mathbf{k}$. Năng lượng của sóng truyền theo tia tới $Q$, hợp với $\mathbf{k}$ góc $\rho$.
:::

## Hai ảnh

Huygens dựng mỗi mặt sóng mới từ các sóng con, như ở @sec:rfr-snell. Trong canxit, các sóng con thường là những mặt cầu. Các sóng con bất thường là những elipxoit tròn xoay, có bán kính $c/n_\mathrm{o}$ dọc theo quang trục và $c/n_\mathrm{e}$ theo hướng vuông góc (@fig:pol-wavelets). Mặt sóng phẳng là mặt phẳng tiếp xúc với mọi sóng con. Với elipxoit tròn xoay, tiếp điểm của mặt phẳng không nằm trên pháp tuyến của mặt phẳng. Vì vậy năng lượng của sóng bất thường truyền lệch một góc so với vectơ sóng.

::: derivation der:pol-walk-off (Góc lệch tia)
Ta làm việc trong mặt phẳng chính, với trục $X$ dọc theo quang trục. Sau thời gian $t$, sóng con bất thường là elip $X^2/a^2 + Y^2/b^2 = 1$, với $a = ct/n_\mathrm{o}$ và $b = ct/n_\mathrm{e}$. Mặt sóng có pháp tuyến đơn vị $(\cos\theta,\ \sin\theta)$ tiếp xúc với elip tại điểm mà pháp tuyến của elip, $(X/a^2,\ Y/b^2)$, song song với $(\cos\theta,\ \sin\theta)$. Vậy tiếp điểm là
$$ (X,\ Y) \propto (a^2\cos\theta,\ b^2\sin\theta) . $$
Tia đi từ tâm tới điểm này hợp với quang trục góc $\theta + \rho$, với
$$ \tan(\theta + \rho) = \frac{b^2}{a^2}\tan\theta = \frac{n_\mathrm{o}^2}{n_\mathrm{e}^2}\tan\theta . $$ {#eq:pol-walk-off}
Điểm này nằm trên elip, và điều đó xác định thừa số tỉ lệ. Khi đó khoảng cách từ tâm tới mặt sóng là $X\cos\theta + Y\sin\theta = \sqrt{a^2\cos^2\theta + b^2\sin^2\theta}$. Khoảng cách này bằng $ct/n(\theta)$, và nó cho @eq:pol-index-ellipse.
:::

Xét ánh sáng chiếu vuông góc vào một mặt của tinh thể. Theo định luật khúc xạ ánh sáng, vectơ sóng của mỗi sóng vẫn nằm dọc theo pháp tuyến của mặt. Tia thường đi thẳng. Tia bất thường lệch đi góc $\rho$ trong mặt phẳng chính, và ra khỏi tinh thể ở vị trí dịch sang bên. Vì vậy một chấm dưới tinh thể hiện thành hai (@fig:pol-calcite).

::: example ex:pol-calcite-split (Tinh thể dày bao nhiêu?)
Một bản canxit có quang trục hợp với pháp tuyến của hai mặt góc $45^\circ$, gần với trường hợp tinh thể tự nhiên. Ánh sáng vàng \qty{589}{nm} chiếu vuông góc vào bản. Tìm góc lệch tia, và bề dày làm hai ảnh cách nhau \qty{1.0}{mm}.

*Ước lượng.* $(n_\mathrm{o}/n_\mathrm{e})^2 \approx 1{,}25$, nên tang của góc giữa tia và quang trục lớn hơn của vectơ sóng khoảng $25\,\%$. Góc lệch cỡ vài độ, và bản phải dày cỡ vài milimét.

*Lời giải.* @eq:pol-walk-off với $\theta = 45^\circ$ cho $\tan(\theta + \rho) = (1{,}65834/1{,}48613)^2 = 1{,}2452$, nên $\theta + \rho = 51{,}23^\circ$ và $\rho = 6{,}23^\circ$. Độ dịch sang bên là $d\tan\rho = 0{,}1092\,d$. Muốn dịch \qty{1.0}{mm} cần $d = 1{,}0/0{,}1092 = \qty{9.2}{mm}$.

*Kiểm tra.* Góc lệch tia lớn nhất của canxit, tính từ $\tan\rho_\mathrm{max} = (n_\mathrm{o}^2 - n_\mathrm{e}^2)/(2n_\mathrm{o}n_\mathrm{e})$, là $6{,}27^\circ$ ở $\theta = 41{,}9^\circ$. Vậy góc $45^\circ$ gần với cách cắt tốt nhất. Tinh thể dày \qty{1}{cm} cho hai ảnh cách nhau khoảng \qty{1}{mm}, như bạn thấy với tinh thể mua ở cửa hàng.
:::

::: figure fig:pol-calcite {fig=e3-05-calcite width=1}
Bản canxit đặt trên một chấm. (a) Hình nhìn từ bên cạnh, trong mặt phẳng chính. Tia thường o đi thẳng qua. Tia bất thường e lệch đi $\rho = 6{,}2^\circ$ và ra khỏi bản ở vị trí dịch sang bên. Các dấu chấm trên tia o cho $\mathbf{E}$ hướng ra khỏi trang, và các vạch ngắn trên tia e cho $\mathbf{E}$ nằm trong trang. (b) Nhìn từ trên xuống qua kính phân cực. Khi trục của kính phân cực vuông góc với mặt phẳng chính, chỉ ảnh o hiện ra. Khi trục nằm trong mặt phẳng chính, chỉ ảnh e hiện ra.
:::

Giờ hãy trở lại câu hỏi Dự đoán. Khi bạn xoay tinh thể trên trang giấy, mặt phẳng chính quay theo. Ảnh o đứng yên, còn ảnh e đi vòng quanh ảnh o trên đường tròn. Hai ảnh phân cực thẳng theo hai hướng vuông góc với nhau. Sóng o có $\mathbf{E}$ vuông góc với mặt phẳng chính, còn sóng e có trường nằm trong mặt phẳng đó. Vì vậy kính phân cực đặt trên tinh thể làm một ảnh mờ đi khi làm ảnh kia sáng lên. Cứ mỗi lần xoay $90^\circ$, một ảnh tắt hẳn.

## Độ lệch pha giữa hai sóng

Cắt một bản tinh thể có quang trục nằm trong mặt bản, và chiếu ánh sáng vuông góc vào bản. Lúc này $\theta = 90^\circ$, góc lệch tia bằng không, và hai sóng đi cùng nhau. Chúng vẫn đi qua bản với tốc độ khác nhau, ứng với các chiết suất $n_\mathrm{o}$ và $n_\mathrm{e}$. Trong mặt bản, hướng có chiết suất nhỏ hơn là trục nhanh, và hướng vuông góc với nó là trục chậm. Trong thạch anh, trục nhanh vuông góc với quang trục. Trong canxit, trục nhanh chính là quang trục.

Bản có bề dày $d$ cho hai sóng các quang lộ khác nhau (@eq:lit-optical-path), và do đó độ lệch pha
$$ \Gamma = \frac{2\pi\,\lvert\Delta n\rvert\,d}{\lambda} . $$ {#eq:pol-retardance}
Sóng theo trục chậm ra khỏi bản chậm pha hơn một lượng $\Gamma$. Khi trục nhanh theo $x$, bản có ma trận Jones
$$ \mathsf{W}(\Gamma) = \begin{pmatrix} 1 & 0 \\ 0 & e^{-i\Gamma} \end{pmatrix} , $$ {#eq:pol-plate-matrix}
sai khác một pha chung. Dấu đến từ cách viết sóng $e^{i(\omega t - kz)}$ của sách này: quang lộ dài hơn nghĩa là chậm pha hơn, ứng với thừa số $e^{-i\Gamma}$.

$\Gamma$ lớn cỡ nào? Một bản thạch anh dày \qty{1.00}{mm} có $\lvert\Delta n\rvert d = \qty{9.04}{\micro m}$ ở \qty{633}{nm}, nên $\Gamma = 89{,}76$ rad, tức 14,29 bước sóng. Ở \qty{589}{nm}, cùng bản đó cho 15,44 bước sóng. Chỉ cần màu hay bề dày thay đổi một chút, trạng thái ra khỏi bản đã thay đổi. Để cho độ lệch pha một phần tư bước sóng ở \qty{633}{nm}, một bản thạch anh đơn phải dày chỉ \qty{17.5}{\micro m}. Ở phần sau của chương, các bản mỏng như vậy biến ánh sáng phân cực thẳng thành ánh sáng phân cực tròn. Các lớp nhựa dày bị ứng suất thì cho màu sắc khi đặt giữa hai kính phân cực.

::: check chk:pol-birefringence
1. Với ánh sáng truyền vuông góc với quang trục, hãy dùng @tbl:pol-indices để tìm sóng nhanh hơn trong canxit và trong thạch anh.
2. Tìm chiết suất của sóng bất thường trong thạch anh ở \qty{633}{nm} với $\theta = 30^\circ$.
3. Ánh sáng truyền dọc theo quang trục của canxit cho một ảnh của chấm, không phải hai. Vì sao?
4. Tìm $\Gamma$ theo số bước sóng với bản canxit dày \qty{0.10}{mm} ở \qty{589}{nm}, có quang trục nằm trong mặt bản.
:::

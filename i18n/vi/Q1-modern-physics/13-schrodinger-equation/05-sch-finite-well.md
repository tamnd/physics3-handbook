---
title: Giếng thế hữu hạn và hiệu ứng đường hầm
source: content/Q1-modern-physics/13-schrodinger-equation/05-sch-finite-well.md
source_hash: "503e4c53"
translator: agent
reviewed_by: ""
---

Tường thật không bao giờ cao vô hạn. Một electron trong kim loại bị giữ bằng vài electronvôn, còn một hạt alpha trong hạt nhân bằng vài chục mêga-electronvôn. Mục này hạ thấp các bức tường của hộp. Khi đó sóng lấn vào trong tường, các mức hạ xuống, và hạt có thể ra tới phía bên kia của một bức tường mà nó không đủ năng lượng để vượt qua.

## Giếng có tường hữu hạn

Cho $U = 0$ khi $0 < x < L$ và $U = U_0$ ở bên ngoài. Một chỗ trũng của thế năng có thể giữ hạt lại gọi là **giếng thế**. Với một mức có $0 < E < U_0$, sóng dao động ở bên trong như trong hộp. Ở bên ngoài $E < U$, và theo @eq:sch-kappa sóng tắt dần như $e^{-\kappa|x|}$ với $\kappa = \sqrt{2m(U_0 - E)}/\hbar$. Nghiệm tăng dần ra phía ngoài bị loại, vì nó không chuẩn hoá được.

Tại mỗi bức tường, $\psi$ và độ dốc của nó phải liên tục, như ở bậc thế của Mục 3. Phần dao động bên trong phải nối với cái đuôi tắt dần với cùng giá trị và cùng độ dốc. Với hầu hết các năng lượng, điều này không thoả ở một trong hai bức tường. Chỉ một số năng lượng thoả ở cả hai, và đó là các mức của giếng.

Các mức của giếng hữu hạn là nghiệm của một phương trình không giải được bằng công thức, nhưng máy tính tìm ra chúng ngay. Với một electron trong giếng rộng $\qty{1.0}{nm}$ và sâu $\qty{5.0}{eV}$, các mức là $\qty{0.272}{eV}$, $\qty{1.077}{eV}$, $\qty{2.379}{eV}$ và $\qty{4.059}{eV}$, @fig:sch-finite-well. Hộp cùng bề rộng có các mức $\qty{0.376}{eV}$, $\qty{1.504}{eV}$, $\qty{3.384}{eV}$ và $\qty{6.016}{eV}$. Mỗi mức của giếng hữu hạn đều thấp hơn. Sóng của nó lấn vào tường, nên dài hơn trong hộp một chút và uốn ít hơn.

::: figure fig:sch-finite-well {fig=q1-13-finite-well width=0.8}
Bốn mức của một electron trong giếng rộng $\qty{1.0}{nm}$ và sâu $\qty{5.0}{eV}$, mỗi mức kèm sóng $\psi_n$ của nó, vẽ theo một tỉ lệ riêng. Các sóng lấn vào tường và tắt dần ở đó. Các vạch đứt ngắn đánh dấu các mức của hộp cùng bề rộng. Mỗi mức của giếng hữu hạn nằm dưới mức của hộp có cùng số nút.
:::

Giếng hữu hạn chỉ có một số hữu hạn mức. Một mức cần $E < U_0$, và các mức tăng gần như $n^2$. Giếng của @fig:sch-finite-well có bốn mức. Số mức là số nguyên nhỏ nhất lớn hơn $L\sqrt{8mU_0}/h$, ở đây lớn hơn $3{,}65$. Quy tắc này đúng cho giếng đáy phẳng có hai tường cao bằng nhau. Một giếng như vậy trong một chiều luôn có ít nhất một mức, dù nông đến đâu. Hạt có $E > U_0$ hoàn toàn không bị giữ và có thể có năng lượng bất kì.

Ở mức thấp nhất, cái đuôi bên ngoài có $1/\kappa = \qty{0.090}{nm}$, cỡ một phần mười bề rộng của giếng. Trong 0,8 phần trăm số lần đo, electron được tìm thấy bên trong tường. Một hạt cổ điển có cùng năng lượng không bao giờ tới được đó.

## Phương pháp bắn

Máy tính có thể tìm các mức của một giếng bất kì, dù nó có hình dạng nào, bằng cách thử. Bắt đầu từ sâu bên trong tường trái, nơi $\psi$ rất nhỏ, rồi bước phương trình @eq:sch-tise qua giếng. Trên một lưới có bước $h$, đạo hàm bậc hai là $(\psi_{j+1} - 2\psi_j + \psi_{j-1})/h^2$, và phương trình trở thành một quy tắc cho giá trị kế tiếp:
$$
\psi_{j+1} = 2\psi_j - \psi_{j-1} + \frac{2m}{\hbar^2}(U_j - E)\,\psi_j\,h^2.
$$ {#eq:sch-shoot}
Với electron, khi $x$ tính bằng nanômét và năng lượng bằng electronvôn, thừa số $2m_\mathrm{e}/\hbar^2$ bằng 26,25 theo các đơn vị này. Một chương trình Python ngắn bước qua giếng của @fig:sch-finite-well từ $x = \qty{-1}{nm}$ đến $x = \qty{2}{nm}$:

```text
def shoot(E):                       # psi xa ben phai gieng, voi nang luong E tinh bang eV
    h = 0.001                       # buoc, tinh bang nm
    psi0, psi1 = 0.0, 1e-6          # sau ben trong tuong trai
    for j in range(1, 3000):
        x = -1.0 + j * h
        U = 0.0 if 0 < x < 1 else 5.0
        psi0, psi1 = psi1, 2 * psi1 - psi0 + 26.25 * (U - E) * psi1 * h * h
    return psi1
```

Với hầu hết các năng lượng, sóng vọt tới những giá trị rất lớn ở bên kia tường phải, lên trên hoặc xuống dưới, @fig:sch-shooting. Sóng tăng mãi thì không chuẩn hoá được, nên các năng lượng ấy không phải là mức. Giữa một năng lượng mà đầu sóng vọt lên và một năng lượng mà đầu sóng cắm xuống có một mức. Chia đôi khoảng ấy bốn mươi lần là mức được xác định tới nhiều chữ số. Từ hai giá trị đầu $\qty{0.1}{eV}$ và $\qty{0.5}{eV}$, chương trình tìm ra $\qty{0.272}{eV}$, mức của giếng với ba chữ số.

::: figure fig:sch-shooting {fig=q1-13-shooting width=1 interactive=sch-shooting}
Phương pháp bắn cho mức thấp nhất của giếng ở @fig:sch-finite-well. Mỗi sóng bắt đầu bằng không ở sâu trong tường trái và được bước qua giếng bằng @eq:sch-shoot. Dưới mức, đầu sóng vọt lên; trên mức, đầu sóng cắm xuống. Ở $\qty{0.272}{eV}$, sóng tắt dần bên trong tường phải.
:::

## Hàng rào thế

Giờ hãy lật ngược giếng. Một hàng rào cao $U_0$ và dày $a$ chắn đường một hạt có $E < U_0$, @fig:sch-barrier (a). Hạt cổ điển bị bật lại. Sóng lấn vào hàng rào và tắt dần như $e^{-\kappa x}$, nhưng hàng rào kết thúc trước khi sóng tắt hẳn. Phía sau nó, phần sóng còn lại tiếp tục truyền đi. Hạt đi qua một bức tường mà nó không trèo qua được. Đó là **hiệu ứng đường hầm**.

Tỉ lệ số hạt đi qua được là hệ số truyền qua $T$. Lời giải đầy đủ nối các sóng ở cả hai mặt của hàng rào. Với hàng rào dày, kết quả là
$$
T \approx 16\,\frac{E}{U_0}\left(1 - \frac{E}{U_0}\right)e^{-2\kappa a}, \qquad \kappa = \frac{\sqrt{2m(U_0 - E)}}{\hbar}.
$$ {#eq:sch-tunnel}
Quy tắc này cần $\kappa a \gg 1$, tức là sóng đã giảm rất nhiều khi ở trong hàng rào. Khi đó hàm mũ quyết định độ lớn của $T$, còn thừa số phía trước, nhiều nhất bằng 4, chỉ chỉnh lại nó. Khi qua hàng rào, biên độ được nhân với $e^{-\kappa a}$, và $T$ là bình phương của thừa số ấy.

::: example ex:sch-tunnel-electron (Một electron xuyên qua hàng rào)
Một electron có $E = \qty{1.0}{eV}$ gặp một hàng rào cao $\qty{2.0}{eV}$ và dày $\qty{1.0}{nm}$. Tìm tỉ lệ số electron đi qua. Điều gì thay đổi nếu hàng rào dày $\qty{0.50}{nm}$, và nếu thay electron bằng proton?

Ở đây $U_0 - E = \qty{1.0}{eV}$, và như trong @exr:sch-step-tail, $\kappa = \qty{5.12e9}{m^{-1}}$. Vậy $\kappa a = 5{,}12$, đủ lớn để dùng @eq:sch-tunnel, và $e^{-2\kappa a} = 3{,}55 \times 10^{-5}$. Với $E/U_0 = 0{,}5$, thừa số phía trước bằng 4, và $T = 1{,}4 \times 10^{-4}$. Lời giải đầy đủ cho cùng kết quả với hai chữ số. Cứ khoảng 7 000 electron thì có một electron đi qua.

Với hàng rào $\qty{0.50}{nm}$, $e^{-2\kappa a} = 5{,}96 \times 10^{-3}$ và $T \approx 0{,}024$, lớn hơn một trăm bảy mươi lần. Bề dày giảm một nửa thì hàm mũ được lấy căn bậc hai. Proton nặng hơn electron 1 836 lần, nên $\kappa$ tăng lên $\sqrt{1836} = 42{,}8$ lần. Qua hàng rào $\qty{1.0}{nm}$, nó có $e^{-2\kappa a} \approx 10^{-191}$. Các hạt nặng không xuyên qua được những hàng rào cỡ nguyên tử.
:::

::: figure fig:sch-barrier {fig=q1-13-barrier width=1 interactive=sch-tunnel}
Một electron $\qty{1.0}{eV}$ gặp hàng rào cao $\qty{2.0}{eV}$. (a) Phần thực của sóng với hàng rào dày $\qty{0.50}{nm}$: ở bên trái là sóng tới cùng sóng phản xạ, bên trong là sóng tắt dần, và phía sau là sóng yếu hơn truyền tiếp. (b) Hệ số truyền qua theo bề dày hàng rào, theo lời giải đầy đủ (nét liền) và theo @eq:sch-tunnel (nét đứt). Trên trục logarit, $T$ giảm theo một đường thẳng khi $\kappa a$ lớn hơn khoảng 1.
:::

## Phân rã alpha

Chương 7 để lại một câu đố. Giữa các đồng vị chẵn của poloni, năng lượng của hạt alpha thay đổi chưa tới hai lần, còn chu kì bán rã thay đổi tới 14 bậc độ lớn (@fig:dcy-geiger-nuttall). Năm 1928 George Gamow, và độc lập với ông là Ronald Gurney cùng Edward Condon, giải thích điều đó bằng hiệu ứng đường hầm [@gamow1928].

Gamow hình dung hạt alpha trong hạt nhân như một hạt trong giếng bán kính $R$, @fig:sch-gamow. Ra ngoài $R$, lực hạt nhân hết tác dụng, và hạt nhân con mang điện tích $Z_\mathrm{d}e$ đẩy hạt alpha với năng lượng Coulomb $U(r) = 2Z_\mathrm{d}e^2/(4\pi\varepsilon_0r)$. Với poloni, hạt nhân con là chì, $Z_\mathrm{d} = 82$. Với $R = \qty{1.2}{fm}\,(A_\mathrm{d}^{1/3} + 4^{1/3}) = \qty{9.0}{fm}$, đỉnh của bức tường Coulomb cao khoảng $\qty{26}{MeV}$. Hạt alpha có năng lượng $E$ gặp lại bức tường tại $b = 2Z_\mathrm{d}e^2/(4\pi\varepsilon_0E)$. Giữa $R$ và $b$, nó ở bên trong bức tường.

::: figure fig:sch-gamow {fig=q1-13-gamow width=0.8}
Bức tranh của Gamow về phân rã alpha của poloni. Bên trong $R = \qty{9.0}{fm}$, lực hạt nhân giữ hạt alpha trong một giếng; bên ngoài, năng lượng Coulomb của hạt alpha và hạt nhân chì giảm theo $1/r$. Các đoạn đậm là phần tường mà hạt alpha của $^{212}\mathrm{Po}$, $\qty{8.95}{MeV}$, và của $^{208}\mathrm{Po}$, $\qty{5.22}{MeV}$, phải xuyên qua.
:::

Bức tường này không phẳng, nên không dùng ngay @eq:sch-tunnel được. Một bức tường dày thay đổi chậm có thể cắt thành những lớp mỏng, mỗi lớp có $\kappa(r)$ riêng. Các hàm mũ của các lớp nhân với nhau, nên các số mũ cộng lại:
$$
T \approx e^{-2G}, \qquad 2G = \frac{2}{\hbar}\int_R^b\sqrt{2m_\alpha\,(U(r) - E)}\,\mathrm{d}r.
$$ {#eq:sch-gamow}
Thừa số phía trước được bỏ đi: nó chỉ làm $T$ thay đổi vài lần, còn số mũ làm $T$ thay đổi nhiều bậc độ lớn. Tích phân có dạng đóng, và máy tính cho kết quả ngay.

Bên trong hạt nhân, hạt alpha chuyển động với tốc độ $v = \sqrt{2E/m_\alpha}$, và nó đập vào tường khoảng $v/(2R)$ lần mỗi giây. Mỗi lần đập cho một cơ hội $T$ để thoát ra. Vậy hằng số phân rã là $\lambda = (v/2R)\,e^{-2G}$, và chu kì bán rã là $\ln 2/\lambda$.

::: example ex:sch-gamow (Hai đồng vị của poloni)
Dùng mô hình của Gamow để so sánh $^{212}\mathrm{Po}$, với $E = \qty{8.95}{MeV}$, và $^{208}\mathrm{Po}$, với $E = \qty{5.22}{MeV}$. Lấy năng lượng của hạt alpha bằng giá trị $Q$ của Chương 7 (@sec:dcy-energy).

Với $^{212}\mathrm{Po}$, hạt alpha gặp lại tường tại $b = \qty{26.4}{fm}$, và tích phân cho $2G = 32{,}6$. Với $v = 0{,}069\,c$ và $R = \qty{9.0}{fm}$, hạt alpha đập vào tường $1{,}2 \times 10^{21}$ lần mỗi giây. Mô hình cho $t_{1/2} = \qty{8.7e-8}{s}$, còn kết quả đo là $\qty{2.94e-7}{s}$.

Với $^{208}\mathrm{Po}$, hạt alpha gặp lại tường tại $b = \qty{45.3}{fm}$, và $2G = 64{,}3$. Bức tường dày gần gấp đôi, và hạt alpha nằm sâu hơn dưới đỉnh của nó. Số mũ tăng gấp đôi, và $e^{-2G}$ nhỏ đi $e^{31{,}7} = 6 \times 10^{13}$ lần. Mô hình cho $t_{1/2} = \qty{6.8e6}{s}$, còn kết quả đo là $\qty{9.15e7}{s}$, tức 2,9 năm.
:::

Với sáu đồng vị chẵn của @fig:dcy-geiger-nuttall, mô hình không có số nào được khớp mà vẫn theo sát chu kì bán rã đo được qua 14 bậc độ lớn. Nó lệch mỗi đồng vị từ 1,4 đến 22 lần. Thừa số phía trước, khả năng hạt alpha hình thành trong hạt nhân, và bán kính đều mới chỉ là ước lượng thô. Không cái nào làm thay đổi độ dốc. Quy tắc Geiger và Nuttall cũng suy ra được. Phần lớn nhất của $2G$ tỉ lệ với $Z_\mathrm{d}/v$, và $v$ tăng theo $\sqrt{E}$, nên $\log t_{1/2}$ tăng tuyến tính theo $1/\sqrt{E}$. Q2 tính tích phân ấy và thừa số phía trước.

## Kính hiển vi quét xuyên hầm

Một electron trong kim loại cần công thoát $\phi$, vài electronvôn, để rời khỏi nó (@sec:pho-einstein-equation). Giữa một mũi kim loại và một mặt kim loại, khe chân không là một hàng rào cao cỡ $\phi$. Đặt một hiệu điện thế nhỏ qua khe rộng vài phần mười nanômét, các electron sẽ xuyên qua. Dòng điện tuân theo $e^{-2\kappa a}$, với $a$ là bề rộng của khe.

Với $\phi = \qty{4.5}{eV}$, công thoát của vonfram, $1/\kappa = \qty{0.092}{nm}$. Khe rộng thêm $\qty{0.1}{nm}$ thì dòng giảm 8,8 lần, và khe thay đổi $\qty{0.01}{nm}$ thì dòng thay đổi một phần tư. Gerd Binnig, Heinrich Rohrer và cộng sự đo được sự giảm dốc này năm 1982 [@binnig1982]. Sau đó họ cho một mũi nhọn quét trên một bề mặt và giữ dòng không đổi bằng cách nâng hạ mũi kim. Chuyển động của mũi kim vẽ lại các nguyên tử trên bề mặt. Binnig và Rohrer cùng nhận một nửa giải Nobel Vật lí năm 1986 cho chiếc kính hiển vi này. Nửa còn lại thuộc về Ernst Ruska, người chế tạo kính hiển vi điện tử.

::: check chk:sch-finite-well
1. Mức thấp nhất của giếng hữu hạn nằm trên hay dưới mức thấp nhất của hộp cùng bề rộng?
2. Một hàng rào được làm dày gấp đôi, với $\kappa a$ lớn. $e^{-2\kappa a}$ thay đổi theo luỹ thừa nào?
3. Vì sao một hạt alpha $\qty{9}{MeV}$ có thể rời một hạt nhân có bức tường Coulomb cao $\qty{26}{MeV}$?
:::

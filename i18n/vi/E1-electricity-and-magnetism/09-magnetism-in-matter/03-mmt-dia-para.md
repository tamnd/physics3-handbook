---
title: Nghịch từ và thuận từ
source: content/E1-electricity-and-magnetism/09-magnetism-in-matter/03-mmt-dia-para.md
source_hash: "16eba732"
translator: agent:e1ch03
reviewed_by: ""
---

Hãy trở lại với năm vật treo trên sợi chỉ của @fig:mmt-predict. Chỉ có chiếc kẹp sắt nhảy tới nam châm. Đồng xu bằng đồng, quả nho và chiếc nhẫn vàng bị đẩy ra, còn viên giấy nhôm bị hút. Các lực này yếu đến mức sợi chỉ che mất hiệu ứng. Với những vật liệu như thế, độ cảm từ rất nhỏ và có thể mang dấu dương hoặc dấu âm, như các giá trị đo được trên @fig:mmt-chi-scale cho thấy. [Bismut]{.idx key="bismut"}, đồng, nước và hầu hết các chất khác có $\chi_m < 0$: độ từ hóa của chúng ngược hướng với từ trường. Nhôm, platin và ôxi có $\chi_m > 0$: độ từ hóa của chúng cùng hướng với từ trường. Sắt thuộc một loại khác, nằm rất xa ngoài thang đo.

::: figure fig:mmt-chi-scale {fig=e1-09-chi-scale width=1}
Độ lớn của độ cảm từ của một số vật liệu ở nhiệt độ phòng, trên thang log. Phía trên đường thẳng là các vật liệu thuận từ ($\chi_m > 0$); phía dưới là các vật liệu nghịch từ ($\chi_m < 0$). Ôxi lỏng ở $-200$ °C. Các giá trị lấy từ [@griffiths2017], Bảng 6.1. Độ cảm từ của sắt cỡ $10^3$ hoặc hơn và phụ thuộc vào từ trường.
:::

Dấu quyết định lực. Một vật liệu có $\chi_m > 0$ bị hút về phía từ trường mạnh, và một vật liệu có $\chi_m < 0$ bị đẩy ra xa nó. Vì vậy [quả nho]{.idx sub="bị nam châm đẩy"} của @fig:mmt-opening, phần lớn là nước, di chuyển ra xa nam châm. Mục này giải thích hai dấu bằng các nguyên tử của @sec:mmt-atoms, rồi tính lực.

## Nghịch từ

Các phân tử nước không có mômen nào để nam châm làm quay, thế mà nam châm vẫn đẩy quả nho. Chính từ trường tạo ra cho mỗi phân tử một mômen nhỏ, ngược hướng với từ trường. Phản ứng này là **tính nghịch từ**, và mọi vật chất đều có nó. Trong một vật liệu mà các nguyên tử không có mômen riêng, như nước, đó là phản ứng duy nhất, và vật liệu là nghịch từ. Ở đồng, các electron tự do góp thêm một tính thuận từ nhỏ, yếu hơn tính nghịch từ, nên đồng cũng là chất nghịch từ.

::: derivation der:mmt-diamagnetic (Mômen mà từ trường thêm vào một quỹ đạo)
Một electron chuyển động quanh hạt nhân trên một đường tròn bán kính $r$ với tốc độ $v$. Lực hút của hạt nhân, $F_\mathrm{e}$, giữ nó trên đường tròn: $F_\mathrm{e} = m_\mathrm{e} v^2/r$. Bây giờ bật một từ trường $\mathbf{B}$ vuông góc với quỹ đạo, và ta giả sử bán kính không đổi. Lực từ $-e\mathbf{v}\times\mathbf{B}$ có độ lớn $evB$ và hướng dọc theo bán kính: về phía tâm hoặc ra xa tâm, tùy theo chiều của quỹ đạo. Với quỹ đạo của @fig:mmt-dia-orbit (a), nó hướng về phía tâm, nên bây giờ một lực lớn hơn giữ electron trên cùng đường tròn, và electron phải chuyển động nhanh hơn:
$$ \frac{m_\mathrm{e}(v + \Delta v)^2}{r} = F_\mathrm{e} + e(v + \Delta v)B . $$
Độ thay đổi $\Delta v$ nhỏ, nên ta chỉ giữ các số hạng bậc nhất theo $\Delta v$ và $B$: $2m_\mathrm{e} v\,\Delta v/r = evB$, hay
$$ \Delta v = \frac{erB}{2m_\mathrm{e}} . $$
Mômen của quỹ đạo là $evr/2$ (@der:mmt-orbit-moment), nên nó thay đổi một lượng $er\,\Delta v/2$:
$$ \Delta m = \frac{e^2 r^2 B}{4m_\mathrm{e}} . $$ {#eq:mmt-dia-moment}
Với quỹ đạo này mômen ngược hướng với $\mathbf{B}$, nên độ thay đổi cũng ngược hướng với $\mathbf{B}$. Với quỹ đạo của @fig:mmt-dia-orbit (b), đi theo chiều kia, lực hướng ra xa tâm, electron chậm lại, và mômen của nó, cùng hướng với $\mathbf{B}$, trở nên nhỏ hơn. Một lần nữa độ thay đổi ngược hướng với $\mathbf{B}$.
:::

::: figure fig:mmt-dia-orbit {fig=e1-09-dia-orbit width=1}
Hai quỹ đạo cùng bán kính trong một từ trường $\mathbf{B}$ hướng ra khỏi trang. (a) Ngược chiều kim đồng hồ: lực từ $F_\mathrm{B}$ cộng thêm vào lực hút $F_\mathrm{e}$ của hạt nhân, và electron nhanh lên. (b) Cùng chiều kim đồng hồ: $F_\mathrm{B}$ hướng ra ngoài, và electron chậm lại. Trong cả hai trường hợp, độ thay đổi $\Delta\mathbf{m}$ của mômen hướng vào trong trang, ngược với $\mathbf{B}$.
:::

Vậy cả hai chiều chuyển động đều cho một độ thay đổi mômen ngược hướng với từ trường. Trong một nguyên tử không có mômen, các quỹ đạo của hai chiều triệt tiêu nhau trước khi bật từ trường, nhưng các độ thay đổi của chúng cộng lại. Electron nhanh lên bằng cách nào? Trong khi từ trường tăng, nó làm thay đổi từ thông qua quỹ đạo, và một từ thông biến thiên tạo ra một điện trường dọc theo quỹ đạo đẩy electron. Chương 10 xét hiệu ứng này, đó là định luật Faraday. Nó cho cùng $\Delta v$, và nó cho thấy phản ứng chống lại sự thay đổi của từ trường, như quy tắc Lenz nói.

Độ thay đổi nhỏ. Với $r = a_0$ và $B = \qty{1}{T}$, @eq:mmt-dia-moment cho $\Delta m = \qty{1.97e-29}{A.m^2}$, hai phần triệu magneton Bohr.

::: estimate est:mmt-water-chi (Độ cảm từ của nước)
Trong một nguyên tử hay một phân tử, các quỹ đạo hướng theo mọi phương, và chỉ phần của quỹ đạo vuông góc với $\mathbf{B}$ có đóng góp. Trung bình của $r^2$ trên phần này bằng $2/3$ bình phương khoảng cách trung bình của electron đến hạt nhân, nên trung bình mỗi electron thêm vào $-e^2 r^2 B/(6m_\mathrm{e})$. Lấy $r = a_0$ cho mỗi electron. Nước có $\qty{3.34e28}{m^{-3}}$ phân tử, mỗi phân tử 10 electron, nên $n = \qty{3.34e29}{m^{-3}}$ electron. Khi đó $M = -n e^2 a_0^2 B/(6m_\mathrm{e})$, và với $B \approx \mu_0 H$,
$$ \chi_m = \frac{M}{H} = -\frac{\mu_0 n e^2 a_0^2}{6m_\mathrm{e}} = -5.5 \times 10^{-6} . $$
Giá trị đo được là $-9{,}0 \times 10^{-6}$.
:::

Dấu và bậc độ lớn đều đúng, như vậy là tốt với một mô hình chỉ dựa vào một bán kính ước đoán. Lí thuyết lượng tử của nguyên tử cho bình phương bán kính trung bình của mỗi electron. Nó cũng xác nhận kết quả của mô hình: phản ứng nghịch từ của một lớp đầy không phụ thuộc vào nhiệt độ, vì nó không phụ thuộc vào hướng của các nguyên tử.

## Thuận từ

Một nguyên tử có các electron không ghép cặp có mômen riêng, khoảng một magneton Bohr. Trong từ trường, năng lượng của mômen, $U = -\mathbf{m}\cdot\mathbf{B}$, nhỏ nhất khi nó cùng hướng với từ trường. Nếu không có gì khác tác dụng, mọi mômen sẽ quay theo hướng từ trường. Nhưng các nguyên tử va chạm và dao động, và chuyển động nhiệt quay các mômen theo những hướng ngẫu nhiên. Kết quả là một mômen tổng nhỏ dọc theo từ trường, tăng theo $B$ và giảm theo nhiệt độ. Phản ứng này là **tính thuận từ**. Nó lớn hơn tính nghịch từ của cùng các nguyên tử đó, nên vật liệu là thuận từ.

Mômen tổng lớn đến đâu? Ở $\qty{1}{T}$, năng lượng $\mu_\mathrm{B} B$ của một mômen bằng một magneton Bohr là $\qty{9.27e-24}{J}$, và ở nhiệt độ phòng năng lượng nhiệt $k_\mathrm{B}T$ là $\qty{4.05e-21}{J}$, lớn hơn 440 lần. Vậy các mômen hướng gần như ngẫu nhiên, chỉ hơi lệch về phía từ trường.

::: derivation der:mmt-curie (Định luật Curie)
Vật lí nhiệt cho xác suất để một hệ ở nhiệt độ $T$ ở một trạng thái có năng lượng $U$: nó tỉ lệ với [thừa số Boltzmann]{.idx} $\mathrm{e}^{-U/(k_\mathrm{B}T)}$. Lấy một mô hình đơn giản trong đó mỗi mômen hoặc cùng hướng với $\mathbf{B}$, với $U = -mB$, hoặc ngược hướng, với $U = +mB$. Xác suất của hai trạng thái theo tỉ lệ $\mathrm{e}^{x} : \mathrm{e}^{-x}$, với $x = mB/(k_\mathrm{B}T)$. Mômen trung bình dọc theo $\mathbf{B}$ là
$$ \langle m_z\rangle = m\,\frac{\mathrm{e}^{x} - \mathrm{e}^{-x}}{\mathrm{e}^{x} + \mathrm{e}^{-x}} = m\tanh x . $$
Với $x \ll 1$, như ở nhiệt độ phòng, $\tanh x$ gần bằng $x$, và $\langle m_z\rangle = m^2 B/(k_\mathrm{B}T)$. Các mômen có thể hướng theo mọi phương cho một phần ba giá trị này, vì chỉ một trong ba phương của không gian là dọc theo từ trường (một bài tập của chương này tính giá trị trung bình). Với $n$ mômen trên một đơn vị thể tích, $M = n\langle m_z\rangle$, và với $B \approx \mu_0 H$,
$$ \chi_m = \frac{\mu_0 n m^2}{3k_\mathrm{B}T} = \frac{C}{T} . $$ {#eq:mmt-curie}
[Hằng số Curie]{.idx key="hằng số Curie"} $C = \mu_0 n m^2/(3k_\mathrm{B})$ phụ thuộc vào vật liệu.
:::

::: law law:mmt-curie (Định luật Curie) {evidence=xp:mmt-curie lean="none: một định luật thực nghiệm; bằng chứng là các phép đo của Curie và các phép đo sau này trên các chất khí và muối thuận từ"}
Trong một từ trường yếu, và ở những nhiệt độ mà năng lượng nhiệt lớn hơn nhiều năng lượng từ của các mômen, độ cảm từ của một vật liệu thuận từ tỉ lệ nghịch với nhiệt độ tuyệt đối:
$$ \chi_m = \frac{C}{T} . $$
:::

::: experiment xp:mmt-curie (Các phép đo của Curie)
Trong luận án tiến sĩ của mình, Pierre Curie đo lực lên các mẫu nhỏ trong từ trường của một nam châm điện bằng một cân xoắn, ở các nhiệt độ từ nhiệt độ phòng đến trên 1000 °C [@curie1895]. Với khí ôxi, giữa nhiệt độ phòng và khoảng 450 °C, ông thấy rằng tích của độ cảm từ và nhiệt độ tuyệt đối không đổi trong phạm vi độ bất định của ông. Ông thấy rằng độ cảm từ của hầu hết các vật nghịch từ, như nước, không thay đổi theo nhiệt độ, và rằng sắt mất từ tính mạnh của nó trên một nhiệt độ xác định.
:::

::: example ex:mmt-oxygen (Độ cảm từ của ôxi)
Một phân tử ôxi có hai electron không ghép cặp. Lí thuyết lượng tử cho nó mômen hiệu dụng $m = 2\sqrt{2}\,\mu_\mathrm{B} = 2{,}83\,\mu_\mathrm{B}$ để dùng trong @eq:mmt-curie. Tìm $\chi_m$ của khí ôxi ở $\qty{1}{atm}$ và 20 °C.

*Ước lượng.* Số phân tử trên một đơn vị thể tích của một chất khí khoảng $2{,}5 \times 10^{25}$ trên mỗi mét khối; $\mu_0 n m^2/(3k_\mathrm{B}T)$ khoảng $10^{-6} \times 2{,}5 \times 10^{25} \times 7 \times 10^{-46}/(1{,}2 \times 10^{-20})$, khoảng $1{,}5 \times 10^{-6}$.

*Lời giải.* Số phân tử trên một đơn vị thể tích là
$$ n = \frac{p}{k_\mathrm{B}T} = \qty{2.50e25}{m^{-3}} , $$
với $p = \const{atm}$ và $T = \qty{293.15}{K}$. Mômen là $m = \qty{2.62e-23}{A.m^2}$. Khi đó
$$ \chi_m = \frac{\mu_0 n m^2}{3k_\mathrm{B}T} = 1.78 \times 10^{-6} . $$

*Kiểm tra.* Giá trị đo được là $1{,}9 \times 10^{-6}$ (@fig:mmt-chi-scale), lớn hơn 6 %. Dấu và bậc độ lớn đều đúng.
:::

@fig:mmt-curie cho thấy định luật với ôxi trong một bình kín, nơi $n$ giữ nguyên khi nhiệt độ thay đổi. Giảm nhiệt độ tuyệt đối đi một nửa thì $\chi_m$ tăng gấp đôi. Đồ thị của $1/\chi_m$ theo $T$ là một đường thẳng đi qua gốc tọa độ, dạng mà người ta dùng để kiểm tra các số liệu như thế. Ôxi lỏng có $\chi_m = 3{,}9 \times 10^{-3}$: nó lạnh hơn nhiều, và nó có số phân tử trên một đơn vị thể tích nhiều hơn khoảng 850 lần. Một nam châm mạnh có thể giữ một dòng [ôxi lỏng]{.idx} giữa hai cực của nó.

::: figure fig:mmt-curie {fig=e1-09-curie width=1}
Định luật Curie cho khí ôxi trong một bình kín, với $n = \qty{2.50e25}{m^{-3}}$ và $m = 2{,}83\,\mu_\mathrm{B}$. (a) $\chi_m$ theo $T$. (b) $1/\chi_m$ theo $T$: một đường thẳng, kéo dài thì đi qua gốc tọa độ. Đường cong và đường thẳng là định luật; dấu chấm là giá trị đo được duy nhất ở $\qty{293}{K}$ lấy từ [@griffiths2017].
:::

## Lực lên một vật liệu từ tính yếu

Nam châm hút một vật thuận từ và đẩy một vật nghịch từ. Bây giờ ta tính xem lực đó mạnh đến đâu.

::: derivation der:mmt-force-linear (Lực lên một vật nhỏ bằng vật liệu tuyến tính)
Một vật nhỏ có thể tích $V$ và độ cảm từ $\chi_m$, với $|\chi_m| \ll 1$, nằm trong một từ trường $B$ thay đổi theo $z$. Từ trường cho nó mômen $m = MV = \chi_m H V = \chi_m V B/\mu_0$. Mômen này do từ trường gây ra và tăng theo từ trường, nên năng lượng của nó bằng một nửa của $-mB$: tăng từ trường từ 0 đến $B$ tốn $-\int_0^B m\,\mathrm{d}B' = -\chi_m V B^2/(2\mu_0)$. Vậy
$$ U = -\frac{\chi_m V B^2}{2\mu_0} , \qquad F_z = -\frac{\mathrm{d}U}{\mathrm{d}z} = \frac{\chi_m V}{\mu_0}\,B\,\frac{\mathrm{d}B}{\mathrm{d}z} . $$ {#eq:mmt-force-linear}
Với $\chi_m > 0$ lực hướng về phía từ trường mạnh hơn; với $\chi_m < 0$, về phía từ trường yếu hơn.
:::

Lực phụ thuộc vào $B\,\mathrm{d}B/\mathrm{d}z$, không chỉ vào $B$: một từ trường đều không đẩy cũng không hút vật. Lực cũng không phụ thuộc vào chiều của $\mathbf{B}$, nên cực bắc và cực nam của một nam châm tác dụng như nhau. Điều này trả lời câu hỏi cuối cùng của phần dự đoán.

::: estimate est:mmt-grape (Lực đẩy lên một quả nho)
Một quả nho đường kính $\qty{22}{mm}$ nằm cách $\qty{3}{mm}$ phía trên một chồng bốn đĩa NdFeB, mỗi đĩa rộng $\qty{10}{mm}$ và dày $\qty{5}{mm}$ (@fig:mmt-grape-force). Trên trục, từ trường là $B_\mathrm{s} = \qty{0.30}{T}$ ở đáy quả nho và giảm còn $\qty{0.03}{T}$ ở giữa quả. Hãy coi quả nho là một tập hợp các cột mảnh dọc theo trục. Với một cột có diện tích mặt cắt $A$, @eq:mmt-force-linear cho lực $(\chi_m A/\mu_0)\,B\,\mathrm{d}B$ lên mỗi đoạn dài $\mathrm{d}z$, và tổng trên cả cột là $\chi_m A (B_\mathrm{top}^2 - B_\mathrm{s}^2)/(2\mu_0)$. Từ trường ở đỉnh gần bằng không. Từ trường chỉ mạnh trên một vùng rộng cỡ mặt của nam châm, nên lấy $A = \qty{1}{cm^2}$, và $\chi_m = -9{,}0 \times 10^{-6}$, giá trị của nước. Độ lớn của lực đẩy là
$$ F = \frac{|\chi_m| A B_\mathrm{s}^2}{2\mu_0} = \qty{3.2e-5}{N} . $$
:::

::: figure fig:mmt-grape-force {fig=e1-09-grape-force width=1}
(a) Một chồng bốn nam châm đĩa và một quả nho cách $\qty{3}{mm}$ phía trên nó, theo tỉ lệ. (b) Từ trường trên trục của chồng nam châm theo độ cao $z$ phía trên mặt trên của nó, từ công thức cho một hình trụ bị từ hóa đều với $\mu_0 M = \qty{1.28}{T}$. Dải tô đánh dấu các độ cao mà quả nho chiếm. Từ trường bằng $\qty{0.30}{T}$ ở đáy quả nho và giảm mười lần khi tới giữa quả.
:::

Trọng lượng của một quả nho $\qty{5}{g}$ là $\qty{0.049}{N}$, lớn hơn 1500 lần. Vì thế quả nho nằm trên mặt bàn không di chuyển. Nhưng cái cân làm bằng ống hút đặt trên một đầu ghim, như trên @fig:mmt-opening, quay gần như không có ma sát, và lực đẩy của nam châm làm quả nho quay chậm ra xa. Bài thực hành của chương này làm thí nghiệm đó.

::: example ex:mmt-frog (Từ trường làm một con ếch lơ lửng)
Năm 1997, [Berry]{.idx key="Berry, Michael"} và [Geim]{.idx key="Geim, Andre"} làm một con ếch sống lơ lửng trong lòng một nam châm có từ trường khoảng $\qty{16}{T}$ ở tâm [@berry1997]. Một con [ếch]{.idx sub="lơ lửng trong nam châm"} phần lớn là nước. Tìm giá trị của $B\,\mathrm{d}B/\mathrm{d}z$ mà tại đó nước lơ lửng.

*Ước lượng.* Với $B$ khoảng $\qty{10}{T}$ và giảm về không trên khoảng $\qty{0.1}{m}$, $B\,\mathrm{d}B/\mathrm{d}z$ khoảng $10 \times 10/0{,}1 = 10^3$ tính bằng $\mathrm{T^2/m}$.

*Lời giải.* Một phần nước có thể tích $V$ lơ lửng khi lực từ hướng lên của @eq:mmt-force-linear bằng trọng lượng $\rho V g$ của nó:
$$ \frac{|\chi_m| V}{\mu_0}\,B\left|\frac{\mathrm{d}B}{\mathrm{d}z}\right| = \rho V g . $$
Thể tích bị triệt tiêu, nên mọi phần của con ếch lơ lửng ở cùng một chỗ:
$$ B\left|\frac{\mathrm{d}B}{\mathrm{d}z}\right| = \frac{\mu_0\rho g}{|\chi_m|} = \qty{1.37e3}{T^2/m} , $$
với $\rho = \qty{1000}{kg/m^3}$ và $\chi_m = -9{,}0 \times 10^{-6}$.

*Kiểm tra.* Chồng nam châm của @est:mmt-grape cho $B\,|\mathrm{d}B/\mathrm{d}z| = \qty{24}{T^2/m}$ ở đáy quả nho, nhỏ hơn khoảng 60 lần. Một con ếch lơ lửng cần một nam châm của phòng thí nghiệm từ trường mạnh.
:::

@fig:mmt-frog cho thấy điều này với một cuộn dây mô hình có $\qty{16}{T}$ ở tâm. Từ trường đẩy nước lên mạnh nhất gần đầu trên của cuộn dây, nơi từ trường vẫn còn mạnh và giảm nhanh. Nước lơ lửng ở chỗ $-B\,\mathrm{d}B/\mathrm{d}z$ cắt mức $\qty{1.37e3}{T^2/m}$ trên phía giảm của nó, cách tâm $\qty{7}{cm}$ về phía trên trong mô hình này. Ở đó, nếu con ếch dịch lên, lực đẩy nhỏ đi và nó hạ xuống trở lại; nếu nó dịch xuống, lực đẩy lớn lên. Berry và Geim cũng chỉ ra vì sao con ếch ổn định theo phương ngang [@berry1997]. Với con ếch, điều này giống như rơi tự do, vì mọi phần của nó đều lơ lửng như nhau.

::: figure fig:mmt-frog {fig=e1-09-frog width=1}
Mô hình của một nam châm làm một con ếch lơ lửng: một ống dây mỏng bán kính $\qty{3}{cm}$ và dài $\qty{12}{cm}$ với $\qty{16}{T}$ ở tâm. Nam châm thật là một cuộn dây dày, nên các con số chỉ cho thấy cỡ độ lớn của hiệu ứng. (a) $B$ trên trục theo độ cao $z$ phía trên tâm. (b) $-B\,\mathrm{d}B/\mathrm{d}z$ theo $z$, với mức mà tại đó nước lơ lửng (nét đứt). Dấu chấm đánh dấu điểm cân bằng bền, tại $z = \qty{7.1}{cm}$, nơi $B = \qty{5.6}{T}$.
:::

::: check chk:mmt-dia-para
1. Đồng và nhôm đều là những kim loại không có từ tính trong đời sống hằng ngày. Kim loại nào bị một nam châm mạnh hút, và kim loại nào bị đẩy?
2. Vì sao phản ứng nghịch từ của mọi quỹ đạo đều ngược hướng với từ trường, dù electron chuyển động theo chiều nào?
3. Một muối thuận từ có $\chi_m = 3{,}0 \times 10^{-4}$ ở $\qty{300}{K}$. Nó bằng bao nhiêu ở $\qty{100}{K}$, nếu nó tuân theo định luật Curie?
4. Một vật nghịch từ di chuyển về phía cực bắc hay cực nam của một nam châm? Vì sao?
:::

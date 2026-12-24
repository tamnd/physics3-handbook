---
title: Phương trình truyền nhiệt
source: content/T1-thermal-physics/05-heat-transfer/05-htr-heat-equation.md
source_hash: "15eda677"
translator: agent
reviewed_by: ""
---

Kéo một gàu nước từ cái giếng sâu sáu mét. Vào tháng bảy, nước mát rượi trên cánh tay. Vào tháng một, khi gió lạnh thổi qua sân, nước cũng từ giếng ấy lại thấy ấm. Từ khi có giếng, người ta đã lấy làm lạ về điều này. Thả nhiệt kế xuống theo sợi dây, ta thấy đó chỉ là ảo giác một nửa. Đáy giếng vào tháng một đúng là ấm hơn vào tháng bảy một chút. Đất ở dưới ấy chậm mất nửa năm.

Cho tới giờ, mỗi tấm trong chương này đều có dòng nhiệt ổn định đi qua. Bây giờ ta hỏi điều gì xảy ra trên đường tới trạng thái dừng, khi nhiệt độ ở mỗi chỗ còn thay đổi.

## Nhiệt ở lại nơi nào

Cắt một lát mỏng trong bức tường, dày $\Delta x$, vuông góc với dòng nhiệt. Nhiệt đi vào qua mặt này và ra khỏi mặt kia. Nếu ra bằng vào, lát giữ nguyên nhiệt độ. Nếu ra ít hơn vào, phần chênh ở lại và làm lát ấm lên (@fig:htr-slice).

::: figure fig:htr-slice {fig=t1-05-slice width=0.95}
Nhiệt độ trong tường ở một thời điểm, và hai lát mỏng ở hai chỗ. Độ dốc của đường cong quyết định mật độ dòng nhiệt. (a) Đường cong cong lên. Phía ấm dốc hơn, nên nhiệt vào nhiều hơn ra, và lát ấm lên. (b) Đường cong cong xuống, và lát nguội đi.
:::

Định luật Fourier cho mật độ dòng nhiệt ở mỗi mặt theo độ dốc của nhiệt độ tại đó. Vậy lát ấm lên hay nguội đi khi độ dốc ở hai mặt khác nhau, tức là khi đường biểu diễn nhiệt độ bị cong.

::: derivation der:htr-heat-equation (Phương trình truyền nhiệt)
Lát có diện tích $A$, khối lượng riêng $\rho$ và nhiệt dung riêng $c$, nên nhiệt dung của nó là $\rho c A\,\Delta x$. Trong thời gian $\Delta t$, nó nhận nhiệt $q(x)A\,\Delta t$ và cho đi $q(x + \Delta x)A\,\Delta t$. Không có công nào được thực hiện, nên hiệu của hai phần làm lát ấm thêm $\Delta T$:
$$ \rho c A\,\Delta x\,\Delta T = -\bigl(q(x + \Delta x) - q(x)\bigr)A\,\Delta t . $$
Chia cho $A\,\Delta x\,\Delta t$, rồi cho bề dày của lát và khoảng thời gian tiến về không:
$$ \rho c\,\frac{\partial T}{\partial t} = -\frac{\partial q}{\partial x} . $$
Với một lớp mỏng, định luật Fourier (@eq:htr-fourier) là $q = -k\,\partial T/\partial x$. Dấu trừ nói rằng nhiệt chạy xuống dốc. Thay vào, với $k$ như nhau ở mọi chỗ:
$$ \frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2} , \qquad D = \frac{k}{\rho c} . $$ {#eq:htr-heat-equation}
:::

Đây là **phương trình truyền nhiệt** một chiều. Vế trái cho biết một chỗ ấm lên nhanh đến đâu, vế phải cho biết đường nhiệt độ ở đó cong mạnh đến đâu. Chỗ nằm trên một đoạn thẳng thì giữ nguyên nhiệt độ, dù đoạn ấy dốc thế nào. Ở trạng thái dừng, đường nhiệt độ thẳng ở mọi nơi, và ta trở lại với @fig:htr-slab.

Vật liệu chỉ còn góp vào phương trình một con số, *hệ số khuếch tán nhiệt* $D$, tính bằng \unit{m^2/s}. B1 tìm ra cùng phương trình này cho nhiệt trong thức ăn, rồi dùng nó cho miếng bít tết và quả trứng (@sec:cok-diffusion, @sec:cok-egg). Phương trình đúng cho vật rắn đứng yên, bên trong không có nguồn sinh nhiệt, với $k$, $\rho$ và $c$ không đổi.

## Nhiệt đi mất bao lâu

Kéo một bức tường dày ra khỏi trạng thái dừng thì nó cần bao lâu để ổn định lại? Một nghiệm của phương trình cho ta biết. Lấy một tấm dày $d$ có hai mặt giữ ở $T_0$, và để phần giữa ấm hơn, theo hình một nhịp vòm.

::: derivation der:htr-arch (Nhịp vòm hạ dần)
Hãy thử
$$ T = T_0 + a\,\sin\!\left(\frac{\pi x}{d}\right) e^{-t/\tau_d} . $$ {#eq:htr-arch}
Ở hai mặt, $x = 0$ và $x = d$, hàm sin bằng không, đúng như phải thế. Đạo hàm theo thời gian cho thừa số $-1/\tau_d$. Đạo hàm hai lần theo $x$ cho thừa số $-\pi^2/d^2$ và trả lại hàm sin. Vậy hai vế của @eq:htr-heat-equation là cùng một hàm, và chúng bằng nhau nếu
$$ \tau_d = \frac{d^2}{\pi^2 D} . $$ {#eq:htr-slab-time}
:::

Nhịp vòm giữ nguyên hình dạng và hạ dần, sau mỗi khoảng $\tau_d$ chỉ còn $1/e$ chiều cao. Hoa văn mịn hơn thì tắt sớm hơn: ba nhịp vòm nằm cạnh nhau trên cùng bề dày tắt nhanh gấp chín lần. Vì vậy một hoa văn nóng lạnh bất kì sớm mất đi các chi tiết nhỏ, và nhịp vòm đơn sống lâu nhất. F4 và Toán 3.0 (math3:N9) dựng mọi nghiệm từ những nhịp vòm như thế.

Ở đây, bình phương quan trọng hơn mọi thứ khác. Bề dày gấp đôi thì thời gian gấp bốn. Quy luật ấy đã xuất hiện ở @sec:htr-contact, khi hơi ấm của ngón tay vào sâu $\sqrt{Dt}$ trong thời gian $t$. Lật ngược lại, nhiệt cần thời gian vào khoảng $t = d^2/D$ để đi qua bề dày $d$ (@fig:htr-times). Với \qty{10}{cm} đồng, đó là một phút rưỡi. Với thép là 42 phút, với gạch là 6 giờ và với gỗ sồi là gần một ngày.

::: figure fig:htr-times {fig=t1-05-times width=0.9}
Thời gian $d^2/D$ mà nhiệt cần để đi qua bề dày $d$, trên các trục lôgarit. Mọi đường đều có cùng độ dốc: bề dày gấp mười thì thời gian gấp một trăm.
:::

Bông thủy tinh cho ít nhiệt đi qua, gạch cho nhiều. Thế mà gạch lại chậm, vì chính nó phải ấm lên, và mỗi mét khối gạch cần \qty{1.6}{MJ} cho mỗi kelvin. Cách nhiệt tốt và phản ứng chậm là hai chuyện khác nhau. @fig:htr-slab-times cho thấy một bức tường gạch sau khi một mặt của nó bị làm nóng. Lúc đầu chỉ có lớp ngoài của tường tham gia. Sau một ngày, đường nhiệt độ gần như là đường thẳng của trạng thái dừng.

::: figure fig:htr-slab-times {fig=t1-05-slab-times width=0.8 interactive=htr-slab}
Nhiệt độ trong một bức tường gạch dày \qty{22}{cm}, trước đó ở \qty{20}{°C}. Lúc $t = 0$, mặt trái được đưa lên \qty{40}{°C} và giữ ở đó, còn mặt phải giữ ở \qty{20}{°C}. Các đường cong ứng với bốn thời điểm. Trong hình động, bạn chọn vật liệu, bề dày và thời gian.
:::

## Sóng nhiệt trong lòng đất

Ban ngày Mặt Trời sưởi ấm mặt đất, ban đêm mặt đất nguội đi. Qua một năm cũng thế, chỉ chậm hơn 365 lần. Vậy nhiệt độ mặt đất lên xuống như một hàm sin, và sự thay đổi ấy ngấm dần xuống dưới.

::: derivation der:htr-ground (Lòng đất qua mùa hè và mùa đông)
Cho mặt đất $x = 0$ có nhiệt độ $T_0 + a\cos\omega t$, với $\omega = 2\pi/P$ ứng với chu kì $P$. Cho đất ở độ sâu $x$, ta thử một sóng càng xuống sâu càng yếu và càng trễ:
$$ T = T_0 + a\,e^{-x/\ell}\cos\!\left(\omega t - \frac{x}{\ell}\right) . $$ {#eq:htr-ground}
Đạo hàm theo thời gian của nó là $-\omega a\,e^{-x/\ell}\sin(\omega t - x/\ell)$. Đạo hàm thứ nhất theo $x$ là $(a/\ell)\,e^{-x/\ell}\bigl(\sin(\omega t - x/\ell) - \cos(\omega t - x/\ell)\bigr)$. Ở đạo hàm thứ hai, các số hạng chứa cos triệt tiêu, và còn lại $-(2a/\ell^2)\,e^{-x/\ell}\sin(\omega t - x/\ell)$. Vậy phương trình truyền nhiệt được thỏa mãn nếu $\omega = 2D/\ell^2$, tức là
$$ \ell = \sqrt{\frac{2D}{\omega}} . $$ {#eq:htr-ell}
:::

::: lean der:htr-ground
Lean kiểm tra rằng @eq:htr-ground là nghiệm của phương trình truyền nhiệt tại mọi độ sâu và mọi thời điểm, với $\ell \ne 0$ bất kì thoả $\omega\ell^2 = 2D$. Nó cũng kiểm tra nhịp vòm của @der:htr-arch với $\tau_d = d^2/(\pi^2 D)$. Từ cân bằng năng lượng và định luật Fourier, nó suy ra chính @eq:htr-heat-equation. Hai định luật đó là giả thiết ở đây.
:::

Một độ dài $\ell$ làm hai việc. Ở độ sâu $\ell$, biên độ đã giảm còn $1/e$ so với mặt đất, tức \qty{37}{\%}. Và dao động đến trễ $\ell/\ell = 1$ radian, khoảng một phần sáu chu kì. Đất khô có $k = \qty{1.0}{W/(m.K)}$, $\rho = \qty{1500}{kg/m^3}$ và $c = \qty{1840}{J/(kg.K)}$ [@lienhard2024, Appendix A], nên $D = \qty{3.6e-7}{m^2/s}$. Khi đó $\ell$ bằng \qty{10}{cm} với chu kì một ngày và \qty{1.9}{m} với chu kì một năm.

::: example ex:htr-cellar (Căn hầm vào mùa hè)
Trong năm, nhiệt độ mặt đất có trung bình \qty{10}{°C} và dao động với biên độ \qty{10}{K}, ấm nhất vào ngày 20 tháng 7. Một căn hầm nằm sâu \qty{3.0}{m} trong đất khô. Nhiệt độ của nó dao động với biên độ bao nhiêu, và khi nào nó ấm nhất?

*Giải.* Với $\ell = \qty{1.91}{m}$, độ sâu ứng với $x/\ell = 3{,}0/1{,}91 = 1{,}57$. Biên độ là $\qty{10}{K} \times e^{-1{,}57} = \qty{2.1}{K}$, nên căn hầm luôn ở giữa khoảng \qty{8}{°C} và \qty{12}{°C}. Độ trễ là 1,57 radian trong $2\pi$ của một năm, tức là
$$ \frac{1.57}{2\pi} \times \qty{365}{d} = \qty{91}{d} . $$
Căn hầm ấm nhất sau mặt đất một phần tư năm, vào khoảng ngày 19 tháng 10.

*Kiểm tra.* Xuống sâu thêm một $\ell$, biên độ phải giảm còn \qty{37}{\%} một lần nữa. Ở \qty{4.9}{m}, biên độ là $10 \times e^{-2{,}57} = \qty{0.77}{K}$, và $0{,}77/2{,}1 = 0{,}37$. Mô hình bỏ qua nước ngấm xuống và không khí ra vào căn hầm.
:::

Ngày 20 tháng 7, khi ngoài phố nóng nhất, căn hầm ở đúng nhiệt độ trung bình \qty{10}{°C} và vẫn đang ấm lên (@fig:htr-ground). Không ai làm mát nó. Nó giữ những gì còn lại của mùa đông trước và phần đầu của mùa hè này. Cái giếng ở đầu mục sâu gấp đôi. Ở đó độ trễ là \qty{183}{d}, nửa năm. Đáy giếng ấm nhất vào tháng một, dù chỉ hơn trung bình \qty{0.4}{K}.

::: figure fig:htr-ground {fig=t1-05-ground width=1}
Lòng đất của @ex:htr-cellar. (a) Nhiệt độ theo độ sâu trong bốn tháng. Mọi đường cong nằm trong đường bao đứt nét. (b) Nhiệt độ trong năm ở mặt đất, ở \qty{1}{m} và ở \qty{3}{m}. Càng xuống sâu, dao động càng nhỏ và càng trễ.
:::

::: example ex:htr-west-wall (Bức tường hứng nắng chiều)
Tường phía tây của một ngôi nhà ở Hà Nội xây bằng gạch, dày \qty{22}{cm}. Vào một ngày nóng, mặt ngoài dao động giữa \qty{25}{°C} và \qty{45}{°C}, nóng nhất lúc 16 giờ. Mặt trong nóng nhất khi nào, và biên độ còn lại bao nhiêu? Hãy coi bức tường là một phần của khối gạch dày.

*Giải.* Gạch có $D = 0{,}72/(1920 \times 835)\ \unit{m^2/s} = \qty{4.5e-7}{m^2/s}$. Với $P = \qty{86400}{s}$ thì $\omega = \qty{7.27e-5}{s^{-1}}$, và @eq:htr-ell cho $\ell = \qty{11.1}{cm}$. Vậy $x/\ell = 1{,}98$. Biên độ \qty{10}{K} giảm còn $10 \times e^{-1{,}98} = \qty{1.4}{K}$. Độ trễ là
$$ \frac{x/\ell}{\omega} = \frac{1.98}{\qty{7.27e-5}{s^{-1}}} = \qty{27200}{s} , $$
khoảng 7,6 giờ. Mặt trong nóng nhất lúc mười một rưỡi đêm, khi người ta muốn ngủ.

*Kiểm tra.* Độ trễ $\omega t = 1{,}98$ rad là 0,32 ngày, và $0{,}32 \times 24 = 7{,}6$ giờ. Bức tường thật kết thúc ở căn phòng, nên các con số của nó hơi khác. Nhưng giờ nóng muộn ấy thì ai sống sau một bức tường như thế cũng biết rõ.
:::

::: check chk:htr-heat-equation
1. Ở một thời điểm, nhiệt độ dọc theo một thanh là đường thẳng từ \qty{80}{°C} xuống \qty{20}{°C}. Điểm giữa thanh ấm lên hay nguội đi nhanh đến đâu?
2. Lớp đất sét dày \qty{1}{cm} ấm đều sau 10 phút trong lò nung. Lớp dày \qty{3}{cm} cần bao lâu?
3. Dùng $\ell$ của chu kì một ngày để tìm độ sâu trong đất khô mà ở đó biên độ hằng ngày chỉ còn \qty{5}{\%}. Vì sao thú sa mạc đào hang?
4. Hai bức tường có cùng nhiệt trở, một bằng đá dày và một bằng xốp mỏng. Bức nào giữ căn phòng mát hơn qua một buổi chiều nóng, và vì sao?
5. Trong @eq:htr-ground, cho $t = 0$. Ở độ sâu nào đất có đúng nhiệt độ trung bình trong khi mặt đất nóng nhất?
:::

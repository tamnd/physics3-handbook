---
title: Lan ra và truyền đi
source: content/F4-mathematical-methods-for-physics-ii/11-green/05-grn-heat-wave.md
source_hash: "d95832a3"
translator: agent
reviewed_by: ""
---

Cho tới giờ, tải hoặc nằm yên ở một chỗ, như trên sợi dây, hoặc tác dụng vào một khối lượng tại một thời điểm, như ở chiếc xe. Bây giờ ta xét một tải có cả hai tính chất ấy: một cú chạm tại một điểm, vào một thời điểm. Mũi mỏ hàn chấm vào một thanh đồng, hay một quả bóng bay nổ trong phòng, là những tải như vậy. Đáp ứng với mỗi tải là một hàm Green của không gian và thời gian cùng lúc. Với nhiệt, đó là nhân của Chương 6, bật lên đúng lúc chạm. Với sóng, đó là một hàm mới, có một nét mà nhân nhiệt không có: một mép chạy đi với tốc độ $c$.

## Một cú chạm nhiệt

Một thanh có tiết diện $A$, khối lượng riêng $\rho$, nhiệt dung riêng $c_p$ và hệ số dẫn nhiệt $k$. Một nguồn đưa vào nhiệt lượng $q(x, t)$, tính bằng oát trên một mét thanh. Phương trình nhiệt @eq:pde-heat có nguồn này viết là
$$ \rho c_pA\,\frac{\partial T}{\partial t} - kA\,\frac{\partial^2 T}{\partial x^2} = q(x, t) . $$
Hàm Green của nó là độ tăng nhiệt độ khi một jun được đưa vào tại điểm $x'$ ở thời điểm $t'$. Trước $t'$ không có gì xảy ra. Sau $t'$, jun nhiệt ấy lan ra như nguồn điểm của @eq:pde-kernel, với $D = k/(\rho c_p)$, và cứ mỗi mét thanh cần $\rho c_pA$ jun để nóng thêm một kenvin:
$$ G(x, t; x', t') = \frac{\Theta(t - t')}{\rho c_pA\,\sqrt{4\pi D(t - t')}}\,\exp\!\left(-\frac{(x - x')^2}{4D(t - t')}\right) . $$ {#eq:grn-heat}
Nhiệt độ dưới một nguồn bất kì là tổng của những đáp ứng như thế, mỗi chỗ và mỗi thời điểm một đáp ứng:
$$ T(x, t) = \int_{-\infty}^{t}\!\int_{-\infty}^{\infty} G(x, t; x', t')\,q(x', t')\,\mathrm{d}x'\,\mathrm{d}t' . $$ {#eq:grn-heat-response}
Thời gian ở đây làm việc như ở chiếc xe: $G$ bằng không trước cú chạm, nên tích phân theo $t'$ dừng ở thời điểm $t$. Vị trí thì làm việc như trên một sợi dây dài vô tận, không có đầu nào phải giữ. Cũng như dao động tử, thanh ở mọi thời điểm đều như nhau, và vì không có đầu nên ở mọi chỗ cũng như nhau, do đó $G$ chỉ phụ thuộc vào $x - x'$ và $t - t'$.

::: example ex:grn-iron (Mỏ hàn chạm vào thanh đồng)
Một mỏ hàn chạm thoáng qua vào giữa một thanh đồng đường kính \qty{4.0}{mm} và đưa vào $Q = \qty{10}{J}$. Hai cảm biến mảnh gắn trên thanh, cách chỗ chạm \qty{3}{cm} và \qty{6}{cm}. Mỗi cảm biến nóng nhất vào lúc nào, và nóng thêm bao nhiêu? Đồng có $k = \qty{401}{W/(m.K)}$, $\rho = \qty{8960}{kg/m^3}$ và $c_p = \qty{385}{J/(kg.K)}$ [@haynes2016].

*Ước lượng.* Hệ số khuếch tán là $D = k/(\rho c_p) = \qty{1.16e-4}{m^2/s}$. Theo @eq:pde-scaling, nhiệt đi được quãng $x$ trong khoảng thời gian cỡ $x^2/D$: \qty{8}{s} cho \qty{3}{cm}. Tới lúc ấy \qty{10}{J} đã trải ra vài xentimét về mỗi phía. Mỗi mét thanh cần $\rho c_pA = \qty{43.3}{J/(K.m)}$ cho một kenvin, nên \qty{10}{J} dồn vào \qty{6}{cm} thanh sẽ làm nó nóng thêm \qty{3.8}{K}. Hãy chờ đợi độ tăng cỡ một hai kenvin sau vài giây.

*Lời giải.* Cú chạm là $q = Q\,\delta(x)\,\delta(t)$, nên @eq:grn-heat-response cho $T = Q\,G(x, t; 0, 0)$. Tại một cảm biến cố định ở $x$, độ tăng có một thừa số $t^{-1/2}$ giảm dần và một thừa số $e^{-x^2/(4Dt)}$ tăng dần. Cho đạo hàm của lôgarit bằng không, $-1/(2t) + x^2/(4Dt^2) = 0$. Cảm biến nóng nhất ở thời điểm $t_\mathrm{p}$, với
$$ t_\mathrm{p} = \frac{x^2}{2D} , \qquad T_\mathrm{p} = \frac{Q}{\rho c_pA\;x\,\sqrt{2\pi e}} . $$ {#eq:grn-heat-peak}
Ở \qty{3}{cm}, $t_\mathrm{p} = \qty{3.87}{s}$ và $T_\mathrm{p} = \qty{1.86}{K}$. Ở \qty{6}{cm}, $t_\mathrm{p} = \qty{15.5}{s}$ và $T_\mathrm{p} = \qty{0.93}{K}$. Xa gấp đôi thì phải chờ lâu gấp bốn, và chỉ nóng thêm được một nửa.

*Kiểm tra.* Nhiệt không thoát khỏi thanh: diện tích dưới đường $\rho c_pA\,T$ dọc thanh luôn bằng $Q$, vì nhân có diện tích bằng $1$. Đơn vị của $T_\mathrm{p}$ là \unit{J} chia cho $\unit{J/(K.m)}\times\unit{m}$, tức là kenvin. Thanh còn mất nhiệt qua bề mặt, điều mà mô hình bỏ qua. Với $h = \qty{10}{W/(m^2.K)}$ cho không khí lặng, phần mất đi là $h\pi d/(\rho c_pA) = \qty{0.0029}{s^{-1}}$ của độ tăng, cỡ \qty{3}{\%} trong mười giây. Điều đó làm đỉnh thứ hai thấp đi vài phần trăm và không làm dời đỉnh thứ nhất.
:::

::: figure fig:grn-iron {fig=f4-11-iron width=1}
Thanh đồng của @ex:grn-iron sau một cú chạm \qty{10}{J} tại $x = 0$ và $t = 0$. (a) Độ tăng nhiệt độ dọc thanh sau \qty{1}{s}, \qty{4}{s} (màu nhấn) và \qty{16}{s}. Đỉnh giảm từ \qty{6.04}{K} xuống \qty{3.02}{K} rồi \qty{1.51}{K}: cứ thời gian tăng bốn lần thì đỉnh giảm một nửa. (b) Độ tăng ở các cảm biến đặt tại \qty{3}{cm} (màu nhấn) và \qty{6}{cm} theo thời gian. Chúng nóng nhất ở \qty{3.87}{s} và \qty{15.5}{s}, nóng thêm \qty{1.86}{K} và \qty{0.93}{K} (các chấm).
:::

Cảm biến ở \qty{6}{cm} cảm thấy cú chạm lần đầu vào lúc nào? Mô hình trả lời: ngay lập tức. Sau \qty{1}{s} nó đã tăng \qty{0.0026}{K}, một phần ba của một phần trăm giá trị đỉnh, và nó đạt nửa giá trị đỉnh ở \qty{4.2}{s}. Vậy không có thời điểm nào gọi là lúc nhiệt tới, chỉ có một độ tăng lúc đầu nhỏ đến mức không đọc được, rồi lớn dần (@sec:pde-spreading). Thời điểm đỉnh $x^2/(2D)$ không phải là thời gian để một mặt đầu chạy tới đó. Nhiệt không có mặt đầu.

## Búng sợi dây

Bây giờ hãy búng ngang thật nhanh sợi dây của @fig:grn-opening tại một điểm. Chuyển động của nó tuân theo phương trình sóng @eq:pde-wave với lực $f(x, t)$ trên mỗi mét:
$$ \mu\,\frac{\partial^2 u}{\partial t^2} - F_\mathrm{T}\,\frac{\partial^2 u}{\partial x^2} = f(x, t) , \qquad c = \sqrt{F_\mathrm{T}/\mu} . $$
Hàm Green là chuyển động sau một xung lực \qty{1}{N s} tại $x'$ ở thời điểm $t'$, trên một sợi dây đủ dài để các đầu dây chưa có ảnh hưởng gì. Xung lực để sợi dây vẫn thẳng và cho điểm $x'$ vận tốc $\delta(x - x')/\mu$. Nghiệm d'Alembert @eq:pde-dalembert với vận tốc ban đầu này bằng $1/(2\mu c)$ ở mọi chỗ có $\lvert x - x'\rvert < c(t - t')$, và bằng không ở chỗ khác:
$$ G(x, t; x', t') = \frac{1}{2\mu c}\,\Theta\bigl(c(t - t') - \lvert x - x'\rvert\bigr) . $$ {#eq:grn-wave-1d}
Điểm bị búng bật sang một bên, và sợi dây đi theo nó thành một bậc phẳng có hai mép chạy ra xa với tốc độ $c$. Bên ngoài hai mép, chưa có gì động đậy. Miền mà $G$ khác không, $\lvert x - x'\rvert < c(t - t')$, là một hình nêm trong mặt phẳng $x$, $t$ có đỉnh ở cú búng. Đó là nón ánh sáng của cú búng, mang tên ánh sáng, tín hiệu nhanh nhất trong mọi tín hiệu.

Sợi dây ở đầu chương dài \qty{1.20}{m} và nặng \qty{7.2}{g}, nên $\mu = \qty{6.0}{g/m}$. Với lực căng \qty{6.0}{N}, sóng trên dây chạy với tốc độ $c = \sqrt{\qty{6.0}{N}/(\qty{0.0060}{kg/m})} = \qty{31.6}{m/s}$. Một cú búng với xung lực $J = \qty{2.0}{mN s}$ tại \qty{30}{cm} nâng lên một bậc cao $J/(2\mu c) = \qty{5.27}{mm}$. Mép trái của bậc tới cột trái sau $\qty{0.30}{m}/c = \qty{9.5}{ms}$, còn mép phải tới cột phải sau \qty{28.5}{ms} (@fig:grn-flick). Cho tới \qty{9.5}{ms}, hai cái cột chưa đóng vai trò gì, và @eq:grn-wave-1d là toàn bộ lời giải. Sau đó mỗi cột hắt mép bậc trở lại. Một ảnh của cú búng nằm sau cột, với dấu ngược lại, cho sóng phản xạ, như điện tích ảnh đã làm với tấm kim loại (@exr:grn-flick).

::: figure fig:grn-flick {fig=f4-11-flick width=1}
Một cú búng \qty{2.0}{mN s} tại \qty{30}{cm} trên sợi dây của @fig:grn-opening, với $c = \qty{31.6}{m/s}$. (a) Sợi dây lúc \qty{3}{ms}, \qty{6}{ms} và \qty{9}{ms} (màu nhấn): một bậc phẳng cao \qty{5.27}{mm}, hai mép chạy xa nhau với tốc độ $c$. (b) Mặt phẳng $x$, $t$. Sợi dây chỉ chuyển động bên trong hình nêm $\lvert x - x'\rvert < ct$ (tô nhạt), tức nón ánh sáng của cú búng. Hai mép của nó tới cột trái lúc \qty{9.5}{ms} và tới cột phải lúc \qty{28.5}{ms}.
:::

## Tiếng nổ trong phòng

Trong không gian, một nguồn đột ngột phát ra âm thanh. Áp suất tuân theo phương trình sóng ba chiều, với $c = \qty{343}{m/s}$ trong không khí ở \qty{20}{°C}. Hãy viết nó với một nguồn theo cách đã viết phương trình Poisson, với dấu trừ trước $\nabla^2$. Hàm Green của nó, tức đáp ứng với một nguồn đặt tại $\mathbf{r}'$ ở thời điểm $t'$, là
$$ \frac{1}{c^2}\frac{\partial^2 G}{\partial t^2} - \nabla^2 G = \delta^3(\mathbf{r} - \mathbf{r}')\,\delta(t - t') , \qquad G = \frac{\delta\bigl(t - t' - R/c\bigr)}{4\pi R} , \quad R = \lvert\mathbf{r} - \mathbf{r}'\rvert . $$ {#eq:grn-retarded}
Đây là hàm Green trễ của phương trình sóng. Nó nói ba điều. Âm thanh tại $\mathbf{r}$ được nghe vào đúng một thời điểm $t' + R/c$, trễ đúng bằng thời gian âm cần để đi hết quãng $R$. Đó là một tiếng tách gọn, gọn như nguồn, và sau tiếng tách không khí lại yên. Và độ lớn của nó giảm như $1/R$. Một nguồn kéo dài cộng dồn các tiếng tách từ mọi thời điểm: lấy tích phân $G$ theo $t'$, hàm delta để lại $1/(4\pi R)$, chính là hàm Green @eq:grn-poisson-green của phương trình Poisson. Một nguồn không đổi đã có đủ thời gian lấp đầy khắp không gian, và độ trễ không còn lộ ra nữa.

Tiếng tách với sự im lặng theo sau là món quà của không gian ba chiều. Trên sợi dây, bậc vẫn còn đó sau khi mép đã qua. Trong không gian, một tiếng tách vẫn là một tiếng tách, nên tiếng này không nhòe sang tiếng sau, và hai người nghe ở hai khoảng cách khác nhau nghe cùng một âm vào hai thời điểm khác nhau [@pierce2019].

::: example ex:grn-pop (Hai điện thoại nghe một quả bóng bay)
Một quả bóng bay nổ trong một hội trường. Một điện thoại nằm cách nó \qty{2.0}{m}, một chiếc khác cách nó \qty{5.0}{m}. Cả hai cùng ghi âm. Tiếng nổ tới mỗi điện thoại lúc nào, hai lần tới cách nhau bao lâu, và tiếng ở điện thoại xa nhỏ hơn bao nhiêu?

*Ước lượng.* Âm thanh đi được khoảng \qty{1}{m} trong \qty{3}{ms}. Vậy điện thoại gần nghe tiếng nổ sau khoảng \qty{6}{ms}, điện thoại xa sau khoảng \qty{15}{ms}, và khoảng cách giữa hai lần là chừng \qty{9}{ms}. Điện thoại xa ở xa gấp hai lần rưỡi, nên tiếng nổ ở đó yếu đi chừng ấy lần.

*Lời giải.* So với các khoảng thời gian ở đây, tiếng nổ là một nguồn rất ngắn, đặt tại $\mathbf{r}' = 0$ ở $t' = 0$, nên áp suất bằng cường độ của nó nhân với $G$ của @eq:grn-retarded. Hàm delta bật lên lúc $t = R/c$:
$$ t_1 = \frac{\qty{2.0}{m}}{\qty{343}{m/s}} = \qty{5.83}{ms} , \qquad t_2 = \frac{\qty{5.0}{m}}{\qty{343}{m/s}} = \qty{14.58}{ms} . $$
Hai lần tới cách nhau \qty{8.75}{ms}. Xung ở xa có cùng hình dạng và cao bằng $2{,}0/5{,}0 = 0{,}40$ lần, nên yếu hơn $20\log_{10}2{,}5 = \qty{7.96}{dB}$, tức khoảng \qty{8}{dB}.

*Kiểm tra.* Khoảng cách giữa hai lần không cần biết lúc bóng nổ, điều mà không điện thoại nào biết: $\qty{3.0}{m}/\qty{343}{m/s} = \qty{8.75}{ms}$. Điện thoại ghi \num{48000} mẫu mỗi giây, nên khoảng cách ấy đọc được tới cỡ \qty{0.02}{ms}, và nếu biết các khoảng cách tới từng xentimét thì $c$ đo được tới một phần nhỏ của một phần trăm. Tường và sàn gửi lại tiếng vọng, tới muộn hơn theo những đường dài hơn. Mỗi tiếng vọng là tiếng tách của một ảnh của quả bóng nằm sau tường (@exr:grn-pop-wall).
:::

::: figure fig:grn-pop {fig=f4-11-pop width=1 interactive=grn-retard}
Tiếng nổ của @ex:grn-pop. (a) Mặt phẳng của khoảng cách $r$ và thời gian $t$. Âm thanh của tiếng nổ nằm trên đường $r = ct$, mép của nón ánh sáng. Nó gặp hai điện thoại ở \qty{2.0}{m} và \qty{5.0}{m} lúc \qty{5.83}{ms} và \qty{14.58}{ms} (các chấm). (b) Áp suất ở hai điện thoại theo thời gian, lấy áp suất ở chiếc gần làm đơn vị. Cùng một xung ngắn tới điện thoại xa muộn hơn \qty{8.75}{ms}, chỉ cao bằng $0{,}40$ lần. Trong hình động, thanh trượt đặt thời gian từ \qty{1}{ms} tới \qty{20}{ms}, và âm thanh là một lớp vỏ mỏng ở $r = ct$, độ cao giảm như $1/r$.
:::

## Bên trong và bên ngoài nón

Đặt ba hàm Green của mục này cạnh nhau. Hàm nào cũng bằng không trước nguồn của nó, như hàm $G$ nhân quả của dao động tử. Nhân nhiệt sau cú chạm không bằng không ở đâu cả, nên ngay lập tức chỗ nào cũng có một chút nhiệt. Hai hàm Green của sóng bằng không bên ngoài nón ánh sáng, $\lvert\mathbf{r} - \mathbf{r}'\rvert > c(t - t')$: không phần nào của lời giải vượt lên trước tốc độ $c$. Trên sợi dây, lời giải lấp đầy bên trong nón. Trong không gian, nó chỉ nằm trên mép nón. Chính cái nón khiến sóng mang được một tín hiệu tới vào một thời điểm xác định, còn nhiệt thì không.

::: check chk:grn-heat-wave
1. Trong @ex:grn-iron, một cảm biến thứ ba đặt ở \qty{12}{cm}. Nó nóng nhất vào lúc nào, và nóng thêm bao nhiêu?
2. Vì sao bậc trên sợi dây của @eq:grn-wave-1d phẳng, còn âm thanh của tiếng nổ trong @eq:grn-retarded lại là một xung ngắn?
3. Sét đánh, và tiếng sấm tới \qty{3.0}{s} sau tia chớp. Chỗ sét đánh cách bao xa?
:::

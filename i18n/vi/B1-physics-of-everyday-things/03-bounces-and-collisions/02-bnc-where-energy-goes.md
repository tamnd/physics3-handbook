---
title: Năng lượng đi đâu
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/02-bnc-where-energy-goes.md
source_hash: "2b97bc80"
translator: agent
reviewed_by: ""
---

Một quả bóng quần vợt được thả trong phép thử của luật mất hơn 40 phần trăm năng lượng của nó ở một lần nảy (@sec:bnc-measuring-e). Để biết năng lượng này đi đâu, chúng ta phải nhìn vào bên trong lần nảy. Trong vài mili giây quả bóng bị nén vào sàn. Trong thời gian này sàn đẩy lên nó bằng một lực tăng từ không, đạt một đỉnh bằng hàng trăm lần trọng lượng của quả bóng, rồi giảm về không.

## Quả bóng như một lò xo và một bộ giảm chấn

Mô hình đơn giản nhất của một quả bóng bị nén là một khối lượng trên một lò xo cùng với một bộ giảm chấn (@fig:bnc-spring-damper). Lò xo đại diện cho lực đẩy đàn hồi của quả bóng bị nén, $kx$, trong đó $x$ là quãng đường tâm của quả bóng đã đi qua điểm mà quả bóng chạm sàn lần đầu. Bộ giảm chấn đại diện cho các mất mát bên trong cao su, một lực $bv$ chống lại chuyển động và tăng theo tốc độ. Trong khi quả bóng chạm sàn, chuyển động của nó tuân theo
$$ m\ddot{x} = -kx - b\dot{x} , $$ {#eq:bnc-spring-damper}
trong đó $x$ được tính theo chiều đi xuống vào sàn. Đây là dao động tử tắt dần của M2 (@eq:dmp-equation), với $\omega_0 = \sqrt{k/m}$ và $\gamma = b/m$ theo @eq:dmp-gamma.

::: figure fig:bnc-spring-damper {fig=b1-03-spring-damper width=1 interactive=bnc-spring-damper}
Bên trái: mô hình của một lần nảy, một khối lượng $m$ trên một lò xo $k$ và một bộ giảm chấn $b$ đặt cạnh nhau, chạm sàn trong lúc tiếp xúc. Bên phải: lực của sàn lên quả bóng theo thời gian đối với quả bóng quần vợt của @ex:bnc-tennis-contact. Lực nhảy lên $bv$ lúc chạm, đạt đỉnh $\qty{236}{N}$ và kết thúc ở $t_\mathrm{c} = \qty{4.83}{ms}$. Đường nét đứt không có bộ giảm chấn; nó đối xứng, và quả bóng rời sàn với tốc độ lúc tới. Trong hình động, các thanh trượt đặt độ cứng $k$ và hệ số cản $b$. Độ nén, lực và $e$ thay đổi theo.
:::

::: derivation der:bnc-contact (Thời gian tiếp xúc và $e$ của mô hình)
Quả bóng tới với tốc độ $v$, nên $x = 0$ và $\dot{x} = v$ tại $t = 0$. Với tắt dần yếu, $\gamma < 2\omega_0$, nghiệm của @eq:bnc-spring-damper khớp với các giá trị ban đầu này là, theo @eq:dmp-underdamped,
$$ x(t) = \frac{v}{\omega_\mathrm{d}}\,\mathrm{e}^{-\gamma t/2}\sin(\omega_\mathrm{d} t) , $$
với $\omega_\mathrm{d}$ từ @eq:dmp-omega-d. Quả bóng trở lại $x = 0$ sau nửa chu kì của hàm sin, và ở đó nó rời sàn. Vậy thời gian tiếp xúc là
$$ t_\mathrm{c} = \frac{\pi}{\omega_\mathrm{d}} . $$ {#eq:bnc-contact-time}
Tại thời điểm đó $\dot{x} = -v\,\mathrm{e}^{-\gamma t_\mathrm{c}/2}$, nên quả bóng rời sàn với tốc độ $ev$ với
$$ e = \exp\!\left(-\frac{\pi\gamma}{2\omega_\mathrm{d}}\right) . $$ {#eq:bnc-damper-e}
:::

**Thời gian tiếp xúc** của một lần nảy là thời gian từ lúc quả bóng chạm sàn lần đầu tới lúc nó rời sàn. Trong mô hình này nó bằng nửa chu kì dao động của quả bóng trên lò xo của chính nó. Một quả bóng cứng, với $k$ lớn, có thời gian tiếp xúc ngắn; một quả bóng nặng có thời gian tiếp xúc dài. Hệ số phục hồi chỉ phụ thuộc vào tỉ số $\gamma/\omega_\mathrm{d}$, đại lượng đo phần mà bộ giảm chấn lấy đi trong một lần dao động. Cả $t_\mathrm{c}$ lẫn $e$ đều không phụ thuộc vào tốc độ $v$. Đây là một tính chất của mô hình tuyến tính, và chúng ta sẽ thấy rằng các quả bóng thật không tuân theo nó một cách chính xác.

::: example ex:bnc-tennis-contact (Thời gian tiếp xúc của một quả bóng quần vợt)
Luật quần vợt kiểm tra độ cứng của quả bóng [@itf2024]. Một tải $\qty{8.165}{kg}$ ép quả bóng giữa hai tấm phẳng, và nó phải làm quả bóng ngắn đi từ $\qty{0.56}{cm}$ tới $\qty{0.74}{cm}$. Lấy một quả bóng $m = \qty{57.7}{g}$ ngắn đi $\qty{0.65}{cm}$ và có $e = 0{,}75$. Tìm thời gian tiếp xúc của một lần nảy trong mô hình lò xo và bộ giảm chấn, tốc độ tắt dần $\gamma$, và lực đỉnh khi thả từ $\qty{254}{cm}$.

*Ước lượng.* Tải nặng khoảng $\qty{80}{N}$, và một độ cứng khoảng $\qty{80}{N} / \qty{0.006}{m} \approx \qty{13}{kN/m}$ cho một chu kì $2\pi\sqrt{m/k} \approx \qty{13}{ms}$, và một lần tiếp xúc bằng nửa số đó, vài mili giây.

*Lời giải.* Tải là $F = \qty{8.165}{kg} \times \const{g} = \qty{80.10}{N}$. Giữa hai tấm quả bóng bị nén ở hai chỗ tiếp xúc, mỗi tấm một chỗ, và do đối xứng mỗi chỗ dẹt đi một nửa của $\qty{0.65}{cm}$. Trên sàn chỉ có một chỗ tiếp xúc. Vậy độ cứng của một chỗ tiếp xúc là
$$ k = \frac{F}{\qty{0.00325}{m}} = \qty{24.6}{kN/m} , \qquad \omega_0 = \sqrt{\frac{k}{m}} = \qty{653.6}{rad/s} . $$
Theo @eq:bnc-damper-e, $\gamma/\omega_\mathrm{d} = -2\ln e/\pi = 0{,}1831$. Khi đó @eq:dmp-omega-d cho $\omega_0^2 = \omega_\mathrm{d}^2(1 + 0{,}1831^2/4)$, nên $\omega_\mathrm{d} = \qty{650.8}{rad/s}$, và
$$ t_\mathrm{c} = \frac{\pi}{\omega_\mathrm{d}} = \qty{4.83}{ms} , \qquad \gamma = 0.1831\,\omega_\mathrm{d} = \qty{119.2}{s^{-1}} . $$
Quả bóng tới sàn với $v = \sqrt{2\const{g} \times \qty{2.54}{m}} = \qty{7.06}{m/s}$. Một lời giải từng bước của @eq:bnc-spring-damper, như trong @fig:bnc-spring-damper, cho lực đỉnh $\qty{236}{N}$, tại độ nén $\qty{9.3}{mm}$.

*Kiểm tra.* Lực trung bình trong lúc tiếp xúc là độ biến thiên động lượng chia cho thời gian, $m(1 + e)v/t_\mathrm{c} = \qty{148}{N}$, theo @eq:mean-contact-force. Lực đỉnh lớn hơn lực trung bình, đúng như phải thế. Cross đo được thời gian tiếp xúc khoảng $\qty{5}{ms}$ cho một quả bóng quần vợt trên sàn cứng [@cross1999], gần với mô hình. Lực đỉnh vào khoảng 420 lần trọng lượng của quả bóng.
:::

Mô hình có hai khiếm khuyết thể hiện trong @fig:bnc-spring-damper. Lúc chạm, lực nhảy ngay lên $bv = \qty{48.6}{N}$, vì bộ giảm chấn đẩy ngay khi quả bóng đi vào sàn. Gần cuối, lực trở thành âm: quả bóng mô hình kéo sàn trước khi rời đi. Một quả bóng thật không làm điều nào trong hai điều đó. Lực của nó bắt đầu từ không, và nó rời sàn khi lực giảm về không. Mô hình là một bức tranh đầu tiên, tốt cho bậc độ lớn của thời gian tiếp xúc và cho ý tưởng về năng lượng bị mất.

## Vòng trễ của độ nén

Vẽ lực lên quả bóng theo độ nén $x$, không phải theo thời gian (@fig:bnc-hysteresis). Khi quả bóng bị nén, lực đi theo đường cong phía trên. Khi nó bật trở lại, lực đi theo một đường cong phía dưới. Công thực hiện lên quả bóng khi nó bị nén là diện tích dưới đường cong phía trên. Công mà quả bóng thực hiện lên sàn khi nó bật trở lại là diện tích dưới đường cong phía dưới. Quả bóng nhận lại ít hơn phần nó đã cho, và diện tích bên trong vòng là năng lượng mất đi trong một lần nảy:
$$ \oint F\,\mathrm{d}x = \left(1 - e^2\right)\tfrac12 m v^2 . $$ {#eq:bnc-loop-area}
Một vòng loại này, trong đó đường về khác đường đi, được gọi là hiện tượng trễ. Cùng từ này gọi tên vòng trễ của một nam châm trong E1. Trong cao su, vòng trễ đến từ các phân tử dài của vật liệu. Khi quả bóng bị nén, các chuỗi phân tử trượt qua nhau và kéo các chuỗi bên cạnh, và một phần công của sự nén trở thành chuyển động hỗn loạn của các phân tử: nội năng.

::: figure fig:bnc-hysteresis {fig=b1-03-hysteresis width=0.7}
Lực của sàn lên quả bóng theo độ nén $x$, đối với quả bóng quần vợt mô hình của @ex:bnc-tennis-contact. Nhánh trên là sự nén và nhánh dưới là sự bật lại. Diện tích tô bóng bên trong vòng là năng lượng mất đi, $\qty{0.629}{J}$, bằng $1 - e^2 = 0{,}44$ của động năng lúc chạm.
:::

Đối với quả bóng quần vợt của @ex:bnc-tennis-contact, động năng lúc chạm là $\frac12 m v^2 = \qty{1.438}{J}$, và vòng trễ chứa $0{,}4375 \times \qty{1.438}{J} = \qty{0.629}{J}$. Nó đi đâu? Phần lớn trở thành nội năng của quả bóng, làm nó ấm lên một chút. Một phần nhỏ đi vào sàn, dưới dạng nội năng và dao động. Một phần nhỏ đi vào không khí thành tiếng của lần nảy. Tiếng là thứ mà bài thực hành của chương này lắng nghe, nhưng nó chỉ mang một phần rất nhỏ của năng lượng.

## Thời gian tiếp xúc và tốc độ

Một quả bóng không phải là một lò xo tuyến tính. Khi một quả bóng mới chạm sàn, chỗ tiếp xúc là một điểm, và một lực nhỏ làm nó dẹt đi. Khi nó bị nén nhiều hơn, diện tích dẹt của chỗ tiếp xúc tăng lên, và mỗi milimét thêm cần nhiều lực hơn. Hertz tìm ra định luật cho sự tiếp xúc của hai quả cầu đàn hồi, hoặc của một quả cầu và một mặt phẳng [@hertz1882]. Lực tăng theo độ nén mũ $3/2$:
$$ F = K\,x^{3/2} , $$ {#eq:bnc-hertz}
trong đó $K$ phụ thuộc vào bán kính của quả bóng và độ cứng của hai vật liệu.

::: derivation der:bnc-hertz-time (Thời gian tiếp xúc phụ thuộc vào tốc độ như thế nào)
Quả bóng dừng lại ở độ nén lớn nhất $x_\mathrm{m}$, nơi toàn bộ động năng của nó đã trở thành công của lực:
$$ \tfrac12 m v^2 = \int_0^{x_\mathrm{m}} K x^{3/2}\,\mathrm{d}x = \tfrac25 K x_\mathrm{m}^{5/2} , \qquad x_\mathrm{m} = \left(\frac{5 m v^2}{4K}\right)^{2/5} . $$
Vậy $x_\mathrm{m}$ tăng theo $v^{4/5}$. Thời gian tiếp xúc là thời gian để đi một quãng cỡ $x_\mathrm{m}$ với một tốc độ cỡ $v$. Lời giải đầy đủ cho $t_\mathrm{c} = 2{,}94\,x_\mathrm{m}/v$ [@johnson1985], nên
$$ t_\mathrm{c} \propto \frac{v^{4/5}}{v} = v^{-1/5} . $$ {#eq:bnc-hertz-time}
:::

Một quả bóng có tiếp xúc Hertz có thời gian tiếp xúc ngắn hơn ở tốc độ cao hơn, nhưng sự thay đổi chậm. Tốc độ gấp mười lần cho thời gian tiếp xúc bằng $10^{-1/5} = 0{,}631$ lần. Một viên bi thép trên một khối thép tiếp xúc trong vài chục micrô giây [@cross1999]. @fig:bnc-contact-time so sánh hai mô hình.

::: figure fig:bnc-contact-time {fig=b1-03-contact-time width=0.8}
Thời gian tiếp xúc theo tốc độ của lần nảy, tính theo phần của thời gian tiếp xúc ở $\qty{1}{m/s}$, trên các trục logarit. Lò xo tuyến tính của @eq:bnc-contact-time cho một đường nằm ngang. Tiếp xúc Hertz của @eq:bnc-hertz-time cho một đường có hệ số góc $-1/5$. Cả hai đều là mô hình, không phải số đo.
:::

## Quả bóng quần lạnh và quả bóng quần ấm

Bây giờ chúng ta có thể trả lời câu hỏi của chương. Theo @eq:bnc-damper-e, hệ số phục hồi của mô hình chỉ phụ thuộc vào tỉ số $\gamma/\omega_\mathrm{d}$, nên một giá trị của $e$ cho ngay tỉ số này: $\gamma/\omega_\mathrm{d} = -2\ln e/\pi$. @fig:bnc-damper-e vẽ đường cong và đánh dấu các quả bóng của @sec:bnc-measuring-e. Một quả bóng bàn với $e = 0{,}941$ có $\gamma/\omega_\mathrm{d} = 0{,}039$, và một quả bóng quần vợt với $e = 0{,}75$ có $0{,}183$. Một quả bóng quần ở $\qty{23}{°C}$ với $e$ thấp nhất của luật, $0{,}346$, có $0{,}676$. Bộ giảm chấn của một quả bóng quần lạnh lấy đi trong một lần dao động gần gấp bốn lần bộ giảm chấn của một quả bóng quần vợt. Ở $\qty{45}{°C}$ luật đòi $e = 0{,}500$ tới $0{,}548$, tức là $\gamma/\omega_\mathrm{d} = 0{,}441$ tới $0{,}383$. Vậy làm ấm quả bóng phải giảm tỉ số này đi một phần ba hoặc hơn.

::: figure fig:bnc-damper-e {fig=b1-03-damper-e width=0.8}
Hệ số phục hồi của mô hình lò xo và bộ giảm chấn theo tỉ số $\gamma/\omega_\mathrm{d}$, từ @eq:bnc-damper-e. Các dấu là một quả bóng bàn với $e = 0{,}941$, một quả bóng quần vợt với $e = 0{,}75$ và một quả bóng quần ở $\qty{45}{°C}$ với $e$ từ $0{,}500$ tới $0{,}548$. Dấu cuối cùng là một quả bóng quần ở $\qty{23}{°C}$ với $e$ thấp nhất của luật, $0{,}346$.
:::

Có hai điều thay đổi khi một quả bóng quần ấm lên. Điều thứ nhất là không khí bên trong nó. Một quả bóng quần là một vỏ cao su rỗng, đường kính $\qty{40}{mm}$ [@wsf2021squashball], có không khí bên trong. Trong một vỏ kín áp suất tăng theo nhiệt độ tuyệt đối, nên từ $\qty{23}{°C}$ tới $\qty{45}{°C}$ nó tăng theo hệ số $318{,}15/296{,}15 = 1{,}074$, khoảng 7 phần trăm. Điều thứ hai là cao su. Lewis và các cộng sự đã thả và ép các quả bóng quần ở nhiều nhiệt độ, và họ thấy rằng $e$ tăng theo nhiệt độ, từ khoảng $0{,}45$ tới khoảng $0{,}65$ trong khoảng nhiệt độ mà họ thử [@lewis2011]. Họ cũng khoan lỗ trên một số quả bóng, để không khí có thể thoát ra. Không khí đóng góp khoảng một phần ba lực của sự nén, nhưng ít trong năng lượng bị mất. Vậy chính cao su, không phải không khí, quyết định lần nảy.

Các mất mát trong cao su đến từ sự trượt của các phân tử dài qua nhau, và sự trượt này phụ thuộc mạnh vào nhiệt độ. Khi cao su lạnh, các chuỗi phân tử chuyển động chậm, và ở tốc độ của một lần nảy chúng cọ xát vào nhau trong suốt sự nén. Khi nó ấm, chúng chuyển động tự do hơn, và phần công của sự nén bị mất đi ít hơn. Lewis và các cộng sự tìm thấy cùng xu hướng đó với tốc độ ép: một lần ép nhanh hơn, giống như một quả bóng lạnh hơn, mất nhiều năng lượng hơn [@lewis2011]. Trong mô hình, làm ấm làm giảm $b$, và cùng với nó giảm $\gamma/\omega_\mathrm{d}$.

Năng lượng mà quả bóng mất đi cũng chính là thứ làm nó ấm lên. Mỗi lần nảy biến phần $1 - e^2$ của động năng thành nội năng, và phần lớn nội năng này ở lại trong cao su.

::: example ex:bnc-squash-warm (Một quả bóng quần ấm lên bao nhiêu?)
Một quả bóng quần $\qty{24}{g}$ bị đánh 100 lần với tốc độ $\qty{30}{m/s}$ trong lúc khởi động. Lấy $e = 0{,}45$ cho mỗi cú đánh và nhiệt dung riêng của cao su tự nhiên, $\qty{1.88}{kJ/(kg K)}$ [@bekkedahl1935]. Tìm năng lượng mất đi trong 100 cú đánh, và độ tăng nhiệt độ của quả bóng nếu toàn bộ năng lượng này ở lại trong quả bóng.

*Ước lượng.* Động năng vào khoảng $\frac12 \times \qty{0.024}{kg} \times (\qty{30}{m/s})^2 \approx \qty{11}{J}$, và phần lớn bị mất ở mỗi cú đánh. Một trăm cú đánh cho khoảng $\qty{900}{J}$. Để làm ấm $\qty{24}{g}$ cao su thêm $\qty{1}{K}$ cần khoảng $\qty{45}{J}$, nên độ tăng là vài chục kelvin.

*Lời giải.* Theo @eq:bnc-loop-area mỗi cú đánh mất
$$ \Delta E = \left(1 - e^2\right)\tfrac12 m v^2 = (1 - 0.2025) \times \tfrac12 \times \qty{0.024}{kg} \times (\qty{30}{m/s})^2 = \qty{8.613}{J} . $$
Một trăm cú đánh mất $\qty{861.3}{J}$. Với $Q = mc\,\Delta T$,
$$ \Delta T = \frac{\qty{861.3}{J}}{\qty{0.024}{kg} \times \qty{1880}{J/(kg K)}} = \qty{19.1}{K} . $$

*Kiểm tra.* Một quả bóng ở $\qty{23}{°C}$ giữ lại toàn bộ năng lượng này đạt khoảng $\qty{42}{°C}$, gần với nhiệt độ ấm của luật. Cao su của quả bóng quần là một hỗn hợp, không phải cao su tự nhiên nguyên chất, nên nhiệt dung riêng của nó hơi khác. Một quả bóng thật mất nhiệt cho không khí và cho vợt giữa các cú đánh, nên nó ấm lên ít hơn và chậm hơn. Một phần của mỗi mất mát cũng đi vào vợt, tường và sàn. Giá trị $\qty{19}{K}$ là một giới hạn trên.
:::

Vậy một quả bóng quần lạnh hầu như không nảy vì cao su của nó biến phần lớn công của mỗi lần nén thành nội năng. Khi trận đấu tiếp diễn, năng lượng này làm ấm cao su, các mất mát giảm, và quả bóng trở nên nhanh hơn. Quả bóng tự làm nóng mình bằng chính các mất mát của nó.

::: check chk:bnc-where-energy-goes
1. Trong mô hình lò xo và bộ giảm chấn, thời gian tiếp xúc thay đổi thế nào nếu khối lượng của quả bóng lớn gấp bốn lần và lò xo không đổi?
2. Một quả bóng trong mô hình có $e = 0{,}50$. $\gamma/\omega_\mathrm{d}$ bằng bao nhiêu?
3. Diện tích bên trong vòng trễ của @fig:bnc-hysteresis đo đại lượng nào?
4. Theo định luật Hertz, thời gian tiếp xúc thay đổi thế nào khi tốc độ của lần nảy tăng gấp đôi?
:::

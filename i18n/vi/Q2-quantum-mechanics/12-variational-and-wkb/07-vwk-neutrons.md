---
title: Những neutron biết nảy
source: content/Q2-quantum-mechanics/12-variational-and-wkb/07-vwk-neutrons.md
source_hash: "98e71e88"
translator: agent
reviewed_by: ""
---

Một quả bóng trên sàn đá là một hạt trong một thung lũng. Bên trái là một bức tường cứng, tức sàn nhà. Bên phải là một con dốc đều, tức trọng lượng. Vậy quả bóng có các mức, và @tbl:vwk-walls cho biết cách đếm chúng. Với một quả bóng thì không ai nhận ra điều này. Với một neutron, người ta đã đo được.

## Quả bóng trên sàn

::: example ex:vwk-neutron (Những lần nảy thấp nhất của một neutron)
Một neutron nảy trên một tấm gương hoàn hảo. Thế năng của nó là $U = mgz$, với độ cao $z$ trên mặt gương. Hãy tìm các mức.

*Các điểm quay lui.* Gương ở $z = 0$. Neutron quay lại ở độ cao $h = E/mg$.

*Pha.* Với $E = mgh$, động lượng là $p = m\sqrt{2g(h - z)}$, và
$$ \int_0^h p\,\mathrm{d}z = \tfrac23\,m\sqrt{2g}\;h^{3/2} . $$

*Quy tắc.* Một bức tường cứng, một bức tường mềm. Vậy tích phân này bằng $(n - \frac14)\pi\hbar$, và
$$ h_n = \left[\frac{3\pi\hbar}{2m\sqrt{2g}}\left(n - \frac14\right)\right]^{2/3} . $$ {#eq:vwk-heights}

*Con số.* $m = \qty{1.675e-27}{kg}$ và $g = \qty{9.81}{m/s^2}$. Phân số bằng $\qty{6.70e-8}{m^{3/2}}$, nên
$$ h_n = \qty{16.5}{\micro m} \times \left(n - \tfrac14\right)^{2/3} . $$
Với bốn mức đầu, ta được 13,6, 24,0, 32,4 và $\qty{39.8}{\micro m}$.

*So sánh.* Ở đây có một lời giải chính xác, dùng hàm Airy. Nó cho 13,7, 24,0, 32,4 và $\qty{39.8}{\micro m}$. Ngay cả mức thấp nhất cũng đúng tới 1 phần trăm.
:::

Đây là câu trả lời cho câu hỏi 6 của phần dự đoán. Có một lần nảy thấp nhất. Nó cao $\qty{13.7}{\micro m}$, cỡ một tế bào trong cơ thể bạn, và một neutron không thể nảy thấp hơn thế. Lí do là sự mặc cả quen thuộc. Khoảng không gian nhỏ hơn thì tốn năng lượng chuyển động, khoảng lớn hơn thì tốn độ cao.

::: figure fig:vwk-bouncer {fig=q2-12-bouncer width=1}
Một neutron trên một tấm gương. Đường đen là trọng lượng của nó, $U = mgz$. Với bốn mức đầu, bạn thấy neutron thường có mặt ở đâu. Các chấm đỏ đánh dấu những độ cao $h_n$ của quy tắc WKB.
:::

@fig:vwk-bouncer cho thấy các trạng thái. Mỗi trạng thái có $n$ bướu, bằng không ở mặt gương, và có một cái đuôi bên trên $h_n$. Càng lên cao, các mức càng sát nhau. Một quả bóng ném lên cao hơn thì mất nhiều thời gian hơn cho mỗi lần nảy, và chu kì dài hơn nghĩa là bậc nhỏ hơn (@eq:vwk-spacing).

Các năng lượng này tí hon. Với mỗi micrômét, một neutron có $mg = \qty{0.103}{peV}$, nên mức thấp nhất ở $\qty{1.4}{peV}$. Đó là một phần triệu của một phần triệu electronvôn. Neutron chạm gương với tốc độ $\qty{1.6}{cm/s}$, khoảng 300 lần mỗi giây.

::: note {for=history}
Vì sao lại là neutron? Một electron nhẹ hơn, và lần nảy thấp nhất của nó sẽ cao $\qty{2}{mm}$. Nhưng electron có điện tích. Một điện trường $\qty{6e-11}{V/m}$ kéo nó mạnh ngang với trọng lượng của nó, và không cái hộp nào sạch điện trường đến thế. Một nguyên tử không có điện tích, nhưng nó dính vào bề mặt. Neutron không có điện tích, và hầu như không cảm thấy bề mặt trước khi chạm vào. Một vật nặng cũng không được. Các độ cao đi theo $m^{-2/3}$. Với một quả bóng 1 gam, lần nảy thấp nhất cao $\qty{2e-21}{m}$.
:::

## Khe hẹp

Làm sao nhìn thấy một lần nảy cao một phần trăm milimét? Ở Grenoble, nhóm của Valery Nesvizhevsky làm được điều đó bằng một khe hẹp [@nesvizhevsky2002; @nesvizhevsky2005]. @fig:vwk-slit trình bày ý tưởng.

::: figure fig:vwk-slit {fig=q2-12-slit width=1}
Thí nghiệm ở Grenoble. Các độ cao được vẽ lớn gấp 1000 lần so với các chiều dài. Các đường cong cho thấy một quả bóng nhỏ sẽ làm gì. Neutron nào chạm tới tấm nhám thì bị hất ra khỏi khe và mất đi.
:::

Các neutron chậm bay bên trên một tấm gương thuỷ tinh đánh bóng, với tốc độ khoảng $\qty{5}{m/s}$. Bên trên gương treo một tấm thứ hai, ở độ cao chỉnh được chính xác đến một micrômét. Mặt dưới của nó thì nhám. Neutron nào lên tới đó sẽ bị hất đi theo một hướng nào đó và mất. Một máy đếm ở cuối đếm những neutron lọt qua được.

Bạn chờ đợi điều gì khi tấm trên hạ xuống? Những quả bóng nhỏ sẽ lọt qua ngày càng ít, nhưng luôn có vài quả nảy đủ thấp để đi qua. Với neutron thì khác. Nếu khe thấp hơn khoảng $\qty{14}{\micro m}$, ngay cả trạng thái thấp nhất cũng vươn tới tấm nhám. Khi ấy *không* neutron nào lọt qua, dù ánh sáng vẫn đi qua khe dễ dàng. Đó là điều nhóm nghiên cứu đã thấy năm 2002. Ở @sec:vwk-neutron-lab, bạn xem số liệu tốt hơn của họ, từ năm 2005.

Còn một câu hỏi. Các bậc giữa những mức này chỉ là $\qty{1}{peV}$. Có đủ thời gian cho những bậc mịn như thế không? Neutron ở trên gương trong $\qty{20}{ms}$, và nảy khoảng 6 lần. Theo quy tắc cho năng lượng và thời gian (@eq:cmt-energy-time), điều này làm năng lượng nhoè đi vài phần trăm peV. Vậy các mức đủ sắc nét.

## Rung tấm gương

Năm 2018, một nhóm khác ở Grenoble đo chính các *bậc* giữa những mức này [@cronenberg2018]. Họ làm cho gương rung lên rung xuống. Ở hầu hết các tần số, không có gì xảy ra. Nhưng ở $\qty{464.8}{Hz}$ và ở $\qty{649.8}{Hz}$, các neutron chuyển từ trạng thái thấp nhất lên một trạng thái cao hơn, rồi mất đi ở tấm nhám. Hãy so điều này với quy tắc.

Năng lượng là $mgh_n$. Từ trạng thái 1 lên trạng thái 3, nó là
$$ \Delta E = mg\,(h_3 - h_1) = \qty{0.1025}{peV/\micro m} \times \qty{18.76}{\micro m} = \qty{1.92}{peV} , $$
và $\Delta E/h$ là $\qty{465}{Hz}$. Với trạng thái 4, cũng phép tính ấy cho $\qty{649}{Hz}$. Các mức chính xác cho 463 và $\qty{647}{Hz}$. Phép đo có sai số từ 1 đến 2 Hz, nên tất cả các con số này khớp nhau.

Hãy nghĩ xem điều này có nghĩa gì. Bậc giữa hai mức của một neutron đang nảy ứng với một tần số mà tai bạn nghe được. Tần số ấy phụ thuộc đồng thời vào hằng số Planck và vào trọng lượng. Ít thí nghiệm nào nối được hai thứ đó. Bạn còn có thể lật ngược lại, và tìm $g$ từ hai tần số. Nhóm nghiên cứu đã làm thế và được $(9{,}87 \pm 0{,}04)\ \unit{m/s^2}$. Tại nơi ấy ở Grenoble, nó là $\qty{9.81}{m/s^2}$.

::: check chk:vwk-neutrons
1. Trên Mặt Trăng, nơi $g$ chỉ bằng khoảng một phần sáu, lần nảy thấp nhất phải nhân với bao nhiêu?
2. Vì sao mức thấp nhất của neutron nằm ở $n - \frac14 = 0{,}75$ chứ không phải ở $0{,}5$ như với lò xo?
3. Neutron ở mức thấp nhất nảy khoảng 300 lần mỗi giây. Ở mức thứ hai, con số ấy là 226 lần. @eq:vwk-spacing nói gì về tần số của bước nhảy từ mức 1 lên mức 2? Giá trị chính xác là $\qty{254}{Hz}$.
:::

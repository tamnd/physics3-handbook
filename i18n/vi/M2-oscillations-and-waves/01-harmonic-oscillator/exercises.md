---
title: Bài tập
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/exercises.md
source_hash: "1c74cd24"
translator: agent:m1ch10
reviewed_by: ""
---

::: exercise exr:sho-read-graph {level=1 kind=computation}
@fig:sho-exr-read cho vị trí của một dao động tử theo thời gian. Hãy đọc biên độ, chu kì và thời điểm của đỉnh đầu tiên. Tìm $\omega_0$, pha ban đầu, tốc độ lớn nhất và gia tốc lớn nhất. Viết chuyển động dưới dạng của @eq:sho-solution.
:::

::: figure fig:sho-exr-read {fig=m2-01-exr-read width=0.9}
Vị trí của một dao động tử theo thời gian, với một lưới mịn để đọc.
:::

::: exercise exr:sho-trampoline {level=1 kind=computation}
Một em bé đứng yên trên một tấm bạt nhún, tấm bạt võng xuống \qty{12}{cm} dưới em. Coi tấm bạt như một lò xo. Tìm chu kì của những lần nhún nhỏ của em khi em không rời khỏi mặt bạt. Câu trả lời có phụ thuộc vào khối lượng của em không?
:::

::: exercise exr:sho-start {level=1 kind=computation}
Một khối \qty{0.20}{kg} gắn vào một lò xo có $k = \qty{8.0}{N/m}$ đi qua $x_0 = \qty{-2.0}{cm}$ tại $t = 0$, chuyển động về phía $+x$ với $v_0 = \qty{0.30}{m/s}$. Tìm biên độ và pha ban đầu. Trước $t = 0$ bao lâu thì khối ở điểm quay lui $x = -A$? Khi nào khối đi qua vị trí giữa $x = 0$ lần đầu? Tìm tốc độ lớn nhất của khối, và kiểm tra nó bằng năng lượng.
:::

::: exercise exr:sho-energy-share {level=1 kind=computation}
Ở độ dịch chuyển nào thì động năng của một dao động tử gấp ba lần thế năng của nó? Sau khi đi qua vị trí giữa bao lâu thì vật tới đó, tính theo phần của chu kì?
:::

::: exercise exr:sho-arrows {level=1 kind=computation}
Viết $2\cos\omega t + 3\cos(\omega t - \pi/3)$ thành một hàm côsin, trước hết bằng cách cộng các biên độ phức, rồi bằng @eq:sho-cs. Vẽ các mũi tên.
:::

::: exercise exr:sho-lab-predict {level=1 kind=data}
Dùng kết quả của bạn trong @lab:sho-phone-spring, hoặc các giá trị từ số đọc mô phỏng, $k = \qty{24.13}{N/m}$ và $m_\mathrm{eff} = \qty{16.8}{g}$. (a) Dự đoán chu kì khi có \qty{300}{g} nước trong túi, sao cho $m = \qty{0.505}{kg}$. (b) Một bạn đọc bỏ qua $m_\mathrm{eff}$ và tìm $k = 4\pi^2 m/T^2$ chỉ từ hàng thứ nhất của bảng. Bạn đọc đó được giá trị nào, và sai bao nhiêu? (c) Lò xo có khối lượng \qty{45}{g}. @eq:sho-spring-mass dự đoán tung độ gốc nào của đường thẳng trong @fig:sho-lab-fit? So sánh nó với tung độ gốc của phép khớp.
:::

::: exercise exr:sho-two-springs {level=2 kind=derivation}
Một khối khối lượng $m$ được gắn vào hai lò xo có độ cứng $k_1$ và $k_2$ theo hai cách của @fig:sho-exr-springs. (a) Chứng minh rằng giữa hai bức tường, khối dao động với $\omega_0^2 = (k_1 + k_2)/m$, bất kể độ giãn của các lò xo lúc đứng yên. (b) Chứng minh rằng khi nối tiếp, hai lò xo tác dụng như một lò xo với $1/k = 1/k_1 + 1/k_2$. (c) Lấy $m = \qty{0.40}{kg}$, $k_1 = \qty{30}{N/m}$ và $k_2 = \qty{50}{N/m}$, và tìm cả hai chu kì.
:::

::: figure fig:sho-exr-springs {fig=m2-01-exr-springs width=0.9}
(a) Một khối giữa hai bức tường, nối với mỗi bức tường bằng một lò xo. (b) Một khối treo vào hai lò xo nối tiếp.
:::

::: exercise exr:sho-u-tube {level=2 kind=derivation}
Một ống chữ U có diện tích mặt cắt đều chứa một cột chất lỏng có tổng chiều dài $\ell$. Thổi vào một nhánh rồi thôi: chất lỏng chuyển động qua lại. Khi mặt chất lỏng ở một nhánh cao hơn vị trí đứng yên của nó một đoạn $x$, mặt chất lỏng ở nhánh kia thấp hơn vị trí đó một đoạn $x$ (@fig:sho-exr-u-tube). Bỏ qua ma sát với thành ống. (a) Chứng minh rằng chất lỏng chuyển động với $\omega_0^2 = 2g/\ell$. (b) Tìm chu kì với $\ell = \qty{40}{cm}$. (c) Kết quả có phụ thuộc vào khối lượng riêng của chất lỏng, hay vào tiết diện của ống không?
:::

::: figure fig:sho-exr-u-tube {fig=m2-01-exr-u-tube width=0.5}
Chất lỏng trong một ống chữ U. Đường nét đứt là mức chất lỏng lúc đứng yên.
:::

::: exercise exr:sho-tunnel {level=2 kind=derivation}
Hãy tưởng tượng một đường hầm thẳng, không có không khí và không có ma sát, nối hai thành phố, xuyên qua một Trái Đất đồng nhất (@fig:sho-exr-tunnel). Bên trong một quả cầu đồng nhất bán kính $R$, trọng lực hướng về tâm và có độ lớn $mgr/R$ ở khoảng cách $r$ tới tâm. (a) Chứng minh rằng một vật được thả ở một đầu chuyển động điều hòa dọc theo đường hầm, với $T = 2\pi\sqrt{R/g}$ cho mọi đường hầm. (b) Tìm thời gian đi từ thành phố này tới thành phố kia. (c) Tìm tốc độ lớn nhất cho một đường hầm đi qua tâm. So sánh chu kì với chu kì của một vệ tinh bay sát mặt đất.
:::

::: figure fig:sho-exr-tunnel {fig=m2-01-exr-tunnel width=0.55}
Một đường hầm thẳng xuyên qua một Trái Đất đồng nhất. Mũi tên là trọng lực tác dụng lên một vật trong đường hầm, cùng các thành phần của nó dọc theo đường hầm và vuông góc với đường hầm.
:::

::: exercise exr:sho-hoop {level=2 kind=computation}
Một cái vòng mỏng bán kính $R = \qty{15}{cm}$ treo trên một cái đinh, và một cái đĩa đồng nhất cùng bán kính treo trên một cái chốt qua một lỗ ở mép của nó (@fig:sho-exr-hoop). Dùng @eq:sho-physical-pendulum và @eq:parallel-axis để tìm chu kì của mỗi vật với những dao động nhỏ. Con lắc đơn nào có cùng chu kì với cái vòng?
:::

::: figure fig:sho-exr-hoop {fig=m2-01-exr-hoop width=0.75}
(a) Một cái vòng trên một cái đinh. (b) Một cái đĩa trên một cái chốt qua một lỗ ở mép của nó.
:::

::: exercise exr:sho-phase-read {level=2 kind=computation}
@fig:sho-exr-phase cho một chuyển động của một dao động tử trong mặt phẳng pha. Dấu chấm là trạng thái tại $t = 0$, ở $x_0 = \qty{-1.5}{cm}$. Đọc biên độ và tốc độ lớn nhất từ đồ thị, và tìm $\omega_0$ và chu kì. Tìm vận tốc tại $t = 0$ và pha ban đầu. Vật đang chuyển động về phía vị trí giữa hay ra xa nó?
:::

::: figure fig:sho-exr-phase {fig=m2-01-exr-phase width=0.7}
Một chuyển động của một dao động tử trong mặt phẳng pha. Dấu chấm là trạng thái tại $t = 0$.
:::

::: exercise exr:sho-floating-block {level=1 kind=computation}
Một khối gỗ cao \qty{10}{cm}, có khối lượng riêng \qty{600}{kg/m^3}, nổi thẳng đứng trong nước. Tìm chu kì của chuyển động lên xuống của nó. Chu kì trong nước biển, có khối lượng riêng \qty{1025}{kg/m^3}, là bao nhiêu?
:::

::: exercise exr:sho-space-scale {level=2 kind=context}
Trên quỹ đạo, một cái cân không thể cân một nhà du hành, nhưng một lò xo vẫn có thể đo khối lượng của cô. Một cái ghế gắn vào một lò xo có $k = \qty{606}{N/m}$ dao động với chu kì \qty{0.90}{s} khi ghế trống và \qty{2.25}{s} khi nhà du hành ngồi trên ghế. Tìm khối lượng của ghế và khối lượng của nhà du hành. Nếu cô không bám chặt và dịch chuyển \qty{1}{cm} so với ghế, điều gì sẽ sai?
:::

::: exercise exr:sho-isotope {level=2 kind=computation}
Trong một phân tử deuteri clorua, nguyên tử hiđrô của @ex:sho-hcl được thay bằng một nguyên tử deuteri \qty{2.0141}{u}. Giếng thế của phân tử không đổi, vì nó do các electron tạo ra. Tìm tần số của những dao động nhỏ và bước sóng của ánh sáng có cùng tần số.
:::

::: exercise exr:sho-clock {level=2 kind=estimation}
Một đồng hồ quả lắc được chỉnh để chạy đúng khi quả lắc dao động với biên độ $4^\circ$. Sau một lần lau chùi, biên độ là $5^\circ$. Hãy ước lượng mỗi ngày đồng hồ bây giờ chạy chậm bao nhiêu giây. Độ thay đổi chiều dài nào của quả lắc gây ra cùng một sai số?
:::

::: exercise exr:sho-bottle-note {level=2 kind=estimation}
Bạn phải rót bao nhiêu nước vào chai rượu vang của @sec:sho-examples để nó phát ra nốt Đô ở \qty{131}{Hz}? Giải thích vì sao câu trả lời chỉ là gần đúng.
:::

::: exercise exr:sho-cubic {level=2 kind=derivation}
Một vật khối lượng $m$ chuyển động dưới tác dụng của lực $F_x = -k_3 x^3$, không có phần tuyến tính. (a) Dùng đơn vị để chứng minh rằng chu kì của nó có dạng $T = C\sqrt{m/k_3}/A$, với $C$ là một số thuần túy. (b) Vật được thả từ trạng thái nghỉ ở $x = A$, rồi ở $x = 2A$. So sánh các chu kì và các tốc độ lớn nhất. (c) Phác họa giếng năng lượng, và từ đó giải thích vì sao ở đây một dao động lớn hơn mất ít thời gian hơn, còn với một con lắc thì mất nhiều thời gian hơn.
:::

::: exercise exr:sho-lab-band {level=2 kind=data}
Dùng bảng của dây chun trong @sec:sho-phone-spring, hoặc các số đọc của chính bạn. (a) Với hàng thứ nhất và hàng cuối, tính $4\pi^2 m/T^2$ và $mg/x$. (b) Dây chun mô phỏng có lực $F = (\qty{15}{N/m})x + (\qty{400}{N/m^3})x^3$. Tìm $\mathrm{d}F/\mathrm{d}x$ tại hai độ giãn đó, và so sánh với hai kết quả của (a). (c) Dùng (b) để giải thích tại sao chu kì chỉ tăng 12 phần trăm trong khi tải tăng gấp 2,2 lần.
:::

::: exercise exr:sho-virial {level=3 kind=derivation}
Một vật chuyển động qua lại trong giếng $U = c\lvert x\rvert^n$, với $c > 0$ và $n > 0$. (a) Chứng minh rằng $\frac{\mathrm{d}}{\mathrm{d}t}(mx\dot{x}) = m\dot{x}^2 + x F_x$. (b) Chuyển động lặp lại, nên giá trị trung bình của vế trái trong một chu kì bằng không. Chứng minh rằng $2\langle K \rangle = n\langle U \rangle$. (c) Kiểm tra kết quả với $n = 2$ bằng @eq:sho-mean-energy, và tìm $\langle K \rangle/E$ với $n = 4$.
:::

::: exercise exr:sho-damped-unique {level=3 kind=derivation}
Một vật gắn vào lò xo còn chịu một lực cản $-b\dot{x}$, với $b > 0$, sao cho $m\ddot{x} = -kx - b\dot{x}$. Hãy điều chỉnh @der:sho-uniqueness để chứng minh rằng vị trí và vận tốc tại $t = 0$ vẫn xác định chuyển động. Bước nào thay đổi, và vì sao chứng minh vẫn đúng?
:::

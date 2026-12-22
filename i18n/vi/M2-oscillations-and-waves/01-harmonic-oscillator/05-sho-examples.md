---
title: Dao động tử ở khắp nơi
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/05-sho-examples.md
source_hash: "83048d66"
translator: agent:m1ch10
reviewed_by: ""
---

Một ngọn đèn treo ở đầu sợi dây dài, một cái chai nổi trong bồn tắm và không khí trong một chai rượu rỗng trông chẳng giống nhau. Nhưng mỗi hệ đều có một vị trí cân bằng bền, và sau một cú đẩy nhẹ, nó chuyển động qua lại quanh vị trí đó. Vì vậy chúng đều tuân theo @eq:sho, và cùng bốn bước cho ta chu kì. Chọn một tọa độ mô tả chuyển động. Tìm vị trí cân bằng. Viết lực kéo về, hoặc năng lượng, cho một độ dịch chuyển nhỏ, và chỉ giữ lũy thừa bậc một của độ dịch chuyển. Rồi đọc ra $\omega_0^2$: đó là độ cứng chia cho quán tính. Khi năng lượng có dạng $\tfrac12 M\dot{q}^2 + \tfrac12 K q^2$ với một tọa độ $q$, chuyển động là dao động điều hòa với $\omega_0^2 = K/M$.

## Con lắc đơn

Một **con lắc đơn** là một vật nhỏ và nặng treo trên một sợi dây nhẹ có chiều dài $L$ không đổi, lắc trong một mặt phẳng thẳng đứng. Tọa độ là góc $\theta$ giữa sợi dây và phương thẳng đứng. Vật chuyển động trên một cung tròn, và khoảng cách dọc theo cung từ điểm thấp nhất đến vật là $s = L\theta$ (@fig:sho-pendulum).

::: figure fig:sho-pendulum {fig=m2-01-pendulum width=0.9}
(a) Một con lắc đơn ở góc $\theta$. (b) Giản đồ lực của quả nặng: lực căng của sợi dây và trọng lượng, với trọng lượng được tách thành các thành phần dọc theo sợi dây và dọc theo cung.
:::

Hai lực tác dụng lên quả nặng: lực căng $F_\mathrm{T}$ của sợi dây và trọng lượng $mg$ (@fig:sho-pendulum). Lực căng hướng dọc theo sợi dây, vuông góc với cung, nên nó không làm thay đổi tốc độ của quả nặng. Trọng lượng có thành phần $mg\sin\theta$ dọc theo cung, hướng về điểm thấp nhất. Định luật 2 Newton dọc theo cung cho $m\ddot{s} = -mg\sin\theta$, hay
$$ \ddot{\theta} = -\frac{g}{L}\sin\theta . $$ {#eq:sho-pendulum}
Phương trình này không tuyến tính, vì có $\sin\theta$. Với các [góc nhỏ]{.idx key="gần đúng góc nhỏ"} $\sin\theta \approx \theta$, với sai số dưới 1 phần trăm cho các góc dưới $14^\circ$. Khi đó @eq:sho-pendulum trở thành @eq:sho với
$$ \omega_0 = \sqrt{\frac{g}{L}} , \qquad T_0 = 2\pi\sqrt{\frac{L}{g}} . $$ {#eq:sho-pendulum-period}
Khối lượng bị triệt tiêu, vì nó có mặt cả trong trọng lượng lẫn trong $m\ddot{s}$. Chương 13 của M1 giải thích vì sao hai khối lượng này bằng nhau. Một con lắc dài \qty{0.994}{m} có $T_0 = \qty{2.000}{s}$: mỗi lần lắc từ bên này sang bên kia mất một giây.

Khi lắc mạnh hơn, chu kì tăng lên (@fig:sho-pendulum-amplitude). Chương 6 của M1 đã tìm chu kì chính xác từ năng lượng (@eq:period-integral) và vẽ nó trong @fig:quadrature-period. Với các góc đến khoảng $60^\circ$, các số hạng đầu trong khai triển chuỗi của tích phân đó cho kết quả đủ tốt:
$$ T \approx T_0\left(1 + \frac{\theta_0^2}{16}\right) , $$ {#eq:sho-pendulum-correction}
trong đó $\theta_0$ là biên độ tính bằng radian. Con lắc mềm đi ở các góc lớn, như @fig:sho-force-curves cho thấy, nên lắc mạnh thì mất nhiều thời gian hơn.

::: figure fig:sho-pendulum-amplitude {fig=m2-01-pendulum-amplitude width=1 interactive=sho-pendulum-amplitude}
(a) Chu kì của một con lắc theo đơn vị $T_0$ theo biên độ của nó: giá trị chính xác từ @eq:period-integral, chuỗi hai số hạng @eq:sho-pendulum-correction, và giá trị cho góc nhỏ. (b) Chuyển động của một con lắc được thả từ $60^\circ$, tính từng bước từ @eq:sho-pendulum, và một hàm côsin có chu kì $T_0$ và cùng biên độ. Sau hai chu kì con lắc bị chậm. Trên trang web, một thanh trượt đặt biên độ, và chu kì chính xác cùng chu kì cho góc nhỏ được hiện cạnh nhau.
:::

::: example ex:sho-pendulum-60 (Một con lắc với biên độ nhỏ và biên độ lớn)
Một con lắc dài \qty{1.000}{m} được thả từ $5^\circ$, rồi từ $60^\circ$. Tìm chu kì của nó trong mỗi trường hợp.

*Lời giải.* Chu kì cho góc nhỏ là $T_0 = 2\pi\sqrt{(\qty{1.000}{m})/\const{g}} = \qty{2.006}{s}$. Tại $5^\circ = \qty{0.0873}{rad}$, @eq:sho-pendulum-correction thêm $\theta_0^2/16 = 4{,}8 \times 10^{-4}$, nên $T = \qty{2.007}{s}$, dài hơn \qty{1}{ms}. Tại $60^\circ = \qty{1.047}{rad}$, chuỗi thêm $0{,}0685$ và cho $T = \qty{2.144}{s}$. Tích phân chính xác cho hệ số $1{,}0732$ và $T = \qty{2.153}{s}$, dài hơn $T_0$ 7 phần trăm.

*Kiểm tra.* Tại $60^\circ$ chuỗi thấp hơn 0,4 phần trăm, vì các số hạng mà nó bỏ qua đều dương. Một [đồng hồ quả lắc]{.idx} có biên độ gần $5^\circ$ mà biên độ thay đổi $0{,}1^\circ$ sẽ có chu kì thay đổi $\theta_0\,\Delta\theta_0/8 = 1{,}9 \times 10^{-5}$, tức là \qty{1.6}{s} trong một ngày. Vì lí do này, các thợ đồng hồ giữ cho biên độ nhỏ và không đổi.
:::

## Con lắc vật lí

Một **con lắc vật lí** là một vật rắn lắc quanh một trục nằm ngang cố định không đi qua khối tâm của nó. Một cây thước treo trên đinh, một cái chân và một điện thoại treo bằng hai sợi dây là những ví dụ. Gọi $d$ là khoảng cách từ trục đến khối tâm, và $I$ là mômen quán tính của vật đối với trục (@fig:sho-physical-pendulum).

::: figure fig:sho-physical-pendulum {fig=m2-01-physical-pendulum width=1}
(a) Một cây thước mét treo trên một cái đinh qua một lỗ cách khối tâm của nó một khoảng $d$, và lắc ở góc $\theta$. Trọng lượng của nó đặt tại khối tâm. (b) Chu kì của cây thước theo $d$, từ @eq:sho-physical-pendulum. Chấm rỗng là chu kì ngắn nhất, tại $d = r_\mathrm{g}$. Chấm đặc là lỗ của ví dụ, gần một đầu thước.
:::

Trọng lượng đặt tại khối tâm và có mômen lực $-mgd\sin\theta$ đối với trục. Theo @eq:tau-i-alpha của Chương 8 của M1, $I\ddot{\theta} = -mgd\sin\theta$. Với các góc nhỏ,
$$ \omega_0 = \sqrt{\frac{mgd}{I}} , \qquad T = 2\pi\sqrt{\frac{I}{mgd}} . $$ {#eq:sho-physical-pendulum}
Viết mômen quán tính đối với khối tâm là $mr_\mathrm{g}^2$, trong đó $r_\mathrm{g}$ là [bán kính quán tính]{.idx} (@eq:radius-of-gyration). [Định lí trục song song]{.idx key="định lí trục song song"} @eq:parallel-axis cho $I = m(r_\mathrm{g}^2 + d^2)$, và
$$ T = 2\pi\sqrt{\frac{d^2 + r_\mathrm{g}^2}{gd}} . $$
Đây là công thức mà con lắc điện thoại của @lab:phone-pendulum-g đã dùng. Vật lắc như một con lắc đơn có chiều dài $d + r_\mathrm{g}^2/d$. Chiều dài này không đổi khi thay $d$ bằng $r_\mathrm{g}^2/d$. Vậy một vật treo ở phía bên kia khối tâm của nó, cách khối tâm một khoảng $r_\mathrm{g}^2/d$, lắc với cùng chu kì. [Huygens]{.idx key="Huygens, Christiaan"} đã tìm ra điều này năm 1673 [@huygens1986].

::: example ex:sho-ruler (Một cây thước trên một cái đinh)
Một cây thước mét đồng chất treo trên một cái đinh qua một lỗ cách một đầu \qty{1}{cm}, nên $d = \qty{0.49}{m}$. Tìm chu kì của nó với các dao động nhỏ. Lỗ phải ở đâu để chu kì ngắn nhất?

*Lời giải.* Với một thanh mảnh dài $L$, @eq:i-rod-centre cho $r_\mathrm{g}^2 = L^2/12 = (\qty{1.00}{m})^2/12 = \qty{0.0833}{m^2}$. Khi đó
$$ T = 2\pi\sqrt{\frac{(\qty{0.49}{m})^2 + \qty{0.0833}{m^2}}{\const{g} \times \qty{0.49}{m}}} = \qty{1.63}{s} . $$
Chiều dài $d + r_\mathrm{g}^2/d$ nhỏ nhất tại $d = r_\mathrm{g} = (\qty{1.00}{m})/\sqrt{12} = \qty{0.289}{m}$, nơi nó bằng $2r_\mathrm{g}$. Ở đó $T = 2\pi\sqrt{2 \times (\qty{0.2887}{m})/\const{g}} = \qty{1.52}{s}$.

*Kiểm tra.* Một con lắc đơn có chiều dài bằng cây thước có $T_0 = \qty{2.01}{s}$. Cây thước lắc nhanh hơn, vì khối lượng của nó trải dọc theo thước và phần gần đinh hầu như không chuyển động. Khi $d$ tiến đến không, chu kì tăng không giới hạn: một cây thước treo tại khối tâm của nó không lắc trở lại.
:::

## Một vật nổi

Một cái chai có một ít cát bên trong [nổi thẳng đứng]{.idx key="vật nổi"} trong nước. Ấn nó xuống một chút rồi thả ra: nó nhấp nhô. Coi cái chai là một hình trụ đáy phẳng có diện tích mặt cắt $A_\mathrm{w}$, nổi cân bằng với phần chìm sâu $h$ (@fig:sho-floating). Theo [nguyên lí Archimedes]{.idx}, nước đẩy lên bằng trọng lượng của phần nước mà vật chiếm chỗ. Khi cân bằng, lực đẩy này bằng trọng lượng, nên $m = \rho_\mathrm{w} A_\mathrm{w} h$, trong đó $\rho_\mathrm{w}$ là khối lượng riêng của nước. Ấn vật xuống thêm một đoạn $x$. Nó chiếm thêm thể tích $A_\mathrm{w}x$, và nước đẩy lên thêm một lực $\rho_\mathrm{w} g A_\mathrm{w} x$. Đây là một lực kéo về tuyến tính với $k = \rho_\mathrm{w} g A_\mathrm{w}$. Vậy
$$ \omega_0^2 = \frac{k}{m} = \frac{\rho_\mathrm{w} g A_\mathrm{w}}{\rho_\mathrm{w} A_\mathrm{w} h} = \frac{g}{h} , \qquad T = 2\pi\sqrt{\frac{h}{g}} . $$ {#eq:sho-floating}
Vật nhấp nhô như một con lắc có chiều dài bằng độ sâu của phần chìm. Một cái chai chìm \qty{10}{cm} trong nước nhấp nhô với $T = \qty{0.63}{s}$. Mô hình bỏ qua phần nước chuyển động cùng vật và các sóng mà vật tạo ra. Cả hai làm chu kì thực dài hơn một chút, và các sóng còn mang năng lượng của vật đi.

::: figure fig:sho-floating {fig=m2-01-floating width=1}
(a) Một cái chai có cát nổi thẳng đứng ở độ sâu $h$. Khi bị ấn xuống một đoạn $x$, nó chiếm chỗ nhiều nước hơn, và nước đẩy lên với lực lớn hơn. (b) Một khúc gỗ, nhìn từ đầu của nó, nổi một nửa dưới nước. Một cú ấn nhỏ xuống thêm một lớp mỏng nước bị chiếm chỗ, rộng bằng khúc gỗ.
:::

::: example ex:sho-log (Một khúc gỗ nổi)
Một khúc gỗ bán kính $R = \qty{15}{cm}$ có khối lượng riêng bằng một nửa của nước và nổi nằm ngang, một nửa dưới nước, như trong @fig:sho-floating. Tìm chu kì của chuyển động lên xuống của nó.

*Lời giải.* Gọi chiều dài của khúc gỗ là $\ell$. Tại mặt nước nó rộng $2R$. Một cú ấn xuống một đoạn nhỏ $x$ chiếm chỗ thêm thể tích $2R\ell x$, nên $k = \rho_\mathrm{w} g\,2R\ell$. Khối lượng là $m = \tfrac12\rho_\mathrm{w}\pi R^2\ell$. Vậy $\omega_0^2 = k/m = 4g/(\pi R)$, và
$$ T = 2\pi\sqrt{\frac{\pi R}{4g}} = 2\pi\sqrt{\frac{\pi \times \qty{0.15}{m}}{4\,\const{g}}} = \qty{0.69}{s} . $$

*Kiểm tra.* Đây là chu kì của một con lắc dài $\pi R/4 = \qty{11.8}{cm}$. Chiều dài đó bằng diện tích phần khúc gỗ dưới nước, $\tfrac12\pi R^2$, chia cho bề rộng của nó tại mặt nước, $2R$. Với cái chai thẳng đứng, cùng quy tắc này cho độ sâu $h$. Bề rộng tại mặt nước thay đổi khi khúc gỗ chuyển động, nên lực chỉ tuyến tính với một cú ấn nhỏ hơn nhiều so với $R$.
:::

## Không khí trong một cái chai

Thổi ngang qua miệng một cái chai rỗng, bạn nghe thấy một nốt trầm. Không khí trong cổ chai chuyển động ra vào như một cái nút. Không khí trong thân chai đóng vai trò lò xo (@fig:sho-bottle). Gọi diện tích mặt cắt của cổ chai là $A_\mathrm{n}$ và chiều dài là $\ell$, và thể tích của chai là $V$. Cái nút có khối lượng $m = \rho A_\mathrm{n}\ell$, trong đó $\rho$ là khối lượng riêng của không khí. Khi cái nút đi vào chai một đoạn $x$, thể tích của không khí bên trong giảm $A_\mathrm{n}x$. Sự nén diễn ra nhanh, nên không khí không có thời gian trao đổi nhiệt với thủy tinh. Khi đó áp suất tăng $\Delta p = \gamma p_0 A_\mathrm{n}x/V$, trong đó $p_0$ là áp suất của không khí và $\gamma = 1{,}40$ với không khí; tập sách về nhiệt động lực học chứng minh công thức này. Áp suất tăng thêm đẩy cái nút ra với lực $A_\mathrm{n}\Delta p$, nên $k = \gamma p_0 A_\mathrm{n}^2/V$, và
$$ \omega_0^2 = \frac{k}{m} = \frac{\gamma p_0}{\rho}\,\frac{A_\mathrm{n}}{V\ell} = v^2\,\frac{A_\mathrm{n}}{V\ell} . $$ {#eq:sho-bottle}
Ở đây $v = \sqrt{\gamma p_0/\rho}$ là [tốc độ âm]{.idx} trong không khí, được tìm ra trong Tập M6. Trong không khí khô ở \qty{20}{°C}, nó bằng \qty{343}{m/s} [@cramer1993].

::: figure fig:sho-bottle {fig=m2-01-bottle width=1}
(a) Một cái chai như một dao động tử: nút không khí trong cổ chai là khối lượng, và không khí trong thân chai là lò xo. (b) Cùng dao động tử đó vẽ như một vật trên một lò xo.
:::

Với một chai rượu vang \qty{750}{mL} có cổ chai bán kính \qty{0.95}{cm} và dài \qty{8}{cm}, lấy $\ell = \qty{9.6}{cm}$. Cái nút dài hơn cổ chai một chút, vì một ít không khí bên ngoài mỗi đầu chuyển động cùng nó. Khi đó @eq:sho-bottle cho $\omega_0 = (\qty{343}{m/s})\sqrt{(\qty{2.84e-4}{m^2})/((\qty{7.5e-4}{m^3})(\qty{0.096}{m}))} = \qty{681}{rad/s}$, và $f = \qty{108}{Hz}$. Rót nước vào chai thì nốt cao lên, vì $V$ nhỏ đi. Một cái chai dùng theo cách này là một [bộ cộng hưởng Helmholtz]{.idx}.

## Hai nguyên tử

Các nguyên tử của một phân tử nằm ở đáy của một giếng thế năng. Chương 6 của M1 đã tìm dao động của hai nguyên tử argon trong [giếng Lennard-Jones]{.idx key="thế Lennard-Jones"} (@ex:lennard-jones-frequency), với [khối lượng rút gọn]{.idx} của Chương 7 của M1 (@eq:reduced-mass). Phương pháp này dùng được cho mọi phân tử hai nguyên tử, với độ cong của giếng thế đóng vai trò độ cứng.

::: example ex:sho-hcl (Dao động của một phân tử HCl)
Một phân tử [hiđrô clorua]{.idx} là một nguyên tử hiđrô \qty{1.0078}{u} liên kết với một nguyên tử clo \qty{34.969}{u}. [Phổ hồng ngoại]{.idx key="phổ hồng ngoại"} của phân tử cho thấy giếng thế của nó có độ cong $k = \qty{516}{N/m}$ tại đáy [@huber1979]. Tìm tần số góc của các dao động nhỏ, và bước sóng của ánh sáng có cùng tần số.

*Lời giải.* Khoảng cách giữa hai nguyên tử thay đổi như một vật có khối lượng rút gọn $\mu = m_1 m_2/(m_1 + m_2) = (\qty{1.0078}{u})(\qty{34.969}{u})/(\qty{35.977}{u}) = \qty{0.97956}{u} = \qty{1.6266e-27}{kg}$. Vậy
$$ \omega_0 = \sqrt{\frac{k}{\mu}} = \sqrt{\frac{\qty{516}{N/m}}{\qty{1.6266e-27}{kg}}} = \qty{5.63e14}{rad/s} , \qquad f = \frac{\omega_0}{2\pi} = \qty{8.96e13}{Hz} . $$
Ánh sáng có tần số này có bước sóng $\lambda = \const{c}/f = \qty{3.34}{\mu m}$, trong vùng hồng ngoại.

*Kiểm tra.* Khối lượng rút gọn gần bằng khối lượng của nguyên tử hiđrô: nguyên tử clo nặng hầu như đứng yên, còn nguyên tử hiđrô nhẹ thì dao động. Khí HCl hấp thụ ánh sáng hồng ngoại mạnh nhất gần \qty{3.47}{\mu m} [@huber1979]. Sự chênh lệch 4 phần trăm là do hình dạng của giếng thế ở xa đáy (@fig:sho-hcl-well). Giếng rộng hơn parabol của nó, nên dao động chậm hơn một chút so với dự đoán của parabol, như với con lắc.
:::

::: figure fig:sho-hcl-well {fig=m2-01-hcl-well width=0.85}
Thế năng của hai nguyên tử HCl theo khoảng cách giữa chúng. Đường liền là một đường cong Morse có độ sâu và độ cong của ví dụ, và parabol nét đứt có cùng độ cong tại đáy. Gần đáy hai đường cong trùng nhau; lên cao hơn, giếng rộng hơn parabol.
:::

## Một mạch điện

Chương 11 của E1 tìm được phương trình này cho một [mạch gồm một cuộn cảm và một tụ điện]{.idx key="mạch LC"}. Điện tích trên tụ điện tuân theo một phương trình có dạng @eq:sho. Độ tự cảm của cuộn cảm đóng vai trò của khối lượng, và nghịch đảo của điện dung đóng vai trò của độ cứng. Vậy điện tích dao động, năng lượng chuyển qua lại giữa tụ điện và cuộn cảm, và mọi kết quả của chương này đều đúng cho mạch đó.

| Hệ | Tọa độ | Quán tính | Độ cứng | $\omega_0^2$ |
| --- | --- | --- | --- | --- |
| vật trên lò xo | $x$ | $m$ | $k$ | $k/m$ |
| con lắc đơn | $\theta$ | $mL^2$ | $mgL$ | $g/L$ |
| con lắc vật lí | $\theta$ | $I$ | $mgd$ | $mgd/I$ |
| vật nổi | $x$ | $\rho_\mathrm{w} A_\mathrm{w} h$ | $\rho_\mathrm{w} g A_\mathrm{w}$ | $g/h$ |
| không khí trong chai | $x$ | $\rho A_\mathrm{n}\ell$ | $\gamma p_0 A_\mathrm{n}^2/V$ | $v^2 A_\mathrm{n}/(V\ell)$ |
| phân tử | khoảng cách | $\mu$ | $k$, độ cong của giếng thế | $k/\mu$ |

::: check chk:sho-examples
1. Tìm chiều dài của một con lắc đơn có $T_0 = \qty{1.000}{s}$.
2. Một đồng hồ quả lắc được đưa lên Mặt Trăng, nơi $g = \qty{1.62}{m/s^2}$. Chu kì của nó thay đổi theo hệ số nào?
3. Nước chiếm một nửa cái chai trong bài. Bây giờ nó phát ra nốt nào?
:::

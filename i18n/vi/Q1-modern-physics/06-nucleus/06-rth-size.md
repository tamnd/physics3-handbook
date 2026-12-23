---
title: Hạt nhân lớn cỡ nào?
source: content/Q1-modern-physics/06-nucleus/06-rth-size.md
source_hash: "7814dacd"
translator: agent
reviewed_by: ""
---

Công thức Rutherford coi hạt nhân là một điểm. Số đếm năm 1913 khớp với công thức, nên hạt nhân rất nhỏ, nhưng nhỏ đến mức nào? Một điểm và một quả cầu nhỏ chỉ khác nhau đối với những hạt đến gần chúng. Vì thế kích thước lộ ra ở chỗ công thức không còn đúng. Mục này đưa hạt alpha đến gần hơn cho tới khi điều đó xảy ra. Sau đó nó đo kích thước bằng electron, loại hạt không chịu lực hạt nhân.

## Khoảng cách tiến gần nhất là một giới hạn

Số đếm khớp với công thức chỉ cho biết hạt đã ở bên ngoài hạt nhân. Hạt alpha bị lệch góc $\theta$ không đến gần hạt nhân hơn $r_\mathrm{min}$ cho bởi @eq:rth-rmin. Ở $150°$, hạt alpha $\qty{7.7}{MeV}$ trên vàng có $r_\mathrm{min} = \qty{30.07}{fm}$. Công thức vẫn đúng ở góc này, nên cho tới khoảng cách ấy hạt alpha chỉ chịu lực Coulomb. Bán kính hạt nhân vàng cộng với bán kính hạt alpha nhỏ hơn $\qty{30}{fm}$. Đây là giới hạn trên, chưa phải kích thước.

Muốn tìm kích thước, hạt phải đến gần hơn. Theo @eq:rth-closest, năng lượng lớn hơn hoặc điện tích nhỏ hơn sẽ làm $d$ nhỏ đi. Năm 1954, Farwell và Wegner bắn hạt alpha từ 13 đến $\qty{42}{MeV}$ vào các hạt nhân nặng và đếm chúng ở $60°$ [@farwell1954]. Cho tới một năng lượng $E_0$, số đếm giảm theo $1/K^2$, đúng như @eq:rth-rutherford. Trên $E_0$, số đếm giảm nhanh hơn, cỡ thừa số $\exp(-0{,}26\,(K - E_0)/\mathrm{MeV})$, @fig:rth-departure. $E_0$ tăng theo điện tích hạt nhân. Với chì, sự lệch khỏi công thức bắt đầu ở gần $\qty{27.5}{MeV}$ [@eisberg1961].

::: figure fig:rth-departure {fig=q1-06-departure width=0.8}
Phác hoạ sự lệch khỏi @eq:rth-rutherford đối với hạt alpha trên chì ở $60°$. Đường cong là quy tắc của Farwell và Wegner, $\exp(-0{,}26\,(K - E_0)/\mathrm{MeV})$ trên $E_0 = \qty{27.5}{MeV}$, chứ không phải dữ liệu của họ [@farwell1954; @eisberg1961]. Ở $E_0$, hạt alpha đến cách tâm hạt nhân $\qty{12.9}{fm}$.
:::

Với hạt alpha $\qty{27.5}{MeV}$ trên chì, @eq:rth-closest cho $d = \qty{8.59}{fm}$, và góc $60°$ cho $r_\mathrm{min} = 1{,}5d = \qty{12.88}{fm}$. Sự giật lùi của hạt nhân làm con số này thay đổi 1 phần trăm. Vậy ở khoảng $\qty{13}{fm}$, hạt nhân chì tác dụng lên hạt alpha một lực khác ngoài lực Coulomb. Khoảng cách này không phải bán kính của chì. Nó bằng bán kính chì cộng bán kính hạt alpha, cộng thêm tầm tác dụng của lực giữ cho hạt nhân gắn kết. Dưới đây ta sẽ tìm được $\qty{7.1}{fm}$ cho chì và $\qty{2.2}{fm}$ cho hạt alpha. Phần $\qty{3.6}{fm}$ còn lại là tầm tác dụng của lực ấy cùng với phần rìa mềm của hai hạt nhân.

## Electron làm đầu dò

Hạt alpha chịu lực hạt nhân, nên nó đo chỗ lực này bắt đầu tác dụng. Electron chỉ chịu lực điện của hạt nhân, nên nó có thể đo xem điện tích nằm ở đâu.

Vào những năm 1950, Robert Hofstadter cho tán xạ các electron năng lượng tới $\qty{550}{MeV}$ từ máy gia tốc thẳng ở Stanford [@hofstadter1956]. Electron như vậy có bước sóng $hc/E = \qty{2.25}{fm}$, nhỏ hơn hạt nhân. Ở các góc lớn, electron tới ít hơn so với khi tán xạ trên điện tích điểm, và số đếm theo góc cho biết điện tích phân bố ra sao. Bên trong hạt nhân nặng, mật độ điện tích gần như không đổi. Ở rìa, nó giảm về không trong vài femtômét. Hofstadter thấy mật độ điện tích ở phần giữa của mọi hạt nhân nặng hơn mà ông đo đều xấp xỉ như nhau.

Điện tích trải rộng không có bán kính rõ nét, nên dữ liệu cho ta bán kính căn quân phương, $r_\mathrm{rms} = \sqrt{\langle r^2\rangle}$. Quả cầu đều bán kính $R$ có $\langle r^2\rangle = 3R^2/5$, nên quả cầu có cùng $r_\mathrm{rms}$ có

$$
R = \sqrt{\frac{5}{3}}\,r_\mathrm{rms}.
$$ {#eq:rth-equivalent-radius}

Ta gọi $R$ này là **bán kính hạt nhân**. Ngày nay các bán kính được đo bằng tán xạ electron và bằng những độ dịch nhỏ của vạch phổ nguyên tử. Chúng cũng được đo qua tia X của những nguyên tử có một muon thay chỗ một electron. Năm 2013, Angeli và Marinova tập hợp bán kính của 908 hạt nhân [@angeli2013].

## Định luật bán kính

Bán kính có tăng theo số nucleon một cách đơn giản không? @fig:rth-charge-radii vẽ $R$ tính từ @eq:rth-equivalent-radius cho cả 908 hạt nhân theo $A^{1/3}$, với $A$ là số khối ở @sec:rth-protons-neutrons. Các điểm nằm sát một đường thẳng đi qua gốc toạ độ:

$$
R = r_0A^{1/3}.
$$ {#eq:rth-radius-law}

Làm khớp bình phương tối thiểu cho 834 hạt nhân có $A \ge 40$ cho $r_0 = \qty{1.2248}{fm}$. Độ tản mạn của các điểm quanh đường thẳng là $\qty{0.091}{fm}$, và 98 phần trăm số điểm lệch khỏi nó không quá 5 phần trăm. Sai số chuẩn của $r_0$ chỉ là $\qty{0.0006}{fm}$, nhưng ở đây con số này ít ý nghĩa. Các điểm lệch khỏi đường thẳng do cấu trúc riêng của từng hạt nhân, gồm các lớp vỏ và hình dạng, chứ không do sai số ngẫu nhiên. Hạt nhân nhẹ nằm phía trên đường thẳng: heli 4 có $R = \qty{2.16}{fm}$, lớn hơn $r_0A^{1/3}$ 11 phần trăm. Nhiều sách làm tròn $r_0$ thành $\qty{1.2}{fm}$.

::: figure fig:rth-charge-radii {fig=q1-06-charge-radii width=1}
Bán kính của 908 hạt nhân, $R = \sqrt{5/3}\,r_\mathrm{rms}$, tính từ bán kính điện tích của Angeli và Marinova [@angeli2013], vẽ theo $A^{1/3}$. Đường thẳng là @eq:rth-radius-law với $r_0 = \qty{1.2248}{fm}$, làm khớp với các hạt nhân có $A \ge 40$. Bộ dữ liệu là `data/Q1/charge-radii`.
:::

Định luật này có ý nghĩa đơn giản. Thể tích $\frac{4}{3}\pi R^3 = \frac{4}{3}\pi r_0^3A$ tỉ lệ với $A$. Mỗi nucleon chiếm cùng một thể tích, dù ở hạt nhân nào, giống như các phân tử trong giọt nước. Vậy mọi hạt nhân có khối lượng riêng xấp xỉ như nhau, và @sec:rth-protons-neutrons sẽ tính khối lượng riêng này.

::: example ex:rth-uranium (Bán kính của urani 238)
Tìm bán kính hạt nhân urani 238 từ @eq:rth-radius-law, rồi so sánh với bán kính điện tích $r_\mathrm{rms} = \qty{5.8571}{fm}$ [@angeli2013].

*Lời giải.* $238^{1/3} = 6{,}197$, nên $R = \qty{1.2248}{fm} \times 6{,}197 = \qty{7.59}{fm}$. @eq:rth-equivalent-radius cho $R = 1{,}2910 \times \qty{5.8571}{fm} = \qty{7.56}{fm}$, nhỏ hơn 0,4 phần trăm. Hạt nhân có đường kính khoảng $\qty{15}{fm}$. Hạt nhân vàng có bán kính $\qty{7.0}{fm}$, còn hạt alpha $\qty{7.7}{MeV}$ không đến gần nó hơn $\qty{29.5}{fm}$. Vì thế số đếm năm 1913 chưa bao giờ thấy được kích thước hạt nhân.
:::

::: check chk:rth-size
1. Vì sao khoảng cách tiến gần nhất ở góc lớn nhất của năm 1913 là giới hạn trên của kích thước, chứ không phải số đo kích thước?
2. Hạt alpha lệch khỏi công thức khi đến cách hạt nhân chì $\qty{13}{fm}$, còn electron cho $R = \qty{7.1}{fm}$. Vì sao hai giá trị này khác nhau?
3. Từ $A = 27$ đến $A = 216$, bán kính tăng bao nhiêu lần?
:::

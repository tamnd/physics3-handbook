---
title: Vật đen và hốc
source: content/Q1-modern-physics/03-heat-radiation/01-bbr-black-body.md
source_hash: "70a2710a"
translator: agent
reviewed_by: ""
---

Mọi vật đều phát ra ánh sáng vì nó ấm. Ở nhiệt độ phòng ánh sáng đó nằm trong vùng hồng ngoại, và bạn không nhìn thấy nó. Ở $\qty{800}{K}$ một tấm bếp điện phát sáng đỏ mờ, và ở $\qty{2800}{K}$ một dây tóc bóng đèn phát sáng trắng vàng. Mục này gọi tên vật đen, vật phát ra nhiều ánh sáng nhất mà một vật ở một nhiệt độ cho trước có thể phát ra. Mục này chứng tỏ rằng ánh sáng trong một hốc nóng kín là ánh sáng của một vật đen, và đưa ra đại lượng đo ánh sáng đó, độ chói phổ.

## Hấp thụ và phát xạ

Ánh sáng có tần số $\nu$ chiếu lên một bề mặt. Một phần bị hấp thụ, một phần bị phản xạ và một phần đi qua. **Hệ số hấp thụ** $\alpha_\nu$ là phần bị hấp thụ, một số từ 0 đến 1. Một tấm kính cửa sổ có $\alpha_\nu$ gần 0 với ánh sáng nhìn thấy và gần 1 với ánh sáng hồng ngoại $\qty{10}{\micro m}$, nên cùng một bề mặt có thể trong suốt ở một tần số và tối ở một tần số khác.

Một **vật đen** hấp thụ toàn bộ ánh sáng chiếu lên nó, ở mọi tần số và từ mọi hướng: $\alpha_\nu = 1$ với mọi $\nu$. Không bề mặt thực nào là một vật đen hoàn hảo. Muội than và sơn đen có $\alpha_\nu$ gần $0{,}95$ trong vùng nhìn thấy và vùng hồng ngoại gần, và một kim loại được đánh bóng có $\alpha_\nu$ gần $0{,}05$ trong vùng hồng ngoại.

Vật cũng phát ra ánh sáng của chính nó, sự phát xạ nhiệt của nó. Sự phát xạ ở tần số $\nu$ là một tính chất của vật và của nhiệt độ của nó. Năm 1859 Kirchhoff phát hiện rằng sự phát xạ và sự hấp thụ của một vật gắn liền với nhau.

::: experiment xp:bbr-sodium-lines (Các vạch tối của natri)
Năm 1859 Gustav Kirchhoff và Robert Bunsen ở Heidelberg cho ánh sáng Mặt Trời đi qua ngọn lửa của một đèn đốt có muối, rồi qua một lăng kính [@kirchhoff1860]. Một ngọn lửa có natri phát ra ánh sáng vàng sáng ở hai bước sóng, gần $\qty{589}{nm}$, và phổ của Mặt Trời có hai vạch tối ở cùng chỗ đó. Khi ngọn lửa nằm trên đường đi của ánh sáng Mặt Trời, các vạch tối trở nên tối hơn. Khi ánh sáng của một thỏi vôi nóng, nóng hơn ngọn lửa, đi qua ngọn lửa, hai vạch tối xuất hiện ở cùng chỗ đó, điều mà ánh sáng của thỏi vôi tự nó không có. Ngọn lửa hấp thụ đúng những bước sóng mà nó phát ra.
:::

## Định luật Kirchhoff

Kirchhoff giải thích quan sát đó bằng định luật thứ hai của nhiệt động lực học. Đặt một vật bên trong một hốc kín có thành ở nhiệt độ $T$, @fig:bbr-kirchhoff. Sau một thời gian vật và bức xạ ở trạng thái cân bằng ở $T$. Chương 1 đã chứng tỏ rằng khi đó bức xạ trong hốc chỉ phụ thuộc vào $T$, không phụ thuộc vào các thành (@sec:cri-cavity). Giả sử bức xạ chiếu lên mỗi phần của vật với độ chói phổ $B_\nu(T)$, đại lượng đo ánh sáng mà mục này định nghĩa ở dưới.

::: figure fig:bbr-kirchhoff {fig=q1-03-kirchhoff width=0.8}
Một vật bên trong một hốc ở nhiệt độ $T$. Ở mỗi tần số, vật hấp thụ phần $\alpha_\nu$ của bức xạ $B_\nu$ chiếu lên nó và phản xạ phần còn lại. Ở trạng thái cân bằng nó phải phát ra đúng bằng phần nó hấp thụ, nên sự phát xạ $e_\nu$ của nó là $\alpha_\nu B_\nu$.
:::

Vật hấp thụ $\alpha_\nu B_\nu$ và phản xạ $(1 - \alpha_\nu)B_\nu$. Ở trạng thái cân bằng, ánh sáng rời khỏi vật phải bằng ánh sáng chiếu lên nó, ở mỗi tần số. Nếu ở một tần số nào đó vật phát ra nhiều hơn nó nhận vào, một bộ lọc chỉ cho tần số đó đi qua có thể mang năng lượng từ vật sang một vật thứ hai ở cùng nhiệt độ mà không cần công. Định luật thứ hai cấm điều đó. Vậy ánh sáng rời khỏi vật, gồm phần phản xạ và phần phát xạ $e_\nu$, bằng $B_\nu$, và

$$
e_\nu = \alpha_\nu B_\nu(T).
$$ {#eq:bbr-kirchhoff}

Kết quả này là **định luật Kirchhoff về bức xạ nhiệt**.

::: law law:bbr-kirchhoff (Định luật Kirchhoff về bức xạ nhiệt) {evidence=xp:bbr-sodium-lines lean="none: a law of thermodynamics with an empirical test; the Lean list of Q1 does not include it"}
Một vật mà vật chất của nó ở trạng thái cân bằng nhiệt ở nhiệt độ $T$ phát ra, ở mỗi tần số, hướng và phân cực, độ chói $e_\nu = \alpha_\nu B_\nu(T)$, trong đó $\alpha_\nu$ là hệ số hấp thụ của nó ở cùng tần số, hướng và phân cực, và $B_\nu(T)$ là độ chói của một vật đen ở $T$. Định luật đúng cho sự phát xạ nhiệt của vật cả khi môi trường xung quanh không ở $T$. Nó không đúng cho ánh sáng không phải ánh sáng nhiệt, như ánh sáng của laser, của LED hay của một chất huỳnh quang.
:::

Ba điều suy ra từ đó. Thứ nhất, một vật đen, $\alpha_\nu = 1$, phát ra $B_\nu(T)$, mức lớn nhất mà một vật ở $T$ có thể phát ra ở mọi tần số. Thứ hai, tỉ số $e_\nu/B_\nu$ của một bề mặt thực, **hệ số phát xạ** $\varepsilon_\nu$ của nó, bằng hệ số hấp thụ của nó: một vật hấp thụ tốt là một vật phát xạ tốt, và một gương tốt là một vật phát xạ kém. Thứ ba, $B_\nu(T)$ là một hàm duy nhất của $\nu$ và $T$, như nhau với mọi vật đen. Tìm hàm này là bài toán của chương.

::: example ex:bbr-leslie-cube (Hai mặt của một hộp nóng)
Một hộp kim loại đựng đầy nước nóng có một mặt sơn đen, với $\varepsilon = 0{,}95$ trong vùng hồng ngoại, và một mặt được đánh bóng, với $\varepsilon = 0{,}05$. Hai mặt ở cùng nhiệt độ. Mặt nào phát ra nhiều bức xạ nhiệt hơn, và gấp bao nhiêu lần?

Theo định luật Kirchhoff, mỗi mặt phát ra $\varepsilon$ lần bức xạ của một vật đen ở cùng nhiệt độ. Tỉ số là $0{,}95/0{,}05 = 19$. Một bàn tay đặt gần mặt đen thấy ấm hơn. Đây là thí nghiệm của John Leslie năm 1804, với một khối lập phương đựng nước nóng có các mặt làm bằng những bề mặt khác nhau. Quy tắc này giả thiết rằng $\varepsilon$ gần như không đổi trong dải hồng ngoại mà hộp bức xạ.
:::

## Một lỗ trên một hốc

Một lỗ nhỏ trên thành của một hốc kín là vật đen tốt nhất mà ta có thể làm ra. Ánh sáng đi vào lỗ chạm vào thành bên trong, @fig:bbr-cavity-hole. Ở mỗi lần chạm, thành hấp thụ phần $\alpha$, và phần còn lại bị phản xạ đến một phần khác của thành. Chỉ một phần nhỏ của ánh sáng phản xạ tìm lại được lỗ.

::: figure fig:bbr-cavity-hole {fig=q1-03-cavity-hole width=0.8}
Một tia đi vào một hốc qua một lỗ nhỏ. Ở mỗi lần phản xạ, thành hấp thụ một phần ánh sáng, nên chỉ ít ánh sáng tìm lại được lỗ.
:::

::: derivation der:bbr-hole (Hệ số hấp thụ của một lỗ)
Giả sử ở mỗi lần chạm các thành hấp thụ phần $\alpha$ và phản xạ phần còn lại theo mọi hướng. Giả sử lỗ chiếm phần $f$ của mặt trong, sao cho ánh sáng phản xạ đến lỗ với xác suất $f$ và đến thành với xác suất $1 - f$. Ánh sáng đi vào bị phản xạ lần đầu với xác suất $1 - \alpha$. Nó ra khỏi lỗ sau lần phản xạ thứ $n$ với xác suất $(1 - \alpha)^n(1 - f)^{n-1}f$: nó bị phản xạ $n$ lần và trượt khỏi lỗ $n - 1$ lần. Tổng theo $n$ là một cấp số nhân, và phần ra khỏi lỗ là

$$
P_\mathrm{out} = \frac{(1 - \alpha)f}{1 - (1 - \alpha)(1 - f)}.
$$ {#eq:bbr-hole}

Hệ số hấp thụ của lỗ là $1 - P_\mathrm{out}$.
:::

Với các thành có $\alpha = 0{,}5$, một lớp sơn xám, và một lỗ có $f = 0{,}01$, @eq:bbr-hole cho $P_\mathrm{out} = 0{,}0099$, và lỗ có hệ số hấp thụ $0{,}990$, đen hơn lớp sơn nhiều. Với $f = 0{,}001$ nó là $0{,}999$. Với các thành kim loại sáng, $\alpha = 0{,}1$, và $f = 0{,}01$, nó vẫn là $0{,}917$. Công thức giả thiết rằng các thành phản xạ ánh sáng theo mọi hướng; một hốc được đánh bóng có thể gửi một tia thẳng trở ra qua lỗ.

Theo định luật Kirchhoff, khi đó lỗ cũng phát ra gần đúng $B_\nu(T)$, ánh sáng của một vật đen ở nhiệt độ của các thành. Năm 1895 Otto Lummer và Wilhelm Wien đề xuất dùng một vật rỗng kín có nhiệt độ đồng đều và một lỗ nhỏ làm vật đen cho các phép đo [@lummer1895]. Tất cả các phép đo năm 1900 trong chương này đều dùng những hốc như vậy, và các chuẩn bức xạ trong các phòng thí nghiệm ngày nay cũng thuộc loại đó. Lỗ của một lò nung, con ngươi của mắt và cửa của một hang dài trông đen vì cùng một lí do.

## Độ chói phổ

Ánh sáng rời khỏi một bề mặt đi theo nhiều hướng và gồm nhiều tần số. Để mô tả nó, lấy một phần nhỏ $\mathrm{d}A$ của bề mặt, một hướng hợp với pháp tuyến của nó góc $\theta$, một hình nón hẹp gồm các hướng có góc khối $\mathrm{d}\Omega$ quanh hướng đó, và một dải tần số có độ rộng $\mathrm{d}\nu$, @fig:bbr-radiance. Công suất rời $\mathrm{d}A$ vào hình nón và dải tần đó là

$$
\mathrm{d}P = B_\nu \cos\theta\,\mathrm{d}A\,\mathrm{d}\Omega\,\mathrm{d}\nu.
$$ {#eq:bbr-radiance}

::: figure fig:bbr-radiance {fig=q1-03-radiance width=0.8}
Hình học của độ chói phổ. Bề mặt $\mathrm{d}A$ gửi ánh sáng vào hình nón hẹp $\mathrm{d}\Omega$ hợp với pháp tuyến $\boldsymbol{n}$ góc $\theta$. Nhìn dọc theo hình nón, bề mặt có diện tích $\mathrm{d}A\cos\theta$.
:::

Hàm $B_\nu$ là **độ chói phổ** trên một đơn vị tần số, tính bằng $\unit{W m^-2 sr^-1 Hz^-1}$. Thừa số $\cos\theta$ là diện tích của $\mathrm{d}A$ khi nhìn từ hướng $\theta$. Với một vật đen, $B_\nu$ không phụ thuộc vào hướng: một quả cầu đen nóng trông như một đĩa phẳng sáng đều đến tận mép. Mặt Trời gần như vậy, nhưng mép của nó hơi tối hơn tâm.

Hai đại lượng khác suy ra từ $B_\nu$. Công suất trên một đơn vị diện tích mà một bề mặt đen gửi vào mọi hướng của nửa không gian phía trên nó, trên một đơn vị tần số, là tích phân của $B_\nu\cos\theta$ trên nửa không gian. Với $\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$, tích phân của $\cos\theta$ bằng $\pi$, nên **độ trưng** phổ là $M_\nu = \pi B_\nu$.

Bức xạ bên trong một hốc có năng lượng $u_\nu$ trên một đơn vị thể tích trên một đơn vị tần số (@eq:cri-rayleigh-jeans). Nó chuyển động với tốc độ $c$, đều theo mọi hướng, nên phần $\mathrm{d}\Omega/(4\pi)$ của nó chuyển động bên trong hình nón $\mathrm{d}\Omega$. Trong thời gian $\mathrm{d}t$, năng lượng đi qua $\mathrm{d}A$ trong hình nón là năng lượng trong một hình trụ xiên có đáy $\mathrm{d}A$ và chiều dài $c\,\mathrm{d}t$, có thể tích $c\,\mathrm{d}t\cos\theta\,\mathrm{d}A$. Năng lượng này, $u_\nu(\mathrm{d}\Omega/4\pi)\,c\,\mathrm{d}t\cos\theta\,\mathrm{d}A\,\mathrm{d}\nu$, bằng $\mathrm{d}P\,\mathrm{d}t$ từ @eq:bbr-radiance, và

$$
B_\nu = \frac{c}{4\pi}\,u_\nu.
$$ {#eq:bbr-b-u}

Đây là hệ thức mà Chương 1 đã dùng cho @eq:cri-rj-radiance. Nó đúng cho bức xạ như nhau theo mọi hướng, như bức xạ trong một hốc kín ở trạng thái cân bằng.

## Trên một đơn vị bước sóng

Nhiều dụng cụ tách ánh sáng theo bước sóng, và nhiều bảng cho độ chói trên một đơn vị bước sóng, $B_\lambda$, tính bằng $\unit{W m^-2 sr^-1 m^-1}$. Hai hàm mô tả cùng một ánh sáng: công suất trong một dải là như nhau dù bạn cho dải đó bằng các tần số hay bằng các bước sóng của nó, $B_\lambda\,|\mathrm{d}\lambda| = B_\nu\,|\mathrm{d}\nu|$. Với $\nu = c/\lambda$, $|\mathrm{d}\nu/\mathrm{d}\lambda| = c/\lambda^2$, và

$$
B_\lambda = \frac{c}{\lambda^2}\,B_\nu.
$$ {#eq:bbr-jacobian}

Thừa số $c/\lambda^2$ là Jacobian của phép đổi biến. Nó không phải là hằng số: một dải $\qty{50}{THz}$ rộng $\qty{168}{nm}$ gần $\qty{1000}{nm}$ và chỉ rộng $\qty{36}{nm}$ gần $\qty{460}{nm}$, @fig:bbr-jacobian. Vậy $B_\lambda$ và $B_\nu$ không phải là cùng một đường cong với một trục mới. Chúng có hình dạng khác nhau, và mục sau chứng tỏ rằng đỉnh của chúng nằm ở những chỗ khác nhau.

::: figure fig:bbr-jacobian {fig=q1-03-jacobian width=0.8}
Hai dải có cùng độ rộng theo tần số, $\qty{50}{THz}$, được chuyển sang trục bước sóng bằng $\lambda = c/\nu$. Dải ở $\qty{300}{THz}$ trở thành một dải rộng gấp khoảng 4,7 lần dải ở $\qty{650}{THz}$, vì $|\mathrm{d}\lambda/\mathrm{d}\nu| = c/\nu^2$.
:::

::: example ex:bbr-e490-per-hz (Ánh sáng Mặt Trời trên một héc)
Phổ chuẩn của ánh sáng Mặt Trời phía trên khí quyển, ASTM E-490, cho độ rọi $E_\lambda = \qty{1857}{W m^-2 \micro m^-1}$ ở $\lambda = \qty{500.5}{nm}$ [@astm2000]. Tìm độ rọi trên một đơn vị tần số, $E_\nu$, ở cùng điểm đó.

Độ rọi là công suất trên một đơn vị diện tích của một bề mặt, và nó đổi theo biến số giống như $B$. Theo đơn vị SI, $E_\lambda = \qty{1.857e9}{W/m^3}$. Theo @eq:bbr-jacobian, $E_\nu = E_\lambda\lambda^2/c = \qty{1.857e9}{W/m^3} \times (\qty{500.5e-9}{m})^2/\const{c} = \qty{1.552e-12}{W m^-2 Hz^-1}$. Con số nhỏ vì một héc là một dải hẹp: gần $\qty{500}{nm}$, một dải $\qty{1}{\micro m}$, nếu thừa số giữ nguyên, sẽ chứa $\qty{1.2e15}{Hz}$.
:::

::: check chk:bbr-black-body
1. Một bề mặt phản xạ 30 phần trăm ánh sáng của một tần số cho trước và không cho ánh sáng nào đi qua. Hệ số phát xạ của nó ở tần số đó là bao nhiêu?
2. Vì sao một lỗ nhỏ trên một hộp sơn xám bên trong trông đen hơn lớp sơn?
3. Một phổ trên một đơn vị bước sóng có giá trị $B_\lambda$ ở $\qty{1}{\micro m}$. $B_\nu$ ở cùng điểm đó là bao nhiêu?
:::

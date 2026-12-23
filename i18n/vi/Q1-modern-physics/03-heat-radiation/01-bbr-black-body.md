---
title: Vật đen và hốc
source: content/Q1-modern-physics/03-heat-radiation/01-bbr-black-body.md
source_hash: "75168878"
translator: agent
reviewed_by: ""
---

Một tấm bếp điện ở $\qty{800}{K}$ phát sáng đỏ mờ, và dây tóc bóng đèn ở $\qty{2800}{K}$ phát sáng trắng vàng. Bàn tay bạn cũng phát sáng, nhưng ở nhiệt độ phòng ánh sáng ấy nằm trong vùng hồng ngoại, nên bạn không thấy. Mọi vật đều phát ra ánh sáng vì nó ấm. Vậy ánh sáng này phụ thuộc vào gì, vào chất liệu hay chỉ vào nhiệt độ? Ta bắt đầu với vật đen, vật phát ra nhiều ánh sáng nhất mà một vật ở nhiệt độ cho trước có thể phát ra. Sau đó ta chứng tỏ rằng ánh sáng trong hốc nóng kín là ánh sáng của vật đen. Cuối cùng ta định nghĩa đại lượng đo ánh sáng đó, độ chói phổ.

## Hấp thụ và phát xạ

Ánh sáng có tần số $\nu$ chiếu lên một bề mặt. Một phần bị hấp thụ, một phần bị phản xạ và một phần đi qua. **Hệ số hấp thụ** $\alpha_\nu$ là phần bị hấp thụ, một số từ 0 đến 1. Nó phụ thuộc vào tần số. Tấm kính cửa sổ có $\alpha_\nu$ gần 0 với ánh sáng nhìn thấy, nên bạn nhìn xuyên qua nó. Với ánh sáng hồng ngoại $\qty{10}{\micro m}$, cũng tấm kính ấy có hệ số hấp thụ gần 1, và nó tối.

Một **vật đen** hấp thụ toàn bộ ánh sáng chiếu lên nó, ở mọi tần số và từ mọi hướng: $\alpha_\nu = 1$ với mọi $\nu$. Không bề mặt thực nào là vật đen hoàn hảo. Muội than và sơn đen thì gần như vậy, với $\alpha_\nu$ gần $0{,}95$ trong vùng nhìn thấy và hồng ngoại gần. Kim loại đánh bóng thì khác xa, với $\alpha_\nu$ gần $0{,}05$ trong vùng hồng ngoại.

Vật cũng phát ra ánh sáng của chính nó, gọi là phát xạ nhiệt. Phát xạ ở tần số $\nu$ phụ thuộc vào vật và vào nhiệt độ của vật. Năm 1859 Kirchhoff nhận ra rằng phát xạ và hấp thụ của một vật gắn liền với nhau. Thí nghiệm dưới đây cho thấy điều đó.

::: experiment xp:bbr-sodium-lines (Các vạch tối của natri)
Năm 1859 Gustav Kirchhoff và Robert Bunsen làm việc ở Heidelberg. Hai ông cho ánh sáng Mặt Trời đi qua ngọn lửa của đèn đốt có muối, rồi qua lăng kính [@kirchhoff1860]. Ngọn lửa có natri phát ra ánh sáng vàng sáng ở hai bước sóng gần $\qty{589}{nm}$. Phổ Mặt Trời có hai vạch tối ở đúng chỗ đó. Khi ngọn lửa nằm trên đường đi của ánh sáng Mặt Trời, các vạch tối trở nên tối hơn. Rồi hai ông cho ánh sáng của một thỏi vôi nóng đi qua ngọn lửa. Thỏi vôi nóng hơn ngọn lửa, và riêng ánh sáng của nó không có vạch tối nào. Sau khi qua ngọn lửa, hai vạch tối xuất hiện ở đúng chỗ đó. Ngọn lửa hấp thụ đúng những bước sóng mà nó phát ra.
:::

## Định luật Kirchhoff

Vì sao ngọn lửa hấp thụ đúng những bước sóng mà nó phát ra? Kirchhoff tìm câu trả lời trong định luật thứ hai của nhiệt động lực học. Đặt một vật bên trong hốc kín có thành ở nhiệt độ $T$, @fig:bbr-kirchhoff. Sau một thời gian, vật và bức xạ cân bằng ở $T$. Chương 1 đã chứng tỏ rằng khi đó bức xạ trong hốc chỉ phụ thuộc vào $T$, không phụ thuộc vào các thành (@sec:cri-cavity). Giả sử bức xạ này chiếu lên mỗi phần của vật với độ chói phổ $B_\nu(T)$. Ta định nghĩa đại lượng đo ánh sáng này ở phần sau của mục.

::: figure fig:bbr-kirchhoff {fig=q1-03-kirchhoff width=0.8}
Một vật bên trong một hốc ở nhiệt độ $T$. Ở mỗi tần số, vật hấp thụ phần $\alpha_\nu$ của bức xạ $B_\nu$ chiếu lên nó và phản xạ phần còn lại. Ở trạng thái cân bằng nó phải phát ra đúng bằng phần nó hấp thụ, nên sự phát xạ $e_\nu$ của nó là $\alpha_\nu B_\nu$.
:::

Vật hấp thụ $\alpha_\nu B_\nu$ và phản xạ $(1 - \alpha_\nu)B_\nu$. Ở trạng thái cân bằng, ánh sáng rời khỏi vật phải bằng ánh sáng chiếu lên nó, ở mỗi tần số. Giả sử ở một tần số nào đó vật phát ra nhiều hơn nó nhận vào. Khi đó một bộ lọc chỉ cho tần số ấy đi qua có thể mang năng lượng từ vật sang vật thứ hai cùng nhiệt độ mà không cần công. Định luật thứ hai cấm điều đó. Vậy ánh sáng rời khỏi vật, gồm phần phản xạ và phần phát xạ $e_\nu$, bằng $B_\nu$, và

$$
e_\nu = \alpha_\nu B_\nu(T).
$$ {#eq:bbr-kirchhoff}

Kết quả này là **định luật Kirchhoff về bức xạ nhiệt**.

::: law law:bbr-kirchhoff (Định luật Kirchhoff về bức xạ nhiệt) {evidence=xp:bbr-sodium-lines lean="none: a law of thermodynamics with an empirical test; the Lean list of Q1 does not include it"}
Giả sử vật chất của một vật ở trạng thái cân bằng nhiệt ở nhiệt độ $T$. Khi đó, ở mỗi tần số, hướng và phân cực, vật phát ra độ chói $e_\nu = \alpha_\nu B_\nu(T)$. Ở đây $\alpha_\nu$ là hệ số hấp thụ của vật ở cùng tần số, hướng và phân cực, còn $B_\nu(T)$ là độ chói của vật đen ở $T$. Định luật đúng cho phát xạ nhiệt của vật cả khi môi trường xung quanh không ở $T$. Nó không đúng cho ánh sáng không phải ánh sáng nhiệt, như ánh sáng của laser, của LED hay của chất huỳnh quang.
:::

Từ đó suy ra ba điều. Thứ nhất, vật đen, $\alpha_\nu = 1$, phát ra $B_\nu(T)$, mức lớn nhất mà một vật ở $T$ có thể phát ra ở mọi tần số. Thứ hai, tỉ số $e_\nu/B_\nu$ của bề mặt thực là **hệ số phát xạ** $\varepsilon_\nu$, và nó bằng hệ số hấp thụ. Vậy vật hấp thụ tốt thì phát xạ tốt, còn gương tốt thì phát xạ kém. Thứ ba, $B_\nu(T)$ là một hàm duy nhất của $\nu$ và $T$, như nhau với mọi vật đen. Tìm hàm này là bài toán của chương.

::: example ex:bbr-leslie-cube (Hai mặt của một hộp nóng)
Một hộp kim loại đựng đầy nước nóng có một mặt sơn đen, với $\varepsilon = 0{,}95$ trong vùng hồng ngoại, và một mặt được đánh bóng, với $\varepsilon = 0{,}05$. Hai mặt ở cùng nhiệt độ. Mặt nào phát ra nhiều bức xạ nhiệt hơn, và gấp bao nhiêu lần?

Theo định luật Kirchhoff, mỗi mặt phát ra $\varepsilon$ lần bức xạ của một vật đen ở cùng nhiệt độ. Tỉ số là $0{,}95/0{,}05 = 19$. Một bàn tay đặt gần mặt đen thấy ấm hơn. Đây là thí nghiệm của John Leslie năm 1804, với một khối lập phương đựng nước nóng có các mặt làm bằng những bề mặt khác nhau. Quy tắc này giả thiết rằng $\varepsilon$ gần như không đổi trong dải hồng ngoại mà hộp bức xạ.
:::

## Một lỗ trên một hốc

Không lớp sơn nào đen hoàn toàn, nhưng một cái lỗ thì gần như vậy. Một lỗ nhỏ trên thành của hốc kín là vật đen tốt nhất mà ta làm được. Ánh sáng đi vào lỗ đập vào thành trong, @fig:bbr-cavity-hole. Ở mỗi lần đập, thành hấp thụ phần $\alpha$ và phản xạ phần còn lại tới chỗ khác của thành. Chỉ một phần nhỏ ánh sáng phản xạ tìm lại được lỗ.

::: figure fig:bbr-cavity-hole {fig=q1-03-cavity-hole width=0.8}
Một tia đi vào một hốc qua một lỗ nhỏ. Ở mỗi lần phản xạ, thành hấp thụ một phần ánh sáng, nên chỉ ít ánh sáng tìm lại được lỗ.
:::

::: derivation der:bbr-hole (Hệ số hấp thụ của một lỗ)
Giả sử ở mỗi lần chạm các thành hấp thụ phần $\alpha$ và phản xạ phần còn lại theo mọi hướng. Giả sử lỗ chiếm phần $f$ của mặt trong. Khi đó ánh sáng phản xạ đến lỗ với xác suất $f$ và đến thành với xác suất $1 - f$. Ánh sáng đi vào bị phản xạ lần đầu với xác suất $1 - \alpha$. Để ra khỏi lỗ sau lần phản xạ thứ $n$, nó bị phản xạ $n$ lần và trượt khỏi lỗ $n - 1$ lần. Vậy xác suất nó ra lúc đó là $(1 - \alpha)^n(1 - f)^{n-1}f$. Tổng theo $n$ là một cấp số nhân, và phần ra khỏi lỗ là

$$
P_\mathrm{out} = \frac{(1 - \alpha)f}{1 - (1 - \alpha)(1 - f)}.
$$ {#eq:bbr-hole}

Hệ số hấp thụ của lỗ là $1 - P_\mathrm{out}$.
:::

Với các thành có $\alpha = 0{,}5$, một lớp sơn xám, và lỗ có $f = 0{,}01$, @eq:bbr-hole cho $P_\mathrm{out} = 0{,}0099$. Vậy lỗ có hệ số hấp thụ $0{,}990$, đen hơn lớp sơn nhiều. Với $f = 0{,}001$ nó là $0{,}999$. Với thành kim loại sáng, $\alpha = 0{,}1$, và $f = 0{,}01$, nó vẫn là $0{,}917$. Công thức giả thiết rằng các thành phản xạ ánh sáng theo mọi hướng. Một hốc đánh bóng có thể gửi một tia thẳng trở ra qua lỗ.

Theo định luật Kirchhoff, khi đó lỗ cũng phát ra gần đúng $B_\nu(T)$, ánh sáng của vật đen ở nhiệt độ của các thành. Năm 1895 Otto Lummer và Wilhelm Wien đề xuất một vật đen cho các phép đo. Đó là một vật rỗng kín có nhiệt độ đồng đều và một lỗ nhỏ [@lummer1895]. Tất cả các phép đo năm 1900 trong chương này đều dùng những hốc như vậy, và các chuẩn bức xạ trong phòng thí nghiệm ngày nay cũng thuộc loại đó. Lỗ của lò nung, con ngươi của mắt và cửa hang sâu trông đen vì cùng một lí do.

## Độ chói phổ

Định luật Kirchhoff cần một đại lượng đo ánh sáng ở một tần số và theo một hướng. Nhưng ánh sáng rời khỏi bề mặt đi theo nhiều hướng và gồm nhiều tần số. Vậy ta cố định tất cả cùng lúc. Lấy một phần nhỏ $\mathrm{d}A$ của bề mặt và một hướng hợp với pháp tuyến góc $\theta$. Quanh hướng đó lấy một hình nón hẹp gồm các hướng có góc khối $\mathrm{d}\Omega$. Rồi lấy một dải tần số có độ rộng $\mathrm{d}\nu$, @fig:bbr-radiance. Công suất rời $\mathrm{d}A$ vào hình nón và dải tần đó là

$$
\mathrm{d}P = B_\nu \cos\theta\,\mathrm{d}A\,\mathrm{d}\Omega\,\mathrm{d}\nu.
$$ {#eq:bbr-radiance}

::: figure fig:bbr-radiance {fig=q1-03-radiance width=0.8}
Hình học của độ chói phổ. Bề mặt $\mathrm{d}A$ gửi ánh sáng vào hình nón hẹp $\mathrm{d}\Omega$ hợp với pháp tuyến $\boldsymbol{n}$ góc $\theta$. Nhìn dọc theo hình nón, bề mặt có diện tích $\mathrm{d}A\cos\theta$.
:::

Hàm $B_\nu$ là **độ chói phổ** trên một đơn vị tần số, tính bằng $\unit{W m^-2 sr^-1 Hz^-1}$. Thừa số $\cos\theta$ là diện tích của $\mathrm{d}A$ khi nhìn từ hướng $\theta$. Với vật đen, $B_\nu$ không phụ thuộc vào hướng. Vì thế một quả cầu đen nóng trông như một đĩa phẳng sáng đều đến tận mép. Mặt Trời gần như vậy, nhưng mép của nó hơi tối hơn tâm.

Từ $B_\nu$ suy ra hai đại lượng khác. Đại lượng thứ nhất là công suất trên một đơn vị diện tích và một đơn vị tần số mà bề mặt đen gửi vào toàn bộ nửa không gian phía trên nó. Nó là tích phân của $B_\nu\cos\theta$ trên nửa không gian. Với $\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$, tích phân của $\cos\theta$ bằng $\pi$, nên **độ trưng** phổ là $M_\nu = \pi B_\nu$.

Đại lượng thứ hai nối độ chói với năng lượng bên trong hốc. Bức xạ ở đó có năng lượng $u_\nu$ trên một đơn vị thể tích trên một đơn vị tần số (@eq:cri-rayleigh-jeans). Nó chuyển động với tốc độ $c$, đều theo mọi hướng, nên phần $\mathrm{d}\Omega/(4\pi)$ của nó chuyển động bên trong hình nón $\mathrm{d}\Omega$. Xét năng lượng đi qua $\mathrm{d}A$ trong hình nón trong thời gian $\mathrm{d}t$. Nó lấp đầy một hình trụ xiên có đáy $\mathrm{d}A$ và chiều dài $c\,\mathrm{d}t$, có thể tích $c\,\mathrm{d}t\cos\theta\,\mathrm{d}A$. Năng lượng này, $u_\nu(\mathrm{d}\Omega/4\pi)\,c\,\mathrm{d}t\cos\theta\,\mathrm{d}A\,\mathrm{d}\nu$, bằng $\mathrm{d}P\,\mathrm{d}t$ từ @eq:bbr-radiance, và

$$
B_\nu = \frac{c}{4\pi}\,u_\nu.
$$ {#eq:bbr-b-u}

Đây là hệ thức mà Chương 1 đã dùng cho @eq:cri-rj-radiance. Nó đúng cho bức xạ như nhau theo mọi hướng, như bức xạ trong một hốc kín ở trạng thái cân bằng.

## Trên một đơn vị bước sóng

Nhiều dụng cụ tách ánh sáng theo bước sóng, nên nhiều bảng cho độ chói trên một đơn vị bước sóng, $B_\lambda$, tính bằng $\unit{W m^-2 sr^-1 m^-1}$. Hai hàm mô tả cùng một ánh sáng. Công suất trong một dải là như nhau dù bạn cho dải đó bằng tần số hay bằng bước sóng, nên $B_\lambda\,|\mathrm{d}\lambda| = B_\nu\,|\mathrm{d}\nu|$. Với $\nu = c/\lambda$, $|\mathrm{d}\nu/\mathrm{d}\lambda| = c/\lambda^2$, và

$$
B_\lambda = \frac{c}{\lambda^2}\,B_\nu.
$$ {#eq:bbr-jacobian}

Thừa số $c/\lambda^2$ là Jacobian của phép đổi biến. Nó không phải là hằng số: một dải $\qty{50}{THz}$ rộng $\qty{168}{nm}$ gần $\qty{1000}{nm}$ và chỉ rộng $\qty{36}{nm}$ gần $\qty{460}{nm}$, @fig:bbr-jacobian. Vậy $B_\lambda$ và $B_\nu$ không phải là cùng một đường cong với một trục mới. Chúng có hình dạng khác nhau, và mục sau chứng tỏ rằng đỉnh của chúng nằm ở những chỗ khác nhau.

::: figure fig:bbr-jacobian {fig=q1-03-jacobian width=0.8}
Hai dải có cùng độ rộng theo tần số, $\qty{50}{THz}$, được chuyển sang trục bước sóng bằng $\lambda = c/\nu$. Dải ở $\qty{300}{THz}$ trở thành một dải rộng gấp khoảng 4,7 lần dải ở $\qty{650}{THz}$, vì $|\mathrm{d}\lambda/\mathrm{d}\nu| = c/\nu^2$.
:::

::: example ex:bbr-e490-per-hz (Ánh sáng Mặt Trời trên một héc)
Phổ chuẩn của ánh sáng Mặt Trời phía trên khí quyển, ASTM E-490, cho độ rọi $E_\lambda = \qty{1857}{W m^-2 \micro m^-1}$ ở $\lambda = \qty{500.5}{nm}$ [@astm2000]. Tìm độ rọi trên một đơn vị tần số, $E_\nu$, ở cùng điểm đó.

Độ rọi là công suất trên một đơn vị diện tích của bề mặt, và nó đổi theo biến số giống như $B$. Theo đơn vị SI, $E_\lambda = \qty{1.857e9}{W/m^3}$. Theo @eq:bbr-jacobian, $E_\nu = E_\lambda\lambda^2/c = \qty{1.857e9}{W/m^3} \times (\qty{500.5e-9}{m})^2/\const{c} = \qty{1.552e-12}{W m^-2 Hz^-1}$. Con số nhỏ vì một héc là một dải hẹp. Gần $\qty{500}{nm}$, một dải $\qty{1}{\micro m}$ sẽ chứa $\qty{1.2e15}{Hz}$, nếu thừa số giữ nguyên.
:::

::: check chk:bbr-black-body
1. Một bề mặt phản xạ 30 phần trăm ánh sáng của một tần số cho trước và không cho ánh sáng nào đi qua. Hệ số phát xạ của nó ở tần số đó là bao nhiêu?
2. Vì sao một lỗ nhỏ trên một hộp sơn xám bên trong trông đen hơn lớp sơn?
3. Một phổ trên một đơn vị bước sóng có giá trị $B_\lambda$ ở $\qty{1}{\micro m}$. $B_\nu$ ở cùng điểm đó là bao nhiêu?
:::

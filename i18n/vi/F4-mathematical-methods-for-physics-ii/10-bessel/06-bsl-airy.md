---
title: Đĩa Airy
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/06-bsl-airy.md
source_hash: "478b4026"
translator: agent
reviewed_by: ""
---

Gần như mọi ngôi sao đều ở xa tới mức chỉ là một điểm với bất kì kính thiên văn nào. Thế nhưng một kính tốt ở độ phóng đại lớn lại cho thấy nó như một đĩa nhỏ, quanh đó có một hay hai vòng sáng mờ. Đĩa ấy không phải ngôi sao. Nó do lỗ tròn của kính định ra, thông qua $J_1$. Cỡ của nó giới hạn chi tiết nhỏ nhất mà mọi thấu kính hay gương có thể cho thấy.

## Ánh sáng qua một lỗ tròn

Cho một sóng phẳng ánh sáng, bước sóng $\lambda$ và $k = 2\pi/\lambda$, chiếu thẳng vào một lỗ tròn bán kính $R$, đường kính $D = 2R$. Xét ánh sáng đi lệch góc $\theta$, ở xa phía sau lỗ hoặc trên mặt phẳng tiêu của một thấu kính. Nó là tổng các sóng con từ mọi điểm của lỗ. Xét một điểm cách tâm $\rho$, ở góc $\varphi$ trong mặt phẳng của lỗ, đo từ hướng mà $\theta$ nghiêng về. Đường đi của nó khác đường đi của sóng con từ tâm một lượng $\rho\sin\theta\cos\varphi$ (@fig:bsl-aperture). Vậy biên độ là
$$ A(\theta) \propto \int_0^R\!\!\int_0^{2\pi} e^{-iq\rho\cos\varphi}\,\mathrm{d}\varphi\;\rho\,\mathrm{d}\rho , \qquad q = k\sin\theta . $$ {#eq:bsl-aperture}

::: figure fig:bsl-aperture {fig=f4-10-aperture width=1}
Ánh sáng qua một lỗ tròn. (a) Lỗ nhìn chính diện: một điểm cách tâm $\rho$, ở góc $\varphi$ so với hướng nghiêng. (b) Nhìn từ bên cạnh: một sóng phẳng tới từ bên trái. Ánh sáng rời điểm ấy theo góc $\theta$ đi một quãng đường khác với ánh sáng từ tâm một lượng $\rho\sin\theta\cos\varphi$ (màu nhấn).
:::

Tích phân theo góc là một hàm Bessel. Khai triển hàm mũ thành chuỗi lũy thừa. Các lũy thừa lẻ của $\cos\varphi$ có trung bình bằng không trên vòng tròn. Các lũy thừa chẵn có trung bình $\overline{\cos^{2j}\varphi} = (2j)!/\bigl(4^j(j!)^2\bigr)$. Lấy từng số hạng,
$$ \frac{1}{2\pi}\int_0^{2\pi}e^{ix\cos\varphi}\,\mathrm{d}\varphi = \sum_{j=0}^{\infty}\frac{(-1)^jx^{2j}}{(2j)!}\,\frac{(2j)!}{4^j(j!)^2} = \sum_{j=0}^{\infty}\frac{(-1)^j}{(j!)^2}\left(\frac{x}{2}\right)^{2j} = J_0(x) , $$
tức @eq:bsl-series với $n = 0$. Tích phân theo bán kính khi đó suy ra từ quy tắc $(xJ_1)' = xJ_0$ của @eq:bsl-derivatives: $\int_0^RJ_0(q\rho)\,\rho\,\mathrm{d}\rho = RJ_1(qR)/q$. Chia cho giá trị tại $\theta = 0$, nơi $J_1(x) \approx x/2$, rồi bình phương biên độ để được độ sáng:
$$ I(\theta) = I_0\left(\frac{2J_1(v)}{v}\right)^2 , \qquad v = kR\sin\theta = \frac{\pi D\sin\theta}{\lambda} . $$ {#eq:bsl-airy}
Đây là hình nhiễu xạ Airy, do George Airy tính ra cho ảnh của một ngôi sao [@airy1835].

## Đĩa và các vòng

Tâm thì sáng, và vòng tối đầu tiên nằm ở không điểm đầu tiên của $J_1$, $v = j_{1,1} = 3{,}8317$. Vậy góc từ tâm tới vòng tối đầu tiên là
$$ \sin\theta_1 = \frac{3.8317}{\pi}\,\frac{\lambda}{D} = 1.22\,\frac{\lambda}{D} . $$ {#eq:bsl-rayleigh}
Một khe rộng $D$ có vạch tối đầu tiên tại $\lambda/D$. Lỗ tròn cho một đĩa rộng hơn, gấp $1{,}22$ lần, vì hình tròn rộng ở giữa và hẹp dần về phía mép. Một khe thì rộng như nhau ở mọi chỗ. Các phần hẹp cho ít ánh sáng đi qua hơn, nên lỗ tròn hoạt động như thể nó nhỏ hơn một chút.

Bên ngoài đĩa, độ sáng lại tăng lên thành các vòng (@fig:bsl-airy). Vòng sáng đầu tiên ở $v = 5{,}1356$, nơi độ dốc của $J_1(v)/v$ bằng không. Nó chỉ có \qty{1.75}{\%} độ sáng ở tâm. Vòng tối tiếp theo ở không điểm thứ hai của $J_1$, $v = 7{,}0156$. Các vòng sau cách nhau gần bằng $\pi$ theo $v$, như các không điểm của @sec:bsl-functions. Phần lớn ánh sáng nằm lại trong đĩa: phần bên trong vòng tối đầu tiên là $1 - J_0(3{,}8317)^2 = 0{,}838$, như @exr:bsl-encircled chỉ ra.

::: figure fig:bsl-airy {fig=f4-10-airy width=1 interactive=bsl-airy}
Hình nhiễu xạ Airy của @eq:bsl-airy. (a) Độ sáng theo $v = \pi D\sin\theta/\lambda$ (màu nhấn), và cùng đường ấy nhân $50$ (nét mảnh) để thấy các vòng. Các vòng tối nằm ở $v = 3{,}83$ và $7{,}02$, còn vòng sáng đầu tiên ở $v = 5{,}14$ có \qty{1.75}{\%} độ sáng ở tâm. (b) Hai điểm cách nhau góc $\theta_1$, đúng giới hạn Rayleigh: hai hình nhiễu xạ (nét đứt) và tổng của chúng (màu nhấn). Tổng võng xuống \qty{73.5}{\%} giữa hai đỉnh. Trong hình động, chọn đường kính của lỗ, bước sóng và góc giữa hai điểm, rồi đọc góc $\theta_1$ và chỗ võng giữa hai đỉnh.
:::

## Hai ngôi sao và một con mắt

Hai ngôi sao cách nhau một góc nhỏ cho hai hình nhiễu xạ Airy nằm cạnh nhau. Lord Rayleigh coi chúng là tách được khi tâm của hình này rơi vào vòng tối đầu tiên của hình kia [@rayleigh1879]. Khi đó tổng của chúng võng xuống \qty{73.5}{\%} giữa hai đỉnh, và mắt thấy hai điểm. Vì vậy góc nhỏ nhất mà một lỗ tròn phân giải được, gọi là **giới hạn phân giải Airy**, là $\theta_1$ của @eq:bsl-rayleigh.

Ban ngày, đồng tử của mắt rộng khoảng \qty{3}{mm}. Với ánh sáng lục \qty{550}{nm}, $\theta_1 = 1{,}22\times\qty{550e-9}{m}/\qty{3e-3}{m} = \qty{2.24e-4}{rad}$, tức \qty{0.77}{′}. Mắt tinh bình thường phân biệt được hai điểm cách nhau khoảng \qty{1}{′}. Vậy mắt làm việc gần giới hạn mà đồng tử của nó đặt ra. Một kính thiên văn có gương rộng \qty{20}{cm} có $\theta_1 = \qty{0.69}{″}$. Trên mặt đất, trong một đêm tốt, không khí làm nhòe ngôi sao tới khoảng \qty{1}{″}, vì các túi khí nóng và lạnh bẻ cong ánh sáng. Gương lớn hơn trên mặt đất gom được nhiều ánh sáng hơn. Nhưng nó cho thấy chi tiết tinh hơn không bao nhiêu, trừ khi sự nhòe do khí quyển được khử đi. Kính thiên văn không gian Hubble, rộng \qty{2.4}{m} và ở trên lớp khí quyển, đạt $\theta_1 = \qty{0.052}{″}$ ở \qty{500}{nm}.

::: example ex:bsl-phone-camera (Điểm ảnh của camera điện thoại có vượt được thấu kính không?)
Camera chính của một điện thoại có thấu kính tiêu cự $f = \qty{6.0}{mm}$ và số f là $N = f/D = 1{,}8$. Cảm biến của nó có các điểm ảnh rộng \qty{1.2}{\mu m}. Với ánh sáng lục \qty{550}{nm}, đĩa Airy trên cảm biến lớn cỡ nào? Điểm ảnh nhỏ hơn có cho thấy chi tiết tinh hơn không?

*Ước lượng.* Đĩa trên cảm biến có bán kính cỡ $f\lambda/D = N\lambda \approx \qty{1}{\mu m}$, gần bằng một điểm ảnh.

*Lời giải.* Lỗ có đường kính $D = \qty{6.0}{mm}/1{,}8 = \qty{3.3}{mm}$. Một tia đi theo góc $\theta$ rơi xuống cách tâm ảnh một khoảng $f\theta$. Theo @eq:bsl-rayleigh, bán kính của vòng tối đầu tiên trên cảm biến là
$$ r_1 = f\theta_1 = 1.22\,N\lambda = 1.22\times 1.8\times\qty{0.55}{\mu m} = \qty{1.21}{\mu m} . $$
Đĩa rộng \qty{2.4}{\mu m}, bằng bề rộng hai điểm ảnh. Hai điểm được phân giải khi ảnh của chúng cách nhau $r_1$, tức một điểm ảnh. Điểm ảnh rộng bằng một nửa sẽ đặt hai điểm ảnh vào khoảng cách ấy và giúp được một chút. Điểm ảnh nhỏ hơn nhiều chỉ lấy mẫu cùng vết nhòe ấy dày hơn, không cho thêm chi tiết nào. Với ánh sáng đỏ \qty{650}{nm}, đĩa lớn hơn \qty{18}{\%}.

*Kiểm tra.* Chỉ tỉ số $N = f/D$ có mặt, không phải riêng $f$ hay $D$. Một thấu kính dài gấp đôi với lỗ rộng gấp đôi cho cùng một đĩa trên cảm biến, đúng như số f hứa với người chụp ảnh.
:::

Cùng giới hạn ấy áp dụng cho kính hiển vi. Ở đó quy tắc được viết theo nón ánh sáng mà vật kính nhận từ mẫu. Chi tiết nhỏ nhất khi ấy vào khoảng \qty{0.2}{\mu m} với ánh sáng lam. Chi tiết nhỏ hơn cần sóng ngắn hơn, hoặc những mẹo khác. Sóng không phải ánh sáng cũng tuân theo cùng quy tắc. Một chiếc loa chuyển động như một pít-tông phẳng phát âm vào một hình nón, với vòng im lặng đầu tiên tại $\sin\theta_1 = 1{,}22\,\lambda/D$. Đầu dò siêu âm cũng vậy.

::: check chk:bsl-airy
1. Với ánh sáng đỏ \qty{650}{nm} qua một lỗ tròn rộng \qty{0.10}{mm}, vòng tối đầu tiên ở góc nào? Trên bức tường cách \qty{3.0}{m}, vòng tối ấy lớn cỡ nào?
2. Vì sao thừa số $1{,}22$ đến từ không điểm đầu tiên của $J_1$ chứ không phải của $J_0$?
3. Một kính thiên văn rộng gấp đôi một kính khác. Góc phân giải nhỏ nhất của nó nhỏ hơn bao nhiêu lần? Nó gom được nhiều ánh sáng hơn bao nhiêu lần?
:::

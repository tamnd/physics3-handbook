---
title: Các định luật Stefan và Wien
source: content/Q1-modern-physics/03-heat-radiation/02-bbr-stefan-wien.md
source_hash: "c53101e6"
translator: agent
reviewed_by: ""
---

Một hòn than trong lửa sáng hơn và trắng hơn khi nó nóng lên. Trước khi có ai biết hàm $B_\nu(T)$, hai định luật đã mô tả điều này, từ các phép đo và từ nhiệt động lực học. Công suất toàn phần của vật đen tăng theo luỹ thừa bậc bốn của nhiệt độ. Đỉnh của phổ dịch về phía bước sóng ngắn hơn theo $1/T$. Ta phát biểu hai định luật cùng các điều kiện của chúng, rồi dùng chúng để tìm nhiệt độ của Mặt Trời. Sau đó ta chứng tỏ rằng "đỉnh" của một phổ phụ thuộc vào cách bạn vẽ nó.

## Định luật Stefan

Năm 1879 Josef Stefan ở Vienna nghiên cứu các phép đo của người khác về sự nguội đi và sự phát sáng của các vật nóng [@stefan1879]. Một trong số đó là của John Tyndall. Một dây bạch kim được đốt nóng bằng dòng điện phát ra bức xạ ở $\qty{1200}{°C}$ nhiều gấp 11,7 lần ở $\qty{525}{°C}$. Tỉ số của các nhiệt độ tuyệt đối, $\qty{1473}{K}$ và $\qty{798}{K}$, là 1,846, và $1{,}846^4 = 11{,}6$. Vì thế Stefan đề xuất rằng bức xạ toàn phần của một vật tăng theo $T^4$.

Định luật của Stefan là một phỏng đoán từ vài con số. Năm năm sau Ludwig Boltzmann rút ra nó cho bức xạ trong hốc, từ nhiệt động lực học và áp suất của ánh sáng [@boltzmann1884].

::: derivation der:bbr-boltzmann (Luỹ thừa bậc bốn từ nhiệt động lực học)
Coi bức xạ trong hốc có thể tích $V$ ở nhiệt độ $T$ là một chất khí. Năng lượng của nó là $U = uV$, trong đó $u(T)$ là năng lượng trên một đơn vị thể tích của mọi tần số. Bức xạ chuyển động đều theo mọi hướng đẩy lên các thành với áp suất $p = u/3$. Điều này suy ra từ động lượng của ánh sáng ở Chương 2 (@sec:fst-momentum-of-light), lấy trung bình theo các hướng. Nhiệt động lực học cho, với mọi hệ ở trạng thái cân bằng, $(\partial U/\partial V)_T = T(\partial p/\partial T)_V - p$. Mật độ năng lượng chỉ phụ thuộc vào $T$, nên $(\partial U/\partial V)_T = u$, và

$$
u = \frac{T}{3}\frac{\mathrm{d}u}{\mathrm{d}T} - \frac{u}{3}, \qquad \text{so} \qquad \frac{\mathrm{d}u}{u} = 4\,\frac{\mathrm{d}T}{T},
$$

và $u = aT^4$, với một hằng số $a$ mà nhiệt động lực học không cho.
:::

Công suất trên một đơn vị diện tích rời khỏi một lỗ nhỏ trên hốc là độ trưng, bằng $\pi$ lần độ chói. Với @eq:bbr-b-u cho mỗi tần số, độ trưng toàn phần là $M = (c/4)u = (ac/4)T^4$. Với $\sigma = ac/4$, độ trưng của một vật đen ở nhiệt độ $T$ là

$$
M = \sigma T^4, \qquad \sigma = \const{sigma}.
$$ {#eq:bbr-stefan}

Đây là **định luật Stefan-Boltzmann**.

::: law law:bbr-stefan (Định luật Stefan-Boltzmann) {evidence=xp:bbr-lummer-pringsheim lean="none: the law follows from Planck's law in the later part of this chapter; the Lean list of Q1 asks for the integral there"}
Vật đen ở nhiệt độ $T$ phát ra công suất $\sigma T^4$ trên một đơn vị diện tích bề mặt, với $\sigma = \const{sigma}$. Công suất này tính tổng trên mọi tần số và mọi hướng của nửa không gian. Vật có hệ số phát xạ $\varepsilon$, như nhau ở mọi tần số mà nó bức xạ, phát ra $\varepsilon\sigma T^4$. Định luật cho phần vật phát ra, không phải phần vật mất đi. Vật trong môi trường ở $T_0$ cũng nhận vào bức xạ.
:::

Từ năm 2019 giá trị của $\sigma$ là chính xác trong hệ SI. Nó là tổ hợp của $h$, $k_\mathrm{B}$ và $c$, mà ba hằng số này đều chính xác. Phần sau của chương rút ra nó từ định luật Planck. Từ đó $a = 4\sigma/c = \qty{7.566e-16}{J/(m^3 K^4)}$, giá trị mà Chương 1 đã dùng cho năng lượng trong lò nướng.

::: experiment xp:bbr-lummer-pringsheim (Hốc của Lummer và Pringsheim, 1897 đến 1900)
Tại Viện Vật lí Kĩ thuật Đế chế (Physikalisch-Technische Reichsanstalt) ở Berlin, Otto Lummer và Ernst Pringsheim đốt nóng các hốc kín có một lỗ nhỏ, như Lummer và Wien đã đề xuất [@lummer1895]. Một bôlômét, một dải mỏng được bôi đen có điện trở thay đổi khi nó nóng lên, đo bức xạ từ lỗ. Một lăng kính tách bức xạ theo bước sóng, để họ có thể đo công suất toàn phần và phổ. Công suất toàn phần tăng theo $T^4$ trong khoảng nhiệt độ của họ, và đỉnh của mỗi phổ dịch về phía bước sóng ngắn hơn theo $1/T$. Ở bước sóng dài và nhiệt độ cao, họ tìm thấy các giá trị cao hơn định luật Wien năm 1896, mà mục sau mô tả [@lummer1900].
:::

::: example ex:bbr-person (Bức xạ nhiệt của một người)
Da của một người ở $T_s = \qty{307}{K}$ và có hệ số phát xạ $\varepsilon = 0{,}98$ trong vùng hồng ngoại. Lấy diện tích cơ thể bức xạ là $A = \qty{1.8}{m^2}$. Tìm công suất mà người đó phát ra, và công suất mất đi thực trong một phòng có các tường ở $T_0 = \qty{293}{K}$.

Công suất phát ra là $P_\mathrm{out} = \varepsilon\sigma A T_s^4 = 0{,}98 \times \const{sigma} \times \qty{1.8}{m^2} \times (\qty{307}{K})^4 = \qty{889}{W}$. Các bức tường làm đầy phòng bằng bức xạ của vật đen ở $T_0$. Theo định luật Kirchhoff, da hấp thụ phần $\varepsilon$ của bức xạ đó, $P_\mathrm{in} = \varepsilon\sigma A T_0^4 = 0{,}98 \times \const{sigma} \times \qty{1.8}{m^2} \times (\qty{293}{K})^4 = \qty{737}{W}$. Công suất mất đi thực là $P_\mathrm{out} - P_\mathrm{in} = \qty{151}{W}$, lớn hơn công suất của một người lúc nghỉ, khoảng $\qty{100}{W}$. Quần áo giữ cho mặt ngoài mát hơn, và đó là một lí do ta mặc quần áo. Da và tường đều bức xạ trong vùng hồng ngoại, nơi $\varepsilon$ của da gần $0{,}98$. Vì vậy dùng một $\varepsilon$ cho cả hai là hợp lí ở đây.
:::

## Nhiệt độ của Mặt Trời

Phía trên khí quyển, ở khoảng cách trung bình của Trái Đất, ánh sáng Mặt Trời mang $S = \qty{1361}{W/m^2}$ đến một bề mặt hướng về Mặt Trời [@kopp2011]. Mặt Trời gửi cùng một công suất qua mọi mặt cầu bao quanh nó, nên công suất toàn phần của nó là $4\pi d^2 S$, với $d = \const{au}$. Chia cho diện tích $4\pi R_\odot^2$ của Mặt Trời, ta được độ trưng của bề mặt nó, $M = S(d/R_\odot)^2$.

::: example ex:bbr-sun-temperature (Nhiệt độ của Mặt Trời từ công suất của nó)
Coi Mặt Trời là một quả cầu đen bán kính $R_\odot = \const{R_sun}$ có cùng nhiệt độ ở mọi nơi trên bề mặt. Tìm nhiệt độ của nó từ $S = \qty{1361}{W/m^2}$ và $d = \const{au}$.

Độ trưng là $M = S(d/R_\odot)^2 = \qty{1361}{W/m^2} \times (\const{au}/\const{R_sun})^2 = \qty{6.293e7}{W/m^2}$. Theo @eq:bbr-stefan, $T = (M/\sigma)^{1/4} = (\qty{6.293e7}{W/m^2}/\const{sigma})^{1/4} = \qty{5772}{K}$. Hiệp hội Thiên văn Quốc tế dùng $\qty{5772}{K}$ làm nhiệt độ danh định của bề mặt Mặt Trời [@prsa2016]. Đó là nhiệt độ của một vật đen cùng kích thước phát ra cùng công suất, nhiệt độ hiệu dụng.
:::

## Định luật dịch chuyển Wien

Một vật nóng chuyển từ đỏ sang vàng rồi sang trắng khi nó nóng hơn, vì đỉnh phổ của nó dịch về phía bước sóng ngắn hơn. Năm 1893 Wilhelm Wien tìm ra quy luật của sự dịch này từ nhiệt động lực học [@wien1893]. Ông dùng áp suất của ánh sáng và hiệu ứng Doppler của ánh sáng phản xạ từ một thành chuyển động. Ông chứng tỏ rằng phổ của vật đen phải có dạng $B_\lambda = T^5 f(\lambda T)$ với một hàm $f$ nào đó. Khi đó đỉnh nằm ở cùng một giá trị của $\lambda T$ với mọi nhiệt độ. Đây là **định luật dịch chuyển Wien**.

::: law law:bbr-wien (Định luật dịch chuyển Wien) {evidence=xp:bbr-lummer-pringsheim lean="none: the constant follows from Planck's law in the later part of this chapter, with the root of x = 5(1 - e^(-x))"}
Độ chói phổ trên một đơn vị bước sóng $B_\lambda$ của vật đen ở nhiệt độ $T$ lớn nhất ở bước sóng $\lambda_\mathrm{max}$. Bước sóng này thoả mãn $\lambda_\mathrm{max}T = b$, trong đó $b = \const{b}$. Định luật nói về $B_\lambda$. Độ chói trên một đơn vị tần số có đỉnh ở chỗ khác.
:::

Vậy $\lambda_\mathrm{max} = b/T$. Với Mặt Trời ở $\qty{5772}{K}$ nó là $\qty{502}{nm}$, ánh sáng màu lục. Với dây tóc bóng đèn ở $\qty{2800}{K}$ nó là $\qty{1.035}{\micro m}$, trong vùng hồng ngoại. Vì thế phần lớn công suất của bóng đèn dây tóc đi ra dưới dạng bức xạ hồng ngoại. Chỉ khoảng 6 phần trăm bức xạ của vật đen ở $\qty{2800}{K}$ nằm giữa $\qty{400}{nm}$ và $\qty{700}{nm}$. Với da ở $\qty{307}{K}$ nó là $\qty{9.44}{\micro m}$, dải mà các camera nhiệt làm việc. Phổ của bốn nhiệt độ có trong @fig:bbr-planck-family, nơi một đường đứt nét nối các đỉnh.

::: figure fig:bbr-planck-family {fig=q1-03-planck-family width=1 interactive=planck-temperature}
Độ chói phổ trên một đơn vị bước sóng của một vật đen ở bốn nhiệt độ. Một vật nóng hơn phát ra nhiều hơn ở mọi bước sóng, và đỉnh của nó ở bước sóng ngắn hơn; đường nét đứt nối các đỉnh. Dải ánh sáng nhìn thấy được tô bóng. Trong bản động, bạn chọn nhiệt độ từ $\qty{2000}{K}$ đến $\qty{6000}{K}$. Bạn đọc đỉnh và phần độ chói nằm giữa 400 và 700 nm.
:::

## Đỉnh phụ thuộc vào biến số

Định luật Wien đặt đỉnh của ánh sáng Mặt Trời ở vùng lục. Nhưng hãy vẽ độ chói của Mặt Trời trên một đơn vị tần số, $B_\nu$ theo $\nu$. Đỉnh của nó ở một tần số tỉ lệ với nhiệt độ. Với Mặt Trời, đỉnh ở $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times \qty{5772}{K} = \qty{339.3}{THz}$, @fig:bbr-two-peaks. Ánh sáng có tần số này có bước sóng $c/\nu_\mathrm{max} = \qty{883}{nm}$, trong vùng hồng ngoại, không phải $\qty{502}{nm}$.

::: figure fig:bbr-two-peaks {fig=q1-03-two-peaks width=1}
Cùng một bức xạ của một vật đen ở $\qty{5772}{K}$ vẽ trên một đơn vị tần số (trái) và trên một đơn vị bước sóng (phải), mỗi đường chia cho giá trị lớn nhất của nó. Đỉnh trên một đơn vị tần số ở $\qty{339}{THz}$, tức ánh sáng $\qty{883}{nm}$; đỉnh trên một đơn vị bước sóng ở $\qty{502}{nm}$.
:::

Cả hai đỉnh đều đúng. Chúng trả lời hai câu hỏi khác nhau: "dải $\qty{1}{THz}$ nào mang nhiều công suất nhất?" và "dải $\qty{1}{nm}$ nào mang nhiều công suất nhất?". Theo @eq:bbr-jacobian, một dải $\qty{1}{nm}$ ở bước sóng ngắn chứa nhiều héc hơn một dải $\qty{1}{nm}$ ở bước sóng dài. Vì vậy $B_\lambda$ cho bước sóng ngắn trọng số lớn hơn, và đỉnh của nó lệch về phía xanh. Đỉnh là tính chất của vật và của đồ thị cùng nhau. Công suất toàn phần dưới đường cong không phụ thuộc vào đồ thị, và công suất trong một dải cho trước bất kì cũng vậy.

::: example ex:bbr-cmb-peaks (Hai đỉnh của bầu trời vi ba)
Bức xạ phông của bầu trời là bức xạ của một vật đen ở $T = \qty{2.72548}{K}$ [@fixsen2009]. Tìm bước sóng đỉnh của $B_\lambda$ và tần số đỉnh của $B_\nu$, và so sánh bước sóng của đỉnh thứ hai với đỉnh thứ nhất.

Theo định luật Wien, $\lambda_\mathrm{max} = b/T = \const{b}/\qty{2.72548}{K} = \qty{1.063}{mm}$. Đỉnh của $B_\nu$ ở $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times \qty{2.72548}{K} = \qty{160.2}{GHz}$, đỉnh của @fig:bbr-opening. Bước sóng của nó là $c/\nu_\mathrm{max} = \qty{1.871}{mm}$, dài gấp 1,76 lần $\lambda_\mathrm{max}$. Tỉ số là như nhau, 1,76, với mọi nhiệt độ, vì cả hai đỉnh đều dịch theo $T$.
:::

## Mặt Trời không phải là một vật đen chính xác

Mặt Trời gần với vật đen đến mức nào? @fig:bbr-solar so sánh hai phổ. Phổ thứ nhất là phổ đo được của ánh sáng Mặt Trời phía trên khí quyển, phổ chuẩn ASTM E-490 [@astm2000]. Phổ thứ hai là phổ của một quả cầu đen ở $\qty{5772}{K}$ cỡ Mặt Trời, nhìn từ khoảng cách của Trái Đất, $\pi B_\lambda (R_\odot/d)^2$.

::: figure fig:bbr-solar {fig=q1-03-solar width=1}
Độ rọi của ánh sáng Mặt Trời phía trên khí quyển ở $\qty{1}{au}$ trên một đơn vị bước sóng, từ phổ chuẩn ASTM E-490 [@astm2000], và phổ của một quả cầu đen ở $\qty{5772}{K}$ có bán kính của Mặt Trời ở cùng khoảng cách (nét đứt). Dải ánh sáng nhìn thấy được tô bóng.
:::

Hai đường cong khớp nhau đến vài phần trăm trong vùng đỏ và hồng ngoại. Ở $\qty{1.0}{\micro m}$ phép đo cho 748 và vật đen cho 729, tính bằng $\unit{W m^-2 \micro m^-1}$. Trong vùng tử ngoại Mặt Trời phát ra ít hơn, vì nhiều vạch của các nguyên tử ở lớp ngoài hấp thụ ở đó. Trong vùng lam nó phát ra nhiều hơn, 2027 so với 1730 ở $\qty{450}{nm}$. Ánh sáng Mặt Trời đến từ các lớp ở những độ sâu và nhiệt độ khác nhau, nên nó không phải là ánh sáng của một vật đen duy nhất. Tích phân của E-490 là $\qty{1366.1}{W/m^2}$. Phổ chuẩn này được lập trước các phép đo cho giá trị $\qty{1361}{W/m^2}$ [@kopp2011].

::: example ex:bbr-sun-peak (Nhiệt độ của Mặt Trời từ đỉnh của nó)
Điểm cao nhất của E-490 là $\qty{2144}{W m^-2 \micro m^-1}$ ở $\qty{0.4505}{\micro m}$, trên một phần lởm chởm của đường cong. Giá trị trung bình trên các dải $\qty{10}{nm}$ có đỉnh ở $\qty{0.461}{\micro m}$, và trên các dải $\qty{50}{nm}$ ở $\qty{0.472}{\micro m}$. Định luật Wien cho những nhiệt độ nào?

$T = b/\lambda_\mathrm{max}$ cho $\const{b}/\qty{0.461e-6}{m} = \qty{6286}{K}$ và $\const{b}/\qty{0.472e-6}{m} = \qty{6139}{K}$. Cả hai đều cao hơn $\qty{5772}{K}$ của @ex:bbr-sun-temperature từ $\qty{370}{K}$ đến $\qty{510}{K}$. Đỉnh nằm ở phần phổ mà Mặt Trời ít giống một vật đen nhất, và vị trí của nó phụ thuộc vào cách làm trơn. Công suất toàn phần là một thước đo nhiệt độ của Mặt Trời tốt hơn đỉnh.
:::

::: check chk:bbr-stefan-wien
1. Nhiệt độ tuyệt đối của một vật đen tăng gấp đôi. Công suất mà nó phát ra tăng bao nhiêu lần? $\lambda_\mathrm{max}$ thay đổi bao nhiêu lần?
2. Một vật phát ra $\qty{1000}{W/m^2}$ như một vật đen. Nhiệt độ của nó là bao nhiêu?
3. Vì sao đỉnh của $B_\nu$ của Mặt Trời không nằm ở $c/(\qty{502}{nm})$?
:::

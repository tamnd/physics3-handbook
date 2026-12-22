---
title: Bức xạ trong một hốc nóng
source: content/Q1-modern-physics/01-problems-of-1900/03-cri-cavity.md
source_hash: "5d850582"
translator: agent
reviewed_by: ""
---

Hãy nhìn vào một lò nung hay một bếp than qua một lỗ nhỏ. Bên trong, các thành lò và các vật phát sáng cùng một màu, và khó nhìn thấy cạnh của các vật. Ánh sáng trong một không gian nóng khép kín không phụ thuộc vào chất làm nên các thành. Mục này áp dụng định lí phân bố đều năng lượng của @sec:cri-equipartition cho ánh sáng đó, và định lí cho một kết quả không chỉ sai mà còn vô hạn.

## Ánh sáng trong một hộp kín

Lấy một hộp kín có các thành ở nhiệt độ $T$. Các thành phát ra ánh sáng và hấp thụ nó, và sau một thời gian ánh sáng trong hộp và các thành ở trạng thái cân bằng. Ánh sáng này là **bức xạ trong hốc**. Năm 1860 Gustav Kirchhoff chứng minh từ định luật thứ hai của nhiệt động lực học rằng màu của nó và năng lượng của nó trên một đơn vị thể tích chỉ phụ thuộc vào $T$, không phụ thuộc vào chất liệu hay hình dạng của các thành. Nếu chúng phụ thuộc vào các thành, hai hốc ở cùng nhiệt độ, nối với nhau qua một bộ lọc, có thể chuyển năng lượng từ hốc này sang hốc kia mà không cần công, và định luật thứ hai cấm điều đó. Vậy bức xạ trong hốc là một tính chất của riêng ánh sáng và nhiệt độ, và một lí thuyết về ánh sáng và nhiệt phải tiên đoán được nó.

Một lỗ nhỏ trên thành cho một mẫu của bức xạ đi ra mà không làm nó thay đổi nhiều. Lò nung ở đoạn mở đầu là một hốc như vậy, và @fig:cri-opening cho thấy ánh sáng của những vật nóng gần giống nó.

## Sóng dừng trong một hộp

Để áp dụng sự phân bố đều năng lượng, ta đếm các cách mà trường trong hộp có thể chuyển động. Trường trong một hộp kín có thành dẫn điện là một tổng các sóng dừng, các mode chuẩn của hộp, giống như một sợi dây cố định ở hai đầu là một tổng các hoạ âm của nó (M2). @fig:cri-cavity-waves cho thấy ba mode đầu tiên dọc theo một cạnh của hộp.

::: figure fig:cri-cavity-waves {fig=q1-01-cavity-waves width=0.8}
Ba sóng dừng đầu tiên giữa hai thành dẫn điện cách nhau một khoảng $L$. Điện trường dọc theo các thành bằng không ở đó, nên một số nguyên $n$ nửa bước sóng vừa khít giữa chúng: $\lambda = 2L/n$.
:::

Trong một hình lập phương cạnh $L$, một mode có một số nguyên nửa bước sóng dọc theo mỗi cạnh. Vectơ sóng của nó có các thành phần

$$
k_x = \frac{n_x\pi}{L}, \qquad k_y = \frac{n_y\pi}{L}, \qquad k_z = \frac{n_z\pi}{L},
$$ {#eq:cri-mode-k}

với $n_x$, $n_y$, $n_z$ là các số nguyên dương. Tần số của mode là $\nu = ck/(2\pi)$, trong đó $k = \sqrt{k_x^2 + k_y^2 + k_z^2}$. Mỗi bộ ba số cho hai mode, vì ánh sáng có hai phương phân cực độc lập vuông góc với $\boldsymbol{k}$.

::: derivation der:cri-mode-count (Đếm các mode)
Vẽ mỗi mode là một điểm $(k_x, k_y, k_z)$ trong một không gian các vectơ sóng, @fig:cri-k-space. Các điểm nằm trên một mạng lập phương với khoảng cách $\pi/L$ trong góc phần tám mà cả ba thành phần đều dương. Mỗi điểm chiếm một thể tích $(\pi/L)^3$ của không gian đó.

Các mode có tần số dưới $\nu$ là các điểm nằm trong hình cầu bán kính $K = 2\pi\nu/c$. Khi $K$ lớn hơn nhiều so với $\pi/L$, số của chúng bằng thể tích của một phần tám hình cầu chia cho thể tích ứng với mỗi điểm, nhân 2 cho hai phương phân cực:

$$
N(\nu) = 2 \times \frac{1}{8}\,\frac{4\pi K^3/3}{(\pi/L)^3} = \frac{VK^3}{3\pi^2} = \frac{8\pi V\nu^3}{3c^3},
$$ {#eq:cri-mode-number}

trong đó $V = L^3$ là thể tích của hộp. Số mode trên một đơn vị thể tích, trên một đơn vị tần số, là đạo hàm của $N/V$:

$$
g(\nu) = \frac{1}{V}\frac{\mathrm{d}N}{\mathrm{d}\nu} = \frac{8\pi\nu^2}{c^3}.
$$ {#eq:cri-mode-density}
:::

Hàm $g(\nu)$ của @eq:cri-mode-density là **mật độ mode**. Nó không phụ thuộc vào $L$: một hộp rộng gấp đôi có số mode gấp tám lần trong mỗi khoảng tần số, và thể tích gấp tám lần. Một hộp có bất kì hình dạng nào khác cũng cho cùng $g(\nu)$ khi nó lớn so với bước sóng. Mật độ tăng theo $\nu^2$, vì lớp vỏ của hình cầu bán kính $K$ tăng theo $K^2$.

::: figure fig:cri-k-space {fig=q1-01-k-space width=0.8 interactive=cavity-modes}
Các mode của một hình lập phương là các điểm của một mạng trong không gian các vectơ sóng, ở đây là lát cắt $k_z = \pi/L$. Các mode có tần số dưới $\nu$ nằm trong hình cầu bán kính $K = 2\pi\nu/c$. Lớp vỏ tô đậm chứa các mode giữa $\nu$ và $\nu + \mathrm{d}\nu$, và thể tích của nó tăng theo $K^2$.
:::

@eq:cri-mode-number thay một phép đếm điểm bằng một thể tích. @fig:cri-mode-count kiểm tra nó bằng cách đếm các điểm bằng máy tính. Với $R = KL/\pi = 5$ số đếm được bằng $0{,}58$ lần công thức, vì thiếu các điểm trên các mặt của góc phần tám. Với $R = 40$ nó bằng $0{,}94$, và sai số giảm theo $1/R$. Với ánh sáng nhìn thấy trong một hộp $\qty{1}{cm}$, $R$ vào khoảng $40\,000$.

::: figure fig:cri-mode-count {fig=q1-01-mode-count width=0.8}
Số điểm mạng có $n_x, n_y, n_z \ge 1$ và $n_x^2 + n_y^2 + n_z^2 \le R^2$ (các chấm), đếm bằng máy tính, và thể tích $\pi R^3/6$ của một phần tám hình cầu (đường liền). Tỉ số bằng $0{,}58$ ở $R = 5$ và $0{,}94$ ở $R = 40$.
:::

::: example ex:cri-modes-green (Có bao nhiêu mode của ánh sáng lục?)
Một hộp $\qty{1}{cm^3}$ có bao nhiêu mode với bước sóng giữa $\qty{500}{nm}$ và $\qty{501}{nm}$?

Với $\nu = c/\lambda$, @eq:cri-mode-number cho số mode có bước sóng dưới $\lambda$ là $N = 8\pi V/(3\lambda^3)$. Khi đó

$$
\Delta N = \frac{8\pi V}{3}\left(\frac{1}{\lambda_1^3} - \frac{1}{\lambda_2^3}\right) = \frac{8\pi \times \qty{1e-6}{m^3}}{3}\left(\frac{1}{(\qty{500e-9}{m})^3} - \frac{1}{(\qty{501e-9}{m})^3}\right) = 4.0 \times 10^{11}.
$$

Một hộp cỡ một viên đường có bốn trăm tỉ mode trong một dải ánh sáng lục rộng một nanômét.
:::

## Định luật Rayleigh-Jeans

Mỗi mode là một trường dao động như một dao động tử điều hoà. Năng lượng của nó có hai số hạng bậc hai, một theo điện trường và một theo từ trường, giống như động năng và thế năng của một vật nặng gắn vào lò xo. Nếu bức xạ cân bằng với các thành, định lí phân bố đều năng lượng cho mỗi mode một năng lượng trung bình $2 \times \frac{1}{2}k_\mathrm{B}T = k_\mathrm{B}T$. Nhân với mật độ mode, ta được năng lượng trên một đơn vị thể tích, trên một đơn vị tần số,

$$
u_\nu = \frac{8\pi\nu^2}{c^3}\,k_\mathrm{B}T.
$$ {#eq:cri-rayleigh-jeans}

Đây là **định luật Rayleigh-Jeans**. Lord Rayleigh tìm ra dạng của nó năm 1900 [@rayleigh1900], và James Jeans sửa thừa số hằng số của nó năm 1905 [@jeans1905]. Nó suy ra từ hai kết quả của vật lí cổ điển mà không có hằng số tự do nào: các mode của các phương trình Maxwell và định lí phân bố đều năng lượng.

::: law law:cri-rayleigh-jeans (Định luật Rayleigh-Jeans) {evidence=xp:cri-firas lean="none: a classical prediction that holds only when the frequency is low enough; the volume compares it with data, and Planck's law replaces it in Chapter 3"}
Vật lí cổ điển tiên đoán rằng bức xạ trong hốc ở trạng thái cân bằng tại nhiệt độ $T$ có năng lượng $u_\nu\,\mathrm{d}\nu = (8\pi\nu^2/c^3)\,k_\mathrm{B}T\,\mathrm{d}\nu$ trên một đơn vị thể tích giữa các tần số $\nu$ và $\nu + \mathrm{d}\nu$. Các phép đo chỉ khớp với nó trong giới hạn tần số thấp, với bức xạ ở $\qty{2.7}{K}$ là dưới vài gigahéc. Ở các tần số cao hơn tiên đoán quá lớn, và sai số tăng theo tần số.
:::

Ánh sáng đi ra từ một lỗ nhỏ mang mật độ năng lượng $u_\nu$ với tốc độ $c$, trải ra mọi hướng. Chương 3 cho thấy công suất trên một đơn vị diện tích của lỗ, trên một đơn vị tần số, trên một đơn vị góc khối, là $B_\nu = cu_\nu/(4\pi)$. Với định luật Rayleigh-Jeans

$$
B_\nu = \frac{2\nu^2 k_\mathrm{B}T}{c^2}.
$$ {#eq:cri-rj-radiance}

## Một phép thử bằng bầu trời

Bức xạ trong hốc được đo tốt nhất không nằm trong một lò nung. Cả vũ trụ chứa đầy bức xạ còn lại từ thời nó nóng và đặc, bức xạ phông vi sóng vũ trụ. Thiết bị FIRAS trên vệ tinh COBE đo phổ của nó từ 1989 đến 1990, so với một hốc có nhiệt độ đã biết đặt trên vệ tinh.

::: experiment xp:cri-firas (Phổ của bức xạ phông vi sóng vũ trụ)
FIRAS đo độ chói $B_\nu$ của bầu trời ở 43 tần số từ $\qty{68}{GHz}$ đến $\qty{640}{GHz}$, sau khi trừ đi ánh sáng của thiên hà của chúng ta [@fixsen1996]. Phép đo khớp với bức xạ trong hốc ở một nhiệt độ duy nhất, $T = \qty{2.72548(57)}{K}$ [@fixsen2009], tốt đến mức các độ lệch nhỏ hơn 50 phần triệu của độ chói cực đại [@fixsen1996]. Tệp `data/Q1/cobe-firas/extract/firas-monopole.csv` ghi tần số dưới dạng số sóng $1/\lambda$ theo $\mathrm{cm^{-1}}$, nên $\nu = c/\lambda$, và $B_\nu$ theo $\mathrm{MJy/sr}$, trong đó $1\ \mathrm{MJy} = \qty{1e-20}{W/(m^2 Hz)}$.
:::

@fig:cri-firas vẽ định luật Rayleigh-Jeans ở $\qty{2.725}{K}$ chồng lên các điểm của FIRAS.

::: figure fig:cri-firas {fig=q1-01-firas width=1 interactive=rayleigh-jeans}
Phổ của bức xạ phông vi sóng vũ trụ do FIRAS đo (các điểm; các thanh sai số nhỏ hơn các chấm) [@fixsen1996] và định luật Rayleigh-Jeans, @eq:cri-rj-radiance, ở cùng nhiệt độ (đường cong). Định luật quá lớn ở mọi tần số mà FIRAS đo, và sai số tăng theo tần số.
:::

::: example ex:cri-firas-low (Điểm thấp nhất của FIRAS)
Tần số thấp nhất của FIRAS là $1/\lambda = \qty{2.27}{cm^{-1}}$, ở đó độ chói đo được là $200{,}7\ \mathrm{MJy/sr}$. Hãy so sánh nó với định luật Rayleigh-Jeans ở $T = \qty{2.725}{K}$.

Tần số là $\nu = c/\lambda = \const{c} \times \qty{227}{m^{-1}} = \qty{6.805e10}{Hz}$. Khi đó

$$
B_\nu = \frac{2\nu^2 k_\mathrm{B}T}{c^2} = \frac{2 \times (\qty{6.805e10}{Hz})^2 \times \const{k_B} \times \qty{2.725}{K}}{(\const{c})^2} = \qty{3.88e-18}{W/(m^2 Hz sr)},
$$

tức là $388\ \mathrm{MJy/sr}$, gấp 1,93 lần giá trị đo được. Ở đỉnh của phổ, $\qty{5.45}{cm^{-1}}$, định luật cho gấp 5,8 lần giá trị đo được, và ở $\qty{9.98}{cm^{-1}}$ nó cho gấp 37 lần.
:::

Tỉ số giảm dần về 1 khi tần số giảm. Các kính thiên văn vô tuyến ở tần số thấp hơn, vài gigahéc, thấy độ chói của bức xạ phông gần với định luật Rayleigh-Jeans. Định luật đúng trong giới hạn tần số thấp và sai ở mọi chỗ khác, và sai số có một hướng rõ ràng: các mode tần số cao giữ năng lượng ít hơn $k_\mathrm{B}T$ rất nhiều. Đó là kiểu của phân tử hiđrô trong @fig:cri-hydrogen: một chuyển động tần số cao ở nhiệt độ thấp không nhận phần của nó.

## Thảm hoạ tử ngoại

Định luật Rayleigh-Jeans có một lỗi tệ hơn một thừa số sai. Hãy cộng năng lượng của tất cả các mode:

$$
\frac{U}{V} = \int_0^\infty u_\nu\,\mathrm{d}\nu = \frac{8\pi k_\mathrm{B}T}{c^3}\int_0^\infty \nu^2\,\mathrm{d}\nu.
$$ {#eq:cri-uv-catastrophe}

Tích phân không có giá trị hữu hạn. Hộp có các mode ở mọi tần số, không có giới hạn, và sự phân bố đều năng lượng cho mỗi mode $k_\mathrm{B}T$. Vậy lí thuyết tiên đoán rằng một hốc ở bất kì nhiệt độ nào cũng chứa một năng lượng vô hạn, gần như toàn bộ ở các tần số cao, trong vùng tử ngoại và xa hơn. Paul Ehrenfest gọi điều này là **thảm hoạ tử ngoại** năm 1911. Cái tên đến từ các tần số cao, nơi năng lượng dồn về; lỗi nằm ở mọi phần của phổ, @fig:cri-catastrophe.

::: figure fig:cri-catastrophe {fig=q1-01-catastrophe width=0.8}
Định luật Rayleigh-Jeans trên một đơn vị bước sóng, $u_\lambda = 8\pi k_\mathrm{B}T/\lambda^4$, cho một hốc ở $\qty{1500}{K}$. Diện tích dưới đường cong từ một bước sóng $\lambda_0$ bất kì đến vô cùng là hữu hạn, nhưng nó tăng theo $1/\lambda_0^3$, và tổng là vô hạn.
:::

::: example ex:cri-oven (Năng lượng trong một lò)
Một lò có thể tích bên trong $\qty{1}{L}$ ở $\qty{500}{K}$. Hãy tìm năng lượng của bức xạ trong lò ở các bước sóng dài hơn $\qty{1}{\mu m}$, theo định luật Rayleigh-Jeans.

Trên một đơn vị bước sóng, $u_\lambda = 8\pi k_\mathrm{B}T/\lambda^4$, vì $|\mathrm{d}\nu| = c\,\mathrm{d}\lambda/\lambda^2$. Năng lượng ở các bước sóng dài hơn $\lambda_0$ là

$$
U = V\int_{\lambda_0}^{\infty} \frac{8\pi k_\mathrm{B}T}{\lambda^4}\,\mathrm{d}\lambda = \frac{8\pi k_\mathrm{B}TV}{3\lambda_0^3} = \frac{8\pi \times \const{k_B} \times \qty{500}{K} \times \qty{1e-3}{m^3}}{3 \times (\qty{1e-6}{m})^3} = \qty{5.8e-5}{J}.
$$

Với $\lambda_0 = \qty{100}{nm}$ nó bằng $\qty{0.058}{J}$, lớn hơn một nghìn lần, và với $\lambda_0 \to 0$ nó là vô hạn. Chương 3 cho thấy năng lượng đo được của mọi bước sóng là $aT^4V$ với $a = \qty{7.566e-16}{J/(m^3 K^4)}$, ở đây bằng $\qty{4.7e-8}{J}$. Ngay cả phần của tiên đoán ứng với bước sóng trên $\qty{1}{\mu m}$ cũng lớn gấp 1200 lần.
:::

Không có thay đổi nào của các thành có thể cứu kết quả này, vì bức xạ trong hốc không phụ thuộc vào các thành. Không có cách đếm mode nào tốt hơn có thể cứu nó, vì phép đếm là chính xác với một hộp lớn. Định lí phân bố đều năng lượng thất bại ở đây như nó đã thất bại với phân tử hiđrô, và Chương 3 cho thấy một giả thiết mới chữa được cả hai.

::: check chk:cri-cavity
1. Số mode trong một hộp giữa $\nu$ và $\nu + \mathrm{d}\nu$ thay đổi bao nhiêu lần khi tần số tăng gấp đôi?
2. Vì sao kết quả của @eq:cri-rayleigh-jeans không thể phụ thuộc vào các thành của hộp?
3. Định luật Rayleigh-Jeans mô tả tốt nhất phần nào của phổ bức xạ phông vi sóng vũ trụ?
:::

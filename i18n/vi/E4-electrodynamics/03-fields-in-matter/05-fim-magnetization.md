---
title: Độ từ hoá và H
source: content/E4-electrodynamics/03-fields-in-matter/05-fim-magnetization.md
source_hash: "9168af96"
translator: agent
reviewed_by: ""
---

E1 đã mô tả một chất bị từ hoá bằng độ từ hoá $\mathbf{M}$ của nó, tức mômen từ trên một đơn vị thể tích (@eq:mmt-magnetization). E1 đã tìm dòng điện liên kết $K_\mathrm{b} = M$ trên mặt bên của một thanh bị từ hoá đều (@eq:mmt-bound-current), và định nghĩa $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}$, mà tích phân đường chỉ đếm dòng điện tự do (@eq:mmt-ampere-h). Mục này đi theo phần thứ nhất của chương từng bước một. Mục này cho $\mathbf{M}$ thay đổi, viết các định luật tại từng điểm, tìm các điều kiện ở một mặt phân cách, và kết thúc bằng phần chu trình của một chất sắt từ mà trên đó một nam châm vĩnh cửu làm việc.

## Dòng điện liên kết của một độ từ hoá bất kì

E1 đã tìm ra rằng dòng điện liên kết qua một mặt bất kì bằng tích phân đường của $\mathbf{M}$ theo biên của mặt, $I_\mathrm{b} = \oint\mathbf{M}\cdot\mathrm{d}\boldsymbol{\ell}$ (@eq:mmt-bound-loop). Hãy áp dụng nó cho hai hình nhỏ, như @sec:fim-displacement đã áp dụng định luật Gauss cho một hộp dẹt.

::: derivation der:fim-bound-current (Các dòng điện liên kết của một độ từ hoá bất kì)
Lấy một vòng phẳng nhỏ diện tích $\mathrm{d}A$, pháp tuyến $\hat{\mathbf{u}}$, nằm bên trong vật. Theo định lí Stokes (math3:N2), tích phân đường của $\mathbf{M}$ theo vòng bằng $(\nabla\times\mathbf{M})\cdot\hat{\mathbf{u}}\,\mathrm{d}A$, và đó là dòng điện liên kết qua vòng. Một mật độ dòng điện $\mathbf{J}_\mathrm{b}$ cho dòng điện $\mathbf{J}_\mathrm{b}\cdot\hat{\mathbf{u}}\,\mathrm{d}A$ qua vòng, với mọi $\hat{\mathbf{u}}$. Tiếp theo, lấy một vòng mảnh vắt ngang mặt của vật, với hai cạnh dài $\ell$, một ở trong và một ở ngoài, dọc theo hướng $\hat{\mathbf{t}}$ trên mặt. Tích phân đường của nó bằng $\mathbf{M}\cdot\hat{\mathbf{t}}\,\ell$, lấy từ cạnh bên trong, vì $\mathbf{M} = 0$ ở bên ngoài. Vòng không bao diện tích nào, nên dòng điện này phải chạy thành một lớp trên mặt. Với $\hat{\mathbf{n}}$ là pháp tuyến hướng ra ngoài, hai kết quả là
$$ \mathbf{J}_\mathrm{b} = \nabla\times\mathbf{M} , \qquad \mathbf{K}_\mathrm{b} = \mathbf{M}\times\hat{\mathbf{n}} . $$ {#eq:fim-bound-current}
Từ trường của vật là từ trường của các dòng điện này, theo định luật Biot và Savart.
:::

Số hạng mặt là kết quả của E1 cho mọi hình dạng. Với thanh, $\mathbf{M}$ dọc theo trục và $\hat{\mathbf{n}}$ hướng ra khỏi mặt bên, nên $\mathbf{K}_\mathrm{b}$ chạy quanh thanh với độ lớn $M$. Trên hai mặt đáy, $\mathbf{M}$ dọc theo $\hat{\mathbf{n}}$, và không có dòng điện nào chạy ở đó. Số hạng khối là điều mới. Ở nơi $\mathbf{M}$ tăng theo phương vuông góc với chính hướng của nó, các vòng nhỏ của những nguyên tử cạnh nhau không triệt tiêu nhau, và một dòng điện tổng cộng chạy giữa chúng (@fig:fim-bound-current). Dòng điện liên kết toàn phần qua một tiết diện bất kì của vật bằng không. Tích phân đường của $\mathbf{M}$ theo một vòng nằm ngoài vật bằng không, nên dòng nào chạy theo một chiều bên trong thì cũng chạy ngược trở lại.

::: figure fig:fim-bound-current {fig=e4-03-bound-current width=1}
Một tấm bị từ hoá hướng ra khỏi trang, với $\mathbf{M}$ tăng dần từ trái sang phải, vẽ thành các hàng vòng dòng điện nhỏ mang dòng điện lớn dần về phía phải. (a) Ở chỗ hai vòng tiếp xúc, vòng bên phải mang dòng lớn hơn, nên một dòng điện tổng cộng chạy xuống dọc theo ranh giới giữa chúng: đó là dòng điện khối $\mathbf{J}_\mathrm{b} = \nabla\times\mathbf{M}$. (b) Dòng điện liên kết của cả tấm: chạy xuống trong toàn khối, và chạy lên dọc theo mép phải dưới dạng dòng điện mặt $\mathbf{K}_\mathrm{b} = \mathbf{M}\times\hat{\mathbf{n}}$, không có dòng nào trên mép trái, nơi $\mathbf{M} = 0$.
:::

## Các định luật cho H

Định luật Ampère tại một điểm, $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$, đúng với mọi dòng điện. Phần liên kết là $\nabla\times\mathbf{M}$, nên nó chuyển sang vế trái, như điện tích liên kết đã làm với $\mathbf{D}$:
$$ \nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} , \qquad \nabla\cdot\mathbf{H} = -\nabla\cdot\mathbf{M} . $$ {#eq:fim-laws-h}
Định luật thứ hai suy ra từ $\nabla\cdot\mathbf{B} = 0$. Nó nói rằng $\mathbf{H}$ có nguồn ở nơi $\mathbf{M}$ bắt đầu hay kết thúc, với mật độ điện tích từ $\rho_\mathrm{m} = -\nabla\cdot\mathbf{M}$ trong khối và $\sigma_\mathrm{m} = \mathbf{M}\cdot\hat{\mathbf{n}}$ trên mặt. Đây là các điện tích liên kết của @eq:fim-bound khi thay $\mathbf{P}$ bằng $\mathbf{M}$, và chúng không phải là điện tích thuộc bất kì loại nào. Chưa ai từng tìm thấy điện tích từ, và các nguồn của $\mathbf{H}$ chỉ là một cách đếm các đầu mút của $\mathbf{M}$.

Khi không có dòng điện tự do, $\nabla\times\mathbf{H} = 0$ và $\mathbf{H} = -\nabla\psi$ với một thế vô hướng $\psi$. Khi đó bài toán tìm $\mathbf{H}$ trong một nam châm là bài toán tìm $\varepsilon_0\mathbf{E}$ trong một electret có cùng hình dạng, với $\sigma_\mathrm{m}$ thay cho $\sigma_\mathrm{b}$. Mọi kết quả của @sec:fim-polarization đều chuyển sang được. Một quả cầu bị từ hoá đều có $\mathbf{H} = -\mathbf{M}/3$ bên trong, và mục sau xây dựng trên kết quả này. Hai bức tranh, dòng điện liên kết cho $\mathbf{B}$ và điện tích từ cho $\mathbf{H}$, cho cùng một từ trường bên ngoài vật.

Hai bức tranh khác nhau ở bên trong. Trong một nam châm thẳng, $\mathbf{B}$ là từ trường của một ống dây ngắn gồm dòng điện liên kết, và nó hướng dọc theo $\mathbf{M}$. Trường $\mathbf{H}$ chạy từ mặt bắc, nơi $\sigma_\mathrm{m} = +M$, tới mặt nam, và bên trong nó hướng ngược chiều $\mathbf{M}$ (@fig:mmt-bhm). Các đường sức của $\mathbf{B}$ tự khép kín, còn các đường của $\mathbf{H}$ bắt đầu và kết thúc trên hai mặt.

Các lỗ của @sec:fim-linear cho biết một đầu dò sẽ đọc được trường nào trong hai trường đó bên trong một nam châm. Trong một lỗ mảnh hình kim dọc theo $\mathbf{M}$, các thành lỗ không mang $\sigma_\mathrm{m}$, $H_\parallel$ liên tục, và từ trường trong lỗ là $\mu_0\mathbf{H}$ của chất. Trong một khe phẳng mỏng vuông góc với $\mathbf{M}$, $B_\perp$ liên tục, và từ trường trong khe là $\mathbf{B}$. Trong một nam châm thẳng, hai trường này hướng ngược chiều nhau.

## Các điều kiện ở một mặt phân cách từ

Ở nơi hai chất tiếp giáp nhau, hộp dẹt và vòng mảnh của @der:fim-boundary cho các điều kiện của $\mathbf{B}$ và $\mathbf{H}$ (@fig:fim-magnetic-surface). Với $\hat{\mathbf{n}}$ là pháp tuyến hướng từ chất 1 sang chất 2, và $\mathbf{K}_\mathrm{f}$ là dòng điện tự do trên một đơn vị chiều dài trên mặt,
$$ B_{2\perp} = B_{1\perp} , \qquad \hat{\mathbf{n}}\times(\mathbf{H}_2 - \mathbf{H}_1) = \mathbf{K}_\mathrm{f} . $$ {#eq:fim-magnetic-boundary}
Thông lượng của $\mathbf{B}$ qua hộp dẹt bằng không, nên $B_\perp$ không nhảy. Tích phân đường của $\mathbf{H}$ theo vòng chỉ đếm dòng điện tự do đi qua vòng, nên $H_\parallel$ chỉ nhảy ở một lớp dòng điện tự do. Trong phần lớn các bài toán không có lớp nào như thế, và $H_\parallel$ cũng liên tục.

Đây là các điều kiện của @eq:fim-boundary với vai trò của hai trường đổi chỗ cho nhau: $\mathbf{B}$ đóng vai $\mathbf{D}$, và $\mathbf{H}$ đóng vai $\mathbf{E}$. Với hai chất tuyến tính có $\mathbf{B} = \mu_0\mu_r\mathbf{H}$ và không có dòng điện tự do trên mặt phân cách, các đường sức gãy khúc theo định luật của @eq:fim-refraction,
$$ \frac{\tan\theta_2}{\tan\theta_1} = \frac{\mu_{r2}}{\mu_{r1}} , $$ {#eq:fim-magnetic-refraction}
với mỗi góc đo từ pháp tuyến.

::: figure fig:fim-magnetic-surface {fig=e4-03-magnetic-surface width=1}
Mặt phân cách giữa một miếng sắt có $\mu_r = 1000$ (bên dưới) và không khí (bên trên). (a) Một hộp dẹt vắt ngang mặt phân cách: thông lượng của $\mathbf{B}$ qua nó bằng không, nên $B_\perp$ như nhau ở hai phía. Một vòng mảnh vắt ngang mặt phân cách: khi không có dòng điện tự do trên mặt, $H_\parallel$ như nhau ở hai phía. (b) Một đường sức của $\mathbf{B}$ chạy trong sắt, hợp với pháp tuyến góc $85°$, đi ra không khí với góc $0{,}65°$, gần như dọc theo pháp tuyến. Từ trường trong không khí bằng $\qty{0.087}{T}$, chính là thành phần pháp tuyến của $\qty{1.0}{T}$ trong sắt.
:::

::: example ex:fim-iron-surface (Từ trường đi ra khỏi sắt)
Trong một miếng sắt non có $\mu_r = 1000$, từ trường bằng $B = \qty{1.0}{T}$ và hợp với pháp tuyến của mặt sắt góc $85°$, gần như dọc theo mặt. Tìm từ trường ngay bên ngoài, trong không khí, và hướng của nó.

*Ước lượng.* Sắt nhân $H_\parallel$ lên một nghìn lần để được $B_\parallel$, nên ở bên ngoài, nơi $H_\parallel$ như cũ, $B_\parallel$ chỉ bằng một phần nghìn. Thành phần pháp tuyến, cỡ một phần mười tesla, đi qua không đổi. Từ trường bên ngoài phải cỡ \qty{0.1}{T} và gần như vuông góc với mặt sắt.

*Lời giải.* Thành phần pháp tuyến là $B_\perp = \qty{1.0}{T} \times \cos 85° = \qty{0.0872}{T}$ ở cả hai phía. Trong sắt, thành phần dọc theo mặt là $H_\parallel = B\sin 85°/(\mu_0\mu_r) = \qty{793}{A/m}$, và trong không khí nó cũng như vậy, nên $B_\parallel = \mu_0H_\parallel = \qty{9.96e-4}{T}$. Từ trường bên ngoài bằng $\qty{0.0872}{T}$ và hợp với pháp tuyến góc $\arctan(\tan 85°/1000) = 0{,}65°$.

*Kiểm tra.* Các góc tuân theo @eq:fim-magnetic-refraction: $\tan 0{,}65°/\tan 85° = 0{,}01143/11{,}43 = 1/1000$. Từ trường bên ngoài bằng khoảng một phần mười hai từ trường bên trong, vì phần lớn từ trường chạy dọc theo sắt và không rời khỏi nó.
:::

Từ trường trong không khí gần sắt vuông góc với mặt sắt, như điện trường gần một vật dẫn vuông góc với mặt kim loại. Đó là lí do người chế tạo nam châm điện tạo hình hai đầu lõi sắt để định hình từ trường trong khe. Mặt sắt non gần như là một mặt có $\psi$ không đổi, như mặt một vật dẫn là một mặt có $V$ không đổi. Từ trường bên trong sắt đi theo sắt vòng qua các góc, đó là mạch từ của E1 (@eq:mmt-circuit).

## Môi trường từ tuyến tính

Trong một chất tuyến tính, $\mathbf{M} = \chi_m\mathbf{H}$ và $\mathbf{B} = \mu_0\mu_r\mathbf{H}$, với $\mu_r = 1 + \chi_m$ (@eq:mmt-permeability). Nếu $\chi_m$ như nhau tại mọi điểm, dòng điện liên kết đi theo dòng điện tự do:
$$ \mathbf{J}_\mathrm{b} = \nabla\times(\chi_m\mathbf{H}) = \chi_m\mathbf{J}_\mathrm{f} . $$
Ở nơi không có dòng điện tự do thì trong khối cũng không có dòng điện liên kết, và toàn bộ dòng điện liên kết chạy trên các mặt. Bên trong mỗi chất, $\psi$ thoả mãn phương trình Laplace, và ở mỗi mặt phân cách, $\psi$ và $\mu_r\,\partial\psi/\partial n$ liên tục. Đây là các bài toán của @sec:fim-linear với $\mu_r$ thay cho $\varepsilon_\mathrm{r}$, và quả cầu, hình trụ và hốc chuyển sang được mà không cần tính thêm gì.

Một dây dẫn nằm trong một ống bằng chất tuyến tính cho thấy dòng điện liên kết chạy ở đâu. Một dây thẳng dài mang dòng điện $I = \qty{10}{A}$ dọc theo trục của một ống thép có $\mu_r = 500$, bán kính trong \qty{5}{mm} và bán kính ngoài \qty{10}{mm}. Do đối xứng, $\mathbf{H}$ chạy vòng quanh dây, và @eq:mmt-ampere-h cho $H = I/2\pi s$ ở khoảng cách $s$, cả trong thép lẫn ngoài thép. Trong thép, $B = \mu_0\mu_rH$, bằng \qty{0.20}{T} ở thành trong và \qty{0.10}{T} ở thành ngoài. Bên ngoài ống, $B = \mu_0I/2\pi s$, như thể không có ống. Thép mang một dòng điện liên kết $\chi_mI = \qty{4990}{A}$ dọc theo thành trong, cùng chiều với $I$, và cùng dòng điện ấy chạy ngược lại dọc theo thành ngoài. Bên trong thép, từ trường là từ trường của dòng $\mu_rI$ đặt trên trục.

## Ba loại vật chất từ

E1 đã phân loại các chất theo dấu và độ lớn của $\chi_m$. Một chất nghịch từ có $\chi_m < 0$, khoảng $-10^{-5}$ với nước và đồng, do quỹ đạo của các electron thay đổi trong từ trường. Một chất thuận từ có $\chi_m > 0$, khoảng $10^{-5}$ tới $10^{-3}$, do các nguyên tử có mômen riêng bị từ trường làm quay ngược lại chuyển động nhiệt, theo định luật Curie $\chi_m = C/T$ (@eq:mmt-curie). Với cả hai loại, $\mu_r$ khác 1 chưa tới một phần nghìn, và @eq:fim-magnetic-refraction làm các đường sức gãy chưa tới một phần mười độ. Chúng làm thay đổi từ trường ít đến mức phần lớn các bài toán coi chúng như chân không.

Một chất sắt từ thì hoàn toàn không tuyến tính. $\mathbf{M}$ của nó phụ thuộc vào $\mathbf{H}$ và vào những gì nó đã trải qua trước đó, và nó có thể giữ $\mathbf{M}$ khi không có từ trường, tới giá trị bão hoà $M_\mathrm{s}$. E1 đã vẽ chu trình $B$ theo $H$ của nó, với cảm ứng từ dư $B_\mathrm{r}$ tại $H = 0$ và lực kháng từ ở chỗ $B = 0$ (@sec:mmt-ferro). Một vật liệu từ mềm như thép làm lõi máy biến áp có chu trình hẹp, và trong các từ trường dưới mức bão hoà, nó xử sự như một chất tuyến tính có $\mu_r$ lớn.

## Góc phần tư thứ hai

Một nam châm vĩnh cửu không có dòng điện nào quanh nó làm việc ở chỗ $\mathbf{H}$ ngược chiều $\mathbf{M}$, trong góc phần tư thứ hai của chu trình. Với một vật liệu từ cứng, vẽ hai chu trình sẽ có ích (@fig:fim-second-quadrant). Chu trình $\mu_0M$ theo $H$ cho thấy vật liệu giữ được gì. Chu trình $B = \mu_0(H + M)$ theo $H$ cho thấy từ trường mà nam châm tạo ra.

Một nam châm tốt làm từ neodymi, sắt và bo giữ độ từ hoá gần như không đổi trong một từ trường ngược tới khoảng \qty{1e6}{A/m}. Chu trình $\mu_0M$ của nó nằm ngang suốt góc phần tư thứ hai, ở $B_\mathrm{r} = \qty{1.3}{T}$. Khi đó đường $B$ là đường thẳng, với độ dốc $\mu_0$, và nó tới $B = 0$ tại $H = -B_\mathrm{r}/\mu_0$. Một nam châm thật có độ dốc lớn hơn một chút, vì các mômen của nó quay một chút trong từ trường ngược. Đường đó là
$$ B = B_\mathrm{r} + \mu_0\mu_\text{rec}H , $$ {#eq:fim-recoil}
với độ từ thẩm hồi phục $\mu_\text{rec}$ khoảng 1,05 cho vật liệu này [@coey2010]. Đường $B$ cắt không tại $H_\mathrm{cB} = B_\mathrm{r}/\mu_0\mu_\text{rec} = \qty{9.85e5}{A/m}$. Vượt quá chỗ gập của chu trình $M$, ở lực kháng từ nội tại $H_\mathrm{cJ}$, độ từ hoá đảo chiều và nam châm hỏng. Với các loại thông dụng, $H_\mathrm{cJ}$ khoảng 1 tới \qty{2e6}{A/m}, và nó giảm khi nam châm ấm lên.

::: figure fig:fim-second-quadrant {fig=e4-03-second-quadrant width=1}
Góc phần tư thứ hai của các chu trình của một nam châm neodymi, sắt và bo có $B_\mathrm{r} = \qty{1.3}{T}$. Chu trình $\mu_0M$ (màu nhấn) gần như nằm ngang cho tới chỗ gập gần $H_\mathrm{cJ}$, nơi nó tụt xuống. Đường $B$ (màu mực) giảm với độ dốc $\mu_0\mu_\text{rec}$, $\mu_\text{rec} = 1{,}05$, từ $B_\mathrm{r}$ tại $H = 0$ xuống không tại $H_\mathrm{cB} = \qty{-9.85e5}{A/m}$. Tích $|BH|$ lớn nhất ở điểm giữa của đường, tại $B = \qty{0.65}{T}$, nơi nó bằng $\qty{320}{kJ/m^3}$.
:::

Trên đường của @eq:fim-recoil, tích $|BH|$ lớn nhất ở điểm giữa, nơi $B = B_\mathrm{r}/2 = \qty{0.65}{T}$ và $H = \qty{-4.93e5}{A/m}$. Ở đó $|BH| = \qty{320}{kJ/m^3}$, chính là $(BH)_\text{max}$ mà E1 gọi là chỉ số chất lượng của một vật liệu làm nam châm. Một nam châm cụ thể nằm ở đâu trên đường này phụ thuộc vào hình dạng của nó, không phụ thuộc vào vật liệu, và mục sau tìm vị trí đó.

::: check chk:fim-magnetization
1. Một hình trụ dài bán kính $a$ có độ từ hoá $\mathbf{M} = k s\,\hat{\boldsymbol{\phi}}$, trong đó $s$ là khoảng cách tới trục. Tìm $\mathbf{J}_\mathrm{b}$ và $\mathbf{K}_\mathrm{b}$, và chứng minh rằng dòng điện toàn phần dọc theo hình trụ bằng không.
2. Một từ trường \qty{0.50}{T} trong không khí gặp mặt phẳng của một khối sắt có $\mu_r = 2000$, hợp với pháp tuyến góc $30°$. Tìm góc của từ trường trong sắt.
3. Các điện tích từ $\sigma_\mathrm{m}$ của một thanh bị từ hoá đều nằm ở đâu? $\mathbf{H}$ ở tâm thanh hướng về phía nào?
:::

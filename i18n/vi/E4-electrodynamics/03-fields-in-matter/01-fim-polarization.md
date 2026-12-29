---
title: Sự phân cực và điện tích liên kết
source: content/E4-electrodynamics/03-fields-in-matter/01-fim-polarization.md
source_hash: "c1cb5fc3"
translator: agent
reviewed_by: ""
---

E1 đã mô tả một chất bị phân cực bằng vectơ phân cực điện môi $\mathbf{P}$ của nó, tức mômen lưỡng cực trên một đơn vị thể tích, và đã tìm điện tích liên kết $\sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}}$ trên mặt của một tấm bị phân cực đều (@eq:cap-bound). Mục này cho $\mathbf{P}$ thay đổi từ điểm này sang điểm khác, nên điện tích liên kết có thể nằm cả bên trong vật lẫn trên các mặt của nó. Sau đó mục này tìm trường của một quả cầu bị phân cực đều, cả bên trong lẫn bên ngoài, và gặp những chất vẫn bị phân cực khi hoàn toàn không có điện trường.

## Thế của một vật bị phân cực

Một thể tích nhỏ $\mathrm{d}V'$ tại $\mathbf{r}'$ chứa mômen lưỡng cực $\mathbf{P}\,\mathrm{d}V'$. Thế của nó tại $\mathbf{r}$ là thế của một lưỡng cực (@eq:mpl-dipole-potential), và thế của cả vật là tổng của tất cả các thế ấy.

::: derivation der:fim-bound-charge (Các điện tích liên kết của một sự phân cực bất kì)
Với $\mathbf{R} = \mathbf{r} - \mathbf{r}'$, thế của vật là
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\int_\mathcal{V} \frac{\mathbf{P}(\mathbf{r}')\cdot\mathbf{R}}{R^3}\,\mathrm{d}V' . $$
Gradien của $1/R$ theo $\mathbf{r}'$ bằng $\mathbf{R}/R^3$. Vậy biểu thức dưới dấu tích phân là $\mathbf{P}\cdot\nabla'(1/R)$, bằng $\nabla'\cdot(\mathbf{P}/R) - (\nabla'\cdot\mathbf{P})/R$. Định lí divergence biến số hạng thứ nhất thành một tích phân trên mặt $S$ của vật, với $\hat{\mathbf{n}}$ là pháp tuyến hướng ra ngoài của mặt:
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\oint_S \frac{\sigma_\mathrm{b}}{R}\,\mathrm{d}A' + \frac{1}{4\pi\varepsilon_0}\int_\mathcal{V} \frac{\rho_\mathrm{b}}{R}\,\mathrm{d}V' , $$
$$ \sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}} , \qquad \rho_\mathrm{b} = -\nabla\cdot\mathbf{P} . $$ {#eq:fim-bound}
Thế của vật là thế của một điện tích mặt $\sigma_\mathrm{b}$ và một điện tích khối $\rho_\mathrm{b}$.
:::

Số hạng mặt là kết quả của E1, nay cho mọi hình dạng. Số hạng khối là điều mới. Ở nơi $\mathbf{P}$ tăng dọc theo chính hướng của nó, số đầu dương của các lưỡng cực rời một thể tích nhỏ qua một phía nhiều hơn số đi vào qua phía kia. Thể tích ấy còn lại một điện tích âm tổng cộng (@fig:fim-bound). Ở nơi $\mathbf{P}$ đều, $\nabla\cdot\mathbf{P} = 0$ và toàn bộ điện tích liên kết nằm trên mặt. Điện tích liên kết toàn phần của một vật bằng không, vì định lí divergence cho $\oint\mathbf{P}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int\nabla\cdot\mathbf{P}\,\mathrm{d}V$, và hai số hạng triệt tiêu nhau.

::: figure fig:fim-bound {fig=e4-03-bound width=1}
Một tấm có sự phân cực tăng dần từ trái sang phải, vẽ thành các hàng lưỡng cực dài dần về phía phải. (a) Bên trong một hộp nhỏ (nét đứt), số đầu dương rời đi qua mặt phải nhiều hơn số đi vào qua mặt trái, nên hộp còn lại một điện tích âm tổng cộng, $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P}$. (b) Điện tích liên kết của cả tấm: âm trong toàn khối và dương trên mặt phải, không có điện tích trên mặt trái, nơi $\mathbf{P} = 0$; tổng bằng không.
:::

Trường của @eq:fim-bound có phải cũng là trường bên trong chất không? Ở gần một phân tử, trường thật biến đổi dữ dội từ điểm này sang điểm khác trên những khoảng cỡ một phần mười nanômét. Cái mà các phương trình cho là trường ấy lấy trung bình trên một vùng nhỏ so với vật nhưng lớn so với các phân tử, chẳng hạn một hình lập phương cạnh \qty{10}{nm}. Giá trị trung bình này là *trường vĩ mô* $\mathbf{E}$, và trong một chất, $\mathbf{E}$ luôn có nghĩa là trường này. @sec:fim-microscopic quay lại với trường tại một phân tử, vốn không giống trường vĩ mô.

## Quả cầu bị phân cực đều

Một quả cầu bán kính $a$ có $\mathbf{P}$ đều dọc theo $z$ thì không có điện tích khối. Điện tích mặt của nó là $\sigma_\mathrm{b} = P\cos\theta$, dương trên nửa trên và âm trên nửa dưới.

::: derivation der:fim-polarized-sphere (Trường của một quả cầu bị phân cực đều)
Hãy coi quả cầu là hai khối cầu tích điện, một khối có mật độ $+\rho$ và một khối có mật độ $-\rho$, với khối dương dịch đi một đoạn nhỏ $\boldsymbol{\delta}$ dọc theo $\mathbf{P}$, sao cho $\mathbf{P} = \rho\boldsymbol{\delta}$. Bên trong một khối cầu tích điện đều có tâm tại $\mathbf{c}$, định luật Gauss cho điện trường $\rho(\mathbf{r} - \mathbf{c})/(3\varepsilon_0)$. Hai khối chồng lên nhau ở mọi điểm bên trong, và điện trường của chúng cộng lại thành
$$ \mathbf{E}_\text{in} = \frac{\rho(\mathbf{r} - \boldsymbol{\delta})}{3\varepsilon_0} - \frac{\rho\mathbf{r}}{3\varepsilon_0} = -\frac{\mathbf{P}}{3\varepsilon_0} . $$ {#eq:fim-sphere-in}
Bên ngoài, mỗi khối tác dụng như một điện tích điểm $\pm Q$ với $Q = \tfrac43\pi a^3\rho$, hai điện tích cách nhau $\delta$. Đó là một lưỡng cực có mômen
$$ \mathbf{p} = \tfrac43\pi a^3\,\mathbf{P} , $$ {#eq:fim-sphere-out}
và bên ngoài quả cầu, trường của nó là trường lưỡng cực của @eq:mpl-dipole-field, cho tới tận mặt cầu.
:::

Trường bên trong là đều và hướng ngược chiều $\mathbf{P}$, và nó yếu hơn 3 lần so với trường $P/\varepsilon_0$ của một tấm bị phân cực vuông góc với các mặt. Thừa số này ta đã gặp hai lần trước đây. Ở Chương 1, một quả cầu dẫn điện trong điện trường $E_0$ nhận điện tích $3\varepsilon_0E_0\cos\theta$, và các điện tích ấy tạo ra trường $-E_0$ bên trong, triệt tiêu $E_0$ (@eq:bnd-charged-ball). Điện tích đó chính là $P\cos\theta$ của một quả cầu có $P = 3\varepsilon_0E_0$, và @eq:fim-sphere-in cho $-P/3\varepsilon_0 = -E_0$. Ở Chương 2, trường trung bình bên trong mọi quả cầu chứa một lưỡng cực $\mathbf{p}$ là $-\mathbf{p}/(3\varepsilon_0V)$ (@sec:mpl-magnetic). Quả cầu bị phân cực là quy tắc đó với $\mathbf{p}/V = \mathbf{P}$, và ở đây trường bên trong là đều, chứ không chỉ đều khi lấy trung bình.

Vectơ cảm ứng điện $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ bên trong bằng $\tfrac23\mathbf{P}$, cùng chiều $\mathbf{P}$, trong khi $\mathbf{E}$ hướng theo chiều ngược lại (@fig:fim-sphere). Các đường sức của $\mathbf{E}$ bắt đầu trên điện tích liên kết dương của nửa trên và kết thúc trên điện tích âm của nửa dưới, cả bên ngoài lẫn bên trong. Ở đây các đường của $\mathbf{D}$ hoàn toàn không có đầu mút, vì không có điện tích tự do. Chúng chạy thành những vòng kín, đi lên qua quả cầu rồi vòng xuống ở bên ngoài.

::: figure fig:fim-sphere {fig=e4-03-sphere width=1}
Một quả cầu có vectơ phân cực đều $\mathbf{P}$ hướng lên, và điện tích liên kết $P\cos\theta$ của nó, dương trên nửa trên và âm trên nửa dưới. (a) Các đường sức của $\mathbf{E}$: trường lưỡng cực ở bên ngoài, và trường đều $-\mathbf{P}/3\varepsilon_0$ ở bên trong, hướng xuống. (b) Các đường của $\mathbf{D}$: cũng là các đường ấy ở bên ngoài, nơi $\mathbf{D} = \varepsilon_0\mathbf{E}$, và một vectơ đều $\tfrac23\mathbf{P}$ ở bên trong, hướng lên, nên mỗi đường tự khép kín.
:::

::: example ex:fim-sphere (Quả cầu có $P = 1\ \mu\mathrm{C/m^2}$)
Một quả cầu chất dẻo bán kính \qty{1.0}{cm} có vectơ phân cực đều \qty{1.0}{\micro C/m^2} dọc theo $z$. Tìm điện trường bên trong, mômen lưỡng cực, và điện trường ngay bên ngoài ở cực và ở xích đạo.

*Ước lượng.* Điện tích liên kết ở cực là \qty{1}{\micro C/m^2}, và một tấm phẳng mang điện tích ấy sẽ tạo ra $\sigma/2\varepsilon_0 = \qty{5.6e4}{V/m}$ ở mỗi phía. Quả cầu trải điện tích trên một mặt cong, với phần yếu hơn ở gần xích đạo, nên điện trường cỡ vài lần \qty{1e4}{V/m}.

*Lời giải.* Bên trong, $E = P/(3\varepsilon_0) = \qty{1.0e-6}{C/m^2}/(3 \times \qty{8.854e-12}{F/m}) = \qty{3.76e4}{V/m}$, hướng xuống. Mômen là $p = \tfrac43\pi a^3P = 4{,}189 \times \qty{1.0e-6}{m^3} \times \qty{1.0e-6}{C/m^2} = \qty{4.19e-12}{C.m}$. Ngay bên ngoài cực, trường lưỡng cực là $2p/(4\pi\varepsilon_0a^3) = 2P/(3\varepsilon_0) = \qty{7.53e4}{V/m}$, hướng lên. Ngay bên ngoài xích đạo, nó bằng $P/(3\varepsilon_0) = \qty{3.76e4}{V/m}$, hướng xuống.

*Kiểm tra.* Ở cực, điện trường nhảy từ \qty{-3.76e4}{V/m} bên trong lên \qty{+7.53e4}{V/m} bên ngoài, một bước nhảy bằng $P/\varepsilon_0 = \qty{1.13e5}{V/m}$. Đây là $\sigma_\mathrm{b}/\varepsilon_0$ ứng với điện tích $P$ ở cực, đúng bước nhảy mà định luật Gauss đòi hỏi khi đi qua một lớp điện tích. Ở xích đạo $\sigma_\mathrm{b} = 0$, và điện trường không nhảy.
:::

## Những vật vẫn bị phân cực

Trong phần lớn các chất, $\mathbf{P}$ mất đi khi tắt điện trường. Một số chất giữ lại nó. Một chất sắt điện, như bari titanat, có sự phân cực riêng ở dưới một nhiệt độ tới hạn, bằng \qty{0.26}{C/m^2} ở nhiệt độ phòng [@kittel2005]. Một tấm chất này bị phân cực vuông góc với các mặt sẽ tạo ra điện trường $P/\varepsilon_0 = \qty{2.9e10}{V/m}$ bên trong, gấp hàng nghìn lần điện trường đánh thủng mọi chất rắn. Người ta không bao giờ thấy điện trường đó. Các ion từ không khí và các điện tích rò qua tinh thể bám lên các mặt cho đến khi chúng triệt tiêu điện tích liên kết, và một tấm để yên không cho thấy điện trường nào.

Cái có thể thấy là một sự thay đổi. Khi tinh thể ấm lên, sự phân cực của nó giảm, điện tích liên kết giảm theo, và các điện tích phủ trên các mặt giờ trở nên thừa. Các điện cực gắn trên các mặt cho một dòng điện chạy qua cho đến khi cân bằng được lập lại. Đó là hiệu ứng hoả điện, và cảm biến chuyển động của đèn ở cửa ra vào dùng hiệu ứng này. Một tinh thể nhỏ sau một thấu kính bằng chất dẻo ấm lên một phần nhỏ của một kelvin khi một vật ấm đi ngang qua tầm nhìn của nó, và dòng điện được khuếch đại. Một thay đổi chậm không cho thấy gì, vì các mặt có đủ thời gian để cân bằng trở lại.

Một vật giữ một sự phân cực lâu dài hay một điện tích bị bẫy được gọi là electret, phiên bản điện của nam châm vĩnh cửu. Lớp màng trong micrô của một bộ tai nghe rẻ tiền là một electret làm bằng một chất dẻo chứa flo, giữ điện tích bị bẫy trong nhiều năm. Phần thứ hai của chương này gặp trường hợp từ, khi không có gì trong không khí triệt tiêu dòng điện liên kết, và ta thấy được trường của nam châm.

::: check chk:fim-polarization
1. Một tấm dày $d$ nằm giữa $x = 0$ và $x = d$ có $\mathbf{P} = P_0(x/d)\,\hat{\mathbf{x}}$. Tìm $\rho_\mathrm{b}$ và $\sigma_\mathrm{b}$ trên mỗi mặt, và chứng minh rằng tổng bằng không.
2. Một quả cầu có vectơ phân cực đều $\mathbf{P}$. Chứng minh rằng điện trường ngay bên trong và ngay bên ngoài xích đạo bằng nhau.
3. Một hình trụ dài bị phân cực đều dọc theo trục của nó. Điện tích liên kết nằm ở đâu, và điện trường gần giữa hình trụ, xa hai đầu, bằng bao nhiêu?
:::

---
title: "Tia X: cách tạo ra chúng và phổ của chúng"
source: content/Q1-modern-physics/05-compton-effect/01-xry-xrays.md
source_hash: "478b15b2"
translator: agent
reviewed_by: ""
---

Chương 1 đã kể Röntgen tìm ra tia X năm 1895 như thế nào, tại chỗ các tia catốt đập vào thuỷ tinh của ống của ông (@sec:cri-new-rays). Mục này mô tả ống tạo ra tia X ngày nay, và hai phần của phổ của nó: một phổ liên tục kết thúc đột ngột tại một bước sóng ngắn nhất, và các vạch thuộc về kim loại của bia. Bước sóng ngắn nhất cho một cách thứ ba để đo $h$, sau định luật Planck và hiện tượng quang điện.

## Ống tia X

Một **tia X** là bức xạ điện từ có bước sóng từ khoảng $\qty{0.01}{nm}$ đến $\qty{10}{nm}$, ngắn hơn ánh sáng tử ngoại và dài hơn phần lớn các tia gamma. Các photon của nó có năng lượng từ khoảng $\qty{100}{eV}$ đến $\qty{100}{keV}$, gấp một nghìn đến một trăm nghìn lần năng lượng của một photon ánh sáng nhìn thấy. Hai tên gọi chồng lên nhau: một tia X đến từ các electron, còn một tia gamma đến từ một hạt nhân.

Ống của @fig:xry-tube là loại mà William Coolidge chế tạo năm 1913 [@coolidge1913]. Một sợi đốt nóng bằng vonfram, catốt, phát ra electron. Một hiệu điện thế cao $V$, từ khoảng $\qty{20}{kV}$ đến $\qty{150}{kV}$, gia tốc chúng qua chân không tới một khối kim loại, anốt hay bia. Mỗi electron tới nơi với động năng $eV$, dù nó đi theo đường nào, và dừng lại trong kim loại trong vòng vài micrômét. Tia X rời bia theo mọi hướng, và một cửa sổ beri mỏng, chất này hấp thụ ít tia X, cho một chùm tia đi ra.

::: figure fig:xry-tube {fig=q1-05-tube width=1}
Một ống tia X loại của Coolidge, một sơ đồ không theo tỉ lệ. Các electron từ sợi đốt nóng được gia tốc qua hiệu điện thế $V$ và đập vào bia. Tia X rời chỗ mà electron đập vào, và một cửa sổ beri cho chúng đi ra. Phần lớn năng lượng của các electron làm nóng bia, và bia được làm mát.
:::

Phần lớn năng lượng của các electron chỉ làm nóng bia. Ít hơn một phần trăm năng lượng đó rời đi dưới dạng tia X ở các hiệu điện thế của mục này, và tỉ lệ này tăng theo hiệu điện thế và theo số hiệu nguyên tử của bia. Vì vậy bia là một kim loại có nhiệt độ nóng chảy cao, như vonfram hay molypđen, hoặc một kim loại dẫn nhiệt tốt, như đồng, trên một khối được làm mát bằng nước.

::: example ex:xry-electrons (Các electron của một ống 30 kV)
Một ống chạy ở $V = \qty{30}{kV}$. Tìm tốc độ của các electron khi chúng tới bia.

Mỗi electron nhận động năng $K = eV = \qty{30}{keV}$. Giá trị này bằng 5,87 phần trăm năng lượng nghỉ $m_\mathrm{e}c^2 = \qty{511.0}{keV}$, nên cần các hệ thức của Chương 2. Theo @eq:fst-kinetic, $\gamma = 1 + K/(m_\mathrm{e}c^2) = 1{,}0587$, và $\beta = \sqrt{1 - 1/\gamma^2} = 0{,}3284$. Các electron tới nơi với một phần ba tốc độ ánh sáng, $\qty{9.84e7}{m/s}$. Công thức $K = \frac{1}{2}m_\mathrm{e}v^2$ sẽ cho $\beta = 0{,}3427$, cao quá 4 phần trăm.
:::

## Bức xạ hãm

Khi một electron nhanh đi qua gần một hạt nhân trong bia, lực điện của hạt nhân bẻ cong đường đi của nó và làm nó chậm lại, @fig:xry-bremsstrahlung. Một điện tích có gia tốc thì bức xạ, theo công thức Larmor của @sec:cri-atoms. Bức xạ mà một điện tích phát ra khi nó bị làm chậm hoặc bị bẻ cong theo cách này là **bức xạ hãm**, trong tiếng Đức là "bức xạ phanh". Một electron có thể mất một phần nhỏ năng lượng của nó trong một lần gặp hoặc mất phần lớn năng lượng đó, và thường nó mất năng lượng trong nhiều lần gặp, nên các photon của bức xạ hãm có mọi năng lượng từ không tới động năng của electron. Phổ của chúng là một phổ liên tục.

::: figure fig:xry-bremsstrahlung {fig=q1-05-bremsstrahlung width=0.8}
Bức xạ hãm, một sơ đồ. Lực điện của hạt nhân bẻ cong đường đi của electron và làm nó chậm lại, và electron phát ra một photon. Photon lấy phần động năng mà electron mất đi.
:::

Năm 1923 Kramers tìm ra một mô hình đơn giản của phổ liên tục của một bia dày, trong đó mỗi electron dừng lại trong kim loại [@kramers1923]. Cường độ trên một đơn vị tần số giảm tuyến tính từ tần số không tới một điểm kết thúc. Trên một đơn vị bước sóng, cùng phổ đó là

$$
I_\lambda \propto Z\left(\frac{1}{\lambda_\mathrm{min}} - \frac{1}{\lambda}\right)\frac{1}{\lambda^2}, \qquad \lambda > \lambda_\mathrm{min},
$$ {#eq:xry-kramers}

trong đó $Z$ là số hiệu nguyên tử của bia và $\lambda_\mathrm{min}$ là bước sóng ngắn nhất, phần sau cho giá trị này. Thừa số $1/\lambda^2$ đến từ phép đổi biến từ tần số sang bước sóng, như với định luật Planck trong Chương 3. Đạo hàm của @eq:xry-kramers bằng không tại $\lambda = \frac{3}{2}\lambda_\mathrm{min}$, nên phổ liên tục có đỉnh tại một lần rưỡi bước sóng ngắn nhất. Mô hình đúng với các tia X được tạo ra bên trong bia. Bia và cửa sổ hấp thụ các bước sóng dài nhất trước khi chúng rời đi, nên một phổ thật cũng giảm về không ở phía bước sóng dài, và đỉnh của nó dịch về một bước sóng ngắn hơn.

## Bước sóng ngắn nhất

Một electron cổ điển dừng lại nhanh thì phát ra một xung ngắn, và một xung ngắn có một phổ không có điểm kết thúc sắc nét. Phổ liên tục đo được có một điểm kết thúc sắc nét, @fig:xry-tube-spectrum. Dưới một bước sóng $\lambda_\mathrm{min}$ hoàn toàn không có tia X nào, và $\lambda_\mathrm{min}$ phụ thuộc vào hiệu điện thế của ống chứ không phụ thuộc vào kim loại của bia.

Bức tranh photon cho điểm kết thúc ngay lập tức. Một electron tới nơi với động năng $eV$. Mỗi photon mà nó tạo ra lấy năng lượng từ electron, nên không photon nào có thể có nhiều hơn $eV$. Tần số lớn nhất là $\nu_\mathrm{max} = eV/h$, và bước sóng ngắn nhất là

$$
\lambda_\mathrm{min} = \frac{hc}{eV}.
$$ {#eq:xry-lmin}

::: law law:xry-duane-hunt (Định luật Duane-Hunt) {evidence=xp:xry-duane-hunt lean="none: a law of nature tested by measurement; the algebra is one line"}
Phổ tia X liên tục của một ống ở hiệu điện thế $V$ không có bước sóng nào ngắn hơn $\lambda_\mathrm{min} = hc/(eV)$. Định luật đúng khi các electron tới bia với động năng $eV$, điều này cần một hiệu điện thế ổn định và một chân không tốt. Các electron cũng rời catốt với vài electronvôn và đi vào bia qua công thoát của nó, nên định luật bỏ qua các năng lượng vài eV so với $eV$, một phần $10^4$ tại $\qty{30}{kV}$.
:::

Đây là **định luật Duane-Hunt**. Theo số, $hc/e = \qty{1239.84}{kV.pm}$, nên

$$
\lambda_\mathrm{min} = \frac{\qty{1239.84}{pm}}{V/\qty{1}{kV}}.
$$ {#eq:xry-lmin-pm}

Một ống ở $\qty{30}{kV}$ không cho tia X nào ngắn hơn $\qty{41.33}{pm}$, và theo @eq:xry-kramers phổ liên tục của nó có đỉnh gần $\qty{62.0}{pm}$. Tăng gấp đôi hiệu điện thế, và bước sóng ngắn nhất giảm một nửa.

::: figure fig:xry-tube-spectrum {fig=q1-05-tube-spectrum width=1 interactive=tube-spectrum}
Phổ của một ống có bia molypđen ở ba hiệu điện thế, từ mô hình Kramers của phổ liên tục, @eq:xry-kramers, với các vạch được thêm vào tại các bước sóng của cơ sở dữ liệu NIST [@deslattes2003]; một mô hình, không phải một phép đo. Sự hấp thụ của cửa sổ bị bỏ qua, và độ cao của các vạch được vẽ cho hình vẽ. Phổ liên tục kết thúc tại $\lambda_\mathrm{min} = hc/(eV)$. Các vạch K-alpha và K-beta chỉ xuất hiện khi $eV$ lớn hơn năng lượng của mép hấp thụ K, $\qty{20.0}{keV}$.
:::

::: experiment xp:xry-duane-hunt (Hiệu điện thế nhỏ nhất cho sáu bước sóng, 1915)
William Duane và Franklin Hunt ở Harvard cho một ống vonfram của Coolidge chạy bằng một bộ ắc quy, bộ này cho một hiệu điện thế ổn định [@duane1915]. Họ phản xạ tia X từ một tinh thể canxit, theo định luật Bragg của @sec:xry-bragg, để chỉ một bước sóng $\lambda_0$ tới được buồng ion hoá, và họ tăng hiệu điện thế cho tới khi buồng bắt đầu thấy tia. Hiệu điện thế nhỏ nhất $V_0$ này là hiệu điện thế tại đó $\lambda_0$ là bước sóng ngắn nhất của ống. Họ làm như vậy tại sáu góc của tinh thể. Với khoảng cách giữa các mặt phẳng của canxit mà họ dùng và một hiệu chỉnh 2,5 phút cung cho mỗi góc, sáu điểm là

| $V_0$ (kV) | 39,15 | 37,95 | 34,90 | 32,25 | 28,40 | 25,00 |
| --- | --- | --- | --- | --- | --- | --- |
| $\lambda_0$ (pm) | 31,20 | 32,26 | 34,91 | 37,56 | 42,85 | 49,20 |

Phần trích từ bảng của họ là bộ số liệu `data/Q1/duane-hunt1915`.
:::

Các tích $V_0\lambda_0$ như nhau trong khoảng 1 phần trăm tại cả sáu điểm, như @eq:xry-lmin nói. Mỗi điểm cho $h = eV_0\lambda_0/c$, @fig:xry-duane-hunt. Với $e$ chính xác ngày nay, sáu giá trị có giá trị trung bình $h = \qty{6.522e-34}{J.s}$ và độ lệch chuẩn $\qty{0.035e-34}{J.s}$, nên sai số chuẩn của giá trị trung bình là $\qty{0.014e-34}{J.s}$. Giá trị chính xác là $\qty{6.626e-34}{J.s}$, cao hơn 1,6 phần trăm, tức là bảy sai số chuẩn. Độ phân tán của sáu điểm không thể giải thích hiệu này; đó là một sai số hệ thống như nhau với cả sáu điểm. Một sai số $0{,}04°$ trong thang góc, cỡ hiệu chỉnh của họ cho khe, thay đổi $\sin\theta$ tại $3°$ 1,4 phần trăm, và sự hiệu chuẩn của vôn kế có thể sai một phần trăm. Duane và Hunt dùng $e = 4{,}71 \times 10^{-10}$ đơn vị tĩnh điện, thấp hơn giá trị ngày nay 2 phần trăm, và tìm được $h = 6{,}39 \times 10^{-27}$ erg s, gần với giá trị của Planck thời đó, $6{,}41 \times 10^{-27}$ erg s.

::: figure fig:xry-duane-hunt {fig=q1-05-duane-hunt width=1}
Sáu điểm của Duane và Hunt (1915), bước sóng ngắn nhất theo nghịch đảo của hiệu điện thế, với hiệu chỉnh 2,5 phút cung cho các góc của họ. Đường liền có hệ số góc trung bình $V_0\lambda_0$ của sáu điểm. Đường đứt nét là $\lambda_\mathrm{min} = hc/(eV)$ với các hằng số chính xác.
:::

## Các vạch đặc trưng

Chồng lên phổ liên tục, mỗi kim loại thêm vào các vạch sắc nét, @fig:xry-tube-spectrum. Bước sóng của chúng không thay đổi theo hiệu điện thế, và chúng khác nhau từ kim loại này sang kim loại khác: đây là các **tia X đặc trưng** của bia. Một bia molypđen có một vạch mạnh K-alpha tại $\qty{71.1}{pm}$ và một vạch yếu hơn K-beta tại $\qty{63.2}{pm}$. Một bia đồng có K-alpha tại $\qty{154.2}{pm}$. Từ năm 1906 đến năm 1911, Charles Barkla thấy rằng mỗi nguyên tố phát ra một nhóm tia X cứng, mà ông gọi là K, và một nhóm mềm hơn, L, trước khi có ai đo được bước sóng của chúng.

Các vạch đến từ các electron bên trong của các nguyên tử của bia, @fig:xry-levels. Các electron của một nguyên tử nằm trong các lớp: hai electron trong lớp trong cùng K, tám electron trong lớp tiếp theo L, rồi M và cứ thế. Một electron nhanh của chùm tia có thể đánh bật một electron ra khỏi lớp K và để lại một lỗ trống. Một electron của lớp L khi đó rơi vào lỗ trống và phát ra một photon có năng lượng bằng hiệu của hai năng lượng. Photon này là vạch K-alpha. Một electron rơi từ lớp M cho vạch K-beta, với năng lượng lớn hơn:

$$
h\nu_{\mathrm{K}\alpha} = E_\mathrm{L} - E_\mathrm{K}, \qquad h\nu_{\mathrm{K}\beta} = E_\mathrm{M} - E_\mathrm{K},
$$ {#eq:xry-line-energy}

trong đó $E_\mathrm{K}$, $E_\mathrm{L}$ và $E_\mathrm{M}$ là năng lượng của một electron trong các lớp, tất cả đều âm. Một lỗ trống trong lớp L, được lấp từ lớp M, cho vạch L-alpha, tại một bước sóng dài hơn.

::: figure fig:xry-levels {fig=q1-05-levels width=0.8}
Các mức của các electron bên trong của molypđen, một sơ đồ không theo tỉ lệ. Một lỗ trống trong lớp K được lấp từ lớp L (K-alpha) hoặc từ lớp M (K-beta). Lấy đi một electron K cần ít nhất $\qty{20.0}{keV}$, năng lượng của mép hấp thụ K. Các năng lượng là các giá trị của cơ sở dữ liệu NIST [@deslattes2003].
:::

Để đánh bật một electron K, electron của chùm tia cần ít nhất năng lượng liên kết của lớp K, năng lượng của mép hấp thụ K. Với molypđen giá trị này là $\qty{20.0}{keV}$, nên các vạch K chỉ xuất hiện khi hiệu điện thế lớn hơn $\qty{20.0}{kV}$. Trong @fig:xry-tube-spectrum, ống ở $\qty{15}{kV}$ chỉ cho phổ liên tục. Ở $\qty{25}{kV}$ và $\qty{35}{kV}$ các vạch K xuất hiện, và chúng tăng theo hiệu điện thế. Photon của K-alpha có năng lượng nhỏ hơn mép hấp thụ K, $\qty{17.4}{keV}$ thay vì $\qty{20.0}{keV}$, vì electron lấp lỗ trống cũng đã bị liên kết trong lớp L.

Một máy quang phổ có độ phân giải cao tách K-alpha thành hai vạch, K-alpha 1 tại $\qty{70.93}{pm}$ và K-alpha 2 tại $\qty{71.36}{pm}$ với molypđen, từ hai mức của lớp L. Vạch thứ nhất mạnh khoảng gấp đôi vạch thứ hai. Một máy quang phổ không tách được chúng thấy một vạch tại giá trị trung bình với các trọng số 2 và 1, $\qty{71.07}{pm}$, chương này làm tròn giá trị đó thành $\qty{71.1}{pm}$.

Một ống cho ảnh y tế có bia bằng vonfram và chạy ở khoảng $\qty{50}{kV}$ đến $\qty{120}{kV}$. Một tấm nhôm dày vài milimét trong chùm tia hấp thụ phần lớn các photon năng lượng thấp. Các photon đó sẽ dừng lại trong da, cho bệnh nhân một liều chiếu, và không thêm gì vào ảnh.

::: check chk:xry-xrays
1. Một ống chạy ở $\qty{50}{kV}$. Bước sóng ngắn nhất của tia X của nó là bao nhiêu, và mô hình Kramers đặt đỉnh của phổ liên tục ở đâu?
2. Một ống có bia đồng chạy ở $\qty{20}{kV}$, và mép hấp thụ K của đồng ở $\qty{8.98}{keV}$. Phổ của nó có các vạch K của đồng không? Phổ của một bia molypđen ở cùng hiệu điện thế có các vạch đó không?
3. Vì sao photon của K-alpha có năng lượng nhỏ hơn năng lượng cần để tạo ra lỗ trống trong lớp K?
:::

---
title: "Tia X: cách tạo ra chúng và phổ của chúng"
source: content/Q1-modern-physics/05-compton-effect/01-xry-xrays.md
source_hash: "d03171df"
translator: agent
reviewed_by: ""
---

Ảnh chụp X quang bàn tay cho thấy rõ xương, vì xương chặn tia X nhiều hơn thịt. Röntgen tìm ra loại tia này năm 1895, ở chỗ tia catốt đập vào thành thuỷ tinh của ống (@sec:cri-new-rays). Vậy tia X là gì, và ống tạo ra chúng bằng cách nào? Ta sẽ nhìn vào bên trong ống tia X ngày nay và xem phổ mà ống phát ra. Phổ gồm hai phần. Phổ liên tục dừng đột ngột ở một bước sóng ngắn nhất, còn các vạch sắc nét thì đặc trưng cho kim loại làm bia. Chính chỗ dừng đột ngột ấy cho ta cách thứ ba để đo $h$, sau định luật Planck và hiện tượng quang điện.

## Ống tia X

Röntgen không biết tia của mình là gì. Ngày nay ta biết đó cũng là ánh sáng, chỉ có bước sóng ngắn hơn ánh sáng nhìn thấy rất nhiều. Ta gọi **tia X** là bức xạ điện từ có bước sóng từ khoảng $\qty{0.01}{nm}$ đến $\qty{10}{nm}$, ngắn hơn tử ngoại và dài hơn phần lớn tia gamma. Photon tia X có năng lượng từ khoảng $\qty{100}{eV}$ đến $\qty{100}{keV}$, gấp từ một nghìn đến một trăm nghìn lần photon ánh sáng nhìn thấy. Ở năng lượng cao, tên tia X và tên tia gamma chồng lên nhau, nên tên gọi chỉ cho biết photon từ đâu ra. Tia X sinh ra từ electron, còn tia gamma sinh ra từ hạt nhân.

Muốn có tia X, ta cần electron nhanh bị dừng lại đột ngột. Ống trong @fig:xry-tube làm đúng việc đó, và William Coolidge đã chế tạo loại ống này năm 1913 [@coolidge1913]. Sợi đốt bằng vonfram được nung nóng làm catốt và phát ra electron. Hiệu điện thế cao $V$, từ khoảng $\qty{20}{kV}$ đến $\qty{150}{kV}$, tăng tốc electron qua chân không. Ở đầu kia, electron đập vào khối kim loại gọi là anốt hay bia. Dù đi theo đường nào, electron cũng tới bia với động năng $eV$. Rồi nó dừng lại trong kim loại chỉ sau vài micrômét. Tia X đi ra khỏi bia theo mọi hướng. Một cửa sổ mỏng bằng beri cho một chùm tia lọt ra, vì beri hấp thụ rất ít tia X.

::: figure fig:xry-tube {fig=q1-05-tube width=1}
Ống tia X kiểu Coolidge, sơ đồ không theo tỉ lệ. Electron từ sợi đốt nóng được tăng tốc qua hiệu điện thế $V$ rồi đập vào bia. Tia X phát ra từ chỗ electron đập vào, và lọt ra ngoài qua cửa sổ beri. Phần lớn năng lượng của electron làm nóng bia, nên bia phải được làm mát.
:::

Phần lớn năng lượng của electron chỉ làm nóng bia. Ở các hiệu điện thế trong mục này, chưa tới một phần trăm năng lượng đó biến thành tia X. Tỉ lệ này tăng theo hiệu điện thế và theo số hiệu nguyên tử của bia, nhưng vẫn nhỏ. Nên bia phải chịu được nhiệt. Bia làm bằng kim loại khó nóng chảy, như vonfram hay molypđen. Hoặc bia làm bằng kim loại dẫn nhiệt tốt, như đồng, gắn trên một khối được làm mát bằng nước.

::: example ex:xry-electrons (Electron trong ống 30 kV)
Một ống chạy ở $V = \qty{30}{kV}$. Tìm tốc độ của electron khi tới bia.

Mỗi electron nhận động năng $K = eV = \qty{30}{keV}$. Con số này bằng 5,87 phần trăm năng lượng nghỉ $m_\mathrm{e}c^2 = \qty{511.0}{keV}$, nên phải dùng các hệ thức của Chương 2. Theo @eq:fst-kinetic, $\gamma = 1 + K/(m_\mathrm{e}c^2) = 1{,}0587$, và $\beta = \sqrt{1 - 1/\gamma^2} = 0{,}3284$. Electron tới bia với khoảng một phần ba tốc độ ánh sáng, $\qty{9.84e7}{m/s}$. Công thức $K = \frac{1}{2}m_\mathrm{e}v^2$ sẽ cho $\beta = 0{,}3427$, cao hơn 4 phần trăm.
:::

## Bức xạ hãm

Vì sao electron bị dừng lại lại phát ra tia X? Khi electron nhanh bay qua gần một hạt nhân trong bia, lực điện của hạt nhân bẻ cong đường đi. Lực này cũng làm electron chậm lại, @fig:xry-bremsstrahlung. Điện tích có gia tốc thì bức xạ, theo công thức Larmor ở @sec:cri-atoms. Bức xạ mà điện tích phát ra khi bị hãm lại hay bị bẻ cong như vậy gọi là **bức xạ hãm**. Trong một lần va chạm, electron có thể mất một ít năng lượng, hoặc mất gần hết. Thường thì nó mất năng lượng qua nhiều lần va chạm. Nên photon bức xạ hãm có đủ mọi năng lượng, từ không đến động năng của electron, và phổ của chúng là phổ liên tục.

::: figure fig:xry-bremsstrahlung {fig=q1-05-bremsstrahlung width=0.8}
Bức xạ hãm, sơ đồ. Lực điện của hạt nhân bẻ cong đường đi của electron và làm nó chậm lại, và electron phát ra một photon. Photon mang đi phần động năng mà electron mất.
:::

Năm 1923, Kramers tìm ra một mô hình đơn giản cho dạng của phổ liên tục này với bia dày, trong đó mỗi electron dừng hẳn trong kim loại [@kramers1923]. Trong mô hình của ông, cường độ trên một đơn vị tần số giảm tuyến tính từ tần số không đến một điểm cuối. Tính trên một đơn vị bước sóng, cũng phổ ấy có dạng

$$
I_\lambda \propto Z\left(\frac{1}{\lambda_\mathrm{min}} - \frac{1}{\lambda}\right)\frac{1}{\lambda^2}, \qquad \lambda > \lambda_\mathrm{min},
$$ {#eq:xry-kramers}

trong đó $Z$ là số hiệu nguyên tử của bia, còn $\lambda_\mathrm{min}$ là bước sóng ngắn nhất, sẽ giải thích ở phần sau. Thừa số $1/\lambda^2$ xuất hiện khi đổi biến từ tần số sang bước sóng, giống như với định luật Planck ở Chương 3. Muốn tìm đỉnh, ta cho đạo hàm của @eq:xry-kramers bằng không. Đạo hàm bằng không khi $\lambda = \frac{3}{2}\lambda_\mathrm{min}$. Vậy phổ liên tục đạt đỉnh ở bước sóng bằng một lần rưỡi bước sóng ngắn nhất. Mô hình này mô tả tia X sinh ra bên trong bia. Trước khi ra ngoài, bia và cửa sổ hấp thụ các bước sóng dài nhất. Nên phổ thực cũng giảm về không ở phía bước sóng dài, và đỉnh dịch về phía bước sóng ngắn hơn.

## Bước sóng ngắn nhất

Ở đây vật lí cổ điển lại thất bại. Theo vật lí cổ điển, electron dừng nhanh sẽ phát ra một xung ngắn, và xung ngắn có phổ không có điểm cuối rõ rệt. Nhưng phổ liên tục đo được lại dừng đột ngột, @fig:xry-tube-spectrum. Dưới bước sóng $\lambda_\mathrm{min}$ hoàn toàn không có tia X. Hơn nữa, $\lambda_\mathrm{min}$ phụ thuộc hiệu điện thế của ống chứ không phụ thuộc kim loại làm bia.

Photon giải thích ngay điểm dừng này. Mỗi electron tới bia với động năng $eV$, và mỗi photon nó tạo ra đều lấy năng lượng từ nó. Nên không photon nào có năng lượng lớn hơn $eV$. Tần số lớn nhất là $\nu_\mathrm{max} = eV/h$, và bước sóng ngắn nhất là

$$
\lambda_\mathrm{min} = \frac{hc}{eV}.
$$ {#eq:xry-lmin}

::: law law:xry-duane-hunt (Định luật Duane-Hunt) {evidence=xp:xry-duane-hunt lean="none: a law of nature tested by measurement; the algebra is one line"}
Phổ tia X liên tục của ống chạy ở hiệu điện thế $V$ không có bước sóng nào ngắn hơn $\lambda_\mathrm{min} = hc/(eV)$. Định luật đúng khi electron tới bia với động năng $eV$. Muốn vậy, hiệu điện thế phải ổn định và chân không phải tốt. Electron rời catốt với vài electronvôn, và khi vào bia nó còn phải vượt qua công thoát. Nên định luật bỏ qua vài eV so với $eV$, cỡ một phần $10^4$ ở $\qty{30}{kV}$.
:::

Đây là **định luật Duane-Hunt**. Bằng số, $hc/e = \qty{1239.84}{kV.pm}$, nên

$$
\lambda_\mathrm{min} = \frac{\qty{1239.84}{pm}}{V/\qty{1}{kV}}.
$$ {#eq:xry-lmin-pm}

Vậy ống chạy ở $\qty{30}{kV}$ không cho tia X nào ngắn hơn $\qty{41.33}{pm}$, và theo @eq:xry-kramers, phổ liên tục đạt đỉnh gần $\qty{62.0}{pm}$. Tăng gấp đôi hiệu điện thế thì bước sóng ngắn nhất giảm một nửa.

::: figure fig:xry-tube-spectrum {fig=q1-05-tube-spectrum width=1}
Phổ của ống có bia molypđen ở ba hiệu điện thế; đây là mô hình, không phải phép đo. Phổ liên tục lấy theo mô hình Kramers, @eq:xry-kramers. Các vạch được thêm vào ở bước sóng lấy từ cơ sở dữ liệu NIST [@deslattes2003]. Hình bỏ qua sự hấp thụ của cửa sổ, và độ cao các vạch chỉ vẽ cho dễ nhìn. Phổ liên tục dừng ở $\lambda_\mathrm{min} = hc/(eV)$. Các vạch K-alpha và K-beta chỉ xuất hiện khi $eV$ lớn hơn năng lượng của mép hấp thụ K, $\qty{20.0}{keV}$.
:::

::: experiment xp:xry-duane-hunt (Hiệu điện thế nhỏ nhất cho sáu bước sóng, 1915)
William Duane và Franklin Hunt ở Harvard cho một ống Coolidge bia vonfram chạy bằng bộ ắc quy, vì ắc quy cho hiệu điện thế ổn định [@duane1915]. Họ cho tia X phản xạ trên tinh thể canxit, theo định luật Bragg ở @sec:xry-bragg. Nhờ vậy chỉ một bước sóng $\lambda_0$ tới được buồng ion hoá. Rồi họ tăng dần hiệu điện thế cho tới khi buồng bắt đầu ghi nhận tia. Ở hiệu điện thế nhỏ nhất $V_0$ này, $\lambda_0$ chính là bước sóng ngắn nhất của ống. Họ làm như vậy ở sáu góc của tinh thể. Họ dùng khoảng cách mặt phẳng của canxit theo số liệu của mình, và cộng thêm 2,5 phút góc vào mỗi góc để hiệu chỉnh. Sáu điểm đo là

| $V_0$ (kV) | 39,15 | 37,95 | 34,90 | 32,25 | 28,40 | 25,00 |
| --- | --- | --- | --- | --- | --- | --- |
| $\lambda_0$ (pm) | 31,20 | 32,26 | 34,91 | 37,56 | 42,85 | 49,20 |

Bảng số liệu trích từ bài của họ nằm trong tập dữ liệu `data/Q1/duane-hunt1915`.
:::

Định luật đúng: tích $V_0\lambda_0$ như nhau trong phạm vi 1 phần trăm ở cả sáu điểm, đúng như @eq:xry-lmin nói. Nên mỗi điểm cho một giá trị $h = eV_0\lambda_0/c$, @fig:xry-duane-hunt. Dùng giá trị chính xác của $e$ ngày nay, sáu giá trị có trung bình $h = \qty{6.522e-34}{J.s}$. Độ lệch chuẩn của chúng là $\qty{0.035e-34}{J.s}$, nên sai số chuẩn của trung bình là $\qty{0.014e-34}{J.s}$. Nhưng giá trị chính xác là $\qty{6.626e-34}{J.s}$, cao hơn 1,6 phần trăm. Tức là lệch bảy lần sai số chuẩn. Độ tản mạn của sáu điểm không giải thích được chênh lệch này, nên đây là sai số hệ thống, như nhau ở cả sáu điểm. Có hai nguyên nhân khả dĩ. Sai $0{,}04°$ trên thang góc, cỡ đúng phần hiệu chỉnh khe của họ, làm $\sin\theta$ ở $3°$ thay đổi 1,4 phần trăm. Và vôn kế có thể bị chuẩn sai cỡ một phần trăm. Chính Duane và Hunt dùng $e = 4{,}71 \times 10^{-10}$ đơn vị tĩnh điện, thấp hơn giá trị ngày nay 2 phần trăm. Với giá trị đó họ tìm được $h = 6{,}39 \times 10^{-27}$ erg s. Con số này gần với giá trị của Planck thời ấy, $6{,}41 \times 10^{-27}$ erg s.

::: figure fig:xry-duane-hunt {fig=q1-05-duane-hunt width=1}
Sáu điểm của Duane và Hunt (1915): bước sóng ngắn nhất theo nghịch đảo hiệu điện thế. Các góc đã gồm phần hiệu chỉnh 2,5 phút góc. Đường liền có hệ số góc bằng trung bình của $V_0\lambda_0$ ở sáu điểm. Đường đứt là $\lambda_\mathrm{min} = hc/(eV)$ với các hằng số chính xác.
:::

## Vạch đặc trưng

Trong mô hình Kramers, phổ liên tục có cùng một dạng với mọi bia; chỉ độ cao tăng theo $Z$. Kim loại làm bia lộ mặt theo cách khác. Chồng lên phổ liên tục, mỗi kim loại thêm vào những vạch sắc nét, @fig:xry-tube-spectrum. Bước sóng của chúng không đổi khi thay hiệu điện thế, nhưng khác nhau giữa các kim loại. Đó là **tia X đặc trưng** của bia. Bia molypđen có vạch K-alpha mạnh ở $\qty{71.1}{pm}$ và vạch K-beta yếu hơn ở $\qty{63.2}{pm}$. Bia đồng có K-alpha ở $\qty{154.2}{pm}$. Từ 1906 đến 1911, Charles Barkla thấy mỗi nguyên tố phát ra một nhóm tia X cứng và một nhóm mềm hơn. Ông gọi chúng là K và L, khi chưa ai đo được bước sóng của chúng.

Các vạch này từ đâu ra? Chúng đến từ các electron ở sâu bên trong nguyên tử của bia, @fig:xry-levels. Electron trong nguyên tử xếp thành các lớp. Lớp trong cùng là K, chứa hai electron. Lớp kế tiếp là L, chứa tám electron, rồi đến M và các lớp khác. Electron nhanh trong chùm tia có thể đánh bật một electron khỏi lớp K và để lại một lỗ trống. Rồi một electron ở lớp L rơi vào lỗ trống đó. Nó phát ra một photon mang hiệu hai năng lượng, và photon này chính là vạch K-alpha. Nếu electron rơi từ lớp M xuống thì ta có vạch K-beta, năng lượng lớn hơn:

$$
h\nu_{\mathrm{K}\alpha} = E_\mathrm{L} - E_\mathrm{K}, \qquad h\nu_{\mathrm{K}\beta} = E_\mathrm{M} - E_\mathrm{K},
$$ {#eq:xry-line-energy}

trong đó $E_\mathrm{K}$, $E_\mathrm{L}$ và $E_\mathrm{M}$ là năng lượng của electron ở các lớp ấy, đều âm. Lỗ trống ở lớp L được lấp từ lớp M thì cho vạch L-alpha, bước sóng dài hơn.

::: figure fig:xry-levels {fig=q1-05-levels width=0.8}
Các mức năng lượng của electron lớp trong của molypđen, sơ đồ không theo tỉ lệ. Lỗ trống ở lớp K được lấp từ lớp L (K-alpha) hoặc từ lớp M (K-beta). Muốn bứt một electron K ra cần ít nhất $\qty{20.0}{keV}$, là năng lượng của mép hấp thụ K. Các năng lượng lấy từ cơ sở dữ liệu NIST [@deslattes2003].
:::

Vậy muốn có vạch thì trước hết phải có lỗ trống. Để đánh bật một electron K, electron trong chùm tia cần ít nhất năng lượng liên kết của lớp K. Đó là năng lượng của mép hấp thụ K. Với molypđen, năng lượng này là $\qty{20.0}{keV}$, nên các vạch K chỉ xuất hiện khi hiệu điện thế lớn hơn $\qty{20.0}{kV}$. Trên @fig:xry-tube-spectrum, ống chạy ở $\qty{15}{kV}$ chỉ cho phổ liên tục. Ở $\qty{25}{kV}$ và $\qty{35}{kV}$ các vạch K xuất hiện, và chúng cao dần khi tăng hiệu điện thế. Photon K-alpha có năng lượng nhỏ hơn mép hấp thụ K: $\qty{17.4}{keV}$ chứ không phải $\qty{20.0}{keV}$. Lí do là electron lấp lỗ trống vốn cũng đang bị liên kết ở lớp L.

Nhìn kĩ hơn thì K-alpha là hai vạch, vì ở đây lớp L có hai mức. Với molypđen, K-alpha 1 ở $\qty{70.93}{pm}$ và K-alpha 2 ở $\qty{71.36}{pm}$. Vạch thứ nhất mạnh gấp khoảng hai lần vạch thứ hai. Máy quang phổ không tách được chúng sẽ thấy một vạch ở giá trị trung bình với trọng số 2 và 1. Giá trị đó là $\qty{71.07}{pm}$, và chương này làm tròn thành $\qty{71.1}{pm}$.

Trong bệnh viện, đầu năng lượng thấp của phổ liên tục lại gây hại. Ống chụp ảnh y tế có bia vonfram và chạy ở khoảng $\qty{50}{kV}$ đến $\qty{120}{kV}$. Photon năng lượng thấp của ống sẽ dừng lại ngay ở da. Chúng gây liều chiếu cho bệnh nhân mà chẳng góp gì cho ảnh. Vì thế người ta đặt một tấm nhôm dày vài milimét trên đường đi của chùm tia để hấp thụ phần lớn các photon ấy.

::: check chk:xry-xrays
1. Một ống chạy ở $\qty{50}{kV}$. Bước sóng ngắn nhất của tia X là bao nhiêu, và mô hình Kramers đặt đỉnh phổ liên tục ở đâu?
2. Ống bia đồng chạy ở $\qty{20}{kV}$, và mép hấp thụ K của đồng ở $\qty{8.98}{keV}$. Phổ của ống có vạch K của đồng không? Ống bia molypđen chạy cùng hiệu điện thế thì phổ có vạch K không?
3. Vì sao photon K-alpha có năng lượng nhỏ hơn năng lượng cần để tạo lỗ trống ở lớp K?
:::

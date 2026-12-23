---
title: Tế bào quang điện, pin mặt trời và mắt
source: content/Q1-modern-physics/04-photoelectric-effect/06-pho-applications.md
source_hash: "4b0662ac"
translator: agent
reviewed_by: ""
---

Tấm pin mặt trời trên mái nhà, máy ảnh của điện thoại và chính mắt bạn đều biến ánh sáng thành tín hiệu điện. Không thứ nào trong số đó chứa chân không. Trong tế bào quang điện, photon giải phóng electron khỏi kim loại vào chân không. Nhưng trong chất rắn, electron cũng có thể nhận năng lượng của một photon và ở lại bên trong, tự do chuyển động. Hiện tượng quang điện trong này vận hành các pin mặt trời và các cảm biến của máy ảnh. Một bước tương tự trong phân tử của võng mạc khởi đầu thị giác. Mục này giải thích từng thứ bằng quy tắc của Einstein: một photon, một electron.

## Vùng cấm

Trong kim loại, các electron lấp đầy các mức tới mặt trên của một biển. Phía trên mặt trên có các mức trống ở mọi năng lượng (@fig:pho-fermi-sea). Trong chất bán dẫn như silic, các mức tạo thành hai vùng, @fig:pho-band-gap. Vùng thấp hơn, vùng hoá trị, đã đầy. Vùng cao hơn, vùng dẫn, trống ở nhiệt độ thấp. Giữa chúng là một khoảng năng lượng không có mức nào, gọi là vùng cấm $E_\mathrm{g}$. Tập C1 giải thích vì sao vùng cấm tồn tại. Với silic $E_\mathrm{g} = \qty{1.12}{eV}$ ở nhiệt độ phòng.

::: figure fig:pho-band-gap {fig=q1-04-band-gap width=0.8}
Các vùng của một chất bán dẫn, một hình phác không theo tỉ lệ. Một photon có $h\nu \geq E_\mathrm{g}$ nâng một electron từ vùng hoá trị đầy lên vùng dẫn trống và để lại một lỗ trống. Một photon có $h\nu < E_\mathrm{g}$ không tìm được mức nào để nâng một electron lên, và nó đi xuyên qua.
:::

Photon có $h\nu \geq E_\mathrm{g}$ có thể nâng một electron vượt qua vùng cấm. Khi đó electron tự do chuyển động trong vùng dẫn. Chỗ trống mà nó để lại trong vùng hoá trị, gọi là lỗ trống, chuyển động như một điện tích dương. Photon có $h\nu < E_\mathrm{g}$ không làm được điều này. Vì vậy chất bán dẫn cũng có một ngưỡng, như kim loại, tại

$$
\lambda_\mathrm{g} = \frac{hc}{E_\mathrm{g}}.
$$ {#eq:pho-gap-threshold}

Với silic $\lambda_\mathrm{g} = (\qty{1239.84}{eV.nm})/(\qty{1.12}{eV}) = \qty{1107}{nm}$, trong vùng hồng ngoại gần. Silic hấp thụ mọi ánh sáng nhìn thấy và trong suốt với ánh sáng có bước sóng dài hơn. Quy tắc đúng với vùng cấm mà ở đó electron không cần sự trợ giúp của các dao động của tinh thể. Silic cần sự trợ giúp này gần ngưỡng, nên nó hấp thụ yếu ở đó. Nhưng ngưỡng vẫn ở $E_\mathrm{g}$.

## Pin mặt trời

Pin mặt trời là một tấm bán dẫn mỏng có điện trường sẵn có ở gần mặt trước. Mỗi photon có $h\nu \geq E_\mathrm{g}$ cho một electron và một lỗ trống, và điện trường đẩy chúng tới hai tiếp điểm đối diện. Dòng điện bằng $e$ nhân với số photon như vậy bị hấp thụ mỗi giây. Nhưng năng lượng mà mỗi cặp có thể cung cấp nhiều nhất vào khoảng $E_\mathrm{g}$. Electron được nâng lên cao trong vùng dẫn rơi xuống đáy vùng trong chưa đầy một nanô giây. Trên đường rơi, nó truyền phần còn lại của $h\nu - E_\mathrm{g}$ cho tinh thể dưới dạng nhiệt.

Vậy pin mất năng lượng theo hai cách, @fig:pho-solar. Các photon dưới vùng cấm đi xuyên qua và không cho gì. Các photon trên vùng cấm mỗi photon chỉ cho $E_\mathrm{g}$. Giả sử mọi photon trên vùng cấm cho một cặp có năng lượng $E_\mathrm{g}$. Khi đó phần công suất của ánh sáng mà pin cung cấp là

$$
\eta_\mathrm{u} = \frac{E_\mathrm{g}\,\dot{N}(h\nu \geq E_\mathrm{g})}{P},
$$ {#eq:pho-ultimate}

trong đó $\dot{N}(h\nu \geq E_\mathrm{g})$ là thông lượng photon trên vùng cấm và $P$ là công suất của ánh sáng, cả hai tính trên một đơn vị diện tích. William Shockley và Hans Queisser gọi đại lượng này là hiệu suất tối hậu [@shockley1961].

::: figure fig:pho-solar {fig=q1-04-solar width=1}
Phổ của Mặt Trời phía trên khí quyển, từ bảng của bộ số liệu `solar-am0` (ASTM E490) [@astm2000], và các phần mà một pin silic có thể dùng. Bên trái vùng cấm tại $\qty{1107}{nm}$, đường cong thấp hơn là phổ nhân với $\lambda/\lambda_\mathrm{g}$: mỗi photon chỉ cung cấp $E_\mathrm{g}$, và phần còn lại trở thành nhiệt. Ánh sáng bên phải vùng cấm đi xuyên qua.
:::

::: example ex:pho-silicon-limit (Hiệu suất tối hậu của silic)
Tìm hiệu suất tối hậu của một pin silic, $E_\mathrm{g} = \qty{1.12}{eV}$, trong ánh sáng Mặt Trời phía trên khí quyển, và dòng điện lớn nhất trên mỗi xentimét vuông.

Bảng của `solar-am0` cho $P = \qty{1366}{W/m^2}$ và, khi cộng dưới $\qty{1107}{nm}$ như trong @ex:pho-sun-photons, $\dot{N} = 3{,}319 \times 10^{21}$ photon trên mét vuông và giây. Theo @eq:pho-ultimate,

$$
\eta_\mathrm{u} = \frac{\qty{1.12}{eV} \times \qty{1.602e-19}{J/eV} \times 3.319 \times 10^{21}\ \mathrm{m^{-2}\,s^{-1}}}{\qty{1366}{W/m^2}} = 0.436.
$$

Dòng điện lớn nhất là $e\dot{N} = \qty{532}{A/m^2}$, tức là $\qty{53.2}{mA/cm^2}$. Phép cộng cũng cho thấy phần còn lại đi đâu: 25,4 phần trăm công suất ở trong các photon dưới vùng cấm, và 31,0 phần trăm trở thành nhiệt.
:::

Hiệu suất tối hậu không phải là giới hạn thật. Pin ấm cũng phát ra ánh sáng, như mọi vật. Và một số electron và lỗ trống gặp nhau và cho lại một photon, nên pin mất chúng. Shockley và Queisser đã tính đến các mất mát này [@shockley1961]. Với vùng cấm $\qty{1.1}{eV}$ trong ánh sáng của vật đen ở $\qty{6000}{K}$, họ tìm được giới hạn khoảng 30 phần trăm. Các pin silic tốt nhất ngày nay đạt khoảng 27 phần trăm. Vùng cấm lớn hơn cho nhiều năng lượng hơn trên mỗi photon nhưng ít photon hơn, còn vùng cấm nhỏ hơn thì ngược lại. Vì vậy có một vùng cấm tốt nhất, gần $\qty{1.1}{eV}$ đến $\qty{1.4}{eV}$ với ánh sáng Mặt Trời. Các pin nhiều lớp với các vùng cấm khác nhau, lớp có vùng cấm lớn nhất ở trên cùng, dùng được nhiều phần hơn của phổ.

## Cảm biến của máy ảnh

Cảm biến của máy ảnh điện thoại là một lưới gồm hàng triệu ô silic nhỏ, các điểm ảnh. Trong một lần phơi sáng, mỗi điểm ảnh thu các electron mà các photon giải phóng trong nó. Cuối lần phơi sáng, cảm biến đếm điện tích của mỗi điểm ảnh. Hiệu suất lượng tử, phần các photon cho một electron được thu, là 50 đến 80 phần trăm trong ánh sáng lục với một cảm biến tốt. Một điểm ảnh chứa được vài nghìn đến vài chục nghìn electron trước khi nó đầy.

Các photon đến vào các thời điểm ngẫu nhiên, nên số photon mà một điểm ảnh thu trong một lần phơi sáng bị phân tán. Nếu số trung bình là $\bar{N}$, độ phân tán có độ lệch chuẩn $\sqrt{\bar{N}}$, theo phân bố Poisson (math3:P1, Chương 5). Một điểm ảnh có $\bar{N} = 10000$ có độ phân tán 100, tức là 1 phần trăm. Trong ánh sáng yếu, với $\bar{N} = 100$, độ phân tán là 10 phần trăm, và ảnh trông bị nhiễu hạt. Nhiễu lượng tử (nhiễu bắn) này đến từ chính các photon, không phải từ cảm biến, và không cảm biến nào có thể loại bỏ nó. Một máy ảnh trong ánh sáng yếu cần một lần phơi sáng dài hơn hoặc một ống kính lớn hơn, để thu nhiều photon hơn.

## Ngưỡng của thị giác

Các tế bào que của võng mạc nhìn trong ánh sáng yếu. Năm 1942 Selig Hecht, Simon Shlaer và Maurice Pirenne ở Đại học Columbia đo ánh sáng ít nhất mà một mắt người có thể thấy [@hecht1942]. Mỗi người trong ba tác giả ngồi trong bóng tối nửa giờ và nhìn vào một điểm đỏ nhỏ. Các chớp sáng lục, $\qty{510}{nm}$ và $\qty{1}{ms}$, chiếu vào một vùng của võng mạc lệch $20^\circ$ sang bên, nơi các tế bào que dày đặc. Với mỗi chớp sáng, người quan sát nói ông có thấy nó hay không. Với một chớp sáng mà ông thấy sáu lần trong mười lần, $54$ đến $148$ photon tới giác mạc.

Phần lớn các photon này không bao giờ tới được tế bào que. Khoảng 4 phần trăm bị phản xạ tại giác mạc. Khoảng một nửa phần còn lại bị hấp thụ trong mắt trước khi tới võng mạc. Trong các photon tới võng mạc, nhiều nhất 20 phần trăm bị các phân tử của tế bào que hấp thụ. Vậy 5 đến 14 photon bị hấp thụ. Vùng đó chứa khoảng 500 tế bào que, nên hiếm khi hai photon rơi vào cùng một tế bào que: một photon đủ để kích thích một tế bào que.

Các tác giả kiểm tra con số này bằng thống kê của các photon, @fig:pho-vision. Cho một chớp sáng trung bình có $a$ photon bị hấp thụ. Khi đó số $k$ trong một chớp sáng tuân theo phân bố Poisson. Nếu mắt cần ít nhất $n$ photon, xác suất thấy là

$$
P_n(a) = \sum_{k \geq n} \frac{a^k}{k!}e^{-a}.
$$ {#eq:pho-seeing}

Tỉ lệ các photon bị hấp thụ chỉ dịch đường cong dọc theo trục lôgarit của ánh sáng. Nhưng $n$ quyết định hình dạng của nó: $n$ lớn hơn cho đường cong dốc hơn. Các tỉ lệ đo được của các chớp sáng được thấy theo lôgarit của ánh sáng có hình dạng của $n = 5$, 6 và 7 với ba người quan sát. Điều này phù hợp với con số 5 đến 14 từ các mất mát. Vậy đây là một phép đo độ lớn của lượng tử ánh sáng, làm bằng chính con mắt.

::: figure fig:pho-vision {fig=q1-04-vision width=1}
Xác suất thấy một chớp sáng, @eq:pho-seeing, nếu mắt cần ít nhất $n$ photon bị hấp thụ, theo số trung bình $a$ bị hấp thụ trong mỗi chớp sáng. $n$ lớn hơn cho một đường cong dốc hơn. Các đường cong đo được của Hecht, Shlaer và Pirenne có hình dạng của $n = 5$ đến 7 [@hecht1942]. Đường chấm chấm đánh dấu việc thấy sáu chớp sáng trong mười.
:::

::: example ex:pho-eye (Các photon của chớp sáng mờ nhất)
Một chớp sáng $\qty{510}{nm}$ mang 100 photon tới giác mạc. Tìm năng lượng của nó. Sau đó tìm xác suất mắt thấy nó. Mắt cần 6 photon bị hấp thụ và hấp thụ 9,6 phần trăm các photon tại giác mạc.

Một photon có $hc/\lambda = (\qty{1239.84}{eV.nm})/(\qty{510}{nm}) = \qty{2.431}{eV}$, nên chớp sáng có $100 \times \qty{2.431}{eV} = \qty{243.1}{eV}$, tức là $\qty{3.89e-17}{J}$. Số trung bình bị hấp thụ là $a = 0{,}96 \times 0{,}5 \times 0{,}2 \times 100 = 9{,}6$. Theo @eq:pho-seeing với $n = 6$, $P_6(9{,}6) = 1 - e^{-9{,}6}(1 + 9{,}6 + 9{,}6^2/2 + 9{,}6^3/6 + 9{,}6^4/24 + 9{,}6^5/120) = 0{,}916$. Một chớp sáng có một nửa năng lượng, $a = 4{,}8$, được thấy với $P_6(4{,}8) = 0{,}349$.
:::

::: check chk:pho-applications
1. Germani có $E_\mathrm{g} = \qty{0.67}{eV}$. Tìm bước sóng ngưỡng của nó. Một pin germani có cho dòng điện trong ánh sáng của một đèn LED đỏ $\qty{630}{nm}$ không?
2. Một pin có vùng cấm lớn hơn cho nhiều năng lượng hơn với mỗi photon. Vì sao hiệu suất tối hậu của nó không lớn hơn?
3. Một điểm ảnh thu trung bình 400 electron. Độ phân tán của số này là bao nhiêu phần trăm?
:::

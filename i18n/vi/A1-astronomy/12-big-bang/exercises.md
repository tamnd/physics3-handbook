---
title: Bài tập
source: content/A1-astronomy/12-big-bang/exercises.md
source_hash: 1b62db0a
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa bằng số chữ số có nghĩa của dữ liệu. Nếu bài không cho giá trị khác, hãy lấy:

- về vũ trụ học: $H_0 = \qty{67.4}{km/s/Mpc}$, $1/H_0 = \qty{14.5e9}{yr}$, $c/H_0 = \qty{14.5e9}{ly}$ và $T_0 = \qty{2.7255}{K}$;
- về Mặt Trời: $L_\odot = \qty{3.83e26}{W}$, $R_\odot = \qty{6.96e8}{m}$ và $M_\odot = \qty{1.99e30}{kg}$;
- về đơn vị: $\qty{1}{pc} = \qty{3.086e16}{m}$, $\qty{1}{ly} = \qty{9.461e15}{m}$ và $\qty{1}{yr} = \qty{3.156e7}{s}$.

## Vì sao đêm tối?

::: exercise exr:bbg-shells (Một lớp vỏ của vùng lân cận Mặt Trời) {level=1 kind=computation}
Gần Mặt Trời có khoảng $n = 0.1$ ngôi sao trong mỗi parsec khối. Coi mọi ngôi sao đều giống Mặt Trời. (a) Theo @eq:bbg-shell-flux, tìm thông lượng từ một lớp vỏ dày $\qty{1}{pc}$, tính bằng $\mathrm{W/m^2}$. (b) Một lớp vỏ như vậy sẽ cho thông lượng lớn hơn, nhỏ hơn hay bằng nếu nó nằm ở cách $\qty{1000}{pc}$ thay vì $\qty{10}{pc}$? (c) Cần bao nhiêu lớp vỏ như vậy để cho thông lượng bằng Mặt Trời, $\qty{1361}{W/m^2}$? (d) Tìm quãng đường tự do trung bình của @eq:bbg-mean-free-path với mật độ này, tính bằng năm ánh sáng. So sánh nó với kích thước của Ngân Hà, khoảng $\qty{1e5}{ly}$.
:::

::: exercise exr:bbg-fuel (Không đủ nhiên liệu) {level=2 kind=estimation}
Một bầu trời phủ kín những ngôi sao giống Mặt Trời sẽ lấp đầy không gian bằng bức xạ của một vật đen ở $\qty{5772}{K}$. (a) Năng lượng của bức xạ vật đen trong mỗi mét khối là $4\sigma T^4/c$. Tìm nó với $T = \qty{5772}{K}$. (b) Lấy một ngôi sao giống Mặt Trời trong mỗi hình lập phương cạnh $\qty{4000}{ly}$, như ở @ex:bbg-covered. Tìm khối lượng sao trong mỗi mét khối, và năng lượng $mc^2$ của nó. (c) Ngay cả nếu các ngôi sao biến toàn bộ khối lượng của chúng thành ánh sáng, chúng có lấp đầy bầu trời bằng ánh sáng được không? Chúng thiếu bao nhiêu lần? (d) Điều này nói gì về nghịch lí Olbers?
:::

## Không gian giãn nở

::: exercise exr:bbg-grid-speeds (Quang cảnh từ một thiên hà bất kì) {level=1 kind=computation}
Bốn thiên hà A, B, C và D nằm trên một đường thẳng, ngày nay cách nhau $\qty{10}{Mpc}$. Trong 145 triệu năm tới hệ số tỉ lệ tăng 1 phần trăm. @fig:bbg-exr-grid cho thấy đường thẳng ấy. (a) Trong thời gian đó khoảng cách từ A đến B tăng bao nhiêu? Còn từ A đến D? (b) Tìm tốc độ của B, C và D nhìn từ A, tính bằng km/s. (c) Tìm tốc độ của A, B và D nhìn từ C. (d) Chứng tỏ rằng cả hai người quan sát tìm được cùng một hằng số Hubble, và so sánh nó với $H_0$.
:::

::: figure fig:bbg-exr-grid {fig=a1-12-exr-grid width=0.8}
Bốn thiên hà cách nhau $\qty{10}{Mpc}$ ngày nay (trên), và vẫn bốn thiên hà ấy sau khi hệ số tỉ lệ tăng 1 phần trăm (dưới). Độ tăng được vẽ lớn hơn 1 phần trăm.
:::

::: exercise exr:bbg-lyman (Một thiên hà từ buổi bình minh) {level=1 kind=computation}
Vạch Lyman alpha của hiđrô có bước sóng nghỉ $\qty{121.6}{nm}$. Kính thiên văn không gian James Webb thấy nó trong một thiên hà ở $\qty{1580}{nm}$ (@fig:bbg-exr-lyman). (a) Tìm dịch chuyển đỏ $z$. (b) Tìm hệ số tỉ lệ khi ánh sáng rời đi. (c) Khoảng cách giữa hai thiên hà ở xa khi đó là bao nhiêu, nếu ngày nay chúng cách nhau $\qty{1}{Mpc}$? (d) Vạch đỏ của hiđrô trong thiên hà này có bước sóng nghỉ $\qty{656.3}{nm}$. Ngày nay nó sẽ được thấy ở đâu?
:::

::: figure fig:bbg-exr-lyman {fig=a1-12-exr-lyman width=0.8}
Bước sóng khi đứng yên của Lyman alpha ($\qty{121.6}{nm}$) và H alpha ($\qty{656.3}{nm}$), và Lyman alpha quan sát được ở $\qty{1580}{nm}$. Trục bước sóng theo thang logarit, với các vùng tử ngoại, nhìn thấy và hồng ngoại.
:::

::: exercise exr:bbg-faster (Nhanh hơn ánh sáng?) {level=2 kind=computation}
Một thiên hà ngày nay ở cách $\qty{20e9}{ly}$. (a) Tìm tốc độ lùi xa của nó theo @eq:bbg-hubble-parameter, dưới dạng bội số của $c$. (b) Một người bạn nói điều này vi phạm thuyết tương đối. Giải thích vì sao không phải vậy. (c) Ánh sáng mà nó phát ra hôm nay, hướng về phía ta, lúc đầu lại xa ta hơn. Giải thích vì sao. (d) Dù vậy ta vẫn thấy thiên hà, ở $z = 2.6$, nhờ ánh sáng rời nó cách đây 11,3 tỉ năm. Khi đó vũ trụ bao nhiêu tuổi, và hệ số tỉ lệ là bao nhiêu?
:::

## Một quá khứ nóng

::: exercise exr:bbg-box-energy (Chiếc hộp lớn dần) {level=2 kind=computation}
Một chiếc hộp có thành là gương chứa bức xạ vật đen ở $\qty{3000}{K}$. Nó lớn lên cùng vũ trụ 1100 lần theo mỗi chiều. (a) Tìm nhiệt độ lúc cuối. (b) Năng lượng trong mỗi mét khối là $4\sigma T^4/c$. Tìm nó lúc đầu và lúc cuối, và tỉ số của hai giá trị. (c) Số photon trong mỗi mét khối giảm bao nhiêu lần? Dùng hai hệ số đó để tìm số lần mà năng lượng của mỗi photon giảm.
:::

::: exercise exr:bbg-equality (Khi bức xạ thống trị) {level=2 kind=computation}
Ngày nay khối lượng riêng của bức xạ vào khoảng 1/3500 khối lượng riêng của vật chất. (a) Theo @eq:bbg-density-ratio, hai đại lượng bằng nhau ở hệ số tỉ lệ nào? Tìm $z$ ở đó. (b) Ở $z$ nào bức xạ đặc gấp 10 lần vật chất? (c) Tìm nhiệt độ của bức xạ ở thời điểm đó.
:::

## Bức xạ phông vi sóng vũ trụ

::: exercise exr:bbg-penzias (Xa ngoài đuôi phổ) {level=2 kind=computation}
Penzias và Wilson đo ở $\lambda = \qty{7.35}{cm}$, xa đỉnh phổ (@fig:bbg-exr-penzias). (a) Tìm $hc/(\lambda k_\mathrm{B} T)$ cho CMB ở bước sóng đó. Nó lớn hay nhỏ? (b) Theo @eq:spc-planck, tìm tỉ số của $B_\lambda$ ở $\qty{7.35}{cm}$ với $B_\lambda$ ở đỉnh, $\qty{1.063}{mm}$. (c) Vì sao tín hiệu ở 7,35 cm yếu đến vậy, và vì sao người ta vẫn tìm thấy nó ở đó?
:::

::: figure fig:bbg-exr-penzias {fig=a1-12-exr-penzias width=0.8}
Phổ vật đen ở $\qty{2.725}{K}$ theo bước sóng, so với đỉnh của nó ở $\qty{1.063}{mm}$. Chấm thứ hai đánh dấu $\qty{7.35}{cm}$, bước sóng của Penzias và Wilson.
:::

::: exercise exr:bbg-cmb-energy (Bức xạ phông nặng bao nhiêu?) {level=2 kind=computation}
(a) Tìm năng lượng trong mỗi mét khối của CMB ngày nay, $4\sigma T_0^4/c$. (b) Chia nó cho $c^2$ để được một khối lượng riêng. (c) Khối lượng riêng trung bình của vật chất ngày nay là $\qty{2.69e-27}{kg/m^3}$. Nó lớn gấp bao nhiêu lần? (d) Bài đọc nói rằng bức xạ vào khoảng 1/3500 vật chất. Phần nào của bức xạ bị thiếu trong đáp số của bạn?
:::

::: exercise exr:bbg-dipole-year (Trái Đất trong lưỡng cực) {level=1 kind=computation}
Trái Đất đi quanh Mặt Trời với tốc độ $\qty{29.8}{km/s}$. (a) Theo @eq:bbg-dipole, tìm sự thay đổi của lưỡng cực mà chuyển động này tạo ra, tính bằng milikelvin. (b) Trong một năm, chuyển động của Trái Đất quay ngược hướng. Lưỡng cực mà một vệ tinh gần Trái Đất thấy thay đổi thế nào trong năm? (c) COBE đã thấy sự thay đổi hằng năm này. Vì sao nó là một phép thử tốt cho thiết bị?
:::

## Ba phút đầu tiên

::: exercise exr:bbg-helium-energy (Các ngôi sao không đủ sức) {level=2 kind=estimation}
Coi như Ngân Hà đã chiếu sáng với độ trưng gấp $3 \times 10^{10}$ lần Mặt Trời trong 10 tỉ năm. Vật chất thường của nó vào khoảng $6 \times 10^{10}$ khối lượng Mặt Trời. (a) Tìm năng lượng nó đã phát ra. (b) Việc tạo heli từ hiđrô giải phóng $0.00685$ khối lượng thành năng lượng (@eq:str-mass-defect). Thiên hà đã tạo ra bao nhiêu khối lượng heli? (c) Lượng đó là bao nhiêu phần vật chất thường của nó? So sánh với $Y_\mathrm{p} = 0.245$. (d) Điều này nói gì về nguồn gốc của phần lớn heli?
:::

::: exercise exr:bbg-np-freeze (Tỉ số trước khi đóng băng) {level=1 kind=computation}
(a) Tìm tỉ số $n/p$ của @eq:bbg-np-equilibrium ở $k_\mathrm{B} T = \qty{1}{MeV}$, $\qty{0.8}{MeV}$ và $\qty{0.7}{MeV}$. (b) Tìm nhiệt độ theo kelvin ứng với $k_\mathrm{B} T = \qty{0.7}{MeV}$, với $k_\mathrm{B} = \qty{8.617e-5}{eV/K}$. (c) Ở @fig:bbg-np-ratio tỉ số chững lại ở $n/p = 0.18$ khoảng 10 giây sau lúc bắt đầu. Neutron tự do phân rã với thời gian sống trung bình $\qty{878.4}{s}$, và mỗi neutron thành một proton. Đơteri hình thành khoảng 190 giây sau đó. Khi ấy tỉ số là bao nhiêu? Coi số neutron giảm theo $e^{-t/\tau}$.
:::

::: exercise exr:bbg-helium-ratio (Từ tỉ số tới tỉ phần) {level=1 kind=computation}
@fig:bbg-exr-helium vẽ @eq:bbg-helium-fraction. (a) Đọc $Y$ ứng với $n/p = 1/5$, $1/6$ và $1/7$, rồi kiểm tra từng giá trị bằng công thức. (b) Giải công thức để tìm $n/p$ theo $Y$. (c) Tìm tỉ số $n/p$ cho giá trị đo được $Y_\mathrm{p} = 0.245$. Đó là một neutron cho bao nhiêu proton?
:::

::: figure fig:bbg-exr-helium {fig=a1-12-exr-helium width=0.5}
Tỉ phần khối lượng của heli theo tỉ số neutron trên proton lúc đơteri hình thành, $Y = 2x/(1 + x)$. Các chấm đánh dấu $n/p = 1/5$, $1/6$ và $1/7$, còn đường mảnh là giá trị đo được $Y_\mathrm{p} = 0.245$.
:::

::: exercise exr:bbg-deuterium (Cân vật chất thường) {level=2 kind=computation}
Gần giá trị đo được, tỉ phần đơteri còn lại sau những phút đầu tiên là $\mathrm{D/H} = 2.6 \times 10^{-5} \, (6/\eta_{10})^{1.6}$, trong đó $\eta_{10}$ là số nucleon cho mỗi $10^{10}$ photon [@steigman2012]. (a) Tìm $\eta_{10}$ ứng với giá trị đo được $\mathrm{D/H} = 2.527 \times 10^{-5}$ [@cooke2018]. (b) Khối lượng riêng của vật chất thường là $\Omega_\mathrm{b} h^2 = \eta_{10}/273.9$. Hãy tìm nó. (c) CMB cho $\Omega_\mathrm{b} h^2 = 0.02237$ [@planck2020]. Hai giá trị khác nhau bao nhiêu phần trăm? (d) $\mathrm{D/H}$ thay đổi bao nhiêu phần trăm nếu $\eta_{10}$ tăng 10 phần trăm?
:::

## Tuổi và số phận

::: exercise exr:bbg-ages (Chỗ cho những ngôi sao già nhất) {level=2 kind=data}
@fig:bbg-exr-ages cho thấy thời gian Hubble ứng với ba giá trị của hằng số Hubble. (a) Tìm $1/H_0$ theo tỉ năm với $H_0 = 67.4$, 70 và $\qty{73}{km/s/Mpc}$. (b) Trong mô hình Planck tuổi bằng 0,951 thời gian Hubble. Lấy cùng thừa số đó cho cả ba, rồi tìm ba tuổi. (c) Một cụm sao cầu có tuổi $13.3 \pm 0.5$ tỉ năm. Những tuổi nào trong ba tuổi trên còn chỗ cho nó? (d) Vì sao một hằng số Hubble lớn hơn làm bài toán về những ngôi sao già nhất khó hơn?
:::

::: figure fig:bbg-exr-ages {fig=a1-12-exr-ages width=0.5}
Thời gian Hubble ứng với ba giá trị của $H_0$, bên cạnh tuổi của vũ trụ trong mô hình Planck và tuổi của một cụm sao cầu già. Vạch mảnh trên mỗi thanh nằm ở 0,951 chiều dài của nó.
:::

::: exercise exr:bbg-sn (Một siêu tân tinh ở xa) {level=2 kind=computation}
Một siêu tân tinh loại Ia ở $z = 0.5$ đạt cực đại ở cấp sao biểu kiến $m = 23.03$. Lấy cấp sao tuyệt đối của nó ở cực đại là $M = -19.3$. (a) Tìm môđun khoảng cách của nó, và khoảng cách theo @eq:dst-distance-modulus tính bằng megaparsec. (Đây là khoảng cách độ trưng, khoảng cách mà thông lượng cho biết.) (b) Trong một vũ trụ chỉ có vật chất, khoảng cách độ trưng là $d = 2 (c/H_0)(1 + z)(1 - 1/\sqrt{1 + z})$, với $c/H_0 = \qty{4448}{Mpc}$. Tìm nó ở $z = 0.5$, và cấp sao mà siêu tân tinh sẽ có ở đó. (c) Siêu tân tinh thật mờ hơn bao nhiêu cấp sao? @fig:bbg-exr-sn cho thấy ba mô hình.
:::

::: figure fig:bbg-exr-sn {fig=a1-12-exr-sn width=0.8}
Môđun khoảng cách theo dịch chuyển đỏ cho mô hình Planck, một vũ trụ chỉ có vật chất và một vũ trụ trống rỗng, tất cả với $H_0 = \qty{67.4}{km/s/Mpc}$. Chấm là một siêu tân tinh ở $z = 0.5$ với môđun khoảng cách 42,33.
:::

::: exercise exr:bbg-doubling (Tương lai xa) {level=1 kind=computation}
Khi năng lượng tối chiếm ưu thế, hệ số tỉ lệ tăng theo $a \propto e^{H_\Lambda t}$, với $H_\Lambda = H_0 \sqrt{\Omega_\Lambda}$ và $\Omega_\Lambda = 0.685$. (a) Tìm $1/H_\Lambda$ theo tỉ năm. (b) Tìm thời gian để $a$ tăng gấp đôi. (c) Khoảng cách giữa hai thiên hà ở xa tăng lên bao nhiêu lần sau 50 tỉ năm? Sau 100 tỉ năm?
:::

::: exercise exr:bbg-program (Tìm tuổi bằng chương trình) {level=3 kind=computation}
Viết một chương trình ngắn lấy tích phân sự tăng trưởng của hệ số tỉ lệ ngược từ ngày nay. Trong đơn vị với $H_0 = 1$, tốc độ là $\dot a = a \sqrt{\Omega_\mathrm{m}/a^3 + \Omega_\Lambda + (1 - \Omega_\mathrm{m} - \Omega_\Lambda)/a^2}$. (a) Đi lùi theo thời gian từ $a = 1$ cho đến khi $a$ nhỏ hơn $10^{-4}$, và tìm tuổi theo đơn vị $1/H_0$. (b) Chạy nó cho trường hợp chỉ có vật chất, $\Omega_\mathrm{m} = 1$ và $\Omega_\Lambda = 0$, rồi kiểm tra rằng bạn được $2/3$. (c) Chạy nó với $\Omega_\mathrm{m} = 0.315$ và $\Omega_\Lambda = 0.685$, rồi cho tuổi theo năm. (d) Tìm thời gian kể từ lúc $\dot a$ nhỏ nhất.
:::

## Thực hành: nhiệt độ của vũ trụ

::: exercise exr:bbg-sensitive (Đỉnh nhạy tới mức nào?) {level=2 kind=data}
(a) Với cường độ trên mỗi đơn vị tần số, đỉnh của một vật đen nằm ở $\nu_\mathrm{max} = \qty{58.79}{GHz/K} \times T$. Tìm nó ở $T = \qty{2.725}{K}$, theo GHz và theo số sóng tính bằng $\mathrm{cm^{-1}}$. Điểm FIRAS nào nằm gần nhất? (b) Ở một giá trị $h\nu/k_\mathrm{B}T$ cố định, @eq:bbg-planck-nu tăng theo $T^3$. Cường độ đỉnh tăng bao nhiêu phần trăm nếu $T$ tăng từ $\qty{2.725}{K}$ lên $\qty{2.735}{K}$? (c) Đỉnh vào khoảng 383,5 megajansky trên steradian, và sai số của nó là 18 kilojansky trên steradian. Thay đổi ở (b) gấp bao nhiêu lần sai số?
:::

::: exercise exr:bbg-chi2-errors (Nếu các sai số sai) {level=2 kind=data}
Bài thực hành tìm được $\chi^2 = 45.1$ với 42 bậc tự do, và $T$ có độ bất định $\qty{8}{\micro K}$. (a) Tìm $\chi^2$ cho mỗi bậc tự do. (b) Giả sử mọi độ bất định trong bảng đều được nhân đôi. Khi đó $\chi^2$ thấp nhất là bao nhiêu, và độ bất định của $T$ là bao nhiêu? (c) Giả sử thay vào đó mọi độ bất định đều giảm một nửa. Tìm $\chi^2$ thấp nhất cho mỗi bậc tự do, và nói nó cho biết gì về phép khớp. (d) Vì sao không phép khớp nào với các điểm này tìm được sai số của nhiệt kế?
:::

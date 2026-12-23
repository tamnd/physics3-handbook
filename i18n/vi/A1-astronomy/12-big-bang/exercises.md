---
title: Bài tập
source: content/A1-astronomy/12-big-bang/exercises.md
source_hash: cdbd75bc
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

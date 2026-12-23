---
title: "Photon: đếm ánh sáng"
source: content/Q1-modern-physics/04-photoelectric-effect/05-pho-photons.md
source_hash: "23a7a686"
translator: agent
reviewed_by: ""
---

Bút laser lục cho một chùm sáng mảnh và đều. Nếu ánh sáng đến theo từng lượng tử, chùm sáng này là một dòng photon. Công suất của nó bằng số photon mỗi giây nhân với năng lượng của một photon. Đó là bao nhiêu photon? Mục này đếm các photon trong các chùm sáng và cho mỗi photon động lượng của nó. Sau đó mục mô tả ống nhân quang điện, thiết bị đếm từng photon một. Mục kết thúc với tên gọi của photon.

## Thông lượng photon

Một chùm sáng có công suất $P$ và bước sóng $\lambda$ mang

$$
\dot{N} = \frac{P}{h\nu} = \frac{P\lambda}{hc}
$$ {#eq:pho-flux}

photon mỗi giây, đây là **thông lượng photon**. Công thức đúng với ánh sáng có một bước sóng. Với ánh sáng có một phổ, hãy cộng các photon của mỗi dải bước sóng, như @ex:pho-sun-photons làm.

::: example ex:pho-laser-flux (Các photon của một laser lục)
Một bút laser lục phát ra $\qty{1.00}{mW}$ tại $\qty{532}{nm}$. Có bao nhiêu photon rời nó mỗi giây?

Một photon có $hc/\lambda = (\qty{1239.84}{eV.nm})/(\qty{532}{nm}) = \qty{2.331}{eV}$, tức là $\qty{3.734e-19}{J}$. Theo @eq:pho-flux, $\dot{N} = (\qty{1.00e-3}{W})/(\qty{3.734e-19}{J}) = 2{,}68 \times 10^{15}$ photon mỗi giây. Nếu bút bật trong một micrô giây, $2{,}68 \times 10^{9}$ photon rời nó. Một chùm sáng mà mắt có thể thấy có nhiều photon tới mức các bậc $h\nu$ không lộ ra trong công suất của nó.
:::

::: example ex:pho-sun-photons (Các photon của ánh sáng Mặt Trời)
Phía trên khí quyển, ở khoảng cách của Trái Đất, Mặt Trời cho $\qty{1366}{W/m^2}$ (bảng của bộ số liệu `solar-am0`, mà Chương 3 đã dùng). Có bao nhiêu photon chiếu vào $\qty{1}{cm^2}$ mỗi giây?

Các photon của mỗi dải hẹp từ $\lambda$ đến $\lambda + \mathrm{d}\lambda$ thêm vào $E_\lambda\lambda\,\mathrm{d}\lambda/(hc)$, trong đó $E_\lambda$ là độ rọi trên một đơn vị bước sóng. Tổng trên toàn bảng, từ $\qty{0.12}{\micro m}$ đến $\qty{1000}{\micro m}$, là $6{,}53 \times 10^{21}$ photon trên mét vuông và giây, tức là $6{,}53 \times 10^{17}$ trên xentimét vuông. Năng lượng trung bình của photon ánh sáng Mặt Trời là $\qty{1366}{W/m^2}/(6{,}53 \times 10^{21}\ \mathrm{m^{-2}\,s^{-1}}) = \qty{2.09e-19}{J}$, tức là $\qty{1.30}{eV}$. Đó là năng lượng của photon $\qty{950}{nm}$, trong vùng hồng ngoại gần.
:::

@fig:pho-photon-counts so sánh các thông lượng photon trên 13 bậc độ lớn. Vì sao năm 1900 không ai thấy các photon? Các đầu dò thời đó thu năng lượng của nhiều photon cùng một lúc: mắt, kính ảnh và pin nhiệt điện. Vì vậy chùm sáng trông như một sóng trơn. Các photon chỉ lộ ra khi đầu dò có thể ghi nhận từng photon một.

::: figure fig:pho-photon-counts {fig=q1-04-photon-counts width=1}
Các thông lượng photon, trên một thang lôgarit. Các giá trị đến từ @eq:pho-flux: Mặt Trời từ bảng của bộ số liệu `solar-am0`, laser tại $\qty{532}{nm}$, chớp sáng của mắt từ Hecht, Shlaer và Pirenne (@sec:pho-applications), và số đếm tối của một ống nhân quang điện, một giá trị điển hình cho một ống nhỏ.
:::

## Động lượng của một photon

Một xung ánh sáng có năng lượng $E$ mang động lượng $p = E/c$ (@eq:fst-light-momentum). Một photon có $E = h\nu$, nên nó mang

$$
p = \frac{h\nu}{c} = \frac{h}{\lambda}.
$$ {#eq:pho-momentum}

Hệ thức này suy ra từ hệ thức năng lượng-động lượng của Chương 2 với $m = 0$, và nó đúng với photon trong chân không. Photon $\qty{532}{nm}$ có $p = (\qty{6.626e-34}{J.s})/(\qty{532e-9}{m}) = \qty{1.246e-27}{kg.m/s}$. Chùm sáng của @ex:pho-laser-flux mang $2{,}68 \times 10^{15}$ photon như vậy mỗi giây. Vì vậy vật hấp thụ nhận chùm sáng chịu lực $\dot{N}p = P/c = \qty{3.34e-12}{N}$, lực của @eq:fst-light-force. Động lượng của một photon quá nhỏ để thấy được trên một vật mà ta có thể cầm. Nó lộ ra khi photon va vào electron (Chương 5).

## Ống nhân quang điện

**Ống nhân quang điện** biến một photon thành một xung dòng điện mà mạch điện có thể đếm, @fig:pho-pmt. Photon giải phóng một electron khỏi catốt quang điện. Đây là một lớp mỏng kim loại kiềm, hoặc hợp kim của các kim loại kiềm, ở mặt trong của cửa sổ. Hiệu điện thế khoảng $\qty{100}{V}$ kéo electron tới đinốt thứ nhất. Tấm này được phủ một vật liệu phát ra vài electron khi một electron nhanh va vào nó. Mỗi electron này đi tới đinốt tiếp theo, cao hơn $\qty{100}{V}$, và cứ như vậy. Với $\delta$ electron ra cho một electron vào tại mỗi đinốt trong $n$ đinốt, anốt thu được

$$
G = \delta^n
$$ {#eq:pho-pmt-gain}

electron cho mỗi electron của catốt. Công thức đúng khi mỗi đinốt gửi mọi electron của nó tới đinốt tiếp theo và không đinốt nào bị bão hoà. Với $\delta = 4$ và $n = 10$, $G = 4^{10} = 1{,}05 \times 10^{6}$, và xung mang điện tích $1{,}05 \times 10^{6} \times \const{e} = \qty{1.68e-13}{C}$. Nếu nó đến trong $\qty{5}{ns}$, dòng điện là $\qty{34}{\micro A}$, và trên $\qty{50}{\ohm}$ nó cho một xung $\qty{1.7}{mV}$, dễ đếm.

::: figure fig:pho-pmt {fig=q1-04-pmt width=1}
Một ống nhân quang điện, một hình phác không theo tỉ lệ. Một photon giải phóng một electron khỏi catốt quang điện. Mỗi đinốt, cao hơn đinốt trước khoảng $\qty{100}{V}$, phát ra vài electron cho mỗi electron va vào nó, và anốt thu một xung khoảng một triệu electron.
:::

Không phải mọi photon đều giải phóng electron. **Hiệu suất lượng tử** là tỉ lệ các photon cho ra một electron. Nó bằng 20 đến 30 phần trăm với các catốt quang điện tốt nhất trong ánh sáng lam, và nhỏ hơn trong ánh sáng đỏ. Và không phải mọi xung đều đến từ photon. Ở nhiệt độ phòng, một vài electron rời catốt chỉ nhờ năng lượng nhiệt của chúng. Các số đếm tối này quyết định ánh sáng yếu nhất mà ống có thể đo. Các ống nhân quang điện đầu tiên được chế tạo vào những năm 1930, và chúng sớm đếm được từng photon của ánh sáng nhìn thấy.

## Từng photon một

Năm 1909 Geoffrey Taylor, một nhà nghiên cứu trẻ ở Cambridge, chụp ảnh bóng của một cây kim trong ánh sáng yếu [@taylor1909]. Ánh sáng yếu tới mức lần phơi sáng dài nhất mất khoảng 2000 giờ, tức ba tháng. Bóng của cây kim có các vân giao thoa, và vân giao thoa đến từ sóng. Giả sử ánh sáng là một dòng photon chỉ giao thoa với nhau. Khi đó các vân có thể mờ đi trong ánh sáng yếu nhất, nơi các photon cách xa nhau. Nhưng Taylor thấy các vân sắc nét trong ánh sáng yếu nhất như trong ánh sáng mạnh. Theo các ước lượng sau này, trong thiết bị của ông trung bình có ít hơn nhiều so với một photon tại mỗi thời điểm.

Máy ảnh hiện đại đếm từng photon cho thấy ảnh được tạo dần như thế nào, @fig:pho-photon-buildup. Mỗi photon cho một chấm, tại một chỗ ngẫu nhiên. Xác suất có một chấm tại một chỗ tỉ lệ với cường độ của sóng tại chỗ đó. Với 20 chấm thì chưa có hình mẫu nào; với 2000 chấm thì các vân hiện ra. Photon và sóng không phải là hai lí thuyết mà một trong hai là sai: sóng cho xác suất, còn photon cho sự kiện. Tập Q2 phát triển quy tắc này.

::: figure fig:pho-photon-buildup {fig=q1-04-photon-buildup width=1 interactive=photon-buildup}
Một mô phỏng, không phải một phép đo: ảnh của hai khe, được tạo từ từng photon. Mỗi photon rơi vào một chỗ được chọn ngẫu nhiên với xác suất tỉ lệ với cường độ của sóng. Từ trái sang phải, 20, 200, 2000 và 20000 photon, và biểu đồ tần suất của 20000 photon cùng cường độ của sóng (đường cong).
:::

## Tên gọi

Einstein gọi lượng tử của ánh sáng là lượng tử ánh sáng, Lichtquant. Từ photon đến từ nhà hoá học Gilbert Lewis, người đề xuất nó trong một lá thư gửi tạp chí Nature năm 1926 [@lewis1926]. Photon của ông không phải là lượng tử của Einstein: ông nghĩ tới một nguyên tử ánh sáng không bao giờ được tạo ra hay bị phá huỷ. Ý tưởng đó thất bại, vì các nguyên tử tạo ra và phá huỷ photon trong mỗi lần phát xạ và hấp thụ, nhưng cái tên thì ở lại. Năm 1927, hội nghị Solvay lần thứ năm ở Brussels có tên "Electron và photon", và từ này được dùng rộng rãi ngay sau đó.

::: check chk:pho-photons
1. Một bút laser đỏ $\qty{1.00}{mW}$ tại $\qty{650}{nm}$ phát ra bao nhiêu photon mỗi giây? Số này lớn hơn hay nhỏ hơn so với bút laser lục của @ex:pho-laser-flux, và vì sao?
2. Một ống nhân quang điện có 12 đinốt với $\delta = 3{,}5$. Tìm hệ số khuếch đại của nó.
3. Trong @fig:pho-photon-buildup, một đầu dò đếm tổng số mọi photon, không ghi vị trí, sẽ cho thấy gì khi các photon đến?
:::

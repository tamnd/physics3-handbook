---
title: Bài tập
source: content/E1-electricity-and-magnetism/06-current/exercises.md
source_hash: "111177b3"
translator: agent
reviewed_by: ""
---

Lấy các hằng số ở cuối sách. Với đồng, lấy mật độ electron tự do $n = \qty{8.47e28}{m^-3}$ và $\rho = \qty{1.68e-8}{Ω m}$ ở $\qty{20}{°C}$. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Dòng điện và mật độ dòng điện

::: exercise exr:cur-charger {level=1 kind=computation}
Một bộ sạc điện thoại cho dòng điện $\qty{2.0}{A}$ trong $\qty{1.5}{h}$. (a) Có bao nhiêu điện lượng đi qua dây cáp? (b) Điện lượng đó ứng với bao nhiêu electron?
:::

::: exercise exr:cur-beam {level=1 kind=computation}
Một chùm electron trong một ống chân không mang dòng điện $\qty{1.0}{mA}$. Các electron chuyển động với tốc độ $\qty{3.0e7}{m/s}$. (a) Mỗi giây có bao nhiêu electron đập vào cuối ống? (b) Mỗi mét của chùm có bao nhiêu electron?
:::

::: exercise exr:cur-step {level=1 kind=computation}
Một dây đồng đường kính $\qty{2.0}{mm}$ được nối với một dây đồng đường kính $\qty{1.0}{mm}$, và một dòng điện không đổi $\qty{5.0}{A}$ chạy qua cả hai dây. Với mỗi dây, hãy tìm (a) mật độ dòng điện, (b) tốc độ trôi, (c) điện trường trong kim loại. (d) Vì sao cường độ dòng điện trong hai dây phải bằng nhau?
:::

::: exercise exr:cur-aluminium-drift {level=2 kind=computation}
Mỗi nguyên tử nhôm góp ba electron tự do cho kim loại. Nhôm có khối lượng riêng $\qty{2.70e3}{kg/m^3}$ và khối lượng mol $\qty{26.98}{g/mol}$. (a) Tìm mật độ $n$ của các electron tự do. (b) Một dây nhôm đường kính $\qty{2.0}{mm}$ mang dòng điện $\qty{10}{A}$. Tìm tốc độ trôi. (c) Tốc độ này lớn hơn hay nhỏ hơn trong một dây đồng cùng cỡ với cùng dòng điện, và vì sao?
:::

::: exercise exr:cur-leaky-sphere {level=3 kind=derivation}
Một quả cầu kim loại tích điện đặt trong không khí, mà không khí dẫn điện một chút: ở gần mặt đất, khi trời quang, không khí có độ dẫn điện vào khoảng $\sigma = \qty{1e-14}{S/m}$. Độ điện thẩm của nó bằng độ điện thẩm của chân không. (a) Quả cầu có điện tích $Q$. Dùng định luật Gauss (Chương 3) và $\mathbf{J} = \sigma\mathbf{E}$ để tìm dòng điện rời quả cầu qua một mặt cầu bán kính bất kì bao quanh nó. (b) Dùng @eq:cur-continuity để chỉ ra rằng $\mathrm{d}Q/\mathrm{d}t = -Q/\tau$, với $\tau = \epsilon_0/\sigma$. (c) Giải phương trình này, và tìm $\tau$ đối với không khí. (d) Vì sao một điện nghiệm tích điện ở Chương 1 mất điện tích trong vài phút vào một ngày ẩm?
:::

## Điện trở và điện trở suất

::: exercise exr:cur-pt100 {level=1 kind=context}
Một nhiệt kế điện trở platin có điện trở $\qty{100.0}{Ω}$ ở $\qty{0}{°C}$, và platin có $\alpha = \qty{3.85e-3}{1/K}$ cho độ biến thiên tính từ $\qty{0}{°C}$. (a) Điện trở $\qty{138.5}{Ω}$ ứng với nhiệt độ nào? (b) Điện trở $\qty{109.6}{Ω}$ ứng với nhiệt độ nào? (c) Một máy đo rẻ tiền cộng thêm $\qty{0.4}{Ω}$ điện trở dây nối vào số đọc. Điều này gây ra sai số bao nhiêu cho nhiệt độ?
:::

::: exercise exr:cur-filament {level=2 kind=data}
Dùng kết quả của @lab:cur-resistivity-data: ở $\qty{2600}{K}$, điện trở suất của vonfram lớn gấp 15 lần ở $\qty{293}{K}$. Một bóng đèn tiêu thụ $\qty{60}{W}$ ở $\qty{230}{V}$ khi dây tóc của nó ở $\qty{2600}{K}$. (a) Tìm điện trở của dây tóc nóng. (b) Tìm điện trở của dây tóc nguội, và cường độ dòng điện cùng công suất ở thời điểm bạn bật đèn. Bỏ qua sự thay đổi kích thước của dây tóc theo nhiệt độ. (c) Dây tóc có đường kính $\qty{30}{\mu m}$. Dùng bảng ở @sec:cur-ohm để tìm chiều dài của nó. Vì sao người ta cuộn nó thành lò xo?
:::

::: exercise exr:cur-drude-aluminium {level=2 kind=computation}
Dùng mật độ electron của @exr:cur-aluminium-drift và $\rho = \qty{2.65e-8}{Ω m}$ đối với nhôm. (a) Tìm thời gian trung bình $\tau$ giữa hai va chạm trong mô hình Drude. (b) Các electron ở năng lượng Fermi của nhôm chuyển động với tốc độ vào khoảng $\qty{2.0e6}{m/s}$. Với tốc độ này, hãy tìm quãng đường tự do trung bình, và so sánh nó với khoảng cách $n_\mathrm{a}^{-1/3}$ giữa các nguyên tử, trong đó $n_\mathrm{a}$ là mật độ nguyên tử.
:::

::: exercise exr:cur-tapered {level=3 kind=derivation}
Một thanh có điện trở suất $\rho$ và chiều dài $L$. Tiết diện của nó là một hình tròn có bán kính tăng đều từ $a$ ở một đầu tới $b$ ở đầu kia, như @fig:cur-exr-tapered cho thấy. (a) Cắt thanh thành những lát mỏng có bề dày $\mathrm{d}x$. Mỗi lát là một đoạn dây ngắn như ở @eq:cur-wire-resistance, và các lát nối tiếp nhau, nên điện trở của chúng cộng lại. Chứng minh rằng $R = \rho L/(\pi a b)$. (b) Kiểm tra kết quả với $b = a$. (c) Tìm $R$ của một thanh đồng dài $\qty{10}{cm}$ với $a = \qty{0.50}{mm}$ và $b = \qty{1.0}{mm}$. (d) Cách làm này giả thiết rằng mật độ dòng điện đều trên mỗi lát. Điều đó có đúng hoàn toàn không? Khi nào nó là một phép gần đúng tốt?
:::

::: figure fig:cur-exr-tapered {fig=e1-06-exr-tapered width=0.6}
Một thanh có bán kính tăng từ $a$ tới $b$ dọc theo chiều dài $L$ của nó, và một lát mỏng của thanh ở khoảng cách $x$ tính từ đầu hẹp (@exr:cur-tapered).
:::

## Suất điện động và công suất

::: exercise exr:cur-extension-cord {level=1 kind=context}
Một dây nối dài dài $\qty{20}{m}$. Nó có hai lõi đồng, mỗi lõi có tiết diện $\qty{1.5}{mm^2}$; dòng điện đi ra theo một lõi và đi về theo lõi kia. Một lò sưởi lấy dòng điện $\qty{10}{A}$ qua dây này. Tìm (a) điện trở của dây nối, (b) hiệu điện thế mà dây nối lấy mất của lò sưởi, (c) công suất làm nóng dây nối. (d) Vì sao bạn phải tháo hết dây nối khỏi lô cuốn trước khi dùng nó cho một dòng điện lớn?
:::

::: exercise exr:cur-ohm-formula {level=2 kind=derivation}
Ohm thấy rằng số đọc $X$ ứng với kim nam châm trong thí nghiệm của ông khớp với $X = a/(b + x)$ cho một dây thử có chiều dài $x$ (@xp:cur-ohm). Hãy mô hình hóa cặp nhiệt điện của ông bằng một suất điện động $\mathcal{E}$ có điện trở trong $r$, lấy dây thử có tiết diện $A$ và điện trở suất $\rho$, và coi $X = kI$ với $k$ là một hằng số. (a) Chứng minh rằng mô hình này cho công thức của Ohm, và tìm $a$ và $b$. (b) Giải thích vì sao $a$ thay đổi khi Ohm thay đổi nhiệt độ của các mối hàn, còn $b$ thì không.
:::

::: exercise exr:cur-cell-record {level=2 kind=data}
Dùng bản ghi mẫu của @lab:cur-cell-resistance, với $\mathcal{E} = \qty{1.582}{V}$ và $r = \qty{0.161}{Ω}$. (a) Tìm cường độ dòng điện đoản mạch và công suất lớn nhất mà pin có thể cung cấp cho một tải. (b) Một bóng đèn pin $\qty{3.0}{Ω}$ được nối với pin. Tìm cường độ dòng điện qua đèn, công suất của đèn và hiệu suất. (c) Một pin cũ có $\mathcal{E} = \qty{1.48}{V}$ và $r = \qty{0.9}{Ω}$. Nó cung cấp công suất bao nhiêu cho cùng bóng đèn đó?
:::

::: exercise exr:cur-two-loads {level=3 kind=derivation}
Một nguồn có suất điện động $\mathcal{E}$ và điện trở trong $r$. (a) Chứng minh rằng hai tải khác nhau $R_1$ và $R_2$ nhận cùng một công suất từ nguồn khi và chỉ khi $R_1R_2 = r^2$. (b) Một nguồn có $r = \qty{2.0}{Ω}$ cung cấp $\qty{8.0}{W}$ cho một tải $\qty{1.0}{Ω}$. Tải nào khác nhận cùng công suất đó? (c) Tìm $\mathcal{E}$, và hiệu suất ứng với mỗi tải.
:::

## Mạch điện

::: exercise exr:cur-network {level=1 kind=computation}
Một điện trở $R_1 = \qty{6.0}{Ω}$ mắc nối tiếp với một cặp điện trở mắc song song, $R_2 = \qty{12}{Ω}$ và $R_3 = \qty{4.0}{Ω}$. Mạng này được nối với một nguồn lí tưởng $\qty{12}{V}$. Tìm (a) điện trở tương đương, (b) cường độ dòng điện do nguồn cung cấp, (c) cường độ dòng điện và công suất của mỗi điện trở.
:::

::: exercise exr:cur-meter-design {level=2 kind=context}
Cuộn dây quay của một đồng hồ đo cũ lệch hết thang đo khi có dòng điện $\qty{1.0}{mA}$, và điện trở của nó là $\qty{50}{Ω}$. (a) Điện trở nào, mắc song song với cuộn dây, biến nó thành một ampe kế có thang đo $\qty{1.0}{A}$? (b) Điện trở nào, mắc nối tiếp với cuộn dây, biến nó thành một vôn kế có thang đo $\qty{10}{V}$? (c) Tìm điện trở của mỗi dụng cụ đo, và cho biết vì sao mỗi giá trị đó phù hợp với công dụng của nó.
:::

::: exercise exr:cur-bridge {level=2 kind=derivation}
Trong một cầu Wheatstone, $R_1$ và $R_2$ mắc nối tiếp vào hai cực của một nguồn, và $R_3$ và $R_4$ mắc nối tiếp vào hai cực của cùng nguồn đó. Một đồng hồ đo nhạy nối điểm giữa $R_1$ và $R_2$ với điểm giữa $R_3$ và $R_4$. (a) Chứng minh rằng không có dòng điện chạy qua đồng hồ khi và chỉ khi $R_1/R_2 = R_3/R_4$. (b) Với $R_1 = \qty{100}{Ω}$, $R_2 = \qty{150}{Ω}$ và $R_3 = \qty{220}{Ω}$, giá trị $R_4$ nào làm cầu cân bằng? (c) Vì sao sự cân bằng không phụ thuộc vào suất điện động của nguồn, hay vào điện trở của đồng hồ?
:::

::: exercise exr:cur-mixed-cells {level=3 kind=computation}
Một pin mới có $\mathcal{E}_1 = \qty{1.60}{V}$ và $r_1 = \qty{0.20}{Ω}$ và một pin cũ có $\mathcal{E}_2 = \qty{1.45}{V}$ và $r_2 = \qty{0.80}{Ω}$ được mắc song song, cực dương nối với cực dương, và cấp điện cho một bóng đèn $\qty{2.0}{Ω}$. (a) Dùng các quy tắc của Kirchhoff để tìm cường độ dòng điện qua mỗi pin và qua bóng đèn. (b) Bây giờ bỏ bóng đèn ra. Dòng điện nào chạy vòng quanh hai pin, và nó lãng phí công suất bao nhiêu? (c) Vì sao bạn không được dùng lẫn pin cũ và pin mới trong một đèn pin?
:::

## Mạch RC

::: exercise exr:cur-wiper {level=1 kind=context}
Thời gian trễ của cần gạt nước ô tô được đặt bởi một tụ điện $\qty{47}{\mu F}$ nạp điện qua một điện trở $\qty{100}{kΩ}$. Cần gạt chuyển động khi tụ điện đạt tới một nửa suất điện động. (a) Tìm hằng số thời gian. (b) Tìm thời gian trễ. (c) Điện trở nào cho thời gian trễ $\qty{10}{s}$?
:::

::: exercise exr:cur-rc-record {level=2 kind=data}
Dùng bản ghi mẫu của @lab:cur-rc-discharge, với $C = \qty{107}{\mu F}$. (a) Tìm $RC$ chỉ từ hai số đọc tại $t = 0$ và $t = \qty{2.0}{s}$. Vì sao phép khớp của thí nghiệm là một cách làm tốt hơn? (b) Tìm thời gian để hiệu điện thế giảm một nửa, và kiểm tra nó bằng bảng số liệu. (c) Tìm năng lượng của tụ điện tại $t = 0$ và tại $t = \qty{1.0}{s}$. Phần chênh lệch đã đi đâu?
:::

::: exercise exr:cur-rc-steps {level=3 kind=derivation}
(a) Một tụ điện $C$ có hiệu điện thế $V_a$. Tại $t = 0$, nó được nối qua một điện trở $R$ với một nguồn có suất điện động $V_b$. Chứng minh rằng nhiệt lượng tỏa ra trong điện trở, cho tới khi tụ điện đạt tới $V_b$, bằng $\frac12 C(V_b - V_a)^2$. (b) Một tụ điện được nạp từ không tới $\mathcal{E}$ theo hai bước: trước hết với một nguồn $\mathcal{E}/2$, sau đó với một nguồn $\mathcal{E}$. Tìm tổng nhiệt lượng, và so sánh nó với @eq:cur-rc-heat. (c) Chứng minh rằng với $N$ bước bằng nhau, nhiệt lượng bằng $\frac12 C\mathcal{E}^2/N$. Điều này cho biết gì về một cách nạp điện cho tụ điện với ít hao phí?
:::

::: exercise exr:cur-pwm {level=2 kind=computation}
Một chân của một vi điều khiển chuyển giữa $\qty{0}{V}$ và $\qty{5.0}{V}$ với tần số $\qty{490}{Hz}$, với thời gian bật và tắt bằng nhau. Nó cấp điện cho một tụ điện $\qty{10}{\mu F}$ qua một điện trở $\qty{10}{kΩ}$, như một bộ lọc thông thấp. (a) Tìm hằng số thời gian và chu kì $T_\mathrm{p}$. (b) Dùng @eq:cur-rc-square để tìm hiệu điện thế cao nhất và thấp nhất của tụ điện ở trạng thái ổn định. (c) So sánh độ thay đổi trong mỗi chu kì với phép gần đúng $V_0T_\mathrm{p}/(4RC)$ của @sec:cur-rc.
:::

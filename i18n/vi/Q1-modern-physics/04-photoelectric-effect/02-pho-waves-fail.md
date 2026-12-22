---
title: Vì sao sóng thất bại
source: content/Q1-modern-physics/04-photoelectric-effect/02-pho-waves-fail.md
source_hash: "039ccd54"
translator: agent
reviewed_by: ""
---

Trong lí thuyết sóng ánh sáng, năng lượng của một chùm sáng trải đều trên mặt sóng của nó, và nó chảy vào kim loại với một tốc độ không đổi. Điện trường của sóng đẩy các electron của kim loại qua lại, và một electron rời đi khi nó đã thu đủ năng lượng. Chương 1 đã làm một phép ước lượng đầu tiên cho thời gian cần cho việc đó (@est:cri-delay). Mục này làm phép ước lượng cho kali, so sánh nó với phép đo của Lawrence và Beams, rồi hỏi năng lượng của một electron bị lắc phụ thuộc thế nào vào công suất và tần số của sóng.

## Năng lượng trên một nguyên tử

Một sóng có cường độ $I$ mang công suất $I$ qua mỗi đơn vị diện tích của mặt sóng. Cho toàn bộ công suất đó bị hấp thụ trong lớp nguyên tử trên cùng của kim loại, và cho mỗi nguyên tử nhận một phần bằng nhau. Đây là trường hợp tốt nhất cho sóng: một kim loại thật phản xạ một phần ánh sáng, và phần còn lại đi vào kim loại vài chục nanômét, nên nó được chia cho nhiều nguyên tử hơn nữa. Một nguyên tử của lớp trên cùng chiếm diện tích $a$ của bề mặt, và nó thu năng lượng $Ia$ mỗi giây. Một electron của nguyên tử có thể rời đi khi nó đã thu được công thoát của kim loại, năng lượng mà nó cần để thoát ra, được định nghĩa ở Mục 3 (@sec:pho-einstein-equation). Vậy độ trễ là

$$
t = \frac{\phi}{Ia},
$$ {#eq:pho-delay}

trong đó $\phi$ là công thoát.

::: example ex:pho-delay (Độ trễ với kali)
Kali có khối lượng riêng $\qty{862}{kg/m^3}$ và khối lượng mol $\qty{39.10}{g/mol}$, và công thoát của nó là $\qty{2.30}{eV}$ [@michaelson1977]. Tìm độ trễ của @eq:pho-delay trong ánh sáng $\qty{1}{W/m^2}$, khoảng cường độ trong một căn phòng được chiếu bằng đèn.

Số nguyên tử trên một đơn vị thể tích là $n = \rho N_\mathrm{A}/M = \qty{1.328e28}{m^-3}$. Mỗi nguyên tử chiếm một hình lập phương cạnh $n^{-1/3} = \qty{0.422}{nm}$, nên một nguyên tử của bề mặt chiếm diện tích $a = n^{-2/3} = \qty{1.78e-19}{m^2}$. Công suất trên một nguyên tử là $Ia = \qty{1.78e-19}{W}$, và năng lượng $\phi = \qty{2.30}{eV} = \qty{3.685e-19}{J}$ cần $t = \qty{2.07}{s}$. Trong ánh sáng yếu hơn một triệu lần, $\qty{1e-6}{W/m^2}$, độ trễ là $\qty{2.07e6}{s}$, khoảng 24 ngày.
:::

@fig:pho-wave-energy cho năng lượng mà một nguyên tử thu được theo thời gian, với bốn cường độ. Thời gian tăng như $1/I$. Trong ánh sáng yếu, một sóng sẽ bắt các electron chờ nhiều phút, nhiều ngày hoặc nhiều năm trước khi electron đầu tiên rời đi.

::: figure fig:pho-wave-energy {fig=q1-04-wave-energy width=1}
Năng lượng mà một nguyên tử của bề mặt kali sẽ thu được từ một sóng, theo thời gian, nếu sóng cho mỗi nguyên tử một phần bằng nhau, với bốn cường độ. Electron có thể rời đi khi năng lượng đạt tới công thoát, $\qty{2.30}{eV}$. Dải tô đậm đánh dấu các thời gian dưới $\qty{3}{ns}$, trong đó Lawrence và Beams thấy các electron.
:::

## Không có độ trễ

Năm 1928 Lawrence và Beams đo độ trễ bằng một cửa chập mở và đóng trong vài nanô giây.

::: experiment xp:pho-lawrence-beams (Thời gian giữa ánh sáng và các electron, 1928)
Ernest Lawrence và Jesse Beams ở Đại học Yale chiếu vào một tế bào quang điện có bề mặt kali hiđrua các chớp sáng dài khoảng $\qty{1e-8}{s}$ [@lawrence1928]. Các chớp sáng đến từ một tia lửa điện qua một cửa chập nhanh, một tế bào Kerr giữa hai kính phân cực bắt chéo, @fig:pho-kerr-shutter. Một chất lỏng trong tế bào làm quay mặt phân cực của ánh sáng chỉ khi có hiệu điện thế đặt vào nó, nên cửa chập cho ánh sáng đi qua chỉ khi có hiệu điện thế. Hiệu điện thế đến theo các dây dẫn từ một khe phóng điện, và độ dài của các dây quyết định các thời điểm cửa chập mở và đóng. Nếu các electron chỉ rời kim loại một thời gian sau khi ánh sáng tới, dòng điện trong các chớp ngắn nhất sẽ chậm sau ánh sáng. Lawrence và Beams thấy sự phát xạ bắt đầu chưa đến $\qty{3e-9}{s}$ sau khi ánh sáng tới. Đây là một giới hạn trên: độ trễ, nếu có, quá ngắn đối với phương pháp của họ.
:::

::: figure fig:pho-kerr-shutter {fig=q1-04-kerr-shutter width=1}
Ý tưởng của cửa chập của Lawrence và Beams, một hình phác không theo tỉ lệ và không phải hình vẽ của họ. Một tế bào Kerr giữa hai kính phân cực bắt chéo cho ánh sáng đi qua chỉ khi có một xung hiệu điện thế trên tế bào. Sau đó ánh sáng chiếu vào tế bào quang điện.
:::

Độ trễ đo được nhỏ hơn $\qty{3e-9}{s}$, còn sóng của @ex:pho-delay cần $\qty{2}{s}$ trong ánh sáng của một căn phòng. Sự khác nhau là một thừa số gần $10^{9}$. Electron không thu năng lượng của ánh sáng từng chút một. Nó nhận toàn bộ năng lượng một lần.

## Năng lượng và tần số

Độ trễ là một thất bại. Năng lượng của các electron là thất bại thứ hai. Một sóng lắc một electron tự do cho nó một động năng trung bình mà ta tính được.

::: derivation der:pho-shaken (Năng lượng của một electron bị một sóng lắc)
Cho điện trường của một sóng tại vị trí electron là $E_0\cos\omega t$, theo trục $x$. Lực từ nhỏ hơn theo thừa số $v/c$, và ta bỏ qua nó. Định luật Newton cho một electron tự do là $m_\mathrm{e}\,\mathrm{d}v/\mathrm{d}t = -eE_0\cos\omega t$, và với $v$ trung bình bằng không,

$$
v = -\frac{eE_0}{m_\mathrm{e}\omega}\sin\omega t.
$$

Giá trị trung bình của $\sin^2$ trong một chu kì là $\frac{1}{2}$, nên động năng trung bình là $e^2E_0^2/(4m_\mathrm{e}\omega^2)$. Cường độ của một sóng trong chân không là $I = \frac{1}{2}c\varepsilon_0E_0^2$ (@sec:emw-energy). Với $E_0^2 = 2I/(c\varepsilon_0)$,

$$
\bar{K} = \frac{e^2 I}{2c\varepsilon_0 m_\mathrm{e}\omega^2}.
$$ {#eq:pho-shaken}
:::

@eq:pho-shaken đúng với một electron tự do trong một sóng đều có điện trường nhỏ hơn nhiều so với điện trường có thể làm electron chuyển động nhanh. Với ánh sáng tím $\qty{404.7}{nm}$ và $I = \qty{1}{W/m^2}$, nó cho $\bar{K} = \qty{1.5e-18}{eV}$, nhỏ hơn khoảng $10^{18}$ lần so với năng lượng mà các electron có. Để cho một năng lượng trung bình $\qty{1}{eV}$, sóng cần một cường độ gần $\qty{6.5e17}{W/m^2}$. Công thức cũng có dạng sai. Nó tăng tỉ lệ với cường độ, nhưng $K_\mathrm{max}$ đo được không phụ thuộc vào cường độ. Nó giảm như $1/\nu^2$, nhưng $K_\mathrm{max}$ đo được tăng theo $\nu$. @fig:pho-wave-vs-data đặt hai điều đó cạnh nhau.

::: figure fig:pho-wave-vs-data {fig=q1-04-wave-vs-data width=1}
Điều một sóng tiên đoán và điều đo được, một hình phác không có thang đo. (a) Năng lượng lớn nhất của các electron theo cường độ của ánh sáng, ở một tần số cố định. (b) Năng lượng lớn nhất theo tần số của ánh sáng, ở một cường độ cố định.
:::

Các electron trong một kim loại không tự do, và một electron liên kết nhận nhiều năng lượng nhất từ một sóng ở tần số dao động riêng của nó, do cộng hưởng. Một cộng hưởng sẽ cho một đỉnh của năng lượng tại một tần số, khác nhau với mỗi kim loại. Các phép đo không cho thấy đỉnh nào: năng lượng tăng theo một đường thẳng phía trên $\nu_0$, với cùng một hệ số góc cho mọi kim loại.

Năm 1902 Lenard đề xuất rằng ánh sáng chỉ kích hoạt việc giải phóng một electron, và năng lượng đến từ bên trong nguyên tử [@lenard1902]. Điều này giải thích vì sao năng lượng không phụ thuộc vào cường độ. Nó không giải thích vì sao năng lượng tăng theo tần số của ánh sáng, với cùng một hệ số góc cho mọi kim loại. Đến năm 1905 lí thuyết sóng, lí thuyết giải thích được giao thoa và nhiễu xạ, không có lời giải thích nào cho bất kì kết quả nào trong các kết quả 2 đến 5 của @sec:pho-observations.

::: check chk:pho-waves-fail
1. Theo @eq:pho-delay, độ trễ thay đổi thế nào khi cường độ tăng gấp đôi? Khi công thoát tăng gấp đôi?
2. Trong @der:pho-shaken, năng lượng trung bình của electron thay đổi thế nào khi bước sóng của ánh sáng giảm một nửa ở cùng cường độ?
3. Đề xuất kích hoạt của Lenard giải thích những kết quả nào trong năm kết quả của @sec:pho-observations, và không giải thích những kết quả nào?
:::

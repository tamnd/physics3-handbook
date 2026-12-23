---
title: Động lượng và năng lượng ở tốc độ cao
source: content/Q1-modern-physics/02-light-and-fast-particles/03-fst-momentum-energy.md
source_hash: "4bd9827e"
translator: agent
reviewed_by: ""
---

Mục trước để lại một câu đố. Lực tác dụng lên các electron của Bertozzi cứ thêm năng lượng cho chúng, nhưng tốc độ vẫn nhỏ hơn $c$. Vậy ta cần một động lượng và một năng lượng tăng không giới hạn trong khi tốc độ thì không. Thuyết tương đối hẹp cho ta những đại lượng đó. Cuốn R1 suy ra chúng từ hai tiên đề. Các định luật vật lí như nhau trong mọi hệ quy chiếu quán tính, và ánh sáng chuyển động với tốc độ $c$ trong mọi hệ đó. Ở đây ta phát biểu các kết quả cùng điều kiện của chúng, rồi kiểm tra chúng trên số liệu. Sau đó cái hộp của Einstein cho thấy năng lượng có khối lượng.

## Hệ số Lorentz

Mọi công thức của thuyết tương đối trong chương này đều chứa cùng một hàm của tốc độ, nên ta làm quen với nó trước. **Hệ số Lorentz** của vật có tốc độ $v$ là

$$
\gamma = \frac{1}{\sqrt{1 - v^2/c^2}}.
$$ {#eq:fst-gamma}

Đây là một số thuần tuý, xác định với $0 \le v < c$. Khi vật đứng yên, $\gamma = 1$. Lúc đầu nó tăng chậm, rồi tăng không giới hạn khi $v$ tiến gần $c$, @fig:fst-gamma. Ở $v = 0{,}5c$, $\gamma = 1{,}155$; ở $0{,}9c$, 2,294; ở $0{,}99c$, 7,09; ở $0{,}999c$, 22,4. Ta cũng viết $\beta = v/c$, để $\gamma = 1/\sqrt{1 - \beta^2}$.

::: figure fig:fst-gamma {fig=q1-02-gamma width=0.8}
Hệ số Lorentz $\gamma$ theo $v/c$. Nó gần bằng 1 ở tốc độ thấp và tăng không giới hạn gần $c$ (nét đứt). Các điểm đánh dấu $0{,}5c$, $0{,}9c$ và $0{,}99c$.
:::

## Động lượng

Ta cần một động lượng vẫn được bảo toàn khi các vật chuyển động nhanh. **Động lượng tương đối tính** của vật có khối lượng $m$ và vận tốc $\mathbf{v}$ là

$$
\mathbf{p} = \gamma m\mathbf{v}.
$$ {#eq:fst-momentum}

Ở đây $m$ là khối lượng của vật, con số mà cái cân đo được khi vật đứng yên. Nó như nhau ở mọi tốc độ và trong mọi hệ quy chiếu. Chỉ có $\gamma$ thay đổi theo tốc độ. Với động lượng này, định luật thứ hai của Newton giữ nguyên dạng, $\mathbf{F} = \mathrm{d}\mathbf{p}/\mathrm{d}t$, và tổng động lượng của các vật va chạm được bảo toàn trong mọi hệ quy chiếu quán tính.

Vì sao lại là dạng này? R1 đưa ra lập luận với va chạm lướt của hai quả cầu giống nhau. Một người quan sát thấy hai quả cầu rời nhau theo phương vuông góc với chuyển động ban đầu, với tốc độ bằng nhau. Người quan sát thứ hai chuyển động dọc theo chuyển động ban đầu. Anh ta đo các tốc độ ngang này bằng đồng hồ của mình, và thuyết tương đối nói rằng các đồng hồ chuyển động chạy với nhịp khác nhau. Vì thế các tốc độ ngang khác nhau một hệ số $\gamma$. Khi đó tổng $m\mathbf{v}$ được bảo toàn với người này nhưng không với người kia. Còn tổng $\gamma m\mathbf{v}$ được bảo toàn với cả hai. Chính sự bảo toàn động lượng, quy tắc của M1 chưa bao giờ sai, đã chọn dạng của động lượng.

Ở tốc độ thấp $\gamma = 1$, và $\mathbf{p} = m\mathbf{v}$ như trong M1. Gần $c$ động lượng tăng không giới hạn, @fig:fst-p-v. Đây là lời giải cho số liệu của Bertozzi. Lực điện làm động lượng tăng đều với tốc độ $\mathrm{d}p/\mathrm{d}t = F$. Nhưng khi $\gamma$ lớn, $p$ thay đổi nhiều mà $v$ chỉ thay đổi ít.

::: figure fig:fst-p-v {fig=q1-02-p-v width=0.8}
Động lượng $p/(mc)$ theo $v/c$. Động lượng $p = mv$ của Newton (nét đứt) là một đường thẳng. Động lượng của thuyết tương đối, $\gamma mv$ (nét liền), trùng với nó ở tốc độ thấp và tăng không giới hạn khi $v$ tiến gần đến $c$.
:::

## Năng lượng

Nhiệt lượng kế của Bertozzi đo động năng, nên ta cũng cần công thức của động năng. Định lí động năng không sai, nên ta dùng nó với động lượng mới.

::: derivation der:fst-kinetic-energy (Động năng của thuyết tương đối)
Một lực $\mathbf{F}$ tác dụng lên một vật bắt đầu từ trạng thái nghỉ. Trong thời gian $\mathrm{d}t$ vật dịch chuyển $\mathbf{v}\,\mathrm{d}t$, và lực thực hiện công $\mathbf{F}\cdot\mathbf{v}\,\mathrm{d}t = \mathbf{v}\cdot\mathrm{d}\mathbf{p}$, với $\mathbf{F} = \mathrm{d}\mathbf{p}/\mathrm{d}t$. Công trở thành động năng, nên $\mathrm{d}K = \mathbf{v}\cdot\mathrm{d}\mathbf{p}$. Với $\mathbf{p} = \gamma m\mathbf{v}$, $\mathrm{d}\mathbf{p} = m(\gamma\,\mathrm{d}\mathbf{v} + \mathbf{v}\,\mathrm{d}\gamma)$. Từ @eq:fst-gamma, $\mathrm{d}\gamma = \gamma^3\,\mathbf{v}\cdot\mathrm{d}\mathbf{v}/c^2$. Do đó

$$
\mathbf{v}\cdot\mathrm{d}\mathbf{p} = m\gamma\,\mathbf{v}\cdot\mathrm{d}\mathbf{v}\left(1 + \gamma^2\frac{v^2}{c^2}\right) = m\gamma^3\,\mathbf{v}\cdot\mathrm{d}\mathbf{v} = mc^2\,\mathrm{d}\gamma,
$$

vì $1 + \gamma^2v^2/c^2 = \gamma^2$. Cộng dồn từ trạng thái nghỉ, nơi $\gamma = 1$, đến tốc độ $v$:

$$
K = (\gamma - 1)mc^2.
$$ {#eq:fst-kinetic}
:::

Viết kết quả dưới dạng $\gamma mc^2 = K + mc^2$. **Năng lượng tương đối tính** của một vật tự do có khối lượng $m$ là

$$
E = \gamma mc^2,
$$ {#eq:fst-energy}

và khi đứng yên nó là **năng lượng nghỉ**

$$
E_0 = mc^2.
$$ {#eq:fst-rest-energy}

Vậy năng lượng của vật tự do bằng năng lượng nghỉ cộng động năng, $E = E_0 + K$. Điều này đúng với bốn điều kiện. Vật là tự do, nên thế năng là một số hạng riêng. Khối lượng $m$ là khối lượng khi đứng yên, và $v < c$. Và $E$, $p$ và $K$ được đo trong cùng một hệ quy chiếu quán tính. Khác với thế năng, năng lượng nghỉ không phụ thuộc vào cách chọn mốc không. Phần sau của mục này cho thấy lí do: vật mất năng lượng thì mất khối lượng.

Biết động năng, @eq:fst-kinetic cho $\gamma = 1 + K/(mc^2)$, rồi @eq:fst-gamma cho tốc độ,

$$
\frac{v}{c} = \sqrt{1 - \frac{1}{\gamma^2}}, \qquad \gamma = 1 + \frac{K}{mc^2}.
$$ {#eq:fst-speed-from-k}

Với một electron, $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$ (@sec:fst-units). Tỉ số $K/(m_\mathrm{e}c^2)$ quyết định mọi thứ: ở $K = m_\mathrm{e}c^2$, $\gamma = 2$ và $v = 0{,}866c$.

::: example ex:fst-one-mev (Một electron 1 MeV)
Tìm tốc độ của một electron có $K = \qty{1.00}{MeV}$, theo Newton và theo thuyết tương đối, và so sánh với lần chạy của Bertozzi ở năng lượng đó.

Theo Newton, @eq:fst-newton-speed, $v/c = \sqrt{2K/(m_\mathrm{e}c^2)} = \sqrt{2 \times 1{,}00/0{,}511} = 1{,}98$, nhanh hơn ánh sáng. Theo @eq:fst-speed-from-k, $\gamma = 1 + 1{,}00/0{,}511 = 2{,}957$ và $v/c = \sqrt{1 - 1/2{,}957^2} = 0{,}941$. Thời gian để đi $\qty{8.4}{m}$ là $L/v = \qty{2.98e-8}{s}$. Bertozzi đo được $\qty{3.08e-8}{s}$, ứng với tốc độ $0{,}910c$. Thời gian theo Newton, $\qty{1.42e-8}{s}$, nhỏ hơn một nửa thời gian đo được.
:::

@fig:fst-bertozzi-beta so sánh năm lần chạy với cả hai công thức. Thời gian mà thuyết tương đối tiên đoán là $\qty{3.25e-8}{s}$, $\qty{2.98e-8}{s}$, $\qty{2.90e-8}{s}$, $\qty{2.82e-8}{s}$ và $\qty{2.80e-8}{s}$, từ năng lượng thấp nhất đến cao nhất. Bốn lần chạy khớp với nó đến $\qty{0.03e-8}{s}$ hoặc tốt hơn. Lần chạy ở $\qty{1.0}{MeV}$ chậm $\qty{0.10e-8}{s}$, 3,5 phần trăm. Thời gian theo Newton quá ngắn, nhỏ hơn từ 1,6 đến 7,7 lần. Bài thực hành số liệu của chương này (@sec:fst-bertozzi-lab) hỏi năm lần chạy xác định $m_\mathrm{e}c^2$ tốt đến mức nào.

::: figure fig:fst-bertozzi-beta {fig=q1-02-bertozzi-beta width=0.8 interactive=bertozzi-speed}
Tốc độ $v/c$ của các electron của Bertozzi theo $K/(m_\mathrm{e}c^2)$, trên một trục lôga. Quy tắc của Newton (nét đứt) vượt qua $c$ ở $K = \frac{1}{2}m_\mathrm{e}c^2$. Đường cong của thuyết tương đối, @eq:fst-speed-from-k (nét liền), tiến dần đến $c$ và đi qua số liệu. Trong bản động, bạn chọn $K$ và một thời điểm, rồi xem electron của Newton và electron của thuyết tương đối đang ở đâu trên quãng đường $\qty{8.4}{m}$.
:::

## Các vật chậm: chuỗi Taylor

Các công thức của Newton đúng cho ô tô, hành tinh và phân tử. Vì vậy với $v \ll c$, các công thức của thuyết tương đối phải trở về các công thức của M1. Để thấy điều đó, ta khai triển hệ số Lorentz thành chuỗi. Chuỗi Taylor của $(1 - x)^{-1/2}$ quanh $x = 0$ là $1 + \frac{1}{2}x + \frac{3}{8}x^2 + \cdots$ với $|x| < 1$ (math3:N1, Chương 9). Với $x = v^2/c^2$,

::: derivation der:fst-k-series (Động năng ở tốc độ thấp)
$\gamma = 1 + \frac{1}{2}\frac{v^2}{c^2} + \frac{3}{8}\frac{v^4}{c^4} + \cdots$, nên theo @eq:fst-kinetic

$$
K = (\gamma - 1)mc^2 = \frac{1}{2}mv^2 + \frac{3}{8}\frac{mv^4}{c^2} + \cdots
$$ {#eq:fst-k-series}

Số hạng đầu là động năng của M1. Số hạng thứ hai, chia cho số hạng đầu, là $\frac{3}{4}v^2/c^2$.
:::

Vậy $\frac{1}{2}mv^2$ là số hạng đầu của động năng đúng, và sai số của nó tăng theo $v^2/c^2$. Ở $v = 0{,}1c$, $K$ đúng bằng 1,0076 lần $\frac{1}{2}mv^2$, và ở $0{,}3c$ là 1,073 lần. Ở $0{,}5c$ là 1,238 lần, và ở $0{,}9c$ là 3,20 lần, @fig:fst-k-v. Với ô tô chạy $\qty{30}{m/s}$, $\frac{3}{4}v^2/c^2 = 7{,}5 \times 10^{-15}$, và không ai có thể thấy được. @sec:fst-units biến điều này thành quy tắc cho biết khi nào cần đến thuyết tương đối.

::: figure fig:fst-k-v {fig=q1-02-k-v width=1}
Động năng ở tốc độ cao. (a) $K/(mc^2)$ theo Newton (nét đứt) và theo thuyết tương đối (nét liền). (b) Tỉ số $(\gamma - 1)mc^2/(\frac{1}{2}mv^2)$. Nó bằng 1,07 ở $0{,}3c$, 1,24 ở $0{,}5c$ và 3,20 ở $0{,}9c$.
:::

## Năng lượng có khối lượng

Năng lượng nghỉ không chỉ là một hằng số cộng thêm. Năm 1905 Einstein thấy rằng vật phát ra năng lượng $E$ dưới dạng ánh sáng thì mất khối lượng $E/c^2$ [@einstein1905e]. Năm 1906 ông đưa ra một lập luận đơn giản hơn, với một cái hộp [@einstein1906].

::: derivation der:fst-box (Cái hộp của Einstein)
Một hộp kín có khối lượng $M$ và chiều dài $L$ đứng yên trong không gian trống, @fig:fst-einstein-box. Thành trái phát một chớp sáng có năng lượng $E$ về phía thành phải. Theo @eq:fst-light-momentum chớp sáng mang động lượng $E/c$ sang phải. Vì vậy, theo định luật bảo toàn động lượng, hộp chuyển động sang trái với động lượng $E/c$, tức với tốc độ $E/(Mc)$. Giả sử $E/c^2 \ll M$, để hộp chuyển động chậm hơn ánh sáng rất nhiều. Chớp sáng cần thời gian $L/c$ để đến thành phải, bị hấp thụ ở đó, và hộp dừng lại. Trong thời gian đó hộp dịch sang trái một đoạn

$$
\Delta x = \frac{E}{Mc}\cdot\frac{L}{c} = \frac{EL}{Mc^2}.
$$ {#eq:fst-box-shift}

Không có ngoại lực nào tác dụng, nên khối tâm của hộp và những gì bên trong nó không thể dịch chuyển. Hộp đã dịch sang trái, nên một thứ gì đó có khối lượng $m$ đã dịch sang phải, một đoạn $L$: $mL = M\Delta x$. Thứ duy nhất đã dịch sang phải là năng lượng $E$. Vậy $m = M\Delta x/L = E/c^2$.
:::

Lập luận này cần cẩn thận. Nó coi hộp là cứng tuyệt đối, và bỏ qua thay đổi của $L/c$ do hộp chuyển động. Cả hai đều nhỏ khi $\Delta x \ll L$, và R1 loại bỏ chúng. Kết quả là tổng quát. Vật nhận năng lượng $E$ thì nhận khối lượng $E/c^2$. Năng lượng đó có thể đến dưới dạng nhiệt, ánh sáng hay năng lượng của lò xo. Khối lượng và năng lượng nghỉ là một đại lượng đo bằng hai đơn vị, nối với nhau bởi @eq:fst-rest-energy.

Hiệu ứng này lớn đến đâu? Với $M = \qty{1}{kg}$, $L = \qty{1}{m}$ và $E = \qty{1}{J}$, hộp chuyển động với tốc độ $\qty{3.3e-9}{m/s}$ trong $\qty{3.3e-9}{s}$. Khi đó $\Delta x = \qty{1.1e-17}{m}$, khoảng một phần trăm bán kính proton. Không thí nghiệm nào thấy được độ dịch của hộp. Thay vào đó, ta thấy khối lượng của năng lượng ở những nơi năng lượng chiếm phần lớn hơn trong $mc^2$: trong hạt nhân (Chương 6) và trong các ngôi sao.

::: figure fig:fst-einstein-box {fig=q1-02-einstein-box width=1}
Cái hộp của Einstein. Một chớp sáng có năng lượng $E$ đi qua hộp từ thành trái đến thành phải, và hộp giật lùi sang trái một đoạn $\Delta x$ (trong hình lớn hơn nhiều so với thực tế). Khối tâm của toàn hệ (nét đứt) không dịch chuyển, nên năng lượng đã mang khối lượng $E/c^2$ sang phải.
:::

::: example ex:fst-sun-mass (Mặt Trời mất khối lượng)
Mặt Trời phát ra công suất $\qty{3.828e26}{W}$ dưới dạng ánh sáng [@prsa2016]. Mỗi giây nó mất bao nhiêu khối lượng? Trong tuổi của nó, khoảng $4{,}6 \times 10^9$ năm, đó là bao nhiêu phần khối lượng của nó?

Trong một giây Mặt Trời phát ra năng lượng $\qty{3.828e26}{J}$, nên nó mất khối lượng $\qty{3.828e26}{J}/(\const{c})^2 = \qty{4.26e9}{kg}$, bốn triệu tấn mỗi giây. Khối lượng của Mặt Trời là $\qty{1.988e30}{kg}$. Trong $4{,}6 \times 10^9$ năm, với cùng công suất, nó mất $\qty{4.26e9}{kg/s} \times \qty{1.45e17}{s} = \qty{6.2e26}{kg}$, một phần $3{,}1 \times 10^{-4}$ khối lượng của nó. Năng lượng đến từ phản ứng tổng hợp hiđrô trong lõi, chủ đề của Chương 6.
:::

Trong hoá học, thay đổi khối lượng quá nhỏ để cân được. Đốt $\qty{1}{kg}$ mêtan toả ra khoảng $\qty{50}{MJ}$ nhiệt. Vậy các sản phẩm nhẹ hơn nhiên liệu và ôxi một lượng $\qty{50e6}{J}/(\const{c})^2 = \qty{5.6e-10}{kg}$, chưa đến một micrôgam.

::: check chk:fst-momentum-energy
1. Tìm $\gamma$ ở $v = 0{,}6c$, và động lượng của một proton ở tốc độ đó theo đơn vị $m_\mathrm{p}c$.
2. Một electron có $\gamma = 3$. Động năng của nó bằng bao nhiêu theo đơn vị $m_\mathrm{e}c^2$?
3. Trong cái hộp của Einstein, vì sao năng lượng phải mang khối lượng?
:::

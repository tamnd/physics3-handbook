---
title: Tham số nhỏ
source: content/F3-mathematical-methods-for-physics-i/02-series/03-ser-small-parameter.md
source_hash: "ae261c3c"
translator: agent
reviewed_by: ""
---

Một chuỗi có ích khi biến của nó nhỏ. Trong vật lí, biến là một đại lượng có đơn vị, như một độ cao, một tốc độ hay một khoảng cách, và một đại lượng có đơn vị tự nó không nhỏ cũng không lớn. Một độ cao \qty{400}{km} là lớn so với một người và nhỏ so với Trái Đất. Vì vậy phương pháp có ba bước. Thứ nhất, viết công thức theo một tỉ số của hai đại lượng cùng loại, một số thuần tuý. Thứ hai, tìm tỉ số nhỏ trong bài toán. Thứ ba, khai triển theo tỉ số đó bằng các chuỗi của @sec:ser-taylor, và giữ các số hạng đầu.

Một **tham số nhỏ** là một số thuần tuý, dựng từ các đại lượng của một bài toán, nhỏ hơn 1 rất nhiều và theo đó có thể khai triển một công thức. Độ cao của một vệ tinh chia cho bán kính Trái Đất, $h/R$, là một ví dụ. Tốc độ của một ô tô chia cho tốc độ ánh sáng, $v/c$, là một ví dụ khác. Biên độ của một con lắc tính bằng radian, $\theta_0$, là ví dụ thứ ba. Một tham số nhỏ không có đơn vị, nên độ lớn của nó không phụ thuộc vào đơn vị bạn chọn: $h/R = 0{,}063$ với Trạm Vũ trụ Quốc tế, tính bằng mét, bằng kilômét hay bằng dặm.

Khai triển một đại lượng theo tham số nhỏ $\varepsilon$, và các số hạng đến theo các lũy thừa: $Q = Q_0 + Q_1 \varepsilon + Q_2 \varepsilon^2 + \dots$. **Bậc dẫn đầu** của đại lượng là số hạng đầu tiên khác không của chuỗi này, và công thức chỉ giữ số hạng đó là công thức ở bậc dẫn đầu. Số hạng tiếp theo là hiệu chỉnh đầu tiên. Độ lớn của nó, so với số hạng dẫn đầu, cho biết bậc dẫn đầu tốt đến đâu. Các nhà vật lí cũng nói đến bậc nhất và bậc hai: các số hạng đến $\varepsilon$ và đến $\varepsilon^2$.

## Trọng lực theo độ cao

Gia tốc rơi tự do ở độ cao $h$ trên mặt đất là
<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
$$ g(h) = \frac{GM}{(R + h)^2} = \frac{g_0}{(1 + h/R)^2} , $$ {#eq:ser-gravity-height}
trong đó $g_0 = GM/R^2$ là giá trị của nó ở mặt đất và $R$ là bán kính Trái Đất. Dạng thứ hai không có thứ nguyên: $g(h)/g_0$ chỉ phụ thuộc vào tham số nhỏ $h/R$. Chuỗi nhị thức @eq:ser-binomial với $n = -2$ cho
<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
$$ \frac{g(h)}{g_0} = 1 - 2\,\frac{h}{R} + 3\left(\frac{h}{R}\right)^2 - 4\left(\frac{h}{R}\right)^3 + \dots $$ {#eq:ser-gravity-series}
Ở bậc nhất, $g$ giảm theo một đường thẳng với độ cao, 2 phần triệu cho mỗi \qty{6.4}{m}. Số hạng bậc hai cho biết đường cong thực uốn lên phía trên đường thẳng (@fig:ser-gravity-height).

::: figure fig:ser-gravity-height {fig=f3-02-gravity-height width=1 interactive=gravity-height}
(a) Gia tốc rơi tự do $g(h)$ theo độ cao $h$ từ 0 đến \qty{2000}{km}: đường cong chính xác của @eq:ser-gravity-height (nét liền) và đường thẳng bậc nhất $g_0(1 - 2h/R)$ (nét đứt). Trạm Vũ trụ Quốc tế được đánh dấu ở \qty{400}{km}. (b) Sai số của đường thẳng bậc nhất tính bằng phần trăm, tăng như $3(h/R)^2$. Trên trang web, một thanh trượt đưa một vệ tinh lên cao, và một ô hiển thị cho $g$, đường thẳng và sai số.
:::

::: example ex:ser-iss-gravity (Trọng lực ở độ cao của ISS)
<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
Trạm Vũ trụ Quốc tế bay ở độ cao khoảng $h = \qty{400}{km}$ so với mặt đất. Lấy bán kính Trái Đất là $R = \qty{6371}{km}$ và $g_0 = \const{g}$. Tìm $g$ ở độ cao của trạm ở bậc nhất, và sai số của nó.

<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
*Ước lượng.* $h/R \approx 400/6400 = 1/16$, nên $g$ nhỏ hơn khoảng $2/16$, tức 12 phần trăm.

<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
*Tham số nhỏ.* $h/R = 400/6371 = 0{,}0628$.

*Bậc nhất.* Theo @eq:ser-gravity-series, $g/g_0 \approx 1 - 2(0{,}0628) = 0{,}8744$, và giá trị bậc nhất là $g_1 = (0{,}8744)(\const{g}) = \qty{8.58}{m/s^2}$.

*Giá trị chính xác.* Theo @eq:ser-gravity-height, $g/g_0 = 1/1{,}0628^2 = 0{,}8853$, và $g = \qty{8.68}{m/s^2}$. Giá trị bậc nhất thấp hơn 1,2 phần trăm.

<!-- phb:allow U003 h is a height here, not the step of a finite difference -->
*Bậc hai.* Số hạng $3(h/R)^2 = 3(0{,}0628)^2 = 0{,}0118$ cho $g/g_0 = 0{,}8862$, cao hơn giá trị chính xác 0,1 phần trăm. Độ lớn của số hạng bậc hai, 0,0118, là một ước lượng tốt cho sai số của bậc nhất, 0,0109.

*Kiểm tra.* Các phi hành gia trên trạm lơ lửng vì họ rơi cùng với trạm, không phải vì $g$ nhỏ: ở độ cao của họ, $g$ vẫn bằng 89 phần trăm giá trị của nó ở mặt đất.
:::

Ví dụ cho thấy quy tắc làm phương pháp hoạt động. Số hạng đầu tiên bị bỏ đi là một ước lượng cho sai số của các số hạng bạn giữ lại. Ở đây sai số bậc nhất vào khoảng $3(h/R)^2$. Với một máy bay ở độ cao \qty{10}{km}, $h/R = 0{,}0016$, và công thức bậc nhất đúng đến 7 phần triệu. Với Mặt Trăng, $h/R = 60$, và chuỗi vô dụng: tham số nhỏ không nhỏ.

## Điện trường của một lưỡng cực ở xa

Hai điện tích $+q$ và $-q$ cách nhau một khoảng $d$ tạo thành một lưỡng cực điện. Trên đường thẳng qua hai điện tích, ở khoảng cách $r$ từ trung điểm của chúng, điện trường là hiệu của hai điện trường Coulomb:
$$ E = \frac{q}{4\pi\varepsilon_0}\left[\frac{1}{(r - d/2)^2} - \frac{1}{(r + d/2)^2}\right] . $$ {#eq:ser-dipole-exact}
Ở xa, hai điện trường gần như triệt tiêu nhau, và công thức che giấu việc hiệu số giảm nhanh đến đâu. Đưa thừa số $1/r^2$ ra ngoài và viết $\varepsilon = d/(2r)$, tham số nhỏ:
$$ E = \frac{q}{4\pi\varepsilon_0 r^2}\left[(1 - \varepsilon)^{-2} - (1 + \varepsilon)^{-2}\right] . $$
Chuỗi nhị thức cho $(1 \mp \varepsilon)^{-2} = 1 \pm 2\varepsilon + 3\varepsilon^2 \pm 4\varepsilon^3 + \dots$. Trong hiệu số, các lũy thừa chẵn triệt tiêu, và các lũy thừa lẻ nhân đôi: $4\varepsilon + 8\varepsilon^3 + \dots$. Với $p = qd$, mômen lưỡng cực điện,
$$ E = \frac{2p}{4\pi\varepsilon_0 r^3}\left(1 + \frac{d^2}{2r^2} + \dots\right) . $$ {#eq:ser-dipole-series}
Bậc dẫn đầu là trường xa của lưỡng cực, giảm như $1/r^3$, nhanh hơn một lũy thừa so với điện trường của một điện tích. Nó chỉ phụ thuộc vào $q$ và $d$ qua tích $p$ của chúng. Hiệu chỉnh $d^2/(2r^2)$ giảm nhanh: ở khoảng cách mười lần $d$, nó bằng nửa phần trăm (@fig:ser-dipole).

::: figure fig:ser-dipole {fig=f3-02-dipole width=0.85}
Điện trường trên trục của một lưỡng cực, theo đơn vị $p/(4\pi\varepsilon_0 d^3)$, theo $r/d$ từ 0,6 đến 30, trên các trục lôgarit. Điện trường chính xác của @eq:ser-dipole-exact (nét liền) và trường xa $2p/(4\pi\varepsilon_0 r^3)$ (nét đứt), một đường thẳng có hệ số góc $-3$. Hai đường gặp nhau khi $r \gg d$; điểm $r = 5d$ được đánh dấu.
:::

::: example ex:ser-dipole-five (Một lưỡng cực ở khoảng cách năm lần chiều dài của nó)
Tìm điện trường trên trục của một lưỡng cực tại $r = 5d$ từ số hạng trường xa, và tìm sai số của nó.

<!-- phb:allow N001 r = 5d is given in the question, so the ratio needs no value of d -->
*Tham số nhỏ.* $\varepsilon = d/(2r) = 0{,}1$.

*Trường xa.* Bậc dẫn đầu của @eq:ser-dipole-series là $E_\text{far} = 2p/(4\pi\varepsilon_0 r^3)$.

*Điện trường chính xác.* Đặt $r - d/2 = 4{,}5d$ và $r + d/2 = 5{,}5d$ vào @eq:ser-dipole-exact. Tỉ số của nó với trường xa là
$$ \frac{E}{E_\text{far}} = \frac{1}{(1 - \varepsilon^2)^2} = \frac{1}{0.99^2} = 1.0203 . $$
Trường xa nhỏ hơn 2,0 phần trăm.

*Kiểm tra.* Hiệu chỉnh đầu tiên của @eq:ser-dipole-series là $d^2/(2r^2) = 1/50 = 0{,}02$, cho sai số đến 3 phần 10 000. Từ khoảng cách năm lần chiều dài của nó, một lưỡng cực trông như một lưỡng cực, đến 2 phần trăm.
:::

## Động năng ở tốc độ cao

Động năng theo Einstein của một vật khối lượng $m$ ở tốc độ $v$ là
$$ K = mc^2\left(\frac{1}{\sqrt{1 - v^2/c^2}} - 1\right) . $$ {#eq:ser-kinetic-exact}
Nó trông chẳng giống $\tfrac12 mv^2$ chút nào. Tham số nhỏ là $v^2/c^2$. Chuỗi nhị thức với $n = -\tfrac12$ và $x = -v^2/c^2$ cho $(1 - v^2/c^2)^{-1/2} = 1 + \tfrac12 v^2/c^2 + \tfrac38 v^4/c^4 + \dots$, nên
$$ K = \frac12 mv^2\left(1 + \frac34\,\frac{v^2}{c^2} + \dots\right) . $$ {#eq:ser-kinetic-series}
Bậc dẫn đầu là động năng theo Newton. Công thức của Einstein chứa công thức của Newton, và hiệu chỉnh đầu tiên cho biết Newton thiếu bao nhiêu (@fig:ser-kinetic).

::: figure fig:ser-kinetic {fig=f3-02-kinetic width=0.85}
Động năng theo đơn vị $mc^2$, theo $v/c$ từ 0 đến 0,9. Năng lượng theo Einstein của @eq:ser-kinetic-exact (nét liền), $\tfrac12 mv^2$ theo Newton (nét đứt) và chuỗi đến hiệu chỉnh đầu tiên (nét chấm). Dưới $v/c = 0{,}3$ khó phân biệt ba đường cong; tại $v/c = 0{,}5$ công thức Newton thấp hơn 19 phần trăm.
:::

::: example ex:ser-car-energy (Động năng của một ô tô)
Một ô tô khối lượng $m = \qty{1500}{kg}$ chuyển động với $v = \qty{30}{m/s}$. Tìm hiệu chỉnh tương đối tính cho động năng của nó.

*Tham số nhỏ.* $v^2/c^2 = (\qty{30}{m/s})^2/(\const{c})^2 = 1{,}0 \times 10^{-14}$.

*Bậc dẫn đầu.* $\tfrac12 mv^2 = \tfrac12 (\qty{1500}{kg})(\qty{30}{m/s})^2 = \qty{675000}{J}$.

*Hiệu chỉnh.* Theo @eq:ser-kinetic-series, hiệu chỉnh bằng $\tfrac34 v^2/c^2 = 7{,}5 \times 10^{-15}$ của năng lượng, tức là $(\qty{675000}{J})(7{,}5 \times 10^{-15}) = \qty{5.1e-9}{J}$.

*Kiểm tra.* Không phép đo tốc độ ô tô nào đạt tới 15 chữ số, nên với một ô tô, công thức Newton trên thực tế là chính xác. Hiệu chỉnh chỉ đạt 1 phần trăm năng lượng khi $\tfrac34 v^2/c^2 = 0{,}01$, tại $v = 0{,}115\,c$, khoảng \qty{35000}{km/s}. Vật lí hạt làm việc ở những tốc độ như vậy, và ở đó cần công thức đầy đủ.
:::

## Quy tắc nhị thức

Chuỗi được dùng nhiều nhất trong vật lí là chuỗi nhị thức cắt sau số hạng thứ hai của nó:
$$ (1 + x)^n \approx 1 + nx \qquad \text{for } \lvert x \rvert \ll 1 , $$ {#eq:ser-binomial-rule}
với mọi lũy thừa $n$, nguyên, phân số hay âm. Sai số của nó vào khoảng $\tfrac12 n(n - 1)x^2$. Ba cách dùng xuất hiện đi xuất hiện lại.

Một thay đổi nhỏ của một lũy thừa. Nếu $y = Cx^n$ và $x$ thay đổi một phần nhỏ $\delta$, thì $y$ thay đổi một phần $n\delta$. Chu kì của một con lắc là $T_0 = 2\pi\sqrt{L/g}$, nên một sợi dây dài hơn 1 phần trăm cho chu kì dài hơn 0,5 phần trăm, và một $g$ lớn hơn 1 phần trăm cho chu kì ngắn hơn 0,5 phần trăm. Đây là quy tắc cho sai số của một lũy thừa, được dùng trong mọi bài thực hành.

Tích và thương. Ở bậc nhất, $(1 + a)(1 + b) \approx 1 + a + b$ và $(1 + a)/(1 + b) \approx 1 + a - b$, vì tích $ab$ là bậc hai. Các thay đổi tỉ đối nhỏ cộng với nhau.

Căn và nghịch đảo. $\sqrt{1 + x} \approx 1 + x/2$, $1/\sqrt{1 + x} \approx 1 - x/2$ và $1/(1 + x) \approx 1 - x$. Với chúng, bạn tính nhẩm được $\sqrt{1{,}02} \approx 1{,}01$ và $1/0{,}98 \approx 1{,}02$.

Quy tắc chỉ đúng với một tham số nhỏ, một số thuần tuý. Trước khi dùng nó, hãy viết công thức dưới dạng $(1 + x)^n$ với $x$ là một tỉ số. "Độ cao nhỏ" không có nghĩa gì cho đến khi bạn nói: nhỏ so với cái gì? Câu trả lời là đại lượng kia của tỉ số, như bán kính Trái Đất với $h$ và tốc độ ánh sáng với $v$.

::: check chk:ser-small-parameter
1. Một đồng hồ quả lắc được hiệu chỉnh ở mặt đất rồi đưa lên một tòa tháp cao \qty{320}{m}. Ở bậc nhất theo $h/R$, $g$ thay đổi một phần bao nhiêu, và mỗi ngày đồng hồ chạy chậm bao nhiêu giây?
2. Tìm hiệu chỉnh đầu tiên cho $E = \sqrt{(pc)^2 + (mc^2)^2}$ khi $pc \ll mc^2$. Bậc dẫn đầu là gì?
3. Theo quy tắc nhị thức, thể tích của một hình cầu thay đổi bao nhiêu phần trăm khi bán kính của nó tăng 0,3 phần trăm?
:::

---
title: Các mode của dây
source: content/M2-oscillations-and-waves/08-standing-waves/02-stw-string-modes.md
source_hash: "86ee71ac"
translator: agent:e1ch03
reviewed_by: ""
---

Hãy nhìn kĩ một dây đàn guitar vừa được gảy. Ở giữa, nó nhòe đi, nhưng ở [lược đàn]{.idx key="đàn guitar!lược đàn"} và ở ngựa đàn nó đứng yên. Không đầu nào chuyển động được, nên mỗi đầu phải là một nút của mọi sóng dừng trên dây. Chỉ những bước sóng nhất định thỏa mãn điều kiện này, nên dây chỉ có thể dao động với những tần số nhất định. Trong mục này, ta tìm các tần số đó, và chúng hóa ra là các bội nguyên của tần số thấp nhất.

## Điều kiện ở hai đầu {#sec:stw-fixed-ends}

Đặt hai đầu của một sợi dây tại $x = 0$ và $x = L$, và tìm một chuyển động trong đó mọi điểm của dây dao động với cùng tần số góc và cùng pha, giống như các mode chuẩn ở Chương 4 và Chương 5.

::: derivation der:stw-string-modes (Các mode của dây có hai đầu cố định)
Thử $y(x, t) = X(x)\cos(\omega t - \varphi)$ trong phương trình sóng của Chương 6, $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$. Đạo hàm theo thời gian cho $-\omega^2 X\cos(\omega t - \varphi)$, còn đạo hàm theo không gian cho $(\mathrm{d}^2X/\mathrm{d}x^2)\cos(\omega t - \varphi)$. Vậy hình dạng phải thỏa mãn
$$ \frac{\mathrm{d}^2X}{\mathrm{d}x^2} = -k^2 X, \qquad k = \frac{\omega}{v} . $$
Đây là phương trình của dao động tử ở Chương 1, với $x$ thay cho $t$, nên $X(x) = A_1\cos kx + A_2\sin kx$. Đầu tại $x = 0$ không chuyển động, nên $X(0) = A_1 = 0$. Đầu tại $x = L$ không chuyển động, nên $A_2\sin kL = 0$. Nếu $A_2 = 0$ thì dây hoàn toàn không chuyển động. Vậy $\sin kL = 0$, và $kL$ bằng một số nguyên lần $\pi$:
$$ k_n = \frac{n\pi}{L}, \qquad \lambda_n = \frac{2\pi}{k_n} = \frac{2L}{n}, \qquad n = 1, 2, 3, \dots $$ {#eq:stw-string-wavelengths}
Tần số góc là $\omega_n = vk_n$, nên tần số $f_n = \omega_n/(2\pi)$ là
$$ f_n = \frac{nv}{2L} = \frac{n}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:stw-string-frequencies}
:::

Mode $n$ của dây chuyển động theo
$$ y_n(x, t) = A_n\sin\left(\frac{n\pi x}{L}\right)\cos(\omega_n t - \varphi_n) , $$ {#eq:stw-mode}
trong đó biên độ $A_n$ và pha ban đầu $\varphi_n$ là tùy ý, như với dao động tử ở Chương 1. Hình dạng của mode là nửa sóng sin khi $n = 1$, một sóng sin trọn vẹn khi $n = 2$, và nói chung là $n$ nửa sóng. Mode $n$ có $n - 1$ nút nằm giữa hai đầu và $n$ bụng. @fig:stw-string-modes vẽ bốn mode đầu tiên. Điều kiện "một số nguyên nửa bước sóng vừa khít giữa hai đầu" là toàn bộ nội dung vật lí của kết quả: một nút ở mỗi đầu, và các nút cách nhau nửa bước sóng.

::: figure fig:stw-string-modes {fig=m2-08-string-modes width=1}
Bốn mode đầu tiên của một sợi dây cố định tại $x = 0$ và $x = L$, mỗi mode được vẽ ở hai vị trí biên của nó (màu mực và màu xám), với các nút là vòng tròn rỗng và các bụng là vòng tròn đặc. Hãy đếm số nửa sóng trong mỗi mode, và so sánh với tần số ghi bên cạnh.
:::

## Họa âm {#sec:stw-harmonics}

Mode thấp nhất có tần số $f_1 = v/(2L)$, gọi là **tần số cơ bản** của dây. Mode $n$ có tần số $f_n = nf_1$, bằng một số nguyên lần tần số cơ bản. Các tần số $nf_1$ này là các **họa âm** của dây. Họa âm thứ nhất chính là âm cơ bản, họa âm thứ hai có tần số $2f_1$, và cứ thế. Các nhạc sĩ còn gọi các mode phía trên mode thứ nhất là các bồi âm, nên họa âm thứ hai là bồi âm thứ nhất. Trên đồ thị của $f_n$ theo $n$, các điểm nằm trên một đường thẳng đi qua gốc tọa độ, như ở @fig:stw-harmonic-ladder. Các điểm thẳng hàng vì tốc độ sóng $v$ như nhau với mọi bước sóng; một sợi dây có tính chất này thì không có tán sắc. Một sợi dây kim loại thật còn chống lại sự uốn, và Chương 10 chỉ ra rằng khi đó các mode cao của nó nằm hơi cao hơn đường thẳng.

::: example ex:stw-guitar (Dây cao nhất của đàn guitar)
Một dây đàn guitar có chiều dài $L = \qty{0.65}{m}$ giữa lược đàn và ngựa đàn, lực căng $F_\mathrm{T} = \qty{70}{N}$ và khối lượng trên một đơn vị chiều dài $\mu = \qty{0.40}{g/m}$. Trước hết hãy ước lượng: $70/(4\times10^{-4}) \approx 2\times10^5$, nên $v$ lớn hơn $\qty{400}{m/s}$ một chút, và $f_1 \approx \qty{400}{m/s}/\qty{1.3}{m} \approx \qty{300}{Hz}$. Tính chi tiết, với $\mu = \qty{4.0e-4}{kg/m}$,
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} = \qty{418}{m/s}, \qquad f_1 = \frac{v}{2L} = \qty{322}{Hz} . $$
Kiểm tra đơn vị: $\sqrt{\mathrm{N}/(\mathrm{kg/m})} = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$, và $(\mathrm{m/s})/\mathrm{m} = \mathrm{Hz}$. Nốt này gần với nốt Mi ở $\qty{330}{Hz}$ của dây cao nhất; tăng lực căng thêm một chút là lên đúng dây. Các họa âm tiếp theo ở $f_2 = 2f_1 = \qty{644}{Hz}$ và $f_3 = 3f_1 = \qty{965}{Hz}$.
:::

@eq:stw-string-frequencies chứa ba quy tắc cho âm cơ bản, mà Mersenne đã tìm ra bằng thực nghiệm năm 1636. Giảm chiều dài đi một nửa thì độ cao tăng lên một quãng tám, tức gấp 2. Tăng lực căng lên bốn lần thì độ cao tăng lên một quãng tám. Làm dây nặng gấp bốn lần trên mỗi đơn vị chiều dài thì độ cao giảm xuống một quãng tám. Đó là lí do các dây trầm của đàn guitar dày và được quấn bằng dây kim loại: một dây nặng hơn cho nốt trầm với lực căng gần bằng lực căng của các dây cao, nên cần đàn bị kéo đều. @fig:stw-tension-family vẽ tần số cơ bản theo lực căng cho ba sợi dây.

::: figure fig:stw-tension-family {fig=m2-08-tension-family width=0.9}
Tần số cơ bản $f_1$ theo lực căng $F_\mathrm{T}$ cho ba sợi dây dài \qty{0.65}{m}, với khối lượng trên một đơn vị chiều dài $\mu$, $4\mu$ và $16\mu$, $\mu = \qty{0.40}{g/m}$. Hãy đọc dọc theo một đường nét đứt ứng với một lực căng: mỗi bước sang một dây nặng gấp bốn lần làm tần số giảm một nửa.
:::

::: figure fig:stw-harmonic-ladder {fig=m2-08-harmonic-ladder width=0.8}
Tần số của mode $n$ chia cho tần số cơ bản, với một sợi dây (đường thẳng) và với một chuỗi chín hạt có cùng chiều dài và khối lượng (các điểm). Hãy nhìn xem các điểm rời khỏi đường thẳng ở đâu.
:::

## Chuỗi hạt trở thành dây {#sec:stw-chain-limit}

Chương 5 đã tìm các mode của một chuỗi gồm $N$ hạt, mỗi hạt có khối lượng $m$, đặt cách nhau một khoảng $a$ trên một sợi dây có hai đầu cố định. Với chuyển động ngang, mỗi đoạn dây giữa hai hạt đóng vai trò một lò xo: lực căng $F_\mathrm{T}$ nhân với độ dốc $\Delta y/a$ cho một hằng số lò xo $\kappa = F_\mathrm{T}/a$. Trong mode $n$, hạt thứ $j$ chuyển động tỉ lệ với $\sin(nj\pi/(N + 1))$, với tần số góc
$$ \omega_n = 2\sqrt{\frac{\kappa}{m}}\,\sin\frac{n\pi}{2(N + 1)} . $$
Bây giờ hãy trải đều cùng khối lượng đó dọc theo dây. Chuỗi có chiều dài $L = (N + 1)a$ và khối lượng trên một đơn vị chiều dài $\mu = m/a$. Hạt thứ $j$ nằm tại $x = ja$, nên độ dịch chuyển của nó là $\sin(nj\pi/(N + 1)) = \sin(n\pi x/L)$. Đó chính là mode $n$ của dây, @eq:stw-mode, đọc tại vị trí các hạt. Về tần số, $\sqrt{\kappa/m} = \sqrt{F_\mathrm{T}/(\mu a^2)} = v/a$, nên
$$ \omega_n = \frac{2v}{a}\sin\frac{n\pi a}{2L} \approx \frac{2v}{a}\cdot\frac{n\pi a}{2L} = \frac{n\pi v}{L} \quad \text{when } n \ll N , $$ {#eq:stw-chain-limit}
tức là $2\pi f_n$ của @eq:stw-string-frequencies. Khi bước sóng $2L/n$ dài so với khoảng cách $a$, việc chuỗi được tạo từ các hạt không gây ra khác biệt nào. Với các mode cao của chuỗi, hàm sin cong xuống dưới đường thẳng, như @fig:stw-harmonic-ladder cho thấy với chín hạt: tại $n = 9$, tần số của chuỗi thấp hơn của dây 30 phần trăm. Một sợi dây là một chuỗi có các hạt gần nhau đến mức mọi mode mà ta nghe được đều là mode sóng dài. @fig:stw-chain-string đặt các mode của hai hệ cạnh nhau.

::: figure fig:stw-chain-string {fig=m2-08-chain-string width=1}
Ba mode đầu tiên của một chuỗi năm hạt (các chấm, nối với nhau bằng những đoạn dây thẳng) và của một sợi dây có cùng chiều dài (các đường cong). Các hạt nằm trên các đường cong. Hãy so sánh các hình dạng, rồi so sánh các tần số ghi bên cạnh mỗi mode.
:::

## Phím đàn và họa âm tự nhiên {#sec:stw-frets}

Người chơi guitar đổi nốt bằng cách bấm dây xuống một [phím đàn]{.idx key="phím đàn"}, làm phần dây dao động ngắn lại. Lực căng và khối lượng trên một đơn vị chiều dài giữ nguyên, nên $f_1$ tỉ lệ với $1/L$. Âm nhạc phương Tây chia [quãng tám]{.idx}, tức tỉ số 2, thành mười hai bậc bằng nhau gọi là [nửa cung]{.idx}, nên mỗi bậc nhân tần số với $2^{1/12} = 1{,}0595$. Để nâng nốt lên $m$ nửa cung, chiều dài phần dây dao động phải là $L_m = L\,2^{-m/12}$.

::: example ex:stw-frets (Các phím đàn nằm ở đâu)
Một cây đàn guitar có chiều dài $L = \qty{0.650}{m}$ từ lược đàn đến ngựa đàn. Trước hết hãy ước lượng: mỗi nửa cung làm dây ngắn đi khoảng 6 phần trăm, nên phím thứ nhất cách lược đàn khoảng \qty{40}{mm}. Tính chi tiết, chiều dài phần dây dao động ứng với một, bảy và mười hai nửa cung là
$$ L_1 = L\,2^{-1/12} = \qty{0.6135}{m}, \qquad L_7 = L\,2^{-7/12} = \qty{0.4338}{m}, \qquad L_{12} = L\,2^{-12/12} = \qty{0.3250}{m} . $$
Vậy phím thứ nhất cách lược đàn \qty{36.5}{mm}, phím thứ bảy \qty{216.2}{mm}, và phím thứ mười hai \qty{325.0}{mm}, đúng nửa đường tới ngựa đàn. Khoảng cách giữa các phím co lại theo cùng một thừa số $2^{-1/12}$ sau mỗi bậc, như @fig:stw-frets vẽ đúng tỉ lệ.
:::

::: figure fig:stw-frets {fig=m2-08-frets width=1}
Cần của một cây đàn guitar có chiều dài \qty{0.650}{m} từ lược đàn đến ngựa đàn, với mười hai phím đầu tiên vẽ đúng tỉ lệ. Các mũi tên chỉ chiều dài phần dây dao động khi để dây buông, khi bấm phím thứ bảy và khi bấm phím thứ mười hai. Hãy nhìn xem khoảng cách giữa các phím thay đổi thế nào dọc theo cần đàn.
:::

Phím thứ bảy cho tỉ số $2^{7/12} = 1{,}498$, gần bằng $3/2$. Nốt ở đó, cao hơn dây buông một [quãng năm]{.idx key="quãng năm (âm nhạc)"}, có họa âm thứ hai tại $2 \times 1{,}498 f_1 \approx 3f_1$, trùng với họa âm thứ ba của dây buông. Hai nốt có các họa âm trùng nhau nghe êm tai khi vang cùng nhau, và đó là lí do quãng năm là bậc phổ biến nhất trong âm nhạc sau quãng tám.

Người chơi guitar cũng có thể chơi một nốt mà không bấm dây xuống phím. Hãy chạm nhẹ vào điểm giữa của dây rồi gảy. Ngón tay chặn mọi chuyển động tại điểm giữa, nên chỉ những mode có nút tại $x = L/2$ tiếp tục dao động: $n = 2, 4, 6, \dots$. Nốt nghe được cao hơn dây buông một quãng tám và nghe trong trẻo. Chạm nhẹ tại $L/3$ thì còn lại các mode $3, 6, 9, \dots$, cho một nốt ở $3f_1$. Các nốt này là các [họa âm tự nhiên]{.idx key="họa âm!tự nhiên"} của dây, và @fig:stw-natural cho thấy ngón tay chọn ra chúng như thế nào.

::: figure fig:stw-natural {fig=m2-08-natural width=1}
Chạm nhẹ tại $L/3$ (dấu ngón tay). Mode 1 phải chuyển động tại chỗ ngón tay, nên cái chạm làm nó tắt (nét đứt). Mode 3 và mode 6 có nút tại chỗ ngón tay và tiếp tục dao động. Hãy tìm mode tiếp theo còn tồn tại.
:::

::: check chk:stw-string-modes
1. Một sợi dây dài \qty{0.80}{m} có âm cơ bản ở \qty{110}{Hz}. Tìm tốc độ của sóng trên dây, và vị trí các nút của mode 3.
2. Một người chơi guitar tăng lực căng của một dây thêm 21 phần trăm. Âm cơ bản thay đổi theo thừa số nào?
3. Mode 10 của một chuỗi 99 hạt thấp hơn công thức của dây bao nhiêu phần trăm? So sánh với mode 9 của một chuỗi chín hạt. Dùng @eq:stw-chain-limit.
:::

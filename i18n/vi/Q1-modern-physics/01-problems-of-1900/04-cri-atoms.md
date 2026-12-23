---
title: Những nguyên tử lẽ ra không tồn tại
source: content/Q1-modern-physics/01-problems-of-1900/04-cri-atoms.md
source_hash: "1d68a145"
translator: agent
reviewed_by: ""
---

Cho hiđrô vào một ống thuỷ tinh ở áp suất thấp rồi cho dòng điện chạy qua. Khí phát sáng màu hồng, và máy quang phổ tách ánh sáng ấy thành vài vạch màu sắc nét, xen giữa là những khoảng tối. Vật rắn nóng cho một dải màu liên tục; còn chất khí loãng và nóng gồm các nguyên tử cho các vạch, mỗi nguyên tố một tập vạch riêng. Mục này cho thấy các vạch tuân theo những quy tắc số đơn giản, và vật lí cổ điển không giải thích được chúng. Tệ hơn, vật lí cổ điển dự đoán rằng nguyên tử có electron chuyển động không thể tồn tại dù chỉ một nanô giây.

## Quang phổ vạch

Đến năm 1860, Gustav Kirchhoff và Robert Bunsen đã cho thấy mỗi nguyên tố trong ngọn lửa hay trong sự phóng điện phát ra một tập bước sóng riêng. Rồi họ dùng các vạch để tìm ra hai nguyên tố mới là xesi và rubiđi. @fig:cri-spectra cho thấy các vạch của hiđrô và của thuỷ ngân trong vùng nhìn thấy, lấy từ Cơ sở dữ liệu Phổ Nguyên tử NIST [@kramida2026].

::: figure fig:cri-spectra {fig=q1-01-spectra width=1}
Các vạch nhìn thấy của hiđrô (trên) và thuỷ ngân (dưới), với bước sóng trong không khí lấy từ Cơ sở dữ liệu Phổ Nguyên tử NIST [@kramida2026]. Chiều cao của một vạch cho biết cường độ tương đối của nó theo thang lôga; cơ sở dữ liệu chỉ cho cường độ như một chỉ dẫn gần đúng. Các vạch của hiđrô dồn lại gần nhau về phía tím.
:::

::: experiment xp:cri-hydrogen-lines (Các vạch của hiđrô)
Cơ sở dữ liệu Phổ Nguyên tử NIST liệt kê bước sóng đo được của các vạch của nguyên tử hiđrô từ nhiều nguồn [@kramida2026]. Trong không khí, bốn vạch nhìn thấy sáng nằm ở $\qty{656.279}{nm}$, $\qty{486.135}{nm}$, $\qty{434.0472}{nm}$ và $\qty{410.1734}{nm}$, với độ bất định từ $\qty{0.0006}{nm}$ đến $\qty{0.005}{nm}$. Tệp `data/Q1/nist-h-lines/extract/h-lines.csv` liệt kê 35 vạch của dãy này trong không khí. Tệp cũng có các dãy trong vùng tử ngoại và hồng ngoại, trong chân không và trong không khí.
:::

Năm 1885, Johann Balmer, một giáo viên ở một trường nữ sinh tại Basel, tìm ra một quy tắc cho bốn vạch nhìn thấy của hiđrô [@balmer1885]. Với một số nguyên $n$,

$$
\lambda = B\,\frac{n^2}{n^2 - 4}, \qquad n = 3, 4, 5, \ldots,
$$ {#eq:cri-balmer}

trong đó $B$ là một hằng số. Balmer lấy $B = \qty{364.56}{nm}$ từ các phép đo của Ångström. Các vạch với $n = 3, 4, 5, 6$ là bốn vạch nhìn thấy. Khi $n$ tăng, các vạch dồn về giới hạn $\lambda = B$, như @fig:cri-balmer cho thấy.

::: example ex:cri-balmer-n6 (Dự đoán một vạch của hiđrô)
Tìm $B$ từ vạch đỏ, $n = 3$, và dự đoán vạch tím, $n = 6$.

Từ @eq:cri-balmer với $n = 3$, $656{,}279\ \mathrm{nm} = B \times 9/5$, nên $B = \qty{364.599}{nm}$. Với $n = 6$,

$$
\lambda = \qty{364.599}{nm} \times \frac{36}{32} = \qty{410.174}{nm}.
$$

Vạch đo được nằm ở $\qty{410.1734(6)}{nm}$. Quy tắc tìm từ một vạch dự đoán một vạch khác với sai lệch $\qty{0.001}{nm}$, tức một phần $400\,000$.
:::

::: figure fig:cri-balmer {fig=q1-01-balmer width=0.8}
Các vạch của dãy Balmer của hiđrô trong không khí (các chấm) [@kramida2026] và công thức Balmer, @eq:cri-balmer, với $B = \qty{364.599}{nm}$ lấy từ vạch $n = 3$ (đường cong). Các vạch tiến tới giới hạn $\lambda = B$ (nét đứt).
:::

Quy tắc của Balmer không phải là lí thuyết: nó không nói gì về lí do các vạch nằm ở chỗ của chúng. Johannes Rydberg viết nó ở dạng tổng quát hơn vào năm 1890. Về sau người ta thấy những dãy khác của hiđrô, trong vùng tử ngoại và hồng ngoại, cũng tuân theo cùng dạng đó. Chương 8 rút ra quy tắc này. Với lí thuyết cổ điển, các số nguyên là một câu đố. Sợi dây dao động có các hoạ âm ở các bội nguyên của một tần số. Nhưng các tần số của hiđrô tuân theo $1/2^2 - 1/n^2$, và không hệ lò xo hay dây nào có quy luật đó.

## Electron trong nguyên tử

Năm 1897, J. J. Thomson cho thấy tia âm cực là những hạt có tỉ số điện tích trên khối lượng lớn hơn rất nhiều so với mọi ion (@sec:cri-new-rays). Các electron này có mặt trong mọi nguyên tử, mà nguyên tử trung hoà về điện, nên nó cũng phải chứa điện tích dương. Năm 1904, Thomson đề xuất một mô hình nguyên tử [@thomson1904]. Điện tích dương phân bố trên một quả cầu cỡ nguyên tử, và các electron nằm bên trong, @fig:cri-thomson. Electron bị dời khỏi tâm chịu một lực kéo về tâm, tỉ lệ với khoảng cách. Vì thế nó dao động với một tần số duy nhất và phát ra ánh sáng có tần số đó.

::: figure fig:cri-thomson {fig=q1-01-thomson width=0.6}
Mô hình nguyên tử của Thomson năm 1904. Điện tích dương phân bố trên một quả cầu, và các electron nằm bên trong nó. Một electron bị dời khỏi vị trí của nó sẽ dao động và phát ra ánh sáng. Mô hình là một hình phác, không theo tỉ lệ.
:::

Lấy quả cầu cỡ nguyên tử hiđrô, bán kính $a_0 = \const[3]{a_0}$. Trong đó electron dao động ở bước sóng $\qty{46}{nm}$, trong vùng tử ngoại xa (@exr:cri-thomson-frequency). Mô hình cho một vạch trong khi hiđrô có cả các dãy vạch, và nó còn đặt vạch đó sai chỗ. Chương 6 cho thấy sự tán xạ của các hạt alpha đã chấm dứt mô hình này vào năm 1911 như thế nào: điện tích dương của nguyên tử nằm trong một hạt nhân rất nhỏ. Khi đó electron phải chuyển động quanh hạt nhân như hành tinh quanh Mặt Trời. Điều đó làm vấn đề tệ hơn.

## Công thức Larmor

Điện từ học dự đoán rằng mọi điện tích có gia tốc đều phát ra sóng điện từ (@sec:emw-spectrum). Năm 1897, Joseph Larmor tìm ra công suất mà nó phát ra [@larmor1897].

::: theorem thm:cri-larmor (Công thức Larmor) {lean="none: a result of Maxwell's equations that Q1 cites; a Lean proof needs the retarded fields, which Physlib does not have"}
Xét một điện tích điểm $q$ chuyển động với tốc độ nhỏ hơn $c$ rất nhiều và có gia tốc $a$. Nó phát ra sóng điện từ với tổng công suất

$$
P = \frac{q^2a^2}{6\pi\varepsilon_0 c^3}.
$$ {#eq:cri-larmor}

Phần lớn công suất phát ra theo hướng vuông góc với gia tốc. Công suất tỉ lệ với $\sin^2\theta$, trong đó $\theta$ là góc tính từ hướng của gia tốc.
:::

Đây là **công thức Larmor**. Muốn rút ra đầy đủ thì cần các trường của điện tích chuyển động; Griffiths trình bày cách làm đó [@griffiths2017], và @fig:cri-larmor cho thấy dạng phân bố của công suất. Công thức này đúng với thực tế. Nó cho công suất của ăng-ten vô tuyến, nơi nhiều electron dao động cùng nhau. Nó cũng cho tia X mà electron phát ra khi dừng lại trong kim loại (@sec:cri-new-rays). Điều kiện của nó là điện tích điểm và tốc độ nhỏ hơn $c$ rất nhiều. Electron trong nguyên tử hiđrô có tốc độ nhỏ hơn $c/100$, nên công thức áp dụng được.

::: figure fig:cri-larmor {fig=q1-01-larmor width=0.6}
Công suất mà một điện tích có gia tốc phát ra trên một đơn vị góc khối, theo góc $\theta$ tính từ gia tốc $\boldsymbol{a}$. Nó tỉ lệ với $\sin^2\theta$: không có công suất nào phát ra dọc theo $\boldsymbol{a}$, và công suất lớn nhất phát ra theo hướng vuông góc với nó.
:::

## Sự sụp đổ của nguyên tử cổ điển

Giả sử electron trong nguyên tử hiđrô chuyển động trên một đường tròn bán kính $r$ quanh proton. Lực điện cho nó gia tốc hướng tâm

$$
a = \frac{e^2}{4\pi\varepsilon_0 m_e r^2}.
$$ {#eq:cri-orbit-a}

Theo @eq:cri-larmor, electron phát ra công suất, nên nó mất năng lượng và chuyển sang quỹ đạo nhỏ hơn. Ở đó gia tốc của nó lớn hơn, và nó mất năng lượng nhanh hơn.

::: derivation der:cri-collapse (Nguyên tử cổ điển tồn tại được bao lâu)
Trên đường tròn bán kính $r$, năng lượng của electron, gồm động năng và thế năng, là $E = -e^2/(8\pi\varepsilon_0 r)$ (E1, và Chương 8). Khi đó $\mathrm{d}E/\mathrm{d}t = (e^2/8\pi\varepsilon_0 r^2)\,\mathrm{d}r/\mathrm{d}t$. Giả sử quỹ đạo co lại chậm, để trong mỗi vòng nó gần như vẫn là đường tròn. Khi đó tốc độ biến đổi này bằng $-P$, với $P$ từ @eq:cri-larmor và $a$ từ @eq:cri-orbit-a:

$$
\frac{e^2}{8\pi\varepsilon_0 r^2}\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{e^2}{6\pi\varepsilon_0 c^3}\left(\frac{e^2}{4\pi\varepsilon_0 m_e r^2}\right)^2.
$$

Đặt $r_e = e^2/(4\pi\varepsilon_0 m_e c^2) = \qty{2.818e-15}{m}$, một độ dài được xác định bởi điện tích và khối lượng của electron. Phương trình trở thành

$$
\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{4 r_e^2 c}{3 r^2}, \qquad\text{so}\qquad r^2\,\mathrm{d}r = -\frac{4}{3}r_e^2 c\,\mathrm{d}t.
$$

Lấy tích phân từ bán kính $r_0$ tại $t = 0$ đến $r = 0$:

$$
t_\mathrm{collapse} = \frac{r_0^3}{4 r_e^2 c}.
$$ {#eq:cri-collapse}
:::

::: example ex:cri-collapse (Thời gian sống của một nguyên tử hiđrô cổ điển)
Tìm thời gian để electron của một nguyên tử hiđrô rơi từ $r_0 = \const[4]{a_0}$, bán kính mà Chương 8 tìm ra, vào proton.

Từ @eq:cri-collapse,

$$
t_\mathrm{collapse} = \frac{(\const[4]{a_0})^3}{4 \times (\qty{2.818e-15}{m})^2 \times \const{c}} = \qty{1.56e-11}{s}.
$$

Trên quỹ đạo đầu tiên, electron có tốc độ $\qty{2.19e6}{m/s}$, và nó đi $6{,}58 \times 10^{15}$ vòng mỗi giây. Mỗi vòng nó chỉ mất $3{,}3 \times 10^{-6}$ năng lượng, nên điều kiện của phép rút ra đúng cho đến cuối. Nhưng sau 16 picô giây, nguyên tử không còn nữa.
:::

Kết quả này là **sự sụp đổ của nguyên tử cổ điển**. @fig:cri-collapse cho thấy bán kính theo thời gian. Lúc đầu quỹ đạo co lại chậm, rồi sụp hẳn vào trong. Khi quỹ đạo co lại, tần số quay tăng lên, nên nguyên tử phát ra một dải tần số quét liên tục, không phải các vạch. Vật lí cổ điển thất bại hai lần: nó không giải thích được tại sao nguyên tử bền, và cũng không giải thích được tại sao nguyên tử phát ra các vạch sắc nét. Mà nguyên tử thì bền: những tảng đá cổ nhất trên Trái Đất có tuổi bốn tỉ năm, và nguyên tử trong đó chưa sụp đổ. Chương 8 cho thấy năm 1913 Niels Bohr đặt ra một quy tắc giữ electron trên các quỹ đạo cố định như thế nào. Rồi Chương 10 và 11 thay các quỹ đạo bằng sóng.

::: figure fig:cri-collapse {fig=q1-01-collapse width=1 interactive=classical-collapse}
Sự sụp đổ của một nguyên tử hiđrô cổ điển. (a) Đường đi của electron, với số vòng ít hơn rất nhiều so với số thật, khoảng $200\,000$; không theo tỉ lệ. (b) Bán kính theo thời gian từ @eq:cri-collapse: $r = r_0\,(1 - t/t_\mathrm{collapse})^{1/3}$, đạt giá trị không tại $t_\mathrm{collapse} = \qty{15.6}{ps}$.
:::

::: check chk:cri-atoms
1. Bước sóng của vạch thuộc dãy Balmer với $n = 4$ là bao nhiêu nếu $B = \qty{364.6}{nm}$?
2. Công suất theo công thức Larmor thay đổi bao nhiêu lần khi bán kính của một quỹ đạo cổ điển giảm một nửa?
3. Nêu hai sự kiện về nguyên tử mà mô hình hành tinh cổ điển không giải thích được.
:::

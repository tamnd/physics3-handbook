---
title: Các thí nghiệm cho thấy gì
source: content/Q1-modern-physics/04-photoelectric-effect/01-pho-observations.md
source_hash: "94c11d12"
translator: agent
reviewed_by: ""
---

Ánh sáng lấy electron ra khỏi kim loại, và Chương 1 đã để lại một sự kiện lạ về các electron đó (@sec:cri-light-electrons). Năm 1902 Lenard thấy rằng ánh sáng có công suất lớn hơn giải phóng nhiều electron hơn, nhưng năng lượng lớn nhất của chúng vẫn như cũ. Vì sao công suất của ánh sáng không làm thay đổi năng lượng của từng electron? Trước khi tìm câu trả lời, ta cần các sự kiện ở dạng chính xác. Vì vậy mục này mô tả phép đo bằng tế bào quang điện hiện đại và thu thập năm kết quả mà mọi lí thuyết về hiện tượng này phải giải thích. Ta cho các kết quả với kali trong ánh sáng của đèn thuỷ ngân. Các thí nghiệm từ năm 1900 đến năm 1916 thường dùng kim loại và nguồn sáng này.

## Tế bào quang điện

Ánh sáng chiếu vào kim loại có thể giải phóng electron khỏi bề mặt kim loại. Đây là **hiện tượng quang điện**, và các electron rời đi là các quang electron. Để đo hiện tượng này, ta dùng tế bào quang điện, @fig:pho-phototube. Bóng thuỷ tinh của nó chứa chân không, nên các electron không va vào phân tử không khí và bề mặt kim loại giữ được sạch. Catốt là một tấm kim loại lớn, hoặc một lớp kim loại mỏng ở mặt trong của bóng. Anốt là một dây hoặc một vòng nhỏ thu các electron. Một nguồn có hiệu điện thế thay đổi được đặt điện thế $V$ của anốt so với catốt. Một đồng hồ nhạy đọc dòng điện $I$ trong mạch. Dòng điện này nhỏ, cỡ từ nanôampe đến micrôampe.

::: figure fig:pho-phototube {fig=q1-04-phototube width=1 interactive=phototube}
Một tế bào quang điện trong mạch của nó, một hình phác không theo tỉ lệ. Ánh sáng chiếu vào catốt và giải phóng electron, các electron này bay tới anốt. Một nguồn có hiệu điện thế thay đổi được đặt điện thế $V$ của anốt so với catốt, và một đồng hồ đọc dòng điện $I$.
:::

Khi $V$ dương, anốt hút các electron, và mọi electron rời catốt đều tới được anốt. Khi $V$ âm, anốt đẩy các electron trở lại. Electron rời catốt với động năng $K$ mất dần năng lượng cho điện trường trên đường đi. Nó chỉ tới được anốt nếu $K$ lớn hơn $e|V|$, trong đó $e$ là điện tích nguyên tố. Khi $V$ càng âm, càng ít electron tới anốt, và tại một hiệu điện thế nào đó thì dòng điện ngừng.

Hiệu điện thế tại đó dòng điện ngừng, lấy là một số dương $V_0$, là **hiệu điện thế hãm**. Tại $V = -V_0$ ngay cả các electron nhanh nhất cũng quay lại, nên động năng lớn nhất của các electron là

$$
K_\mathrm{max} = eV_0.
$$ {#eq:pho-kmax}

Như vậy hiệu điện thế hãm là số đo của một năng lượng. Electron có năng lượng $K_\mathrm{max} = \qty{1}{eV}$ dừng lại tại $V_0 = \qty{1}{V}$. Trong mục này $V$ là hiệu điện thế mà nguồn đặt vào. Nhưng hai kim loại khác nhau tiếp xúc nhau cũng có một hiệu điện thế nhỏ giữa chúng, gọi là hiệu điện thế tiếp xúc, và nó cộng thêm vào $V$. Mục 4 cho thấy Millikan đã đo nó và tính đến nó như thế nào.

::: example ex:pho-reading (Một số đọc cho biết gì)
Trong một tế bào quang điện, dòng điện ngừng tại $V = \qty{-0.76}{V}$, và với $V = \qty{+5}{V}$ đồng hồ đọc $\qty{2.0}{\micro A}$. Tìm tốc độ lớn nhất của các electron và số electron rời catốt mỗi giây.

Theo @eq:pho-kmax, $K_\mathrm{max} = eV_0 = \qty{0.76}{eV} = \qty{1.22e-19}{J}$. Các electron chậm so với $c$, nên $K = \frac{1}{2}mv^2$ đúng với khối lượng $m_\mathrm{e}$ của electron, và $v_\mathrm{max} = \sqrt{2K_\mathrm{max}/m_\mathrm{e}} = \qty{5.2e5}{m/s}$. Với $V = \qty{+5}{V}$ mọi electron tới anốt, nên mỗi giây có $I/e = \qty{2.0e-6}{A}/\const{e} = 1{,}25 \times 10^{13}$ electron rời catốt. Dòng điện cho biết số electron; hiệu điện thế hãm cho biết năng lượng của electron nhanh nhất.
:::

## Dòng điện theo hiệu điện thế

@fig:pho-iv-intensity cho dòng điện theo hiệu điện thế với ánh sáng một màu, vạch tím của thuỷ ngân tại $\qty{404.7}{nm}$, ở hai công suất. Các đường cong đến từ một mô hình đơn giản của tế bào, @der:pho-retarding, với hiệu điện thế hãm của kali trong ánh sáng này. Chúng có hình dạng của các đường cong đo được, nhưng chúng không phải là số đo.

::: figure fig:pho-iv-intensity {fig=q1-04-iv-intensity width=1}
Dòng điện của một tế bào quang điện có catốt kali trong ánh sáng tím $\qty{404.7}{nm}$, từ một mô hình, không phải một phép đo. (a) Dòng điện theo hiệu điện thế của anốt với hai công suất của ánh sáng. Cả hai đường cong về không tại cùng một hiệu điện thế, $-V_0$. (b) Dòng quang điện bão hoà theo công suất của ánh sáng: một đường thẳng đi qua gốc.
:::

Đồ thị cho thấy hai sự kiện. Thứ nhất, tại $V$ dương lớn, dòng điện không tăng nữa: mọi electron rời catốt đều tới anốt. Dòng điện lớn nhất này là dòng quang điện bão hoà $I_\mathrm{s}$. Nó tỉ lệ với công suất của ánh sáng, hình (b): công suất gấp đôi giải phóng số electron gấp đôi mỗi giây. Thứ hai, hai đường cong về không tại cùng một hiệu điện thế. Hiệu điện thế hãm, và do đó năng lượng lớn nhất của các electron, không phụ thuộc vào công suất của ánh sáng. Lenard thấy cả hai sự kiện vào năm 1902 trong một khoảng rộng của công suất đèn hồ quang của ông [@lenard1902].

Hãy nhìn các đường cong gần hiệu điện thế hãm: dòng điện không giảm về không theo một bậc thang sắc nét. Đó là vì các electron rời kim loại với nhiều năng lượng khác nhau và theo nhiều hướng khác nhau. Chỉ chuyển động từ catốt hướng tới anốt mới chống lại điện trường. Vì vậy chỉ phần năng lượng trong chuyển động này là có tác dụng. Một mô hình cho thấy hình dạng đó.

::: derivation der:pho-retarding (Hình dạng của dòng điện gần hiệu điện thế hãm)
Lấy một catốt phẳng và một anốt phẳng, song song và gần nhau. Cho các electron rời catốt với động năng phân bố đều từ 0 đến $K_\mathrm{max}$. Cho hướng của chúng theo định luật Lambert. Theo định luật này, số electron trên một đơn vị góc khối tỉ lệ với $\cos\theta$, với $\theta$ là góc so với pháp tuyến. Chỉ chuyển động dọc theo pháp tuyến mới chống lại điện trường. Electron có năng lượng $K$ tại góc $\theta$ có năng lượng $K\cos^2\theta$ trong chuyển động này. Với $u = \cos^2\theta$, định luật Lambert làm cho $u$ phân bố đều từ 0 đến 1. Đặt $E = e|V|$. Khi đó electron có năng lượng $K$ tới được anốt khi có hiệu điện thế $-|V|$ với xác suất $1 - E/K$, nếu $K > E$. Giá trị trung bình của xác suất này theo $K$ từ $E$ đến $K_\mathrm{max}$, với trọng số $1/K_\mathrm{max}$, là

$$
\frac{I}{I_\mathrm{s}} = 1 - x + x\ln x, \qquad x = \frac{e|V|}{K_\mathrm{max}},
$$ {#eq:pho-retarding}

với $-V_0 \le V \le 0$. Với $V \ge 0$, $I = I_\mathrm{s}$.
:::

Tại $x = 1$, @eq:pho-retarding cho $I = 0$, và hệ số góc $\ln x$ của nó cũng bằng không tại đó: đường cong gặp trục mà không có góc gãy. Vì vậy gần $-V_0$ dòng điện vẫn nhỏ trong cả một khoảng hiệu điện thế. Đồng hồ có nhiễu đọc nó là không hơi sớm trước $-V_0$. Điều này làm hiệu điện thế hãm thành con số khó đọc chính xác nhất của thí nghiệm. Mô hình chỉ đúng với các giả thiết của nó. Trong tế bào thật, anốt nhỏ hơn catốt, và điện trường không đều. Các năng lượng cũng không phân bố đều. Vì vậy hình dạng thay đổi, nhưng đường cong vẫn gặp trục một cách trơn.

## Màu của ánh sáng

@fig:pho-iv-colours cho cùng tế bào đó trong ba vạch của thuỷ ngân: tử ngoại $\qty{365.0}{nm}$, tím $\qty{404.7}{nm}$ và lam $\qty{435.8}{nm}$. Bây giờ hiệu điện thế hãm thay đổi: bước sóng càng ngắn, $V_0$ càng lớn. Trong vạch lục, $\qty{546.1}{nm}$, một catốt kali không cho dòng điện nào ở mọi hiệu điện thế và mọi công suất. Mỗi kim loại có một tần số ánh sáng thấp nhất, **tần số ngưỡng** $\nu_0$, dưới tần số đó nó không phát ra electron nào. Với kali $\nu_0$ nằm trong vùng lục; với kẽm và đồng nó nằm trong vùng tử ngoại, vì thế Hallwachs cần ánh sáng tử ngoại (@sec:cri-light-electrons).

::: figure fig:pho-iv-colours {fig=q1-04-iv-colours width=1}
Dòng điện của cùng tế bào quang điện mô hình có catốt kali trong ba vạch của thuỷ ngân. Ánh sáng có bước sóng ngắn hơn cần một hiệu điện thế lớn hơn để làm dừng các electron. Các dòng bão hoà phụ thuộc vào công suất của mỗi vạch và được vẽ khác nhau có chủ ý.
:::

Hiệu điện thế hãm theo tần số $\nu = c/\lambda$ của ánh sáng là một đường thẳng, @fig:pho-v0-nu. Millikan chứng tỏ điều này vào năm 1916 với sự cẩn thận lớn, và Mục 4 làm khớp các điểm của ông. Đường thẳng cắt trục tại $\nu_0$. Dưới $\nu_0$ không có electron và do đó không có hiệu điện thế hãm. Hệ số góc của đường thẳng như nhau với mọi kim loại; chỉ $\nu_0$ thay đổi.

::: figure fig:pho-v0-nu {fig=q1-04-v0-nu width=0.8}
Hiệu điện thế hãm theo tần số của ánh sáng, như phương trình Einstein của Mục 3 cho với kali, với công thoát của @fig:pho-work-functions. Dưới tần số ngưỡng $\nu_0$ không có electron nào rời kim loại. Mục 4 cho các điểm đo của Millikan.
:::

## Năm kết quả

Các phép đo từ năm 1900 đến năm 1916 cho năm kết quả với một kim loại sạch trong chân không.

1. Dòng quang điện bão hoà tỉ lệ với công suất của ánh sáng, ở một tần số cố định.
2. Hiệu điện thế hãm không phụ thuộc vào công suất của ánh sáng.
3. Hiệu điện thế hãm tăng tuyến tính theo tần số của ánh sáng, với một hệ số góc như nhau với mọi kim loại.
4. Dưới một tần số ngưỡng $\nu_0$, phụ thuộc vào kim loại, không có electron nào rời đi, ở mọi công suất.
5. Các electron rời đi ngay khi ánh sáng tới. Chưa đo được độ trễ nào, kể cả trong ánh sáng yếu, khi dòng điện nhỏ.

Lí thuyết sóng của ánh sáng tiên đoán được kết quả thứ nhất. Nó không tiên đoán được bốn kết quả kia, như mục sau cho thấy (@sec:pho-waves-fail).

::: check chk:pho-observations
1. Dòng điện của một tế bào quang điện ngừng tại $V = \qty{-1.5}{V}$. Động năng lớn nhất của các electron là bao nhiêu, tính bằng eV và bằng J?
2. Công suất của ánh sáng giảm còn một phần ba. Dòng bão hoà và hiệu điện thế hãm thay đổi thế nào?
3. Vì sao hiệu điện thế hãm khó đọc hơn dòng bão hoà?
:::

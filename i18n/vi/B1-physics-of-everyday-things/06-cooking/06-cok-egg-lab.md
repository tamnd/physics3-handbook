---
title: "Thực hành: trứng và sô cô la"
source: content/B1-physics-of-everyday-things/06-cooking/06-cok-egg-lab.md
source_hash: "9775a7da"
translator: agent
reviewed_by: ""
---

Một căn bếp có đo được một tính chất của quả trứng và cả tốc độ ánh sáng không? Mô hình quả trứng ở @sec:cok-egg dựa vào một con số, hệ số khuếch tán $D$. Trong phần đầu của bài thực hành, bạn luộc trứng vài phút, cắt ra và đo phần lõi còn lỏng. Từ cỡ của lõi, bạn tìm ra $D$. Trong phần thứ hai, bạn làm chảy một thanh sô cô la trong lò vi sóng và tìm tốc độ của sóng từ các chỗ chảy.

::: lab lab:cok-egg-chocolate (Trứng và sô cô la) {kind=home kit=kitchen}
*Mục tiêu.* Tìm hệ số khuếch tán nhiệt của quả trứng từ cỡ của lõi còn lỏng sau một lần luộc ngắn. Rồi tìm tốc độ của sóng trong lò vi sóng từ các chỗ chảy trên một thanh sô cô la.

*Dụng cụ.* Chín quả trứng lấy từ tủ lạnh, ba quả nhỏ, ba quả vừa và ba quả to. Một nồi chứa được ít nhất $\qty{3}{L}$ nước, một muôi có lỗ, một bát nước đá và một cân nhà bếp đọc tới gam. Một con dao sắc, một cái thớt, một thước kẻ chia milimét và một điện thoại có đồng hồ bấm giờ và máy ảnh. Cho phần thứ hai, một lò vi sóng, một cái đĩa, một cốc nước và năm thanh sô cô la to, dẹt.

::: safety
Làm cùng một người lớn trong bếp. Nước sôi gây bỏng, nên hãy thả trứng bằng muôi và xoay cán nồi vào trong. Cắt trên thớt, tránh xa ngón tay. Không bao giờ chạy lò vi sóng khi lò trống, vì thế luôn để một cốc nước bên trong. Không cho kim loại vào lò, và chỉ lấy ra đĩa xoay bằng thủy tinh. Sô cô la chảy và cái đĩa đều nóng, nên hãy dùng găng tay lò.
:::

*Cách làm, phần 1.* @fig:cok-lab-kit cho thấy những gì bạn đo.

1. Cân mỗi quả trứng chính xác tới gam, và đánh dấu nó bằng bút chì.
2. Đun nồi nước tới khi sôi mạnh, không đậy nắp và để lửa to.
3. Thả một quả nhỏ, một quả vừa và một quả to lấy từ tủ lạnh vào nước, và bấm giờ.
4. Sau $\qty{4}{min}$, vớt cả ba quả sang bát nước đá, và để chúng ở đó $\qty{2}{min}$.
5. Để các quả còn lại trong tủ lạnh cho tới lượt của chúng. Đun nước sôi mạnh trở lại, rồi lặp lại với ba quả trong $\qty{5}{min}$ và với ba quả cuối trong $\qty{6}{min}$.
6. Bóc vỏ mỗi quả, cắt đôi ngang chỗ rộng nhất, và đo bề rộng $2a$ của phần còn lỏng.

*Cách làm, phần 2.*

1. Lấy đĩa xoay ra, và đặt một cốc nước ở một góc phía sau của lò.
2. Đặt nằm một thanh sô cô la lên đĩa, ở giữa lò.
3. Làm nóng ở công suất tối đa trong $\qty{15}{s}$. Rồi làm nóng mỗi lần $\qty{5}{s}$ tới khi xuất hiện hai hay ba chỗ mềm, bóng.
4. Đo khoảng cách $\ell$ giữa tâm của hai chỗ cạnh nhau, dọc theo thanh.
5. Đọc tần số $f$ trên nhãn ở mặt sau của lò.
6. Lặp lại với bốn thanh còn lại, mỗi thanh ở một chỗ mới trên đĩa.

::: figure fig:cok-lab-kit {fig=b1-06-lab-kit width=0.85}
Những gì bài thực hành đo, không theo tỉ lệ. (a) Một quả trứng cắt đôi sau một lần luộc ngắn: một vành lòng trắng đã đông quanh một lõi còn lỏng rộng $2a$. (b) Một thanh sô cô la sau một lần làm nóng ngắn khi không có đĩa xoay: các chỗ mềm cách nhau một khoảng $\ell$.
:::

*Phân tích, phần 1.* Tìm bán kính $R$ của mỗi quả trứng từ khối lượng của nó, như ở @sec:cok-egg, với khối lượng riêng của nước. Mép của lõi còn lỏng là chỗ quả trứng ở $\qty{63}{°C}$ khi được vớt khỏi nồi. Với $T_0 = \qty{4}{°C}$ và $T_\mathrm{w} = \qty{100}{°C}$, chỗ này có $\theta = 37/96 = 0{,}385$. Khi đó @eq:cok-sphere-series cho tỉ số $a/R$ là hàm của một số duy nhất, $Dt/R^2$:

| $Dt/R^2$ | 0,04 | 0,05 | 0,06 | 0,07 | 0,08 | 0,09 | 0,10 | 0,11 | 0,12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $a/R$ | 0,8076 | 0,7747 | 0,7417 | 0,7080 | 0,6730 | 0,6361 | 0,5966 | 0,5534 | 0,5055 |

Với mỗi quả trứng, tìm $a/R$, đọc $Dt/R^2$ từ bảng bằng nội suy tuyến tính, rồi giải ra $D$.

*Bản ghi mẫu, phần 1.* Các số đọc dưới đây là mô phỏng, không phải đo được. Chúng lấy từ quả trứng mô hình của @sec:cok-egg với $D = \qty{1.5e-7}{m^2/s}$. Mỗi bề rộng được cộng thêm một sai số ngẫu nhiên $\qty{1}{mm}$ (một độ lệch chuẩn), rồi làm tròn tới milimét. Cột cuối cho bề rộng của mô hình khi không có sai số.

| Cỡ | Khối lượng (g) | Thời gian (phút) | $2a$, mô phỏng (mm) | $2a$, mô hình (mm) |
| --- | --- | --- | --- | --- |
| nhỏ | 49 | 4 | 33 | 32,2 |
| nhỏ | 52 | 5 | 29 | 30,5 |
| nhỏ | 50 | 6 | 26 | 26,6 |
| vừa | 59 | 4 | 36 | 35,5 |
| vừa | 61 | 5 | 35 | 33,7 |
| vừa | 60 | 6 | 31 | 30,6 |
| to | 71 | 4 | 37 | 39,0 |
| to | 69 | 5 | 36 | 36,1 |
| to | 70 | 6 | 33 | 33,9 |

Lấy quả trứng nhỏ $\qty{49}{g}$ sau $\qty{4}{min}$. Bán kính của nó là $R = \qty{22.7}{mm}$, nên $a/R = 16{,}5/22{,}7 = 0{,}727$. Giá trị này nằm giữa 0,7417 và 0,7080 trong bảng, nên
$$ \frac{Dt}{R^2} = 0.06 + 0.01 \times \frac{0.7417 - 0.727}{0.7417 - 0.7080} = 0.0644 , \qquad D = \frac{0.0644 \times (\qty{0.0227}{m})^2}{\qty{240}{s}} = \qty{1.38e-7}{m^2/s} . $$
Các quả trứng khác cho, theo thứ tự của bảng:

| Khối lượng (g) | 49 | 52 | 50 | 59 | 61 | 60 | 71 | 69 | 70 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $R$ (mm) | 22,7 | 23,2 | 22,9 | 24,2 | 24,4 | 24,3 | 25,7 | 25,4 | 25,6 |
| $a/R$ | 0,727 | 0,625 | 0,568 | 0,744 | 0,717 | 0,638 | 0,720 | 0,709 | 0,645 |
| $Dt/R^2$ | 0,0644 | 0,0928 | 0,1066 | 0,0593 | 0,0673 | 0,0895 | 0,0664 | 0,0697 | 0,0876 |
| $D$ ($10^{-7}\ \mathrm{m^2/s}$) | 1,38 | 1,66 | 1,55 | 1,45 | 1,34 | 1,47 | 1,83 | 1,50 | 1,59 |

Trung bình của chín giá trị là $\qty{1.53e-7}{m^2/s}$, với độ lệch chuẩn $\qty{0.15e-7}{m^2/s}$. Sai số chuẩn của trung bình là $0{,}15/\sqrt 9 = 0{,}05$ theo cùng đơn vị, nên
$$ D = \qty{1.53(5)e-7}{m^2/s} . $$
@fig:cok-lab-fit so các số đọc với mô hình. Giá trị của mô hình, $\qty{1.5e-7}{m^2/s}$, nằm trong khoảng một sai số chuẩn quanh trung bình.

::: figure fig:cok-lab-fit {fig=b1-06-lab-fit width=1}
Các số đọc mô phỏng của bài thực hành với trứng, so với mô hình. (a) Tỉ số $a/R$ theo $Dt/R^2$, với $D = \qty{1.5e-7}{m^2/s}$. Đường cong là mô hình của @eq:cok-sphere-series, và các chấm là chín quả trứng mô phỏng. (b) Giá trị $D$ từ mỗi quả trứng. Đường liền là trung bình, dải tô là một sai số chuẩn ở mỗi bên, và đường đứt là giá trị của mô hình. Các số đọc là mô phỏng, không phải đo được.
:::

*Bản ghi mẫu, phần 2.* Các số đọc này cũng là mô phỏng, không phải đo được. Chúng giả sử các chỗ chảy cách nhau đúng $\lambda/2$, với sai số ngẫu nhiên $\qty{4}{mm}$ ở mỗi khoảng cách, và $f = \qty{2.45}{GHz}$.

| Thanh | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $\ell$, mô phỏng (cm) | 6,3 | 5,4 | 5,8 | 6,1 | 6,7 |
| $v = 2\ell f$ ($10^{8}\ \mathrm{m/s}$) | 3,09 | 2,65 | 2,84 | 2,99 | 3,28 |

Khoảng cách trung bình là $\qty{6.06}{cm}$, với độ lệch chuẩn $\qty{0.49}{cm}$ và sai số chuẩn $0{,}49/\sqrt 5 = \qty{0.22}{cm}$. Theo @eq:cok-chocolate, $v = 2 \times \qty{0.0606}{m} \times \qty{2.45e9}{Hz} = \qty{2.97e8}{m/s}$. Sai số chuẩn bằng 3,6 phần trăm của trung bình. Lò có thể chạy ở bất cứ đâu trong dải từ $\qty{2400}{MHz}$ đến $\qty{2500}{MHz}$ [@gezahegn2021], thêm 2,0 phần trăm. Gộp lại, chúng cho $\sqrt{3{,}6^2 + 2{,}0^2} = 4{,}1$ phần trăm, nên
$$ v = \qty{2.97(12)e8}{m/s} . $$
Tốc độ ánh sáng, $\const[4]{c}$, nằm trong khoảng này (@fig:cok-lab-speed).

::: figure fig:cok-lab-speed {fig=b1-06-lab-speed width=0.8}
Tốc độ $v = 2\ell f$ từ mỗi thanh trong năm thanh sô cô la mô phỏng. Đường liền là trung bình, dải tô là độ bất định 4,1 phần trăm của nó ở mỗi bên, và đường đứt là tốc độ ánh sáng. Các số đọc là mô phỏng, không phải đo được.
:::

*Mô hình và giới hạn.* Những quả trứng mô phỏng không thể kiểm tra mô hình, vì chúng sinh ra từ chính mô hình ấy. Chúng cho thấy tác động của sai số $\qty{1}{mm}$ ở một bề rộng: nó làm mỗi giá trị $D$ lệch khoảng 10 phần trăm. Trứng thật thêm các sai số riêng. Quả trứng dài hơn rộng, và vết cắt ngang chỗ rộng nhất cho thấy trục ngắn của nó. Nhiệt bên trong quả trứng vẫn chảy vào trong một lúc ngắn khi trứng đã ở trong nước đá, nên lõi co lại một chút sau khi luộc. Vega và Mercadé-Prieto cũng thấy rằng trứng trong bể nước từ $\qty{60}{°C}$ đến $\qty{70}{°C}$ nóng lên nhanh hơn dự đoán của sự dẫn nhiệt [@vega2011]. Với sô cô la, @sec:cok-microwave đã thấy rằng các chỗ nóng trong lò thật không nhất thiết cách nhau $\lambda/2$. Vì thế một bộ thanh sô cô la thật có thể cho giá trị dưới tốc độ ánh sáng.

*Câu hỏi.* Các quả trứng to có cho cùng giá trị $D$ như các quả nhỏ không? $D$ sau $\qty{4}{min}$ có lớn hơn sau $\qty{6}{min}$ không, và điều đó cho bạn biết gì? Đặt một thanh nằm ngang lò thay vì dọc lò: $\ell$ có như cũ không?
:::

Bài thực hành cho hai con số mà phần bài tập sẽ dùng. Những quả trứng mô phỏng cho $D = \qty{1.53(5)e-7}{m^2/s}$, và những thanh sô cô la mô phỏng cho $v = \qty{2.97(12)e8}{m/s}$. Lõi còn lỏng của quả trứng luộc ngắn ghi lại nhiệt đã đi tới đâu. Vài chỗ mềm trên một thanh sô cô la ghi lại độ dài của một sóng mà bạn không nhìn thấy.

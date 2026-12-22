---
title: Bài tập
source: content/E3-optics/02-reflection-refraction/exercises.md
source_hash: "c95903b4"
translator: agent
reviewed_by: ""
---

## Phản xạ

::: exercise exr:rfr-mirror-walk {level=1 kind=computation}
Một cô bé cao \qty{1.60}{m}, mắt ở độ cao \qty{1.50}{m}, đứng trước tấm gương cao \qty{0.50}{m}. Mép dưới của gương ở trên sàn \qty{1.00}{m} (@fig:rfr-exr-mirror). (a) Cô bé thấy được những độ cao nào của cơ thể mình trong gương? (b) Cô lùi lại từ \qty{1.0}{m} tới \qty{3.0}{m}. Cô có thấy mình nhiều hơn không? (c) Mép dưới phải treo thấp tới đâu để cô thấy được bàn chân?

::: figure fig:rfr-exr-mirror {fig=e3-02-exr-mirror width=0.6}
Cô bé trước tấm gương treo tường cao \qty{0.50}{m}, mép dưới ở trên sàn \qty{1.00}{m}. Tia từ đầu gối tới mắt cô qua mép dưới của gương.
:::
:::

::: exercise exr:rfr-light-lever {level=1 kind=context}
Một gương nhỏ được gắn vào sợi dây của cân nhạy. Một ngọn đèn chiếu vệt sáng từ gương lên thước chia độ cách \qty{1.00}{m} (@fig:rfr-exr-lever). Khi thêm một quả cân, vệt sáng dịch đi \qty{12}{mm}. (a) Gương đã quay góc bao nhiêu? (b) Thước đọc được tới \qty{0.5}{mm}. Góc quay nhỏ nhất đo được là bao nhiêu? (c) Vì sao đòn bẩy dùng vệt sáng phản xạ mà không dùng một kim chỉ dài \qty{1}{m} gắn vào sợi dây?

::: figure fig:rfr-exr-lever {fig=e3-02-exr-lever width=0.7}
Đòn bẩy quang học. Gương trên sợi dây xoắn phản xạ chùm sáng lên thước chia độ cách \qty{1.00}{m}. Khi gương quay góc $\alpha$, chùm phản xạ quay góc $2\alpha$ và vệt sáng dịch dọc thước.
:::
:::

::: exercise exr:rfr-corner-proof {level=3 kind=derivation}
(a) Dùng @eq:rfr-reflection-vector để chứng minh rằng gương có pháp tuyến $\hat{\mathbf{x}}$ biến hướng $(u_x, u_y, u_z)$ thành $(-u_x, u_y, u_z)$. (b) Xét hai gương có pháp tuyến $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$. Chứng minh rằng chúng gửi mọi tia trong mặt phẳng $xy$ gặp cả hai gương trở về song song với chính nó. (c) Chứng minh rằng gương phản xạ góc gửi mọi tia gặp cả ba gương trở về theo $-\hat{\mathbf{u}}$. Điều này đúng dù tia gặp các gương theo thứ tự nào. (d) Hai gương hợp với nhau góc $\beta$. Xét tia nằm trong mặt phẳng vuông góc với cả hai gương. Chứng minh rằng tia bị quay góc $2\beta$ sau khi phản xạ một lần trên mỗi gương.
:::

## Định luật Snell

::: exercise exr:rfr-ptolemy-data {level=2 kind=data}
Dùng bảng của Ptolemy ở @sec:rfr-snell. (a) Với mỗi hàng, tìm chiết suất $n = \sin\theta_1/\sin\theta_2$. (b) Tìm trung bình và độ lệch chuẩn của tám giá trị, và trung bình của bốn hàng từ $30^\circ$ tới $60^\circ$. Trung bình nào gần 1,333 hơn? (c) Tìm các bước tăng giữa các góc khúc xạ trong bảng của ông, và các bước tăng giữa các góc theo định luật Snell. Dãy nào có các bước giảm đi cùng một lượng mỗi lần? (d) Điều này gợi ý gì về cách bảng được lập ra?
:::

::: exercise exr:rfr-layers {level=1 kind=computation}
Tia sáng gặp thành kính của bể cá dưới góc $40^\circ$ so với pháp tuyến (@fig:rfr-exr-layers). Kính có $n = 1{,}52$, còn nước có $n = 1{,}333$. (a) Tìm góc của tia trong kính và trong nước. (b) Tìm góc trong nước nếu không có thành kính. (c) Giải thích vì sao kính không làm thay đổi hướng trong nước.

::: figure fig:rfr-exr-layers {fig=e3-02-exr-layers width=0.7}
Tia sáng từ không khí qua thành kính của bể cá vào nước. Thành kính được vẽ dày hơn thực tế.
:::
:::

::: exercise exr:rfr-diver {level=2 kind=context}
Một thợ lặn dưới mặt nước lặng của hồ nhìn lên Mặt Trời đang lặn. Các tia nắng tới mặt nước gần như sát mặt nước. (a) Cô thấy Mặt Trời ở góc bao nhiêu so với phương thẳng đứng? (b) Cô thấy toàn bộ bầu trời phía trên hồ trong phần nào của tầm nhìn? (c) Cô thấy gì khi nhìn lên dưới góc $60^\circ$ so với phương thẳng đứng? @sec:rfr-tir trở lại với cảnh này.
:::

## Đường đi nhanh nhất

::: exercise exr:rfr-snell-from-time {level=2 kind=derivation}
Tia sáng đi từ điểm $(0, a)$ trong môi trường chiết suất $n_1$ tới điểm $(D, -b)$ trong môi trường chiết suất $n_2$. Nó cắt mặt phân cách $y = 0$ tại $(x, 0)$. (a) Viết quang lộ $L_\mathrm{opt}(x)$ của nó. (b) Chứng minh rằng $\mathrm{d}L_\mathrm{opt}/\mathrm{d}x = 0$ cho định luật Snell. (c) Chứng minh rằng $\mathrm{d}^2L_\mathrm{opt}/\mathrm{d}x^2 > 0$ với mọi $x$, nên đường dừng là đường nhanh nhất. (d) Làm tương tự cho phản xạ trên gương $y = 0$, với cả hai điểm ở phía trên gương.
:::

::: exercise exr:rfr-mirage-road {level=2 kind=estimation}
Một người lái xe có mắt ở trên mặt đường phẳng \qty{1.2}{m} thấy "nước" trên mặt đường, bắt đầu từ \qty{400}{m} phía trước. Không khí ở ngang tầm mắt cô ở \qty{20}{°C}, khi đó chiết suất của không khí là $1 + 2{,}73 \times 10^{-4}$. (a) Tìm góc dưới phương ngang tại đó ảo ảnh bắt đầu. (b) Tìm hiệu chiết suất giữa không khí ở tầm mắt cô và ở mặt đường. (c) Ước lượng nhiệt độ của không khí ở mặt đường. Kết quả có hợp lí với mặt đường dưới nắng không? (d) Vì sao ảo ảnh lùi ra xa khi xe tiến lại gần?
:::

## Bản mặt song song, độ sâu và lăng kính

::: exercise exr:rfr-block {level=1 kind=computation}
Khối thủy tinh dày \qty{5.0}{cm}, với $n = 1{,}52$, đặt trên một trang sách (@fig:rfr-exr-block). (a) Nhìn thẳng từ trên xuống, chữ in có vẻ ở dưới mặt trên của khối bao sâu? (b) Khối thủy tinh có vẻ nâng chữ in lên bao nhiêu? (c) Thay vào đó, bạn nhìn chữ in qua khối dưới góc $45^\circ$. Tìm độ dịch ngang của tia qua khối.

::: figure fig:rfr-exr-block {fig=e3-02-exr-block width=0.6}
Khối thủy tinh trên trang sách. Nhìn từ trên xuống, chữ in như nằm ở độ sâu biểu kiến $d'$, cao hơn trang sách.
:::
:::

::: exercise exr:rfr-thin-prism {level=2 kind=derivation}
(a) Xét lăng kính mỏng, với góc chiết quang $A$ nhỏ, và tia sáng gần pháp tuyến của cả hai mặt. Chứng minh rằng góc lệch là $\delta \approx (n - 1)A$, không phụ thuộc góc tới. (b) Tìm $\delta$ cho lăng kính $5^\circ$ với $n = 1{,}52$, và so sánh với góc lệch cực tiểu chính xác, $2{,}60^\circ$. (c) Các nhà quang học cho độ tụ của lăng kính mỏng theo điôp lăng kính. Đó là độ dịch tính bằng xentimét của vệt sáng cách \qty{1}{m}. Tìm độ tụ của lăng kính này. Vì sao lăng kính mỏng trong kính đeo mắt giúp được người có hai mắt không nhìn cùng một hướng?
:::

::: exercise exr:rfr-prism-index {level=2 kind=data}
Một sinh viên dùng máy quang phổ đo góc lệch cực tiểu của lăng kính làm bằng loại thủy tinh chưa biết. Nguồn sáng là ánh sáng vàng của đèn natri. Góc chiết quang là $60{,}0^\circ \pm 0{,}1^\circ$ và góc lệch cực tiểu là $46{,}0^\circ \pm 0{,}1^\circ$. (a) Tìm chiết suất. (b) Tìm độ thay đổi của $n$ khi $\delta_\mathrm{m}$ thay đổi $0{,}1^\circ$, và khi $A$ thay đổi $0{,}1^\circ$. (c) Kết hợp hai độ thay đổi đó để được độ bất định của $n$. (d) Lăng kính có thể làm bằng loại thủy tinh nào? Thủy tinh crown có $n \approx 1{,}52$, còn thủy tinh flint nặng có $n \approx 1{,}6$ tới $1{,}7$.
:::

## Phản xạ toàn phần

::: exercise exr:rfr-critical-angles {level=1 kind=computation}
Tìm góc giới hạn với ánh sáng đi (a) từ nước đá, có $n = 1{,}31$, ra không khí; (b) từ thủy tinh, có $n = 1{,}52$, vào nước. (c) Tìm góc này với ánh sáng đi từ kim cương, có $n = 2{,}42$, vào nước. (d) Dùng (c) để giải thích vì sao kim cương ở dưới nước kém lấp lánh hơn ở trong không khí.
:::

::: exercise exr:rfr-pool-lamp {level=2 kind=context}
Ngọn đèn nhỏ nằm ở đáy hồ bơi nước lặng sâu \qty{2.0}{m}. (a) Ánh sáng chỉ ló ra khỏi mặt nước bên trong một vòng tròn phía trên đèn. Tìm bán kính của nó. (b) Tấm thảm tròn nổi trên mặt nước, tâm ở ngay trên đèn. Đường kính nhỏ nhất của thảm là bao nhiêu để nó che đèn khỏi mọi con mắt trong không khí? (c) Hồ được đổ nước tới độ sâu \qty{3.0}{m}. Tìm bán kính mới của vòng tròn. (d) So sánh vòng tròn này với cửa sổ ở @fig:rfr-window. Giải thích vì sao ở cùng độ sâu, hai vòng tròn có cùng kích thước.
:::

::: exercise exr:rfr-prism-water {level=2 kind=context}
Lăng kính thủy tinh có các góc $45^\circ$, $90^\circ$ và $45^\circ$, với $n = 1{,}52$, quay chùm sáng $90^\circ$ như ở @fig:rfr-tir-prism. (a) Chứng minh rằng trong không khí, chùm sáng bị phản xạ toàn phần ở mặt dài. (b) Giờ một giọt nước, có $n = 1{,}333$, phủ lên mặt dài ở chỗ chùm sáng gặp nó (@fig:rfr-exr-prism-water). Tìm góc giới hạn ở mặt đó, và góc mà ánh sáng đi tiếp vào nước. (c) Tìm chiết suất nhỏ nhất của chất lỏng phủ trên mặt đó để ánh sáng thoát ra tại điểm này. (d) Ngón tay ấn lên mặt đó để lại các vạch sáng và tối trong chùm phản xạ. Dùng (c) để giải thích vì sao.

::: figure fig:rfr-exr-prism-water {fig=e3-02-exr-prism-water width=0.6}
Lăng kính phản xạ có giọt nước trên mặt dài. Ở chỗ giọt nước phủ lên mặt, chùm sáng không còn bị phản xạ toàn phần, và một phần của nó đi tiếp vào nước.
:::
:::

::: exercise exr:rfr-bent-jet {level=3 kind=derivation}
Thanh nước hoặc thủy tinh bán kính $a$, chiết suất $n$, bị uốn thành cung tròn. Trục của nó có bán kính $R$ quanh tâm uốn $O$ (@fig:rfr-exr-bend). Tia sáng chạy song song với trục ở chỗ bắt đầu uốn, cách $O$ một khoảng $r_0$, với $R - a \le r_0 \le R + a$. (a) Chứng minh rằng tia gặp mặt ngoài dưới góc $\theta$ so với pháp tuyến, với $\sin\theta = r_0/(R + a)$. (b) Tia nào gặp mặt ngoài dưới góc nhỏ nhất? (c) Chứng minh rằng mọi tia này đều bị phản xạ toàn phần nếu $R/a \ge (n + 1)/(n - 1)$. (d) Tìm $R$ nhỏ nhất cho tia nước đường kính \qty{4.0}{mm}, và cho thanh thủy tinh cùng cỡ có $n = 1{,}52$.

::: figure fig:rfr-exr-bend {fig=e3-02-exr-bend width=0.6}
Thanh bán kính $a$ uốn quanh tâm $O$, trục của nó có bán kính $R$. Tia chạy song song với trục, cách $O$ một khoảng $r_0$, gặp mặt ngoài dưới góc $\theta$ so với pháp tuyến. Pháp tuyến hướng về $O$.
:::
:::

## Sợi quang

::: exercise exr:rfr-plastic-fibre {level=2 kind=computation}
Sợi quang bằng nhựa dùng cho tuyến ngắn có lõi với $n_1 = 1{,}49$ và lớp vỏ với $n_2 = 1{,}40$. (a) Tìm khẩu độ số và góc nhận của nó trong không khí. (b) Tìm góc nhận khi đầu sợi nằm trong nước. (c) Tìm độ giãn của xung ngắn sau \qty{50}{m} sợi này. Mỗi giây nó mang được khoảng bao nhiêu xung? (d) So sánh độ giãn này với độ giãn của sợi thủy tinh ở @ex:rfr-fibre-1km trên cùng chiều dài. Vì sao khẩu độ số lớn phải trả giá bằng tốc độ?
:::

::: exercise exr:rfr-fibre-loss {level=1 kind=computation}
Tuyến dài \qty{80}{km} dùng sợi quang suy hao 0,20 dB mỗi kilômét, và hai đầu nối, mỗi cái suy hao 0,5 dB. (a) Tìm tổng suy hao theo đêxiben. (b) Bao nhiêu phần công suất tới nơi? (c) Laser phát \qty{2.0}{mW}, còn máy thu cần ít nhất \qty{1.0}{\micro W}. Tuyến có hoạt động không? (d) Tìm chiều dài sợi lớn nhất mà tuyến còn hoạt động.
:::

## Bài thực hành

::: exercise exr:rfr-lab-data {level=2 kind=data}
Dùng các số đọc mô phỏng trong bảng ở @sec:rfr-tank-lab. (a) Tìm trung bình của tám tỉ số $\sin\theta_1/\sin\theta_2$, độ lệch chuẩn của chúng, và sai số chuẩn của trung bình. (b) Giả sử $\theta_2$ được đọc lớn hơn thực tế $0{,}5^\circ$. Tìm độ thay đổi của tỉ số ở hàng $10^\circ$ và ở hàng $80^\circ$. (c) Giải thích vì sao tìm $n$ từ hệ số góc của đường thẳng qua gốc tọa độ tốt hơn dùng trung bình cộng. (d) Dùng hệ số góc khớp được để dự đoán góc giới hạn, và so sánh với số đọc $48{,}5^\circ \pm 0{,}5^\circ$.
:::

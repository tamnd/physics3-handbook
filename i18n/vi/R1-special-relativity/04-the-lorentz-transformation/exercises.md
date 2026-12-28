---
title: Bài tập
source: content/R1-special-relativity/04-the-lorentz-transformation/exercises.md
source_hash: "7495c2da"
translator: agent
reviewed_by: ""
---

## Phép biến đổi

::: exercise exr:lrt-coordinates {level=1 kind=computation}
Hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}8c$ dọc theo trục $x$ của $S$, và hai gốc tọa độ gặp nhau ở thời điểm không. Một sự kiện có $x = \qty{600}{m}$ và $t = \qty{3.00}{\micro s}$ trong $S$. (a) Tìm $x'$ và $t'$. (b) Kiểm tra rằng $c^2t^2 - x^2$ có cùng giá trị trong cả hai hệ quy chiếu.
:::

::: exercise exr:lrt-inverse {level=1 kind=derivation}
Giải hai dòng của @eq:lrt-boost để tìm $x$ và $t$. Chứng tỏ rằng kết quả chính là @eq:lrt-inverse.
:::

::: exercise exr:lrt-slow {level=2 kind=estimation}
Một máy bay chở khách bay với tốc độ \qty{250}{m/s}. Gọi $S'$ là hệ quy chiếu của nó, với hai gốc tọa độ trùng nhau ở thời điểm không. Một sự kiện xảy ra lúc $t = 0$, ở phía trước \qty{5000}{km} dọc theo đường bay. (a) Tìm số hạng $vx/c^2$ trong thời điểm $t'$ của nó. (b) Hệ số $\gamma$ làm $x'$ thay đổi chừng $x(\gamma - 1)$. Hãy tìm lượng ấy. (c) Một đồng hồ chính xác tới một nanô giây có thể phát hiện được lượng nào trong hai lượng trên?
:::

::: exercise exr:lrt-sideways-light {level=2 kind=derivation}
(a) Từ @eq:lrt-boost, chứng tỏ rằng ánh sáng phát về phía sau, theo $x = -ct$, có $x' = -ct'$. (b) Một chớp sáng ở gốc tọa độ vào thời điểm không phát ánh sáng dọc theo trục $y$ của $S$, nên $x = 0$ và $y = ct$. Tìm $x'$, $y'$ và $t'$ của đầu sóng. (c) Chứng tỏ rằng tốc độ của nó trong $S'$ bằng $c$, dù ở đó nó đi xiên.
:::

## Sự giãn thời gian, sự co độ dài và độ trễ

::: exercise exr:lrt-two-lamps {level=2 kind=computation}
Hai ngọn đèn trên mặt đất cách nhau \qty{900}{m}, cùng chớp sáng một lúc theo các đồng hồ của mặt đất. Một tên lửa chuyển động với tốc độ $0{,}6c$ dọc theo đường thẳng từ đèn sau tới đèn trước (@fig:lrt-exr-lamps). (a) Trong hệ quy chiếu của tên lửa, đèn nào chớp trước, và sớm hơn bao lâu? (b) Trong hệ quy chiếu của tên lửa, hai chớp sáng cách nhau bao xa? (c) Trong hệ quy chiếu của tên lửa, hai ngọn đèn chỉ cách nhau $900/1{,}25 = \qty{720}{m}$. Hãy giải thích chỗ khác biệt so với (b).
:::

::: figure fig:lrt-exr-lamps {fig=r1-04-exr-lamps width=0.8}
Hai ngọn đèn của @exr:lrt-two-lamps. Chúng đứng cách nhau \qty{900}{m} trên mặt đất và cùng chớp sáng một lúc theo các đồng hồ của mặt đất. Một tên lửa đi từ đèn sau về phía đèn trước với tốc độ $0{,}6c$.
:::

::: exercise exr:lrt-rod-marks {level=3 kind=derivation}
Một thanh dài \qty{2.00}{m} đứng yên trong $S'$ nằm từ $x' = 0$ tới $x' = \qty{2.00}{m}$, và $S'$ chuyển động với tốc độ $0{,}8c$ dọc theo $S$. Lúc $t = 0$ trong $S$, cả hai đầu thanh vạch dấu lên một cây thước đứng yên trong $S$. (a) Hai vạch dấu nằm ở đâu trên thước? (b) Vạch dấu ở đầu trước được vạch vào thời điểm $t'$ nào? (c) Trong hệ quy chiếu của thanh, cây thước chuyển động lùi với tốc độ $0{,}8c$. Lúc $t' = 0$, khi vạch dấu ở đầu sau được vạch, vạch dấu ở đầu trước nằm ở đâu? (d) Chứng tỏ rằng trong hệ quy chiếu của thanh hai vạch dấu cách nhau \qty{0.72}{m}, và giải thích con số ấy.
:::

::: exercise exr:lrt-rocket-flash {level=2 kind=computation}
Một tên lửa đi qua Trái Đất với tốc độ $0{,}6c$ rồi bay ra xa. Một ngọn đèn ở gốc tọa độ của nó chớp sáng một lần sau mỗi \qty{1.00}{\micro s} theo các đồng hồ của tên lửa, bắt đầu từ $t' = 0$ khi nó đi qua Trái Đất. (a) Dùng @eq:lrt-inverse để tìm $x$ và $t$ của chớp sáng lúc $t' = \qty{1.00}{\micro s}$. (b) Khi nào ánh sáng của chớp ấy tới Trái Đất? (c) Các chớp sáng tới Trái Đất cách nhau bao lâu? So sánh với các hệ số của @eq:lrt-light-rays.
:::

## Ma trận

::: exercise exr:lrt-matrix-numbers {level=1 kind=computation}
Một sự kiện có $ct = \qty{5}{m}$ và $x = \qty{3}{m}$ trong $S$. (a) Dùng $\Lambda(0{,}8)$ để tìm $ct'$ và $x'$ dưới dạng phân số. (b) Kiểm tra rằng $c^2t^2 - x^2$ như nhau trong cả hai hệ quy chiếu.
:::

::: exercise exr:lrt-boost-pair {level=2 kind=computation}
Hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}5c$ dọc theo $S$, và $S''$ chuyển động với tốc độ $0{,}8c$ dọc theo $S'$. (a) Từ @eq:lrt-two-boosts, tìm tốc độ của $S''$ dọc theo $S$. (b) Tìm $\gamma$ ứng với nó từ $\gamma_1\gamma_2(1 + \beta_1\beta_2)$, rồi đối chiếu với @eq:pst-gamma. (c) Chứng tỏ rằng tích của hai ma trận không phụ thuộc vào thứ tự nhân.
:::

::: exercise exr:lrt-galilean-matrix {level=2 kind=derivation}
Viết phép biến đổi Galilei $x' = x - vt$, $t' = t$ dưới dạng một ma trận tác dụng lên cột $(ct, x)$. (a) Tìm định thức và ma trận nghịch đảo của nó. (b) Tìm tích của hai ma trận như thế với $\beta_1$ và $\beta_2$, và tốc độ của hệ quy chiếu gộp. (c) Cho ma trận tác dụng lên tia sáng $(1, 1)$. Kết quả có nằm trên một tia sáng không? Theo quy tắc này, ánh sáng có tốc độ bao nhiêu trong $S'$?
:::

## Cộng vận tốc

::: exercise exr:lrt-add-numbers {level=1 kind=computation}
Một tên lửa chuyển động với tốc độ $0{,}9c$ dọc theo trục $x$ của Trái Đất. Nó phóng một tàu thăm dò với tốc độ $0{,}5c$, đo trong hệ quy chiếu của chính nó. Hãy tìm vận tốc của tàu thăm dò đối với Trái Đất nếu tên lửa phóng nó (a) về phía trước, (b) về phía sau. (c) Trong mỗi trường hợp, quy tắc Galilei cho kết quả gì?
:::

::: exercise exr:lrt-closing {level=1 kind=computation}
Hai tên lửa bay về phía Trái Đất từ hai phía đối diện, mỗi chiếc với tốc độ $0{,}9c$ trong hệ quy chiếu của Trái Đất. (a) Trong hệ quy chiếu của tên lửa này, tên lửa kia chuyển động nhanh đến đâu? (b) Trong hệ quy chiếu của Trái Đất, khoảng cách giữa chúng giảm đi với tốc độ bao nhiêu? (c) Giải thích vì sao đáp số của (b) có thể vượt $c$.
:::

::: exercise exr:lrt-across-numbers {level=2 kind=computation}
Một tên lửa chuyển động với tốc độ $0{,}8c$ dọc theo trục $x$ của Trái Đất. Trong hệ quy chiếu của chính nó, nó phóng một tàu thăm dò với tốc độ $0{,}6c$ theo phương vuông góc với chuyển động của nó. (a) Hãy tìm hai thành phần vận tốc của tàu thăm dò đối với Trái Đất. (b) Tìm tốc độ của nó, và góc giữa đường đi của nó với trục $x$. (c) Tìm tốc độ mà quy tắc Galilei cho.
:::

::: exercise exr:lrt-light-any-angle {level=3 kind=derivation}
Một xung ánh sáng chuyển động trong $S'$ theo góc $\theta'$ so với trục $x'$, nên $u'_x = c\cos\theta'$ và $u'_y = c\sin\theta'$. (a) Dùng @eq:lrt-add-across để chứng tỏ rằng tốc độ của nó trong $S$ bằng $c$. (b) Chứng tỏ rằng góc $\theta$ của nó so với trục $x$ trong $S$ thỏa mãn $\cos\theta = (\cos\theta' + \beta)/(1 + \beta\cos\theta')$. (c) Khi $\beta = 0{,}6$, ánh sáng rời đi theo phương vuông góc trong $S'$. Trong $S$ nó chuyển động theo góc nào?
:::

## Độ nhanh và tên lửa

::: exercise exr:lrt-rapidity-numbers {level=1 kind=computation}
(a) Chứng tỏ rằng độ nhanh của $0{,}6c$ và $0{,}8c$ là $\ln 2$ và $\ln 3$. (b) Cộng chúng lại, và từ tổng tìm tốc độ của phép chuyển hệ gộp. (c) Kiểm tra kết quả bằng @eq:lrt-two-boosts.
:::

::: exercise exr:lrt-ten-boosts {level=2 kind=computation}
Một hệ quy chiếu chuyển động với tốc độ $0{,}1c$ dọc theo $S$, một hệ thứ hai với tốc độ $0{,}1c$ dọc theo hệ thứ nhất, và cứ thế, tất cả mười hệ. (a) Hệ thứ mười chuyển động nhanh đến đâu dọc theo $S$? (b) Cần bao nhiêu phép chuyển hệ như thế để vượt $0{,}99c$? (c) Quy tắc Galilei cho kết quả gì ở câu (a)?
:::

::: exercise exr:lrt-doppler-rapidity {level=2 kind=derivation}
(a) Chứng tỏ rằng $\gamma(1 + \beta) = e^\phi$ và $\gamma(1 - \beta) = e^{-\phi}$, với $\phi$ là độ nhanh của @eq:lrt-rapidity. (b) Cho hai phép chuyển hệ nối tiếp tác dụng lên cột $(1, -1)$ của @eq:lrt-light-rays. Chứng tỏ rằng các hệ số nhân với nhau, và từ đó suy ra @eq:lrt-rapidity-sum.
:::

::: exercise exr:lrt-rocket-trip {level=3 kind=computation}
Một tên lửa bay tới sao Proxima Centauri, cách Trái Đất 4,24 năm ánh sáng. Nó giữ gia tốc riêng $g = \qty{9.81}{m/s^2}$ trong nửa đầu quãng đường, rồi quay đầu để giảm tốc với gia tốc $g$ trong nửa sau. Dùng $c/g = 0{,}9684$ năm và $c^2/g = 0{,}9684$ năm ánh sáng. (a) Hãy tìm tốc độ lớn nhất của nó. (b) Theo đồng hồ của phi hành đoàn, chuyến đi kéo dài bao lâu? (c) Đối với Trái Đất, chuyến đi kéo dài bao lâu?
:::

## Ánh sáng trong nước chảy

::: exercise exr:lrt-drag-second-order {level=3 kind=derivation}
(a) Giữ các số hạng bậc hai theo $w/c$ trong @der:lrt-drag. Chứng tỏ rằng tới bậc ấy $u = c/n + fw - fw^2/(nc)$, với $f = 1 - 1/n^2$. (b) Tính số hạng bậc hai cho nước của Fizeau chảy \qty{7.059}{m/s}, và so sánh nó với $fw$.
:::

::: exercise exr:lrt-fizeau-air {level=2 kind=computation}
Trước thí nghiệm với nước, Fizeau cho ánh sáng đi qua không khí chuyển động \qty{25}{m/s} và không thấy vân dịch chuyển [@fizeau1851]. Lấy $n = 1{,}00029$ cho không khí. (a) Hãy tìm hệ số kéo theo $f$. (b) Với sự kéo theo hoàn toàn, Fizeau tính được độ dịch kép 0,82 vân trong phép thử ấy. Hệ số của Fresnel cho độ dịch kép bao nhiêu? (c) Nếu đọc được một phần mười vân, ông có thấy được độ dịch ấy không?
:::

::: exercise exr:lrt-fizeau-wavelength {level=2 kind=computation}
Bài báo của Fizeau cho độ dịch kép 0,92 vân ứng với sự kéo theo hoàn toàn, nhưng không cho bước sóng. (a) Dùng @eq:lrt-fizeau-shift với $f = 1$, $L = \qty{1.487}{m}$, $n = 1{,}333$ và $w = \qty{7.059}{m/s}$ để tìm bước sóng cho 0,92 vân. (b) Đó là màu gì?
:::

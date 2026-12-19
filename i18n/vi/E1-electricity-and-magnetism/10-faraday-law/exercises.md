---
title: Bài tập
source: content/E1-electricity-and-magnetism/10-faraday-law/exercises.md
source_hash: "8f188a8a"
translator: agent:m1ch07
reviewed_by: ""
---

Lấy các hằng số ở cuối sách. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Với mỗi suất điện động, hãy nói bạn chọn chiều nào là chiều dương, hoặc mô tả chiều của dòng điện bằng lời.

## Từ thông và định luật Faraday

::: exercise exr:far-flux-tilt {level=1 kind=computation}
Một vòng phẳng kích thước $\qty{10}{cm}$ nhân $\qty{20}{cm}$ nằm trong một từ trường đều $\qty{0.50}{T}$. Lúc đầu pháp tuyến của nó hợp góc $30^\circ$ với từ trường. (a) Tìm từ thông qua vòng. (b) Trong $\qty{0.050}{s}$, vòng quay cho tới khi pháp tuyến của nó vuông góc với từ trường. Tìm suất điện động trung bình trong lúc quay.
:::

::: exercise exr:far-flux-graph {level=1 kind=computation}
@fig:far-exr-flux-graph cho thấy từ thông qua một vòng của một cuộn dây 50 vòng theo thời gian. (a) Tìm suất điện động trong cuộn dây từ $t = 0$ tới $\qty{2}{s}$, từ $\qty{2}{s}$ tới $\qty{5}{s}$, và từ $\qty{5}{s}$ tới $\qty{8}{s}$. (b) Vẽ phác suất điện động theo thời gian. (c) Khi nào từ thông bằng không, và suất điện động có bằng không vào lúc đó không?
:::

::: figure fig:far-exr-flux-graph {fig=e1-10-exr-flux-graph width=0.8}
Từ thông qua một vòng của một cuộn dây 50 vòng theo thời gian (@exr:far-flux-graph).
:::

::: exercise exr:far-earth-coil {level=1 kind=computation}
Một cuộn dây phẳng 100 vòng bán kính $\qty{10}{cm}$ đặt đối diện với từ trường Trái Đất, $\qty{50}{\mu T}$, sao cho từ trường cắt vuông góc qua nó. Bạn lật cuộn dây lại, nửa vòng, trong $\qty{0.10}{s}$. (a) Từ thông móc vòng thay đổi bao nhiêu? (b) Tìm suất điện động trung bình. Wilhelm Weber đã đo từ trường Trái Đất bằng một cuộn dây như vậy vào những năm 1840.
:::

::: exercise exr:far-mri-ring {level=2 kind=estimation}
Trong một máy chụp cộng hưởng từ (MRI), các cuộn dây bật và tắt các từ trường phụ rất nhanh. Giả sử từ trường qua một chiếc nhẫn vàng trên ngón tay, bán kính $\qty{1.0}{cm}$, biến thiên với tốc độ $\qty{20}{T/s}$, vuông góc với nhẫn. Nhẫn có điện trở $\qty{0.50}{m\ohm}$. Ước lượng suất điện động quanh nhẫn, dòng điện và công suất làm nóng nhẫn. Bỏ qua từ trường của chính dòng điện trong nhẫn. Sự nóng lên này có nguy hiểm không?
:::

## Định luật Lenz

::: exercise exr:far-wire-loop {level=1 kind=context}
Một dây thẳng dài nằm trên mặt bàn, và một vòng dây hình vuông nằm trên mặt bàn ở bên phải nó, khi bạn nhìn xuống. Dòng điện trong dây thẳng chạy ra xa bạn và tăng lên. (a) Từ trường của dây hướng lên hay hướng xuống qua vòng? (b) Nhìn từ trên xuống, dòng điện cảm ứng chạy quanh vòng theo chiều nào? (c) Vòng bị kéo về phía dây hay bị đẩy ra xa dây?
:::

::: exercise exr:far-falling-loop {level=3 kind=derivation}
Một vòng dây hình chữ nhật có chiều rộng $\ell$, khối lượng $m$ và điện trở $R$ treo trong một mặt phẳng thẳng đứng, @fig:far-exr-falling-loop. Cạnh trên của nó nằm trong một từ trường đều nằm ngang $\mathbf{B}$, còn cạnh dưới nằm bên dưới vùng từ trường. Vòng được thả ra. (a) Trong khi cạnh trên vẫn còn trong từ trường, tìm suất điện động, dòng điện và lực từ tác dụng lên vòng khi nó rơi với tốc độ $v$. (b) Chứng minh rằng vòng đạt tốc độ giới hạn $v_\text{t} = mgR/(B^2\ell^2)$ nếu vòng đủ cao để cạnh trên của nó vẫn ở trong từ trường. (c) Tìm $v_\text{t}$ với $m = \qty{20}{g}$, $R = \qty{0.10}{\ohm}$, $B = \qty{1.0}{T}$ và $\ell = \qty{10}{cm}$. (d) Chứng minh rằng, khi bắt đầu từ trạng thái nghỉ, $v = v_\text{t}(1 - e^{-t/\tau})$ với $\tau = v_\text{t}/g$.
:::

::: figure fig:far-exr-falling-loop {fig=e1-10-exr-falling-loop width=0.5}
Một vòng hình chữ nhật có chiều rộng $\ell$, khối lượng $m$ và điện trở $R$ rơi ra khỏi một vùng từ trường đều hướng vào trong trang giấy; cạnh trên của nó vẫn còn trong từ trường (@exr:far-falling-loop).
:::

## Suất điện động chuyển động

::: exercise exr:far-square-loop {level=2 kind=computation}
Một vòng hình vuông cạnh $a$ và điện trở $R$ chuyển động với tốc độ không đổi $v$ qua một vùng rộng $2a$ có từ trường đều $\mathbf{B}$ hướng vào trong trang giấy, @fig:far-exr-square-loop. Gọi $x$ là vị trí của cạnh phải của vòng, với $x = 0$ tại mép trái của vùng. (a) Vẽ phác từ thông qua vòng theo $x$, từ $x = -a$ tới $x = 4a$. (b) Vẽ phác suất điện động theo $x$, và cho biết chiều của dòng điện trong mỗi phần. (c) Trong những phần nào phải có một lực đẩy vòng để giữ tốc độ của nó không đổi, và lực đó lớn bao nhiêu?
:::

::: figure fig:far-exr-square-loop {fig=e1-10-exr-square-loop width=0.8}
Một vòng hình vuông cạnh $a$ chuyển động với tốc độ không đổi $v$ qua một vùng rộng $2a$ có từ trường đều hướng vào trong trang giấy (@exr:far-square-loop).
:::

::: exercise exr:far-rotating-rod {level=2 kind=derivation}
Một thanh kim loại chiều dài $L$ quay với tốc độ góc $\omega$ quanh một đầu O, trong một từ trường đều $\mathbf{B}$ vuông góc với mặt phẳng quay, @fig:far-exr-rotating-rod. Đầu kia của nó trượt trên một thanh ray hình tròn. (a) Dùng lực $q\mathbf{v}\times\mathbf{B}$ tác dụng lên các điện tích trong thanh để chứng minh rằng suất điện động giữa O và thanh ray là $\tfrac12 B\omega L^2$. (b) Tìm lại kết quả đó từ diện tích mà thanh quét được mỗi giây và định luật Faraday. (c) Tìm suất điện động với $L = \qty{0.50}{m}$, $\omega = \qty{10}{rad/s}$ và $B = \qty{0.40}{T}$. Đĩa của Faraday năm 1831 là nhiều thanh như vậy đặt cạnh nhau.
:::

::: figure fig:far-exr-rotating-rod {fig=e1-10-exr-rotating-rod width=0.5}
Một thanh kim loại chiều dài $L$ quay với tốc độ góc $\omega$ quanh một đầu O, trong một từ trường đều hướng vào trong trang giấy. Đầu kia của nó trượt trên một thanh ray hình tròn (@exr:far-rotating-rod).
:::

::: exercise exr:far-rail-power {level=1 kind=computation}
Một thanh trượt trên hai thanh ray cách nhau $\qty{0.50}{m}$ trong một từ trường $\qty{0.80}{T}$, như trong @fig:far-rod-rails. Điện trở có giá trị $\qty{2.0}{\ohm}$. Bạn phải đẩy thanh với tốc độ bao nhiêu để điện trở nhận được $\qty{1.0}{W}$? Lực đẩy của bạn lớn bao nhiêu?
:::

::: exercise exr:far-rail-battery {level=3 kind=derivation}
Trong @fig:far-rod-rails, điện trở được thay bằng một nguồn điện có suất điện động $\mathcal{E}_0$ mắc nối tiếp với một điện trở $R$, sao cho một dòng điện chạy lên qua thanh. Thanh có khối lượng $m$ bắt đầu từ trạng thái nghỉ. (a) Giải thích vì sao thanh bắt đầu chuyển động, và theo chiều nào. (b) Khi thanh chuyển động, suất điện động chuyển động của thanh chống lại nguồn điện. Chứng minh rằng $m\,\mathrm{d}v/\mathrm{d}t = (B\ell/R)(\mathcal{E}_0 - B\ell v)$. (c) Tìm tốc độ cuối cùng và hằng số thời gian. (d) Đây là một động cơ điện đơn giản. Năng lượng của nguồn điện đi đâu?
:::

## Máy phát điện

::: exercise exr:far-bike-dynamo {level=2 kind=context}
Trong một đinamô xe đạp, một nam châm quay bên trong một cuộn dây cố định 500 vòng. Từ thông qua mỗi vòng là $BA\cos\omega t$, với $B = \qty{0.10}{T}$ và $A = \qty{2.0}{cm^2}$. (a) Với tốc độ góc bao nhiêu thì suất điện động đỉnh là $\qty{6.0}{V}$? (b) Nam châm được quay bởi một con lăn nhỏ bán kính $\qty{1.0}{cm}$ ép lên lốp xe. Khi đó xe đạp chạy nhanh bao nhiêu, tính theo km/h? (c) Vì sao đèn mờ khi bạn đạp chậm?
:::

::: exercise exr:far-generator-power {level=2 kind=computation}
Máy phát điện của @ex:far-generator cấp điện cho một điện trở $\qty{20}{\ohm}$. Bỏ qua điện trở của cuộn dây. (a) Tìm dòng điện đỉnh. (b) Tìm công suất trung bình. Dùng $\sin^2\omega t = (1 - \cos 2\omega t)/2$; giá trị trung bình của $\cos 2\omega t$ trong một chu kì bằng không. (c) Tìm mômen lực trung bình mà động cơ phải cấp cho trục.
:::

## Điện trường cảm ứng

::: exercise exr:far-ac-solenoid {level=2 kind=computation}
Một ống dây dài bán kính $\qty{2.0}{cm}$ có 2000 vòng trên mét. Dòng điện của nó là $I_0\sin\omega t$, với $I_0 = \qty{2.0}{A}$ ở tần số $\qty{50}{Hz}$. (a) Tìm đỉnh của $\mathrm{d}B/\mathrm{d}t$ bên trong. (b) Tìm đỉnh của điện trường cảm ứng tại lớp dây quấn. (c) Một cuộn dây 10 vòng bán kính $\qty{4.0}{cm}$ bao quanh ống dây, ở bên ngoài nó. Tìm suất điện động đỉnh trong cuộn dây, và điện trường cảm ứng đỉnh tại dây của nó.
:::

::: exercise exr:far-curl-solenoid {level=2 kind=derivation}
Bên trong ống dây của @fig:far-solenoid-e, với $\mathbf{B}$ hướng theo $+z$ (ra ngoài trang giấy) và tốc độ biến thiên $\dot{B} = \mathrm{d}B/\mathrm{d}t$, điện trường cảm ứng là $\mathbf{E} = \tfrac12 \dot{B}\,(y, -x, 0)$. (a) Kiểm tra rằng điện trường này đi vòng quanh trục theo chiều kim đồng hồ khi nhìn từ $+z$, với độ lớn $\tfrac12 \dot{B}r$. (b) Tính $\nabla\times\mathbf{E}$ và kiểm tra @eq:far-curl. (c) Bên ngoài, $\mathbf{E} = \tfrac12 \dot{B}R^2\,(y, -x, 0)/(x^2 + y^2)$. Chứng minh rằng $\nabla\times\mathbf{E} = \mathbf{0}$ ở đó.
:::

::: exercise exr:far-betatron-ratio {level=3 kind=derivation}
Giả sử từ trường của một betatron đều bên trong quỹ đạo, bằng từ trường $B_0$ tại quỹ đạo, và tăng từ không. (a) Dùng @eq:far-integral để tìm động lượng của một electron ở yên trên đường tròn bán kính $r_0$, theo $B_0$. (b) So sánh nó với động lượng $eB_0r_0$ mà từ trường tại quỹ đạo cần để giữ electron trên đường tròn đó. (c) Bán kính quỹ đạo thay đổi thế nào khi từ trường tăng?
:::

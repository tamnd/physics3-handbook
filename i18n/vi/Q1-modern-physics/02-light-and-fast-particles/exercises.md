---
title: Bài tập
source: content/Q1-modern-physics/02-light-and-fast-particles/exercises.md
source_hash: "c55da9a1"
translator: agent
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $c = \const{c}$, $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$ và $m_\mathrm{p}c^2 = \qty{938.3}{MeV}$. Số liệu của Bertozzi nằm trong `data/Q1/bertozzi1964/`.

## Động lượng của ánh sáng

::: exercise exr:fst-pointer (Lực đẩy của một bút laser) {level=1 kind=computation}
Một bút laser gửi một chùm $\qty{5.0}{mW}$ vuông góc lên một bức tường đen. Tìm lực lên bức tường. Khối lượng nào có trọng lượng bằng lực này?
:::

::: exercise exr:fst-tilted-sail (Góc nghiêng tốt nhất của một cánh buồm) {level=3 kind=derivation}
Một cánh buồm gương phẳng có diện tích $A$ nằm trong ánh sáng Mặt Trời có cường độ $I$. Pháp tuyến của nó hợp với hướng của ánh sáng Mặt Trời góc $\theta$. (a) Chứng tỏ rằng lực lên cánh buồm là $F = (2IA/c)\cos^2\theta$, vuông góc với cánh buồm. (b) Tìm thành phần của lực vuông góc với ánh sáng Mặt Trời. (c) Một cánh buồm trên một quỹ đạo quanh Mặt Trời dùng thành phần ngang này để tăng tốc dọc theo quỹ đạo của nó. Với $\theta$ nào thành phần đó lớn nhất, và khi đó nó bằng bao nhiêu phần của $2IA/c$?
:::

::: exercise exr:fst-ikaros (Cánh buồm IKAROS) {level=2 kind=computation}
Cánh buồm của IKAROS là một hình vuông mỗi cạnh $\qty{14}{m}$ [@tsuda2011]. Coi cánh buồm là một gương hoàn hảo hướng về phía Mặt Trời ở khoảng cách của Trái Đất, $I = \qty{1361}{W/m^2}$, và lấy khối lượng của con tàu là $\qty{300}{kg}$. (a) Tìm lực và gia tốc. (b) Tìm thay đổi của tốc độ trong 30 ngày. (c) Nêu hai lí do vì sao thay đổi thực tế nhỏ hơn.
:::

## Giới hạn của tốc độ

::: exercise exr:fst-newton-time (Thời gian theo Newton cho 4,5 MeV) {level=1 kind=computation}
Theo $K = \frac{1}{2}mv^2$, một electron $\qty{4.5}{MeV}$ cần bao lâu để đi hết $\qty{8.4}{m}$ của Bertozzi? So sánh với giá trị đo được $\qty{2.84e-8}{s}$ và với thời gian của ánh sáng.
:::

::: exercise exr:fst-v2-ratio (Thấp hơn Newton bao nhiêu?) {level=2 kind=data}
Dùng tệp `bertozzi1964/extract/runs.csv`. (a) Với mỗi lần chạy, tìm $v^2$ và tỉ số của $v^2$ với giá trị $2K/m_\mathrm{e}$ của Newton. (b) Vẽ tỉ số theo $K$. (c) Chứng tỏ rằng tỉ số gần bằng $c^2/(2K/m_\mathrm{e})$ với ba năng lượng cao nhất, và nói điều này có nghĩa gì.
:::

## Động lượng và năng lượng ở tốc độ cao

::: exercise exr:fst-gamma-values (Hai tốc độ) {level=1 kind=computation}
Với một vật ở $0{,}6c$ và ở $0{,}8c$, tìm $\gamma$, $p/(mc)$ và $K/(mc^2)$. Động năng tăng bao nhiêu lần từ tốc độ thứ nhất đến tốc độ thứ hai, theo thuyết tương đối và theo Newton?
:::

::: exercise exr:fst-proton-gev (Một proton 1 GeV) {level=1 kind=computation}
Một proton có động năng $\qty{1.00}{GeV}$. Tìm $\gamma$ và $v/c$.
:::

::: exercise exr:fst-third-term (Số hạng tiếp theo của chuỗi) {level=3 kind=derivation}
(a) Tìm số hạng chứa $x^3$ của $(1 - x)^{-1/2}$, và từ đó số hạng thứ ba của chuỗi @eq:fst-k-series của $K$. (b) Ở $v = 0{,}5c$, tìm $K/(mc^2)$ từ một, hai và ba số hạng của chuỗi, và so sánh với giá trị chính xác $\gamma - 1$. (c) Bạn cần bao nhiêu số hạng để sai số dưới 1 phần trăm ở $0{,}5c$?
:::

::: exercise exr:fst-box-numbers (Một cái hộp lớn hơn) {level=2 kind=computation}
Trong cái hộp của Einstein, lấy $M = \qty{10}{kg}$, $L = \qty{2.0}{m}$ và một chớp sáng $\qty{100}{J}$. Tìm độ dịch $\Delta x$ của hộp và khối lượng mà chớp sáng mang theo. So sánh $\Delta x$ với kích thước của một nguyên tử, khoảng $\qty{1e-10}{m}$.
:::

::: exercise exr:fst-battery (Một viên pin đã sạc) {level=2 kind=context}
Một viên pin điện thoại có khối lượng $\qty{50}{g}$ chứa 15 oát giờ, $15 \times \qty{3600}{J} = \qty{5.4e4}{J}$, khi nó đầy. (a) Khi đầy nó có khối lượng lớn hơn khi cạn bao nhiêu? (b) Đó là bao nhiêu phần khối lượng của nó? (c) Những cái cân tốt nhất so sánh các khối lượng $\qty{1}{kg}$ đến khoảng một phần $10^{10}$. Chúng có thấy được sự khác biệt không?
:::

## Hệ thức giữa năng lượng và động lượng

::: exercise exr:fst-proton-pc (Một proton có động lượng đã biết) {level=1 kind=computation}
Một proton có động lượng $\qty{1.00}{GeV}/c$. Tìm năng lượng, động năng và tốc độ của nó.
:::

::: exercise exr:fst-k-from-p (Động năng từ động lượng) {level=2 kind=computation}
Một electron có động lượng $\qty{1.00}{MeV}/c$. (a) Tìm $E$, $K$ và $v/c$. (b) Động năng của Newton ứng với một động lượng $p$ là $p^2/(2m)$. Tìm nó và so sánh với $K$. (c) Giá trị của Newton quá lớn hay quá nhỏ, và vì sao?
:::

::: exercise exr:fst-lhc-lap (Chạy đua với ánh sáng) {level=2 kind=computation}
Một proton của Máy va chạm Hadron Lớn có $K = \qty{6.8}{TeV}$ và đi quanh vòng $\qty{26.7}{km}$. (a) Dùng @eq:fst-near-c để tìm $1 - v/c$. (b) Một chớp sáng có thể đi quanh cùng vòng đó trong chân không. Sau mỗi vòng proton tụt lại sau nó bao nhiêu, theo quãng đường và theo thời gian?
:::

## Đơn vị và thang

::: exercise exr:fst-conversions (Các đơn vị của vật lí hạt) {level=1 kind=computation}
(a) Tìm động lượng của electron $\qty{15}{MeV}$ của Bertozzi theo $\mathrm{MeV}/c$ và theo $\mathrm{kg\,m/s}$. (b) Pion mang điện có khối lượng $\qty{139.57}{MeV}/c^2$. Tìm khối lượng của nó theo kilôgam và theo u.
:::

::: exercise exr:fst-which-range (Newton hay thuyết tương đối?) {level=2 kind=context}
Với mỗi hạt, tìm $K/(mc^2)$ và nói nó nằm trong miền nào trong ba miền của @sec:fst-units: (a) một electron $\qty{100}{eV}$ trong một kính hiển vi điện tử dùng cho bề mặt; (b) một neutron $\qty{2}{MeV}$ từ sự phân hạch của urani; (c) một proton $\qty{200}{MeV}$ trong một máy điều trị ung thư; (d) một electron $\qty{1}{GeV}$ trong một synchrotron.
:::

## Thí nghiệm dữ liệu

::: exercise exr:fst-lab-one-run (Từng lần chạy một) {level=2 kind=data}
Lấy $\sigma_t = \qty{0.05e-8}{s}$, như trong @lab:fst-bertozzi. (a) Chỉ từ lần chạy $\qty{1.5}{MeV}$, tìm $mc^2 = K/(\gamma - 1)$ và độ bất định của nó. (b) Làm như vậy với lần chạy $\qty{4.5}{MeV}$. (c) Với lần chạy $\qty{4.5}{MeV}$, tìm $\beta$ cho một thời gian ngắn hơn một $\sigma_t$. Điều này nói gì về độ bất định mà bạn tìm được ở (b)?
:::

::: exercise exr:fst-lab-newton-mass (Khối lượng của Newton suy từ thuyết tương đối) {level=2 kind=derivation}
(a) Giả sử $K = (\gamma - 1)mc^2$ đúng. Chứng tỏ rằng giá trị mà quy tắc của Newton cho, $m_\mathrm{N}c^2 = 2K/\beta^2$, bằng $2(\gamma - 1)mc^2/\beta^2$, và ở tốc độ thấp nó bằng $mc^2\left(1 + \frac{3}{4}\beta^2\right)$ đến bậc một. (b) Với $mc^2 = \qty{0.511}{MeV}$, tìm $m_\mathrm{N}c^2$ cho năm năng lượng của Bertozzi và so sánh với các giá trị suy từ thời gian trong @lab:fst-bertozzi.
:::

::: exercise exr:fst-lab-long-path (Một cuộc đua mà đồng hồ thấy được) {level=2 kind=computation}
Electron $\qty{15}{MeV}$ đến cuối quãng đường của Bertozzi chỉ chậm hơn ánh sáng $\qty{1.5e-11}{s}$. (a) Với độ bất định thời gian $\sigma_t = \qty{0.05e-8}{s}$, quãng đường phải dài bao nhiêu để độ chậm so với ánh sáng bằng $3\sigma_t$? (b) Trên quãng đường $\qty{8.4}{m}$, độ bất định thời gian bằng bao nhiêu thì độ chậm bằng $3\sigma_t$?
:::

## Những ý tưởng sai

::: exercise exr:fst-constant-force (Một electron trong một điện trường không đổi) {level=2 kind=computation}
Một electron bắt đầu từ trạng thái nghỉ trong một điện trường đều $\qty{1}{MV/m}$, nên một lực không đổi $\qty{1}{MeV/m}$ tác dụng lên nó. (a) Dùng $p = Ft$ và @eq:fst-velocity để chứng tỏ rằng $v/c = Ft/\sqrt{(Ft)^2 + (mc)^2}$. (b) Tìm thời gian và quãng đường mà electron cần để đạt $0{,}99c$. (c) So sánh với thời gian và quãng đường theo Newton cho cùng tốc độ đó.
:::

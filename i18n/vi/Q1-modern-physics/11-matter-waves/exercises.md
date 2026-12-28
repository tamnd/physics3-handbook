---
title: Bài tập
source: content/Q1-modern-physics/11-matter-waves/exercises.md
source_hash: "0eec575e"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hay ba ý. Bài tập mức 3 cần bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Ý tưởng của de Broglie

::: exercise exr:dbw-dust (Một hạt bụi) {level=1 kind=computation}
Một hạt bụi khối lượng $\qty{1.0}{\micro g}$ trôi với tốc độ $\qty{1.0}{mm/s}$. (a) Tìm bước sóng de Broglie của nó. (b) So sánh bước sóng ấy với kích thước của proton, cỡ $\qty{1.7e-15}{m}$.
:::

::: exercise exr:dbw-fast-limit (Electron nhanh) {level=2 kind=derivation}
(a) Một hạt khối lượng $m$ có động năng $K$. Dùng $E = K + mc^2$ và $E^2 = p^2c^2 + m^2c^4$ để chứng minh rằng $\lambda = hc/\sqrt{K(K + 2mc^2)}$. (b) Chứng minh rằng biểu thức này cho @eq:dbw-electron-wavelength khi $K \ll mc^2$, và cho $\lambda = hc/K$, bước sóng của photon có năng lượng $K$, khi $K \gg mc^2$. (c) Tìm $\lambda$ của electron $\qty{1.0}{GeV}$. Công thức không có thuyết tương đối sai lệch bao nhiêu?
:::

::: exercise exr:dbw-c60-grating (Một phân tử đi qua cách tử) {level=2 kind=estimation}
Các phân tử C60 bay với tốc độ $\qty{220}{m/s}$ tới một cách tử có các khe cách nhau $\qty{100}{nm}$. (a) Tìm góc của chùm bậc một. (b) Trên một máy dò đặt sau cách tử $\qty{1.25}{m}$, chùm ấy rơi cách chùm giữa bao xa? (c) Chùm được làm chậm lại còn $\qty{110}{m/s}$. Điều gì thay đổi?
:::

## Davisson và Germer

::: exercise exr:dbw-grazing (Một chùm dọc theo bề mặt) {level=1 kind=computation}
Với các hàng cách nhau $d$, chùm cách tử bậc một của @eq:dbw-sqrtv-sin nằm dọc theo bề mặt, $\theta = 90^\circ$, ở một hiệu điện thế nhất định. (a) Tìm hiệu điện thế này với $d = \qty{0.215}{nm}$ và với $d = \qty{0.124}{nm}$. (b) So sánh với các hiệu điện thế ở $\theta = 85^\circ$ trong @tbl:dbw-grating-beams. (c) Dưới hiệu điện thế này, chùm ra sao?
:::

::: exercise exr:dbw-65v (Chùm 65 V) {level=2 kind=computation}
Ở góc phương vị {100}, Davisson và Germer tìm thấy một chùm mạnh ở $\qty{65}{V}$ và $\theta = 44^\circ$. Các hàng ở góc phương vị này cũng cách nhau $\qty{0.215}{nm}$. (a) Tìm bước sóng từ @eq:dbw-electron-wavelength và hiệu đường đi $d\sin\theta$. (b) $d\sin\theta$ thiếu hụt so với $\lambda$ bao nhiêu phần trăm? So sánh với chùm $\qty{54}{V}$. (c) Điều gì trong @sec:dbw-davisson-germer giải thích sự thiếu hụt ấy?
:::

::: exercise exr:dbw-outlier (Một điểm không khớp) {level=3 kind=data}
Dùng hàng {111} của @tbl:dbw-grating-beams. (a) Tính $\sqrt{V}\sin\theta$ cho năm điểm. (b) Tìm giá trị trung bình và khoảng cách $d$ tương ứng từ @eq:dbw-sqrtv-sin, trước hết với cả năm điểm, rồi bỏ điểm ở $65^\circ$. (c) Điểm ở $65^\circ$ lệch bao nhiêu lần độ lệch chuẩn của bốn điểm kia? (d) Bạn có bỏ điểm ấy không? Hãy đưa ra một lí do không dựa vào đáp số mong đợi.
:::

## Electron đi qua lá kim loại

::: exercise exr:dbw-graphite-tube (Ống nhiễu xạ trong phòng thí nghiệm) {level=1 kind=computation}
Trong một ống nhiễu xạ của sinh viên, electron được tăng tốc qua $\qty{4.0}{kV}$ và đi qua một màng graphit. Màn cách màng $L = \qty{0.135}{m}$; coi màn là phẳng. (a) Tìm bước sóng có hiệu chỉnh tương đối tính. (b) Tìm đường kính của hai vòng, ứng với các khoảng cách $\qty{0.213}{nm}$ và $\qty{0.123}{nm}$. (c) Hiệu điện thế được tăng lên $\qty{8.0}{kV}$. Các vòng co lại chừng bao nhiêu lần?
:::

::: exercise exr:dbw-thomson-relativity (Thuyết tương đối quan trọng đến đâu) {level=2 kind=computation}
Trong @eq:dbw-thomson-k, hiệu điện thế đi kèm thừa số $\sqrt{1 + eP/(2m_\mathrm{e}c^2)}$. (a) Tìm thừa số này ở hiệu điện thế thấp nhất và cao nhất của @tbl:dbw-thomson. (b) Khi bỏ thừa số, giá trị trung bình của $k$ đối với nhôm là 425,6 thay vì 434,2. Tìm độ thay đổi theo phần trăm. (c) So sánh độ thay đổi với độ tản mạn của một tấm kính và với độ bất định của giá trị trung bình. Thomson giữ lại thừa số có đúng không?
:::

::: exercise exr:dbw-aluminium-50kv (Nhôm ở 50 kV) {level=2 kind=computation}
Electron $\qty{50}{kV}$ đi qua một màng nhôm, $a = \qty{0.4046}{nm}$, và tấm kính đặt sau màng $\qty{32.5}{cm}$. (a) Tìm bước sóng có hiệu chỉnh tương đối tính. (b) Tìm đường kính của các vòng (111) và (200). (c) Giá trị trung bình $k = 434{,}2$ của Thomson cho vòng trong cùng qua @eq:dbw-thomson-k. Vòng nào gần hơn, và nó khác bao nhiêu phần trăm? (d) Các hiệu điện thế của ông phải cao hơn thực tế bao nhiêu lần để giải thích chênh lệch ấy?
:::

## Từng electron một

::: exercise exr:dbw-biprism-fringes (Vân của lưỡng lăng kính) {level=1 kind=computation}
Electron $\qty{50}{kV}$ đi qua một lưỡng lăng kính có hai nguồn ảo cách nhau $\qty{1.0}{\micro m}$. Các vân hình thành ở sau các nguồn $\qty{0.20}{m}$. (a) Tìm bước sóng có hiệu chỉnh tương đối tính. (b) Tìm khoảng cách giữa các vân sáng. (c) Độ phóng đại bao nhiêu thì các vân cách nhau $\qty{1}{mm}$?
:::

::: exercise exr:dbw-gaussian (Một sóng đã chuẩn hoá) {level=2 kind=derivation}
Trên một đường thẳng, xác suất là $dP = |\psi|^2\,dx$. Lấy $\psi(x) = A\,e^{-x^2/(4\sigma^2)}$ với $\sigma > 0$. (a) Dùng $\int_{-\infty}^{\infty} e^{-x^2/(2\sigma^2)}\,dx = \sigma\sqrt{2\pi}$ để tìm $A > 0$ chuẩn hoá $\psi$. (b) Xác suất tìm thấy hạt với $|x| < \sigma$ bằng bao nhiêu? (c) Sóng được nhân với $e^{i\phi}$, với $\phi$ là hằng số. Điều gì thay đổi trong (a) và (b)?
:::

::: exercise exr:dbw-which-path (Quan sát các khe) {level=3 kind=estimation}
Lấy các electron của @ex:dbw-bach, $\qty{600}{eV}$, đi qua hai khe cách nhau $\qty{272}{nm}$. Ánh sáng tán xạ trên mỗi electron gần các khe phải cho biết nó đã đi qua khe nào. (a) Bước sóng dài nhất của ánh sáng còn phân biệt được hai khe là bao nhiêu? (b) Tìm động lượng của một photon của ánh sáng ấy và động lượng của electron. (c) Ước lượng góc mà một photon tán xạ có thể làm electron lệch đi. So sánh với góc giữa các vân, và cho biết điều gì xảy ra với hình vân.
:::

## Neutron, nguyên tử và phân tử

::: exercise exr:dbw-neutron-nickel (Neutron chiếu vào niken) {level=1 kind=computation}
Một bộ đơn sắc gửi neutron có bước sóng $\qty{0.150}{nm}$ vào bột niken. Các mặt (111) của niken cách nhau $\qty{0.2034}{nm}$. (a) Đầu dò thấy phản xạ (111) ở góc $2\theta$ bằng bao nhiêu so với chùm? (b) Tìm tốc độ của các neutron và động năng của chúng theo meV.
:::

::: exercise exr:dbw-helium-cold (Một nguồn lạnh) {level=2 kind=computation}
Estermann và Stern cũng làm lạnh nguồn của chùm. Lấy nguồn ở $\qty{100}{K}$, tốc độ có xác suất lớn nhất $\sqrt{2k_\mathrm{B}T/M}$ và các hàng cách nhau $\qty{0.285}{nm}$, chùm tới vuông góc, như trong @ex:dbw-helium. (a) Tìm bước sóng của nguyên tử heli và góc của bậc một. (b) Làm như vậy cho phân tử hiđrô, $M = \qty{2.016}{u}$. (c) Khi làm lạnh từ 295 xuống $\qty{100}{K}$, bước sóng thay đổi bao nhiêu lần?
:::

::: exercise exr:dbw-c60-data (Tốc độ suy ra từ các cực đại bên) {level=3 kind=data}
Dùng hình nhiễu xạ trong bộ số liệu `arndt1999` (extract/pattern.csv) và các giá trị trong extract/setup.csv. (a) Ở mỗi bên, tìm điểm cao nhất trong khoảng từ 14 đến $\qty{48}{\micro m}$ tính từ tâm, rồi lấy trung bình khoảng cách của hai điểm ấy tới tâm. (b) Tìm bước sóng và tốc độ để bậc một rơi đúng vào khoảng cách đó. (c) Tốc độ tuân theo phân bố $f(v) \propto v^3 e^{-((v - v_0)/v_\mathrm{m})^2}$, với $v_0$ và $v_\mathrm{m}$ lấy từ setup.csv. Bậc một của tốc độ $v$ rơi vào $x = K/v$, với $K = Lh/(Md)$. Chứng minh rằng các phân tử trải ra theo $x$ với mật độ tỉ lệ với $f(v)v^2$, và tìm tốc độ tại đỉnh của mật độ ấy. (d) So sánh các tốc độ ở (b) và (c) với tốc độ có xác suất lớn nhất của chùm, $\qty{220}{m/s}$.
:::

## Sóng dừng trên quỹ đạo

::: exercise exr:dbw-orbit-five (Quỹ đạo n = 5) {level=1 kind=computation}
Trong mẫu Bohr, quỹ đạo $n = 5$ có bán kính $25a_0$ và tốc độ $v_1/5$, với $v_1 = \qty{2.188e6}{m/s}$. (a) Tìm bước sóng de Broglie của electron từ tốc độ của nó. (b) Kiểm tra rằng năm bước sóng vừa khít quanh quỹ đạo.
:::

::: exercise exr:dbw-muonic (Hiđrô muon) {level=2 kind=computation}
Một muon âm, nặng gấp 206,77 lần electron, có thể thế chỗ electron trong nguyên tử hiđrô. Bán kính Bohr tỉ lệ với $1/m$, trong đó $m$ giờ là khối lượng rút gọn $\mu = m_\mu m_\mathrm{p}/(m_\mu + m_\mathrm{p})$, với $m_\mathrm{p} = 1836{,}15\,m_\mathrm{e}$. (a) Tìm $\mu$ và bán kính của quỹ đạo $n = 1$. (b) Tìm bước sóng của sóng vừa khít quỹ đạo ấy. (c) So sánh quỹ đạo với bán kính của proton, $\qty{0.84}{fm}$.
:::

## Kính hiển vi điện tử

::: exercise exr:dbw-tem-voltages (Bước sóng trong các kính hiển vi) {level=1 kind=computation}
(a) Tìm bước sóng của electron $\qty{100}{kV}$ và $\qty{200}{kV}$ theo @eq:dbw-relativistic. (b) Ở mỗi hiệu điện thế, bước sóng tính không có hiệu chỉnh tương đối tính dài quá bao nhiêu phần trăm?
:::

::: exercise exr:dbw-tem-compare (Ánh sáng, tử ngoại và electron) {level=2 kind=computation}
Một kính hiển vi $\qty{200}{kV}$ có vật kính nhận các electron trong nửa góc $\alpha = \qty{8.0}{mrad}$, trong chân không. (a) Tìm giới hạn theo @eq:opi-microscope-limit. (b) Giới hạn ấy nhỏ hơn bao nhiêu lần so với $\qty{0.24}{\micro m}$, giới hạn của vật kính dầu trong ánh sáng lục? (c) Một kính hiển vi dùng ánh sáng tử ngoại $\qty{250}{nm}$ và $\mathrm{NA} = 1{,}3$ vượt qua giới hạn của ánh sáng nhìn thấy với giá rẻ hơn. Tìm giới hạn của nó và so sánh với hai giới hạn kia.
:::

## Thí nghiệm: sợi tóc và tấm lưới trong ánh sáng laser

::: exercise exr:dbw-green-hair (Một bút laser xanh lục) {level=1 kind=computation}
Đặt sợi tóc của bài thí nghiệm, rộng $\qty{74}{\micro m}$, vào chùm của một bút laser xanh lục $\qty{532}{nm}$, với bức tường ở cách $\qty{2.00}{m}$. (a) Các chỗ tối cách nhau bao xa? (b) Bạn dự đoán khoảng cách $D$ giữa hai chỗ tối bậc 5 là bao nhiêu?
:::

::: exercise exr:dbw-hair-limits (Bài thí nghiệm đo được gì) {level=2 kind=estimation}
Dùng ánh sáng đỏ $\qty{650}{nm}$, bức tường ở cách $\qty{2.00}{m}$ và chùm rộng $\qty{1.5}{mm}$. (a) Các chỗ tối gần nhau hơn khoảng $\qty{5}{mm}$ thì khó đánh dấu. Sợi tóc hay sợi chỉ rộng nhất mà bài thí nghiệm đo được là bao nhiêu, và chùm có còn rộng hơn nó nhiều không? (b) Một sợi tơ nhện rộng khoảng $\qty{3}{\micro m}$. Tìm khoảng cách từ chỗ tối thứ nhất tới chính giữa theo @eq:dbw-hair-minima, rồi theo $y = L\tan\theta$ với $\sin\theta = \lambda/w$. Quy tắc góc nhỏ hụt bao nhiêu phần trăm? (c) Sợi tơ cho bao nhiêu chỗ tối ở mỗi bên?
:::

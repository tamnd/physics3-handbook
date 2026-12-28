---
title: Bài tập
source: content/M3-analytical-mechanics/06-small-oscillations/exercises.md
source_hash: "a2af1626"
translator: agent:m1ch12
reviewed_by: ""
---

## Gần vị trí cân bằng

::: exercise exr:sml-lj {level=2 kind=derivation}
Hai nguyên tử cách nhau $r$ có thế năng $U = U_0\left[(a/r)^{12} - 2(a/r)^6\right]$, theo mô hình Lennard-Jones. (a) Chứng tỏ rằng vị trí cân bằng ở $r = a$, và độ cứng tại đó là $K = 72\,U_0/a^2$. (b) Tìm $U'''(a)$, và từ dấu của nó chứng tỏ rằng cặp nguyên tử chống lại sự kéo giãn yếu hơn so với sự nén cùng độ lớn. (c) Với độ giãn $s$, so sánh số hạng bậc ba của chuỗi Taylor với số hạng bậc hai. Đến độ lớn nào của $s$ thì số hạng bậc ba còn nhỏ hơn một phần trăm số hạng bậc hai?
:::

::: exercise exr:sml-third-set {level=2 kind=derivation}
@sec:sml-linearize đã viết con lắc kép gồm hai chất điểm bằng nhau theo các góc $(\theta_1, \theta_2)$ và theo các độ lệch $(x_1, x_2)$. Hãy dùng một cặp thứ ba: góc $\theta_1$ của thanh trên, và góc $\phi = \theta_2 - \theta_1$ giữa hai thanh. (a) Tìm $\mathsf{M}$ và $\mathsf{K}$ theo các tọa độ này. Ma trận nào liên kết hai tọa độ với nhau? (b) Chứng tỏ rằng $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ cho cùng hai tần số như trong @sec:sml-linearize. (c) Tìm tỉ số $\phi/\theta_1$ trong mode chậm hơn.
:::

## Các mode chuẩn

::: exercise exr:sml-pendulums-det {level=1 kind=computation}
Với hai con lắc không bằng nhau của @ex:sml-pendulums, viết $\mathsf{K}$ và $\mathsf{M}$ theo các độ lệch $x_1$ và $x_2$. (a) Chứng tỏ rằng $\omega^2 = g/l$ là một nghiệm của $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ với mọi khối lượng và mọi lò xo. (b) Tìm nghiệm còn lại, và đối chiếu nó với @eq:sml-pendulums.
:::

::: exercise exr:sml-unequal-lengths {level=2 kind=computation}
Hai con lắc có quả lắc bằng nhau, mỗi quả \qty{0.20}{kg}, treo cạnh nhau, một con trên sợi dây \qty{0.50}{m} và một con trên sợi dây \qty{0.40}{m}. Một lò xo có $k = \qty{2.0}{N/m}$ nối hai quả lắc, và lò xo không biến dạng khi cả hai treo thẳng đứng. Lấy $g = \qty{9.81}{m/s^2}$. (a) Tìm hai tần số góc. (b) Tìm hai dạng, biểu diễn bằng tỉ số $x_2/x_1$. (c) Kiểm tra rằng các dạng trực giao với trọng số $\mathsf{M}$. Vì sao ở đây không có mode nào trong đó hai quả lắc cùng pha?
:::

::: exercise exr:sml-bounds {level=2 kind=computation}
Dùng con lắc kép gồm hai chất điểm bằng nhau theo các độ lệch $(x_1, x_2)$ của @sec:sml-linearize, cùng với thương @eq:sml-quotient. (a) Hai thanh được giữ thẳng hàng cho dạng $(1, 2)$. Dạng này cho cận nào đối với tần số thấp hơn? (b) Dạng $(1, 1)$ giữ thanh dưới thẳng đứng. Nó cho cận nào? (c) Dạng $(1, -1)$ cho thương bằng $3g/l$. Điều này cho biết gì về tần số cao hơn?
:::

::: exercise exr:sml-least {level=3 kind=derivation}
Chứng tỏ rằng $\omega^2$ thấp nhất của một hệ ở gần vị trí cân bằng bền là giá trị nhỏ nhất của thương @eq:sml-quotient trên mọi dạng, và $\omega^2$ cao nhất là giá trị lớn nhất của thương đó. Sau đó chứng tỏ rằng một liên kết buộc dạng phải thỏa mãn một điều kiện tuyến tính, $\mathbf{c}^\mathsf{T}\boldsymbol\eta = 0$, không thể làm giảm tần số thấp nhất. Lấy các thước hàn chặt của @sec:sml-modes làm ví dụ.
:::

## Tọa độ chuẩn

::: exercise exr:sml-tap {level=2 kind=computation}
Hai con lắc của @ex:sml-pendulums đang treo đứng yên. Một cú gõ nhẹ truyền cho quả lắc nhẹ tốc độ \qty{0.10}{m/s} và để quả lắc nặng đứng yên. (a) Tìm $\dot\zeta_1(0)$ và $\dot\zeta_2(0)$, và phần năng lượng của mỗi mode. (b) Viết $x_1(t)$ và $x_2(t)$. (c) Cách kéo lệch của @ex:sml-start đưa 26,5 phần trăm năng lượng vào mode thứ nhất. Vì sao cú gõ cho một tỉ lệ khác, và vì sao tỉ lệ của cú gõ không phụ thuộc vào $g$, $l$ hay $k$?
:::

## Các mode của phân tử

::: exercise exr:sml-counts {level=1 kind=computation}
Dùng @eq:sml-count để tìm số mode dao động của nước, H$_2$O, phân tử có dạng gấp khúc; amoniac, NH$_3$, dạng chóp; metan, CH$_4$, dạng tứ diện; axetilen, C$_2$H$_2$, dạng thẳng; và benzen, C$_6$H$_6$, dạng vòng phẳng.
:::

::: exercise exr:sml-isotope-bend {level=2 kind=data}
Năm 1938, Nielsen đo được dao động co giãn phản đối xứng của $^{13}$CO$_2$ ở \qty{2284.5}{cm^-1}, so với \qty{2349}{cm^-1} của phân tử thông thường [@nielsen1938]. Dao động uốn của phân tử thông thường ở \qty{667}{cm^-1}. (a) Dùng tỉ số @eq:sml-bend-ratio, vốn không chứa khối lượng, cùng dao động co giãn đo được của $^{13}$CO$_2$, để dự đoán dao động uốn của nó. (b) Dự đoán lại dao động uốn chỉ từ các khối lượng, với $m_\mathrm{O} = \qty{15.9949}{u}$, $m_\mathrm{C} = \qty{12.0000}{u}$ và $m_{^{13}\mathrm{C}} = \qty{13.0034}{u}$. (c) Hai dự đoán chênh nhau chưa đến một đơn vị số sóng. Một dao động uốn đo được ở gần \qty{648}{cm^-1} sẽ cho biết gì về mô hình của @der:sml-bend?
:::

::: exercise exr:sml-gases {level=1 kind=context}
Những khí nào sau đây có dao động mà ánh sáng hồng ngoại có thể kích thích: nitơ, N$_2$; argon, Ar; hiđrô clorua, HCl; đinitơ oxit, N$_2$O, phân tử thẳng với thứ tự N, N, O; và hơi nước, H$_2$O? Nêu lí do cho từng khí.
:::

## Tần số bằng không

::: exercise exr:sml-ring {level=2 kind=computation}
Ba hạt cườm khối lượng $m$ trượt không ma sát trên một vòng nằm ngang cố định. Ba lò xo giống nhau có hằng số $k$ nằm dọc theo vòng giữa các hạt cạnh nhau, và chúng không bị căng khi các hạt cách nhau $120^\circ$ (@fig:sml-exr-ring). Dùng các quãng đường $s_1$, $s_2$ và $s_3$ mà các hạt đi dọc theo vòng tính từ vị trí cân bằng của chúng. (a) Viết $\mathsf{M}$ và $\mathsf{K}$. (b) Tìm mode không và đại lượng mà nó giữ không đổi. (c) Tìm hai tần số còn lại, và giải thích vì sao chúng bằng nhau. (d) Cho hai dạng mode ứng với chúng, trực giao với nhau theo trọng số $\mathsf{M}$.
:::

::: figure fig:sml-exr-ring {fig=m3-06-exr-ring width=0.5}
Ba hạt cườm giống nhau trên một vòng nằm ngang cố định, nối với nhau bằng ba lò xo giống nhau dọc theo vòng, nhìn từ trên xuống. Mỗi hạt đi dọc theo vòng một đoạn $s_1$, $s_2$ hoặc $s_3$.
:::

::: exercise exr:sml-cart-kick {level=2 kind=computation}
Xét xe và con lắc của @ex:sml-cart. (a) Búng vào xe khi quả nặng đang đứng yên. Chứng minh rằng tỉ phần $M/(M + m)$ năng lượng đi vào mode không, với mọi giá trị khối lượng. (b) Bây giờ để xe đứng yên và gõ nhẹ vào quả nặng, sao cho nó bắt đầu chuyển động với \qty{0.20}{m/s}. Tìm chuyển động trôi, biên độ dao động và tỉ phần năng lượng trong mode không. So sánh năng lượng của dao động với năng lượng trong @ex:sml-cart. (c) Tìm tần số dao động khi $M \gg m$ và khi $M \ll m$, và mô tả từng chuyển động.
:::

## Vị trí cân bằng bền và không bền

::: exercise exr:sml-growth {level=1 kind=computation}
Vòng của @ex:cns-turning-hoop có $R = \qty{0.20}{m}$ và quay với \qty{10}{rad/s}. Lấy $g = \qty{9.81}{m/s^2}$. (a) Tìm tốc độ tăng ở đáy, và thời gian để một độ lệch tăng lên e lần. (b) Một hạt cườm được thả không vận tốc đầu ở cách đáy \qty{0.50}{mm} dọc theo dây. Khi nào thì hàm cosh của @eq:sml-runaway đưa nó tới \qty{0.10}{rad}? (c) Một hạt cườm thật chịu ma sát với $\mu = 0{,}1$. Ở gần đáy, nó có thể nằm yên trên vòng này tới góc tối đa bao nhiêu tính từ đáy?
:::

::: exercise exr:sml-balances {level=2 kind=computation}
Một con lắc kép có hai chất điểm giống nhau khối lượng $m$ trên hai thanh nhẹ dài $l$. Nó có bốn vị trí cân bằng: cả hai thanh chúc xuống, cả hai dựng lên, và hai vị trí hỗn hợp (@fig:sml-exr-balances). Dùng các góc $\theta_1$ và $\theta_2$ của các thanh so với phương thẳng đứng hướng xuống. (a) Chứng minh rằng tại mỗi vị trí cân bằng, $\mathsf{M}$ bằng $ml^2$ nhân với ma trận có các hàng $(2, c)$ và $(c, 1)$, với $c = \cos(\theta_1 - \theta_2)$. Chứng minh rằng $\mathsf{K}$ bằng $mgl$ nhân với ma trận chéo gồm $2\cos\theta_1$ và $\cos\theta_2$. (b) Tìm hai giá trị của $\omega^2$ tại mỗi vị trí cân bằng, theo đơn vị $g/l$. (c) Mỗi vị trí cân bằng có bao nhiêu hướng rơi? Vị trí nào là bền?
:::

::: figure fig:sml-exr-balances {fig=m3-06-exr-balances width=1}
Bốn vị trí cân bằng của một con lắc kép gồm hai chất điểm giống nhau. Cả hai thanh chúc xuống, hoặc thanh trên chúc xuống và thanh dưới dựng lên, hoặc thanh trên dựng lên và thanh dưới chúc xuống, hoặc cả hai dựng lên. Ở hai vị trí hỗn hợp, các thanh được vẽ hơi lệch nhau để cả hai cùng hiện ra.
:::

::: exercise exr:sml-wire {level=3 kind=derivation}
Một hạt cườm trượt không ma sát trên một sợi dây uốn thành parabol $z = \rho^2/(2a)$, trong đó $\rho$ là khoảng cách tới trục thẳng đứng. Sợi dây quay quanh trục đó với tốc độ $\Omega$. (a) Chứng minh rằng thế năng hiệu dụng đúng bằng $U_\mathrm{eff} = \tfrac12 m(g/a - \Omega^2)\rho^2$, không có số hạng bậc cao hơn nào. (b) Tìm tần số của các dao động nhỏ quanh đáy khi tốc độ quay dưới $\Omega_0 = \sqrt{g/a}$, và tốc độ tăng khi tốc độ quay trên giá trị đó. (c) Vòng có một chỗ rẽ nhánh tại $\Omega_\mathrm{c}$, với các vị trí cân bằng mới ở trên giá trị này. Chứng minh rằng parabol không có vị trí cân bằng mới nào. Hạt cườm làm gì khi $\Omega = \Omega_0$? (d) Dưới $\Omega_0$, chu kì của một dao động lớn có bằng chu kì của một dao động nhỏ không?
:::

::: exercise exr:sml-shaken {level=2 kind=computation}
Một máy cưa lọng đưa lưỡi cưa lên xuống với hành trình \qty{2.0}{cm}, 3000 lần một phút. Một thanh nhẹ có một quả cầu nhỏ và nặng ở đầu được gắn bản lề vào lưỡi cưa, để nó có thể đung đưa trong một mặt phẳng thẳng đứng. Dùng điều kiện $a^2\omega_\mathrm{d}^2 > 2gl$ của @sec:sml-stability, với $a$ bằng một nửa hành trình. (a) Máy cưa có giữ được một thanh dài $l = \qty{0.10}{m}$ đứng thẳng không? (b) Thanh dài nhất mà nó giữ đứng thẳng được là bao nhiêu? (c) Điều kiện trên đến từ một phép lấy trung bình theo các lần rung nhanh. So sánh $\omega_\mathrm{d}$ với $\sqrt{g/l}$ cho thanh của (a), và cho biết các lần rung có đủ nhanh không.
:::

## Con lắc Wilberforce

::: exercise exr:sml-tolerance {level=2 kind=computation}
Một con lắc Wilberforce có $\omega_z = \qty{6.0}{rad/s}$, và tại điểm chỉnh khớp nó tạo phách sau mỗi \qty{25}{s}. (a) Tìm $\beta$. (b) Cần ít nhất 90 phần trăm năng lượng đến được chuyển động quay. $\omega_\theta$ được phép khác $\omega_z$ bao nhiêu phần trăm? (c) Chu kì phách ở giới hạn đó là bao nhiêu?
:::

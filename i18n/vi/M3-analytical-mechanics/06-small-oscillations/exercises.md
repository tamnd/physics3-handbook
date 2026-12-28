---
title: Bài tập
source: content/M3-analytical-mechanics/06-small-oscillations/exercises.md
source_hash: "6db0264c"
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

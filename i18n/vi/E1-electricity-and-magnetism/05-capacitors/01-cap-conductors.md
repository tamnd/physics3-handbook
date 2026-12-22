---
title: Vật dẫn ở trạng thái cân bằng
source: content/E1-electricity-and-magnetism/05-capacitors/01-cap-conductors.md
source_hash: "36588de4"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy chạm một ngón tay vào một quả cầu kim loại tích điện: cả quả cầu mất điện tích. Một quả cầu nhựa tích điện chỉ mất điện tích ở chỗ bạn chạm vào, vì trong vật dẫn có một số điện tích chuyển động tự do (Chương 1). Khi ta đặt điện tích lên một vật bằng kim loại, hoặc đưa một điện tích lại gần nó, các electron tự do chuyển động. Chúng dừng lại sau chưa đến một micrô giây, và từ đó không còn gì chuyển động nữa.

::: definition def:cap-equilibrium (Cân bằng tĩnh điện)
Một vật dẫn ở trạng thái **cân bằng tĩnh điện** khi không có điện tích nào trong nó chuyển động.
:::

## Bốn tính chất của một vật dẫn ở trạng thái cân bằng

1. Điện trường bên trong chất liệu của vật dẫn bằng không. Nếu có điện trường ở đó, nó sẽ đẩy các điện tích tự do, và chúng sẽ chuyển động. Các điện tích chuyển động cho đến khi điện trường của chính chúng triệt tiêu điện trường bên ngoài tại mỗi điểm bên trong (@eq:gau-conductor-zero).
2. Mọi điện tích thừa đều nằm trên bề mặt. Điện trường bằng không trên mỗi mặt kín nằm bên trong chất liệu, nên theo định luật Gauss điện tích bên trong mỗi mặt như vậy bằng không (@der:gau-conductor-charge).
3. Toàn bộ vật dẫn có cùng một điện thế. Giữa hai điểm của nó, hiệu điện thế là tích phân của điện trường dọc theo một đường đi bên trong, và điện trường ở đó bằng không (Chương 4).
4. Ngay bên ngoài bề mặt, điện trường vuông góc với bề mặt. Một thành phần của điện trường dọc theo bề mặt sẽ làm các điện tích mặt chuyển động. Định luật Gauss với một hộp nhỏ cắt qua bề mặt cho độ lớn của điện trường (@der:gau-conductor-surface):
$$ \mathbf{E} = \frac{\sigma}{\varepsilon_0}\,\hat{\mathbf{n}} , $$ {#eq:cap-surface-field}
trong đó $\sigma$ là điện tích trên mỗi đơn vị diện tích của bề mặt và $\hat{\mathbf{n}}$ hướng ra ngoài vật dẫn. @fig:cap-boundary cho thấy điện trường tại bề mặt.

::: figure fig:cap-boundary {fig=e1-05-boundary width=0.8}
Một phần nhỏ của bề mặt một vật dẫn tích điện. Bên trong kim loại, điện trường bằng không. Ngay bên ngoài, điện trường hướng thẳng ra khỏi bề mặt, với độ lớn $\sigma/\varepsilon_0$. Một điện trường dọc theo bề mặt, bị gạch chéo, không thể tồn tại ở trạng thái cân bằng, vì nó sẽ làm các điện tích mặt chuyển động.
:::

Đây là các [điều kiện biên]{.idx key="điều kiện biên!của một vật dẫn"} của một vật dẫn. Hãy chú ý lí do của tính chất 1. Không phải vì bên trong không có điện tích: các điện tích tự do của kim loại vẫn ở đó, và điện trường của chúng triệt tiêu điện trường của các điện tích bên ngoài.

## Điện tích tập trung ở các mũi nhọn

Điện tích trên một vật dẫn không phân bố đều trên bề mặt của nó. Một mô hình với hai quả cầu cho thấy điện tích đi về đâu.

::: derivation der:cap-two-spheres (Hai quả cầu nối với nhau bằng một dây dẫn)
Hai quả cầu kim loại có bán kính $R_1$ và $R_2$ ở xa nhau, và một dây dẫn dài, mảnh nối chúng với nhau. Dây dẫn biến chúng thành một vật dẫn, nên chúng có cùng điện thế $V$. Khi ở xa nhau, mỗi quả cầu có điện thế của một quả cầu đứng riêng, $kQ/R$ (Chương 4). Vậy $kQ_1/R_1 = kQ_2/R_2$, và các điện tích tỉ lệ với các bán kính. Điện tích trên mỗi đơn vị diện tích là $\sigma_i = Q_i/(4\pi R_i^2)$, nên
$$ \frac{\sigma_1}{\sigma_2} = \frac{R_2}{R_1} , \qquad E_i = \frac{\sigma_i}{\varepsilon_0} = \frac{V}{R_i} . $$ {#eq:cap-two-spheres}
:::

::: lean der:cap-two-spheres
Lean kiểm tra phép suy ra này với $\varepsilon_0 \ne 0$, $R_1 \ne 0$, $R_2 \ne 0$ và $V \ne 0$. Từ $V = kQ_1/R_1 = kQ_2/R_2$ với $k = 1/(4\pi\varepsilon_0)$, nó chỉ ra rằng mật độ điện tích mặt $\sigma_i = Q_i/(4\pi R_i^2)$ có tỉ số $R_2/R_1$, và $\sigma_i/\varepsilon_0 = V/R_i$. Đây là @eq:cap-two-spheres.
:::

Quả cầu nhỏ mang ít điện tích hơn, nhưng điện tích của nó dày đặc hơn, và điện trường tại bề mặt của nó mạnh hơn (@fig:cap-two-spheres). Một mũi nhọn trên một vật dẫn tác dụng giống như một quả cầu nhỏ. @fig:cap-sharp-point cho thấy một ví dụ được tính toán: các đường sức điện rời bề mặt theo phương vuông góc, và chúng dồn sít lại ở đầu hẹp. @sec:pot-laplace tính một mũi nhọn như vậy và thấy điện trường tại đầu mũi lớn gấp 3,6 lần điện trường tại mặt sau tròn của nó (@fig:pot-sharp-point).

::: figure fig:cap-two-spheres {fig=e1-05-two-spheres width=0.8}
Hai quả cầu có bán kính $R_1 = R$ và $R_2 = 3R$, ở xa nhau và nối với nhau bằng một dây dẫn mảnh. Chúng có cùng điện thế. Quả cầu lớn có điện tích gấp ba, nhưng quả cầu nhỏ có mật độ điện mặt gấp ba và điện trường tại bề mặt gấp ba, như các mũi tên cho thấy.
:::

::: figure fig:cap-sharp-point {fig=e1-05-sharp-point width=0.8}
Điện trường bên ngoài một vật dẫn dài tích điện có một đầu tròn và một đầu hẹp, được tính từ điều kiện toàn bộ bề mặt có cùng một điện thế. Các đường sức điện, màu mực, rời bề mặt theo phương vuông góc, và mỗi đường ứng với cùng một phần điện tích. Vì vậy các đường bắt đầu sít nhau hơn ở chỗ mật độ điện mặt lớn hơn: chúng dồn lại ở đầu hẹp, nơi điện trường mạnh nhất. Các đường cong nét đứt màu xám là các đường đẳng thế.
:::

::: example ex:cap-sphere-max (Điện thế lớn nhất của một quả cầu trong không khí)
Không khí bị đánh thủng khi điện trường đạt khoảng \qty{3e6}{V/m} (Chương 2). Điện thế lớn nhất của một quả cầu kim loại trong không khí bằng bao nhiêu, với bán kính \qty{10}{cm} và với bán kính \qty{1}{mm}?

Theo @eq:cap-two-spheres, điện trường tại bề mặt là $E = V/R$. Không khí bị đánh thủng khi $E$ đạt \qty{3e6}{V/m}, nên điện thế lớn nhất là $V = ER$. Với $R = \qty{0.10}{m}$, $V = \qty{3e5}{V}$. Với $R = \qty{1e-3}{m}$, $V = \qty{3e3}{V}$. Với bán kính nhỏ như vậy, điện trường cần để bắt đầu phóng điện thật ra lớn gấp khoảng hai lần rưỡi (@sec:pot-laplace). Vì vậy mũi nhọn phóng điện tích vào không khí ở vài kilôvôn, trong khi quả cầu lớn giữ được hàng trăm kilôvôn. Đây là lí do đầu cực của một máy cao áp là một quả cầu lớn và nhẵn.
:::

## Cột thu lôi

Dưới một đám mây dông, mặt dưới của đám mây thường mang điện âm, và mặt đất bên dưới nhiễm điện dương do hưởng ứng. Một [thanh kim loại trên mái nhà]{.idx key="cột thu lôi"}, nối với đất bằng một dây dẫn dày, cùng với mặt đất tạo thành một vật dẫn. Đầu của nó là một mũi nhọn, nên điện trường gần đầu thanh lớn gấp nhiều lần điện trường trên mặt đất phẳng (@fig:cap-lightning-rod). Không khí ở đầu thanh bị đánh thủng trước, và một luồng phóng điện đi lên từ đầu thanh thường gặp tia sét đi xuống từ đám mây. Cột thu lôi không ngăn được sét. Nó cho dòng điện một đường đi xuống đất qua dây dẫn, ở bên ngoài các bức tường của tòa nhà.

::: figure fig:cap-lightning-rod {fig=e1-05-lightning-rod width=0.8}
Điện trường được tính gần một thanh nối đất dưới một đám mây mang điện âm, trong một mặt phẳng đi qua thanh. Ở xa thanh, điện trường là điện trường đều và hướng lên, từ mặt đất mang điện dương đến đám mây. Các đường sức điện, màu mực, uốn cong về phía thanh và dồn lại ở đầu thanh. Các đường đẳng thế nét đứt màu xám nằm sít nhau phía trên đầu thanh, nơi điện trường mạnh nhất.
:::

## Chỉ có một nghiệm

Giả sử bạn biết tất cả các điện tích bên ngoài các vật dẫn, và điện thế hoặc điện tích của mỗi vật dẫn. Khi đó chỉ có một điện trường thỏa mãn các điều kiện của mục này. Nói bằng lời: nếu có hai điện trường thỏa mãn chúng, thì hiệu của chúng là điện trường của những vật dẫn mà mỗi vật có điện thế bằng không hoặc điện tích tổng bằng không, trong khi không có điện tích nào khác ở bất kì đâu; điện trường đó bằng không. Chương 4 phát biểu điều này cho phương trình của điện thế, và math3:N9 đưa ra một chứng minh. Điều này có ích khi làm bài: nếu bạn đoán được một điện trường thỏa mãn mọi điều kiện, thì đó chính là đáp số. Ta dùng ý tưởng này ở mục tiếp theo.

::: check chk:cap-conductors
1. Một quả cầu kim loại bán kính \qty{5.0}{cm} mang \qty{10}{nC}. Tìm mật độ điện mặt $\sigma$ và điện trường ngay bên ngoài.
2. Vì sao điện trường ngay bên ngoài một vật dẫn ở trạng thái cân bằng phải vuông góc với bề mặt?
3. Hai quả cầu có bán kính \qty{2.0}{cm} và \qty{6.0}{cm}, ở xa nhau, được nối với nhau bằng một dây dẫn. Tìm tỉ số của các điện trường tại bề mặt của chúng.
4. Một khối lập phương bằng kim loại mang điện tích. Mật độ điện mặt lớn nhất ở giữa một mặt, trên một cạnh hay tại một đỉnh?
:::

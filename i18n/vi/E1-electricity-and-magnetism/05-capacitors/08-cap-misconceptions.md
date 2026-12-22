---
title: Quan niệm sai
source: content/E1-electricity-and-magnetism/05-capacitors/08-cap-misconceptions.md
source_hash: "8fcbad57"
translator: agent:e1ch02
reviewed_by: ""
---

Năm quan niệm sai về vật dẫn và tụ điện rất phổ biến. Với mỗi quan niệm, trước hết bạn hãy tự hỏi nó sai ở đâu, rồi đọc bằng chứng.

::: misconception mis:cap-stores-charge (Tụ điện tích trữ điện tích)
Một tụ điện đã tích điện có $+Q$ trên một bản và $-Q$ trên bản kia, nên điện tích tổng của nó bằng không, như trước khi tích điện. Nguồn điện chỉ chuyển điện tích từ bản này sang bản kia. @fig:cap-mis-net-zero cho thấy điều này bằng các dấu: nguồn điện chuyển ba electron từ bản trên sang bản dưới, và điện tích tổng vẫn bằng không. Thứ mà tụ điện tích trữ là năng lượng, $Q^2/(2C)$ (@eq:cap-energy), và năng lượng ấy nằm trong điện trường giữa hai bản (@sec:cap-energy). "Điện tích của tụ điện" là cách gọi tắt của $Q$, điện tích trên một bản.
:::

::: figure fig:cap-mis-net-zero {fig=e1-05-net-zero width=1}
Tích điện không làm thay đổi điện tích tổng của tụ điện. Mỗi bản là kim loại trung hòa: một hàng dấu cộng (các hạt nhân) và một hàng dấu trừ (các electron). (a) Khi công tắc mở, mỗi bản có sáu dấu mỗi loại, và điện tích tổng bằng không. (b) Khi công tắc đóng, nguồn điện đã chuyển ba electron từ bản trên, vòng qua mạch, đến bản dưới. Bản trên có $+Q$ và bản dưới có $-Q$, nên điện tích tổng vẫn bằng không. Cái mới là điện trường $\mathbf{E}$ giữa hai bản, nơi chứa năng lượng. Số dấu chỉ để minh họa.
:::

::: misconception mis:cap-dielectric-conducts (Điện môi cho một ít điện tích đi qua)
Các điện tích của điện môi ở yên trong phân tử của chúng: chúng dịch đi hoặc quay, nhưng không có điện tích nào đi từ mặt này sang mặt kia (@sec:cap-dielectrics). Điện tích liên kết trên các mặt của một tấm điện môi là đầu mút của một chuỗi lưỡng cực nhỏ, không phải điện tích từ các bản sang. [Dòng điện rò]{.idx key="tụ điện!dòng điện rò của"} của một tụ điện thật là khuyết tật của lớp cách điện, và một màng tốt giữ được điện tích của tụ trong nhiều giờ.
:::

::: misconception mis:cap-no-charges-inside (Điện trường trong kim loại bằng không vì bên trong không có điện tích)
Kim loại chứa đầy điện tích: mỗi nguyên tử có hạt nhân và các electron của nó, và một số electron chuyển động tự do. Điện trường bên trong bằng không vì các electron tự do đã dịch chuyển cho tới khi điện trường của mọi điện tích trong kim loại triệt tiêu điện trường bên ngoài tại mỗi điểm (@sec:cap-conductors). Đặt một miếng kim loại vào điện trường, các điện tích tự do của nó chuyển động trong một thời gian ngắn rồi dừng lại. Việc chúng dừng lại chính là dấu hiệu cho thấy điện trường bên trong bằng không.
:::

::: misconception mis:cap-larger-voltage (Tụ điện lớn hơn chịu được hiệu điện thế lớn hơn)
Điện dung cho biết tụ điện nhận bao nhiêu điện tích cho mỗi vôn, chứ không cho biết nó chịu được bao nhiêu vôn. Số vôn đó phụ thuộc vào điện trường mà ở đó lớp cách điện bị đánh thủng và vào độ dày của lớp cách điện (@sec:cap-dielectrics). Màng mỏng hơn cho điện dung lớn hơn và hiệu điện thế định mức thấp hơn. Trong cửa hàng, một tụ \qty{1000}{µF} định mức \qty{16}{V} nằm cạnh một tụ \qty{1}{µF} định mức \qty{50}{V}.
:::

::: misconception mis:cap-series-add (Tụ điện ghép nối tiếp thì cộng lại, như điện trở ghép nối tiếp)
Khi ghép nối tiếp, các tụ điện ban đầu chưa tích điện sẽ mang cùng điện tích, và hiệu điện thế của chúng cộng lại. Vì vậy các nghịch đảo mới cộng lại: $1/C_\text{eq} = 1/C_1 + 1/C_2$ (@eq:cap-series trong @sec:cap-combinations), và kết quả nhỏ hơn tụ nhỏ nhất. Hai tụ ghép nối tiếp giống một tụ có khe lớn hơn (@fig:cap-mis-gap-area). Khi ghép song song, chúng giống một tụ có diện tích lớn hơn, và điện dung của chúng cộng lại. Quy tắc cho điện trở (Chương 6) thì ngược lại.
:::

::: figure fig:cap-mis-gap-area {fig=e1-05-gap-area width=1}
Hai tụ điện giống nhau, mỗi tụ có diện tích bản $A$, khe $d$ và $C = \varepsilon_0 A/d$, nhìn từ bên cạnh. (a) Khi ghép nối tiếp, hai bản ở giữa và dây nối chúng mang $-Q$ và $+Q$, nên điện trường trong hai khe như nhau và hiệu điện thế cộng lại, như qua một khe $2d$. Cặp tụ giống một tụ có khe $2d$, và $C_\text{eq} = C/2$. (b) Khi ghép song song, hai tụ có cùng hiệu điện thế và điện tích của chúng cộng lại, như trên một bản có diện tích $2A$. Cặp tụ giống một tụ có diện tích $2A$, và $C_\text{eq} = 2C$.
:::

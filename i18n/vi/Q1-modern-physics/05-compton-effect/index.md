---
title: Tia X và hiệu ứng Compton
source: content/Q1-modern-physics/05-compton-effect/index.md
source_hash: "6e07e7ba"
translator: agent
reviewed_by: ""
---

::: figure fig:xry-opening {fig=q1-05-opening width=1}
Ý tưởng của bốn phổ của Compton (1923): vạch K-alpha của molypđen, và các tia mà một khối than chì tán xạ tại 45°, 90° và 135° [@compton1923]. Đây là một sơ đồ, không phải số liệu của ông: các đỉnh được vẽ tại các bước sóng mà Mục 4 tính, với độ rộng và độ cao được chọn cho hình vẽ. Đường chấm đánh dấu bước sóng của vạch sơ cấp.
:::

Năm 1923, Arthur Compton ở Đại học Washington tại St. Louis chiếu các tia X K-alpha của một bia molypđen vào một khối than chì. Ông đo bước sóng của các tia đi ra ở bên cạnh bằng một máy quang phổ tinh thể, tại nhiều góc so với chùm tia [@compton1923]. Một phần của các tia tán xạ có bước sóng của vạch sơ cấp. Phần kia có bước sóng dài hơn, và độ dịch tăng theo góc, @fig:xry-opening. Vật lí cổ điển nói rằng một sóng lắc một electron làm cho electron bức xạ ở cùng tần số. Một sự thay đổi của bước sóng cần một bức tranh khác về sự tán xạ.

Câu hỏi của chương này: chiếu tia X vào một khối than chì, và một số tia đi ra với bước sóng dài hơn. Làm thế nào một sóng có thể thay đổi bước sóng của nó khi bật lại?

Câu trả lời là photon tia X va chạm với một electron như một hạt. Nó có năng lượng $h\nu$ và động lượng $h/\lambda$ của Chương 4, và nó trao một phần của mỗi đại lượng cho electron, electron này giật lùi. Sự bảo toàn năng lượng và động lượng, với các hệ thức của Chương 2, xác định độ dịch. Để thấy được hiệu ứng, bạn phải đo bước sóng của một tia X tới một phần nhỏ của một picômét, nên trước tiên chương này cho thấy tia X được tạo ra thế nào và một tinh thể đo chúng thế nào.

Mục 1 mô tả ống tia X và phổ của nó: một phổ liên tục dừng lại tại một bước sóng ngắn nhất do hiệu điện thế của ống quyết định, và các vạch sắc nét thuộc về kim loại của bia (@sec:xry-xrays). Mục 2 cho thấy một tinh thể chỉ phản xạ tia X tại các góc tuân theo định luật Bragg, và dùng định luật này để đo bước sóng và khoảng cách giữa các nguyên tử trong muối mỏ (@sec:xry-bragg). Trong Mục 3, các vạch của 39 nguyên tố, do Moseley đo năm 1913 và 1914, nằm trên các đường thẳng sắp xếp các nguyên tố theo điện tích của hạt nhân (@sec:xry-moseley). Mục 4 suy ra dịch chuyển Compton, và Mục 5 làm khớp nó với số liệu của Compton. Mục 6 biến ánh sáng thành vật chất: một photon tạo ra một electron và một positron, và hai hạt này lại biến mất thành hai photon. Trong thí nghiệm ở nhà của Mục 7, một đĩa CD đóng vai trò của một tinh thể, và Mục 8 thu thập sáu quan niệm sai.

## Mục tiêu

- Mô tả ống tia X và phổ của nó, và tìm $h$ từ bước sóng ngắn nhất của ống, như Duane và Hunt đã làm.
- Giải thích các vạch đặc trưng của một bia bằng các lớp electron của các nguyên tử của nó, và cho biết vì sao chúng chỉ xuất hiện trên một hiệu điện thế.
- Dùng định luật Bragg cùng các điều kiện của nó để đo bước sóng của tia X và khoảng cách giữa các mặt phẳng của một tinh thể.
- Làm khớp các tần số của Moseley theo số hiệu nguyên tử, giải thích $(Z - 1)$ trong định luật, và đọc các chỗ trống trong bảng của ông.
- Suy ra dịch chuyển Compton từ sự bảo toàn năng lượng và động lượng, và làm khớp số liệu của Compton.
- Tính ngưỡng của sự tạo cặp và năng lượng của các photon của sự huỷ cặp.

## Kiến thức cần có

Bạn cần từ Chương 4 photon và năng lượng của nó $h\nu = hc/\lambda$ (@sec:pho-einstein-equation), và từ Chương 2 electronvôn (@sec:fst-units) và hệ thức $E^2 = (pc)^2 + (mc^2)^2$ (@sec:fst-energy-momentum). Bạn cần từ Chương 1 sự khám phá ra tia X (@sec:cri-new-rays) và phương trình cách tử (@eq:cri-grating). Phần toán là sin của một góc, định lí cosin (math3:A1, Chương 1) và phép khớp đường thẳng (math3:P2, Chương 10).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn kiểm tra chúng trong chương.

1. Bạn tăng gấp đôi hiệu điện thế của một ống tia X. Bước sóng ngắn nhất đi ra thay đổi thế nào?
2. Tia X được phản xạ từ các mặt phẳng của một tinh thể. Có một phản xạ tại mọi góc, như ở một gương, hay chỉ tại một số góc?
3. Sắt có 26 proton, đồng có 29. Chất nào trong hai chất cho các vạch tia X có bước sóng ngắn hơn?
4. Tia X được tán xạ bởi một khối than chì và bởi một khối chì. Khối nào cho độ dịch bước sóng lớn hơn tại $90°$?

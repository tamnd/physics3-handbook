---
title: Tia X và hiệu ứng Compton
source: content/Q1-modern-physics/05-compton-effect/index.md
source_hash: "1866647f"
translator: agent
reviewed_by: ""
---

::: figure fig:xry-opening {fig=q1-05-opening width=1}
Ý tưởng về bốn phổ của Compton (1923). Ô trên cùng là vạch K-alpha của molypđen. Các ô dưới là tia X do than chì tán xạ ở 45°, 90° và 135° [@compton1923]. Đây là hình vẽ minh hoạ, không phải số liệu của ông. Các đỉnh nằm ở bước sóng mà Mục 4 sẽ tính, còn độ rộng và độ cao được chọn cho dễ nhìn. Đường chấm đánh dấu bước sóng của vạch sơ cấp.
:::

Năm 1923, Arthur Compton ở Đại học Washington tại St. Louis chiếu tia X K-alpha từ bia molypđen vào một khối than chì. Ông dùng máy quang phổ tinh thể để đo bước sóng của tia đi ra hai bên, ở nhiều góc lệch so với chùm tới [@compton1923]. Một phần tia tán xạ vẫn giữ bước sóng của vạch sơ cấp. Phần còn lại có bước sóng dài hơn, và độ dịch càng lớn khi góc càng lớn, @fig:xry-opening. Điều này lẽ ra không thể xảy ra. Theo vật lí cổ điển, sóng làm electron dao động, và electron bức xạ đúng ở tần số dao động ấy. Vậy sóng tán xạ phải giữ nguyên bước sóng.

Câu hỏi của chương này: chiếu tia X vào khối than chì thì có tia đi ra với bước sóng dài hơn. Sao một sóng bật ra lại đổi được bước sóng?

Câu trả lời là photon tia X va chạm với từng electron như một hạt. Photon có năng lượng $h\nu$ và động lượng $h/\lambda$ như ở Chương 4. Nó trao một phần năng lượng và một phần động lượng cho electron, và electron giật lùi. Rồi định luật bảo toàn năng lượng và động lượng, cùng các hệ thức của Chương 2, cho ta đúng độ dịch. Nhưng độ dịch rất nhỏ. Muốn thấy được nó, ta phải đo bước sóng tia X chính xác tới phần nhỏ của picômét. Nên trước hết chương này cho thấy tia X được tạo ra thế nào và tinh thể đo chúng ra sao.

Mục 1 mô tả ống tia X và phổ mà ống phát ra (@sec:xry-xrays). Phổ liên tục dừng lại ở một bước sóng ngắn nhất do hiệu điện thế quyết định, còn các vạch sắc nét thì đặc trưng cho kim loại làm bia. Mục 2 cho thấy tinh thể chỉ phản xạ tia X ở những góc thoả mãn định luật Bragg (@sec:xry-bragg). Nhờ định luật này ta đo được bước sóng và khoảng cách giữa các nguyên tử trong muối mỏ. Mục 3 nói về các vạch của 39 nguyên tố mà Moseley đo năm 1913 và 1914 (@sec:xry-moseley). Chúng nằm trên những đường thẳng, và các đường ấy xếp các nguyên tố theo điện tích hạt nhân. Mục 4 suy ra độ dịch Compton (@sec:xry-compton-shift), và Mục 5 khớp nó với số liệu của Compton (@sec:xry-compton-data). Mục 6 biến ánh sáng thành vật chất (@sec:xry-pair-production). Photon sinh ra electron và positron, rồi hai hạt này lại huỷ nhau thành hai photon. Trong thí nghiệm ở nhà của Mục 7, đĩa CD đóng vai tinh thể (@sec:xry-cd-lab), và Mục 8 điểm lại sáu quan niệm sai (@sec:xry-misconceptions).

## Mục tiêu

- Mô tả ống tia X và phổ mà ống phát ra, và tìm $h$ từ bước sóng ngắn nhất của ống như Duane và Hunt đã làm.
- Giải thích các vạch đặc trưng của bia bằng các lớp electron trong nguyên tử, và cho biết vì sao chúng chỉ xuất hiện khi hiệu điện thế đủ lớn.
- Dùng định luật Bragg, cùng các điều kiện của định luật, để đo bước sóng tia X và khoảng cách giữa các mặt phẳng trong tinh thể.
- Khớp các tần số của Moseley theo số hiệu nguyên tử, giải thích thừa số $(Z - 1)$ trong định luật, và đọc ý nghĩa các chỗ trống trong bảng của ông.
- Suy ra độ dịch Compton từ định luật bảo toàn năng lượng và động lượng, rồi khớp với số liệu của Compton.
- Tính ngưỡng tạo cặp và năng lượng của các photon sinh ra khi huỷ cặp.

## Kiến thức cần có

Từ Chương 4, bạn cần photon với năng lượng $h\nu = hc/\lambda$ (@sec:pho-einstein-equation). Từ Chương 2, bạn cần đơn vị electronvôn (@sec:fst-units) và hệ thức $E^2 = (pc)^2 + (mc^2)^2$ (@sec:fst-energy-momentum). Từ Chương 1, bạn cần việc phát hiện ra tia X (@sec:cri-new-rays) và phương trình cách tử (@eq:cri-grating). Về toán, bạn cần sin của một góc, định lí cosin (math3:A1, Chương 1) và cách khớp đường thẳng (math3:P2, Chương 10).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Bạn tăng gấp đôi hiệu điện thế của ống tia X. Bước sóng ngắn nhất đi ra sẽ thay đổi thế nào?
2. Tia X phản xạ trên các mặt phẳng của tinh thể. Có phản xạ ở mọi góc như với gương không, hay chỉ ở một vài góc?
3. Sắt có 26 proton, đồng có 29. Nguyên tố nào cho vạch tia X có bước sóng ngắn hơn?
4. Chiếu tia X vào một khối than chì và một khối chì. Ở góc $90°$, khối nào làm bước sóng dịch nhiều hơn?

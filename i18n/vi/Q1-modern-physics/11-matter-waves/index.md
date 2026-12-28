---
title: Sóng vật chất
source: content/Q1-modern-physics/11-matter-waves/index.md
source_hash: "6aeb03f1"
translator: agent
reviewed_by: ""
---

::: figure fig:dbw-opening {fig=q1-11-opening width=1}
Một hình giao thoa được dựng lên từ từng electron một, mô phỏng theo kiểu thí nghiệm của Tonomura và các cộng sự [@tonomura1989]. Các ô chứa (a) 10, (b) 100, (c) 3000, (d) 20 000 và (e) 70 000 electron. Ở (a) đến (c), mỗi chấm là chỗ một electron chạm vào máy dò. Ở (d) và (e), số đếm trong các dải hẹp được vẽ thành các sắc độ xám. Vị trí các chấm được rút ngẫu nhiên từ hình giao thoa của hai sóng.
:::

Năm 1989, một nhóm ở phòng thí nghiệm Hitachi tại Tokyo cho từng electron một đi qua một kính hiển vi điện tử, khoảng một nghìn electron mỗi giây [@tonomura1989]. Một máy dò ghi lại chỗ mỗi electron rơi xuống. Lúc đầu các chấm rơi lộn xộn. Sau hai mươi phút, chúng đã tạo thành các vạch sáng và tối, @fig:dbw-opening, tức là các vân của hai sóng chồng lên nhau. Thế nhưng mỗi electron đến nguyên vẹn, tại một điểm, như một hạt.

Chương này hỏi electron là sóng theo nghĩa nào. Nó cũng hỏi cái gì dao động.

Năm 1924, Louis de Broglie đề xuất rằng mọi hạt đều có một bước sóng, bằng hằng số Planck chia cho động lượng của hạt. Ba năm sau, hai thí nghiệm đã thấy bước sóng ấy. Electron bật ra khỏi một tinh thể niken mạnh nhất ở một số góc nhất định, giống như tia X. Electron nhanh đi qua những lá kim loại mỏng tạo ra các vòng tròn giống như các vòng của tia X đi qua bột tinh thể. Rồi các electron đơn lẻ năm 1989 cho thấy sóng thuộc về từng electron. Nó không sinh ra từ nhiều electron cùng tác động với nhau.

Mục 1 phát biểu hệ thức de Broglie và tính bước sóng của electron, của một neutron và của một quả bóng (@sec:dbw-de-broglie). Mục 2 dựng lại thí nghiệm của Davisson và Germer và tìm góc của cực đại từ các hàng nguyên tử trên bề mặt (@sec:dbw-davisson-germer). Mục 3 khớp các vòng của G. P. Thomson và kiểm tra rằng kích thước của chúng thay đổi theo bước sóng (@sec:dbw-thomson). Mục 4 cho từng electron một đi qua hai khe và phát biểu quy tắc Born cho xác suất (@sec:dbw-one-at-a-time). Mục 5 theo các sóng tới neutron, nguyên tử và phân tử C60 (@sec:dbw-neutrons-molecules). Mục 6 đặt một sóng lên các quỹ đạo của Bohr và chỉ ra chỗ hình ảnh ấy sai (@sec:dbw-standing-waves). Mục 7 giải thích vì sao electron thấy được những nguyên tử mà ánh sáng không thấy (@sec:dbw-microscopes). Trong bài thí nghiệm ở Mục 8, một bút laser đo một sợi tóc và một cái lọc trà (@sec:dbw-diffraction-lab), và Mục 9 nêu sáu quan niệm sai (@sec:dbw-misconceptions).

## Mục tiêu

- Phát biểu các hệ thức de Broglie $\lambda = h/p$ và $\nu = E/h$, và tính bước sóng của một electron, một neutron và một quả bóng.
- Tính bước sóng của electron từ hiệu điện thế tăng tốc nó, khi có và khi không có hiệu chỉnh tương đối tính.
- Tìm vận tốc pha và vận tốc nhóm của sóng vật chất, và chỉ ra hạt chuyển động với vận tốc nào.
- Mô tả thiết bị của Davisson và Germer.
- Giải thích cực đại ở $\qty{54}{eV}$ bằng điều kiện cách tử của các hàng nguyên tử trên bề mặt, và so sánh góc dự đoán $50{,}9^\circ$ với góc đo được $50^\circ$.
- Giải thích vì sao chùm chỉ xuất hiện gần một số năng lượng nhất định, và ước lượng electron chuyển động nhanh hơn bao nhiêu khi ở trong kim loại.
- Khớp đường kính các vòng của Thomson theo $1/\sqrt{V}$, và tìm kích thước ô cơ sở của nhôm.
- Mô tả cách một hình giao thoa được dựng lên từ từng electron một.
- Phát biểu quy tắc Born, và cộng các biên độ xác suất của hai đường đi.
- Giải thích vì sao phép đo đường đi phá huỷ hình giao thoa.
- Tìm góc Bragg của một bộ đơn sắc neutron, và bước sóng của các nguyên tử và phân tử bay ra từ một chất khí.
- Tìm tốc độ của các phân tử C60 từ các cực đại bên trong hình nhiễu xạ của chúng.
- Suy ra điều kiện Bohr từ một sóng vừa khít quỹ đạo, và liệt kê những chỗ hình ảnh ấy sai.
- So sánh giới hạn phân giải của kính hiển vi quang học và kính hiển vi điện tử.
- Đo bề rộng của một sợi tóc và bước lưới của một tấm lưới từ hình nhiễu xạ của chúng, với các sai số cộng theo bình phương.

## Kiến thức cần có

Từ M2, bạn cần sự giao thoa của hai nguồn và của cách tử (@sec:itf-two-sources; @sec:itf-many-sources), cùng vận tốc pha và vận tốc nhóm (@sec:dsp-phase-group). Từ E3, bạn cần các vân của khe Young (@sec:ifr-young). Từ Chương 2, bạn cần động lượng của hạt nhanh và electronvôn (@sec:fst-energy-momentum; @sec:fst-units). Từ Chương 5, bạn cần điều kiện Bragg cho tia X (@sec:xry-bragg), từ Chương 4, động lượng của photon (@eq:pho-momentum), và từ Chương 8, mẫu Bohr của nguyên tử hiđrô (@sec:bhr-bohr-model). Giới hạn của kính hiển vi quang học lấy từ E3 (@sec:opi-resolution), còn hình nhiễu xạ của một khe lấy từ F4 (@sec:ftr-diffraction). Phần toán là mật độ xác suất (math3:P1, Chương 6) và phép khớp đường thẳng (math3:P2, Chương 10).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời. Bạn sẽ kiểm tra chúng trong chương.

1. Một photon ánh sáng xanh lục có bước sóng khoảng $\qty{500}{nm}$. Một electron có cùng động lượng. Bước sóng của electron dài hơn, ngắn hơn hay bằng?
2. Bạn tăng gấp đôi hiệu điện thế tăng tốc một electron. Bước sóng của nó thay đổi thế nào?
3. Các electron lần lượt đến màn sau hai khe, mỗi electron cách nhau nhiều giây. Có hình vân nào được tạo thành không?
4. Một ngọn đèn đặt cạnh hai khe cho biết mỗi electron đi qua khe nào. Điều gì xảy ra với các vân?
5. Nếu thấu kính hoàn hảo, kính hiển vi quang học có cho thấy từng nguyên tử không? Kính hiển vi điện tử thì sao?

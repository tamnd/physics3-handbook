---
title: Bó sóng và hệ thức bất định
source: content/Q1-modern-physics/12-wave-packets/index.md
source_hash: "bb0a6e5e"
translator: agent
reviewed_by: ""
---

::: figure fig:wpk-opening {fig=q1-12-opening width=1}
Một tiếng bíp ngắn và một bó sóng vật chất ngắn. (a) Áp suất của một tiếng bíp $\qty{1000}{Hz}$ có độ to tăng rồi giảm theo dạng Gauss. Đường bao của công suất có độ lệch chuẩn $\sigma_t = \qty{2}{ms}$. (b) Phổ công suất của tiếng bíp: một đỉnh tại $\qty{1000}{Hz}$ với độ lệch chuẩn $\qty{40}{Hz}$. (c) Phần thực của một bó sóng Gauss của electron với $\Delta x = \qty{1}{nm}$ và bước sóng trung bình $\qty{0.2}{nm}$. (d) Mật độ xác suất của động lượng của nó: một đỉnh với độ lệch chuẩn $\hbar/(2\Delta x)$. Hai cặp hình này tuân theo cùng một quy luật toán học.
:::

Một chiếc điện thoại phát một âm đều $\qty{1000}{Hz}$ cho ta một cao độ rõ ràng. Cắt âm ấy thành một tiếng bíp dài vài mili giây thì cao độ không còn chắc chắn nữa. Tiếng bíp trên @fig:wpk-opening chứa khoảng mười chu kì, và phổ của nó trải ra khoảng 40 Hz về mỗi phía của 1000 Hz. Chỉ một âm vang mãi mãi mới có đúng một tần số.

Chương 11 gán cho mỗi hạt một sóng có bước sóng $h/p$. Một sóng có đúng một bước sóng thì trải khắp không gian, nên một hạt có động lượng chính xác có thể được tìm thấy ở bất cứ đâu. Thế nhưng một electron rời catôt rồi đập vào màn thì phải ở một chỗ nào đó. Sóng của nó phải là một bó sóng, tức là tổng của nhiều sóng có bước sóng trải trong một khoảng, và vì thế động lượng cũng trải trong một khoảng. Chương này hỏi khoảng trải ấy phải lớn đến đâu.

Câu trả lời là hệ thức bất định Heisenberg, $\Delta x\,\Delta p \geq \hbar/2$. Đó chính là quy tắc của tiếng bíp, viết cho sóng vật chất. Chương này suy ra hệ thức từ toán học của sóng và nói rõ hai độ rộng có nghĩa gì. Sau đó chương theo dõi một bó sóng khi nó chuyển động và nhoè ra.

Mục 1 dựng một bó sóng từ các sóng phẳng và tìm tốc độ chuyển động của nó (@sec:wpk-packets). Mục 2 đo độ rộng của bó sóng trong không gian và theo số sóng, rồi chỉ ra rằng tích của chúng có một giá trị nhỏ nhất (@sec:wpk-widths). Mục 3 biến kết quả ấy thành hệ thức Heisenberg cho vị trí và động lượng, rồi áp dụng cho một khe hẹp (@sec:wpk-heisenberg). Mục 4 theo dõi một bó sóng tự do nhoè ra, với một electron và với một hạt bụi (@sec:wpk-spreading). Mục 5 dùng hệ thức để ước lượng kích thước của nguyên tử, còn Mục 6 kiểm tra nó bằng các neutron của Shull. Trong bài thực hành ở Mục 7, một chiếc điện thoại và một bút laser đo cùng sự đánh đổi ấy, và Mục 8 điểm qua sáu quan niệm sai.

## Mục tiêu

- Dựng một bó sóng từ các sóng phẳng $e^{i(kx - \omega t)}$ bằng tích phân Fourier, và viết ra bó sóng Gauss cùng biến đổi Fourier của nó.
- Chỉ ra rằng bó sóng chuyển động với vận tốc nhóm $\mathrm{d}\omega/\mathrm{d}k$, mà với hạt tự do thì đó là tốc độ $p/m$ của hạt. Giải thích vì sao vận tốc pha không có giá trị đo được.
- Tính các độ rộng $\Delta x$ và $\Delta k$ của một bó sóng dưới dạng độ lệch chuẩn, và chỉ ra rằng $\Delta x\,\Delta k \geq 1/2$, với dấu bằng chỉ xảy ra cho bó sóng Gauss.
- Phát biểu $\Delta x\,\Delta p_x \geq \hbar/2$ cùng các điều kiện của nó, và nói rõ hai độ rộng có nghĩa gì.
- Giải thích kính hiển vi Heisenberg như một câu chuyện lịch sử, và ước lượng độ trải của động lượng sau một khe hẹp.
- Tính độ rộng của một bó sóng Gauss tự do ở thời điểm bất kì và thời gian để nó rộng gấp đôi, cho một electron và một hạt bụi.
- Dùng hệ thức để ước lượng kích thước của nguyên tử hiđrô, năng lượng điểm không của một lò xo và độ rộng tự nhiên của một vạch phổ, và nói rõ $\Delta t$ có nghĩa gì trong $\Delta E\,\Delta t \geq \hbar/2$.
- Mô tả phép thử của Shull với neutron và tính độ trải của các hướng sau một khe từ $\Delta\theta = 0{,}886\,\lambda/a$.
- Đo sự đánh đổi giữa hai độ rộng bằng các xung âm và một chùm laser qua khe, rồi khớp kết quả bằng các đường thẳng qua gốc.
- Nhận ra sáu ý nghĩ sai thường gặp về hệ thức bất định và bằng chứng bác bỏ từng ý nghĩ.

## Kiến thức cần có

Từ M2, bạn cần biến đổi Fourier và hệ thức bất định giữa thời gian và tần số (@sec:fou-transform; @sec:fou-bound). Bạn cũng cần vận tốc pha và vận tốc nhóm của một bó sóng (@sec:dsp-phase-group; @sec:dsp-packets). Các độ rộng căn quân phương của F4 giúp ích cho Mục 2 (@sec:ftr-widths). Từ Chương 11, bạn cần các hệ thức de Broglie (@eq:dbw-de-broglie) và quy tắc Born (@law:dbw-born-rule). Hình nhiễu xạ của một khe hẹp lấy từ F4 (@eq:ftr-slit). Phần toán gồm hàm mũ phức, tích phân Gauss (math3:N2, Chương 10) và độ lệch chuẩn (math3:P1, Chương 6). Biến đổi Fourier được trình bày với đầy đủ độ chặt chẽ trong math3:N8, Chương 1.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Một chiếc điện thoại phát một âm trong $\qty{0.01}{s}$. Người nghe có xác định được tần số của nó chính xác tới $\qty{1}{Hz}$ không?
2. Bạn nén bó sóng của một electron vào một vùng hẹp bằng một nửa. Độ trải động lượng của nó thay đổi thế nào?
3. Một bó sóng electron chuyển động trong chân không, không có gì đẩy nó. Độ rộng của nó có giữ nguyên không?
4. Hệ thức bất định có phải sinh ra từ sự vụng về của dụng cụ đo, vốn đẩy hạt đi khi nhìn vào nó, không?
5. Một hạt bụi có nhoè ra giống như một electron không? Nếu có thì nhanh đến đâu?

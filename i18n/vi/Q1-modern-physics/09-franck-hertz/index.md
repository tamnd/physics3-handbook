---
title: Các mức năng lượng nhìn thấy qua va chạm
source: content/Q1-modern-physics/09-franck-hertz/index.md
source_hash: "3d64d601"
translator: agent
reviewed_by: ""
---

::: figure fig:frh-opening {fig=q1-09-opening width=1}
Kurve 3 của Franck và Hertz, đọc từ bài báo năm 1914 của họ [@franck1914]. Dòng điện là độ lệch của điện kế, tính bằng số vạch chia. Các đỉnh là những số đọc cao nhất, còn các mũi tên cho khoảng cách giữa hai đỉnh kề nhau.
:::

Electron bay từ một sợi dây nóng qua hơi thuỷ ngân tới một cực góp. Khi điện áp đẩy chúng tăng lên, dòng điện cũng tăng, cho tới khi gần $\qty{4.8}{V}$ thì nó đột ngột giảm. Dòng điện lại tăng rồi lại giảm gần $\qty{9.6}{V}$, và một lần nữa gần $\qty{14.6}{V}$, @fig:frh-opening. James Franck và Gustav Hertz vẽ đường cong này ở Berlin năm 1914 [@franck1914].

Câu hỏi của chương: vì sao dòng điện cứ sau $\qty{4.9}{V}$ lại giảm, và electron làm gì với các nguyên tử?

Câu trả lời là phép thử thứ hai cho các mức của Bohr, sau các vạch phổ ở Chương 8, và nó không cần đến ánh sáng. Electron nảy khỏi nguyên tử thuỷ ngân giữ gần như toàn bộ năng lượng. Electron có từ $\qty{4.9}{eV}$ trở lên có thể trao cho nguyên tử đúng chừng ấy, và không trao ít hơn. Vậy nguyên tử thuỷ ngân chỉ nhận năng lượng từ va chạm theo từng phần cố định, giống như nó chỉ phát sáng theo từng phần cố định. Lúc đầu Franck và Hertz hiểu $\qty{4.9}{V}$ là năng lượng ion hoá thuỷ ngân. Cuối năm 1914, họ thấy hơi thuỷ ngân phát ánh sáng tử ngoại $\qty{253.6}{nm}$ khi điện áp vượt quá mức ấy [@franck1914b]. Mỗi photon của ánh sáng này mang đúng $\qty{4.9}{eV}$.

Mục 1 so sánh va chạm đàn hồi và va chạm không đàn hồi của electron với một nguyên tử nặng, và định nghĩa quãng đường tự do trung bình (@sec:frh-collisions). Mục 2 dựng ống Franck-Hertz và đọc đường cong dòng điện của nó, từ năm 1914 và từ một ống hiện đại (@sec:frh-experiment). Mục 3 tìm mức năng lượng của thuỷ ngân đứng sau các đỉnh và giải thích vì sao khoảng cách giữa chúng tăng chậm theo bậc (@sec:frh-meaning). Mục 4 chuyển sang neon, nơi các lớp sáng cho thấy va chạm xảy ra ở đâu (@sec:frh-neon). Mục 5 trình bày năng lượng ion hoá của các nguyên tố và so sánh sự kích thích bằng ánh sáng với sự kích thích bằng electron (@sec:frh-ionization). Ở Mục 6, bạn dùng LED để tìm xem những màu nào làm miếng dán dạ quang phát sáng (@sec:frh-sticker-lab).

## Mục tiêu

- Tính phần động năng mà electron trao cho nguyên tử trong va chạm đàn hồi, và ngưỡng của va chạm không đàn hồi.
- Tính quãng đường tự do trung bình của electron trong chất khí từ áp suất, nhiệt độ và tiết diện.
- Mô tả ống Franck-Hertz, và dựa vào động năng của electron giải thích vì sao dòng điện giảm ở những điện áp cách đều.
- Tìm khoảng cách giữa các đỉnh, kèm độ bất định, từ đường cong năm 1914 và từ một đường cong hiện đại.
- Liên hệ khoảng cách ấy với các mức của thuỷ ngân và với vạch $\qty{253.7}{nm}$.
- Giải thích vì sao khoảng cách tăng theo bậc của đỉnh, và tìm quãng đường tự do trung bình từ mức tăng ấy.
- Tìm năng lượng của các mức neon mà va chạm đạt tới, từ các cực đại dòng điện và các lớp sáng.
- Giải thích mẫu hình của năng lượng ion hoá thứ nhất bằng các lớp electron, và tìm điện tích hiệu dụng của electron ngoài cùng.
- Phân biệt sự kích thích bằng ánh sáng với sự kích thích bằng electron, và dùng LED tìm năng lượng photon ngưỡng của miếng dán dạ quang.

## Kiến thức cần có

Từ M1, bạn cần va chạm đàn hồi một chiều (@sec:collisions-in-1d) và hệ quy chiếu khối tâm (@sec:centre-of-mass-frame). Từ Chương 2, bạn cần electronvôn (@sec:fst-units), và từ Chương 4, năng lượng của photon (@eq:pho-photon-energy) cùng hiệu điện thế tiếp xúc (@eq:pho-contact). Từ Chương 6, bạn cần tiết diện (@sec:rth-cross-section), và từ Chương 8, các mức năng lượng của nguyên tử (@sec:bhr-bohr-model). Phần toán là hàm mũ và phép khớp đường thẳng (math3:P1, Chương 6; math3:P2, Chương 10).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời. Bạn sẽ kiểm tra chúng trong chương.

1. Một quả bóng nảy khỏi bức tường đứng yên và giữ nguyên tốc độ. Electron nảy khỏi nguyên tử thuỷ ngân có giữ nguyên tốc độ không?
2. Một electron có $\qty{4.0}{eV}$ va vào các nguyên tử thuỷ ngân, mà mức kích thích thấp nhất cần $\qty{4.67}{eV}$. Nó có thể để lại $\qty{2}{eV}$ trong một nguyên tử không?
3. Dòng điện giảm đúng tại $\qty{4.9}{V}$, $\qty{9.8}{V}$ và $\qty{14.7}{V}$, hay cả đường cong có thể bị dịch đi?
4. Nếu bạn nung ống cho hơi đặc hơn, các đỉnh sẽ sít lại hay giãn ra?
5. Một miếng dán dạ quang phát sáng xanh lục. Ánh sáng đỏ có nạp được nó không, nếu đủ mạnh?

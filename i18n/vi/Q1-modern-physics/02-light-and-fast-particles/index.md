---
title: Năng lượng và động lượng của ánh sáng và của các hạt nhanh
source: content/Q1-modern-physics/02-light-and-fast-particles/index.md
source_hash: "24def02c"
translator: agent
reviewed_by: ""
---

::: figure fig:fst-opening {fig=q1-02-opening width=1}
Ống đo thời gian bay của Bertozzi, năm 1964, đúng tỉ lệ theo chiều dài. Một chùm electron ngắn từ máy gia tốc đi qua bộ thu thứ nhất và dừng lại trong một đĩa nhôm ở xa hơn $\qty{8.4}{m}$, và dao động kí cho thấy thời gian giữa hai xung. Bên dưới: vị trí của một electron $\qty{15}{MeV}$ sau bộ thu thứ nhất $\qty{2.0e-8}{s}$, theo công thức của Newton và theo phép đo.
:::

Năm 1964 William Bertozzi cho các electron bay dọc một ống chân không dài $\qty{8.4}{m}$ và đo thời gian bay của chúng [@bertozzi1964]. Ông cho các electron động năng ngày càng lớn, từ $\qty{0.5}{MeV}$ đến $\qty{15}{MeV}$, gấp ba mươi lần. Theo công thức $K = \frac{1}{2}mv^2$ của M1, tốc độ phải tăng $\sqrt{30} = 5{,}5$ lần. Nó chỉ tăng 15 phần trăm. Ở $\qty{15}{MeV}$ các electron đi hết ống trong $\qty{2.80e-8}{s}$, bằng thời gian ánh sáng đi hết ống.

Câu hỏi của chương này đến từ phép đo đó. Một electron $\qty{15}{MeV}$ chỉ chậm hơn ánh sáng khoảng 0,05 phần trăm. Nếu năng lượng không đi vào tốc độ thì nó đi đâu?

Câu trả lời là năng lượng và động lượng của vật nhanh không phải là $\frac{1}{2}mv^2$ và $mv$. Chúng tăng không giới hạn khi tốc độ tiến gần $c$, còn tốc độ thì không bao giờ đạt đến $c$. Cũng những công thức đó cho ánh sáng, vốn không có khối lượng, một năng lượng và một động lượng với $E = pc$. Phần còn lại của cuốn sách dùng các công thức này ở mọi chương. Chương 4 dùng chúng cho photon, Chương 5 cho tia X và tán xạ Compton, và Chương 6 cho năng lượng của hạt nhân.

Chương mở đầu với ánh sáng, thứ mang động lượng, và với những phép đo đầu tiên về lực đẩy của nó (@sec:fst-momentum-of-light). Thí nghiệm của Bertozzi cho thấy tốc độ của electron có giới hạn (@sec:fst-speed-limit). Động lượng và năng lượng của thuyết tương đối giải thích số liệu, và cái hộp của Einstein cho thấy năng lượng có khối lượng (@sec:fst-momentum-energy). Một hệ thức duy nhất nối năng lượng, động lượng và khối lượng, và khi khối lượng bằng không nó lại cho động lượng của ánh sáng (@sec:fst-energy-momentum). Các đơn vị của vật lí hạt, electronvôn và các đơn vị họ hàng, giúp các con số dễ dùng (@sec:fst-units). Trong bài thực hành số liệu, bạn làm khớp năm lần chạy của Bertozzi (@sec:fst-bertozzi-lab). Chương kết thúc với sáu ý tưởng sai thường gặp về hạt nhanh và ánh sáng (@sec:fst-misconceptions).

## Mục tiêu

- Chứng tỏ từ E1 rằng xung ánh sáng có năng lượng $E$ mang động lượng $E/c$. Tính lực của ánh sáng lên mặt đen và lên gương.
- Đọc số liệu của Bertozzi và chứng tỏ rằng $K = \frac{1}{2}mv^2$ thất bại khi $v$ tiến gần đến $c$.
- Dùng $p = \gamma mv$, $E = \gamma mc^2$ và $K = (\gamma - 1)mc^2$ cùng các điều kiện của chúng, và nói cuốn R1 bổ sung điều gì.
- Dùng $E^2 = (pc)^2 + (mc^2)^2$ để đi từ năng lượng sang động lượng và ngược lại, và $E = pc$ cho ánh sáng.
- Làm việc với eV, MeV và MeV/$c$, và quyết định từ $K/(mc^2)$ khi nào các công thức của thuyết tương đối là cần thiết.

## Kiến thức cần có

Bạn cần từ M1 Cơ học: động lượng, động năng và định lí động năng (@thm:work-energy), và cái nhìn đầu tiên về các electron nhanh (@sec:fast-electrons). Bạn cần từ E1 Điện học và từ học: electronvôn (@eq:pot-electronvolt), động lượng và áp suất của một sóng điện từ (@sec:emw-momentum). Bài kiểm tra "Bạn đã sẵn sàng chưa?" ở phần đầu sách (@sec:q1-are-you-ready) kiểm tra những điều này. Phần toán là đạo hàm của một luỹ thừa và chuỗi Taylor (math3:N1, Chương 9).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn kiểm tra chúng trong chương.

1. Một gương $\qty{1}{m^2}$ hướng về phía Mặt Trời. Lực đẩy của ánh sáng Mặt Trời lên nó cỡ trọng lượng của một chiếc ô tô, của một quả táo, hay của một hạt cát?
2. Một electron có động năng $\qty{1}{MeV}$. Công thức $K = \frac{1}{2}mv^2$ cho một tốc độ. Hãy cho biết tốc độ đó nhỏ hơn $c$, khoảng bằng $c$, hay lớn hơn $c$.
3. Một lực đẩy electron trong thời gian dài, luôn theo hướng chuyển động của nó. Hãy cho biết tốc độ có tăng không giới hạn hay không.
4. Ánh sáng không có khối lượng. Hãy cho biết nó có thể đẩy một vật hay không.

---
title: Sóng chạy và năng lượng
source: content/M2-oscillations-and-waves/07-travelling-waves/index.md
source_hash: "53629349"
translator: agent:m1ch10
reviewed_by: ""
---

::: figure fig:trw-opening {fig=m2-07-opening width=1}
Một xung trên một sợi dây thừng nhẹ tới một nút buộc, nơi một lò xo mềm nặng bắt đầu, trong sáu khung hình, với thời gian tăng dần từ trên xuống. Hãy theo xung đi vào nút buộc, rồi hãy theo hai xung rời khỏi nó. Các khung hình được tính từ mô hình của chương này; chúng không phải là một video.
:::

Hãy buộc một sợi dây thừng nhẹ vào đầu của một lò xo mềm dài, kéo căng cả hai trên một sàn nhẵn, và gửi một xung dọc theo sợi dây thừng. @fig:trw-opening cho thấy điều xảy ra ở nút buộc. Một phần của xung đi tiếp vào lò xo, nhỏ hơn và chậm hơn. Một phần của nó quay lại dọc theo sợi dây thừng, và nó quay lại bị lộn ngược. Nút buộc không phải là một bức tường, và lò xo không giữ sợi dây thừng đứng yên, vậy mà xung trên sợi dây thừng quay lại như thể đã gặp một vật cứng.

Chương 6 đã thấy rằng một xung trên một sợi dây lí tưởng giữ nguyên hình dạng và tốc độ của nó. Chương đó không hỏi xung mang theo cái gì, hay điều gì xảy ra ở nơi sợi dây thay đổi. Chương này trả lời cả hai câu hỏi. Một sóng mang năng lượng, và ta tìm xem có bao nhiêu năng lượng trên mỗi mét dây và năng lượng đó chảy qua một điểm nhanh thế nào. Dòng năng lượng này quyết định bàn tay phải tác dụng một lực bao nhiêu để tạo ra sóng. Tỉ số của lực này với vận tốc của bàn tay là trở kháng của sợi dây, một con số tính được từ lực căng và mật độ khối lượng dài.

Trở kháng quyết định điều xảy ra ở một chỗ nối. Hai sợi dây có cùng trở kháng cho sóng đi qua mà không có tiếng vọng, ngay cả khi tốc độ sóng trên chúng khác nhau. Nếu hai trở kháng khác nhau, một phần của mỗi sóng quay lại. Quy tắc đó cũng giải thích vì sao bác sĩ bôi gel lên da trước khi siêu âm, vì sao đầu một chiếc kèn trumpet loe ra thành một cái loa, và làm thế nào một lớp mỏng có thể ngăn sự phản xạ. Trong bài thực hành, bạn gửi các xung qua chỗ nối của hai sợi dây thừng và đo độ lớn của xung phản xạ và xung truyền qua.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm động năng và thế năng trên một đơn vị dài của một sóng trên một sợi dây, và chứng tỏ rằng chúng bằng nhau trong một sóng chạy;
- tìm công suất mà một sóng mang theo, $\tfrac12\mu v\omega^2A^2$ với một sóng điều hòa, và cường độ của một sóng trong không gian;
- định nghĩa trở kháng cơ học $Z = \sqrt{F_\mathrm{T}\mu}$, và dùng nó để tìm lực tạo ra một sóng;
- suy ra hệ số phản xạ và hệ số truyền qua ở chỗ nối của hai sợi dây, và kiểm tra rằng năng lượng được bảo toàn;
- giải thích vì sao một sự thay đổi từ từ, một lớp dày một phần tư bước sóng và một lớp gel làm giảm sự phản xạ;
- đo sự phản xạ của một xung ở chỗ nối của hai sợi dây thừng, và so sánh nó với các trở kháng.

## Bạn đã sẵn sàng chưa?

Chương này dùng các sóng điều hòa và tốc độ truyền sóng của Chương 6, năng lượng của một vật dao động của Chương 1, bộ giảm chấn của Chương 2, và công suất từ M1. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:trw-ready
1. Với $y = A\cos(\omega t - kx)$, tìm $\partial y/\partial t$ và $\partial y/\partial x$, và chứng tỏ rằng $\partial y/\partial t = -v\,\partial y/\partial x$ với $v = \omega/k$. (@sec:weq-harmonic)
2. Một sợi dây thừng \qty{0.20}{kg/m} được kéo với lực \qty{40}{N}. Tìm tốc độ của sóng trên nó. (@eq:weq-speed)
3. Một lực \qty{2.0}{N} đẩy một xe đẩy chuyển động với tốc độ \qty{3.0}{m/s} theo hướng của lực. Lực thực hiện công với tốc độ bao nhiêu? (Chương 6 của M1, @eq:power-force-velocity)
4. Một vật dao động có năng lượng $E = \tfrac12 kA^2$. Giá trị trung bình của động năng của nó trong một chu kì là bao nhiêu? (@eq:sho-mean-energy)
5. Một bộ giảm chấn với $b = \qty{0.50}{kg/s}$ chuyển động với tốc độ \qty{0.20}{m/s}. Tìm lực mà nó tác dụng và công suất mà nó biến thành nhiệt. (@eq:dmp-linear-drag)
:::

## Dự đoán

::: figure fig:trw-predict {fig=m2-07-predict width=1}
(a) Một xung trên một sợi dây thừng nặng chuyển động về phía một nút buộc, nơi một sợi dây nhẹ bắt đầu. (b) Một xung trên một sợi dây chuyển động về phía một đầu được buộc vào một vòng nhẹ trượt trên một cột nhẵn.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho hai câu hỏi của @fig:trw-predict. Trong (a), có một xung quay lại từ nút buộc không? Nếu có, nó vẫn hướng lên hay lộn ngược? Xung đi tiếp vào sợi dây nhẹ nhỏ hơn hay lớn hơn xung đi tới? Trong (b), vòng có thể trượt tự do, nên không có gì giữ đầu dây. Cái gì quay lại từ nó? @sec:trw-reflection trả lời cả hai câu hỏi.

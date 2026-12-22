---
title: Phương trình sóng
source: content/M2-oscillations-and-waves/06-wave-equation/index.md
source_hash: "bcf48259"
translator: agent:m1ch10
reviewed_by: ""
---

::: figure fig:weq-opening {fig=m2-06-opening width=0.75}
Một xung trên một lò xo mềm dài nằm căng trên một sàn nhẵn, nhìn từ trên xuống trong tám khung hình cách nhau \qty{0.05}{s}. Hãy theo chỗ nhô từ khung này sang khung kia, rồi hãy theo vòng được đánh dấu. Các khung hình được tính từ mô hình của chương này; chúng không phải là một video.
:::

Hãy kéo căng một lò xo mềm dài trên một sàn nhẵn, và giật nhanh một đầu của nó sang bên. Một chỗ nhô chạy dọc theo lò xo tới đầu kia. @fig:weq-opening cho thấy nó trong tám khung hình. Hãy nhìn hai điều. Chỗ nhô đi cùng một quãng từ khung này sang khung sau, nên nó có tốc độ không đổi. Nó cũng giữ nguyên hình dạng. Bây giờ hãy nhìn vòng được đánh dấu. Vòng đó chuyển động sang bên rồi trở về, nhưng nó không đi theo chỗ nhô. Cái chuyển động dọc theo lò xo là một hình dạng, không phải các vòng.

Chương 5 đã tìm các mode của một chuỗi hạt nối với nhau bằng các lò xo. Một lò xo thật, một sợi dây thừng hay một dây đàn guitar không phải là vài hạt mà là rất nhiều hạt, gần nhau tới mức ta không thấy được chúng. Chương này hỏi điều gì xảy ra với các phương trình của chuỗi khi số hạt trở nên vô hạn. Câu trả lời là một phương trình cho độ dịch chuyển $y(x, t)$ của mọi điểm của dây tại mọi thời điểm: phương trình sóng. Phương trình này chứa tốc độ của chỗ nhô, và hai số quyết định tốc độ đó: lực căng và mật độ khối lượng dài.

Phương trình sóng là phương trình đầu tiên trong sách này có hai biến độc lập, vị trí $x$ và thời gian $t$. Các nghiệm của nó là những hình dạng chuyển động với cùng một tốc độ sang trái và sang phải. d'Alembert đã tìm ra chúng vào năm 1747. Từ chúng ta có chuyển động của một dây bị gảy, các sóng điều hòa mà phần còn lại của tập sách dùng, và quy tắc rằng hai sóng đi xuyên qua nhau mà không thay đổi. Chương kết thúc ở nơi phương trình không còn đúng nữa, với một cú gảy mạnh và tiếng nổ của một cái roi. Trong bài thực hành, bạn đo tốc độ của một xung trên một sợi dây thừng với năm lực căng.

## Mục tiêu

Sau chương này, bạn có thể:

- lấy giới hạn liên tục của một chuỗi hạt, và suy ra phương trình sóng của một sợi dây từ định luật 2 Newton cho một đoạn nhỏ;
- tìm tốc độ truyền sóng $v = \sqrt{F_\mathrm{T}/\mu}$ của một sợi dây, và tốc độ của một sóng dọc trên một lò xo và trong một thanh;
- giải phương trình sóng bằng phương pháp d'Alembert, và vẽ chuyển động của một sợi dây từ hình dạng và vận tốc của nó tại một thời điểm;
- mô tả một sóng điều hòa bằng biên độ, số sóng và tần số góc của nó, và dùng $\omega = vk$;
- cộng hai sóng, và nói khi nào phương trình sóng tuyến tính không còn đúng;
- đo tốc độ của một xung trên một sợi dây thừng với vài lực căng, và tìm mật độ khối lượng dài từ đường khớp.

## Bạn đã sẵn sàng chưa?

Chương này dùng sai phân bậc hai của Chương 1 của M1, lực căng của Chương 4 của M1, chuỗi hạt của Chương 5, và đạo hàm riêng. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:weq-ready
1. Tìm $\partial f/\partial x$, $\partial f/\partial t$, $\partial^2 f/\partial x^2$ và $\partial^2 f/\partial t^2$ với $f(x, t) = \sin(x - 3t)$. (math3:N2)
2. Ba hạt nằm ở các độ cao $y_1 = \qty{2.0}{mm}$, $y_2 = \qty{5.0}{mm}$ và $y_3 = \qty{6.0}{mm}$. Tìm sai phân bậc hai $y_3 - 2y_2 + y_1$. Hạt giữa nằm phía trên hay phía dưới đường thẳng qua hai hạt ngoài? (Chương 1 của M1, @eq:second-difference)
3. Một sợi dây thừng treo trên một cái móc và giữ đứng yên một cái túi \qty{2.0}{kg}. Khối lượng của dây nhỏ. Tìm lực căng trong dây. (Chương 4 của M1, @mod:ideal-rope)
4. Viết chuỗi Taylor của $y(x + a)$ theo các lũy thừa của $a$, tới số hạng chứa $a^3$. (math3:N1)
5. Tìm $\sin 0{,}10$ và so sánh nó với $0{,}10$ và với $\tan 0{,}10$. (math3:N1)
:::

## Dự đoán

::: figure fig:weq-predict {fig=m2-06-predict width=1}
(a) Một xung cao và một xung thấp có cùng bề rộng trên một sợi dây thừng, cả hai được gửi về phía bức tường cùng một lúc. (b) Đầu của cùng sợi dây đó được đưa lên xuống một lần, chậm rồi nhanh.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho hai câu hỏi của @fig:weq-predict. Trong (a), xung nào tới bức tường trước, xung cao hay xung thấp, hay chúng tới cùng lúc? Trong (b), lần rung chậm tạo ra một xung rộng và lần rung nhanh tạo ra một xung hẹp. Xung nào nhanh hơn? Rồi hãy nói bạn nghĩ tốc độ của một xung phụ thuộc vào điều gì. @sec:weq-string trả lời câu hỏi thứ nhất, và @sec:weq-dalembert trả lời câu hỏi thứ hai.

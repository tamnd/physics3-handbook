---
title: Định luật 2 Newton
source: content/S14-motion-and-newtons-laws/07-newtons-second-law/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:snd-opening {fig=s14-07-opening width=1}
Một học sinh kéo một xe đẩy đồ chơi bằng một sợi dây chun và giữ cho độ dãn của dây chun không đổi. Một điện thoại đặt trong một cái hộp trên xe đẩy ghi lại gia tốc của xe đẩy. Hãy nhìn đồ thị trên màn hình điện thoại: nó nằm ngang chừng nào độ dãn còn không đổi.
:::

Hãy buộc một sợi dây chun vào một xe đẩy đồ chơi và kéo nó dọc theo sàn nhà. Hãy giữ cho dây chun dãn tới cùng một chiều dài, để lực kéo không đổi. Bạn sớm thấy rằng bạn không thể đi bộ bên cạnh xe đẩy với một nhịp đều. Để giữ độ dãn, bạn phải đi ngày càng nhanh hơn, @fig:snd-opening. Một điện thoại đặt trong một cái hộp trên xe đẩy ghi lại gia tốc của xe đẩy, và đồ thị của nó nằm ngang chừng nào độ dãn còn không đổi.

Định luật 1 Newton của Chương 6 cho biết một vật làm gì khi hợp lực tác dụng lên nó bằng không: vận tốc của nó giữ nguyên. Ở đây hợp lực khác không, và vận tốc tăng lên. Câu hỏi của chương này là: một xe đẩy đáp lại một lực kéo như thế nào? Chương này đo sự đáp lại đó trong một thí nghiệm trên lớp, với một xe đẩy và một cảm biến lực. Chương thấy rằng gia tốc tăng theo lực kéo và giảm theo khối lượng. Từ đó có định luật 2 Newton, đơn vị của lực và một ý nghĩa của khối lượng. Sau đó chương dùng định luật theo một phương pháp cố định và theo dõi một lực thay đổi. Cuối chương, bạn kéo một xe đẩy bằng một sợi dây chun và đo gia tốc của nó bằng một điện thoại.

::: note {for=teachers}
Mục tiêu: hợp lực quyết định gia tốc, không phải vận tốc. Những ý mà học sinh mang tới: chuyển động cần một lực theo hướng của nó, và nhiều học sinh vẫn giữ ý này sau một khóa học đầu tiên [@clement1982]. Nhiều em cũng chờ đợi rằng một lực kéo đều cho một vận tốc đều. Cách giúp: trước thí nghiệm trên lớp của @sec:snd-pull-and-response, hãy cho mỗi học sinh phác họa đồ thị vận tốc - thời gian của một xe đẩy dưới một lực kéo đều. Đường thẳng dốc của số liệu làm nhiều em ngạc nhiên. Hãy làm nó như một thí nghiệm biểu diễn tương tác, như ở Chương 6 [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm từ số liệu rằng gia tốc của một vật tỉ lệ thuận với hợp lực khi khối lượng không đổi, và tỉ lệ nghịch với khối lượng khi hợp lực không đổi;
- phát biểu định luật 2 Newton cùng với các điều kiện của nó, và dùng nó cho độ lớn và hướng của gia tốc;
- định nghĩa niutơn từ định luật, và kiểm tra đơn vị của một phương trình;
- coi khối lượng là số đo của quán tính, và tìm một khối lượng từ một lực đã biết và một gia tốc đo được;
- giải một bài toán bằng định luật 2 Newton theo một phương pháp cố định: một vật, các lực tác dụng lên nó, một trục, tổng, lời giải;
- đọc một đồ thị lực theo thời gian và đồ thị gia tốc theo thời gian mà nó cho.

## Bạn đã sẵn sàng chưa?

Chương này dùng gia tốc của Chương 3 và hợp lực của Chương 6. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:snd-ready
1. Một xe đẩy tăng tốc từ trạng thái đứng yên tới \qty{1.2}{m/s} trong \qty{2.0}{s}. Tìm gia tốc của nó. (@sec:acc-changing-velocity)
2. Đồ thị vận tốc - thời gian của một xe đẩy là một đường thẳng từ 0 tại $t = 0$ tới \qty{0.90}{m/s} tại $t = \qty{3.0}{s}$. Đường thẳng này cho bạn biết gì về gia tốc? Tìm giá trị của nó. (@sec:acc-velocity-graphs)
3. Một ô tô xuất phát từ trạng thái đứng yên với một gia tốc không đổi \qty{2.0}{m/s^2}. Tìm vận tốc của nó sau \qty{5.0}{s}. (@sec:acc-equations)
4. Một cái hộp có một lực \qty{12}{N} hướng sang phải và một lực \qty{5}{N} hướng sang trái tác dụng lên nó. Tìm hợp lực tác dụng lên cái hộp. (@sec:inr-force)
5. Một cái đĩa trượt trên mặt băng nhẵn, và hợp lực tác dụng lên nó bằng không. Điều gì xảy ra với vận tốc của nó? Câu trả lời của bạn đúng với điều kiện nào về hệ quy chiếu? (@sec:inr-inertia, @sec:inr-frames)
:::

## Dự đoán

Một lực kéo đều của một sợi dây chun làm một xe đẩy tăng tốc, @fig:snd-predict (a). Bây giờ hãy kéo cùng xe đẩy đó bằng hai sợi dây chun giống nhau đặt cạnh nhau, mỗi sợi dãn xa như trước (b). Sau đó hãy kéo hai xe đẩy giống nhau, xe này chồng lên xe kia, bằng một sợi dây chun (c). Ở (b) và ở (c), gia tốc tăng gấp đôi, giảm một nửa hay giữ nguyên? Hãy phác họa đồ thị vận tốc - thời gian của mỗi trường hợp trên cùng một hệ trục, và viết một lí do cho mỗi trường hợp. @sec:snd-pull-and-response cho câu trả lời.

::: figure fig:snd-predict {fig=s14-07-predict width=0.9}
(a) Một sợi dây chun kéo một xe đẩy. (b) Hai sợi dây chun giống nhau, mỗi sợi có cùng độ dãn như ở (a), kéo cùng xe đẩy đó. (c) Một sợi dây chun kéo hai xe đẩy giống nhau, xe này chồng lên xe kia. Gia tốc ở (b) và ở (c) so với gia tốc ở (a) như thế nào?
:::

---
title: Phép biến đổi Fourier
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/index.md
source_hash: "7e5e4076"
translator: agent
reviewed_by: ""
---

Dán một sợi tóc ngang qua chùm tia của một bút laser đỏ và nhìn lên bức tường cách đó hai hoặc ba mét. Vết sáng của chùm tia vẫn còn đó, nhưng ở hai bên nó, theo phương vuông góc với sợi tóc, trải ra một hàng vết sáng và vết tối (@fig:ftr-opening). Các vết tối cách đều nhau, cách nhau khoảng hai xentimét với một sợi tóc \qty{80}{\mu m}, và một sợi tóc mảnh hơn đẩy chúng ra xa nhau hơn. Hàng vết này là hình ảnh của một tổng các sóng. Mỗi dải của chùm tia bên cạnh sợi tóc gửi sóng riêng của nó tới bức tường, và tại mỗi điểm của bức tường các sóng cộng lại với các pha do nơi xuất phát của chúng quyết định. Tổng làm việc này là một biến đổi Fourier, công cụ của chương này: ánh sáng trên bức tường ở xa là biến đổi của ánh sáng mà sợi tóc để lại trong chùm tia. Cách đọc hình ảnh này được gọi là **nhiễu xạ như một phép biến đổi**.

::: figure fig:ftr-opening {fig=f4-03-opening width=1}
(a) Một bút laser đỏ, một sợi tóc ngang qua chùm tia của nó, và bức tường ở khoảng cách $L = \qty{2.5}{m}$, với một hàng vết sáng theo phương vuông góc với sợi tóc. (b) Ánh sáng trên bức tường tính cho một dải có bề rộng $d = \qty{80}{\mu m}$ trong ánh sáng có bước sóng $\lambda = \qty{650}{nm}$, tính theo phần của ánh sáng tại tâm, theo vị trí $y$ trên bức tường. Các vết tối (các chấm) nằm ở các bước $\lambda L/d = \qty{20.3}{mm}$ ở hai bên tâm. Một sợi tóc có cùng bề rộng cho cùng hàng vết đó ở xa tâm, nơi chính chùm tia thêm vào vết sáng của nó.
:::

Cũng phép biến đổi đó biến một âm thanh thành phổ của nó, một xung ánh sáng thành các màu của nó, và sự phân rã của một nguyên tử thành bề rộng vạch của nó. F3, Chương 14 đã tách một tín hiệu tuần hoàn thành các họa âm của nó, các vạch của một chuỗi tại các bội nguyên của một tần số. Một xung không tuần hoàn: nó xảy ra một lần. Phổ của nó không phải là một tập các vạch mà là một hàm trơn của tần số, và chuỗi trở thành một tích phân. Tích phân đó, phép biến đổi Fourier (math3:N8), giữ các tính chất của chuỗi và thêm một tính chất nữa: xung càng ngắn, phổ của nó càng rộng, và tích của hai bề rộng không thể nhỏ hơn một nửa.

Chương này trước hết dựng phép biến đổi từ chuỗi của một xung lặp lại ngày càng thưa (@sec:ftr-series-to-transform). Sau đó nó tính biến đổi của xung chữ nhật, hàm Gauss và hàm mũ tắt dần, và đọc bề rộng của một vạch phổ như thời gian sống của trạng thái phát ra nó (@sec:ftr-pulses). Tiếp theo là các quy tắc của phép biến đổi: một phép dịch, một phép giãn, một đạo hàm và một tích làm gì, và đồng nhất thức Parseval cho năng lượng (@sec:ftr-rules). Với chúng, quy tắc độ rộng $\Delta t\,\Delta\omega \ge 1/2$ chỉ chiếm một trang và cố định băng thông của một xung mười femtô giây (@sec:ftr-widths). Nửa sau của chương tính hình nhiễu xạ của một khe, của một sợi tóc và của hai khe như các biến đổi, lấy mẫu một tín hiệu và tính biến đổi rời rạc của nó, và đo bề rộng của một sợi tóc trên một bức tường.

Math 3.0 cho các chứng minh. Phép biến đổi, nghịch đảo của nó, định lí Plancherel và tích chập có trong math3:N8, và tích phân Gauss trong math3:N2. Ở đây mỗi tính chất đi kèm một xung minh họa nó, và mỗi phương pháp kết thúc bằng một con số mà bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- đi từ chuỗi Fourier của một tín hiệu tuần hoàn đến biến đổi Fourier của một xung, và dùng phép biến đổi và nghịch đảo của nó với quy ước của cuốn sách này;
- tính biến đổi của xung chữ nhật, hàm Gauss và hàm mũ tắt dần, và đọc một vạch phổ như biến đổi của một sự phân rã;
- dùng các quy tắc dịch, co giãn, đạo hàm, tích chập và Parseval;
- phát biểu và dùng quy tắc độ rộng $\Delta t\,\Delta\omega \ge 1/2$, với dấu bằng cho hàm Gauss;
- tính một hình nhiễu xạ trường xa như biến đổi của một lỗ mở;
- lấy mẫu một tín hiệu, tính biến đổi rời rạc của nó mà không bị chồng phổ, và đo bề rộng của một sợi tóc từ hình nhiễu xạ của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng hàm mũ phức của F3, Chương 1, các tích phân của F3, Chương 3, chuỗi Fourier của F3, Chương 14, và các thặng dư của Chương 2. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:ftr-ready
1. Viết $\cos\omega_0 t$ thành tổng của hai hàm mũ phức. (F3, Chương 1, Số phức)
2. Tính $\int_{-a}^{a} e^{-i\omega t}\,\mathrm{d}t$ với $\omega \ne 0$, và viết kết quả bằng một hàm sin. (F3, Chương 3, Tích phân)
3. Một sóng vuông có chu kì \qty{4.0}{ms} có các họa âm ở những tần số nào? Khoảng cách giữa các vạch của nó là bao nhiêu? (F3, Chương 14, Chuỗi Fourier)
4. Tính $\int_0^\infty e^{-\gamma t}e^{-i\omega t}\,\mathrm{d}t$ với $\gamma > 0$. (F3, Chương 3, Tích phân)
5. Dùng @eq:ctr-cos-integral để tính $\int_{-\infty}^{\infty}\cos(2x)/(1 + x^2)\,\mathrm{d}x$. (Chương 2, Tích phân thực bằng thặng dư)
:::

## Dự đoán

::: figure fig:ftr-predict {fig=f4-03-predict width=0.8}
Hai đoạn âm có tần số \qty{1.0}{kHz}, cùng độ cao: (a) một đoạn kéo dài \qty{2.0}{ms}, hai chu kì; (b) một đoạn kéo dài \qty{20}{ms}, hai mươi chu kì.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:ftr-predict. Mỗi đoạn âm là một hàm sin \qty{1.0}{kHz} được bật lên rồi tắt đi. Mỗi đoạn có chỉ chứa tần số \qty{1.0}{kHz} không? Nếu không, đoạn nào chứa dải tần số rộng hơn quanh \qty{1.0}{kHz}, và mỗi dải rộng khoảng bao nhiêu? @exr:ftr-predict-check trả lời cả hai câu hỏi.

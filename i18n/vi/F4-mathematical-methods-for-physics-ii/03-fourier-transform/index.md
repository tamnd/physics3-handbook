---
title: Phép biến đổi Fourier
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/index.md
source_hash: "5f4fec0e"
translator: agent
reviewed_by: ""
---

Dán sợi tóc ngang qua chùm tia của bút laser đỏ rồi nhìn lên bức tường cách đó hai hoặc ba mét. Vết sáng của chùm tia vẫn còn đó. Nhưng ở hai bên vết sáng, theo phương vuông góc với sợi tóc, hiện ra hàng vết sáng và vết tối xen kẽ (@fig:ftr-opening). Các vết tối cách đều nhau, khoảng hai xentimét với sợi tóc \qty{80}{\mu m}, và tóc càng mảnh thì chúng càng xa nhau. Hàng vết này là hình ảnh của tổng các sóng. Mỗi dải của chùm tia nằm cạnh sợi tóc gửi sóng riêng tới bức tường. Tại mỗi điểm trên tường, các sóng này cộng lại với pha tùy theo nơi chúng xuất phát. Phép cộng đó là biến đổi Fourier, công cụ của chương này. Ánh sáng trên bức tường ở xa là biến đổi của ánh sáng mà sợi tóc để lại trong chùm tia. Cách đọc hình ảnh này được gọi là **nhiễu xạ như một phép biến đổi**.

::: figure fig:ftr-opening {fig=f4-03-opening width=1}
(a) Bút laser đỏ, sợi tóc ngang qua chùm tia, và bức tường ở khoảng cách $L = \qty{2.5}{m}$, với hàng vết sáng theo phương vuông góc với sợi tóc. (b) Ánh sáng trên bức tường tính cho dải có bề rộng $d = \qty{80}{\mu m}$ trong ánh sáng có bước sóng $\lambda = \qty{650}{nm}$, tính theo phần của ánh sáng tại tâm, theo vị trí $y$ trên bức tường. Các vết tối (các chấm) nằm ở các bước $\lambda L/d = \qty{20.3}{mm}$ ở hai bên tâm. Sợi tóc có cùng bề rộng cho cùng hàng vết đó ở xa tâm; tại tâm, chính chùm tia góp thêm vết sáng của nó.
:::

Cũng phép biến đổi ấy biến âm thanh thành phổ và biến xung ánh sáng thành các màu. Nó biến sự phân rã của nguyên tử thành bề rộng của vạch phổ. F3, Chương 14 đã tách tín hiệu tuần hoàn thành các họa âm. Đó là các vạch của chuỗi, nằm tại các bội nguyên của một tần số. Xung thì không tuần hoàn: nó chỉ xảy ra một lần. Phổ của xung không phải là tập các vạch mà là hàm trơn của tần số, và chuỗi trở thành tích phân. Tích phân đó, phép biến đổi Fourier (math3:N8), giữ các tính chất của chuỗi và thêm một tính chất nữa. Xung càng ngắn thì phổ càng rộng, và tích của hai bề rộng không thể nhỏ hơn một nửa.

Trước hết, chương dựng phép biến đổi từ chuỗi của xung lặp lại ngày càng thưa (@sec:ftr-series-to-transform). Sau đó chương tính biến đổi của xung chữ nhật, hàm Gauss và hàm mũ tắt dần. Từ đó, bề rộng của vạch phổ cho biết thời gian sống của trạng thái phát ra vạch (@sec:ftr-pulses). Tiếp theo là các quy tắc: dịch, giãn, lấy đạo hàm và nhân hai hàm làm gì với biến đổi (@sec:ftr-rules). Mục đó cũng có đồng nhất thức Parseval cho năng lượng. Nhờ chúng, quy tắc độ rộng $\Delta t\,\Delta\omega \ge 1/2$ được chứng minh trong một trang. Quy tắc này cố định băng thông của xung mười femtô giây (@sec:ftr-widths). Nửa sau của chương tính hình nhiễu xạ của khe, của sợi tóc và của hai khe như các biến đổi. Sau đó chương lấy mẫu tín hiệu, tính biến đổi rời rạc của tín hiệu, và đo bề rộng sợi tóc trên bức tường.

Math 3.0 cho các chứng minh. Phép biến đổi và phép nghịch đảo, định lí Plancherel và tích chập có trong math3:N8, còn tích phân Gauss có trong math3:N2. Ở đây mỗi tính chất đi kèm một xung minh họa, còn mỗi phương pháp kết thúc bằng con số bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- đi từ chuỗi Fourier của tín hiệu tuần hoàn đến biến đổi của xung, rồi dùng biến đổi và nghịch đảo của sách này;
- tính biến đổi của xung chữ nhật, hàm Gauss, hàm mũ tắt dần, và hiểu vạch phổ như biến đổi của sự phân rã;
- dùng các quy tắc dịch, co giãn, đạo hàm, tích chập và Parseval;
- phát biểu và dùng quy tắc độ rộng $\Delta t\,\Delta\omega \ge 1/2$, với dấu bằng cho hàm Gauss;
- tính hình nhiễu xạ trường xa như biến đổi của lỗ mở;
- lấy mẫu tín hiệu, tính biến đổi rời rạc không bị chồng phổ, và đo bề rộng sợi tóc từ hình nhiễu xạ.

## Bạn đã sẵn sàng chưa?

Chương này dùng hàm mũ phức của F3, Chương 1, các tích phân của F3, Chương 3 và chuỗi Fourier của F3, Chương 14. Nó cũng dùng các thặng dư của Chương 2. Hãy thử các câu hỏi. Nếu trả lời sai câu nào, hãy đọc phần mà câu đó nêu tên.

::: check chk:ftr-ready
1. Viết $\cos\omega_0 t$ thành tổng của hai hàm mũ phức. (F3, Chương 1, Số phức)
2. Tính $\int_{-a}^{a} e^{-i\omega t}\,\mathrm{d}t$ với $\omega \ne 0$, và viết kết quả bằng hàm sin. (F3, Chương 3, Tích phân)
3. Sóng vuông có chu kì \qty{4.0}{ms} có các họa âm ở những tần số nào? Các vạch của nó cách nhau bao xa? (F3, Chương 14, Chuỗi Fourier)
4. Tính $\int_0^\infty e^{-\gamma t}e^{-i\omega t}\,\mathrm{d}t$ với $\gamma > 0$. (F3, Chương 3, Tích phân)
5. Dùng @eq:ctr-cos-integral để tính $\int_{-\infty}^{\infty}\cos(2x)/(1 + x^2)\,\mathrm{d}x$. (Chương 2, Tích phân thực bằng thặng dư)
:::

## Dự đoán

::: figure fig:ftr-predict {fig=f4-03-predict width=0.8}
Hai đoạn âm có tần số \qty{1.0}{kHz}, cùng độ cao: (a) đoạn kéo dài \qty{2.0}{ms}, hai chu kì; (b) đoạn kéo dài \qty{20}{ms}, hai mươi chu kì.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:ftr-predict. Mỗi đoạn âm là hàm sin \qty{1.0}{kHz} được bật lên rồi tắt đi. Có phải mỗi đoạn chỉ chứa tần số \qty{1.0}{kHz} không? Nếu không, đoạn nào chứa dải tần rộng hơn quanh \qty{1.0}{kHz}, và mỗi dải rộng khoảng bao nhiêu? @exr:ftr-predict-check trả lời cả hai câu hỏi.

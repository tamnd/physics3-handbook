---
title: Quang học Fourier
source: content/E3-optics/11-fourier-optics/index.md
source_hash: "9b2e8157"
translator: agent
reviewed_by: ""
---

Một chùm tia laser đỏ \qty{650}{nm}, được mở rộng tới khoảng \qty{10}{mm}, đi qua một phim dương bản. Phim mang một lưới mảnh gồm các vạch đan chéo nhau, cách nhau \qty{0.10}{mm}. Sau phim có một thấu kính tiêu cự \qty{200}{mm}. Trong mặt phẳng tiêu của thấu kính, bạn không thấy cái lưới. Bạn thấy một mạng vuông gồm các chấm sáng cách nhau \qty{1.3}{mm}, chấm sáng nhất ở giữa (@fig:fop-opening). Một thấu kính thứ hai đặt xa hơn tạo ảnh sắc nét của lưới trên một màn. Giờ hãy cầm một tấm bìa có khe hở hẹp đặt vào mặt phẳng tiêu, để chỉ hàng chấm giữa đi qua. Các vạch ngang biến mất khỏi ảnh, còn các vạch dọc vẫn ở lại.

::: figure fig:fop-opening {fig=e3-11-opening width=1}
Một lưới gồm các vạch đan chéo cách nhau \qty{0.10}{mm} trong ánh sáng laser đỏ \qty{650}{nm}, tính toán. (a) Một phần của lưới, với các ô vuông hở rộng \qty{0.07}{mm}. (b) Ánh sáng trong mặt phẳng tiêu của một thấu kính \qty{200}{mm}, tô bóng theo thang logarit. Đó là một mạng chấm sáng cách nhau \qty{1.3}{mm}. Các đường nét đứt đánh dấu một khe hở chỉ cho hàng giữa đi qua. (c) Ảnh của lưới khi chỉ hàng đó đi qua. Các vạch dọc ở lại, còn các vạch ngang đã mất.
:::

Chương 10 đã tìm ảnh nhiễu xạ ở xa của một khe bằng một tích phân ngắn. Chương đó cũng ghi nhận rằng tích phân này là một biến đổi Fourier (@sec:dif-slit). Chương đó còn cho thấy ảnh nhiễu xạ ở xa nằm trong mặt phẳng tiêu của một thấu kính (@sec:dif-huygens-fresnel). Vậy thấu kính tính ra cái gì, và làm sao một tấm bìa trong mặt phẳng tiêu lại đổi được một ảnh trước khi ảnh hình thành? Chương này trả lời bằng một ý duy nhất. Ánh sáng trong mặt phẳng tiêu của thấu kính là biến đổi Fourier của ánh sáng đi vào thấu kính.

Trước hết, chương viết trường xa của mọi mặt nạ dưới dạng một biến đổi Fourier. Biến đổi này phân loại các chi tiết của mặt nạ theo tần số không gian, và mỗi tần số đi ra theo góc riêng (@sec:fop-transform). Sau đó chương theo ánh sáng đi qua một thấu kính mỏng. Chương tìm thấy biến đổi Fourier trong mặt phẳng tiêu, với thang $\lambda f$ (@sec:fop-lens). Tiếp theo, định lí tích chập cho ảnh nhiễu xạ của hai khe, của cách tử, của chùm tia có độ rộng hữu hạn và của lưới (@sec:fop-convolution). Sau đó một thấu kính thứ hai được đặt sau thấu kính thứ nhất. Trong hệ 4f này, mặt phẳng tiêu giữa hai thấu kính là mặt phẳng Fourier. Ở đó một tấm bìa có thể chặn một số tần số không gian và cho các tần số khác đi qua (@sec:fop-4f). Đây là lọc không gian. Ý này dẫn tới lí thuyết của Abbe về kính hiển vi, theo đó kính dựng ảnh từ ánh sáng mà vật kính thu vào. Ý này cũng dẫn tới hàm truyền, cho biết máy ảnh truyền mỗi tần số không gian tốt tới đâu (@sec:fop-imaging). Một bài thực hành so sánh ảnh nhiễu xạ đo được của một khe, một cách tử và một lưới với biến đổi Fourier của chúng (@sec:fop-milestone-lab).

## Mục tiêu

Sau chương này bạn có thể:

- viết trường xa của mặt nạ dưới dạng biến đổi Fourier của hệ số truyền qua, với các tần số không gian $f_x = X/(\lambda L)$;
- chứng tỏ rằng thấu kính tạo ra biến đổi Fourier trong mặt phẳng tiêu, với thang $\lambda f$;
- dùng định lí tích chập cho hai khe, cách tử, chùm tia có độ rộng hữu hạn và lưới;
- mô tả hệ 4f và lọc không gian, cùng lỗ kim làm sạch chùm tia laser;
- giải thích lí thuyết của Abbe về kính hiển vi và hàm truyền của máy ảnh;
- so sánh ảnh nhiễu xạ đo được của khe, cách tử và lưới với biến đổi Fourier của chúng.

## Bạn đã sẵn sàng chưa?

Chương này dùng các phasor của Chương 7, khe của Chương 10 và mặt phẳng tiêu của Chương 3. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:fop-ready
1. Viết $\cos\phi$ thành tổng của hai hàm mũ phức, và tìm độ dài của phasor $e^{i\phi}$. (Chương 7, @fig:ifr-phasors)
2. Tìm $\int_{-a/2}^{a/2} e^{iqx'}\,\mathrm{d}x'$, và giá trị của tích phân khi $q$ tiến tới 0. (Chương 10, @sec:dif-slit)
3. Ánh sáng \qty{650}{nm} đi qua một khe rộng \qty{0.10}{mm}. Tìm góc của điểm không đầu tiên trong ảnh nhiễu xạ ở xa. (Chương 10, @eq:dif-slit-zeros)
4. Các tia song song tới một thấu kính mỏng tiêu cự \qty{200}{mm} theo góc 0,010 rad so với trục. Chúng gặp nhau ở đâu? (Chương 3, @sec:lns-images)
5. Tìm tổng $1 + z + z^2 + \ldots + z^{N - 1}$ với một số $z \ne 1$. (Chương 9, @eq:fpi-sum)
:::

## Dự đoán

::: figure fig:fop-predict {fig=e3-11-predict width=0.8}
Ánh sáng laser đỏ đi qua một phim dương bản mang cách tử 100 vạch trên milimét, rồi qua một thấu kính tiêu cự \qty{200}{mm}. Trong mặt phẳng tiêu của thấu kính hiện ra một hàng chấm sáng. Chấm thứ nhất ở mỗi bên cách chấm giữa \qty{13.0}{mm}.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:fop-predict. Bạn dịch phim sang ngang \qty{2}{mm}, ngang qua chùm tia, sao cho chùm tia vẫn đi qua cách tử. Các chấm dịch \qty{2}{mm} theo phim, dịch theo chiều ngược lại, hay đứng yên? Hãy nghĩ thêm về điều xảy ra khi bạn đưa phim lại gần thấu kính. @sec:fop-lens cho câu trả lời.

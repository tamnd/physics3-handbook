---
title: Quang phổ
source: content/A1-astronomy/05-spectra/index.md
source_hash: "c63fe26a"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:spc-opening {fig=a1-05-opening width=1}
Quang phổ của Mặt Trời từ $\qty{380}{nm}$ đến $\qty{700}{nm}$, cắt thành năm hàng dài $\qty{64}{nm}$, chạy từ tím ở góc trên bên trái đến đỏ ở góc dưới bên phải. Số liệu là atlas Kitt Peak của Mặt Trời nhìn như một ngôi sao, thông lượng chia cho nền liên tục, lấy trung bình trên các ô rộng $\qty{0.05}{nm}$ [@kurucz2005]. Mỗi ô có màu của bước sóng của nó và sẫm đi theo phần ánh sáng bị mất, nên một vạch lấy đi toàn bộ ánh sáng sẽ có màu đen. Các màu chỉ minh họa bước sóng: độ sáng thật, giảm dần về phía tím và phía đỏ, không được vẽ. Các chữ cái là những chữ mà Fraunhofer và những người sau ông đặt cho các vạch tối nhất. Dải B gần $\qty{687}{nm}$ đến từ ôxi trong không khí của Trái Đất, không phải từ Mặt Trời.
:::

Năm 1835, nhà triết học người Pháp Auguste Comte viết rằng ta có thể biết hình dạng, khoảng cách, kích thước và chuyển động của các ngôi sao, nhưng không bao giờ biết thành phần hóa học của chúng [@hearnshaw2010]. Chỉ 24 năm sau, người ta đã thấy ông sai. Năm 1859, Gustav Kirchhoff tìm thấy natri trong Mặt Trời, vì hai vạch tối trong ánh sáng Mặt Trời nằm đúng ở bước sóng của hai vạch sáng trong ngọn lửa natri [@hearnshaw2010].

@fig:spc-opening cho thấy hai vạch đó cùng hàng nghìn vạch khác. Hình trải ánh sáng Mặt Trời theo bước sóng, từ tím đến đỏ, và làm sẫm mỗi bước sóng theo phần ánh sáng bị mất. Trước hết hãy tìm cặp vạch đánh dấu D gần $\qty{589}{nm}$: đó là hai vạch của natri. Nhưng vạch tối cắt ngang dải màu ở khắp nơi, nhiều và sát nhau ở vùng tím và lam, thưa hơn ở vùng đỏ.

Vậy câu hỏi của chương này là: làm sao các nhà thiên văn biết ngôi sao được làm từ gì? Câu trả lời nằm trong các vạch. Mỗi loại nguyên tử lấy đi ánh sáng ở bộ bước sóng riêng của nó, nên vạch tối của ngôi sao là dấu vân tay của các chất khí ở lớp ngoài. Nền sáng liền mạch dưới các vạch cho biết nhiệt độ, còn độ dịch nhỏ của mọi vạch cho biết tốc độ ngôi sao lại gần hay ra xa ta.

Ta bắt đầu từ dụng cụ: @sec:spc-prism-grating trải ánh sáng thành quang phổ bằng lăng kính và cách tử. Sau đó @sec:spc-blackbody đọc nhiệt độ của vật nóng từ màu ánh sáng nó phát ra, và đọc công suất từ nhiệt độ. @sec:spc-lines nêu ba định luật Kirchhoff về quang phổ và giải thích các vạch của hiđrô. Nhờ chúng, @sec:spc-sun-lines đọc ra thành phần của Mặt Trời từ các vạch tối. @sec:spc-doppler đo tốc độ của ngôi sao dọc theo đường ngắm từ độ dịch của các vạch. Trong bài thực hành của @sec:spc-dvd-lab, bạn tự làm kính quang phổ từ một mảnh đĩa DVD và một chiếc điện thoại, còn @sec:spc-misconceptions sửa những ý tưởng sai thường gặp.

## Mục tiêu

Sau chương này, bạn có thể:

- tạo một quang phổ bằng cách tử, và tính góc của mỗi bậc từ phương trình cách tử;
- mô tả quang phổ của một vật đặc và nóng, tìm nhiệt độ của nó từ đỉnh phổ bằng định luật Wien, và công suất của nó từ định luật Stefan-Boltzmann;
- phát biểu ba định luật Kirchhoff về quang phổ và nói khi nào mỗi loại quang phổ xuất hiện;
- giải thích các vạch của hiđrô bằng các mức của mẫu nguyên tử Bohr, và nhận ra một nguyên tố từ các vạch của nó;
- đo một vận tốc xuyên tâm và một dịch chuyển đỏ từ độ dịch của một vạch, và tốc độ của mép Mặt Trời từ hai mép của nó;
- làm một kính quang phổ từ một mảnh đĩa DVD và một điện thoại, chuẩn nó bằng các vạch của thủy ngân, và nhìn các vạch của đèn đường.

## Bạn đã sẵn sàng chưa?

Chương này dùng bước sóng và tần số của ánh sáng, hiệu ứng Doppler của âm thanh, tốc độ của Trái Đất trên quỹ đạo và các thành phần của một vận tốc. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi đó.

::: check chk:spc-ready
1. Ánh sáng đỏ có bước sóng $\qty{656}{nm}$ và đi với tốc độ $c = \const[3]{c}$. Tìm tần số của nó. (M2, @eq:weq-omega-vk)
2. Một còi báo động $\qty{1000}{Hz}$ đi ra xa bạn với tốc độ bằng một phần hai mươi tốc độ âm thanh, trong không khí lặng. Bạn nghe thấy tần số bao nhiêu? (M2, @eq:wsp-doppler)
3. Một ngôi sao đi ra xa ta với tốc độ $\qty{30}{km/s}$. Tìm tốc độ của nó theo phần của tốc độ ánh sáng. Vì sao mắt không thấy màu của nó thay đổi? (M2, @sec:wsp-light-doppler)
4. Trái Đất đi hết một vòng quanh Mặt Trời trong một năm, trên một quỹ đạo gần tròn bán kính $\qty{1}{au}$. Tìm tốc độ của nó theo kilômét trên giây. (@ex:sky-orbit-speed)
5. Một ngôi sao chuyển động với tốc độ $\qty{50}{km/s}$ theo một hướng hợp $\qty{60}{°}$ với đường từ bạn đến ngôi sao. Tìm thành phần vận tốc của nó dọc theo đường đó và thành phần vuông góc với nó. (math3:S19)
:::

## Dự đoán

@fig:spc-predict cho thấy ba quang phổ trên cùng một thang bước sóng: sợi dây phát sáng của một bóng đèn, một đèn đường natri loại màu cam kiểu cũ, và Mặt Trời.

::: figure fig:spc-predict {fig=a1-05-predict width=0.8}
Ba quang phổ từ $\qty{400}{nm}$ đến $\qty{700}{nm}$. Trên cùng, sợi dây phát sáng của một bóng đèn, một mô hình: một dải màu liền không đứt. Ở giữa, một đèn natri áp suất thấp, một mô hình: hai vạch natri ở $\qty{588.995}{nm}$ và $\qty{589.592}{nm}$ trong không khí [@kramida2026], nhập thành một vạch sáng ở thang này. Dưới cùng, Mặt Trời, từ atlas của @fig:spc-opening lấy trung bình trên các ô rộng $\qty{0.2}{nm}$ [@kurucz2005].
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Vì sao sợi dây cho mọi màu, còn đèn natri chỉ cho một màu? Vì sao ánh sáng của Mặt Trời có một vạch tối ở chỗ vạch sáng của đèn? Một đám khí natri nguội đặt trước sợi dây có làm thay đổi quang phổ của nó không, và thay đổi thế nào? @sec:spc-lines và @sec:spc-sun-lines trả lời các câu hỏi đó.

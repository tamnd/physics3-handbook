---
title: Tính kết hợp
source: content/E3-optics/08-coherence/index.md
source_hash: "efd27992"
translator: agent
reviewed_by: ""
---

Hãy thắp hai ngọn nến cạnh nhau trong phòng tối và giữ tấm bìa trắng trước chúng. Tấm bìa được chiếu sáng đều, không có dải sáng và dải tối nào, dù ngọn lửa đứng yên đến đâu. Giờ hãy gửi ánh sáng của LED trắng vào giao thoa kế Michelson của Chương 7. Vân xuất hiện, nhưng chỉ khi hai nhánh bằng nhau với sai lệch vài micrômét (@fig:coh-opening). Thay LED bằng bút laser, các vân vẫn còn ngay cả khi một nhánh dài thêm một phần mười milimét.

::: figure fig:coh-opening {fig=e3-08-opening width=1}
Vân bền và vân mờ dần. (a) Độ rọi năng lượng ở tâm giao thoa kế Michelson chiếu bằng bút laser, theo độ dịch của một gương. Các vân giữ nguyên độ tương phản trên cả quãng \qty{40}{\micro m}. (b) Cũng vậy với LED trắng: vài vân sáng và tối gần chỗ hai đường đi bằng nhau, và màu xám đều ở hai bên.
:::

Vì sao hai ngọn nến hoàn toàn không tạo vân, và vì sao LED chỉ tạo vân gần chỗ hai đường đi bằng nhau? Chương 7 đã cho câu trả lời đầu tiên: ánh sáng đèn đổi pha ngẫu nhiên (@sec:ifr-two-beams). Vì vậy hai chùm chỉ tạo vân ổn định khi phần ánh sáng gặp nhau đã rời nguồn gần như cùng lúc. Chương này biến câu trả lời đó thành con số. Chương tìm xem nguồn giữ pha trong bao lâu. Chương cũng cho thấy thời gian này do độ trải màu của ánh sáng quyết định. Vì vậy phép đo vân có thể cho bạn biết phổ của nguồn.

Trước hết, chương mô tả ánh sáng của nguồn thật như chuỗi đoàn sóng có pha ngẫu nhiên (@sec:coh-wave-trains). Sau đó chương tìm thời gian kết hợp và độ dài kết hợp từ bề rộng của phổ, với đèn, LED, laser và ánh sáng Mặt Trời (@sec:coh-temporal). Tiếp theo, chương đọc cả phổ từ các vân của giao thoa kế Michelson, như máy quang phổ hồng ngoại vẫn làm (@sec:coh-fourier-spectroscopy). Sau đó chương chuyển từ thời gian sang không gian, tới tính kết hợp theo không gian của ánh sáng. Kích thước của nguồn quyết định bề rộng kết hợp, tức hai lỗ kim được cách nhau bao xa mà vẫn cho vân. Michelson đã dùng điều này để đo một ngôi sao (@sec:coh-spatial). Chương giải thích các đốm sáng lấm tấm của vết laser (@sec:coh-speckle). Chương kết thúc bằng bài thực hành đo độ dài kết hợp của LED và của bút laser (@sec:coh-led-lab).

## Mục tiêu

Sau chương này bạn có thể:

- mô tả ánh sáng của nguồn thật như các đoàn sóng có pha ngẫu nhiên, và định nghĩa thời gian kết hợp và độ dài kết hợp;
- liên hệ thời gian kết hợp với bề rộng của phổ, với đèn, LED, laser và ánh sáng Mặt Trời;
- tìm độ rõ của vân theo hiệu đường đi, và đọc phổ từ đó;
- mô tả tính kết hợp theo không gian: kích thước nguồn, bề rộng kết hợp, vân Young với ánh sáng Mặt Trời và giao thoa kế sao;
- đo độ dài kết hợp của LED và của bút laser bằng giao thoa kế Michelson.

## Bạn đã sẵn sàng chưa?

Chương này dùng tổng hai chùm và độ rõ của vân ở Chương 7, giao thoa kế Michelson, và biến đổi Fourier ở F4. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:coh-ready
1. Hai chùm sáng có $I_2 = I_1/9$ gặp nhau với độ lệch pha $\delta$. Tìm độ rọi năng lượng lớn nhất và nhỏ nhất, và độ rõ của vân. (Chương 7, @sec:ifr-two-beams)
2. Một gương của giao thoa kế Michelson dịch \qty{1.00}{\micro m}. Bao nhiêu vân của ánh sáng \qty{500}{nm} đi qua tâm? (Chương 7, @sec:ifr-michelson)
3. Ánh sáng \qty{600}{nm} có độ trải bước sóng \qty{30}{nm}. Tìm độ dài kết hợp từ $\ell_\mathrm{c} \approx \lambda^2/\Delta\lambda$. (Chương 7, @eq:ifr-coherence-length)
4. Tìm trung bình của $\cos\phi$ khi $\phi$ nhận mọi giá trị từ 0 tới $2\pi$ với khả năng như nhau. (F2)
5. Hàm $f(t)$ là hàm cosin tần số $\nu_0$ kéo dài trong thời gian $T$. Biến đổi Fourier của hàm này rộng khoảng bao nhiêu theo tần số? (F4)
:::

## Dự đoán

::: figure fig:coh-predict {fig=e3-08-predict width=0.8}
LED trắng trong giao thoa kế Michelson. (a) Gần chỗ hai đường đi bằng nhau, vài vân màu chạy ngang tấm bìa. (b) Kính lọc màu chỉ cho ánh sáng lục đi qua, rộng \qty{10}{nm}, được đặt trước LED.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:coh-predict. Khi không có kính lọc, các vân mờ đi khi một gương dịch khoảng \qty{1}{\micro m}. Kính lọc làm ánh sáng tối đi. Khi có kính lọc, các vân mờ đi sau độ dịch ngắn hơn, bằng hay dài hơn? Hãy đoán gương có thể dịch bao xa trước khi chúng mờ đi. @sec:coh-temporal cho câu trả lời.

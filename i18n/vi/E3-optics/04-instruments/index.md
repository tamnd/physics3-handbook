---
title: Dụng cụ quang học
source: content/E3-optics/04-instruments/index.md
source_hash: "21558d51"
translator: agent
reviewed_by: ""
---

Ngày 7 tháng 1 năm 1610, Galileo hướng một cái ống có hai thấu kính về phía Sao Mộc. Ông thấy ba ngôi sao nhỏ xếp thành hàng bên cạnh hành tinh, và sáu đêm sau thấy thêm ngôi thứ tư [@galilei1880]. Chúng di chuyển theo Sao Mộc từ đêm này sang đêm khác, nên chúng là các mặt trăng. Ngày nay, một kính thiên văn nhỏ cho thấy chúng vào bất kì đêm quang mây nào khi Sao Mộc đã mọc (@fig:opi-opening).

::: figure fig:opi-opening {fig=e3-04-opening width=1}
(a) Sao Mộc và bốn mặt trăng lớn của nó qua một kính thiên văn nhỏ phóng đại 36 lần, gần lúc xung đối. Đĩa hành tinh trông rộng cỡ Mặt Trăng tròn khi nhìn bằng mắt thường. Các mặt trăng được vẽ cho một đêm có thể có; vị trí của chúng thay đổi từ đêm này sang đêm khác. (b) Các tia đi qua ống kính, không theo tỉ lệ. Vật kính có tiêu cự \qty{900}{mm} tạo ảnh thật nhỏ của hành tinh. Thị kính có tiêu cự \qty{25}{mm} gửi các tia từ ảnh đó tới mắt dưới những góc lớn hơn.
:::

Các mặt trăng không quá mờ đối với mắt. Mặt trăng sáng nhất, Ganymede, sáng ngang những ngôi sao mờ mà bạn thấy trong đêm tối. Nhưng nó không bao giờ cách Sao Mộc quá khoảng 6 phút góc, mà Sao Mộc lại sáng hơn nó gần một nghìn lần [@williams2024jupiter; @williams2023jovian]. Với mắt thường, hành tinh và các mặt trăng hòa thành một điểm sáng.

Kính thiên văn thay đổi ánh sáng theo hai cách. Vật kính nhận chùm rộng hơn đồng tử của mắt, nên thu được nhiều ánh sáng hơn, như Chương 4 của A1 cho thấy. Kính cũng mở rộng góc giữa các chùm. Qua kính thiên văn phóng đại 36 lần, các mặt trăng cách hành tinh một tới sáu độ, ra hẳn ngoài vùng chói.

Vậy kính thiên văn nhìn xa hơn mắt bằng cách nào, và điều gì ngăn nó thấy nhiều hơn nữa? Chương này dựng câu trả lời từ các thấu kính của Chương 3. Mọi dụng cụ đều kết thúc ở mắt, nên chương bắt đầu với chính con mắt (@sec:opi-eye). Kính lúp cho phép mắt đến gần một vật nhỏ (@sec:opi-magnifier). Kính hiển vi đặt thêm thấu kính thứ hai sau thấu kính thứ nhất (@sec:opi-microscope). Kính thiên văn làm như vậy với các vật ở xa (@sec:opi-telescope). Nửa sau của chương xét camera và chi tiết nhỏ nhất mà sóng ánh sáng và các tế bào của màng lưới cho phép thấy. Cuối chương, bạn dựng một kính thiên văn từ hai thấu kính trong bộ dụng cụ.

Bạn cần công thức thấu kính mỏng, độ tụ tính theo điôp, số phóng đại ảnh và các ma trận tia ở Chương 3.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả quang học của mắt: giác mạc, thể thủy tinh, sự điều tiết, điểm cực cận; sửa tật mắt bằng kính theo điôp;
- tìm số bội giác của kính lúp, kính hiển vi và kính thiên văn;
- dùng lỗ chắn, các đồng tử và số f, và tìm độ phơi sáng và độ sâu trường ảnh của camera;
- ước lượng chi tiết nhỏ nhất mà dụng cụ cho thấy, theo giới hạn nhiễu xạ và theo điểm ảnh hay tế bào mắt;
- dựng kính thiên văn từ hai thấu kính và đo số bội giác.

## Bạn đã sẵn sàng chưa?

Chương này dùng công thức thấu kính mỏng, độ tụ, số phóng đại ảnh và các ma trận tia ở Chương 3. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:opi-ready
1. Một vật đặt trước thấu kính có $f = \qty{50}{mm}$ một khoảng \qty{75}{mm}. Tìm khoảng cách ảnh và số phóng đại ảnh. (Chương 3, @sec:lns-images)
2. Tìm độ tụ của thấu kính có $f = -\qty{0.40}{m}$. Hai thấu kính $+3{,}0\ \mathrm{D}$ và $+1{,}5\ \mathrm{D}$ ghép sát nhau. Tìm tiêu cự của hệ. (Chương 3, @sec:lns-thin-lens)
3. Một vật đặt trước thấu kính có $f = \qty{100}{mm}$ một khoảng \qty{60}{mm}. Tìm ảnh. Ảnh là thật hay ảo, và có cùng chiều với vật không? (Chương 3, @sec:lns-images)
4. Ánh sáng đi qua khoảng trống \qty{0.20}{m} rồi qua thấu kính mỏng có $f = \qty{0.10}{m}$. Viết ma trận của hệ. (Chương 3, @sec:lns-matrices)
5. Mặt Trăng tròn có kích thước góc $0{,}52^\circ$. Đổi góc này ra radian, và tìm chiều cao ảnh của Mặt Trăng qua thấu kính có $f = \qty{1.0}{m}$.
:::

## Dự đoán

::: figure fig:opi-predict {fig=e3-04-predict width=0.75}
Kính thiên văn nhỏ với vật kính có tiêu cự \qty{900}{mm} và thị kính có tiêu cự \qty{10}{mm}. (a) Cách dùng thông thường, mắt đặt ở thị kính. (b) Quay ngược lại, mắt đặt ở vật kính.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:opi-predict. Kính thiên văn làm một ngôi nhà ở xa trông lớn hơn 90 lần. Bạn quay ngược kính lại và nhìn vào qua vật kính. Ngôi nhà trông lớn hơn, như cũ hay nhỏ hơn, và bao nhiêu lần? @exr:opi-reversed cho câu trả lời.

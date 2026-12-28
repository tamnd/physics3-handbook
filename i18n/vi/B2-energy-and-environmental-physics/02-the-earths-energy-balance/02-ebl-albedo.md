---
title: Suất phản chiếu
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/02-ebl-albedo.md
source_hash: "010dd0c1"
translator: agent
reviewed_by: ""
---

Nhìn từ vũ trụ, Trái Đất có màu xanh lam, trắng và nâu. Màu trắng của mây và băng gửi ngay trở lại phần lớn ánh nắng. Màu xanh thẫm của biển hấp thụ gần hết. Phần ánh nắng mà một hành tinh gửi trở lại quyết định nó giữ được bao nhiêu ánh nắng, và vì thế nó có thể ấm đến đâu. Mục này đo phần đó cho từng loại bề mặt và cho cả Trái Đất.

## Phần bị gửi trở lại

Một bề mặt được ánh nắng chiếu tới sẽ hấp thụ một phần và gửi phần còn lại trở ra, bằng phản xạ và bằng tán xạ theo mọi hướng. Cả hai đều được tính. Một lớp tuyết mới và một tấm gương đều gửi trở lại phần lớn ánh sáng, dù tuyết tán xạ nó ra khắp nơi.

::: definition def:ebl-albedo (Suất phản chiếu)
**Suất phản chiếu** (albedo) $\alpha$ của một bề mặt, hay của một hành tinh, là công suất ánh nắng mà nó gửi trở lại chia cho công suất ánh nắng chiếu tới nó:
$$ \alpha = \frac{F_\text{back}}{F_\text{in}} . $$ {#eq:ebl-albedo}
Nó tính mọi bước sóng của ánh nắng và mọi hướng. Nó đi từ 0, với bề mặt hấp thụ hết, đến 1, với bề mặt gửi trả lại hết.
:::

Phần được hấp thụ là $1 - \alpha$. Phần lớn năng lượng của ánh nắng nằm ở các bước sóng từ $\qty{0.3}{µm}$ đến $\qty{3}{µm}$, gồm ánh sáng nhìn thấy và hồng ngoại gần. Suất phản chiếu thuộc về các bước sóng này. Nó không phải hệ số phát xạ trong T1 (@eq:htr-stefan), vốn thuộc về hồng ngoại xa mà một vật ở gần nhiệt độ phòng phát ra. Sơn trắng có suất phản chiếu cao và hệ số phát xạ gần bằng 1: nó gửi ánh nắng trở lại và toả nhiệt tốt.

## Suất phản chiếu của các bề mặt

@fig:ebl-surfaces cho suất phản chiếu của mặt đất ở chín vùng, theo số liệu CERES từ năm 2001 đến năm 2022 [@kato2018]. Mỗi giá trị là lượng ánh nắng từ bề mặt hắt lên chia cho lượng ánh nắng tới bề mặt đó, cả hai đều lấy trung bình trên cả vùng và qua các năm. Các khối băng ở Greenland và Nam Cực gửi trở lại khoảng 0,8. Băng biển gần Bắc Cực, với những vũng nước tan vào mùa hè, gửi trở lại 0,68. Sahara gửi trở lại 0,36. Rừng Amazon và đất liền Việt Nam gửi trở lại 0,12 đến 0,13. Đại dương mở hấp thụ gần hết: suất phản chiếu của nó là 0,05.

::: figure fig:ebl-surfaces {fig=b2-02-surfaces width=0.9}
Suất phản chiếu của bề mặt ở chín vùng, trung bình từ năm 2001 đến năm 2022, theo các thông lượng bề mặt của CERES [@kato2018]. Mỗi thanh là lượng ánh nắng hắt lên từ mặt đất chia cho lượng ánh nắng tới mặt đất. Khối băng và băng biển màu xám nhạt, đất liền màu xám đậm, đại dương màu thứ ba.
:::

Các giá trị này lấy từ các mô hình khí quyển mà CERES chạy với mây, hơi nước và bụi đo được, và chúng khớp với ánh sáng đo được ở đỉnh khí quyển. Một bề mặt riêng lẻ thay đổi nhiều hơn. Tuyết mới gửi trở lại tới 0,9, còn tuyết cũ và ướt chỉ 0,5. Mặt nước lặng, khi Mặt Trời xuống thấp sát chân trời, phản xạ nhiều hơn 0,05 rất nhiều.

Mây là phần sáng nhất của bức tranh. Trên đại dương phía tây Peru, một lớp mây thấp phủ mặt biển gần như quanh năm. Mặt biển bên dưới có suất phản chiếu 0,06. Nhìn từ trên cao, cả vùng có suất phản chiếu 0,28, vì mây đã gửi trở lại phần chênh lệch trước khi ánh sáng tới mặt nước.

## Suất phản chiếu của Trái Đất

CERES đo, theo từng tháng và cho từng ô một độ vĩ, một độ kinh, lượng ánh nắng rời đỉnh khí quyển. Tính trung bình từ năm 2001 đến năm 2022, Trái Đất nhận $\qty{340.5}{W/m^2}$ và gửi trở lại $\qty{99.0}{W/m^2}$ [@loeb2018]. Vậy suất phản chiếu của Trái Đất, tức suất phản chiếu hành tinh, là
$$ \alpha = \frac{\qty{99.0}{W/m^2}}{\qty{340.5}{W/m^2}} = 0.291 . $$
Trái Đất hấp thụ $\qty{340.5}{W/m^2} - \qty{99.0}{W/m^2} = \qty{241.5}{W/m^2}$. Cùng bộ số liệu đó cho lượng ánh nắng tới mặt đất, $\qty{187.3}{W/m^2}$, và phần mặt đất hắt trở lên, $\qty{23.4}{W/m^2}$ [@kato2018]. Riêng mặt đất có suất phản chiếu 0,125, và nó hắt lên chưa tới một phần tư trong $\qty{99.0}{W/m^2}$ rời đi. Phần lớn ánh sáng trở lại vũ trụ được gửi đi ngay trong khí quyển, trước hết là bởi mây.

::: example ex:ebl-absorbed (Công suất mà Trái Đất giữ lại)
Tìm công suất ánh nắng mà cả Trái Đất hấp thụ, và so sánh với công suất sơ cấp của thế giới năm 2025, $\qty{19}{TW}$ (@sec:enu-one-person).

*Ước lượng.* Khoảng 240 W trên mỗi mét vuông trong $\qty{5e14}{m^2}$ là $\qty{1.2e17}{W}$, gấp khoảng sáu nghìn lần năng lượng mà thế giới dùng.

*Lời giải.* Bề mặt Trái Đất là $4\pi R^2 = 4\pi \times (\qty{6.371e6}{m})^2 = \qty{5.101e14}{m^2}$. Nó hấp thụ
$$ \qty{241.5}{W/m^2} \times \qty{5.101e14}{m^2} = \qty{1.232e17}{W} . $$
Con số đó bằng $\qty{1.232e17}{W}/\qty{1.9e13}{W} = 6500$ lần công suất sơ cấp của thế giới.

*Kiểm tra.* Cùng kết quả là $(1 - \alpha)$ nhân với công suất trên hình tròn, $0{,}709 \times \qty{1.735e17}{W} = \qty{1.230e17}{W}$. Độ lệch nhỏ đến từ giá trị $S_0$ đã làm tròn.
:::

@fig:ebl-albedo-lat cho suất phản chiếu của từng dải vĩ độ. Gần xích đạo nó vào khoảng 0,22, nhô lên 0,27 ngay phía bắc xích đạo, nơi mây của vành đai mưa nhiệt đới tụ lại. Về phía hai cực, nó vượt quá 0,6 trên vùng băng. Thế nhưng hai cực góp rất ít vào suất phản chiếu của Trái Đất. Chúng nhận ít ánh nắng, và diện tích của chúng nhỏ. Trung bình các suất phản chiếu địa phương theo diện tích Trái Đất là 0,313. Suất phản chiếu của Trái Đất, tức lượng ánh nắng gửi trở lại chia cho lượng nhận được, là 0,291, vì nó gán cho mỗi nơi trọng số theo lượng ánh nắng nơi đó nhận.

Đường dưới của @fig:ebl-albedo-lat là suất phản chiếu của cùng các dải đó khi trời quang, theo cùng bản ghi [@loeb2018]. Không có mây, vành đai trong khoảng $\qty{10}{°}$ quanh xích đạo chỉ gửi trở lại khoảng 0,12. Trên toàn Trái Đất, suất phản chiếu khi trời quang là 0,157, nên mây gửi trở lại nhiều hơn một Trái Đất không mây $\qty{99.0}{W/m^2} - \qty{53.3}{W/m^2} = \qty{45.7}{W/m^2}$ ánh nắng.

::: figure fig:ebl-albedo-lat {fig=b2-02-albedo-lat width=0.9}
Suất phản chiếu ở đỉnh khí quyển của từng dải vĩ độ, trung bình từ năm 2001 đến năm 2022 theo CERES [@loeb2018]. Trục ngang chia theo sin của vĩ độ, nên các khoảng rộng bằng nhau ứng với các diện tích bằng nhau trên Trái Đất. Đường đậm: kể cả mây. Đường mảnh: trời quang. Đường nét đứt là suất phản chiếu của cả Trái Đất, 0,291.
:::

Hai nửa của Trái Đất trông khác nhau. Bán cầu Bắc có phần lớn đất liền và hoang mạc, bán cầu Nam có phần lớn đại dương. Thế nhưng suất phản chiếu của chúng bằng nhau đến ba chữ số thập phân: cả hai đều là 0,291. Mây trên các đại dương phía nam bù lại cho đất liền sáng màu ở phía bắc. Đến nay chưa ai biết đây là ngẫu nhiên hay là một quy luật của khí hậu.

Suất phản chiếu cũng đổi từ năm này sang năm khác. Nó là 0,293 năm 2001 và 0,288 năm 2022 [@loeb2018]. Mức giảm 0,005 cho thêm $340{,}5 \times 0{,}005 = \qty{1.7}{W/m^2}$ ánh nắng đi vào. @sec:ebl-balance cho thấy một thay đổi như thế tác động thế nào tới nhiệt độ của Trái Đất.

::: check chk:ebl-albedo
1. Một mái nhà hấp thụ $\qty{180}{W/m^2}$ trong $\qty{900}{W/m^2}$ ánh nắng. Tìm suất phản chiếu của nó.
2. Trên Sahara, $\qty{266}{W/m^2}$ ánh nắng tới mặt đất và $\qty{96}{W/m^2}$ hắt trở lên. Tìm suất phản chiếu của bề mặt.
3. Xếp theo suất phản chiếu từ thấp đến cao: Sahara, đại dương mở, khối băng Greenland, một khu rừng.
4. Tìm lượng ánh nắng Trái Đất hấp thụ nếu suất phản chiếu của nó là 0,30 thay vì 0,291.
:::

---
title: "Thực hành: kính thiên văn từ hai thấu kính"
source: content/E3-optics/04-instruments/07-opi-telescope-lab.md
source_hash: "ecbf5075"
translator: agent
reviewed_by: ""
---

Bài thực hành này dựng kính thiên văn khúc xạ của @sec:opi-telescope từ hai thấu kính trong bộ dụng cụ và một cây thước. Bạn đo số bội giác của kính theo hai cách. Trước hết, bạn nhìn bức tường gạch ở xa bằng cả hai mắt và so sánh các viên gạch. Một mắt nhìn qua kính, mắt kia nhìn trực tiếp. Sau đó bạn hứng đồng tử ra trên tấm bìa, rồi so sánh bề rộng đồng tử với bề rộng vật kính. Cả hai kết quả được so sánh với $f_\mathrm{o}/f_\mathrm{e}$ tính từ các tiêu cự đo ở bài thực hành của @sec:lns-torch-lab. @fig:opi-lab-setup vẽ cách bố trí. Các bảng và đồ thị của mục này là số liệu mô phỏng, không phải phép đo.

::: figure fig:opi-lab-setup {fig=e3-04-lab-setup width=1}
Cách bố trí nhìn từ bên cạnh, không theo tỉ lệ. Thấu kính yếu hơn, tức vật kính, đứng ở vạch không của cây thước gắn trên tấm ván. Thấu kính mạnh hơn, tức thị kính, đứng sau nó khoảng \qty{128}{mm}. Mắt nhìn qua thị kính tới bức tường gạch cách ít nhất \qty{20}{m}. Ở phần thứ hai, tấm bìa trắng sau thị kính hứng đồng tử ra, một đĩa sáng nhỏ.
:::

## Hai phép đo

Theo @eq:opi-telescope, số bội giác là $-f_\mathrm{o}/f_\mathrm{e}$. Với các thấu kính trong bộ dụng cụ, cỡ \qty{100}{mm} và \qty{25}{mm}, nó vào khoảng $-4$. Bức tường ở \qty{25}{m} không ở vô cực. Vì vậy vật kính tạo ảnh hơi xa hơn mặt phẳng tiêu, ở sau vật kính $s_\mathrm{i} = 1/(1/f_\mathrm{o} - 1/s_\mathrm{o})$. Khi đó, với mắt nghỉ, hai thấu kính cách nhau $s_\mathrm{i} + f_\mathrm{e}$. Các góc vẫn tăng $f_\mathrm{o}/f_\mathrm{e}$ lần, sai khác không quá 0,5 phần trăm.

Khi bạn nhìn bằng cả hai mắt, não đặt hai hình chồng lên nhau. Khi đó một hàng gạch nhìn qua kính thiên văn trùm khoảng bốn hàng gạch nhìn bằng mắt thường (@fig:opi-lab-wall). Số đếm này chính là số bội giác, mà không cần đo khoảng cách nào.

Cách thứ hai dùng @eq:opi-exit-pupil. Thị kính tạo ảnh thật của vật kính, tức đồng tử ra, ở sau thị kính một chút. Đường kính của ảnh này là $D_\mathrm{ep} = D/|M_\mathrm{A}|$. Vậy dùng thước đo vật kính và đồng tử ra, ta được $|M_\mathrm{A}| = D/D_\mathrm{ep}$.

::: lab lab:opi-two-lens-telescope (Kính thiên văn từ hai thấu kính) {kind=home kit=optics}
*Mục tiêu.* Dựng kính thiên văn từ hai thấu kính trong bộ dụng cụ. Đo số bội giác của kính từ các viên gạch của bức tường ở xa và từ bề rộng đồng tử ra. So sánh cả hai với $f_\mathrm{o}/f_\mathrm{e}$.

*Dụng cụ.* Hai thấu kính trong bộ dụng cụ, cỡ \qty{100}{mm} và \qty{25}{mm}, với tiêu cự đã tìm ở bài thực hành của @sec:lns-torch-lab. Thước \qty{30}{cm} dán lên tấm ván hẹp, và hai cái kẹp hoặc hai cục đất nặn. Tấm bìa trắng có in thang milimét. Cửa sổ hoặc khu vườn nhìn ra bức tường gạch cách ít nhất \qty{20}{m}.

*Các bước.*

1. Dùng đất nặn giữ thấu kính yếu hơn đứng thẳng ở vạch không của thước. Đặt thấu kính mạnh hơn ở sau nó khoảng $f_\mathrm{o} + f_\mathrm{e}$, với tâm nằm trên cùng đường thẳng.
2. Đặt tấm ván trên bàn hoặc bậu cửa sổ cho nó đứng yên. Nhìn bức tường qua thấu kính mạnh hơn. Trượt thấu kính mạnh hơn tới khi các viên gạch trông rõ nét với mắt nghỉ. Đọc khoảng cách giữa hai thấu kính.
3. Ghi lại bức tường trông thế nào: cùng chiều hay lộn ngược, giữ nguyên hay đảo trái phải.
4. Mở cả hai mắt, một mắt ở thị kính, mắt kia ở bên cạnh tấm ván. Để hai hình bức tường chồng lên nhau. Đếm xem bao nhiêu hàng gạch nhìn bằng mắt thường nằm vừa bên cạnh hai hàng gạch nhìn qua kính. Ước lượng tới phần mười hàng gạch. Làm năm lần, và nhìn ra chỗ khác giữa các lần đếm.
5. Đo bề rộng $D$ của phần kính trong suốt của vật kính.
6. Hướng kính thiên văn về đám mây sáng hoặc vùng trời xa Mặt Trời. Giữ tấm bìa sau thị kính và dịch bìa tới khi đĩa sáng trên bìa nhỏ nhất và nét nhất. Đọc đường kính đĩa trên thang in sẵn và khoảng cách từ đĩa tới thị kính. Làm năm lần.

::: safety
Không bao giờ hướng kính thiên văn về phía Mặt Trời, và không bao giờ nhìn Mặt Trời qua kính hay qua thấu kính. Kính hội tụ ánh nắng vào mắt và đốt cháy màng lưới ngay lập tức, mà không gây đau. Làm bài thực hành khi Mặt Trời ở sau lưng bạn hoặc khi trời nhiều mây. Kiểm tra vị trí Mặt Trời trước bước 6. Thấu kính dưới nắng cũng có thể làm bỏng da và đốt cháy giấy. Vì vậy hãy cất thấu kính trong hộp khi không dùng, và không bao giờ để kính thiên văn trên bậu cửa sổ. Không vừa đi vừa nhìn qua kính thiên văn.
:::
:::

## Phân tích

*Số liệu mô phỏng.* Các số liệu trong mục này là số liệu mô phỏng, không phải phép đo. Chúng được tính cho các thấu kính của bài thực hành ở @sec:lns-torch-lab. Khi tính, ta lấy $f_\mathrm{o} = \qty{101.8}{mm}$, $f_\mathrm{e} = \qty{25.9}{mm}$, vật kính rộng \qty{40.0}{mm} và bức tường ở \qty{25}{m}. Mỗi lần đếm được cộng thêm sai số ngẫu nhiên 0,2 hàng gạch, mỗi bề rộng thêm \qty{0.3}{mm}. Các bề rộng được làm tròn tới \qty{0.5}{mm}. Hãy tự làm và dùng số liệu của chính bạn.

Các viên gạch trông rõ nét khi hai thấu kính cách nhau \qty{128}{mm}, đúng như $s_\mathrm{i} + f_\mathrm{e} = 102{,}2 + 25{,}9 = \qty{128.1}{mm}$ dự đoán. Bức tường bị lộn ngược và đảo trái phải, tức là quay nửa vòng.

| Lần đếm | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| số hàng gạch nhìn bằng mắt thường bên cạnh hai hàng qua kính | 7,6 | 8,1 | 7,8 | 8,0 | 7,9 |
| đồng tử ra $D_\mathrm{ep}$ (mm) | 10,5 | 10,0 | 10,0 | 10,5 | 10,0 |

Năm lần đếm có trung bình 7,88 và độ lệch chuẩn 0,19, nên sai số chuẩn là $0{,}19/\sqrt{5} \approx 0{,}09$. Hai hàng gạch qua kính trùm $7{,}88 \pm 0{,}09$ hàng gạch nhìn bằng mắt thường, nên
$$ |M_\mathrm{A}| = 3.94 \pm 0.04 . $$
Đồng tử ra có bề rộng trung bình $10{,}2 \pm \qty{0.1}{mm}$ và nằm sau thị kính khoảng \qty{32}{mm}. Công thức thấu kính mỏng đặt nó ở sau thị kính \qty{32.5}{mm}. Với $D = 40{,}0 \pm \qty{0.5}{mm}$,
$$ |M_\mathrm{A}| = \frac{D}{D_\mathrm{ep}} = \frac{40.0}{10.2} = 3.92 \pm 0.07 . $$
Các tiêu cự cho $f_\mathrm{o}/f_\mathrm{e} = 101{,}8/25{,}9 = 3{,}93$. Tiêu cự của thị kính có độ bất định \qty{0.5}{mm}, tức 2 phần trăm, nên giá trị này là $3{,}93 \pm 0{,}08$. Ba giá trị khớp nhau trong phạm vi sai số (@fig:opi-lab-record).

::: figure fig:opi-lab-wall {fig=e3-04-lab-wall width=0.8}
Hình mô phỏng, không phải ảnh chụp. Những gì hai mắt thấy khi hai hình chồng lên nhau. Mắt thường thấy các viên gạch nhỏ. Trong vòng tròn của kính thiên văn, các viên gạch cao hơn khoảng bốn lần và bị lộn ngược. Thang bên trái đếm số hàng gạch nhìn bằng mắt thường bên cạnh hai hàng gạch qua kính.
:::

::: figure fig:opi-lab-record {fig=e3-04-lab-record width=1}
Số liệu mô phỏng của bài thực hành, không phải phép đo. Số bội giác tìm từ năm lần đếm gạch, từ năm bề rộng của đồng tử ra và từ các tiêu cự. Mỗi giá trị có trung bình và thanh sai số. Dải xám là $f_\mathrm{o}/f_\mathrm{e} = 3{,}93 \pm 0{,}08$.
:::

Đồng tử ra rộng \qty{10}{mm}, rộng hơn đồng tử của mắt ban ngày, khoảng \qty{3}{mm}. Vì vậy ở kính thiên văn này, đồng tử của mắt trở thành lỗ chắn, như với ống nhòm ở @ex:opi-binoculars. Mắt chỉ dùng phần giữa của vật kính, rộng khoảng $3 \times 3{,}9 = \qty{12}{mm}$.

## Độ bất định

Số đếm gạch phụ thuộc vào việc hai hình đứng yên tới mức nào. Mắt hơi chuyển động, và não không phải lúc nào cũng hợp nhất ngay hai hình. Vì vậy hãy đếm mỗi lần với ánh nhìn thả lỏng. Các đường vữa dễ đếm hơn các viên gạch. Bức tường ốp tấm lớn hoặc hàng rào có cọc đều nhau cũng dùng được. Bề rộng đồng tử ra khó đọc, vì mép đĩa không sắc. Thấu kính \qty{25}{mm} có tiêu cự ngắn so với bề rộng, nên quang sai của nó làm mép đĩa càng mờ hơn (@sec:lns-aberrations). Hãy đọc bề rộng ở giữa vùng mép mờ, ở cả hai phía của đĩa.

::: check chk:opi-telescope-lab
1. Vì sao với bức tường ở \qty{25}{m}, khoảng cách giữa hai thấu kính lớn hơn $f_\mathrm{o} + f_\mathrm{e}$ một chút?
2. Hai hàng gạch qua kính trùm 7,88 hàng gạch nhìn bằng mắt thường. Tìm $|M_\mathrm{A}|$.
3. Vật kính rộng \qty{40}{mm} cho đồng tử ra rộng \qty{10}{mm}. Tìm $|M_\mathrm{A}|$.
4. Vì sao kính thiên văn trong bài thực hành cho thấy bức tường lộn ngược?
:::

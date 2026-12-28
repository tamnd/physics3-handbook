---
title: "Thực hành: ảnh nhiễu xạ và biến đổi Fourier"
source: content/E3-optics/11-fourier-optics/06-fop-milestone-lab.md
source_hash: "622847ef"
translator: agent
reviewed_by: ""
---

Chương này khẳng định rằng ảnh nhiễu xạ là bình phương của một biến đổi Fourier, $|T|^2$. Chương 10 đã kiểm tra vị trí các khoảng tối của khe (@sec:dif-hair-lab). Vậy giữa các khoảng tối, hình dạng ảnh nhiễu xạ có theo $|T|^2$ không? Bài thực hành này đo độ cao các vân của khe từ một ảnh chụp bằng điện thoại. Sau đó bài kiểm tra các chấm sáng của cách tử. Bài cũng kiểm tra các chấm sáng của lưới trong mặt phẳng tiêu của kính đọc sách. Các bảng của mục này là số đọc mô phỏng, không phải phép đo, và @fig:fop-lab-setup cho thấy cách bố trí.

::: figure fig:fop-lab-setup {fig=e3-11-lab-setup width=1}
Cách bố trí, không theo tỉ lệ. (a) Nhìn từ trên xuống: bút laser, khe làm từ hai lưỡi dao cạo, và tờ giấy trên tường cách một khoảng $L$. Thước kẻ được dán dưới ảnh nhiễu xạ. Điện thoại đặt trên chồng sách chụp tờ giấy từ bên cạnh chùm tia. (b) Lưới: lưới dây của cái rây lọc trà áp vào một mắt kính đọc sách. Tờ giấy đặt trong mặt phẳng tiêu của mắt kính, cách mắt kính một khoảng $f$.
:::

## Mô hình

Với khe rộng $a$, @eq:fop-slit và @eq:fop-wall cho độ rọi năng lượng trên tường:
$$ \frac{I}{I_0} = \left(\frac{\sin(\pi aX/\lambda L)}{\pi aX/\lambda L}\right)^2 . $$
Các vân bên có đỉnh cao bằng 0,047; 0,016 và 0,008 lần tâm. Các đỉnh nằm gần $X = 1{,}43$, 2,46 và 3,47 lần $\lambda L/a$ tính từ tâm.

Điện thoại không lưu độ rọi năng lượng. Nó lưu giá trị điểm ảnh $p$ từ 0 tới 255, được mã hóa sao cho các tông tối có nhiều giá trị hơn. Trong cách mã hóa thông dụng của điện thoại, độ rọi năng lượng gần bằng $(p/255)^{2{,}2}$, theo đơn vị của một điểm ảnh trắng. Vậy điểm ảnh 128 có độ rọi năng lượng bằng 0,22 lần điểm ảnh trắng, chứ không phải một nửa. Hãy trừ đi giá trị tối của phòng, đo theo cùng cách, trước khi chia cho tâm.

Cách tử gửi các chấm sáng tới các góc $\sin\theta = m\lambda/d$. Trên tường, hai chấm bậc $m$ cách nhau $2X = 2L\tan\theta$. Với lưới, kính đọc sách đóng vai thấu kính của @sec:fop-lens. Kính $+2{,}0$ điôp có $f = \qty{0.50}{m}$. Khi đó lưới dây có các lỗ mở cách nhau \qty{0.25}{mm} cho các chấm cách nhau $\lambda f/d = \qty{1.30}{mm}$ trong mặt phẳng tiêu.

::: lab lab:fop-patterns (Ảnh nhiễu xạ và biến đổi Fourier) {kind=home kit=optics}
*Mục tiêu.* Chụp ảnh nhiễu xạ của khe, và so sánh độ cao các vân với $|T|^2$. Đo các chấm sáng của cách tử, và tìm chu kì của cách tử. Tìm chu kì của lưới dây từ các chấm sáng trong mặt phẳng tiêu của thấu kính.

*Dụng cụ.* Bút laser đỏ loại 2, công suất dưới 1 mW, bước sóng \qty{650}{nm} ghi trên nhãn. Hai lưỡi dao cạo và một tờ giấy in, để làm khe như ở @sec:dif-hair-lab. Tấm bìa có lỗ rộng khoảng \qty{10}{mm}, và băng dính. Tấm cách tử 100 vạch trên milimét. Kính đọc sách $+2{,}0$ điôp. Cái rây lọc trà có lưới dây mịn. Điện thoại khóa được độ phơi sáng, và một chương trình xử lý ảnh miễn phí, chẳng hạn ImageJ. Thước dây, thước kẻ chia milimét, vài tờ giấy A4 và vài cuốn sách làm giá đỡ.

*Các bước.*

1. Làm khe bằng hai lưỡi dao cạo trên tấm bìa, với một tờ giấy làm miếng đệm. Đặt khe cách tờ giấy trên tường \qty{2.00}{m}, với chùm tia vuông góc với tờ giấy.
2. Dán thước kẻ lên tường, thấp hơn ảnh nhiễu xạ một chút. Làm tối phòng.
3. Đặt điện thoại trên chồng sách cạnh chùm tia, và hướng thẳng vào tờ giấy. Tắt đèn flash và chế độ dải tương phản động rộng. Giảm độ phơi sáng cho tới khi không điểm ảnh nào ở tâm bị trắng.
4. Chụp ảnh. Chụp thêm một ảnh khi tắt laser, để lấy giá trị tối.
5. Trong chương trình xử lý ảnh, kẻ một đường dọc giữa ảnh nhiễu xạ và đọc các giá trị điểm ảnh dọc đường ấy. Dùng thước kẻ trong ảnh để đổi điểm ảnh ra milimét.
6. Đổi mỗi giá trị bằng $(p/255)^{2{,}2}$, trừ đi giá trị tối, rồi chia cho tâm. So sánh đỉnh các vân với mô hình.
7. Đặt cách tử vào chùm tia, cách tường \qty{1.00}{m}. Dán hai tờ A4 đặt ngang cạnh nhau, được bề rộng \qty{594}{mm}. Đánh dấu các chấm, và đo $2X$ cho mỗi bậc.
8. Cầm kính đọc sách trong chùm tia, với lưới dây áp phẳng vào một mắt kính. Tìm khoảng cách tại đó tờ giấy cho thấy các chấm nhỏ nhất. Đo khoảng cách ấy, và bề rộng của mười khoảng giữa các chấm.
9. Hướng kính về phía cửa sổ ở đầu kia căn phòng, và dịch tờ giấy cho tới khi thấy ảnh sắc nét của cửa sổ. Khoảng cách đó là $f$. Dùng kính lúp đếm số lỗ mở của lưới dây trên \qty{10}{mm}.

::: safety
Laser là bút đỏ loại 2, dưới 1 mW. Không bao giờ nhìn thẳng vào chùm tia hay dọc theo chùm tia. Cũng không nhìn vào ánh phản xạ từ kính, cách tử hay điện thoại. Giữ chùm tia thấp hơn tầm mắt, và tắt laser mỗi khi dịch chuyển bất cứ thứ gì. Lưỡi dao cạo rất sắc. Hãy cầm vào sống dao, và dán băng dính lên cạnh sắc khi làm xong. Không bao giờ dùng kính để hội tụ ánh nắng Mặt Trời.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các giá trị ở @tbl:fop-lab-slit và @tbl:fop-lab-grating là mô phỏng, không phải phép đo. Chúng được tính từ ảnh nhiễu xạ chính xác của khe rộng \qty{102}{\micro m} và cách tử 100 vạch trên milimét, ở \qty{650}{nm}. Sai số cỡ một lần đo cẩn thận ở nhà được thêm vào. Hãy tự đo và dùng số của chính bạn.

| Vân | Giữa | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| $X$ (mm) | 0 | 18 | 31 | 44 |
| Giá trị điểm ảnh $p$ | 246 | 60 | 40 | 28 |
| Tỉ số thô so với tâm | 1 | 0,24 | 0,16 | 0,11 |
| $I/I_0$, từ $(p/255)^{2{,}2}$ | 1 | 0,044 | 0,018 | 0,008 |
| $I/I_0$, mô hình | 1 | 0,047 | 0,016 | 0,008 |

: Đỉnh mô phỏng của các vân của khe trên bức tường cách \qty{2.00}{m}, đọc từ một ảnh chụp. Giá trị tối của phòng là $p = 8$. {#tbl:fop-lab-slit}

Các giá trị điểm ảnh thô cho rằng vân thứ nhất có một phần tư ánh sáng của tâm. Sau khi đổi, vân này có 0,044, gần với mô hình (@fig:fop-lab-profile). Các đỉnh nằm ở 18, 31 và \qty{44}{mm}. Với $\lambda L/a = \qty{12.7}{mm}$, mô hình đặt chúng ở 18,2; 31,3 và \qty{44.2}{mm}. Các khoảng tối trong ảnh cho một đường thẳng với hệ số góc \qty{25.5}{mm}, như ở @sec:dif-hair-lab, nên $a = \qty{102}{\micro m}$.

::: figure fig:fop-lab-profile {fig=e3-11-lab-profile width=1}
Phân bố của khe từ ảnh chụp mô phỏng ở @tbl:fop-lab-slit, không phải phép đo. (a) Các giá trị điểm ảnh dọc theo ảnh nhiễu xạ, như điện thoại lưu chúng. (b) Cùng các giá trị ấy đổi ra độ rọi năng lượng, theo đơn vị của tâm, so với mô hình $|T|^2$ cho khe rộng \qty{102}{\micro m} (đường liền). Trục đứng của (b) dừng ở 0,06, để các vân bên hiện rõ.
:::

| Bậc $m$ | 1 | 2 | 3 |
| --- | --- | --- | --- |
| $2X$ (mm) | 130 | 263 | 397 |
| $d$ (\unit{\micro m}) | 10,02 | 9,97 | 10,02 |

: Khoảng cách mô phỏng giữa hai chấm bậc $m$ của cách tử đặt cách tường \qty{1.00}{m}, và chu kì tính từ $d = m\lambda/\sin\theta$ với $\tan\theta = X/L$. {#tbl:fop-lab-grating}

Ba bậc của @tbl:fop-lab-grating cùng cho $d = \qty{10.00}{\micro m}$, sai khác trong 0,3 phần trăm. Đó là 100 vạch trên milimét. Lưới cho các chấm nhỏ nhất ở \qty{0.50}{m} sau kính, cũng là chỗ cửa sổ hiện sắc nét. Mười khoảng giữa các chấm trải dài \qty{13.2}{mm}. Vậy các chấm cách nhau \qty{1.32}{mm}, và lưới dây có chu kì
$$ d = \frac{\lambda f}{\qty{1.32}{mm}} = \frac{650 \times 10^{-9}\,\mathrm{m} \times 0.50\,\mathrm{m}}{1.32 \times 10^{-3}\,\mathrm{m}} = \qty{0.246}{mm} . $$
Phép đếm cho 40 lỗ mở trên \qty{10}{mm}, tức \qty{0.25}{mm}. Trên bức tường cách \qty{2.0}{m}, không có kính, các chấm sẽ cách nhau \qty{5.2}{mm}. Thấu kính đưa ảnh nhiễu xạ ở xa về \qty{0.50}{m}, như @sec:fop-lens đã nói.

*Độ bất định.* Nghi ngờ lớn nhất là cách mã hóa của điện thoại. Lũy thừa 2,2 gần với cách mã hóa thông dụng. Nhưng điện thoại cũng có thể uốn các tông màu cho đẹp mắt. Hãy kiểm tra điều này bằng hai ảnh có thời gian phơi sáng khác nhau 2 lần. Sau khi đổi, mọi giá trị phải tăng gấp đôi. Đỉnh các vân được đọc tới khoảng một giá trị điểm ảnh, tức 5 phần trăm với vân thứ ba. Bước sóng trên nhãn có thể lệch \qty{5}{nm}, tức 0,8 phần trăm. Sai số này đi vào $a$, $d$ và lưới dây như nhau. Tiêu cự của kính, tìm từ cửa sổ, chính xác tới khoảng \qty{1}{cm}, tức 2 phần trăm.

*Mở rộng.* Chụp ảnh nhiễu xạ của một sợi tóc, như ở @sec:dif-hair-lab. Bên ngoài vân sáng giữa, các vân của sợi tóc phải theo cùng đường cong như khe có cùng độ rộng (@sec:dif-babinet). Sau đó đặt lưới dây trước kính, cách kính \qty{0.625}{m}, để kính tạo ảnh của lưới trên bức tường cách mặt phẳng tiêu \qty{2.0}{m}. Dùng khe hở làm từ hai dải giấy để chỉ cho hàng chấm giữa đi qua, rồi quan sát ảnh (@exr:fop-lab-mesh).

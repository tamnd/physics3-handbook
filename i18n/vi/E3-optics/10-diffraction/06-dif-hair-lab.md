---
title: "Thực hành: độ rộng của sợi tóc"
source: content/E3-optics/10-diffraction/06-dif-hair-lab.md
source_hash: "c10934e0"
translator: agent
reviewed_by: ""
---

Sợi tóc quá mảnh để đo bằng thước kẻ, còn thước panme ở trường chỉ đọc tới \qty{0.01}{mm}. Ảnh nhiễu xạ của sợi tóc trong chùm sáng laser cho kết quả tốt hơn nhiều. Theo @sec:dif-babinet, các khoảng tối cách nhau $\lambda L/a$, nên một thước dây trên tường cho độ rộng $a$. Bài thực hành này đo theo cách đó một sợi tóc và một khe làm từ hai lưỡi dao cạo, với mười khoảng tối mỗi bên. Các bảng của mục này là số đọc mô phỏng, không phải phép đo, và @fig:dif-lab-setup cho thấy cách bố trí.

::: figure fig:dif-lab-setup {fig=e3-10-lab-setup width=1}
Cách bố trí nhìn từ trên xuống, không theo tỉ lệ. Chùm sáng của bút laser gặp một sợi tóc dán ngang qua lỗ trên tấm bìa. Trên tờ giấy dán ở tường, cách sợi tóc một khoảng $L$, ảnh nhiễu xạ chạy vuông góc với sợi tóc. Hai khoảng tối bậc $m$ bên trái và bên phải cách nhau một khoảng $D_m$. Vật chặn chùm sáng trên tấm kính giữ cho chùm sáng đi thẳng không rơi vào tờ giấy.
:::

## Mô hình

Các khoảng tối của sợi tóc nằm ở các độ cao $y_m = m\lambda L/a$ của @eq:dif-hair-zeros, ở cả hai bên tâm. Chùm sáng đi thẳng che mất tâm, nên hãy đo ngang qua tâm. Hai khoảng tối bậc $m$ bên trái và bên phải cách nhau một khoảng $D_m = 2y_m$:
$$ D_m = \frac{2\lambda L}{a}\,m . $$
Vậy $D_m$ tăng tỉ lệ với $m$, với hệ số góc $s = 2\lambda L/a$. Đường thẳng qua mười điểm cho hệ số góc, và độ rộng là
$$ a = \frac{2\lambda L}{s} . $$ {#eq:dif-lab-width}
Đường thẳng qua nhiều điểm tốt hơn một khoảng tối riêng lẻ. Nó lấy trung bình sai số của các dấu bút chì. Tâm đặt sai hay thước dây bị xê dịch cũng không làm đổi hệ số góc của đường thẳng.

Theo @sec:dif-slit, khe làm từ hai lưỡi dao cạo cho cùng ảnh nhiễu xạ, với các điểm không ở cùng chỗ. Nên cùng các bước đó đo được khe. Một tờ giấy in đặt khoảng hở giữa hai lưỡi dao. Một ram 500 tờ giấy văn phòng thông thường dày khoảng \qty{50}{mm}, nên mỗi tờ dày khoảng \qty{0.10}{mm}.

Có thể đo tới bậc bao nhiêu? Ở \qty{2.00}{m}, sợi tóc dày \qty{74}{\micro m} đặt khoảng tối thứ mười cách tâm \qty{176}{mm}, ở góc $\theta = 0{,}088$. Ở đó $\sin\theta$ và $\tan\theta$ chênh nhau 0,4 phần trăm. Ở xa như vậy các vân rất yếu, nên phòng phải tối.

::: lab lab:dif-hair-width (Độ rộng của sợi tóc) {kind=home kit=optics}
*Mục tiêu.* Chiếu laser vào một sợi tóc. Đo khoảng cách giữa hai khoảng tối cùng bậc ở hai bên ảnh nhiễu xạ, cho các bậc từ 1 tới 10. Vẽ các khoảng cách theo bậc, và tìm độ rộng của sợi tóc từ hệ số góc, với @eq:dif-lab-width. Làm tương tự cho khe làm từ hai lưỡi dao cạo.

*Dụng cụ.* Bút laser đỏ loại 2, công suất dưới 1 mW, bước sóng \qty{650}{nm} ghi trên nhãn. Một sợi tóc dài khoảng \qty{10}{cm}. Hai lưỡi dao cạo mới loại một lưỡi sắc, và một tờ giấy in. Tấm bìa khoảng \qty{10}{cm} mỗi cạnh, có lỗ rộng khoảng \qty{10}{mm} ở giữa, và băng dính. Thước dây \qty{3}{m}, thước kẻ, bút chì, bốn tờ giấy trắng và vài cuốn sách làm giá đỡ. Một mẩu băng dính đen nhỏ dán trên tấm kính, chẳng hạn kính của khung ảnh, làm vật chặn chùm sáng. Phòng tối có một bức tường trống.

*Các bước.*

1. Kéo thẳng sợi tóc và dán ngang qua lỗ trên tấm bìa. Dựng tấm bìa thẳng đứng trên bàn.
2. Đặt laser lên chồng sách, sau tấm bìa khoảng \qty{10}{cm}, sao cho chùm sáng chiếu vào sợi tóc. Dán cố định laser.
3. Dán hai tờ giấy trắng nối cạnh nhau, rồi dán lên tường. Ảnh nhiễu xạ rộng hơn một tờ giấy. Dùng thước dây đo khoảng cách $L = \qty{2.00}{m}$ từ sợi tóc tới tờ giấy, và dịch bàn cho tới khi đúng khoảng cách.
4. Làm tối phòng. Xoay tấm bìa cho tới khi hàng đốm sáng trên tờ giấy nằm ngang. Dựng vật chặn chùm sáng trước bức tường, sao cho mẩu băng dính che chùm sáng đi thẳng.
5. Dùng bút chì đánh dấu điểm giữa của mỗi khoảng tối, mười khoảng mỗi bên. Đếm các khoảng tối từ tâm ra ngoài ở cả hai bên.
6. Gỡ giấy xuống. Dùng thước dây đo $D_m$, khoảng cách giữa hai dấu bậc $m$, với $m$ từ 1 tới 10.
7. Đặt hai lưỡi dao cạo lên tấm bìa ở hai bên lỗ, hai cạnh sắc quay vào nhau. Kẹp một mẩu giấy in giữa hai cạnh, đẩy hai lưỡi dao áp sát vào giấy, rồi dán cố định. Rút giấy ra. Lặp lại các bước 3 tới 6 với giấy mới.

::: safety
Laser là bút đỏ loại 2, dưới 1 mW. Không bao giờ nhìn thẳng vào chùm sáng. Chỉ nhìn vào tờ giấy khi chùm sáng đi thẳng đã rơi vào vật chặn. Giữ chùm sáng thấp hơn tầm mắt, và tắt laser mỗi khi dịch chuyển bất cứ thứ gì. Lưỡi dao cạo rất sắc. Hãy cầm vào sống dao, dán băng dính lên cạnh sắc khi làm xong, và cất xa tầm tay trẻ em.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các khoảng cách ở @tbl:dif-lab-gaps là số đọc mô phỏng, không phải phép đo. Chúng được tính từ các góc chính xác $\sin\theta = m\lambda/a$, với $y_m = L\tan\theta$, cho sợi tóc dày \qty{74}{\micro m} và khe rộng \qty{100}{\micro m}. Sai số khoảng \qty{1}{mm} được thêm vào, và các khoảng cách được làm tròn tới milimét. Hãy tự đo và dùng số của chính bạn.

| $m$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $D_m$, sợi tóc (mm) | 35 | 72 | 105 | 142 | 176 | 211 | 248 | 282 | 317 | 353 |
| $D_m$, khe (mm) | 25 | 51 | 79 | 102 | 130 | 154 | 183 | 208 | 236 | 260 |

: Khoảng cách mô phỏng giữa hai khoảng tối bậc $m$ ở hai bên ảnh nhiễu xạ. Bức tường ở $L = \qty{2.00}{m}$, và ánh sáng có bước sóng \qty{650}{nm}. {#tbl:dif-lab-gaps}

Các điểm của sợi tóc nằm trên một đường thẳng đi qua gốc tọa độ, đúng như mô hình (@fig:dif-lab-gaps (b)). Đường thẳng khớp với mười điểm có hệ số góc $s = \qty{35.24}{mm}$, với sai số \qty{0.09}{mm}. Tung độ gốc tại $m = 0$ là \qty{0.3}{mm}, gần bằng không. Khi đó @eq:dif-lab-width cho
$$ a = \frac{2 \times 650 \times 10^{-9}\,\mathrm{m} \times 2.00\,\mathrm{m}}{35.24 \times 10^{-3}\,\mathrm{m}} = \qty{73.8}{\micro m} . $$
Khe cho hệ số góc \qty{26.19}{mm}, với sai số \qty{0.14}{mm}, và độ rộng \qty{99.3}{\micro m}. Đó đúng là độ dày của một tờ giấy.

::: figure fig:dif-lab-gaps {fig=e3-10-lab-gaps width=1}
Độ rộng của sợi tóc, từ số đọc mô phỏng ở @tbl:dif-lab-gaps, không phải phép đo. (a) Ảnh nhiễu xạ của sợi tóc dày \qty{74}{\micro m} trên bức tường cách \qty{2.00}{m}, tính toán. Các khoảng tối được đánh số, và chùm sáng đi thẳng bị chặn. (b) Khoảng cách $D_m$ giữa hai khoảng tối bậc $m$ theo $m$, cho sợi tóc (chấm tròn) và khe (hình vuông), cùng các đường thẳng khớp.
:::

*Độ bất định.* Phép khớp cho hệ số góc với sai số 0,3 phần trăm. Nhãn của bút ghi \qty{650}{nm}, nhưng bước sóng thật có thể lệch khoảng \qty{5}{nm}, tức 0,8 phần trăm. Sai số \qty{1}{cm} của $L$ thêm 0,5 phần trăm. Gộp lại, chúng cho $a = 73{,}8 \pm \qty{0.7}{\micro m}$. Đường thẳng còn dùng $\tan\theta \approx \sin\theta$, làm các điểm ngoài xa cách nhau hơi quá xa. Vì thế hệ số góc lớn hơn giá trị đúng 0,4 phần trăm, và độ rộng nhỏ hơn 0,4 phần trăm. Sợi tóc không tròn hẳn, và độ rộng thay đổi dọc theo sợi. Hãy đo thêm ở hai chỗ khác dọc sợi tóc, và ở sợi tóc thứ hai trên cùng mái đầu, để xem thay đổi bao nhiêu.

*Đối chiếu với khảo sát.* Loussouarn và cộng sự đã đo tóc của 823 thanh niên ở nhiều nước [@loussouarn2016]. Độ rộng điển hình trải từ $69 \pm \qty{8}{\micro m}$ ở một nhóm người Pháp tới $89 \pm \qty{7}{\micro m}$ ở một nhóm người Trung Quốc. Sợi tóc mô phỏng dày \qty{73.8}{\micro m} nằm trong khoảng này. Thước panme đọc tới \qty{0.01}{mm} sẽ cho 0,07 hoặc \qty{0.08}{mm}, kém chính xác hơn laser mười lần.

*Mở rộng.* Đo tóc của từng người trong nhà, và so với khảo sát. Đo một sợi dây mảnh hay một sợi dây câu cá, và so với độ rộng ghi trên nhãn. Dùng hai tờ giấy làm miếng đệm của khe, và kiểm tra rằng hệ số góc giảm một nửa (@exr:dif-lab-slit).

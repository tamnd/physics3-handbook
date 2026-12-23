---
title: "Thực hành: góc Brewster từ màn hình"
source: content/E3-optics/06-fresnel/06-frs-brewster-lab.md
source_hash: "38f8b71d"
translator: agent
reviewed_by: ""
---

Brewster đo góc phân cực của nhiều vật bằng mắt [@brewster1815]. Bài thực hành này lặp lại phép đo của ông với màn hình máy tính xách tay, một tấm kính và tấm phân cực. Ảnh phản xạ của màn hình trắng trong tấm kính tối đi ở một độ cao của mắt. Khi đó hai độ dài cho ra chiết suất. Phần thứ hai đo cùng chiết suất này từ ánh sáng mà tấm kính cho qua dọc theo pháp tuyến. Các bảng của mục này là số đo mô phỏng, không phải phép đo. @fig:frs-lab-setup vẽ cách bố trí.

::: figure fig:frs-lab-setup {fig=e3-06-lab-setup width=1 interactive=frs-brewster}
Cách bố trí nhìn từ bên cạnh, không theo tỉ lệ. Tấm kính nằm phẳng trên tấm vải đen. Máy tính xách tay đặt phía sau, trên màn hình có một cửa sổ trắng. Mắt nhìn ảnh phản xạ của màn hình qua tấm phân cực có trục thẳng đứng. Tia sáng phản xạ tại điểm O, ở góc $\theta_1$ so với pháp tuyến. Mắt ở độ cao $h$ trên tấm kính và cách O một khoảng $x$ dọc theo mặt bàn. Trong hình động, hãy nâng hạ mắt và xoay tấm phân cực. Ánh sáng phản xạ tắt ở góc Brewster khi tấm phân cực chỉ cho qua ánh sáng p.
:::

## Mô hình

Mặt tấm kính nằm ngang, nên mặt phẳng tới thẳng đứng. Kính phân cực có trục thẳng đứng chỉ cho qua phần p của ánh sáng phản xạ. Ở góc Brewster, phần này bằng không, dù phản xạ ở mặt nào của tấm kính (@sec:frs-brewster). Vậy ảnh phản xạ nhìn qua kính phân cực tối nhất ở $\theta_\mathrm{B}$, dù ánh sáng màn hình phân cực thế nào. Nhìn từ mắt, điểm O nằm ở góc $\theta_1$ so với phương thẳng đứng, với $\tan\theta_1 = x/h$. Tại điểm tối nhất, @eq:frs-brewster cho
$$ n = \tan\theta_\mathrm{B} = \frac{x}{h} . $$ {#eq:frs-lab-model}

Góc tối khá rộng. Với thủy tinh có $n = 1{,}52$, $R_\mathrm{p}$ ở dưới $0{,}0008$ từ $54^\circ$ đến $59^\circ$, trong khi $R_\mathrm{s}$ khoảng 0,15 (@fig:frs-lab-dark). Mắt không phân biệt được những giá trị nhỏ như vậy, nên mỗi số đọc sai lệch một hai độ. Lấy nhiều số đọc rồi tính trung bình sẽ giảm sai số này.

Phần thứ hai không cần góc. Theo @eq:frs-sheet, dọc theo pháp tuyến, tấm kính cho qua phần $T_\text{tấm} = (1 - R)/(1 + R)$ của ánh sáng. Giải ra $R$, rồi @eq:frs-normal-rt cho chiết suất,
$$ R = \frac{1 - T_\text{tấm}}{1 + T_\text{tấm}} , \qquad n = \frac{1 + \sqrt{R}}{1 - \sqrt{R}} . $$ {#eq:frs-lab-t}

::: lab lab:frs-brewster-screen (Góc Brewster từ màn hình máy tính xách tay) {kind=home kit=optics}
*Mục tiêu.* Nhìn qua tấm phân cực, tìm độ cao của mắt để ảnh phản xạ của màn hình trong kính tối nhất. Tìm chiết suất của thủy tinh từ @eq:frs-lab-model. Đo ánh sáng mà tấm kính cho qua dọc theo pháp tuyến, và tìm lại chiết suất từ @eq:frs-lab-t.

*Dụng cụ.* Một máy tính xách tay. Một tấm kính lấy từ khung ảnh, cỡ \qty{15}{cm} nhân \qty{20}{cm}, các mép được dán băng dính. Một tấm vải tối màu hoặc tờ giấy đen lớn hơn tấm kính. Tấm phân cực trong bộ dụng cụ. Một thước dây, một miếng nhãn dán nhỏ, và một người giúp nếu có. Cho phần thứ hai: một điện thoại có ứng dụng miễn phí phyphox, ứng dụng này đọc cảm biến ánh sáng gần camera trước.

*Các bước.*

1. Trải tấm vải lên bàn, rồi đặt tấm kính nằm phẳng trên vải, gần mép bàn. Dán miếng nhãn vào giữa tấm kính để đánh dấu điểm O.
2. Đặt máy tính xách tay phía sau tấm kính, màn hình hơi ngả ra sau. Mở một cửa sổ trắng phủ kín màn hình ở độ sáng cao nhất, và tắt chế độ tự chỉnh độ sáng.
3. Nhắm một mắt, và cầm tấm phân cực trước mắt đang mở, với một cạnh thẳng đứng. Nhìn ảnh phản xạ của màn hình trong tấm kính, cạnh miếng nhãn.
4. Xoay tấm phân cực quanh đường ngắm cho tới khi ảnh phản xạ tối nhất, rồi giữ nguyên. Lúc này trục của tấm thẳng đứng, vì $R_\mathrm{p}$ nhỏ hơn $R_\mathrm{s}$ ở mọi góc.
5. Giữ mắt cách O một khoảng $x = \qty{40}{cm}$ dọc theo mặt bàn. Từ từ đưa mắt lên xuống, và tìm độ cao mà ở đó ảnh phản xạ gần miếng nhãn tối nhất. Nhờ người giúp đo độ cao $h$ của mắt so với tấm kính.
6. Lặp lại bước 5 tám lần, lần lượt đi từ trên xuống và từ dưới lên, và không nhìn các số đọc trước đó.
7. Ở độ cao tối, xoay tấm phân cực $90^\circ$, và so sánh độ sáng của ảnh phản xạ.
8. Cho phần thứ hai, đặt điện thoại ngửa mặt lên bàn dưới ngọn đèn, và mở phép đo *Light* của phyphox. Đọc độ rọi ba lần. Giữ tấm kính nằm ngang cách cảm biến \qty{5}{cm}, rồi đọc thêm ba lần. Đừng để tay che bóng lên cảm biến.

::: safety
Bài thực hành không dùng laser và không dùng điện lưới, trừ bộ sạc của máy tính xách tay. Mép kính dễ gây đứt tay: giữ băng dính trên cả bốn mép, và không ấn lên tấm kính. Nếu tấm kính vỡ, hãy nhặt các mảnh bằng vải dày, không nhặt bằng tay trần. Để chất lỏng xa máy tính xách tay.
:::
:::

## Phân tích

*Số đo mô phỏng.* Các số đọc ở @tbl:frs-lab-readings và ở phần thứ hai là số đo mô phỏng, không phải phép đo. Chúng được tính cho thủy tinh có $n = 1{,}52$, với sai số ngẫu nhiên khoảng $1{,}5^\circ$ ở mỗi góc tối. Các độ cao được làm tròn tới \qty{0.5}{cm}. Hãy tự làm và dùng số liệu của chính bạn.

| Lần đọc | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h$ (cm) | 26,0 | 29,0 | 28,0 | 26,0 | 24,0 | 26,0 | 29,0 | 26,0 |

: Số đo mô phỏng độ cao của mắt trên tấm kính khi ảnh phản xạ tối nhất, ở khoảng cách $x = \qty{40.0}{cm}$ từ O. {#tbl:frs-lab-readings}

Độ cao trung bình là $\bar h = \qty{26.75}{cm}$, và các số đọc tản mát với độ lệch chuẩn \qty{1.75}{cm}. Sai số của giá trị trung bình là $1{,}75/\sqrt{8} = \qty{0.62}{cm}$. @eq:frs-lab-model cho $n = 40{,}0/26{,}75 = 1{,}495$, và $\theta_\mathrm{B} = 56{,}2^\circ$. Độ cao góp sai số tương đối $0{,}62/26{,}75 = 2{,}3$ phần trăm vào $n$. Khoảng cách, đọc chính xác tới \qty{0.5}{cm}, góp thêm 1,3 phần trăm. Gộp lại, ta có $n = 1{,}50 \pm 0{,}04$ (@fig:frs-lab-dark).

::: figure fig:frs-lab-dark {fig=e3-06-lab-dark width=1}
Số đo mô phỏng ở @tbl:frs-lab-readings, không phải phép đo. (a) $R_\mathrm{p}$ theo $\theta_1$ với thủy tinh có $n = 1{,}52$, ở thang cho thấy thung lũng tối rộng gần $56{,}7^\circ$. (b) Tám góc tối $\arctan(x/h)$, góc $56{,}2^\circ$ ứng với độ cao trung bình, và dải sai số của giá trị trung bình.
:::

Kính cửa sổ có $n \approx 1{,}52$, nên kết quả khớp trong phạm vi sai số. Ở độ cao tối, xoay tấm phân cực $90^\circ$ làm ảnh phản xạ sáng lên. Khi đó tấm cho qua ánh sáng s, với $R_\mathrm{s} \approx 0{,}15$ ở mỗi mặt.

Ở phần thứ hai, điện thoại mô phỏng đọc được \qty{352}{lx}, \qty{354}{lx} và \qty{351}{lx} khi không có tấm kính. Khi có tấm kính, nó đọc được \qty{324}{lx}, \qty{325}{lx} và \qty{323}{lx}. Vậy $T_\text{tấm} = 324{,}0/352{,}33 = 0{,}9196$, và @eq:frs-lab-t cho $R = 0{,}0419$ và $n = 1{,}515$. Khi $T_\text{tấm}$ thay đổi 0,003, cỡ sai số làm tròn của số đọc, $n$ thay đổi khoảng 0,013.

*Độ bất định.* Hai phương pháp có điểm yếu khác nhau. Góc tối khá rộng, nên mắt chỉ tìm được nó với sai lệch một hai độ. Bù lại, sự hấp thụ của thủy tinh không ảnh hưởng. Phần thứ hai chính xác hơn, nhưng coi toàn bộ ánh sáng bị mất là ánh sáng phản xạ. Kính cửa sổ có mép xanh lục hấp thụ một ít ánh sáng. Hấp thụ 1 phần trăm làm $T_\text{tấm}$ giảm 0,009 và làm chiết suất ở @eq:frs-lab-t tăng khoảng 0,04. Nếu hai kết quả lệch nhau cỡ đó, thủy tinh có hấp thụ. Ánh sáng đèn cũng tới cảm biến từ nhiều hướng, không chỉ dọc theo pháp tuyến.

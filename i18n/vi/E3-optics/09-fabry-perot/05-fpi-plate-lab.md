---
title: "Thực hành: các vân tròn của bản thủy tinh"
source: content/E3-optics/09-fabry-perot/05-fpi-plate-lab.md
source_hash: "acda8149"
translator: agent
reviewed_by: ""
---

Tấm kính cửa sổ là một etalon có độ mịn thấp, với hai mặt, mỗi mặt phản xạ 4 phần trăm. Ánh sáng tỏa ra từ một điểm cho các vân tròn trong ánh sáng mà tấm kính gửi trở lại. Bài thực hành này đo bán kính của các vân và từ đó tìm chiết suất của thủy tinh. Bài cần bút laser, thấu kính tiêu cự ngắn và một tấm kính cửa sổ. Các bảng của mục này là số đọc mô phỏng, không phải phép đo, và @fig:fpi-lab-setup cho thấy cách bố trí.

::: figure fig:fpi-lab-setup {fig=e3-09-lab-setup width=1}
Cách bố trí nhìn từ bên cạnh, không theo tỉ lệ. Thấu kính tiêu cự ngắn hội tụ chùm tia của bút laser tại một điểm trong lỗ nhỏ trên tấm bìa trắng. Từ đó ánh sáng tỏa tới bản thủy tinh cách tấm bìa $L$. Ánh sáng phản xạ ở hai mặt dường như đến từ ảnh của tiêu điểm, ở sau bản một khoảng $L$. Nó tạo các vân tối trên tấm bìa, cách ảnh này $D = 2L$.
:::

## Mô hình

Bản có độ dày $d$ và chiết suất $n$. Ánh sáng tới bản dưới góc $\theta$ đi qua thủy tinh dưới góc nhỏ hơn $\theta'$, với $\sin\theta = n\sin\theta'$. Mỗi mặt gửi trở lại một chùm khoảng 4 phần trăm, hai chùm gần bằng nhau về cường độ. Chùm từ mặt sau có quang lộ thêm $2nd\cos\theta'$ như ở màng mỏng, theo @eq:ifr-film-path. Phản xạ ở mặt trước đổi dấu, còn phản xạ ở mặt sau thì không. Vậy hai chùm triệt tiêu nhau và để lại vân tối ở nơi
$$ 2nd\cos\theta' = m\lambda . $$
Đây là điều kiện cho đỉnh trong @eq:fpi-peaks. Ánh sáng không bị gửi trở lại thì đi qua bản. Vậy các vân tối của ánh sáng phản xạ nằm ở chỗ ánh sáng truyền qua có đỉnh.

::: derivation der:fpi-plate-rings (Bán kính các vân tròn của bản)
Theo các bước của @der:fpi-rings. Ở tâm, bậc giao thoa là $m_0 = 2nd/\lambda = m_1 + q$, với $m_1$ là số nguyên lớn nhất dưới $m_0$ và $q$ là phần lẻ. Vân tối thứ $p$ có bậc $m_1 - (p - 1)$.

Các góc nhỏ, nên $\theta' \approx \theta/n$ và $\cos\theta' \approx 1 - \theta^2/(2n^2)$. Điều kiện trở thành $m_0[1 - \theta_p^2/(2n^2)] = m_1 - (p - 1)$. Vậy $\theta_p^2 = 2n^2(p - 1 + q)/m_0$. Với $m_0 = 2nd/\lambda$, thừa số $2n^2/m_0$ là $n\lambda/d$. Vân ở góc $\theta_p$ rơi trên tấm bìa ở bán kính $r_p = D\theta_p$, nên
$$ r_p^2 = \frac{D^2 n\lambda}{d}\,(p - 1 + q) . $$ {#eq:fpi-plate-rings}
:::

Như trong @eq:fpi-rings, bình phương các bán kính tăng theo những bước bằng nhau. Bước là $S = D^2n\lambda/d$. Bước chứa tỉ số $n/d$, nên các vân cho chiết suất nếu thước kẹp cho độ dày:
$$ n = \frac{Sd}{D^2\lambda} . $$ {#eq:fpi-plate-index}
Ngược lại, nếu đã biết chiết suất, cùng bước đó cho độ dày.

Lấy kính cửa sổ dày \qty{4.00}{mm} với $n = 1{,}52$, ánh sáng đỏ \qty{650}{nm}, và $D = \qty{2.00}{m}$. Bước là $S = (\qty{2.00}{m})^2 \times 1{,}52 \times \qty{650e-9}{m}/\qty{4.00e-3}{m} = \qty{988}{mm^2}$. Khi đó vân thứ tám có bán kính khoảng \qty{85}{mm}, ở góc $\theta = 0{,}043$. Nón ánh sáng từ tiêu điểm phải rộng ít nhất bằng chừng ấy, nên thấu kính phải có tiêu cự ngắn. Các vân này đến từ hai chùm cùng cường độ, nên chúng tối hẳn ở giữa nhưng rộng và mờ. Bản có $F = 0{,}17$, ứng với đường cong thoải của @fig:fpi-airy.

::: lab lab:fpi-glass-plate (Các vân tròn của bản thủy tinh) {kind=home kit=optics}
*Mục tiêu.* Đo bán kính các vân tối mà bản thủy tinh gửi trở lại từ một điểm sáng laser. Vẽ $r_p^2$ theo số thứ tự vân $p$. Tìm chiết suất của thủy tinh từ hệ số góc, với @eq:fpi-plate-index.

*Dụng cụ.* Bút laser đỏ loại 2, công suất dưới 1 mW, bước sóng \qty{650}{nm} ghi trên nhãn. Thấu kính tiêu cự 10 tới \qty{15}{mm} của bộ dụng cụ quang học, với kẹp hoặc một cục đất nặn để giữ thấu kính. Tấm kính cửa sổ khoảng \qty{15}{cm} mỗi cạnh, dày \qty{4}{mm}, các mép đã dán băng dính. Tấm bìa trắng khoảng \qty{30}{cm} mỗi cạnh, có lỗ rộng khoảng \qty{5}{mm} ở giữa. Thước kẹp đọc tới \qty{0.01}{mm}, thước dây, thước kẻ, bút chì và vài cuốn sách làm giá đỡ. Phòng tối.

*Các bước.*

1. Dựng tấm bìa thẳng đứng trên bàn. Đặt laser phía sau tấm bìa, sao cho chùm tia đi qua lỗ.
2. Đặt thấu kính vào chùm tia, giữa laser và tấm bìa. Dịch thấu kính cho tới khi chùm tia hẹp nhất ở ngay trong lỗ. Sau lỗ, ánh sáng tỏa ra thành hình nón.
3. Dựng tấm kính thẳng đứng, cách tấm bìa $L = \qty{1.00}{m}$, quay mặt về phía lỗ. Xoay tấm kính cho tới khi vết sáng mà nó gửi trở lại rơi vào lỗ. Các vân tròn có tâm ở lỗ hiện ra trên tấm bìa.
4. Làm tối phòng. Dùng bút chì đánh dấu các vân tối dọc theo một đường đi qua lỗ, ở cả hai bên. Vân tối đầu tiên khép kín trọn vòng là $p = 1$. Đánh dấu ít nhất tám vân.
5. Đo mỗi đường kính bằng thước kẻ, rồi chia đôi để có bán kính. Đường kính không phụ thuộc vào vị trí của lỗ. Lặp lại dọc theo đường thứ hai vuông góc với đường đầu, rồi lấy trung bình.
6. Đo $L$ từ tấm bìa tới mặt trước của tấm kính bằng thước dây. Khi đó $D = 2L$.
7. Đo độ dày tấm kính bằng thước kẹp ở năm chỗ gần điểm ánh sáng chiếu tới. Lấy trung bình.

::: safety
Laser là bút đỏ loại 2, dưới 1 mW. Không bao giờ nhìn vào chùm tia, vào lỗ, hay vào vết sáng trên tấm kính. Chỉ nhìn vào tấm bìa, và giữ chùm tia thấp hơn tầm mắt. Tấm kính gửi một vết sáng mạnh trở lại về phía laser và tấm bìa. Mép kính sắc, nên hãy dán băng dính, và giữ tấm kính bằng giá đỡ làm từ sách, không cầm trên tay.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các bán kính của @tbl:fpi-lab-rings là số đọc mô phỏng, không phải phép đo. Chúng được tạo từ @eq:fpi-plate-rings với $n = 1{,}52$, $d = \qty{4.00}{mm}$, $\lambda = \qty{650}{nm}$, $D = \qty{2.00}{m}$ và $q = 0{,}37$. Sai số khoảng \qty{0.6}{mm} được thêm vào, và các bán kính được làm tròn tới milimét. Hãy tự đo và dùng số của chính bạn.

| $p$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $r_p$ (mm) | 19 | 37 | 49 | 59 | 66 | 73 | 80 | 85 |
| $r_p^2$ (mm²) | 361 | 1369 | 2401 | 3481 | 4356 | 5329 | 6400 | 7225 |

: Bán kính mô phỏng của các vân tối của bản thủy tinh dày \qty{4.00}{mm}, nhìn trên tấm bìa ở $D = \qty{2.00}{m}$ từ ảnh của tiêu điểm. {#tbl:fpi-lab-rings}

Các bán kính tăng chậm dần khi $p$ tăng, nhưng bình phương của chúng tăng theo những bước gần bằng nhau, khoảng \qty{1000}{mm^2}. Đường thẳng khớp với tám điểm có hệ số góc $S = \qty{986}{mm^2}$, với sai số \qty{11}{mm^2} (@fig:fpi-lab-rings (b)). Thước kẹp cho $d = \qty{4.00}{mm}$, nên @eq:fpi-plate-index cho
$$ n = \frac{\qty{986e-6}{m^2} \times \qty{4.00e-3}{m}}{(\qty{2.00}{m})^2 \times \qty{650e-9}{m}} = 1.52 , $$
là chiết suất của thủy tinh soda-vôi thông thường. Đường thẳng cắt $p = 1$ ở \qty{413}{mm^2}, nên phần lẻ là $q = 413/986 = 0{,}42$. Giá trị này khác 0,37 đã đưa vào mô phỏng, vì sai số nhỏ của hệ số góc làm đường thẳng dịch nhiều ở $p = 1$.

::: figure fig:fpi-lab-rings {fig=e3-09-lab-rings width=1}
Các vân tròn của bản thủy tinh, từ các số đọc mô phỏng của @tbl:fpi-lab-rings, không phải phép đo. (a) Các vân tối trên tấm bìa, tính từ mô hình với cùng các số liệu. (b) Bình phương bán kính theo số thứ tự vân $p$, với đường khớp có hệ số góc \qty{986}{mm^2}.
:::

*Độ bất định.* Phép khớp cho hệ số góc với sai số 1,1 phần trăm. Nhãn của bút ghi \qty{650}{nm}, nhưng bước sóng thật có thể lệch khoảng \qty{5}{nm}, tức 0,8 phần trăm. Sai số \qty{1}{cm} của $L$ là 0,5 phần trăm của $L$ và 1 phần trăm của $D^2$. Thước kẹp thêm 0,25 phần trăm. Gộp lại, chúng cho $n = 1{,}52 \pm 0{,}03$. Bản có độ dày thay đổi trong vùng vết sáng sẽ cho các vân hình bầu dục. Đường đo thứ hai ở bước 5 cho thấy điều này.

*Mở rộng.* Lặp lại với lam kính hiển vi dày khoảng \qty{1}{mm}. Ở cùng khoảng cách, bước tăng bốn lần, nên các vân rộng hơn và ít hơn. Lam kính chỉ rộng \qty{25}{mm}, nên hãy đặt nó gần tấm bìa hơn (@exr:fpi-lab-slide). Đẩy tấm kính cửa sổ chậm sang ngang trong mặt phẳng của nó, và quan sát tâm. Ở chỗ thủy tinh dày hơn hoặc mỏng hơn, các vân mọc ra từ tâm hoặc co vào tâm (@exr:fpi-lab-wedge).

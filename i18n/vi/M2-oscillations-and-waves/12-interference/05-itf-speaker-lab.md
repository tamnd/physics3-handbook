---
title: "Thực hành: các đường âm nhỏ của hai cái loa"
source: content/M2-oscillations-and-waves/12-interference/05-itf-speaker-lab.md
source_hash: "55e65417"
translator: agent:m1ch13
reviewed_by: ""
---

Hai cái loa phát cùng một âm đều, và bạn đi qua trước chúng theo một đường thẳng. Âm thanh nhỏ đi rồi to trở lại nhiều lần. Trong bài thực hành này, bạn đánh dấu các chỗ âm nhỏ trên đường đó và so sánh chúng với quy tắc của @eq:itf-loud-quiet. Vị trí của chúng cho bước sóng, và bước sóng cùng tần số cho tốc độ âm. Các bảng và đồ thị của bài thực hành này là [số đọc mô phỏng]{.idx}, không phải một phép đo.

::: lab lab:itf-two-speakers (Các đường âm nhỏ của hai cái loa) {kind=home kit=phone}
*Mục tiêu.* Tìm các chỗ âm nhỏ dọc theo một đường thẳng song song với hai cái loa phát cùng một âm. So sánh vị trí của chúng với @eq:itf-loud-quiet, và từ đó tìm bước sóng $\lambda$ và tốc độ âm $v$.

*Dụng cụ.* Điện thoại A có một ứng dụng phát âm, ví dụ ứng dụng miễn phí [phyphox]{.idx}. Một cặp loa nhỏ có nguồn trên cùng một dây, như loa máy tính có bộ khuếch đại khoảng $\qty{3}{W}$ cho mỗi loa và màng loa chịu được $\qty{3}{W}$ trở lên. Chỉ cấp điện cho loa từ pin, từ một sạc dự phòng USB hoặc từ một cục sạc USB $\qty{5}{V}$ cắm tường. Thêm một bộ chuyển nếu điện thoại A không có lỗ cắm tai nghe. Điện thoại B có phyphox, để đo biên độ của âm. Một thước dây dài từ $\qty{5}{m}$ trở lên, một sợi dây thừng dài khoảng $\qty{8}{m}$, sáu vật đánh dấu nhỏ như kẹp phơi quần áo, và một cái bàn. Một nhiệt kế, hoặc nhiệt độ từ bản tin thời tiết. Một khoảng đất trống và phẳng ngoài trời, rộng ít nhất $\qty{10}{m}$ và xa các bức tường.

Một điện thoại phải phát cho cả hai loa. Hai điện thoại phát cùng một tệp âm thanh không giữ được hiệu pha cố định, vì đồng hồ của chúng khác nhau một chút (@exr:itf-phone-clocks), và hình ảnh giao thoa của chúng dịch chuyển. Một điện thoại và một dây cho hai loa cùng một tín hiệu, nên hai nguồn là kết hợp (@sec:itf-coherence).

*Lắp đặt.* @fig:itf-lab-setup vẽ cách lắp đặt theo đúng tỉ lệ.

1. Đặt cái bàn trên bãi cỏ. Đặt hai loa lên bàn cạnh nhau, mặt trước của chúng trên một đường thẳng và cả hai quay về cùng một phía. Dời chúng ra xa nhau cho tới khi tâm của hai màng loa cách nhau $d = \qty{0.50}{m}$. Đo $d$ chính xác tới $\qty{5}{mm}$.
2. Nối hai loa với điện thoại A. Đặt [bộ phát âm]{.idx} ở $f = \qty{2000}{Hz}$, và đặt nút cân bằng của loa, nếu có, ở giữa. Bắt đầu với âm lượng của điện thoại A và của loa ở mức nhỏ, rồi tăng từ từ. Âm phải rõ ở $\qty{2}{m}$, nhưng không to hơn tiếng nói bình thường. Với [máy đo mức âm]{.idx} của phyphox trên điện thoại B, mức âm ở $\qty{1}{m}$ trước loa phải luôn dưới 70 dB. Điện thoại chỉ cho mức này chính xác đến vài decibel, nên hãy giữ mức âm thấp hơn giới hạn khá nhiều.
3. Căng sợi dây thừng trên mặt đất trước cái bàn, song song với đường nối hai loa và cách nó $L = \qty{2.00}{m}$. Đánh dấu điểm $O'$ trên dây thừng, ngay trước điểm giữa hai loa. Đặt thước dây dọc theo dây thừng với số không ở $O'$. Vị trí trên dây thừng là $y$, dương về phía loa $S_1$, như trong @eq:itf-hyperbola.
4. Đọc nhiệt độ $\theta$ của không khí. Tốc độ âm trong không khí khô là $\qty{331}{m/s}$ ở $\qty{0}{°C}$ và tăng $\qty{0.60}{m/s}$ cho mỗi độ [@cramer1993]. Ở $\qty{20}{°C}$, điều này cho $v = \qty{343.0}{m/s}$ và $\lambda = v/f = \qty{0.1715}{m}$.

::: figure fig:itf-lab-setup {fig=m2-12-lab-setup width=1.0}
Cách lắp đặt nhìn từ trên xuống, theo đúng tỉ lệ. Hai loa $S_1$ và $S_2$ cách nhau $d$, và dây thừng ở trước chúng một khoảng $L$. Các đường cong nét đứt là các đường âm nhỏ của @eq:itf-hyperbola với $\lambda = \qty{0.1715}{m}$. Mỗi đường cắt dây thừng tại một chỗ âm nhỏ, ba chỗ ở mỗi bên của $O'$.
:::

*Cách làm.*

1. Trên điện thoại B, mở thí nghiệm hiện biên độ của âm, ví dụ "Audio amplitude" trong phyphox. Cầm điện thoại B cách người một cánh tay, ở độ cao của loa, với micrô hướng về phía hai loa. Giữ người bạn ở sau điện thoại B, vì cơ thể bạn cũng phản xạ âm.
2. Đứng ở $O'$. Số đọc lớn, vì ở đó hai đường đi dài bằng nhau. Đi chậm dọc theo dây thừng về phía $S_1$, và giữ điện thoại B ở trên dây thừng. Ở chỗ số đọc giảm tới một cực tiểu sâu, dịch tới dịch lui vài xentimét, tìm số đọc nhỏ nhất, và đặt một vật đánh dấu ở đó. Đi tiếp tới $y = \qty{3.6}{m}$.
3. Làm như vậy ở phía bên kia của $O'$, tới $y = \qty{-3.6}{m}$.
4. Đo vị trí của mỗi vật đánh dấu chính xác tới $\qty{1}{cm}$. Ghi lại số đọc của điện thoại B tại mỗi chỗ âm nhỏ và tại $O'$.

*Xử lí số liệu.* Dây thừng là đường thẳng $x = L$ trong hệ trục của @eq:itf-hyperbola, với $S_1$ ở $(0, d/2)$ và $S_2$ ở $(0, -d/2)$. Một điểm $y$ trên dây thừng có hiệu đường đi
$$ \Delta = \sqrt{L^2 + \left(y + \frac{d}{2}\right)^2} - \sqrt{L^2 + \left(y - \frac{d}{2}\right)^2} . $$ {#eq:itf-lab-delta}
Công thức này là chính xác: nó không cần quy tắc ở xa. Ở phía $S_1$, các chỗ âm nhỏ có $\Delta = (n + \frac{1}{2})\lambda$ theo @eq:itf-loud-quiet. Giá trị của $\Delta$ luôn nhỏ hơn $d$, nên $n + \frac{1}{2} < d/\lambda = 2{,}92$, và có ba chỗ âm nhỏ ở mỗi bên: $n = 0$, 1 và 2. Do đó đồ thị của $\Delta$ theo $n + \frac{1}{2}$ là một đường thẳng đi qua gốc toạ độ, và hệ số góc của nó là $\lambda$.

1. Với mỗi $n$, tìm trung bình của các khoảng cách $|y|$ từ hai chỗ âm nhỏ tới $O'$. Phép lấy trung bình loại bỏ một sai số nhỏ về vị trí của $O'$.
2. Tìm $\Delta$ cho mỗi giá trị trung bình từ @eq:itf-lab-delta.
3. Vẽ $\Delta$ theo $n + \frac{1}{2}$. Đường thẳng tốt nhất qua gốc toạ độ có hệ số góc $\lambda = \sum \Delta_n (n + \frac{1}{2}) / \sum (n + \frac{1}{2})^2$, với các tổng lấy trên ba giá trị của $n$.
4. Tìm $v = f\lambda$, và so sánh nó với tốc độ suy ra từ nhiệt độ.
5. Tìm độ bất định của $\lambda$. Phần lớn nhất đến từ $d$, như phần thảo luận dưới đây cho thấy. Làm lại bước 2 và 3 với $d$ lớn hơn $\qty{5}{mm}$, và lấy độ thay đổi của $\lambda$ làm độ bất định của nó.

*Số đọc mô phỏng.* Bảng cho số đọc mô phỏng, không phải một phép đo. Chúng được tính từ một mô hình với $d = \qty{0.50}{m}$, $L = \qty{2.00}{m}$, $f = \qty{2000}{Hz}$ và $v = \qty{343.0}{m/s}$. Hai loa và điện thoại B ở cao $\qty{0.75}{m}$ trên bãi cỏ. Mô hình thêm một tiếng vọng từ mặt đất, với biên độ bằng 0,3 biên độ của âm đi thẳng, và một sai số ngẫu nhiên $\qty{2}{cm}$ vào mỗi vị trí. Độ sâu là số đọc tại chỗ âm nhỏ chia cho số đọc tại $O'$. Hãy tự làm các lần đo và dùng số liệu của chính bạn.

| $n$ | $\lvert y \rvert$ ở phía $S_2$ (m) | $\lvert y \rvert$ ở phía $S_1$ (m) | độ sâu |
| --- | --- | --- | --- |
| 0 | 0,33 | 0,37 | 0,06 |
| 1 | 1,16 | 1,15 | 0,11 |
| 2 | 3,34 | 3,32 | 0,08 |

Phần xử lí số liệu cho bảng sau. Cột cuối là vị trí mà @eq:itf-hyperbola dự đoán với $\lambda = \qty{0.1715}{m}$.

| $n$ | trung bình $\lvert y \rvert$ (m) | $\Delta$ (m) | $\Delta/(n + \frac{1}{2})$ (m) | $\lvert y \rvert$ dự đoán (m) |
| --- | --- | --- | --- | --- |
| 0 | 0,350 | 0,0856 | 0,1712 | 0,351 |
| 1 | 1,155 | 0,2490 | 0,1660 | 1,207 |
| 2 | 3,330 | 0,4284 | 0,1714 | 3,340 |

@fig:itf-lab-amplitude cho biên độ dọc theo dây thừng trong mô hình, và @fig:itf-lab-fit cho đồ thị của bước 3. Các tổng là $\sum \Delta_n (n + \frac{1}{2}) = \qty{1.4873}{m}$ và $\sum (n + \frac{1}{2})^2 = 8{,}75$, nên

$$ \lambda = \frac{\qty{1.4873}{m}}{8.75} = \qty{0.1700}{m}, \qquad v = f\lambda = (\qty{2000}{Hz})(\qty{0.1700}{m}) = \qty{340}{m/s} . $$

Với $d = \qty{0.505}{m}$, các bước như trên cho $\lambda = \qty{0.1717}{m}$, nên $d$ cho độ bất định $\qty{0.0017}{m}$. Sai số của các vị trí và của $L$ thêm vào ít hơn $\qty{0.0006}{m}$. Vậy $\lambda = \qty{0.1700(18)}{m}$ và $v = \qty{340(4)}{m/s}$. Tốc độ suy ra từ nhiệt độ, $\qty{343.0}{m/s}$, nằm trong khoảng này.

::: figure fig:itf-lab-amplitude {fig=m2-12-lab-amplitude width=1.0}
Biên độ dọc theo dây thừng, tính theo phần của biên độ tại $O'$, trong mô hình của số đọc mô phỏng, không phải một phép đo. Đường liền có tiếng vọng từ mặt đất, còn đường nét đứt thì không. Các chấm là sáu chỗ âm nhỏ của bảng. Hãy so sánh độ sâu của các cực tiểu trên hai đường.
:::

::: figure fig:itf-lab-fit {fig=m2-12-lab-fit width=0.6}
Hiệu đường đi tại mỗi chỗ âm nhỏ theo $n + \frac{1}{2}$, từ số đọc mô phỏng, không phải một phép đo. Đường liền là đường tốt nhất qua gốc toạ độ, với hệ số góc $\lambda = \qty{0.1700}{m}$. Đường nét đứt có hệ số góc $\qty{0.1715}{m}$ suy ra từ nhiệt độ.
:::

Ba điểm nằm gần một đường thẳng qua gốc toạ độ, như @eq:itf-loud-quiet dự đoán. Điểm với $n = 1$ nằm dưới đường thẳng: chỗ âm nhỏ của nó gần $O'$ hơn dự đoán $\qty{5}{cm}$. Tiếng vọng từ mặt đất gây ra điều này. Ảnh của mỗi loa qua mặt đất là một nguồn thứ ba và thứ tư, và sóng của chúng dời các cực tiểu đi vài xentimét. Quy tắc ở xa @eq:itf-far-angles, với $y = L\tan\theta$, cho 0,348, 1,200 và 3,333 m. Các giá trị này khác các vị trí chính xác không quá $\qty{7}{mm}$, nên ở đây có thể dùng quy tắc ở xa.

Độ sâu cho bạn biết về tiếng vọng. Khi không có tiếng vọng, mô hình cho độ sâu 0,02, 0,05 và 0,03. Chúng khác không, vì hai đường đi tới một chỗ âm nhỏ dài khác nhau, nên hai sóng tới nơi với biên độ hơi khác nhau (@exr:itf-unequal). Độ sâu mô phỏng lớn hơn hai hoặc ba lần, vì tiếng vọng lấp bớt các cực tiểu. Trong nhà, tiếng vọng từ các bức tường mạnh hơn nhiều, và các chỗ âm nhỏ trở nên nông và khó tìm.

Độ bất định của $d$ quan trọng nhất cho chỗ âm nhỏ thứ ba. Ở đó $\Delta = \qty{0.428}{m}$ gần giá trị lớn nhất $d$ của nó, nên một thay đổi của $d$ làm $\Delta$ thay đổi gần bằng chừng ấy. Vị trí của chỗ đó ít quan trọng: một thay đổi $\qty{1}{cm}$ của $y$ chỉ làm $\Delta$ thay đổi $\qty{0.3}{mm}$. Màng của một loa nhỏ rộng vài xentimét, và tâm của nó là ước đoán tốt nhất cho vị trí của nguồn.

*Bản ghi của bạn.* Lập hai bảng và vẽ đồ thị. Nếu số đọc tại $O'$ là một cực tiểu chứ không phải cực đại, thì dây của một loa bị đấu ngược, và hai loa ngược pha (@exr:itf-reversed-bass). @exr:itf-lab-reversed cho cách xử lí trường hợp đó. Nếu các chỗ âm nhỏ dịch chuyển khi bạn đang nhìn, thì điện thoại A hoặc dây bị hỏng, hoặc gió mạnh. Nếu một chỗ âm nhỏ nông hoặc có thêm cực tiểu, thì có một bức tường, một chiếc ô tô hoặc một hàng rào ở gần: hãy đi ra xa hơn tới chỗ trống.

::: safety
Giữ mức âm dưới 70 dB ở $\qty{1}{m}$, không to hơn tiếng nói bình thường, và dừng lại nếu tai bạn bị ù. Không bao giờ đưa tai lại gần màng loa, và không bao giờ vặn âm lượng tối đa khi có người ở gần loa. Âm $\qty{2000}{Hz}$ nghe lâu thì mệt, nên hãy đo nhanh và tắt âm giữa các lần đo. Chỉ dùng pin, sạc dự phòng hoặc cục sạc $\qty{5}{V}$ cắm tường, và không dùng bộ khuếch đại lấy điện từ lưới điện. Đặt dây sao cho không ai vấp phải nó. Làm việc xa đường giao thông và ô tô, và giữ loa và nguồn điện tránh mưa.
:::
:::

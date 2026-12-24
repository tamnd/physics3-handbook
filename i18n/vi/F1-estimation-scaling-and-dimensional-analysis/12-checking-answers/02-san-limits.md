---
title: Trường hợp giới hạn, tính đối xứng và dấu
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/02-san-limits.md
source_hash: "1f2caad5"
translator: agent:f1
reviewed_by: ""
---

Một công thức đúng với mọi giá trị của các dữ liệu vào, và có những giá trị cho một đáp số mà bạn biết mà không cần công thức. Một góc bằng không, một khối lượng bằng không, hai khối lượng bằng nhau, một khoảng cách tiến tới vô cùng: tại một giá trị như vậy công thức phải cho đáp số đã biết. Một **phép kiểm tra trường hợp giới hạn** đặt các giá trị này vào công thức và so sánh. Nó tìm ra những lỗi mà phép kiểm tra đơn vị không tìm được, như một hàm sai hay một dấu sai. Nó không cần dữ liệu, và chỉ mất một phút.

## Tầm xa của một vật bị ném

Một quả bóng rời mặt đất phẳng với tốc độ $v$ và góc $\theta$ so với phương ngang, không có lực cản. Nó rơi xuống ở khoảng cách
$$ R = \frac{v^{2}\sin 2\theta}{g} . $$ {#eq:san-range}
Hãy thử nó bằng đơn vị và các giới hạn của nó.

::: example ex:san-range-checks (Tầm xa kiểm tra ở 0, 45 và 90 độ)
Kiểm tra @eq:san-range bằng đơn vị của nó, tại $\theta = 0$, tại $\theta = 90°$ và khi $g \to 0$. Sau đó tìm $R$ với $v = \qty{20}{m/s}$ ở 45°.

*Đơn vị.* $v^{2}/g$ có đơn vị $(\mathrm{m/s})^{2}/(\mathrm{m/s^{2}}) = \mathrm{m}$, còn $\sin 2\theta$ là một số thuần túy. Tầm xa là một độ dài.

*Tại $\theta = 0$.* Quả bóng rời đi dọc theo mặt đất và chạm đất ngay. $\sin 0 = 0$, nên $R = 0$.

*Tại $\theta = 90°$.* Quả bóng đi thẳng lên và rơi lại chỗ xuất phát. $\sin 180° = 0$, nên $R = 0$.

*Khi $g \to 0$.* Không có trọng lực, quả bóng không bao giờ rơi xuống, và $R$ tăng không giới hạn.

*Tại 45°.* $\sin 90° = 1$, giá trị lớn nhất của sin, nên $R = (\qty{20}{m/s})^{2}/\qty{9.8}{m/s^2} = \qty{40.8}{m}$, tầm xa lớn nhất ở tốc độ này.
:::

Công thức cũng có một tính đối xứng. Các góc $\theta$ và $90° - \theta$ cho cùng tầm xa, vì $\sin(180° - 2\theta) = \sin 2\theta$. Một quả bóng ném ở 30° rơi xuống đúng chỗ của một quả bóng ném ở 60°, quả thứ nhất bay thấp và nhanh, quả thứ hai bay cao và chậm.

Bây giờ hãy lấy công thức của học sinh trong phần dự đoán ở đầu chương, $R = v^{2}\sin\theta/g$. Đơn vị của nó đúng. Tại $\theta = 0$ nó cho không. Tại $\theta = 90°$ nó cho $v^{2}/g$, tầm xa lớn nhất trong tất cả, cho một quả bóng đi thẳng lên. Công thức không qua được phép kiểm tra này, và phép kiểm tra không cần biến đổi gì. @fig:san-range vẽ hai công thức đó và một công thức thứ ba, $R = v^{2}\sin\theta\cos\theta/g$. Công thức thứ ba qua được mọi phép kiểm tra ở trên mà vẫn sai: nó bằng một nửa @eq:san-range ở mọi góc. Một giới hạn, cũng như một đơn vị, không thấy được một hệ số giống nhau ở mọi góc. Một phép kiểm tra mà công thức qua được làm cho nó có nhiều khả năng đúng hơn. Nó không chứng minh công thức đúng.

::: figure fig:san-range {fig=f1-12-range width=0.8 interactive=san-limit-check}
Tầm xa của một vật bị ném trên mặt đất phẳng, theo đơn vị $v^{2}/g$, theo góc ném. Đường cong màu nhấn là @eq:san-range, và hai điểm của nó ở 30° và 60° có cùng độ cao, như tính đối xứng quanh 45° đòi hỏi. Đường cong nét đứt, $\sin\theta$, không bằng không ở 90°, nên nó không qua được một giới hạn. Đường cong chấm chấm, $\sin\theta\cos\theta$, qua được các giới hạn ở 0° và 90° và tính đối xứng quanh 45°, mà vẫn nhỏ đi một hệ số 2.
:::

## Hai khối lượng trên một ròng rọc

Một máy Atwood treo hai khối lượng $m_1$ và $m_2$ trên một sợi dây nhẹ vắt qua một ròng rọc nhẹ quay không ma sát. Với $m_1 > m_2$, $m_1$ đi xuống và $m_2$ đi lên với gia tốc
$$ a = \frac{m_1 - m_2}{m_1 + m_2}\, g , $$ {#eq:san-atwood-a}
và lực căng của dây là
$$ T = \frac{2 m_1 m_2}{m_1 + m_2}\, g . $$ {#eq:san-atwood-t}

::: example ex:san-atwood-checks (Máy Atwood kiểm tra tại các giới hạn)
Kiểm tra @eq:san-atwood-a và @eq:san-atwood-t tại $m_1 = m_2$, khi $m_2 \to 0$ và khi hai khối lượng đổi chỗ cho nhau.

*Hai khối lượng bằng nhau.* Máy cân bằng và không có gì chuyển động. $a = 0$, và $T = 2m^{2}g/(2m) = mg$, trọng lượng của mỗi khối lượng, như với một khối lượng treo đứng yên.

*Khi $m_2 \to 0$.* Dây không kéo gì, và $m_1$ rơi tự do. $a \to g$, và $T \to 0$.

*Hai khối lượng đổi chỗ.* Chuyển động đổi chiều, nên $a$ phải đổi dấu, còn sợi dây không quan tâm khối lượng nào là khối lượng nào, nên $T$ phải giữ nguyên. @eq:san-atwood-a đổi dấu khi $m_1$ và $m_2$ đổi chỗ, còn @eq:san-atwood-t thì không.

*Kết quả.* Cả hai công thức qua được cả ba phép kiểm tra.
:::

@fig:san-atwood cho thấy máy ở ba tỉ số của các khối lượng và gia tốc theo tỉ số đó. Một học sinh viết $T = m_1 m_2 g/(m_1 + m_2)$ được $T = mg/2$ khi hai khối lượng bằng nhau. Một sợi dây giữ một khối lượng đứng yên bằng một nửa trọng lượng của nó là sai, nên công thức sai. Tính đối xứng cũng cho một phép kiểm tra: một công thức của $T$ thay đổi khi hai khối lượng đổi chỗ sẽ sai trước khi có con số nào được đặt vào.

::: figure fig:san-atwood {fig=f1-12-atwood width=1}
Bên trái: một máy Atwood với $m_2/m_1 = 0$, 1 và 3. Bên phải: gia tốc hướng xuống của $m_1$, theo đơn vị $g$, theo $m_2/m_1$, từ @eq:san-atwood-a. Hai điểm là các giới hạn của @ex:san-atwood-checks: rơi tự do tại $m_2 = 0$ và đứng yên tại $m_2 = m_1$. Với $m_2$ lớn, gia tốc tiến tới $-g$, và $m_1$ đi lên.
:::

## Thêm giới hạn, và dấu

Một thấu kính có tiêu cự $f$ tạo ảnh ở khoảng cách $d_\mathrm{i}$ của một vật ở khoảng cách $d_\mathrm{o}$, với $1/d_\mathrm{o} + 1/d_\mathrm{i} = 1/f$. Khi $d_\mathrm{o} \to \infty$, ánh sáng từ vật tới song song, và ảnh phải nằm ở tiêu điểm. Công thức cho $1/d_\mathrm{i} = 1/f$, nên $d_\mathrm{i} = f$. Một vật ở tiêu điểm cho $1/d_\mathrm{i} = 0$, và ảnh ra xa vô cùng, vì ánh sáng rời thấu kính song song.

Dấu của một kết quả cho một phép kiểm tra nhanh nữa. Công của ma sát lên một vật trượt là âm, vì vật mất năng lượng. Một quả bóng rơi qua độ cao $h$ từ tốc độ $u$ phải tăng tốc, nên $v^{2} = u^{2} + 2gh$, và một công thức có $u^{2} - 2gh$ cho một lần rơi thì sai ngay. Một nhiệt độ tính bằng kelvin, một khối lượng và một thời gian bay không bao giờ âm. Nếu một kết quả có dấu sai, thì có một bước có dấu sai.

Các phép kiểm tra của mục này tạo thành một danh sách ngắn.

- Đặt vào một giá trị của một dữ liệu vào mà bạn biết đáp số: không, một giá trị lớn, hoặc hai giá trị bằng nhau.
- Kiểm tra rằng kết quả không thay đổi, hoặc đổi dấu, khi các dữ liệu vào lẽ ra giống nhau đổi chỗ cho nhau.
- Kiểm tra rằng dấu của kết quả là dấu mà vật lí đòi hỏi.

::: check chk:san-limits
1. Một học sinh tìm được chu kì của một con lắc dao động lớn là $T = 2\pi\sqrt{L/g}\,(1 - \theta_0^{2}/16)$, trong đó $\theta_0$ là biên độ. Hãy kiểm tra nó khi $\theta_0 \to 0$. Một con lắc mất nhiều thời gian hơn với dao động lớn hơn. Công thức có qua được phép kiểm tra này không?
2. Theo một học sinh, tốc độ của một vật trượt từ trạng thái nghỉ xuống một mặt dốc có độ cao $h$ và góc $\theta$, không ma sát, là $v = \sqrt{2gh}\sin\theta$. Hãy thử công thức tại $\theta = 90°$ và khi $\theta \to 0$.
3. Vì sao một giới hạn không thể tìm ra số 2 bị thiếu trong $R = v^{2}\sin\theta\cos\theta/g$?
:::

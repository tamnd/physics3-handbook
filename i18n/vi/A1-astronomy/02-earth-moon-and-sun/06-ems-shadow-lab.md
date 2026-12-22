---
title: "Thí nghiệm: Trái Đất và Mặt Trời từ những cái bóng"
source: content/A1-astronomy/02-earth-moon-and-sun/06-ems-shadow-lab.md
source_hash: "78bd83ca"
translator: agent:m1ch12
reviewed_by: ""
---

Một cái que và một lỗ kim có đo được Trái Đất và Mặt Trời không? Thí nghiệm này gồm hai phép đo với những đồ vật có sẵn trong nhà, làm trong một ngày nắng. Ở phần thứ nhất, bạn tìm giữa trưa địa phương từ bóng của một cái que và đọc bóng ngắn nhất. Với @eq:ems-noon-zenith và @eq:ems-circumference, bóng đó cho chu vi của Trái Đất chỉ từ một thành phố. Ở phần thứ hai, bạn tạo ảnh của Mặt Trời qua một lỗ kim. Ảnh cho kích thước góc của Mặt Trời, tức tỉ số giữa đường kính và khoảng cách của nó (@eq:ems-small-angle).

## Dựng cái que thẳng đứng

Một cái bóng chỉ đo đúng góc của Mặt Trời nếu cái que thẳng đứng và mặt đất nằm ngang. Một độ nghiêng $\qty{1}{°}$ về phía bắc hoặc phía nam làm góc của Mặt Trời tính từ thiên đỉnh thay đổi gần $\qty{1}{°}$. Điều đó làm chu vi thay đổi khoảng 3 phần trăm. Vì vậy cách bố trí quan trọng hơn cái thước dây.

Một dây dọi, tức một vật nặng nhỏ treo trên một sợi chỉ, treo theo phương thẳng đứng. Hãy cầm nó cạnh cái que và nhìn từ hai hướng vuông góc với nhau, từ phía đông và từ phía nam. Chỉnh cái que cho đến khi nó song song với sợi chỉ ở cả hai lần nhìn. Một ống thủy đặt trên một tấm ván phẳng, hoặc một cốc nước, cho biết mặt đất có nằm ngang hay không. Một sàn lát gạch hoặc một khoảng sân bê tông tốt hơn bãi cỏ. Thay cho chiều dài của cái que, bạn có thể dùng độ cao của đầu que so với tấm ván, đo dọc theo dây dọi. Khi đó một độ nghiêng nhỏ của cái que không còn quan trọng. @fig:ems-lab-setup cho thấy hai phần của thí nghiệm.

::: figure fig:ems-lab-setup {fig=a1-02-lab-setup width=1}
Cách bố trí thí nghiệm. (a) Phần đo bóng: một cái que trên một tấm ván nằm ngang, với độ cao $L$ của đầu que đo dọc theo một dây dọi. Bóng của đầu que được đánh dấu sau mỗi 10 min, với chiều dài $s$ của bóng tính từ chân dây dọi đến mỗi dấu. (b) Phần lỗ kim: một tấm giấy nhôm có lỗ kim đặt trên một cái hộp, và ảnh của Mặt Trời trên một tấm bìa trắng ở khoảng cách $x$ sau lỗ, trong bóng râm. Người quan sát quay lưng về phía Mặt Trời. Hình không theo tỉ lệ.
:::

## Lỗ kim và kích thước của Mặt Trời

Làm sao một lỗ nhỏ đo được Mặt Trời? Một lỗ nhỏ trên tấm tối màu tạo ra ảnh của Mặt Trời trên tấm bìa đặt phía sau nó, @fig:ems-pinhole. Mỗi điểm của Mặt Trời gửi một chùm sáng hẹp qua lỗ. Các chùm sáng của mọi điểm tạo thành một đĩa ngược chiều trên tấm bìa. Hai tam giác, từ Mặt Trời đến lỗ và từ lỗ đến ảnh, có cùng một góc ở lỗ. Vì vậy đường kính $d$ của ảnh chia cho khoảng cách $x$ từ ảnh đến lỗ bằng đường kính của Mặt Trời chia cho khoảng cách tới nó. Tỉ số này là kích thước góc $\theta_\odot$:
$$ \frac{d}{x} = \frac{D_\odot}{d_\odot} = \theta_\odot . $$ {#eq:ems-pinhole}
Bản thân lỗ có kích thước $a$, và mỗi điểm của Mặt Trời tạo ra một vết sáng có kích thước cỡ lỗ. Vì vậy ảnh lớn hơn khoảng $a$: $d = \theta_\odot x + a$. Các ảnh ở nhiều khoảng cách khác nhau loại bỏ được $a$: hệ số góc của $d$ theo $x$ chính là $\theta_\odot$.

::: figure fig:ems-pinhole {fig=a1-02-pinhole width=0.9}
Ảnh của Mặt Trời qua lỗ kim. Các tia sáng từ mép trên và mép dưới của Mặt Trời cắt nhau ở lỗ và tạo ra một ảnh có đường kính $d$ trên một tấm bìa ở khoảng cách $x$. Hai tam giác đồng dạng, nên $d/x = D_\odot/d_\odot$. Một lỗ có kích thước $a$ làm nhòe mép ảnh và cộng thêm khoảng $a$ vào $d$. Hình không theo tỉ lệ.
:::

## Thí nghiệm

::: lab lab:ems-shadows (Trái Đất và Mặt Trời từ những cái bóng) {kind=home kit=kitchen}
*Mục tiêu.* Tìm chu vi của Trái Đất từ bóng ngắn nhất của một cái que và xích vĩ của Mặt Trời, và tìm kích thước góc của Mặt Trời từ ảnh qua một lỗ kim.

*Dụng cụ.* Một cái que thẳng dài khoảng $\qty{1}{m}$, hoặc một cán chổi. Một dây dọi: một đai ốc hoặc một vòng đệm buộc vào sợi chỉ. Một ống thủy nhỏ, hoặc một đĩa nước phẳng. Một thước dây. Một tấm ván hoặc một mặt sàn phẳng có nắng, phấn hoặc băng dính để đánh dấu bóng, và một đồng hồ. Cho phần lỗ kim: một tờ giấy nhôm nhà bếp, một cái kim, một hộp bìa cứng hoặc một tấm bìa cứng, một tấm bìa trắng và một thước kẻ có vạch milimét. Cần thêm một người giúp.

*Chuẩn bị.* Chọn một ngày nắng và một chỗ có nắng từ một giờ trước giữa trưa đến một giờ sau đó. Tìm thời điểm giữa trưa địa phương ở thành phố của bạn bằng `skychart`, chương trình in ra thời điểm đó cùng xích vĩ của Mặt Trời, hoặc từ @fig:ems-shadow-day. Dựng cái que thẳng đứng trên tấm ván bằng dây dọi, như ở trên. Đo độ cao $L$ của đầu que so với tấm ván dọc theo sợi chỉ, ba lần.

*Phần đo bóng.*

1. Từ khoảng 45 phút trước giữa trưa địa phương đến 45 phút sau đó, cứ 10 phút một lần, đánh dấu bóng của đầu que và ghi lại thời gian.
2. Đo khoảng cách $s$ từ chân dây dọi đến mỗi dấu, chính xác đến milimét. Mép bóng bị nhòe, vì Mặt Trời không phải là một điểm: hãy đánh dấu vào giữa phần mép nhòe.
3. Kiểm tra rằng các dấu ngắn nhất chỉ về phía bắc. Các dấu có cùng chiều dài trước và sau giữa trưa nằm ở hai bên đường bắc nam (@sec:ems-size-of-earth).

*Phần lỗ kim.* Dùng kim chọc thủng tờ giấy nhôm thành một lỗ tròn rộng khoảng $\qty{1}{mm}$, rồi dán nó lên một lỗ khoét trên hộp. Đứng quay lưng về phía Mặt Trời và để ánh sáng đi qua lỗ kim rơi lên tấm bìa trắng trong bóng râm của hộp. Đo đường kính của ảnh ở sáu khoảng cách $x$ từ $\qty{0.5}{m}$ đến $\qty{3}{m}$. Đo ngang qua ảnh theo hai hướng, và lấy trung bình của hai số đo.

*Xử lí số liệu.*

1. Vẽ đồ thị của $s$ theo thời gian. Khớp một parabol $s = s_0 + k(t - t_0)^2$ với các dấu, hoặc vẽ bằng mắt một đường cong trơn. Điểm thấp nhất của nó cho bóng ngắn nhất $s_0$ và thời điểm $t_0$ của giữa trưa địa phương.
2. Góc của Mặt Trời tính từ thiên đỉnh lúc giữa trưa là $z = \arctan(s_0/L)$. Độ bất định $u_s$ của $s_0$ cho độ bất định $u_z = u_s\cos^2 z/L$, tính bằng radian.
3. Lấy xích vĩ $\delta_\odot$ của Mặt Trời vào lúc giữa trưa của bạn từ `skychart`. Khi đó Mặt Trời ở thiên đỉnh tại vĩ độ $\delta_\odot$. Trên bản đồ, đo khoảng cách dọc theo một kinh tuyến từ vĩ tuyến của bạn đến vĩ tuyến $\delta_\odot$.
4. Tìm $C$ từ @eq:ems-circumference, với $\Delta\theta = z$, và độ bất định của nó $u_C = C\,u_z/z$.
5. Với phần lỗ kim, vẽ đồ thị của $d$ theo $x$ và khớp một đường thẳng. Hệ số góc là $\theta_\odot$, và tung độ gốc xấp xỉ bằng kích thước của lỗ.

*Một bản ghi mẫu.* Các bảng dưới đây cho các số đọc mô phỏng ở Hà Nội ngày 15 tháng 10 năm 2027. Chúng đến từ một mô hình bóng của một cái que có $L = \qty{1.000}{m}$ dưới Mặt Trời của `skychart`. Mỗi dấu có một sai số ngẫu nhiên 3 mm. Các ảnh có sai số ngẫu nhiên 0,3 mm. Chúng không phải là một phép đo. Hãy tự đọc và dùng số liệu của chính bạn.

| Thời gian | 11:00 | 11:10 | 11:20 | 11:30 | 11:40 | 11:50 | 12:00 | 12:10 | 12:20 | 12:30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s$ (m) | 0,605 | 0,588 | 0,574 | 0,571 | 0,569 | 0,564 | 0,569 | 0,583 | 0,595 | 0,619 |

Parabol khớp với mười dấu, @fig:ems-shadow-readings, có điểm thấp nhất lúc 11:42, tức thời điểm $t_0$. Ở đó $s_0 = \qty{0.5647}{m}$, với độ bất định $\qty{0.0013}{m}$ suy từ độ phân tán của các dấu quanh đường cong. `skychart` cho giữa trưa địa phương lúc 11:42:28 và xích vĩ $\delta_\odot = -\qty{8.421}{°}$. Khi đó
$$ z = \arctan 0.5647 = \qty{29.455}{°} , \qquad u_z = \frac{\qty{0.0013}{m} \times \cos^2\qty{29.455}{°}}{\qty{1.000}{m}} = \qty{0.00099}{rad} = \qty{0.057}{°} . $$
Mặt Trời ở thiên đỉnh tại $\qty{8.421}{°}$ N. Dọc theo một kinh tuyến, vĩ tuyến của Hà Nội, $\qty{21.03}{°}$ B, cách vĩ tuyến đó $\qty{3257}{km}$. Vậy
$$ C = \frac{\qty{360}{°}}{\qty{29.455}{°}} \times \qty{3257}{km} = \qty{39810}{km} , \qquad u_C = \qty{39810}{km} \times \frac{\qty{0.057}{°}}{\qty{29.455}{°}} = \qty{77}{km} . $$
Chu vi đi qua hai cực là $\qty{40008}{km}$. Chênh lệch, 0,5 phần trăm, gần như hoàn toàn do Trái Đất bị dẹt: không có sai số nào, phương pháp này vẫn cho $\qty{39820}{km}$ giữa hai vĩ tuyến này (@sec:ems-size-of-earth). Từ đây cũng suy ra vĩ độ của Hà Nội, $z + \delta_\odot = \qty{21.03}{°}$.

::: figure fig:ems-shadow-readings {fig=a1-02-shadow-readings width=0.9}
Số đọc mô phỏng, không phải phép đo. Chiều dài bóng của một cái que cao $\qty{1.000}{m}$ ở Hà Nội ngày 15 tháng 10 năm 2027, cứ 10 phút một lần từ 11:00 đến 12:30 (các chấm với thanh sai số 3 mm). Đường liền là parabol khớp với chúng. Điểm thấp nhất của nó, $s_0 = \qty{0.5647}{m}$ lúc 11:42, cho giữa trưa địa phương và bóng ngắn nhất. Đường đứt nét là chiều dài của bóng dưới Mặt Trời của `skychart`.
:::

| $x$ (m) | 0,50 | 1,00 | 1,50 | 2,00 | 2,50 | 3,00 |
| --- | --- | --- | --- | --- | --- | --- |
| $d$ (mm) | 5,7 | 10,6 | 15,3 | 19,2 | 24,1 | 28,6 |

Đường thẳng đi qua sáu điểm, @fig:ems-pinhole-readings, có hệ số góc $\qty{9.08}{mm/m}$, với độ bất định $\qty{0.12}{mm/m}$ suy từ độ phân tán. Tung độ gốc của nó là $\qty{1.4}{mm}$, xấp xỉ bằng kích thước của lỗ. Vậy
$$ \theta_\odot = \qty{0.00908}{rad} = \qty{0.520}{°} \pm \qty{0.007}{°} . $$
JPL Horizons cho $\qty{0.534}{°}$ vào ngày đó. Kết quả thấp hơn 2,6 phần trăm, cách giá trị đó hai lần độ bất định. Cũng vào ngày đó, Mặt Trời ở cách $\qty{0.997}{au}$, nên đường kính của nó là $D_\odot = \theta_\odot d_\odot = \qty{1.35e6}{km}$, so với giá trị thực $\qty{1.39e6}{km}$.

::: figure fig:ems-pinhole-readings {fig=a1-02-pinhole-readings width=0.9}
Số đọc mô phỏng, không phải phép đo. Đường kính ảnh của Mặt Trời qua lỗ kim theo khoảng cách từ lỗ (các chấm), và đường thẳng khớp với chúng, có hệ số góc $\qty{9.08(12)}{mm/m}$ và tung độ gốc $\qty{1.4}{mm}$. Đường đứt nét có hệ số góc bằng kích thước góc thực của Mặt Trời ngày 15 tháng 10 năm 2027, $\qty{0.534}{°}$, và đi qua $\qty{1.0}{mm}$ tại $x = 0$, là kích thước lỗ trong mô hình.
:::

*Bản ghi của bạn.* Lập các bảng như vậy với các số đọc của chính bạn. Nếu bạn bè ở các thành phố khác làm thí nghiệm này cùng ngày, hãy vẽ tất cả các chu vi của các bạn cùng độ bất định của chúng, như ở @fig:ems-lab-results. Hai bạn cũng có thể làm như Eratosthenes, từ hiệu hai góc đo được và khoảng cách giữa hai vĩ tuyến của hai bạn. Khi đó không cần đến xích vĩ.

::: figure fig:ems-lab-results {fig=a1-02-lab-results width=0.9}
Kết quả mô phỏng, không phải phép đo. Chu vi của Trái Đất do mười bạn đọc ở mười thành phố của Việt Nam, từ Hà Giang đến Cần Thơ, đo ngày 15 tháng 10 năm 2027. Mỗi kết quả có một sai số ngẫu nhiên $\qty{0.15}{°}$ ở góc của Mặt Trời, và một thanh biểu diễn độ bất định do sai số đó gây ra. Đường liền là chu vi đi qua hai cực, $\qty{40008}{km}$; đường đứt nét, $\qty{39815}{km}$, là trung bình của các giá trị mà phương pháp cho khi không có sai số. Giữa vĩ tuyến $\qty{8.42}{°}$ N và các vĩ tuyến của Việt Nam, phương pháp cho từ $\qty{39810}{km}$ đến $\qty{39822}{km}$, vì Trái Đất bị dẹt. Các bạn đọc ở phía nam có thanh sai số lớn hơn, vì góc $z$ của họ nhỏ hơn.
:::

*Những điều đáng ngờ.* Các sai số lớn nhất đến từ một cái que không thẳng đứng, từ mặt đất không nằm ngang, và từ mép nhòe của bóng. Mỗi nguyên nhân trong hai nguyên nhân đầu làm $z$ lệch đi đúng bằng độ nghiêng của nó. Mép nhòe rộng khoảng $\qty{0.5}{°}$ khi nhìn từ đầu que, đúng bằng kích thước góc của Mặt Trời: hãy luôn đánh dấu vào giữa nó theo cùng một cách. Với lỗ kim, mép ảnh cũng nhòe, và mắt thường chỉ đo phần giữa sáng. Vì vậy ảnh đo được ra nhỏ quá. Các số đọc mô phỏng chỉ có sai số ngẫu nhiên, nên kết quả của chúng thấp hơn 2,6 phần trăm là do ngẫu nhiên. Với số đọc thật, phần giữa sáng cũng làm kết quả thấp đi. Một tấm bìa lớn hơn, một chỗ tối hơn để đặt tấm bìa và một lỗ nhỏ hơn sẽ giúp ích.

::: safety
Không bao giờ nhìn vào Mặt Trời, kể cả lúc mặt trời mọc hay lặn, khi nó có vẻ mờ. Không nhìn Mặt Trời qua lỗ kim, qua cái hộp, hay qua điện thoại, ống nhòm hoặc bất kì thấu kính nào. Chỉ nhìn ảnh trên tấm bìa, và luôn quay lưng về phía Mặt Trời. Nhìn cái que thì an toàn, nhưng thứ bạn đọc là cái bóng, không phải Mặt Trời. Hãy đứng trong bóng râm giữa các lần đọc, đội mũ và uống nước: gần giữa trưa, nắng ở Việt Nam rất gắt. Đừng để cái que ở chỗ người khác có thể vấp phải.
:::
:::

Eratosthenes không có thước dây và không có đồng hồ, và độ dài một stadion của ông không chắc chắn. Với một cái que, một sợi chỉ và một tấm bản đồ, giờ đây bạn có thể làm tốt hơn ông. Sai số còn lại chính là hình dạng của Trái Đất.

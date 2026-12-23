---
title: Màu và nhiệt độ
source: content/A1-astronomy/08-hr-diagram/01-hrd-colour-temperature.md
source_hash: "e16916e0"
translator: agent:m1ch12
reviewed_by: ""
---

Vào một buổi tối trời quang từ tháng 1 đến tháng 3, chòm Lạp Hộ (Orion) đứng cao trên bầu trời phía nam của Việt Nam. Hai ngôi sao của nó khác nhau ngay từ cái nhìn đầu tiên. Nhìn từ phía bắc, Betelgeuse ánh màu cam ở góc trên bên trái của chòm sao, còn Rigel sáng màu trắng xanh ở góc dưới bên phải. @sec:spc-blackbody đã cho lí do: một vật nóng hơn phát nhiều ánh sáng hơn ở bước sóng ngắn, nên trông xanh hơn. Mục này biến ấn tượng ấy thành một con số, đo bằng hai kính lọc, dùng được như một nhiệt kế cho những vật mà không đầu dò nào chạm tới.

## Màu từ hai dải

Màu của một ngôi sao là tỉ số giữa thông lượng của nó trong một dải lam và một dải vàng lục, lớn hơn với sao xanh hơn. @sec:tel-magnitudes viết mỗi thông lượng thành một cấp sao, nên tỉ số trở thành một hiệu. **Chỉ số màu** của một ngôi sao là hiệu các cấp sao của nó trong hai dải, dải có bước sóng ngắn hơn viết trước. Với các dải $B$ và $V$ của @fig:tel-passbands, @eq:tel-zero-point cho mỗi dải dẫn tới
$$ B - V = m_B - m_V = -2.5 \log_{10} \frac{F_B}{F_V} + 2.5 \log_{10} \frac{F_{B,0}}{F_{V,0}} , $$ {#eq:hrd-colour-index}
trong đó $F_B$ và $F_V$ là thông lượng của sao trong hai dải, còn $F_{B,0}$ và $F_{V,0}$ là các điểm không. Các điểm không được chọn sao cho Vega, một sao trắng, có $B - V$ gần bằng 0 [@hoffleit1991]. $B - V$ lớn hơn nghĩa là ít ánh sáng trong $B$ hơn cho mỗi đơn vị ánh sáng trong $V$, tức là sao đỏ hơn.

Sao ở xa có trông đỏ hơn sao ở gần không? Khoảng cách bị triệt tiêu khỏi @eq:hrd-colour-index: theo @eq:tel-inverse-square, cả hai thông lượng đều giảm theo $1/d^2$, nên tỉ số của chúng như nhau ở mọi khoảng cách. Vì vậy chỉ số màu thuộc về ngôi sao, giống như nhiệt độ của nó, và không cần thị sai. Nó đi kèm một điều kiện: bụi giữa các sao làm mờ ánh sáng lam mạnh hơn ánh sáng đỏ, nên nó làm một ngôi sao trông đỏ hơn thực tế. Chương 10 sẽ trở lại hiện tượng đỏ hoá này, còn mục này xét các sao đủ gần để bỏ qua nó, trừ một ngoại lệ.

@fig:hrd-planck-bands cho thấy vì sao tỉ số đi theo nhiệt độ, với ba vật đen ở nhiệt độ của Betelgeuse, Mặt Trời và Rigel. Mỗi đường được chuẩn về cùng một độ cao ở $\qty{550}{nm}$, giữa dải $V$. Trên dải $B$, ba đường tách ra: đường của Rigel cao gấp 1,7 lần độ cao của nó ở $\qty{550}{nm}$, đường của Mặt Trời gần 1 và đường của Betelgeuse gần 0,5. Vậy tỉ số $F_B/F_V$ giảm khi nhiệt độ giảm, và $B - V$ tăng.

::: figure fig:hrd-planck-bands {fig=a1-08-planck-bands width=0.8}
Định luật Planck, @eq:spc-planck, cho các vật đen ở $\qty{12000}{K}$ (nét liền), $\qty{5772}{K}$ (nét đứt) và $\qty{3650}{K}$ (nét chấm), là nhiệt độ của Rigel [@przybilla2006], Mặt Trời và Betelgeuse [@levesque2005]. Mỗi đường được chia cho giá trị của nó ở $\qty{550}{nm}$. Các hình xám là các dải $B$ và $V$ của Bessell [@bessell1990], mỗi dải vẽ với đỉnh bằng 0,5. Trên dải $B$, gần $\qty{440}{nm}$, các đường ở mức 1,7, 0,98 và 0,51.
:::

Tàu vũ trụ Gaia của @sec:dst-gaia đo màu theo cách riêng. Hai thiết bị của nó trải ánh sáng của mỗi ngôi sao thành một phổ ngắn, một ở vùng lam và một ở vùng đỏ. Tổng ánh sáng của mỗi phổ cho các cấp sao $G_\mathrm{BP}$ và $G_\mathrm{RP}$ [@riello2021]. Hiệu của chúng, $G_\mathrm{BP} - G_\mathrm{RP}$, là chỉ số màu của @fig:hrd-gaia-100pc. Cả hai dải đều rộng hơn $B$ và $V$, và dải đỏ vươn vào vùng hồng ngoại gần, nơi các sao lạnh phát nhiều ánh sáng.

## Nhiệt kế cho các ngôi sao

@fig:hrd-colour-temperature đặt cả hai chỉ số màu theo nhiệt độ hiệu dụng của @eq:str-teff. Mỗi chấm là ngôi sao trung bình của một loại quang phổ, lấy từ một bảng các sao giống Mặt Trời mà @sec:hrd-the-diagram gọi là dãy chính [@pecaut2013]. $B - V$ giảm khi nhiệt độ tăng: 1,42 ở $\qty{3850}{K}$, 0,65 ở $\qty{5770}{K}$, 0 ở $\qty{9700}{K}$ và $-0{,}33$ ở $\qty{44900}{K}$.

::: figure fig:hrd-colour-temperature {fig=a1-08-colour-temperature width=0.8}
Chỉ số màu theo nhiệt độ hiệu dụng, với nhiệt độ trên thang lôgarit tăng về bên trái. Chấm đặc: $B - V$ của các sao lùn trung bình từ loại O3 đến M8. Vòng tròn rỗng: $G_\mathrm{BP} - G_\mathrm{RP}$ của cùng các sao lùn ấy từ loại B9 trở xuống. Cả hai lấy từ bảng của Pecaut và Mamajek [@pecaut2013]. Đường liền: $B - V$ của một vật đen qua các dải của @fig:tel-passbands. Đường nét đứt: công thức khớp @eq:hrd-ballesteros [@ballesteros2012], từ 3800 đến $\qty{10500}{K}$.
:::

Đường liền của @fig:hrd-colour-temperature là một vật đen nhìn qua hai dải. Ở $\qty{5772}{K}$ nó có $B - V = 0{,}60$, gần với 0,65 của Mặt Trời. Nhưng một ngôi sao không phải là vật đen: các vạch của nó lấy bớt ánh sáng ở một số bước sóng, và khí quyển của nó phát thêm ánh sáng ở các bước sóng khác. So với vật đen cùng nhiệt độ, các sao xanh hơn 0,14 ở $\qty{9700}{K}$ và đỏ hơn khoảng 0,25 gần $\qty{3800}{K}$.

Vì vậy nhiệt kế cho các ngôi sao được chuẩn trên các ngôi sao. Một công thức khớp đơn giản, dựng trên một vật đen nhìn qua hai dải hẹp với các hằng số chỉnh theo các sao đã đo, là [@ballesteros2012]
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{0.92\,(B - V) + 1.7} + \frac{1}{0.92\,(B - V) + 0.62} \right) . $$ {#eq:hrd-ballesteros}
Với Mặt Trời, $B - V = 0{,}65$ cho $\qty{5778}{K}$, lệch 6 kelvin so với giá trị danh định $\qty{5772}{K}$.

::: example ex:hrd-colour-temperature (Hai nhiệt độ từ hai chỉ số màu)
Tìm nhiệt độ hiệu dụng của hai sao dãy chính có $B - V = 0{,}0$ và $B - V = 1{,}5$ từ @eq:hrd-ballesteros. So sánh với bảng của @fig:hrd-colour-temperature, bảng này đặt $B - V = 0{,}0$ ở $\qty{9700}{K}$ và $B - V = 1{,}5$ giữa $\qty{3660}{K}$ (loại M1, 1,485) và $\qty{3560}{K}$ (loại M2, 1,505).

Với $B - V = 0{,}0$, cả hai số hạng chỉ còn hằng số:
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{1.7} + \frac{1}{0.62} \right) = \qty{4600}{K} \times (0.5882 + 1.6129) = \qty{10125}{K} . $$
Với $B - V = 1{,}5$, $0{,}92 \times 1{,}5 = 1{,}38$, và
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{3.08} + \frac{1}{2.00} \right) = \qty{4600}{K} \times (0.3247 + 0.5000) = \qty{3794}{K} . $$
Bảng cho $\qty{9700}{K}$ với sao thứ nhất, nên công thức khớp nóng hơn 4 phần trăm. Với sao thứ hai, nội suy tuyến tính giữa M1 và M2 cho $\qty{3585}{K}$, và công thức khớp nóng hơn 6 phần trăm. Một sao trắng gần 0 và một sao đỏ gần 1,5 có nhiệt độ khác nhau 2,7 lần.
:::

Công thức khớp và bảng lệch nhau vài phần trăm, và đó gần như là mức tốt nhất mà một chỉ số màu đạt được. Hai giới hạn nữa hiện ra ở hai đầu của @fig:hrd-colour-temperature. Ở đầu nóng, các chấm nằm ngang dần: từ $\qty{26000}{K}$ đến $\qty{44900}{K}$, $B - V$ chỉ đổi 0,05. Khi đó cả hai dải nằm xa về phía bước sóng dài của đỉnh đường cong Planck, nơi hình dạng của đường cong không còn đổi theo nhiệt độ. Vậy $B - V$ không phân biệt được một sao nóng với một sao nóng hơn, và các loại quang phổ của @sec:hrd-spectral-classes thay thế nó. Ở đầu lạnh, $B - V$ dừng lại gần 1,5: từ loại M0 đến M3 nó chỉ tăng 0,11. Trên cùng khoảng ấy $G_\mathrm{BP} - G_\mathrm{RP}$ tăng 0,66, vì dải đỏ của nó vươn tới hồng ngoại. Các sao lùn M là những sao phổ biến nhất gần Mặt Trời (@sec:dst-luminosity), và đây là một lí do Gaia dùng chỉ số màu riêng.

Công thức khớp có dùng được cho Rigel và Betelgeuse không? Không tốt lắm, vì nó dành cho các sao lùn chưa bị bụi làm đỏ. Rigel có $B - V = -0{,}03$, cho $\qty{10500}{K}$ theo @eq:hrd-ballesteros, trong khi một mô hình phổ của nó cho $\qty{12000}{K}$ [@przybilla2006]. Betelgeuse có $B - V = 1{,}85$ [@hoffleit1991], cho $\qty{3330}{K}$, so với $\qty{3650}{K}$ từ phổ của nó [@levesque2005]. Cả hai đều là sao siêu khổng lồ, lớn hơn nhiều so với các sao lùn của công thức khớp, với khí quyển loãng hơn. Bụi còn làm Betelgeuse mờ đi $A_V = 0{,}62$ cấp [@levesque2005], và làm nó đỏ hơn.

## Ánh sáng ngoài dải

Cấp sao trong $V$ chỉ đếm ánh sáng đi qua dải $V$, từ khoảng 510 đến $\qty{580}{nm}$ ở nửa đỉnh (@sec:tel-magnitudes). Độ trưng của một ngôi sao đếm toàn bộ ánh sáng của nó. Cấp sao tuyệt đối toàn phần $M_\mathrm{bol}$ là cấp sao tuyệt đối của toàn bộ ánh sáng, ở mọi bước sóng. Từ năm 2015, điểm không của nó được cố định: $M_\mathrm{bol} = 0$ ứng với độ trưng $L_0 = \qty{3.0128e28}{W}$, sao cho $M_\mathrm{bol} = -2{,}5 \log_{10}(L/L_0)$ [@mamajek2015]. Mặt Trời danh định, với $L_\odot = \qty{3.828e26}{W}$, khi đó có $M_{\mathrm{bol},\odot} = 4{,}74$, và theo @eq:tel-flux-ratio
$$ \frac{L}{L_\odot} = 10^{-0.4\,(M_\mathrm{bol} - 4.74)} . $$ {#eq:hrd-bol-luminosity}
Đây là @eq:dst-absolute-luminosity cho toàn bộ ánh sáng, không bỏ sót dải nào.

Bước từ $M_V$ sang $M_\mathrm{bol}$ là **hiệu chỉnh toàn phần** $BC_V$, định nghĩa bởi
$$ M_\mathrm{bol} = M_V + BC_V . $$ {#eq:hrd-bc}
Với Mặt Trời, $M_V = 4{,}81$ theo @ex:dst-sun-absolute, nên $BC_{V,\odot} = 4{,}74 - 4{,}81 = -0{,}07$. Một phép đo trong dải $V$ không cho được hiệu chỉnh này. Nó đến từ ánh sáng của ngôi sao trong nhiều dải, từ tử ngoại đến hồng ngoại, hoặc từ một mô hình khí quyển của sao.

@fig:hrd-bc cho thấy hiệu chỉnh theo nhiệt độ hiệu dụng. Nó gần 0 trong khoảng từ 6000 đến $\qty{8000}{K}$, và giảm dốc ở cả hai phía. Định luật Wien, @eq:spc-wien, cho biết vì sao. Một ngôi sao ở $\qty{40000}{K}$ có đỉnh ở $b/T = \qty{72}{nm}$, xa trong vùng tử ngoại, và một ngôi sao ở $\qty{3000}{K}$ có đỉnh ở $\qty{966}{nm}$, trong vùng hồng ngoại. Cả hai phát phần lớn ánh sáng ra ngoài $V$, nên $M_V$ của chúng chỉ đếm một phần nhỏ công suất và hiệu chỉnh âm mạnh.

::: figure fig:hrd-bc {fig=a1-08-bc width=0.8}
Hiệu chỉnh toàn phần $BC_V = M_\mathrm{bol} - M_V$ theo nhiệt độ hiệu dụng, trên thang lôgarit tăng về bên trái. Chấm đặc: các sao lùn trung bình từ loại O3 đến M8 [@pecaut2013]. Vòng tròn rỗng: các mô hình sao siêu khổng lồ đỏ ở 3500 đến $\qty{4000}{K}$ [@levesque2005]. Mặt Trời có $-0{,}07$, Rigel $-0{,}78$ [@przybilla2006] và Betelgeuse $-1{,}57$ [@levesque2005]. Hiệu chỉnh gần 0 với các sao ở 6000 đến $\qty{8000}{K}$, vốn phát nhiều ánh sáng trong $V$. Nó xuống tới $-4$ với các sao lùn nóng nhất và $-5{,}7$ với các sao lùn lạnh nhất.
:::

Với một thị sai, một cấp sao và một hiệu chỉnh toàn phần, ta tìm được toàn bộ công suất phát ra của một ngôi sao, và Betelgeuse cho thấy chuỗi tính này đi xa đến đâu.

::: example ex:hrd-betelgeuse-luminosity (Độ trưng của Betelgeuse)
Betelgeuse có $m_V = 0{,}50$ [@hoffleit1991]. Một mô hình dao động của nó, khớp với kích thước góc đo được, đặt nó ở $d = \qty{168}{pc}$ [@joyce2020]. Ánh sáng của nó bị bụi làm mờ $A_V = 0{,}62$, và hiệu chỉnh toàn phần của nó là $BC_V = -1{,}57$ [@levesque2005]. Tìm $M_V$, $M_\mathrm{bol}$ và $L/L_\odot$.

Có bụi, môđun khoảng cách của @sec:dst-luminosity là $m_V - M_V = 5 \log_{10}(d/\qty{10}{pc}) + A_V$. Ở đây $5 \log_{10} 16{,}8 = 6{,}13$, nên
$$ M_V = 0.50 - 6.13 - 0.62 = -6.25 . $$
Theo @eq:hrd-bc, $M_\mathrm{bol} = -6{,}25 - 1{,}57 = -7{,}82$. Theo @eq:hrd-bol-luminosity,
$$ \frac{L}{L_\odot} = 10^{-0.4\,(-7.82 - 4.74)} = 10^{5.02} = 1.05 \times 10^5 . $$
Betelgeuse phát ra công suất khoảng một trăm nghìn lần Mặt Trời. Nếu bỏ qua hiệu chỉnh, ta sẽ được $10^{-0{,}4\,(-6{,}25 - 4{,}81)} = 2{,}7 \times 10^4$ lần Mặt Trời trong $V$, nhỏ hơn bốn lần.
:::

Đáp số chỉ tốt bằng khoảng cách. Mô hình cho $\qty{168}{pc}$ với khoảng từ 153 đến $\qty{195}{pc}$ [@joyce2020], và $L$ tăng theo $d^2$. Vậy độ trưng nằm trong khoảng $0{,}87 \times 10^5$ đến $1{,}42 \times 10^5 L_\odot$. Betelgeuse còn thay đổi độ sáng, nên $m_V = 0{,}50$ chỉ là một thời điểm của một ngôi sao biến đổi. @sec:hrd-the-diagram dùng độ trưng này và nhiệt độ của sao để tìm kích thước của nó.

## Những màu bạn nhìn thấy

Bài thực hành dưới đây thực hiện phép đo đầu tiên của mục này, bằng mắt và bằng điện thoại, trên bốn ngôi sao sáng của chòm Lạp Hộ và chòm Kim Ngưu.

::: lab lab:hrd-orion-colours (Màu của chòm Lạp Hộ) {kind=home kit=phone}
*Mục tiêu.* Xếp bốn ngôi sao theo màu bằng mắt, rồi xếp lại từ một bức ảnh chụp lệch nét các sao. So sánh thứ tự đó với $B - V$ của chúng.

*Dụng cụ.* Một điện thoại có ứng dụng máy ảnh với chế độ chỉnh tay, cho phép lấy nét và chỉnh thời gian phơi sáng. Một chân máy, hoặc một bức tường để tựa điện thoại, và một chương trình cho biết các giá trị đỏ, lục và lam của một điểm ảnh. Một đèn pin đỏ, một cuốn sổ và một người đi cùng.

*Chuẩn bị.* Chọn một buổi tối trời quang từ tháng 1 đến tháng 3, khi chòm Lạp Hộ lên cao ở phía nam. Betelgeuse và Rigel nằm ở hai góc đối nhau của chòm Lạp Hộ, và Bellatrix ở góc trên còn lại. Aldebaran, trong chòm Kim Ngưu, nằm ở phía trên bên phải chòm Lạp Hộ. Chỉ số màu của chúng là $-0{,}22$ với Bellatrix, $-0{,}03$ với Rigel, 1,54 với Aldebaran và 1,85 với Betelgeuse [@hoffleit1991]. Đừng tra lại các số này cho đến khi bạn làm xong.

*Bằng mắt.*

1. Ở trong bóng tối mười phút để mắt quen dần.
2. Nhìn mỗi ngôi sao trong nửa phút, và ghi lại màu của nó bằng lời của bạn.
3. Xếp bốn ngôi sao từ xanh nhất đến đỏ nhất.

*Bằng điện thoại.*

1. Lấy nét bằng tay ở khoảng $\qty{1}{m}$. Khi đó mỗi ngôi sao loe thành một đĩa rộng chừng 20 điểm ảnh. Một ngôi sao nét chỉ chiếm vài điểm ảnh, các điểm này bão hoà và thành màu trắng. Nếu lấy nét ở khoảng cách gần nhất, đĩa rộng hơn 100 điểm ảnh và mỗi điểm ảnh nhận quá ít ánh sáng.
2. Đặt thời gian phơi sáng khoảng $\qty{1}{s}$ và độ nhạy ISO 400 hoặc 800, và giữ nguyên cho mọi bức ảnh.
3. Chụp ba ảnh cho mỗi ngôi sao khi nó cao hơn đường chân trời quá $\qty{30}{°}$. Ở thấp, không khí làm mọi ngôi sao đỏ đi.

*Phân tích.*

1. Trong mỗi đĩa, đọc giá trị đỏ $R$ và giá trị lam $B$ của mười điểm ảnh, rồi lấy trung bình. Chỉ dùng các điểm ảnh chưa bão hoà, dưới khoảng 240 trên 255.
2. Tìm tỉ số $B/R$ cho mỗi ngôi sao, là trung bình của ba bức ảnh.
3. Xếp bốn ngôi sao theo $B/R$, từ lớn nhất đến nhỏ nhất, và so sánh với thứ tự theo mắt và theo $B - V$.

Các giá trị trong một bức ảnh không tỉ lệ với ánh sáng, vì điện thoại uốn chúng cho đẹp trên màn hình. Vậy $B/R$ cho thứ tự của các màu, chứ không cho $B - V$ của chúng, và tỉ số lớn hơn phải ứng với $B - V$ nhỏ hơn.

::: safety
Đi cùng một người khác, đến một nơi trống trải an toàn như sân nhà, cánh đồng hay bãi biển mà bạn đã biết lúc ban ngày. Đừng trèo lên mái nhà, tường hay bồn nước để nhìn rõ hơn. Tránh xa đường đi và mép nước trong bóng tối. Báo cho ai đó biết bạn ở đâu, và chỉ quan sát ở nơi bạn được phép. Dùng đèn pin đỏ và nhìn kĩ chỗ bước. Không bao giờ hướng máy ảnh của điện thoại vào Mặt Trời hay gần Mặt Trời. Đừng để chân máy ở chỗ người khác có thể vấp phải.
:::
:::

::: check chk:hrd-colour-temperature
1. Sao P có $B - V = 0{,}2$ và sao Q có $B - V = 1{,}1$. Sao nào nóng hơn, và sao nào phát nhiều ánh sáng trong $V$ hơn cho mỗi đơn vị trong $B$?
2. Một ngôi sao lùi ra xa ta gấp đôi, không có bụi trên đường đi. $m_V$ của nó thay đổi thế nào, và $B - V$ của nó thay đổi thế nào?
3. Vì sao $B - V$ là một nhiệt kế kém cho một ngôi sao ở $\qty{40000}{K}$?
4. Một ngôi sao có $M_V = 1{,}0$ và $BC_V = -2{,}0$. Tìm $M_\mathrm{bol}$ và $L/L_\odot$.
:::

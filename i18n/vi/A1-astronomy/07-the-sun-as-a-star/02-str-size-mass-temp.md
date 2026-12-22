---
title: Kích thước, khối lượng và nhiệt độ
source: content/A1-astronomy/07-the-sun-as-a-star/02-str-size-mass-temp.md
source_hash: b3815d64
translator: agent:m1ch08
reviewed_by: ""
---

Mặt Trời lớn đến đâu, chứa bao nhiêu vật chất, và bề mặt nóng đến đâu? Để tìm độ trưng ở @sec:str-solar-constant, ta chỉ cần một thông lượng và một khoảng cách. Bán kính, khối lượng và nhiệt độ cũng không cần nhiều hơn mấy, mỗi đại lượng lấy từ một công cụ của chương trước: góc trên bầu trời, quỹ đạo của Trái Đất, và định luật vật đen. Khi đã biết đơn vị thiên văn tính bằng mét, cả ba đều đổi được sang đơn vị SI.

## Bán kính

Như bài thực hành lỗ kim ở @sec:ems-shadow-lab đã cho thấy, đĩa Mặt Trời rộng khoảng nửa độ. Ở khoảng cách trung bình 1 au, đường kính góc của Mặt Trời là $\qty{31.97}{′}$, nên bán kính góc là $s_\odot = \qty{959.2}{″}$. Quỹ đạo Trái Đất không hẳn là đường tròn, nên góc này thay đổi trong năm. Nó bằng $\qty{32.52}{′}$ ở điểm cận nhật vào đầu tháng 1, và $\qty{31.45}{′}$ ở điểm viễn nhật vào đầu tháng 7. Góc này nhỏ, nên @eq:ems-small-angle đổi được nó thành độ dài, @fig:str-radius:
$$ R_\odot = s_\odot \, d , $$ {#eq:str-radius}
trong đó $s_\odot$ tính bằng radian và $d$ là khoảng cách đến Mặt Trời.

::: figure fig:str-radius {fig=a1-07-radius width=0.8}
Tìm bán kính Mặt Trời từ góc nhìn. Nhìn từ Trái Đất ở khoảng cách $d$, bán kính $R_\odot$ chắn bán kính góc $s_\odot$, và với góc nhỏ thì $R_\odot = s_\odot d$. Không theo tỉ lệ: ở 1 au góc này chỉ là $\qty{0.27}{°}$.
:::

::: example ex:str-radius (Bán kính của Mặt Trời)
Ở khoảng cách trung bình $d = \const{au}$, Mặt Trời có bán kính góc $s_\odot = \qty{959.2}{″}$. Tìm bán kính Mặt Trời theo mét, theo bán kính Trái Đất và theo bán kính Sao Mộc. Lấy $R_\oplus = \qty{6378}{km}$, và bán kính xích đạo của Sao Mộc là $\qty{71492}{km}$.

Một giây cung bằng $\pi/648000$ radian, nên $s_\odot = 959.2 \times \pi/648000 = \qty{4.650e-3}{rad}$. Theo @eq:str-radius,
$$ R_\odot = \qty{4.650e-3}{rad} \times \const{au} = \qty{6.956e8}{m} . $$
Tức là $\qty{6.956e8}{m} / \qty{6.378e6}{m} = 109$ bán kính Trái Đất, và $\qty{6.956e8}{m} / \qty{7.149e7}{m} = 9.73$ bán kính Sao Mộc. Xếp 109 Trái Đất thành hàng thì vừa hết bán kính Mặt Trời, còn 218 Trái Đất thì vừa hết đường kính.
:::

IAU lấy $R_\odot = \qty{6.957e8}{m}$ làm bán kính danh định của Mặt Trời [@prsa2016]. Giá trị này dựa trên các phép đo mép đĩa và trên dao động của Mặt Trời. Các phép đo ấy cho bán kính tại nơi ánh sáng thoát ra là $\qty{695658}{km} \pm \qty{140}{km}$ [@haberreiter2008]. Nhưng mép của một quả cầu khí nằm ở đâu? Quả cầu khí không có bề mặt cứng. Mép của nó trông sắc nét chỉ vì khí chuyển từ đục sang trong suốt trong vòng vài trăm kilômét, tức chưa tới $\qty{0.5}{″}$ khi nhìn từ Trái Đất. Bán kính là nơi phát ra ánh sáng ta thấy, và một mục sau của chương này sẽ xem xét lớp ấy.

@fig:str-planets vẽ Mặt Trời cạnh các hành tinh theo cùng tỉ lệ. Sao Mộc, hành tinh lớn nhất, xếp khoảng mười lần mới hết đường kính Mặt Trời, còn Trái Đất chỉ là một chấm nhỏ.

::: figure fig:str-planets {fig=a1-07-planets width=1}
Mặt Trời và tám hành tinh vẽ theo cùng tỉ lệ, theo bán kính xích đạo. Trang giấy chỉ đủ chỗ cho mép Mặt Trời; cả đĩa sẽ cao gấp 7,3 lần dải hình. Khoảng cách giữa các hành tinh không theo tỉ lệ: ở tỉ lệ này Trái Đất sẽ cách Mặt Trời khoảng 27 m.
:::

## Khối lượng

Để cân Mặt Trời, ta theo dõi Trái Đất quay quanh nó. Trái Đất đi hết một vòng trong một năm thiên văn, $T = \qty{365.256}{d}$, trên quỹ đạo gần tròn bán kính $a = \qty{1}{au}$. Khối lượng Trái Đất chỉ bằng ba phần triệu khối lượng Mặt Trời, nên theo @eq:kep-mass, riêng quỹ đạo này đã đủ để cân Mặt Trời:
$$ G M_\odot = \frac{4\pi^2 a^3}{T^2} = \frac{4\pi^2 \times (\const{au})^3}{(\qty{3.15581e7}{s})^2} = \qty{1.3271e20}{m^3/s^2} . $$
Quỹ đạo của các hành tinh và tàu vũ trụ cho tích $GM_\odot$ đến mười chữ số, $\qty{1.32712440e20}{m^3/s^2}$, và IAU dùng giá trị này làm giá trị danh định [@prsa2016]. Hằng số $G$ chỉ được biết đến 22 phần triệu [@mohr2025], nên khối lượng tính bằng kilôgam cũng chỉ chính xác đến mức ấy:
$$ M_\odot = \frac{\qty{1.32712440e20}{m^3/s^2}}{\const{G}} = \qty{1.98841e30}{kg} . $$

Con số này bằng 332 946 lần khối lượng Trái Đất, và 1048 lần khối lượng Sao Mộc. Cả tám hành tinh gộp lại chỉ chứa 0,134 phần trăm khối lượng Mặt Trời, mà riêng Sao Mộc đã chiếm hơn hai phần ba. Như vậy Mặt Trời chiếm 99,87 phần trăm vật chất của Hệ Mặt Trời. Mọi hành tinh đều chuyển động trong trường hấp dẫn của Mặt Trời, và mỗi hành tinh chỉ góp một hiệu chỉnh nhỏ.

## Khối lượng riêng trung bình

Mặt Trời làm bằng đá, chất lỏng hay chất khí? Khối lượng riêng trung bình cho ta gợi ý đầu tiên.

::: example ex:str-density (Khối lượng riêng trung bình của Mặt Trời)
Tìm khối lượng riêng trung bình của Mặt Trời từ $M_\odot = \qty{1.988e30}{kg}$ và $R_\odot = \qty{6.957e8}{m}$, rồi so sánh với nước, $\qty{1000}{kg/m^3}$, và với Trái Đất, $\qty{5514}{kg/m^3}$.

Thể tích là $V = \frac{4}{3}\pi R_\odot^3 = \frac{4}{3}\pi \times (\qty{6.957e8}{m})^3 = \qty{1.410e27}{m^3}$, gấp 1,30 triệu lần thể tích Trái Đất. Khối lượng riêng trung bình là
$$ \rho = \frac{M_\odot}{V} = \frac{\qty{1.988e30}{kg}}{\qty{1.410e27}{m^3}} = \qty{1410}{kg/m^3} . $$
Mặt Trời đặc gấp 1,41 lần nước, cỡ mật ong, và chỉ bằng một phần tư Trái Đất.
:::

Khối lượng riêng trung bình của Mặt Trời gần bằng của Sao Mộc, $\qty{1326}{kg/m^3}$, và thấp hơn nhiều so với Trái Đất. Tuy vậy Mặt Trời không phải chất lỏng. Nó là chất khí từ ngoài vào tận tâm, nóng đến mức các nguyên tử đã mất gần hết electron. Khối lượng riêng cũng không đồng đều. Gần tâm, khí đặc hơn cả chì, còn ở mép nhìn thấy được thì loãng hơn không khí quanh ta hàng nghìn lần. Một mục sau của chương này sẽ tìm hiểu trọng lượng của khí nén nó về phía tâm như thế nào.

## Nhiệt độ bề mặt

Bề mặt Mặt Trời nóng đến đâu? Không nhiệt kế nào chạm tới được, nhưng ánh sáng rời bề mặt có thể cho ta biết. Ánh sáng này rời mặt cầu bán kính $R_\odot$, diện tích $4\pi R_\odot^2$. Chia độ trưng cho diện tích ấy, ta được công suất rời mỗi mét vuông bề mặt. Theo @eq:bbr-stefan, vật đen ở nhiệt độ $T$ phát ra $\sigma T^4$ từ mỗi mét vuông. Vậy ta có thể hỏi: quả cầu đen to bằng Mặt Trời phải nóng bao nhiêu để phát ra đúng độ trưng của Mặt Trời? Đó là **nhiệt độ hiệu dụng** $T_\mathrm{eff}$ của ngôi sao, định nghĩa bởi
$$ L = 4\pi R^2 \sigma T_\mathrm{eff}^4 . $$ {#eq:str-luminosity-radius}
Với $L$ và $R$ cho trước, vế phải tăng theo $T_\mathrm{eff}$ và đi qua mỗi giá trị đúng một lần, nên chỉ có một nhiệt độ dương thỏa mãn:
$$ T_\mathrm{eff} = \left( \frac{L}{4\pi R^2 \sigma} \right)^{1/4} . $$ {#eq:str-teff}

::: example ex:str-teff (Nhiệt độ hiệu dụng của Mặt Trời)
Tìm nhiệt độ hiệu dụng của Mặt Trời từ $L_\odot = \qty{3.828e26}{W}$ và $R_\odot = \qty{6.957e8}{m}$. Độ trưng được biết đến 0,04 phần trăm, bán kính đến 0,02 phần trăm. Vậy $T_\mathrm{eff}$ chính xác đến đâu?

Thông lượng ở bề mặt là $L_\odot/(4\pi R_\odot^2) = \qty{3.828e26}{W} / (4\pi \times (\qty{6.957e8}{m})^2) = \qty{6.294e7}{W/m^2}$. Theo @eq:str-teff,
$$ T_\mathrm{eff} = \left( \frac{\qty{6.294e7}{W/m^2}}{\const{sigma}} \right)^{1/4} = \qty{5772}{K} . $$
Căn bậc bốn chia sai số tương đối cho 4, còn $R^2$ nằm dưới dấu căn nên sai số của bán kính chỉ còn một nửa. Vì vậy $L$ góp $0.04/4 = 0.01$ phần trăm vào sai số của $T_\mathrm{eff}$, và $R$ góp $0.02/2 = 0.01$ phần trăm. Hai sai số này độc lập, nên ta cộng chúng theo căn bậc hai của tổng bình phương, được 0,014 phần trăm, tức $\qty{0.8}{K}$.
:::

Ở @ex:bbr-sun-temperature, Q1 đã tìm được cùng nhiệt độ này từ hằng số mặt trời. IAU lấy $T_\mathrm{eff} = \qty{5772}{K}$ làm nhiệt độ danh định của Mặt Trời [@prsa2016]. Mỗi mét vuông bề mặt Mặt Trời, cỡ một chiếc bàn làm việc, phát ra $\qty{63}{MW}$, bằng công suất của một nhà máy điện nhỏ.

Nhiệt độ hiệu dụng là một định nghĩa, không phải số đọc trên nhiệt kế. Nó cho biết vật đen phải nóng đến đâu để phát ra cùng công suất từ cùng diện tích. Vậy Mặt Trời có phải là vật đen không? @fig:str-spectrum đặt phổ ánh sáng Mặt Trời phía trên không khí cạnh đường cong của vật đen ở $\qty{5772}{K}$, quy về khoảng cách của Trái Đất. Hai đường khớp nhau về dáng tổng thể và về diện tích bên dưới, tức hằng số mặt trời. Nhưng chúng khác nhau ở chi tiết. Dưới khoảng $\qty{400}{nm}$, Mặt Trời phát ra ít hơn đường cong, và phổ có nhiều chỗ lõm hẹp, đó là các vạch hấp thụ mà Chương 5 giải thích.

::: figure fig:str-spectrum {fig=a1-07-spectrum width=1}
Phổ ánh sáng Mặt Trời phía trên không khí, theo phổ chuẩn ASTM E-490 [@astm2000]. Nét đứt: đường cong của quả cầu đen có bán kính bằng Mặt Trời ở $\qty{5772}{K}$, nhìn từ $\qty{1}{au}$. Đồ thị cho thấy dải từ 0,2 đến $\qty{2.5}{\micro m}$. Cả phổ đo được, kéo dài tới vùng hồng ngoại xa, có diện tích $\qty{1366}{W/m^2}$, là giá trị cũ của hằng số mặt trời mà phổ được chuẩn theo. Đường cong có diện tích $\sigma T_\mathrm{eff}^4 (R_\odot/\qty{1}{au})^2 = \qty{1361}{W/m^2}$. Các con số ở phía trên cho biết phần công suất đo được trong mỗi dải. Vùng tử ngoại chiếm 8 phần trăm, ánh sáng khả kiến từ 0,4 đến $\qty{0.7}{\micro m}$ chiếm 39 phần trăm, và vùng hồng ngoại chiếm 53 phần trăm.
:::

Theo định luật Wien, đường cong $\qty{5772}{K}$ đạt đỉnh ở $\lambda = \qty{2.898e-3}{m K} / \qty{5772}{K} = \qty{502}{nm}$, trong vùng lam lục. Vậy tại sao Mặt Trời không có màu lục? Mắt ta thấy tổng của mọi màu. Ánh sáng Mặt Trời trải khắp dải khả kiến, từ tím đến đỏ, không màu nào trội hẳn lên. Ở phía trên không khí, tổng này trông trắng. Nhiệt độ $\qty{5772}{K}$ chỉ là nhiệt độ của một lớp ở bề mặt. Bên trong Mặt Trời nóng hơn, và @sec:str-energy-source hỏi điều gì giữ cho nó nóng.

::: check chk:str-size-mass-temp
1. Mặt Trăng và Mặt Trời có kích thước góc gần bằng nhau. Mặt Trời ở xa gấp 389 lần. Bán kính Mặt Trời lớn gấp bao nhiêu lần bán kính Mặt Trăng?
2. Vào tháng 7, Trái Đất ở xa Mặt Trời hơn khoảng cách trung bình 1,7 phần trăm. Khi đó đĩa Mặt Trời lớn hơn hay nhỏ hơn, và chênh bao nhiêu phần?
3. Vì sao khối lượng Mặt Trời tính bằng kilôgam có sai số tương đối lớn hơn tích $GM_\odot$?
4. Một ngôi sao có bán kính bằng Mặt Trời nhưng nhiệt độ hiệu dụng gấp đôi. Độ trưng của nó gấp bao nhiêu lần Mặt Trời?
5. Một ngôi sao có độ trưng bằng Mặt Trời nhưng bán kính gấp đôi. Tìm nhiệt độ hiệu dụng của nó.
:::
